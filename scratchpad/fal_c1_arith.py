#!/usr/bin/env python3
"""FALSIFIER attacks A3 (c0) and A6 (p=19) -- third, independent implementations.

A6 deliberately avoids BOTH implementations used by connect_s0_struct_v1.py
(hand-rolled distinct-degree factorisation; sympy factor_list).  Instead:
  * squarefreeness  <- Sylvester resultant determinant mod p (pure linear algebra)
  * number of irreducible factors r <- dim ker(Frobenius matrix - I)  (Berlekamp)
  * root counts in F_p, F_{p^2}, F_{p^3} <- brute force over explicitly built fields
These three pin the degree pattern without any polynomial-gcd / DDF code.
"""
import json
from fractions import Fraction

R = "C:/Users/81905/Desktop/shadow-atelier/"
b5 = json.load(open(R+'search/certs/pilot2_ben5_L7_v1_20260829.json', encoding='utf-8'))
b6 = json.load(open(R+'search/certs/pilot2_ben6_final_v1_20260829.json', encoding='utf-8'))

print("=========== A3.  c0 from the ben5 exact values ===========")
ph = b5['part_phi']
print("phi form      :", ph['form'])
print("k             :", ph['k'])
print("B_printed     :", ph['B_printed'])
print("B_monomials   :", ph['B_monomials'])
print("B_coeffs      :", ph['B_coeffs'])
print("points        :", {k: v for k, v in ph['points'].items()})
print("divisors      :", ph['divisors'])
dp = b5['part_divisor_proof']
print("X4 section    :", dp['hyperplane_X4_section'], "  R =", dp['R'], " ord_R X4 =", dp['ord_R_X4'])
print("gates_exact   :", json.dumps(ph['gates_exact']))
print("A matrix      :", b5['part_exact_model']['A']['matrix'])
print("A^3 = I       :", b5['part_exact_model']['A']['A_cubed_is_I'])

P0 = ph['points']['P_0']
# B(P_0): evaluate the printed cubic at P_0
mons, cfs = ph['B_monomials'], ph['B_coeffs']
def evalmon(mon, pt):
    v = Fraction(1)
    for ch in str(mon).replace('X', ' X').split():
        pass
    return None
# structured evaluation: monomials are given as index tuples or strings -- print raw then do it by hand-free parse
print("\nmonomial encoding sample:", mons[:3], type(mons[0]).__name__)
def mon_value(mon, pt):
    """mon is either a list of 1-based variable indices or a string like 'X1X1X1'."""
    if isinstance(mon, (list, tuple)):
        idx = list(mon)
    else:
        s = str(mon); idx = [int(c) for c in s if c.isdigit()]
    v = Fraction(1)
    for i in idx: v *= Fraction(pt[i-1])
    return v
BP0 = sum(Fraction(c) * mon_value(m, P0) for c, m in zip(cfs, mons))
print("P_0 =", P0, "   B(P_0) =", BP0, "   (spec claims 256)")
X1P0 = Fraction(P0[0])
print("X1(P_0) =", X1P0, "  => (B/X1^3)(P_0) =", BP0 / X1P0**3)
kk = Fraction(str(ph['k']))
lead = kk / (BP0 / X1P0**3)
print("k / (B/X1^3)(P_0) =", lead, "  (spec: -3456/256 = -27/2)")

def cubefree_class(fr):
    """class of a nonzero rational in Q^*/(Q^*)^3, as a sorted prime->exp(0,1,2) dict."""
    n, d = fr.numerator, fr.denominator
    sgn = -1 if n < 0 else 1
    n = abs(n); cls = {}
    for m, s in ((n, 1), (d, -1)):
        p = 2
        while p * p <= m:
            while m % p == 0:
                cls[p] = (cls.get(p, 0) + s) % 3; m //= p
            p += 1
        if m > 1: cls[m] = (cls.get(m, 0) + s) % 3
    return {p: e for p, e in sorted(cls.items()) if e}, sgn
print("class of  k/(B/X1^3)(P_0)  in Q*/(Q*)^3 :", cubefree_class(lead), " (sign is a cube, irrelevant)")
print("  -> c0 = lead * gamma3^3, gamma3 in Q*, so [c0]_3 = the above")
print("  [2^2] =", cubefree_class(Fraction(4)), "   [1/2] =", cubefree_class(Fraction(1, 2)))
print("  MATCH [c0]_3 == [2]^2 :", cubefree_class(lead)[0] == cubefree_class(Fraction(4))[0])
u0 = Fraction(-1423828125, 256)
print("\nu0 = uS4 =", u0, " = -3^6*5^9/2^8 :", u0 == Fraction(-(3**6) * 5**9, 2**8))
print("  [u0]_3 =", cubefree_class(u0), "  [2] =", cubefree_class(Fraction(2)))
udih = Fraction(1, 2**7)
print("u_dih = 2^-7 : [u_dih]_3 =", cubefree_class(udih), " == [2^2] :",
      cubefree_class(udih)[0] == cubefree_class(Fraction(4))[0])
print("u_dih = -2^-7: [.]_3      =", cubefree_class(-udih))

print("\n--- ord_P0 : consistency of the whole chain ---")
print("ord_P0(X4/X1) = 3 (from '3 P_0 + 3 R')  =>  ord_P0(phi) = 3*3 - ord_P0(B/X1^3) = 9 - 0 = 9")
print("cert ord_P0_phi =", ph['gates_exact']['ord_P0_phi'])

print("\n=========== A6.  p = 19 : third implementation ===========")
p = 19
print("cubes in F_19 :", sorted(set(pow(x, 3, p) for x in range(1, p))))
print("2 is a cube mod 19 :", pow(2, (p-1)//3, p) == 1, "  2^6 mod 19 =", pow(2, 6, p))
print("4 is a cube mod 19 :", pow(4, (p-1)//3, p) == 1, "  4^6 mod 19 =", pow(4, 6, p))
print("order-9 elements  :", sorted(x for x in range(1, p) if pow(x, 9, p) == 1 and pow(x, 3, p) != 1))
print("m(Frob_19) = (19-1)/2 mod 18 =", ((p-1)//2) % 18)
for q in (37, 73):
    print("  p=%d : m=%d, chi=p mod 9=%d" % (q, ((q-1)//2) % 18, q % 9))

mods = b6['part_CONN1']['reduced_monic_models']
print("\nCONN1 model keys :", sorted(mods))
fc = b6['part_CONN1'].get('frobenius_census', {})
for t0 in sorted(mods):
    m = mods[t0]
    print("\n--- t0 =", t0, "--- keys:", sorted(m))
    dpr = m.get('disc_primes')
    if dpr is None:
        print("  NO disc_primes key ; degenerate/excluded model?  note =", str(m.get('note'))[:200])
        continue
    print("  disc_primes :", dpr[:25], "..." if len(dpr) > 25 else "")
    print("  19 in disc_primes :", 19 in dpr, "  lead coeff mod 19 :", m['primitive_coeffs_desc'][0] % 19)
    if t0 in fc:
        e = fc[t0]
        for kk2 in ('example_primes_psl_only', 'example_primes_outside_only', 'example_primes'):
            if kk2 in e: print("  %s : %s" % (kk2, e[kk2]))
        print("  other keys :", [x for x in e if not x.startswith('example')])

def sylvester_det_mod(f, g, q):
    n, m = len(f)-1, len(g)-1
    N = n + m
    Mx = [[0]*N for _ in range(N)]
    for i in range(m):
        for j, c in enumerate(reversed(f)): Mx[i][i+j] = c % q
    for i in range(n):
        for j, c in enumerate(reversed(g)): Mx[m+i][i+j] = c % q
    det = 1
    for col in range(N):
        piv = next((r for r in range(col, N) if Mx[r][col] % q), None)
        if piv is None: return 0
        if piv != col: Mx[col], Mx[piv] = Mx[piv], Mx[col]; det = (-det) % q
        det = det * Mx[col][col] % q
        ivp = pow(Mx[col][col], q-2, q)
        for r in range(col+1, N):
            if Mx[r][col] % q:
                fac = Mx[r][col] * ivp % q
                for c2 in range(col, N): Mx[r][c2] = (Mx[r][c2] - fac*Mx[col][c2]) % q
    return det % q

def berlekamp_r(fcoef_asc, q):
    """number of irreducible factors of a squarefree monic f, via dim ker(Q - I)."""
    n = len(fcoef_asc) - 1
    def redmul(a, b):
        r = [0]*(2*n-1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % q
        for d in range(len(r)-1, n-1, -1):
            c = r[d] % q
            if c:
                r[d] = 0
                for j in range(n): r[d-n+j] = (r[d-n+j] - c*fcoef_asc[j]) % q
        return [x % q for x in r[:n]]
    cols = []
    for i in range(n):
        e = [0]*n; e[i] = 1
        v = e[:]                       # compute x^(i*q) = (x^i)^q by repeated squaring on x^i
        base = [0]*n
        if i < n: base[i] = 1
        acc = [0]*n; acc[0] = 1
        b = base[:]; ee = q
        while ee:
            if ee & 1: acc = redmul(acc, b)
            b = redmul(b, b); ee >>= 1
        cols.append(acc)
    Mx = [[(cols[j][i] - (1 if i == j else 0)) % q for j in range(n)] for i in range(n)]
    rank = 0; rows = [r[:] for r in Mx]
    for col in range(n):
        piv = next((r for r in range(rank, n) if rows[r][col] % q), None)
        if piv is None: continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        ivp = pow(rows[rank][col], q-2, q)
        rows[rank] = [x*ivp % q for x in rows[rank]]
        for r in range(n):
            if r != rank and rows[r][col] % q:
                fac = rows[r][col]
                rows[r] = [(rows[r][c2] - fac*rows[rank][c2]) % q for c2 in range(n)]
        rank += 1
    return n - rank

def roots_in_ext(fcoef_asc, q, d):
    """count roots of f in F_{q^d}, brute force over F_q[u]/(irreducible of degree d)."""
    if d == 1:
        return sum(1 for a in range(q) if sum(c*pow(a, i, q) for i, c in enumerate(fcoef_asc)) % q == 0)
    # find a monic irreducible of degree d over F_q by brute force on small d
    import itertools as it
    def polyeval_ext(coefs, alpha, modpoly):
        # alpha, modpoly are lists of length d / d+1 ; Horner in F_q[u]/(modpoly)
        def mulext(a, b):
            r = [0]*(2*d-1)
            for i, x in enumerate(a):
                if x:
                    for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % q
            for e2 in range(len(r)-1, d-1, -1):
                c = r[e2] % q
                if c:
                    r[e2] = 0
                    for j in range(d): r[e2-d+j] = (r[e2-d+j] - c*modpoly[j]) % q
            return [x % q for x in r[:d]]
        acc = [0]*d
        for c in reversed(coefs):
            acc = mulext(acc, alpha)
            acc[0] = (acc[0] + c) % q
        return acc
    irr = None
    for tail in it.product(range(q), repeat=d):
        mp = list(tail)                          # u^d = -(mp[0] + mp[1] u + ...)
        # test irreducibility: no roots in F_q for d<=3 and (d<=3) => irreducible iff no root
        if d <= 3:
            if all(sum((mp[i] if i < d else 0)*pow(a, i, q) for i in range(d)) + pow(a, d, q) != 0
                   for a in range(q)) if d <= 3 else False:
                irr = [(-x) % q for x in mp]; break
    if irr is None: return None
    cnt = 0
    for vec in it.product(range(q), repeat=d):
        if polyeval_ext(fcoef_asc, list(vec), irr) == [0]*d: cnt += 1
    return cnt

print("\n--- degree patterns mod 19, third implementation (Sylvester + Berlekamp + brute-force roots) ---")
for t0 in ['3', '4', '5', '7', '1/5']:
    if t0 not in mods: continue
    co = mods[t0]['primitive_coeffs_desc']
    asc = [c % p for c in reversed(co)]
    ivl = pow(asc[-1], p-2, p)
    asc = [c*ivl % p for c in asc]                       # monic, ascending
    der = [(i*asc[i]) % p for i in range(1, len(asc))]
    res = sylvester_det_mod([c for c in reversed(asc)], [c for c in reversed(der)], p)
    r = berlekamp_r(asc, p)
    r1 = roots_in_ext(asc, p, 1); r2 = roots_in_ext(asc, p, 2); r3 = roots_in_ext(asc, p, 3)
    print("  t0=%-4s squarefree(Res(f,f')!=0):%-5s  #irred factors r=%d  roots in F_19:%s F_361:%s F_6859:%s"
          % (t0, res != 0, r, r1, r2, r3))
