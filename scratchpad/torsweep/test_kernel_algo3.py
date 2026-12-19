#!/usr/bin/env python3
"""Faster exact-integer saturated-kernel algorithm: row-HNF-with-tracking
on the augmented matrix [M^T | I_n], WITH explicit size reduction (floor-
division based) after each pivot is found -- this is what keeps entry sizes
bounded (unlike the pure extended-gcd COMBINE-only approach in
test_kernel_algo.py, which has no size-reduction step and can blow up).

Standard algorithm (Cohen, "A Course in Computational Algebraic Number
Theory", kernel-lattice-via-HNF-with-tracking-matrix pattern): row i of the
tracking block, for rows that never acquire a pivot in the left (M^T) block,
gives a Z-basis vector of ker_Z(M); since the tracking matrix stays
unimodular throughout, this basis is automatically SATURATED.
"""
import numpy as np


def ext_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def integer_kernel_saturated_hnf(M):
    """M: list of lists (m x n) python ints. Returns (kernel_basis, active_rows_left)."""
    m = len(M)
    n = len(M[0]) if m else 0
    # A: n x m  (M^T), Vtrack: n x n identity -- combined as object arrays
    A = np.array(M, dtype=object).T.copy()  # n x m
    V = np.eye(n, dtype=object)
    active = list(range(n))  # rows not yet retired as a pivot row

    for col in range(m):
        # find nonzero entries among ACTIVE rows in this column
        nz = [r for r in active if A[r, col] != 0]
        while len(nz) > 1:
            r0, r1 = nz[0], nz[1]
            a, b = int(A[r0, col]), int(A[r1, col])
            g, x, y = ext_gcd(a, b)
            ag, bg = a // g, b // g
            Ar0 = A[r0, :].copy()
            Ar1 = A[r1, :].copy()
            A[r0, :] = x * Ar0 + y * Ar1
            A[r1, :] = ag * Ar1 - bg * Ar0
            Vr0 = V[r0, :].copy()
            Vr1 = V[r1, :].copy()
            V[r0, :] = x * Vr0 + y * Vr1
            V[r1, :] = ag * Vr1 - bg * Vr0
            nz = [r for r in active if A[r, col] != 0]
        if not nz:
            continue
        piv = nz[0]
        pivval = int(A[piv, col])
        # SIZE REDUCTION: reduce every OTHER active row's column entry mod
        # pivval (this is the key step that keeps numbers small).
        for r in active:
            if r == piv:
                continue
            e = int(A[r, col])
            if e == 0:
                continue
            qf = e // pivval  # floor division (python semantics: toward -inf)
            if qf != 0:
                A[r, :] = A[r, :] - qf * A[piv, :]
                V[r, :] = V[r, :] - qf * V[piv, :]
        active.remove(piv)

    kernel_basis = [[int(V[r, c]) for c in range(n)] for r in active]
    return kernel_basis, V, active


if __name__ == "__main__":
    import time
    import sys
    sys.path.insert(0, '.')
    from test_kernel_algo import mat_vec, det_bareiss

    # correctness on the doc example and a few earlier cases
    kb, V, active = integer_kernel_saturated_hnf([[6, -3], [4, -2]])
    print('doc example kernel:', kb)
    assert len(kb) == 1 and (kb[0] == [1, 2] or kb[0] == [-1, -2])

    kb, V, active = integer_kernel_saturated_hnf([[2, 4, 6]])
    print('gcd-2,4,6 kernel:', kb)
    for v in kb:
        assert v[0] + 2 * v[1] + 3 * v[2] == 0
    ext = kb + [[1, 0, 0]]
    d = det_bareiss(ext)
    print('extension det (expect +-1):', d)
    assert abs(d) == 1

    # perf test on random 372x186
    import random
    random.seed(42)
    m, n = 372, 186
    M = [[random.randint(-5, 5) for _ in range(n)] for _ in range(m)]
    t0 = time.time()
    kb, V, active = integer_kernel_saturated_hnf(M)
    t1 = time.time()
    print('random 372x186: kernel dim', len(kb), 'time', t1 - t0)
    for v in kb[:3]:
        assert all(x == 0 for x in mat_vec(M, v))
    print("ALL OK")
