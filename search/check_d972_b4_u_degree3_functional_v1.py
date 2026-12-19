#!/usr/bin/env python3
"""Independent replay checker for the degree-three Magnus receipt.

No producer module is imported.  This checker rebuilds the canonical input,
the 32-coset Schreier presentation, the degree-1/2/3 truncated algebra, the
quadratic tensor ideal, and the final cubic functional space from scratch.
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
W = 10
W2 = 100
W3 = 1000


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
            raise ValueError("F2 word alphabet drift")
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
    word_obj = json.loads(raw.decode("utf-8"))
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1" or word_obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if word_obj.get("source_target_key_digest") != PINS["target_key_digest"] or word_obj.get("frozen_tuple_sha256") != PINS["frozen_tuple_sha256"]:
        raise ValueError("word artifact pins drift")
    raw_rows = word_obj.get("rows")
    if not isinstance(raw_rows, list) or len(raw_rows) != 972:
        raise ValueError("word row count drift")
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
    if digest(rows) != PINS["normalized_rows_sha256"] or word_obj.get("canonical_bytes_sha256") != PINS["normalized_rows_sha256"]:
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
    if len(words) != 161:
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
    out = [0] * 161
    for letter in word:
        index = abs(letter) - 1
        if not 0 <= index < 161:
            raise ValueError("RS index drift")
        out[index] += 1 if letter > 0 else -1
    return out


def row_basis(rows: list[list[int]], width: int) -> list[list[int]]:
    basis: dict[int, list[int]] = {}
    for raw in rows:
        row = [x % 3 for x in raw] + [0] * (width - len(raw))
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


def nullspace(echelon: list[list[int]], width: int) -> list[list[int]]:
    pivots = [next(i for i, x in enumerate(row) if x) for row in echelon]
    pivot_set = set(pivots)
    out: list[list[int]] = []
    for free in [i for i in range(width) if i not in pivot_set]:
        vector = [0] * width
        vector[free] = 1
        for pivot, row in reversed(list(zip(pivots, echelon))):
            vector[pivot] = (-sum(row[j] * vector[j]
                                   for j in range(pivot + 1, width))) % 3
        out.append(vector)
    return out


def add2(out: list[int], left: list[tuple[int, int]], right: list[tuple[int, int]], scale: int) -> None:
    for a, av in left:
        for b, bv in right:
            out[a * W + b] = (out[a * W + b] + scale * av * bv) % 3


def add3(out: list[int], left: list[tuple[int, int]], middle: list[tuple[int, int]], right: list[tuple[int, int]], scale: int) -> None:
    for a, av in left:
        for b, bv in middle:
            base = (a * W + b) * W
            for c, cv in right:
                out[base + c] = (out[base + c] + scale * av * bv * cv) % 3


def evaluate(word: list[int], p_by_generator: list[list[tuple[int, int]]]) -> tuple[list[int], list[int], list[int]]:
    l = [0] * W
    q = [0] * W2
    c = [0] * W3
    for letter in word:
        p = p_by_generator[abs(letter) - 1]
        if letter > 0:
            for ab, value in [(i, x) for i, x in enumerate(q) if x]:
                base = ab * W
                for d, pd in p:
                    c[base + d] = (c[base + d] + value * pd) % 3
            add2(q, [(a, x) for a, x in enumerate(l) if x], p, 1)
            for i, value in p:
                l[i] = (l[i] + value) % 3
        else:
            l_nz = [(a, x) for a, x in enumerate(l) if x]
            q_nz = [(i, x) for i, x in enumerate(q) if x]
            add3(c, l_nz, p, p, 1)
            for ab, value in q_nz:
                base = ab * W
                for d, pd in p:
                    c[base + d] = (c[base + d] - value * pd) % 3
            add3(c, p, p, p, -1)
            add2(q, l_nz, p, -1)
            add2(q, p, p, 1)
            for i, value in p:
                l[i] = (l[i] - value) % 3
    return l, q, c


def expand_h(coefficients: list[int], n2: list[list[int]]) -> list[int]:
    h = [0] * W3
    for third in range(W):
        for u, vector in enumerate(n2):
            coefficient = coefficients[third * len(n2) + u]
            if coefficient:
                for ab, value in enumerate(vector):
                    if value:
                        h[ab * W + third] = (h[ab * W + third] + coefficient * value) % 3
    return h


def reconstruct(rel_words: list[list[int]], norm_words: list[list[int]]) -> dict[str, Any]:
    rel_int = [integer_vector(word) for word in rel_words]
    linear_basis = row_basis(rel_int, 161)
    linear_null = nullspace(linear_basis, 161)
    if len(linear_basis) != 151 or len(linear_null) != W:
        raise ValueError("linear rank/nullity drift")
    p = [[(k, f[i]) for k, f in enumerate(linear_null) if f[i]]
         for i in range(161)]
    rel_eval = [evaluate(word, p) for word in rel_words]
    norm_eval = [evaluate(word, p) for word in norm_words]
    if any(any(l) for l, _, _ in rel_eval + norm_eval):
        raise ValueError("linear Magnus component drift")
    d2 = row_basis([q for _, q, _ in rel_eval], W2)
    if len(d2) != 91:
        raise ValueError("D2 rank drift")
    d2_perp = nullspace(d2, W2)
    constraints: list[list[int]] = []
    for first in range(W):
        for d in d2:
            row = [0] * (W * len(d2_perp))
            for third in range(W):
                for u, n2 in enumerate(d2_perp):
                    row[third * len(d2_perp) + u] = sum(
                        d[second * W + third] * n2[first * W + second]
                        for second in range(W)) % 3
            constraints.append(row)
    cb = row_basis(constraints, W * len(d2_perp))
    slice_null = nullspace(cb, W * len(d2_perp))
    h_base = [expand_h(z, d2_perp) for z in slice_null]
    projected = [[sum(h[i] * c[i] for i in range(W3)) % 3 for h in h_base]
                 for _, _, c in rel_eval]
    projected_basis = row_basis(projected, len(h_base)) if h_base else []
    final_coords = nullspace(projected_basis, len(h_base)) if h_base else []
    final_h: list[list[int]] = []
    for z in final_coords:
        h = [0] * W3
        for coefficient, base in zip(z, h_base):
            if coefficient:
                h = [(a + coefficient * b) % 3 for a, b in zip(h, base)]
        final_h.append(h)
    d2_extended_rank = len(row_basis([q for _, q, _ in rel_eval] +
                                     [q for _, q, _ in norm_eval], W2))
    if d2_extended_rank != len(d2):
        raise ValueError("norm quadratic component escaped D2")
    all_pairings = [[sum(h[i] * c[i] for i in range(W3)) % 3
                     for _, _, c in norm_eval] for h in final_h]
    return {"rel_int": rel_int, "linear_null": linear_null, "p": p,
            "rel_eval": rel_eval, "norm_eval": norm_eval, "d2": d2,
            "d2_perp": d2_perp, "cb": cb, "slice_null": slice_null,
            "h_base": h_base, "projected": projected,
            "projected_basis": projected_basis, "final_coords": final_coords,
            "final_h": final_h, "d2_extended_rank": d2_extended_rank,
            "all_pairings": all_pairings}


def verify(receipt: dict[str, Any], relators: list[list[int]], norms: list[list[int]],
           rows: list[list[Any]]) -> dict[str, Any]:
    if receipt.get("schema") != "d972-b4-u-degree3-functional/v1":
        raise ValueError("receipt schema drift")
    for field, expected in PINS.items():
        if receipt.get(field) != expected:
            raise ValueError(field + " pin drift")
    if receipt.get("rho_words") != [list(x) for x in RHO] or receipt.get("modulus") != 3 or receipt.get("magnus_degree") != 3:
        raise ValueError("rho/modulus/degree drift")
    if receipt.get("finite_quotient_via_core") != "U_M/core_U(kernel(degree3_Magnus_K))":
        raise ValueError("finite quotient core binding drift")
    if receipt.get("word_key_artifact_raw_sha256") is None:
        raise ValueError("word artifact raw SHA missing")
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
    data = reconstruct(rs_words, norm_words)
    rel_eval = data["rel_eval"]
    norm_eval = data["norm_eval"]
    d2 = data["d2"]
    d2_perp = data["d2_perp"]
    if receipt.get("rs_generator_count") != 161 or receipt.get("rs_relator_count") != 5056:
        raise ValueError("RS dimensions drift")
    if receipt.get("rs_pair_words_sha256") != digest(pair_words):
        raise ValueError("pair word digest drift")
    if receipt.get("linear_rank_mod3") != 151 or receipt.get("linear_nullity_mod3") != 10:
        raise ValueError("linear dimensions drift")
    if receipt.get("linear_projection_sha256") != digest(data["linear_null"]):
        raise ValueError("linear projection drift")
    if receipt.get("rs_linear_rows_mod3_sha256") != digest([[x % 3 for x in integer_vector(w)] for w in rs_words]):
        raise ValueError("RS linear rows drift")
    if receipt.get("norm_linear_rows_mod3_sha256") != digest([[x % 3 for x in integer_vector(w)] for w in norm_words]):
        raise ValueError("norm linear rows drift")
    for name, value in (("rs_quadratic_rows_sha256", digest([q for _, q, _ in rel_eval])),
                        ("norm_quadratic_rows_sha256", digest([q for _, q, _ in norm_eval])),
                        ("rs_cubic_rows_sha256", digest([c for _, _, c in rel_eval])),
                        ("norm_cubic_rows_sha256", digest([c for _, _, c in norm_eval]))):
        if receipt.get(name) != value:
            raise ValueError(name + " drift")
    if receipt.get("d2_rank") != 91 or receipt.get("d2_perp_dimension") != 9:
        raise ValueError("D2 dimensions drift")
    if receipt.get("d2_basis_sha256") != digest(d2) or receipt.get("d2_perp_basis_sha256") != digest(d2_perp):
        raise ValueError("D2 basis drift")
    if receipt.get("d2_extended_with_norms_rank") != data["d2_extended_rank"]:
        raise ValueError("norm D2 extension drift")
    if receipt.get("tensor_constraint_parameter_dimension") != 90 or receipt.get("tensor_constraint_rank") != len(data["cb"]):
        raise ValueError("tensor constraint drift")
    if receipt.get("tensor_dual_intersection_dimension") != len(data["slice_null"]):
        raise ValueError("tensor dual intersection drift")
    if receipt.get("tensor_dual_basis_sha256") != digest(data["h_base"]):
        raise ValueError("tensor dual basis drift")
    if receipt.get("projected_cubic_relator_rank") != len(data["projected_basis"]):
        raise ValueError("projected cubic rank drift")
    if receipt.get("final_functional_basis_dimension") != len(data["final_h"]):
        raise ValueError("final functional dimension drift")
    if receipt.get("final_functional_basis_sha256") != digest(data["final_h"]):
        raise ValueError("final functional basis drift")

    status = receipt.get("status")
    if status == "UNKNOWN_ALLPASS_DEGREE3_MAGNUS_LANE":
        if receipt.get("functional") != [] or receipt.get("witness_index") is not None:
            raise ValueError("all-pass witness shape drift")
        if receipt.get("norm_pairings_mod3") != [0] * 972:
            raise ValueError("all-pass pairing drift")
        if any(any(pairings) for pairings in data["all_pairings"]):
            raise ValueError("all-pass claim drift")
        return {"schema": "d972-b4-u-degree3-functional-independent-check/v1",
                "status": "UNKNOWN_ALLPASS_DEGREE3_MAGNUS_LANE_CROSSCHECKED", "exit_code": 2}
    if status != "B4_A_SIDE_DEGREE3_MAGNUS_CERTIFICATE":
        raise ValueError("status drift")
    selected = receipt.get("selected_functional_index")
    if not isinstance(selected, int) or not 0 <= selected < len(data["final_h"]):
        raise ValueError("selected functional index drift")
    functional = receipt.get("functional")
    if functional != data["final_h"][selected]:
        raise ValueError("functional drift")
    pairings = data["all_pairings"][selected]
    if receipt.get("norm_pairings_mod3") != pairings:
        raise ValueError("norm pairing drift")
    witness = receipt.get("witness_index")
    if not isinstance(witness, int) or not 1 <= witness <= 972 or not pairings[witness - 1]:
        raise ValueError("nonzero witness missing")
    if receipt.get("witness_key") != rows[witness - 1][1] or receipt.get("witness_norm_word") != norms[witness - 1] or receipt.get("witness_rs_word") != norm_words[witness - 1]:
        raise ValueError("witness binding drift")
    if receipt.get("witness_pairing_mod3") != pairings[witness - 1]:
        raise ValueError("witness pairing drift")
    return {"schema": "d972-b4-u-degree3-functional-independent-check/v1",
            "status": "B4_A_SIDE_DEGREE3_MAGNUS_CROSSCHECKED", "exit_code": 0}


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
    args.output.resolve().write_text(json.dumps(result, sort_keys=True, indent=2) + "\n",
                                      encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
