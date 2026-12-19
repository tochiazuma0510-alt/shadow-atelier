#!/usr/bin/env python3
"""Independent checker for the twisted-Alexander affine lane.

The producer is not imported.  This replay reconstructs the canonical input,
the 32-coset RS presentation, the order-9 Hensel character candidates, and
the Fox translation rows over F19.  A checked null vector is the translation
part of explicit AGL(1,19) images of all 161 Schreier generators.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
DEFAULT_RELATORS = ROOT / "ci" / "out" / "d972_b4_u_relators_v1.json"
DEFAULT_WORDS = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
P = 19
ZETA = 4
WIDTH = 161
GEN_BITS = (1, 2, 4, 8, 16, 31)
RHO = ((-6, -5, -3), (3,), (5,), (-3, -2, -1), (-5, -4, -1), (1,))
PINS = {
    "source_sha256": "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9",
    "relator_sha256": "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e",
    "rho_words_sha256": "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed",
    "target_key_digest": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "frozen_tuple_sha256": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "normalized_rows_sha256": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
    "roof_norm_words_sha256": "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e",
}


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


def exact_norm(f2_word: list[int]) -> list[int]:
    current: list[int] = []
    for letter in f2_word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("F2 alphabet drift")
        current.append((1 if letter > 0 else -1) if abs(letter) == 1 else
                       (4 if letter > 0 else -4))
    current = reduce_word(current)
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out: list[int] = []
    for current in reversed(orbit):
        out = reduce_word(out + current)
    return out


def load_inputs(source: Path, relator_path: Path, word_path: Path) -> tuple[
        list[list[int]], list[list[int]], list[list[Any]], str]:
    source_raw = source.read_bytes()
    if hashlib.sha256(source_raw).hexdigest() != PINS["source_sha256"]:
        raise ValueError("source SHA drift")
    source_obj = json.loads(source_raw.decode("utf-8"))
    if source_obj.get("schema") != "d972-b4-p2-magnus-input/v2" or source_obj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("source schema/rho drift")
    rel_obj = json.loads(relator_path.read_text(encoding="utf-8"))
    if rel_obj.get("schema") != "d972-b4-u-relators/v1":
        raise ValueError("relator schema drift")
    relators = rel_obj.get("relators")
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    relators = [[int(x) for x in row] for row in relators]
    if digest(relators) != PINS["relator_sha256"] or rel_obj.get("canonical_bytes_sha256") != PINS["relator_sha256"]:
        raise ValueError("relator digest drift")
    if relators != [[int(x) for x in row] for row in source_obj["all_relators"]]:
        raise ValueError("source/relator mismatch")
    raw = word_path.read_bytes()
    obj = json.loads(raw.decode("utf-8"))
    if obj.get("schema") != "d972-b4-word-key-artifact/v1" or obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if obj.get("source_target_key_digest") != PINS["target_key_digest"] or obj.get("frozen_tuple_sha256") != PINS["frozen_tuple_sha256"]:
        raise ValueError("word artifact pins drift")
    raw_rows = obj.get("rows")
    if not isinstance(raw_rows, list) or len(raw_rows) != 972:
        raise ValueError("word rows count drift")
    rows: list[list[Any]] = []
    keys: list[str] = []
    for index, row in enumerate(raw_rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word row shape drift")
        m, key, word = row
        if word == "":
            if index not in (0, 891):
                raise ValueError("legacy empty row drift")
            word = []
        if type(m) is not int or not isinstance(key, list) or not isinstance(word, list):
            raise ValueError("word row type drift")
        rows.append([m, key, [int(x) for x in word]])
        if len(key) != 3 or key[0] != m:
            raise ValueError("word key shape drift")
        _, can9, can4 = key
        flat: list[int] = []
        for pair in can9:
            if not isinstance(pair, list) or len(pair) != 2:
                raise ValueError("D9 key shape drift")
            flat.extend(int(x) for x in pair)
        if not isinstance(can4, list):
            raise ValueError("D4 key shape drift")
        keys.append("(" + str(m) + ";" + ",".join(map(str, flat)) + ";" +
                    ",".join(map(str, can4)) + ")")
    if digest(rows) != PINS["normalized_rows_sha256"] or obj.get("canonical_bytes_sha256") != PINS["normalized_rows_sha256"]:
        raise ValueError("word rows digest drift")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != PINS["target_key_digest"]:
        raise ValueError("target key digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != PINS["roof_norm_words_sha256"]:
        raise ValueError("norm digest drift")
    return relators, norms, rows, hashlib.sha256(raw).hexdigest()


def pair_ids() -> tuple[dict[tuple[int, int], int | None], list[list[int]]]:
    reps = [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]
    ids: dict[tuple[int, int], int | None] = {}
    words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = reduce_word(reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])])
            if word:
                ids[(mask, gen)] = len(words) + 1
                words.append(word)
            else:
                ids[(mask, gen)] = None
    if len(words) != WIDTH:
        raise ValueError("RS generator count drift")
    return ids, words


def rewrite(word: list[int], ids: dict[tuple[int, int], int | None], start: int = 0) -> tuple[list[int], int]:
    mask = start
    out: list[int] = []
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


def integer_vector(word: list[int]) -> list[int]:
    out = [0] * WIDTH
    for letter in word:
        index = abs(letter) - 1
        if not 0 <= index < WIDTH:
            raise ValueError("RS index drift")
        out[index] += 1 if letter > 0 else -1
    return out


def row_basis_mod3(rows: list[list[int]]) -> list[list[int]]:
    basis: dict[int, list[int]] = {}
    for raw in rows:
        row = [x % 3 for x in raw]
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
    return [basis[p] for p in sorted(basis)]


def nullspace_mod3(echelon: list[list[int]]) -> list[list[int]]:
    pivots = [next(i for i, x in enumerate(row) if x) for row in echelon]
    pset = set(pivots)
    out: list[list[int]] = []
    for free in [i for i in range(WIDTH) if i not in pset]:
        v = [0] * WIDTH
        v[free] = 1
        for pivot, row in reversed(list(zip(pivots, echelon))):
            v[pivot] = (-sum(row[j] * v[j] for j in range(pivot + 1, WIDTH))) % 3
        out.append(v)
    return out


def solve_mod3(rows: list[list[int]], rhs: list[int]) -> list[int] | None:
    basis: dict[int, tuple[list[int], int]] = {}
    for raw, raw_rhs in zip(rows, rhs):
        row = [x % 3 for x in raw]
        value = raw_rhs % 3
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
                    value = 2 * value % 3
                basis[pivot] = (row, value)
                break
            factor = row[pivot]
            row = [(x - factor * y) % 3 for x, y in zip(row, prior[0])]
            value = (value - factor * prior[1]) % 3
    solution = [0] * WIDTH
    for pivot in sorted(basis, reverse=True):
        row, value = basis[pivot]
        solution[pivot] = (value - sum(row[j] * solution[j] for j in range(pivot + 1, WIDTH))) % 3
    return solution


def hensel_characters(rs_words: list[list[int]]) -> list[list[int]]:
    integer_rows = [integer_vector(word) for word in rs_words]
    mod3 = [[x % 3 for x in row] for row in integer_rows]
    echelon = row_basis_mod3(mod3)
    null = nullspace_mod3(echelon)
    if len(null) != 10:
        raise ValueError("K_ab mod3 nullity drift")
    chars: list[list[int]] = []
    for f0 in null:
        values = [sum(a * b for a, b in zip(row, f0)) for row in integer_rows]
        if any(value % 3 for value in values):
            raise ValueError("mod3 character drift")
        correction = solve_mod3(mod3, [-(value // 3) % 3 for value in values])
        if correction is None:
            raise ValueError("Hensel character lift drift")
        f9 = [(a + 3 * b) % 9 for a, b in zip(f0, correction)]
        if any(sum(a * b for a, b in zip(row, f9)) % 9 for row in integer_rows):
            raise ValueError("Hensel character relation failure")
        chars.append(f9)
    return chars


def character_candidates(chars: list[list[int]]) -> list[list[int]]:
    out: list[list[int]] = []
    seen: set[tuple[int, ...]] = set()
    def add(c: list[int]) -> None:
        key = tuple(x % 9 for x in c)
        if key not in seen:
            seen.add(key)
            out.append(list(key))
    for c in chars:
        add(c)
    for i in range(len(chars)):
        for j in range(i + 1, len(chars)):
            add([(a + b) % 9 for a, b in zip(chars[i], chars[j])])
            add([(a - b) % 9 for a, b in zip(chars[i], chars[j])])
    rng = random.Random(19720816)
    for _ in range(120):
        coeff = [rng.randrange(9) for _ in chars]
        add([sum(c * row[i] for c, row in zip(coeff, chars)) % 9 for i in range(WIDTH)])
    return out


def fox_row(word: list[int], lambdas: list[int]) -> tuple[list[int], int]:
    row = [0] * WIDTH
    prefix = 1
    for letter in word:
        index = abs(letter) - 1
        lam = lambdas[index]
        if letter > 0:
            row[index] = (row[index] + prefix) % P
            prefix = prefix * lam % P
        else:
            inv = pow(lam, -1, P)
            row[index] = (row[index] - prefix * inv) % P
            prefix = prefix * inv % P
    return row, prefix


def sparse_basis(rows: list[list[int]]) -> dict[int, dict[int, int]]:
    basis: dict[int, dict[int, int]] = {}
    for raw in rows:
        row = {i: value % P for i, value in enumerate(raw) if value % P}
        while row:
            pivot = min(row)
            prior = basis.get(pivot)
            if prior is None:
                inv = pow(row[pivot], -1, P)
                basis[pivot] = {i: value * inv % P for i, value in row.items()}
                break
            factor = row[pivot]
            for i, value in list(prior.items()):
                residue = (row.get(i, 0) - factor * value) % P
                if residue:
                    row[i] = residue
                else:
                    row.pop(i, None)
    return basis


def sparse_nullspace(basis: dict[int, dict[int, int]]) -> list[list[int]]:
    pivots = sorted(basis)
    pset = set(pivots)
    out: list[list[int]] = []
    for free in [i for i in range(WIDTH) if i not in pset]:
        v = [0] * WIDTH
        v[free] = 1
        for pivot in reversed(pivots):
            v[pivot] = (-sum(value * v[i] for i, value in basis[pivot].items()
                              if i > pivot)) % P
        out.append(v)
    return out


def affine_rows(words: list[list[int]], lambdas: list[int]) -> list[list[int]]:
    rows: list[list[int]] = []
    for word in words:
        row, final = fox_row(word, lambdas)
        if final != 1:
            raise ValueError("character endpoint drift")
        rows.append(row)
    return rows


def verify(receipt: dict[str, Any], relators: list[list[int]], norms: list[list[int]],
           rows: list[list[Any]]) -> dict[str, Any]:
    if receipt.get("schema") != "d972-b4-u-alexander/v1":
        raise ValueError("receipt schema drift")
    for field, expected in PINS.items():
        if receipt.get(field) != expected:
            raise ValueError(field + " pin drift")
    if receipt.get("rho_words") != [list(x) for x in RHO] or receipt.get("prime") != P or receipt.get("zeta") != ZETA:
        raise ValueError("field/rho pins drift")
    ids, pair_words = pair_ids()
    rs_words: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            row, end = rewrite(relator, ids, start)
            if end != start:
                raise ValueError("relator endpoint drift")
            if row:
                rs_words.append(row)
    if len(rs_words) != 5056 or digest(rs_words) != receipt.get("rs_relators_sha256"):
        raise ValueError("RS word digest drift")
    norm_words: list[list[int]] = []
    for norm in norms:
        row, end = rewrite(norm, ids)
        if end != 0:
            raise ValueError("norm endpoint drift")
        norm_words.append(row)
    if digest(norm_words) != receipt.get("rs_norm_words_sha256"):
        raise ValueError("RS norm digest drift")
    if receipt.get("rs_pair_words_sha256") != digest(pair_words):
        raise ValueError("pair word digest drift")
    chars = hensel_characters(rs_words)
    if receipt.get("character_basis_count") != 10 or receipt.get("character_basis_sha256") != digest(chars):
        raise ValueError("character basis drift")
    candidates = character_candidates(chars)
    status = receipt.get("status")
    tested = receipt.get("tested_candidates")
    if not isinstance(tested, list) or receipt.get("candidate_count") not in (None, len(candidates)):
        raise ValueError("candidate ledger drift")
    max_index = len(tested)
    for position, entry in enumerate(tested):
        if not isinstance(entry, dict) or entry.get("index") != position:
            raise ValueError("candidate index drift")
        index = int(entry["index"])
        if not 0 <= index < len(candidates):
            raise ValueError("candidate range drift")
        lambdas = [pow(ZETA, c, P) for c in candidates[index]]
        rel_fox = affine_rows(rs_words, lambdas)
        basis = sparse_basis(rel_fox)
        null = sparse_nullspace(basis)
        if entry.get("rank") != len(basis) or entry.get("nullity") != len(null):
            raise ValueError("candidate rank drift")
        if len(null) > 1:
            norm_fox = affine_rows(norm_words, lambdas)
            for translation in null:
                if any(sum(a * b for a, b in zip(row, translation)) % P for row in norm_fox):
                    # A receipt claiming all-pass cannot omit this witness.
                    if status != "B4_A_SIDE_ALEXANDER_FUNCTIONAL_CERTIFICATE":
                        raise ValueError("unrecorded affine witness")
    if status == "UNKNOWN_ALLPASS_ALEXANDER_CANDIDATES":
        return {"schema": "d972-b4-u-alexander-independent-check/v1",
                "status": "UNKNOWN_ALLPASS_ALEXANDER_CROSSCHECKED", "exit_code": 2}
    if status != "B4_A_SIDE_ALEXANDER_FUNCTIONAL_CERTIFICATE":
        raise ValueError("status drift")
    index = receipt.get("character_candidate_index")
    if not isinstance(index, int) or not 0 <= index < len(candidates) or index >= max_index:
        raise ValueError("witness candidate index drift")
    coeff = candidates[index]
    if receipt.get("character_coefficients_mod9") != coeff:
        raise ValueError("character coefficients drift")
    lambdas = [pow(ZETA, c, P) for c in coeff]
    if receipt.get("lambda_images_mod19") != lambdas:
        raise ValueError("lambda images drift")
    rel_fox = affine_rows(rs_words, lambdas)
    norm_fox = affine_rows(norm_words, lambdas)
    if receipt.get("fox_relator_rows_sha256") != digest(rel_fox) or receipt.get("fox_norm_rows_sha256") != digest(norm_fox):
        raise ValueError("Fox row digest drift")
    basis = sparse_basis(rel_fox)
    null = sparse_nullspace(basis)
    if receipt.get("fox_relator_rank_mod19") != len(basis) or receipt.get("translation_nullity_mod19") != len(null):
        raise ValueError("translation dimensions drift")
    null_index = receipt.get("translation_null_basis_index")
    if not isinstance(null_index, int) or not 0 <= null_index < len(null):
        raise ValueError("translation basis index drift")
    translation = null[null_index]
    if receipt.get("translation_images_mod19") != translation:
        raise ValueError("translation vector drift")
    if receipt.get("affine_generator_images") != [[translation[i], lambdas[i]] for i in range(WIDTH)]:
        raise ValueError("affine generator images drift")
    pairings = [sum(a * b for a, b in zip(row, translation)) % P for row in norm_fox]
    if receipt.get("norm_pairings_mod19") != pairings:
        raise ValueError("norm pairing drift")
    witness = receipt.get("witness_index")
    if not isinstance(witness, int) or not 1 <= witness <= 972 or not pairings[witness - 1]:
        raise ValueError("nonzero witness missing")
    if receipt.get("witness_norm_word") != norms[witness - 1] or receipt.get("witness_rs_word") != norm_words[witness - 1]:
        raise ValueError("witness binding drift")
    if receipt.get("witness_pairing_mod19") != pairings[witness - 1]:
        raise ValueError("witness pairing drift")
    return {"schema": "d972-b4-u-alexander-independent-check/v1",
            "status": "B4_A_SIDE_ALEXANDER_CROSSCHECKED", "exit_code": 0}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, rows, raw_sha = load_inputs(
        args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve())
    receipt_raw = args.receipt.resolve().read_bytes()
    receipt = json.loads(receipt_raw.decode("utf-8"))
    if receipt.get("word_key_artifact_raw_sha256") != raw_sha:
        raise ValueError("word artifact raw SHA drift")
    result = verify(receipt, relators, norms, rows)
    result["producer_receipt_sha256"] = hashlib.sha256(receipt_raw).hexdigest()
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
