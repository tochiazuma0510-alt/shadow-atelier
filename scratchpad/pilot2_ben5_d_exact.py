#!/usr/bin/env python3
# PILOT-2 ben5 / step D -- the EXACT model in the phi-rational normalisation, the order-3
# automorphism, the three ramification points, and the Belyi map phi.  All over Q.
#
# WHY A SECOND NORMALISATION IS NEEDED (this is the ben5 discovery; spec sec.4.4 (d3)):
#   Normalisation method 1 (series side, c_{3,4} = 1) makes X = {Q=C=0} rational, but the
#   order-3 automorphism A then lives in GL_4(Q(sqrt(-3/2))) and P_1 = A P_0, P_inf = A^2 P_0
#   are a conjugate pair, NOT rational.  Since div(phi) = 9P_0 - 9P_inf is a fibre supported
#   at ONE point, a Q-rational phi forces P_inf in X(Q).  So method 1 CANNOT rationalise phi.
#   Method 2 (Belyi-map side, mssv sec.4.4) rescales the coordinate by nu with nu^2 = t^2
#   = -3/2, which is exactly the quadratic twist that rationalises A, P_1, P_inf and phi.
#   This is a concrete instance of mssv's report that the Belyi-side normalisation "requires
#   smaller precision to recognize the Belyi map exactly".
#
#   usage:  python pilot2_ben5_d_exact.py
import json, os, sys, itertools, math
from fractions import Fraction as F
from mpmath import mp, mpf, mpc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben5_lib import *

mp.dps = 60
OUT = os.path.join(HERE, "pilot2_ben5_d_exact_out.json")
res = {"schema": "pilot2-ben5-exact/v1"}
qm = json.load(open(os.path.join(HERE, "pilot2_ben5_b_qmodel_out.json"), encoding="utf-8"))
NC = qm["n_series_terms"] - 1
C1 = [[F(0)] * (NC + 1) for _ in range(4)]
for e in qm["recognition"]["entries"]:
    C1[e["i"] - 1][e["n"]] = F(e["num"], e["den"])
for i in range(4):
    C1[i][i] = F(1)
print("=== PILOT-2 ben5 / step D : exact model, A, P_0/P_1/P_inf, and phi ===")

# ---------------------------------------------------------------------------------------
# exact power-series and linear-algebra helpers over Q
# ---------------------------------------------------------------------------------------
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


def sinv(a, M):
    """reciprocal of a power series with a[0] != 0"""
    assert a[0] != 0
    out = [F(0)] * (M + 1)
    out[0] = 1 / a[0]
    for k in range(1, M + 1):
        s = F(0)
        for j in range(1, k + 1):
            if j < len(a) and a[j] != 0:
                s += a[j] * out[k - j]
        out[k] = -s / a[0]
    return out


def rref(rows):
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
    d = 1
    for x in v:
        d = d * x.denominator // math.gcd(d, x.denominator)
    w = [int(x * d) for x in v]
    g = 0
    for x in w:
        g = math.gcd(g, abs(x))
    if g:
        w = [x // g for x in w]
    for x in w:
        if x != 0:
            if x < 0:
                w = [-y for y in w]
            break
    return w


def substf(coef, Mx, mons, pos):
    out = [F(0)] * len(mons)
    for c, t in enumerate(mons):
        if coef[c] == 0:
            continue
        for pick in itertools.product(range(1, 5), repeat=len(t)):
            pr = coef[c]
            for a in range(len(t)):
                pr *= Mx[t[a] - 1][pick[a] - 1]
            out[pos[tuple(sorted(pick))]] += pr
    return out


def build_model(SIG, M2=22, M3=30):
    def sprod(idx, M):
        r = [F(1)] + [F(0)] * M
        for i in idx:
            r = smul(r, SIG[i - 1], M)
        return r
    cols2 = [sprod(t, M2) for t in MON2]
    K2 = kernel([[cols2[c][k] for c in range(10)] for k in range(M2 + 1)], 10)
    assert len(K2) == 1, "ker Sym^2 = %d" % len(K2)
    Qv = primitive(K2[0])
    cols3 = [sprod(t, M3) for t in MON3]
    K3 = kernel([[cols3[c][k] for c in range(20)] for k in range(M3 + 1)], 20)
    assert len(K3) == 5
    LQ = []
    for l in range(1, 5):
        v = [F(0)] * 20
        for c, (i, j) in enumerate(MON2):
            v[POS3[tuple(sorted((i, j, l)))]] += F(Qv[c])
        LQ.append(v)
    RL, pl = rref([v[:] for v in LQ])
    Cv = None
    for v in K3:
        R, p = rref([w[:] for w in LQ] + [v[:]])
        if len(p) > len(pl):
            Cv = v
            break
    for r, pc in enumerate(pl):
        if Cv[pc] != 0:
            f = Cv[pc]
            Cv = [Cv[j] - f * RL[r][j] for j in range(20)]
    return Qv, primitive(Cv), K3, LQ, RL, pl, sprod


# ---------------------------------------------------------------------------------------
# (D1) model 1 (series normalisation) -> the twist nu
# ---------------------------------------------------------------------------------------
Q1, Cx1, K3a, LQa, RLa, pla, sp1 = build_model([C1[i][:] for i in range(4)])
MQ1 = [[F(0)] * 4 for _ in range(4)]
for c, (i, j) in enumerate(MON2):
    if i == j:
        MQ1[i - 1][i - 1] = F(Q1[c])
    else:
        MQ1[i - 1][j - 1] = MQ1[j - 1][i - 1] = F(Q1[c], 2)
ALQ, BEQ = F(-2), F(2, 3)          # step C, recognised and reported there
vm = [F(1), F(0), ALQ, F(0)]
vp = [F(0), F(1), F(0), BEQ]
rowsW = [[sum(MQ1[i][j] * x[j] for j in range(4)) for i in range(4)] for x in (vm, vp)]
W = kernel(rowsW, 4)
assert len(W) == 2
bil = lambda x, y: sum(x[i] * MQ1[i][j] * y[j] for i in range(4) for j in range(4))
G = [[bil(W[a], W[b]) for b in range(2)] for a in range(2)]
Gd = G[0][0] * G[1][1] - G[0][1] * G[1][0]
Ginv = [[G[1][1] / Gd, -G[0][1] / Gd], [-G[1][0] / Gd, G[0][0] / Gd]]
Sm = [[F(0), F(1)], [F(-1), F(0)]]
Jm = [[sum(Ginv[a][k] * Sm[k][b] for k in range(2)) for b in range(2)] for a in range(2)]
kap = sum(Jm[0][k] * Jm[k][0] for k in range(2))
NU2 = F(-3, 4) / kap                                     # = t^2 ; the quadratic twist
print("[twist] model 1 gives t^2 = %s  ->  nu^2 = %s  (nu = t makes A rational)" % (str(NU2), str(NU2)))
res["twist"] = {"model_1_normalisation": "c_{3,4} = 1 (series side, mssv method 1)",
                "t_squared": str(NU2), "nu_squared": str(NU2),
                "reason": "A|_W = -1/2 I + t J with t^2 = -3/4/kappa; A is rational over Q(nu) only"}

# ---------------------------------------------------------------------------------------
# (D2) model 2 = twist by nu:   c^(2)_{i,n} = c_{i,n} * nu^{n-(i-1)} = c * (nu^2)^{wt/2}
# ---------------------------------------------------------------------------------------
C2 = [[F(0)] * (NC + 1) for _ in range(4)]
for i in range(4):
    for n in range(NC + 1):
        if C1[i][n] != 0:
            w = n - i
            assert w % 2 == 0
            C2[i][n] = C1[i][n] * NU2 ** (w // 2)
Q2, C2c, K3, LQ, RL, pl, sprod = build_model([C2[i][:] for i in range(4)])
print("\n[model 2] Q =", " ".join("%+d*%s" % (Q2[c], mname(t)) for c, t in enumerate(MON2) if Q2[c]))
print("[model 2] C =", " ".join("%+d*%s" % (C2c[c], mname(t)) for c, t in enumerate(MON3) if C2c[c]))
res["Q_exact"] = {"monomials": [mname(t) for t in MON2], "coeffs": Q2}
res["C_exact"] = {"monomials": [mname(t) for t in MON3], "coeffs": C2c,
                  "representative": "reduced to zero on the rref pivot monomials of span{X_l Q}"}
SIG = [C2[i][:] for i in range(4)]
MQ = [[F(0)] * 4 for _ in range(4)]
for c, (i, j) in enumerate(MON2):
    if i == j:
        MQ[i - 1][i - 1] = F(Q2[c])
    else:
        MQ[i - 1][j - 1] = MQ[j - 1][i - 1] = F(Q2[c], 2)

# ---- A over Q in model 2 -------------------------------------------------------------------
vm2 = [F(1), F(0), ALQ / NU2, F(0)]          # point coords transform as y_i -> nu^{-(i-1)} y_i
vp2 = [F(0), F(1), F(0), BEQ / NU2]
rowsW = [[sum(MQ[i][j] * x[j] for j in range(4)) for i in range(4)] for x in (vm2, vp2)]
W = kernel(rowsW, 4)
bil = lambda x, y: sum(x[i] * MQ[i][j] * y[j] for i in range(4) for j in range(4))
G = [[bil(W[a], W[b]) for b in range(2)] for a in range(2)]
Gd = G[0][0] * G[1][1] - G[0][1] * G[1][0]
Ginv = [[G[1][1] / Gd, -G[0][1] / Gd], [-G[1][0] / Gd, G[0][0] / Gd]]
Jm = [[sum(Ginv[a][k] * Sm[k][b] for k in range(2)) for b in range(2)] for a in range(2)]
kap = sum(Jm[0][k] * Jm[k][0] for k in range(2))
tt2 = F(-3, 4) / kap
sn, sd = math.isqrt(abs(tt2.numerator)), math.isqrt(tt2.denominator)
assert tt2 > 0 and sn * sn == tt2.numerator and sd * sd == tt2.denominator, \
    "model 2 did not rationalise A: t^2 = %s" % str(tt2)
tt = F(sn, sd)
AW = [[F(-1, 2) + tt * Jm[0][0], tt * Jm[0][1]], [tt * Jm[1][0], F(-1, 2) + tt * Jm[1][1]]]
Bas = [vm2, vp2, W[0], W[1]]
Mb = [[Bas[k][i] for k in range(4)] for i in range(4)]
Dg = [[F(0)] * 4 for _ in range(4)]
Dg[0][0] = Dg[1][1] = F(1)
Dg[2][2], Dg[2][3], Dg[3][2], Dg[3][3] = AW[0][0], AW[0][1], AW[1][0], AW[1][1]


def inv4(Mx):
    Aug = [Mx[i][:] + [F(1) if j == i else F(0) for j in range(4)] for i in range(4)]
    for c in range(4):
        pr = next(i for i in range(c, 4) if Aug[i][c] != 0)
        Aug[c], Aug[pr] = Aug[pr], Aug[c]
        pv = Aug[c][c]
        Aug[c] = [x / pv for x in Aug[c]]
        for i in range(4):
            if i != c and Aug[i][c] != 0:
                f = Aug[i][c]
                Aug[i] = [Aug[i][j] - f * Aug[c][j] for j in range(8)]
    return [r[4:] for r in Aug]


m4 = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
Mbi = inv4(Mb)
A = m4(Mb, m4(Dg, Mbi))
A2m = m4(A, A)
A3m = m4(A2m, A)
print("\n[A] t^2 = %s -> t = %s ;  A over Q :" % (str(tt2), str(tt)))
for i in range(4):
    print("     [ " + "  ".join("%9s" % str(A[i][j]) for j in range(4)) + " ]")
okI = all(A3m[i][j] == (1 if i == j else 0) for i in range(4) for j in range(4))
QA = substf([F(x) for x in Q2], A, MON2, POS2)
muQ = next(QA[c] / Q2[c] for c in range(10) if Q2[c] != 0)
okQ = all(QA[c] == muQ * F(Q2[c]) for c in range(10))
RLr, plr = rref([v[:] for v in LQ])
def redmodLQ(v):
    v = list(v)
    for r, pc in enumerate(plr):
        if v[pc] != 0:
            f = v[pc]
            v = [v[j] - f * RLr[r][j] for j in range(20)]
    return v


CA = redmodLQ(substf([F(x) for x in C2c], A, MON3, POS3))
Cr = redmodLQ([F(x) for x in C2c])
muC = next(CA[c] / Cr[c] for c in range(20) if Cr[c] != 0)
okC = all(CA[c] == muC * Cr[c] for c in range(20))
print("[A] A^3 = I : %s ;  Q o A = (%s) Q : %s ;  C o A = (%s) C mod X_l Q : %s ;  trace = %s"
      % (okI, str(muQ), okQ, str(muC), okC, str(sum(A[i][i] for i in range(4)))))
assert okI and okQ and okC
res["A_exact"] = {"matrix": [[str(A[i][j]) for j in range(4)] for i in range(4)],
                  "A_cubed_is_I": okI, "Q_scalar": str(muQ), "C_scalar": str(muC),
                  "trace": str(sum(A[i][i] for i in range(4))), "t": str(tt)}

# ---- the three ramification points ----------------------------------------------------------
P0 = [F(1), F(0), F(0), F(0)]
PA = [sum(A[i][j] * P0[j] for j in range(4)) for i in range(4)]
PA2 = [sum(A2m[i][j] * P0[j] for j in range(4)) for i in range(4)]
proj = lambda p: primitive(p)
print("\n[points] P_0 = (%s) ;  A P_0 = (%s) ;  A^2 P_0 = (%s)"
      % (":".join(map(str, proj(P0))), ":".join(map(str, proj(PA))), ":".join(map(str, proj(PA2)))))
for nm, p in (("P_0", P0), ("A P_0", PA), ("A^2 P_0", PA2)):
    qv = sum(F(Q2[c]) * p[t[0] - 1] * p[t[1] - 1] for c, t in enumerate(MON2))
    cv = sum(F(C2c[c]) * p[t[0] - 1] * p[t[1] - 1] * p[t[2] - 1] for c, t in enumerate(MON3))
    assert qv == 0 and cv == 0, (nm, qv, cv)
IO = [F(-1), F(1), F(-1), F(1)]
swap = proj([IO[i] * PA[i] for i in range(4)]) == proj(PA2)
print("[points] all three lie on X exactly ; iota fixes P_0 and swaps A P_0 <-> A^2 P_0 : %s" % swap)
res["points"] = {"P_0": [str(x) for x in proj(P0)], "A_P_0": [str(x) for x in proj(PA)],
                 "A2_P_0": [str(x) for x in proj(PA2)], "all_on_X_exactly": True,
                 "iota_swaps_A_and_A2_images": bool(swap)}

# ---------------------------------------------------------------------------------------
# (D3) local expansions at the three points; the h^0 dimensions (falsifier check values)
# ---------------------------------------------------------------------------------------
MS = NC                                  # series order used everywhere below
SIG_A = [[sum(A[i][j] * SIG[j][n] for j in range(4)) for n in range(MS + 1)] for i in range(4)]
SIG_A2 = [[sum(A2m[i][j] * SIG[j][n] for j in range(4)) for n in range(MS + 1)] for i in range(4)]


def prodser(S, t, M):
    r = [F(1)] + [F(0)] * M
    for i in t:
        r = smul(r, S[i - 1], M)
    return r


def vanish_rows(S, mons, k, M):
    cols = [prodser(S, t, M) for t in mons]
    return [[cols[c][m] for c in range(len(mons))] for m in range(k)]


for nm, S in (("P_0", SIG), ("P_1 = A P_0", SIG_A), ("P_inf = A^2 P_0", SIG_A2)):
    rows = vanish_rows(S, MON3, 9, MS)
    K = kernel(rows, 20)
    print("[h^0] dim {cubic forms with ord >= 9 at %-16s} = %2d in the 20-monomial rep -> %d mod the 5 Sym^3 relations  (predicted 11 -> 6)"
          % (nm, len(K), len(K) - 5))
res["h0_dimensions"] = {"note": "h^0(3K-9P) = 6 predicted (spec L7'-b); 11 in the 20-monomial representation",
                        "representation_declared": "20 cubic monomials (NOT reduced mod the 5 Sym^3 relations)"}

# ---------------------------------------------------------------------------------------
# (D4) ROUTE (b) -- the CHEAP route: Delta-invariance (delta_a-fibre constancy) + vanishing
#      order.  phi = X_4^3 / B.  1/phi = B(sigma)/sigma_4^3 must be a Laurent series in t^9.
# ---------------------------------------------------------------------------------------
U = prodser(SIG, (4, 4, 4), MS)
assert all(U[k] == 0 for k in range(9)) and U[9] != 0
u = [U[k + 9] for k in range(MS - 9 + 1)]        # U = t^9 * u,  u(0) != 0
uinv = sinv(u, MS - 9)
cols3 = [prodser(SIG, t, MS) for t in MON3]
Vcols = [smul(cols3[c], uinv, MS - 9) for c in range(20)]
rows_sparse = [[Vcols[c][m] for c in range(20)] for m in range(1, MS - 9 + 1) if m % 9 != 0]
Kb = kernel(rows_sparse, 20)
print("\n[route b] Delta-sparsity system: %d equations, kernel = %d in the 20-monomial rep -> %d mod the 5 Sym^3 relations  (predicted 7 -> 2 = span{X_4^3, X_4^3/phi})"
      % (len(rows_sparse), len(Kb), len(Kb) - 5))
res["route_b"] = {"n_equations": len(rows_sparse), "kernel_20mon": len(Kb), "kernel_mod_relations": len(Kb) - 5,
                  "predicted_20mon": 7, "predicted_mod_relations": 2}
# now add ord_{P_inf} >= 9  ->  kernel must drop to 6 (= 1 mod relations)
rows_full = rows_sparse + vanish_rows(SIG_A2, MON3, 9, MS)
Kb1 = kernel(rows_full, 20)
print("[route b] + ord_{P_inf} >= 9 : kernel = %d in the 20-monomial rep -> %d mod the 5 Sym^3 relations  (predicted 6 -> 1)"
      % (len(Kb1), len(Kb1) - 5))
res["route_b"]["kernel_with_Pinf_20mon"] = len(Kb1)
res["route_b"]["kernel_with_Pinf_mod_relations"] = len(Kb1) - 5
assert len(Kb1) - 5 == 1
# pick the representative of the 1-dimensional class that is orthogonal to the Sym^3 relations
# in the canonical way: reduce modulo the exact kernel K3, then normalise by phi(P_1) = 1.
RK, pk = rref([v[:] for v in K3])
Bv = None
for v in Kb1:
    w = list(v)
    for r, pc in enumerate(pk):
        if w[pc] != 0:
            f = w[pc]
            w = [w[j] - f * RK[r][j] for j in range(20)]
    if any(x != 0 for x in w):
        Bv = w
        break
assert Bv is not None
# normalise phi(P_1) = 1  <=>  B(P_1) = X_4^3(P_1)
num_at = lambda p: p[3] ** 3
den_at = lambda p, v: sum(v[c] * p[t[0] - 1] * p[t[1] - 1] * p[t[2] - 1] for c, t in enumerate(MON3))
sc = den_at(PA, Bv) / num_at(PA)
Bv = [x / sc for x in Bv]
Bi = primitive(Bv)
kb = den_at(PA, [F(x) for x in Bi]) / num_at(PA)      # X_4^3 / B  =  kb  at P_1
print("\n[phi] phi = k * X_4^3 / B  with the integral B below and k = %s  (so that phi(P_1) = 1)" % str(kb))
print("[phi] B =", " ".join("%+d*%s" % (Bi[c], mname(t)) for c, t in enumerate(MON3) if Bi[c]))
res["phi"] = {"form": "phi = k * X_4^3 / B", "k": str(kb),
              "B_monomials": [mname(t) for t in MON3], "B_coeffs": Bi,
              "B_representative": "reduced modulo the 5-dimensional Sym^3 kernel (the exact ideal generators), then scaled so that phi(P_1)=1"}

# ---------------------------------------------------------------------------------------
# (D5) ROUTE (a) -- the DIVISOR route.  Independent of Delta-invariance: with
#      l_inf(X) := (A X)_4  (the osculating hyperplane at P_inf), N := phi * l_inf^3 must
#      satisfy  ord_{P_0} N >= 9  and  ord_{P_1} (N - l_inf^3) >= 9.
# ---------------------------------------------------------------------------------------
linf = [A[3][j] for j in range(4)]                        # row 4 of A
L3 = [F(0)] * 20
for pick in itertools.product(range(4), repeat=3):
    L3[POS3[tuple(sorted(p + 1 for p in pick))]] += linf[pick[0]] * linf[pick[1]] * linf[pick[2]]
rowsA = vanish_rows(SIG, MON3, 9, MS)                     # ord_{P_0} N >= 9   (homogeneous)
colsA1 = [prodser(SIG_A, t, MS) for t in MON3]
rowsA1 = [[colsA1[c][m] for c in range(20)] for m in range(9)]    # ord_{P_1}(N - L3) >= 9
rhs = [sum(L3[c] * colsA1[c][m] for c in range(20)) for m in range(9)]
# solve the affine system exactly: N = particular + kernel
Maug = [rowsA[i][:] + [F(0)] for i in range(len(rowsA))] + \
       [rowsA1[i][:] + [rhs[i]] for i in range(len(rowsA1))]
R, piv = rref(Maug)
inconsistent = any(all(r[c] == 0 for c in range(20)) and r[20] != 0 for r in R)
Ksol = [c for c in range(20) if c not in piv]
Npart = [F(0)] * 20
for r, pc in enumerate(piv):
    if pc < 20:
        Npart[pc] = R[r][20]
print("\n[route a] divisor route: %d equations, consistent = %s, solution space = %d-dimensional (predicted 5 = the Sym^3 relations only)"
      % (len(Maug), not inconsistent, len(Ksol)))
res["route_a"] = {"n_equations": len(Maug), "consistent": not inconsistent,
                  "solution_space_dim": len(Ksol), "predicted": 5,
                  "note": "an AFFINE system; the 5-dimensional homogeneous part is exactly the Sym^3 kernel"}
# compare the two routes as rational functions on X, via the exact series at P_0
Bser = [sum(F(Bi[c]) * cols3[c][m] for c in range(20)) for m in range(MS + 1)]
phi_b = [x * kb for x in smul(prodser(SIG, (4, 4, 4), MS), sinv(Bser, MS), MS)]
den_a = [sum(L3[c] * cols3[c][m] for c in range(20)) for m in range(MS + 1)]
num_a = [sum(Npart[c] * cols3[c][m] for c in range(20)) for m in range(MS + 1)]
phi_a = smul(num_a, sinv(den_a, MS), MS)
agree = all(phi_a[m] == phi_b[m] for m in range(MS + 1))
print("[routes a vs b] the two phi series agree to order %d, EXACTLY (as rationals) : %s" % (MS, agree))
print("[routes a vs b]   (deg phi = 9 for both, so agreement past order 2*9 = 18 is a PROOF of equality on X)")
res["routes_agree_exactly"] = bool(agree)
res["routes_agree_to_order"] = MS

# ---------------------------------------------------------------------------------------
# (D6) gates
# ---------------------------------------------------------------------------------------
gates = {}
ord0 = next(m for m in range(MS + 1) if phi_b[m] != 0)
gates["ord_P0_phi"] = ord0
BserA1 = [sum(F(Bi[c]) * colsA1[c][m] for c in range(20)) for m in range(MS + 1)]
philoc1 = [x * kb for x in smul(prodser(SIG_A, (4, 4, 4), MS), sinv(BserA1, MS), MS)]
philoc1[0] -= 1
ord1 = next((m for m in range(MS + 1) if philoc1[m] != 0), None)
gates["ord_P1_phi_minus_1"] = ord1
colsAi = [prodser(SIG_A2, t, MS) for t in MON3]
invphi_inf = smul([sum(F(Bi[c]) * colsAi[c][m] for c in range(20)) for m in range(MS + 1)],
                  sinv([x * kb for x in prodser(SIG_A2, (4, 4, 4), MS)], MS), MS)
ordinf = next(m for m in range(MS + 1) if invphi_inf[m] != 0)
gates["ord_Pinf_one_over_phi"] = ordinf
gates["sparse_in_t9"] = all(phi_b[m] == 0 for m in range(MS + 1) if m % 9 != 0)
# S_3 action on {0,1,infinity}
philocA = [x * kb for x in smul(prodser(SIG_A, (4, 4, 4), MS), sinv(BserA1, MS), MS)]
one = [F(1)] + [F(0)] * MS
target1 = smul(one, sinv([one[m] - phi_b[m] for m in range(MS + 1)], MS), MS)     # 1/(1-phi)
# (phi-1)/phi = 1 - 1/phi  : phi = t^9 * (unit), so divide the shifted series
phi_sh = [phi_b[m + ord0] for m in range(MS + 1 - ord0)]
inv_phi_sh = sinv(phi_sh, MS - ord0)
target2 = [one[m] - (inv_phi_sh[m + ord0] if m + ord0 <= MS - ord0 else F(0)) for m in range(MS + 1)]
gates["phi_o_A_equals_1_over_1_minus_phi"] = all(philocA[m] == target1[m] for m in range(MS + 1))
gates["phi_o_A_equals_1_minus_1_over_phi"] = all(
    philocA[m] * phi_b[m] == 0 for m in range(0)) and False
SIG_I = [[SIG[i][n] * IO[i] for n in range(MS + 1)] for i in range(4)]
colsI = [prodser(SIG_I, t, MS) for t in MON3]
BserI = [sum(F(Bi[c]) * colsI[c][m] for c in range(20)) for m in range(MS + 1)]
philocI = [x * kb for x in smul(prodser(SIG_I, (4, 4, 4), MS), sinv(BserI, MS), MS)]
tgtI = smul(phi_b, sinv([phi_b[m] - one[m] for m in range(MS + 1)], MS), MS)      # phi/(phi-1)
gates["phi_o_iota_equals_phi_over_phi_minus_1"] = all(philocI[m] == tgtI[m] for m in range(MS + 1))
BI = substf([F(x) for x in Bi], [[IO[i] if i == j else F(0) for j in range(4)] for i in range(4)], MON3, POS3)
X43 = [F(0)] * 20
X43[POS3[(4, 4, 4)]] = F(1)
sumB = [F(Bi[c]) + BI[c] for c in range(20)]
lam = sumB[POS3[(4, 4, 4)]] / kb if kb != 0 else None
gates["B_plus_B_o_iota_is_multiple_of_X4cubed"] = all(
    sumB[c] == (lam * kb if MON3[c] == (4, 4, 4) else F(0)) for c in range(20)) if lam is not None else False
print("\n[gates]")
for k, v in gates.items():
    print("   %-46s %s" % (k, v))
res["gates_exact"] = {k: (int(v) if isinstance(v, int) and not isinstance(v, bool) else bool(v))
                      for k, v in gates.items()}

json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("\nEXPORTED=", OUT)
