#!/usr/bin/env python3
"""Search twisted metabelian affine images of the exact RS kernel.

For a character chi:K->C9 and zeta=4 in F19* (order 9), assign each
Schreier generator s_i the affine image (a_i,zeta^chi_i) in
F19 semidirect F19*.  Fox/translation rows of all 5056 relators are linear
over F19 in the a_i.  A right-null vector a which pairs nontrivially with
one exact norm is a finite K quotient witness; the core in U_M has finite
index because [U_M:K]=32.  All-pass search results remain UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import sys
from pathlib import Path
from typing import Any

try:
    import numpy as np
except ImportError:  # pragma: no cover - the pure-Python fallback is exact.
    np = None

sys.path.insert(0, str(Path(__file__).resolve().parent))
import d972_b4_u_mod3_functional_v1 as base


P = 19
ZETA = 4
WIDTH = 161


def integer_vector(word: list[int]) -> list[int]:
    out = [0] * WIDTH
    for letter in word:
        index = abs(letter) - 1
        if not 0 <= index < WIDTH:
            raise ValueError("RS generator index drift")
        out[index] += 1 if letter > 0 else -1
    return out


def solve_mod3(rows: list[list[int]], rhs: list[int]) -> list[int] | None:
    basis: dict[int, tuple[list[int], int]] = {}
    for raw, raw_rhs in zip(rows, rhs):
        row = [x % 3 for x in raw]
        value = raw_rhs % 3
        while len(row) < WIDTH:
            row.append(0)
        while True:
            pivot = next((i for i, x in enumerate(row) if x), None)
            if pivot is None:
                if value:
                    return None
                break
            prior = basis.get(pivot)
            if prior is None:
                if row[pivot] == 2:
                    row = [(2 * x) % 3 for x in row]
                    value = (2 * value) % 3
                basis[pivot] = (row, value)
                break
            factor = row[pivot]
            row = [(x - factor * y) % 3 for x, y in zip(row, prior[0])]
            value = (value - factor * prior[1]) % 3
    solution = [0] * WIDTH
    for pivot in sorted(basis, reverse=True):
        row, value = basis[pivot]
        solution[pivot] = (value - sum(row[j] * solution[j]
                                       for j in range(pivot + 1, WIDTH))) % 3
    return solution


def hensel_characters(rs_words: list[list[int]]) -> list[list[int]]:
    integer_rows = [integer_vector(word) for word in rs_words]
    mod3 = [[x % 3 for x in row] for row in integer_rows]
    basis: dict[int, list[int]] = {}
    for raw in mod3:
        row = list(raw)
        while True:
            pivot = next((i for i, x in enumerate(row) if x), None)
            if pivot is None:
                break
            prior = basis.get(pivot)
            if prior is None:
                if row[pivot] == 2:
                    row = [(2 * x) % 3 for x in row]
                basis[pivot] = row
                break
            factor = row[pivot]
            row = [(x - factor * y) % 3 for x, y in zip(row, prior)]
    pivots = sorted(basis)
    free = [i for i in range(WIDTH) if i not in set(pivots)]
    null: list[list[int]] = []
    for free_col in free:
        f = [0] * WIDTH
        f[free_col] = 1
        for pivot in reversed(pivots):
            row = basis[pivot]
            f[pivot] = (-sum(row[j] * f[j]
                             for j in range(pivot + 1, WIDTH))) % 3
        null.append(f)
    if len(null) != 10:
        raise ValueError("K_ab mod3 nullity drift")
    chars: list[list[int]] = []
    for f0 in null:
        af0 = [sum(a * b for a, b in zip(row, f0)) for row in integer_rows]
        if any(x % 3 for x in af0):
            raise ValueError("mod3 character drift")
        correction = solve_mod3(mod3, [-(x // 3) % 3 for x in af0])
        if correction is None:
            raise ValueError("Hensel character did not lift")
        f9 = [(a + 3 * b) % 9 for a, b in zip(f0, correction)]
        if any(sum(a * b for a, b in zip(row, f9)) % 9 for row in integer_rows):
            raise ValueError("Hensel character relation failure")
        chars.append(f9)
    return chars


def fox_row(word: list[int], lambdas: list[int]) -> tuple[list[int], int]:
    row = [0] * WIDTH
    prefix = 1
    for letter in word:
        index = abs(letter) - 1
        lam = lambdas[index]
        if letter > 0:
            row[index] = (row[index] + prefix) % P
            prefix = (prefix * lam) % P
        else:
            inv = pow(lam, -1, P)
            row[index] = (row[index] - prefix * inv) % P
            prefix = (prefix * inv) % P
    return row, prefix


def row_echelon_modp(rows: list[list[int]]) -> list[list[int]]:
    if np is not None:
        matrix = np.asarray(rows, dtype=np.int16) % P
        rank = 0
        row_count = matrix.shape[0]
        for col in range(WIDTH):
            candidates = np.flatnonzero(matrix[rank:, col])
            if len(candidates) == 0:
                continue
            pivot_row = rank + int(candidates[0])
            if pivot_row != rank:
                matrix[[rank, pivot_row]] = matrix[[pivot_row, rank]]
            inv = pow(int(matrix[rank, col]), -1, P)
            matrix[rank, :] = (matrix[rank, :] * inv) % P
            if rank + 1 < row_count:
                tail = matrix[rank + 1:, col].astype(np.int16)
                if np.any(tail):
                    matrix[rank + 1:, :] = (matrix[rank + 1:, :] -
                                             tail[:, None] * matrix[rank, :]) % P
            rank += 1
            if rank == row_count:
                break
        return [matrix[i, :].astype(int).tolist() for i in range(rank)]
    basis: dict[int, list[int]] = {}
    for raw in rows:
        row = [x % P for x in raw]
        while True:
            pivot = next((i for i, x in enumerate(row) if x), None)
            if pivot is None:
                break
            prior = basis.get(pivot)
            if prior is None:
                inv = pow(row[pivot], -1, P)
                basis[pivot] = [(inv * x) % P for x in row]
                break
            factor = row[pivot]
            row = [(x - factor * y) % P for x, y in zip(row, prior)]
    return [basis[i] for i in sorted(basis)]


def nullspace_modp(echelon: list[list[int]]) -> list[list[int]]:
    pivots = [next(i for i, x in enumerate(row) if x) for row in echelon]
    pset = set(pivots)
    out: list[list[int]] = []
    for free in [i for i in range(WIDTH) if i not in pset]:
        vector = [0] * WIDTH
        vector[free] = 1
        for pivot, row in reversed(list(zip(pivots, echelon))):
            vector[pivot] = (-sum(row[j] * vector[j]
                                   for j in range(pivot + 1, WIDTH))) % P
        out.append(vector)
    return out


def affine_rows(words: list[list[int]], lambdas: list[int]) -> list[list[int]]:
    rows: list[list[int]] = []
    for word in words:
        row, final = fox_row(word, lambdas)
        if final != 1:
            raise ValueError("character does not kill a relator/norm")
        rows.append(row)
    return rows


def character_candidates(chars: list[list[int]]) -> list[list[int]]:
    out: list[list[int]] = []
    seen: set[tuple[int, ...]] = set()
    def add(c: list[int]) -> None:
        key = tuple(x % 9 for x in c)
        if key not in seen:
            seen.add(key); out.append(list(key))
    for c in chars:
        add(c)
    for i in range(len(chars)):
        for j in range(i + 1, len(chars)):
            add([(a + b) % 9 for a, b in zip(chars[i], chars[j])])
            add([(a - b) % 9 for a, b in zip(chars[i], chars[j])])
    rng = random.Random(19720816)
    for _ in range(120):
        coeff = [rng.randrange(9) for _ in chars]
        add([sum(c * row[i] for c, row in zip(coeff, chars)) % 9
             for i in range(WIDTH)])
    return out


def run(relators: list[list[int]], norms: list[list[int]], max_candidates: int) -> dict[str, Any]:
    rs_words, rs_meta = base.build_rs(relators)
    _, pair_id, pair_words = base.schreier_pairs()
    norm_rs = []
    for norm in norms:
        row, end = base.rewrite_rs(norm, pair_id, 0)
        if end != 0:
            raise ValueError("norm not in K")
        norm_rs.append(row)
    chars = hensel_characters(rs_words)
    candidates = character_candidates(chars)
    character_basis_digest = base.digest(chars)
    tested: list[dict[str, int]] = []
    for char_index, coefficients in enumerate(candidates[:max_candidates]):
        print("B4_ALEXANDER_CANDIDATE_BEGIN index=", char_index,
              "of=", min(len(candidates), max_candidates), flush=True)
        lambdas = [pow(ZETA, c, P) for c in coefficients]
        rel_fox = affine_rows(rs_words, lambdas)
        echelon = row_echelon_modp(rel_fox)
        null = nullspace_modp(echelon)
        tested.append({"index": char_index, "rank": len(echelon), "nullity": len(null)})
        print("B4_ALEXANDER_CANDIDATE_RANK index=", char_index,
              "rank=", len(echelon), "nullity=", len(null), flush=True)
        # The universal affine coboundary already supplies one null vector;
        # nullity one cannot detect a word whose character is trivial.
        if len(null) <= 1:
            continue
        if not null:
            continue
        norm_fox = affine_rows(norm_rs, lambdas)
        for null_index, translation in enumerate(null):
            pairings = [sum(a * b for a, b in zip(row, translation)) % P
                        for row in norm_fox]
            witness = next((i for i, value in enumerate(pairings) if value), None)
            if witness is None:
                continue
            return {
                "schema": "d972-b4-u-alexander/v1",
                "status": "B4_A_SIDE_ALEXANDER_FUNCTIONAL_CERTIFICATE",
                "source_sha256": base.SOURCE_SHA,
                "relator_sha256": base.RELATOR_SHA,
                "rho_words_source": "universal_v2_canonical",
                "rho_words_sha256": base.RHO_SHA,
                "rho_words": [list(x) for x in base.RHO],
                "target_key_digest": base.TARGET_SHA,
                "frozen_tuple_sha256": base.TUPLE_SHA,
                "normalized_rows_sha256": base.ROWS_SHA,
                "roof_norm_words_sha256": base.NORM_SHA,
                "rs_generator_count": WIDTH,
                "rs_relator_count": len(rs_words),
                "rs_pair_words_sha256": base.digest(pair_words),
                "rs_relators_sha256": base.digest(rs_words),
                "rs_norm_words_sha256": base.digest(norm_rs),
                "prime": P,
                "zeta": ZETA,
                "zeta_order": 9,
                "character_basis_count": len(chars),
                "character_basis_sha256": character_basis_digest,
                "character_candidate_index": char_index,
                "character_coefficients_mod9": coefficients,
                "lambda_images_mod19": lambdas,
                "fox_relator_rows_sha256": base.digest(rel_fox),
                "fox_norm_rows_sha256": base.digest(norm_fox),
                "fox_relator_rank_mod19": len(echelon),
                "translation_nullity_mod19": len(null),
                "translation_null_basis_index": null_index,
                "tested_candidates": tested,
                "translation_images_mod19": translation,
                "affine_generator_images": [[translation[i], lambdas[i]]
                                             for i in range(WIDTH)],
                "norm_pairings_mod19": pairings,
                "witness_index": witness + 1,
                "witness_norm_word": norms[witness],
                "witness_rs_word": norm_rs[witness],
                "witness_pairing_mod19": pairings[witness],
                "norm_count": len(norms),
                "finite_quotient_via_core": True,
                "kernel_characteristic": False,
                "finite_quotient": "core_U(ker(K->AGL(1,19)))",
                "proof_level": "FINITE_AFFINE_ALEXANDER_REPLAY_REQUIRED",
            }
    return {
        "schema": "d972-b4-u-alexander/v1",
        "status": "UNKNOWN_ALLPASS_ALEXANDER_CANDIDATES",
        "source_sha256": base.SOURCE_SHA,
        "relator_sha256": base.RELATOR_SHA,
        "rho_words_source": "universal_v2_canonical",
        "rho_words_sha256": base.RHO_SHA,
        "rho_words": [list(x) for x in base.RHO],
        "target_key_digest": base.TARGET_SHA,
        "frozen_tuple_sha256": base.TUPLE_SHA,
        "normalized_rows_sha256": base.ROWS_SHA,
        "roof_norm_words_sha256": base.NORM_SHA,
        "rs_generator_count": WIDTH,
        "rs_relator_count": len(rs_words),
        "rs_pair_words_sha256": base.digest(pair_words),
        "rs_relators_sha256": base.digest(rs_words),
        "rs_norm_words_sha256": base.digest(norm_rs),
        "prime": P,
        "zeta": ZETA,
        "zeta_order": 9,
        "character_basis_count": len(chars),
        "character_basis_sha256": character_basis_digest,
        "candidate_count": len(candidates),
        "tested_candidates": tested,
        "finite_quotient_via_core": True,
        "kernel_characteristic": False,
        "proof_level": "FINITE_AFFINE_ALEXANDER_REPLAY_REQUIRED",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=base.DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=base.DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=base.DEFAULT_WORDS)
    parser.add_argument("--max-candidates", type=int, default=12)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, raw_sha, _ = base.load_inputs(args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    if args.max_candidates <= 0:
        raise ValueError("max-candidates must be positive")
    result = run(relators, norms, args.max_candidates)
    result["word_key_artifact_raw_sha256"] = raw_sha
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in
                      ("status", "candidate_count", "character_candidate_index",
                       "fox_relator_rank_mod19", "translation_nullity_mod19",
                       "witness_index", "witness_pairing_mod19") if k in result}, sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_ALEXANDER_FUNCTIONAL_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
