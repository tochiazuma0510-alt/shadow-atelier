#!/usr/bin/env python3
# PILOT-2 ben5 / step B -- the EXACT Q-model.
#
# Step A recognised every echelon coefficient bt_{i,n} * mu^{wt/2} as a small rational
# c_{i,n} (residuals 1e-22..1e-24 against a noise floor of 1e-19).  This step takes those
# rationals as the DEFINITION of a candidate Q-model
#       sigma_i(t) := sum_n c_{i,n} t^n   in  Q[[t]]
# and does EXACT rational linear algebra on it: Sym^2 -> Q, Sym^3 -> C, and the Delta-
# sparsity system -> phi.  Nothing here is fitted; every number is a Fraction.
#
# HONESTY / DISCIPLINE
#  * this route uses COEFFICIENT rows, i.e. it deliberately steps outside ben3's U-D3
#    evaluation-row discipline.  That discipline exists because high-index FLOATING series
#    coefficients are the least trustworthy objects in the pipeline; here the coefficients
#    are exact rationals, so the reason does not apply -- but the numerical evaluation-row
#    route is still run independently in step D and the two are compared.
#  * the recognition of each c_{i,n} is cross-validated against the independent N=538 run.
#
#   usage:  python pilot2_ben5_b_qmodel.py
import json, os, sys
from fractions import Fraction as F
from mpmath import mp, mpf, mpc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben5_lib import *

mp.dps = 60
OUT = os.path.join(HERE, "pilot2_ben5_b_qmodel_out.json")
NC = 34                        # highest series index used
res = {"schema": "pilot2-ben5-qmodel/v1", "n_series_terms": NC + 1}

B7, d7, p7 = load_basis("k2N717")
B5, d5, p5 = load_basis("k2N538")
print("=== PILOT-2 ben5 / step B : exact Q-model ===")

# ---------------------------------------------------------------------------------------
# (B1) recognise the rational coefficients, with an N=538 cross-validation on every entry
# ---------------------------------------------------------------------------------------
mu7 = 1 / B7[2][4]
mu5 = 1 / B5[2][4]
# honest noise floor over the band actually used: exact-zero entries only
floor = mpf(0)
for i in range(4):
    for n in range(0, NC + 1):
        if (n % 2) != (i % 2):
            floor = max(floor, abs(B7[i][n]))
for i in range(4):
    for j in range(4):
        floor = max(floor, abs(B7[i][j] - (1 if i == j else 0)))
# the "structural zeros" bt_{1,8}, bt_{3,8} discovered in step A are the sharpest probe
probe = max(abs(B7[0][8]), abs(B7[2][8]))
print("[floor] wrong-parity/pivot floor = %.3e ; structural-zero probe |bt_{1,8}|,|bt_{3,8}| = %.3e"
      % (float(floor), float(probe)))
FLOOR = max(floor, probe)
DIG = float(-mp.log10(FLOOR))
print("[floor] working floor %.3e  ->  %.2f digits (used as the recognition tolerance)" % (float(FLOOR), DIG))

C = [[F(0)] * (NC + 1) for _ in range(4)]
worst_rel, worst_538, nrec = 0.0, 0.0, 0
recs = []
for i in range(4):
    for n in range(0, NC + 1):
        if (n % 2) != (i % 2):
            continue
        w = n - i
        if w < 0:
            continue
        z7 = B7[i][n] * mu7 ** (w // 2)
        z5 = B5[i][n] * mu5 ** (w // 2)
        if abs(z7) < FLOOR * 100:
            C[i][n] = F(0)
            recs.append(dict(i=i + 1, n=n, wt=w, num=0, den=1, resid=float(abs(z7)),
                             dev538=float(abs(z5)), by="structural zero"))
            worst_538 = max(worst_538, float(abs(z5)))
            continue
        r = ratrec(mp.re(z7), DIG - 2, maxden=10 ** 10)
        val = F(r["num"], r["den"])
        dev5 = float(abs(z5 - mpf(r["num"]) / r["den"]))
        C[i][n] = val
        nrec += 1
        worst_rel = max(worst_rel, r["rel"])
        worst_538 = max(worst_538, dev5)
        recs.append(dict(i=i + 1, n=n, wt=w, num=r["num"], den=r["den"],
                         resid=r["rel"], dev538=dev5, imag=float(abs(mp.im(z7)))))
print("[recognise] %d nonzero rationals, worst relative residual %.3e, worst N=538 deviation %.3e"
      % (nrec, worst_rel, worst_538))
res["recognition"] = dict(noise_floor=float(FLOOR), digits=DIG, n_nonzero=nrec,
                          worst_rel_residual=worst_rel, worst_N538_deviation=worst_538,
                          entries=recs)

# ---------------------------------------------------------------------------------------
# exact series arithmetic
# ---------------------------------------------------------------------------------------
SIG = [C[i][:] for i in range(4)]


def smul(a, b, M):
    out = [F(0)] * (M + 1)
    for i, ai in enumerate(a):
        if ai == 0 or i > M:
            continue
        for j, bj in enumerate(b):
            if bj == 0 or i + j > M:
                continue
            out[i + j] += ai * bj
    return out


def sprod(idx, M):
    r = [F(1)] + [F(0)] * M
    for i in idx:
        r = smul(r, SIG[i - 1], M)
    return r


def rref(rows):
    """exact reduced row echelon; returns (R, pivots)"""
    R = [r[:] for r in rows]
    m = len(R)
    n = len(R[0]) if m else 0
    piv, r0 = [], 0
    for c in range(n):
        pr = None
        for i in range(r0, m):
            if R[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        R[r0], R[pr] = R[pr], R[r0]
        pv = R[r0][c]
        R[r0] = [x / pv for x in R[r0]]
        for i in range(m):
            if i != r0 and R[i][c] != 0:
                f = R[i][c]
                R[i] = [R[i][j] - f * R[r0][j] for j in range(n)]
        piv.append(c)
        r0 += 1
        if r0 == m:
            break
    return R, piv


def kernel(rows, n):
    R, piv = rref(rows)
    free = [c for c in range(n) if c not in piv]
    K = []
    for fc in free:
        v = [F(0)] * n
        v[fc] = F(1)
        for r, pc in enumerate(piv):
            v[pc] = -R[r][fc]
        K.append(v)
    return K


def primitive(v):
    from math import gcd
    dens = 1
    for x in v:
        dens = dens * x.denominator // gcd(dens, x.denominator)
    w = [int(x * dens) for x in v]
    g = 0
    for x in w:
        g = gcd(g, abs(x))
    if g:
        w = [x // g for x in w]
    for x in w:
        if x != 0:
            if x < 0:
                w = [-y for y in w]
            break
    return w


# ---------------------------------------------------------------------------------------
# (B2) Sym^2 -> Q      (prediction: kernel dimension 1, spec lemma NONHYP / ben4)
# ---------------------------------------------------------------------------------------
M2 = 22
cols2 = [sprod(t, M2) for t in MON2]
rows2 = [[cols2[c][k] for c in range(10)] for k in range(M2 + 1)]
K2 = kernel(rows2, 10)
print("\n[Sym^2] EXACT kernel dimension over Q (using %d coefficient equations) = %d  (predicted 1)"
      % (M2 + 1, len(K2)))
assert len(K2) == 1, "exact ker Sym^2 = %d" % len(K2)
Qq = primitive(K2[0])
print("[Sym^2] Q (primitive integer vector) :")
for c, t in enumerate(MON2):
    if Qq[c]:
        print("        %-6s %d" % (mname(t), Qq[c]))
res["Q_exact"] = {"monomials": [mname(t) for t in MON2], "coeffs": Qq,
                  "kernel_dim": len(K2), "n_equations": M2 + 1}

# free check: the exact Q annihilates the series far beyond the fitted range
M2b = NC - 1
cols2b = [sprod(t, M2b) for t in MON2]
chk = [sum(F(Qq[c]) * cols2b[c][k] for c in range(10)) for k in range(M2b + 1)]
print("[Sym^2] free check: Q(sigma) = 0 to order %d ? %s" % (M2b, all(x == 0 for x in chk)))
res["Q_exact"]["annihilates_to_order"] = M2b
res["Q_exact"]["free_check_passed"] = bool(all(x == 0 for x in chk))

# ---------------------------------------------------------------------------------------
# (B3) Sym^3 -> C      (prediction: kernel 5, of which 4 = Y_l * Q)
# ---------------------------------------------------------------------------------------
M3 = 30
cols3 = [sprod(t, M3) for t in MON3]
rows3 = [[cols3[c][k] for c in range(20)] for k in range(M3 + 1)]
K3 = kernel(rows3, 20)
print("\n[Sym^3] EXACT kernel dimension over Q (using %d equations) = %d  (predicted 5)" % (M3 + 1, len(K3)))
assert len(K3) == 5
LQ = []
for l in range(1, 5):
    v = [F(0)] * 20
    for c, (i, j) in enumerate(MON2):
        v[POS3[tuple(sorted((i, j, l)))]] += F(Qq[c])
    LQ.append(v)
RL, pl = rref([v[:] for v in LQ])
print("[Sym^3] dim span{Y_l Q} over Q = %d  (predicted 4)" % len(pl))
# C = a kernel vector not in span{Y_l Q}; canonical representative: reduce modulo Y_l Q
allrows = [v[:] for v in LQ]
Cq = None
for v in K3:
    R, p = rref(allrows + [v[:]])
    if len(p) > len(pl):
        Cq = v
        break
assert Cq is not None
# reduce C modulo span{Y_l Q}: kill the coefficients at the pivot columns of span{Y_l Q}
RLr, plr = rref([v[:] for v in LQ])
Cred = Cq[:]
for r, pc in enumerate(plr):
    if Cred[pc] != 0:
        f = Cred[pc]
        Cred = [Cred[j] - f * RLr[r][j] for j in range(20)]
Cqi = primitive(Cred)
print("[Sym^3] C (primitive integer vector, canonical representative = 0 on the pivot columns %s of span{Y_l Q}):"
      % str([mname(MON3[c]) for c in plr]))
for c, t in enumerate(MON3):
    if Cqi[c]:
        print("        %-8s %d" % (mname(t), Cqi[c]))
res["C_exact"] = {"monomials": [mname(t) for t in MON3], "coeffs": Cqi,
                  "kernel_dim": len(K3), "dim_span_Yl_Q": len(pl), "n_equations": M3 + 1,
                  "reduction": "unique representative with zero coefficient on the rref pivot monomials of span{Y_l*Q}: "
                               + ",".join(mname(MON3[c]) for c in plr)}
M3b = NC
cols3b = [sprod(t, M3b) for t in MON3]
chk3 = [sum(F(Cqi[c]) * cols3b[c][k] for c in range(20)) for k in range(M3b + 1)]
print("[Sym^3] free check: C(sigma) = 0 to order %d ? %s" % (M3b, all(x == 0 for x in chk3)))
res["C_exact"]["annihilates_to_order"] = M3b
res["C_exact"]["free_check_passed"] = bool(all(x == 0 for x in chk3))

# ---------------------------------------------------------------------------------------
# (B4) numerical agreement with ben4's INDEPENDENT evaluation-row Q and C
# ---------------------------------------------------------------------------------------
Qn, Cn, dL6, pL6 = load_L6("k2N717")
# X_i = lambda^(i-1) Y_i  (analytic vs Q-model coordinates), so for a monomial m
#     q_X(m) = q_Y(m) * lambda^(-wt(m)) = q_Y(m) * mu^(-wt(m)/2),   mu := lambda^2 = mu7.


def to_analytic(coeffs, mons):
    return [mpf(coeffs[c]) * mu7 ** (-mpf(wt_mon(t)) / 2) for c, t in enumerate(mons)]


def sinangle(a, b):
    na = mp.sqrt(sum(abs(z) ** 2 for z in a))
    nb = mp.sqrt(sum(abs(z) ** 2 for z in b))
    ip = sum(mp.conj(a[k]) * b[k] for k in range(len(a)))
    return float(mp.sqrt(max(mpf(0), 1 - (abs(ip) / (na * nb)) ** 2)))


sQ = sinangle(to_analytic(Qq, MON2), Qn)
# C is only defined mod span{X_l Q}: compare the classes
QnM = [[mpc(0)] * 4 for _ in range(4)]
LQn = []
for l in range(1, 5):
    v = [mpc(0)] * 20
    for c, (i, j) in enumerate(MON2):
        v[POS3[tuple(sorted((i, j, l)))]] += Qn[c]
    LQn.append(v)
U = []
for v in LQn:
    u = v[:]
    for q in U:
        ip = sum(mp.conj(q[k]) * u[k] for k in range(20))
        u = [u[k] - ip * q[k] for k in range(20)]
    nn = mp.sqrt(sum(abs(z) ** 2 for z in u))
    if nn > mpf(10) ** -30:
        U.append([z / nn for z in u])


def projout(v):
    u = v[:]
    for q in U:
        ip = sum(mp.conj(q[k]) * u[k] for k in range(20))
        u = [u[k] - ip * q[k] for k in range(20)]
    return u


sC = sinangle(projout(to_analytic(Cqi, MON3)), projout(Cn))
print("\n[cross-system] sin(angle) between the EXACT Q (lambda-twisted) and ben4's numerical Q = %.4e" % sQ)
print("[cross-system] sin(angle) between the EXACT C and ben4's numerical C, both mod span{X_l Q} = %.4e" % sC)
res["crosscheck_vs_ben4_numerical"] = {"sin_angle_Q": sQ, "sin_angle_C_mod_XlQ": sC,
                                       "ben4_L6_json": os.path.basename(pL6), "sha16": sha16(pL6)}

json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("\nEXPORTED=", OUT)
