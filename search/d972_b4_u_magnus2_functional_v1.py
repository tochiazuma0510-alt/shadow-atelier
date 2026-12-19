#!/usr/bin/env python3
"""Degree-two truncated Magnus functional for the exact B4-A lane.

Let K be the index-32 Schreier kernel and let W=K/[K,K]K^3, dim(W)=10.
Mapping each Schreier generator s to 1+p_s in the truncated tensor algebra
1+W+(W tensor W), and killing the degree-two relator span, gives a finite
class-two quotient of K over F3.  The core of its kernel in U_M is finite;
therefore a nonzero exact norm in this quotient is a sound finite B4-A
witness.  This producer uses the pinned ordinary RS presentation and emits
all hashes needed by the independent checker.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d972_b4_u_mod3_functional_v1 as base


def outer_add(q: list[int], left: list[int], right: list[int], sign: int = 1) -> None:
    d = len(left)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                if y:
                    q[i * d + j] = (q[i * d + j] + sign * x * y) % 3


def magnus2(word: list[int], columns: list[list[int]], dimension: int) -> tuple[list[int], list[int]]:
    linear = [0] * dimension
    quadratic = [0] * (dimension * dimension)
    for letter in word:
        p = columns[abs(letter) - 1]
        if letter > 0:
            outer_add(quadratic, linear, p, 1)
            linear = [(x + y) % 3 for x, y in zip(linear, p)]
        else:
            # (1+L+Q)(1-p+p tensor p) modulo degree 3.
            outer_add(quadratic, linear, p, -1)
            outer_add(quadratic, p, p, 1)
            linear = [(x - y) % 3 for x, y in zip(linear, p)]
    return linear, quadratic


def run(relators: list[list[int]], norms: list[list[int]]) -> dict[str, Any]:
    rs_words, rs_meta = base.build_rs(relators)
    _, pair_id, pair_words = base.schreier_pairs()
    norm_rs: list[list[int]] = []
    for norm in norms:
        row, end = base.rewrite_rs(norm, pair_id, 0)
        if end != 0:
            raise ValueError("norm does not close in C2^5 quotient")
        norm_rs.append(row)
    width = int(rs_meta["generator_count"])
    rel_vectors = [base.exponent_vector(row, width) for row in rs_words]
    linear_echelon = base.row_basis_mod3([[x % 3 for x in row] for row in rel_vectors], width)
    linear_null = base.nullspace_mod3(linear_echelon, width)
    if len(linear_null) != 10:
        raise ValueError("linear W dimension drift")
    # The ten independent right-null functionals evaluate a generator word
    # to its coordinates in W.  Thus the i-th column is p_i.
    columns = [[linear_null[j][i] for j in range(10)] for i in range(width)]
    if len(base.row_basis_mod3(columns, 10)) != 10:
        raise ValueError("Magnus W coordinate map is not onto")
    rel_q: list[list[int]] = []
    for word in rs_words:
        linear, q = magnus2(word, columns, 10)
        if any(linear):
            raise ValueError("RS relator linear Magnus term is nonzero")
        rel_q.append(q)
    norm_q: list[list[int]] = []
    for word in norm_rs:
        linear, q = magnus2(word, columns, 10)
        if any(linear):
            raise ValueError("norm linear Magnus term is nonzero")
        norm_q.append(q)
    q_echelon = base.row_basis_mod3(rel_q, 100)
    q_null = base.nullspace_mod3(q_echelon, 100)
    selected: tuple[int, list[int], list[int]] | None = None
    for basis_index, h in enumerate(q_null):
        pairings = [sum(a * b for a, b in zip(q, h)) % 3 for q in norm_q]
        witness = next((i for i, x in enumerate(pairings) if x), None)
        if witness is not None:
            selected = (basis_index, h, pairings)
            break
    if selected is None:
        status = "UNKNOWN_ALLPASS_MAGNUS2_LANE"
        basis_index = None
        functional = []
        pairings = [0] * len(norm_q)
        witness = None
    else:
        basis_index, functional, pairings = selected
        witness = next(i for i, x in enumerate(pairings) if x)
        status = "B4_A_SIDE_MAGNUS2_FUNCTIONAL_CERTIFICATE"
    return {
        "schema": "d972-b4-u-magnus2-functional/v1",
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
        "linear_dimension": 10,
        "quadratic_dimension": 100,
        "linear_rank_mod3": len(linear_echelon),
        "linear_nullity": len(linear_null),
        "magnus_generator_columns_sha256": base.digest(columns),
        "quadratic_relator_rows_sha256": base.digest(rel_q),
        "quadratic_norm_rows_sha256": base.digest(norm_q),
        "quadratic_relator_rank_mod3": len(q_echelon),
        "quadratic_functional_nullity": len(q_null),
        "quadratic_null_basis_index": basis_index,
        "quadratic_functional": functional,
        "norm_pairings_mod3": pairings,
        "witness_index": None if witness is None else witness + 1,
        "witness_norm_word": None if witness is None else norms[witness],
        "witness_norm_sha256": None if witness is None else base.digest(norms[witness]),
        "witness_rs_word": None if witness is None else norm_rs[witness],
        "witness_pairing_mod3": None if witness is None else pairings[witness],
        "norm_count": len(norms),
        "norm_linear_zero": True,
        "finite_quotient": "core_U([K,K]K^3 Magnus2)",
        "kernel_characteristic": False,
        "finite_U_quotient_via_core": True,
        "proof_level": "FINITE_DEGREE2_MAGNUS_FUNCTIONAL_REPLAY_REQUIRED",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=base.DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=base.DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=base.DEFAULT_WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, raw_sha, _ = base.load_inputs(args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    base.selftest(relators, norms)
    result = run(relators, norms)
    result["word_key_artifact_raw_sha256"] = raw_sha
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in
                      ("status", "linear_dimension", "quadratic_relator_rank_mod3",
                       "quadratic_functional_nullity", "witness_index",
                       "witness_pairing_mod3")}, sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_MAGNUS2_FUNCTIONAL_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
