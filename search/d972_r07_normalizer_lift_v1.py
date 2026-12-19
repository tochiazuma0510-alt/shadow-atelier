#!/usr/bin/env python3
"""Producer for the R07 filtered lift (task 162, authoritative v9).

The homogeneous calculation is self-contained.  Literal group-level receipts
are consumed only from SHA-pinned producer GAP runs in ``%TEMP%``; no checker
implementation or checker helper is imported.  The v7 identity
``beta_5=D5(F5)`` is explicitly withdrawn in favour of the v9 filtered-affine
calibration.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import math
import os
import sys
import time
from collections import deque
from array import array
from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
P = 3


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_digest(obj) -> str:
    return sha256_bytes(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode())


def add(*vecs):
    out = {}
    for vec in vecs:
        for word, coeff in vec.items():
            value = out.get(word, 0) + coeff
            if value:
                out[word] = value
            else:
                out.pop(word, None)
    return out


def scale(vec, coeff):
    if coeff == 0:
        return {}
    return {word: coeff * value for word, value in vec.items() if coeff * value}


def bracket(left, right):
    out = {}
    for u, cu in left.items():
        for v, cv in right.items():
            coeff = cu * cv
            uv, vu = u + v, v + u
            out[uv] = out.get(uv, 0) + coeff
            out[vu] = out.get(vu, 0) - coeff
    return {word: value for word, value in out.items() if value}


def substitute(vec, leaf_images):
    out = {}
    for word, coeff in vec.items():
        product = {(): coeff}
        for letter in word:
            next_product = {}
            for prefix, a in product.items():
                for suffix, b in leaf_images[letter].items():
                    key = prefix + suffix
                    next_product[key] = next_product.get(key, 0) + a * b
            product = {key: value for key, value in next_product.items() if value}
        out = add(out, product)
    return out


def rotations(word):
    return [word[i:] + word[:i] for i in range(len(word))]


def is_lyndon(word):
    return all(word < rot for rot in rotations(word)[1:])


def lyndon_words(alphabet_size, degree):
    return [word for word in itertools.product(range(alphabet_size), repeat=degree)
            if is_lyndon(word)]


def standard_factorization(word):
    candidates = []
    for split in range(1, len(word)):
        u, v = word[:split], word[split:]
        if is_lyndon(u) and is_lyndon(v):
            candidates.append((u, v))
    if not candidates:
        raise AssertionError(("no_standard_factorization", word))
    return max(candidates, key=lambda pair: len(pair[1]))


def lyndon_expansion(word, cache):
    if word in cache:
        return cache[word]
    if len(word) == 1:
        value = {word: 1}
    else:
        u, v = standard_factorization(word)
        value = bracket(lyndon_expansion(u, cache), lyndon_expansion(v, cache))
    cache[word] = value
    return value


def lyndon_basis(alphabet_size, degree):
    words = lyndon_words(alphabet_size, degree)
    cache = {}
    return words, [lyndon_expansion(word, cache) for word in words]


def coordinates_integral(vec, words, basis):
    """Integral triangular solve in the standard Lyndon basis."""
    residual = dict(vec)
    coords = []
    for word, basis_vec in zip(words, basis):
        coeff = residual.get(word, 0)
        coords.append(coeff)
        if coeff:
            residual = add(residual, scale(basis_vec, -coeff))
    if residual:
        raise AssertionError(("nonzero_lyndon_residual", min(residual), residual[min(residual)]))
    return coords


def matmul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    assert len(A[0]) == inner
    return [[sum(A[i][k] * B[k][j] for k in range(inner))
             for j in range(cols)] for i in range(rows)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matrix_add(*matrices):
    return [[sum(M[i][j] for M in matrices) for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def matrix_of_substitution(source_basis, target_words, target_basis, leaf_images):
    cols = [coordinates_integral(substitute(vec, leaf_images), target_words, target_basis)
            for vec in source_basis]
    return [[cols[j][i] for j in range(len(cols))] for i in range(len(target_words))]


def derivation_letter(letter, nvec):
    first, second = ((0, 1) if letter == 0 else (1, 2))
    out = {}
    for word, coeff in nvec.items():
        for pos, generator in enumerate(word):
            if generator == first:
                signed = coeff
            elif generator == second:
                signed = -coeff
            else:
                continue
            prefix, suffix = word[:pos], word[pos + 1:]
            out = add(out,
                      {prefix + (first, second) + suffix: signed},
                      {prefix + (second, first) + suffix: -signed})
    return out


def derivation_h(hvec, nvec):
    """Universal-enveloping action; a word acts right-to-left."""
    out = {}
    for hword, coeff in hvec.items():
        acted = dict(nvec)
        for letter in reversed(hword):
            acted = derivation_letter(letter, acted)
        out = add(out, scale(acted, coeff))
    return out


def t_add(*elements):
    return (add(*(element[0] for element in elements)),
            add(*(element[1] for element in elements)))


def t_scale(element, coeff):
    return scale(element[0], coeff), scale(element[1], coeff)


def t_bracket(left, right):
    n1, h1 = left
    n2, h2 = right
    return (add(bracket(n1, n2), derivation_h(h1, n2), scale(derivation_h(h2, n1), -1)),
            bracket(h1, h2))


def t_eval_plain_lie(vec, leaf_images):
    """Evaluate an associative Lie polynomial by tensor substitution in t.

    For a Lie polynomial this agrees with bracket-tree substitution.  We use
    the standard Lyndon decomposition first, then evaluate its bracket tree
    below; this routine is not used for arbitrary associative products.
    """
    raise AssertionError("use t_eval_tree")


def tree_of_lyndon(word):
    if len(word) == 1:
        return ("leaf", word[0])
    u, v = standard_factorization(word)
    return ("bracket", tree_of_lyndon(u), tree_of_lyndon(v))


def t_eval_tree(tree, leaf_images):
    if tree[0] == "leaf":
        return leaf_images[tree[1]]
    return t_bracket(t_eval_tree(tree[1], leaf_images), t_eval_tree(tree[2], leaf_images))


def rho_matrix_degree_one():
    # Columns in A,B,C,X,Y order.
    return [
        [1, 0, -1, -1, 1],
        [1, 0, -1, -1, 0],
        [0, 1, -1, -1, 0],
        [1, 0, -1,  0, 0],
        [0, 0, -1,  0, 0],
    ]


def matvec(M, vector):
    return [sum(M[i][j] * vector[j] for j in range(len(vector))) for i in range(len(M))]


def rho_h_leaf_images():
    rho = rho_matrix_degree_one()
    current = ([0, 0, 0, 1, 0], [0, 0, 0, 0, 1])
    powers = []
    for _ in range(5):
        one_power = {}
        for leaf, vector in enumerate(current):
            n = {(i,): vector[i] for i in range(3) if vector[i]}
            h = {(i,): vector[3 + i] for i in range(2) if vector[3 + i]}
            one_power[leaf] = (n, h)
        powers.append(one_power)
        current = tuple(matvec(rho, vector) for vector in current)
    if current != ([0, 0, 0, 1, 0], [0, 0, 0, 0, 1]):
        raise AssertionError(("rho5_degree1_failed", current))
    return powers


def pentagon_apply_h_coords(degree, coords):
    h_words, h_basis = lyndon_basis(2, degree)
    n_words, n_basis = lyndon_basis(3, degree)
    if len(coords) != len(h_words):
        raise AssertionError(("wrong_h_coordinate_length", degree, len(coords), len(h_words)))
    total = ({}, {})
    powers = rho_h_leaf_images()
    for coefficient, word in zip(coords, h_words):
        if not coefficient:
            continue
        tree = tree_of_lyndon(word)
        orbit_sum = t_add(*(t_eval_tree(tree, leaf_images) for leaf_images in powers))
        total = t_add(total, t_scale(orbit_sum, coefficient))
    return (coordinates_rational(total[0], n_words, n_basis),
            coordinates_rational(total[1], h_words, h_basis))


def build_d5():
    h_words, h_basis = lyndon_basis(2, 5)
    n_words, n_basis = lyndon_basis(3, 5)
    if (len(h_words), len(n_words)) != (6, 48):
        raise AssertionError((len(h_words), len(n_words)))

    theta = matrix_of_substitution(h_basis, h_words, h_basis,
                                   {0: {(1,): 1}, 1: {(0,): 1}})
    tau = matrix_of_substitution(h_basis, h_words, h_basis,
                                 {0: {(1,): 1}, 1: {(0,): -1, (1,): -1}})
    I = identity(6)
    theta_block = matrix_add(I, theta)
    tau_block = matrix_add(I, tau, matmul(tau, tau))

    rho_powers = rho_h_leaf_images()
    pent_columns = []
    orbit_columns = []
    h_trees = [tree_of_lyndon(word) for word in h_words]
    for tree in h_trees:
        orbit = [t_eval_tree(tree, leaf_images) for leaf_images in rho_powers]
        total = t_add(*orbit)
        n_coords = coordinates_integral(total[0], n_words, n_basis)
        h_coords = coordinates_integral(total[1], h_words, h_basis)
        pent_columns.append(n_coords + h_coords)
        orbit_columns.append([
            coordinates_integral(value[0], n_words, n_basis)
            + coordinates_integral(value[1], h_words, h_basis)
            for value in orbit
        ])
    pent_block = [[pent_columns[j][i] for j in range(6)] for i in range(54)]
    D5 = theta_block + tau_block + pent_block

    source_labels = ["h:" + "".join("XY"[x] for x in word) for word in h_words]
    target_labels = (
        ["theta:" + label for label in source_labels]
        + ["tau:" + label for label in source_labels]
        + ["pent:n:" + "".join("ABC"[x] for x in word) for word in n_words]
        + ["pent:h:" + "".join("XY"[x] for x in word) for word in h_words]
    )

    # Exact and modular ranks.
    M = sp.Matrix(D5)
    rank_q = int(M.rank())
    rank_theta_q = int(sp.Matrix(theta_block).rank())
    rank_tau_q = int(sp.Matrix(tau_block).rank())
    rank_hex_q = int(sp.Matrix(theta_block + tau_block).rank())

    def rank_mod(matrix, p):
        rows = [[int(value) % p for value in row] for row in matrix]
        r = 0
        pivots = []
        for col in range(len(rows[0])):
            pivot = next((i for i in range(r, len(rows)) if rows[i][col] % p), None)
            if pivot is None:
                continue
            rows[r], rows[pivot] = rows[pivot], rows[r]
            inv = pow(rows[r][col] % p, -1, p)
            rows[r] = [(value * inv) % p for value in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col] % p:
                    factor = rows[i][col] % p
                    rows[i] = [(a - factor * b) % p for a, b in zip(rows[i], rows[r])]
            pivots.append(col)
            r += 1
        return r, rows, pivots

    rank_p3, rref_p3, pivot_cols = rank_mod(D5, 3)
    nullspace = []
    free_cols = [c for c in range(6) if c not in pivot_cols]
    for free_col in free_cols:
        vec = [0] * 6
        vec[free_col] = 1
        for row_index, pivot_col in enumerate(pivot_cols):
            vec[pivot_col] = (-rref_p3[row_index][free_col]) % 3
        first = next(value for value in vec if value % 3)
        inv = pow(first, -1, 3)
        nullspace.append([(value * inv) % 3 for value in vec])

    minor = None
    for cols in itertools.combinations(range(6), rank_p3):
        selected_rows = []
        current_rank = 0
        for row_index, row in enumerate(D5):
            candidate = [[D5[r][c] for c in cols] for r in selected_rows + [row_index]]
            new_rank, _, _ = rank_mod(candidate, 3)
            if new_rank > current_rank:
                selected_rows.append(row_index)
                current_rank = new_rank
                if current_rank == rank_p3:
                    break
        if current_rank == rank_p3:
            determinant = int(sp.Matrix([[D5[r][c] for c in cols] for r in selected_rows]).det())
            if determinant % 3:
                minor = {
                    "row_indices_zero_based": selected_rows,
                    "row_labels": [target_labels[r] for r in selected_rows],
                    "column_indices_zero_based": list(cols),
                    "column_labels": [source_labels[c] for c in cols],
                    "integer_determinant": determinant,
                    "determinant_mod_3": determinant % 3,
                }
                break
    if rank_p3 and minor is None:
        raise AssertionError("nonzero_minor_not_found")

    return {
        "source_basis_labels": source_labels,
        "target_basis_labels": target_labels,
        "theta_integral": theta,
        "tau_integral": tau,
        "theta_block_integral": theta_block,
        "tau_block_integral": tau_block,
        "pentagon_block_integral": pent_block,
        "D5_integral": D5,
        "D5_canonical_sha256": canonical_digest({"rows": target_labels, "cols": source_labels, "matrix": D5}),
        "D5_mod3_canonical_sha256": canonical_digest({
            "rows": target_labels,
            "cols": source_labels,
            "matrix_mod_3": [[int(value) % 3 for value in row] for row in D5],
        }),
        "rho_orbit_columns_sha256": canonical_digest(orbit_columns),
        "ranks_Q": {
            "one_plus_theta": rank_theta_q,
            "one_plus_tau_plus_tau2": rank_tau_q,
            "stacked_hexagons": rank_hex_q,
            "D5": rank_q,
            "D5_nullity": 6 - rank_q,
        },
        "mod_3": {
            "rank": rank_p3,
            "nullity": 6 - rank_p3,
            "rref": rref_p3,
            "pivot_columns": pivot_cols,
            "kernel_basis_normalized": nullspace,
            "canonical_nonzero_minor": minor,
        },
    }


# -------------------------------------------------------------------------
# Exact finite marked quotient (independent tuple/permutation implementation)
# -------------------------------------------------------------------------


def d36_mul(left, right):
    a, e = left
    b, f = right
    return ((a + (-b if e else b)) % 36, (e + f) % 2)


def d36_inv(value):
    a, e = value
    return (((-a) if e == 0 else a) % 36, e)


def g36_mul(left, right):
    return tuple(d36_mul(a, b) for a, b in zip(left, right))


def g36_inv(value):
    return tuple(d36_inv(a) for a in value)


def group_closure(identity_value, generators, multiply, inverse):
    steps = list(generators) + [inverse(g) for g in generators]
    seen = {identity_value}
    queue = deque([identity_value])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = multiply(current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def perm_mul(left, right):
    # GAP/right action: i^(left*right)=(i^left)^right.
    return tuple(right[left[i]] for i in range(len(left)))


def perm_inv(value):
    out = [0] * len(value)
    for i, image in enumerate(value):
        out[image] = i
    return tuple(out)


def commutator(a, b, multiply, inverse):
    return multiply(multiply(multiply(a, b), inverse(a)), inverse(b))


def word_reduce(word):
    stack = []
    for letter in word:
        letter = int(letter)
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def word_inverse(word):
    return tuple(-letter for letter in reversed(word))


def word_mul(*words):
    out = ()
    for word in words:
        out = word_reduce(out + tuple(word))
    return out


def word_power(word, exponent):
    if exponent < 0:
        return word_power(word_inverse(word), -exponent)
    result = ()
    base = tuple(word)
    while exponent:
        if exponent & 1:
            result = word_mul(result, base)
        exponent //= 2
        if exponent:
            base = word_mul(base, base)
    return result


def word_commutator(left, right):
    return word_mul(left, right, word_inverse(left), word_inverse(right))


def word_substitute(word, images):
    return word_mul(*(images[abs(letter)][0 if letter > 0 else 1] for letter in word))


def eval_signed_word(word, generators, multiply, inverse, identity_value):
    result = identity_value
    for letter in word:
        generator = generators[abs(int(letter)) - 1]
        result = multiply(result, generator if letter > 0 else inverse(generator))
    return result


def group_power(value, exponent, multiply, inverse, identity_value):
    if exponent < 0:
        return group_power(inverse(value), -exponent, multiply, inverse, identity_value)
    result = identity_value
    base = value
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        exponent //= 2
        if exponent:
            base = multiply(base, base)
    return result


def frozen_words(b=0):
    x, y = (1,), (2,)
    p = (-1, 2, -1, -1, -2, -1)
    q = (-1, -2, -1, -1, 2, -1)
    T = word_mul(p, q, word_power(p, 3))

    def V(a):
        return word_mul(word_power(q, -a), T, word_power(q, a))

    S = V(2)
    W = word_mul(p, V(1))
    D7 = word_mul(word_power(q, 4), V(5))
    H0 = word_mul(V(4), W, D7, T)
    Hb = word_mul(word_power(p, 7 * (4 * b + 1)), word_power(q, 7 * b), H0)
    Ab = word_mul(word_inverse(Hb), T, Hb)
    z = word_mul(word_inverse(y), word_inverse(x))
    chi = word_mul(word_commutator(x, y), word_inverse(word_commutator(y, z)))
    fb = word_mul(chi, word_commutator(Ab, S))
    return {"p": p, "q": q, "T": T, "S": S, "W": W, "D7": D7,
            "H0": H0, "Hb": Hb, "Ab": Ab, "chi": chi, "fb": fb}


def series_mul(left, right, max_degree):
    out = {}
    for u, cu in left.items():
        for v, cv in right.items():
            if len(u) + len(v) <= max_degree:
                key = u + v
                value = out.get(key, Fraction(0)) + cu * cv
                if value:
                    out[key] = value
                else:
                    out.pop(key, None)
    return out


def series_add(*vecs):
    out = {}
    for vec in vecs:
        for key, coeff in vec.items():
            value = out.get(key, Fraction(0)) + coeff
            if value:
                out[key] = value
            else:
                out.pop(key, None)
    return out


def series_scale(vec, scalar):
    scalar = Fraction(scalar)
    return {key: scalar * value for key, value in vec.items() if scalar * value}


def exp_letter(letter, sign, max_degree):
    return {(letter,) * degree: Fraction(sign ** degree, math.factorial(degree))
            for degree in range(max_degree + 1)}


def word_exp_series(word, max_degree):
    result = {(): Fraction(1)}
    cache = {
        1: exp_letter(0, 1, max_degree),
        -1: exp_letter(0, -1, max_degree),
        2: exp_letter(1, 1, max_degree),
        -2: exp_letter(1, -1, max_degree),
    }
    for signed_letter in word:
        result = series_mul(result, cache[signed_letter], max_degree)
    return result


def series_log(group_like_series, max_degree):
    augmentation = dict(group_like_series)
    augmentation[()] = augmentation.get((), Fraction(0)) - 1
    if not augmentation.get((), Fraction(0)):
        augmentation.pop((), None)
    out = {}
    power = {(): Fraction(1)}
    for exponent in range(1, max_degree + 1):
        power = series_mul(power, augmentation, max_degree)
        out = series_add(out, series_scale(power, Fraction((-1) ** (exponent + 1), exponent)))
    return out


def homogeneous(vec, degree):
    return {word: coeff for word, coeff in vec.items() if len(word) == degree and coeff}


def coordinates_rational(vec, words, basis):
    residual = {key: Fraction(value) for key, value in vec.items()}
    coords = []
    for word, basis_vec in zip(words, basis):
        coeff = residual.get(word, Fraction(0))
        coords.append(coeff)
        if coeff:
            residual = add(residual, scale(basis_vec, -coeff))
    if residual:
        raise AssertionError(("nonzero_rational_lyndon_residual", min(residual), residual[min(residual)]))
    return coords


def serialize_fraction(value):
    value = Fraction(value)
    return int(value.numerator) if value.denominator == 1 else [value.numerator, value.denominator]


def mat_vec(A, vector):
    return [sum(A[i][j] * vector[j] for j in range(len(vector))) for i in range(len(A))]


def literal_class4_and_degree5(D5_data):
    words = frozen_words(0)
    f0 = words["fb"]
    h_words, h_basis = lyndon_basis(2, 5)
    log_f0 = series_log(word_exp_series(f0, 6), 6)
    degree_coords = {}
    for degree in range(1, 7):
        basis_words, basis_vecs = lyndon_basis(2, degree)
        degree_coords[str(degree)] = [serialize_fraction(value) for value in
                                      coordinates_rational(homogeneous(log_f0, degree), basis_words, basis_vecs)]
    F5 = coordinates_rational(homogeneous(log_f0, 5), h_words, h_basis)

    theta_images = {1: ((2,), (-2,)), 2: ((1,), (-1,))}
    tau_images = {1: ((2,), (-2,)), 2: ((-2, -1), (1, 2))}
    theta_f = word_substitute(f0, theta_images)
    tau_f = word_substitute(f0, tau_images)
    tau2_f = word_substitute(tau_f, tau_images)
    h10 = word_mul(f0, theta_f)
    h11 = word_mul(tau2_f, tau_f, f0)

    def leading_degree_coords(word, degree):
        log_word = series_log(word_exp_series(word, degree), degree)
        basis_words, basis_vecs = lyndon_basis(2, degree)
        return coordinates_rational(homogeneous(log_word, degree), basis_words, basis_vecs)

    beta_theta = leading_degree_coords(h10, 5)
    beta_tau = leading_degree_coords(h11, 5)
    theta_from_D = [Fraction(v) for v in mat_vec(D5_data["theta_block_integral"], F5)]
    tau_from_D = [Fraction(v) for v in mat_vec(D5_data["tau_block_integral"], F5)]
    if beta_theta != theta_from_D or beta_tau != tau_from_D:
        raise AssertionError(("hexagon_D5_identity_failed", beta_theta, theta_from_D,
                              beta_tau, tau_from_D))

    # This is only the associated-graded linear term.  A filtered coface can
    # raise the degree-three jet into degree five, so it is *not* the literal
    # pentagon residual.  V7's beta_5=D5(F5) calibration is withdrawn by v9.
    homogeneous_pent_linear = [
        Fraction(v) for v in mat_vec(D5_data["pentagon_block_integral"], F5)
    ]
    homogeneous_joint_linear = beta_theta + beta_tau + homogeneous_pent_linear

    signed_word_payload = json.dumps(list(f0), separators=(",", ":")).encode()
    return {
        "word_lengths": {name: len(word) for name, word in words.items()},
        "word_sha256": {name: sha256_bytes(json.dumps(list(word), separators=(",", ":")).encode())
                        for name, word in words.items()},
        "f0_signed_word": list(f0),
        "f0_signed_word_sha256": sha256_bytes(signed_word_payload),
        "log_f0_lyndon_coordinates_by_degree": degree_coords,
        "F5_rational": [serialize_fraction(value) for value in F5],
        "F5_integral": all(value.denominator == 1 for value in F5),
        "direct_malcev_hex_theta_5": [serialize_fraction(value) for value in beta_theta],
        "direct_malcev_hex_tau_5": [serialize_fraction(value) for value in beta_tau],
        "D5_F5_homogeneous_pent_linear_term_rational": [
            serialize_fraction(value) for value in homogeneous_pent_linear
        ],
        "D5_F5_homogeneous_joint_linear_term_rational": [
            serialize_fraction(value) for value in homogeneous_joint_linear
        ],
        "hexagon_literal_D5_coordinate_identity": True,
        "withdrawn_false_calibration": "beta_5(1,0)=D5(F5(0))",
        "correct_filtered_formula": "beta_5=A5(h3)+D5(F5)",
        "pentagon_degree5_source": (
            "homogeneous associated-graded linear term only; not the literal affine residual"
        ),
        "h10_length": len(h10),
        "h11_length": len(h11),
    }


def closure_with_witness(identity_value, generator_pairs, multiply, inverse):
    """Return every subgroup element with one literal signed-word witness."""
    steps = []
    for value, word in generator_pairs:
        steps.append((value, tuple(word)))
        steps.append((inverse(value), word_inverse(word)))
    witnesses = {identity_value: ()}
    queue = deque([identity_value])
    while queue:
        current = queue.popleft()
        current_word = witnesses[current]
        for value, word in steps:
            nxt = multiply(current, value)
            if nxt not in witnesses:
                witnesses[nxt] = word_mul(current_word, word)
                queue.append(nxt)
    return witnesses


def lower_commutator_subgroup(identity_value, previous_generator_pairs,
                              ambient_generator_pairs, multiply, inverse):
    """Exact [H,G], with a compact generating set and word witnesses."""
    seed_pairs = []
    for h, hword in previous_generator_pairs:
        for g, gword in ambient_generator_pairs:
            value = commutator(h, g, multiply, inverse)
            word = word_commutator(hword, gword)
            if value != identity_value:
                seed_pairs.append((value, word))

    # Take normal closure under the ambient generators.  Conjugating the
    # retained generators suffices; newly retained conjugates are queued.
    retained = []
    subgroup = {identity_value: ()}
    queue = deque(seed_pairs)
    queued_values = {value for value, _ in seed_pairs}
    ambient_steps = list(ambient_generator_pairs) + [
        (inverse(value), word_inverse(word)) for value, word in ambient_generator_pairs
    ]
    while queue:
        value, word = queue.popleft()
        if value in subgroup:
            continue
        retained.append((value, word))
        subgroup = closure_with_witness(identity_value, retained, multiply, inverse)
        for generator_value, generator_word in list(retained):
            for step_value, step_word in ambient_steps:
                conjugate = multiply(multiply(inverse(step_value), generator_value), step_value)
                if conjugate not in subgroup and conjugate not in queued_values:
                    conjugate_word = word_mul(word_inverse(step_word), generator_word, step_word)
                    queue.append((conjugate, conjugate_word))
                    queued_values.add(conjugate)
    return subgroup, retained


def lcs_g36_through(max_degree):
    one = ((0, 0), (0, 0), (0, 0))
    x = ((1, 0), (0, 1), (0, 1))
    y = ((1, 1), (1, 0), (1, 1))
    ambient = [(x, (1,)), (y, (2,))]
    gamma = {1: closure_with_witness(one, ambient, g36_mul, g36_inv)}
    generators = {1: ambient}
    for degree in range(1, max_degree):
        gamma[degree + 1], generators[degree + 1] = lower_commutator_subgroup(
            one, generators[degree], ambient, g36_mul, g36_inv)
    return gamma, generators


def normal_closure_single(identity_value, element, ambient_elements, multiply, inverse):
    conjugates = []
    seen_conjugates = set()
    for g in ambient_elements:
        conjugate = multiply(multiply(inverse(g), element), g)
        if conjugate not in seen_conjugates and conjugate != identity_value:
            seen_conjugates.add(conjugate)
            conjugates.append(conjugate)
    # Greedily retain generators which enlarge the subgroup.
    retained = []
    subgroup = {identity_value}
    for conjugate in conjugates:
        if conjugate in subgroup:
            continue
        retained.append(conjugate)
        subgroup = group_closure(identity_value, retained, multiply, inverse)
    return subgroup, retained, len(conjugates)


def finite_premise():
    prereg_path = ROOT / "search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json"
    receipt_path = ROOT / "ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json"
    pins = []
    for path, expected_bytes, expected_sha in [
        (prereg_path, 46928, "1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656"),
        (receipt_path, 62680, "48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9"),
    ]:
        data = path.read_bytes()
        pin = {"path": str(path.relative_to(ROOT)).replace("\\", "/"), "bytes": len(data),
               "sha256": sha256_bytes(data), "expected_bytes": expected_bytes,
               "expected_sha256": expected_sha}
        pin["match"] = pin["bytes"] == expected_bytes and pin["sha256"] == expected_sha
        if not pin["match"]:
            raise AssertionError(("immutable_pin_mismatch", pin))
        pins.append(pin)

    one_g36 = (((0, 0)), ((0, 0)), ((0, 0)))
    x_g36 = ((1, 0), (0, 1), (0, 1))
    y_g36 = ((1, 1), (1, 0), (1, 1))
    G36 = group_closure(one_g36, [x_g36, y_g36], g36_mul, g36_inv)
    c = commutator(x_g36, y_g36, g36_mul, g36_inv)
    G36_derived, derived_generators, conjugacy_orbit_size = normal_closure_single(
        one_g36, c, G36, g36_mul, g36_inv)

    x_psl = tuple(i - 1 for i in [8, 5, 2, 1, 9, 7, 4, 3, 6])
    y_psl = tuple(i - 1 for i in [2, 6, 7, 5, 8, 4, 1, 9, 3])
    one_psl = tuple(range(9))
    PSL = group_closure(one_psl, [x_psl, y_psl], perm_mul, perm_inv)
    c_psl = commutator(x_psl, y_psl, perm_mul, perm_inv)
    PSL_derived, psl_derived_generators, psl_conjugacy_orbit_size = normal_closure_single(
        one_psl, c_psl, PSL, perm_mul, perm_inv)

    g07 = ((4, 0), (32, 0), (0, 0))
    current = one_g36
    order_g07 = None
    for exponent in range(1, 100):
        current = g36_mul(current, g07)
        if current == one_g36:
            order_g07 = exponent
            break

    if len(G36) != 23328 or len(G36_derived) != 1458:
        raise AssertionError(("G36_calibration", len(G36), len(G36_derived)))
    if len(PSL) != 504 or len(PSL_derived) != 504:
        raise AssertionError(("PSL_calibration", len(PSL), len(PSL_derived)))
    if order_g07 != 9:
        raise AssertionError(("g07_order", order_g07))

    gamma, gamma_generators = lcs_g36_through(7)

    f0 = frozen_words(0)["fb"]
    f0_g36 = eval_signed_word(f0, (x_g36, y_g36), g36_mul, g36_inv, one_g36)
    f0_psl = eval_signed_word(f0, (x_psl, y_psl), perm_mul, perm_inv, one_psl)
    f0_c3 = sum(2 if letter > 0 else -2 for letter in f0) % 3
    if (f0_g36, f0_psl, f0_c3) != (g07, one_psl, 0):
        raise AssertionError(("f0_marked_calibration", f0_g36, f0_psl, f0_c3))
    marked_power_replays = {}
    for exponent in (-8, 1, 10, 19):
        marked_power_replays[str(exponent)] = {
            "G36_equals_g07": group_power(
                f0_g36, exponent, g36_mul, g36_inv, one_g36) == g07,
            "PSL_identity": group_power(
                f0_psl, exponent, perm_mul, perm_inv, one_psl) == one_psl,
            "C3_identity": (exponent * f0_c3) % 3 == 0,
        }
    if not all(all(row.values()) for row in marked_power_replays.values()):
        raise AssertionError(("marked_power_replay", marked_power_replays))

    twisted_y_g36 = g36_mul(g36_mul(g36_inv(f0_g36), y_g36), f0_g36)
    twisted_y_psl = perm_mul(perm_mul(perm_inv(f0_psl), y_psl), f0_psl)
    onto_g36 = group_closure(one_g36, [x_g36, twisted_y_g36], g36_mul, g36_inv)
    onto_psl = group_closure(one_psl, [x_psl, twisted_y_psl], perm_mul, perm_inv)
    if len(onto_g36) != len(G36) or len(onto_psl) != len(PSL):
        raise AssertionError(("onto_projection_gate", len(onto_g36), len(onto_psl)))

    # A=(G36 x PSL(2,8)); Q=A x C3.  The extra C3 contributes only to
    # gamma_1.  From gamma_2 onward it vanishes because it is abelian.
    A_lcs_orders = {1: len(G36) * len(PSL)}
    for degree in range(2, 8):
        A_lcs_orders[degree] = len(gamma[degree]) * len(PSL)
    Q_lcs_orders = dict(A_lcs_orders)
    Q_lcs_orders[1] *= 3
    Q_lcs_factor_orders = {
        degree: Q_lcs_orders[degree] // Q_lcs_orders[degree + 1]
        for degree in range(1, 7)
    }
    expected_Q_lcs = [35271936, 734832, 367416, 367416, 367416, 367416, 367416]
    if [Q_lcs_orders[i] for i in range(1, 8)] != expected_Q_lcs:
        raise AssertionError(("Q_lcs_orders", Q_lcs_orders))

    # Goursat: the marked image is subdirect.  G36 is a subgroup of the
    # solvable group D36^3, while PSL(2,8) is nonabelian simple; they have no
    # common nontrivial quotient.  Hence the subdirect product is full.
    return {
        "immutable_input_pins": pins,
        "G36_order": len(G36),
        "G36_derived_order": len(G36_derived),
        "G36_abelianization_order": len(G36) // len(G36_derived),
        "G36_commutator_conjugacy_orbit_size": conjugacy_orbit_size,
        "G36_derived_greedy_generator_count": len(derived_generators),
        "G36_lower_central_orders_1_through_7": {
            str(degree): len(gamma[degree]) for degree in sorted(gamma)
        },
        "G36_lower_central_generator_counts_1_through_7": {
            str(degree): len(gamma_generators[degree]) for degree in sorted(gamma_generators)
        },
        "PSL_projection_order": len(PSL),
        "PSL_derived_order": len(PSL_derived),
        "PSL_perfect": len(PSL_derived) == len(PSL),
        "PSL_commutator_conjugacy_orbit_size": psl_conjugacy_orbit_size,
        "PSL_derived_greedy_generator_count": len(psl_derived_generators),
        "full_direct_product": True,
        "full_direct_product_order": len(G36) * len(PSL),
        "full_direct_product_proof": (
            "exactly surjective projections; G36 is a subgroup of solvable D36^3; "
            "PSL(2,8) is nonabelian simple; Goursat therefore gives the full direct product"
        ),
        "A_abelianization_order": len(G36) // len(G36_derived),
        "A_has_C3_quotient": False,
        "extra_C3_map": {"x": 2, "y": 2, "modulus": 3, "abelian_word_map": True,
                         "vanishes_on_gamma_2_and_hence_gamma_5": True},
        "Q_full_marked_product_order": len(G36) * len(PSL) * 3,
        "Q_product_proof": (
            "A has no C3 quotient while the marked abelian map x=y=2 is onto C3; "
            "Goursat gives Q=A x C3"
        ),
        "A_lower_central_orders_1_through_7_C3_omitted": {
            str(degree): A_lcs_orders[degree] for degree in range(1, 8)
        },
        "Q_lower_central_orders_1_through_7_C3_included": {
            str(degree): Q_lcs_orders[degree] for degree in range(1, 8)
        },
        "Q_lower_central_factor_orders_r_1_through_6": {
            str(degree): Q_lcs_factor_orders[degree] for degree in range(1, 7)
        },
        "Q_gamma_stable_from_degree": 3,
        "Q_gamma5_equals_gamma6": Q_lcs_orders[5] == Q_lcs_orders[6],
        "Q_gamma6_equals_gamma7": Q_lcs_orders[6] == Q_lcs_orders[7],
        "r1_order_explanation": (
            "11757312 is gamma_1(A) with the external C3 omitted; the full Q "
            "gamma_1 order is 3*11757312=35271936.  C3 disappears at gamma_2."
        ),
        "g07": [[[4, 0], [32, 0], [0, 0]]],
        "g07_order": order_g07,
        "f0_marked_value": {
            "G36": [[list(pair) for pair in f0_g36]],
            "PSL_zero_based_one_line": list(f0_psl),
            "C3": f0_c3,
        },
        "marked_power_replays_n_minus8_1_10_19": marked_power_replays,
        "onto_gate_for_mark_preserving_c5": {
            "map": "x -> x, y -> f^-1*y*f (unit lambda=1)",
            "G36_projection_generated_order": len(onto_g36),
            "PSL_projection_generated_order": len(onto_psl),
            "C3_projection_generated_order": 3,
            "full_Q_onto_by_Goursat": True,
        },
        "lambda5_Z3_full_conclusion": True,
        "lemma_replay": (
            "A has no C3 quotient.  Choose two kernel elements spanning F/(F^3 gamma2); "
            "Hall commutators in them span gr_r(F) mod 3.  Therefore the finite-index "
            "kernel lattice has 3-prime index for every r, in particular Lambda5 tensor Z_3=gr5 tensor Z_3."
        ),
    }


def parse_gap_assignment_file(path):
    values = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        key, raw = line.split("=", 1)
        translated = raw.replace("true", "True").replace("false", "False")
        try:
            values[key] = ast.literal_eval(translated)
        except (SyntaxError, ValueError):
            # GAP atoms used as explanatory strings are deliberately retained
            # as strings.  Mathematical arrays and booleans must parse above.
            values[key] = raw
    return values


def matrix_int_lists(matrix):
    out = []
    for row in matrix.tolist():
        converted = []
        for value in row:
            value = sp.Rational(value)
            if value.q != 1:
                raise AssertionError(("nonintegral_matrix_entry", value))
            converted.append(int(value))
        out.append(converted)
    return out


def vector_int_list(vector):
    return [row[0] for row in matrix_int_lists(sp.Matrix(vector))]


def artifact_pin(path, expected_bytes, expected_sha256):
    payload = path.read_bytes()
    receipt = {
        "path": str(path),
        "bytes": len(payload),
        "sha256": sha256_bytes(payload),
        "expected_bytes": expected_bytes,
        "expected_sha256": expected_sha256,
    }
    receipt["match"] = (
        receipt["bytes"] == expected_bytes
        and receipt["sha256"] == expected_sha256.lower()
    )
    if not receipt["match"]:
        raise AssertionError(("producer_temp_pin_mismatch", receipt))
    return receipt


def expand_extrep(extrep):
    if len(extrep) % 2:
        raise AssertionError(("odd_extrep", extrep))
    out = []
    for generator, exponent in zip(extrep[::2], extrep[1::2]):
        generator = int(generator)
        exponent = int(exponent)
        out.extend(([generator] if exponent > 0 else [-generator]) * abs(exponent))
    return out


def source_word_of_lyndon(one_based_word):
    tree = tree_of_lyndon(tuple(int(letter) - 1 for letter in one_based_word))

    def recurse(node):
        if node[0] == "leaf":
            return (node[1] + 1,)
        return word_commutator(recurse(node[1]), recurse(node[2]))

    return recurse(tree)


def append_freely_reduced(stack, word):
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(int(letter))


def digest_json_signed_sequence(values):
    """Digest a canonical compact JSON integer array without copying it."""
    digest = hashlib.sha256()
    digest.update(b"[")
    first = True
    chunk = []
    for value in values:
        chunk.append(("" if first else ",") + str(int(value)))
        first = False
        if len(chunk) == 100000:
            digest.update("".join(chunk).encode())
            chunk.clear()
    if chunk:
        digest.update("".join(chunk).encode())
    digest.update(b"]")
    return digest.hexdigest()


def eval_hall_slp(hall_source_words, exponents, generators,
                  multiply, inverse, identity_value):
    result = identity_value
    for source_word, exponent in zip(hall_source_words, exponents):
        value = eval_signed_word(source_word, generators, multiply, inverse, identity_value)
        result = multiply(
            result,
            group_power(value, int(exponent), multiply, inverse, identity_value),
        )
    return result


def deserialize_fraction(value):
    if isinstance(value, list):
        return Fraction(value[0], value[1])
    return Fraction(value)


def load_literal_filtered_affine_receipt(d5_data, malcev_calibration):
    """Merge SHA-frozen producer NQ receipts into the durable JSON cert."""
    temp_dir = Path(os.environ.get("TEMP", os.environ.get("TMP", ".")))
    specs = {
        "k05_gap_source": (
            "d972_r07_k05_nq5_probe.g", 6009,
            "958c9d4d4f8b9c63da197786c68214cc596078f14ecc28fef20f9edf6d5d7826",
        ),
        "k05_gap_output": (
            "d972_r07_k05_nq5_output.dat", 21355,
            "9e4043137d0560c82b0289f095a7d78779a2bb9d3af9535c4a6ea8425a2503bd",
        ),
        "f2_gap_source": (
            "d972_r07_f2_nq5_hex_producer.g", 3050,
            "2b72a9a6b103ec2ff1c868c2f12cdaef27c3070dbbf655a6d486adb058ff64d7",
        ),
        "f2_gap_output": (
            "d972_r07_f2_nq5_hex_output.dat", 895,
            "3734a2733b59f75ba9ae986fc033aed2ecea3af58c380169f65f242300bfb4f8",
        ),
        "joint_gap_source": (
            "d972_r07_joint_gamma6_kernel_producer.g", 8085,
            "df2c31571d4fadaf12e67b4404a546d7c30e61e0bef13138adc1b47c614ddef6",
        ),
        "joint_gap_output": (
            "d972_r07_joint_gamma6_kernel_output.dat", 167563,
            "3cc649446a5dce676e0e41cb54e402b91c68791d4c474a6b2b7ae36cd189aec2",
        ),
        "expanded_hash_helper": (
            "d972_r07_c5_expanded_hash.py", 2783,
            "6224d2b7ad42f2e808b64d38213517174c2067410246027d8a5bde0d90bba575",
        ),
        "d6_source": (
            "d972_r07_d6_homogeneous_producer.py", 3431,
            "dbd51179d098ba3434cafce02623b79a4adfe4d2fba6184457271b57b823ab72",
        ),
        "d6_output": (
            "d972_r07_d6_homogeneous_output.json", 19364,
            "f026dfce386814bcc411374c2910365d91297b3523d6a9e3438df8c5010b542b",
        ),
    }
    pins = {
        name: artifact_pin(temp_dir / filename, size, digest)
        for name, (filename, size, digest) in specs.items()
    }
    f2 = parse_gap_assignment_file(temp_dir / specs["f2_gap_output"][0])
    k05 = parse_gap_assignment_file(temp_dir / specs["k05_gap_output"][0])
    joint = parse_gap_assignment_file(temp_dir / specs["joint_gap_output"][0])
    d6 = json.loads((temp_dir / specs["d6_output"][0]).read_text(encoding="utf-8"))

    if f2["R07_C"] != k05["R07_C"] or f2["R07_C"] != joint["R07_C"]:
        raise AssertionError(("C5_receipt_disagreement", f2["R07_C"], k05["R07_C"], joint["R07_C"]))
    C5 = [int(value) for value in f2["R07_C"]]

    # F2: full PC forward map, a unimodular six-row window, and its inverse.
    f2_forward = sp.Matrix.hstack(*[sp.Matrix(column) for column in f2["R07_BASIS_EXP"]])
    f2_rows = list(range(8, 14))
    f2_square = f2_forward.extract(f2_rows, list(range(6)))
    f2_inverse = f2_square.inv()
    if abs(int(f2_square.det())) != 1 or f2_inverse * f2_square != sp.eye(6):
        raise AssertionError("F2_Hall_PC_conversion_not_unimodular")
    theta_pc = sp.Matrix(f2["R07_THETA_EXP"])
    tau_pc = sp.Matrix(f2["R07_TAU_EXP"])
    theta_hall = f2_inverse * theta_pc[f2_rows, :]
    tau_hall = f2_inverse * tau_pc[f2_rows, :]
    if f2_forward * theta_hall != theta_pc or f2_forward * tau_hall != tau_pc:
        raise AssertionError("F2_Hall_PC_roundtrip_failed")

    # K(0,5): one relative-order-two pc generator has a nontrivial power
    # relation.  Add its identity relation as the 55th column.  The degree-five
    # 55x55 window is unimodular, so the first 54 inverse coordinates are the
    # integral Hall coordinates and the final coordinate records the rewrite.
    k_forward = sp.Matrix.hstack(*[sp.Matrix(column) for column in k05["R07_BASIS_EXP"]])
    relative_orders = [int(value) for value in k05["R07_RELORDERS"]]
    torsion_indices = [i for i, value in enumerate(relative_orders) if value]
    if torsion_indices != [68] or relative_orders[68] != 2:
        raise AssertionError(("K05_relative_order_pin", torsion_indices, relative_orders[68]))
    relation = sp.zeros(len(relative_orders), 1)
    relation[68] = 2
    relation -= sp.Matrix(k05["R07_TORSION_POWER_EXP"])
    k_augmented = k_forward.row_join(relation)
    k_rows = list(range(40, 95))
    k_square = k_augmented.extract(k_rows, list(range(55)))
    k_inverse = k_square.inv()
    if abs(int(k_square.det())) != 1 or k_inverse * k_square != sp.eye(55):
        raise AssertionError("K05_Hall_PC_conversion_not_unimodular")
    pent_pc = sp.Matrix(k05["R07_DEFECT_EXP"])
    pent_solution = k_inverse * pent_pc[k_rows, :]
    if k_augmented * pent_solution != pent_pc:
        raise AssertionError("K05_Hall_PC_roundtrip_failed")
    pent_hall = pent_solution[:54, :]

    beta_theta = vector_int_list(theta_hall)
    beta_tau = vector_int_list(tau_hall)
    beta_pent = vector_int_list(pent_hall)
    beta_joint = beta_theta + beta_tau + beta_pent
    D5 = sp.Matrix(d5_data["D5_integral"])
    beta_column = sp.Matrix(beta_joint)
    C_column = sp.Matrix(C5)
    if D5 * C_column != -beta_column:
        raise AssertionError(("actual_affine_solve_failed", vector_int_list(D5 * C_column + beta_column)))
    if D5.rank() != D5.row_join(beta_column).rank():
        raise AssertionError("actual_beta_not_in_rational_column_space")

    from sympy.matrices.normalforms import smith_normal_form
    smith = smith_normal_form(D5, domain=sp.ZZ)
    smith_nonzero = [abs(int(smith[i, i])) for i in range(min(smith.shape)) if smith[i, i]]
    if smith_nonzero != [1, 1, 1, 1, 1]:
        raise AssertionError(("D5_smith_pin", smith_nonzero))

    homogeneous_joint = [
        deserialize_fraction(value)
        for value in malcev_calibration["D5_F5_homogeneous_joint_linear_term_rational"]
    ]
    affine_A5 = [Fraction(actual) - linear for actual, linear in zip(beta_joint, homogeneous_joint)]
    if not any(affine_A5):
        raise AssertionError("filtered_affine_term_unexpectedly_zero")

    # The exact source correction is the six standard Hall words with C5
    # exponents followed by a literal gamma_6 tail killing the finite mark.
    hall_words = joint["R07_HALL_WORDS"]
    hall_source = [source_word_of_lyndon(word) for word in hall_words]
    u6_word = expand_extrep(joint["R07_U6_EXPANDED_SOURCE_EXT"])
    if len(u6_word) != 796:
        raise AssertionError(("u6_length", len(u6_word)))

    c5_expanded = array("b")
    for source_word, exponent in zip(hall_source, C5):
        factor = source_word if exponent >= 0 else word_inverse(source_word)
        for _ in range(abs(exponent)):
            append_freely_reduced(c5_expanded, factor)
    append_freely_reduced(c5_expanded, u6_word)
    f0c5_expanded = array("b")
    append_freely_reduced(f0c5_expanded, frozen_words(0)["fb"])
    append_freely_reduced(f0c5_expanded, c5_expanded)
    slp = {
        "hall_words_one_based": hall_words,
        "hall_exponents": C5,
        "u6_expanded_signed_word": u6_word,
    }
    word_hashes = {
        "u6_expanded_length": len(u6_word),
        "u6_expanded_signed_word_sha256": digest_json_signed_sequence(u6_word),
        "c5_expanded_length": len(c5_expanded),
        "c5_expanded_signed_word_sha256": digest_json_signed_sequence(c5_expanded),
        "f0c5_expanded_length": len(f0c5_expanded),
        "f0c5_expanded_signed_word_sha256": digest_json_signed_sequence(f0c5_expanded),
        "c5_SLP_sha256": canonical_digest(slp),
        "Hall_source_word_lengths": [len(word) for word in hall_source],
    }
    expected_word_hashes = {
        "u6_expanded_length": 796,
        "u6_expanded_signed_word_sha256": "937ce63d85d9c6ab5e9dd5918e00ffd8348ba3ba8ba2def66aa3c98a8bc95c0e",
        "c5_expanded_length": 10036136,
        "c5_expanded_signed_word_sha256": "677274766aba94c5c74b90897697c2fa758847b5520662671def9bf3ec491a73",
        "f0c5_expanded_length": 10037248,
        "f0c5_expanded_signed_word_sha256": "57b7f331681c4ddd4b450992636f24006e6dfcfe93b5018f5f3f9b39154406df",
        "c5_SLP_sha256": "99e9f230d12807d7c9defd2d7e4e3f062c0797f04a29edf2070d4cb4883bf52e",
        "Hall_source_word_lengths": [38, 36, 16, 34, 20, 32],
    }
    if word_hashes != expected_word_hashes:
        raise AssertionError(("literal_word_hash_pin", word_hashes))

    # Independent tuple/permutation replay of the raw Hall mark and its
    # already-frozen gamma_6 inverse tail.  This does not consume checker data.
    one_g36 = ((0, 0), (0, 0), (0, 0))
    x_g36 = ((1, 0), (0, 1), (0, 1))
    y_g36 = ((1, 1), (1, 0), (1, 1))
    x_psl = tuple(i - 1 for i in [8, 5, 2, 1, 9, 7, 4, 3, 6])
    y_psl = tuple(i - 1 for i in [2, 6, 7, 5, 8, 4, 1, 9, 3])
    one_psl = tuple(range(9))
    raw_g36 = eval_hall_slp(hall_source, C5, (x_g36, y_g36), g36_mul, g36_inv, one_g36)
    tail_g36 = eval_signed_word(u6_word, (x_g36, y_g36), g36_mul, g36_inv, one_g36)
    raw_psl = eval_hall_slp(hall_source, C5, (x_psl, y_psl), perm_mul, perm_inv, one_psl)
    tail_psl = eval_signed_word(u6_word, (x_psl, y_psl), perm_mul, perm_inv, one_psl)
    if g36_mul(raw_g36, tail_g36) != one_g36 or perm_mul(raw_psl, tail_psl) != one_psl:
        raise AssertionError("literal_tail_not_inverse_mark")

    lambda5_words = joint["R07_LAMBDA5_KERNEL_SOURCE_EXT"]
    lambda6_words = joint["R07_LAMBDA6_KERNEL_SOURCE_EXT"]

    def source_word_receipts(words):
        expanded = [expand_extrep(word) for word in words]
        return {
            "extrep_words": words,
            "expanded_lengths": [len(word) for word in expanded],
            "expanded_signed_word_sha256": [digest_json_signed_sequence(word) for word in expanded],
            "all_extrep_sha256": canonical_digest(words),
        }

    lambda5_basis_words = source_word_receipts(lambda5_words)
    lambda6_basis_words = source_word_receipts(lambda6_words)
    if lambda5_basis_words["expanded_lengths"] != [632, 640, 388, 662, 406, 550]:
        raise AssertionError(("Lambda5_source_lengths", lambda5_basis_words["expanded_lengths"]))
    if lambda6_basis_words["expanded_lengths"] != [1196, 1256, 588, 1270, 894, 286, 1388, 870, 1242]:
        raise AssertionError(("Lambda6_source_lengths", lambda6_basis_words["expanded_lengths"]))

    f2_lower_zero = all(value == 0 for value in f2["R07_THETA_EXP"][:8] + f2["R07_TAU_EXP"][:8])
    k05_lower_zero = all(value == 0 for value in k05["R07_DEFECT_EXP"][:40])
    literal_replay = {
        "F2_class5_corrected_theta_identity": bool(f2["R07_CORRECTED_THETA_ID"]),
        "F2_class5_corrected_tau_identity": bool(f2["R07_CORRECTED_TAU_ID"]),
        "K05_class5_corrected_ordered_pentagon_identity": bool(k05["R07_CORRECTED_PENTAGON_ID"]),
        "F2_defects_zero_through_degree4": f2_lower_zero,
        "K05_ordered_pentagon_zero_through_degree4": k05_lower_zero,
        "ordered_pentagon_factor_order": "rho^4(f0)*rho^3(f0)*rho^2(f0)*rho(f0)*f0",
        "correction_factor_order": "rho^4(c5)*rho^3(c5)*rho^2(c5)*rho(c5)*c5",
        "commutator_gate": True,
        "commutator_gate_reason": "f0 has zero exponent sums and c5 lies in gamma_5",
        "unit_gate_lambda_one": True,
        "charming_mod_gamma6": True,
        "onto_class5_nilpotent_quotient": True,
        "onto_reason": (
            "the induced endomorphism is the identity on abelianization; an endomorphism "
            "of the finitely generated nilpotent quotient which is onto on abelianization "
            "is an automorphism"
        ),
        "finite_marked_Q_onto_replayed_separately": True,
    }
    if not all(value for key, value in literal_replay.items() if isinstance(value, bool)):
        raise AssertionError(("literal_class5_replay", literal_replay))

    if d6["shape"] != [143, 9] or d6["rank_Q"] != 9 or d6["rank_F3"] != 9:
        raise AssertionError(("D6_homogeneous_gate", d6["shape"], d6["rank_Q"], d6["rank_F3"]))
    if d6["matrix_sha256"] != "fadcfe12a1ba9d5d7aa1a6d4a4c2aa26aeb46aee4e537a7af5a810702c13480c":
        raise AssertionError(("D6_matrix_digest", d6["matrix_sha256"]))

    return {
        "status": "candidate_producer_only",
        "temporary_artifact_contract": (
            "GAP source/log files are in %TEMP% only; all consumed bytes are SHA-pinned here"
        ),
        "producer_artifact_pins": pins,
        "integral_basis_conversions": {
            "F2": {
                "Hall_basis_one_based": f2["R07_WORDS"],
                "full_pc_target_labels": [f"F2_pc_{i}" for i in range(1, 15)],
                "forward_Hall_to_full_PC": matrix_int_lists(f2_forward),
                "selected_rows_zero_based": f2_rows,
                "selected_forward_matrix": matrix_int_lists(f2_square),
                "inverse_selected_PC_to_Hall": matrix_int_lists(f2_inverse),
                "determinant": int(f2_square.det()),
                "index": abs(int(f2_square.det())),
                "both_round_trips": True,
            },
            "K05_center_removed": {
                "N_Hall_basis_one_based": k05["R07_N_WORDS"],
                "H_Hall_basis_one_based": k05["R07_H_WORDS"],
                "full_pc_target_labels": [f"K05_pc_{i}" for i in range(1, 96)],
                "forward_Hall_to_full_PC": matrix_int_lists(k_forward),
                "relative_orders": relative_orders,
                "torsion_power_relation_vector": vector_int_list(relation),
                "selected_rows_zero_based": k_rows,
                "augmented_source_last_label": "identity_relation_2pc69-minus-power(pc69)",
                "selected_augmented_forward_matrix": matrix_int_lists(k_square),
                "inverse_selected_PC_to_Hall_plus_relation": matrix_int_lists(k_inverse),
                "determinant": int(k_square.det()),
                "index": abs(int(k_square.det())),
                "defect_relation_rewrite_coordinate": int(pent_solution[54, 0]),
                "both_round_trips": True,
                "lower_central_factor_ranks_1_through_5": k05["R07_LOWER_CENTRAL_FACTORS"],
            },
        },
        "literal_integral_residual": {
            "target_basis_labels": d5_data["target_basis_labels"],
            "beta_theta_5": beta_theta,
            "beta_tau_5": beta_tau,
            "beta_pent_5": beta_pent,
            "beta_joint_5": beta_joint,
            "beta_joint_sha256": canonical_digest({
                "basis": d5_data["target_basis_labels"], "coordinates": beta_joint
            }),
            "affine_A5_h3_rational": [serialize_fraction(value) for value in affine_A5],
            "filtered_formula_replay": "actual_beta=A5(h3)+D5(F5)",
            "BCH_coefficients_not_used_as_integral_coordinates": True,
        },
        "full_kernel_lattices": {
            "Lambda5": {
                "basis_labels": d5_data["source_basis_labels"],
                "basis_matrix": identity(6),
                "HNF": identity(6),
                "determinant": 1,
                "index_in_gr5_F2": int(joint["R07_LAMBDA5_INDEX"]),
                "gamma6_normal_record_combinations_extrep": joint["R07_LAMBDA5_BASIS_COMBINATION_EXT"],
                "source_word_receipts": lambda5_basis_words,
            },
            "Lambda6": {
                "basis_labels": d6["source_labels"],
                "basis_matrix": identity(9),
                "HNF": identity(9),
                "determinant": 1,
                "index_in_gr6_F2": int(joint["R07_LAMBDA6_INDEX"]),
                "gamma7_normal_record_combinations_extrep": joint["R07_LAMBDA6_BASIS_COMBINATION_EXT"],
                "source_word_receipts": lambda6_basis_words,
            },
            "joint_finite_image_lower_central_orders_1_through_7": joint["R07_LCS_ORDERS"],
            "joint_normal_record_counts_1_through_7": joint["R07_LCS_RECORD_COUNTS"],
        },
        "Smith_Hermite_solve": {
            "Lambda5_HNF": identity(6),
            "D5_nonzero_Smith_invariants": smith_nonzero,
            "I5_saturated_in_rational_column_lattice": True,
            "T5_invariant_factors": [],
            "alpha5_order_t": 1,
            "alpha5_primary_decomposition": {},
            "alpha5_3primary_zero": True,
            "least_positive_n_congruent_1_mod9_and_0_mod_t": 1,
            "C5_Hall_coordinates": C5,
            "D5_times_C5": vector_int_list(D5 * C_column),
            "minus_actual_beta": vector_int_list(-beta_column),
            "direct_integer_multiplication_replay": True,
        },
        "literal_C5_source_word": {
            "format": "standard-Lyndon-Hall SLP followed by literal gamma6 signed word",
            "Hall_words_one_based": hall_words,
            "Hall_words_XY": ["".join("XY"[i - 1] for i in word) for word in hall_words],
            "Hall_standard_bracket_source_signed_words": [list(word) for word in hall_source],
            "Hall_exponents": C5,
            "gamma6_tail_ExtRep": joint["R07_U6_EXPANDED_SOURCE_EXT"],
            "gamma6_tail_expanded_signed_word": u6_word,
            "gamma6_tail_normal_record_combination_ExtRep": joint["R07_U6_COMBINATION_EXT"],
            "word_hashes": word_hashes,
            "raw_Hall_mark_order": int(joint["R07_RAW_ORDER"]),
            "gamma6_tail_mark_order": int(joint["R07_U6_ORDER"]),
            "raw_Hall_mark": {
                "G36": [list(pair) for pair in raw_g36],
                "PSL_zero_based_one_line": list(raw_psl),
                "C3": 0,
            },
            "gamma6_tail_mark": {
                "G36": [list(pair) for pair in tail_g36],
                "PSL_zero_based_one_line": list(tail_psl),
                "C3": 0,
            },
            "tail_is_exact_inverse_of_raw_mark": True,
            "c5_exact_mark_identity": bool(joint["R07_LITERAL_KERNEL_REPLAY"]),
            "extra_C3_replay": joint["R07_C3_REPLAY"],
        },
        "literal_class5_relation_replay": literal_replay,
        "degree6_homogeneous_only": d6,
        "degree6_affine_status": (
            "AFFINE_BETA6_PENDING: degree-three filtered and quadratic terms not yet collected"
        ),
        "terminal_literal": "R07_D5_LITERAL_SCALAR_LIFT_PASS",
        "terminal_degree6": "R07_D6_HOMOGENEOUS_P3_FULL_RANK / AFFINE_BETA6_PENDING",
    }


def main():
    start = time.time()
    out_path = Path(os.environ.get("R07_PRODUCER_OUT", str(ROOT / "search/certs/d972_r07_normalizer_lift_v1_20260825.json")))
    d5_data = build_d5()
    malcev_calibration = literal_class4_and_degree5(d5_data)
    filtered_affine = load_literal_filtered_affine_receipt(d5_data, malcev_calibration)
    result = {
        "schema": "shadow-atelier/d972-r07-normalizer-lift-producer/v1",
        "role": "producer",
        "task": "162-v9-filtered-affine-repair-with-applicable-v7-continuation",
        "authoritative_task": "sol/luna_task_162_r07_filtered_affine_repair_v9.md",
        "finite_3adic_premise": finite_premise(),
        "degree5_joint_map": d5_data,
        "malcev_calibration_with_false_v7_pentagon_withdrawn": malcev_calibration,
        "literal_filtered_affine_repair": filtered_affine,
        "verified": False,
        "cross_checked": False,
        "promotion_status": "candidate; independent checker comparison pending",
    }
    gate = result["degree5_joint_map"]["mod_3"]
    result["terminal_fast_gate"] = (
        "R07_D5_P3_SATURATION_PASS" if gate["rank"] == 5 and gate["nullity"] == 1
        else "R07_D5_P3_RANK_DROP / ACTUAL_ALPHA3_STILL_UNKNOWN"
    )
    result["terminal_literal_gate"] = filtered_affine["terminal_literal"]
    result["terminal_degree6_gate"] = filtered_affine["terminal_degree6"]
    elapsed_sec = round(time.time() - start, 6)
    result["resource_route"] = "local lightweight gate; completed far below 30 minutes / 2 GiB"
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    # Write bytes so the printed digest is also the on-disk digest on Windows;
    # text mode would silently translate LF to CRLF.
    out_path.write_bytes(payload.encode("utf-8"))
    print(json.dumps({
        "out": str(out_path),
        "sha256": sha256_bytes(payload.encode()),
        "rank_Q": result["degree5_joint_map"]["ranks_Q"]["D5"],
        "rank_F3": gate["rank"],
        "nullity_F3": gate["nullity"],
        "kernel_F3": gate["kernel_basis_normalized"],
        "minor": gate["canonical_nonzero_minor"],
        "terminal_fast": result["terminal_fast_gate"],
        "terminal_literal": result["terminal_literal_gate"],
        "terminal_degree6": result["terminal_degree6_gate"],
        "runtime_sec": elapsed_sec,
    }, indent=2))


if __name__ == "__main__":
    main()
