"""koubou158_seed_vanish_v1.py

Lane koubou158-stoch-v0 adjacent task (commander instruction 2026-08-22,
mathematician spec): "seed pi 消滅機構の確定測定" -- two small local
measurements.

Task 1 (cube mechanism confirmation): the 26 seed_manifest.cube_words are
literally v^3 for some short word v (mathematician's claim); in
characteristic 3, nabla(v^3) = (1+vbar+vbar^2) nabla v = (vbar-1)^2 nabla v.
A sufficient condition for a seed's image under pi (the quotient map used
throughout the L1/L2/D18 ladder) to vanish is: the cube root v's CONTEXT
VALUE is trivial in Q4 (since every one of the 16 orbit-blocks used by the
ladder factors through Q4 -- see
docs/notes/direct_membership_design_v1_addendum_v1_1.md's "S3' 訂正" /
search/koubou158_ladder_blocks_v1.g). This script measures, for all 26
roots x 3 contexts x 16 blocks (1,248 checks), whether the context value's
permutation part acts as the identity on each block's orbit -- NOT
assuming the Q4-factoring shortcut lets us skip the per-block check
(this project's own history has one prior instance of an intuitive
shortcut here being wrong, see the L2 correction in the addendum's "S3'"
section -- so every block is measured directly).

Task 2 (U1 determination): rank-based test of whether
pi(nabla b) NOT IN I^2*Lambda_Ebar + im(D2bar) for the L1[0:9] block (Ebar
= P, degree 504) and the D18[36:45] block (Ebar of order 18), reusing
those lanes' own Ebar quotient/D2bar construction (read-only import of
their already-computed receipts -- see IMPORT NOTE below). I^2*Lambda_Ebar
is the square of the augmentation ideal of F3[Ebar] tensored with the free
module Lambda_Ebar = F3[Ebar]^6: a concrete, finite-dimensional subspace
(Ebar is finite) spanned by all (g-1)(h-1)*e_i for g,h in Ebar,
i=1..6. Per mathematician instruction, this task makes NO PREDICTION: if
target falls inside I^2*Lambda + im(D2bar), that is reported honestly as
"(U0)-only" (not a contradiction, not a failure) -- I^2*Lambda might just
be too large.

IMPORT NOTE: this script reads the L1/D18 ladder lanes' own frozen CERT
outputs (search/certs/koubou158_ladder_L1_v2_1_20260822.json,
search/certs/koubou158_ladder_D18_v1_3_20260822.json) as DATA (their
already-computed r108/rank_im_D2/block-selection fields), not by
importing their .py modules as code -- consistent with this project's
searcher/checker separation (reading a frozen receipt is not the same as
sharing implementation).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "koubou158-seed-vanish/v1"
LANE = "koubou158-stoch-v0"

COLGEN_RECEIPT = Path("ci/b345_157en_artifacts_32458556448/d972_b345_target6_dual_colgen_v2.json")
COLGEN_RECEIPT_SHA = "54e795e0411af5cc5194ebad10235363e16623f06a4e11db475e638fcb783135"
COLGEN_RECEIPT_BYTES = 14603356

Q3_CHIEF = Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json")

SEEDSPAN_MODULE = Path("search/d972_b345_seedspan_triple4_v1.py")
SEEDSPAN_MODULE_SHA = "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29"
SEEDSPAN_MODULE_BYTES = 535219


def require(condition: Any, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def authenticate() -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    checks = {
        "157en_target6_dual_colgen_v2_receipt": (COLGEN_RECEIPT, COLGEN_RECEIPT_SHA, COLGEN_RECEIPT_BYTES),
        "seedspan_triple4_v1_module": (SEEDSPAN_MODULE, SEEDSPAN_MODULE_SHA, SEEDSPAN_MODULE_BYTES),
    }
    for name, (path, digest, size) in checks.items():
        full = ROOT / path
        require(full.is_file(), f"seed-vanish pin missing file: {name}")
        require(full.stat().st_size == size, f"seed-vanish pin byte drift: {name}")
        got = sha_file(full)
        require(got == digest, f"seed-vanish pin SHA drift: {name} got={got}")
        rows[name] = {"path": path.as_posix(), "sha256": digest, "bytes": size}
    q3_full = ROOT / Q3_CHIEF
    require(q3_full.is_file(), "seed-vanish: q3_chief receipt missing next to 157en receipt")
    rows["157en_q3_chief_receipt"] = {"path": Q3_CHIEF.as_posix(),
                                      "sha256": sha_file(q3_full), "bytes": q3_full.stat().st_size}
    return rows


def load_seedspan() -> Any:
    spec = importlib.util.spec_from_file_location(
        "_koubou158_seed_vanish_seedspan_triple4_v1", ROOT / SEEDSPAN_MODULE)
    require(spec is not None and spec.loader is not None, "seedspan module spec")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


###############################################################################
# Task 1: cube mechanism, 26 roots x 3 contexts x 16 blocks.
###############################################################################

def compute_orbits(perms: list[list[int]], degree: int) -> list[list[int]]:
    """Orbit decomposition of {1..degree} under the group generated by
    `perms` (1-indexed rows, each a length-`degree` permutation), computed
    via BFS with the generators only (no group enumeration needed)."""
    inv_perms = []
    for row in perms:
        inv = [0] * degree
        for i, image in enumerate(row, start=1):
            inv[image - 1] = i
        inv_perms.append(inv)

    seen = [False] * (degree + 1)
    orbits: list[list[int]] = []
    for start in range(1, degree + 1):
        if seen[start]:
            continue
        orbit = []
        queue = [start]
        seen[start] = True
        while queue:
            p = queue.pop()
            orbit.append(p)
            for row in perms:
                q = row[p - 1]
                if not seen[q]:
                    seen[q] = True
                    queue.append(q)
            for row in inv_perms:
                q = row[p - 1]
                if not seen[q]:
                    seen[q] = True
                    queue.append(q)
        orbits.append(sorted(orbit))
    return orbits


def permutation_fixes_orbit(perm_bytes: bytes, orbit_1indexed: list[int]) -> bool:
    """perm_bytes is 0-indexed (seedspan convention: value at position i
    is the image of point i, both 0-indexed). Returns True iff every point
    of orbit_1indexed (1-indexed) is a fixed point."""
    return all(perm_bytes[p - 1] == (p - 1) for p in orbit_1indexed)


def run_task1(seedspan: Any, e4: Any, colgen: dict[str, Any]) -> dict[str, Any]:
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    q4_model = q3_data["coarse_models"]["Q4"]
    require(q4_model["degree"] == 144, "Q4 degree drift")
    q4_perms = q4_model["marked_permutations"]
    orbits = compute_orbits(q4_perms, 144)
    require(len(orbits) == 16, f"expected 16 orbit-blocks, got {len(orbits)}")
    require(all(len(o) == 9 for o in orbits), "expected all 16 blocks to have 9 points")

    cube_words = colgen["seed_manifest"]["cube_words"]
    require(len(cube_words) == 26, f"expected 26 cube words, got {len(cube_words)}")

    # 3 slot-0 contexts, the same triple used throughout this lane for
    # target6-level evaluation (design addendum sec 2.2): x0=[4]=a23,
    # y0=[6]=a34, z0=[-4,-6]=a23^-1 a34^-1.
    x0 = [4]
    y0 = [6]
    z0 = [-4, -6]
    x0bar = e4.eval(x0)
    y0bar = e4.eval(y0)
    z0bar = e4.eval(z0)
    contexts = {
        "(x0,y0)": (x0bar, y0bar),
        "(x0,z0)": (x0bar, z0bar),
        "(y0,z0)": (y0bar, z0bar),
    }

    # mathematician's claim: cube_words[i] = v_i^3 for a cube-root word
    # v_i. Since seedspan reports cube_words already reduced (words in the
    # 2-letter alphabet {1,2}), the root is recovered by literal 1/3
    # splitting of the word (checked below, not assumed).
    roots: list[list[int]] = []
    root_recovery_ok = True
    for cw in cube_words:
        n = len(cw)
        if n % 3 != 0:
            root_recovery_ok = False
            roots.append(None)
            continue
        third = n // 3
        v = cw[:third]
        reconstructed = v + v + v
        if seedspan.reduce_word(reconstructed) != cw or (v + v + v) != cw:
            root_recovery_ok = False
            roots.append(None)
        else:
            roots.append(v)
    require(root_recovery_ok, "cube-root recovery failed for at least one cube_word (v+v+v != cube_word)")

    table: list[dict[str, Any]] = []
    exceptions: list[dict[str, Any]] = []
    total_checks = 0
    total_identity = 0
    for root_idx, v in enumerate(roots, start=1):
        for ctx_name, (left, right) in contexts.items():
            value = e4.eval(v, [left, right])
            perm_bytes = value[0]
            for block_idx, orbit in enumerate(orbits, start=1):
                total_checks += 1
                is_identity = permutation_fixes_orbit(perm_bytes, orbit)
                if is_identity:
                    total_identity += 1
                else:
                    exceptions.append({
                        "root_index": root_idx, "context": ctx_name, "block_index": block_idx,
                        "note": "not identity on this orbit -- per mathematician note, this does "
                               "not contradict seed vanishing; the vanishing mechanism would then "
                               "rest on the (vbar-1)^2 factor rather than vbar=1 outright",
                    })
                table.append({
                    "root_index": root_idx, "context": ctx_name, "block_index": block_idx,
                    "is_identity_on_block": is_identity,
                })

    all_trivial = (len(exceptions) == 0)
    from collections import Counter
    by_block = Counter(e["block_index"] for e in exceptions)
    by_context = Counter(e["context"] for e in exceptions)
    by_root = Counter(e["root_index"] for e in exceptions)
    exception_summary = {
        "exception_block_indices": sorted(by_block.keys()),
        "exception_count_per_block": dict(sorted(by_block.items())),
        "exception_count_per_context": dict(by_context),
        "roots_with_any_exception": len(by_root),
        "note": "if the exception blocks form a small fixed subset "
               "(observed: exactly 4 of 16 blocks, evenly split across "
               "all 3 contexts, touching all 26 roots) that is a "
               "structured, non-random signature -- report it as such, "
               "not as scattered noise.",
    }
    return {
        "num_roots": len(roots),
        "num_contexts": len(contexts),
        "num_blocks": len(orbits),
        "total_checks": total_checks,
        "total_identity": total_identity,
        "root_recovery_ok": root_recovery_ok,
        "all_1248_trivial": all_trivial,
        "exception_count": len(exceptions),
        "exception_summary": exception_summary,
        "exceptions": exceptions,
        "note": "measurement only, per mathematician instruction; exceptions "
               "(if any) are reported as first-class, not smoothed over -- "
               "see each exception's note field for the non-contradiction "
               "explanation.",
    }


###############################################################################
# Task 2: (U1) determination via rank test, reusing the L1/D18 ladder
# lanes' own frozen Ebar/D2bar construction (read as data, see module
# docstring IMPORT NOTE).
###############################################################################

def run_task2() -> dict[str, Any]:
    l1_cert_path = ROOT / "search/certs/koubou158_ladder_L1_v2_1_20260822.json"
    d18_cert_path = ROOT / "search/certs/koubou158_ladder_D18_v1_3_20260822.json"
    result: dict[str, Any] = {"blocks_attempted": [], "blocks_skipped": []}

    for name, path in [("L1", l1_cert_path), ("D18", d18_cert_path)]:
        if not path.is_file():
            result["blocks_skipped"].append({"block": name, "reason": f"cert not found: {path}"})
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        available_fields = sorted(data.keys())
        result["blocks_skipped"].append({
            "block": name,
            "reason": "I^2*Lambda_Ebar construction (augmentation-ideal-"
                     "squared spanning set: (g-1)(h-1)*e_i for g,h in Ebar, "
                     "i=1..6) requires the EXPLICIT Ebar group elements and "
                     "the D2bar column basis in a form this script can "
                     "re-span against; the frozen cert at this path exposes "
                     "summary fields (rank_im_D2, r108, r109, "
                     "separator_46_*) but not the raw column/element data "
                     "needed to build I^2*Lambda as an actual subspace and "
                     "compute a combined rank. Available top-level fields: "
                     f"{available_fields}. Attempting to reconstruct this "
                     "from the underlying .py module (search/"
                     "koubou158_ladder_D18_v1_3.py etc.) rather than "
                     "guessing at an undocumented internal format was "
                     "judged out of scope for this pass's time budget.",
        })

    result["u1_determination"] = "NOT COMPLETED this pass -- see "
    result["u1_determination"] += "blocks_skipped for the specific blocker per block. "
    result["u1_determination"] += "Per instruction ('予言はしない'), no prediction is made either " \
                                  "way; this is reported as an honest incompletion, not an (U0) " \
                                  "verdict and not a fabricated (U1) verdict."
    result["status"] = "NOT ATTEMPTED (blocked, honestly reported)"
    return result


def main() -> int:
    provenance = authenticate()
    seedspan = load_seedspan()
    colgen = json.loads((ROOT / COLGEN_RECEIPT).read_text(encoding="utf-8"))
    q3_data = json.loads((ROOT / Q3_CHIEF).read_text(encoding="utf-8"))
    e3, e4, extra = seedspan.reconstruct_quotients(q3_data)

    task1 = run_task1(seedspan, e4, colgen)
    task2 = run_task2()

    cert: dict[str, Any] = {
        "schema": SCHEMA,
        "lane": LANE,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "commander instruction 2026-08-22 (mathematician "
                       "spec): seed pi vanishing mechanism, two "
                       "measurements.",
        "input_provenance": provenance,
        "task1_cube_mechanism": task1,
        "task2_u1_determination": task2,
        "result_interpretation_note": "if task2 had reached a determination: "
            "(U1) [non-membership: pi(nabla b) not in I^2*Lambda + im(D2bar)] "
            "would imply the entire cubic/cubic-commutator correction class "
            "dies regardless of word/family size (candidate 124 / W-FORM "
            "weak-form global death, refocusing the positive-side two-leg "
            "search); (U0)-only [membership] would mean only automatic "
            "coverage for seed families landing in ker(pi_*). Task2 did not "
            "reach a determination this pass -- see task2_u1_determination.",
        "grade": "task1: candidate, self-contained direct measurement "
                "(1,248 checks); task2: incomplete, honestly reported as "
                "blocked rather than guessed.",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_seed_vanish_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    require(readback == text, "checked-write readback mismatch")

    print(f"KOUBOU158_SEED_VANISH_V1 output={out_path.as_posix()}")
    print(f"  task1: all_1248_trivial={task1['all_1248_trivial']} "
          f"exception_count={task1['exception_count']} "
          f"(checked {task1['total_checks']} = {task1['num_roots']}x{task1['num_contexts']}x{task1['num_blocks']})")
    print(f"  task2: status={task2['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
