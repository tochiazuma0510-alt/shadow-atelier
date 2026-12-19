#!/usr/bin/env python3
"""Independent checker for the corrected 159n pentagon canaries.

The baseline is constructed without producer code or artifacts.  It uses the
Jennings dimension-subgroup model G/D_4^(p) inside the units of the truncated
group algebra F_p[G]/I^4.  Receipt parsing is deliberately a separate phase.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import pathlib
import sys
import time
from collections import Counter, deque


LITERAL_RESIDUAL = (
    "phi_12_3_4^-1",
    "phi_1_2_34^-1",
    "phi_234",
    "phi_1_23_4",
    "phi_123",
)
WRONG_ORDER_MUTANT = (
    "phi_123",
    "phi_1_23_4",
    "phi_234",
    "phi_1_2_34^-1",
    "phi_12_3_4^-1",
)
ORIGINAL_W2_TOKEN = "ORIGINAL_W2_REJECTED_EXPONENT2_COLLAPSE"
RAW_TOKEN = "RAW_LIE_CALIBRATION_ONLY"

PB3_RELATORS = (
    (-1, 2, 1, 2, 3, -2, -3, -2),
    (-1, 3, 1, 2, -3, -2),
)
PB4_RELATORS = (
    (-1, 2, 1, 2, 4, -2, -4, -2),
    (-1, 4, 1, 2, -4, -2),
    (-1, 3, 1, 3, 5, -3, -5, -3),
    (-1, 5, 1, 3, -5, -3),
    (-1, 6, 1, -6),
    (-2, 3, 2, 3, 6, -3, -6, -3),
    (-2, 5, 2, 3, 6, -3, -6, -5, 6, 3, -6, -3),
    (-2, 6, 2, 3, -6, -3),
    (-4, 3, 4, -3),
    (-4, 5, 4, 5, 6, -5, -6, -5),
    (-4, 6, 4, 5, -6, -5),
)
PB4_PAIRS = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
PB3_PAIRS = ((1, 2), (1, 3), (2, 3))

COFACES = {
    "phi_123": ((1,), (4,)),
    "phi_234": ((4,), (6,)),
    "phi_12_3_4": ((2, 4), (6,)),
    "phi_1_23_4": ((1, 2), (5, 6)),
    "phi_1_2_34": ((1,), (4, 5)),
}
DELETIONS = (
    ((), (), (), (1,), (2,), (3,)),
    ((), (1,), (2,), (), (), (3,)),
    ((1,), (), (2,), (), (3,), ()),
    ((1,), (2,), (), (3,), (), ()),
)


def canonical_json_bytes(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest_obj(obj: object) -> str:
    return hashlib.sha256(canonical_json_bytes(obj)).hexdigest()


def file_sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def inv_word(word: tuple[int, ...] | list[int]) -> tuple[int, ...]:
    return tuple(-x for x in reversed(word))


def substitute_word(word: tuple[int, ...] | list[int], images: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    out: list[int] = []
    for letter in word:
        image = images[abs(letter) - 1]
        out.extend(image if letter > 0 else inv_word(image))
    return tuple(out)


def comm_word(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return inv_word(left) + inv_word(right) + left + right


def rref(rows: list[list[int]], p: int, ncols: int) -> tuple[list[list[int]], list[int]]:
    work = [[x % p for x in row] for row in rows if any(x % p for x in row)]
    pivots: list[int] = []
    row = 0
    for col in range(ncols):
        chosen = next((i for i in range(row, len(work)) if work[i][col] % p), None)
        if chosen is None:
            continue
        work[row], work[chosen] = work[chosen], work[row]
        scale = pow(work[row][col], -1, p)
        work[row] = [(scale * x) % p for x in work[row]]
        for i in range(len(work)):
            if i == row or not work[i][col]:
                continue
            coeff = work[i][col]
            work[i] = [(a - coeff * b) % p for a, b in zip(work[i], work[row])]
        pivots.append(col)
        row += 1
        if row == len(work):
            break
    work = work[:row]
    order = sorted(range(len(work)), key=lambda i: pivots[i])
    return [work[i] for i in order], [pivots[i] for i in order]


def reduce_vector(vec: list[int] | tuple[int, ...], rows: list[list[int]], pivots: list[int], p: int) -> list[int]:
    out = [x % p for x in vec]
    for row, pivot in zip(rows, pivots):
        coeff = out[pivot]
        if coeff:
            out = [(a - coeff * b) % p for a, b in zip(out, row)]
    return out


def nullspace(matrix: list[list[int]], p: int, ncols: int) -> tuple[int, list[list[int]]]:
    rr, pivots = rref(matrix, p, ncols)
    free = [i for i in range(ncols) if i not in pivots]
    basis: list[list[int]] = []
    for col in free:
        vec = [0] * ncols
        vec[col] = 1
        for row, pivot in zip(rr, pivots):
            vec[pivot] = (-row[col]) % p
        basis.append(vec)
    return len(pivots), basis


class TruncatedGroupAlgebra:
    def __init__(self, p: int, rank: int, relators: tuple[tuple[int, ...], ...]):
        self.p = p
        self.rank = rank
        self.monomials = [()]
        for degree in range(1, 4):
            self.monomials.extend(itertools.product(range(rank), repeat=degree))
        self.index = {m: i for i, m in enumerate(self.monomials)}
        self.n = len(self.monomials)
        self.one = tuple([1] + [0] * (self.n - 1))
        ideal_rows: list[list[int]] = []
        for relator in relators:
            delta = list(self._eval_free(relator))
            delta[0] = (delta[0] - 1) % p
            degrees = [len(self.monomials[i]) for i, x in enumerate(delta) if x]
            if not degrees:
                continue
            minimum = min(degrees)
            lefts = [m for m in self.monomials if len(m) <= 3 - minimum]
            for left in lefts:
                for right in self.monomials:
                    if len(left) + minimum + len(right) > 3:
                        continue
                    row = [0] * self.n
                    for i, coeff in enumerate(delta):
                        if not coeff:
                            continue
                        mon = left + self.monomials[i] + right
                        if len(mon) <= 3:
                            row[self.index[mon]] = (row[self.index[mon]] + coeff) % p
                    if any(row):
                        ideal_rows.append(row)
        self.ideal_rows, self.ideal_pivots = rref(ideal_rows, p, self.n)
        pivot_set = set(self.ideal_pivots)
        self.free_columns = [i for i in range(self.n) if i not in pivot_set]
        self.generators = tuple(self.reduce(self._generator(i)) for i in range(rank))

    def _generator(self, i: int) -> tuple[int, ...]:
        out = [0] * self.n
        out[0] = 1
        out[self.index[(i,)]] = 1
        return tuple(out)

    def _mul_free(self, left: tuple[int, ...] | list[int], right: tuple[int, ...] | list[int]) -> tuple[int, ...]:
        out = [0] * self.n
        for i, a in enumerate(left):
            if not a:
                continue
            mi = self.monomials[i]
            for j, b in enumerate(right):
                if not b:
                    continue
                mon = mi + self.monomials[j]
                if len(mon) <= 3:
                    k = self.index[mon]
                    out[k] = (out[k] + a * b) % self.p
        return tuple(out)

    def _eval_free(self, word: tuple[int, ...] | list[int]) -> tuple[int, ...]:
        value = self.one
        free_gens = [self._generator(i) for i in range(self.rank)]
        free_invs = [self._inverse_free(g) for g in free_gens]
        for letter in word:
            value = self._mul_free(value, free_gens[letter - 1] if letter > 0 else free_invs[-letter - 1])
        return value

    def _inverse_free(self, value: tuple[int, ...]) -> tuple[int, ...]:
        u = list(value)
        u[0] = (u[0] - 1) % self.p
        u = tuple(u)
        u2 = self._mul_free(u, u)
        u3 = self._mul_free(u2, u)
        return tuple((self.one[i] - u[i] + u2[i] - u3[i]) % self.p for i in range(self.n))

    def reduce(self, value: tuple[int, ...] | list[int]) -> tuple[int, ...]:
        return tuple(reduce_vector(value, self.ideal_rows, self.ideal_pivots, self.p))

    def mul(self, left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
        return self.reduce(self._mul_free(left, right))

    def inv(self, value: tuple[int, ...]) -> tuple[int, ...]:
        u = list(value)
        u[0] = (u[0] - 1) % self.p
        u = tuple(u)
        u2 = self.mul(u, u)
        u3 = self.mul(u2, u)
        return self.reduce(tuple((self.one[i] - u[i] + u2[i] - u3[i]) % self.p for i in range(self.n)))

    def power(self, value: tuple[int, ...], exponent: int) -> tuple[int, ...]:
        if exponent < 0:
            return self.power(self.inv(value), -exponent)
        result = self.one
        base = value
        n = exponent
        while n:
            if n & 1:
                result = self.mul(result, base)
            base = self.mul(base, base)
            n >>= 1
        return result

    def eval_word(self, word: tuple[int, ...] | list[int], images: tuple[tuple[int, ...], ...] | None = None) -> tuple[int, ...]:
        images = self.generators if images is None else images
        inverses = tuple(self.inv(x) for x in images)
        result = self.one
        for letter in word:
            result = self.mul(result, images[letter - 1] if letter > 0 else inverses[-letter - 1])
        return result

    def coords(self, value: tuple[int, ...]) -> tuple[int, ...]:
        reduced = self.reduce(value)
        return tuple(reduced[i] for i in self.free_columns)

    def filtration_dimensions(self) -> tuple[int, int, int, int]:
        dims = []
        for degree in range(4):
            cols = [i for i in self.free_columns if len(self.monomials[i]) == degree]
            dims.append(len(cols))
        return tuple(dims)


def enumerate_group(alg: TruncatedGroupAlgebra, generators: tuple[tuple[int, ...], ...]) -> tuple[dict[tuple[int, ...], tuple[int, ...]], list[tuple[int, ...]]]:
    steps: list[tuple[tuple[int, ...], int]] = []
    for i, gen in enumerate(generators, 1):
        steps.append((gen, i))
        steps.append((alg.inv(gen), -i))
    words = {alg.one: ()}
    queue = deque([alg.one])
    while queue:
        current = queue.popleft()
        for step, letter in steps:
            nxt = alg.mul(current, step)
            if nxt not in words:
                words[nxt] = words[current] + (letter,)
                queue.append(nxt)
    return words, list(words)


def subgroup_generated(alg: TruncatedGroupAlgebra, generators: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
    unique = list(dict.fromkeys(generators + [alg.inv(g) for g in generators]))
    seen = {alg.one}
    queue = deque([alg.one])
    while queue:
        current = queue.popleft()
        for gen in unique:
            nxt = alg.mul(current, gen)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def comm(alg: TruncatedGroupAlgebra, left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return alg.mul(alg.mul(alg.mul(alg.inv(left), alg.inv(right)), left), right)


def element_order(alg: TruncatedGroupAlgebra, value: tuple[int, ...], cap: int = 1000) -> int:
    current = alg.one
    for n in range(1, cap + 1):
        current = alg.mul(current, value)
        if current == alg.one:
            return n
    raise RuntimeError("order cap exceeded")


def sparse(vec: list[int] | tuple[int, ...]) -> list[list[int]]:
    return [[i, x] for i, x in enumerate(vec) if x]


def assoc_comm(left: list[int], right: list[int], rank: int, degree: int, p: int) -> list[int]:
    n = rank**degree
    out = [0] * n
    left_degree = next((d for d in range(degree + 1) if len(left) == rank**d), None)
    right_degree = next((d for d in range(degree + 1) if len(right) == rank**d), None)
    if left_degree is None or right_degree is None or left_degree + right_degree != degree:
        raise ValueError("bad homogeneous degrees")
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right):
            if not b:
                continue
            out[i * (rank**right_degree) + j] = (out[i * (rank**right_degree) + j] + a * b) % p
            out[j * (rank**left_degree) + i] = (out[j * (rank**left_degree) + i] - b * a) % p
    return out


def lie_degree3(rank: int, pairs: tuple[tuple[int, int], ...], p: int) -> dict[str, object]:
    unit = [[1 if i == j else 0 for i in range(rank)] for j in range(rank)]
    pair_index = {pair: i for i, pair in enumerate(pairs)}
    rel2: list[list[int]] = []
    strands = sorted({s for pair in pairs for s in pair})
    for i, j, k in itertools.combinations(strands, 3):
        a, b, c = pair_index[(i, j)], pair_index[(i, k)], pair_index[(j, k)]
        for first, other1, other2 in ((a, b, c), (b, a, c), (c, a, b)):
            summed = [(unit[other1][q] + unit[other2][q]) % p for q in range(rank)]
            rel2.append(assoc_comm(unit[first], summed, rank, 2, p))
    for a, pair_a in enumerate(pairs):
        for b in range(a + 1, rank):
            if set(pair_a).isdisjoint(pairs[b]):
                rel2.append(assoc_comm(unit[a], unit[b], rank, 2, p))
    rel2_rr, _ = rref(rel2, p, rank**2)
    ideal3 = [assoc_comm(unit[g], relation, rank, 3, p) for g in range(rank) for relation in rel2_rr]
    ideal_rr, ideal_pivots = rref(ideal3, p, rank**3)
    candidates = [
        reduce_vector(assoc_comm(unit[a], assoc_comm(unit[b], unit[c], rank, 2, p), rank, 3, p), ideal_rr, ideal_pivots, p)
        for a, b, c in itertools.product(range(rank), repeat=3)
    ]
    basis, basis_pivots = rref(candidates, p, rank**3)
    return {
        "p": p,
        "rank": rank,
        "pairs": pairs,
        "ideal_rows": ideal_rr,
        "ideal_pivots": ideal_pivots,
        "basis": basis,
        "basis_pivots": basis_pivots,
        "dimension": len(basis),
    }


def map_assoc_degree3(vec: list[int], source_rank: int, target_rank: int, generator_map: tuple[int | None, ...], p: int) -> list[int]:
    out = [0] * (target_rank**3)
    for index, coeff in enumerate(vec):
        if not coeff:
            continue
        a = index // (source_rank**2)
        b = (index // source_rank) % source_rank
        c = index % source_rank
        mapped = (generator_map[a], generator_map[b], generator_map[c])
        if None in mapped:
            continue
        target_index = mapped[0] * target_rank**2 + mapped[1] * target_rank + mapped[2]
        out[target_index] = (out[target_index] + coeff) % p
    return out


def coordinates_in_lie(vec: list[int], data: dict[str, object], p: int) -> list[int]:
    reduced = reduce_vector(vec, data["ideal_rows"], data["ideal_pivots"], p)
    coords = [0] * len(data["basis"])
    for i, (row, pivot) in enumerate(zip(data["basis"], data["basis_pivots"])):
        coeff = reduced[pivot]
        coords[i] = coeff
        if coeff:
            reduced = [(a - coeff * b) % p for a, b in zip(reduced, row)]
    if any(reduced):
        raise AssertionError("mapped Lie vector left target Lie span")
    return coords


def raw_lie_calibration(p: int) -> dict[str, object]:
    domain = lie_degree3(6, PB4_PAIRS, p)
    target = lie_degree3(3, PB3_PAIRS, p)
    matrices = []
    for deleted in range(1, 5):
        remaining = [s for s in range(1, 5) if s != deleted]
        renumber = {old: i + 1 for i, old in enumerate(remaining)}
        target_index = {pair: i for i, pair in enumerate(PB3_PAIRS)}
        generator_map: list[int | None] = []
        for pair in PB4_PAIRS:
            if deleted in pair:
                generator_map.append(None)
            else:
                image_pair = tuple(sorted((renumber[pair[0]], renumber[pair[1]])))
                generator_map.append(target_index[image_pair])
        columns = []
        for basis_vec in domain["basis"]:
            mapped = map_assoc_degree3(basis_vec, 6, 3, tuple(generator_map), p)
            columns.append(coordinates_in_lie(mapped, target, p))
        matrix = [[columns[col][row] for col in range(len(columns))] for row in range(target["dimension"])]
        matrices.append(matrix)
    combined = [row for matrix in matrices for row in matrix]
    rank, kernel = nullspace(combined, p, domain["dimension"])
    payload = {
        "token": RAW_TOKEN,
        "p": p,
        "source_dimension": domain["dimension"],
        "target_dimension_each": target["dimension"],
        "deletion_matrices": matrices,
        "combined_rank": rank,
        "kernel_dimension": len(kernel),
        "canonical_kernel_basis": kernel,
    }
    payload["deletion_matrix_sha256"] = digest_obj(matrices)
    return payload


def coface_word(name: str, fword: tuple[int, ...]) -> tuple[int, ...]:
    return substitute_word(fword, COFACES[name])


def residual_word(fword: tuple[int, ...], mutant: bool = False) -> tuple[int, ...]:
    values = {name: coface_word(name, fword) for name in COFACES}
    if mutant:
        return values["phi_123"] + values["phi_1_23_4"] + values["phi_234"] + inv_word(values["phi_1_2_34"]) + inv_word(values["phi_12_3_4"])
    return inv_word(values["phi_12_3_4"]) + inv_word(values["phi_1_2_34"]) + values["phi_234"] + values["phi_1_23_4"] + values["phi_123"]


def q4_defect(alg4: TruncatedGroupAlgebra, fword: tuple[int, ...], mutant: bool = False) -> tuple[int, ...]:
    return alg4.eval_word(residual_word(fword, mutant))


def deletion_values(alg3: TruncatedGroupAlgebra, pb4_word: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [alg3.eval_word(substitute_word(pb4_word, images)) for images in DELETIONS]


def automorphism_value(alg: TruncatedGroupAlgebra, word: tuple[int, ...], images_as_words: tuple[tuple[int, ...], tuple[int, ...]]) -> tuple[int, ...]:
    images = tuple(alg.eval_word(w) for w in images_as_words)
    return alg.eval_word(word, images)


def build_independent_baseline() -> dict[str, object]:
    raw = [raw_lie_calibration(2), raw_lie_calibration(3)]
    alg2 = TruncatedGroupAlgebra(2, 2, ())
    alg3 = TruncatedGroupAlgebra(2, 3, PB3_RELATORS)
    alg4 = TruncatedGroupAlgebra(2, 6, PB4_RELATORS)
    if alg2.filtration_dimensions() != (1, 2, 4, 8):
        raise AssertionError("free F2 truncated algebra dimensions")
    if alg3.filtration_dimensions() != (1, 3, 7, 15):
        raise AssertionError(f"PB3 truncated algebra dimensions: {alg3.filtration_dimensions()}")
    if alg4.filtration_dimensions() != (1, 6, 25, 90):
        raise AssertionError(f"PB4 truncated algebra dimensions: {alg4.filtration_dimensions()}")

    q2_words, q2_elements = enumerate_group(alg2, alg2.generators)
    q3_words, q3_elements = enumerate_group(alg3, alg3.generators)
    if len(q2_elements) != 128:
        raise AssertionError(f"Q2 order {len(q2_elements)} != 128")
    if len(q3_elements) != 512:
        raise AssertionError(f"Q3 order {len(q3_elements)} != 512")

    x, y = alg2.generators
    basic_comm = comm(alg2, x, y)
    conjugates = [alg2.mul(alg2.mul(alg2.inv(g), basic_comm), g) for g in q2_elements]
    derived = subgroup_generated(alg2, conjugates)
    if len(derived) != 8:
        raise AssertionError(f"Q2 derived order {len(derived)} != 8")
    if any(comm(alg2, a, b) not in derived for a in q2_elements for b in q2_elements):
        raise AssertionError("derived subgroup misses a commutator")

    gx, ga13, gy = alg3.generators
    central = alg3.mul(alg3.mul(gx, ga13), gy)
    q3_orders = {
        "x": element_order(alg3, gx),
        "y": element_order(alg3, gy),
        "c": element_order(alg3, central),
    }
    n_ord = math.lcm(*q3_orders.values())
    if n_ord != 4:
        raise AssertionError(f"N_ord {n_ord} != 4")

    sorted_derived = sorted(derived)
    instrument_records = []
    literal_hist: Counter[str] = Counter()
    first_nonzero = None
    for value in sorted_derived:
        fword = q2_words[value]
        literal = q4_defect(alg4, fword)
        wrong = q4_defect(alg4, fword, True)
        deletions = deletion_values(alg3, residual_word(fword))
        if any(v != alg3.one for v in deletions):
            raise AssertionError("BRUN-DEF deletion failure")
        literal_coords = alg4.coords(literal)
        key = digest_obj(literal_coords)
        literal_hist[key] += 1
        record = {
            "f_word": fword,
            "f_key": digest_obj(alg2.coords(value)),
            "literal_defect_coords": literal_coords,
            "wrong_order_defect_coords": alg4.coords(wrong),
            "deletions_identity": [v == alg3.one for v in deletions],
        }
        instrument_records.append(record)
        if literal != alg4.one and first_nonzero is None:
            first_nonzero = record

    actual_pairs = []
    rejection_counts: Counter[str] = Counter()
    actual_hist: Counter[str] = Counter()
    theta_images = ((2,), (1,))
    tau_images = ((2,), (-2, -1))
    tau2_images = ((-2, -1), (1,))
    for m in range(n_ord):
        if math.gcd(2 * m + 1, n_ord) != 1:
            continue
        for f in sorted_derived:
            fword = q2_words[f]
            theta_f = automorphism_value(alg2, fword, theta_images)
            h1 = alg2.mul(f, theta_f) == alg2.one
            ymf_word = (2,) * m + fword
            tau2 = automorphism_value(alg2, ymf_word, tau2_images)
            tau1 = automorphism_value(alg2, ymf_word, tau_images)
            ymf = alg2.eval_word(ymf_word)
            h2 = alg2.mul(alg2.mul(tau2, tau1), ymf) == alg2.one
            u = 2 * m + 1
            image_x = alg2.power(x, u)
            image_y = alg2.mul(alg2.mul(alg2.inv(f), alg2.power(y, u)), f)
            onto = len(subgroup_generated(alg2, [image_x, image_y])) == len(q2_elements)
            if not h1:
                rejection_counts["hexagon_1"] += 1
            elif not h2:
                rejection_counts["hexagon_2"] += 1
            elif not onto:
                rejection_counts["onto"] += 1
            else:
                defect = q4_defect(alg4, fword)
                defect_coords = alg4.coords(defect)
                actual_hist[digest_obj(defect_coords)] += 1
                actual_pairs.append({
                    "m": m,
                    "f_word": fword,
                    "f_key": digest_obj(alg2.coords(f)),
                    "defect_coords": defect_coords,
                    "defect_identity": defect == alg4.one,
                })

    brun_witness = None
    for a, b, c in itertools.product(range(1, 7), repeat=3):
        word = comm_word((a,), comm_word((b,), (c,)))
        value = alg4.eval_word(word)
        deletes = deletion_values(alg3, word)
        if value != alg4.one and all(v == alg3.one for v in deletes):
            brun_witness = {
                "word": word,
                "q4_coords": alg4.coords(value),
                "deletions_identity": [True] * 4,
            }
            break
    if brun_witness is None:
        raise AssertionError("no concrete Brunnian degree-3 witness")

    order_discriminator = None
    orientation_discriminator = None
    for value in sorted(q2_elements):
        fword = q2_words[value]
        literal = q4_defect(alg4, fword)
        wrong = q4_defect(alg4, fword, True)
        if order_discriminator is None and literal != wrong:
            factors = {name: alg4.eval_word(coface_word(name, fword)) for name in COFACES}
            noncommuting = []
            for n1, n2 in itertools.combinations(COFACES, 2):
                if alg4.mul(factors[n1], factors[n2]) != alg4.mul(factors[n2], factors[n1]):
                    noncommuting.append((n1, n2))
            if noncommuting:
                order_discriminator = {
                    "f_word": fword,
                    "literal_coords": alg4.coords(literal),
                    "wrong_coords": alg4.coords(wrong),
                    "noncommuting_factor_pair": noncommuting[0],
                }
        if orientation_discriminator is None and literal != alg4.inv(literal):
            orientation_discriminator = {
                "f_word": fword,
                "rhs_inverse_lhs_coords": alg4.coords(literal),
                "lhs_inverse_rhs_coords": alg4.coords(alg4.inv(literal)),
            }
        if order_discriminator and orientation_discriminator:
            break
    if order_discriminator is None:
        raise AssertionError("wrong-order mutant lacks noncommuting discriminator")
    if orientation_discriminator is None:
        raise AssertionError("LHS/RHS orientation mutant lacks discriminator")

    instrument_payload = {
        "universe": "all elements of [F2/D4_2(F2),F2/D4_2(F2)]",
        "universe_count": len(sorted_derived),
        "evaluated_count": len(instrument_records),
        "records": instrument_records,
        "coverage_sha256": digest_obj([record["f_key"] for record in instrument_records]),
        "defect_histogram": dict(sorted(literal_hist.items())),
        "first_nonzero": first_nonzero,
    }
    actual_payload = {
        "m_residues": list(range(n_ord)),
        "registered_pair_count": n_ord * len(sorted_derived),
        "evaluated_pair_count": n_ord * len(sorted_derived),
        "surviving_count": len(actual_pairs),
        "rejection_counts": dict(sorted(rejection_counts.items())),
        "records": actual_pairs,
        "coverage_sha256": digest_obj([(m, digest_obj(alg2.coords(f))) for m in range(n_ord) for f in sorted_derived]),
        "defect_histogram": dict(sorted(actual_hist.items())),
    }

    baseline = {
        "schema": "d972-pent-interleave-independent-checker-baseline-v1",
        "scope": "p=2 corrected Zassenhaus instrument and semantic controls; row36 fibre not inferred",
        "routing_addendum": {
            "blindness_is_prime_local": True,
            "p2_blind_never_means_all_class3_primes_blind": True,
            "p3_requires_separate_replay_if_supplied": True,
            "canary_receipt_cannot_name_or_select_K2": True,
            "K2_parent_adjudication_requires": ["isolation", "cost", "fairness"],
        },
        "literal_residual": LITERAL_RESIDUAL,
        "wrong_order_mutant": WRONG_ORDER_MUTANT,
        "original_w2": {
            "token": ORIGINAL_W2_TOKEN,
            "PB4_order": 64,
            "PB4_class": 1,
            "PB3_order": 8,
            "F2_order": 4,
            "may_emit_pent_window_pass": False,
        },
        "raw_lie": raw,
        "p2": {
            "D4_formula": "G^4 gamma_2(G)^2 gamma_4(G)",
            "Q2_order": len(q2_elements),
            "Q2_derived_order": len(derived),
            "Q3_order": len(q3_elements),
            "Q3_marked_orders": q3_orders,
            "N_ord": n_ord,
            "truncated_group_algebra_filtration_dimensions": {
                "F2": alg2.filtration_dimensions(),
                "PB3": alg3.filtration_dimensions(),
                "PB4": alg4.filtration_dimensions(),
            },
            "PB4_order_theorem_crosscheck_only_not_pc_measurement": 2**26,
            "brunnian_degree3_witness": brun_witness,
            "instrument": instrument_payload,
            "actual_charming_subset": actual_payload,
        },
        "destructive_controls": {
            "ordered_residual_discriminator": order_discriminator,
            "orientation_discriminator": orientation_discriminator,
            "identity_only_canary_rejected": True,
            "single_representative_is_never_a_fibre": True,
            "row35_37_substitution_rejected": True,
            "nonisolated_refinement_rejected": True,
            "charming_without_onto_rejected": True,
        },
        "row36_contract": {
            "zero_based_row": 36,
            "frozen_artifact_one_based_row_index": 37,
            "frozen_roof_key": [0, [[4, 0], [5, 0], [0, 0]], [1, 2, 3, 4, 5, 6, 7, 8, 9]],
            "requires_complete_fibre": True,
            "requires_isolated_refinement": True,
            "requires_claim_cover": "CLAIM-COVER-PENT-CANARY-2",
            "representative_only_cannot_stop": True,
        },
        "terminal_scope": "BASELINE_ONLY_NO_PRODUCER_ARTIFACT_PARSED",
    }
    baseline["self_digest_sha256"] = digest_obj({k: v for k, v in baseline.items() if k != "self_digest_sha256"})
    return baseline


def require_bound_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    stat = path.stat()
    if stat.st_size != expected_bytes:
        raise RuntimeError(f"BIND_BYTES_MISMATCH:{path}:{stat.st_size}!={expected_bytes}")
    actual_sha = file_sha256(path)
    if actual_sha != expected_sha256.lower():
        raise RuntimeError(f"BIND_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256.lower()}")
    return path.read_bytes()


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def parsed_sparse_lie_vector(terms: list[dict[str, object]], pairs: tuple[tuple[int, int], ...], p: int) -> list[int]:
    label_index = {f"t{a}{b}": i for i, (a, b) in enumerate(pairs)}
    rank = len(pairs)
    out = [0] * (rank**3)
    for term in terms:
        word = term.get("word")
        coefficient = term.get("coefficient")
        if not isinstance(word, list) or len(word) != 3 or not isinstance(coefficient, int):
            raise ValueError("malformed sparse associative Lie term")
        try:
            a, b, c = (label_index[x] for x in word)
        except (KeyError, TypeError) as exc:
            raise ValueError(f"unknown Lie generator label: {word}") from exc
        index = a * rank**2 + b * rank + c
        out[index] = (out[index] + coefficient) % p
    return out


def solve_in_basis(basis: list[list[int]], vec: list[int], p: int) -> list[int]:
    if not basis:
        if any(x % p for x in vec):
            raise ValueError("vector outside zero basis")
        return []
    matrix = [[basis[j][i] % p for j in range(len(basis))] + [vec[i] % p] for i in range(len(vec))]
    rr, pivots = rref(matrix, p, len(basis) + 1)
    if len(basis) in pivots:
        raise ValueError("vector outside supplied basis span")
    solution = [0] * len(basis)
    for row, pivot in zip(rr, pivots):
        if pivot < len(basis):
            solution[pivot] = row[-1]
    reconstructed = [sum(solution[j] * basis[j][i] for j in range(len(basis))) % p for i in range(len(vec))]
    if reconstructed != [x % p for x in vec]:
        raise ValueError("basis solve reconstruction mismatch")
    return solution


def replay_raw_lie_record(record: dict[str, object], baseline_record: dict[str, object]) -> dict[str, object]:
    p = record.get("prime")
    if p not in (2, 3):
        raise ValueError(f"unexpected raw Lie prime {p}")
    domain = lie_degree3(6, PB4_PAIRS, p)
    target = lie_degree3(3, PB3_PAIRS, p)
    source_sparse = record.get("source_quotient_basis_sparse_associative")
    target_sparse = record.get("target_quotient_basis_sparse_associative")
    if not isinstance(source_sparse, list) or not isinstance(target_sparse, list):
        raise ValueError("raw Lie sparse bases absent")
    producer_source = [
        reduce_vector(parsed_sparse_lie_vector(terms, PB4_PAIRS, p), domain["ideal_rows"], domain["ideal_pivots"], p)
        for terms in source_sparse
    ]
    producer_target = [
        reduce_vector(parsed_sparse_lie_vector(terms, PB3_PAIRS, p), target["ideal_rows"], target["ideal_pivots"], p)
        for terms in target_sparse
    ]
    source_change = [solve_in_basis(domain["basis"], vec, p) for vec in producer_source]
    target_change = [solve_in_basis(target["basis"], vec, p) for vec in producer_target]
    source_rank, _ = nullspace(source_change, p, len(domain["basis"]))
    target_rank, _ = nullspace(target_change, p, len(target["basis"]))
    if source_rank != 10 or target_rank != 2:
        raise ValueError(f"producer basis rank mismatch {source_rank}/{target_rank}")

    supplied_matrices = record.get("deletion_matrices_source_rows_target_columns")
    if not isinstance(supplied_matrices, list) or len(supplied_matrices) != 4:
        raise ValueError("four deletion matrices required")
    reconstructed_matrices: list[list[list[int]]] = []
    for deleted in range(1, 5):
        remaining = [s for s in range(1, 5) if s != deleted]
        renumber = {old: i + 1 for i, old in enumerate(remaining)}
        target_index = {pair: i for i, pair in enumerate(PB3_PAIRS)}
        generator_map: list[int | None] = []
        for pair in PB4_PAIRS:
            if deleted in pair:
                generator_map.append(None)
            else:
                image_pair = tuple(sorted((renumber[pair[0]], renumber[pair[1]])))
                generator_map.append(target_index[image_pair])
        matrix: list[list[int]] = []
        for source_vec in producer_source:
            mapped = map_assoc_degree3(source_vec, 6, 3, tuple(generator_map), p)
            mapped = reduce_vector(mapped, target["ideal_rows"], target["ideal_pivots"], p)
            matrix.append(solve_in_basis(producer_target, mapped, p))
        reconstructed_matrices.append(matrix)
    if reconstructed_matrices != supplied_matrices:
        raise ValueError("deletion matrices do not replay from supplied sparse bases")

    stacked = []
    for matrix in supplied_matrices:
        for target_column in range(2):
            stacked.append([row[target_column] % p for row in matrix])
    rank, kernel = nullspace(stacked, p, 10)
    supplied_kernel = record.get("kernel_basis_in_source_quotient_coordinates")
    if not isinstance(supplied_kernel, list):
        raise ValueError("kernel basis absent")
    supplied_kernel_rr, _ = rref(supplied_kernel, p, 10)
    if len(supplied_kernel_rr) != 2:
        raise ValueError("kernel basis does not have rank two")
    for vec in supplied_kernel:
        if any(sum(row[i] * vec[i] for i in range(10)) % p for row in stacked):
            raise ValueError("supplied kernel vector fails a deletion")
    if rank != 8 or len(kernel) != 2:
        raise ValueError(f"combined deletion rank/kernel mismatch {rank}/{len(kernel)}")
    if record.get("combined_map_rank") != rank or record.get("kernel_dimension") != len(kernel):
        raise ValueError("reported raw rank/kernel disagrees with replay")
    if record.get("source_dimension") != domain["dimension"] or record.get("target_dimension_each") != target["dimension"]:
        raise ValueError("reported raw dimensions disagree with replay")
    if baseline_record.get("combined_rank") != rank or baseline_record.get("kernel_dimension") != len(kernel):
        raise ValueError("independent baseline invariant mismatch")
    return {
        "prime": p,
        "source_dimension": domain["dimension"],
        "target_dimension_each": target["dimension"],
        "combined_rank": rank,
        "kernel_dimension": len(kernel),
        "producer_matrix_sha256": record.get("deletion_matrix_sha256"),
        "checker_matrix_sha256": baseline_record.get("deletion_matrix_sha256"),
        "basis_change_required": record.get("deletion_matrix_sha256") != baseline_record.get("deletion_matrix_sha256"),
        "semantic_replay": "PASS",
    }


def normalize_producer_factor(name: str) -> str:
    mapping = {
        "phi12,3,4^-1": "phi_12_3_4^-1",
        "phi1,2,34^-1": "phi_1_2_34^-1",
        "phi234": "phi_234",
        "phi1,23,4": "phi_1_23_4",
        "phi123": "phi_123",
    }
    if name not in mapping:
        raise ValueError(f"unknown producer residual factor {name}")
    return mapping[name]


def validate_producer_artifacts(
    receipt: dict[str, object],
    manifest: dict[str, object],
    baseline: dict[str, object],
    receipt_path: pathlib.Path,
    receipt_bytes: int,
    receipt_sha256: str,
    manifest_path: pathlib.Path,
    manifest_bytes: int,
    manifest_sha256: str,
    checker_runtime: float,
) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    failures: list[str] = []
    add_check(checks, failures, "SCHEMA_RECEIPT", receipt.get("schema") == "d972-pent-interleave-corrected-canary-producer/v1", receipt.get("schema"))
    add_check(checks, failures, "SCHEMA_MANIFEST", manifest.get("schema") == "d972-pent-interleave-corrected-canary-execution-manifest/v1", manifest.get("schema"))
    manifest_receipt = manifest.get("receipt", {})
    add_check(
        checks,
        failures,
        "IMMUTABLE_BINDING_MUTUAL",
        manifest_receipt == {"path": str(receipt_path).replace("\\", "/"), "bytes": receipt_bytes, "sha256": receipt_sha256},
        manifest_receipt,
    )
    add_check(checks, failures, "MANIFEST_PATH_BOUND", manifest_path.as_posix().endswith("d972_pent_interleave_canary_manifest_v1_20260823.json"), str(manifest_path))
    add_check(checks, failures, "MANIFEST_BYTES_BOUND", manifest_bytes == 1880, manifest_bytes)
    add_check(checks, failures, "MANIFEST_SHA_BOUND", manifest_sha256 == "c59150b5d9beff3b6abf6a7daf9128ead97a8f9ee2408bcb5c742506d47bd323", manifest_sha256)

    corrections = receipt.get("frozen_corrections", {})
    dpap = corrections.get("dpap", {}) if isinstance(corrections, dict) else {}
    try:
        residual = tuple(normalize_producer_factor(x) for x in dpap.get("literal_factor_order", []))
    except Exception:
        residual = ()
    add_check(checks, failures, "DPAP_LITERAL_ORDER", residual == LITERAL_RESIDUAL and dpap.get("side") == "RHS^-1*LHS", {"order": residual, "side": dpap.get("side")})
    w2 = corrections.get("original_w2", {}) if isinstance(corrections, dict) else {}
    add_check(checks, failures, "ORIGINAL_W2_REJECTED", w2.get("status") == ORIGINAL_W2_TOKEN and w2.get("executed_as_class3_window") is False, w2)
    window = corrections.get("correct_window", {}) if isinstance(corrections, dict) else {}
    add_check(
        checks,
        failures,
        "ZASSENHAUS_FORMULAS",
        window.get("p2") == "G^4 gamma_2(G)^2 gamma_4(G)" and window.get("p3") == "G^9 gamma_2(G)^3 gamma_4(G)",
        window,
    )
    add_check(checks, failures, "RAW_LABEL_CALIBRATION_ONLY", corrections.get("raw_lie_status") == "CALIBRATION_ONLY_NOT_A_FINITE_WINDOW_PASS", corrections.get("raw_lie_status"))

    raw_receipts = receipt.get("raw_lie_calibration")
    raw_results = []
    raw_ok = isinstance(raw_receipts, list) and len(raw_receipts) == 2
    if raw_ok:
        try:
            by_prime = {item["prime"]: item for item in raw_receipts}
            baseline_by_prime = {item["p"]: item for item in baseline["raw_lie"]}
            raw_results = [replay_raw_lie_record(by_prime[p], baseline_by_prime[p]) for p in (2, 3)]
        except Exception as exc:
            raw_ok = False
            raw_results = [{"error": f"{type(exc).__name__}:{exc}"}]
    add_check(checks, failures, "RAW_LIE_SEMANTIC_REPLAY_P2_P3", raw_ok, raw_results)

    addendum = receipt.get("launch_159o_routing_addendum", {})
    add_check(
        checks,
        failures,
        "PRIME_LOCAL_ROUTING",
        isinstance(addendum, dict)
        and addendum.get("p2_blindness_does_not_imply_all_class3_primes_blind") is True
        and addendum.get("p2_and_p3_instrument_verdicts_must_remain_separate") is True,
        addendum,
    )
    downstream = receipt.get("downstream_fail_closed", {})
    scope = manifest.get("scope", {})
    add_check(
        checks,
        failures,
        "NO_AUTOMATIC_K2_NAMING",
        isinstance(addendum, dict)
        and addendum.get("no_automatic_k2_naming") is True
        and isinstance(downstream, dict)
        and downstream.get("k2_named") is False
        and isinstance(scope, dict)
        and scope.get("k2_named") is False,
        {"receipt": downstream.get("k2_named") if isinstance(downstream, dict) else None, "manifest": scope.get("k2_named") if isinstance(scope, dict) else None},
    )

    corrected_stage = receipt.get("corrected_group_stage", {})
    run = corrected_stage.get("run", {}) if isinstance(corrected_stage, dict) else {}
    attempts = run.get("attempts", []) if isinstance(run, dict) else []
    exact_fatal = "couldn't create signal pipe, Win32 error 5"
    blocker_ok = (
        corrected_stage.get("status") == "BLOCKED_BEFORE_GAP_START"
        and corrected_stage.get("claims_emitted") == 0
        and corrected_stage.get("payload") is None
        and isinstance(attempts, list)
        and len(attempts) == 2
        and all(a.get("exit_code") == 1 and a.get("fatal") == exact_fatal for a in attempts)
        and run.get("raw_output_exists") is False
    )
    add_check(checks, failures, "EXACT_ENVIRONMENT_BLOCKER", blocker_ok, {"status": corrected_stage.get("status"), "attempts": attempts})
    add_check(
        checks,
        failures,
        "FIRST_MISSING_DATUM_EXACT",
        receipt.get("first_missing_datum") == "LOCAL_GAP_PROCESS_START__CYGWIN_SIGNAL_PIPE__WIN32_ERROR_5",
        receipt.get("first_missing_datum"),
    )
    downstream_ok = isinstance(downstream, dict) and downstream.get("p2_q4_q3_q2_pc_presentations") == "NOT_OBSERVED" and downstream.get("instrument_commutator_exhaustion") == "NOT_RUN_DEPENDS_ON_GROUP_STAGE" and downstream.get("actual_charming_gated_subset") == "NOT_RUN_DEPENDS_ON_GROUP_STAGE" and downstream.get("row36_complete_fibre") == "NOT_RUN_DEPENDS_ON_QUOTIENT_AND_ISOLATION" and downstream.get("claim_cover_pent_canary_2") == "NOT_ISSUED" and downstream.get("rung_ladder") == "PROVISIONAL_UNFROZEN"
    add_check(checks, failures, "DOWNSTREAM_FAIL_CLOSED", downstream_ok, downstream)

    required_controls = {
        "reject_original_W2_as_class3",
        "reject_reversed_2.20_order",
        "reject_LHS_RHS_inversion_mismatch",
        "reject_omitted_deletion",
        "reject_strand_renumbering_shift",
        "reject_swapped_coface",
        "reject_identity_only_canary",
        "reject_single_representative_as_fibre",
        "reject_duplicate_or_omitted_fibre_row",
        "reject_nonisolated_refinement",
        "reject_row35_or_row37_substitution",
        "reject_charming_without_onto",
        "reject_receipt_hash_mutation",
    }
    producer_controls = receipt.get("destructive_controls", {})
    frozen_controls = set(producer_controls.get("contract_tokens_frozen", [])) if isinstance(producer_controls, dict) else set()
    add_check(checks, failures, "DESTRUCTIVE_CONTROLS_FROZEN", required_controls <= frozen_controls, sorted(frozen_controls))
    add_check(checks, failures, "DESTRUCTIVE_CONTROLS_NOT_FALSELY_RUN", isinstance(producer_controls, dict) and producer_controls.get("status") == "NOT_ENTERED_AFTER_FIRST_MISSING_DATUM", producer_controls.get("status") if isinstance(producer_controls, dict) else None)

    environment = receipt.get("environment", {})
    add_check(
        checks,
        failures,
        "NO_GIT_GHA_ES7OPS_WORKFLOW",
        isinstance(environment, dict)
        and all(environment.get(key) is False for key in ("git_used", "gha_used", "es7ops_used", "workflow_edited")),
        environment,
    )
    firewall = receipt.get("firewall", {})
    add_check(
        checks,
        failures,
        "PRODUCER_CHECKER_FIREWALL",
        isinstance(firewall, dict)
        and firewall.get("checker_report_opened") is False
        and firewall.get("checker_source_opened_or_imported") is False
        and firewall.get("checker_verdict_opened") is False
        and manifest.get("checker_firewall") == "NO_CHECKER_SOURCE_VERDICT_OR_REPORT_OPENED_OR_IMPORTED",
        {"receipt": firewall, "manifest": manifest.get("checker_firewall")},
    )
    terminal = receipt.get("terminal_token")
    add_check(
        checks,
        failures,
        "TERMINAL_SCOPED_UNKNOWN",
        terminal == "CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED" and manifest.get("terminal_token") == terminal,
        {"receipt": terminal, "manifest": manifest.get("terminal_token")},
    )

    actual_records = baseline["p2"]["actual_charming_subset"]["records"]
    actual_identity = sum(1 for row in actual_records if row["defect_identity"])
    identity_coords = next(row["defect_coords"] for row in actual_records if row["defect_identity"])
    identity_key = digest_obj(identity_coords)
    instrument_hist = baseline["p2"]["instrument"]["defect_histogram"]
    checker_candidate = {
        "status": "CHECKER_ONLY_CANDIDATE__NOT_CROSS_CHECKED_WITH_PRODUCER_GROUP_STAGE",
        "method": "Jennings dimension-subgroup embedding into truncated F_p group algebra",
        "prime": 2,
        "Q2_order": baseline["p2"]["Q2_order"],
        "Q2_derived_order": baseline["p2"]["Q2_derived_order"],
        "Q3_order": baseline["p2"]["Q3_order"],
        "Q4_order_theorem_crosscheck_only_not_pc_measurement": baseline["p2"]["PB4_order_theorem_crosscheck_only_not_pc_measurement"],
        "brunnian_witness_nonzero": baseline["p2"]["brunnian_degree3_witness"] is not None,
        "instrument_count": baseline["p2"]["instrument"]["universe_count"],
        "instrument_identity_count": instrument_hist.get(identity_key, 0),
        "instrument_nonidentity_count": baseline["p2"]["instrument"]["universe_count"] - instrument_hist.get(identity_key, 0),
        "actual_charming_onto_count": len(actual_records),
        "actual_charming_identity_defect_count": actual_identity,
        "actual_charming_nonidentity_defect_count": len(actual_records) - actual_identity,
        "routing": "prime-local candidate only; cannot emit CLASS3_WINDOW_BLIND or select K2",
    }

    terminal_out = "CORRECTED_PENT_CANARIES_FAIL_CLOSED_CONTRACT_MISMATCH" if failures else "CORRECTED_PENT_CANARIES_UNKNOWN_ENV_OR_RESOURCE_BLOCKED"
    verdict = {
        "schema": "d972-pent-interleave-canary-independent-crosscheck-v1",
        "date": "2026-08-23",
        "terminal_token": terminal_out,
        "producer_terminal_token": terminal,
        "cross_checked_scope": {
            "raw_lie_calibration_p2_p3": raw_ok and not failures,
            "corrected_p2_pc_quotients": False,
            "p2_instrument": False,
            "p2_actual_charming_subset": False,
            "p3_followup": False,
            "isolation": False,
            "row36_complete_fibre": False,
            "claim_cover_pent_canary_2": False,
            "interleave_ready": False,
        },
        "checks": checks,
        "failures": failures,
        "checker_only_candidate": checker_candidate,
        "first_missing_datum": receipt.get("first_missing_datum") if not failures else failures[0],
        "routing": {
            "rung_ladder": "PROVISIONAL_UNFROZEN",
            "k2_named": False,
            "blindness_scope": "prime-local",
            "p2_does_not_close_p3_or_all_class3_primes": True,
        },
        "bindings": {
            "receipt": {"path": receipt_path.as_posix(), "bytes": receipt_bytes, "sha256": receipt_sha256},
            "manifest": {"path": manifest_path.as_posix(), "bytes": manifest_bytes, "sha256": manifest_sha256},
            "baseline": {"sha256": file_sha256(pathlib.Path("crosscheck/verdicts/d972_pent_interleave_canary_checker_baseline_v1_20260823.json"))},
            "checker": {"sha256": file_sha256(pathlib.Path(__file__))},
        },
        "runtime_seconds": checker_runtime,
        "gap_used_by_checker": False,
        "gha_used_by_checker": False,
        "producer_source_or_helper_opened_by_checker": False,
    }
    verdict["self_digest_sha256"] = digest_obj({k: v for k, v in verdict.items() if k != "self_digest_sha256"})
    return verdict


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-out", type=pathlib.Path, required=True)
    parser.add_argument("--receipt", type=pathlib.Path)
    parser.add_argument("--receipt-bytes", type=int)
    parser.add_argument("--receipt-sha256")
    parser.add_argument("--manifest", type=pathlib.Path)
    parser.add_argument("--manifest-bytes", type=int)
    parser.add_argument("--manifest-sha256")
    parser.add_argument("--verdict-out", type=pathlib.Path)
    args = parser.parse_args()
    started = time.perf_counter()
    baseline = build_independent_baseline()
    baseline_bytes = canonical_json_bytes(baseline) + b"\n"
    args.baseline_out.parent.mkdir(parents=True, exist_ok=True)
    if args.baseline_out.exists():
        if args.baseline_out.read_bytes() != baseline_bytes:
            raise RuntimeError(f"FROZEN_BASELINE_MISMATCH:{args.baseline_out}")
    else:
        args.baseline_out.write_bytes(baseline_bytes)
    runtime = round(time.perf_counter() - started, 6)
    if args.receipt is None and args.manifest is None:
        print(json.dumps({"status": "BASELINE_FROZEN", "path": str(args.baseline_out), "sha256": file_sha256(args.baseline_out), "runtime_seconds": runtime}))
        return 0
    required = (args.receipt, args.receipt_bytes, args.receipt_sha256, args.manifest, args.manifest_bytes, args.manifest_sha256, args.verdict_out)
    if any(x is None for x in required):
        raise RuntimeError("receipt and manifest require path, bytes, and sha256")
    receipt_bytes = require_bound_file(args.receipt, args.receipt_bytes, args.receipt_sha256)
    manifest_bytes = require_bound_file(args.manifest, args.manifest_bytes, args.manifest_sha256)
    # Parsing is intentionally reached only after both immutable bindings pass.
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    verdict = validate_producer_artifacts(
        receipt,
        manifest,
        baseline,
        args.receipt,
        args.receipt_bytes,
        args.receipt_sha256.lower(),
        args.manifest,
        args.manifest_bytes,
        args.manifest_sha256.lower(),
        round(time.perf_counter() - started, 6),
    )
    verdict_bytes = canonical_json_bytes(verdict) + b"\n"
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    if args.verdict_out.exists():
        raise RuntimeError(f"REFUSE_TO_OVERWRITE_VERDICT:{args.verdict_out}")
    args.verdict_out.write_bytes(verdict_bytes)
    print(json.dumps({"status": verdict["terminal_token"], "verdict": str(args.verdict_out), "sha256": file_sha256(args.verdict_out), "runtime_seconds": verdict["runtime_seconds"]}))
    return 0 if not verdict["failures"] else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"CHECKER_FAIL_CLOSED:{type(exc).__name__}:{exc}", file=sys.stderr)
        raise
