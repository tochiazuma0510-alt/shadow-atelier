#!/usr/bin/env python3
"""Pure-python (no numpy object arrays) HNF-with-size-reduction kernel
algorithm -- testing whether avoiding numpy's per-element object dispatch
overhead materially speeds things up versus test_kernel_algo3.py."""
import time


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


def integer_kernel_saturated_hnf_py(M):
    m = len(M)
    n = len(M[0]) if m else 0
    # A: n rows (transpose of M), each row length m
    A = [[M[j][i] for j in range(m)] for i in range(n)]
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    active = list(range(n))

    for col in range(m):
        nz = [r for r in active if A[r][col] != 0]
        while len(nz) > 1:
            r0, r1 = nz[0], nz[1]
            a, b = A[r0][col], A[r1][col]
            g, x, y = ext_gcd(a, b)
            ag, bg = a // g, b // g
            Ar0, Ar1 = A[r0], A[r1]
            A[r0] = [x * Ar0[k] + y * Ar1[k] for k in range(m)]
            A[r1] = [ag * Ar1[k] - bg * Ar0[k] for k in range(m)]
            Vr0, Vr1 = V[r0], V[r1]
            V[r0] = [x * Vr0[k] + y * Vr1[k] for k in range(n)]
            V[r1] = [ag * Vr1[k] - bg * Vr0[k] for k in range(n)]
            nz = [r for r in active if A[r][col] != 0]
        if not nz:
            continue
        piv = nz[0]
        pivval = A[piv][col]
        Apiv, Vpiv = A[piv], V[piv]
        for r in active:
            if r == piv:
                continue
            e = A[r][col]
            if e == 0:
                continue
            qf = e // pivval
            if qf != 0:
                Ar, Vr = A[r], V[r]
                A[r] = [Ar[k] - qf * Apiv[k] for k in range(m)]
                V[r] = [Vr[k] - qf * Vpiv[k] for k in range(n)]
        active.remove(piv)

    kernel_basis = [V[r][:] for r in active]
    return kernel_basis, active


if __name__ == "__main__":
    import sys
    sys.path.insert(0, '.')
    from test_kernel_algo import mat_vec, det_bareiss
    import random

    kb, active = integer_kernel_saturated_hnf_py([[6, -3], [4, -2]])
    assert len(kb) == 1 and (kb[0] == [1, 2] or kb[0] == [-1, -2])
    print("doc example OK")

    random.seed(7)
    m, n = 372, 186
    # realistic entry magnitude (matches measured max_abs theta/tau ~3000)
    M = [[random.randint(-3000, 3000) for _ in range(n)] for _ in range(m)]
    t0 = time.time()
    kb, active = integer_kernel_saturated_hnf_py(M)
    t1 = time.time()
    print(f"random 372x186 (entries~3000): kernel dim {len(kb)} time {t1-t0:.2f}s")
    for v in kb[:2]:
        assert all(x == 0 for x in mat_vec(M, v))
    print("ALL OK")
