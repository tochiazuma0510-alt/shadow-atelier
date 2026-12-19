#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT UC-closure -- (c) part 7 (corrected): does T-2 move SELECT ?

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
Exact permutation arithmetic only.

T-2 has three candidate assignments compatible with the census relator
z_census = (Ybar*Xbar)^-1  (spec sec.3.8.2, K-11/K-12):

  (A)  x = g_0 , y = g_1 , z = g_inf     ->  m(g_0) = Xbar        [adopted]
  (B)  x = g_1 , y = g_inf, z = g_0      ->  m(g_0) = z_census
  (C)  x = g_inf,y = g_0  , z = g_1      ->  m(g_0) = Ybar

The BR label frame lives at the ramified point over 0, so the label map L is
pinned by
      (i)  L^-1 SH L  = m(g_0)          [SH = local monodromy at 0]
      (ii) L^-1 INV L = rho_mir         [complex conjugation]
and pin (i) therefore names a DIFFERENT census permutation in each case.
The abstract generator y always has census image Ybar (that is fixed by the
construction), so (star) is always  pi Ybar^chi pi^-1 = rho^-1 Ybar rho.
"""
import os, sys, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV
from connect_ben1_conv import (XBAR, YBAR, Z_CENSUS, SH, INVL, L, RMIR,
                               zero2one, one2zero, inv, prod, pw, cj)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, RES = [], {}
def say(*a):
    ln = " ".join(str(x) for x in a); OUT.append(ln); print(ln)

ROWS = CV.load_census_rows()
PIM = CV.pi_by_layer(ROWS)
ALL9 = list(itertools.permutations(range(9)))

CASES = {"A  x=g0,y=g1,z=ginf": XBAR,
         "B  x=g1,y=ginf,z=g0": Z_CENSUS,
         "C  x=ginf,y=g0,z=g1": YBAR}

say("== (c) part 7 (corrected) : T-2 alternatives and the sign of a ==")
say("")
say("-- double pin (i) L^-1 SH L = m(g_0) ,  (ii) L^-1 INV L = rho_mir --")
sols = {}
for name, mg0 in CASES.items():
    s = [g for g in ALL9 if cj(SH, g) == mg0 and cj(INVL, g) == RMIR]
    sols[name] = s
    say("   case %-22s m(g_0) = %-30s #L = %d   %s"
        % (name, str(zero2one(mg0)), len(s),
           ("L = " + str(zero2one(s[0]))) if len(s) == 1 else ""))
RES["double_pin_counts"] = {k: len(v) for k, v in sols.items()}

say("")
say("   (spec sec.3.8.2 K-13: case A gives L=(2,5,9,6,7,4,1,8,3) and case C gives")
say("    L'=(2,6,4,5,8,9,3,7,1); case B has NO solution -- reproduced above.)")
say("   case A L == frozen L :", sols["A  x=g0,y=g1,z=ginf"] and
    sols["A  x=g0,y=g1,z=ginf"][0] == L)


def a_of(e0, m, Luse):
    """(star) in reading B x dir1 with label map Luse; census hits as a-values."""
    chi = CV.chi_of_m(m)
    base = tuple((chi * j - e0) % 9 for j in range(9))
    rho = prod(inv(Luse), base, Luse)
    rhs = cj(YBAR, rho)                                  # dir1
    out = []
    for a in range(9):
        pi = prod(pw(XBAR, a), pw(YBAR, -a))
        if prod(pi, pw(YBAR, chi), inv(pi)) == rhs and pi in PIM[m]:
            out.append(a)
    return out


say("")
say("-- a(e0) in the measurement layers (chi = 1: m = 0 and m = 9) --")
for name, s in sols.items():
    if not s:
        say("   case %-22s : no label map -- excluded" % name); continue
    Lu = s[0]
    for m in (0, 9):
        vals = [a_of(e, m, Lu) for e in range(9)]
        flat = [v[0] if len(v) == 1 else v for v in vals]
        say("   case %-22s m=%2d  a(e0=0..8) = %s" % (name, m, flat))
        RES["a_%s_m%d" % (name.split()[0], m)] = flat

say("")
say("-- what the two surviving cases mean for SELECT --")
say("   judgement rule (spec sec.1.2): SELECT = NN-12 if a == k mod 3 else NN-09")
say("   case A -> a = +e0 ;  case C -> read off above.")

# the tau conjugator: does it carry case A data to case C data?
def conj_intertwiner(pf, pt):
    a, b = pf; a2, b2 = pt; n = len(a); res = []
    for c in range(n):
        g = [None]*n; g[0] = c; st = [0]; ok = True
        while st and ok:
            p = st.pop()
            for src, tgt in ((a, a2), (b, b2)):
                q, w = src[p], tgt[g[p]]
                if g[q] is None: g[q] = w; st.append(q)
                elif g[q] != w: ok = False; break
        if ok and None not in g and len(set(g)) == n: res.append(tuple(g))
    return res

g_tau = conj_intertwiner((XBAR, YBAR), (YBAR, Z_CENSUS))[0]
g_tau2 = conj_intertwiner((XBAR, YBAR), (Z_CENSUS, XBAR))[0]
say("")
say("-- tau twist of the census layer sets (is the census tau-invariant as DATA?) --")
say("   g_tau  (Xbar,Ybar,z) -> (Ybar,z,Xbar) :", zero2one(g_tau))
say("   g_tau2 (Xbar,Ybar,z) -> (z,Xbar,Ybar) :", zero2one(g_tau2))
for m in sorted(PIM):
    im = set(cj(p, g_tau) for p in PIM[m])
    im2 = set(cj(p, g_tau2) for p in PIM[m])
    if m in (0, 9):
        say("   layer m=%2d : |pi_m| = %d   tau(pi_m) == pi_m : %s   tau^2(pi_m) == pi_m : %s"
            % (m, len(PIM[m]), im == PIM[m], im2 == PIM[m]))
same = all(set(cj(p, g_tau) for p in PIM[m]) == PIM[m] for m in PIM)
same2 = all(set(cj(p, g_tau2) for p in PIM[m]) == PIM[m] for m in PIM)
say("   ALL 12 layers: tau(pi_m)==pi_m :", same, "   tau^2(pi_m)==pi_m :", same2)
RES["tau_preserves_all_layers"] = same
RES["tau2_preserves_all_layers"] = same2

say("")
say("== summary ==")
for k, v in RES.items():
    say("   %-30s %s" % (k, v))
with open(os.path.join(HERE, "connect_uc_c2_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
with open(os.path.join(HERE, "connect_uc_c2_out.json"), "w", encoding="utf-8") as fh:
    json.dump(RES, fh, indent=1, default=str)
print("\nwrote connect_uc_c2_out.txt / .json")
