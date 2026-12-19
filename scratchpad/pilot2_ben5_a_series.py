#!/usr/bin/env python3
# PILOT-2 ben5 / step A -- the weight bookkeeping of the echelon series, the noise floor,
# and the FIRST rational recognition (spec sec.4.4 L7'-d (d1)/(d2), normalisation method 1).
#
# WHAT IS DERIVED HERE (on paper, before the numbers were read -- see the ben5 report):
#   * the analytic disc coordinate v is intrinsic up to  v -> lambda v (1 + e t^18 + ...)
#     because (i) phi is v^9-sparse (Delta-invariance) and (ii) v is iota-odd.
#   * hence  bt_{i,n} = c_{i,n} * lambda^{-(n-(i-1))}  with c_{i,n} RATIONAL, valid for
#     n <= i + 16, i.e. for weight wt = n-(i-1) <= 16.  For wt >= 18 the correction enters.
#   * every nonzero bt has EVEN weight, so with mu := lambda^2 and h := wt/2,
#         c_{i,n} = bt_{i,n} * mu^h .
#   * normalisation method 1 (series side, VW/KMSV): fix mu by setting c_{3,4} := 1.
#
#   usage:  python pilot2_ben5_a_series.py
import json, os, sys
from mpmath import mp, mpf, mpc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben5_lib import *

mp.dps = 60
OUT = os.path.join(HERE, "pilot2_ben5_a_series_out.json")
res = {"schema": "pilot2-ben5-series/v1"}

B7, d7, p7 = load_basis("k2N717")
B5, d5, p5 = load_basis("k2N538")
res["inputs"] = {os.path.basename(p): sha16(p) for p in (p7, p5)}
res["attained_D_ben4"] = d7["attained_D_digits"]
print("=== PILOT-2 ben5 / step A : series weights and rational recognition ===")
print("N717 sha16", sha16(p7), " N538 sha16", sha16(p5), " attained D (ben4) =", d7["attained_D_digits"])

NMAX = 40
# ---------------------------------------------------------------------------------------
# (A1) noise floor, measured three independent ways -- NONE of them looks at the answer
# ---------------------------------------------------------------------------------------
# (a) wrong-parity entries: EXACTLY zero by the iota symmetry (ben4), so |bt| there is noise
par = mpf(0)
for i in range(4):
    for n in range(0, NMAX + 1):
        if (n % 2) != (i % 2):
            par = max(par, abs(B7[i][n]))
# (b) pivot entries that must be exactly 0/1
piv = mpf(0)
for i in range(4):
    for j in range(4):
        piv = max(piv, abs(B7[i][j] - (1 if i == j else 0)))
# (c) N=538 vs N=717 disagreement on the low coefficients
dis = mpf(0)
dis_at = None
for i in range(4):
    for n in range(0, NMAX + 1):
        if (n % 2) == (i % 2):
            dd = abs(B7[i][n] - B5[i][n])
            if dd > dis:
                dis, dis_at = dd, (i + 1, n)
print("[floor] max |bt| on the wrong parity (exact zeros)      = %.4e" % float(par))
print("[floor] max deviation of the pivot 4x4 block from I     = %.4e" % float(piv))
print("[floor] max |bt(N=717) - bt(N=538)| over n<=%d          = %.4e   at (f%d, n=%d)"
      % (NMAX, float(dis), dis_at[0], dis_at[1]))
FLOOR = max(par, piv, dis)
DIG = float(-mp.log10(FLOOR))
print("[floor] ==> working noise floor %.4e  ->  %.2f trustworthy decimal digits" % (float(FLOOR), DIG))
res["noise_floor"] = {"wrong_parity_max": float(par), "pivot_block_max": float(piv),
                      "N717_vs_N538_max": float(dis), "N717_vs_N538_argmax": list(dis_at),
                      "floor": float(FLOOR), "trustworthy_digits": DIG,
                      "note": "measured from exact-zero structure and from an N-refinement, never from a fitted answer"}

# ---------------------------------------------------------------------------------------
# (A2) weight classes
# ---------------------------------------------------------------------------------------
piv_n = [0, 1, 2, 3]
cls = {}
for i in range(4):
    for n in range(0, NMAX + 1):
        if (n % 2) != (i % 2):
            continue
        w = n - piv_n[i]
        if w <= 0:
            continue
        cls.setdefault(w, []).append((i, n))
print("\n[weights] wt -> (f_i, n) entries")
for w in sorted(cls):
    if w <= 20:
        print("   wt %2d : %s" % (w, ", ".join("bt_{%d,%d}" % (i + 1, n) for i, n in cls[w])))

# ---------------------------------------------------------------------------------------
# (A3) normalisation method 1: mu := 1 / bt_{3,4}  (declares c_{3,4} = 1)
# ---------------------------------------------------------------------------------------
mu = 1 / B7[2][4]
print("\n[norm-1] mu = lambda^2 = 1/bt_{3,4} = %s" % mp.nstr(mu, 25))
res["normalisation_method_1"] = {"rule": "mu := lambda^2 := 1/bt_{3,4}, i.e. the rational model is fixed by c_{3,4}=1",
                                 "mu_re": mp.nstr(mp.re(mu), 30), "mu_im": mp.nstr(mp.im(mu), 30)}

DIGREC = DIG - 2.0        # recognition tolerance: 2 digits of safety below the measured floor
tab = []
print("\n[recognise] c_{i,n} = bt_{i,n} * mu^(wt/2)   (predicted RATIONAL for wt <= 16)")
print("   wt   coeff        value (real / imag)                          rational       rel.resid")
for w in sorted(cls):
    if w > 30:
        continue
    for (i, n) in cls[w]:
        c = B7[i][n] * mu ** (w // 2)
        r = ratrec(mp.re(c), DIGREC, maxden=10 ** 9)
        okim = abs(mp.im(c)) < FLOOR * max(mpf(1), abs(c)) * 10 ** 3
        ok = r is not None and r["rel"] < 10 ** (-DIGREC + 1) and okim
        tab.append(dict(i=i + 1, n=n, wt=w, re=mp.nstr(mp.re(c), 24), im=mp.nstr(mp.im(c), 24),
                        num=(r["num"] if r else None), den=(r["den"] if r else None),
                        rel=(r["rel"] if r else None), imag_small=bool(okim), recognised=bool(ok)))
        print("   %3d  c_{%d,%2d}  %-26s %-26s  %-12s  %s%s"
              % (w, i + 1, n, mp.nstr(mp.re(c), 18), mp.nstr(mp.im(c), 12),
                 ("%d/%d" % (r["num"], r["den"])) if r else "-",
                 ("%.2e" % r["rel"]) if r else "-", "" if ok else "   <== NOT recognised"))
res["coefficients"] = tab
nrec = sum(1 for t in tab if t["recognised"])
nsafe = sum(1 for t in tab if t["wt"] <= 16)
nsafe_rec = sum(1 for t in tab if t["wt"] <= 16 and t["recognised"])
print("\n[recognise] recognised %d / %d entries overall ; %d / %d in the PREDICTED-SAFE band wt<=16"
      % (nrec, len(tab), nsafe_rec, nsafe))
res["summary"] = {"n_entries": len(tab), "n_recognised": nrec,
                  "n_safe_band": nsafe, "n_recognised_safe_band": nsafe_rec,
                  "prediction": "all wt<=16 rational; wt>=18 must FAIL (the v -> v(1+e t^18) correction)"}

# cross-check the whole table on the independent N=538 run
mu5 = 1 / B5[2][4]
bad = mpf(0)
for t in tab:
    if t["num"] is None or t["wt"] > 16:
        continue
    c5 = B5[t["i"] - 1][t["n"]] * mu5 ** (t["wt"] // 2)
    bad = max(bad, abs(c5 - mpf(t["num"]) / t["den"]))
print("[cross-check] worst |c_{i,n}(N=538) - the rational found at N=717| over wt<=16 = %.4e" % float(bad))
res["crosscheck_N538"] = {"worst_abs_deviation_wt_le_16": float(bad)}

json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("\nEXPORTED=", OUT)
