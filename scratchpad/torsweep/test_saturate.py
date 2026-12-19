#!/usr/bin/env python3
"""p-saturation refinement: given an integer matrix B (r x n, full row rank
r, rows spanning a Q-subspace W) that may be an index>1 sublattice of
Sat(B)=Z^n cap W, refine it (in place, replacing rows) until it IS the
saturation, by finding & dividing out row-dependencies mod each small prime
in turn. Fast because it only ever does mod-p linear algebra on the SMALL
r x n matrix (not the original big map)."""
from math import gcd


def small_primes(bound):
    sieve = [True] * (bound + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(bound ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, bound + 1, i):
                sieve[j] = False
    return [i for i, v in enumerate(sieve) if v]


def row_dependency_mod_p(B, p):
    """B: r x n int matrix. Returns None if rows are independent mod p,
    else a length-r vector (not all 0 mod p) w with sum_i w[i]*B[i] = 0
    (mod p), found via augmented [B|I_r] row reduction over F_p."""
    r = len(B)
    n = len(B[0]) if r else 0
    aug = [[B[i][j] % p for j in range(n)] + [1 if i == k else 0 for k in range(r)]
           for i in range(r)]
    row = 0
    pivot_cols = []
    for col in range(n):
        if row >= r:
            break
        piv = None
        for rr in range(row, r):
            if aug[rr][col] % p != 0:
                piv = rr
                break
        if piv is None:
            continue
        aug[row], aug[piv] = aug[piv], aug[row]
        inv = pow(aug[row][col], p - 2, p)
        aug[row] = [(x * inv) % p for x in aug[row]]
        for rr in range(r):
            if rr != row and aug[rr][col] % p != 0:
                f = aug[rr][col]
                aug[rr] = [(aug[rr][c] - f * aug[row][c]) % p for c in range(n + r)]
        pivot_cols.append(col)
        row += 1
    if row == r:
        return None  # full rank mod p, no dependency
    # a row beyond `row` (index `row` itself, since we broke out early once
    # row==r OR ran out of columns) that is all-zero in the B-part gives the
    # dependency directly in the tracking part.
    for rr in range(row, r):
        if all(aug[rr][c] % p == 0 for c in range(n)):
            combo = [aug[rr][n + k] % p for k in range(r)]
            if any(c != 0 for c in combo):
                return combo
    return None


def saturate(B, max_prime_bound=500, max_rounds=200):
    B = [row[:] for row in B]
    r = len(B)
    n = len(B[0]) if r else 0
    primes = small_primes(max_prime_bound)
    rounds = 0
    for ell in primes:
        while True:
            combo = row_dependency_mod_p(B, ell)
            if combo is None:
                break
            newrow = [sum(combo[i] * B[i][j] for i in range(r)) for j in range(n)]
            assert all(v % ell == 0 for v in newrow), "internal error: combo did not annihilate mod ell"
            newrow = [v // ell for v in newrow]
            piv = next(i for i in range(r) if combo[i] % ell != 0)
            B[piv] = newrow
            rounds += 1
            if rounds > max_rounds:
                raise RuntimeError("saturate: too many rounds, suspect a bug or a very large prime power index")
    return B, rounds


if __name__ == "__main__":
    import sys
    sys.path.insert(0, '.')
    from test_kernel_algo import det_bareiss

    # the k=6 example with a known gcd-3 defect
    B = [[0, 3, -6, -6, -4, 5, 3, 0, 0],
         [0, 0, 1, 0, 0, 0, 0, 1, 0],
         [3, 0, 0, -12, -8, 10, 0, 0, 3]]
    Bsat, rounds = saturate(B)
    print("saturated B:", Bsat, "rounds:", rounds)
    # this should now match the known-correct saturated basis:
    # [0, 3, -6, -6, -4, 5, 3, 0, 0]
    # [0, 0, 1, 0, 0, 0, 0, 1, 0]
    # [1, -2, 2, 0, 0, 0, -2, -2, 1]   <-- row3 should reduce to this (up to Z-combo)
    import itertools, math
    best = 0
    for cols in itertools.combinations(range(9), 3):
        sub = [[Bsat[i][c] for c in cols] for i in range(3)]
        d = det_bareiss(sub)
        if d != 0:
            best = math.gcd(best, abs(d))
    print("gcd of ALL minors after saturation (expect 1):", best)
