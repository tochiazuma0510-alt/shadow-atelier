"""koubou158_stoch_rng_v1.py

Lane koubou158-stoch-v0, base infrastructure #2 (commander instruction,
implementer work order 2026-08-2x): "確率的 witness 探索脚" -- deterministic
random-number and move-application plumbing, built ahead of the
mathematician's family/score/move-set design so the search harness has
something concrete to plug the real design into.

This module provides ONLY:
  (1) a SHA-256-derived, fully reproducible RNG (no hill-climb acceptance
      rule, no temperature -- those are explicitly the mathematician's job
      per the work order: "山登り本体... は数学者設計の着弾後に差し込む");
  (2) two move types applied to a "candidate correction state" -- the same
      list-of-terms shape consumed by
      search/koubou158_stoch_eval_v1.normalize_candidate's "vector" form
      ({component, element_hex, coefficient}):
        - "coeff_change": change one term's F3 coefficient to a different
          value in {0,1,2} (a coefficient value of 0 removes the term, per
          the SparseVector convention in search/d972_b345_seedspan_triple4_v1.py
          add_term: zero entries are not stored);
        - "translate_swap": exchange the element_hex ("translate") of two
          existing terms;
  (3) a replay log: every move recorded with its exact parameters and the
      state hash before/after, so any run can be independently replayed
      from just (seed_label, initial_state, n_steps) and reproduce byte-
      identical moves and state hashes.

No acceptance/rejection rule is applied here: propose_move always returns a
move and run_walk always applies it (unconditional random walk over the two
move types). This is a placeholder plumbing layer, not a search algorithm;
it is documented as such everywhere below and in the self-test cert.

DIVISION-OF-LABOR NOTE (commander instruction, mid-task, recorded here for
whoever designs the real move set next): (i) this stochastic leg's job is
LARGE word length L -- SAT already exhaustively covers small L with proof,
so moves here must not be designed to duplicate that coverage; the L
boundary itself is set operationally by the commander at run time, not
hardcoded in this module. (ii) quotient-guidance must eventually act as a
HARD CONSTRAINT that confines the walk to a fibre of the quotient Xbar's
solution (3^108 -> 3^dim(Xbar)), not merely a favorable-score nudge; that
fibre restriction is NOT implemented in this module yet -- the two move
types below (coeff_change, translate_swap) currently walk the unrestricted
term-list space. Wiring in a fibre-restricted proposal distribution (e.g.
projecting/rejecting moves that leave the quotient's defining equations)
is left for when the mathematician's Xbar constraint set lands; see
search/koubou158_stoch_eval_v1.py's check_quotient_constraints for the
sibling placeholder on the scoring side.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

SCHEMA_RNG = "koubou158-stoch-rng/v1"

Term = dict[str, Any]
State = list[Term]


###############################################################################
# Deterministic RNG (SHA-256 derived, block counter based).
###############################################################################


def derive_seed(label: str) -> bytes:
    """Deterministic seed material from a human-readable label."""
    return hashlib.sha256(label.encode("utf-8")).digest()


class DeterministicRng:
    """A minimal, fully reproducible RNG: state = sha256(seed || counter).

    No dependence on Python's random module (whose stream is not a stable
    public contract across versions); the only primitive relied on is
    hashlib.sha256, which is stable.
    """

    def __init__(self, seed_material: bytes):
        if not isinstance(seed_material, (bytes, bytearray)):
            raise TypeError("seed_material must be bytes")
        self.seed_material = bytes(seed_material)
        self.counter = 0

    def _next_block(self) -> bytes:
        self.counter += 1
        return hashlib.sha256(
            self.seed_material + self.counter.to_bytes(8, "big")
        ).digest()

    def randbelow(self, n: int) -> int:
        if n <= 0:
            raise ValueError("randbelow requires n > 0")
        block = self._next_block()
        return int.from_bytes(block, "big") % n

    def choice(self, seq: list[Any]) -> Any:
        if not seq:
            raise ValueError("choice on empty sequence")
        return seq[self.randbelow(len(seq))]

    def random_float(self) -> float:
        """Uniform draw in [0, 1), 256 bits of resolution from one block.
        Public entry point for acceptance-probability draws (e.g. Metropolis
        criterion in search/koubou158_stoch_walk_v1.py) -- callers should
        use this instead of reaching into _next_block() directly.
        """
        block = self._next_block()
        return int.from_bytes(block, "big") / (2 ** 256)

    def sample_distinct_indices(self, n: int, k: int) -> list[int]:
        """k distinct indices in range(n), deterministic order of draw."""
        if k > n:
            raise ValueError("sample_distinct_indices: k > n")
        pool = list(range(n))
        out = []
        for _ in range(k):
            i = self.randbelow(len(pool))
            out.append(pool.pop(i))
        return out


def make_rng(seed_label: str) -> DeterministicRng:
    return DeterministicRng(derive_seed(seed_label))


###############################################################################
# Candidate state: canonicalization and hashing.
###############################################################################


def canonical_state_bytes(state: State) -> bytes:
    # Canonical order: (component, element_hex) so that hashing is
    # independent of incidental list order; coefficient is part of the row.
    rows = sorted(
        ({"component": int(t["component"]),
          "element_hex": str(t["element_hex"]),
          "coefficient": int(t["coefficient"])} for t in state),
        key=lambda r: (r["component"], r["element_hex"]),
    )
    return json.dumps(rows, sort_keys=True, separators=(",", ":")).encode("utf-8")


def state_sha256(state: State) -> str:
    return hashlib.sha256(canonical_state_bytes(state)).hexdigest()


###############################################################################
# Moves.
###############################################################################


def apply_coeff_change(state: State, index: int, new_coefficient: int) -> State:
    """Pure: returns a new state with term[index]'s coefficient replaced.

    new_coefficient == 0 removes the term (matches the SparseVector
    convention that zero entries are not stored).
    """
    if not (0 <= index < len(state)):
        raise ValueError("coeff_change index out of range")
    new_coefficient = int(new_coefficient) % 3
    out = [dict(t) for t in state]
    if new_coefficient == 0:
        del out[index]
    else:
        out[index]["coefficient"] = new_coefficient
    return out


def apply_translate_swap(state: State, index_a: int, index_b: int) -> State:
    """Pure: returns a new state with term[index_a] and term[index_b]'s
    element_hex ("translate") exchanged. Coefficients are left in place.
    """
    if index_a == index_b:
        raise ValueError("translate_swap requires two distinct indices")
    if not (0 <= index_a < len(state) and 0 <= index_b < len(state)):
        raise ValueError("translate_swap index out of range")
    out = [dict(t) for t in state]
    out[index_a]["element_hex"], out[index_b]["element_hex"] = (
        out[index_b]["element_hex"], out[index_a]["element_hex"],
    )
    return out


def apply_move(state: State, move: dict[str, Any]) -> State:
    kind = move["kind"]
    params = move["params"]
    if kind == "coeff_change":
        return apply_coeff_change(state, params["index"], params["new_coefficient"])
    if kind == "translate_swap":
        return apply_translate_swap(state, params["index_a"], params["index_b"])
    raise ValueError(f"unknown move kind: {kind}")


def propose_move(rng: DeterministicRng, state: State) -> dict[str, Any]:
    """Deterministically (given rng's stream) choose one of the two move
    kinds and its parameters, drawing indices/values from the current
    state. Raises if the state is too small for either move kind (the
    caller is expected to seed a state with >=2 terms for translate_swap
    to ever be reachable; with exactly 1 term only coeff_change fires).
    """
    n = len(state)
    if n == 0:
        raise ValueError("propose_move: empty state has no term to act on")
    available_kinds = ["coeff_change"]
    if n >= 2:
        available_kinds.append("translate_swap")
    kind = rng.choice(available_kinds)
    if kind == "coeff_change":
        index = rng.randbelow(n)
        current = int(state[index]["coefficient"]) % 3
        candidates = [c for c in (0, 1, 2) if c != current]
        new_coefficient = rng.choice(candidates)
        return {"kind": "coeff_change",
                "params": {"index": index,
                          "old_coefficient": current,
                          "new_coefficient": new_coefficient}}
    index_a, index_b = rng.sample_distinct_indices(n, 2)
    return {"kind": "translate_swap",
            "params": {"index_a": index_a, "index_b": index_b,
                      "element_hex_a": state[index_a]["element_hex"],
                      "element_hex_b": state[index_b]["element_hex"]}}


###############################################################################
# Random walk + replay log.
###############################################################################


def run_walk(seed_label: str, initial_state: State, n_steps: int) -> dict[str, Any]:
    """Unconditional random walk: propose_move then apply_move, n_steps
    times, starting from initial_state. No accept/reject rule (placeholder
    plumbing; the real acceptance rule is the mathematician's design, not
    implemented here). Returns the final state and a full, replayable log.
    """
    rng = make_rng(seed_label)
    state = [dict(t) for t in initial_state]
    log: list[dict[str, Any]] = []
    for step in range(1, n_steps + 1):
        before_hash = state_sha256(state)
        # A move may not be applicable if the state shrank to 0 terms
        # (every coeff_change to 0 removes a term); stop early rather than
        # raising, and record that the walk terminated early.
        if len(state) == 0:
            break
        move = propose_move(rng, state)
        new_state = apply_move(state, move)
        after_hash = state_sha256(new_state)
        log.append({
            "step": step,
            "kind": move["kind"],
            "params": move["params"],
            "state_sha256_before": before_hash,
            "state_sha256_after": after_hash,
            "term_count_before": len(state),
            "term_count_after": len(new_state),
        })
        state = new_state
    return {
        "seed_label": seed_label,
        "seed_sha256": derive_seed(seed_label).hex(),
        "requested_steps": n_steps,
        "executed_steps": len(log),
        "initial_state_sha256": state_sha256(initial_state),
        "final_state": state,
        "final_state_sha256": state_sha256(state),
        "log": log,
    }


def replay_and_verify(seed_label: str, initial_state: State,
                      recorded_log: list[dict[str, Any]]) -> dict[str, Any]:
    """Independently re-derive the RNG from seed_label and re-propose each
    move from scratch (NOT by trusting the recorded params), applying it
    and comparing both the proposed move and the resulting state hash
    against recorded_log at every step. This is the reproducibility proof:
    it demonstrates the log is fully determined by (seed_label,
    initial_state), not by anything else.
    """
    rng = make_rng(seed_label)
    state = [dict(t) for t in initial_state]
    mismatches: list[dict[str, Any]] = []
    for row in recorded_log:
        if len(state) == 0:
            mismatches.append({"step": row["step"], "reason": "state empty but log has more steps"})
            break
        move = propose_move(rng, state)
        move_matches = (move["kind"] == row["kind"] and move["params"] == row["params"])
        new_state = apply_move(state, move)
        after_hash = state_sha256(new_state)
        hash_matches = (after_hash == row["state_sha256_after"])
        if not (move_matches and hash_matches):
            mismatches.append({
                "step": row["step"],
                "move_matches": move_matches,
                "hash_matches": hash_matches,
                "recomputed_kind": move["kind"],
                "recomputed_params": move["params"],
                "recomputed_state_sha256_after": after_hash,
            })
        state = new_state
    return {
        "seed_label": seed_label,
        "steps_checked": len(recorded_log),
        "all_steps_reproduced": len(mismatches) == 0,
        "mismatches": mismatches,
        "final_state_sha256": state_sha256(state),
    }
