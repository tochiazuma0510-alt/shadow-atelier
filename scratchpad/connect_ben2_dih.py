#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben2 -- [CONN-DIH]: eps_D from the dihedral (Chebyshev T_9) side.

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
Spec: scratchpad/connect_spec_v1.md v1.2 (sha16 78da8fa13469955d) sec.4.2, ruling 1814.
Frozen conventions are IMPORTED from scratchpad/connect_ben1_conv.py; nothing is re-declared.

Contents
  D1  exact Chebyshev model, passport, and c_dih = (phi_dih / s^9)(P_0)  [EXACT rationals]
  D2  the census's dihedral window (MakeGn block 1) rebuilt from MakeDn
  D3  mirror pin: the unique g in S_9 inverting both Xbar_dih and Ybar_dih
  D4  L_dih double pin
  D5  (star)_dih solved in D_9 for every layer and every e  -> d_00 as a function of e
  D6  numerical monodromy of the Chebyshev cover ([G-C2] analogue, both mu choices)

Every number printed here is machine-computed; nothing is copied from a document.
"""

import json, os, sys, cmath, math
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as C

OUT = {}
def say(*a):
    print(*a)

# =====================================================================  D1
# ---- exact integer polynomial helpers (dense coefficient lists, ascending)
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def pscal(a, c):
    return [c * x for x in a]

def cheb(n):
    """T_0..T_n with exact integer coefficients (ascending)."""
    T = [[1], [0, 1]]
    while len(T) <= n:
        T.append(padd(pmul([0, 2], T[-1]), pscal(T[-2], -1)))
    return T[n]

T9 = cheb(9)
say("D1  T_9 coefficients (ascending) =", T9)
OUT["T9_coeffs_ascending"] = T9
assert T9 == [0, 9, 0, -120, 0, 432, 0, -576, 0, 256], "Chebyshev recurrence drift"

# passport check: T_9 -/+ 1 factorisations, verified by exact expansion
f_minus = pmul(pmul([-1, 1], pmul([1, 2], [1, 2])), pmul([1, 0, 0, 0], [1, 0, 0, 0]))  # placeholder
# (x-1)*(2x+1)^2*(8x^3-6x+1)^2
A = [-1, 1]
B = pmul([1, 2], [1, 2])
Cc = pmul([1, -6, 0, 8], [1, -6, 0, 8])
prod_minus = pmul(pmul(A, B), Cc)
# (x+1)*(2x-1)^2*(8x^3-6x-1)^2
A2 = [1, 1]
B2 = pmul([-1, 2], [-1, 2])
C2 = pmul([-1, -6, 0, 8], [-1, -6, 0, 8])
prod_plus = pmul(pmul(A2, B2), C2)
T9m1 = padd(T9, [-1])
T9p1 = padd(T9, [1])
ok_m = prod_minus == T9m1
ok_p = prod_plus == T9p1
say("D1  T_9 - 1 == (x-1)(2x+1)^2(8x^3-6x+1)^2 :", ok_m)
say("D1  T_9 + 1 == (x+1)(2x-1)^2(8x^3-6x-1)^2 :", ok_p)
OUT["passport_factorisation_T9_minus_1"] = ok_m
OUT["passport_factorisation_T9_plus_1"] = ok_p
OUT["passport"] = "([9], [2^4,1], [2^4,1])  genus 0"

# ---- c_dih := lim_{s->0} phi/s^9  with s = 1/x the Q-rational local parameter at x = infinity
# s^9 * T_9(1/s) = P(s) = 256 - 576 s^2 + 432 s^4 - 120 s^6 + 9 s^8   (T_9 has only odd terms)
P = [T9[9 - k] for k in range(10)]          # P[k] = coefficient of s^k
say("D1  P(s) = s^9 T_9(1/s) coefficients (ascending) =", P)
OUT["P_of_s_coeffs_ascending"] = P
assert P[0] == 256 and P[1] == 0

def series_ratio(num, den, order):
    """power series of num/den to given order, exact Fractions; den[0] != 0."""
    out = []
    num = [F(x) for x in num] + [F(0)] * (order + 1)
    den = [F(x) for x in den] + [F(0)] * (order + 1)
    for k in range(order + 1):
        acc = num[k] - sum(out[i] * den[k - i] for i in range(k))
        out.append(acc / den[0])
    return out

# mu1 : (inf, 1, -1) -> (0, 1, inf)   phi = 2/(1 + T_9(x)) ,  x = 1/s
#       phi = 2 s^9 / (s^9 + P(s))   =>  phi/s^9 = 2/(s^9 + P(s))
den1 = padd(P, [0] * 9 + [1])
ser1 = series_ratio([2], den1, 11)
c_dih_mu1 = ser1[0]
# mu2 : (inf,-1, 1) -> (0, 1, inf)   phi = 2/(1 - T_9(x))  =>  phi/s^9 = 2/(s^9 - P(s))
den2 = padd(pscal(P, -1), [0] * 9 + [1])
ser2 = series_ratio([2], den2, 11)
c_dih_mu2 = ser2[0]
say("D1  mu1: phi = 2/(1+T_9(x)) ,  c_dih = lim phi/s^9 =", c_dih_mu1)
say("D1  mu2: phi = 2/(1-T_9(x)) ,  c_dih = lim phi/s^9 =", c_dih_mu2)
OUT["c_dih_mu1"] = str(c_dih_mu1)
OUT["c_dih_mu2"] = str(c_dih_mu2)
OUT["c_dih_mu1_series_phi_over_s9"] = [str(x) for x in ser1]
assert c_dih_mu1 == F(1, 128) and c_dih_mu2 == F(-1, 128)

def cube_class_2adic(q):
    """q = +- 2^a * (other primes); return the class of q in Q^x/(Q^x)^3 as a
    dict prime -> exponent mod 3 (sign dropped: -1 = (-1)^3)."""
    n, d = abs(q.numerator), abs(q.denominator)
    fac = {}
    for p in (2, 3, 5, 7, 11, 13):
        e = 0
        while n % p == 0:
            n //= p; e += 1
        while d % p == 0:
            d //= p; e -= 1
        if e:
            fac[p] = e
    assert n == 1 and d == 1, ("unfactored part", n, d)
    return fac

fac_dih = cube_class_2adic(c_dih_mu1)
say("D1  c_dih factorisation =", fac_dih, " -> class mod cubes: 2^%d" % (fac_dih[2] % 3),
    " ; mod 9th powers: 2^%d" % (fac_dih[2] % 9))
OUT["c_dih_factorisation"] = {str(k): v for k, v in fac_dih.items()}
OUT["c_dih_class_mod_cubes"] = pow(2, fac_dih[2] % 3)
OUT["c_dih_class_mod_9th"] = pow(2, fac_dih[2] % 9)
OUT["frame_ledger_c_dih"] = ("c_dih = (phi_dih/s^9)(P_0) with phi_dih the Belyi map whose "
                             "TOTALLY RAMIFIED point sits over 0 and s = 1/x. This is the "
                             "Lemma-BR c_0 frame, and it coincides with convention D's "
                             "u := lim_{s->0} t/s^n because there t IS phi_dih. NOT the u_0 frame.")

# BR-1 well-definedness: s -> lambda s + O(s^2) sends c -> c lambda^-9
lam = F(3, 5)
den1b = [F(x) for x in den1]
# phi expressed in s' = lam*s : phi/s'^9 = (phi/s^9) * lam^-9
say("D1  BR-1: c_dih(s -> %s s) = c_dih * lambda^-9 = %s  (class unchanged mod 9th powers)"
    % (lam, c_dih_mu1 * lam ** -9))
OUT["BR1_lambda_check"] = str(c_dih_mu1 * lam ** -9)

# =====================================================================  D2
say("")
r = C.SH                                   # MakeDn(9)[1] : j -> j+1        (0-based)
sref = C.INVL                              # MakeDn(9)[2] : j -> -j
XD = r                                     # MakeGn: x block1 = r
YD = C.gap(sref, r)                        # MakeGn: y block1 = s*r  (GAP order)  = paper "rs"
ZD = C.inv(C.gap(YD, XD))                  # census relator z = (y*x)^-1
say("D2  Xbar_dih = r         =", C.zero2one(XD), " order", C.order(XD), " type", C.cycle_type(XD))
say("D2  Ybar_dih = s*r (GAP) =", C.zero2one(YD), " order", C.order(YD), " type", C.cycle_type(YD))
say("D2  z_dih  = (y*x)^-1    =", C.zero2one(ZD), " order", C.order(ZD), " type", C.cycle_type(ZD))
D9 = set()
for a in range(9):
    for e in range(2):
        D9.add(C.gap(C.pw(r, a), C.pw(sref, e)))
say("D2  |<r,s>| =", len(D9), "  z*y*x == id :", C.prod(ZD, YD, XD) == C.ID,
    "  <Xd,Yd> == D9 :", len(D9) == 18)
OUT["Xbar_dih"] = C.zero2one(XD)
OUT["Ybar_dih"] = C.zero2one(YD)
OUT["z_dih"] = C.zero2one(ZD)
OUT["cycle_types"] = {"Xbar_dih": list(C.cycle_type(XD)), "Ybar_dih": list(C.cycle_type(YD)),
                      "z_dih": list(C.cycle_type(ZD))}
OUT["D9_order"] = len(D9)
OUT["zyx_is_id"] = C.prod(ZD, YD, XD) == C.ID

def d9coords(p):
    """D972D9Coordinates: return [a,e] with p = r^a * s^e  (GAP product)."""
    for a in range(9):
        for e in range(2):
            if p == C.gap(C.pw(r, a), C.pw(sref, e)):
                return [a, e]
    raise ValueError("not in D9")

OUT["d9coords_selftest"] = {"r": d9coords(r), "s": d9coords(sref),
                            "Ybar_dih": d9coords(YD), "z_dih": d9coords(ZD)}
say("D2  D972D9Coordinates:  r ->", d9coords(r), " s ->", d9coords(sref),
    " Ybar_dih ->", d9coords(YD), " z_dih ->", d9coords(ZD))

# =====================================================================  D3  mirror pin
say("")
import itertools
mir = []
for perm in itertools.permutations(range(9)):
    g = tuple(perm)
    if C.cj(XD, g) == C.inv(XD) and C.cj(YD, g) == C.inv(YD):
        mir.append(g)
say("D3  #{g in S_9 : Xd^g = Xd^-1 and Yd^g = Yd^-1} =", len(mir))
assert len(mir) == 1
RMIR_D = mir[0]
say("D3  rho_mir_dih =", C.zero2one(RMIR_D), " == Ybar_dih :", RMIR_D == YD,
    " D9 coords", d9coords(RMIR_D))
OUT["rho_mir_dih"] = C.zero2one(RMIR_D)
OUT["rho_mir_dih_count_in_S9"] = len(mir)
OUT["rho_mir_dih_equals_Ybar_dih"] = (RMIR_D == YD)

# =====================================================================  D4  L_dih
Ls_i = [g for g in (tuple(p) for p in itertools.permutations(range(9)))
        if C.cj(C.SH, g) == XD]
Ls_ii = [g for g in Ls_i if C.cj(C.INVL, g) == RMIR_D]
say("D4  L_dih: pin (i) alone ->", len(Ls_i), " ; pin (i)+(ii) ->", len(Ls_ii))
assert len(Ls_ii) == 1
LD = Ls_ii[0]
say("D4  L_dih =", C.zero2one(LD), "  = SH^b with b =",
    [b for b in range(9) if C.pw(C.SH, b) == LD])
OUT["L_dih"] = C.zero2one(LD)
OUT["L_dih_pin_i_count"] = len(Ls_i)
OUT["L_dih_pin_i_ii_count"] = len(Ls_ii)
OUT["L_dih_is_SH_power"] = [b for b in range(9) if C.pw(C.SH, b) == LD]
Y_geom_dih = C.prod(LD, YD, C.inv(LD))
X_geom_dih = C.prod(LD, XD, C.inv(LD))
say("D4  PREDICTION  X_geom_dih (= m(gamma_0) on BR labels) =", C.zero2one(X_geom_dih),
    " == SH :", X_geom_dih == C.SH)
say("D4  PREDICTION  Y_geom_dih (= m(gamma_1) on BR labels) =", C.zero2one(Y_geom_dih),
    " == INV :", Y_geom_dih == C.INVL)
OUT["X_geom_dih_predicted"] = C.zero2one(X_geom_dih)
OUT["Y_geom_dih_predicted"] = C.zero2one(Y_geom_dih)
OUT["Y_geom_dih_equals_INV"] = (Y_geom_dih == C.INVL)

# =====================================================================  D5  (star)_dih
say("")
def rho_dih(chi, e, L=LD):
    base = tuple((chi * j - e) % 9 for j in range(9))
    return C.prod(C.inv(L), base, L)

def solve_star_dih(chi_int, e, reading="B", direction="dir1", L=LD, Y=YD, X=XD):
    """Return the list of pi in D_9 solving the (star)_dih equation, and the rotations."""
    rho = rho_dih(chi_int % 9, e, L)
    rhs = C.cj(Y, rho) if direction == "dir1" else C.cj(Y, C.inv(rho))
    Ychi = Y if (chi_int % 2 == 1) else C.ID       # chi in Zhat^x is ODD; Y has order 2
    sols = []
    for pi in D9:
        lhs = C.prod(pi, Ychi, C.inv(pi)) if reading == "B" else C.prod(C.inv(pi), Ychi, pi)
        if lhs == rhs:
            sols.append(pi)
    rots = [p for p in sols if d9coords(p)[1] == 0]
    return sols, rots

# the x-equation is an independent gate (non-vacuous for chi != +-1):  m(sigma x) = Xbar^chi
xgate = {}
for m in [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17]:
    chi = 2 * m + 1
    ok = all(C.cj(XD, rho_dih(chi % 9, e)) == C.pw(XD, chi % 9) for e in range(9))
    xgate[m] = ok
say("D5  x-equation gate  rho^-1 Xbar_dih rho == Xbar_dih^chi  for all e :", xgate)
OUT["x_equation_gate_dir1"] = xgate
xgate2 = {}
for m in [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17]:
    chi = 2 * m + 1
    ok = all(C.cj(XD, C.inv(rho_dih(chi % 9, e))) == C.pw(XD, chi % 9) for e in range(9))
    xgate2[m] = ok
say("D5  x-equation gate under dir2                                :", xgate2)
OUT["x_equation_gate_dir2"] = xgate2

tab = {}
for m in [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17]:
    chi = 2 * m + 1
    row = {}
    for e in range(9):
        sols, rots = solve_star_dih(chi, e)
        assert len(rots) == 1, (m, e, len(sols), len(rots))
        row[e] = d9coords(rots[0])[0]
    tab[m] = row
say("D5  d_00 as a function of e_dih  (reading B x dir1):")
for m in sorted(tab):
    chi = (2 * m + 1) % 9
    pred = {e: e for e in range(9)}
    say("      m=%2d chi=%d  d00 =" % (m, chi), [tab[m][e] for e in range(9)],
        "  == e_dih :", tab[m] == pred)
OUT["d00_table_B_dir1"] = {str(k): [v[e] for e in range(9)] for k, v in tab.items()}
OUT["d00_closed_form_B_dir1"] = ("d_00 = e_dih (mod 9) in ALL 12 layers -- the chi-dependence "
                                 "cancels because L_dih = SH^5 satisfies 10 = 1 mod 9; "
                                 "paper derivation: rho: j -> chi j + 5(1-chi) - e, "
                                 "rho^-1 Ybar_dih rho : j -> 1 - 2e - j, "
                                 "pi = r^a : j -> 1 - 2a - j  =>  a = e.")
OUT["d00_closed_form_holds"] = all(tab[m] == {e: e for e in range(9)} for m in tab)
say("D5  closed form d_00 = e_dih (mod 9) holds in all 12 layers :",
    OUT["d00_closed_form_holds"])
say("D5  MEASUREMENT LAYERS (chi = 1, m = 0 and m = 9):  d_00 =",
    [tab[9][e] for e in range(9)], " == e_dih :", [tab[9][e] for e in range(9)] == list(range(9)))
OUT["d00_at_chi1_equals_e"] = [tab[9][e] for e in range(9)] == list(range(9))

# variants: dir2, reading A, and the OTHER reflection as Ybar (chi = 19 = the measurement value)
var = {}
for rd, dr in (("B", "dir1"), ("B", "dir2"), ("A", "dir1"), ("A", "dir2")):
    v = []
    for e in range(9):
        sols, rots = solve_star_dih(19, e, reading=rd, direction=dr)
        v.append(d9coords(rots[0])[0] if len(rots) == 1 else None)
    var[rd + "_" + dr] = v
say("D5  chi=19 (measurement): d_00(e) for the 4 reading x direction combinations")
for k, v in var.items():
    say("      %-8s" % k, v)
OUT["d00_four_combinations_chi19"] = var

# robustness: use z_dih instead of Ybar_dih as the second generator (the 1 <-> inf swap)
v = []
for e in range(9):
    sols, rots = solve_star_dih(19, e, Y=ZD)
    v.append(d9coords(rots[0])[0] if len(rots) == 1 else None)
say("D5  robustness: (star)_dih with Y := z_dih (1 <-> inf label swap) : d_00(e) =", v)
OUT["d00_with_z_as_Y_chi19"] = v
# robustness: shift L by SH^b
vb = {}
for b in range(9):
    L2 = C.pw(C.SH, b)
    vv = []
    for e in range(9):
        sols, rots = solve_star_dih(19, e, L=L2)
        vv.append(d9coords(rots[0])[0] if len(rots) == 1 else None)
    vb[b] = vv
say("D5  robustness: L_dih -> SH^b, chi=19 : d_00(e) identical for all b :",
    all(vb[b] == vb[0] for b in range(9)))
OUT["d00_L_shift_invariant_chi19"] = all(vb[b] == vb[0] for b in range(9))
vb37 = {}
for b in range(9):
    L2 = C.pw(C.SH, b)
    vv = []
    for e in range(9):
        sols, rots = solve_star_dih(7, e, L=L2)     # chi = 7 : a chi != +-1 layer
        vv.append(d9coords(rots[0])[0] if len(rots) == 1 else None)
    vb37[b] = vv
say("D5  control: chi=7, L -> SH^b : d_00(e) identical for all b :",
    all(vb37[b] == vb37[0] for b in range(9)), " values:", vb37[0])
OUT["d00_L_shift_invariant_chi7"] = all(vb37[b] == vb37[0] for b in range(9))

# =====================================================================  D6  numerical monodromy
say("")
import numpy as np

ZETA9 = cmath.exp(2j * cmath.pi / 9)

def fibre(w):
    """roots of T_9(x) - w = 0 (numpy wants descending coefficients)."""
    co = list(T9)
    co[0] -= w
    return np.roots(list(reversed(co)))

def w_of_t(t, mu):
    return (2.0 / t - 1.0) if mu == 1 else (1.0 - 2.0 / t)

def match(prev, new):
    """nearest-neighbour matching with a no-swap margin test; returns (order, worst_ratio)."""
    used, out, worst = [False] * len(new), [], 0.0
    for p in prev:
        ds = sorted(range(len(new)), key=lambda i: abs(new[i] - p))
        first = next(i for i in ds if not used[i])
        rest = [i for i in ds if not used[i] and i != first]
        if rest:
            ratio = abs(new[first] - p) / max(abs(new[rest[0]] - p), 1e-300)
            worst = max(worst, ratio)
        used[first] = True
        out.append(new[first])
    return out, worst

def track(pts, path, mu, nmin=32):
    """follow the labelled fibre along a path given as a list of t-values."""
    cur = list(pts)
    worst = 0.0
    steps = 0
    for k in range(len(path) - 1):
        t0, t1 = path[k], path[k + 1]
        n = nmin
        while True:
            ok, trial, wloc = True, list(cur), 0.0
            for i in range(1, n + 1):
                t = t0 + (t1 - t0) * i / n
                nf = list(fibre(w_of_t(t, mu)))
                trial, wl = match(trial, nf)
                wloc = max(wloc, wl)
                if wl > 0.5:
                    ok = False
                    break
            if ok or n > 4096:
                cur = trial
                worst = max(worst, wloc)
                steps += n
                break
            n *= 2
    return cur, worst, steps

def label_at(t, mu, cdih):
    """label the fibre at small real t>0 via Lemma BR: s_j = zeta^j c^{-1/9} t^{1/9}."""
    c19 = (abs(cdih)) ** (1.0 / 9.0)
    if cdih < 0:
        c19 = -c19                     # the REAL 9th root (corollary BR-3)
    xs = fibre(w_of_t(t, mu))
    t19 = t ** (1.0 / 9.0)
    out = [None] * 9
    margins = []
    for x in xs:
        ratio = (1.0 / x) * c19 / t19          # should be zeta_9^j
        ang = cmath.phase(ratio) % (2 * cmath.pi)
        j = int(round(ang / (2 * cmath.pi / 9))) % 9
        err = [abs(ratio - ZETA9 ** k) for k in range(9)]
        srt = sorted(err)
        margins.append(srt[1] / max(srt[0], 1e-300))
        assert out[j] is None, "label collision"
        out[j] = x
    return out, min(margins)

def perm_of(before, after, tol=1e-6):
    """permutation p with p[j] = j' meaning label j moves to the position of label j'."""
    p = []
    for j in range(9):
        ds = [abs(after[j] - before[k]) for k in range(9)]
        k = min(range(9), key=lambda i: ds[i])
        srt = sorted(ds)
        assert srt[1] / max(srt[0], 1e-300) > 4.0, ("ambiguous endpoint match", j, srt[:2])
        p.append(k)
    return tuple(p)

res6 = {}
for mu, cdih in ((1, float(c_dih_mu1)), (2, float(c_dih_mu2))):
    tstart, tstar = 1e-18, 0.2
    lab, marg = label_at(tstart, mu, cdih)
    path0 = [tstart * (10 ** (k / 4.0)) for k in range(0, 4 * 18 + 1)]
    path0 = [p for p in path0 if p < tstar] + [tstar]
    base, w0, st0 = track(lab, path0, mu)
    # gamma_0 : t* -> 0.05 , circle |t| = 0.05 ccw , back
    r0 = 0.05
    g0 = [tstar, r0] + [r0 * cmath.exp(2j * cmath.pi * i / 64) for i in range(1, 65)] + [tstar]
    e0pts, w1, st1 = track(base, g0, mu)
    m_g0 = perm_of(base, e0pts, )
    # gamma_1 : t* -> 1-0.1 , circle |t-1| = 0.1 from pi to 3pi , back
    r1 = 0.1
    g1 = [tstar, 1 - r1] + [1 + r1 * cmath.exp(1j * (cmath.pi + 2 * cmath.pi * i / 64))
                            for i in range(1, 65)] + [1 - r1, tstar]
    e1pts, w2, st2 = track(base, g1, mu)
    m_g1 = perm_of(base, e1pts)
    # complex conjugation on the fibre at the rational base point
    cc = []
    for j in range(9):
        z = base[j].conjugate()
        k = min(range(9), key=lambda i: abs(base[i] - z))
        cc.append(k)
    cc = tuple(cc)
    res6[mu] = {
        "c_dih": str(c_dih_mu1 if mu == 1 else c_dih_mu2),
        "labelling_min_margin": marg,
        "m_gamma_0": C.zero2one(m_g0), "m_gamma_0_is_SH": m_g0 == C.SH,
        "m_gamma_1": C.zero2one(m_g1), "m_gamma_1_is_INV": m_g1 == C.INVL,
        "m_gamma_1_reflection_c": [c for c in range(9)
                                   if m_g1 == tuple((c - j) % 9 for j in range(9))],
        "complex_conjugation": C.zero2one(cc), "cc_is_INV": cc == C.INVL,
        "worst_swap_ratio": max(w0, w1, w2), "steps": st0 + st1 + st2,
    }
    say("D6  mu=%d  c_dih=%s  label margin %.3e" % (mu, res6[mu]["c_dih"], marg))
    say("      m(gamma_0) =", res6[mu]["m_gamma_0"], " == SH :", res6[mu]["m_gamma_0_is_SH"])
    say("      m(gamma_1) =", res6[mu]["m_gamma_1"], " == INV :", res6[mu]["m_gamma_1_is_INV"],
        " reflection j -> c-j with c =", res6[mu]["m_gamma_1_reflection_c"])
    say("      complex conjugation =", res6[mu]["complex_conjugation"],
        " == INV :", res6[mu]["cc_is_INV"])
    say("      worst swap ratio %.4f over %d steps" % (res6[mu]["worst_swap_ratio"],
                                                       res6[mu]["steps"]))
OUT["numerical_monodromy"] = res6
OUT["G_C2_dih_verdict"] = ("PASS" if any(res6[mu]["m_gamma_0_is_SH"] and res6[mu]["m_gamma_1_is_INV"]
                                         and res6[mu]["cc_is_INV"] for mu in res6) else "FAIL")
say("D6  [G-C2]_dih (Y_geom_dih = INV reproduced by numerical monodromy) :",
    OUT["G_C2_dih_verdict"])

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "connect_ben2_dih_out.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, sort_keys=True, ensure_ascii=False)
say("\nwrote connect_ben2_dih_out.json")
