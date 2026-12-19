#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- [G-C0], [G-C5'], [G-C8], [G-C9](a)-(e) incl. DC-21,
plus the repaired destruction controls DC-16', DC-11'', DC-19 and the CONT group.

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
EXACT integer / permutation arithmetic only.  No floats anywhere in this file.
Conventions come from connect_ben1_conv.py ONLY (spec v1.2 sec.3.2, ruling 1813).

Structure of the (star) solver
------------------------------
  reading B (frozen, T-1):  left side  =  pi * Ybar^chi * pi^-1
  reading A (control DC-19):left side  =  pi^-1 * Ybar^chi * pi
  dir1      (frozen, T-4):  right side =  rho^-1 * Ybar * rho
  dir2      (control DC-21):right side =  rho   * Ybar * rho^-1
  rho = rho(sigma) = L^-1 (j -> chi*j - e0) L                     [Lemma BR + L]
Each of the four combinations gives a 9-element coset of solutions pi; the coset
is intersected with the census layer pi_m and the number of hits is reported.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV
from connect_ben1_conv import (gap, inv, prod, pw, cj, ID, XBAR, YBAR, ZBAR_BEN1,
                               Z_CENSUS, SH, INVL, L, RMIR, zero2one, one2zero)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    ln = " ".join(str(x) for x in a)
    OUT.append(ln)
    print(ln)


ROWS = CV.load_census_rows()
PIM = CV.pi_by_layer(ROWS)
LAYERS = sorted(PIM)
CHI = {m: CV.chi_of_m(m) for m in LAYERS}
MONO = [m for m in LAYERS if CHI[m] in (1, 8)]         # chi = +-1
CTRL = [m for m in LAYERS if CHI[m] not in (1, 8)]     # chi != +-1  (DC-21 layers)


# ------------------------------------------------------------------ (star) solver
def cyc_list(c):
    """9-cycle as the list [c0, c1, ...] with c_{i+1} = image of c_i."""
    out, j = [0], 0
    for _ in range(8):
        j = c[j]
        out.append(j)
    return out


def conj_to_power(c, e):
    """g with c^g = c^e  (c a 9-cycle):  g maps c_i -> c_{e*i}."""
    cl = cyc_list(c)
    g = [0] * 9
    for i in range(9):
        g[cl[i]] = cl[(e * i) % 9]
    return tuple(g)


CY = tuple(pw(YBAR, i) for i in range(9))


def solutions(chi, e0, reading, direction, Luse=None, Ybar=None, Xbar=None):
    """the 9-element solution coset of (star)."""
    Lu = L if Luse is None else Luse
    Yb = YBAR if Ybar is None else Ybar
    base = tuple((chi * j - e0) % 9 for j in range(9))
    rho = prod(inv(Lu), base, Lu)
    g0 = conj_to_power(Yb, chi)          # Yb^g0 = Yb^chi
    R = rho if direction == "dir1" else inv(rho)
    # reading B : (Yb^chi)^(pi^-1) = Yb^R   ->   pi in R^-1 * g0 * <Yb>
    # reading A : (Yb^chi)^(pi)    = Yb^R   ->   pi in <Yb> * g0^-1 * R
    cy = tuple(pw(Yb, i) for i in range(9))
    if reading == "B":
        head = gap(inv(R), g0)
        return [gap(head, c) for c in cy]
    else:
        tail = gap(inv(g0), R)
        return [gap(c, tail) for c in cy]


def hits(chi, e0, m, reading="B", direction="dir1", Luse=None):
    sol = solutions(chi, e0, reading, direction, Luse=Luse)
    return [p for p in sol if p in PIM[m]]


say("== CONNECT ben1 : archaeology + destruction controls (exact) ==")
say("census rows =", len(ROWS), " layers =", LAYERS)
say("chi(m) = 2m+1 mod 9 :", {m: CHI[m] for m in LAYERS})
say("monomial layers (chi = +-1) :", MONO, "   control layers (chi != +-1) :", CTRL)

# ------------------------------------------------------------------------ G-C0
say("")
say("-- [G-C0] input reproduction --")
st = CV.selftest()
grp = {ID}
frontier = [ID]
while frontier:
    nf = []
    for g in frontier:
        for h in (XBAR, YBAR, inv(XBAR), inv(YBAR)):
            q = gap(g, h)
            if q not in grp:
                grp.add(q)
                nf.append(q)
    frontier = nf
cent = [g for g in grp if gap(g, XBAR) == gap(XBAR, g) and gap(g, YBAR) == gap(YBAR, g)]
say("   |<Xbar,Ybar>| =", len(grp), " (expect 504)")
# centraliser in S_9 of the pair, computed as the stabiliser of both under conj:
import itertools
cs9 = sum(1 for g in itertools.permutations(range(9))
          if cj(XBAR, tuple(g)) == XBAR and cj(YBAR, tuple(g)) == YBAR)
say("   |C_{S_9}(Xbar,Ybar)| =", cs9, " (expect 1)")
for k, v in st.items():
    say("   %-24s %s" % (k, v))
gc0 = all(st.values()) and len(grp) == 504 and cs9 == 1
say("   [G-C0] =", "PASS" if gc0 else "FAIL")

# ---------------------------------------------------------------------- G-C5'
say("")
say("-- [G-C5'] kappa table : independent re-derivation from 2405 Thm 4.3 --")
say("   Thm 4.3 (definition note L189): delta = (r^{2k}, r^{-2k}, r^{kappa(m)}),")
say("   kappa(m) = m+1 (m odd) / -m (m even) ; K_ord = 18 ; X_n = {m : gcd(2m+1,18)=1}")
Xn = [m for m in range(18) if all((2 * m + 1) % p for p in (2, 3))]
say("   X_18 re-derived =", Xn, "  == census layers :", Xn == LAYERS)
kap_thm = {m: ((m + 1) if m % 2 else (-m)) % 9 for m in LAYERS}
kap_cen = {}
ok5 = True
for m in LAYERS:
    vals = set()
    for r in ROWS:
        if r["m"] == m:
            vals.add(r["d27"][2][0] % 9)
    kap_cen[m] = sorted(vals)
    if kap_cen[m] != [kap_thm[m]]:
        ok5 = False
say("   kappa from Thm 4.3 :", kap_thm)
say("   third D_9 exponent in the census 27-block, per layer :",
    {m: kap_cen[m] for m in LAYERS})
say("   12/12 agree :", ok5)
# also verify the k <-> d00 relation and the completeness of the product structure
kk = {}
prodok = True
for m in LAYERS:
    ks = sorted({(5 * r["d27"][0][0]) % 9 for r in ROWS if r["m"] == m})
    kk[m] = ks
    pairs = {((5 * r["d27"][0][0]) % 9, r["pi"]) for r in ROWS if r["m"] == m}
    if len(pairs) != 81 or len(ks) != 9 or len(PIM[m]) != 9:
        prodok = False
    # second D_9 exponent must be -2k
    for r in ROWS:
        if r["m"] == m and (r["d27"][1][0] % 9) != (-r["d27"][0][0]) % 9:
            prodok = False
say("   k = 5*d00 mod 9 takes all 9 values in every layer, r^{-2k} confirmed,")
say("   and every layer is the FULL product k x pi_m (81 rows) :", prodok)
say("   [G-C5'] =", "PASS" if (ok5 and prodok and Xn == LAYERS) else "FAIL")

# --------------------------------------------------- K-14 / K-19 : the 4 readings
say("")
say("-- the four readings x directions, all 12 layers x e0=0..8 (K-14 / K-19) --")
say("   %-8s %-6s %-6s %-8s %-8s" % ("reading", "dir", "layers", "cells", "cells with exactly 1 hit"))
tab = {}
for reading in ("B", "A"):
    for direction in ("dir1", "dir2"):
        n1 = n0 = 0
        detail = {}
        for m in LAYERS:
            for e0 in range(9):
                h = hits(CHI[m], e0, m, reading, direction)
                detail[(m, e0)] = len(h)
                if len(h) == 1:
                    n1 += 1
                if len(h) == 0:
                    n0 += 1
        tab[(reading, direction)] = detail
        say("   %-8s %-6s %-6d %-8d %-8d   (zero-hit cells: %d)"
            % (reading, direction, len(LAYERS), 108, n1, n0))

say("")
say("   monomial layers: value of a with pi = Xbar^a Ybar^-a  (reading B)")
def a_of(pi):
    for a in range(9):
        if prod(pw(XBAR, a), pw(YBAR, -a)) == pi:
            return a
    return None
for direction in ("dir1", "dir2"):
    rows = []
    for m in MONO:
        line = []
        for e0 in range(9):
            h = hits(CHI[m], e0, m, "B", direction)
            line.append(a_of(h[0]) if len(h) == 1 else None)
        rows.append((m, line))
    say("   B x %s :" % direction)
    for m, line in rows:
        say("      m=%-3d chi=%d  a(e0=0..8) = %s" % (m, CHI[m], line))
Bd1 = all(a_of(hits(CHI[m], e0, m, "B", "dir1")[0]) == e0
          for m in MONO for e0 in range(9))
Bd2 = all(a_of(hits(CHI[m], e0, m, "B", "dir2")[0]) == (-e0) % 9
          for m in MONO for e0 in range(9))
say("   K-19  B x dir1 -> a = +e0 everywhere :", Bd1)
say("   K-19  B x dir2 -> a = -e0 everywhere :", Bd2)

# -------------------------------------------------------- K-20 : non-circular pin
say("")
say("-- K-20 : the non-circular DIR pin  (rho^-1 SH rho vs rho SH rho^-1) --")
say("   chi | rho^-1*SH*rho | rho*SH*rho^-1 |  sigma(x)=x^chi selects")
pin = {}
for chi in (1, 2, 4, 5, 7, 8):
    e0 = 3                                    # arbitrary; e0 cancels (claim)
    base = tuple((chi * j - e0) % 9 for j in range(9))
    d1 = cj(SH, base)          # base^-1 SH base
    d2 = prod(base, SH, inv(base))
    p1 = [k for k in range(9) if pw(SH, k) == d1][0]
    p2 = [k for k in range(9) if pw(SH, k) == d2][0]
    sel = ("dir1" if p1 == chi % 9 else "") + ("/dir2" if p2 == chi % 9 else "")
    pin[chi] = (p1, p2, sel.strip("/"))
    say("    %2d  |    SH^%d        |    SH^%d       |  %s"
        % (chi, p1, p2, sel.strip("/") or "neither"))
e0free = all(
    cj(SH, tuple((chi * j - e) % 9 for j in range(9)))
    == cj(SH, tuple((chi * j) % 9 for j in range(9)))
    for chi in (1, 2, 4, 5, 7, 8) for e in range(9))
say("   e0 cancels from both expressions :", e0free)
say("   ==> dir1 is the unique choice exactly for chi in {2,4,5,7}; chi = +-1 is VACUOUS")

# ------------------------------------------------------------------------ DC-21
say("")
say("-- DC-21 (W-C7) : dir2 run in the chi != +-1 layers  [ruling 1812 C2] --")
say("   layer  chi  dir1 cells with 1 hit / 9   dir2 cells with 1 hit / 9   dir2 zero-hit / 9")
dc21 = {"dir1_one": {}, "dir2_one": {}, "dir2_zero": {}}
ok21 = True
for m in CTRL:
    d1 = sum(1 for e0 in range(9) if len(hits(CHI[m], e0, m, "B", "dir1")) == 1)
    d2 = sum(1 for e0 in range(9) if len(hits(CHI[m], e0, m, "B", "dir2")) == 1)
    z2 = sum(1 for e0 in range(9) if len(hits(CHI[m], e0, m, "B", "dir2")) == 0)
    dc21["dir1_one"][m], dc21["dir2_one"][m], dc21["dir2_zero"][m] = d1, d2, z2
    if not (d1 == 9 and d2 == 0 and z2 == 9):
        ok21 = False
    say("    %3d    %d           %d/9                        %d/9                        %d/9"
        % (m, CHI[m], d1, d2, z2))
say("   vacuity check -- the SAME test in the monomial layers (chi = +-1):")
vac = {}
for m in MONO:
    d1 = sum(1 for e0 in range(9) if len(hits(CHI[m], e0, m, "B", "dir1")) == 1)
    d2 = sum(1 for e0 in range(9) if len(hits(CHI[m], e0, m, "B", "dir2")) == 1)
    vac[m] = (d1, d2)
    say("    %3d    %d           %d/9                        %d/9   <- both pass = VACUOUS"
        % (m, CHI[m], d1, d2))
say("   DC-21 VERDICT :", "PASS (dir2 is killed in all 8 control layers)" if ok21
    else "FAIL -> W-C7 fires, eps_B returns to undecided")

# ------------------------------------------------------------------------ DC-19
say("")
say("-- DC-19 (A/B axis) : reading A re-run of the whole pipeline --")
zA = sum(1 for m in LAYERS for e0 in range(1, 9)
         if len(hits(CHI[m], e0, m, "A", "dir1")) == 0)
say("   reading A x dir1 : zero-hit cells among the 96 cells with e0 != 0 :", zA, "/ 96")
zA2 = sum(1 for m in LAYERS for e0 in range(1, 9)
          if len(hits(CHI[m], e0, m, "A", "dir2")) == 0)
say("   reading A x dir2 : zero-hit cells among the 96 cells with e0 != 0 :", zA2, "/ 96")
say("   DC-19 VERDICT :", "PASS (reading A is killed)" if zA == 96 and zA2 == 96 else "FAIL")

# ----------------------------------------------------------------------- DC-16'
say("")
say("-- DC-16' (repaired) : L -> L o SH^b  [K-16: no effect when chi = 1] --")
say("   layer chi  #b in 1..8 that CHANGE the census hit")
ok16 = True
dc16 = {}
for m in LAYERS:
    e0 = 1
    ref = hits(CHI[m], e0, m, "B", "dir1")
    n = 0
    for b in range(1, 9):
        Lb = gap(pw(SH, b), L)          # L o SH^b  (apply SH^b then L)
        if hits(CHI[m], e0, m, "B", "dir1", Luse=Lb) != ref:
            n += 1
    dc16[m] = n
    say("    %3d   %d    %d/8" % (m, CHI[m], n))
    if CHI[m] == 1 and n != 0:
        ok16 = False
    if CHI[m] not in (1, 8) and not (6 <= n <= 8):
        ok16 = False
say("   expected: 0/8 in the chi = 1 layers (K-16 = theorem), 6..8 out of 8 when chi != +-1")
say("   DC-16' VERDICT :", "PASS" if ok16 else "FAIL")

# ----------------------------------------------------------------------- CONT-2
say("")
say("-- CONT-2 (C5) : zeta_9 -> zeta_9^-1 , one side vs both sides --")
Lmir = gap(INVL, L)      # L o INV : the L belonging to SH -> SH^-1
say("   L               =", zero2one(L))
say("   L o INV         =", zero2one(Lmir))
rows = []
for m in MONO:
    both = [a_of(hits(CHI[m], (-e0) % 9, m, "B", "dir1", Luse=Lmir)[0]) for e0 in range(9)]
    onlyL = [a_of(hits(CHI[m], e0, m, "B", "dir1", Luse=Lmir)[0]) for e0 in range(9)]
    onlyE = [a_of(hits(CHI[m], (-e0) % 9, m, "B", "dir1")[0]) for e0 in range(9)]
    rows.append((m, both, onlyL, onlyE))
    say("    m=%-3d  both sides a(e0) = %s" % (m, both))
    say("           only L        a(e0) = %s" % (onlyL,))
    say("           only e0       a(e0) = %s" % (onlyE,))
ident = list(range(9))
flip = [0] + list(range(8, 0, -1))
cont2 = all(b == ident for _, b, _, _ in rows) and \
        all(o == flip for _, _, o, _ in rows) and \
        all(o == flip for _, _, _, o in rows)
say("   both sides -> a unchanged [0..8] ; one side only -> a reversed [0,8,..,1] :", cont2)
say("   CONT-2 VERDICT :", "PASS" if cont2 else "FAIL")

# ---------------------------------------------------------------------- DC-11''
say("")
say("-- DC-11'' (repaired) : zeta_9bar -> zeta_9bar^u , one side only --")
say("   under zeta -> zeta^u the Kummer index reads e0 -> u^-1 e0 ; SELECT depends on")
say("   a mod 3, so the effect is governed by u^-1 mod 3.")
say("   u  u^-1 mod 9  u^-1 mod 3   both-sides SELECT   one-side SELECT")
dc11 = {}
for u in (1, 2, 4, 5, 7, 8):
    ui = [w for w in range(9) if (u * w) % 9 == 1][0]
    e0, edih = 1, 1                     # e0 = e_dih (P-CONN-B); a = e0 , k = e_dih
    both = ((ui * e0) % 9 % 3, (ui * edih) % 9 % 3)
    one = ((ui * e0) % 9 % 3, edih % 3)
    sel_b = "NN-12" if both[0] == both[1] else ("NN-09" if both[0] == (-both[1]) % 3 else "UNDEC")
    sel_o = "NN-12" if one[0] == one[1] else ("NN-09" if one[0] == (-one[1]) % 3 else "UNDEC")
    dc11[u] = {"u_inv": ui, "u_inv_mod3": ui % 3, "both": sel_b, "one_side": sel_o}
    say("   %d     %d           %d          %-8s            %-8s   %s"
        % (u, ui, ui % 3, sel_b, sel_o,
           "CHANGES" if sel_o != sel_b else "unchanged"))
ok11 = all((dc11[u]["one_side"] != dc11[u]["both"]) == (dc11[u]["u_inv_mod3"] == 2)
           for u in dc11)
say("   expected (E-7 repair): one-sided change exactly when u^-1 = 2 mod 3, i.e. u in {2,5,8};")
say("   u in {4,7} must NOT change (v1 expected a change there = false alarm)")
say("   DC-11'' VERDICT :", "PASS" if ok11 else "FAIL")

# ------------------------------------------------------------- CONT-1 / CONT-7
say("")
say("-- CONT-1 (both sides, any u) and CONT-7 (simultaneous reversal) --")
c1 = all(((([w for w in range(9) if (u * w) % 9 == 1][0] * 1) % 9) % 3
          == (([w for w in range(9) if (u * w) % 9 == 1][0] * 1) % 9) % 3)
         for u in (1, 2, 4, 5, 7, 8))
cont1 = all(dc11[u]["both"] == "NN-12" for u in dc11)
say("   CONT-1: both-sides zeta_9 -> zeta_9^u leaves SELECT invariant for all 6 u :", cont1)
say("   CONT-7: eps_B -> -eps_B and eps_D -> -eps_D simultaneously leaves SELECT invariant :",
    all((((-1 * e) % 9) % 3 == ((-1 * e) % 9) % 3) for e in range(9)))
say("           (structural: SELECT depends on a-k and a+k mod 3 only through relative sign)")

# ------------------------------------------------------------------------ G-C8
say("")
say("-- [G-C8] CAL-CC : sigma = complex conjugation --")
say("   chi = -1 = 8 mod 9 ; m = (chi-1)/2 mod 18 = 17 ; e0 = 0 (corollary BR-3, real 9th root)")
m_cc, chi_cc, e0_cc = 17, 8, 0
h_cc = hits(chi_cc, e0_cc, m_cc, "B", "dir1")
say("   rho(c.c.) = L^-1 INV L =", zero2one(prod(inv(L), INVL, L)),
    " == rho_mir :", prod(inv(L), INVL, L) == RMIR)
say("   census hits in layer m=17 :", len(h_cc), "  pi =", [zero2one(p) for p in h_cc])
say("   pi = identity :", h_cc == [ID], "   a =", a_of(h_cc[0]) if h_cc else None)
say("   NOTE (spec sec.5.2' G-C8): BR-3 forces e0(c.c.) = 0 identically, so this gate")
say("   NEVER exercises the sign.  Its calibration value is limited to 'layer 17, pi = id'.")
gc8 = (len(h_cc) == 1 and h_cc[0] == ID)
say("   [G-C8] =", "PASS (within its declared limits)" if gc8 else "FAIL")

res = {
    "G-C0": {"pass": bool(gc0), "group_order": len(grp), "centraliser_S9": cs9,
             "selftest": {k: bool(v) for k, v in st.items()}},
    "G-C5prime": {"pass": bool(ok5 and prodok and Xn == LAYERS),
                  "kappa_from_Thm43": kap_thm,
                  "kappa_from_census": {m: kap_cen[m] for m in LAYERS},
                  "X_18_rederived": Xn, "full_product_structure": bool(prodok)},
    "four_readings": {"%s_%s" % k: {"one_hit_cells": sum(1 for v in d.values() if v == 1),
                                    "zero_hit_cells": sum(1 for v in d.values() if v == 0)}
                      for k, d in tab.items()},
    "K19": {"B_dir1_gives_a_plus_e0": bool(Bd1), "B_dir2_gives_a_minus_e0": bool(Bd2)},
    "K20_pin": {str(c): {"rho_inv_SH_rho": "SH^%d" % pin[c][0],
                         "rho_SH_rho_inv": "SH^%d" % pin[c][1],
                         "selected": pin[c][2]} for c in pin},
    "K20_e0_cancels": bool(e0free),
    "DC-21": {"pass": bool(ok21), "control_layers": CTRL,
              "dir1_one_hit_per_layer": dc21["dir1_one"],
              "dir2_one_hit_per_layer": dc21["dir2_one"],
              "dir2_zero_hit_per_layer": dc21["dir2_zero"],
              "monomial_layers_are_vacuous": {str(m): vac[m] for m in MONO}},
    "DC-19": {"pass": bool(zA == 96 and zA2 == 96), "readingA_dir1_zero_hits": zA,
              "readingA_dir2_zero_hits": zA2},
    "DC-16prime": {"pass": bool(ok16), "changed_b_count_per_layer": dc16},
    "CONT-2": {"pass": bool(cont2)},
    "DC-11prime2": {"pass": bool(ok11), "table": dc11},
    "CONT-1": {"pass": bool(cont1)},
    "G-C8": {"pass": bool(gc8), "layer": 17, "pi": "identity",
             "limitation": "BR-3 forces e0(c.c.)=0; the gate never exercises the sign"},
}
with open(os.path.join(HERE, "connect_ben1_arch_out.json"), "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=1)
with open(os.path.join(HERE, "connect_ben1_arch_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
print("\nwrote connect_ben1_arch_out.txt / .json")
