"""koubou158_sat_harness_v1.py

Artifact-writing + local-verification harness for the SAT bounded-search leg
(namespace koubou158_sat_*, lane koubou159-sat-v1).

STOCK AUDIT (2026-08-21, per commander correction -- do not re-survey ES7,
the in-house SAT line is `search/sat/`, judged SATL1-ready at 裁定 238):
this harness does NOT reimplement the kissat/DRAT/LRAT pipeline -- that
pipeline already exists and is production-tested at `search/sat/` (read-only
stock; see `search/sat/README.md` and workflow `.github/workflows/sat-run.yml`,
which builds kissat+drat-trim from source on a GitHub Actions runner every
run -- this repo has NEVER run kissat locally, "RAM 8GB constraint; CI
dispatch is the commander's job" per that README and per every prior encoder
in `search/sat/`, e.g. encode_tail8_n21.py / encode_a25.py). This module's
job is only the DIFFERENTIAL piece: prepare CNFs built with the (new, F3
one-hot) `koubou158_sat_f3lib_v1` encoder in the exact artifact shape
`sat-run.yml` expects to dispatch (cnf_path/cnf_sha256/manifest), and run
every check that IS possible locally without a live solver, reusing
existing stock tools rather than rewriting them:

  - `search/sat/tools/verify_generic_cnf_model.mjs` (read-only stock, node,
    encoding-agnostic clause re-evaluator) is invoked as a subprocess to
    cross-check a synthetic model (built from a known F3 witness via
    CNFBuilder.evaluate(), NOT from a solver) against the actual CNF file on
    disk -- same "encoding-fidelity spot check" pattern as
    `search/sat/calibrate_small_n.py`, cross-language (python encoder / node
    checker) per the shop's existing convention.
  - `search/sat/lrat_check.py` (read-only stock, from-scratch independent
    LRAT checker) is wired up as `check_lrat_independent()` for when a real
    proof.lrat exists (e.g. downloaded from a `sat-run.yml` dispatch run) --
    this harness does not and cannot fabricate an LRAT proof locally since
    no kissat/drat-trim binary is available on this machine (confirmed by a
    2026-08-21 tool survey: no local kissat/drat-trim exe, no C compiler
    [no cl.exe/gcc], and `wsl.exe` has zero distributions registered). This
    is consistent with, not a limitation specific to, this task -- see the
    "kissat/drat-trim のローカル実行は行っていない" line repeated throughout
    search/sat/README.md.
  - `koubou158_sat_peeling_v1.peel()` runs the design doc's required
    pre-SAT linear-time preprocessing; its "alpha" outcome (bounded UNSAT)
    needs no solver at all, and is cross-checked here with
    `verify_trace_independent()` (independent replay, see that module).

Claim boundary (design doc sec 7, "格の規約"): nothing in this module or its
self-test may be reported as "verified" (reserved for Lean). SAT-direction
results are "candidate, encoding cross-checked". Bounded-UNSAT-via-peeling
results are "peeling-certified bounded UNSAT (cross-checked)", never
"proof" outside the declared (V, L, N, bar-E) universe -- see
`docs/notes/stochastic_witness_search_design_v1_ch2_sat.md` sec 7-8.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional

from koubou158_sat_f3lib_v1 import CNFBuilder, model_vlines_from_bool_assignment

REPO_ROOT = Path(__file__).resolve().parents[1]
STOCK_GENERIC_CHECKER = REPO_ROOT / "search" / "sat" / "tools" / "verify_generic_cnf_model.mjs"
STOCK_LRAT_CHECK = REPO_ROOT / "search" / "sat" / "lrat_check.py"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------------------
# Artifact writer (dispatch-ready for the existing search/sat/ CI pipeline)
# ---------------------------------------------------------------------------


def write_problem(builder: CNFBuilder, workdir: Path, basename: str = "problem.cnf") -> Path:
    workdir.mkdir(parents=True, exist_ok=True)
    cnf_path = workdir / basename
    builder.write_dimacs(str(cnf_path))
    return cnf_path


def write_dispatch_manifest(
    cnf_path: Path,
    workdir: Path,
    target: str,
    universe_desc: str,
    run_label: str = "calibration",
    extra: Optional[dict] = None,
) -> Path:
    """Write a manifest in the repo-relative form `sat-run.yml` wants
    (`cnf_path`, `cnf_sha256`, `run_label`), so a commander dispatch is a
    copy-paste of three fields -- this harness does not call `gh workflow
    run` or otherwise fire CI itself (out of scope, see task instructions:
    no GHA dispatch from this lane)."""
    repo_rel_cnf = str(cnf_path.resolve().relative_to(REPO_ROOT)).replace("\\", "/")
    manifest = {
        "schema": "shadow-atelier/sat-encoder-manifest/v1",
        "target": target,
        "universe": universe_desc,
        "cnf_sha256": sha256_file(cnf_path),
        "dispatch": {
            "workflow": ".github/workflows/sat-run.yml",
            "cnf_path": repo_rel_cnf,
            "run_label": run_label,
            "note": "not fired by this harness -- commander dispatches via workflow_dispatch",
        },
    }
    if extra:
        manifest.update(extra)
    manifest_path = workdir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=False), encoding="utf-8")
    return manifest_path


# ---------------------------------------------------------------------------
# Local checks reusing existing search/sat/ stock (no reimplementation)
# ---------------------------------------------------------------------------


class StockToolMissing(RuntimeError):
    pass


def check_model_with_generic_checker(
    cnf_path: Path, model_true_vars_by_id: Dict[int, bool], nvars: int, workdir: Path
) -> dict:
    """Write a kissat-style model_vlines.txt from a (non-solver-produced)
    boolean assignment and run the stock generic checker on it. Returns the
    parsed JSON result dict; raises StockToolMissing if node or the stock
    script are unavailable, CalledProcessError-free -- the JSON's own exit
    convention (unsatisfied_count==0 etc.) is what callers should check."""
    if not STOCK_GENERIC_CHECKER.exists():
        raise StockToolMissing(f"stock checker not found: {STOCK_GENERIC_CHECKER}")
    model_path = workdir / "model_vlines.txt"
    model_path.write_text(
        model_vlines_from_bool_assignment(nvars, model_true_vars_by_id), encoding="ascii"
    )
    proc = subprocess.run(
        ["node", str(STOCK_GENERIC_CHECKER), str(cnf_path), str(model_path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        result = json.loads(proc.stdout)
    except json.JSONDecodeError as e:
        raise RuntimeError(
            f"generic checker did not return JSON (exit {proc.returncode}): {proc.stdout!r}"
        ) from e
    result["_subprocess_exit_code"] = proc.returncode
    return result


def check_lrat_independent(cnf_path: Path, lrat_path: Path) -> dict:
    """Run the stock independent LRAT checker on a real proof.lrat (e.g. one
    downloaded from a search/sat CI dispatch run -- this harness cannot
    produce one locally, see module docstring). Returns
    {"verified": bool, "stdout": str, "returncode": int}."""
    if not STOCK_LRAT_CHECK.exists():
        raise StockToolMissing(f"stock LRAT checker not found: {STOCK_LRAT_CHECK}")
    proc = subprocess.run(
        [sys.executable, str(STOCK_LRAT_CHECK), "--cnf", str(cnf_path), "--lrat", str(lrat_path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    return {
        "verified": proc.returncode == 0 and "VERIFIED" in proc.stdout,
        "stdout": proc.stdout,
        "returncode": proc.returncode,
    }
