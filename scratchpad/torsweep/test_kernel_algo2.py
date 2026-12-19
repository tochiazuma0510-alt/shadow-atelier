#!/usr/bin/env python3
"""Vectorized (numpy dtype=object) version of the exact-integer saturated
kernel algorithm -- same math as test_kernel_algo.py, but column updates use
numpy fancy-indexing instead of Python-level per-row loops."""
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


def integer_kernel_saturated_np(M):
    """M: list of lists of python ints (m x n). Returns (kernel_basis, V, kernel_cols)."""
    A = np.array(M, dtype=object)
    m, n = A.shape
    V = np.zeros((n, n), dtype=object)
    for i in range(n):
        V[i, i] = 1
    col_active = list(range(n))

    def combine(c0, c1, row_focus):
        a = A[row_focus, c0]
        b = A[row_focus, c1]
        g, x, y = ext_gcd(int(a), int(b))
        ag = a // g
        bg = b // g
        Ac0 = A[:, c0].copy()
        Ac1 = A[:, c1].copy()
        A[:, c0] = x * Ac0 + y * Ac1
        A[:, c1] = ag * Ac1 - bg * Ac0
        Vc0 = V[:, c0].copy()
        Vc1 = V[:, c1].copy()
        V[:, c0] = x * Vc0 + y * Vc1
        V[:, c1] = ag * Vc1 - bg * Vc0

    for i in range(m):
        while True:
            row_active = A[i, col_active]
            nz_local = [j for j, v in enumerate(row_active) if v != 0]
            if len(nz_local) <= 1:
                break
            c0 = col_active[nz_local[0]]
            c1 = col_active[nz_local[1]]
            combine(c0, c1, i)
        row_active = A[i, col_active]
        nz_local = [j for j, v in enumerate(row_active) if v != 0]
        if nz_local:
            col_active.pop(nz_local[0])

    kernel_cols = [c for c in range(n) if np.all(A[:, c] == 0)]
    kernel_basis = [[int(V[r, c]) for r in range(n)] for c in kernel_cols]
    return kernel_basis, V, kernel_cols


if __name__ == "__main__":
    import time
    import random
    import sys
    sys.path.insert(0, '.')
    from test_kernel_algo import det_bareiss, mat_vec

    random.seed(42)
    m, n = 372, 186
    M = [[random.randint(-5, 5) for _ in range(n)] for _ in range(m)]
    t0 = time.time()
    kb, V, kcols = integer_kernel_saturated_np(M)
    t1 = time.time()
    print('kernel dim', len(kb), 'time', t1 - t0)
    for v in kb:
        assert all(x == 0 for x in mat_vec(M, v))
    print('verified zero')
