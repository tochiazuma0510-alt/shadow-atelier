#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""falsifier 3rd forpost -- hunting the ONE-SIDED error.

SELECT depends only on the RELATIVE sign eps_B*eps_D (verified: both-sides flip is a
no-op).  So the only way to break it is an asymmetry between the two windows.  I
enumerated the treatment of the two windows and found exactly one place where they
are NOT treated identically:

    Belyi window : ALL THREE of Xbar, Ybar, z_census are 9-cycles, so "which loop is
                   gamma_0" is NOT forced by cycle type -- it is T-2 (UC-3'', two
                   code-external steps, closed only by ben1's [G-C2]).
    D_9 window   : the 9-cycle is UNIQUE (Xbar_dih), so the assignment is FORCED.

A1  redo the whole pipeline under every branch assignment of the Belyi window and see
    whether SELECT moves.  If it does, T-2 is load-bearing and must be carried in the
    assumption list; if not, the result is more robust than the cert claims.
A2  the same for the dihedral window (should be forced / should die).
A3  one-sided perturbations of every remaining convention.
"""
import itertools, json, os
from fractions import Fraction as Fr
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
        return json.load(fh)
def P(*a): print(*a)
N = 9; IDP = tuple(range(N))
def mul(a, b): return tuple(b[a[i]] for i in range(N))
def inv(a):
    r = [0] * N
    for i in range(N): r[a[i]] = i
    return tuple(r)
def pw(a, n):
    r = IDP
    for _ in range(n % 9): r = mul(r, a)
    return r
def conj(a, b): return mul(mul(inv(b), a), b)
def one(p): return [x + 1 for x in p]
def zero(v): return tuple(x - 1 for x in v)
ANTI = [1] * 7
for i in range(1, 7):
    v = ANTI[i - 1] << 1
    if v & 8: v ^= 0b1011
    ANTI[i] = v
LOG = {ANTI[i]: i for i in range(7)}
def g8m(a, b): return 0 if (a == 0 or b == 0) else ANTI[(LOG[a] + LOG[b]) % 7]
def g8i(a): return ANTI[(-LOG[a]) % 7]
def mat2perm(Mx):
    (a, b), (c, d) = Mx
    im = [0] * 9
    im[0] = 0 if c == 0 else 1 + g8m(a, g8i(c))
    for u in range(8):
        nu = g8m(a, u) ^ b; de = g8m(c, u) ^ d
        im[1 + u] = 0 if de == 0 else 1 + g8m(nu, g8i(de))
    return tuple(im)
S = mat2perm([[1, 0], [1, 1]]); T = mat2perm([[4, 3], [1, 5]])
W = mul(S, inv(T)); XB = mul(W, W); YB = mul(mul(inv(S), XB), S)
Z_CEN = inv(mul(YB, XB))
SH = tuple((j + 1) % 9 for j in range(9)); INVL = tuple((-j) % 9 for j in range(9))
PSL = set(); st = [IDP]
while st:
    g = st.pop()
    if g in PSL: continue
    PSL.add(g); st.append(mul(g, XB)); st.append(mul(g, YB))

art = rd("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
rows = [{"m": r[1][0], "d27": tuple(tuple(x) for x in r[1][1]), "pi": zero(r[1][2])}
        for r in art["rows"]]
rec = rd("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json")
cd = {c["candidate_id"]: c for c in rec["finite_index3_census"]["nonnormal_candidates"]}
S09, S12 = set(cd["IDX3-NN-09"]["row_indices"]), set(cd["IDX3-NN-12"]["row_indices"])
idx_of = {(r["m"], r["d27"], r["pi"]): i for i, r in enumerate(rows)}
pim = {}
for r in rows: pim.setdefault(r["m"], set()).add(r["pi"])
def kappa(m): return ((m + 1) if m % 2 else (-m)) % 9
def label(i):
    if i is None: return "ROW-NOT-IN-CENSUS"
    if i in S09 and i in S12: return "UNDECIDABLE(both)"
    if i in S09: return "NN-09"
    if i in S12: return "NN-12"
    return "UNDECIDABLE(neither)"
def frac_mod(q, p): return (q.numerator % p) * pow(q.denominator % p, -1, p) % p
def z9list(p): return sorted(z for z in range(2, p) if pow(z, 9, p) == 1 and pow(z, 3, p) != 1)
def kum(q, p, z9):
    v = pow(frac_mod(q, p), (p - 1) // 9, p)
    return next((e for e in range(9) if pow(z9, e, p) == v), None)
C0, CD = Fr(-27, 2), Fr(1, 128)
r9 = SH; s9 = INVL; XD = r9; YD = mul(s9, r9); ZD = inv(mul(YD, XD))
D9 = {mul(pw(r9, a), pw(s9, e)): (a, e) for a in range(9) for e in range(2)}

def pin_L(Xw, Yw):
    """the double pin: L^-1 SH L = m(gamma_0) and L^-1 INV L = the unique mirror of (Xw,Yw)."""
    mir = [g for g in itertools.permutations(range(9))
           if conj(Xw, g) == inv(Xw) and conj(Yw, g) == inv(Yw)]
    if len(mir) != 1: return None, len(mir), None
    Ls = [g for g in itertools.permutations(range(9)) if conj(SH, g) == Xw]
    Ls2 = [g for g in Ls if conj(INVL, g) == mir[0]]
    return (Ls2[0] if len(Ls2) == 1 else None), len(mir), len(Ls2)

def run(Xw, Yw, Lw, univ, e, p):
    """(star): solve pi Yw^chi pi^-1 = rho^-1 Yw rho, rho = Lw^-1 (j->chi j - e) Lw."""
    base = tuple((p * j - e) % 9 for j in range(9))
    rho = mul(mul(inv(Lw), base), Lw)
    Ychi = pw(Yw, p % 9) if Yw not in D9 else (Yw if p % 2 else IDP)
    rhs = conj(Yw, rho)
    return [pi for pi in univ if mul(mul(pi, Ychi), inv(pi)) == rhs]

# ============================================================ A1  Belyi assignments
P("A1  Belyi window: every ordered branch assignment (m(g_0), m(g_1)) from")
P("    {Xbar, Ybar, z_census} and their relator-compatible cyclic rotations.")
P("    For each: re-pin L, re-solve (star) at p=19..73, rebuild the row, read SELECT.")
trip = {"Xbar": XB, "Ybar": YB, "z_cen": Z_CEN}
res_a1 = {}
for nm0, nm1 in itertools.permutations(trip, 2):
    Xw, Yw = trip[nm0], trip[nm1]
    Lw, nmir, nL = pin_L(Xw, Yw)
    sels, adet = set(), set()
    if Lw is not None:
        for p in (19, 37, 73):
            m = ((p - 1) // 2) % 18
            for z9 in z9list(p):
                e0 = kum(C0, p, z9); ed = kum(CD, p, z9)
                sol = run(Xw, Yw, Lw, PSL, e0, p)
                hits = [x for x in sol if x in pim[m]]
                if len(hits) != 1:
                    sels.add("hits=%d" % len(hits)); continue
                # a = exponent in the famB family built from THIS assignment's (Xw,Yw)
                fam = {mul(pw(Xw, a), pw(Yw, (-a) % 9)): a for a in range(9)}
                a = fam.get(hits[0])
                adet.add("a=%s vs e0=%s" % (a, e0))
                # dihedral side unchanged
                sols = run(XD, YD, mul(SH, mul(SH, mul(SH, mul(SH, SH)))), D9, ed, p)
                rots = [x for x in sols if D9[x][1] == 0]
                d00 = D9[rots[0]][0]
                i = idx_of.get((m, ((d00, 0), ((-d00) % 9, 0), (kappa(m), 0)), hits[0]))
                sels.add(label(i))
    res_a1["m(g0)=%s,m(g1)=%s" % (nm0, nm1)] = {
        "mirror_pin_solutions": nmir, "L_double_pin_solutions": nL,
        "SELECT": sorted(sels) if sels else ["<no L>"]}
    P("    m(g0)=%-6s m(g1)=%-6s  mirror pins=%d  L pins=%s  ->  %s"
      % (nm0, nm1, nmir, nL, sorted(sels) if sels else "<no L>"))
OUT = {"A1_belyi_assignments": res_a1}

# ============================================================ A2  dihedral assignments
P("")
P("A2  D_9 window: same sweep.  Only Xbar_dih is a 9-cycle, so only one assignment can")
P("    even satisfy pin (i) (L^-1 SH L must be a 9-cycle).")
tripd = {"Xd": XD, "Yd": YD, "zd": ZD}
res_a2 = {}
for nm0, nm1 in itertools.permutations(tripd, 2):
    Xw, Yw = tripd[nm0], tripd[nm1]
    nine = (len(set(pw(Xw, k) for k in range(9))) == 9)
    Lw, nmir, nL = pin_L(Xw, Yw)
    res_a2["%s,%s" % (nm0, nm1)] = {"is_9cycle": nine, "mirror": nmir, "Lpins": nL}
    P("    m(g0)=%-3s m(g1)=%-3s  m(g0) is a 9-cycle: %-5s  mirror pins=%d  L pins=%s"
      % (nm0, nm1, nine, nmir, nL))
OUT["A2_dihedral_assignments"] = res_a2

# ============================================================ A3  one-sided sweeps
P("")
P("A3  every remaining ONE-SIDED perturbation (the two-sided ones are already no-ops):")
def full(epsB=1, epsD=1, readB_belyi=True, dir1_belyi=True, readB_dih=True, dir1_dih=True,
         Lb=None, Ld=None, cb=C0, cdh=CD):
    Lb = Lb if Lb is not None else pin_L(XB, YB)[0]
    Ld = Ld if Ld is not None else pw(SH, 5)
    out = set()
    for p in (19, 37, 73):
        m = ((p - 1) // 2) % 18
        for z9 in z9list(p):
            e0 = kum(cb, p, z9); ed = kum(cdh, p, z9)
            base = tuple((p * j - e0) % 9 for j in range(9))
            rho = mul(mul(inv(Lb), base), Lb)
            rhs = conj(YB, rho) if dir1_belyi else conj(YB, inv(rho))
            sol = [x for x in PSL if (mul(mul(x, pw(YB, p % 9)), inv(x)) if readB_belyi
                                      else mul(mul(inv(x), pw(YB, p % 9)), x)) == rhs]
            hits = [x for x in sol if x in pim[m]]
            if len(hits) != 1:
                out.add("hits=%d" % len(hits)); continue
            fam = {mul(pw(XB, a), pw(YB, (-a) % 9)): a for a in range(9)}
            a = (epsB * fam[hits[0]]) % 9
            based = tuple((p * j - ed) % 9 for j in range(9))
            rhod = mul(mul(inv(Ld), based), Ld)
            rhsd = conj(YD, rhod) if dir1_dih else conj(YD, inv(rhod))
            sd = [x for x in D9 if (mul(mul(x, YD), inv(x)) if readB_dih
                                    else mul(mul(inv(x), YD), x)) == rhsd]
            rots = [x for x in sd if D9[x][1] == 0]
            if len(rots) != 1:
                out.add("dihrots=%d" % len(rots)); continue
            d00 = (epsD * D9[rots[0]][0]) % 9
            i = idx_of.get((m, ((d00, 0), ((-d00) % 9, 0), (kappa(m), 0)),
                            mul(pw(XB, a), pw(YB, (-a) % 9))))
            out.add(label(i))
    return sorted(out)
tests = [
    ("baseline", dict()),
    ("dir2 on BELYI only", dict(dir1_belyi=False)),
    ("dir2 on DIHEDRAL only", dict(dir1_dih=False)),
    ("dir2 on BOTH", dict(dir1_belyi=False, dir1_dih=False)),
    ("reading A on BELYI only", dict(readB_belyi=False)),
    ("reading A on DIHEDRAL only", dict(readB_dih=False)),
    ("reading A on BOTH", dict(readB_belyi=False, readB_dih=False)),
    ("L_dih -> SH^0", dict(Ld=IDP)),
    ("L_dih -> SH^3", dict(Ld=pw(SH, 3))),
    ("L_belyi -> SH^4 o L", dict(Lb=mul(pw(SH, 4), pin_L(XB, YB)[0]))),
    ("c_dih reciprocal (u-frame, one-sided)", dict(cdh=Fr(128, 1))),
    ("c0 reciprocal (u-frame, one-sided)", dict(cb=Fr(-2, 27))),
    ("BOTH reciprocal (u-frame on both)", dict(cb=Fr(-2, 27), cdh=Fr(128, 1))),
]
res_a3 = {}
for nm, kw in tests:
    v = full(**kw)
    res_a3[nm] = v
    P("    %-40s -> %s" % (nm, v))
OUT["A3_one_sided"] = res_a3
json.dump(OUT, open(os.path.join(ROOT, "scratchpad", "fal_c3_asym_out.json"), "w"),
          indent=1, default=str)
P("\nwrote fal_c3_asym_out.json")
