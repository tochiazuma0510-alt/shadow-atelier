#!/usr/bin/env python3
"""Independent checker for the degree-three truncated Magnus receipt."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
RELATORS = ROOT / "ci" / "out" / "d972_b4_u_relators_v1.json"
WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
RHO_SHA = "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
GEN_BITS = (1, 2, 4, 8, 16, 31)
D = 10


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def reduce_word(word: Iterable[int]) -> list[int]:
    out: list[int] = []
    for raw in word:
        x = int(raw)
        if x == 0:
            raise ValueError("zero signed letter")
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def rho_word(word: list[int]) -> list[int]:
    out = []
    for x in word:
        image = list(RHO[abs(x) - 1])
        if x < 0:
            image = [-y for y in reversed(image)]
        out.extend(image)
    return reduce_word(out)


def exact_norm(word: list[int]) -> list[int]:
    current = []
    for x in word:
        if x == 0 or abs(x) > 2:
            raise ValueError("F2 word alphabet drift")
        current.append((1 if x > 0 else -1) if abs(x) == 1 else (4 if x > 0 else -4))
    current = reduce_word(current)
    orbit = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out = []
    for current in reversed(orbit):
        out = reduce_word(out + current)
    return out


def load_data(source: Path, relator_path: Path, word_path: Path) -> tuple[list[list[int]], list[list[int]], str]:
    source_raw = source.read_bytes()
    if hashlib.sha256(source_raw).hexdigest() != SOURCE_SHA:
        raise ValueError("source SHA drift")
    source_obj = json.loads(source_raw.decode("utf-8"))
    if source_obj.get("schema") != "d972-b4-p2-magnus-input/v2" or source_obj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("source schema/rho drift")
    rel_obj = json.loads(relator_path.read_text(encoding="utf-8"))
    rels = rel_obj.get("relators", rel_obj.get("all_relators"))
    if not isinstance(rels, list) or len(rels) != 158:
        raise ValueError("relator count drift")
    rels = [[int(x) for x in row] for row in rels]
    if rels != [[int(x) for x in row] for row in source_obj["all_relators"]] or sha(rels) != RELATOR_SHA:
        raise ValueError("relator binding drift")
    if rel_obj.get("canonical_bytes_sha256", rel_obj.get("all_relators_sha256")) != RELATOR_SHA:
        raise ValueError("relator declared digest drift")
    words_raw = word_path.read_bytes()
    word_obj = json.loads(words_raw.decode("utf-8"))
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1" or word_obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if word_obj.get("source_target_key_digest") != TARGET_SHA or word_obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word artifact key pins drift")
    rows = []
    keys = []
    for i, row in enumerate(word_obj.get("rows", [])):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        m, key, word = row
        if word == "":
            if i not in (0, 891):
                raise ValueError("legacy empty row drift")
            word = []
        rows.append([m, key, [int(x) for x in word]])
        _, can9, can4 = key
        flat = [int(x) for pair in can9 for x in pair]
        keys.append("(" + str(m) + ";" + ",".join(map(str, flat)) + ";" + ",".join(map(str, can4)) + ")")
    if len(rows) != 972 or sha(rows) != ROWS_SHA or word_obj.get("canonical_bytes_sha256") != ROWS_SHA:
        raise ValueError("word rows digest drift")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != TARGET_SHA:
        raise ValueError("target key digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if sha(norms) != NORM_SHA:
        raise ValueError("norm digest drift")
    return rels, norms, hashlib.sha256(words_raw).hexdigest()


def pair_ids() -> tuple[dict[tuple[int, int], int | None], list[list[int]]]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    ids: dict[tuple[int, int], int | None] = {}
    words = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = reduce_word(reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])])
            ids[(mask, gen)] = None if not word else len(words) + 1
            if word:
                words.append(word)
    if len(words) != 161:
        raise ValueError("RS generator count drift")
    return ids, words


def rewrite(word: list[int], ids: dict[tuple[int, int], int | None], start: int = 0) -> tuple[list[int], int]:
    mask = start
    out = []
    for x in word:
        gen = abs(x)
        bit = GEN_BITS[gen - 1]
        if x > 0:
            ident = ids[(mask, gen)]
            if ident is not None:
                out.append(ident)
            mask ^= bit
        else:
            mask ^= bit
            ident = ids[(mask, gen)]
            if ident is not None:
                out.append(-ident)
    return reduce_word(out), mask


def build_rs(relators: list[list[int]]) -> tuple[list[list[int]], list[list[int]]]:
    ids, pair_words = pair_ids()
    rows = []
    for start in range(32):
        for relator in relators:
            row, end = rewrite(relator, ids, start)
            if end != start:
                raise ValueError("relator endpoint drift")
            if row:
                rows.append(row)
    if len(rows) != 5056:
        raise ValueError("RS relator count drift")
    return rows, pair_words


def exponent(word: list[int], width: int) -> list[int]:
    out = [0] * width
    for x in word:
        i = abs(x) - 1
        if not 0 <= i < width:
            raise ValueError("RS index drift")
        out[i] += 1 if x > 0 else -1
    return out


def echelon(rows: list[list[int]], width: int) -> list[list[int]]:
    basis: dict[int, list[int]] = {}
    for raw in rows:
        row = [x % 3 for x in raw] + [0] * (width - len(raw))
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
    return [basis[i] for i in sorted(basis)]


def nullspace(rows: list[list[int]], width: int) -> list[list[int]]:
    pivots = [next(i for i, x in enumerate(row) if x) for row in rows]
    pset = set(pivots)
    out = []
    for free in [i for i in range(width) if i not in pset]:
        vector = [0] * width
        vector[free] = 1
        for pivot, row in reversed(list(zip(pivots, rows))):
            vector[pivot] = (-sum(row[j] * vector[j] for j in range(pivot + 1, width))) % 3
        out.append(vector)
    return out


def magnus3(word: list[int], columns: list[list[int]]) -> tuple[list[int], list[int], list[int]]:
    linear = [0] * D
    quadratic = [0] * 100
    cubic = [0] * 1000
    for x in word:
        p = columns[abs(x) - 1]
        sign = 1 if x > 0 else -1
        for qi, qv in enumerate(quadratic):
            if qv:
                start = qi * D
                for j, pv in enumerate(p):
                    cubic[start + j] = (cubic[start + j] + sign * qv * pv) % 3
        if x < 0:
            for i, lv in enumerate(linear):
                if lv:
                    for j, a in enumerate(p):
                        if a:
                            start = (i * D + j) * D
                            for k, b in enumerate(p):
                                if b:
                                    cubic[start + k] = (cubic[start + k] + lv * a * b) % 3
            for i, a in enumerate(p):
                if a:
                    for j, b in enumerate(p):
                        if b:
                            for k, c in enumerate(p):
                                if c:
                                    cubic[(i * D + j) * D + k] = (cubic[(i * D + j) * D + k] - a * b * c) % 3
        if x > 0:
            for i, lv in enumerate(linear):
                if lv:
                    for j, pv in enumerate(p):
                        if pv:
                            quadratic[i * D + j] = (quadratic[i * D + j] + lv * pv) % 3
            linear = [(a + b) % 3 for a, b in zip(linear, p)]
        else:
            for i, lv in enumerate(linear):
                if lv:
                    for j, pv in enumerate(p):
                        if pv:
                            quadratic[i * D + j] = (quadratic[i * D + j] - lv * pv) % 3
            for i, a in enumerate(p):
                if a:
                    for j, b in enumerate(p):
                        if b:
                            quadratic[i * D + j] = (quadratic[i * D + j] + a * b) % 3
            linear = [(a - b) % 3 for a, b in zip(linear, p)]
    return linear, quadratic, cubic


def project(cubic: list[int], qperp: list[list[int]]) -> list[int]:
    out = [0] * (len(qperp) * D)
    for k in range(D):
        for r, basis in enumerate(qperp):
            out[r * D + k] = sum(basis[a] * cubic[a * D + k] for a in range(100)) % 3
    return out


def right_constraints(qbasis: list[list[int]], qperp: list[list[int]]) -> list[list[int]]:
    rows = []
    for i in range(D):
        for q in qbasis:
            row = [0] * (len(qperp) * D)
            for r, basis in enumerate(qperp):
                for k in range(D):
                    row[r * D + k] = sum(q[b * D + k] * basis[i * D + b] for b in range(D)) % 3
            if any(row):
                rows.append(row)
    return rows


def verify(receipt: dict[str, Any], relators: list[list[int]], norms: list[list[int]]) -> dict[str, Any]:
    if receipt.get("schema") != "d972-b4-u-magnus3-functional/v1":
        raise ValueError("receipt schema drift")
    for field, expected in (("source_sha256", SOURCE_SHA), ("relator_sha256", RELATOR_SHA),
                            ("rho_words_sha256", RHO_SHA), ("target_key_digest", TARGET_SHA),
                            ("frozen_tuple_sha256", TUPLE_SHA), ("normalized_rows_sha256", ROWS_SHA),
                            ("roof_norm_words_sha256", NORM_SHA)):
        if receipt.get(field) != expected:
            raise ValueError(field + " pin drift")
    if receipt.get("rho_words") != [list(x) for x in RHO] or receipt.get("kernel_characteristic") is not False or receipt.get("finite_U_quotient_via_core") is not True:
        raise ValueError("rho/core metadata drift")
    rs_words, pair_words = build_rs(relators)
    if receipt.get("rs_generator_count") != 161 or receipt.get("rs_relator_count") != 5056 or receipt.get("rs_pair_words_sha256") != sha(pair_words) or receipt.get("rs_relators_sha256") != sha(rs_words):
        raise ValueError("RS digest/dimension drift")
    ids, _ = pair_ids()
    norm_rs = []
    for norm in norms:
        row, end = rewrite(norm, ids)
        if end != 0:
            raise ValueError("norm endpoint drift")
        norm_rs.append(row)
    if receipt.get("rs_norm_words_sha256") != sha(norm_rs):
        raise ValueError("RS norm digest drift")
    rel_int = [exponent(row, 161) for row in rs_words]
    linear_basis = echelon(rel_int, 161)
    linear_null = nullspace(linear_basis, 161)
    if len(linear_null) != 10:
        raise ValueError("linear W dimension drift")
    columns = [[linear_null[j][i] for j in range(D)] for i in range(161)]
    if receipt.get("magnus_generator_columns_sha256") != sha(columns):
        raise ValueError("Magnus column digest drift")
    rel_q = []
    rel_c = []
    for row in rs_words:
        linear, q, c = magnus3(row, columns)
        if any(linear):
            raise ValueError("relator linear drift")
        rel_q.append(q)
        rel_c.append(c)
    norm_q = []
    norm_c = []
    for row in norm_rs:
        linear, q, c = magnus3(row, columns)
        if any(linear):
            raise ValueError("norm linear drift")
        norm_q.append(q)
        norm_c.append(c)
    qbasis = echelon(rel_q, 100)
    qperp = nullspace(qbasis, 100)
    if len(qbasis) != 91 or len(qperp) != 9:
        raise ValueError("degree-two dimension drift")
    if receipt.get("degree2_relator_rows_sha256") != sha(rel_q) or receipt.get("degree2_perp_sha256") != sha(qperp):
        raise ValueError("degree-two digest drift")
    if receipt.get("degree3_relator_rows_sha256") != sha(rel_c) or receipt.get("degree3_norm_rows_sha256") != sha(norm_c):
        raise ValueError("cubic row digest drift")
    projected_rel = [project(c, qperp) for c in rel_c]
    projected_norm = [project(c, qperp) for c in norm_c]
    if receipt.get("degree3_projected_relator_sha256") != sha(projected_rel) or receipt.get("degree3_projected_norm_sha256") != sha(projected_norm):
        raise ValueError("projected cubic digest drift")
    right = right_constraints(qbasis, qperp)
    if receipt.get("right_ideal_constraint_sha256") != sha(right):
        raise ValueError("right ideal digest drift")
    constraints = right + [row for row in projected_rel if any(row)]
    cbasis = echelon(constraints, 90)
    cnull = nullspace(cbasis, 90)
    if receipt.get("degree3_constraint_rank_mod3") != len(cbasis) or receipt.get("degree3_functional_nullity") != len(cnull):
        raise ValueError("cubic constraint dimensions drift")
    declared = receipt.get("norm_pairings_mod3")
    status = receipt.get("status")
    if status == "B4_A_SIDE_MAGNUS3_FUNCTIONAL_CERTIFICATE":
        h = receipt.get("degree3_functional")
        if not isinstance(h, list) or len(h) != 1000 or any(int(x) not in (0, 1, 2) for x in h):
            raise ValueError("cubic functional shape drift")
        if any(sum(a * b for a, b in zip(row, h)) % 3 for row in rel_c):
            raise ValueError("cubic functional misses relator")
        pairings = [sum(a * b for a, b in zip(row, h)) % 3 for row in norm_c]
        index = receipt.get("witness_index")
        if not isinstance(declared, list) or len(declared) != 972 or [int(x) % 3 for x in declared] != pairings:
            raise ValueError("cubic pairings drift")
        if not isinstance(index, int) or not 1 <= index <= 972 or pairings[index - 1] == 0:
            raise ValueError("cubic witness missing")
        if receipt.get("witness_norm_word") != norms[index - 1] or receipt.get("witness_rs_word") != norm_rs[index - 1]:
            raise ValueError("cubic witness binding drift")
        return {"schema": "d972-b4-u-magnus3-independent-check/v1", "status": "B4_A_SIDE_MAGNUS3_CROSSCHECKED", "exit_code": 0}
    if status != "UNKNOWN_ALLPASS_MAGNUS3_LANE" or not isinstance(declared, list) or len(declared) != 972 or any(int(x) % 3 for x in declared):
        raise ValueError("all-pass status drift")
    return {"schema": "d972-b4-u-magnus3-independent-check/v1", "status": "UNKNOWN_ALLPASS_MAGNUS3_LANE_CROSSCHECKED", "exit_code": 2}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--relators", type=Path, default=RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, raw_sha = load_data(args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    receipt_raw = args.receipt.resolve().read_bytes()
    receipt = json.loads(receipt_raw.decode("utf-8"))
    if receipt.get("word_key_artifact_raw_sha256") != raw_sha:
        raise ValueError("word artifact raw SHA drift")
    result = verify(receipt, relators, norms)
    result["producer_receipt_sha256"] = hashlib.sha256(receipt_raw).hexdigest()
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
