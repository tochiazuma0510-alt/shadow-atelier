#!/usr/bin/env python3
"""Independent class-2 exponent-4 Magnus probe for the exact U_M words.

The ambient class-2 group is Z/4^6 x Z/2^15, with one central coordinate
for each unordered generator pair.  Relators generate a lattice in the
integer lift Z^21; Smith/Hermite lattice membership gives a finite quotient
without ANUPQ.  This is a structural probe: all-zero roofs are not a proof
of nonexistence, while one nonzero roof coordinate is a finite quotient
witness subject to the receipt's independent lattice check.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Iterable, Sequence

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form


NGEN = 6
PAIRS = [(i, j) for i in range(NGEN) for j in range(i + 1, NGEN)]
PAIR_INDEX = {pair: index for index, pair in enumerate(PAIRS)}


def digest_bytes(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def add_words(left: Sequence[int], right: Sequence[int]) -> list[int]:
    return list(left) + list(right)


def invert_word(word: Sequence[int]) -> list[int]:
    return [-int(x) for x in reversed(word)]


def substitute(word: Sequence[int], rho: Sequence[Sequence[int]]) -> list[int]:
    out: list[int] = []
    for letter in word:
        image = list(rho[abs(int(letter)) - 1])
        out.extend(image if letter > 0 else invert_word(image))
    return out


def rho_power(word: Sequence[int], rho: Sequence[Sequence[int]], power: int) -> list[int]:
    out = list(word)
    for _ in range(power):
        out = substitute(out, rho)
    return out


def norm_word(word: Sequence[int], rho: Sequence[Sequence[int]]) -> list[int]:
    out: list[int] = []
    for power in reversed(range(5)):
        out.extend(rho_power(word, rho, power))
    return out


def eval_class2(word: Iterable[int]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Collect a signed word into x_0^a0...x_5^a5 times commutators.

    Commutators are central of exponent two.  While appending x_j^s, it
    crosses every existing x_k (k>j); the sign is immaterial mod 2.
    """
    exponents = [0] * NGEN
    central = [0] * len(PAIRS)
    for raw in word:
        letter = int(raw)
        if letter == 0 or abs(letter) > NGEN:
            raise ValueError(f"invalid signed letter {letter}")
        j = abs(letter) - 1
        for k in range(j + 1, NGEN):
            central[PAIR_INDEX[(j, k)]] ^= exponents[k] & 1
        exponents[j] = (exponents[j] + (1 if letter > 0 else -1)) % 4
    return tuple(exponents), tuple(central)


def vector(value: tuple[tuple[int, ...], tuple[int, ...]]) -> list[int]:
    a, c = value
    # Central order-two coordinates are embedded as even Z/4 coordinates.
    return list(a) + [2 * int(x) for x in c]


def cocycle(a: Sequence[int], b: Sequence[int]) -> tuple[int, ...]:
    """Central cocycle for normal-form multiplication (x_0<...<x_5)."""
    out = [0] * len(PAIRS)
    for j, k in PAIRS:
        out[PAIR_INDEX[(j, k)]] = (int(a[k]) * int(b[j])) & 1
    return tuple(out)


def mul_class2(
    left: tuple[tuple[int, ...], tuple[int, ...]],
    right: tuple[tuple[int, ...], tuple[int, ...]],
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    a, c = left
    b, d = right
    cc = tuple((int(c[i]) ^ int(d[i]) ^ cocycle(a, b)[i]) for i in range(len(PAIRS)))
    return tuple((int(a[i]) + int(b[i])) % 4 for i in range(NGEN)), cc


def inv_class2(value: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    a, c = value
    neg_a = tuple((-int(x)) % 4 for x in a)
    correction = cocycle(a, neg_a)
    return neg_a, tuple(int(c[i]) ^ correction[i] for i in range(len(PAIRS)))


def conjugate_commutator(
    value: tuple[tuple[int, ...], tuple[int, ...]], index: int
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    gen = tuple(1 if i == index else 0 for i in range(NGEN)), (0,) * len(PAIRS)
    return mul_class2(
        mul_class2(mul_class2(value, gen), inv_class2(value)), inv_class2(gen)
    )


def lattice_basis(relator_vectors: list[list[int]]) -> Matrix:
    rows = list(relator_vectors)
    rows.extend([[4 if i == j else 0 for i in range(21)] for j in range(6)])
    rows.extend([[2 if i == j else 0 for i in range(21)] for j in range(6, 21)])
    basis = hermite_normal_form(Matrix(rows).T)
    if basis.shape != (21, 21):
        raise ValueError(f"unexpected full-rank HNF shape {basis.shape}")
    return basis


def lattice_coordinates(basis: Matrix, value: list[int]) -> tuple[bool, list[str]]:
    coords = basis.inv() * Matrix(value)
    integral = all(item.q == 1 for item in coords)
    return integral, [str(item) for item in coords]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, default=Path("ci/out/d972_b4_p2_magnus_input_v1.json"))
    ap.add_argument("--output", type=Path, default=Path("ci/out/d972_b4_p2_magnus_v1.json"))
    args = ap.parse_args()
    obj = json.loads(args.input.read_text(encoding="utf-8"))
    if obj.get("schema") != "d972-b4-p2-magnus-input/v1":
        raise ValueError("Magnus input schema drift")
    if len(obj["all_relators"]) != 158 or len(obj["roof_words"]) != 972:
        raise ValueError("exact relator/roof count gate failed")

    relators = [[int(x) for x in w] for w in obj["all_relators"]]
    rho = [[int(x) for x in w] for w in obj["rho_words"]]
    roofs = [[int(x) for x in w] for w in obj["roof_words"]]
    rel_values = [eval_class2(word) for word in relators]
    # Normal closure completion in the class-2 ambient group: relators,
    # ambient order relations, all six conjugates, and all bilinear cocycle
    # corrections among seed generators.  This is still a structural probe,
    # not a substitute for an explicit pc/permutation receipt.
    order_values = [
        (tuple(4 if i == j else 0 for i in range(NGEN)), (0,) * len(PAIRS))
        for j in range(NGEN)
    ]
    order_values.extend(
        [((0,) * NGEN, tuple(2 if i == j else 0 for i in range(len(PAIRS)))) for j in range(len(PAIRS))]
    )
    seed_values = rel_values + order_values
    closure_values = list(seed_values)
    closure_values.extend(
        conjugate_commutator(value, index)
        for value in seed_values
        for index in range(NGEN)
    )
    closure_values.extend(
        ((0,) * NGEN, cocycle(left[0], right[0]))
        for left in seed_values
        for right in seed_values
    )
    rel_vectors = [vector(value) for value in closure_values]
    basis = lattice_basis(rel_vectors)
    quotient_order = abs(int(basis.det()))

    relator_nonzero = [index + 1 for index, value in enumerate(rel_values) if value != ((0,) * 6, (0,) * 15)]
    rho5_words = list(range(1, 7))
    for _ in range(5):
        rho5_words = substitute(rho5_words, rho)
    rho5_value = eval_class2(rho5_words)

    rows = []
    failures: list[dict[str, object]] = []
    for index, roof in enumerate(roofs, 1):
        nw = norm_word(roof, rho)
        value = eval_class2(nw)
        ambient = vector(value)
        is_identity, coordinates = lattice_coordinates(basis, ambient)
        row = {
            "index": index,
            "target_key": obj["target_keys"][index - 1],
            "ambient_coordinate": ambient,
            "quotient_identity": is_identity,
        }
        if not is_identity:
            row["quotient_coordinates"] = coordinates
            row["norm_word"] = nw
            failures.append(row)
        rows.append(row)

    status = "DEFECT_CANDIDATE_NEEDS_PC_CHECK" if failures else "ALLPASS_GRADED_UNKNOWN"
    result = {
        "schema": "d972-b4-p2-magnus/v1",
        "status": status,
        "input_sha256": digest_bytes(args.input),
        "input_digests": {
            key: obj.get(key)
            for key in ("all_relators_sha256", "target_key_digest", "roof_words_sha256")
        },
        "ambient": {
            "class": 2,
            "prime": 2,
            "model": "Z4^6 x Z2^15 with central commutators",
            "generator_count": 6,
            "commutator_count": 15,
            "quotient_order": quotient_order,
            "normal_closure_seed_count": len(seed_values),
            "normal_closure_completed_generator_count": len(closure_values),
            "normal_closure_completion": "relators + ambient orders + conjugates + bilinear cocycles",
            "lattice_basis_hnf": [list(map(int, basis.row(i))) for i in range(21)],
        },
        "relator_count": 158,
        "relator_nonzero_before_quotient": relator_nonzero,
        "rho5_class2_coordinate": vector(rho5_value),
        "roof_count": 972,
        "roof_identity_count": 972 - len(failures),
        "roof_defect_count": len(failures),
        "first_defect": failures[0] if failures else None,
        "rows": rows,
        "method_note": (
            "All 158 relators generate the lattice; ambient order relations are "
            "included explicitly, with normal-closure/cocycle completion. A nonzero "
            "row is only a candidate until reconstructed as an explicit pc/permutation "
            "quotient; ALLPASS_GRADED_UNKNOWN is not a nonexistence proof."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": status, "quotient_order": quotient_order, "roof_defect_count": len(failures)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
