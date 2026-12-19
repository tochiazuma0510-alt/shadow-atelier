#!/usr/bin/env python3
"""Produce a finite B4-A functional certificate in the mod-3 RS quotient.

The canonical map sends U_M onto E=(C2)^5 with generator bits
1,2,4,8,16,31.  This file constructs the ordinary Reidemeister--Schreier
presentation of K=ker(U_M->E) using the deterministic 32-word transversal.
It then reduces all 5056 Schreier relators modulo 3 and searches the right
nullspace for a functional which is nonzero on an exact pentagon norm.

The mathematical implication of a witness is finite and exact: N=[K,K]K^3
is characteristic in K and K is normal in U_M, so U_M/N is finite.  A
functional annihilating every RS relator but pairing nontrivially with a norm
proves that norm is not in N, hence is nonidentity in U_M/N.  The result is
replayed by the separate checker; all-pass is explicitly UNKNOWN.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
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
    for letter in word:
        letter = int(letter)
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
    jword: list[int] = []
    for letter in f2_word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof row is not a signed F2 word")
        if abs(letter) == 1:
            jword.append(1 if letter > 0 else -1)
        else:
            jword.append(4 if letter > 0 else -4)
    jword = free_reduce(jword)
    orbit: list[list[int]] = []
    current = jword
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out: list[int] = []
    for current in reversed(orbit):
        out = free_reduce(out + current)
    return out


def load_relators(path: Path) -> list[list[int]]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if obj.get("schema") not in ("d972-b4-u-relators/v1", "d972-b4-p2-magnus-input/v2"):
        raise ValueError("relator schema drift")
    relators = obj.get("relators", obj.get("all_relators"))
    if not isinstance(relators, list) or len(relators) != 158:
        raise ValueError("relator count drift")
    checked = [[int(x) for x in word] for word in relators]
    if digest(checked) != RELATOR_SHA:
        raise ValueError("relator digest drift")
    declared = obj.get("canonical_bytes_sha256", obj.get("all_relators_sha256"))
    if declared != RELATOR_SHA:
        raise ValueError("relator declared digest drift")
    if any(any(x == 0 or abs(x) > 6 for x in word) for word in checked):
        raise ValueError("signed relator alphabet drift")
    return checked


def load_inputs(source: Path, relator_path: Path, word_path: Path) -> tuple[list[list[int]], list[list[int]], str, str]:
    source_bytes = source.read_bytes()
    if hashlib.sha256(source_bytes).hexdigest() != SOURCE_SHA:
        raise ValueError("canonical source SHA drift")
    source_obj = json.loads(source_bytes.decode("utf-8"))
    if source_obj.get("schema") != "d972-b4-p2-magnus-input/v2":
        raise ValueError("canonical source schema drift")
    if source_obj.get("rho_words") != [list(x) for x in RHO]:
        raise ValueError("canonical rho drift")
    relators = load_relators(relator_path)
    source_rels = [[int(x) for x in w] for w in source_obj["all_relators"]]
    if source_rels != relators or digest(source_rels) != RELATOR_SHA:
        raise ValueError("source and relator artifact mismatch")

    artifact_bytes = word_path.read_bytes()
    artifact_raw_sha = hashlib.sha256(artifact_bytes).hexdigest()
    artifact = json.loads(artifact_bytes.decode("utf-8"))
    if artifact.get("schema") != "d972-b4-word-key-artifact/v1":
        raise ValueError("word artifact schema drift")
    if artifact.get("count") != 972 or artifact.get("source_target_key_digest") != TARGET_SHA:
        raise ValueError("word artifact metadata drift")
    if artifact.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word artifact tuple digest drift")
    raw_rows = artifact.get("rows")
    if not isinstance(raw_rows, list) or len(raw_rows) != 972:
        raise ValueError("word artifact row count drift")
    rows: list[list[Any]] = []
    for i, row in enumerate(raw_rows):
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("word artifact row shape drift")
        m, key, word = row
        if word == "":
            if i not in (0, 891):
                raise ValueError("unexpected legacy empty row")
            word = []
        if not isinstance(m, int) or not isinstance(key, list) or not isinstance(word, list):
            raise ValueError("word artifact row type drift")
        rows.append([m, key, [int(x) for x in word]])
    if digest(rows) != ROWS_SHA or artifact.get("canonical_bytes_sha256") != ROWS_SHA:
        raise ValueError("normalized word artifact digest drift")
    keys: list[str] = []
    for m, key, _ in rows:
        if not isinstance(key, list) or len(key) != 3 or key[0] != m:
            raise ValueError("word artifact key drift")
        _, can9, can4 = key
        flat: list[int] = []
        for pair in can9:
            if not isinstance(pair, list) or len(pair) != 2:
                raise ValueError("D9 key drift")
            flat.extend(int(x) for x in pair)
        keys.append("(" + str(m) + ";" + ",".join(map(str, flat)) + ";" +
                    ",".join(map(str, can4)) + ")")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != TARGET_SHA:
        raise ValueError("target key digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != NORM_SHA:
        raise ValueError("exact norm digest drift")
    return relators, norms, artifact_raw_sha, digest(rows)


def transversal() -> list[list[int]]:
    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def schreier_pairs() -> tuple[list[list[int]], dict[tuple[int, int], int | None], list[list[int]]]:
    reps = transversal()
    pair_id: dict[tuple[int, int], int | None] = {}
    pair_words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            raw = reps[mask] + [gen] + [-x for x in reversed(reps[mask ^ bit])]
            word = free_reduce(raw)
            if not word:
                pair_id[(mask, gen)] = None
            else:
                pair_id[(mask, gen)] = len(pair_words) + 1
                pair_words.append(word)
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
    """Build the ordinary 161-generator, 5056-relator RS presentation."""
    reps, pair_id, pair_words = schreier_pairs()

    rs_rels: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            rewritten, end = rewrite_rs(relator, pair_id, start)
            if end != start:
                raise ValueError("relator does not close in C2^5 quotient")
            if rewritten:
                rs_rels.append(rewritten)
    if len(pair_words) != 161 or len(rs_rels) != 5056:
        raise ValueError("ordinary RS dimensions drift")
    metadata = {
        "transversal": reps,
        "generator_count": len(pair_words),
        "relator_count": len(rs_rels),
        "pair_words_sha256": digest(pair_words),
        "relator_lengths": [len(x) for x in rs_rels],
    }
    return rs_rels, metadata


def mod3_dot(a: list[int], b: list[int]) -> int:
    return sum(x * y for x, y in zip(a, b)) % 3


def exponent_vector(word: list[int], width: int) -> list[int]:
    vector = [0] * width
    for letter in word:
        index = abs(int(letter)) - 1
        if not 0 <= index < width:
            raise ValueError("RS generator index drift")
        vector[index] = (vector[index] + (1 if letter > 0 else -1)) % 3
    return vector


def row_basis_mod3(rows: list[list[int]], width: int) -> list[list[int]]:
    basis: dict[int, list[int]] = {}
    for raw in rows:
        row = [int(x) % 3 for x in raw] + [0] * (width - len(raw))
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
            if factor:
                row = [(x - factor * y) % 3 for x, y in zip(row, prior)]
    return [basis[p] for p in sorted(basis)]


def nullspace_mod3(echelon: list[list[int]], width: int) -> list[list[int]]:
    pivots = [next(i for i, x in enumerate(row) if x) for row in echelon]
    free = [i for i in range(width) if i not in set(pivots)]
    out: list[list[int]] = []
    for fcol in free:
        vector = [0] * width
        vector[fcol] = 1
        for pivot, row in reversed(list(zip(pivots, echelon))):
            vector[pivot] = (-sum(row[j] * vector[j] for j in range(pivot + 1, width))) % 3
        out.append(vector)
    return out


def selftest(relators: list[list[int]], norms: list[list[int]]) -> None:
    if len(RHO) != 6 or RHO[0] != (-6, -5, -3) or RHO[3] != (-3, -2, -1):
        raise ValueError("authoritative rho selftest failed")
    if digest(norms) != NORM_SHA or len(norms) != 972:
        raise ValueError("norm selftest failed")
    if sum(1 for word in norms if not word) != 2:
        raise ValueError("identity norm rows selftest failed")
    rs, meta = build_rs(relators)
    if meta["generator_count"] != 161 or meta["relator_count"] != 5056:
        raise ValueError("RS selftest dimensions failed")
    if len([1 for mask in range(32) for gen, bit in enumerate(GEN_BITS, 1)
            if free_reduce(transversal()[mask] + [gen] +
                           [-x for x in reversed(transversal()[mask ^ bit])])]) != 161:
        raise ValueError("Schreier tree selftest failed")
    if any(mod3_dot(exponent_vector(row, 161), [0] * 161) != 0 for row in rs):
        raise ValueError("mod3 zero selftest failed")


def run(relators: list[list[int]], norms: list[list[int]]) -> dict[str, Any]:
    rs_rels, rs_meta = build_rs(relators)
    width = rs_meta["generator_count"]
    rs_digest = digest(rs_rels)
    norm_rs: list[list[int]] = []
    _, pair_id, _ = schreier_pairs()
    for norm in norms:
        out, mask = rewrite_rs(norm, pair_id, 0)
        if mask != 0:
            raise ValueError("norm does not close in C2^5 quotient")
        norm_rs.append(out)
    norm_rs_digest = digest(norm_rs)
    rs_vectors = [exponent_vector(row, width) for row in rs_rels]
    norm_vectors = [exponent_vector(row, width) for row in norm_rs]
    echelon = row_basis_mod3(rs_vectors, width)
    null = nullspace_mod3(echelon, width)
    pairings_by_functional = [[mod3_dot(v, f) for v in norm_vectors] for f in null]
    selected: tuple[list[int], int, list[int]] | None = None
    for f, pairings in zip(null, pairings_by_functional):
        for index, value in enumerate(pairings):
            if value % 3:
                selected = (f, index, pairings)
                break
        if selected is not None:
            break
    if selected is None:
        status = "UNKNOWN_ALLPASS_MOD3_FUNCTIONAL_LANE"
        functional: list[int] = []
        witness_index = None
        pairings = [0] * len(norm_rs)
    else:
        functional, witness_index, pairings = selected
        status = "B4_A_SIDE_FUNCTIONAL_CERTIFICATE"
    return {
        "schema": "d972-b4-u-mod3-functional/v1",
        "status": status,
        "source_sha256": SOURCE_SHA,
        "relator_sha256": RELATOR_SHA,
        "rho_words_source": "universal_v2_canonical",
        "rho_words_sha256": RHO_SHA,
        "rho_words": [list(x) for x in RHO],
        "target_key_digest": TARGET_SHA,
        "frozen_tuple_sha256": TUPLE_SHA,
        "normalized_rows_sha256": ROWS_SHA,
        "roof_norm_words_sha256": NORM_SHA,
        "rs_generator_count": width,
        "rs_relator_count": len(rs_rels),
        "rs_pair_words_sha256": rs_meta["pair_words_sha256"],
        "rs_relators_sha256": rs_digest,
        "rs_exponent_rows_sha256": digest(rs_vectors),
        "rs_norm_words_sha256": norm_rs_digest,
        "rs_norm_exponent_rows_sha256": digest(norm_vectors),
        "modulus": 3,
        "rs_rank_mod3": len(echelon),
        "functional_nullity": len(null),
        "functional": functional,
        "norm_pairings_mod3": pairings,
        "witness_index": None if witness_index is None else witness_index + 1,
        "witness_norm_word": None if witness_index is None else norms[witness_index],
        "witness_rs_word": None if witness_index is None else norm_rs[witness_index],
        "norm_count": len(norms),
        "norm_phi_zero": True,
        "finite_quotient": "U_M/([K,K]K^3)",
        "kernel_characteristic": True,
        "proof_level": "FINITE_MOD3_FUNCTIONAL_REPLAY_REQUIRED",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--relators", type=Path, default=DEFAULT_RELATORS)
    parser.add_argument("--word-artifact", type=Path, default=DEFAULT_WORDS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    relators, norms, artifact_raw_sha, _ = load_inputs(
        args.source.resolve(), args.relators.resolve(), args.word_artifact.resolve()
    )
    selftest(relators, norms)
    result = run(relators, norms)
    result["word_key_artifact_raw_sha256"] = artifact_raw_sha
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in
                      ("status", "rs_generator_count", "rs_relator_count",
                       "rs_rank_mod3", "functional_nullity", "witness_index")},
                     sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_FUNCTIONAL_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
