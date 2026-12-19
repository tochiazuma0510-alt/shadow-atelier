#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""falsifier 3rd forpost -- INDEPENDENT re-derivation of CONNECT ben2's V1/V2/V6.

Nothing is imported from connect_ben1_conv.py or any connect_ben2_*.py.
Everything (Chebyshev, permutations, GF(8), series) is rebuilt here from scratch,
by deliberately DIFFERENT algorithms where a different algorithm exists.

F1  T_9 by three independent routes (recurrence / (x+y)^n in Z[x,y]/(y^2-x^2+1) / cos check)
F2  passport ([9],[2^4,1],[2^4,1]) by exact square-free decomposition + Riemann-Hurwitz
F3  passport UNIQUENESS by brute force over S_9 (is the Chebyshev model forced?)
F4  c_dih by four independent routes
F5  frame ledger: is c_dih the Lemma-BR c_0 frame or its reciprocal?
F6  CC-14: u0 arithmetic straight out of the ds4 / u_meas receipts (files, not literals)
"""
from fractions import Fraction as Fr
import itertools, json, os, hashlib

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
        return json.load(fh)

OUT = {}
def P(*a): print(*a)

# ============================================================== F1  T_9
# route (a): the standard recurrence, but written with dicts (sparse), not lists
def cheb_sparse(n):
    Tm1, T0 = {0: 1}, {1: 1}          # T_0 = 1, T_1 = x
    if n == 0: return Tm1
    for _ in range(n - 1):
        nx = {}
        for d, c in T0.items():
            nx[d + 1] = nx.get(d + 1, 0) + 2 * c
        for d, c in Tm1.items():
            nx[d] = nx.get(d, 0) - c
        Tm1, T0 = T0, {d: c for d, c in nx.items() if c}
    return T0

# route (b): T_n = A where (x+y)^n = A + B y in Z[x,y]/(y^2 = x^2-1)
def cheb_binomial(n):
    # element = (A, B) with A,B dense integer coefficient lists in x
    def pmul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, u in enumerate(a):
            if u:
                for j, v in enumerate(b):
                    r[i + j] += u * v
        return r
    def padd(a, b):
        n_ = max(len(a), len(b))
        return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n_)]
    YSQ = [-1, 0, 1]                  # y^2 = x^2 - 1
    def emul(e, f):
        A1, B1 = e; A2, B2 = f
        A = padd(pmul(A1, A2), pmul(YSQ, pmul(B1, B2)))
        B = padd(pmul(A1, B2), pmul(B1, A2))
        return (A, B)
    acc = ([1], [0])
    g = ([0, 1], [1])                 # x + y
    for _ in range(n):
        acc = emul(acc, g)
    return acc[0]

def dense(sp, deg):
    return [sp.get(d, 0) for d in range(deg + 1)]

T9a = dense(cheb_sparse(9), 9)
T9b = cheb_binomial(9)
while len(T9b) > 10 and T9b[-1] == 0: T9b.pop()
P("F1  T_9 (recurrence)  =", T9a)
P("F1  T_9 ((x+y)^9)     =", T9b, "   identical:", T9a == T9b)
# route (c): numeric cos check
import math
errs = [abs(sum(T9a[k] * (math.cos(th)) ** k for k in range(10)) - math.cos(9 * th))
        for th in [0.1 * i for i in range(1, 30)]]
P("F1  max |T_9(cos t) - cos 9t| over 29 samples = %.3e" % max(errs))
OUT["T9"] = T9a
OUT["T9_two_routes_agree"] = (T9a == T9b)
OUT["T9_cos_max_err"] = max(errs)
assert T9a == T9b

# ============================================================== F2  passport
def pmulL(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                r[i + j] += u * v
    return r
def pderiv(a):
    return [i * a[i] for i in range(1, len(a))]
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdivmod(a, b):
    """exact division over Q (Fractions)"""
    a = [Fr(x) for x in ptrim(a)]; b = [Fr(x) for x in ptrim(b)]
    q = [Fr(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        if a[-1] == 0:
            a.pop(); continue
        d = len(a) - len(b)
        c = a[-1] / b[-1]
        q[d] = c
        for i in range(len(b)):
            a[d + i] -= c * b[i]
        a = ptrim(a)
        if len(a) == 1 and a[0] == 0: break
    return ptrim(q), ptrim(a)
def pgcd(a, b):
    a, b = ptrim([Fr(x) for x in a]), ptrim([Fr(x) for x in b])
    while ptrim(b) != [0]:
        _, r = pdivmod(a, b)
        a, b = b, ptrim(r)
    lc = a[-1]
    return [x / lc for x in a]

def ramification(poly):
    """cycle type of the fibre of a degree-9 map given by poly = 0 (roots with multiplicity)."""
    g = pgcd(poly, pderiv(poly))          # repeated part
    # multiplicity structure: use repeated gcds
    mult, cur, k = [], ptrim([Fr(x) for x in poly]), 1
    parts = []
    f = ptrim([Fr(x) for x in poly])
    while len(f) > 1:
        g = pgcd(f, pderiv(f))
        q, r = pdivmod(f, g)
        assert ptrim(r) == [0]
        parts.append(len(q) - 1)          # deg of squarefree part at this level
        f = g
        k += 1
    # parts[i] = number of DISTINCT roots of multiplicity >= i+1
    cyc = []
    for i in range(len(parts)):
        nxt = parts[i + 1] if i + 1 < len(parts) else 0
        cyc += [i + 1] * (parts[i] - nxt)
    return sorted(cyc, reverse=True)

T9m1 = [T9a[0] - 1] + T9a[1:]
T9p1 = [T9a[0] + 1] + T9a[1:]
cyc0 = [9]                                  # x = infinity: total ramification, deg 9
cyc1 = ramification(T9m1)
cycinf = ramification(T9p1)
P("F2  fibre over phi=1 (T_9 = 1)   cycle type =", cyc1)
P("F2  fibre over phi=inf (T_9 = -1) cycle type =", cycinf)
rh = (9 - 1) + sum(c - 1 for c in cyc1) + sum(c - 1 for c in cycinf)
P("F2  Riemann-Hurwitz  sum(e-1) =", rh, " => 2*9-2 =", 2 * 9 - 2, " genus 0:", rh == 16)
OUT["passport"] = {"over_0": cyc0, "over_1": cyc1, "over_inf": cycinf,
                   "riemann_hurwitz_sum": rh, "genus0": rh == 16}
assert cyc1 == [2, 2, 2, 2, 1] and cycinf == [2, 2, 2, 2, 1]
# cross-check the factorisations the cert claims
fm = pmulL(pmulL([-1, 1], pmulL([1, 2], [1, 2])), pmulL([1, -6, 0, 8], [1, -6, 0, 8]))
fp = pmulL(pmulL([1, 1], pmulL([-1, 2], [-1, 2])), pmulL([-1, -6, 0, 8], [-1, -6, 0, 8]))
P("F2  T_9-1 == (x-1)(2x+1)^2(8x^3-6x+1)^2 :", fm == T9m1)
P("F2  T_9+1 == (x+1)(2x-1)^2(8x^3-6x-1)^2 :", fp == T9p1)
OUT["cert_factorisations_reproduce"] = {"minus": fm == T9m1, "plus": fp == T9p1}

# ============================================================== F3  passport uniqueness
N = 9
def pid(): return tuple(range(N))
def pmul_perm(a, b):        # left-to-right: apply a then b
    return tuple(b[a[i]] for i in range(N))
def pinv(a):
    r = [0] * N
    for i in range(N): r[a[i]] = i
    return tuple(r)
def ctype(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen: continue
        l, j = 0, i
        while j not in seen:
            seen.add(j); l += 1; j = p[j]
        out.append(l)
    return tuple(sorted(out, reverse=True))
def transitive(gens):
    seen, st = {0}, [0]
    while st:
        x = st.pop()
        for g in gens:
            if g[x] not in seen:
                seen.add(g[x]); st.append(g[x])
    return len(seen) == N

R = tuple((j + 1) % N for j in range(N))     # the 9-cycle, WLOG sigma_0 = R
sols = []
for s1 in itertools.permutations(range(N)):
    if ctype(s1) != (2, 2, 2, 2, 1): continue
    sinf = pinv(pmul_perm(R, s1))            # sigma_0 sigma_1 sigma_inf = 1  (left-to-right)
    if ctype(sinf) != (2, 2, 2, 2, 1): continue
    if not transitive([R, s1]): continue
    sols.append(s1)
# orbits under conjugation by C(R) = <R>  (the residual freedom after fixing sigma_0 = R)
orb, seen = [], set()
for s1 in sols:
    if s1 in seen: continue
    o = set()
    for a in range(N):
        g = pid()
        for _ in range(a): g = pmul_perm(g, R)
        o.add(pmul_perm(pmul_perm(pinv(g), s1), g))
    orb.append(sorted(o)); seen |= o
P("F3  #(sigma_1 of type 2^4,1 with sigma_inf also 2^4,1 and transitive) =", len(sols))
P("F3  orbits under <sigma_0>-conjugation (= dessins with this passport) =", len(orb),
  " sizes", [len(o) for o in orb])
OUT["passport_solutions"] = len(sols)
OUT["passport_dessin_classes"] = len(orb)
CHEB_S1 = None
for o in orb:
    # the workshop's Ybar_dih = s*r  (s: j->-j , r: j->j+1 , left-to-right)
    S = tuple((-j) % N for j in range(N))
    YD = pmul_perm(S, R)
    if YD in o: CHEB_S1 = YD
P("F3  workshop Ybar_dih = s*r is in a passport class :", CHEB_S1 is not None,
  " -> the D_9 window realises the (unique) passport" if len(orb) == 1 else "")

# ============================================================== F4  c_dih
# route (a): leading coefficient  c = 2 / lc(T_9)
c_a = Fr(2, T9a[9])
# route (b): reversed polynomial P(s) = s^9 T_9(1/s), then constant term of 2/(s^9 +- P)
Ps = [T9a[9 - k] for k in range(10)]
# verify P by exact substitution at rational sample points
chk = all(sum(Fr(Ps[k]) * Fr(sv) ** k for k in range(10))
          == Fr(sv) ** 9 * sum(Fr(T9a[k]) * (1 / Fr(sv)) ** k for k in range(10))
          for sv in [Fr(1, 3), Fr(2, 7), Fr(-5, 4), Fr(11, 2)])
def series_recip_times(num, den, order):
    """num/den as a power series, computed by NEWTON iteration on 1/den (different
    algorithm from the cert's forward recursion)."""
    d0 = Fr(den[0])
    inv = [Fr(1) / d0]
    prec = 1
    while prec <= order:
        prec2 = min(2 * prec, order + 1)
        # inv_new = inv*(2 - den*inv)  truncated to prec2
        t = [Fr(0)] * prec2
        for i in range(min(len(den), prec2)):
            for j in range(min(len(inv), prec2 - i)):
                t[i + j] += Fr(den[i]) * inv[j]
        u = [(-x) for x in t]; u[0] += 2
        nw = [Fr(0)] * prec2
        for i in range(min(len(inv), prec2)):
            for j in range(min(len(u), prec2 - i)):
                nw[i + j] += inv[i] * u[j]
        inv = nw; prec = prec2
    res = [Fr(0)] * (order + 1)
    for i in range(min(len(num), order + 1)):
        for j in range(min(len(inv), order + 1 - i)):
            res[i + j] += Fr(num[i]) * inv[j]
    return res
den1 = [Ps[k] + (1 if k == 9 else 0) for k in range(10)]
den2 = [-Ps[k] + (1 if k == 9 else 0) for k in range(10)]
ser1 = series_recip_times([2], den1, 11)
ser2 = series_recip_times([2], den2, 11)
c_b1, c_b2 = ser1[0], ser2[0]
# route (c): exact rational limit -- evaluate phi*x^9 at x = 10^k and watch it converge
def phi_x9(x, sign):
    T = sum(Fr(T9a[k]) * x ** k for k in range(10))
    return Fr(2) * x ** 9 / (1 + sign * T)
vals = [phi_x9(Fr(10) ** k, 1) for k in (3, 6, 9)]
# route (d): numeric
import cmath
num = 2 * (1e6) ** 9 / (1 + sum(T9a[k] * (1e6) ** k for k in range(10)))
P("F4  c_dih route(a) 2/lc(T_9)                 =", c_a)
P("F4  c_dih route(b) Newton series of 2/(s^9+P) =", c_b1, "  (minus branch:", c_b2, ")")
P("F4  P(s) verified by exact substitution at 4 rational points :", chk)
P("F4  c_dih route(c) exact limit x=10^3,10^6,10^9 ->",
  [str(v) if v.denominator < 10 ** 6 else "%.12f" % float(v) for v in vals])
P("F4  c_dih route(d) double precision            = %.15f  (1/128 = %.15f)" % (num, 1 / 128))
P("F4  all routes agree on 1/128 :", c_a == c_b1 == Fr(1, 128) and c_b2 == Fr(-1, 128))
OUT["c_dih"] = {"route_a": str(c_a), "route_b_mu1": str(c_b1), "route_b_mu2": str(c_b2),
                "P_verified": chk, "numeric": num,
                "agree": bool(c_a == c_b1 == Fr(1, 128) and c_b2 == Fr(-1, 128))}
OUT["c_dih_series_mu1"] = [str(x) for x in ser1]
P("F4  series of phi/s^9 (mu1), first 12 terms:", [str(x) for x in ser1])
# cube / 9th-power class of  +-2^-7
P("F4  [c_dih]_3 = [2]^(-7 mod 3) = [2]^%d ;  [c_dih]_9 = [2]^(-7 mod 9) = [2]^%d"
  % ((-7) % 3, (-7) % 9))
OUT["c_dih_classes"] = {"mod3_exp": (-7) % 3, "mod9_exp": (-7) % 9}

# ---- normalisation check: mu2 = mu1 o (x -> -x) ; s -> -s ; c -> c*(-1)^-9 = -c
P("F4  mu2 = mu1(-x) (T_9 odd) => s -> -s => c -> -c :",
  all(T9a[k] == 0 for k in range(0, 10, 2)) and c_b2 == -c_b1)
OUT["mu2_is_mu1_of_minus_x"] = bool(all(T9a[k] == 0 for k in range(0, 10, 2)))

# ============================================================== F5  frame ledger
# phi_dih(1/s) = c s^9 (1 + O(s))  is the Lemma-BR shape.  Check the series really has
# valuation 0 with leading term c, i.e. that phi/s^9 is a UNIT at s=0 (not a pole).
P("F5  ord_{s=0}(phi_dih) = 9 exactly (leading coeff", ser1[0], ", next", ser1[1], ")")
P("F5  => c_dih is (phi_dih/s^9)(P_0), the SAME functional as Lemma-BR's c_0.")
P("F5  reciprocal-frame value would be", 1 / ser1[0], " = 2^7 -> [2]^1 mod cubes (the OTHER class)")
OUT["frame"] = {"c_frame_class_exp_mod3": (-7) % 3, "u_reciprocal_frame_class_exp_mod3": 7 % 3}

# c0 / c_dih
C0 = Fr(-27, 2)
P("F5  c0/c_dih = ", C0 / Fr(1, 128), "  is it a perfect cube?",
  round((-(C0 / Fr(1, 128)).numerator) ** (1 / 3)) ** 3 == -(C0 / Fr(1, 128)).numerator
  and (C0 / Fr(1, 128)).denominator == 1)
ratio = C0 / Fr(1, 128)
P("F5  c0/c_dih =", ratio, "= (-12)^3 :", Fr(-12) ** 3 == ratio,
  " => [c0]_3 == [c_dih]_3 as an IDENTITY in Q")
OUT["c0_over_cdih"] = str(ratio)
OUT["c0_over_cdih_is_cube"] = bool(Fr(-12) ** 3 == ratio)
P("F5  1729 accident: 1728 mod 19 =", 1728 % 19, " => c0 == c_dih mod 19 :",
  (C0.numerator * pow(C0.denominator, -1, 19)) % 19 ==
  (1 * pow(128, -1, 19)) % 19)
for p in (7, 19, 37, 73):
    lhs = (C0.numerator * pow(C0.denominator, -1, p)) % p
    rhs = (1 * pow(128, -1, p)) % p
    P("     p=%3d : c0 = %2d , c_dih = %2d  mod p ; equal: %s ; ratio -1728 mod p = %d"
      % (p, lhs, rhs, lhs == rhs, (-1728) % p))

# ============================================================== F6  CC-14 from FILES
ds4 = rd("search/certs/ds4_receipt_v1_20260812.json")
umeas_path = "search/certs/u_meas_uloc_v2_20260731.json"
um = rd(umeas_path)
def find(d, key, path=""):
    hits = []
    if isinstance(d, dict):
        for k, v in d.items():
            if k == key: hits.append((path + "/" + k, v))
            hits += find(v, key, path + "/" + k)
    elif isinstance(d, list):
        for i, v in enumerate(d):
            hits += find(v, key, path + "/%d" % i)
    return hits
P("")
P("F6  ds4 receipt  /input_u0_inverse           =", ds4["input_u0_inverse"])
P("F6  ds4 receipt  d2 copy (sign differs)      =", ds4["d2_ord_computation"]["input_u0_inverse"])
P("F6  u_meas cert  u_0                          =", find(um, "u_0")[0][1] if find(um, "u_0") else "-")
P("F6  u_meas cert  u_0_inverse                  =", find(um, "u_0_inverse")[0][1] if find(um, "u_0_inverse") else "-")
def parse(s):
    s = s.strip()
    if "/" in s:
        n, d = s.split("/"); return Fr(int(n), int(d))
    return Fr(int(s))
u0_inv = parse(ds4["input_u0_inverse"])
u0_from_umeas = parse(find(um, "u_0")[0][1])
P("F6  1/(ds4 input_u0_inverse) =", 1 / u0_inv, "   u_meas u_0 =", u0_from_umeas,
  "   IDENTICAL:", 1 / u0_inv == u0_from_umeas)
rat = C0 / u0_from_umeas
P("F6  c0 / u0 =", rat, " == (15/2)^9 :", rat == Fr(15, 2) ** 9)
P("F6  spec sec.2.2 wrote u0 = -3^6*5^9/2^8 =", -Fr(3 ** 6 * 5 ** 9, 2 ** 8),
  " which is 1/u0 : v_2 = -8 -> class [2]^%d mod cubes ; the TRUE u0 has v_2 = +8 ->"
  " [2]^%d = [c0]_3" % ((-8) % 3, 8 % 3))
OUT["CC14"] = {"ds4_input_u0_inverse": str(u0_inv), "umeas_u_0": str(u0_from_umeas),
               "reciprocal_match": bool(1 / u0_inv == u0_from_umeas),
               "c0_over_u0": str(rat), "is_15_2_ninth": bool(rat == Fr(15, 2) ** 9),
               "umeas_extraction_line": find(um, "extraction")[0][1] if find(um, "extraction") else None}
P("F6  u_meas extraction line:", OUT["CC14"]["umeas_extraction_line"])

with open(os.path.join(ROOT, "scratchpad", "fal_c3_dih_out.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, sort_keys=True, ensure_ascii=False, default=str)
P("\nwrote fal_c3_dih_out.json")
