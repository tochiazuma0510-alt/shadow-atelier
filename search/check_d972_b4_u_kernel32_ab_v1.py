#!/usr/bin/env python3
"""Independent integer-matrix checker for the canonical kernel K.

The GAP producer emits only a presentation receipt.  This checker validates
the canonical input pins and 32-point regular C2^5 coset action, rebuilds the
RRS exponent-sum matrix from signed words, and computes exact Smith data over
Z with SymPy.  GAP's ``AbelianInvariants`` convention (prime-power elementary
divisors plus zero free factors) is reconstructed independently.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import deque
from pathlib import Path

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

INPUT = Path("search/certs/d972_b4_p2_magnus_input_v2_20260816.json")
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
RHO = [[-6, -5, -3], [3], [5], [-3, -2, -1], [-5, -4, -1], [1]]
IMAGES = [
    (1, 0, 0, 0, 0),
    (0, 1, 0, 0, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1),
    (1, 1, 1, 1, 1),
]


def cj(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def xor_word(word: list[int]) -> tuple[int, ...]:
    out = [0] * 5
    for letter in word:
        for j, bit in enumerate(IMAGES[abs(letter) - 1]):
            out[j] ^= bit
    return tuple(out)


def validate_action(receipt: dict, relators: list[list[int]]) -> list[list[int]]:
    if receipt.get("schema") != "d972-b4-u-kernel32-ab/v1":
        raise ValueError("schema drift")
    if receipt.get("source_sha256") != SOURCE_SHA or receipt.get("relator_sha256") != RELATOR_SHA:
        raise ValueError("canonical digest pin drift")
    if receipt.get("target_type") != "C2^5" or receipt.get("target_order") != 32:
        raise ValueError("target pin drift")
    if receipt.get("relators_killed") is not True or receipt.get("coset_count") != 32:
        raise ValueError("map/coset metadata drift")
    if receipt.get("generator_image_bits") != [list(x) for x in IMAGES]:
        raise ValueError("target image bits drift")
    table = receipt.get("coset_table")
    if not isinstance(table, list) or len(table) != 12 or any(len(row) != 32 for row in table):
        raise ValueError("coset table shape drift")
    if sha(cj(table).encode()) != receipt.get("coset_table_sha256"):
        raise ValueError("coset table digest mismatch")
    for row in table:
        if sorted(row) != list(range(1, 33)):
            raise ValueError("coset table row is not a permutation")
    for i in range(6):
        plus, minus = table[2 * i], table[2 * i + 1]
        for c in range(32):
            if plus[minus[c] - 1] != c + 1 or minus[plus[c] - 1] != c + 1:
                raise ValueError(f"inverse table failure at generator {i + 1}")

    # Every defining relator must close every coset, while independently
    # killing the prescribed target vector.
    for ri, word in enumerate(relators):
        if xor_word(word) != (0, 0, 0, 0, 0):
            raise ValueError(f"relator {ri} survives C2^5")
        for start in range(32):
            c = start
            for letter in word:
                i = abs(letter) - 1
                c = table[2 * i if letter > 0 else 2 * i + 1][c - 1]
            if c != start + 1:
                raise ValueError(f"relator {ri} fails coset action at {start + 1}")

    labels: list[tuple[int, ...] | None] = [None] * 32
    labels[0] = (0, 0, 0, 0, 0)
    todo = deque([0])
    while todo:
        c = todo.popleft()
        assert labels[c] is not None
        for i, image in enumerate(IMAGES):
            d = table[2 * i][c] - 1
            expected = tuple(a ^ b for a, b in zip(labels[c], image))
            if labels[d] is None:
                labels[d] = expected
                todo.append(d)
            elif labels[d] != expected:
                raise ValueError("table is not the prescribed regular C2^5 action")
    if any(x is None for x in labels) or len(set(labels)) != 32:
        raise ValueError("table action is not regular")
    return table


def elementary_divisors(diagonal: list[int]) -> list[int]:
    """Match GAP AbelianInvariantsOfList, including zero free factors."""
    out: list[int] = []
    for raw in diagonal:
        d = int(raw)
        if d == 0:
            out.append(0)
        elif abs(d) > 1:
            n = abs(d)
            for prime, exponent in factorint(n).items():
                out.append(int(prime) ** int(exponent))
    return sorted(out)


def factorint(n: int) -> dict[int, int]:
    # Small local exact factorization avoids relying on a GAP/SNF helper.
    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def run(receipt_path: Path, output_path: Path) -> dict:
    raw = INPUT.read_bytes()
    if sha(raw) != SOURCE_SHA:
        raise ValueError("canonical input SHA drift")
    source = json.loads(raw.decode())
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("canonical input schema drift")
    if source.get("rho_words") != RHO or source.get("all_relators_sha256") != RELATOR_SHA:
        raise ValueError("canonical input rho/relator drift")
    relators = source.get("all_relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("canonical relator count drift")
    receipt_raw = receipt_path.read_bytes()
    receipt = json.loads(receipt_raw.decode())
    table = validate_action(receipt, relators)

    words = receipt.get("rrs_relator_words")
    if not isinstance(words, list) or len(words) != 4695:
        raise ValueError("RRS relator count drift")
    if receipt.get("rrs_generator_count") != 132:
        raise ValueError("RRS generator count drift")
    if any(not isinstance(word, list) or any(not isinstance(x, int) or x == 0 for x in word)
           for word in words):
        raise ValueError("RRS signed word shape drift")
    word_sha = sha(cj(words).encode())
    if word_sha != receipt.get("rrs_relator_words_sha256"):
        raise ValueError("RRS relator word digest mismatch")

    matrix_rows: list[list[int]] = []
    for word in words:
        row = [0] * 132
        for letter in word:
            row[abs(letter) - 1] += 1 if letter > 0 else -1
        matrix_rows.append(row)
    matrix_sha = sha(cj(matrix_rows).encode())
    matrix = Matrix(matrix_rows)
    smith = smith_normal_form(matrix, domain=ZZ)
    diagonal = [int(smith[i, i]) for i in range(min(smith.shape))]
    # Rectangular 4695x132 matrices have 132 diagonal entries; explicit zeros
    # beyond the rank are the free factors in the abelianization.
    diagonal.extend([0] * (132 - len(diagonal)))
    invariants = elementary_divisors(diagonal)
    gap_invariants = [int(x) for x in receipt.get("gap_abelian_invariants", [])]
    if invariants != sorted(gap_invariants):
        raise ValueError(f"GAP/SymPy Smith mismatch: {invariants} != {gap_invariants}")
    torsion = [x for x in invariants if x > 1]
    free_rank = sum(x == 0 for x in invariants)
    status = "K_AB_TRIVIAL" if not invariants else "K_AB_NONTRIVIAL"
    result = {
        "schema": "d972-b4-u-kernel32-ab-check/v1",
        "status": status,
        "proof_level": "EXACT_INTEGER_SNF_CROSSCHECK",
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "producer_receipt_sha256": sha(receipt_raw),
        "coset_table_sha256": receipt["coset_table_sha256"],
        "coset_count": 32,
        "rrs_generator_count": 132,
        "rrs_relator_count": 4695,
        "rrs_relator_words_sha256": word_sha,
        "exponent_sum_matrix_sha256": matrix_sha,
        "smith_diagonal_sha256": sha(cj(diagonal).encode()),
        "abelian_invariants": invariants,
        "torsion_invariants": torsion,
        "free_rank": free_rank,
        "gap_abelian_invariants": gap_invariants,
        "matrix_shape": [len(matrix_rows), 132],
        "independent_snf_match": True,
    }
    output_path.write_text(cj(result) + "\n", encoding="utf-8")
    print(
        "B4_U_KERNEL32_AB_CHECK",
        f"status={status}",
        f"invariants={invariants}",
        f"matrix_sha256={matrix_sha}",
        f"output={output_path}",
    )
    return result


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("receipt", type=Path)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    try:
        run(args.receipt, args.output)
    except (AssertionError, KeyError, OSError, TypeError, ValueError) as exc:
        print(f"B4_U_KERNEL32_AB_CHECK_ERROR {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
