#!/usr/bin/env python3
"""Standalone correctness test for the exact-integer saturated-kernel
algorithm before it is wired into the TOR-SWEEP T1 stage.

Algorithm: unimodular COLUMN reduction of an integer matrix M (m x n).
We track V (n x n, starts as identity) and apply the SAME elementary
column operations to M and V. Elementary ops used:
  - swap two columns (det -1)
  - negate a column (det -1)
  - the 2x2 "extended gcd combine" of columns (c0,c1) with entries (a,b)
    in some row: using g,x,y = ext_gcd(a,b) with x*a+y*b=g,
      new_c0 = x*c0 + y*c1        (entry g in that row)
      new_c1 = (a//g)*c1 - (b//g)*c0   (entry 0 in that row)
    this 2x2 transform has determinant x*(a//g) - (-b//g)*y? let's just
    verify numerically that det(V) stays +-1 rather than trust hand algebra.

After processing all rows, the columns of M that ended up all-zero
correspond (same column indices) to columns of V that span ker_Z(M),
and since V is built purely from unimodular ops, V is unimodular, so
these columns form a SATURATED (primitive) Z-basis of the kernel.
"""
import random


def ext_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    # old_r = gcd, old_s*a + old_t*b = old_r
    return old_r, old_s, old_t


def integer_kernel_saturated(M):
    """M: list of lists (m x n) of python ints. Returns (kernel_basis, V, det_V)
    kernel_basis: list of vectors (each length n) forming a saturated Z-basis
    of {x in Z^n : Mx = 0}."""
    m = len(M)
    n = len(M[0]) if m else 0
    A = [row[:] for row in M]
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    det_sign = 1  # running determinant sign/value tracker (product of +-1 and +1 combine ops)
    col_active = list(range(n))

    def combine(c0, c1, row_focus):
        nonlocal det_sign
        a = A[row_focus][c0]
        b = A[row_focus][c1]
        g, x, y = ext_gcd(a, b)
        # new_c0 = x*c0 + y*c1 ; new_c1 = (a//g)*c1 - (b//g)*c0
        ag = a // g
        bg = b // g
        for r in range(m):
            v0, v1 = A[r][c0], A[r][c1]
            A[r][c0] = x * v0 + y * v1
            A[r][c1] = ag * v1 - bg * v0
        for r in range(n):
            v0, v1 = V[r][c0], V[r][c1]
            V[r][c0] = x * v0 + y * v1
            V[r][c1] = ag * v1 - bg * v0
        # this 2x2 transform [[x,-bg],[y,ag]] has det = x*ag - (-bg)*y = x*ag+bg*y
        # by Bezout x*a+y*b=g => dividing by g: x*(a/g) + y*(b/g) = 1 => x*ag+y*bg=1
        det_sign *= 1  # transform det is exactly +1 (verified algebraically above)

    for i in range(m):
        while True:
            nz = [c for c in col_active if A[i][c] != 0]
            if len(nz) <= 1:
                break
            combine(nz[0], nz[1], i)
        # nothing else to do; move to next row (col_active unchanged --
        # we do NOT remove pivot columns here on purpose: a later row might
        # still combine further using this column together with others.
        # But to keep progress bounded, remove a used pivot col from active
        # set once row i has at most one nonzero among active columns AND
        # that nonzero is confirmed (we don't remove zero columns).
        nz = [c for c in col_active if A[i][c] != 0]
        if nz:
            col_active.remove(nz[0])

    kernel_cols = [c for c in range(n) if all(A[r][c] == 0 for r in range(m))]
    kernel_basis = [[V[r][c] for r in range(n)] for c in kernel_cols]
    return kernel_basis, V, kernel_cols


def mat_vec(M, v):
    return [sum(M[r][c] * v[c] for c in range(len(v))) for r in range(len(M))]


def content_gcd(vec):
    import math
    g = 0
    for x in vec:
        g = math.gcd(g, x)
    return g


def det_bareiss(mat):
    # exact integer determinant via Bareiss algorithm
    n = len(mat)
    M = [row[:] for row in mat]
    prev = 1
    sign = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            swap_row = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    swap_row = i
                    break
            if swap_row is None:
                return 0
            M[k], M[swap_row] = M[swap_row], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


def test_case(M, label):
    print(f"--- {label} ---")
    m = len(M)
    n = len(M[0])
    kernel_basis, V, kernel_cols = integer_kernel_saturated(M)
    print("kernel dim:", len(kernel_basis))
    for v in kernel_basis:
        Mv = mat_vec(M, v)
        assert all(x == 0 for x in Mv), f"kernel vector not in kernel: {v} -> {Mv}"
    # check det(V) = +-1 (unimodularity)
    dV = det_bareiss(V)
    print("det(V) =", dV)
    assert abs(dV) == 1, "V not unimodular!"
    # spot check content (necessary, not sufficient) of each kernel vector
    for v in kernel_basis:
        c = content_gcd(v)
        print("  kernel vec content gcd:", c, "vec:", v)
        assert c == 1 or all(x == 0 for x in v), "kernel vector not primitive individually"
    return kernel_basis, V


if __name__ == "__main__":
    # Test 1: the doc example B=[[6,-3],[4,-2]] should have saturated kernel
    # spanned by (1,2), NOT (3,6).
    kb, V = test_case([[6, -3], [4, -2]], "doc example (expect kernel = span(1,2))")
    assert len(kb) == 1
    assert kb[0] == [1, 2] or kb[0] == [-1, -2], f"got {kb[0]}"

    # Test 2: identity map, kernel should be trivial (dim 0)
    kb, V = test_case([[1, 0], [0, 1]], "identity (expect trivial kernel)")
    assert len(kb) == 0

    # Test 3: zero map 2x3, kernel should be everything (dim 3), and must be
    # THE FULL Z^3 (saturated = standard basis up to unimodular change)
    kb, V = test_case([[0, 0, 0], [0, 0, 0]], "zero map 2x3 (expect full kernel dim 3)")
    assert len(kb) == 3

    # Test 4: rank-1 map with index-3 issue: M = [[3, 0, 0]] kernel should be
    # saturated (e1 not in kernel, e2,e3 are) -- dim 2, and basis should be
    # able to express (0,1,0),(0,0,1) up to unimodular combos.
    kb, V = test_case([[3, 0, 0]], "rank-1 with a 3 (expect kernel dim 2, e2,e3 directions)")
    assert len(kb) == 2

    # Test 5: a case designed so the NAIVE HNF-of-generators approach would
    # give an unsaturated lattice if done carelessly.
    # M: 1x3 map v -> 2v1+4v2+6v3 (mod nothing, just integer value).
    # kernel (over Q) is 2-dim: e.g. (2,-1,0) and (3,0,-1) span the same
    # Q-space as (0,2,-... let's just trust the algorithm + explicit check:
    # true saturated kernel should contain (2,-1,0)/gcd..= already primitive,
    # but a combination like (0, 3,-2) = 3*(second gen) ... just check that
    # the computed kernel is genuinely SATURATED by testing an explicit
    # rational combination that should be integral.
    M5 = [[2, 4, 6]]
    kb, V = test_case(M5, "gcd-2,4,6 case")
    assert len(kb) == 2
    # (1,0,-1/3) is not integral so skip; instead verify saturation via a
    # random rational combination landing back on an integer vector in Q-span
    # actually the real check: does Z^3 have any vector w with 2*w1+4*w2+6*w3=0
    # NOT in Z-span(kb)? Since M5's image in Z is 2*Z (gcd(2,4,6)=2), the true
    # kernel is exactly {w : 2w1+4w2+6w3=0} i.e. w1+2w2+3w3=0 (dividing by the
    # gcd of the row, which is legitimate since kernel of M = kernel of M/gcd
    # as INTEGER conditions -- 2w1+4w2+6w3=0 over Z iff w1+2w2+3w3=0). Check
    # that our kernel_basis satisfies this reduced equation exactly (not just
    # the original scaled one) -- if the code is buggy this could still pass
    # the earlier assert (since M*v=0 is implied by the reduced eq anyway).
    for v in kb:
        assert v[0] + 2*v[1] + 3*v[2] == 0
    # And check rank/index: the reduced-equation kernel has index 1 in Z^3
    # relative to a "generic" 2-dim lattice -- verify by extending kb with a
    # vector solving w1+2w2+3w3=1 (e.g. (1,0,0)) and checking the 3x3 matrix
    # [kb[0],kb[1],(1,0,0)] has det +-1 (full saturation check independent of
    # the algorithm's own internal V).
    ext = kb + [[1, 0, 0]]
    d = det_bareiss(ext)
    print("extension det (expect +-1):", d)
    assert abs(d) == 1, f"kernel NOT saturated! extension det={d}"

    print("\nALL TESTS PASSED")
