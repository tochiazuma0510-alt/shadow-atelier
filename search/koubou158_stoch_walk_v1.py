"""koubou158_stoch_walk_v1.py

Lane koubou158-stoch-v0, walk body (commander instruction 2026-08-21:
"山登り本体の実装と初回ローカル campaign に進め" -- then, mid-task,
"初回 campaign の実走を一時停止... 山登り本体の実装... と評価系の枝パラ
メータ化までは進めてよい"). This module implements ONLY the walk body
(move set, acceptance rule, temperature, stopping conditions) per
docs/notes/stochastic_witness_search_design_v1.md section 4. It does NOT
run against any real branch/receipt data -- the live campaign against the
157en target6 branch is PAUSED pending the mathematician's branch-sweep
result (L1 flagged that branch as a likely-dead non-member candidate).
The self-test below uses purely SYNTHETIC F3 vectors.

STATE (design section 4)
    状態 = (x in Xbar,  G subseteq translate 候補プール)
Realized here as:
    state["x"]: dict[int, int]  -- sparse, {seed_index (0-based): coeff in {1,2}}
    state["G"]: list[Any]       -- ordered list of pool ids currently selected
    (order matters only for build_echelon_basis's deterministic pivoting in
    search/koubou158_stoch_score_v1.py; it carries no other meaning)

MOVE SET (design section 4, M1-M4)
    M1  x の 1 座標を +-1 変更(Xbar のアフィン部分空間内に留める射影つき)
        -- Xbar projection is a caller-supplied hook (project_x); default
        None = no projection, since no quotient-constraint set is wired in
        yet (commander instruction: proceed with it left None).
    M2  G から 1 translate を除き、族から 1 つ引いて入れる(交換)
    M3  G に 1 translate を追加(サイズ上限まで)
    M4  F0 trail の再計算(x が変わると z が変わり trail も変わる) --
        caller-supplied hook (recompute_trail); default None = no-op.
        NOT IMPLEMENTED: the P4 semidirect-product rewriter (design
        section 1.1, lemma SWS-1) that would make this hook meaningful is
        a separate, substantial deliverable out of scope for this walk-
        body task; recorded here as an explicit hook so it can be wired
        in later without another interface change.

ACCEPTANCE RULE (design section 4)
    "山登り + 焼きなまし(T-cheap スコア)。温度は幾何冷却、再開はランダム
    リスタート。" Realized as Metropolis-style simulated annealing MINIMIZING
    the score from search/koubou158_stoch_score_v1.py (score==0 is the
    target; lower is better, unlike a 0..1 maximized fraction):
        accept unconditionally if new_score <= current_score
        else accept with probability exp(-(new_score-current_score)/T)
    where T follows geometric cooling: T_step = T0 * cooling_rate**step.
    T-CHEAP NOTE: as documented in koubou158_stoch_score_v1.py, no small-
    quotient T-cheap mode exists yet (ladder Ebar data not landed), so the
    score used both for the inner-loop acceptance test and for the S-hit
    stopping check is the SAME T-exact-equivalent reduction. The design's
    "T-cheap accepts, then T-exact re-verifies before calling it a hit" two-
    stage structure therefore collapses to one stage here; this is flagged
    in the stop result as t_cheap_available: False.

SEED DISCIPLINE (design section 4)
    "seed = SHA-256(157en_checkpoint_sha || 'koubou159-sws-v1' ||
    family_id || trial_index)" -- generalized here to an arbitrary
    checkpoint_sha (branch-parameterized, per commander instruction: not
    hardcoded to the 157en receipt) via derive_walk_seed().

STOPPING CONDITIONS (design section 4)
    S-hit     score == 0 -> verdict WITNESS_FOUND_PROVISIONAL. This module
              does NOT perform design section 4.1's exact/group-level
              verification (out of scope here); the result is flagged
              "needs_exact_verification": True and must not be reported as
              a proof by itself.
    S-budget  step budget exhausted without a hit -> verdict
              BUDGET_EXHAUSTED_UNKNOWN. No negative claim is made (per the
              design's claim boundary, section 0).
    S-moot    caller-supplied moot_check() returns True (e.g. the ladder
              reports Xbar == empty) -> verdict MOOT. Checked once per
              step; default moot_check=None (never moot, since the ladder
              hasn't landed for this task).
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable, Hashable

ROOT = Path(__file__).resolve().parents[1]

from koubou158_stoch_rng_v1 import DeterministicRng  # sibling base-infra module (item 2)
from koubou158_stoch_score_v1 import F3Vector, add_term, evaluate_branch

State = dict[str, Any]


###############################################################################
# Seed discipline (design section 4, generalized/branch-parameterized).
###############################################################################


def derive_walk_seed(checkpoint_sha: str, family_id: str, trial_index: int,
                     lane_id: str = "koubou159-sws-v1") -> bytes:
    payload = (checkpoint_sha.encode("ascii") + b"||" + lane_id.encode("ascii") +
              b"||" + family_id.encode("ascii") + b"||" + str(trial_index).encode("ascii"))
    return hashlib.sha256(payload).digest()


def make_walk_rng(checkpoint_sha: str, family_id: str, trial_index: int,
                  lane_id: str = "koubou159-sws-v1") -> DeterministicRng:
    return DeterministicRng(derive_walk_seed(checkpoint_sha, family_id, trial_index, lane_id))


###############################################################################
# State canonicalization / hashing (for the replay log, same convention as
# search/koubou158_stoch_rng_v1.py's state_sha256).
###############################################################################


def canonical_state_bytes(state: State) -> bytes:
    x_rows = sorted((int(j), int(c)) for j, c in state["x"].items() if c)
    g_rows = [repr(g) for g in state["G"]]
    payload = {"x": x_rows, "G": g_rows}
    return json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")


def state_sha256(state: State) -> str:
    return hashlib.sha256(canonical_state_bytes(state)).hexdigest()


###############################################################################
# Move set M1-M4.
###############################################################################


def apply_m1_x_coeff_change(state: State, seed_index: int, new_coefficient: int,
                            project_x: Callable[[dict[int, int]], dict[int, int]] | None) -> State:
    new_coefficient = int(new_coefficient) % 3
    new_x = dict(state["x"])
    if new_coefficient == 0:
        new_x.pop(seed_index, None)
    else:
        new_x[seed_index] = new_coefficient
    if project_x is not None:
        new_x = project_x(new_x)
    return {"x": new_x, "G": list(state["G"])}


def apply_m2_swap(state: State, remove_position: int, add_id: Any) -> State:
    new_g = list(state["G"])
    if not (0 <= remove_position < len(new_g)):
        raise ValueError("m2 swap: remove_position out of range")
    new_g[remove_position] = add_id
    return {"x": dict(state["x"]), "G": new_g}


def apply_m3_add(state: State, add_id: Any, g_cap: int) -> State:
    if len(state["G"]) >= g_cap:
        raise ValueError("m3 add: G at size cap")
    new_g = list(state["G"]) + [add_id]
    return {"x": dict(state["x"]), "G": new_g}


def apply_m4_recompute_trail(state: State,
                             recompute_trail: Callable[[State], State] | None) -> State:
    if recompute_trail is None:
        return {"x": dict(state["x"]), "G": list(state["G"])}
    return recompute_trail(state)


###############################################################################
# Proposal + acceptance.
###############################################################################


def propose_move(rng: DeterministicRng, state: State, seed_count: int,
                 pool_ids: list[Any], g_cap: int) -> dict[str, Any]:
    """Choose one of M1/M2/M3 (M4 is applied automatically after any M1,
    per the design note; it is not itself a chosen move). M2 requires
    |G| >= 1 and an available pool id not already in G; M3 requires
    |G| < g_cap and an available pool id not already in G.
    """
    available_ids = [pid for pid in pool_ids if pid not in state["G"]]
    kinds = ["m1"]
    if state["G"] and available_ids:
        kinds.append("m2")
    if len(state["G"]) < g_cap and available_ids:
        kinds.append("m3")
    kind = rng.choice(kinds)
    if kind == "m1":
        seed_index = rng.randbelow(seed_count)
        current = int(state["x"].get(seed_index, 0)) % 3
        candidates = [c for c in (0, 1, 2) if c != current]
        new_coefficient = rng.choice(candidates)
        return {"kind": "m1", "params": {"seed_index": seed_index,
                                         "old_coefficient": current,
                                         "new_coefficient": new_coefficient}}
    if kind == "m2":
        remove_position = rng.randbelow(len(state["G"]))
        add_id = rng.choice(available_ids)
        return {"kind": "m2", "params": {"remove_position": remove_position,
                                         "removed_id": state["G"][remove_position],
                                         "add_id": add_id}}
    add_id = rng.choice(available_ids)
    return {"kind": "m3", "params": {"add_id": add_id}}


def apply_move(state: State, move: dict[str, Any], g_cap: int,
               project_x: Callable[[dict[int, int]], dict[int, int]] | None,
               recompute_trail: Callable[[State], State] | None) -> State:
    kind = move["kind"]
    params = move["params"]
    if kind == "m1":
        new_state = apply_m1_x_coeff_change(state, params["seed_index"],
                                            params["new_coefficient"], project_x)
        return apply_m4_recompute_trail(new_state, recompute_trail)
    if kind == "m2":
        return apply_m2_swap(state, params["remove_position"], params["add_id"])
    if kind == "m3":
        return apply_m3_add(state, params["add_id"], g_cap)
    raise ValueError(f"unknown move kind: {kind}")


def temperature(step: int, t0: float, cooling_rate: float) -> float:
    return t0 * (cooling_rate ** step)


def metropolis_accept(rng: DeterministicRng, current_score: int, new_score: int,
                      t: float) -> bool:
    if new_score <= current_score:
        return True
    if t <= 0:
        return False
    delta = new_score - current_score
    probability = math.exp(-delta / t)
    draw = rng.random_float()
    return draw < probability


###############################################################################
# Score evaluation glue (branch-parameterized: target/seed_gradients/pool
# are all supplied by the caller -- see module docstring).
###############################################################################


def state_columns(state: State, pool: dict[Any, list[F3Vector]]) -> list[F3Vector]:
    columns: list[F3Vector] = []
    for g_id in state["G"]:
        columns.extend(pool[g_id])
    return columns


def state_score(state: State, target: F3Vector, seed_gradients: list[F3Vector],
                pool: dict[Any, list[F3Vector]]) -> dict[str, Any]:
    columns = state_columns(state, pool)
    return evaluate_branch(target, seed_gradients, state["x"], columns)


###############################################################################
# Full walk with acceptance, temperature, and stopping conditions.
###############################################################################


def run_campaign_walk(
    checkpoint_sha: str, family_id: str, trial_index: int,
    initial_state: State, target: F3Vector, seed_gradients: list[F3Vector],
    pool: dict[Any, list[F3Vector]], pool_ids: list[Any],
    n_steps: int, g_cap: int,
    t0: float = 1.0, cooling_rate: float = 0.995,
    project_x: Callable[[dict[int, int]], dict[int, int]] | None = None,
    recompute_trail: Callable[[State], State] | None = None,
    moot_check: Callable[[], bool] | None = None,
    lane_id: str = "koubou159-sws-v1",
) -> dict[str, Any]:
    rng = make_walk_rng(checkpoint_sha, family_id, trial_index, lane_id)
    seed_count = len(seed_gradients)
    state = {"x": dict(initial_state["x"]), "G": list(initial_state["G"])}
    current_eval = state_score(state, target, seed_gradients, pool)
    current_score = current_eval["score"]
    log: list[dict[str, Any]] = []
    verdict = None
    hit_state = None
    hit_eval = None
    stop_step = None

    for step in range(1, n_steps + 1):
        if moot_check is not None and moot_check():
            verdict = "MOOT"
            stop_step = step
            break
        before_hash = state_sha256(state)
        move = propose_move(rng, state, seed_count, pool_ids, g_cap)
        proposed_state = apply_move(state, move, g_cap, project_x, recompute_trail)
        proposed_eval = state_score(proposed_state, target, seed_gradients, pool)
        proposed_score = proposed_eval["score"]
        t = temperature(step, t0, cooling_rate)
        accepted = metropolis_accept(rng, current_score, proposed_score, t)
        row = {
            "step": step,
            "kind": move["kind"],
            "params": move["params"],
            "temperature": t,
            "state_sha256_before": before_hash,
            "current_score_before": current_score,
            "proposed_score": proposed_score,
            "accepted": accepted,
        }
        if accepted:
            state = proposed_state
            current_score = proposed_score
            current_eval = proposed_eval
        row["state_sha256_after"] = state_sha256(state)
        row["current_score_after"] = current_score
        log.append(row)
        if current_score == 0:
            verdict = "WITNESS_FOUND_PROVISIONAL"
            hit_state = {"x": dict(state["x"]), "G": list(state["G"])}
            hit_eval = current_eval
            stop_step = step
            break

    if verdict is None:
        verdict = "BUDGET_EXHAUSTED_UNKNOWN"
        stop_step = len(log)

    return {
        "checkpoint_sha": checkpoint_sha,
        "family_id": family_id,
        "trial_index": trial_index,
        "lane_id": lane_id,
        "seed_sha256": derive_walk_seed(checkpoint_sha, family_id, trial_index, lane_id).hex(),
        "requested_steps": n_steps,
        "executed_steps": len(log),
        "stop_step": stop_step,
        "verdict": verdict,
        "final_state": state,
        "final_state_sha256": state_sha256(state),
        "final_score": current_score,
        "hit_state": hit_state,
        "hit_needs_exact_verification": verdict == "WITNESS_FOUND_PROVISIONAL",
        "t_cheap_available": False,
        "log": log,
    }


def replay_and_verify_walk(
    checkpoint_sha: str, family_id: str, trial_index: int,
    initial_state: State, target: F3Vector, seed_gradients: list[F3Vector],
    pool: dict[Any, list[F3Vector]], pool_ids: list[Any],
    g_cap: int, t0: float, cooling_rate: float,
    recorded_log: list[dict[str, Any]],
    project_x: Callable[[dict[int, int]], dict[int, int]] | None = None,
    recompute_trail: Callable[[State], State] | None = None,
    lane_id: str = "koubou159-sws-v1",
) -> dict[str, Any]:
    """Independently re-derive the RNG from (checkpoint_sha, family_id,
    trial_index) and re-propose/re-evaluate/re-accept every logged step
    from scratch, comparing the proposed move, the acceptance decision, and
    the resulting state hash against recorded_log at each step.
    """
    rng = make_walk_rng(checkpoint_sha, family_id, trial_index, lane_id)
    seed_count = len(seed_gradients)
    state = {"x": dict(initial_state["x"]), "G": list(initial_state["G"])}
    current_eval = state_score(state, target, seed_gradients, pool)
    current_score = current_eval["score"]
    mismatches: list[dict[str, Any]] = []
    for row in recorded_log:
        move = propose_move(rng, state, seed_count, pool_ids, g_cap)
        proposed_state = apply_move(state, move, g_cap, project_x, recompute_trail)
        proposed_eval = state_score(proposed_state, target, seed_gradients, pool)
        proposed_score = proposed_eval["score"]
        t = temperature(row["step"], t0, cooling_rate)
        accepted = metropolis_accept(rng, current_score, proposed_score, t)
        move_matches = (move["kind"] == row["kind"] and move["params"] == row["params"])
        accept_matches = (accepted == row["accepted"])
        if accepted:
            state = proposed_state
            current_score = proposed_score
            current_eval = proposed_eval
        after_hash = state_sha256(state)
        hash_matches = (after_hash == row["state_sha256_after"])
        if not (move_matches and accept_matches and hash_matches):
            mismatches.append({
                "step": row["step"], "move_matches": move_matches,
                "accept_matches": accept_matches, "hash_matches": hash_matches,
                "recomputed_kind": move["kind"], "recomputed_accepted": accepted,
                "recomputed_state_sha256_after": after_hash,
            })
    return {
        "steps_checked": len(recorded_log),
        "all_steps_reproduced": len(mismatches) == 0,
        "mismatches": mismatches,
        "final_state_sha256": state_sha256(state),
    }


###############################################################################
# Self-test: SYNTHETIC branch only (per commander pause instruction, this
# module does NOT touch the real 157en/target6 receipt or any other real
# branch -- see module docstring). Two cases are calibrated: (1) a "hit"
# branch, where a solution is planted inside the reachable search space and
# the walk must find score==0 within budget; (2) a "miss" branch, where the
# target has support the pool/seeds can never reach, so the walk must
# exhaust its budget and report BUDGET_EXHAUSTED_UNKNOWN (no negative
# claim). Both cases also get a full replay-and-verify pass.
###############################################################################


def _translate_columns(base_columns: list[F3Vector], g_id: int) -> list[F3Vector]:
    """Synthetic stand-in for 'g . grad(r_k)' (design section 3.1/3.2):
    since this self-test has no real E4 group action, a translate is
    modeled as a deterministic re-keying of each base relator-gradient
    column by g_id (injective in g_id, so distinct translates give
    distinct, non-colliding synthetic columns -- enough to exercise the
    walk/score machinery honestly without claiming any group theory)."""
    out = []
    for col in base_columns:
        out.append({(key, g_id): coeff for key, coeff in col.items()})
    return out


def _build_synthetic_branch(seed_count: int, relator_count: int, pool_size: int,
                            planted_x: dict[int, int], planted_g_ids: list[int],
                            planted_coeffs: list[dict[Hashable, int]]) \
        -> tuple[F3Vector, list[F3Vector], dict[int, list[F3Vector]], list[int]]:
    # Seed gradients: seed j touches keys ("seed", j, m) for a few m, fixed
    # pattern (deterministic, hand-written -- not randomly generated).
    seed_gradients = []
    for j in range(seed_count):
        vec: F3Vector = {}
        for m in range(3):
            add_term(vec, ("seed", j, m), 1 + ((j + m) % 2))
        seed_gradients.append(vec)

    # Base relator gradients (g = identity, i.e. g_id = -1 reserved as the
    # "untranslated" base, not part of the pool).
    base_columns = []
    for k in range(relator_count):
        vec: F3Vector = {}
        for m in range(2):
            add_term(vec, ("rel", k, m), 1 + ((k + m) % 2))
        base_columns.append(vec)

    pool_ids = list(range(pool_size))
    pool = {g_id: _translate_columns(base_columns, g_id) for g_id in pool_ids}

    # Plant a target that is exactly reachable: target = sum x*_j seed_j +
    # sum over planted G of the given per-column coefficients.
    target: F3Vector = {}
    for j, coeff in planted_x.items():
        for key, c in seed_gradients[j].items():
            add_term(target, key, coeff * c)
    for g_id, coeffs in zip(planted_g_ids, planted_coeffs):
        for col, per_col_coeff in zip(pool[g_id], coeffs.get("per_column", [1] * relator_count)):
            for key, c in col.items():
                add_term(target, key, per_col_coeff * c)

    return target, seed_gradients, pool, pool_ids


def main(argv: list[str] | None = None) -> int:
    # --- Case 1: HIT branch. Plant x*={0:1, 2:2}, G*=[3,7] with per-column
    # coefficient 1 on every relator column of each planted translate.
    seed_count, relator_count, pool_size = 6, 3, 10
    planted_x = {0: 1, 2: 2}
    planted_g_ids = [3, 7]
    planted_coeffs = [{"per_column": [1, 1, 1]}, {"per_column": [1, 1, 1]}]
    target_hit, seed_gradients, pool, pool_ids = _build_synthetic_branch(
        seed_count, relator_count, pool_size, planted_x, planted_g_ids, planted_coeffs)

    initial_state: State = {"x": {}, "G": []}
    checkpoint_sha = "synthetic-selftest-branch-v1"
    walk_hit = run_campaign_walk(
        checkpoint_sha, "F6-synthetic-selftest", 1, initial_state,
        target_hit, seed_gradients, pool, pool_ids,
        n_steps=400, g_cap=pool_size, t0=2.0, cooling_rate=0.99)

    hit_ok = walk_hit["verdict"] == "WITNESS_FOUND_PROVISIONAL" and walk_hit["final_score"] == 0
    if not hit_ok:
        raise RuntimeError(
            f"self-test: HIT branch must reach score 0 within budget, "
            f"got verdict={walk_hit['verdict']} final_score={walk_hit['final_score']}")

    replay_hit = replay_and_verify_walk(
        checkpoint_sha, "F6-synthetic-selftest", 1, initial_state,
        target_hit, seed_gradients, pool, pool_ids,
        g_cap=pool_size, t0=2.0, cooling_rate=0.99, recorded_log=walk_hit["log"])
    if not replay_hit["all_steps_reproduced"]:
        raise RuntimeError(f"self-test: HIT branch walk must be exactly replayable, "
                          f"mismatches={replay_hit['mismatches']}")

    # --- Case 2: MISS branch. Target has support on a key no seed gradient
    # or pool column ever touches ("unreachable", m=99) -- score can never
    # reach 0, so the walk must exhaust its (small) budget and report
    # BUDGET_EXHAUSTED_UNKNOWN, never a negative claim.
    target_miss = dict(target_hit)
    add_term(target_miss, ("unreachable", 0, 99), 1)
    walk_miss = run_campaign_walk(
        checkpoint_sha, "F6-synthetic-selftest", 2, initial_state,
        target_miss, seed_gradients, pool, pool_ids,
        n_steps=60, g_cap=pool_size, t0=2.0, cooling_rate=0.99)
    miss_ok = walk_miss["verdict"] == "BUDGET_EXHAUSTED_UNKNOWN"
    if not miss_ok:
        raise RuntimeError(
            f"self-test: MISS branch must report BUDGET_EXHAUSTED_UNKNOWN, "
            f"got verdict={walk_miss['verdict']}")

    replay_miss = replay_and_verify_walk(
        checkpoint_sha, "F6-synthetic-selftest", 2, initial_state,
        target_miss, seed_gradients, pool, pool_ids,
        g_cap=pool_size, t0=2.0, cooling_rate=0.99, recorded_log=walk_miss["log"])
    if not replay_miss["all_steps_reproduced"]:
        raise RuntimeError(f"self-test: MISS branch walk must be exactly replayable, "
                          f"mismatches={replay_miss['mismatches']}")

    all_pass = hit_ok and replay_hit["all_steps_reproduced"] and miss_ok and replay_miss["all_steps_reproduced"]

    cert: dict[str, Any] = {
        "schema": "koubou158-stoch-walk-selftest/v1",
        "lane": "koubou158-stoch-v0",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "spec_source": "docs/notes/stochastic_witness_search_design_v1.md section 4 "
                       "(move set M1-M4, acceptance rule, temperature, stopping "
                       "conditions S-hit/S-budget/S-moot)",
        "status_note": "WALK BODY ONLY, SYNTHETIC DATA ONLY. Per commander "
                       "instruction 2026-08-21 the live campaign against the "
                       "157en target6 branch is PAUSED (L1 flagged it a "
                       "likely-dead non-member candidate; wait for the "
                       "mathematician's branch-sweep result). This module and "
                       "cert do not read or reference that receipt at all -- "
                       "both self-test branches below are hand-constructed F3 "
                       "vectors with no group-theoretic content.",
        "score_module": "search/koubou158_stoch_score_v1.py (official design "
                        "section 3.2 score: residual support count after F3 "
                        "linear reduction, NOT the earlier fraction-based "
                        "placeholder in search/koubou158_stoch_eval_v1.py)",
        "t_cheap_status": "not implemented (ladder Ebar data not landed); "
                          "inner loop and stopping check both use the same "
                          "T-exact-equivalent reduction -- see module and "
                          "score-module docstrings",
        "branch_parameterization_note": "target, seed_gradients, pool, and "
                                        "pool_ids are all function arguments "
                                        "to run_campaign_walk/state_score; "
                                        "nothing in this module is hardcoded "
                                        "to any specific branch's beta'.",
        "self_tests": {
            "hit_branch": {
                "planted_x": {str(k): v for k, v in planted_x.items()},
                "planted_g_ids": planted_g_ids,
                "verdict": walk_hit["verdict"],
                "final_score": walk_hit["final_score"],
                "stop_step": walk_hit["stop_step"],
                "executed_steps": walk_hit["executed_steps"],
                "requested_steps": walk_hit["requested_steps"],
                "hit_state": walk_hit["hit_state"],
                "hit_needs_exact_verification": walk_hit["hit_needs_exact_verification"],
                "pass": hit_ok,
                "replay_all_steps_reproduced": replay_hit["all_steps_reproduced"],
                "replay_mismatches": replay_hit["mismatches"],
            },
            "miss_branch": {
                "verdict": walk_miss["verdict"],
                "final_score": walk_miss["final_score"],
                "executed_steps": walk_miss["executed_steps"],
                "requested_steps": walk_miss["requested_steps"],
                "pass": miss_ok,
                "note": "unreachable target key ensures score can never hit "
                        "0; UNKNOWN reported, no non-membership claim made "
                        "(design section 0 claim boundary)",
                "replay_all_steps_reproduced": replay_miss["all_steps_reproduced"],
                "replay_mismatches": replay_miss["mismatches"],
            },
        },
        "all_self_tests_pass": all_pass,
        "grade": "candidate; walk-body infrastructure only, not run against "
                "any real branch, not falsifier-reviewed",
    }

    today = date.today().isoformat().replace("-", "")
    out_path = ROOT / "search" / "certs" / f"koubou158_stoch_walk_selftest_v1_{today}.json"
    text = json.dumps(cert, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    readback = out_path.read_text(encoding="utf-8")
    if readback != text:
        raise RuntimeError("checked-write readback mismatch")

    print(f"KOUBOU158_STOCH_WALK_V1 self_test={'PASS' if all_pass else 'FAIL'} output={out_path.as_posix()}")
    print(f"  hit_branch: verdict={walk_hit['verdict']} stop_step={walk_hit['stop_step']} "
          f"replay_ok={replay_hit['all_steps_reproduced']}")
    print(f"  miss_branch: verdict={walk_miss['verdict']} "
          f"executed_steps={walk_miss['executed_steps']} replay_ok={replay_miss['all_steps_reproduced']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
