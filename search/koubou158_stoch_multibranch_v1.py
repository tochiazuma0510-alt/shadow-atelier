"""koubou158_stoch_multibranch_v1.py

Lane koubou158-stoch-v0, multi-branch campaign runner (commander
instruction 2026-08-21, task 2): branch sweep (docs/notes/
branch_sweep_design_v1.md, lane koubou160-bsweep-v1) is running in
parallel and will eventually emit a sweep cert listing which of the 162
(roof_row_index, correction_index) branches are ALIVE-L1 (survive the L1
non-membership test -- see that design's section 3.3 outcome table). This
module is the RUNNER that will fire a koubou158_stoch_walk_v1 campaign for
each survivor branch, in sequence or in parallel, the moment that list
exists -- so nothing has to be designed under time pressure when the sweep
lands.

SCOPE (commander instruction, explicit): "walk 本体は無変更・実走はまだ
しない -- ランナーの合成 self-test まで". This module:
  - does NOT modify search/koubou158_stoch_walk_v1.py (imported as-is);
  - does NOT run against any real branch/receipt data;
  - is self-tested ONLY against a hand-built SYNTHETIC sweep-cert fixture
    (see _synthetic_sweep_cert below), not the real branch-sweep output
    (which has not landed -- docs/notes/branch_sweep_design_v1.md section 4
    P0-P6 is still in progress per search/koubou158_sweep_v1.py, whose
    current cert, search/certs/koubou158_sweep_P0P1_v1_20260821.json,
    explicitly makes "NO branch-liveness (NM/DEAD/ALIVE) claim" yet).

SWEEP CERT SCHEMA -- PROVISIONAL, NOT YET CONFIRMED
------------------------------------------------------
The branch-sweep design's OUT spec (section 4) promises, per branch: "
(roof_row_index, correction_index), 前件ゲート結果, target ごとの (r108,
r109, NM), STACKED の verdict, DEAD なら分離子, ..." and a state in
{DEAD, ALIVE-L1, STACKED-DEAD, EXCLUDED} (section 3.3), but the exact JSON
key names for the eventual survivor-list cert have not been fixed (the
current sweep cert, P0-P1 phase, has no branches/state array at all yet).
This module's reader (load_survivor_branches) is therefore DELIBERATELY
schema-tolerant: the branches array key, the per-branch state key, and the
"alive" state value are all CALLER-SUPPLIED parameters with documented
defaults (branches_field="branches", state_field="state",
alive_value="ALIVE-L1", id_fields=("roof_row_index","correction_index")) --
easy to override once the real schema is confirmed without touching the
runner logic itself.

DETERMINISM ACROSS SEQUENTIAL/PARALLEL EXECUTION
----------------------------------------------------
Each branch's walk (search/koubou158_stoch_walk_v1.run_campaign_walk) is
fully self-contained and deterministic given its own
(checkpoint_sha, family_id, trial_index) seed triple (see that module's
seed-discipline note) -- nothing about one branch's walk reads or depends
on another branch's state. Consequently running branches sequentially or
via a thread pool must produce byte-identical per-branch results; only the
WALL-CLOCK ORDER of completion can differ, never the content. This
module's self-test asserts exactly that: sequential and parallel runs over
the same synthetic sweep cert produce identical per-branch verdicts/final
scores/state hashes, and the summary is built from a canonically sorted
(by branch_id) list so the aggregate cert itself is also order-independent.

T-CHEAP NOTE (commander instruction, deferred): once the sweep's Ebar
(small quotient) data format is confirmed, a cheap per-move score mode can
be wired into search/koubou158_stoch_score_v1.py / koubou158_stoch_walk_v1.py
separately; this runner does not depend on that and is unaffected by when
it lands.
"""
from __future__ import annotations

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))

from koubou158_stoch_score_v1 import F3Vector  # noqa: E402  (sibling base-infra module)
from koubou158_stoch_walk_v1 import State, run_campaign_walk  # noqa: E402


###############################################################################
# Survivor-list reader (schema-tolerant, see module docstring).
###############################################################################


def load_survivor_branches(
    sweep_cert: dict[str, Any],
    branches_field: str = "branches",
    state_field: str = "state",
    alive_value: str = "ALIVE-L1",
    id_fields: tuple[str, ...] = ("roof_row_index", "correction_index"),
) -> list[dict[str, Any]]:
    """Extract the ALIVE-L1 branch records from a sweep cert dict. Returns
    the raw per-branch dicts (including their id_fields and any other
    payload the sweep cert carries) for branches whose state_field equals
    alive_value. Raises if branches_field is absent -- fail-closed rather
    than silently returning an empty list, since an empty list is
    ambiguous between "no survivors" and "wrong field name" (the latter
    being a real risk given the schema is provisional).
    """
    if branches_field not in sweep_cert:
        raise KeyError(
            f"load_survivor_branches: sweep cert has no '{branches_field}' field "
            f"-- schema mismatch (provisional schema, see module docstring); "
            f"available top-level keys: {sorted(sweep_cert.keys())}")
    branches = sweep_cert[branches_field]
    survivors = []
    for row in branches:
        if state_field not in row:
            raise KeyError(f"load_survivor_branches: branch row missing '{state_field}': {row}")
        if row[state_field] == alive_value:
            for id_field in id_fields:
                if id_field not in row:
                    raise KeyError(f"load_survivor_branches: ALIVE branch row missing "
                                  f"id field '{id_field}': {row}")
            survivors.append(row)
    return survivors


def branch_id_string(row: dict[str, Any], id_fields: tuple[str, ...]) -> str:
    return "-".join(f"{f}={row[f]}" for f in id_fields)


###############################################################################
# Branch campaign job spec (branch-parameterized, per
# koubou158_stoch_score_v1.py / koubou158_stoch_walk_v1.py's own
# branch-parameterization -- nothing here hardcodes any real branch data).
###############################################################################


@dataclass
class BranchJob:
    branch_id: str
    target: F3Vector
    seed_gradients: list[F3Vector]
    pool: dict[Any, list[F3Vector]]
    pool_ids: list[Any]
    initial_state: State
    family_id: str
    trial_index: int
    n_steps: int
    g_cap: int
    t0: float = 1.0
    cooling_rate: float = 0.995


def run_one_branch(job: BranchJob, checkpoint_sha: str, lane_id: str) -> dict[str, Any]:
    result = run_campaign_walk(
        checkpoint_sha, job.family_id, job.trial_index, job.initial_state,
        job.target, job.seed_gradients, job.pool, job.pool_ids,
        n_steps=job.n_steps, g_cap=job.g_cap, t0=job.t0, cooling_rate=job.cooling_rate,
        lane_id=lane_id,
    )
    result["branch_id"] = job.branch_id
    return result


def run_multibranch(
    jobs: list[BranchJob], checkpoint_sha: str, mode: str = "sequential",
    max_workers: int | None = None, lane_id: str = "koubou159-sws-v1",
) -> dict[str, Any]:
    if mode not in ("sequential", "parallel"):
        raise ValueError(f"run_multibranch: unknown mode {mode!r}")

    if mode == "sequential":
        results = [run_one_branch(job, checkpoint_sha, lane_id) for job in jobs]
    else:
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            futures = [pool.submit(run_one_branch, job, checkpoint_sha, lane_id) for job in jobs]
            results = [f.result() for f in futures]

    # Canonical order: by branch_id, so the aggregate is independent of
    # completion order under either mode (see module docstring).
    results.sort(key=lambda r: r["branch_id"])

    verdict_counts: dict[str, int] = {}
    for r in results:
        verdict_counts[r["verdict"]] = verdict_counts.get(r["verdict"], 0) + 1

    return {
        "mode": mode,
        "branch_count": len(jobs),
        "verdict_counts": verdict_counts,
        "results": results,
    }


###############################################################################
# Self-test: SYNTHETIC sweep cert + SYNTHETIC branch data only (per
# commander instruction, this module does not touch any real branch).
###############################################################################


def _synthetic_branch_data(seed_count: int, relator_count: int, pool_size: int,
                           planted_x: dict[int, int], planted_g_ids: list[int],
                           salt: int) -> tuple[F3Vector, list[F3Vector], dict[int, list[F3Vector]], list[int]]:
    """Deterministic synthetic branch, salted by branch index so different
    branches in the fixture have distinct (but each individually solvable)
    target vectors -- mirrors koubou158_stoch_walk_v1.py's own self-test
    construction, extended with a salt so branches don't collide."""
    from koubou158_stoch_score_v1 import add_term

    seed_gradients = []
    for j in range(seed_count):
        vec: F3Vector = {}
        for m in range(3):
            add_term(vec, ("seed", salt, j, m), 1 + ((j + m + salt) % 2))
        seed_gradients.append(vec)

    base_columns = []
    for k in range(relator_count):
        vec: F3Vector = {}
        for m in range(2):
            add_term(vec, ("rel", salt, k, m), 1 + ((k + m + salt) % 2))
        base_columns.append(vec)

    pool_ids = list(range(pool_size))
    pool = {g_id: [{(key, g_id): coeff for key, coeff in col.items()} for col in base_columns]
           for g_id in pool_ids}

    target: F3Vector = {}
    for j, coeff in planted_x.items():
        for key, c in seed_gradients[j].items():
            add_term(target, key, coeff * c)
    for g_id in planted_g_ids:
        for col in pool[g_id]:
            for key, c in col.items():
                add_term(target, key, c)

    return target, seed_gradients, pool, pool_ids


def _synthetic_sweep_cert(n_dead: int, n_alive: int) -> dict[str, Any]:
    """A hand-built fixture in the PROVISIONAL sweep-cert shape (module
    docstring). Branch ids are (roof_row_index, correction_index) pairs
    drawn from the design's own 6x27=162 universe, just not exhaustively."""
    branches = []
    idx = 0
    for i in range(n_dead):
        branches.append({"roof_row_index": 1, "correction_index": i + 1,
                         "state": "DEAD", "separator": f"synthetic-separator-{i}"})
        idx += 1
    for i in range(n_alive):
        branches.append({"roof_row_index": 2, "correction_index": i + 1,
                         "state": "ALIVE-L1"})
        idx += 1
    return {
        "schema": "shadow-atelier/koubou158-sweep-SYNTHETIC-FIXTURE/v1",
        "note": "SYNTHETIC self-test fixture for koubou158_stoch_multibranch_v1.py; "
                "NOT a real branch-sweep output (see module docstring).",
        "branches": branches,
    }


def main(argv: list[str] | None = None) -> int:
    sweep_cert = _synthetic_sweep_cert(n_dead=2, n_alive=3)
    survivors = load_survivor_branches(sweep_cert)
    if len(survivors) != 3:
        raise RuntimeError(f"self-test: expected 3 ALIVE-L1 survivors, got {len(survivors)}")

    checkpoint_sha = "synthetic-selftest-multibranch-v1"
    jobs: list[BranchJob] = []
    for salt, row in enumerate(survivors, start=1):
        bid = branch_id_string(row, ("roof_row_index", "correction_index"))
        target, seed_gradients, pool, pool_ids = _synthetic_branch_data(
            seed_count=5, relator_count=2, pool_size=6,
            planted_x={0: 1, 1: 2}, planted_g_ids=[2], salt=salt)
        jobs.append(BranchJob(
            branch_id=bid, target=target, seed_gradients=seed_gradients,
            pool=pool, pool_ids=pool_ids, initial_state={"x": {}, "G": []},
            family_id=f"synthetic-branch-{bid}", trial_index=1,
            n_steps=200, g_cap=len(pool_ids), t0=2.0, cooling_rate=0.99,
        ))

    seq = run_multibranch(jobs, checkpoint_sha, mode="sequential")
    par = run_multibranch(jobs, checkpoint_sha, mode="parallel", max_workers=3)

    all_hit = all(r["verdict"] == "WITNESS_FOUND_PROVISIONAL" for r in seq["results"])
    if not all_hit:
        raise RuntimeError(f"self-test: all 3 planted-solvable branches must hit score 0, "
                          f"got verdicts={[r['verdict'] for r in seq['results']]}")

    seq_by_id = {r["branch_id"]: r for r in seq["results"]}
    par_by_id = {r["branch_id"]: r for r in par["results"]}
    mismatches = []
    for bid in seq_by_id:
        s, p = seq_by_id[bid], par_by_id[bid]
        if (s["verdict"], s["final_score"], s["final_state_sha256"]) != \
           (p["verdict"], p["final_score"], p["final_state_sha256"]):
            mismatches.append(bid)
    if mismatches:
        raise RuntimeError(f"self-test: sequential vs parallel results must be byte-identical "
                          f"per branch, mismatched branch_ids={mismatches}")

    # Non-survivor (DEAD) branches must never generate a job / never run.
    dead_ids = {branch_id_string(row, ("roof_row_index", "correction_index"))
               for row in sweep_cert["branches"] if row["state"] == "DEAD"}
    ran_ids = {j.branch_id for j in jobs}
    if dead_ids & ran_ids:
        raise RuntimeError(f"self-test: DEAD branches must never be scheduled, "
                          f"found overlap={dead_ids & ran_ids}")

    all_pass = all_hit and not mismatches and not (dead_ids & ran_ids)

    cert: dict[str, Any] = {
        "schema": "koubou158-stoch-multibranch-selftest/v1",
        "lane": "koubou158-stoch-v0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/branch_sweep_design_v1.md section 3.3/4 "
                       "(ALIVE-L1 branch state, per-branch OUT fields) -- "
                       "runner orchestration only, see module docstring for "
                       "why the sweep-cert schema consumed here is provisional",
        "status_note": "RUNNER SELF-TEST ONLY. Per commander instruction, the "
                       "live multi-branch campaign does not run yet -- the "
                       "real branch-sweep output (search/koubou158_sweep_v1.py, "
                       "lane koubou160-bsweep-v1) has not landed an ALIVE-L1 "
                       "list (its current cert, koubou158_sweep_P0P1_v1, "
                       "explicitly makes no branch-liveness claim). This cert "
                       "uses a hand-built synthetic sweep-cert fixture and "
                       "hand-built synthetic branch F3 vectors, matching the "
                       "pattern already used in koubou158_stoch_walk_v1.py's "
                       "own self-test.",
        "schema_tolerance_note": "load_survivor_branches's branches_field/"
                                "state_field/alive_value/id_fields are all "
                                "override-able parameters; defaults chosen "
                                "to match the design doc's own vocabulary "
                                "(section 3.3 state names, section 4 id "
                                "fields) but not yet confirmed against a "
                                "real cert.",
        "walk_module_unmodified": "search/koubou158_stoch_walk_v1.py is "
                                 "imported and called as-is; this module "
                                 "adds no changes to it (commander "
                                 "instruction: 'walk 本体は無変更')",
        "sweep_cert_fixture": sweep_cert,
        "survivor_count": len(survivors),
        "dead_branch_count": len(sweep_cert["branches"]) - len(survivors),
        "self_tests": {
            "only_alive_branches_scheduled": {
                "pass": not (dead_ids & ran_ids),
                "dead_branch_ids": sorted(dead_ids),
                "scheduled_branch_ids": sorted(ran_ids),
            },
            "all_survivor_branches_hit_planted_solution": {
                "pass": all_hit,
                "verdicts": {r["branch_id"]: r["verdict"] for r in seq["results"]},
            },
            "sequential_vs_parallel_identical": {
                "pass": not mismatches,
                "mismatched_branch_ids": mismatches,
                "sequential_verdict_counts": seq["verdict_counts"],
                "parallel_verdict_counts": par["verdict_counts"],
            },
        },
        "sequential_run": {
            "mode": seq["mode"], "branch_count": seq["branch_count"],
            "verdict_counts": seq["verdict_counts"],
            "per_branch": [{"branch_id": r["branch_id"], "verdict": r["verdict"],
                           "final_score": r["final_score"], "stop_step": r["stop_step"]}
                          for r in seq["results"]],
        },
        "parallel_run": {
            "mode": par["mode"], "branch_count": par["branch_count"],
            "verdict_counts": par["verdict_counts"],
            "per_branch": [{"branch_id": r["branch_id"], "verdict": r["verdict"],
                           "final_score": r["final_score"], "stop_step": r["stop_step"]}
                          for r in par["results"]],
        },
        "all_self_tests_pass": all_pass,
        "grade": "candidate; runner orchestration infrastructure only, not "
                "run against any real branch-sweep output, not "
                "falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_stoch_multibranch_selftest_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    if readback != text:
        raise RuntimeError("checked-write readback mismatch")

    print(f"KOUBOU158_STOCH_MULTIBRANCH_V1 self_test={'PASS' if all_pass else 'FAIL'} "
          f"output={out_path.as_posix()}")
    print(f"  survivors={len(survivors)} dead={len(sweep_cert['branches']) - len(survivors)}")
    print(f"  sequential_verdicts={seq['verdict_counts']} parallel_verdicts={par['verdict_counts']}")
    print(f"  sequential_vs_parallel_identical={not mismatches}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
