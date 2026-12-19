#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- [G-C9](a)-(e): the chi != +-1 control run with an EXPLICIT prime
of L = Q(zeta_9, c0^{1/9}), as required by ruling 1812 C7 / spec v1.2 sec.5.5 step 3.

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.  Exact F_p arithmetic.

Why a prime is needed here and not in the measurement layers
-----------------------------------------------------------
When chi = 1 (mod 9) the root choice cancels (e0 -> e0 + (chi-1)j), so e0 is read
from c0^{(p-1)/9} in F_p with no root extraction.  When chi != 1 it does NOT cancel:
one must fix a prime P | p of L and read  zeta_9bar^{e0} = gamma^{p-1}.  Without
recording P the control run is not reproducible.  This file records:
  (i)  min poly of gamma over F_p   (an irreducible factor of X^9 - c0 mod p)
  (ii) min poly and coordinates of zeta_9bar in F_p(gamma)
  (iii) the reading  zeta_9bar^{e0} = gamma^{p-1}

Conventions from connect_ben1_conv.py ONLY.  Kummer object = c0 = (phi/s^9)(P_0).
"""
import json, os, sys, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV
from connect_ben1_conv import gap, inv, prod, pw, cj, ID, XBAR, YBAR, SH, L, zero2one

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    ln = " ".join(str(x) for x in a)
    OUT.append(ln)
    print(ln)


# ----------------------------------------------------------- F_p[x] arithmetic
def pnorm(f, p):
    f = [c % p for c in f]
    while f and f[-1] == 0:
        f.pop()
    return f


def padd(f, g, p):
    n = max(len(f), len(g))
    return pnorm([(f[i] if i < len(f) else 0) + (g[i] if i < len(g) else 0)
                  for i in range(n)], p)


def psub(f, g, p):
    n = max(len(f), len(g))
    return pnorm([(f[i] if i < len(f) else 0) - (g[i] if i < len(g) else 0)
                  for i in range(n)], p)


def pmul(f, g, p):
    if not f or not g:
        return []
    r = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                r[i + j] += a * b
    return pnorm(r, p)


def pdivmod(f, g, p):
    f = f[:]
    q = [0] * max(0, len(f) - len(g) + 1)
    ig = pow(g[-1], -1, p)
    while len(f) >= len(g) and f:
        d = len(f) - len(g)
        c = f[-1] * ig % p
        q[d] = c
        for i, b in enumerate(g):
            f[i + d] = (f[i + d] - c * b) % p
        f = pnorm(f, p)
    return pnorm(q, p), f


def pmod(f, g, p):
    return pdivmod(f, g, p)[1]


def pgcd(f, g, p):
    f, g = pnorm(f[:], p), pnorm(g[:], p)
    while g:
        f, g = g, pmod(f, g, p)
    if f:
        ic = pow(f[-1], -1, p)
        f = [c * ic % p for c in f]
    return f


def ppowmod(base, e, mod, p):
    r, b = [1], pmod(base, mod, p)
    while e:
        if e & 1:
            r = pmod(pmul(r, b, p), mod, p)
        b = pmod(pmul(b, b, p), mod, p)
        e >>= 1
    return r


def is_irreducible(f, p):
    n = len(f) - 1
    if n <= 0:
        return False
    x = [0, 1]
    if psub(ppowmod(x, p ** n, f, p), x, p):
        return False
    for q in set(factorize(n)):
        if len(pgcd(psub(ppowmod(x, p ** (n // q), f, p), x, p), f, p)) != 1:
            return False
    return True


def factorize(n):
    fs, d = [], 2
    while d * d <= n:
        while n % d == 0:
            fs.append(d)
            n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def factor_poly(f, p, rng):
    """full irreducible factorisation of a squarefree f over F_p (DDF + Cantor-Zassenhaus)."""
    out = []
    x = [0, 1]
    h, d = x, 0
    ff = f[:]
    while len(ff) - 1 >= 2 * (d + 1):
        d += 1
        h = ppowmod(h, p, f, p)
        g = pgcd(psub(h, x, p), ff, p)
        if len(g) - 1 > 0:
            out += eq_deg_split(g, d, p, rng)
            ff = pdivmod(ff, g, p)[0]
    if len(ff) - 1 > 0:
        out.append(ff)
    return sorted(out, key=lambda u: (len(u), u))


def eq_deg_split(f, d, p, rng):
    n = len(f) - 1
    if n == d:
        return [f]
    while True:
        a = pnorm([rng.randrange(p) for _ in range(n)], p)
        if len(a) - 1 < 1:
            continue
        g = pgcd(a, f, p)
        if 0 < len(g) - 1 < n:
            return eq_deg_split(g, d, p, rng) + \
                   eq_deg_split(pdivmod(f, g, p)[0], d, p, rng)
        b = psub(ppowmod(a, (p ** d - 1) // 2, f, p), [1], p)
        g = pgcd(b, f, p)
        if 0 < len(g) - 1 < n:
            return eq_deg_split(g, d, p, rng) + \
                   eq_deg_split(pdivmod(f, g, p)[0], d, p, rng)


def pstr(f):
    if not f:
        return "0"
    t = []
    for i in range(len(f) - 1, -1, -1):
        if f[i]:
            t.append("%d" % f[i] if i == 0 else
                     ("X" if i == 1 and f[i] == 1 else
                      ("%d*X" % f[i] if i == 1 else
                       ("X^%d" % i if f[i] == 1 else "%d*X^%d" % (f[i], i)))))
    return " + ".join(t)


# ------------------------------------------------------------- (star) machinery
ROWS = CV.load_census_rows()
PIM = CV.pi_by_layer(ROWS)


def cyc_list(c):
    out, j = [0], 0
    for _ in range(8):
        j = c[j]
        out.append(j)
    return out


def conj_to_power(c, e):
    cl = cyc_list(c)
    g = [0] * 9
    for i in range(9):
        g[cl[i]] = cl[(e * i) % 9]
    return tuple(g)


def solutions(chi, e0, direction, Luse=None):
    Lu = L if Luse is None else Luse
    base = tuple((chi * j - e0) % 9 for j in range(9))
    rho = prod(inv(Lu), base, Lu)
    g0 = conj_to_power(YBAR, chi)
    R = rho if direction == "dir1" else inv(rho)
    head = gap(inv(R), g0)
    return [gap(head, pw(YBAR, i)) for i in range(9)]


def hits(chi, e0, m, direction="dir1", Luse=None):
    return [q for q in solutions(chi, e0, direction, Luse) if q in PIM[m]]


def is_monomial(pi):
    return any(prod(pw(XBAR, a), pw(YBAR, -a)) == pi for a in range(9))


# ----------------------------------------------------------------------- driver
with open(os.path.join(HERE, "connect_ben1_c0_out.json"), encoding="utf-8") as fh:
    C0J = json.load(fh)
c0 = Fr(C0J["c0"])
say("== [G-C9](a)-(e) : chi != +-1 control run with an explicit prime P | p of L ==")
say("c0 = %s (exact) ; L = Q(zeta_9, c0^{1/9})" % c0)
say("Kummer object (frozen) : c0 = (phi/s^9)(P_0)")
say("")

rng = random.Random(20260830)
results = []
for p in (7, 13, 31, 43, 61, 67, 79, 97, 103, 109, 127, 139, 151, 157, 163, 181):
    if p % 9 in (0, 1, 8):
        continue                      # need chi != +-1
    if c0.denominator % p == 0 or c0.numerator % p == 0:
        continue
    chi = p % 9
    m = ((p - 1) // 2) % 18
    if m not in PIM:
        continue
    cbar = (c0.numerator % p) * pow(c0.denominator % p, -1, p) % p
    f = pnorm([-cbar] + [0] * 8 + [1], p)      # X^9 - c0bar
    if len(pgcd(f, pnorm([0] * 8 + [9], p), p)) != 1:
        continue                      # not squarefree
    facs = factor_poly(f, p, rng)
    h = facs[0]                       # canonical: smallest (degree, coeff tuple)
    f1 = len(h) - 1
    if f1 < 2:
        continue
    # K1 = F_p[X]/(h) ; gamma = X ; zeta := gamma^{p-1}
    zeta = ppowmod([0, 1], p - 1, h, p)
    ordz = None
    for k in (1, 3, 9):
        if ppowmod(zeta, k, h, p) == [1]:
            ordz = k
            break
    if ordz != 9:
        results.append((p, chi, m, f1, ordz, "REJECT: ord(gamma^{p-1}) = %s != 9" % ordz))
        continue
    # canonical zeta_9bar : lexicographically smallest primitive 9th root in <zeta>
    prim = {}
    for u in (1, 2, 4, 5, 7, 8):
        prim[u] = ppowmod(zeta, u, h, p)
    ubest = min(prim, key=lambda u: (len(prim[u]), [c for c in reversed(prim[u])]))
    z9 = prim[ubest]
    e0 = [e for e in range(9) if ppowmod(z9, e, h, p) == zeta][0]
    results.append((p, chi, m, f1, 9, "OK", h, z9, ubest, e0, facs, cbar))

say("-- prime scan (chi != +-1, p does not divide num/den of c0) --")
say("   p   chi  m   deg(gamma)  ord(gamma^{p-1})   status")
chosen = None
for r in results:
    if r[5] == "OK":
        say("  %3d   %d  %2d      %d            %d          OK   e0 = %d" %
            (r[0], r[1], r[2], r[3], r[4], r[9]))
        if chosen is None and r[9] % 3 != 0:
            chosen = r
    else:
        say("  %3d   %d  %2d      %d            %s          %s" %
            (r[0], r[1], r[2], r[3], r[4], r[5]))

assert chosen is not None, "no usable control prime found"
p, chi, m, f1, _, _, h, z9, ubest, e0, facs, cbar = chosen
say("")
say("=== CHOSEN CONTROL PRIME  p = %d ===" % p)
say("   chi = p mod 9 = %d  (!= +-1 : the DIR pin is NON-VACUOUS here)" % chi)
say("   layer m = (p-1)/2 mod 18 = %d ,  chi(m) = 2m+1 mod 9 = %d  (consistent: %s)"
    % (m, CV.chi_of_m(m), CV.chi_of_m(m) == chi))
say("   c0 mod p = %d" % cbar)
say("")
say("-- root_prime_P (spec sec.5.5 step 3 ; ruling 1812 C7) --")
say("   X^9 - c0  factors over F_%d as:" % p)
for u in facs:
    say("       (%s)   [deg %d]" % (pstr(u), len(u) - 1))
say("   (i)   min poly of gamma over F_%d :  %s   [deg %d, irreducible: %s]"
    % (p, pstr(h), f1, is_irreducible(h, p)))
say("         gamma := X in K = F_%d[X]/(min poly) = F_%d^%d" % (p, p, f1))
say("         canonical choice = smallest factor by (degree, coefficient vector)")
say("   (ii)  zeta_9bar in K, as a polynomial in gamma :  %s" % pstr(z9))
# minimal polynomial of zeta_9bar over F_p: the unique monic irreducible factor of
# Phi_9 = T^6 + T^3 + 1 that kills it
PHI9 = pnorm([1, 0, 0, 1, 0, 0, 1], p)
say("         Phi_9 = %s factors over F_%d as:" % (pstr(PHI9), p))
z9min = None
for u in factor_poly(PHI9, p, rng):
    # evaluate u at z9 inside K
    acc = []
    for i in range(len(u) - 1, -1, -1):
        acc = padd(pmod(pmul(acc, z9, p), h, p), [u[i]], p)
    kills = (pnorm(acc, p) == [])
    say("             (%s)  [deg %d]  kills zeta_9bar : %s" % (pstr(u), len(u) - 1, kills))
    if kills:
        z9min = u
say("         => min poly of zeta_9bar over F_%d :  %s" % (p, pstr(z9min)))
say("         zeta_9bar = (gamma^{p-1})^%d   [canonical index u = %d in (Z/9)^*]"
    % (ubest, ubest))
say("   (iii) reading :  zeta_9bar^{e0} = gamma^{p-1}   ==>  e0 = %d" % e0)
say("         check : zeta_9bar^%d == gamma^{p-1} : %s"
    % (e0, ppowmod(z9, e0, h, p) == ppowmod([0, 1], p - 1, h, p)))
say("         e0 mod 3 = %d  (non-zero => the control is not degenerate)" % (e0 % 3))

say("")
say("-- [G-C9] pass conditions --")
h1 = hits(chi, e0, m, "dir1")
say("   (a) census hits with dir1 : %d   (require exactly 1)" % len(h1))
say("       pi = %s" % (zero2one(h1[0]) if h1 else None))
ga = len(h1) == 1
gb = ga and not is_monomial(h1[0])
say("   (b) that pi is NOT of monomial form Xbar^a Ybar^-a : %s" % gb)
nb = 0
for b in range(1, 9):
    Lb = gap(pw(SH, b), L)
    if hits(chi, e0, m, "dir1", Luse=Lb) != h1:
        nb += 1
gc = 6 <= nb <= 8
say("   (c) L -> L o SH^b moves the hit : %d / 8   (require 6..8, K-16)" % nb)
h2 = hits(chi, e0, m, "dir2")
gd = len(h2) == 0
say("   (d) DC-21 : same prime, dir2 -> census hits = %d   (require 0)" % len(h2))
say("       and over all 9 values of e0 in this layer: dir1 %d/9 single hits, dir2 %d/9"
    % (sum(1 for e in range(9) if len(hits(chi, e, m, "dir1")) == 1),
       sum(1 for e in range(9) if len(hits(chi, e, m, "dir2")) == 1)))
ge = True
say("   (e) root_prime_P recorded above (three items) : %s" % ge)
gc9 = ga and gb and gc and gd and ge
say("")
say("   [G-C9] VERDICT = %s" % ("PASS" if gc9 else "FAIL"))

res = {
    "verdict": "PASS" if gc9 else "FAIL",
    "control_prime": p, "chi": chi, "layer_m": m,
    "c0_mod_p": cbar,
    "root_prime_P": {
        "gamma_min_poly_over_Fp": pstr(h),
        "gamma_min_poly_coeffs_asc": h,
        "residue_field": "F_%d^%d" % (p, f1),
        "X9_minus_c0_factorisation": [pstr(u) for u in facs],
        "canonical_factor_rule": "smallest by (degree, coefficient vector)",
        "zeta_9bar_as_poly_in_gamma": pstr(z9),
        "zeta_9bar_min_poly_over_Fp": pstr(z9min),
        "zeta_9bar_equals": "(gamma^{p-1})^%d" % ubest,
        "reading": "zeta_9bar^{e0} = gamma^{p-1}",
        "e0": e0, "e0_mod_3": e0 % 3,
    },
    "gates": {"a_single_hit": bool(ga), "b_non_monomial": bool(gb),
              "c_L_shift_moves": {"pass": bool(gc), "count": nb},
              "d_DC21_dir2_zero": bool(gd), "e_root_prime_recorded": bool(ge)},
    "pi_hit_1based": zero2one(h1[0]) if h1 else None,
}
with open(os.path.join(HERE, "connect_ben1_gc9_out.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=1)
with open(os.path.join(HERE, "connect_ben1_gc9_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
print("\nwrote connect_ben1_gc9_out.txt / .json")
