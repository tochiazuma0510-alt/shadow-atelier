#!/usr/bin/env python3
"""
CONNECT campaign -- S0 structural freeze (convention-pinning computations only).

Inputs (all repo artefacts, read-only):
  search/certs/d972_b4_word_key_artifact_v1_20260816.json   (the 972 candidate rows)
  search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json (the 12 index-3 rosters)
  search/certs/pilot2_ben1_hyperbolic_v1_20260829.json      (census (Xbar,Ybar,Zbar))
  search/certs/pilot2_ben6_final_v1_20260829.json           (fibre polynomials, CONN-1)

Outputs: every number quoted in scratchpad/connect_spec_v1.md sections S1/S2/S3.
No hand-typed permutations: Xbar/Ybar are read from the ben1 cert.

Permutation convention: image lists on {1..9}; product a*b = "a then b"
(GAP left-to-right, i^(ab) = (i^a)^b); conjugation a^b = b^-1 a b.
"""
import json, itertools

ID = tuple(range(1, 10))
def mul(a, b): return tuple(b[a[i] - 1] for i in range(9))
def inv(a):
    r = [0] * 9
    for i in range(9): r[a[i] - 1] = i + 1
    return tuple(r)
def pw(a, n):
    r = ID; n %= 9
    for _ in range(n): r = mul(r, a)
    return r
def conj(a, b): return mul(mul(inv(b), a), b)
def order(a):
    r = ID; o = 0
    while True:
        r = mul(r, a); o += 1
        if r == ID: return o
def ctype(a):
    seen = [False] * 9; t = []
    for i in range(9):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]:
                seen[j] = True; j = a[j] - 1; l += 1
            t.append(l)
    return tuple(sorted(t, reverse=True))

art = json.load(open('search/certs/d972_b4_word_key_artifact_v1_20260816.json', encoding='utf-8'))
cen = json.load(open('search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json', encoding='utf-8'))
ben1 = json.load(open('search/certs/pilot2_ben1_hyperbolic_v1_20260829.json', encoding='utf-8'))
ben6 = json.load(open('search/certs/pilot2_ben6_final_v1_20260829.json', encoding='utf-8'))

X, Y, Z = (tuple(v) for v in ben1['target']['census_X4_Y4_Z4'])
rows = [r[1] for r in art['rows']]
cand = {c['candidate_id']: c for c in cen['finite_index3_census']['nonnormal_candidates']}
nn09 = set(cand['IDX3-NN-09']['row_indices']); nn12 = set(cand['IDX3-NN-12']['row_indices'])

print("== C0. inputs ==")
print("Xbar =", X, " Ybar =", Y, " Zbar =", Z)
print("ord(X,Y,Z) =", order(X), order(Y), order(Z), "  X*Y*Z == id :", mul(mul(X, Y), Z) == ID)
print("rows =", len(rows), " |NN-09| =", len(nn09), " |NN-12| =", len(nn12),
      " |cap| =", len(nn09 & nn12), " |symdiff| =", len(nn09 ^ nn12))

# ---- C1. the pi column ----
S = sorted(set(tuple(r[2]) for r in rows)); Sset = set(S)
print("\n== C1. the pi column ==")
print("distinct pi values :", len(S))
ct = {}
for s in S: ct[ctype(s)] = ct.get(ctype(s), 0) + 1
print("cycle types        :", ct)
print("closed under inverse :", all(inv(s) in Sset for s in S))
lut = {}
for al in range(9):
    for be in range(9): lut.setdefault(mul(pw(X, al), pw(Y, be)), (al, be))
print("pi values of the form X^alpha Y^beta :", sum(1 for s in S if s in lut), "/", len(S))
famB = {mul(pw(X, a), pw(Y, -a)): a for a in range(9)}
famA = {mul(pw(Y, -a), pw(X, a)): a for a in range(9)}
print("famB := { X^a Y^-a } subset of pi-set :", all(f in Sset for f in famB))
print("famA := { Y^-a X^a } cap pi-set, a =", sorted(famA[f] for f in famA if f in Sset))

# ---- C2. per-m stratification ----
from collections import defaultdict
bym = defaultdict(set)
for r in rows: bym[r[0]].add(tuple(r[2]))
print("\n== C2. per-m stratification (m = (chi-1)/2 mod 18) ==")
print(" m  chi mod9  |pi_m|  pi_m == famB")
for m in sorted(bym):
    print("%3d   %d        %d       %s" % (m, (2 * m + 1) % 9, len(bym[m]), bym[m] == set(famB)))

# ---- C3. the unique mirror element and the unique labelling L ----
print("\n== C3. mirror element and labelling L ==")
mir = [p for p in map(tuple, itertools.permutations(range(1, 10)))
       if conj(X, p) == pw(X, -1) and conj(Y, p) == pw(Y, -1)]
print("elements inverting both Xbar and Ybar :", len(mir), mir)
RMIR = mir[0]
print("  cycle type", ctype(RMIR), " order", order(RMIR))
SH = tuple([(j + 1) % 9 + 1 for j in range(9)])     # geometric branch labels j in Z/9 -> slot j+1
INV = tuple([(-j) % 9 + 1 for j in range(9)])
sols = [L for L in map(tuple, itertools.permutations(range(1, 10))) if conj(SH, L) == X]
sols2 = [L for L in sols if conj(INV, L) == RMIR]
print("L with SH^L = Xbar          :", len(sols))
print("L with SH^L = Xbar AND INV^L = RMIR :", len(sols2), sols2)
L = sols2[0]
print("Y_geom := Ybar in branch labels (PREDICTION for the analytic monodromy round 1) :",
      conj(Y, inv(L)))

# ---- C4. the two readings of the pi column ----
print("\n== C4. reading A (pi = F) vs reading B (pi = F^-1),  chi = 1 mod 9 ==")
print(" e0 | rho = X^-e0 | A: census hit (c, a) | B: census hit (c, a)")
for e0 in range(9):
    rho = pw(X, -e0)
    hA = [(c, famB[mul(pw(Y, -c), rho)]) for c in range(9) if mul(pw(Y, -c), rho) in famB]
    hB = [(c, famB[inv(mul(pw(Y, -c), rho))]) for c in range(9) if inv(mul(pw(Y, -c), rho)) in famB]
    print(" %d  |    X^%d      | %-20s | %s" % (e0, (-e0) % 9, hA, hB))

# ---- C5. the decision table ----
print("\n== C5. SELECT decision table ==")
def kof(r): return (r[1][0][0] * 5) % 9          # Thm 4.3 : d00 = 2k, 5 = 2^-1 mod 9
for M in [0, 8, 9, 17]:
    tab = {}
    for i, r in enumerate(rows):
        if r[0] != M: continue
        key = (kof(r) % 3, famB[tuple(r[2])] % 3)
        tag = 'BOTH' if (i in nn09 and i in nn12) else ('NN-09' if i in nn09 else ('NN-12' if i in nn12 else 'none'))
        tab.setdefault(key, set()).add(tag)
    print("m=%2d :" % M, {k: sorted(v) for k, v in sorted(tab.items())})
psi = {}
for i, r in enumerate(rows):
    if i in nn12 and i not in nn09: psi[tuple(r[2])] = kof(r) % 3
PSI = {p: psi.get(p, 0) for p in S}
print("Psi'(pi) well defined on the NN-12-only rows :", len(psi), "of 27 (the other 9 have Psi'=0)")
print("Psi' fibre sizes :", {c: sum(1 for p in PSI if PSI[p] == c) for c in (0, 1, 2)})
print("Psi' on famB (a -> Psi') :", {famB[p]: PSI[p] for p in famB})
bad = 0
for i, r in enumerate(rows):
    k3 = kof(r) % 3; P = PSI[tuple(r[2])]
    if ((i in nn12 and i not in nn09) != (k3 == P and k3 != 0)): bad += 1
    if ((i in nn09 and i not in nn12) != (k3 == (-P) % 3 and k3 != 0)): bad += 1
print("rule  NN-12 <=> Psi'==K3!=0 ,  NN-09 <=> Psi'==-K3!=0  :  violations =", bad, "/", 2 * len(rows))

# ---- C6. p = 19 adequacy ----
print("\n== C6. p = 19 adequacy ==")
p = 19
o9 = [x for x in range(2, p) if pow(x, 9, p) == 1 and pow(x, 3, p) != 1]
print("order-9 elements of F_19^* (= the 6 admissible zeta9 images / the 6 primes above 19) :", o9)
print("(p-1)/9 =", (p - 1) // 9, "   m(Frob_19) = (p-1)/2 mod 18 =", ((p - 1) // 2) % 18,
      "  charming :", ((p - 1) // 2) % 18 in sorted(bym))
mods = ben6['part_CONN1']['reduced_monic_models']
def polymod(a, f, q):
    a = a[:]
    while True:
        while a and a[-1] % q == 0: a.pop()
        if len(a) - 1 < len(f) - 1 or not a: break
        c = a[-1] * pow(f[-1], q - 2, q) % q; sh = len(a) - len(f)
        for i in range(len(f)): a[sh + i] = (a[sh + i] - c * f[i]) % q
    return a if a else [0]
def pmulmod(a, b, f, q):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % q
    return polymod(r, f, q)
def gcdp(a, b, q):
    a = [x % q for x in a]; b = [x % q for x in b]
    while True:
        while b and b[-1] % q == 0: b.pop()
        if not b: break
        a, b = b, polymod(a, b, q)
    return [x * pow(a[-1], q - 2, q) % q for x in a]
def ddf(f, q):
    pat = []; fcur = f[:]; h = [0, 1]; d = 0
    while len(fcur) - 1 > 0:
        d += 1
        if 2 * d > len(fcur) - 1:
            pat.append(len(fcur) - 1); break
        h = polymod(h, fcur, q); r = [1]; e = q; base = h[:]
        while e:
            if e & 1: r = pmulmod(r, base, fcur, q)
            base = pmulmod(base, base, fcur, q); e >>= 1
        h = r
        g = gcdp([(h[i] if i < len(h) else 0) - (1 if i == 1 else 0) for i in range(max(len(h), 2))], fcur, q)
        if len(g) - 1 > 0:
            pat += [d] * ((len(g) - 1) // d)
            qq = [0] * (len(fcur) - len(g) + 1); rem = fcur[:]
            iv = pow(g[-1], q - 2, q)
            for i in range(len(qq) - 1, -1, -1):
                c = rem[i + len(g) - 1] * iv % q; qq[i] = c
                for j in range(len(g)): rem[i + j] = (rem[i + j] - c * g[j]) % q
            fcur = qq
            while len(fcur) > 1 and fcur[-1] == 0: fcur.pop()
            h = polymod(h, fcur, q)
    return sorted(pat, reverse=True)
PSL_TYPES = {(1,)*9, (2,2,2,2,1), (3,3,3), (7,1,1), (9,)}
OUT_TYPES = {(3,3,1,1,1), (6,2,1), (9,)}
for t0 in ['3', '4', '5', '7', '1/5']:
    m = mods[t0]; co = m['primitive_coeffs_desc']
    good = co[0] % p != 0 and p not in m['disc_primes']
    f = [c % p for c in reversed(co)]
    ivl = pow(f[-1], p - 2, p); f = [c * ivl % p for c in f]
    pat = tuple(ddf(f, p))
    tag = ('PSL-only' if pat in PSL_TYPES and pat not in OUT_TYPES else
           ('outside-only' if pat in OUT_TYPES and pat not in PSL_TYPES else 'ambiguous'))
    print("t0=%-4s good_prime=%s  Frob_19 pattern=%s  (%s)" % (t0, good, list(pat), tag))
print("u0 = uS4 = -1423828125/256 = -3^6 * 5^9 / 2^8   ==>   u0 = 2 * 3^6 mod (Q^*)^9,  u0 = 2 mod (Q^*)^3")
