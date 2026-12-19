#!/usr/bin/env python3
"""Independent receipt gate for the raw K metabelian KBMAG lane.

The checker does not import the GAP producer, its replay, or any producer
module.  It reconstructs the canonical C2^5 transversal, ordinary
Reidemeister--Schreier relators, and all 972 exact F6 norm rows from the
pinned JSON artifacts.  It then checks the exported commutator/norm ledgers,
their digests, and the exact integer Smith data claimed for K_ab=C9^10.
An all-empty producer ledger is never promoted to a terminal claim without
the separate GAP FSA/GpAxioms replay receipt.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


INPUT = Path("search/certs/d972_b4_p2_magnus_input_v2_20260816.json")
WORDS = Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
CONSTRUCTOR_SHA = "ae605e53f0a6823b6362ffe9e063cb9b4ea824ff1a28992c17da8706feb62576"
RHO_SHA = "23db316e11e6486e0475b8425ff8ea6666941b5bff0943bf872e39761d0398ed"
WORD_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
NORM_SHA = "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
RAW_RS_SHA = "29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e"
NORM_RS_SHA = "f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8"
RHO = [[-6, -5, -3], [3], [5], [-3, -2, -1], [-5, -4, -1], [1]]
GEN_BITS = [1, 2, 4, 8, 16, 31]


def cj(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fail(message: str) -> None:
    raise ValueError(message)


def free_reduce(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse(word: list[int]) -> list[int]:
    return [-x for x in reversed(word)]


def toggle(mask: int, bit: int) -> int:
    if bit == 31:
        return 31 - mask
    return mask - bit if mask // bit % 2 else mask + bit


def transversal(mask: int) -> list[int]:
    return [bit + 1 for bit in range(5) if mask // (2**bit) % 2]


def rs_rewrite(word: list[int], start: int, pair_id: list[list[int]]) -> list[int]:
    mask = start
    out: list[int] = []
    for letter in word:
        gen = abs(letter)
        bit = GEN_BITS[gen - 1]
        if letter > 0:
            identifier = pair_id[mask][gen - 1]
            if identifier:
                out.append(identifier)
            mask = toggle(mask, bit)
        else:
            mask = toggle(mask, bit)
            identifier = pair_id[mask][gen - 1]
            if identifier:
                out.append(-identifier)
    if mask != start:
        fail("RS word does not close")
    return free_reduce(out)


def build_raw(relators: list[list[int]]) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    reps = [transversal(mask) for mask in range(32)]
    pair_id = [[0] * 6 for _ in range(32)]
    pair_words: list[list[int]] = []
    for mask in range(32):
        for gen in range(1, 7):
            bit = GEN_BITS[gen - 1]
            raw = reps[mask] + [gen] + inverse(reps[toggle(mask, bit)])
            word = free_reduce(raw)
            if word:
                pair_words.append(word)
                pair_id[mask][gen - 1] = len(pair_words)
    if len(pair_words) != 161:
        fail(f"raw RS generator count drift: {len(pair_words)}")
    raw_relators: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            row = rs_rewrite(relator, start, pair_id)
            if row:
                raw_relators.append(row)
    if len(raw_relators) != 5056:
        fail(f"raw RS relator count drift: {len(raw_relators)}")
    return pair_words, raw_relators, pair_id


def rho_map(word: list[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = RHO[abs(letter) - 1]
        out.extend(inverse(image) if letter < 0 else image)
    return free_reduce(out)


def exact_norm(f2_word: list[int]) -> list[int]:
    image: list[int] = []
    for letter in f2_word:
        if abs(letter) == 1:
            image.append(1 if letter > 0 else -1)
        elif abs(letter) == 2:
            image.append(4 if letter > 0 else -4)
        else:
            fail("F2 word alphabet drift")
    image = free_reduce(image)
    orbit: list[list[int]] = []
    value = image
    for _ in range(5):
        orbit.append(value)
        value = rho_map(value)
    result: list[int] = []
    for value in reversed(orbit):
        result = free_reduce(result + value)
    return result


def factorint(value: int) -> dict[int, int]:
    result: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            result[divisor] = result.get(divisor, 0) + 1
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        result[value] = result.get(value, 0) + 1
    return result


def elementary_divisors(diagonal: list[int]) -> list[int]:
    result: list[int] = []
    for raw in diagonal:
        value = int(raw)
        if value == 0:
            result.append(0)
        elif abs(value) > 1:
            for prime, exponent in factorint(abs(value)).items():
                result.append(prime**exponent)
    return sorted(result)


def exact_snf(raw_relators: list[list[int]]) -> list[int]:
    rows = [[0] * 161 for _ in raw_relators]
    for output, word in zip(rows, raw_relators):
        for letter in word:
            output[abs(letter) - 1] += 1 if letter > 0 else -1
    smith = smith_normal_form(Matrix(rows), domain=ZZ)
    diagonal = [int(smith[i, i]) for i in range(min(smith.shape))]
    diagonal.extend([0] * (161 - len(diagonal)))
    return elementary_divisors(diagonal)


def canonical_reconstruct() -> tuple[list[list[int]], list[list[int]]]:
    constructor = Path("search/d972_b4_u_anupq_kernel_v2.g")
    if sha(constructor.read_bytes()) != CONSTRUCTOR_SHA:
        fail("raw RS constructor SHA drift")
    source_raw = INPUT.read_bytes()
    if sha(source_raw) != SOURCE_SHA:
        fail("canonical input SHA drift")
    source = json.loads(source_raw.decode())
    if source.get("schema") != "d972-b4-p2-magnus-input/v2":
        fail("canonical input schema drift")
    if source.get("rho_words") != RHO or source.get("all_relators_sha256") != RELATOR_SHA:
        fail("canonical rho/relator pin drift")
    if sha(cj(RHO).encode()) != RHO_SHA:
        fail("canonical rho digest mismatch")
    relators = source.get("all_relators")
    if not isinstance(relators, list) or len(relators) != 158:
        fail("canonical relator count drift")
    if sha(cj(relators).encode()) != RELATOR_SHA:
        fail("canonical relator digest mismatch")

    word_raw = WORDS.read_bytes()
    if sha(word_raw) != WORD_SHA:
        fail("word artifact SHA drift")
    word_obj = json.loads(word_raw.decode())
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1" or word_obj.get("count") != 972:
        fail("word artifact schema/count drift")
    rows = word_obj.get("rows")
    if not isinstance(rows, list) or len(rows) != 972:
        fail("word artifact row count drift")
    if sha(cj(rows).encode()) != word_obj.get("canonical_bytes_sha256"):
        fail("word artifact row digest mismatch")
    norms = []
    for row in rows:
        roof = row[2]
        if roof == "":
            roof = []
        norms.append(exact_norm(roof))
    if sha(cj(norms).encode()) != NORM_SHA:
        fail("exact norm digest drift")
    _, raw_relators, pair_id = build_raw(relators)
    norm_rows = [rs_rewrite(norm, 0, pair_id) for norm in norms]
    if sha(cj(raw_relators).encode()) != RAW_RS_SHA:
        fail("raw RS digest drift")
    if sha(cj(norm_rows).encode()) != NORM_RS_SHA:
        fail("norm RS digest drift")
    return raw_relators, norm_rows


def validate_receipt(receipt_path: Path, raw_relators: list[list[int]], norm_rows: list[list[int]]) -> dict:
    receipt_raw = receipt_path.read_bytes()
    receipt = json.loads(receipt_raw.decode())
    if receipt.get("schema") != "d972-b4-u-metabelian-kbmag/v1":
        fail("receipt schema drift")
    expected = {
        "source_sha256": SOURCE_SHA,
        "rs_constructor_sha256": CONSTRUCTOR_SHA,
        "rho_words_sha256": RHO_SHA,
        "relator_sha256": RELATOR_SHA,
        "word_artifact_sha256": WORD_SHA,
        "norm_original_sha256": NORM_SHA,
        "raw_rs_relators_sha256": RAW_RS_SHA,
        "norm_rs_sha256": NORM_RS_SHA,
        "raw_rs_generator_count": 161,
        "raw_rs_relator_count": 5056,
        "norm_count": 972,
        "commutator_count": 12880,
    }
    for key, value in expected.items():
        if receipt.get(key) != value:
            fail(f"receipt {key} drift")
    if receipt.get("automatic_success") is not True or receipt.get("gpgenmult_rechecked") is not True:
        fail("receipt automatic/GpGenMult gate failed")
    if receipt.get("gpcheckmult_rechecked") is not True or receipt.get("gpaxioms_rechecked") is not True:
        fail("receipt GpCheckMult/GpAxioms gate failed")
    if receipt.get("abelian_invariants") != [9] * 10:
        fail("receipt K_ab is not pinned to C9^10")
    comm = receipt.get("commutator_ledger")
    norms = receipt.get("norm_ledger")
    if not isinstance(comm, list) or len(comm) != 12880 or any(type(x) is not bool for x in comm):
        fail("commutator ledger shape drift")
    if not isinstance(norms, list) or len(norms) != 972 or any(type(x) is not bool for x in norms):
        fail("norm ledger shape drift")
    if sha(cj(comm).encode()) != receipt.get("commutator_ledger_sha256"):
        fail("commutator ledger digest mismatch")
    if sha(cj(norms).encode()) != receipt.get("norm_ledger_sha256"):
        fail("norm ledger digest mismatch")
    if receipt.get("commutator_empty_count") != sum(comm):
        fail("commutator empty count mismatch")
    if receipt.get("norm_empty_count") != sum(norms):
        fail("norm empty count mismatch")
    names = receipt.get("automaton_names")
    bindings = receipt.get("automaton_bindings")
    paths = receipt.get("automaton_paths")
    states = receipt.get("automaton_states")
    automata_sha = receipt.get("automaton_sha256")
    if names not in (["wa", "diff1", "diff2"], ["wa", "diff1", "diff2", "reduction"]):
        fail("automaton name ledger drift")
    if not all(isinstance(x, list) for x in (bindings, paths, states, automata_sha)):
        fail("automaton ledger type drift")
    if not (len(names) == len(bindings) == len(paths) == len(states) == len(automata_sha)):
        fail("automaton ledger length drift")
    snf = exact_snf(raw_relators)
    if snf != [9] * 10:
        fail(f"independent raw K SNF is not C9^10: {snf}")
    result = {
        "schema": "d972-b4-u-metabelian-kbmag-check/v1",
        "status": "UNKNOWN_K_NONABELIAN" if sum(comm) != 12880
        else "B4_A_CANDIDATE_PENDING_REPLAY" if sum(norms) < 972
        else "B4_B_CANDIDATE_PENDING_REPLAY",
        "proof_level": "INDEPENDENT_CANONICAL_RS_LEDGER_AND_SNF_GATE",
        "producer_receipt_sha256": sha(receipt_raw),
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "norm_original_sha256": NORM_SHA,
        "raw_rs_relators_sha256": RAW_RS_SHA,
        "norm_rs_sha256": NORM_RS_SHA,
        "raw_rs_generator_count": 161,
        "raw_rs_relator_count": len(raw_relators),
        "norm_count": len(norm_rows),
        "commutator_empty_count": sum(comm),
        "norm_empty_count": sum(norms),
        "independent_snf": [9] * 10,
        "terminal_claim": False,
    }
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        raw_relators, norm_rows = canonical_reconstruct()
        result = validate_receipt(args.receipt, raw_relators, norm_rows)
        args.output.write_text(cj(result) + "\n", encoding="utf-8")
        print("B4_METABELIAN_CHECK_V1", f"status={result['status']}",
              f"comm_empty={result['commutator_empty_count']}/12880",
              f"norm_empty={result['norm_empty_count']}/972", f"output={args.output}")
        return 0
    except (KeyError, OSError, TypeError, ValueError) as exc:
        print(f"B4_METABELIAN_CHECK_V1_ERROR {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
