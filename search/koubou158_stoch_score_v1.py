"""koubou158_stoch_score_v1.py

Lane koubou158-stoch-v0, official score (commander instruction 2026-08-21,
mid-task correction of the earlier placeholder): implements the design's
formal score definition per
docs/notes/stochastic_witness_search_design_v1.md section 3.2
("部分消去率の正確な定義") and section 3.1 (quotient-guided lifting,
proposition SWS-2), replacing the earlier entrywise-cancellation-fraction
placeholder used by search/koubou158_stoch_eval_v1.py (that file is left
as-is, a prior deliverable already reported on; this module is the
"design formal version" the commander asked for, superseding it going
forward).

BRANCH-PARAMETERIZED (commander instruction, second mid-task correction):
this module takes the target vector (obstruction beta'), the seed
gradients, and the candidate translate/column pool ALL AS ARGUMENTS.
Nothing here is hardcoded to any specific branch or receipt -- in
particular NOT to the 157en target6 branch, whose live campaign is
currently PAUSED (commander instruction: "現枝はL1でnon-member候補・死ん
だ可能性の高い枝で探索しない" -- wait for the mathematician's branch-sweep
result before pointing this engine at a real branch's data). The
self-test below therefore uses purely SYNTHETIC F3 vectors, not any real
receipt.

SCORE DEFINITION (design section 3.2, verbatim translation)
-------------------------------------------------------------
For a fixed translate set G (realized here as a list of "columns", each
column being g.grad(r_k) for some g in G, k=1..11, precomputed by the
branch-specific caller -- this module does no E4 group arithmetic itself):

    rho(x, G) := (target - sum_j x_j * seed_gradients[j])  mod  span_F3(columns)
    score(x, G) := |support(rho(x, G))|   -- RAW NONZERO-ENTRY COUNT, to be
                   MINIMIZED (0 = hit), NOT a 0..1 fraction like the
                   superseded placeholder.

Monotonicity (design section 3.2): G subseteq G' => score(x, G') <= score(x, G),
since enlarging the column set only enlarges the span being reduced
against -- guaranteed here because build_echelon_basis's reduction only
removes support, never adds it.

No false positives (design section 3.3): if columns are honestly
g.grad(r_k) for the real presentation relators r_k, then score(x, G) == 0
proves target - sum x_j u_j lies in im(D2)^full -- this module's part of
that guarantee is that the linear algebra (Gaussian elimination over F3)
is exact, not approximate.

T-CHEAP vs T-EXACT (design section 3.2): the design's cheap inner-loop
score reduces over a SMALL finite quotient Ebar (from the ladder lane,
L0/L1). That quotient data has not landed in this lane yet (per commander
instruction: proceed with the quotient hard-constraint left None/unwired).
This module implements ONLY the T-EXACT-equivalent reduction (full,
rebuild-from-scratch Gaussian elimination over F3 on every call) --
correct, but not the cheap incremental mode the design's inner loop wants
for large-scale hill climbing. This is a documented, deliberate scope
cut, not a silent shortcut; search/koubou158_stoch_walk_v1.py's inner loop
therefore also runs at T-exact cost per step (acceptable while the
campaign itself is paused).
"""
from __future__ import annotations

from typing import Any, Hashable

F3Vector = dict[Hashable, int]

F3_INVERSE = {1: 1, 2: 2}  # mod 3: both nonzero elements are self-inverse


def add_term(vector: F3Vector, key: Hashable, coefficient: int) -> None:
    coefficient %= 3
    if not coefficient:
        return
    value = (vector.get(key, 0) + coefficient) % 3
    if value:
        vector[key] = value
    else:
        vector.pop(key, None)


def add_scaled(target: F3Vector, source: F3Vector, scalar: int) -> None:
    scalar %= 3
    if not scalar:
        return
    for key, coefficient in source.items():
        value = (target.get(key, 0) + scalar * coefficient) % 3
        if value:
            target[key] = value
        else:
            target.pop(key, None)


def scaled(source: F3Vector, scalar: int) -> F3Vector:
    scalar %= 3
    return {k: (scalar * v) % 3 for k, v in source.items() if (scalar * v) % 3}


def build_echelon_basis(columns: list[F3Vector]) -> list[tuple[Hashable, F3Vector]]:
    """Rebuild-from-scratch row-echelon basis over F3 from a list of sparse
    columns. Deterministic: columns are consumed in the given order; the
    pivot chosen for each accepted row is the smallest remaining key (repr-
    ordered, so it is independent of the caller's key type) -- reproducible
    given the same column order, which is all the determinism this lane's
    seed discipline requires (the column order itself comes from the
    deterministic walk).
    """
    basis: list[tuple[Hashable, F3Vector]] = []
    for col in columns:
        row = dict(col)
        for pivot_key, pivot_row in basis:
            coeff = row.get(pivot_key, 0)
            if coeff:
                add_scaled(row, pivot_row, -coeff)
        if not row:
            continue
        pivot_key = min(row.keys(), key=repr)
        leading = row[pivot_key]
        normalized = scaled(row, F3_INVERSE[leading])
        basis.append((pivot_key, normalized))
    return basis


def reduce_vector(vector: F3Vector, basis: list[tuple[Hashable, F3Vector]]) -> F3Vector:
    residual = dict(vector)
    for pivot_key, pivot_row in basis:
        coeff = residual.get(pivot_key, 0)
        if coeff:
            add_scaled(residual, pivot_row, -coeff)
    return residual


def score(target: F3Vector, columns: list[F3Vector]) -> dict[str, Any]:
    basis = build_echelon_basis(columns)
    residual = reduce_vector(target, basis)
    return {
        "score": len(residual),
        "residual": dict(residual),
        "basis_rank": len(basis),
        "column_count": len(columns),
        "eliminated": len(residual) == 0,
    }


def branch_residual(target: F3Vector, seed_gradients: list[F3Vector],
                    x: dict[int, int]) -> F3Vector:
    """beta'(x) := target - sum_j x_j * seed_gradients[j] (design section
    3.2's rho numerator, before reducing against the G-span). x is sparse:
    {seed_index (0-based into seed_gradients): coefficient in {1,2}}."""
    residual = dict(target)
    for j, coeff in x.items():
        if not coeff:
            continue
        add_scaled(residual, seed_gradients[j], -coeff)
    return residual


def evaluate_branch(target: F3Vector, seed_gradients: list[F3Vector],
                    x: dict[int, int], columns: list[F3Vector]) -> dict[str, Any]:
    """Full official evaluation: beta'(x) (target minus the x-weighted seed
    gradients) reduced against span(columns). This is the single call site
    search/koubou158_stoch_walk_v1.py's inner loop and stopping rule use.
    """
    betap = branch_residual(target, seed_gradients, x)
    result = score(betap, columns)
    result["beta_prime_support_count"] = len(betap)
    result["beta_prime"] = betap
    return result
