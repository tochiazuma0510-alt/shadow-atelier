#!/usr/bin/env python3
# pilot2_r1_elastic_v1.py -- mathematician's independent re-derivation of the
# corrected S3-symmetry procedure for PILOT-2 spec v1.1 (R-1 replacement).
#
# Method (derived by hand from Reidemeister-Schreier on the elastic inclusions
#   Delta(9,9,9) = ker( Delta(3,3,9) -> C3 )   [index 3]
#   Delta(9,9,9) = ker( Delta(2,9,18) -> C2 )  [index 2] ):
#
#   order 3: g in S9 is the UNIQUE solution of x^g=y, y^g=z, z^g=x ; g^3=1 automatic.
#            pi(u) = g^{-1}, pi(v) = g*x^{-1}, pi(w) = x  is the degree-9 permutation
#            representation of Delta(3,3,9) whose restriction to Delta(9,9,9) is rho.
#            F3 = #Fix(pi(u)) + #Fix(pi(v)) = number of fixed points of h_mu on X.
#   order 2: S in S9 is the UNIQUE solution of x^S=y, y^S=x ; S^2=1 automatic.
#            F_tau = #Fix(S) + 1  (the +1 is the unique point over the FIXED branch
#            point, totally ramified because the third generator is a 9-cycle).
#
# All arithmetic is exact integer permutation algebra.  No GAP, no spec code.

from itertools import permutations

# ---- permutation utilities: left-to-right convention, i^(a*b) = (i^a)^b -------
N = 9
ID = tuple(range(1, N + 1))


def mul(a, b):                       # (a*b)[i] = b[a[i]]
    return tuple(b[a[i] - 1] for i in range(N))


def inv(a):
    r = [0] * N
    for i in range(N):
        r[a[i] - 1] = i + 1
    return tuple(r)


def conj(a, g):                      # a^g = g^{-1} a g
    return mul(mul(inv(g), a), g)


def order(a):
    k, c = 1, a
    while c != ID:
        c = mul(c, a)
        k += 1
    return k


def ctype(a):
    seen, out = set(), []
    for i in range(1, N + 1):
        if i in seen:
            continue
        c, j = 0, i
        while j not in seen:
            seen.add(j)
            j = a[j - 1]
            c += 1
        out.append(c)
    return tuple(sorted(out, reverse=True))


def nfix(a):
    return sum(1 for i in range(1, N + 1) if a[i - 1] == i)


def group_closure(gens):
    S, frontier = {ID}, [ID]
    while frontier:
        nf = []
        for e in frontier:
            for g in gens:
                p = mul(e, g)
                if p not in S:
                    S.add(p)
                    nf.append(p)
        frontier = nf
    return S


ALL = [tuple(p) for p in permutations(range(1, N + 1))]

# ---- the 6 passport members (stored form lam3*lam2*lam1 = id) -----------------
STORED = [
    [(8,3,7,1,6,2,4,9,5), (5,3,6,2,8,7,1,9,4), (9,3,4,6,8,1,2,7,5)],
    [(8,3,7,1,6,2,4,9,5), (3,4,8,9,2,1,5,7,6), (2,9,5,8,4,7,1,6,3)],
    [(8,3,7,1,6,2,4,9,5), (9,3,4,6,8,1,2,7,5), (3,4,7,8,1,9,2,6,5)],
    [(8,3,7,1,6,2,4,9,5), (3,5,6,9,1,4,8,2,7), (6,3,8,9,4,2,1,5,7)],
    [(8,3,7,1,6,2,4,9,5), (5,3,7,8,4,1,9,2,6), (5,9,8,3,7,1,2,6,4)],
    [(8,3,7,1,6,2,4,9,5), (2,3,7,9,8,4,5,6,1), (6,8,1,3,4,7,2,9,5)],
]

print("=== PILOT-2 R-1 replacement: independent re-derivation (mathematician) ===")
print("convention: left-to-right, i^(a*b) = (i^a)^b ; a^g = g^-1 a g\n")

for idx, st in enumerate(STORED, start=1):
    x, y, z = st[2], st[1], st[0]          # workshop order: xyz = id
    assert mul(mul(x, y), z) == ID, f"member {idx}: xyz != id"
    assert order(x) == order(y) == order(z) == 9
    G = group_closure([x, y])
    cen = [c for c in ALL if all(conj(t, c) == t for t in (x, y))]
    # --- order 3 ---
    g3 = [c for c in ALL if conj(x, c) == y and conj(y, c) == z and conj(z, c) == x]
    line = f"member {idx}: |G|={len(G)} C_S9(G)={len(cen)} | order3 solutions: {len(g3)}"
    if g3:
        g = g3[0]
        pu, pv, pw = inv(g), mul(g, inv(x)), x
        assert order(pu) in (1, 3) and order(pv) in (1, 3) and order(pw) == 9
        assert mul(mul(pu, pv), pw) == ID, "pi(u)pi(v)pi(w) != id"
        assert len(group_closure([pu, pv])) % len(G) == 0
        F3 = nfix(pu) + nfix(pv)
        # RH:  2g_X-2 = 3*(2g_Y-2) + 2*F3  with g_X = 4
        gY = ((6 - 2 * F3) // 3 + 2) / 2
        line += (f" g={ctype(g)} ord={order(g)} inG={g in G}"
                 f" | pi(u){ctype(pu)} fix{nfix(pu)} pi(v){ctype(pv)} fix{nfix(pv)}"
                 f" F3={F3} g(X/C3)={gY}")
    else:
        line += "  -> NO order-3 automorphism"
    print(line)
    # --- order 2: three transpositions ---
    for nm, (a, b, c) in (("x<->y", (x, y, z)), ("x<->z", (x, z, y)), ("y<->z", (y, z, x))):
        sols = [s for s in ALL if conj(a, s) == b and conj(b, s) == a]
        if sols:
            S = sols[0]
            assert mul(S, S) == ID, "S^2 != id"
            Ft = nfix(S) + 1
            gY2 = ((6 - Ft) // 2 + 2) / 2
            print(f"    {nm}: n_sol={len(sols)} S={ctype(S)} Fix(S)={nfix(S)}"
                  f" F_tau={Ft} g(X/C2)={gY2} inG={S in G}")
        else:
            print(f"    {nm}: n_sol=0  (no involution)")

# ---- the v1 error: `Relabel` conjugators are not invariants -------------------
print("\n=== v1's Relabel-conjugator procedure: counterexample (member #2) ===")
st = STORED[1]
x, y, z = st[2], st[1], st[0]
G = group_closure([x, y])
base = (x, y, z)
for rho in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
    t1, t2 = base[rho[0]], base[rho[1]]
    t3 = inv(mul(t1, t2))
    cs = [c for c in ALL if tuple(conj(base[j], c) for j in range(3)) == (t1, t2, t3)]
    if cs:
        print(f"  Relabel{rho}: n_conj={len(cs)} order={order(cs[0])} ctype={ctype(cs[0])}"
              f" inG={cs[0] in G}")
    else:
        print(f"  Relabel{rho}: n_conj=0")
print("  -> transposition-type relabels give order-9 conjugators, which are")
print("     geometrically impossible: h_tau^2 in Aut(phi) = C_S9(G) = 1.")
