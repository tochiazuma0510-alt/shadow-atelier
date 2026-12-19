#!/usr/bin/env python3
"""Independent checker for the mod-9 Schreier functional receipt.

This file intentionally contains its own canonical loaders, transversal,
Schreier rewrite, and exponent-vector construction.  It does not import the
mod-9 producer, the older RS exploratory file, GAP, or a matrix package.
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
PINS = {
    "source_sha256": "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9",
    "relator_sha256": "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e",
    "rho_words_sha256": "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed",
    "target_key_digest": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "frozen_tuple_sha256": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "normalized_rows_sha256": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
    "roof_norm_words_sha256": "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e",
}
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
    out = []
    for letter in word:
        image = list(RHO[abs(letter) - 1])
        if letter < 0:
            image = [-x for x in reversed(image)]
        out.extend(image)
    return reduce_word(out)


def exact_norm(word: list[int]) -> list[int]:
    current = []
    for letter in word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("F2 word alphabet drift")
        current.append((1 if letter > 0 else -1) if abs(letter) == 1 else
                       (4 if letter > 0 else -4))
    current = reduce_word(current)
    orbit = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out = []
    for current in reversed(orbit):
        out = reduce_word(out + current)
    return out


def load_data(source: Path, relator_path: Path, words_path: Path) -> tuple[list[list[int]], list[list[int]], str]:
    source_raw = source.read_bytes()
    if hashlib.sha256(source_raw).hexdigest() != PINS["source_sha256"]:
        raise ValueError("source SHA drift")
    source_obj = json.loads(source_raw.decode("utf-8"))
    if source_obj.get("schema") != "d972-b4-p2-magnus-input/v2" or source_obj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("source schema/rho drift")
    rel_obj = json.loads(relator_path.read_text(encoding="utf-8"))
    rels = rel_obj.get("relators", rel_obj.get("all_relators"))
    if not isinstance(rels, list) or len(rels) != 158:
        raise ValueError("relator count drift")
    rels = [[int(x) for x in row] for row in rels]
    if rels != [[int(x) for x in row] for row in source_obj["all_relators"]] or digest(rels) != PINS["relator_sha256"]:
        raise ValueError("relator binding drift")
    if rel_obj.get("canonical_bytes_sha256", rel_obj.get("all_relators_sha256")) != PINS["relator_sha256"]:
        raise ValueError("relator declared SHA drift")
    raw = words_path.read_bytes()
    word_obj = json.loads(raw.decode("utf-8"))
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1" or word_obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if word_obj.get("source_target_key_digest") != PINS["target_key_digest"] or word_obj.get("frozen_tuple_sha256") != PINS["frozen_tuple_sha256"]:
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
    if len(rows) != 972 or digest(rows) != PINS["normalized_rows_sha256"]:
        raise ValueError("word rows digest drift")
    if word_obj.get("canonical_bytes_sha256") != PINS["normalized_rows_sha256"]:
        raise ValueError("word rows declared digest drift")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != PINS["target_key_digest"]:
        raise ValueError("target key digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != PINS["roof_norm_words_sha256"]:
        raise ValueError("norm digest drift")
    return rels, norms, hashlib.sha256(raw).hexdigest()


def pair_ids() -> dict[tuple[int, int], int | None]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    result: dict[tuple[int, int], int | None] = {}
    ident = 1
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = reduce_word(reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])])
            result[(mask, gen)] = None if not word else ident
            if word:
                ident += 1
    if ident != 162:
        raise ValueError("RS generator count drift")
    return result


def rewrite(word: list[int], ids: dict[tuple[int, int], int | None], start: int = 0) -> tuple[list[int], int]:
    mask = start
    out = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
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


def integer_vector(word: list[int], width: int) -> list[int]:
    out = [0] * width
    for letter in word:
        index = abs(letter) - 1
        if not 0 <= index < width:
            raise ValueError("RS index drift")
        out[index] += 1 if letter > 0 else -1
    return out


def verify(receipt: dict[str, Any], relators: list[list[int]], norms: list[list[int]]) -> dict[str, Any]:
    if receipt.get("schema") != "d972-b4-u-mod9-functional/v1":
        raise ValueError("receipt schema drift")
    for field, expected in PINS.items():
        if receipt.get(field) != expected:
            raise ValueError(field + " pin drift")
    if receipt.get("rho_words") != [list(x) for x in RHO] or receipt.get("modulus") != 9:
        raise ValueError("rho/modulus drift")
    if receipt.get("rs_generator_count") != 161 or receipt.get("rs_relator_count") != 5056:
        raise ValueError("RS dimensions drift")
    ids = pair_ids()
    rs_words = []
    for start in range(32):
        for relator in relators:
            row, end = rewrite(relator, ids, start)
            if end != start:
                raise ValueError("relator endpoint drift")
            if row:
                rs_words.append(row)
    if len(rs_words) != 5056 or digest(rs_words) != receipt.get("rs_relators_sha256"):
        raise ValueError("RS word digest drift")
    norm_words = []
    for norm in norms:
        row, end = rewrite(norm, ids)
        if end != 0:
            raise ValueError("norm endpoint drift")
        norm_words.append(row)
    if digest(norm_words) != receipt.get("rs_norm_words_sha256"):
        raise ValueError("RS norm digest drift")
    rel_int = [integer_vector(row, 161) for row in rs_words]
    norm_int = [integer_vector(row, 161) for row in norm_words]
    if digest(rel_int) != receipt.get("rs_exponent_rows_sha256"):
        raise ValueError("integer exponent digest drift")
    if digest([[x % 3 for x in row] for row in rel_int]) != receipt.get("rs_exponent_rows_mod3_sha256"):
        raise ValueError("mod-3 exponent digest drift")
    if digest(norm_int) != receipt.get("rs_norm_exponent_rows_sha256"):
        raise ValueError("integer norm exponent digest drift")
    if digest([[x % 9 for x in row] for row in norm_int]) != receipt.get("rs_norm_exponent_rows_mod9_sha256"):
        raise ValueError("mod-9 norm exponent digest drift")
    status = receipt.get("status")
    if status == "UNKNOWN_ALLPASS_MOD9_FUNCTIONAL_LANE":
        if receipt.get("functional") != [] or receipt.get("witness_index") is not None:
            raise ValueError("all-pass witness shape drift")
        if receipt.get("norm_pairings_mod9") != [0] * 972:
            raise ValueError("all-pass norm pairings drift")
        return {"schema": "d972-b4-u-mod9-functional-independent-check/v1", "status": "UNKNOWN_ALLPASS_MOD9_FUNCTIONAL_LANE_CROSSCHECKED", "exit_code": 2}
    if status == "B4_A_SIDE_MOD9_FUNCTIONAL_CERTIFICATE":
        f = receipt.get("functional")
        if not isinstance(f, list) or len(f) != 161 or any(not isinstance(x, int) or not 0 <= x < 9 for x in f):
            raise ValueError("functional shape drift")
        if any(sum(a * b for a, b in zip(row, f)) % 9 for row in rel_int):
            raise ValueError("functional does not kill relators")
        pairings = [sum(a * b for a, b in zip(row, f)) % 9 for row in norm_int]
        declared = receipt.get("norm_pairings_mod9")
        if not isinstance(declared, list) or len(declared) != 972 or [int(x) % 9 for x in declared] != pairings:
            raise ValueError("norm pairings drift")
        index = receipt.get("witness_index")
        if not isinstance(index, int) or not 1 <= index <= 972 or pairings[index - 1] == 0:
            raise ValueError("nonzero witness missing")
        if receipt.get("witness_norm_word") != norms[index - 1] or receipt.get("witness_rs_word") != norm_words[index - 1]:
            raise ValueError("witness binding drift")
        return {"schema": "d972-b4-u-mod9-functional-independent-check/v1", "status": "B4_A_SIDE_FUNCTIONAL_CROSSCHECKED", "exit_code": 0}
    raise ValueError("status drift")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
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
