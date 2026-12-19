"""koubou158_sat_peeling_v1.py

Peeling preprocessor for the SAT bounded-search leg (namespace koubou158_sat_*,
lane koubou159-sat-v1), required by design doc
`docs/notes/stochastic_witness_search_design_v1_ch2_sat.md` sec 4 ("SAT の前段
に必ず走らせる線型時間の前処理" -- must run before SAT, called "the single
highest cost/benefit part of this addendum").

Operates on an ABSTRACT sparse F_3 linear system, independent of any specific
E_4/nabla vocabulary (that wiring lands separately once the pool Pi and the
nabla r_k coefficients are materialized). The system is:

    sum_{col in remaining} coeff[col][coord] * c[col] == target[coord]   for every coord

i.e. one unknown scalar c[col] in F_3 per column, a sparse coefficient matrix
(columns -> {coord: coeff}), and a target/residual vector over coords.

Rule P (peeling), doc sec 4: whenever a coordinate is touched by EXACTLY ONE
remaining column, that equation has a unique solution for that column's
coefficient (F_3 is a field, coeff != 0 by construction so it is invertible):

    c[col] = target[coord] * coeff[col][coord]^{-1}   (mod 3)

Fixing c[col] this way lets us eliminate the whole column: subtract its
contribution from the target at every OTHER coordinate it touches, and
delete it. This can create new singleton coordinates, so it iterates
(classic unit-propagation-style peeling, algebraic analogue of unit clause
propagation -- see design doc: "LRAT 相当の証明力を持つ... 独立照合器が同じ
削除順を再生できる", i.e. the deletion order + forced values are themselves
a checkable proof trace, not a heuristic).

Termination (design doc's alpha/beta/gamma):
  alpha: every column eliminated, but some coordinate with zero remaining
         incidence still has a nonzero target left over. Since NO column can
         ever touch that coordinate again, no assignment can ever zero it:
         the system is UNSAT (in this bounded universe), independent of
         which columns still needed forcing. This is a certificate, not a
         heuristic -- see PeelResult.alpha_witness_coord for the coordinate
         and PeelResult.trace for the elimination order an independent
         checker can replay.
  beta:  every column eliminated, every leftover target is zero -- trivially
         SAT, and PeelResult.forced gives a complete solution.
  gamma: some columns survive (the "core") -- hand PeelResult.remaining_* to
         SAT/CNF (koubou158_sat_f3lib_v1) for the reduced problem.

This module does not know about CNF or SAT solvers at all; it is pure
Python over dicts, deliberately solver-independent so its trace can be
cross-checked without touching the CNF encoding.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Dict, Hashable, List, Optional, Set, Tuple

F3 = int


def _f3_inv(c: F3) -> F3:
    """Multiplicative inverse mod 3. 1^-1=1, 2^-1=2 (since 1*1=1, 2*2=4=1 mod 3)."""
    c = c % 3
    if c == 0:
        raise ZeroDivisionError("0 has no inverse in F3")
    return c  # self-inverse for both nonzero elements of F3, see docstring


@dataclass
class PeelStep:
    """One forced-elimination step, in order -- the checkable trace."""
    coord: Hashable
    col: Hashable
    coeff_at_coord: F3
    forced_value: F3


@dataclass
class PeelResult:
    outcome: str  # "alpha" | "beta" | "gamma"
    forced: Dict[Hashable, F3] = field(default_factory=dict)
    trace: List[PeelStep] = field(default_factory=list)
    alpha_witness_coord: Optional[Hashable] = None
    remaining_columns: Dict[Hashable, Dict[Hashable, F3]] = field(default_factory=dict)
    remaining_target: Dict[Hashable, F3] = field(default_factory=dict)


def peel(
    columns: Dict[Hashable, Dict[Hashable, F3]],
    target: Dict[Hashable, F3],
) -> PeelResult:
    """Run rule P to fixpoint.

    columns: col_id -> {coord: nonzero coeff in {1,2}}. Mutated internally on
             a deep copy; the caller's dicts are never modified.
    target:  coord -> value in {0,1,2}. Coordinates not present are treated
             as target 0. Only coordinates that appear in `columns` or
             `target` are ever considered (the universe is implicit, not
             pre-declared -- callers with a larger nominal coordinate space
             where every OTHER coordinate is identically 0/untouched do not
             need to enumerate them).
    """
    # deep-ish copy: columns -> mutable dict per column
    cols: Dict[Hashable, Dict[Hashable, F3]] = {c: dict(m) for c, m in columns.items()}
    tgt: Dict[Hashable, F3] = {k: v % 3 for k, v in target.items() if v % 3 != 0}

    # incidence: coord -> set of col_ids currently touching it
    incidence: Dict[Hashable, Set[Hashable]] = {}
    for col, m in cols.items():
        for coord in m:
            incidence.setdefault(coord, set()).add(col)
    # make sure every coord mentioned in target (even if untouched) is tracked
    for coord in target:
        incidence.setdefault(coord, set())

    forced: Dict[Hashable, F3] = {}
    trace: List[PeelStep] = []

    queue: deque = deque(c for c, s in incidence.items() if len(s) == 1)
    queued: Set[Hashable] = set(queue)

    def push(coord: Hashable) -> None:
        if coord not in queued:
            queue.append(coord)
            queued.add(coord)

    while queue:
        coord = queue.popleft()
        queued.discard(coord)
        touching = incidence.get(coord)
        if touching is None or len(touching) != 1:
            continue  # stale entry (incidence changed since it was queued)
        (col,) = tuple(touching)
        coeff = cols[col][coord]
        rhs = tgt.get(coord, 0)
        forced_value = (rhs * _f3_inv(coeff)) % 3
        forced[col] = forced_value
        trace.append(PeelStep(coord=coord, col=col, coeff_at_coord=coeff, forced_value=forced_value))

        # eliminate the column: subtract its contribution everywhere it
        # touches (including `coord` itself), then delete it.
        for other_coord, other_coeff in cols[col].items():
            incidence[other_coord].discard(col)
            new_val = (tgt.get(other_coord, 0) - forced_value * other_coeff) % 3
            if new_val == 0:
                tgt.pop(other_coord, None)
            else:
                tgt[other_coord] = new_val
            if other_coord != coord and len(incidence[other_coord]) == 1:
                push(other_coord)
        del cols[col]
        # coord itself now has incidence 0; if its residual target is
        # nonzero, that is a permanent obstruction (case alpha) unless some
        # OTHER as-yet-unprocessed column still touches it -- but we just
        # verified incidence[coord] == {col} before elimination, and col is
        # now gone, so incidence[coord] is exactly empty now.
        incidence[coord].discard(col)

    remaining_columns = cols
    zero_incidence_nonzero_target = [
        coord for coord, val in tgt.items()
        if val % 3 != 0 and len(incidence.get(coord, ())) == 0
    ]

    if not remaining_columns:
        if zero_incidence_nonzero_target:
            return PeelResult(
                outcome="alpha",
                forced=forced,
                trace=trace,
                alpha_witness_coord=zero_incidence_nonzero_target[0],
            )
        return PeelResult(outcome="beta", forced=forced, trace=trace)

    remaining_target = {c: v for c, v in tgt.items() if v % 3 != 0}
    return PeelResult(
        outcome="gamma",
        forced=forced,
        trace=trace,
        remaining_columns=remaining_columns,
        remaining_target=remaining_target,
    )


def verify_trace_independent(
    columns: Dict[Hashable, Dict[Hashable, F3]],
    target: Dict[Hashable, F3],
    result: PeelResult,
) -> Tuple[bool, str]:
    """Independent replay of a PeelResult's trace, from scratch, WITHOUT
    calling peel() again or sharing any mutable state with it -- re-derives
    the same deletion order's legality step by step and checks the claimed
    outcome. This is the "an independent checker can replay the deletion
    order" cross-check the design doc calls for (sec 4's LRAT-analogue
    claim). Returns (ok, message).
    """
    cols: Dict[Hashable, Dict[Hashable, F3]] = {c: dict(m) for c, m in columns.items()}
    tgt: Dict[Hashable, F3] = {k: v % 3 for k, v in target.items() if v % 3 != 0}
    incidence: Dict[Hashable, Set[Hashable]] = {}
    for col, m in cols.items():
        for coord in m:
            incidence.setdefault(coord, set()).add(col)
    for coord in target:
        incidence.setdefault(coord, set())

    for step in result.trace:
        touching = incidence.get(step.coord)
        if touching is None or len(touching) != 1 or step.col not in touching:
            return False, (
                f"trace step invalid: coord {step.coord!r} does not have exactly "
                f"column {step.col!r} as its sole remaining incidence at this point "
                f"(actual: {touching})"
            )
        if step.col not in cols or step.coord not in cols[step.col]:
            return False, f"trace step invalid: column {step.col!r} lacks coord {step.coord!r}"
        actual_coeff = cols[step.col][step.coord]
        if actual_coeff != step.coeff_at_coord:
            return False, (
                f"trace step invalid: recorded coeff {step.coeff_at_coord} != "
                f"actual {actual_coeff} at coord {step.coord!r}"
            )
        rhs = tgt.get(step.coord, 0)
        expected_forced = (rhs * _f3_inv(actual_coeff)) % 3
        if expected_forced != step.forced_value:
            return False, (
                f"trace step invalid: recomputed forced value {expected_forced} != "
                f"recorded {step.forced_value} at coord {step.coord!r}"
            )
        for other_coord, other_coeff in cols[step.col].items():
            incidence[other_coord].discard(step.col)
            new_val = (tgt.get(other_coord, 0) - step.forced_value * other_coeff) % 3
            if new_val == 0:
                tgt.pop(other_coord, None)
            else:
                tgt[other_coord] = new_val
        del cols[step.col]

    if result.outcome == "alpha":
        w = result.alpha_witness_coord
        if w is None:
            return False, "alpha outcome but no alpha_witness_coord recorded"
        if cols:
            return False, f"alpha outcome claimed but {len(cols)} columns remain after replay"
        if tgt.get(w, 0) % 3 == 0:
            return False, f"alpha witness coord {w!r} has zero residual after replay"
        if len(incidence.get(w, ())) != 0:
            return False, f"alpha witness coord {w!r} still has incidence after replay"
        return True, "alpha replay consistent: bounded UNSAT confirmed independently"

    if result.outcome == "beta":
        if cols:
            return False, f"beta outcome claimed but {len(cols)} columns remain after replay"
        leftover = {c: v for c, v in tgt.items() if v % 3 != 0}
        if leftover:
            return False, f"beta outcome claimed but nonzero residual remains: {leftover}"
        return True, "beta replay consistent: trivial SAT confirmed independently"

    if result.outcome == "gamma":
        if set(cols.keys()) != set(result.remaining_columns.keys()):
            return False, "gamma outcome: remaining column set mismatch after replay"
        return True, f"gamma replay consistent: core of {len(cols)} columns confirmed"

    return False, f"unknown outcome {result.outcome!r}"
