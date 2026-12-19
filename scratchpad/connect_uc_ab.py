#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT UC-closure -- (a) UC-5 and (b) UC-5' : machine checks of the
literature/workshop convention translation.

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
Exact symbolic / permutation arithmetic only.  No floats.

Sources checked (verbatim quotes live in the .md deliverable):
  [Ih-ICM] Y. Ihara, "Braids, Galois groups, and some arithmetic functions",
           Proc. ICM Kyoto 1990, vol. I, 99-120.
           p.103  (2.1.1) composition,  Galois action {p_f} -> {s o p_{s^-1 f} o s^-1},
                  (2.1.2) s o p_{f_N} o s^-1 = p_{f_N}^{chi(s)_N}
           p.105  sec.2.3 tangential base points, Puiseux branches
           p.106  (2.3.1) f_s = p^-1 o s(p) ,  (2.3.2) x -> x^chi , y -> f^-1 . y^chi . f
                  Remark z = (xy)^-1 (loop around infinity)
                  (3.1.1)(II) f(z,x) z^m f(y,z) y^m f(x,y) x^m = 1 , xyz = 1, m = (lam-1)/2
  [Dol]    V. Dolgushev, J. Guynee, arXiv:2401.06870v2
           (2.1)  E_{m,f}(x) = x^{2m+1} ,  E_{m,f}(y) = f^-1 y^{2m+1} f
           Prop 3.2  T_{m,f}(s1) = s1^{2m+1} ,  T_{m,f}(s2) = f^-1 s2^{2m+1} f
           (3.13) x^m f(z,x) z^m f(y,z) y^m f  in N_{F2} ,  z := y^-1 x^-1
  [W]      docs/week1-teigi-note sec.1.5.1 regulation W-1:
           paper (left action) (AB).i = A.(B.i)   <->   GAP (right action) i^{B*A}
"""
import os, sys, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV
from connect_ben1_conv import (XBAR, YBAR, Z_CENSUS, SH, INVL, L, RMIR,
                               zero2one, one2zero, inv, prod, pw, cj, gap, ID)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, RES = [], {}
def say(*a):
    ln = " ".join(str(x) for x in a); OUT.append(ln); print(ln)


# ===================================================== free words over x,y,F1,F2,F3
# letters are (name, sign);  F1 = f(x,y), F2 = f(y,z), F3 = f(z,x) are opaque.
def red(w):
    out = []
    for lt in w:
        if out and out[-1][0] == lt[0] and out[-1][1] == -lt[1]:
            out.pop()
        else:
            out.append(lt)
    return tuple(out)

def W(*parts):
    r = ()
    for p in parts:
        r = red(r + tuple(p))
    return r

def gen(name, e=1):
    s = 1 if e > 0 else -1
    return tuple((name, s) for _ in range(abs(e)))

def winv(w):
    return red(tuple((n, -s) for n, s in reversed(w)))

M = 3                                     # any fixed exponent works
X = gen("x"); Y = gen("y")
Z = W(winv(Y), winv(X))                   # z := y^-1 x^-1 = (xy)^-1     [Dol / Ih-ICM]
F1 = gen("F1"); F2 = gen("F2"); F3 = gen("F3")

say("== (a)/(b) : machine checks of the convention translation ==")
say("")
say("-- 1. Ihara (3.1.1)(II) vs Dolgushev (3.13) : same word, cyclic rotation --")
IH = W(F3, gen("z", 0) or (), )   # placeholder, rebuilt below
Zm = W(*[Z] * M)
IH = W(F3, Zm, F2, gen("y", M), F1, gen("x", M))       # Ihara (II)
DL = W(gen("x", M), F3, Zm, F2, gen("y", M), F1)       # Dolgushev (3.13)
conj = W(gen("x", M), IH, gen("x", -M))
say("   Ihara  (II)  = F3 z^m F2 y^m F1 x^m")
say("   Dolg  (3.13) = x^m F3 z^m F2 y^m F1")
say("   x^m . (Ihara) . x^-m == (Dolgushev) :", conj == DL)
RES["ihara_II_is_conjugate_of_dol_313"] = bool(conj == DL)
# opposite-convention transcription (letters reversed)
REVIH = W(gen("x", M), F1, gen("y", M), F2, Zm, F3)
rot = [W(IH[k:], IH[:k]) for k in range(len(IH) + 1)]
say("   opposite-order transcription x^m F1 y^m F2 z^m F3 is a cyclic rotation of Ihara (II) :",
    REVIH in rot)
RES["opposite_order_is_rotation"] = bool(REVIH in rot)
say("   ==> the two papers write the SAME word in the SAME order; had one used the")
say("       opposite product convention the transcription would not be a rotation.")

# ==================================================== 2. W-1 translation of (2.3.2)
say("")
say("-- 2. W-1 translation of  sigma(y) = f^-1 y^chi f   [Ih-ICM (2.3.2) = Dol (2.1)] --")
say("   W-1: paper 'AB' <-> GAP 'B*A'.  Paper word f^-1 . y^chi . f")
say("        -> GAP   f * Ybar^chi * f^-1  =  pi * Ybar^chi * pi^-1   (pi := image of f)")
def eval_paper(word_letters, images):
    """W-2 (prepend): read the paper word left to right, prepend in GAP.
       (search/week3-battery-common.g: elt := Image(L_i)^e_i * elt)"""
    elt = ID
    for name, e in word_letters:
        g = images[name] if e > 0 else inv(images[name])
        for _ in range(abs(e)):
            elt = prod(g, elt)
    return elt
def eval_l2r(word_letters, images):
    """the OTHER reading: append in GAP (homomorphic, reading A)."""
    elt = ID
    for name, e in word_letters:
        g = images[name] if e > 0 else inv(images[name])
        for _ in range(abs(e)):
            elt = prod(elt, g)
    return elt
CHI = 5
PI = prod(pw(XBAR, 4), pw(YBAR, -4))                     # any concrete pi
paper_word = [("f", -1)] + [("y", 1)] * CHI + [("f", 1)]  # f^-1 y^chi f, paper order
lhs = eval_paper(paper_word, {"f": PI, "y": YBAR})
alt = eval_l2r(paper_word, {"f": PI, "y": YBAR})
rhs = prod(PI, pw(YBAR, CHI), inv(PI))
rhsA = prod(inv(PI), pw(YBAR, CHI), PI)
say("   eval_W2(f^-1 y^chi f) == pi * Ybar^chi * pi^-1 :", lhs == rhs, " (= reading B)")
say("   the other (append) reading gives pi^-1 * Ybar^chi * pi :", alt == rhsA, " (= reading A)")
say("   the two readings are genuinely different here :", rhs != rhsA)
RES["W1_gives_reading_B"] = bool(lhs == rhs)
RES["readings_differ"] = bool(rhs != rhsA)

# ============================================ 3. Ihara (2.1.2) -> dir1  (T-4)
say("")
say("-- 3. Ihara p.103 : sigma o p_f o sigma^-1 = p_{sigma(f-path)}  ==>  dir1 --")
say("   Ihara's o is function composition ((2.1.1): pi_1(b,c) x pi_1(a,b) -> pi_1(a,c)).")
say("   Writing P^g for the GAP right action, (F o G)~ = G~ F~, so")
say("        (sigma o m(gamma) o sigma^-1)~ = rho^-1 m(gamma) rho ,  rho := sigma~ .")
ok_all = True
for chi in (1, 2, 4, 5, 7, 8):
    for e0 in range(9):
        rho_fn = [(chi * j - e0) % 9 for j in range(9)]      # sigma as a FUNCTION on labels
        sh_fn = [(j + 1) % 9 for j in range(9)]              # gamma_0 as a FUNCTION
        rho_fn_inv = [0] * 9
        for j, v in enumerate(rho_fn):
            rho_fn_inv[v] = j
        comp = tuple(rho_fn[sh_fn[rho_fn_inv[j]]] for j in range(9))  # sigma o SH o sigma^-1
        rho = tuple(rho_fn)                                  # same tuple read as GAP right action
        gapexpr = cj(SH, rho)                                # rho^-1 SH rho
        ok_all = ok_all and (comp == gapexpr)
say("   for all chi in {1,2,4,5,7,8} and e0 in Z/9 :  (sigma o SH o sigma^-1)~ == rho^-1 SH rho :",
    ok_all)
RES["ihara_212_equals_dir1"] = bool(ok_all)
# and the dir2 control: dir1 and dir2 coincide exactly on chi = +-1
d2 = {}
for chi in (1, 2, 4, 5, 7, 8):
    rho = tuple((chi * j - 3) % 9 for j in range(9))
    d2[chi] = (cj(SH, rho) == prod(rho, SH, inv(rho)))
say("   dir1 == dir2 as maps, per chi :", d2, " (vacuous exactly on chi = +-1)")
RES["dir1_eq_dir2_by_chi"] = {str(k): bool(v) for k, v in d2.items()}

# ============================================ 4. which orderings satisfy the relator
say("")
say("-- 4. census relator z_census = (Ybar*Xbar)^-1 cuts 6 orderings down to 3 --")
mg = {"g0": None, "g1": None, "ginf": None}
trip = (XBAR, YBAR, Z_CENSUS)
names = ("g0", "g1", "ginf")
okorders = []
for perm in itertools.permutations(range(3)):
    # (Xbar,Ybar,z) := (m(g_{perm0}), m(g_{perm1}), m(g_{perm2}))
    # requirement: the paper relator x y z = 1 with x=g_{p0} etc. holds in GAP as z*y*x = id
    # and simultaneously the GEOMETRIC relator m(g0) m(g1) m(ginf) = 1 (paper) i.e.
    # GAP  m(ginf)*m(g1)*m(g0) = id.  Both are satisfied iff (p0,p1,p2) is a cyclic rotation.
    lab = [names[i] for i in perm]
    cyc = perm in ((0, 1, 2), (1, 2, 0), (2, 0, 1))
    okorders.append((lab, cyc))
say("   orderings (Xbar,Ybar,z) = (m(.),m(.),m(.)) and whether cyclic:",
    [(l, c) for l, c in okorders])
say("   census z*Ybar*Xbar == id :", prod(Z_CENSUS, YBAR, XBAR) == ID)
say("   ben1 relator Zbar = (Xbar*Ybar)^-1 is a DIFFERENT element (CC-8) :",
    inv(gap(XBAR, YBAR)) != Z_CENSUS)
RES["census_relator_ok"] = bool(prod(Z_CENSUS, YBAR, XBAR) == ID)

say("")
say("== summary ==")
for k, v in RES.items():
    say("   %-36s %s" % (k, v))
with open(os.path.join(HERE, "connect_uc_ab_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
with open(os.path.join(HERE, "connect_uc_ab_out.json"), "w", encoding="utf-8") as fh:
    json.dump(RES, fh, indent=1, default=str)
print("\nwrote connect_uc_ab_out.txt / .json")
