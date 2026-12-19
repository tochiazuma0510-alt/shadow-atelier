#!/usr/bin/env python3
"""PILOT-2 ben3 / CAL -- step J: LLL-recognise EVERY coefficient in Q(sqrt(-7)) and compare
to the printed exact values.  Strongest form of [CAL-c].

The gauge is removed the same way twice:
  quartic:  c_m / c_(3,0,1)  =  [ours_m / ours_(3,0,1)] * s^(2 - j - 2k)
  phi:      n_m / n_(0,7,0)  =  [ours_m / ours_(0,7,0)] * s^(7 - b - 2c)
so each recognised number uses only the ONE fitted parameter s and no printed magnitude.
The recognised value is then compared to the printed one by EXACT arithmetic in Q(nu).
"""
import json
import os
import sys

import mpmath as mp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben3_a_printed import K, NU, QUARTIC, P2, P1, P0     # noqa: E402
from pilot2_ben3_g_match import lll                              # noqa: E402  (also runs A/G, harmless)

mp.mp.dps = 60
TAG = sys.argv[1] if len(sys.argv) > 1 else "k2N522"
HERE = os.path.dirname(os.path.abspath(__file__))
GEO = json.load(open(os.path.join(HERE, f"pilot2_ben3_f_geom_{TAG}_out.json")))
MAT = json.load(open(os.path.join(HERE, f"pilot2_ben3_g_match_{TAG}_out.json")))
PROD = json.load(open(os.path.join(HERE, f"pilot2_ben3_e_prod_{TAG}_out.json")))
D_CAL = PROD["attained_D"]
NUC = (mp.mpf(-1) + 1j * mp.sqrt(7)) / 2
s = mp.mpc(mp.mpf(MAT["s"][0]), mp.mpf(MAT["s"][1]))

print("=" * 78)
print(f"J  full-coefficient recognition in Q(sqrt(-7))   [tag {TAG}, attained D = {D_CAL:.2f}]")
print("=" * 78)


def recognise(z, digits):
    C = mp.mpf(10) ** digits
    rows = [[1, 0, 0, int(mp.nint(C)), 0],
            [0, 1, 0, int(mp.nint(C * mp.re(NUC))), int(mp.nint(C * mp.im(NUC)))],
            [0, 0, 1, int(mp.nint(-C * mp.re(z))), int(mp.nint(-C * mp.im(z)))]]
    best = None
    for r in lll(rows):
        p, q, rr = r[0], r[1], r[2]
        if rr == 0 or max(abs(p), abs(q), abs(rr)) > 10 ** 12:
            continue
        if rr < 0:
            p, q, rr = -p, -q, -rr
        val = (mp.mpf(p) + mp.mpf(q) * NUC) / rr
        err = abs(val - z) / max(abs(z), mp.mpf(1))
        if best is None or err < best[3]:
            best = (p, q, rr, err)
    return best


DIG = int(min(D_CAL - 4, 40))
print(f"  LLL scaling: 10^{DIG}")
res = {"tag": TAG, "digits": DIG, "quartic": {}, "phi": {}}

# ---------------- quartic ----------------
MON4 = [tuple(m) for m in GEO["quartic_mon"]]
OU4 = {m: mp.mpc(mp.mpf(re), mp.mpf(im))
       for m, re, im in zip(MON4, GEO["quartic_re"], GEO["quartic_im"])}
base4 = (3, 0, 1)
print(f"\n  QUARTIC -- ratios to the {base4} coefficient (printed: 11)")
ok4 = True
for m in sorted(QUARTIC):
    w = m[1] + 2 * m[2]
    z = (OU4[m] / OU4[base4]) * s ** (2 - w)
    got = recognise(z, DIG)
    exact = QUARTIC[m] / QUARTIC[base4]
    if got is None:
        ok4 = False
        print(f"    {str(m):<12} LLL found nothing")
        continue
    p, q, rr, err = got
    cand = K(mp.mpf(0)) if False else None
    from fractions import Fraction as F
    cand = K(F(p, rr), F(q, rr))
    match = (cand == exact)
    ok4 = ok4 and match
    res["quartic"][str(m)] = {"recognised": f"({p}{'+' if q>=0 else '-'}{abs(q)}nu)/{rr}",
                              "printed_exact": str(exact), "match": bool(match),
                              "lll_rel_err": float(err)}
    print(f"    {str(m):<12} LLL -> ({p:>5} {'+' if q>=0 else '-'}{abs(q):>4}nu)/{rr:<3}"
          f"  printed {str(exact):<22} {'MATCH' if match else 'DIFFER'}  err {float(err):.2e}")
# the 7 absent monomials
absent = [m for m in MON4 if m not in QUARTIC]
amax = max(float(abs(OU4[m] / OU4[base4])) for m in absent)
print(f"    the 7 monomials the printed quartic does NOT have: max |ratio| = {amax:.3e}")
res["quartic_absent_max_ratio"] = amax
res["quartic_all_match"] = bool(ok4)

# ---------------- phi ----------------
NPR = {}
for e, c in P2.items():
    NPR[(2, e, 5 - e)] = c
for e, c in P1.items():
    NPR[(1, e, 6 - e)] = c
for e, c in P0.items():
    NPR[(0, e, 7 - e)] = c
MON7 = [tuple(m) for m in GEO["N7_mon"]]
OU7 = {m: mp.mpc(mp.mpf(re), mp.mpf(im))
       for m, re, im in zip(MON7, GEO["N7_re"], GEO["N7_im"])}
base7 = (0, 7, 0)
print(f"\n  PHI numerator -- ratios to the {base7} coefficient (printed: 77nu+110)")
ok7 = True
for m in sorted(MON7):
    w = m[1] + 2 * m[2]
    z = (OU7[m] / OU7[base7]) * s ** (7 - w)
    if m not in NPR:
        print(f"    {str(m):<12} |ratio| = {float(abs(z)):.3e}   (printed slot EMPTY)")
        res["phi"][str(m)] = {"printed": "EMPTY", "our_abs_ratio": float(abs(z))}
        ok7 = ok7 and float(abs(z)) < 1e-15
        continue
    got = recognise(z, DIG)
    exact = NPR[m] / NPR[base7]
    if got is None:
        ok7 = False
        print(f"    {str(m):<12} LLL found nothing")
        continue
    p, q, rr, err = got
    from fractions import Fraction as F
    cand = K(F(p, rr), F(q, rr))
    match = (cand == exact)
    ok7 = ok7 and match
    res["phi"][str(m)] = {"recognised": f"({p}{'+' if q>=0 else '-'}{abs(q)}nu)/{rr}",
                          "printed_exact": str(exact), "match": bool(match),
                          "lll_rel_err": float(err)}
    print(f"    {str(m):<12} LLL -> ({p:>7}{'+' if q>=0 else '-'}{abs(q):>7}nu)/{rr:<5}"
          f" printed {str(exact):<30} {'MATCH' if match else 'DIFFER'} err {float(err):.1e}")
res["phi_all_match"] = bool(ok7)

print()
print("=" * 78)
print(f"  quartic: all 8 printed coefficients recognised exactly : {ok4}")
print(f"  phi    : all 17 printed + 4 empty slots correct        : {ok7}")
print(f"  ==> [CAL-c] in its STRONGEST form: {'PASS' if ok4 and ok7 else 'SEE DETAIL'}")
res["CAL_c_strong"] = "PASS" if ok4 and ok7 else "SEE DETAIL"
with open(os.path.join(HERE, f"pilot2_ben3_j_recognise_{TAG}_out.json"), "w") as fh:
    json.dump(res, fh, indent=1, default=str)
print(f"\nwrote pilot2_ben3_j_recognise_{TAG}_out.json")
