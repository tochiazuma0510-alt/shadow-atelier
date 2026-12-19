#!/usr/bin/env python3
"""Independent checker for the ordinary B4 RS mod-3 affine receipt.

This file intentionally duplicates the small signed-word, Schreier, and
F3-row-reduction routines instead of importing the producer or any GAP
output.  A claimed witness is accepted only when its 161 coefficients kill
all 5056 original RS relator rows and pair nontrivially with a pinned exact
rho-norm.  A receipt with no witness remains UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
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
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha_value(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def reduce_word(word: list[int]) -> list[int]:
    result: list[int] = []
    for letter in word:
        if not isinstance(letter, int) or letter == 0 or abs(letter) > 6:
            raise ValueError("signed F6 alphabet drift")
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def reduce_rs_word(word: list[int]) -> list[int]:
    result: list[int] = []
    for letter in word:
        if not isinstance(letter, int) or letter == 0:
            raise ValueError("zero RS letter")
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return result


def load_inputs(relator_path: Path, word_path: Path) -> tuple[list[list[int]], list[list[int]], dict[str, Any]]:
    relator_raw = relator_path.read_bytes()
    if sha_bytes(relator_raw) not in (SOURCE_SHA, RELATOR_ARTIFACT_SHA):
        raise ValueError("canonical relator artifact SHA drift")
    relator_obj = json.loads(relator_raw.decode("utf-8"))
    if relator_obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = [reduce_word([int(x) for x in word]) for word in relator_obj.get("relators", [])]
    if len(relators) != 158 or sha_value(relators) != RELATOR_SHA:
        raise ValueError("relator digest/count drift")
    if relator_obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("relator binding drift")
    word_raw = word_path.read_bytes()
    if sha_bytes(word_raw) != WORD_FILE_SHA:
        raise ValueError("word artifact file SHA drift")
    word_obj = json.loads(word_raw.decode("utf-8"))
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1" or word_obj.get("count") != 972:
        raise ValueError("word schema/count drift")
    if word_obj.get("source_target_key_digest") != TARGET_SHA or word_obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word source pin drift")
    rows = word_obj.get("rows")
    if not isinstance(rows, list) or len(rows) != 972 or word_obj.get("canonical_bytes_sha256") != sha_value(rows):
        raise ValueError("word rows digest drift")
    f2_words: list[list[int]] = []
    for index, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        if row[2] == "":
            if index not in (0, 891):
                raise ValueError("unexpected legacy empty row")
            f2_words.append([])
        else:
            f2_words.append([int(x) for x in row[2]])
    if sha_value(rows) != WORD_ROWS_SHA:
        raise ValueError("word row canonical digest drift")
    return relators, f2_words, word_obj


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        out.extend(image)
    return reduce_word(out)


def norm_word(f2: list[int]) -> list[int]:
    marked: list[int] = []
    for letter in f2:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("F2 word alphabet drift")
        marked.append((1 if letter > 0 else -1) if abs(letter) == 1 else
                     (4 if letter > 0 else -4))
    marked = reduce_word(marked)
    orbit: list[list[int]] = []
    current = marked
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out: list[int] = []
    for current in reversed(orbit):
        out = reduce_word(out + current)
    return out


def pair_ids() -> tuple[dict[tuple[int, int], int | None], int]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    pairs: dict[tuple[int, int], int | None] = {}
    count = 0
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            raw = reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])]
            if reduce_word(raw):
                count += 1
                pairs[(mask, gen)] = count
            else:
                pairs[(mask, gen)] = None
    return pairs, count


def rewrite(start: int, word: list[int], pairs: dict[tuple[int, int], int | None]) -> tuple[list[int], int]:
    mask = start
    out: list[int] = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
            ident = pairs[(mask, gen)]
            if ident is not None:
                out.append(ident)
            mask ^= bit
        else:
            mask ^= bit
            ident = pairs[(mask, gen)]
            if ident is not None:
                out.append(-ident)
    return reduce_rs_word(out), mask


def vector(word: list[int]) -> dict[int, int]:
    result: dict[int, int] = {}
    for letter in word:
        key = abs(letter) - 1
        value = (result.get(key, 0) + (1 if letter > 0 else -1)) % 3
        if value:
            result[key] = value
        elif key in result:
            del result[key]
    return result


def echelon(rows: list[dict[int, int]]) -> dict[int, dict[int, int]]:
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
    return pivots


def reduce_vector(row: dict[int, int], pivots: dict[int, dict[int, int]]) -> dict[int, int]:
    row = dict(row)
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


def build_and_scan(relators: list[list[int]], f2_words: list[list[int]]) -> dict[str, Any]:
    pairs, generator_count = pair_ids()
    rs_rows: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            rewritten, end = rewrite(start, relator, pairs)
            if end != start:
                raise ValueError("relator fails regular C2^5 action")
            rs_rows.append(rewritten)
    rows = [vector(word) for word in rs_rows]
    pivots = echelon(rows)
    norm_words: list[list[int]] = []
    norm_vectors: list[dict[int, int]] = []
    outside: list[tuple[int, dict[int, int], list[int]]] = []
    for index, f2 in enumerate(f2_words):
        norm = norm_word(f2)
        rewritten, end = rewrite(0, norm, pairs)
        if end != 0:
            raise ValueError("norm fails regular C2^5 action")
        value = vector(rewritten)
        norm_words.append(norm)
        norm_vectors.append(value)
        residual = reduce_vector(value, pivots)
        if residual:
            outside.append((index, residual, rewritten))
    result = {
        "rs_rows": rs_rows,
        "rs_vectors": rows,
        "pivots": pivots,
        "generator_count": generator_count,
        "norm_words": norm_words,
        "norm_vectors": norm_vectors,
        "outside": outside,
    }
    return result


def verify(receipt_path: Path, relator_path: Path, word_path: Path) -> dict[str, Any]:
    relators, f2_words, word_obj = load_inputs(relator_path, word_path)
    receipt_raw = receipt_path.read_bytes()
    receipt = json.loads(receipt_raw.decode("utf-8"))
    if receipt.get("schema") != "d972-b4-rs-affine-mod3/v1":
        raise ValueError("receipt schema drift")
    built = build_and_scan(relators, f2_words)
    rs_rows = built["rs_rows"]
    outside = built["outside"]
    expected_status = ("B4_A_CANDIDATE_AFFINE_RS_MOD3" if outside
                       else "UNKNOWN_NO_MOD3_RS_NORM_FUNCTIONAL")
    for key, value in {
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": WORD_FILE_SHA,
        "word_rows_sha256": WORD_ROWS_SHA,
        "original_relator_count": 158,
        "coset_count": 32,
        "rs_generator_count": built["generator_count"],
        "rs_relator_count": len(rs_rows),
        "rs_relator_words_sha256": sha_value(rs_rows),
        "exponent_rows_sha256": sha_value(built["rs_vectors"]),
        "rank_mod3": len(built["pivots"]),
        "nullity_mod3": built["generator_count"] - len(built["pivots"]),
        "norm_count": len(f2_words),
        "nonzero_norm_count": len(outside),
    }.items():
        if receipt.get(key) != value:
            raise ValueError(f"receipt field drift: {key}")
    if receipt.get("status") != expected_status:
        raise ValueError("receipt status is not derivable from independent replay")
    claimed = receipt.get("witnesses")
    if not isinstance(claimed, list) or len(claimed) != len(outside):
        raise ValueError("witness list drift")
    # A candidate witness must be independently checked.  For the current
    # canonical input this loop is empty and the result remains UNKNOWN.
    for claim, (index, residual, rewritten) in zip(claimed, outside):
        if claim.get("index") != index or claim.get("rs_vector") != rewritten:
            raise ValueError("witness identity drift")
        functional = claim.get("functional")
        if not isinstance(functional, list) or len(functional) != built["generator_count"]:
            raise ValueError("functional shape drift")
        if any(not isinstance(x, int) or x not in (0, 1, 2) for x in functional):
            raise ValueError("functional coefficient drift")
        if any(sum(functional[key] * value for key, value in row.items()) % 3
               for row in built["rs_vectors"]):
            raise ValueError("functional does not kill an RS relator")
        value = sum(functional[key] * value for key, value in vector(rewritten).items()) % 3
        if value == 0 or claim.get("dot_mod3") != value:
            raise ValueError("functional witness pairing drift")
    result = {
        "schema": "d972-b4-rs-affine-mod3-independent-check/v1",
        "status": ("B4_A_CANDIDATE_AFFINE_RS_MOD3_CROSSCHECKED" if outside
                   else "UNKNOWN_NO_MOD3_RS_NORM_FUNCTIONAL"),
        "producer_receipt_sha256": sha_bytes(receipt_raw),
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": WORD_FILE_SHA,
        "word_rows_sha256": WORD_ROWS_SHA,
        "rs_generator_count": built["generator_count"],
        "rs_relator_count": len(rs_rows),
        "rank_mod3": len(built["pivots"]),
        "nullity_mod3": built["generator_count"] - len(built["pivots"]),
        "norm_count": len(f2_words),
        "nonzero_norm_count": len(outside),
        "all_rs_relators_replayed": True,
        "all_norms_replayed": True,
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--relators", type=Path,
                        default=Path("ci/out/d972_b4_u_relators_v1.json"))
    parser.add_argument("--words", type=Path,
                        default=Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = verify(args.receipt.resolve(), args.relators.resolve(), args.words.resolve())
    except (OSError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"B4_RS_AFFINE_MOD3_CHECK_ERROR {exc}", file=sys.stderr)
        return 2
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.resolve().write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
