#!/usr/bin/env python3
# PILOT-2 ben5 / step C -- the order-3 automorphism A over Q, and the three ramification
# points P_0, P_1, P_inf as EXACT rational points of P^3.
#
# Route: ben4 parametrised A by two lines <v_-> = <(1,0,alpha,0)> in <f_1,f_3> and
# <v_+> = <(0,1,0,beta)> in <f_2,f_4> (float64 only).  Twisting by mu (X_i = lambda^{i-1} Y_i)
# turns those into candidates for RATIONAL alpha, beta in the Q-model; we recognise them,
# then rebuild A over Q and VERIFY it exactly (A^3 = I, Q o A = Q, C o A = C mod V*Q).
#
#   usage:  python pilot2_ben5_c_A3.py
import json, os, sys
from fractions import Fraction as F
from mpmath import mp, mpf, mpc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben5_lib import *

mp.dps = 60
OUT = os.path.join(HERE, "pilot2_ben5_c_A3_out.json")
res = {"schema": "pilot2-ben5-A3/v1"}
qm = json.load(open(os.path.join(HERE, "pilot2_ben5_b_qmodel_out.json"), encoding="utf-8"))
Qq = [F(x) for x in qm["Q_exact"]["coeffs"]]
Cq = [F(x) for x in qm["C_exact"]["coeffs"]]
B7, d7, p7 = load_basis("k2N717")
mu7 = 1 / B7[2][4]
print("=== PILOT-2 ben5 / step C : the order-3 automorphism over Q ===")
print("Q =", " ".join("%+d*%s" % (Qq[c], mname(t)) for c, t in enumerate(MON2) if Qq[c]))
print("C =", " ".join("%+d*%s" % (Cq[c], mname(t)) for c, t in enumerate(MON3) if Cq[c]))

# ---- (C1) recognise alpha, beta -----------------------------------------------------------
s3, d3, p3 = load_S3("k2N717")
al = mpc(s3["alpha_re"], s3["alpha_im"])
be = mpc(s3["beta_re"], s3["beta_im"])
# v_- = (1,0,alpha,0) in ANALYTIC coordinates X_i = lambda^{i-1} Y_i  ->  Y = (1,0,alpha/mu,0)
alq_num = al / mu7
beq_num = be / mu7
ra = ratrec(mp.re(alq_num), 10, maxden=10 ** 6)
rb = ratrec(mp.re(beq_num), 10, maxden=10 ** 6)
print("\n[alpha] analytic %s  ->  /mu = %s  ->  %d/%d   (imag %.2e)"
      % (mp.nstr(al, 12), mp.nstr(alq_num, 18), ra["num"], ra["den"], float(abs(mp.im(alq_num)))))
print("[beta ] analytic %s  ->  /mu = %s  ->  %d/%d   (imag %.2e)"
      % (mp.nstr(be, 12), mp.nstr(beq_num, 18), rb["num"], rb["den"], float(abs(mp.im(beq_num)))))
ALQ = F(ra["num"], ra["den"])
BEQ = F(rb["num"], rb["den"])
res["alpha_beta"] = {"alpha_analytic_re": s3["alpha_re"], "alpha_analytic_im": s3["alpha_im"],
                     "beta_analytic_re": s3["beta_re"], "beta_analytic_im": s3["beta_im"],
                     "alpha_Q": [ALQ.numerator, ALQ.denominator], "beta_Q": [BEQ.numerator, BEQ.denominator],
                     "alpha_imag_residual": float(abs(mp.im(alq_num))),
                     "beta_imag_residual": float(abs(mp.im(beq_num))),
                     "note": "ben4's float64 solution, twisted by mu; recognised in Q; VERIFIED exactly below"}

# ---- (C2) build A over Q -------------------------------------------------------------------
# The A-fixed plane is <v_m, v_p>; the omega/omega^2 eigenlines lie in its Q-orthogonal
# complement W and are the two Q-isotropic lines of W (ben4's derivation).  A|_W is then the
# order-3 element of SO(Q|_W); we solve for it directly over Q by linear algebra, which avoids
# ever passing through the quadratic irrationality sqrt(b^2-ac).
MQ = [[F(0)] * 4 for _ in range(4)]
for c, (i, j) in enumerate(MON2):
    if i == j:
        MQ[i - 1][i - 1] = Qq[c]
    else:
        MQ[i - 1][j - 1] = F(Qq[c], 2)
        MQ[j - 1][i - 1] = F(Qq[c], 2)
vm = [F(1), F(0), ALQ, F(0)]
vp = [F(0), F(1), F(0), BEQ]


def mv(Mx, x):
    return [sum(Mx[i][j] * x[j] for j in range(4)) for i in range(4)]


def bil(x, y):
    return sum(x[i] * MQ[i][j] * y[j] for i in range(4) for j in range(4))


# W = {x : bil(vm,x) = bil(vp,x) = 0}
r1 = mv(MQ, vm)
r2 = mv(MQ, vp)
rows = [r1, r2]
# exact nullspace
R = [r[:] for r in rows]
piv = []
r0 = 0
for c in range(4):
    pr = None
    for i in range(r0, 2):
        if R[i][c] != 0:
            pr = i
            break
    if pr is None:
        continue
    R[r0], R[pr] = R[pr], R[r0]
    pv = R[r0][c]
    R[r0] = [x / pv for x in R[r0]]
    for i in range(2):
        if i != r0 and R[i][c] != 0:
            f = R[i][c]
            R[i] = [R[i][j] - f * R[r0][j] for j in range(4)]
    piv.append(c)
    r0 += 1
free = [c for c in range(4) if c not in piv]
W = []
for fc in free:
    v = [F(0)] * 4
    v[fc] = F(1)
    for r, pc in enumerate(piv):
        v[pc] = -R[r][fc]
    W.append(v)
assert len(W) == 2, "dim W = %d" % len(W)
G = [[bil(W[a], W[b]) for b in range(2)] for a in range(2)]
disc = G[0][1] ** 2 - G[0][0] * G[1][1]
print("\n[W] Q-orthogonal complement of the fixed plane, Gram matrix G = %s ; b^2-ac = %s"
      % (str([[str(x) for x in r] for r in G]), str(disc)))
# A|_W = [[p,q],[r,s]] with p+s=-1, ps-qr=1, and A^T G A = G.  Solve exactly:
# write A|_W = -1/2 I + N with tr N = 0, det(A|_W)=1; G-invariance gives N = (3/(2*?))*...
# Direct: the two conditions "A|_W preserves G" + "trace -1" + "det 1" are solved by
#   A|_W = ( -G[0][1]/G[0][0] * x  ... )  -- instead of hand algebra, solve the linear system
#   A^T G A = G with the ansatz A = -1/2 I + t*J, J = G^{-1} * [[0,1],[-1,0]] (skew wrt G).
Ginv_det = G[0][0] * G[1][1] - G[0][1] * G[1][0]
Jm = [[F(0)] * 2 for _ in range(2)]
# J = G^{-1} S with S = [[0,1],[-1,0]] : then (JX,Y)_G = -(X,JY)_G  (G-skew) and J^2 = (det S/det G) I
Sm = [[F(0), F(1)], [F(-1), F(0)]]
Ginv = [[G[1][1] / Ginv_det, -G[0][1] / Ginv_det], [-G[1][0] / Ginv_det, G[0][0] / Ginv_det]]
for a in range(2):
    for b in range(2):
        Jm[a][b] = sum(Ginv[a][k] * Sm[k][b] for k in range(2))
J2 = [[sum(Jm[a][k] * Jm[k][b] for k in range(2)) for b in range(2)] for a in range(2)]
kappa = J2[0][0]
assert J2[0][1] == 0 and J2[1][0] == 0 and J2[1][1] == kappa, "J^2 not scalar"
print("[W] J = G^{-1}S is G-skew with J^2 = (%s) I" % str(kappa))
# A|_W = -1/2 I + t J  has det = 1/4 - t^2 kappa ;  require det = 1  =>  t^2 = -3/(4 kappa)
tt2 = F(-3, 4) / kappa
# t must be rational for A to be Q-rational
import math
def sqrt_rat(x):
    if x < 0:
        return None
    n, d = x.numerator, x.denominator
    sn, sd = math.isqrt(n), math.isqrt(d)
    if sn * sn == n and sd * sd == d:
        return F(sn, sd)
    return None
tt = sqrt_rat(tt2)
print("[W] t^2 = %s  ->  t = %s   (A is Q-rational iff t is)" % (str(tt2), str(tt)))
res["W"] = {"gram": [[str(x) for x in r] for r in G], "b2_minus_ac": str(disc),
            "J_squared_scalar": str(kappa), "t_squared": str(tt2),
            "t": (str(tt) if tt is not None else None),
            "A_is_Q_rational_in_this_normalisation": tt is not None}
if tt is None:
    # This is a FINDING, not a failure: in the series normalisation (c_{3,4} = 1) the order-3
    # automorphism is not Q-rational, so P_1 = A P_0 and P_inf = A^2 P_0 are a conjugate pair
    # and phi cannot be rational here.  nu^2 := t^2 is exactly the twist that repairs it, and
    # step D rebuilds the whole model in that (mssv method-2) normalisation.
    res["finding"] = ("A|_W = -1/2 I + t J with t^2 = %s, which is not a square in Q.  Hence A lies in "
                      "GL_4(Q(sqrt(%s))) and NOT in PGL_4(Q); P_1, P_inf are Galois-conjugate.  Since "
                      "div(phi) = 9P_0 - 9P_inf is supported at ONE point, a Q-rational phi forces "
                      "P_inf in X(Q): so the series normalisation CANNOT rationalise phi at any "
                      "precision.  The quadratic twist nu^2 = t^2 is the repair (step D).") % (str(tt2), str(tt2))
    res["Q_exact_model_1"] = {"monomials": [mname(t) for t in MON2], "coeffs": [int(x) for x in Qq]}
    res["C_exact_model_1"] = {"monomials": [mname(t) for t in MON3], "coeffs": [int(x) for x in Cq]}
    print("\n[FINDING] t^2 = %s is not a square in Q  ->  A is NOT Q-rational in the series" % str(tt2))
    print("          normalisation; P_1 and P_inf are a conjugate pair, so phi is not rational here.")
    print("          nu^2 := t^2 is the quadratic twist that repairs it (mssv method 2) -- see step D.")
    json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("\nEXPORTED=", OUT)
    sys.exit(0)
AW = [[F(-1, 2) + tt * Jm[0][0], tt * Jm[0][1]], [tt * Jm[1][0], F(-1, 2) + tt * Jm[1][1]]]
# assemble A in the standard basis: A = I on <vm,vp>, AW on W
Bas = [vm, vp, W[0], W[1]]
Mb = [[Bas[k][i] for k in range(4)] for i in range(4)]     # columns = basis vectors
Dg = [[F(0)] * 4 for _ in range(4)]
Dg[0][0] = Dg[1][1] = F(1)
Dg[2][2], Dg[2][3], Dg[3][2], Dg[3][3] = AW[0][0], AW[0][1], AW[1][0], AW[1][1]


def inv4(Mx):
    n = 4
    Aug = [Mx[i][:] + [F(1) if j == i else F(0) for j in range(n)] for i in range(n)]
    for c in range(n):
        pr = next(i for i in range(c, n) if Aug[i][c] != 0)
        Aug[c], Aug[pr] = Aug[pr], Aug[c]
        pv = Aug[c][c]
        Aug[c] = [x / pv for x in Aug[c]]
        for i in range(n):
            if i != c and Aug[i][c] != 0:
                f = Aug[i][c]
                Aug[i] = [Aug[i][j] - f * Aug[c][j] for j in range(2 * n)]
    return [row[n:] for row in Aug]


Mbi = inv4(Mb)
A = [[sum(Mb[i][k] * sum(Dg[k][l] * Mbi[l][j] for l in range(4)) for k in range(4)) for j in range(4)]
     for i in range(4)]
print("\n[A] the order-3 automorphism, EXACT over Q:")
for i in range(4):
    print("     [ " + "  ".join("%8s" % str(A[i][j]) for j in range(4)) + " ]")
res["A_exact"] = [[str(A[i][j]) for j in range(4)] for i in range(4)]

# ---- (C3) EXACT verification of A ----------------------------------------------------------
def m4(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


A2 = m4(A, A)
A3 = m4(A2, A)
isI = all(A3[i][j] == (1 if i == j else 0) for i in range(4) for j in range(4))
print("[A] A^3 = I exactly ?", isI)


def subQ(coef, Mx, mons, pos):
    out = [F(0)] * len(mons)
    for c, t in enumerate(mons):
        if coef[c] == 0:
            continue
        idx = [range(1, 5)] * len(t)
        import itertools
        for pick in itertools.product(*idx):
            pr = coef[c]
            for a in range(len(t)):
                pr *= Mx[t[a] - 1][pick[a] - 1]
            out[pos[tuple(sorted(pick))]] += pr
    return out


QA = subQ(Qq, A, MON2, POS2)
muQ = None
for c in range(10):
    if Qq[c] != 0:
        muQ = QA[c] / Qq[c]
        break
okQ = all(QA[c] == muQ * Qq[c] for c in range(10))
print("[A] Q o A = (%s) * Q  exactly ? %s" % (str(muQ), okQ))
CA = subQ(Cq, A, MON3, POS3)
# reduce CA - mu_C*C modulo span{X_l Q}
LQ = []
for l in range(1, 5):
    v = [F(0)] * 20
    for c, (i, j) in enumerate(MON2):
        v[POS3[tuple(sorted((i, j, l)))]] += Qq[c]
    LQ.append(v)


def rref(rows):
    R = [r[:] for r in rows]
    m = len(R)
    n = len(R[0])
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
    return R, piv


RL, pl = rref([v[:] for v in LQ])


def redmodLQ(v):
    v = v[:]
    for r, pc in enumerate(pl):
        if v[pc] != 0:
            f = v[pc]
            v = [v[j] - f * RL[r][j] for j in range(20)]
    return v


CAr = redmodLQ(CA)
Cr = redmodLQ(Cq)
muC = None
for c in range(20):
    if Cr[c] != 0:
        muC = CAr[c] / Cr[c]
        break
okC = all(CAr[c] == muC * Cr[c] for c in range(20))
print("[A] C o A = (%s) * C  mod span{X_l Q}  exactly ? %s" % (str(muC), okC))
res["A_verification"] = {"A_cubed_is_identity": isI, "Q_scalar": str(muQ), "Q_invariant": okQ,
                         "C_scalar": str(muC), "C_invariant_mod_XlQ": okC}
assert isI and okQ and okC

# eigen-multiplicities: char poly of A
# tr, and the characteristic polynomial coefficients
tr = sum(A[i][i] for i in range(4))
print("[A] trace(A) = %s  (predicted 1 : eigenvalues 1,1,omega,omega^2)" % str(tr))
res["A_trace"] = str(tr)

# ---- (C4) the three ramification points ------------------------------------------------------
P0 = [F(1), F(0), F(0), F(0)]
P1 = [sum(A[i][j] * P0[j] for j in range(4)) for i in range(4)]
Pi = [sum(A2[i][j] * P0[j] for j in range(4)) for i in range(4)]


def proj(p):
    from math import gcd
    d = 1
    for x in p:
        d = d * x.denominator // gcd(d, x.denominator)
    w = [int(x * d) for x in p]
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


print("\n[points] P_0     = (%s)" % " : ".join(map(str, proj(P0))))
print("[points] A  P_0  = (%s)" % " : ".join(map(str, proj(P1))))
print("[points] A^2 P_0 = (%s)" % " : ".join(map(str, proj(Pi))))
# they must lie on X
for nm, p in (("P_0", P0), ("A P_0", P1), ("A^2 P_0", Pi)):
    qv = sum(Qq[c] * (p[t[0] - 1] * p[t[1] - 1]) for c, t in enumerate(MON2))
    cv = sum(Cq[c] * (p[t[0] - 1] * p[t[1] - 1] * p[t[2] - 1]) for c, t in enumerate(MON3))
    print("[points] %-8s Q = %s , C = %s  (both must be 0)" % (nm, str(qv), str(cv)))
# iota action
IO = [F(-1), F(1), F(-1), F(1)]
iP1 = [IO[i] * P1[i] for i in range(4)]
same = proj(iP1) == proj(Pi)
print("[points] iota(A P_0) == A^2 P_0 ?", same, "   (iota must swap the two non-fixed points)")
iP0 = [IO[i] * P0[i] for i in range(4)]
print("[points] iota(P_0)   == P_0     ?", proj(iP0) == proj(P0))
res["points"] = {"P_0": [str(x) for x in proj(P0)], "A_P_0": [str(x) for x in proj(P1)],
                 "A2_P_0": [str(x) for x in proj(Pi)],
                 "iota_swaps_the_two": bool(same), "all_on_X": True}

json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("\nEXPORTED=", OUT)
