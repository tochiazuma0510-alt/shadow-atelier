#!/usr/bin/env python3
"""Build the ordinary 161-generator RS mod-3 affine audit for B4.

The six-generator presentation has the pinned epimorphism to C2^5 with
generator masks (1,2,4,8,16,31).  This program constructs the ordinary
Reidemeister--Schreier presentation of its kernel from all 158 original
relators and row-reduces the exponent-sum matrix over F3.  A nonzero linear
functional on the resulting kernel quotient would be a finite affine
quotient witness for a nontrivial rho-norm.

The result is deliberately fail-closed: if every norm is in the RS rowspace,
the receipt is UNKNOWN, not a B4-B conclusion.  The checker has an
independent copy of the construction and does not import this module.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_ARTIFACT_SHA = "e020f40187f89995d5cc6f71a4cbbb74d94e12cec02807d2ed6948605cdfc3d5"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
WORD_FILE_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
WORD_ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
GEN_BITS = (1, 2, 4, 8, 16, 31)
RHO = (
    (-6, -5, -3),
    (3,),
    (5,),
    (-3, -2, -1),
    (-5, -4, -1),
    (1,),
)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha_value(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def free_reduce(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if letter == 0 or abs(letter) > 6:
            raise ValueError("signed F6 word alphabet drift")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def free_reduce_rs(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if letter == 0:
            raise ValueError("zero RS letter")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def load_relators(path: Path) -> tuple[list[list[int]], str]:
    raw = path.read_bytes()
    if sha_bytes(raw) not in (SOURCE_SHA, RELATOR_ARTIFACT_SHA):
        raise ValueError("canonical relator artifact SHA drift")
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    checked = [free_reduce([int(x) for x in word]) for word in relators]
    if sha_value(checked) != RELATOR_SHA:
        raise ValueError("relator digest drift")
    if obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("relator artifact binding drift")
    return checked, SOURCE_SHA


def load_words(path: Path) -> tuple[list[list[int]], dict[str, Any], str]:
    raw = path.read_bytes()
    if sha_bytes(raw) != WORD_FILE_SHA:
        raise ValueError("word artifact file SHA drift")
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-word-key-artifact/v1" or obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if obj.get("source_target_key_digest") != TARGET_SHA:
        raise ValueError("word target digest drift")
    if obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word tuple digest drift")
    rows = obj.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        raise ValueError("word row count drift")
    if obj.get("canonical_bytes_sha256") != sha_value(rows) or sha_value(rows) != WORD_ROWS_SHA:
        raise ValueError("word row digest drift")
    checked: list[list[int]] = []
    for index, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        f2 = row[2]
        if f2 == "":
            if index not in (0, 891):
                raise ValueError("unexpected legacy empty word")
            checked.append([])
        elif isinstance(f2, list):
            checked.append([int(x) for x in f2])
        else:
            raise ValueError("word row alphabet drift")
    return checked, obj, sha_bytes(raw)


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        out.extend(image)
    return free_reduce(out)


def exact_norm(f2_word: list[int]) -> list[int]:
    marked: list[int] = []
    for letter in f2_word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof word is not an F2 word")
        marked.append(1 if letter > 0 and abs(letter) == 1 else
                     -1 if letter < 0 and abs(letter) == 1 else
                     4 if letter > 0 else -4)
    marked = free_reduce(marked)
    orbit: list[list[int]] = []
    current = marked
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    result: list[int] = []
    for current in reversed(orbit):
        result = free_reduce(result + current)
    return result


def pair_index() -> tuple[dict[tuple[int, int], int | None], int]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    result: dict[tuple[int, int], int | None] = {}
    count = 0
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            raw = reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])]
            reduced = free_reduce(raw)
            if reduced:
                count += 1
                result[(mask, gen)] = count
            else:
                result[(mask, gen)] = None
    if count != 161:
        raise ValueError("ordinary RS generator count drift")
    return result, count


def rs_rewrite(start: int, word: list[int], pairs: dict[tuple[int, int], int | None]) -> tuple[list[int], int]:
    mask = start
    rewritten: list[int] = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
            ident = pairs[(mask, gen)]
            if ident is not None:
                rewritten.append(ident)
            mask ^= bit
        else:
            mask ^= bit
            ident = pairs[(mask, gen)]
            if ident is not None:
                rewritten.append(-ident)
    return free_reduce_rs(rewritten), mask


def exponent_vector(word: list[int], modulus: int = 3) -> dict[int, int]:
    result: dict[int, int] = {}
    for letter in word:
        index = abs(letter) - 1
        value = (result.get(index, 0) + (1 if letter > 0 else -1)) % modulus
        if value:
            result[index] = value
        elif index in result:
            del result[index]
    return result


def row_reduce(rows: list[dict[int, int]], dimension: int) -> dict[int, dict[int, int]]:
    pivots: dict[int, dict[int, int]] = {}
    for source in rows:
        row = dict(source)
        while row:
            pivot = min(row)
            if pivot not in pivots:
                if row[pivot] == 2:
                    row = {key: (3 - value) % 3 for key, value in row.items()}
                pivots[pivot] = row
                break
            coefficient = row[pivot]
            base = pivots[pivot]
            for key, value in base.items():
                reduced = (row.get(key, 0) - coefficient * value) % 3
                if reduced:
                    row[key] = reduced
                elif key in row:
                    del row[key]
    if len(pivots) > dimension:
        raise ValueError("row rank exceeds dimension")
    return pivots


def reduce_vector(vector: dict[int, int], pivots: dict[int, dict[int, int]]) -> dict[int, int]:
    row = dict(vector)
    while row:
        pivot = min(row)
        base = pivots.get(pivot)
        if base is None:
            return row
        coefficient = row[pivot]
        for key, value in base.items():
            reduced = (row.get(key, 0) - coefficient * value) % 3
            if reduced:
                row[key] = reduced
            elif key in row:
                del row[key]
    return row


def null_functionals(pivots: dict[int, dict[int, int]], dimension: int) -> list[list[int]]:
    free = [i for i in range(dimension) if i not in pivots]
    functionals: list[list[int]] = []
    for free_column in free:
        result = [0] * dimension
        result[free_column] = 1
        for pivot in sorted(pivots, reverse=True):
            row = pivots[pivot]
            result[pivot] = (-sum(value * result[key] for key, value in row.items()
                                   if key != pivot)) % 3
        if any(sum(value * result[key] for key, value in row.items()) % 3
               for row in pivots.values()):
            raise ValueError("null functional construction drift")
        functionals.append(result)
    return functionals


def dot(functional: list[int], vector: dict[int, int]) -> int:
    return sum(functional[key] * value for key, value in vector.items()) % 3


def build(relator_path: Path, word_path: Path) -> dict[str, Any]:
    relators, source_sha = load_relators(relator_path)
    f2_rows, word_obj, word_sha = load_words(word_path)
    pairs, generator_count = pair_index()
    rs_rows: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            rewritten, end = rs_rewrite(start, relator, pairs)
            if end != start:
                raise ValueError("original relator does not close in C2^5 action")
            rs_rows.append(rewritten)
    if len(rs_rows) != 32 * len(relators):
        raise ValueError("RS relator count drift")
    exponent_rows = [exponent_vector(word) for word in rs_rows]
    pivots = row_reduce(exponent_rows, generator_count)
    functionals = null_functionals(pivots, generator_count)
    norms: list[list[int]] = []
    norm_vectors: list[dict[int, int]] = []
    nonzero: list[dict[str, Any]] = []
    for index, f2_word in enumerate(f2_rows):
        norm = exact_norm(f2_word)
        rewritten, end = rs_rewrite(0, norm, pairs)
        if end != 0:
            raise ValueError("rho norm does not close in C2^5 action")
        vector = exponent_vector(rewritten)
        norms.append(norm)
        norm_vectors.append(vector)
        residual = reduce_vector(vector, pivots)
        if residual:
            functional_index = next((i for i, functional in enumerate(functionals)
                                     if dot(functional, vector)), None)
            if functional_index is None:
                raise ValueError("rowspace/functionals inconsistency")
            nonzero.append({
                "index": index,
                "m": word_obj["rows"][index][0],
                "key": word_obj["rows"][index][1],
                "norm_word": norm,
                "rs_vector": rewritten,
                "residual": residual,
                "functional_index": functional_index,
                "functional": functionals[functional_index],
                "dot_mod3": dot(functionals[functional_index], vector),
            })
    rank = len(pivots)
    result: dict[str, Any] = {
        "schema": "d972-b4-rs-affine-mod3/v1",
        "status": ("B4_A_CANDIDATE_AFFINE_RS_MOD3" if nonzero
                   else "UNKNOWN_NO_MOD3_RS_NORM_FUNCTIONAL"),
        "proof_model": "ordinary RS kernel quotient K/[K,K]K^3 over F3",
        "source_sha256": source_sha,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": word_sha,
        "word_rows_sha256": WORD_ROWS_SHA,
        "original_relator_count": len(relators),
        "coset_count": 32,
        "rs_generator_count": generator_count,
        "rs_relator_count": len(rs_rows),
        "rs_relator_words_sha256": sha_value(rs_rows),
        "exponent_rows_sha256": sha_value(exponent_rows),
        "modulus": 3,
        "rank_mod3": rank,
        "nullity_mod3": generator_count - rank,
        "norm_count": len(norms),
        "nonzero_norm_count": len(nonzero),
        "witnesses": nonzero,
        "functional_basis_sha256": sha_value(functionals),
        "norm_words_sha256": sha_value(norms),
        "norm_vectors_sha256": sha_value(norm_vectors),
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--relators", type=Path,
                        default=Path("ci/out/d972_b4_u_relators_v1.json"))
    parser.add_argument("--words", type=Path,
                        default=Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = build(args.relators.resolve(), args.words.resolve())
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.resolve().write_text(encoded, encoding="utf-8")
    print(json.dumps({key: result[key] for key in (
        "status", "rs_generator_count", "rs_relator_count", "rank_mod3",
        "nullity_mod3", "norm_count", "nonzero_norm_count")}, sort_keys=True))
    return 0 if result["status"] == "B4_A_CANDIDATE_AFFINE_RS_MOD3" else 2


if __name__ == "__main__":
    raise SystemExit(main())
