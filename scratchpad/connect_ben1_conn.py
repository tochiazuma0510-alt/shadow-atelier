#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- [G-C2] : NUMERICAL ANALYTIC CONTINUATION.

The only true calibration of the CONNECT campaign (spec v1.2 sec.5.2', ruling 1813).
Independently tests the two OUT-OF-CODE steps of T-2 (UC-3''):
   (i) the mirror pin's geometry (complex conjugation = rho_mir),
  (ii) the GT normalisation  x = gamma_0.

What it does
------------
Base point  t* in (0,1) cap Q.  Fibre of phi over t* = 9 points of X.
The 9 points are LABELLED by j in Z/9 through the tangential-base-point
asymptotics of Lemma BR:
        s_j = zeta_9^j * c0^{-1/9} * t^{1/9} + O(t^{2/9})        (s = X2/X1)
read at a tiny t_start > 0 and transported to t* along (0,1).
Then the loops gamma_0 (around 0) and gamma_1 (around 1) are traversed
counter-clockwise and the resulting permutations of the labels are compared with
        m(gamma_0) = SH = (j -> j+1)                    [Lemma BR, by construction]
        m(gamma_1) = Y_geom = (4,8,9,6,7,2,1,3,5)       [PRE-REGISTERED prediction P-CONN-D]

Path convention (FROZEN, spec sec.3.2 "orientation"):
  * zeta_9 = exp(2*pi*i/9); every loop is traversed COUNTER-CLOCKWISE (positive).
  * gamma_0 : t* --(real segment)--> r0 ; circle |t| = r0 , arg 0 -> 2*pi ; back.
  * gamma_1 : t* --(real segment)--> 1-r1 ; circle |t-1| = r1 , arg pi -> 3*pi ; back.
    (i.e. both circles are entered from the side facing t*, along the real axis,
     so the two loops are the standard free generators of pi_1(P^1-{0,1,inf}, t*).)
  * No path goes near a branch point: phi is a Belyi map, so the covering is
    unramified over C - {0,1}; the only other hazard is the CHART-ESCAPE at
    t = phi(R) = 2 (exact, connect_ben1_c0), which every path here avoids.

Conventions are imported from connect_ben1_conv.py ONLY.
"""
import json, os, sys, time
from fractions import Fraction as Fr
from mpmath import mp, mpf, mpc, exp, pi, sqrt, fabs, matrix, lu_solve, polyval

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV

HERE = os.path.dirname(os.path.abspath(__file__))
mp.dps = 60

# ------------------------------------------------------------------- frozen
T_STAR = Fr(1, 5)          # base point (rational, in (0,1), off the S3 orbit {2,1/2,-1})
T_START = mpf(10) ** -18    # labelling point (tiny, positive real)
R0 = 0.05                   # radius of the circle around 0
R1 = 0.10                   # radius of the circle around 1
ORIENT = "counter-clockwise (positive), zeta_9 = exp(2*pi*i/9)"

OUT = []
def say(*a):
    ln = " ".join(str(x) for x in a)
    OUT.append(ln)
    print(ln)


# ------------------------------------------------ exact model / exact series
M = CV.load_exact_model()
KK = mpf(int(M["k"]))
with open(os.path.join(HERE, "connect_ben1_c0_out.json"), encoding="utf-8") as fh:
    C0J = json.load(fh)
BR = C0J["P0_branch_series_in_s"]
c0 = Fr(C0J["c0"])
SER_X2 = [mpf(Fr(x).numerator) / mpf(Fr(x).denominator) for x in BR["X2_over_X1"]]
SER_X3 = [mpf(Fr(x).numerator) / mpf(Fr(x).denominator) for x in BR["X3_over_X1"]]
SER_X4 = [mpf(Fr(x).numerator) / mpf(Fr(x).denominator) for x in BR["X4_over_X1"]]
SER_PH = [mpf(Fr(x).numerator) / mpf(Fr(x).denominator) for x in BR["phi"]]


def sev(coef, s):
    r = mpc(0)
    for c in reversed(coef):
        r = r * s + c
    return r


def sevd(coef, s):
    r = mpc(0)
    for n in range(len(coef) - 1, 0, -1):
        r = r * s + coef[n] * n
    return r


# ------------------------------------------------- the fibre system in chart X4=1
# The tracking core runs in IEEE double complex.  This is ample: the fibre points
# are O(1)-separated at t*, the Newton system is well conditioned away from the
# branch points {0,1} and the chart-escape t=2, and every acceptance test below is
# RELATIVE.  The seed labelling and the final cross-check are done in mpmath.
KD = float(int(M["k"]))


def _sys(t, a, v, b):
    """residual, Jacobian entries and dF/dt of the fibre system."""
    f1 = 8 * a * b + 6 * b * b - 8 * v * v + 6 * v - 9
    f2 = 32 * a * a + 54 * b * b - 32 * v ** 3 - 48 * v * v - 54 * v - 45
    Baff = (256 * a ** 3 + 1152 * a * v * v + 432 * a * v + 540 * a
            + 108 * b ** 3 + 432 * b * v * v - 648 * b * v + 1539 * b - 1728)
    f3 = KD - t * Baff
    J = (8 * b, -16 * v + 6, 8 * a + 12 * b,
         64 * a, -96 * v * v - 96 * v - 54, 108 * b,
         -t * (768 * a * a + 1152 * v * v + 432 * v + 540),
         -t * (2304 * a * v + 432 * a + 864 * b * v - 648 * b),
         -t * (324 * b * b + 432 * v * v - 648 * v + 1539))
    return (f1, f2, f3), J, Baff


def _solve3(J, r):
    a11, a12, a13, a21, a22, a23, a31, a32, a33 = J
    r1, r2, r3 = r
    c1, c2, c3 = a22 * a33 - a23 * a32, a23 * a31 - a21 * a33, a21 * a32 - a22 * a31
    det = a11 * c1 + a12 * c2 + a13 * c3
    if det == 0:
        return None
    return ((r1 * c1 + r2 * (a13 * a32 - a12 * a33) + r3 * (a12 * a23 - a13 * a22)) / det,
            (r1 * c2 + r2 * (a11 * a33 - a13 * a31) + r3 * (a13 * a21 - a11 * a23)) / det,
            (r1 * c3 + r2 * (a12 * a31 - a11 * a32) + r3 * (a11 * a22 - a12 * a21)) / det)


def tangent(t, p):
    """dp/dt along the fibre:  J * dp/dt = (0, 0, B_aff)."""
    _, J, Baff = _sys(t, *p)
    return _solve3(J, (0j, 0j, Baff))


def newton(t, p, maxit=40, tol=1e-12, floor=1e-6):
    """Newton on (Q_aff, C_aff, k - t*B_aff) in double complex; Cramer 3x3.

    Accepts either (i) a correction below `tol` (relative), or (ii) a STALL at the
    double-precision roundoff floor: the correction stopped shrinking while already
    below `floor`.  (ii) is what actually happens near t = 1, where the residual
    cannot be pushed below ~1e-13 in double.
    """
    a, v, b = p
    prev = float("inf")
    for it in range(1, maxit + 1):
        F, J, _ = _sys(t, a, v, b)
        d = _solve3(J, (-F[0], -F[1], -F[2]))
        if d is None:
            return None, it
        a, v, b = a + d[0], v + d[1], b + d[2]
        nd = max(abs(d[0]), abs(d[1]), abs(d[2]))
        sc = max(1.0, abs(a), abs(v), abs(b))
        r = nd / sc
        if r < tol:
            return (a, v, b), it
        if r < floor and r > 0.5 * prev:
            return (a, v, b), it          # stalled at the roundoff floor: accept
        prev = r
    return None, maxit


def dist(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]), abs(p[2] - q[2]))


def newton_mp(t, p, maxit=60):
    """high-precision refinement of one fibre point (used for the cross-check)."""
    a, v, b = mpc(p[0]), mpc(p[1]), mpc(p[2])
    T = mpc(t)
    for _ in range(maxit):
        f1 = 8 * a * b + 6 * b * b - 8 * v * v + 6 * v - 9
        f2 = 32 * a * a + 54 * b * b - 32 * v ** 3 - 48 * v * v - 54 * v - 45
        Baff = (256 * a ** 3 + 1152 * a * v * v + 432 * a * v + 540 * a
                + 108 * b ** 3 + 432 * b * v * v - 648 * b * v + 1539 * b - 1728)
        f3 = KK - T * Baff
        J = matrix(3, 3)
        J[0, 0] = 8 * b
        J[0, 1] = -16 * v + 6
        J[0, 2] = 8 * a + 12 * b
        J[1, 0] = 64 * a
        J[1, 1] = -96 * v * v - 96 * v - 54
        J[1, 2] = 108 * b
        J[2, 0] = -T * (768 * a * a + 1152 * v * v + 432 * v + 540)
        J[2, 1] = -T * (2304 * a * v + 432 * a + 864 * b * v - 648 * b)
        J[2, 2] = -T * (324 * b * b + 432 * v * v - 648 * v + 1539)
        d = lu_solve(J, -matrix([f1, f2, f3]))
        a, v, b = a + d[0], v + d[1], b + d[2]
        if max(fabs(d[0]), fabs(d[1]), fabs(d[2])) < mpf(10) ** (-(mp.dps - 8)):
            break
    return (a, v, b)


def minsep(pts):
    m = None
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = dist(pts[i], pts[j])
            m = d if m is None else min(m, d)
    return m


# ------------------------------------------------- labelling at the tangential bp
ZETA9 = exp(2j * pi / 9)
# Lemma BR / corollary BR-3: c0^{1/9} := the REAL 9th root (c0 < 0 => negative).
C0_ROOT9 = -((mpf(-c0.numerator) / mpf(c0.denominator)) ** (mpf(1) / 9))


def seed_labels(t):
    """9 fibre points at t, labelled j = 0..8 by  s_j ~ zeta_9^j c0^{-1/9} t^{1/9}."""
    t19 = t ** (mpf(1) / 9)
    ss, margins = [], []
    for j in range(9):
        s0 = ZETA9 ** j * t19 / C0_ROOT9
        s = s0
        for _ in range(60):
            f = sev(SER_PH, s) - t
            d = f / sevd(SER_PH, s)
            s = s - d
            if fabs(d) < fabs(s) * mpf(10) ** (-(mp.dps - 12)):
                break
        ss.append(s)
        r = s * C0_ROOT9 / t19          # must be ~ zeta_9^j
        d_own = fabs(r - ZETA9 ** j)
        d_oth = min(fabs(r - ZETA9 ** k) for k in range(9) if k != j)
        margins.append((d_own, d_oth))
    pts = []
    for s in ss:
        x2, x3, x4 = sev(SER_X2, s), sev(SER_X3, s), sev(SER_X4, s)
        pts.append((complex(1 / x4), complex(x2 / x4), complex(x3 / x4)))
    fixed = []
    for p in pts:
        q, it = newton(complex(t), p)
        assert q is not None, "seed Newton failed"
        fixed.append(q)
    return fixed, ss, margins


# ------------------------------------------------------------- path tracking
def track(pts, tpath, tag, log, h0=None):
    """tpath: callable u in [0,1] -> t.  Adaptive continuation of all 9 points.

    NO-SWAP criterion (the thing that makes the continuation rigorous in practice):
    after each accepted step, every new point must be closer to its OWN predecessor
    than to any other predecessor by a factor >= SWAP_MARGIN.  A step that does not
    meet this is rejected and the step size halved.
    """
    SWAP_MARGIN = 4.0
    u = 0.0
    h = 1.0 / 256 if h0 is None else h0
    steps, hmin, worst = 0, 1.0, 0.0
    t1 = tpath(u)
    while u < 1:
        h = min(h, 1 - u)
        t2 = tpath(u + h)
        dt = t2 - t1
        cand, ok, why = [], True, ""
        for p in pts:
            tg = tangent(t1, p)                       # first-order predictor
            p0 = p if tg is None else (p[0] + tg[0] * dt, p[1] + tg[1] * dt,
                                       p[2] + tg[2] * dt)
            q, it = newton(t2, p0, maxit=20)
            if q is None or it > 12:
                ok, why = False, ("newton(None)" if q is None else "newton(it=%d)" % it)
                break
            cand.append(q)
        r = 0.0
        if ok:
            for i in range(9):
                d_own = dist(cand[i], pts[i])
                d_oth = min(dist(cand[i], pts[j]) for j in range(9) if j != i)
                if d_own * SWAP_MARGIN > d_oth:
                    ok, why = False, ("swap(i=%d own=%.3e oth=%.3e)" % (i, d_own, d_oth))
                    break
                r = max(r, d_own * SWAP_MARGIN / d_oth)
        if not ok:
            h = h / 2
            assert h > 1e-12, ("%s: step collapsed at u=%.6f  t=%s  reason=%s  "
                               "max|a|=%.4g max|v|=%.4g minsep=%.4g"
                               % (tag, u, t2, why, max(abs(p[0]) for p in pts),
                                  max(abs(p[1]) for p in pts), minsep(pts)))
            continue
        pts = cand
        u = u + h
        t1 = t2
        steps += 1
        hmin = min(hmin, h)
        worst = max(worst, r)
        if r < 0.25:
            h = h * 2
    log.append({"path": tag, "steps": steps, "h_min": "%.3e" % hmin,
                "worst_swap_ratio": "%.4f" % worst,
                "min_sep_end": "%.6e" % minsep(pts)})
    return pts


def match(pts_end, pts_ref, tag):
    """permutation p: label j -> label of the endpoint (0-based image tuple)."""
    im, quality = [], []
    for j in range(9):
        ds = sorted(range(9), key=lambda k: dist(pts_end[j], pts_ref[k]))
        d0 = dist(pts_end[j], pts_ref[ds[0]])
        d1 = dist(pts_end[j], pts_ref[ds[1]])
        im.append(ds[0])
        quality.append((d0, d1))
    assert sorted(im) == list(range(9)), "%s: matching is not a permutation: %s" % (tag, im)
    return tuple(im), quality


import cmath


def seg(t1, t2):
    t1, t2 = complex(t1), complex(t2)
    return lambda u: t1 + (t2 - t1) * u


def geo(t1, t2):
    """geometric (multiplicative) path -- used only on the positive real axis,
    where it is homotopic to the straight segment inside (0,1)."""
    L1, L2 = cmath.log(complex(t1)), cmath.log(complex(t2))
    return lambda u: cmath.exp(L1 + (L2 - L1) * u)


def circ(c, r, a1, a2):
    c, r, a1, a2 = complex(c), float(r), float(a1), float(a2)
    return lambda u: c + r * cmath.exp(1j * (a1 + (a2 - a1) * u))


def concat(paths):
    n = len(paths)
    def f(u):
        i = min(int(u * n), n - 1)
        return paths[i](u * n - i)
    return f


# =============================================================================
say("== [G-C2] numerical analytic continuation ==")
say("precision mp.dps =", mp.dps)
say("exact model: phi = %s * X4^3 / B  on  X = {Q=0} cap {C=0}  (ben5 cert %s)"
    % (M["k"], CV.sha16(CV.BEN5)))
say("c0 = %s (exact, connect_ben1_c0) ; c0^{1/9} := REAL 9th root = %s   [corollary BR-3]"
    % (c0, mp.nstr(C0_ROOT9, 20)))
say("orientation (FROZEN):", ORIENT)
say("t_start = %s   t* = %s   r0 = %s   r1 = %s" % (mp.nstr(T_START, 5), T_STAR, R0, R1))
say("chart-escape locus t = phi(R) = %s : avoided by every path" % C0J["phi_at_R"])

t0 = time.time()
say("")
say("-- step 1 : label the fibre at the tangential base point (t_start) --")
pts0, ss, margins = seed_labels(T_START)
say("   j   s_j*c0^(1/9)/t^(1/9)  (must be zeta_9^j)     |dev|        |next zeta|/|dev|")
for j in range(9):
    r = ss[j] * C0_ROOT9 / T_START ** (mpf(1) / 9)
    d0, d1 = margins[j]
    say("   %d   %s   %s   %s" % (j, mp.nstr(r, 12), mp.nstr(d0, 6),
                                  mp.nstr(d1 / d0, 8)))
lab_ok = all(m[1] / m[0] > 10 ** 6 for m in margins)
say("   labelling unambiguous (margin ratio > 1e6 for all j) :", lab_ok)

log = []
say("")
say("-- step 2 : transport labels from t_start to t* along the positive real axis --")
tstar = float(T_STAR)
base = track(pts0, geo(complex(T_START), tstar), "t_start -> t* (geometric, in (0,1))",
             log, h0=1.0 / 4096)
say("   ", log[-1])
say("   fibre over t* = %s  (v = X2/X4) :" % T_STAR)
base_mp = [newton_mp(mpf(T_STAR.numerator) / mpf(T_STAR.denominator), p) for p in base]
for j in range(9):
    say("     j=%d  v = %s" % (j, mp.nstr(base_mp[j][1], 22)))

# independent cross-check against the ben6-certified fibre polynomial at t*=1/5
with open(CV.rpath(CV.BEN6), encoding="utf-8") as fh:
    b6 = json.load(fh)
fp = b6["part_CONN1"]["fibre_polynomials"]["1/5"]
cf = [mpf(c) for c in fp["coeffs_desc"]]
resid = [fabs(polyval(cf, base_mp[j][1])) for j in range(9)]
scale = sum(fabs(c) for c in cf)
say("   [cross-check] ben6 certified fibre polynomial f_{1/5}(v), deg %d, irreducible %s"
    % (fp["degree"], fp["irreducible_over_Q"]))
say("   the 9 tracked points are exactly its 9 roots (mpmath refinement, dps %d):" % mp.dps)
say("   max_j |f_{1/5}(v_j)| / ||f||_1 = %s   -> %s"
    % (mp.nstr(max(resid) / scale, 6), max(resid) / scale < mpf(10) ** -40))
fp_ok = max(resid) / scale < mpf(10) ** -40
say("   all 9 v_j distinct (min gap %s)"
    % mp.nstr(min(fabs(base_mp[i][1] - base_mp[j][1])
                  for i in range(9) for j in range(i + 1, 9)), 8))


def run_loops(r0, r1, tag):
    g0 = concat([seg(tstar, r0),
                 circ(0.0, r0, 0.0, 2 * cmath.pi.real if False else 6.283185307179586),
                 seg(r0, tstar)])
    g1 = concat([seg(tstar, 1.0 - r1),
                 circ(1.0, r1, 3.141592653589793, 3 * 3.141592653589793),
                 seg(1.0 - r1, tstar)])
    e0 = track(base, g0, "gamma_0 %s" % tag, log)
    p0, qq0 = match(e0, base, "gamma_0")
    e1 = track(base, g1, "gamma_1 %s" % tag, log)
    p1, qq1 = match(e1, base, "gamma_1")
    return p0, qq0, p1, qq1, g0, g1


say("")
say("-- step 3/4 : traverse gamma_0 and gamma_1 (counter-clockwise) --")
m0, q0, m1, q1, g0, g1 = run_loops(R0, R1, "(r0=%.3f,r1=%.3f)" % (R0, R1))
for e in log[-2:]:
    say("   ", e)
say("   m(gamma_0) 1-based =", CV.zero2one(m0),
    "   endpoint separation ratio =", "%.4g" % min(q[1] / q[0] for q in q0))
say("   m(gamma_1) 1-based =", CV.zero2one(m1),
    "   endpoint separation ratio =", "%.4g" % min(q[1] / q[0] for q in q1))

say("")
say("-- step 5 : HOMOTOPY control -- the same two loops with different radii --")
R0b, R1b = 0.12, 0.30
m0b, _, m1b, _, _, _ = run_loops(R0b, R1b, "(r0=%.3f,r1=%.3f)" % (R0b, R1b))
say("   r0=%.2f r1=%.2f :  m(gamma_0) = %s   m(gamma_1) = %s"
    % (R0b, R1b, CV.zero2one(m0b), CV.zero2one(m1b)))
say("   independent of the radii :", m0b == m0 and m1b == m1)
homotopy_ok = (m0b == m0 and m1b == m1)

say("")
say("-- step 5b : DIRECT test of the out-of-code assumption (i) of UC-3'' --")
say("   claim (corollary BR-3): with c0^{1/9} real, complex conjugation acts on the")
say("   branch labels as INV : j -> -j.  t* is RATIONAL, so complex conjugation acts")
say("   on the fibre over t* and we can simply CONJUGATE the 9 tracked points.")
cc_pts = [(p[0].conjugate(), p[1].conjugate(), p[2].conjugate()) for p in base]
mcc, qcc = match(cc_pts, base, "complex conjugation")
say("   measured action of complex conjugation on labels =", CV.zero2one(mcc))
say("   predicted INV : j -> -j                          =", CV.zero2one(CV.INVL))
say("   ---> corollary BR-3 confirmed numerically :", mcc == CV.INVL)
say("   pulled back to the census labels: L^-1 (c.c.) L =",
    CV.zero2one(CV.cj(mcc, CV.L)), " == rho_mir :", CV.cj(mcc, CV.L) == CV.RMIR)
cc_ok = (mcc == CV.INVL and CV.cj(mcc, CV.L) == CV.RMIR)

say("")
say("-- step 5c : DIRECT measurement of the loop around infinity, BOTH lasso tails --")
say("   A loop around infinity is a big circle enclosing 0 and 1, joined to t* by a")
say("   tail.  The tail's homotopy class is a FREE CONVENTION, and it decides which of")
say("   the two mirror relator conventions (CC-8) the geometric triple realises.")
PI2 = 6.283185307179586
HPI = 1.5707963267948966
tails = {"upper (t* -> 0.5+0.7i)": 0.5 + 0.7j, "lower (t* -> 0.5-0.7i)": 0.5 - 0.7j}
big = {}
for nm, anchor in tails.items():
    a0 = HPI if anchor.imag > 0 else -HPI
    gg = concat([seg(tstar, anchor), circ(0.5, 0.7, a0, a0 + PI2), seg(anchor, tstar)])
    e = track(base, gg, "big loop, tail %s" % nm, log)
    big[nm], _ = match(e, base, "big loop")
    mi = CV.inv(big[nm])
    say("   tail %-24s m(big ccw) = %s" % (nm, CV.zero2one(big[nm])))
    say("        = m(g0)*m(g1) : %-5s   = m(g1)*m(g0) : %s"
        % (big[nm] == CV.gap(m0, m1), big[nm] == CV.gap(m1, m0)))
    say("        ==> m(gamma_inf) = m(big)^-1 = %s" % CV.zero2one(mi))
    say("            == Z_geom (census z=(Ybar*Xbar)^-1 pulled back) : %s" % (mi == CV.Z_GEOM))
    say("            == ben1 Zbar=(Xbar*Ybar)^-1 pulled back         : %s"
        % (mi == CV.prod(CV.L, CV.ZBAR_BEN1, CV.inv(CV.L))))
mup = CV.inv(big["upper (t* -> 0.5+0.7i)"])
mlo = CV.inv(big["lower (t* -> 0.5-0.7i)"])
say("   ---> CC-8 MADE CONCRETE: the two mirror relator conventions are exactly the two")
say("        lasso tails.  Upper tail realises Zbar_ben1 = (Xbar*Ybar)^-1 ; lower tail")
say("        realises z_census = (Ybar*Xbar)^-1.  Both are 'the loop around infinity'.")
say("        upper gives ben1 relator : %s ;  lower gives census relator : %s"
    % (mup == CV.prod(CV.L, CV.ZBAR_BEN1, CV.inv(CV.L)), mlo == CV.Z_GEOM))
say("   NOTE (honest): this means a geometric measurement CANNOT by itself select")
say("   between the two relator conventions -- the tail is free.  In particular the")
say("   'independent structural backup' of reading B in spec sec.3.8.1 (DB relator +")
say("   census z) carries a tail convention of its own.  Reading B still rests on the")
say("   four VERBATIM producer citations A-0/A-1/A-2/A-4, which geometry does not touch.")
say("   The (star) pipeline uses only Xbar, Ybar and pi_m -- never z -- so the sign of a")
say("   is unaffected either way.")
inf_ok = (mup != mlo)     # the two tails must genuinely differ (else the test is empty)
minf = mlo

say("")
say("-- step 5d : K-13 REDONE FROM GEOMETRY -- which branch point is Xbar? --")
say("   For each of the 6 orderings of the MEASURED monodromy triple (m0,m1,minf),")
say("   count the L in S_9 with  L^-1 A L = Xbar , L^-1 B L = Ybar  (analytic pin)")
say("   and additionally  L^-1 INV L = rho_mir  (mirror pin).")
import itertools as _it
S9 = [tuple(g) for g in _it.permutations(range(9))]
trip = {"g0": m0, "g1": m1, "ginf": minf}   # ginf = lower-tail loop around infinity
names = ["g0", "g1", "ginf"]
k13 = {}
say("     (A,B) assignment        #L with analytic pin   #L with analytic+mirror pin")
for A, B in _it.permutations(names, 2):
    n1 = n2 = 0
    keep = None
    for g in S9:
        if CV.cj(trip[A], g) == CV.XBAR and CV.cj(trip[B], g) == CV.YBAR:
            n1 += 1
            if CV.cj(CV.INVL, g) == CV.RMIR:
                n2 += 1
                keep = g
    k13[(A, B)] = (n1, n2, CV.zero2one(keep) if keep else None)
    say("     (Xbar,Ybar) = (%-4s,%-4s)        %d                     %d   %s"
        % (A, B, n1, n2, ("L = %s" % CV.zero2one(keep)) if keep else ""))
uniq = [kv for kv in k13 if k13[kv][1] == 1]
say("   assignments surviving BOTH pins :", uniq)
say("   the frozen assignment (Xbar,Ybar) = (m(g0), m(g1)) survives :",
    ("g0", "g1") in uniq, "  with L =", k13[("g0", "g1")][2])
say("   and the L it returns is the frozen L :", k13[("g0", "g1")][2] == CV.zero2one(CV.L))
k13_ok = (("g0", "g1") in uniq and k13[("g0", "g1")][2] == CV.zero2one(CV.L))

say("")
say("-- step 6 : composite gamma_0 then gamma_1 (tracker / composition order) --")
g01 = concat([g0, g1])
end01 = track(base, g01, "gamma_0*gamma_1", log)
m01, _ = match(end01, base, "gamma_0*gamma_1")
say("   m(gamma_0 then gamma_1) =", CV.zero2one(m01))
say("   equals  m(g0)*m(g1) (GAP left-to-right) :", m01 == CV.gap(m0, m1))
say("   equals  m(g1)*m(g0)                     :", m01 == CV.gap(m1, m0))

# =============================================================================
say("")
say("=========================  [G-C2]  VERDICT  =========================")
SH = CV.SH
YG = CV.Y_GEOM
say("   PREDICTED  m(gamma_0) = SH     =", CV.zero2one(SH))
say("   MEASURED   m(gamma_0)          =", CV.zero2one(m0))
say("   ---> gamma_0 reproduces SH (Xbar pulled back)  :", m0 == SH)
say("")
say("   PREDICTED  m(gamma_1) = Y_geom =", CV.zero2one(YG), "  [P-CONN-D, pre-registered]")
say("   MEASURED   m(gamma_1)          =", CV.zero2one(m1))
say("   ---> gamma_1 reproduces Y_geom                 :", m1 == YG)
say("")
say("   Xbar recovered  L^-1 m(gamma_0) L = Xbar :", CV.cj(m0, CV.L) == CV.XBAR)
say("   Ybar recovered  L^-1 m(gamma_1) L = Ybar :", CV.cj(m1, CV.L) == CV.YBAR)
inferred_L = None
say("")
say("   relator (census reading z=(Ybar*Xbar)^-1, anti-hom W-1):")
zg = CV.inv(CV.gap(m1, m0))
say("     (m(g1)*m(g0))^-1 =", CV.zero2one(zg), "  == Z_geom :", zg == CV.Z_GEOM)
zg2 = CV.inv(CV.gap(m0, m1))
say("     (m(g0)*m(g1))^-1 =", CV.zero2one(zg2), "  == Z_geom :", zg2 == CV.Z_GEOM)
say("     Zbar_ben1 pulled back  L*Zbar_ben1*L^-1 =",
    CV.zero2one(CV.prod(CV.L, CV.ZBAR_BEN1, CV.inv(CV.L))))

verdict = "PASS" if (m0 == SH and m1 == YG and lab_ok and fp_ok and homotopy_ok
                     and cc_ok and inf_ok and k13_ok) else "FAIL"
say("")
say("   [G-C2] VERDICT =", verdict)
# the elapsed time is written to stderr, NOT to the recorded output, so that
# connect_ben1_conn_out.txt is byte-deterministic across runs
sys.stderr.write("   elapsed %.1f s\n" % (time.time() - t0))

res = {
    "verdict": verdict,
    "precision_dps": mp.dps,
    "path_convention": {
        "orientation": ORIENT,
        "base_point_t_star": str(T_STAR),
        "labelling_point_t_start": mp.nstr(T_START, 5),
        "gamma_0": "t* --real--> %s ; |t|=%s arg 0->2pi ; back" % (mp.nstr(R0, 5), mp.nstr(R0, 5)),
        "gamma_1": "t* --real--> 1-%s ; |t-1|=%s arg pi->3pi ; back" % (mp.nstr(R1, 5), mp.nstr(R1, 5)),
        "label_rule": "s_j = zeta_9^j c0^{-1/9} t^{1/9} + O(t^{2/9}) , s = X2/X1 , c0^{1/9} = real root",
        "chart": "X_4 = 1 ; (a,v,b) = (X1,X2,X3)/X4",
        "chart_escape_avoided": "t = phi(R) = %s" % C0J["phi_at_R"],
    },
    "labelling_unambiguous": bool(lab_ok),
    "labelling_min_margin_ratio": mp.nstr(min(m[1] / m[0] for m in margins), 8),
    "homotopy_control_radii": {"r0": R0b, "r1": R1b, "same_permutations": bool(homotopy_ok),
                               "m_gamma_0": CV.zero2one(m0b), "m_gamma_1": CV.zero2one(m1b)},
    "m_gamma_0_1based": CV.zero2one(m0),
    "m_gamma_1_1based": CV.zero2one(m1),
    "SH_1based": CV.zero2one(SH),
    "Y_geom_1based": CV.zero2one(YG),
    "gamma_0_equals_SH": bool(m0 == SH),
    "gamma_1_equals_Y_geom": bool(m1 == YG),
    "Xbar_recovered": bool(CV.cj(m0, CV.L) == CV.XBAR),
    "Ybar_recovered": bool(CV.cj(m1, CV.L) == CV.YBAR),
    "relator_(m1*m0)^-1_equals_Z_geom": bool(zg == CV.Z_GEOM),
    "relator_(m0*m1)^-1_equals_Z_geom": bool(zg2 == CV.Z_GEOM),
    "composite_is_left_to_right_product": bool(m01 == CV.gap(m0, m1)),
 "complex_conjugation_test": {"measured_1based": CV.zero2one(mcc),
                              "predicted_INV_1based": CV.zero2one(CV.INVL),
                              "BR3_confirmed": bool(mcc == CV.INVL),
                              "pullback_equals_rho_mir": bool(CV.cj(mcc, CV.L) == CV.RMIR)},
 "gamma_inf_direct_both_tails": {
     "upper_tail_m_gamma_inf_1based": CV.zero2one(mup),
     "lower_tail_m_gamma_inf_1based": CV.zero2one(mlo),
     "upper_tail_realises_ben1_relator":
         bool(mup == CV.prod(CV.L, CV.ZBAR_BEN1, CV.inv(CV.L))),
     "lower_tail_realises_census_relator": bool(mlo == CV.Z_GEOM),
     "tails_differ": bool(mup != mlo),
     "reading": "CC-8 made concrete: the two mirror relator conventions are the two "
                "lasso tails; geometry alone cannot select between them. The (star) "
                "pipeline never uses z, so the sign of a is unaffected."},
 "K13_from_geometry": {"%s,%s" % k: {"n_analytic_pin": v[0], "n_analytic_plus_mirror": v[1],
                                     "L": v[2]} for k, v in k13.items()},
 "K13_frozen_assignment_survives": bool(k13_ok),
    "ben6_fibre_poly_crosscheck_t_1over5": {
        "max_rel_residual": mp.nstr(max(resid) / scale, 6), "pass": bool(fp_ok)},
    "fibre_v_values_at_t_star": [mp.nstr(base_mp[j][1], 24) for j in range(9)],
    "tracking_log": log,
}
with open(os.path.join(HERE, "connect_ben1_conn_out.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=1)
with open(os.path.join(HERE, "connect_ben1_conn_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
print("\nwrote connect_ben1_conn_out.txt / .json")
