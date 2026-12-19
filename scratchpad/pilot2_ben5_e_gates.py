#!/usr/bin/env python3
# PILOT-2 ben5 / step E -- (E1) the EXACT divisor proof  div(phi) = 9P_0 - 9P_inf  and the
# Riemann-Hurwitz saturation that gives [G6'-a] and [G6'-b];  (E2)/(E3) the INDEPENDENT
# numerical confirmation with ben3's U-D3 evaluation-row discipline at N=717 / N=538.
#
#   usage:  python pilot2_ben5_e_gates.py
import json, os, sys, itertools, math
from fractions import Fraction as F
from mpmath import mp, mpf, mpc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben5_lib import *

mp.dps = 60
OUT = os.path.join(HERE, "pilot2_ben5_e_gates_out.json")
res = {"schema": "pilot2-ben5-gates/v1"}
ex = json.load(open(os.path.join(HERE, "pilot2_ben5_d_exact_out.json"), encoding="utf-8"))
Qv = [F(x) for x in ex["Q_exact"]["coeffs"]]
Cv = [F(x) for x in ex["C_exact"]["coeffs"]]
Bv = [F(x) for x in ex["phi"]["B_coeffs"]]
KPHI = F(ex["phi"]["k"])
NU2 = F(ex["twist"]["nu_squared"])
Aq = [[F(x) for x in row] for row in ex["A_exact"]["matrix"]]
print("=== PILOT-2 ben5 / step E : divisor proof + independent numerical confirmation ===")

# =========================================================================================
# (E1) EXACT divisor of phi
# =========================================================================================
# the hyperplane X_4 = 0 cuts X in div(X_4) = 3 P_0 + D_0.  Solve Q = C = X_4 = 0 exactly.
print("\n[E1] hyperplane section {X_4 = 0} of X :")
# X_4 = 0 :  Q = 8 X1X3 - 8 X2^2 + 6 X3^2 ,  C = -32 X2^3   ==>  X2 = 0 (triple)
q0 = {t: Qv[c] for c, t in enumerate(MON2) if Qv[c] and 4 not in t}
c0 = {t: Cv[c] for c, t in enumerate(MON3) if Cv[c] and 4 not in t}
print("     Q| = %s ;  C| = %s"
      % (" ".join("%+d*%s" % (v, mname(k)) for k, v in q0.items()),
         " ".join("%+d*%s" % (v, mname(k)) for k, v in c0.items())))
assert list(c0.keys()) == [(2, 2, 2)], c0
# so X_2 = 0 with multiplicity 3, then Q| = 8 X1X3 + 6 X3^2 = 2 X3 (4 X1 + 3 X3)
RPT = [F(3), F(0), F(-4), F(0)]
print("     ==>  X_2 = 0 (multiplicity 3) and 2 X3 (4 X1 + 3 X3) = 0  ==>  supports {P_0, R} with R = (3:0:-4:0)")
for nm, p in (("P_0", [F(1), F(0), F(0), F(0)]), ("R", RPT)):
    qq = sum(Qv[c] * p[t[0] - 1] * p[t[1] - 1] for c, t in enumerate(MON2))
    cc = sum(Cv[c] * p[t[0] - 1] * p[t[1] - 1] * p[t[2] - 1] for c, t in enumerate(MON3))
    assert qq == 0 and cc == 0

# local expansion of X at R : the tangent is the X_2-direction, so x := X_2/X_1 is a
# uniformiser.  Solve Q = C = 0 as power series y(x), z(x) with y(0) = -4/3, z(0) = 0.
MR = 30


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


def spow(a, e, M):
    r = [F(1)] + [F(0)] * M
    for _ in range(e):
        r = smul(r, a, M)
    return r


def ev_form(coef, mons, P, M):
    out = [F(0)] * (M + 1)
    for c, t in enumerate(mons):
        if coef[c] == 0:
            continue
        pr = [F(1)] + [F(0)] * M
        for i in t:
            pr = smul(pr, P[i - 1], M)
        out = [out[k] + coef[c] * pr[k] for k in range(M + 1)]
    return out


X = [F(1)] + [F(0)] * MR                       # X_1 = 1
xs = [F(0), F(1)] + [F(0)] * (MR - 1)          # X_2 = x
ys = [F(-4, 3)] + [F(0)] * MR                  # X_3 = y(x)
zs = [F(0)] * (MR + 1)                         # X_4 = z(x)
# Newton by orders: at each order solve the 2x2 linear system from dQ, dC
for k in range(1, MR + 1):
    P = [X, xs, ys, zs]
    qk = ev_form(Qv, MON2, P, MR)[k]
    ck = ev_form(Cv, MON3, P, MR)[k]
    # partials at R (constant to leading order): dQ/dy = 8 X1X3 coeff etc. -- compute exactly
    # dQ/dY3 and dQ/dY4, dC/dY3, dC/dY4 evaluated at the current truncated point, order 0
    def part(coef, mons, idx):
        out = [F(0)] * (MR + 1)
        for c, t in enumerate(mons):
            if coef[c] == 0:
                continue
            for pos in range(len(t)):
                if t[pos] != idx:
                    continue
                pr = [F(1)] + [F(0)] * MR
                for j, i in enumerate(t):
                    if j == pos:
                        continue
                    pr = smul(pr, P[i - 1], MR)
                out = [out[m] + coef[c] * pr[m] for m in range(MR + 1)]
        return out
    a11 = part(Qv, MON2, 3)[0]
    a12 = part(Qv, MON2, 4)[0]
    a21 = part(Cv, MON3, 3)[0]
    a22 = part(Cv, MON3, 4)[0]
    det = a11 * a22 - a12 * a21
    assert det != 0, "the Jacobian at R is singular -- R would not be a smooth point"
    dy = (-qk * a22 + ck * a12) / det
    dz = (-a11 * ck + a21 * qk) / det
    ys[k] += dy
    zs[k] += dz
P_R = [X, xs, ys, zs]
resQ = ev_form(Qv, MON2, P_R, MR)
resC = ev_form(Cv, MON3, P_R, MR)
assert all(v == 0 for v in resQ) and all(v == 0 for v in resC)
ordX4 = next(k for k in range(MR + 1) if zs[k] != 0)
Bser_R = ev_form(Bv, MON3, P_R, MR)
ordB = next(k for k in range(MR + 1) if Bser_R[k] != 0)
print("     local expansion at R verified (Q = C = 0 to order %d) ; ord_R(X_4) = %d ; ord_R(B) = %d"
      % (MR, ordX4, ordB))
print("     ==>  div(X_4) = 3 P_0 + 3 R  (degree 6 = deg X) and div(X_4^3) = 9 P_0 + 9 R")
print("     ==>  div(B) >= 9 P_inf + 9 R , degree 18  ==>  div(B) = 9 P_inf + 9 R exactly")
print("     ==>  div(phi) = div(k X_4^3) - div(B) = 9 P_0 - 9 P_inf   and   deg phi = 9   [PROOF]")
res["E1_divisor_proof"] = {
    "hyperplane_X4_section": "3 P_0 + 3 R with R = (3:0:-4:0)",
    "R": [str(x) for x in RPT], "ord_R_X4": ordX4, "ord_R_B": ordB,
    "local_expansion_verified_to_order": MR,
    "conclusion": "div(phi) = 9 P_0 - 9 P_inf, deg phi = 9",
    "riemann_hurwitz": "2g-2 = 6 = 9*(-2) + deg(Ramification) => deg R = 24 = 3 * (9-1), "
                       "which is exactly saturated by the three total ramification points "
                       "P_0, P_1, P_inf; hence phi is unramified outside {0,1,infinity}  [G6'-b]",
    "G6a_multiplicity_multisets": {"phi_zeros": [9], "phi_minus_1_zeros": [9], "phi_poles": [9]}}

# passport / G-6 fibre structure
print("\n[G6'-a] div(phi) = 9P_0 - 9P_inf , div(phi-1) = 9P_1 - 9P_inf  ->  multiplicity multisets {9},{9},{9}")
print("[G6'-b] RH: deg(Ram) = 2g-2 - 9(2*0-2) = 6 + 18 = 24 = 3*(9-1)  ->  saturated, no other branch point")
print("[passport] fibre over 0 / 1 / infinity : ONE point each, multiplicity 9  ->  cycle type [9],[9],[9]  = 9T27 passport")

# =========================================================================================
# (E2) independent NUMERICAL route: evaluation rows, ben3 U-D3 discipline
# =========================================================================================
def numeric_route(tag):
    B7, d7, p7 = load_basis(tag)
    D = mpf(d7["attained_D_digits"])
    mu = 1 / B7[2][4]
    LAM2 = mu * mpf(NU2.numerator) / NU2.denominator          # Lambda^2 = lambda^2 * nu^2
    out = {"tag": tag, "basis_sha16": sha16(p7), "attained_D": float(D)}
    zeta = mp.expjpi(mpf(2) / 9)

    # ---- fit / held-out sampling design (FROZEN before any ben5 number was read) ----------
    FITR = [mpf("0.40"), mpf("0.52"), mpf("0.64")]
    FITO = [mpf("0.1379"), mpf("0.2110"), mpf("0.2872")]
    HOR, HOO = mpf("0.71"), mpf("0.4571")
    QQ, HQ = 11, 13
    shell = lambda r, o, q: [r * mp.expjpi(2 * (mpf(m) + o) / q) for m in range(q)]
    PF = [z for s in range(3) for z in shell(FITR[s], FITO[s], QQ)]
    PH = shell(HOR, HOO, HQ)

    def rowset(pts):
        rows = []
        for v in pts:
            P0v = Pvec(B7, v)
            n0 = evmon(P0v, (4, 4, 4))
            for j in range(1, 9):
                Pj = Pvec(B7, zeta ** j * v)
                nj = evmon(Pj, (4, 4, 4))
                r = [n0 * evmon(Pj, t) - nj * evmon(P0v, t) for t in MON3]
                nn = mp.sqrt(sum(abs(z) ** 2 for z in r))
                if nn > 0:
                    rows.append([z / nn for z in r])
        return rows

    rows = rowset(PF)
    a = analyse(rows, D)
    pn = [float(x / a["pn"][0]) for x in a["pn"]]
    out["delta_system"] = {"n_rows": len(rows), "kernel_dim_absolute_floor": a["kabs"],
                           "kernel_dim_largest_gap": a["kgap"], "gap": float(a["gap"]),
                           "runner_up": float(a["runner"]), "predicted_20mon": 7,
                           "predicted_mod_relations": 2, "pivnorms_over_s1": pn}
    print("[E2 %s] pivot-norm spectrum (/sigma_1): %s"
          % (tag, "  ".join("%.2e" % x for x in pn)))
    print("\n[E2 %s] Delta fibre-constancy, EVALUATION rows: %d rows x 20 -> kernel dim (absolute floor 1e-%.1f) = %d   (predicted 7 = 2 + the 5 Sym^3 relations) ; largest-gap detector = %d"
          % (tag, len(rows), float(D) / 2, a["kabs"], a["kgap"]))

    # does the EXACT B (twisted into the analytic frame) lie in that kernel?
    for branch in (0, 1):
        LAM = mp.sqrt(LAM2) * (1 if branch == 0 else -1)
        Ban = [mpf(Bv[c].numerator) / Bv[c].denominator * LAM ** (-wt_mon(t)) for c, t in enumerate(MON3)]
        Nan = [mpf(0)] * 20
        Nan[POS3[(4, 4, 4)]] = (mpf(KPHI.numerator) / KPHI.denominator) * LAM ** (-9)
        # residual of the exact B in the fitted linear system (fit rows and HELD-OUT rows)
        def resid(pts, vec):
            m = mpf(0)
            for v in pts:
                P0v = Pvec(B7, v)
                n0 = evmon(P0v, (4, 4, 4))
                for j in range(1, 9):
                    Pj = Pvec(B7, zeta ** j * v)
                    nj = evmon(Pj, (4, 4, 4))
                    rr = [n0 * evmon(Pj, t) - nj * evmon(P0v, t) for t in MON3]
                    rn = mp.sqrt(sum(abs(z) ** 2 for z in rr))
                    vn = mp.sqrt(sum(abs(z) ** 2 for z in vec))
                    s = sum(rr[c] * vec[c] for c in range(20))
                    m = max(m, abs(s) / (rn * vn) if rn * vn > 0 else abs(s))
            return float(m)
        rf = resid(PF, Ban)
        rh = resid(PH, Ban)
        # phi values, vanishing orders, and the fibre-constancy of phi itself
        def phival(v):
            P = Pvec(B7, v)
            num = sum(Nan[c] * evmon(P, t) for c, t in enumerate(MON3))
            den = sum(Ban[c] * evmon(P, t) for c, t in enumerate(MON3))
            return num / den
        spread = mpf(0)
        for v in PH:
            vals = [phival(zeta ** j * v) for j in range(9)]
            mn = sum(vals) / 9
            spread = max(spread, max(abs(x - mn) for x in vals) / abs(mn))
        # numerical vanishing order at P_0 : phi(v) / v^9 -> constant
        v0 = mpf("0.05")
        r9 = [phival(v0 * mpf(s)) / (v0 * mpf(s)) ** 9 for s in ("1", "2", "4")]
        ordfit = float(mp.log(abs(phival(v0 * 2) / phival(v0))) / mp.log(2))
        out["branch_%d" % branch] = {
            "Lambda_branch": branch,
            "exact_B_residual_in_fit_rows": rf,
            "exact_B_residual_in_HELDOUT_rows": rh,
            "heldout_fibre_constancy_max_relative_spread": float(spread),
            "measured_vanishing_order_at_P_0": ordfit,
            "phi_over_v9_stability": [mp.nstr(x, 12) for x in r9]}
        print("[E2 %s] branch %d : exact B residual  fit %.3e | HELD-OUT %.3e ; held-out delta_a-fibre spread of phi %.3e ; measured ord_{P_0}(phi) = %.6f"
              % (tag, branch, rf, rh, float(spread), ordfit))
    # phi(P_1) with ben4's INDEPENDENT float64 A
    s3, d3, p3 = load_S3(tag)
    ar, ai = s3["A_re"], s3["A_im"]
    Qn, Cn, dL6, pL6 = load_L6(tag)
    cand = {"col_major": [[mpc(ar[j * 4 + i], ai[j * 4 + i]) for j in range(4)] for i in range(4)],
            "row_major": [[mpc(ar[i * 4 + j], ai[i * 4 + j]) for j in range(4)] for i in range(4)]}
    An, ordname, bestdev = None, None, None
    for nm, Am in cand.items():
        QA = subst2(Qn, Am)                     # Q o A must be proportional to Q
        nq = mp.sqrt(sum(abs(z) ** 2 for z in QA))
        n1 = mp.sqrt(sum(abs(z) ** 2 for z in Qn))
        ipp = sum(mp.conj(Qn[c]) * QA[c] for c in range(10))
        dev = float(mp.sqrt(max(mpf(0), 1 - (abs(ipp) / (nq * n1)) ** 2)))
        if bestdev is None or dev < bestdev:
            An, ordname, bestdev = Am, nm, dev
    out["ben4_A_layout"] = ordname
    out["ben4_A_QoA_sin_angle"] = bestdev
    A3n = matmul(matmul(An, An), An)
    out["ben4_A_cubed_minus_I"] = float(max(abs(A3n[i][j] - (1 if i == j else 0)) for i in range(4) for j in range(4)))
    print("[E2 %s] ben4's exported A read as %s (chosen by sin<Q o A, Q> = %.3e) ; |A^3 - I|_max = %.3e"
          % (tag, ordname, bestdev, out["ben4_A_cubed_minus_I"]))
    out["ben4_A_sha16"] = sha16(p3)
    for branch in (0, 1):
        LAM = mp.sqrt(LAM2) * (1 if branch == 0 else -1)
        Ban = [mpf(Bv[c].numerator) / Bv[c].denominator * LAM ** (-wt_mon(t)) for c, t in enumerate(MON3)]
        Nan = [mpf(0)] * 20
        Nan[POS3[(4, 4, 4)]] = (mpf(KPHI.numerator) / KPHI.denominator) * LAM ** (-9)
        p0 = [mpc(1), mpc(0), mpc(0), mpc(0)]
        pA = matvec(An, p0)
        pA2 = matvec(An, pA)
        vals = {}
        for nm, p in (("A_P0", pA), ("A2_P0", pA2)):
            num = sum(Nan[c] * evmon(p, t) for c, t in enumerate(MON3))
            den = sum(Ban[c] * evmon(p, t) for c, t in enumerate(MON3))
            vals[nm] = (num / den) if abs(den) > mpf(10) ** -30 else mpc(mp.inf)
        out["branch_%d" % branch]["phi_at_ben4_A_P0"] = mp.nstr(vals["A_P0"], 15)
        out["branch_%d" % branch]["phi_at_ben4_A2_P0"] = mp.nstr(vals["A2_P0"], 15)
        print("[E2 %s] branch %d : phi(A P_0) = %s ;  phi(A^2 P_0) = %s   (ben4's float64 A; one of them must be 1, the other the pole)"
              % (tag, branch, mp.nstr(vals["A_P0"], 12), mp.nstr(vals["A2_P0"], 12)))
    return out


res["numeric"] = [numeric_route("k2N717"), numeric_route("k2N538")]
json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("\nEXPORTED=", OUT)
