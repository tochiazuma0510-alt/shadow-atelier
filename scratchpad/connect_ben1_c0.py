#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- [G-C3](i) exact local expansion of c0, [G-C4] Lemma SYM,
UC-4 (full 9th-power class), and phi(R) (chart-escape locus for [G-C2]).

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
All arithmetic is EXACT (fractions.Fraction truncated power series).  No floats.

Conventions are imported from connect_ben1_conv.py ONLY.
Kummer object (frozen): c0 = (phi / s^9)(P_0)   -- NOT the u0 = (t/s^9) frame.
"""
from fractions import Fraction as F
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV

K = 26  # series truncation order

# ------------------------------------------------- truncated power series ring
def s_norm(a):
    a = list(a[:K])
    return a + [F(0)] * (K - len(a))


def s_add(a, b):
    return [a[i] + b[i] for i in range(K)]


def s_sub(a, b):
    return [a[i] - b[i] for i in range(K)]


def s_mul(a, b):
    r = [F(0)] * K
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(K - i):
            if b[j]:
                r[i + j] += ai * b[j]
    return r


def s_const(c):
    r = [F(0)] * K
    r[0] = F(c)
    return r


def s_x():
    r = [F(0)] * K
    r[1] = F(1)
    return r


def s_inv(a):
    assert a[0] != 0, "series not invertible"
    r = [F(0)] * K
    r[0] = 1 / a[0]
    for n in range(1, K):
        acc = F(0)
        for i in range(1, n + 1):
            acc += a[i] * r[n - i]
        r[n] = -acc / a[0]
    return r


def s_val(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return None


# ------------------------------------------------------ exact forms from ben5
M = CV.load_exact_model()


def _mono_exps(name):
    """'X1X2X4' -> (1,1,0,1)"""
    e = [0, 0, 0, 0]
    for i in range(0, len(name), 2):
        e[int(name[i + 1]) - 1] += 1
    return tuple(e)


def make_form(mons, cfs):
    return [(_mono_exps(m), F(c)) for m, c in zip(mons, cfs) if F(c) != 0]


QF = make_form(M["Q_mon"], M["Q_cf"])
CF = make_form(M["C_mon"], M["C_cf"])
BF = make_form(M["B_mon"], M["B_cf"])
KK = F(M["k"])


def eval_form_series(form, X):
    """X = [X1,X2,X3,X4] as series."""
    tot = [F(0)] * K
    for e, c in form:
        t = s_const(c)
        for i in range(4):
            for _ in range(e[i]):
                t = s_mul(t, X[i])
        tot = s_add(tot, t)
    return tot


def eval_form_pt(form, P):
    tot = F(0)
    for e, c in form:
        t = c
        for i in range(4):
            t *= F(P[i]) ** e[i]
        tot += t
    return tot


def eval_form_partial(form, P, k):
    tot = F(0)
    for e, c in form:
        if e[k] == 0:
            continue
        t = c * e[k]
        ee = list(e)
        ee[k] -= 1
        for i in range(4):
            t *= F(P[i]) ** ee[i]
        tot += t
    return tot


# ------------------------------------------------- Newton on the affine curve
def branch(P4, chart, par, tol_name=""):
    """P4: projective point (list of 4 rationals).  chart: index normalised to 1.
    par: index of the coordinate used as local parameter.
    Returns list of 4 series [X1..X4] with X[chart]=1, X[par]=P[par]+t."""
    P = [F(x) / F(P4[chart]) for x in P4]
    assert P[chart] == 1
    others = [i for i in range(4) if i != chart and i != par]
    a, b = others
    # Jacobian of (Q,C) w.r.t. (a,b) at P must be invertible
    J = [[eval_form_partial(QF, P, a), eval_form_partial(QF, P, b)],
         [eval_form_partial(CF, P, a), eval_form_partial(CF, P, b)]]
    det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    assert det != 0, "%s: chosen coordinate is not a local parameter (det J = 0)" % tol_name
    X = [None] * 4
    X[chart] = s_const(1)
    X[par] = s_add(s_const(P[par]), s_x())
    Xa = s_const(P[a])
    Xb = s_const(P[b])
    for _ in range(K.bit_length() + 3):
        X[a], X[b] = Xa, Xb
        R1 = eval_form_series(QF, X)
        R2 = eval_form_series(CF, X)
        # series Jacobian
        J11 = eval_form_series_partial(QF, X, a)
        J12 = eval_form_series_partial(QF, X, b)
        J21 = eval_form_series_partial(CF, X, a)
        J22 = eval_form_series_partial(CF, X, b)
        D = s_sub(s_mul(J11, J22), s_mul(J12, J21))
        Di = s_inv(D)
        d_a = s_mul(Di, s_sub(s_mul(J12, R2), s_mul(J22, R1)))
        d_b = s_mul(Di, s_sub(s_mul(J21, R1), s_mul(J11, R2)))
        Xa = s_add(Xa, d_a)
        Xb = s_add(Xb, d_b)
    X[a], X[b] = Xa, Xb
    assert s_val(eval_form_series(QF, X)) is None, "Q residual nonzero"
    assert s_val(eval_form_series(CF, X)) is None, "C residual nonzero"
    return X


def eval_form_series_partial(form, X, k):
    tot = [F(0)] * K
    for e, c in form:
        if e[k] == 0:
            continue
        t = s_const(c * e[k])
        ee = list(e)
        ee[k] -= 1
        for i in range(4):
            for _ in range(ee[i]):
                t = s_mul(t, X[i])
        tot = s_add(tot, t)
    return tot


def s_shift(a, n):
    """drop n leading terms (a must be divisible by t^n)."""
    assert all(a[i] == 0 for i in range(n)), "not divisible"
    return a[n:] + [F(0)] * n


def s_ratio(a, b):
    """a/b as (valuation, unit-series).  Both may vanish at 0."""
    va, vb = s_val(a), s_val(b)
    assert va is not None and vb is not None
    return va - vb, s_mul(s_shift(a, va), s_inv(s_shift(b, vb)))


def phi_series(X):
    num = s_mul(s_const(KK), s_mul(s_mul(X[3], X[3]), X[3]))
    den = eval_form_series(BF, X)
    v, u = s_ratio(num, den)
    if v == 0:
        return u, num, den
    if v > 0:
        r = [F(0)] * K
        for i in range(K - v):
            r[i + v] = u[i]
        return r, num, den
    raise RuntimeError("phi has a pole at this point; use inv_phi_series")


def inv_phi_series(X):
    """1/phi = B / (k X4^3), returned as (valuation, series)."""
    num = s_mul(s_const(KK), s_mul(s_mul(X[3], X[3]), X[3]))
    den = eval_form_series(BF, X)
    v, u = s_ratio(den, num)
    r = [F(0)] * K
    assert v >= 0
    for i in range(K - v):
        r[i + v] = u[i]
    return r


# --------------------------------------------------------------- class helpers
def factorint(n):
    n = abs(n)
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def qclass(x, e):
    """class of x in Q^x/(Q^x)^e ; sign kept only when e is even."""
    x = F(x)
    fs = {}
    for p, a in factorint(x.numerator).items():
        fs[p] = fs.get(p, 0) + a
    for p, a in factorint(x.denominator).items():
        fs[p] = fs.get(p, 0) - a
    cl = {p: a % e for p, a in fs.items() if a % e}
    rep = F(1)
    for p, a in sorted(cl.items()):
        rep *= F(p) ** a
    sgn = 1
    if e % 2 == 0 and x < 0:
        sgn = -1
    return cl, sgn * rep


OUT = []
def say(*a):
    ln = " ".join(str(x) for x in a)
    OUT.append(ln)
    print(ln)


say("== CONNECT ben1 : exact local expansions (all arithmetic exact) ==")
say("series truncation K =", K)
say("phi = k * X4^3 / B ,  k =", KK)
say("Q =", " ".join("%+d*%s" % (c, "".join("X%d" % (i + 1) for i in range(4) for _ in range(e[i]))) for e, c in QF))
say("C =", " ".join("%+d*%s" % (c, "".join("X%d" % (i + 1) for i in range(4) for _ in range(e[i]))) for e, c in CF))
say("B =", " ".join("%+d*%s" % (c, "".join("X%d" % (i + 1) for i in range(4) for _ in range(e[i]))) for e, c in BF))

pts = {"P_0": M["P_0"], "P_1": M["P_1"], "P_inf": M["P_inf"], "R": M["R"]}
say("")
say("-- points lie on X --")
for nm, P in pts.items():
    say("   %-6s %-18s Q=%s C=%s" % (nm, P, eval_form_pt(QF, P), eval_form_pt(CF, P)))

# ---------------------------------------------------------------- P_0 and c_0
say("")
say("-- [G-C3](i)  P_0 = (1:0:0:0) ; chart X1=1 ; LOCAL PARAMETER s := X2/X1 --")
X0 = branch(M["P_0"], 0, 1, "P_0")
say("   ord_P0(X2/X1) =", s_val(X0[1]), " ord_P0(X3/X1) =", s_val(X0[2]),
    " ord_P0(X4/X1) =", s_val(X0[3]))
say("   X3/X1 =", " ".join("%+s*s^%d" % (X0[2][i], i) for i in range(6) if X0[2][i]))
say("   X4/X1 =", " ".join("%+s*s^%d" % (X0[3][i], i) for i in range(8) if X0[3][i]))
gamma3 = X0[3][3]
say("   gamma_3 := lim (X4/X1)/s^3 =", gamma3, "   (spec sec.3.5 writes c0 = -27/2 * gamma_3^3)")
ph0, num0, den0 = phi_series(X0)
say("   ord_P0(B/X1^3) =", s_val(den0), "  (B/X1^3)(P_0) =", den0[0])
say("   ord_P0(phi) =", s_val(ph0))
c0 = ph0[9]
say("   phi/s^9 = ", " ".join("%+s*s^%d" % (ph0[9 + i], i) for i in range(6) if ph0[9 + i]))
say("   ==> c0 =", c0)
say("   check  c0 == -27/2 * gamma_3^3 :", c0 == F(-27, 2) * gamma3 ** 3)
cl3, rep3 = qclass(c0, 3)
cl9, rep9 = qclass(c0, 9)
say("   [c0]_3 = ", cl3, " representative", rep3, "   ( [2]^2 = 4 ? ", rep3 == 4, ")")
say("   [c0]_9 = ", cl9, " representative", rep9, "   (UC-4: full 9th-power class)")

# ------------------------------------------------------- P_1 : c_1  ([G-C4])
say("")
say("-- [G-C4] Lemma SYM : independent expansion at P_1 and P_inf --")
# choose chart and local parameter automatically
def pick_param(P4):
    for chart in range(4):
        if F(P4[chart]) == 0:
            continue
        P = [F(x) / F(P4[chart]) for x in P4]
        for par in range(4):
            if par == chart:
                continue
            others = [i for i in range(4) if i != chart and i != par]
            a, b = others
            J = [[eval_form_partial(QF, P, a), eval_form_partial(QF, P, b)],
                 [eval_form_partial(CF, P, a), eval_form_partial(CF, P, b)]]
            if J[0][0] * J[1][1] - J[0][1] * J[1][0] != 0:
                return chart, par
    raise RuntimeError("no local parameter found")


ch1, pa1 = pick_param(M["P_1"])
X1 = branch(M["P_1"], ch1, pa1, "P_1")
say("   P_1 = %s : chart X%d=1 , local parameter s_1 := X%d/X%d - (%s)"
    % (M["P_1"], ch1 + 1, pa1 + 1, ch1 + 1, F(M["P_1"][pa1]) / F(M["P_1"][ch1])))
ph1, _, _ = phi_series(X1)
pm1 = s_sub(ph1, s_const(1))
say("   ord_P1(phi - 1) =", s_val(pm1))
c1 = pm1[9]
say("   ==> c1 =", c1)
cl31, rep31 = qclass(c1, 3)
cl91, rep91 = qclass(c1, 9)
say("   [c1]_3 rep =", rep31, "   [c1]_9 rep =", rep91)

chI, paI = pick_param(M["P_inf"])
XI = branch(M["P_inf"], chI, paI, "P_inf")
say("   P_inf = %s : chart X%d=1 , local parameter s_inf := X%d/X%d - (%s)"
    % (M["P_inf"], chI + 1, paI + 1, chI + 1, F(M["P_inf"][paI]) / F(M["P_inf"][chI])))
invphi = inv_phi_series(XI)
say("   ord_Pinf(1/phi) =", s_val(invphi))
cinf = invphi[9]
say("   ==> c_inf =", cinf)
cl3I, rep3I = qclass(cinf, 3)
cl9I, rep9I = qclass(cinf, 9)
say("   [c_inf]_3 rep =", rep3I, "   [c_inf]_9 rep =", rep9I)
say("")
say("   [G-C4] SYM  [c0]_9 == [c1]_9 == [c_inf]_9 :", rep9 == rep91 == rep9I)
say("   [G-C4] SYM  [c0]_3 == [c1]_3 == [c_inf]_3 :", rep3 == rep31 == rep3I)

# ------------------------------------------------------------ phi(R) and ord_R
say("")
say("-- chart-escape locus for [G-C2] : the point R (X4=0, B=0) --")
chR, paR = pick_param(M["R"])
XR = branch(M["R"], chR, paR, "R")
say("   R = %s : chart X%d=1 , local parameter u := X%d/X%d - (%s)"
    % (M["R"], chR + 1, paR + 1, chR + 1, F(M["R"][paR]) / F(M["R"][chR])))
phR, numR, denR = phi_series(XR)
say("   ord_R(X4/X1) =", s_val(XR[3]), "  ord_R(B/X1^3) =", s_val(denR),
    "  ord_R(phi) =", s_val(phR))
say("   ==> phi(R) =", phR[0])
say("   ord_R(X2/X1) =", s_val(XR[1]), " -> ord_R(v = X2/X4) =",
    (s_val(XR[1]) if s_val(XR[1]) is not None else 0) - s_val(XR[3]))

# ------------------------------------------------- the branch labels' asymptotics
say("")
say("-- labelling asymptotics used by [G-C2] (chart X4=1, v = X2/X4) --")
say("   v = (X2/X1)/(X4/X1) : ord_P0 =", s_val(X0[1]) - s_val(X0[3]))
vser = s_mul(X0[1], s_inv([X0[3][i + 3] for i in range(K - 3)] + [F(0)] * 3))
say("   s^2 * v = ", " ".join("%+s*s^%d" % (vser[i], i) for i in range(6) if vser[i]))
say("   ==> v = s^-2 * (%s + %s*s + %s*s^2 + ...)" % (vser[0], vser[1], vser[2]))
say("   b = X3/X4 : ord_P0 =", s_val(X0[2]) - s_val(X0[3]))
bser = s_mul(X0[2], s_inv([X0[3][i + 3] for i in range(K - 3)] + [F(0)] * 3))
say("   s^1 * b = ", " ".join("%+s*s^%d" % (bser[i - 1], i - 1) for i in range(1, 6) if bser[i - 1]))

# Puiseux: s as a series in T := t^(1/9).  phi = c0 s^9 (1+...) => s = T/c0^(1/9) * (...)
# We produce  s = sum_{n>=1} sigma_n * T^n   with  T^9 = t  and the branch
#   sigma_1 = c0^{-1/9}.  Work with the normalised variable  S := s * c0^{1/9}
#   so that phi = S^9 * (1 + O(s)); then S = T * (1 + O(T)) with RATIONAL-in-c0^{1/9}
#   coefficients.  We only need the numeric version, produced in connect_ben1_conn.py.
say("")
say("-- phi/s^9 as an exact series in s (input to the numeric Puiseux inversion) --")
tail = [ph0[9 + i] for i in range(K - 9)]
say("   phi = s^9 * (" + " ".join("%+s*s^%d" % (tail[i], i) for i in range(min(10, len(tail))) if tail[i]) + " + ...)")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "connect_ben1_c0_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")

import json
res = {
    "c0": str(c0), "gamma_3": str(gamma3),
    "c0_class_mod_cubes": str(rep3), "c0_class_mod_9th": str(rep9),
    "c1": str(c1), "c1_class_mod_9th": str(rep91),
    "c_inf": str(cinf), "c_inf_class_mod_9th": str(rep9I),
    "SYM_9th": bool(rep9 == rep91 == rep9I),
    "SYM_cubes": bool(rep3 == rep31 == rep3I),
    "phi_at_R": str(phR[0]),
    "local_parameter_P0": "s := X2/X1  (ord_P0 = 1)",
    "ord_P0": {"X2/X1": s_val(X0[1]), "X3/X1": s_val(X0[2]), "X4/X1": s_val(X0[3]),
               "B/X1^3": s_val(den0), "phi": s_val(ph0)},
    "phi_over_s9_series": [str(x) for x in tail[:12]],
    # --- exact P_0 branch data consumed by connect_ben1_conn.py ([G-C2]) -------
    "P0_branch_series_in_s": {
        "note": "coefficient lists c[n] of the series in the local parameter s = X2/X1 at P_0",
        "X2_over_X1": [str(x) for x in X0[1]],
        "X3_over_X1": [str(x) for x in X0[2]],
        "X4_over_X1": [str(x) for x in X0[3]],
        "phi": [str(x) for x in ph0],
        "K": K,
    },
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "connect_ben1_c0_out.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=1)
print("\nwrote connect_ben1_c0_out.txt / .json")
