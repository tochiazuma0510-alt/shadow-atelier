#!/usr/bin/env python3
"""Produce the Hensel-lifted mod-9 Schreier functional certificate.

The canonical epimorphism sends the six U generators to the bit masks
``(1, 2, 4, 8, 16, 31)`` in E=(C2)^5.  The ordinary Reidemeister--Schreier
presentation of its index-32 kernel K has 161 non-tree generators and 5056
relators.  This producer computes their integer exponent rows, finds the
mod-3 right nullspace, and Hensel-lifts each null vector to a functional in
F9.  A nonzero norm pairing proves the norm is nontrivial in
U/([K,K]K^9), a finite quotient.

This file intentionally has no dependency on the checker.  The checker
reconstructs the same objects in a separate implementation.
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


def free_reduce(word: Iterable[int]) -> list[int]:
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
    return free_reduce(out)


def exact_norm(f2_word: list[int]) -> list[int]:
    mapped: list[int] = []
    for letter in f2_word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof row is not a signed F2 word")
        mapped.append((1 if letter > 0 else -1) if abs(letter) == 1
                     else (4 if letter > 0 else -4))
    mapped = free_reduce(mapped)
    orbit: list[list[int]] = []
    current = mapped
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    result: list[int] = []
    for current in reversed(orbit):
        result = free_reduce(result + current)
    return result


def load_inputs(source: Path, relator_path: Path, word_path: Path) -> tuple[
        list[list[int]], list[list[int]], list[list[Any]], str]:
    source_bytes = source.read_bytes()
    if hashlib.sha256(source_bytes).hexdigest() != SOURCE_SHA:
        raise ValueError("canonical source SHA drift")
    source_obj = json.loads(source_bytes.decode("utf-8"))
    if source_obj.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("canonical source schema drift")
    if source_obj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("canonical rho drift")

    rel_obj = json.loads(relator_path.read_text(encoding="utf-8"))
    if rel_obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = rel_obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    relators = [[int(x) for x in word] for word in relators]
    if digest(relators) != RELATOR_SHA or rel_obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("relator digest drift")
    source_relators = [[int(x) for x in word] for word in source_obj["all_relators"]]
    if source_relators != relators:
        raise ValueError("source/relator artifact mismatch")
    if any(any(x == 0 or abs(x) > 6 for x in word) for word in relators):
        raise ValueError("signed relator alphabet drift")

    raw = word_path.read_bytes()
    word_obj = json.loads(raw.decode("utf-8"))
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1":
        raise ValueError("word artifact schema drift")
    if word_obj.get("count") != 972 or word_obj.get("source_target_key_digest") != TARGET_SHA:
        raise ValueError("word artifact metadata drift")
    if word_obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word artifact tuple digest drift")
    raw_rows = word_obj.get("rows")
    if not isinstance(raw_rows, list) or len(raw_rows) != 972:
        raise ValueError("word artifact row count drift")
    rows: list[list[Any]] = []
    for index, row in enumerate(raw_rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word artifact row shape drift")
        m, key, word = row
        if word == "":
            if index not in (0, 891):
                raise ValueError("unexpected legacy empty row")
            word = []
        if type(m) is not int or not isinstance(key, list) or not isinstance(word, list):
            raise ValueError("word artifact row type drift")
        rows.append([m, key, [int(x) for x in word]])
    if digest(rows) != ROWS_SHA or word_obj.get("canonical_bytes_sha256") != ROWS_SHA:
        raise ValueError("normalized word artifact digest drift")
    keys: list[str] = []
    for m, key, _ in rows:
        if len(key) != 3 or key[0] != m:
            raise ValueError("word artifact key drift")
        _, can9, can4 = key
        flat: list[int] = []
        for pair in can9:
            if not isinstance(pair, list) or len(pair) != 2:
                raise ValueError("D9 key drift")
            flat.extend(int(x) for x in pair)
        if not isinstance(can4, list):
            raise ValueError("D4 key drift")
        keys.append("(" + str(m) + ";" + ",".join(map(str, flat)) + ";" +
                    ",".join(map(str, can4)) + ")")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != TARGET_SHA:
        raise ValueError("target key digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != NORM_SHA:
        raise ValueError("exact norm digest drift")
    return relators, norms, rows, hashlib.sha256(raw).hexdigest()


def transversal() -> list[list[int]]:
    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def schreier_pairs() -> tuple[list[list[int]], dict[tuple[int, int], int | None], list[list[int]]]:
    reps = transversal()
    pair_id: dict[tuple[int, int], int | None] = {}
    pair_words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = free_reduce(reps[mask] + [gen] +
                               [-x for x in reversed(reps[mask ^ bit])])
            if word:
                pair_id[(mask, gen)] = len(pair_words) + 1
                pair_words.append(word)
            else:
                pair_id[(mask, gen)] = None
    return reps, pair_id, pair_words


def rewrite_rs(word: list[int], pair_id: dict[tuple[int, int], int | None],
               start: int = 0) -> tuple[list[int], int]:
    mask = start
    out: list[int] = []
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
    return free_reduce(out), mask


def build_rs(relators: list[list[int]]) -> tuple[list[list[int]], dict[str, Any]]:
    reps, pair_id, pair_words = schreier_pairs()
    rows: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            rewritten, end = rewrite_rs(relator, pair_id, start)
            if end != start:
                raise ValueError("relator does not close in C2^5 quotient")
            if rewritten:
                rows.append(rewritten)
    if len(pair_words) != 161 or len(rows) != 5056:
        raise ValueError("ordinary RS dimensions drift")
    return rows, {"transversal": reps, "pair_words": pair_words,
                  "generator_count": len(pair_words), "relator_count": len(rows)}


def exponent_vector(word: list[int], width: int) -> list[int]:
    out = [0] * width
    for letter in word:
        index = abs(letter) - 1
        if not 0 <= index < width:
            raise ValueError("RS generator index drift")
        out[index] += 1 if letter > 0 else -1
    return out


def row_basis_mod3(rows: list[list[int]], width: int) -> list[list[int]]:
    basis: dict[int, list[int]] = {}
    for raw in rows:
        row = [x % 3 for x in raw]
        while len(row) < width:
            row.append(0)
        while True:
            pivot = next((i for i, value in enumerate(row) if value), None)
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
    return [basis[pivot] for pivot in sorted(basis)]


def nullspace_mod3(echelon: list[list[int]], width: int) -> list[list[int]]:
    pivots = [next(i for i, x in enumerate(row) if x) for row in echelon]
    pivot_set = set(pivots)
    result: list[list[int]] = []
    for free_col in [i for i in range(width) if i not in pivot_set]:
        vector = [0] * width
        vector[free_col] = 1
        for pivot, row in reversed(list(zip(pivots, echelon))):
            vector[pivot] = (-sum(row[j] * vector[j]
                                   for j in range(pivot + 1, width))) % 3
        result.append(vector)
    return result


def solve_mod3(rows: list[list[int]], rhs: list[int], width: int) -> list[int] | None:
    """Solve rows*g=rhs over F3, retaining an independent equation basis."""
    if len(rows) != len(rhs):
        raise ValueError("linear-system shape drift")
    basis: dict[int, tuple[list[int], int]] = {}
    for raw, raw_rhs in zip(rows, rhs):
        row = [x % 3 for x in raw]
        value = raw_rhs % 3
        while len(row) < width:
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
    solution = [0] * width
    for pivot in sorted(basis, reverse=True):
        row, value = basis[pivot]
        solution[pivot] = (value - sum(row[j] * solution[j]
                                       for j in range(pivot + 1, width))) % 3
    return solution


def run(relators: list[list[int]], norms: list[list[int]],
        rows: list[list[Any]], artifact_raw_sha: str) -> dict[str, Any]:
    rs_words, rs_meta = build_rs(relators)
    width = rs_meta["generator_count"]
    _, pair_id, pair_words = schreier_pairs()
    norm_rs: list[list[int]] = []
    for norm in norms:
        rewritten, end = rewrite_rs(norm, pair_id, 0)
        if end != 0:
            raise ValueError("norm does not close in C2^5 quotient")
        norm_rs.append(rewritten)

    rs_int = [exponent_vector(word, width) for word in rs_words]
    norm_int = [exponent_vector(word, width) for word in norm_rs]
    rs_mod3 = [[x % 3 for x in row] for row in rs_int]
    echelon = row_basis_mod3(rs_mod3, width)
    null = nullspace_mod3(echelon, width)
    selected: tuple[int, list[int], list[int], list[int], list[int]] | None = None
    liftable = 0
    for basis_index, f0 in enumerate(null):
        af0 = [sum(a * b for a, b in zip(row, f0)) for row in rs_int]
        if any(value % 3 for value in af0):
            raise ValueError("mod-3 nullspace self-check failed")
        rhs = [-(value // 3) % 3 for value in af0]
        correction = solve_mod3(rs_mod3, rhs, width)
        if correction is None:
            continue
        liftable += 1
        functional = [(a + 3 * b) % 9 for a, b in zip(f0, correction)]
        if any(sum(a * b for a, b in zip(row, functional)) % 9
               for row in rs_int):
            raise ValueError("Hensel lift equation failed")
        pairings = [sum(a * b for a, b in zip(row, functional)) % 9
                    for row in norm_int]
        witness = next((i for i, value in enumerate(pairings) if value), None)
        if witness is not None and selected is None:
            selected = (basis_index, f0, correction, functional, pairings)

    if selected is None:
        status = "UNKNOWN_ALLPASS_MOD9_FUNCTIONAL_LANE"
        basis_index = None
        f0 = correction = functional = []
        pairings = [0] * len(norm_rs)
        witness = None
    else:
        basis_index, f0, correction, functional, pairings = selected
        witness = next(i for i, value in enumerate(pairings) if value)
        status = "B4_A_SIDE_MOD9_FUNCTIONAL_CERTIFICATE"
    result: dict[str, Any] = {
        "schema": "d972-b4-u-mod9-functional/v1",
        "status": status,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "rho_words_source": "universal_v2_canonical",
        "rho_words_sha256": RHO_SHA,
        "rho_words": [list(x) for x in RHO],
        "epi_generator_masks": list(GEN_BITS),
        "target_key_digest": TARGET_SHA,
        "frozen_tuple_sha256": TUPLE_SHA,
        "normalized_rows_sha256": ROWS_SHA,
        "word_key_artifact_raw_sha256": artifact_raw_sha,
        "roof_norm_words_sha256": NORM_SHA,
        "rs_generator_count": width,
        "rs_relator_count": len(rs_words),
        "rs_pair_words_sha256": digest(pair_words),
        "rs_relators_sha256": digest(rs_words),
        "rs_exponent_rows_sha256": digest(rs_int),
        "rs_exponent_rows_mod3_sha256": digest(rs_mod3),
        "rs_norm_words_sha256": digest(norm_rs),
        "rs_norm_exponent_rows_sha256": digest(norm_int),
        "rs_norm_exponent_rows_mod9_sha256": digest([[x % 9 for x in row]
                                                       for row in norm_int]),
        "modulus": 9,
        "base_modulus": 3,
        "rs_rank_mod3": len(echelon),
        "functional_nullity_mod3": len(null),
        "liftable_null_basis_count": liftable,
        "null_basis_index": basis_index,
        "functional_mod3": f0,
        "hensel_correction_mod3": correction,
        "functional": functional,
        "norm_pairings_mod9": pairings,
        "witness_index": None if witness is None else witness + 1,
        "witness_key": None if witness is None else rows[witness][1],
        "witness_norm_word": None if witness is None else norms[witness],
        "witness_norm_sha256": None if witness is None else digest(norms[witness]),
        "witness_rs_word": None if witness is None else norm_rs[witness],
        "witness_pairing_mod9": None if witness is None else pairings[witness],
        "norm_count": len(norms),
        "norm_phi_zero": True,
        "finite_quotient": "U_M/([K,K]K^9)",
        "kernel_characteristic": True,
        "proof_level": "FINITE_MOD9_FUNCTIONAL_REPLAY_REQUIRED",
    }
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, rows, raw_sha = load_inputs(
        args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    result = run(relators, norms, rows, raw_sha)
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n",
                                      encoding="utf-8")
    print(json.dumps({key: result[key] for key in (
        "status", "rs_generator_count", "rs_relator_count", "rs_rank_mod3",
        "functional_nullity_mod3", "liftable_null_basis_count", "witness_index",
        "witness_pairing_mod9")}, sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_MOD9_FUNCTIONAL_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
