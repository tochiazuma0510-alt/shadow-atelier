#!/usr/bin/env python3
"""Independent replay of the canonical K_ab receipt (v2).

This is intentionally a fresh checker, not an import of the v1 checker or
producer.  GAP CosetTable entries are 1-based; the v1 checker initialized the
replay cursor with a Python 0-based value, so it rejected the valid archived
receipt at relator 0.  This checker validates the regular C2^5 table, replays
all 158 relators, rebuilds the 4695-by-132 exponent matrix, and recomputes
the exact integer Smith data.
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
        image = IMAGES[abs(letter) - 1]
        out = [a ^ b for a, b in zip(out, image)]
    return tuple(out)


def fail(message: str) -> None:
    raise ValueError(message)


def validate_action(receipt: dict, relators: list[list[int]]) -> list[list[int]]:
    if receipt.get("schema") != "d972-b4-u-kernel32-ab/v1":
        fail("schema drift")
    if receipt.get("source_sha256") != SOURCE_SHA or receipt.get("relator_sha256") != RELATOR_SHA:
        fail("canonical digest pin drift")
    if receipt.get("target_type") != "C2^5" or receipt.get("target_order") != 32:
        fail("target pin drift")
    if receipt.get("relators_killed") is not True or receipt.get("coset_count") != 32:
        fail("map/coset metadata drift")
    if receipt.get("generator_image_bits") != [list(x) for x in IMAGES]:
        fail("target image bits drift")
    table = receipt.get("coset_table")
    if not isinstance(table, list) or len(table) != 12 or any(len(row) != 32 for row in table):
        fail("coset table shape drift")
    if sha(cj(table).encode()) != receipt.get("coset_table_sha256"):
        fail("coset table digest mismatch")
    for row in table:
        if sorted(row) != list(range(1, 33)):
            fail("coset table row is not a permutation")
    for i in range(6):
        plus, minus = table[2 * i], table[2 * i + 1]
        for c in range(32):
            if plus[minus[c] - 1] != c + 1 or minus[plus[c] - 1] != c + 1:
                fail(f"inverse table failure at generator {i + 1}")

    # GAP table values and cursor values are both 1-based.  This explicit
    # +1 is the material difference from the invalid v1 replay.
    for ri, word in enumerate(relators):
        if xor_word(word) != (0, 0, 0, 0, 0):
            fail(f"relator {ri} survives C2^5")
        for start in range(32):
            cursor = start + 1
            for letter in word:
                i = abs(letter) - 1
                row = 2 * i if letter > 0 else 2 * i + 1
                cursor = table[row][cursor - 1]
            if cursor != start + 1:
                fail(f"relator {ri} fails coset action at {start + 1}")

    labels: list[tuple[int, ...] | None] = [None] * 32
    labels[0] = (0, 0, 0, 0, 0)
    todo = deque([0])
    while todo:
        cursor = todo.popleft()
        current = labels[cursor]
        assert current is not None
        for i, image in enumerate(IMAGES):
            target = table[2 * i][cursor] - 1
            expected = tuple(a ^ b for a, b in zip(current, image))
            if labels[target] is None:
                labels[target] = expected
                todo.append(target)
            elif labels[target] != expected:
                fail("table is not the prescribed regular C2^5 action")
    if any(x is None for x in labels) or len(set(labels)) != 32:
        fail("table action is not regular")
    return table


def factorint(n: int) -> dict[int, int]:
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


def elementary_divisors(diagonal: list[int]) -> list[int]:
    out: list[int] = []
    for raw in diagonal:
        d = int(raw)
        if d == 0:
            out.append(0)
        elif abs(d) > 1:
            for prime, exponent in factorint(abs(d)).items():
                out.append(int(prime) ** int(exponent))
    return sorted(out)


def run(receipt_path: Path, output_path: Path) -> dict:
    raw = INPUT.read_bytes()
    if sha(raw) != SOURCE_SHA:
        fail("canonical input SHA drift")
    source = json.loads(raw.decode())
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        fail("canonical input schema drift")
    if source.get("rho_words") != RHO or source.get("all_relators_sha256") != RELATOR_SHA:
        fail("canonical input rho/relator drift")
    relators = source.get("all_relators")
    if not isinstance(relators, list) or len(relators) != 158:
        fail("canonical relator count drift")

    receipt_raw = receipt_path.read_bytes()
    receipt = json.loads(receipt_raw.decode())
    validate_action(receipt, relators)
    words = receipt.get("rrs_relator_words")
    if not isinstance(words, list) or len(words) != 4695:
        fail("RRS relator count drift")
    if receipt.get("rrs_generator_count") != 132:
        fail("RRS generator count drift")
    if any(not isinstance(word, list) or any(not isinstance(x, int) or x == 0 for x in word)
           for word in words):
        fail("RRS signed word shape drift")
    word_sha = sha(cj(words).encode())
    if word_sha != receipt.get("rrs_relator_words_sha256"):
        fail("RRS relator word digest mismatch")

    matrix_rows: list[list[int]] = []
    for word in words:
        row = [0] * 132
        for letter in word:
            row[abs(letter) - 1] += 1 if letter > 0 else -1
        matrix_rows.append(row)
    matrix_sha = sha(cj(matrix_rows).encode())
    smith = smith_normal_form(Matrix(matrix_rows), domain=ZZ)
    diagonal = [int(smith[i, i]) for i in range(min(smith.shape))]
    diagonal.extend([0] * (132 - len(diagonal)))
    invariants = elementary_divisors(diagonal)
    gap_invariants = sorted(int(x) for x in receipt.get("gap_abelian_invariants", []))
    if invariants != gap_invariants:
        fail(f"GAP/SymPy Smith mismatch: {invariants} != {gap_invariants}")
    result = {
        "schema": "d972-b4-u-kernel32-ab-check/v2",
        "status": "K_AB_TRIVIAL" if not invariants else "K_AB_NONTRIVIAL",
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
        "torsion_invariants": [x for x in invariants if x > 1],
        "free_rank": sum(x == 0 for x in invariants),
        "gap_abelian_invariants": gap_invariants,
        "matrix_shape": [len(matrix_rows), 132],
        "independent_snf_match": True,
        "coset_replay_cursor_base": 1,
    }
    output_path.write_text(cj(result) + "\n", encoding="utf-8")
    print("B4_U_KERNEL32_AB_CHECK_V2", f"status={result['status']}",
          f"invariants={invariants}", f"matrix_sha256={matrix_sha}",
          f"output={output_path}")
    return result


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("receipt", type=Path)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    try:
        run(args.receipt, args.output)
    except (AssertionError, KeyError, OSError, TypeError, ValueError) as exc:
        print(f"B4_U_KERNEL32_AB_CHECK_V2_ERROR {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
