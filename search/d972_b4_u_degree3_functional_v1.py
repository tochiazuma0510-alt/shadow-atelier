#!/usr/bin/env python3
"""Degree-three truncated Magnus lane on the canonical RS presentation.

The 161 Schreier generators have a 10-dimensional linear quotient over F3.
Writing their images as ``1+p`` in the truncated algebra

    F3 + W + W^2/D2 + W^3/(D3 + D2 W + W D2)

gives a finite image of K.  This producer computes the cubic rows and a
linear functional ``h`` on W^3 which kills the relator cubic rows and the
quadratic ideal.  A nonzero norm pairing is a B4-A-side finite witness;
all-pass is retained as UNKNOWN.

The checker has a separate copy of the canonical loaders, RS rewrite, and
degree-three arithmetic.  It does not import this module.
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
W = 10
W2 = W * W
W3 = W * W * W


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
    current = []
    for letter in f2_word:
        if letter == 0 or abs(letter) > 2:
            raise ValueError("roof row is not a signed F2 word")
        current.append((1 if letter > 0 else -1) if abs(letter) == 1 else
                       (4 if letter > 0 else -4))
    current = free_reduce(current)
    orbit: list[list[int]] = []
    for _ in range(5):
        orbit.append(current)
        current = rho_word(current)
    out: list[int] = []
    for current in reversed(orbit):
        out = free_reduce(out + current)
    return out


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
    relators = [[int(x) for x in row] for row in relators]
    if digest(relators) != RELATOR_SHA or rel_obj.get("canonical_bytes_sha256") != RELATOR_SHA:
        raise ValueError("relator digest drift")
    if relators != [[int(x) for x in row] for row in source_obj["all_relators"]]:
        raise ValueError("source/relator artifact mismatch")

    raw = word_path.read_bytes()
    word_obj = json.loads(raw.decode("utf-8"))
    if word_obj.get("schema") != "d972-b4-word-key-artifact/v1" or word_obj.get("count") != 972:
        raise ValueError("word artifact schema/count drift")
    if word_obj.get("source_target_key_digest") != TARGET_SHA or word_obj.get("frozen_tuple_sha256") != TUPLE_SHA:
        raise ValueError("word artifact key pins drift")
    raw_rows = word_obj.get("rows")
    if not isinstance(raw_rows, list) or len(raw_rows) != 972:
        raise ValueError("word artifact row count drift")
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
    if digest(rows) != ROWS_SHA or word_obj.get("canonical_bytes_sha256") != ROWS_SHA:
        raise ValueError("word rows digest drift")
    if hashlib.sha256(("\n".join(sorted(keys)) + "\n").encode()).hexdigest() != TARGET_SHA:
        raise ValueError("target key digest drift")
    norms = [exact_norm(row[2]) for row in rows]
    if digest(norms) != NORM_SHA:
        raise ValueError("exact norm digest drift")
    return relators, norms, rows, hashlib.sha256(raw).hexdigest()


def transversal() -> list[list[int]]:
    return [[i + 1 for i in range(5) if mask & (1 << i)] for mask in range(32)]


def schreier_pairs() -> tuple[dict[tuple[int, int], int | None], list[list[int]]]:
    reps = transversal()
    ids: dict[tuple[int, int], int | None] = {}
    words: list[list[int]] = []
    for mask in range(32):
        for gen, bit in enumerate(GEN_BITS, 1):
            word = free_reduce(reps[mask] + [gen] +
                               [-x for x in reversed(reps[mask ^ bit])])
            if word:
                ids[(mask, gen)] = len(words) + 1
                words.append(word)
            else:
                ids[(mask, gen)] = None
    if len(words) != 161:
        raise ValueError("Schreier generator count drift")
    return ids, words


def rewrite_rs(word: list[int], ids: dict[tuple[int, int], int | None],
               start: int = 0) -> tuple[list[int], int]:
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
    return free_reduce(out), mask


def build_rs(relators: list[list[int]]) -> tuple[list[list[int]], list[list[int]], dict[tuple[int, int], int | None]]:
    ids, pair_words = schreier_pairs()
    rows: list[list[int]] = []
    for start in range(32):
        for relator in relators:
            rewritten, end = rewrite_rs(relator, ids, start)
            if end != start:
                raise ValueError("relator endpoint drift")
            if rewritten:
                rows.append(rewritten)
    if len(rows) != 5056:
        raise ValueError("RS relator count drift")
    return rows, pair_words, ids


def exponent_vector(word: list[int], width: int = 161) -> list[int]:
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
        row = [int(x) % 3 for x in raw] + [0] * (width - len(raw))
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
            index = a * W + b
            out[index] = (out[index] + scale * av * bv) % 3


def add3(out: list[int], left: list[tuple[int, int]], middle: list[tuple[int, int]],
         right: list[tuple[int, int]], scale: int) -> None:
    for a, av in left:
        for b, bv in middle:
            base = (a * W + b) * W
            for c, cv in right:
                out[base + c] = (out[base + c] + scale * av * bv * cv) % 3


def eval_word(word: list[int], p_by_generator: list[list[tuple[int, int]]]) -> tuple[list[int], list[int], list[int]]:
    """Evaluate 1+l+q+c in degrees <=3 over F3."""
    l = [0] * W
    q = [0] * W2
    c = [0] * W3
    for letter in word:
        p = p_by_generator[abs(letter) - 1]
        if letter > 0:
            # q tensor p; keeping this loop sparse avoids a 1000-entry scan
            q_nz = [(ab, value) for ab, value in enumerate(q) if value]
            for ab, value in q_nz:
                base = ab * W
                for d, pd in p:
                    c[base + d] = (c[base + d] + value * pd) % 3
            add2(q, [(a, value) for a, value in enumerate(l) if value], p, 1)
            for index, value in p:
                l[index] = (l[index] + value) % 3
        else:
            l_nz = [(a, value) for a, value in enumerate(l) if value]
            q_nz = [(ab, value) for ab, value in enumerate(q) if value]
            add3(c, l_nz, p, p, 1)
            for ab, value in q_nz:
                base = ab * W
                for d, pd in p:
                    c[base + d] = (c[base + d] - value * pd) % 3
            add3(c, p, p, p, -1)
            add2(q, l_nz, p, -1)
            add2(q, p, p, 1)
            for index, value in p:
                l[index] = (l[index] - value) % 3
    return l, q, c


def expand_h(coefficients: list[int], n2: list[list[int]]) -> list[int]:
    """Expand 90 slice coefficients into a length-1000 cubic functional."""
    h = [0] * W3
    for third in range(W):
        for basis_index, vector in enumerate(n2):
            coefficient = coefficients[third * len(n2) + basis_index]
            if coefficient:
                for ab, value in enumerate(vector):
                    if value:
                        h[ab * W + third] = (h[ab * W + third] +
                                              coefficient * value) % 3
    return h


def build_degree3(rel_words: list[list[int]], norm_words: list[list[int]],
                  width: int = 161) -> dict[str, Any]:
    rel_int = [exponent_vector(word, width) for word in rel_words]
    linear_basis = row_basis_mod3(rel_int, width)
    linear_null = nullspace_mod3(linear_basis, width)
    if len(linear_basis) != 151 or len(linear_null) != W:
        raise ValueError("linear RS rank/nullity drift")
    p_by_generator = [[(k, f[index]) for k, f in enumerate(linear_null)
                       if f[index]] for index in range(width)]

    rel_eval = [eval_word(word, p_by_generator) for word in rel_words]
    norm_eval = [eval_word(word, p_by_generator) for word in norm_words]
    if any(any(l) for l, _, _ in rel_eval + norm_eval):
        raise ValueError("linear Magnus component drift")
    d2_basis = row_basis_mod3([q for _, q, _ in rel_eval], W2)
    if len(d2_basis) != 91:
        raise ValueError("quadratic rank drift")
    d2_perp = nullspace_mod3(d2_basis, W2)
    # A cubic functional annihilating D2 tensor W is represented by ten
    # slices in D2^perp.  Impose W tensor D2 as a 910-by-90 small system.
    constraints: list[list[int]] = []
    for first in range(W):
        for d2 in d2_basis:
            row = [0] * (W * len(d2_perp))
            for third in range(W):
                for basis_index, n2 in enumerate(d2_perp):
                    row[third * len(d2_perp) + basis_index] = sum(
                        d2[second * W + third] * n2[first * W + second]
                        for second in range(W)) % 3
            constraints.append(row)
    constraint_basis = row_basis_mod3(constraints, len(constraints[0]))
    slice_null = nullspace_mod3(constraint_basis, len(constraints[0]))
    h_base = [expand_h(coefficients, d2_perp) for coefficients in slice_null]
    projected_rel = [[sum(h[i] * c[i] for i in range(W3)) % 3
                      for h in h_base] for _, _, c in rel_eval]
    projected_basis = row_basis_mod3(projected_rel, len(h_base)) if h_base else []
    final_coords = nullspace_mod3(projected_basis, len(h_base)) if h_base else []
    final_h = []
    for coordinates in final_coords:
        h = [0] * W3
        for coefficient, base in zip(coordinates, h_base):
            if coefficient:
                h = [(a + coefficient * b) % 3 for a, b in zip(h, base)]
        final_h.append(h)
    # D2 itself is also a check on the quadratic part of every norm.
    d2_extended_rank = len(row_basis_mod3([q for _, q, _ in rel_eval] +
                                           [q for _, q, _ in norm_eval], W2))
    if d2_extended_rank != len(d2_basis):
        raise ValueError("norm quadratic component escaped D2")
    selected: tuple[int, list[int], list[int]] | None = None
    for h_index, h in enumerate(final_h):
        pairings = [sum(h[i] * c[i] for i in range(W3)) % 3
                    for _, _, c in norm_eval]
        witness = next((i for i, value in enumerate(pairings) if value), None)
        if witness is not None:
            selected = (h_index, h, pairings)
            break
    if selected is None:
        status = "UNKNOWN_ALLPASS_DEGREE3_MAGNUS_LANE"
        h_index = None
        functional = []
        pairings = [0] * len(norm_words)
        witness = None
    else:
        h_index, functional, pairings = selected
        witness = next(i for i, value in enumerate(pairings) if value)
        status = "B4_A_SIDE_DEGREE3_MAGNUS_CERTIFICATE"
    return {
        "status": status,
        "linear_projection": linear_null,
        "linear_rank": len(linear_basis),
        "linear_nullity": len(linear_null),
        "p_by_generator": p_by_generator,
        "rel_eval": rel_eval,
        "norm_eval": norm_eval,
        "d2_basis": d2_basis,
        "d2_perp": d2_perp,
        "constraint_basis": constraint_basis,
        "slice_null": slice_null,
        "h_base": h_base,
        "projected_rel": projected_rel,
        "projected_basis": projected_basis,
        "final_coords": final_coords,
        "final_h": final_h,
        "d2_extended_rank": d2_extended_rank,
        "selected_index": h_index,
        "functional": functional,
        "pairings": pairings,
        "witness": witness,
    }


def run(relators: list[list[int]], norms: list[list[int]], rows: list[list[Any]],
        artifact_raw_sha: str) -> dict[str, Any]:
    rs_words, pair_words, ids = build_rs(relators)
    norm_words: list[list[int]] = []
    for norm in norms:
        rewritten, end = rewrite_rs(norm, ids)
        if end != 0:
            raise ValueError("norm endpoint drift")
        norm_words.append(rewritten)
    computed = build_degree3(rs_words, norm_words)
    rel_eval = computed["rel_eval"]
    norm_eval = computed["norm_eval"]
    d2_basis = computed["d2_basis"]
    d2_perp = computed["d2_perp"]
    witness = computed["witness"]
    result: dict[str, Any] = {
        "schema": "d972-b4-u-degree3-functional/v1",
        "status": computed["status"],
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
        "rs_generator_count": 161,
        "rs_relator_count": len(rs_words),
        "rs_pair_words_sha256": digest(pair_words),
        "rs_relators_sha256": digest(rs_words),
        "rs_norm_words_sha256": digest(norm_words),
        "linear_rank_mod3": computed["linear_rank"],
        "linear_nullity_mod3": computed["linear_nullity"],
        "linear_projection_sha256": digest(computed["linear_projection"]),
        "rs_linear_rows_mod3_sha256": digest([[x % 3 for x in exponent_vector(w)] for w in rs_words]),
        "norm_linear_rows_mod3_sha256": digest([[x % 3 for x in exponent_vector(w)] for w in norm_words]),
        "rs_quadratic_rows_sha256": digest([q for _, q, _ in rel_eval]),
        "norm_quadratic_rows_sha256": digest([q for _, q, _ in norm_eval]),
        "rs_cubic_rows_sha256": digest([c for _, _, c in rel_eval]),
        "norm_cubic_rows_sha256": digest([c for _, _, c in norm_eval]),
        "modulus": 3,
        "magnus_degree": 3,
        "linear_dimension": W,
        "quadratic_tensor_dimension": W2,
        "cubic_tensor_dimension": W3,
        "d2_rank": len(d2_basis),
        "d2_perp_dimension": len(d2_perp),
        "d2_basis_sha256": digest(d2_basis),
        "d2_perp_basis_sha256": digest(d2_perp),
        "d2_extended_with_norms_rank": computed["d2_extended_rank"],
        "tensor_constraint_parameter_dimension": W * len(d2_perp),
        "tensor_constraint_rank": len(computed["constraint_basis"]),
        "tensor_dual_intersection_dimension": len(computed["slice_null"]),
        "tensor_dual_basis_sha256": digest(computed["h_base"]),
        "projected_cubic_relator_rank": len(computed["projected_basis"]),
        "final_functional_basis_dimension": len(computed["final_h"]),
        "final_functional_basis_sha256": digest(computed["final_h"]),
        "selected_functional_index": computed["selected_index"],
        "functional": computed["functional"],
        "norm_pairings_mod3": computed["pairings"],
        "witness_index": None if witness is None else witness + 1,
        "witness_key": None if witness is None else rows[witness][1],
        "witness_norm_word": None if witness is None else norms[witness],
        "witness_norm_sha256": None if witness is None else digest(norms[witness]),
        "witness_rs_word": None if witness is None else norm_words[witness],
        "witness_pairing_mod3": None if witness is None else computed["pairings"][witness],
        "norm_count": len(norms),
        "finite_quotient": "U_M/core_U(kernel(degree3_Magnus_K))",
        "finite_quotient_via_core": "U_M/core_U(kernel(degree3_Magnus_K))",
        "kernel_characteristic": False,
        "finite_core_argument": "K has index 32 in U_M; intersect the finitely many U-conjugates of the finite-index kernel in K",
        "proof_level": "FINITE_DEGREE3_MAGNUS_FUNCTIONAL_REPLAY_REQUIRED",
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
    print(json.dumps({k: result[k] for k in (
        "status", "rs_generator_count", "rs_relator_count", "linear_rank_mod3",
        "linear_nullity_mod3", "d2_rank", "tensor_dual_intersection_dimension",
        "projected_cubic_relator_rank", "witness_index", "witness_pairing_mod3")},
                     sort_keys=True))
    return 0 if result["status"] == "B4_A_SIDE_DEGREE3_MAGNUS_CERTIFICATE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
