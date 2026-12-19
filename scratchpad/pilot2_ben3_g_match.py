#!/usr/bin/env python3
"""PILOT-2 ben3 / CAL -- step G: [CAL-b] / [CAL-c] against the printed KMSV Example 5.27.

spec sec.5 G-5-CAL, [CAL-PASS] definition:
    exists A in PGL_3(C) carrying the printed quartic AND the printed phi simultaneously
    to ours, with all coefficient residuals < eps after max|.| = 1 normalisation, and
    eps := 10^(-D_CAL/2) with the absolute condition eps <= 1e-6.

Structure of the test (fixed BEFORE looking at any residual):
  G1  s-free ratios.  Our echelon basis uses v = w/rho, KMSV's uses u = Theta*w, and both
      put the pivots at n = 0,1,2 (both are machine outputs), so the change of basis is
      forced to be A = diag(1, s, s^2), s = Theta*rho.  Ratios of quartic coefficients
      inside one (j+2k) weight class are then invariant -- they are the spec's "weight-0
      multiplicative invariants" (L7'-d) and are compared to the printed values with NO
      free parameter at all.
  G2  s from the geometry: our P_inf = (0 : c_inf : 1) and the printed one is (0 : nu : 1),
      so s = c_inf / nu.  The complex-conjugate dessin is the OTHER member of the Galois
      orbit, so BOTH branches nu and nubar are tried and the data chooses.
  G3  full quartic residual under A = diag(1,s,s^2).
  G4  Gauss-Newton over all 8 parameters of PGL_3 starting from that A, to show the
      solution is there and is the diagonal one (Aut(X,phi) = 1 => A unique).
  G5  phi: the same A must carry the printed phi to ours.
  G6  LLL recognition of the s-free invariants in Q(sqrt(-7)) with the [1, nu] basis.
"""
import json
import os
import sys
from fractions import Fraction as F

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben3_a_printed import K, NU, QUARTIC, P2, P1, P0, DEN_C   # noqa: E402

mp.mp.dps = 60
TAG = sys.argv[1] if len(sys.argv) > 1 else "k2N418"
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = json.load(open(os.path.join(HERE, f"pilot2_ben3_f_geom_{TAG}_out.json")))
PROD = json.load(open(os.path.join(HERE, f"pilot2_ben3_e_prod_{TAG}_out.json")))

R = {}


def note(k, v):
    R[k] = v
    print(f"  {k:<58} {v}")


def cx(pair):
    return mp.mpc(mp.mpf(pair[0]), mp.mpf(pair[1]))


SQ7 = mp.sqrt(7)
NUC = {"nu": (mp.mpf(-1) + 1j * SQ7) / 2, "nubar": (mp.mpf(-1) - 1j * SQ7) / 2}


def kcx(e, branch):
    """embed an element of Q(nu) using the chosen branch."""
    n = NUC[branch]
    return mp.mpf(e.a.numerator) / e.a.denominator + (mp.mpf(e.b.numerator) / e.b.denominator) * n


D_CAL = PROD["attained_D"]
EPS = min(mp.mpf(10) ** (-D_CAL / 2), mp.mpf("1e-6"))
print("=" * 78)
print("G0  pre-registered tolerance")
print("=" * 78)
note("attained precision D_CAL (production cert)", D_CAL)
note("eps = 10^(-D_CAL/2)", mp.nstr(mp.mpf(10) ** (-D_CAL / 2), 8))
note("eps used (spec absolute cap 1e-6)", mp.nstr(EPS, 8))
note("spec floor: D_CAL >= 12", D_CAL >= 12)

# --------------------------------------------------------------------------------------
MON4 = [tuple(m) for m in GEO["quartic_mon"]]
QOURS = {m: mp.mpc(mp.mpf(re), mp.mpf(im))
         for m, re, im in zip(MON4, GEO["quartic_re"], GEO["quartic_im"])}
print()
print("=" * 78)
print("G1  s-free ratios: no free parameter")
print("=" * 78)
cls = {}
for m, c in QUARTIC.items():
    cls.setdefault(m[1] + 2 * m[2], []).append(m)
g1 = {}
for branch in ("nu", "nubar"):
    worst = mp.mpf(0)
    rows = []
    for wgt in sorted(cls):
        ms = cls[wgt]
        base = ms[0]
        for m in ms[1:]:
            pr = kcx(QUARTIC[m], branch) / kcx(QUARTIC[base], branch)
            ou = QOURS[m] / QOURS[base]
            d = abs(pr - ou) / max(abs(pr), mp.mpf(1))
            worst = max(worst, d)
            rows.append((f"{m}/{base}", mp.nstr(pr, 20), mp.nstr(ou, 20), float(d)))
    g1[branch] = {"worst": float(worst), "rows": rows}
    print(f"  branch {branch}:  worst relative discrepancy = {mp.nstr(worst, 6)}")
    for nm, pr, ou, d in rows:
        print(f"      {nm:<26} printed {pr:<24} ours {ou:<24} d={d:.3e}")
BRANCH = min(g1, key=lambda b: g1[b]["worst"])
note("G1 chosen branch (smaller discrepancy)", BRANCH)
note("G1 worst s-free ratio residual", g1[BRANCH]["worst"])
note("G1 other branch residual (control)", g1["nubar" if BRANCH == "nu" else "nu"]["worst"])
note("G1_PASS (< eps)", g1[BRANCH]["worst"] < EPS)
R["G1_detail"] = g1

# --------------------------------------------------------------------------------------
print()
print("=" * 78)
print("G2  the gauge s from the geometry")
print("=" * 78)
cI = cx(GEO["cinf"])
c1 = cx(GEO["c1"])
s = cI / NUC[BRANCH]
note("c_inf = G/H at P_inf (our model)", mp.nstr(cI, 24))
note("nu (branch %s)" % BRANCH, mp.nstr(NUC[BRANCH], 24))
note("s := c_inf / nu", mp.nstr(s, 24))
note("|s|", mp.nstr(abs(s), 20))
note("arg(s)/pi", mp.nstr(mp.arg(s) / mp.pi, 20))
rho = mp.mpf(PROD["rho"])
note("Theta implied = s / rho", mp.nstr(s / rho, 20))
note("  KMSV printed Theta = 0.9280540... + 0.4469272...i",
     "%s" % mp.nstr(s / rho, 8))
# KMSV also states Theta = (-16)^(1/7) / kappa ; |Theta| should be 16^(1/7)/|kappa|
note("c_1 / c_inf  (predicted -1 from iota)", mp.nstr(c1 / cI, 20))
note("G2 |c_1/c_inf + 1|", float(abs(c1 / cI + 1)))
R["s"] = [str(mp.re(s)), str(mp.im(s))]
R["Theta_implied"] = [str(mp.re(s / rho)), str(mp.im(s / rho))]

# --------------------------------------------------------------------------------------
print()
print("=" * 78)
print("G3  [CAL-b] full quartic under A = diag(1, s, s^2)")
print("=" * 78)
print("  printed coefficient c_m  ->  c_m * s^(j+2k);  compare after max|.| = 1.")


def transported(sval, branch):
    return {m: kcx(c, branch) * sval ** (m[1] + 2 * m[2]) for m, c in QUARTIC.items()}


tp = transported(s, BRANCH)
# normalise both to max modulus 1
def maxnorm(d, keys):
    mx = max(abs(d[m]) for m in keys)
    return {m: d[m] / mx for m in keys}


keys = list(QUARTIC.keys())
tpn = maxnorm(tp, keys)
oun = maxnorm({m: QOURS[m] for m in keys}, keys)
# fix the common phase/scale by aligning the largest coefficient
ref = max(keys, key=lambda m: abs(tpn[m]))
ph = oun[ref] / tpn[ref]
res = {}
for m in keys:
    res[m] = abs(oun[m] - ph * tpn[m])
for m in keys:
    print(f"    {str(m):<12} printed*s^w {mp.nstr(ph*tpn[m],18):<40} ours {mp.nstr(oun[m],18):<40} |d|={float(res[m]):.3e}")
worst4 = max(res.values())
# the 7 monomials absent from the printed quartic must be absent from ours too
absent = [m for m in MON4 if m not in QUARTIC]
absmax = max(abs(oun.get(m, 0)) if m in oun else abs(QOURS[m]) / max(abs(QOURS[x]) for x in keys)
             for m in absent)
note("G3 worst residual over the 8 printed monomials", float(worst4))
note("G3 largest |coeff| among the 7 ABSENT monomials (normalised)", float(absmax))
note("G3_PASS (both < eps)", bool(worst4 < EPS and absmax < EPS))
R["G3_residuals"] = {str(m): float(v) for m, v in res.items()}

# --------------------------------------------------------------------------------------
print()
print("=" * 78)
print("G4  Gauss-Newton over the full PGL_3 -- is the solution the diagonal one?")
print("=" * 78)
print("""  A general A in PGL_3 acts on the printed quartic by substitution.  We start from
  diag(1,s,s^2), let all 8 free parameters move, and minimise the normalised coefficient
  residual.  Aut(X, phi) = C_{S_7}(PSL(2,7)) = 1, so the carrying A is unique; if the
  optimiser does not move away from the diagonal, the diagonal one IS that A.""")


def subst_quartic(A, branch):
    """coefficients of  F_printed(A . (F,G,H))  as a degree-4 form in F,G,H."""
    out = {}
    # expand ( sum_t A[r][t] X_t )^e  by repeated convolution over monomials
    def linpow(r, e):
        cur = {(0, 0, 0): mp.mpc(1)}
        for _ in range(e):
            nxt = {}
            for mm, cc in cur.items():
                for t in range(3):
                    a = A[r][t]
                    if a == 0:
                        continue
                    key = list(mm); key[t] += 1; key = tuple(key)
                    nxt[key] = nxt.get(key, mp.mpc(0)) + cc * a
            cur = nxt
        return cur
    for (i, j, k), c in QUARTIC.items():
        cc = kcx(c, branch)
        term = {(0, 0, 0): mp.mpc(1)}
        for r, e in ((0, i), (1, j), (2, k)):
            if e == 0:
                continue
            lp = linpow(r, e)
            nxt = {}
            for m1, v1 in term.items():
                for m2, v2 in lp.items():
                    key = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
                    nxt[key] = nxt.get(key, mp.mpc(0)) + v1 * v2
            term = nxt
        for m, v in term.items():
            out[m] = out.get(m, mp.mpc(0)) + cc * v
    return out


def resid_vec(params):
    A = [[mp.mpc(1), params[0], params[1]],
         [params[2], params[3], params[4]],
         [params[5], params[6], params[7]]]
    sub = subst_quartic(A, BRANCH)
    mx = max(abs(sub.get(m, mp.mpc(0))) for m in MON4)
    sn = {m: sub.get(m, mp.mpc(0)) / mx for m in MON4}
    mo = max(abs(QOURS[m]) for m in MON4)
    on = {m: QOURS[m] / mo for m in MON4}
    r = max(abs(sn[m]) for m in MON4 if abs(sn[m]) > 0)
    refm = max(MON4, key=lambda m: abs(sn[m]))
    p = on[refm] / sn[refm]
    return [on[m] - p * sn[m] for m in MON4]


p0 = [mp.mpc(0), mp.mpc(0), mp.mpc(0), s, mp.mpc(0), mp.mpc(0), mp.mpc(0), s * s]
r0 = resid_vec(p0)
note("G4 residual at the diagonal start (max)", float(max(abs(x) for x in r0)))
# numerical Gauss-Newton, 3 steps
par = list(p0)
for it in range(3):
    base = resid_vec(par)
    J = []
    hstep = mp.mpf(10) ** (-15)
    for q in range(8):
        pp = list(par); pp[q] = pp[q] + hstep
        rp = resid_vec(pp)
        J.append([(rp[i] - base[i]) / hstep for i in range(len(base))])
    # solve least squares  J^T dp = -base  via normal equations (8x8)
    n = 8
    M = [[sum(mp.conj(J[a][i]) * J[b][i] for i in range(len(base))) for b in range(n)] for a in range(n)]
    rhs = [-sum(mp.conj(J[a][i]) * base[i] for i in range(len(base))) for a in range(n)]
    try:
        Msol = mp.lu_solve(mp.matrix(M), mp.matrix(rhs))
        step = [Msol[i] for i in range(n)]
    except Exception as e:
        print("    (normal equations singular:", e, ")")
        break
    par = [par[i] + step[i] for i in range(n)]
    rn = resid_vec(par)
    print(f"    GN step {it+1}: residual {float(max(abs(x) for x in rn)):.3e}"
          f"   ||offdiag move|| {float(max(abs(par[i]-p0[i]) for i in [0,1,2,4,5,6])):.3e}")
note("G4 final residual", float(max(abs(x) for x in resid_vec(par))))
note("G4 max off-diagonal parameter after GN", float(max(abs(par[i]) for i in [0, 1, 2, 4, 5, 6])))
note("G4 diag drift (s, s^2)", (float(abs(par[3] - s)), float(abs(par[7] - s * s))))
R["G4_offdiag"] = float(max(abs(par[i]) for i in [0, 1, 2, 4, 5, 6]))

# --------------------------------------------------------------------------------------
print()
print("=" * 78)
print("G5  [CAL-d] the same A must carry the printed phi")
print("=" * 78)
if GEO.get("phi_ok"):
    MON7 = [tuple(m) for m in GEO["N7_mon"]]
    NOURS = {m: mp.mpc(mp.mpf(re), mp.mpf(im))
             for m, re, im in zip(MON7, GEO["N7_re"], GEO["N7_im"])}
    # printed numerator N_h(f,g,h) = P2(g,h) f^2 + P1(g,h) f + P0(g,h)
    NPR = {}
    for e, c in P2.items():
        NPR[(2, e, 5 - e)] = c
    for e, c in P1.items():
        NPR[(1, e, 6 - e)] = c
    for e, c in P0.items():
        NPR[(0, e, 7 - e)] = c
    # phi_ours = N_ours / (G - c_inf H)^7 ;  phi_printed = N_pr / (44 (g - nu h)^7)
    # under f=F, g=sG, h=s^2 H :  (g - nu h) = s (G - nu s H) = s (G - c_inf H)
    # so  N_ours  ==  N_pr(A .) / (44 s^7)  with N_pr(A.)_m = n_m s^(b+2c)
    pred = {m: kcx(c, BRANCH) * s ** (m[1] + 2 * m[2]) / (DEN_C.a * s ** 7) for m, c in NPR.items()}
    mxp = max(abs(v) for v in pred.values())
    mxo = max(abs(v) for v in NOURS.values())
    print(f"    max|printed transported| = {mp.nstr(mxp,10)}   max|ours| = {mp.nstr(mxo,10)}")
    refm = max(pred, key=lambda m: abs(pred[m]))
    ph7 = NOURS[refm] / pred[refm]
    note("G5 overall scale/phase factor ours/printed", mp.nstr(ph7, 18))
    note("G5 |scale - 1| (predicted 1 -- both are phi(P_1)=1 normalised)", float(abs(ph7 - 1)))
    resid7 = {}
    for m in MON7:
        pv = pred.get(m, mp.mpc(0)) * ph7
        ov = NOURS[m]
        resid7[m] = float(abs(pv - ov) / mxo)
    worst7 = max(resid7.values())
    for m in sorted(MON7):
        flag = "  <-- printed slot EMPTY" if m not in NPR else ""
        print(f"    {str(m):<12} pred {mp.nstr(pred.get(m, mp.mpc(0))*ph7, 14):<34}"
              f" ours {mp.nstr(NOURS[m], 14):<34} d={resid7[m]:.3e}{flag}")
    note("G5 worst normalised residual over the 21 slots", worst7)
    empty = [m for m in MON7 if m not in NPR]
    note("G5 printed-empty slots", empty)
    note("G5 worst residual on the printed-EMPTY slots",
         max([resid7[m] for m in empty], default=0.0))
    note("G5_PASS (< eps)", bool(worst7 < EPS))
    R["G5_residuals"] = {str(m): v for m, v in resid7.items()}
else:
    note("G5 SKIPPED -- phi fit did not produce a 1-dimensional solution", False)
    R["G5_PASS (< eps)"] = False

# --------------------------------------------------------------------------------------
print()
print("=" * 78)
print("G6  [CAL-c] LLL recognition of the s-free invariants in Q(sqrt(-7))")
print("=" * 78)


def lll(B):
    """integer LLL (Fraction Gram-Schmidt), delta = 3/4."""
    B = [list(map(int, r)) for r in B]
    n = len(B)

    def dot(u, v):
        return sum(F(a) * F(b) for a, b in zip(u, v))

    def gs(B):
        Bs = []
        mu = [[F(0)] * n for _ in range(n)]
        for i in range(n):
            v = [F(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = dot(B[i], Bs[j]) / dot(Bs[j], Bs[j])
                v = [v[t] - mu[i][j] * Bs[j][t] for t in range(len(v))]
            Bs.append(v)
        return Bs, mu

    Bs, mu = gs(B)
    k = 1
    guard = 0
    while k < n and guard < 20000:
        guard += 1
        for j in range(k - 1, -1, -1):
            q = int(round(mu[k][j]))
            if q:
                B[k] = [B[k][t] - q * B[j][t] for t in range(len(B[k]))]
                Bs, mu = gs(B)
        if dot(Bs[k], Bs[k]) >= (F(3, 4) - mu[k][k - 1] ** 2) * dot(Bs[k - 1], Bs[k - 1]):
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            Bs, mu = gs(B)
            k = max(k - 1, 1)
    return B


def recognise(z, branch, scale_digits=None, dmax=64):
    """find small integers (p,q,r) with p + q*nu - r*z ~ 0, i.e. z = (p + q nu)/r."""
    if scale_digits is None:
        scale_digits = int(min(D_CAL - 3, 40))
    C = mp.mpf(10) ** scale_digits
    n = NUC[branch]
    rows = [
        [1, 0, 0, int(mp.nint(C * 1)), 0],
        [0, 1, 0, int(mp.nint(C * mp.re(n))), int(mp.nint(C * mp.im(n)))],
        [0, 0, 1, int(mp.nint(-C * mp.re(z))), int(mp.nint(-C * mp.im(z)))],
    ]
    red = lll(rows)
    best = None
    for r in red:
        p, q, rr = r[0], r[1], r[2]
        if rr == 0:
            continue
        val = (mp.mpf(p) + mp.mpf(q) * n) / rr
        err = abs(val - z) / max(abs(z), mp.mpf(1))
        h = max(abs(p), abs(q), abs(rr))
        if h > 10 ** 12:
            continue
        if best is None or err < best[3]:
            best = (p, q, rr, err, h)
    return best


rec = {}
allok = True
for wgt in sorted(cls):
    ms = cls[wgt]
    base = ms[0]
    for m in ms[1:]:
        ou = QOURS[m] / QOURS[base]
        got = recognise(ou, BRANCH)
        exact = QUARTIC[m] / QUARTIC[base]
        if got is None:
            allok = False
            print(f"    {str(m)}/{str(base)}: LLL found nothing")
            continue
        p, q, rr, err, h = got
        # normalise sign
        if rr < 0:
            p, q, rr = -p, -q, -rr
        cand = K(F(p, rr), F(q, rr))
        ok = (cand == exact)
        allok = allok and ok
        rec[f"{m}/{base}"] = {"recognised": f"({p} + {q}nu)/{rr}", "exact_printed": str(exact),
                              "match": bool(ok), "lll_err": float(err), "height": int(h)}
        print(f"    {str(m)}/{str(base):<12} LLL -> ({p} + {q}nu)/{rr}   printed {exact}"
              f"   {'MATCH' if ok else 'DIFFER'}   err {float(err):.2e}")
note("G6 all s-free invariants recognised and equal to the printed values", allok)
note("G6 recognition scale (digits used)", int(min(D_CAL - 3, 40)))
R["G6_recognitions"] = rec
R["G6_all_match"] = bool(allok)

# --------------------------------------------------------------------------------------
print()
print("=" * 78)
print("CAL VERDICT")
print("=" * 78)
gates = {
    "G1 s-free ratios (no free parameter)": R.get("G1_PASS (< eps)"),
    "G3 [CAL-b] full quartic under diag(1,s,s^2)": R.get("G3_PASS (both < eps)"),
    "G4 PGL_3 solution is the diagonal one": R.get("G4_offdiag", 1.0) < 1e-8,
    "G5 [CAL-d] phi carried by the same A": R.get("G5_PASS (< eps)"),
    "G6 [CAL-c] Q(sqrt(-7)) recognition": R.get("G6_all_match"),
}
for k, v in gates.items():
    print(f"  {k:<52} {v}")
R["gates"] = {k: bool(v) for k, v in gates.items()}
R["CAL_verdict"] = "PASS" if all(gates.values()) else "SEE-DETAIL"
print()
print(f"  ==> {R['CAL_verdict']}")

with open(os.path.join(HERE, f"pilot2_ben3_g_match_{TAG}_out.json"), "w") as fh:
    json.dump(R, fh, indent=1, default=str)
print(f"\nwrote pilot2_ben3_g_match_{TAG}_out.json")
