#!/usr/bin/env python3
"""Independent replay checker for the exact mod-3 RS functional lane.

No producer or GAP module is imported.  The checker reconstructs the pinned
F2->F6 pentagon norms, the 32-coset transversal, all 5056 ordinary
Reidemeister--Schreier relators, and their exponent rows over F3.  It then
checks the receipt's functional against every relator and the reported norm.
An all-pass receipt remains UNKNOWN by design.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_RELATORS = ROOT / "ci" / "out" / "d972_b4_u_relators_v1.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
RHO_SHA = "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
GEN_BITS = (1, 2, 4, 8, 16, 31)


def cjson(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(cjson(value)).hexdigest()


def reduce_word(word: Iterable[int]) -> list[int]:
    out: list[int] = []
    for raw in word:
        letter = int(raw)
        if letter == 0:
            raise ValueError("zero signed letter")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def rho_word(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        out.extend(image)
    return reduce_word(out)


def exact_norm(word: list[int]) -> list[int]:
    jword = []
    for letter in word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof word alphabet drift")
        jword.append((1 if letter > 0 else -1) if abs(letter) == 1 else
                     (4 if letter > 0 else -4))
    current = reduce_word(jword)
    orbit = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out: list[int] = []
    for current in reversed(orbit):
        out = reduce_word(out + current)
    return out


def load_relators(source: Path, relator_path: Path) -> list[list[int]]:
    source_bytes = source.read_bytes()
    if hashlib.sha256(source_bytes).hexdigest() != SOURCE_SHA:
        raise ValueError("source SHA drift")
    source_obj = json.loads(source_bytes.decode("utf-8"))
    if source_obj.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("source schema drift")
    if source_obj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("rho map drift")
    obj = json.loads(relator_path.read_text(encoding="utf-8"))
    rels = obj.get("relators", obj.get("all_relators"))
    if obj.get("schema") not in ("d972-b4-u-relators/v1", "d972-b4-p2-magnus-input/v2"):
        raise ValueError("relator schema drift")
    if not isinstance(rels, list) or len(rels) != 158:
        raise ValueError("relator count drift")
    rels = [[int(x) for x in w] for w in rels]
    if rels != [[int(x) for x in w] for w in source_obj["all_relators"]]:
        raise ValueError("source/relator mismatch")
    if digest(rels) != RELATOR_SHA:
        raise ValueError("relator SHA drift")
    if obj.get("canonical_bytes_sha256", obj.get("all_relators_sha256")) != RELATOR_SHA:
        raise ValueError("relator declared SHA drift")
    return rels


def load_norms(path: Path) -> tuple[list[list[int]], str, str]:
    raw = path.read_bytes()
    raw_sha = hashlib.sha256(raw).hexdigest()
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-word-key-artifact/v1" or obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if obj.get("source_target_key_digest") != TARGET_SHA or obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word artifact key pins drift")
    raw_rows = obj.get("rows")
    if not isinstance(raw_rows, list) or len(raw_rows) != 972:
        raise ValueError("word artifact rows drift")
    rows = []
    keys = []
    for i, row in enumerate(raw_rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        m, key, word = row
        if word == "":
            if i not in (0, 891):
                raise ValueError("unexpected legacy empty word")
            word = []
        if not isinstance(word, list):
            raise ValueError("word type drift")
        rows.append([m, key, [int(x) for x in word]])
        _, can9, can4 = key
        flat = [int(x) for pair in can9 for x in pair]
        keys.append("(" + str(m) + ";" + ",".join(map(str, flat)) + ";" +
                    ",".join(map(str, can4)) + ")")
    if digest(rows) != ROWS_SHA or obj.get("canonical_bytes_sha256") != ROWS_SHA:
        raise ValueError("normalized word rows SHA drift")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != TARGET_SHA:
        raise ValueError("target key SHA drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != NORM_SHA:
        raise ValueError("norm digest drift")
    return norms, raw_sha, digest(rows)


def transversal() -> list[list[int]]:
    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def pairs() -> dict[tuple[int, int], int | None]:
    reps = transversal()
    result: dict[tuple[int, int], int | None] = {}
    next_id = 1
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = reduce_word(reps[mask] + [gen] +
                               [-x for x in reversed(reps[mask ^ bit])])
            result[(mask, gen)] = None if not word else next_id
            if word:
                next_id += 1
    if next_id != 162:
        raise ValueError("Schreier generator count drift")
    return result


def rewrite(word: list[int], pair_id: dict[tuple[int, int], int | None], start: int = 0) -> tuple[list[int], int]:
    mask = start
    out = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
            ident = pair_id[(mask, gen)]
            if ident is not None:
                out.append(ident)
            mask ^= bit
        else:
            mask ^= bit
            ident = pair_id[(mask, gen)]
            if ident is not None:
                out.append(-ident)
    return reduce_word(out), mask


def build_rs(relators: list[list[int]]) -> tuple[list[list[int]], dict[str, str]]:
    ids = pairs()
    rows = []
    for start in range(32):
        for relator in relators:
            row, end = rewrite(relator, ids, start)
            if end != start:
                raise ValueError("relator does not close in E")
            if row:
                rows.append(row)
    if len(rows) != 5056:
        raise ValueError("RS relator count drift")
    return rows, {"rs_relators_sha256": digest(rows)}


def exponent_vector(word: list[int], width: int) -> list[int]:
    row = [0] * width
    for letter in word:
        index = abs(letter) - 1
        if not 0 <= index < width:
            raise ValueError("RS generator index drift")
        row[index] = (row[index] + (1 if letter > 0 else -1)) % 3
    return row


def dot(a: list[int], b: list[int]) -> int:
    return sum(x * y for x, y in zip(a, b)) % 3


def verify(receipt: dict[str, Any], relators: list[list[int]], norms: list[list[int]]) -> dict[str, Any]:
    if receipt.get("schema") != "d972-b4-u-mod3-functional/v1":
        raise ValueError("receipt schema drift")
    pins = (("source_sha256", SOURCE_SHA), ("relator_sha256", RELATOR_SHA),
            ("rho_words_sha256", RHO_SHA), ("target_key_digest", TARGET_SHA),
            ("frozen_tuple_sha256", TUPLE_SHA), ("normalized_rows_sha256", ROWS_SHA),
            ("roof_norm_words_sha256", NORM_SHA))
    for field, expected in pins:
        if receipt.get(field) != expected:
            raise ValueError(field + " pin drift")
    if receipt.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("receipt rho drift")
    if receipt.get("rs_generator_count") != 161 or receipt.get("rs_relator_count") != 5056:
        raise ValueError("receipt RS dimensions drift")
    rs_rows, rs_meta = build_rs(relators)
    if receipt.get("rs_relators_sha256") != rs_meta["rs_relators_sha256"]:
        raise ValueError("RS word digest drift")
    ids = pairs()
    norm_rs = []
    for norm in norms:
        row, end = rewrite(norm, ids)
        if end != 0:
            raise ValueError("norm quotient endpoint drift")
        norm_rs.append(row)
    if digest(norm_rs) != receipt.get("rs_norm_words_sha256"):
        raise ValueError("RS norm word digest drift")
    rs_vectors = [exponent_vector(row, 161) for row in rs_rows]
    norm_vectors = [exponent_vector(row, 161) for row in norm_rs]
    if digest(rs_vectors) != receipt.get("rs_exponent_rows_sha256"):
        raise ValueError("RS exponent digest drift")
    if digest(norm_vectors) != receipt.get("rs_norm_exponent_rows_sha256"):
        raise ValueError("norm exponent digest drift")
    functional = receipt.get("functional")
    if not isinstance(functional, list):
        raise ValueError("functional shape drift")
    if receipt.get("status") == "B4_A_SIDE_FUNCTIONAL_CERTIFICATE":
        if len(functional) != 161 or any(int(x) not in (0, 1, 2) for x in functional):
            raise ValueError("functional coefficient drift")
        if any(dot(row, [int(x) for x in functional]) != 0 for row in rs_vectors):
            raise ValueError("functional does not annihilate an RS relator")
        pairings = [dot(row, [int(x) for x in functional]) for row in norm_vectors]
        if pairings != [int(x) % 3 for x in receipt.get("norm_pairings_mod3", [])]:
            raise ValueError("norm pairings drift")
        index = receipt.get("witness_index")
        if not isinstance(index, int) or not 1 <= index <= 972 or pairings[index - 1] == 0:
            raise ValueError("nonzero witness missing")
        if receipt.get("witness_norm_word") != norms[index - 1]:
            raise ValueError("witness norm binding drift")
        if receipt.get("witness_rs_word") != norm_rs[index - 1]:
            raise ValueError("witness RS binding drift")
        status = "B4_A_SIDE_FUNCTIONAL_CROSSCHECKED"
        code = 0
    else:
        if receipt.get("status") != "UNKNOWN_ALLPASS_MOD3_FUNCTIONAL_LANE":
            raise ValueError("unknown receipt status")
        if any(dot(row, [0] * 161) != 0 for row in norm_vectors):
            raise ValueError("all-pass status shape drift")
        if any(int(x) % 3 for x in receipt.get("norm_pairings_mod3", [])):
            raise ValueError("all-pass pairing drift")
        status = "UNKNOWN_ALLPASS_MOD3_FUNCTIONAL_LANE_CROSSCHECKED"
        code = 2
    return {"schema": "d972-b4-u-mod3-functional-independent-check/v1",
            "status": status, "rs_generator_count": 161,
            "rs_relator_count": 5056, "norm_count": 972,
            "receipt_sha256": receipt.get("receipt_sha256"), "exit_code": code}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators = load_relators(args.source.resolve(), args.relators.resolve())
    norms, raw_sha, rows_sha = load_norms(args.word_artifact.resolve())
    receipt_bytes = args.receipt.resolve().read_bytes()
    receipt = json.loads(receipt_bytes.decode("utf-8"))
    if receipt.get("word_key_artifact_raw_sha256") != raw_sha:
        raise ValueError("word artifact raw SHA drift")
    if receipt.get("normalized_rows_sha256") != rows_sha:
        raise ValueError("word artifact semantic SHA drift")
    result = verify(receipt, relators, norms)
    result["producer_receipt_sha256"] = hashlib.sha256(receipt_bytes).hexdigest()
    encoded = json.dumps(result, sort_keys=True, indent=2) + "\n"
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
