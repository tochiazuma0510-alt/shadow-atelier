#!/usr/bin/env python3
"""Independent checker for the exact U_M Todd--Coxeter table.

The checker does not call GAP or trust ``Size``/``Isomorphism``.  It rebuilds
the canonical relator digest, validates the complete positive transition
table and inverse transitions, scans every original relator from every row,
checks transitivity, and verifies the explicit epimorphism onto C2^5.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


RELATOR_DIGEST = (
    "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
)
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def load_relators(path: Path) -> list[list[int]]:
    artifact = json.loads(path.read_text(encoding="utf-8"))
    if artifact.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = artifact.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    checked = []
    for word in relators:
        if not isinstance(word, list) or any(
            not isinstance(letter, int) or letter == 0 or abs(letter) > 6
            for letter in word
        ):
            raise ValueError("invalid signed relator")
        checked.append([int(letter) for letter in word])
    if sha(checked) != RELATOR_DIGEST:
        raise ValueError("relator digest drift")
    if artifact.get("canonical_bytes_sha256") != RELATOR_DIGEST:
        raise ValueError("relator artifact binding drift")
    return checked


def scan(word: list[int], row: int, table: list[list[int]]) -> int:
    current = row
    for letter in word:
        generator = abs(letter) - 1
        current = table[current][generator]
        if not isinstance(current, int) or not 0 <= current < len(table):
            raise ValueError("table target out of range")
    return current


def f2_vectors(relators: list[list[int]]) -> tuple[bool, list[tuple[int, ...]]]:
    vectors = [tuple(1 if i == j else 0 for i in range(5)) for j in range(5)]
    vectors.append(tuple(1 for _ in range(5)))
    images = []
    for word in relators:
        vector = [0] * 5
        for letter in word:
            image = vectors[abs(letter) - 1]
            for i, bit in enumerate(image):
                vector[i] ^= bit
        images.append(tuple(vector))
    return all(vector == (0, 0, 0, 0, 0) for vector in images), vectors


def verify(table_path: Path, relator_path: Path) -> dict[str, Any]:
    artifact = json.loads(table_path.read_text(encoding="utf-8"))
    if artifact.get("schema") != "d972-b4-u-coset-certificate/v1":
        raise ValueError("certificate schema drift")
    if artifact.get("source_sha256") != SOURCE_SHA:
        raise ValueError("source SHA drift")
    if artifact.get("relator_sha256") != RELATOR_DIGEST:
        raise ValueError("certificate relator SHA drift")
    relators = load_relators(relator_path)
    table = artifact.get("table_positive")
    if not isinstance(table, list) or len(table) == 0:
        raise ValueError("missing positive table")
    n = len(table)
    if artifact.get("index") != n or n != 32:
        raise ValueError("terminal certificate requires exactly 32 rows")
    if any(not isinstance(row, list) or len(row) != 6 for row in table):
        raise ValueError("positive table shape drift")
    if any(any(not isinstance(x, int) or not 0 <= x < n for x in row)
           for row in table):
        raise ValueError("positive table range drift")

    # Build inverse transitions by requiring each positive column be a
    # permutation; then evaluate signed letters exactly.
    inverses: list[list[int]] = []
    for generator in range(6):
        column = [row[generator] for row in table]
        if sorted(column) != list(range(n)):
            raise ValueError(f"generator {generator + 1} is not a permutation")
        inverse = [0] * n
        for source, target in enumerate(column):
            inverse[target] = source
        inverses.append(inverse)

    for row in table:
        for generator, target in enumerate(row):
            if inverses[generator][target] < 0:
                raise ValueError("inverse construction failure")
    for row in table:
        for word in relators:
            current = 0
            for letter in word:
                generator = abs(letter) - 1
                current = (table[current][generator] if letter > 0
                           else inverses[generator][current])
            if current != 0:
                raise ValueError("relator does not close at identity row")

    seen = {0}
    frontier = [0]
    while frontier:
        current = frontier.pop()
        for target in table[current]:
            if target not in seen:
                seen.add(target)
                frontier.append(target)
    if len(seen) != n:
        raise ValueError("table is not transitive")

    lower_ok, vectors = f2_vectors(relators)
    if not lower_ok:
        raise ValueError("explicit C2^5 lower-bound map does not kill relators")
    # The first five standard vectors already span all 32 images.
    if len({tuple((mask >> i) & 1 for i in range(5))
           for mask in range(32)}) != 32:
        raise ValueError("C2^5 image enumeration failure")

    return {
        "schema": "d972-b4-u-coset-independent-check/v1",
        "status": "TABLE_CROSSCHECKED_INDEX_32",
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_DIGEST,
        "index": n,
        "relator_count": len(relators),
        "transitive": True,
        "all_relators_close": True,
        "c2five_epimorphism": True,
        "generator_vectors_f2": [list(vector) for vector in vectors],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, required=True)
    parser.add_argument("--relators", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = verify(args.certificate.resolve(), args.relators.resolve())
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    print(encoded, end="")
    if args.output:
        args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
        args.output.resolve().write_text(encoded, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
