#!/usr/bin/env python3
"""Independent replay checker for the B4 RS mod-9 affine receipt.

The checker reconstructs the regular C2^5 action, all ordinary RS rows, the
F3 nullspace, every Hensel lift to Z/9, and every pinned rho-norm.  It does
not import the producer or trust a GAP RRS presentation.  A nonzero pairing
is accepted only after all 5056 relator rows are checked against the claimed
functional.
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
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
BITS = (1, 2, 4, 8, 16, 31)


def cj(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cj(value)).hexdigest()


def digest_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def reduce_f6(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        if not isinstance(x, int) or x == 0 or abs(x) > 6:
            raise ValueError("F6 alphabet drift")
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def reduce_rs(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        if not isinstance(x, int) or x == 0:
            raise ValueError("RS alphabet drift")
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def load_inputs(relator_path: Path, word_path: Path) -> tuple[list[list[int]], list[list[int]], dict[str, Any]]:
    raw = relator_path.read_bytes()
    if digest_bytes(raw) not in (SOURCE_SHA, RELATOR_ARTIFACT_SHA):
        raise ValueError("relator artifact SHA drift")
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = [reduce_f6([int(x) for x in w]) for w in obj.get("relators", [])]
    if len(relators) != 158 or digest(relators) != RELATOR_SHA:
        raise ValueError("relator count/digest drift")
    if obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("relator binding drift")
    raw = word_path.read_bytes()
    if digest_bytes(raw) != WORD_FILE_SHA:
        raise ValueError("word artifact SHA drift")
    words = json.loads(raw.decode("utf-8"))
    if words.get("schema") != "d972-b4-word-key-artifact/v1" or words.get("count") != 972:
        raise ValueError("word schema/count drift")
    if words.get("source_target_key_digest") != TARGET_SHA or words.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word source pin drift")
    rows = words.get("rows")
    if not isinstance(rows, list) or len(rows) != 972 or digest(rows) != WORD_ROWS_SHA:
        raise ValueError("word rows digest drift")
    f2: list[list[int]] = []
    for i, row in enumerate(rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        value = row[2]
        if value == "":
            if i not in (0, 891):
                raise ValueError("unexpected legacy empty row")
            f2.append([])
        elif isinstance(value, list):
            f2.append([int(x) for x in value])
        else:
            raise ValueError("word row alphabet drift")
    return relators, f2, words


def rho(word: list[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        image = list(RHO[abs(x) - 1])
        if x < 0:
            image = [-y for y in reversed(image)]
        out.extend(image)
    return reduce_f6(out)


def norm(f2: list[int]) -> list[int]:
    marked: list[int] = []
    for x in f2:
        if x == 0 or abs(x) > 2:
            raise ValueError("F2 alphabet drift")
        marked.append((1 if x > 0 else -1) if abs(x) == 1 else (4 if x > 0 else -4))
    marked = reduce_f6(marked)
    orbit: list[list[int]] = []
    cur = marked
    for _ in range(5):
        orbit.append(cur)
        cur = rho(cur)
    out: list[int] = []
    for cur in reversed(orbit):
        out = reduce_f6(out + cur)
    return out


def make_pairs() -> tuple[dict[tuple[int, int], int | None], int]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    pairs: dict[tuple[int, int], int | None] = {}
    count = 0
    for mask in range(32):
        for gen, bit in enumerate(BITS, 1):
            raw = reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])]
            if reduce_f6(raw):
                count += 1
                pairs[(mask, gen)] = count
            else:
                pairs[(mask, gen)] = None
    return pairs, count


def rewrite(start: int, word: list[int], pairs: dict[tuple[int, int], int | None]) -> tuple[list[int], int]:
    mask = start
    out: list[int] = []
    for x in word:
        gen = abs(x)
        bit = BITS[gen - 1]
        if x > 0:
            ident = pairs[(mask, gen)]
            if ident is not None:
                out.append(ident)
            mask ^= bit
        else:
            mask ^= bit
            ident = pairs[(mask, gen)]
            if ident is not None:
                out.append(-ident)
    return reduce_rs(out), mask


def vector(word: list[int], modulus: int) -> dict[int, int]:
    out: dict[int, int] = {}
    for x in word:
        key = abs(x) - 1
        value = (out.get(key, 0) + (1 if x > 0 else -1)) % modulus
        if value:
            out[key] = value
        elif key in out:
            del out[key]
    return out


def echelon3(rows: list[dict[int, int]]) -> dict[int, dict[int, int]]:
    piv: dict[int, dict[int, int]] = {}
    for source in rows:
        row = dict(source)
        while row:
            p = min(row)
            if p not in piv:
                if row[p] == 2:
                    row = {k: (3 - v) % 3 for k, v in row.items()}
                piv[p] = row
                break
            co = row[p]
            base = piv[p]
            for k, value in base.items():
                z = (row.get(k, 0) - co * value) % 3
                if z:
                    row[k] = z
                elif k in row:
                    del row[k]
    return piv


def null_basis(piv: dict[int, dict[int, int]], dimension: int) -> list[list[int]]:
    result: list[list[int]] = []
    for q in [i for i in range(dimension) if i not in piv]:
        f = [0] * dimension
        f[q] = 1
        for p in sorted(piv, reverse=True):
            f[p] = (-sum(value * f[k] for k, value in piv[p].items() if k != p)) % 3
        result.append(f)
    return result


def hensel(f0: list[int], rows9: list[dict[int, int]], dimension: int) -> list[int]:
    augmented: dict[int, tuple[dict[int, int], int]] = {}
    for source in rows9:
        total = sum(value * f0[key] for key, value in source.items())
        if total % 3:
            raise ValueError("F3 annihilator drift")
        row = {key: value % 3 for key, value in source.items() if value % 3}
        rhs = (-(total // 3)) % 3
        while row:
            p = min(row)
            if p not in augmented:
                co = row[p]
                inv = 1 if co == 1 else 2
                augmented[p] = ({k: value * inv % 3 for k, value in row.items()}, rhs * inv % 3)
                break
            co = row[p]
            base, base_rhs = augmented[p]
            for k, value in base.items():
                z = (row.get(k, 0) - co * value) % 3
                if z:
                    row[k] = z
                elif k in row:
                    del row[k]
            rhs = (rhs - co * base_rhs) % 3
        if not row and rhs:
            raise ValueError("Hensel inconsistency")
    h = [0] * dimension
    for p in sorted(augmented, reverse=True):
        row, rhs = augmented[p]
        h[p] = (rhs - sum(value * h[k] for k, value in row.items() if k != p)) % 3
    result = [(f0[i] + 3 * h[i]) % 9 for i in range(dimension)]
    if any(sum(value * result[key] for key, value in row.items()) % 9 for row in rows9):
        raise ValueError("Hensel validation drift")
    return result


def rebuild(relators: list[list[int]], f2_words: list[list[int]], word_obj: dict[str, Any]) -> dict[str, Any]:
    pairs, dimension = make_pairs()
    rs_rows: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            row, end = rewrite(start, relator, pairs)
            if end != start:
                raise ValueError("relator fails C2^5 action")
            rs_rows.append(row)
    rows9 = [vector(row, 9) for row in rs_rows]
    piv = echelon3([vector(row, 3) for row in rs_rows])
    basis9 = [hensel(f, rows9, dimension) for f in null_basis(piv, dimension)]
    norms: list[list[int]] = []
    norm_rs: list[list[int]] = []
    witness: list[dict[str, Any]] = []
    for index, f2 in enumerate(f2_words):
        w = norm(f2)
        rw, end = rewrite(0, w, pairs)
        if end != 0:
            raise ValueError("norm fails C2^5 action")
        norms.append(w)
        norm_rs.append(rw)
        v = vector(rw, 9)
        for j, f in enumerate(basis9):
            pairing = sum(f[key] * value for key, value in v.items()) % 9
            if pairing:
                witness.append({
                    "index": index,
                    "m": word_obj["rows"][index][0],
                    "key": word_obj["rows"][index][1],
                    "norm_word": w,
                    "rs_vector": rw,
                    "functional_index": j,
                    "functional": f,
                    "dot_mod9": pairing,
                })
                break
    return {
        "rs_rows": rs_rows,
        "rows9": rows9,
        "basis9": basis9,
        "norms": norms,
        "norm_rs": norm_rs,
        "witness": witness,
        "dimension": dimension,
        "rank": len(piv),
    }


def verify(receipt_path: Path, relator_path: Path, word_path: Path) -> dict[str, Any]:
    relators, f2_words, word_obj = load_inputs(relator_path, word_path)
    receipt_raw = receipt_path.read_bytes()
    receipt = json.loads(receipt_raw.decode("utf-8"))
    if receipt.get("schema") != "d972-b4-rs-affine-mod9/v1":
        raise ValueError("receipt schema drift")
    built = rebuild(relators, f2_words, word_obj)
    rs_rows, rows9 = built["rs_rows"], built["rows9"]
    witness = built["witness"]
    expected = "B4_A_CANDIDATE_AFFINE_RS_MOD9" if witness else "UNKNOWN_NO_MOD9_RS_NORM_FUNCTIONAL"
    fields = {
        "status": expected,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": WORD_FILE_SHA,
        "word_rows_sha256": WORD_ROWS_SHA,
        "original_relator_count": 158,
        "coset_count": 32,
        "rs_generator_count": built["dimension"],
        "rs_relator_count": len(rs_rows),
        "rs_relator_words_sha256": digest(rs_rows),
        "exponent_rows_sha256": digest(rows9),
        "rank_mod3": built["rank"],
        "nullity_mod3": len(built["basis9"]),
        "lift_count": len(built["basis9"]),
        "norm_count": len(f2_words),
        "nonzero_norm_count": len(witness),
        "norm_words_sha256": digest(built["norms"]),
        "norm_rs_words_sha256": digest(built["norm_rs"]),
        "lift_functionals_sha256": digest(built["basis9"]),
    }
    for key, value in fields.items():
        if receipt.get(key) != value:
            raise ValueError(f"receipt field drift: {key}")
    claimed = receipt.get("witnesses")
    if not isinstance(claimed, list) or claimed != witness:
        raise ValueError("witness list drift")
    for item in witness:
        f = item["functional"]
        if len(f) != built["dimension"] or any(not isinstance(x, int) or not 0 <= x < 9 for x in f):
            raise ValueError("functional coefficient drift")
        if any(sum(value * f[key] for key, value in row.items()) % 9 for row in rows9):
            raise ValueError("witness functional does not annihilate RS relators")
    return {
        "schema": "d972-b4-rs-affine-mod9-independent-check/v1",
        "status": "B4_A_CANDIDATE_AFFINE_RS_MOD9_CROSSCHECKED" if witness else "UNKNOWN_NO_MOD9_RS_NORM_FUNCTIONAL",
        "producer_receipt_sha256": digest_bytes(receipt_raw),
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": WORD_FILE_SHA,
        "word_rows_sha256": WORD_ROWS_SHA,
        "rs_generator_count": built["dimension"],
        "rs_relator_count": len(rs_rows),
        "rank_mod3": built["rank"],
        "nullity_mod3": len(built["basis9"]),
        "lift_count": len(built["basis9"]),
        "norm_count": len(f2_words),
        "nonzero_norm_count": len(witness),
        "all_rs_relators_replayed": True,
        "all_norms_replayed": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--relators", type=Path, default=Path("ci/out/d972_b4_u_relators_v1.json"))
    parser.add_argument("--words", type=Path, default=Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = verify(args.receipt.resolve(), args.relators.resolve(), args.words.resolve())
    except (OSError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"B4_RS_AFFINE_MOD9_CHECK_ERROR {exc}", file=sys.stderr)
        return 2
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.resolve().write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
