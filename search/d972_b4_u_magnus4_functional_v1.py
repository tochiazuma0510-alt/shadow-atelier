#!/usr/bin/env python3
"""Degree-four truncated Magnus functional for the exact B4-A lane.

This is a finite K-quotient search.  The degree-two relator span D2 has
codimension nine in W tensor W, so a degree-four functional annihilating
D2 in its first two slots is represented by 9*10*10 = 900 coefficients.
The remaining constraints impose D2 in slots (2,3) and (3,4), and the
cubic relator span in slots (1,2,3) and (2,3,4).  A nonzero exact norm
pairing is a finite quotient witness; the core in U is finite because K has
index 32.  All-pass is UNKNOWN.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover - the lane requires vectorized arithmetic.
    raise RuntimeError("numpy is required for the degree-four lane") from exc

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d972_b4_u_mod3_functional_v1 as base


D = 10
D2 = D * D
D3 = D2 * D
D4 = D3 * D
QDIM = 9
PARAM = QDIM * D2
MOD = 3


def magnus3(word: list[int], columns: list[list[int]]) -> tuple[list[int], list[int], list[int]]:
    """Reference degree <=3 collector, retained independently in this file."""
    linear = [0] * D
    quadratic = [0] * D2
    cubic = [0] * D3
    for letter in word:
        p = columns[abs(letter) - 1]
        sign = 1 if letter > 0 else -1
        for qindex, qvalue in enumerate(quadratic):
            if qvalue:
                start = qindex * D
                for j, pv in enumerate(p):
                    if pv:
                        cubic[start + j] = (cubic[start + j] + sign * qvalue * pv) % MOD
        if letter < 0:
            for i, lv in enumerate(linear):
                if lv:
                    for j, a in enumerate(p):
                        if a:
                            start = (i * D + j) * D
                            for k, b in enumerate(p):
                                if b:
                                    cubic[start + k] = (cubic[start + k] + lv * a * b) % MOD
            for i, a in enumerate(p):
                if a:
                    for j, b in enumerate(p):
                        if b:
                            for k, c in enumerate(p):
                                if c:
                                    cubic[(i * D + j) * D + k] = (
                                        cubic[(i * D + j) * D + k] - a * b * c
                                    ) % MOD
        if letter > 0:
            for i, lv in enumerate(linear):
                if lv:
                    for j, pv in enumerate(p):
                        if pv:
                            quadratic[i * D + j] = (quadratic[i * D + j] + lv * pv) % MOD
            linear = [(a + b) % MOD for a, b in zip(linear, p)]
        else:
            for i, lv in enumerate(linear):
                if lv:
                    for j, pv in enumerate(p):
                        if pv:
                            quadratic[i * D + j] = (quadratic[i * D + j] - lv * pv) % MOD
            for i, a in enumerate(p):
                if a:
                    for j, b in enumerate(p):
                        if b:
                            quadratic[i * D + j] = (quadratic[i * D + j] + a * b) % MOD
            linear = [(a - b) % MOD for a, b in zip(linear, p)]
    return linear, quadratic, cubic


def sparse_row_basis(rows: list[list[int]], width: int) -> dict[int, dict[int, int]]:
    """Deterministic sparse row basis over F3, normalized at each pivot."""
    basis: dict[int, dict[int, int]] = {}
    for raw in rows:
        row = {i: int(value) % MOD for i, value in enumerate(raw) if int(value) % MOD}
        while row:
            pivot = min(row)
            prior = basis.get(pivot)
            if prior is None:
                inv = 1 if row[pivot] == 1 else 2
                if inv != 1:
                    row = {i: inv * value % MOD for i, value in row.items()}
                basis[pivot] = row
                break
            factor = row[pivot]
            for i, value in prior.items():
                residue = (row.get(i, 0) - factor * value) % MOD
                if residue:
                    row[i] = residue
                else:
                    row.pop(i, None)
    return basis


def sparse_nullspace(basis: dict[int, dict[int, int]], width: int) -> list[list[int]]:
    pivots = sorted(basis)
    pivot_set = set(pivots)
    out: list[list[int]] = []
    for free in [i for i in range(width) if i not in pivot_set]:
        vector = [0] * width
        vector[free] = 1
        for pivot in reversed(pivots):
            row = basis[pivot]
            vector[pivot] = (-sum(value * vector[i] for i, value in row.items()
                                   if i > pivot)) % MOD
        out.append(vector)
    return out


def project3(cubic: list[int], q_perp: list[list[int]]) -> list[int]:
    raw = np.asarray(cubic, dtype=np.int16).reshape(D, D, D)
    qp = np.asarray(q_perp, dtype=np.int16).reshape(QDIM, D, D)
    return np.einsum("aij,ijk->ak", qp, raw, optimize=True).astype(int).reshape(-1).tolist()


def prepare_degree4(columns: list[list[int]], q_perp: list[list[int]]) -> tuple[list[np.ndarray], list[np.ndarray], list[np.ndarray]]:
    """Precompute per-generator maps for projected degree-four collection."""
    qp = np.asarray(q_perp, dtype=np.int16).reshape(QDIM, D, D)
    lmaps: list[np.ndarray] = []
    pp_maps: list[np.ndarray] = []
    pvecs: list[np.ndarray] = []
    for col in columns:
        p = np.asarray(col, dtype=np.int16) % MOD
        pvecs.append(p)
        lmaps.append(np.einsum("aij,j->ai", qp, p, optimize=True).astype(np.int16))
        pp_maps.append(np.einsum("aij,i,j->a", qp, p, p, optimize=True).astype(np.int16))
    return pvecs, lmaps, pp_maps


def magnus4_projected(word: list[int], pvecs: list[np.ndarray],
                      lmaps: list[np.ndarray], pp_maps: list[np.ndarray]) -> list[int]:
    """Collect degree <=4 and return q_perp projection of degree four.

    State is (l,q,c',d'), where c' and d' are projected in their first two
    slots.  The update is the exact multiplication by 1+p (positive) or
    1-p+p^2-p^3+p^4 (negative), modulo degree five.
    """
    linear = np.zeros(D, dtype=np.int16)
    quadratic = np.zeros(D2, dtype=np.int16)
    cubic_projected = np.zeros(QDIM * D, dtype=np.int16)
    degree4_projected = np.zeros(PARAM, dtype=np.int16)
    qp = np.asarray(q_perp_global, dtype=np.int16).reshape(QDIM, D2)
    for letter in word:
        index = abs(letter) - 1
        p = pvecs[index]
        lp = (lmaps[index] @ linear) % MOD
        qproj = (qp @ quadratic) % MOD
        pp = pp_maps[index]
        p2 = np.outer(p, p) % MOD
        if letter > 0:
            degree4_projected = (degree4_projected.reshape(QDIM, D, D) +
                                 cubic_projected.reshape(QDIM, D, 1) * p.reshape(1, 1, D)) % MOD
            cubic_projected = (cubic_projected.reshape(QDIM, D) +
                               qproj.reshape(QDIM, 1) * p.reshape(1, D)) % MOD
            quadratic = (quadratic + np.outer(linear, p).reshape(-1)) % MOD
            linear = (linear + p) % MOD
        else:
            degree4_projected = (degree4_projected.reshape(QDIM, D, D) -
                                 cubic_projected.reshape(QDIM, D, 1) * p.reshape(1, 1, D) +
                                 qproj.reshape(QDIM, 1, 1) * p2.reshape(1, D, D) -
                                 lp.reshape(QDIM, 1, 1) * p2.reshape(1, D, D) +
                                 pp.reshape(QDIM, 1, 1) * p2.reshape(1, D, D)) % MOD
            cubic_projected = (cubic_projected.reshape(QDIM, D) -
                               qproj.reshape(QDIM, 1) * p.reshape(1, D) +
                               lp.reshape(QDIM, 1) * p.reshape(1, D) -
                               pp.reshape(QDIM, 1) * p.reshape(1, D)) % MOD
            quadratic = (quadratic - np.outer(linear, p).reshape(-1) + p2.reshape(-1)) % MOD
            linear = (linear - p) % MOD
        cubic_projected = cubic_projected.reshape(-1)
        degree4_projected = degree4_projected.reshape(-1)
    if np.any(linear):
        raise ValueError("degree-four collector linear term drift")
    return degree4_projected.astype(int).tolist()


q_perp_global: list[list[int]] = []


def middle_constraints(q_basis: list[list[int]], q_perp: list[list[int]]) -> list[list[int]]:
    qp = np.asarray(q_perp, dtype=np.int16).reshape(QDIM, D, D)
    rows: list[list[int]] = []
    for i in range(D):
        for q in q_basis:
            qmat = np.asarray(q, dtype=np.int16).reshape(D, D)
            row = np.einsum("ab,bj->aj", qp[:, i, :], qmat, optimize=True)
            full = np.zeros((QDIM, D, D), dtype=np.int16)
            full[:, :, 0] = row
            # The same relation is imposed independently for each fourth slot.
            for k in range(D):
                full[:, :, :] = 0
                full[:, :, k] = row
                rows.append(full.reshape(-1).astype(int).tolist())
    return rows


def right_constraints(q_basis: list[list[int]], q_perp: list[list[int]]) -> list[list[int]]:
    rows: list[list[int]] = []
    for a in range(QDIM):
        for q in q_basis:
            row = [0] * PARAM
            qrow = np.asarray(q, dtype=np.int16).reshape(D, D)
            row[a * D2:(a + 1) * D2] = qrow.reshape(-1).astype(int).tolist()
            rows.append(row)
    return rows


def left_cubic_constraints(cubic_basis: list[list[int]], q_perp: list[list[int]]) -> list[list[int]]:
    rows: list[list[int]] = []
    for cubic in cubic_basis:
        projected = project3(cubic, q_perp)
        for k in range(D):
            row = [0] * PARAM
            for j, value in enumerate(projected):
                row[(j // D) * D2 + (j % D) * D + k] = value
            rows.append(row)
    return rows


def middle_cubic_constraints(cubic_basis: list[list[int]], q_perp: list[list[int]]) -> list[list[int]]:
    qp = np.asarray(q_perp, dtype=np.int16).reshape(QDIM, D, D)
    rows: list[list[int]] = []
    for cubic in cubic_basis:
        cmat = np.asarray(cubic, dtype=np.int16).reshape(D, D, D)
        for i in range(D):
            contracted = np.einsum("ab,bjk->ajk", qp[:, i, :], cmat, optimize=True)
            rows.append(contracted.reshape(-1).astype(int).tolist())
    return rows


def run(relators: list[list[int]], norms: list[list[int]]) -> dict[str, Any]:
    global q_perp_global
    rs_words, rs_meta = base.build_rs(relators)
    _, pair_id, pair_words = base.schreier_pairs()
    norm_rs: list[list[int]] = []
    for norm in norms:
        row, end = base.rewrite_rs(norm, pair_id, 0)
        if end != 0:
            raise ValueError("norm does not close in C2^5 quotient")
        norm_rs.append(row)
    width = int(rs_meta["generator_count"])
    rel_linear = [base.exponent_vector(row, width) for row in rs_words]
    linear_basis = base.row_basis_mod3([[x % MOD for x in row] for row in rel_linear], width)
    linear_null = base.nullspace_mod3(linear_basis, width)
    if len(linear_null) != D:
        raise ValueError("linear dimension drift")
    columns = [[linear_null[j][i] for j in range(D)] for i in range(width)]
    rel_q: list[list[int]] = []
    rel_c: list[list[int]] = []
    for word in rs_words:
        linear, q, c = magnus3(word, columns)
        if any(linear):
            raise ValueError("RS relator linear term drift")
        rel_q.append(q)
        rel_c.append(c)
    norm_q: list[list[int]] = []
    for word in norm_rs:
        linear, q, c = magnus3(word, columns)
        if any(linear):
            raise ValueError("norm linear term drift")
        norm_q.append(q)
    q_basis = base.row_basis_mod3(rel_q, D2)
    q_perp = base.nullspace_mod3(q_basis, D2)
    if len(q_basis) != 91 or len(q_perp) != QDIM:
        raise ValueError("degree-two dimensions drift")
    q_perp_global = q_perp
    pvecs, lmaps, pp_maps = prepare_degree4(columns, q_perp)
    print("B4_MAGNUS4_COLLECT_BEGIN relators=", len(rs_words), " norms=", len(norm_rs), flush=True)
    rel_d = [magnus4_projected(word, pvecs, lmaps, pp_maps) for word in rs_words]
    norm_d = [magnus4_projected(word, pvecs, lmaps, pp_maps) for word in norm_rs]
    cubic_basis = sparse_row_basis(rel_c, D3)
    cubic_basis_rows: list[list[int]] = []
    for _, sparse_row in sorted(cubic_basis.items()):
        dense_row = [0] * D3
        for index, value in sparse_row.items():
            dense_row[index] = value
        cubic_basis_rows.append(dense_row)
    constraints = []
    constraints.extend(middle_constraints(q_basis, q_perp))
    constraints.extend(right_constraints(q_basis, q_perp))
    constraints.extend(left_cubic_constraints(cubic_basis_rows, q_perp))
    constraints.extend(middle_cubic_constraints(cubic_basis_rows, q_perp))
    constraint_basis = sparse_row_basis(constraints, PARAM)
    constraint_null = sparse_nullspace(constraint_basis, PARAM)
    selected: tuple[int, list[int], list[int]] | None = None
    for basis_index, z in enumerate(constraint_null):
        pairings = [sum(a * b for a, b in zip(row, z)) % MOD for row in norm_d]
        witness = next((i for i, value in enumerate(pairings) if value), None)
        if witness is not None:
            selected = (basis_index, z, pairings)
            break
    if selected is None:
        status = "UNKNOWN_ALLPASS_MAGNUS4_LANE"
        basis_index = None
        functional = []
        pairings = [0] * len(norm_d)
        witness = None
    else:
        basis_index, functional, pairings = selected
        witness = next(i for i, value in enumerate(pairings) if value)
        status = "B4_A_SIDE_MAGNUS4_FUNCTIONAL_CERTIFICATE"
    print("B4_MAGNUS4_CONSTRAINTS rank=", len(constraint_basis),
          "nullity=", len(constraint_null), "status=", status, flush=True)
    return {
        "schema": "d972-b4-u-magnus4-functional/v1",
        "status": status,
        "source_sha256": base.SOURCE_SHA,
        "relator_sha256": base.RELATOR_SHA,
        "rho_words_source": "universal_v2_canonical",
        "rho_words_sha256": base.RHO_SHA,
        "rho_words": [list(x) for x in base.RHO],
        "target_key_digest": base.TARGET_SHA,
        "frozen_tuple_sha256": base.TUPLE_SHA,
        "normalized_rows_sha256": base.ROWS_SHA,
        "roof_norm_words_sha256": base.NORM_SHA,
        "rs_generator_count": width,
        "rs_relator_count": len(rs_words),
        "rs_pair_words_sha256": base.digest(pair_words),
        "rs_relators_sha256": base.digest(rs_words),
        "rs_norm_words_sha256": base.digest(norm_rs),
        "linear_dimension": D,
        "degree2_dimension": D2,
        "degree3_dimension": D3,
        "degree4_dimension": D4,
        "degree4_parameter_dimension": PARAM,
        "linear_rank_mod3": len(linear_basis),
        "linear_nullity": len(linear_null),
        "magnus_generator_columns_sha256": base.digest(columns),
        "degree2_relator_rows_sha256": base.digest(rel_q),
        "degree2_perp_sha256": base.digest(q_perp),
        "degree3_relator_rows_sha256": base.digest(rel_c),
        "degree3_relator_basis_rank_mod3": len(cubic_basis_rows),
        "degree4_projected_relator_rows_sha256": base.digest(rel_d),
        "degree4_projected_norm_rows_sha256": base.digest(norm_d),
        "degree4_constraint_rank_mod3": len(constraint_basis),
        "degree4_functional_nullity": len(constraint_null),
        "degree4_null_basis": constraint_null,
        "degree4_null_basis_index": basis_index,
        "degree4_functional_projected": functional,
        "norm_pairings_mod3": pairings,
        "witness_index": None if witness is None else witness + 1,
        "witness_norm_word": None if witness is None else norms[witness],
        "witness_norm_sha256": None if witness is None else base.digest(norms[witness]),
        "witness_rs_word": None if witness is None else norm_rs[witness],
        "witness_pairing_mod3": None if witness is None else pairings[witness],
        "norm_count": len(norms),
        "norm_linear_zero": True,
        "kernel_characteristic": False,
        "finite_U_quotient_via_core": True,
        "finite_quotient": "core_U(degree4_Magnus_kernel)",
        "proof_level": "FINITE_DEGREE4_MAGNUS_FUNCTIONAL_REPLAY_REQUIRED",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=base.DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=base.DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=base.DEFAULT_WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, raw_sha, _ = base.load_inputs(
        args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    result = run(relators, norms)
    result["word_key_artifact_raw_sha256"] = raw_sha
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in
                      ("status", "degree3_relator_basis_rank_mod3", "degree4_constraint_rank_mod3",
                       "degree4_functional_nullity", "witness_index", "witness_pairing_mod3")}, sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_MAGNUS4_FUNCTIONAL_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
