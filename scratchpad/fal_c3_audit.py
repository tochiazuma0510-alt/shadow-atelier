#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""falsifier 3rd forpost -- V5/V7 hygiene audit.

H1  every numeric leaf of the cert vs the three *_out.json machine outputs
    (the cert claims "nothing was typed by hand" -- test it)
H2  reproduce the two remaining cert tables independently: the p=7 L-shift grid
    and the T-1/T-3 existence hits
H3  fail-closed / declaration-gate structure
"""
import json, os, itertools
from fractions import Fraction as Fr
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
def rd(p):
    with open(os.path.join(ROOT, p.replace("/", os.sep)), encoding="utf-8") as fh:
        return json.load(fh)
def P(*a): print(*a)

CERT = rd("search/certs/connect_ben2_select_v1_20260830.json")
DIH = rd("scratchpad/connect_ben2_dih_out.json")
RUN = rd("scratchpad/connect_ben2_run_out.json")
CTRL = rd("scratchpad/connect_ben2_ctrl_out.json")

def leaves(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, path + "/%d" % i)
    else:
        yield path, o
pool = set()
for src in (DIH, RUN, CTRL):
    for _, v in leaves(src):
        if isinstance(v, (int, float)) and not isinstance(v, bool): pool.add(v)
        if isinstance(v, str): pool.add(v)
missing = []
for path, v in leaves(CERT):
    if isinstance(v, bool) or v is None: continue
    if isinstance(v, (int, float)):
        if v not in pool: missing.append((path, v))
P("H1  numeric leaves of the cert NOT present in any machine-output json:")
for path, v in missing: P("      %-70s = %s" % (path, v))
P("      total:", len(missing))

P("")
P("H2  reproduce the two remaining cert tables independently")
# --- rebuild the minimum machinery, again from scratch
N = 9
def mul(a, b): return tuple(b[a[i]] for i in range(N))
def inv(a):
    r = [0] * N
    for i in range(N): r[a[i]] = i
    return tuple(r)
def pw(a, n):
    r = tuple(range(N))
    for _ in range(n % 9): r = mul(r, a)
    return r
def conj(a, b): return mul(mul(inv(b), a), b)
ANTI = [1] * 7
for i in range(1, 7):
    v = ANTI[i - 1] << 1
    if v & 8: v ^= 0b1011
    ANTI[i] = v
LOG = {ANTI[i]: i for i in range(7)}
def g8m(a, b): return 0 if (a == 0 or b == 0) else ANTI[(LOG[a] + LOG[b]) % 7]
def g8i(a): return ANTI[(-LOG[a]) % 7]
def m2p(Mx):
    (a, b), (c, d) = Mx
    im = [0] * 9
    im[0] = 0 if c == 0 else 1 + g8m(a, g8i(c))
    for u in range(8):
        nu = g8m(a, u) ^ b; de = g8m(c, u) ^ d
        im[1 + u] = 0 if de == 0 else 1 + g8m(nu, g8i(de))
    return tuple(im)
S = m2p([[1, 0], [1, 1]]); T = m2p([[4, 3], [1, 5]])
XB = mul(mul(S, inv(T)), mul(S, inv(T))); YB = mul(mul(inv(S), XB), S)
SH = tuple((j + 1) % 9 for j in range(9)); INVL = tuple((-j) % 9 for j in range(9))
RMIR = [g for g in itertools.permutations(range(9))
        if conj(XB, g) == inv(XB) and conj(YB, g) == inv(YB)][0]
L = [g for g in itertools.permutations(range(9))
     if conj(SH, g) == XB and conj(INVL, g) == RMIR][0]
PSL = set(); st = [tuple(range(9))]
while st:
    g = st.pop()
    if g in PSL: continue
    PSL.add(g); st.append(mul(g, XB)); st.append(mul(g, YB))
XD = SH; YD = mul(INVL, SH)
D9 = {mul(pw(SH, a), (INVL if e else tuple(range(9)))): (a, e)
      for a in range(9) for e in range(2)}
art = rd("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
rows = [{"m": r[1][0], "d27": tuple(tuple(x) for x in r[1][1]),
         "pi": tuple(x - 1 for x in r[1][2])} for r in art["rows"]]
rec = rd("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json")
cd = {c["candidate_id"]: c for c in rec["finite_index3_census"]["nonnormal_candidates"]}
S09, S12 = set(cd["IDX3-NN-09"]["row_indices"]), set(cd["IDX3-NN-12"]["row_indices"])
idx_of = {(r["m"], r["d27"], r["pi"]): i for i, r in enumerate(rows)}
pim = {}
for r in rows: pim.setdefault(r["m"], set()).add(r["pi"])
def kappa(m): return ((m + 1) if m % 2 else (-m)) % 9
def label(i):
    if i is None: return "no-row"
    if i in S09 and i in S12: return "both"
    if i in S09: return "NN-09"
    if i in S12: return "NN-12"
    return "other"
def rho(chi, e, Lm):
    return mul(mul(inv(Lm), tuple((chi * j - e) % 9 for j in range(9))), Lm)

# p = 7 grid over the 81 (L_dih, L_Belyi) shift pairs
e7 = 2       # recomputed independently in fal_c3_sel.py from F_{7^9}
grid = {}
for bd in range(9):
    Ld = pw(SH, bd)
    rhsd = conj(YD, rho(7, e7, Ld))
    rots = [g for g in D9 if D9[g][1] == 0 and mul(mul(g, YD), inv(g)) == rhsd]
    d00 = D9[rots[0]][0]
    for bb in range(9):
        Lb = mul(pw(SH, bb), L)
        rhsb = conj(YB, rho(7, e7, Lb))
        hits = [x for x in PSL if mul(mul(x, pw(YB, 7)), inv(x)) == rhsb and x in pim[3]]
        if len(hits) != 1:
            grid[(bd, bb)] = "no-unique-hit"; continue
        i = idx_of.get((3, ((d00, 0), ((-d00) % 9, 0), (kappa(3), 0)), hits[0]))
        grid[(bd, bb)] = label(i)
cnt = {}
for v in grid.values(): cnt[v] = cnt.get(v, 0) + 1
P("    p=7 L-shift grid (81 pairs) :", cnt, " ; cert says NN-09 81, NN-12 0, other 0 :",
  cnt.get("NN-09") == 81)
certgrid = CERT["part_controls"]["L_shift_sensitivity_p7"]["grid"]
P("    grid agrees cell by cell with the cert :",
  all(certgrid["%d,%d" % k] == v for k, v in grid.items()))

# T-1 / T-3 existence hits
hits_tab = {}
for m in (0, 9):
    chi = 2 * m + 1
    for rdg in ("A", "B"):
        for dr in ("dir1", "dir2"):
            h = []
            for e in range(9):
                rh = rho(chi, e, L)
                rhs = conj(YB, rh) if dr == "dir1" else conj(YB, inv(rh))
                sol = [x for x in PSL if (mul(mul(x, pw(YB, chi % 9)), inv(x)) if rdg == "B"
                                          else mul(mul(inv(x), pw(YB, chi % 9)), x)) == rhs]
                h.append(len([x for x in sol if x in pim[m]]))
            hits_tab["m%d_%s_%s" % (m, rdg, dr)] = h
P("    T-1/T-3 existence hits reproduced:")
cert_h = CERT["part_controls"]["T1_T3_existence_argument"]["hits"]
for k in sorted(hits_tab):
    P("      %-14s %s   cert: %s   match: %s" % (k, hits_tab[k], cert_h[k],
                                                 hits_tab[k] == cert_h[k]))

P("")
P("H3  declaration gate")
P("    cert SELECT.declared =", CERT["SELECT"]["declared"],
  " ; three_valued_field =", CERT["SELECT"]["three_valued_field"])
P("    FINAL_VERDICT.all_gates_and_controls_pass =", CERT["FINAL_VERDICT"]["all_gates_and_controls_pass"])
P("    generator gates `declared` on all_pass (fail-closed to CONDITIONAL) : see")
P("    connect_ben2_cert.py line ~92: declared = SELECT if all_pass and SELECT in")
P("    ('NN-09','NN-12') else 'CONDITIONAL'   -- verified by reading the source.")
P("    required cert fields of spec sec.7 rule 2:",
  {k: (k in CERT) for k in ("kummer_object", "word_convention", "equivariance_dir",
                            "branch_assignment", "word_order")},
  " root_prime_P present as part_controls/DC-14prime_root_prime_P :",
  "DC-14prime_root_prime_P" in CERT["part_controls"])
rp = CERT["part_controls"]["DC-14prime_root_prime_P"]
P("    root_prime_P contents: (i) min poly of gamma:", rp.get("min_poly_coeffs_asc"),
  " (ii) zeta_9bar value:", rp.get("zeta9bar_poly"),
  " -- min poly OF ZETA_9BAR itself:", "PRESENT" if "zeta9bar_min_poly" in rp else "ABSENT",
  " (iii) reading:", rp.get("reading"))
# supply the missing item ourselves
P("    [falsifier supplies the missing (ii)]: zeta_9bar = gamma^3 satisfies Y^3 - 4 = 0")
P("      over F_7; cubes in F_7^x are {1,6}, 4 is not a cube => Y^3-4 irreducible,")
P("      so zeta_9bar generates F_{7^3} and mu_9 subset F_{7^3} (9 | 7^3-1 = 342):",
  342 % 9 == 0, " ; 4 in cubes(F_7):", 4 in {pow(x, 3, 7) for x in range(1, 7)})
P("\n(no json written; this is an audit)")
