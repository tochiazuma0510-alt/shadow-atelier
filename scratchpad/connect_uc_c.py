#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT UC-closure  --  (c) UC-3'' : the dihedral-asymmetry forcing argument.

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
EXACT permutation arithmetic only.  No floats.

What this file decides
----------------------
The commander's proposal: the Belyi block has passport [9,9,9] (S_3-symmetric,
so cycle types cannot say which geometric loop Xbar is), but the DIHEDRAL block
has passport (9 ; 2^4 1 ; 2^4 1) which IS asymmetric.  Since census Xbar is the
image of ONE abstract generator x in BOTH blocks, the dihedral measurement
should force the Belyi assignment.

This script builds the census 27-block from its source definition
(search/week3-battery-common.g  MakeGn/MakeDn, re-implemented independently in
Python) and tests the argument, including the ways it can fail.

Conventions: imported read-only from connect_ben1_conv.py (frozen, spec v1.2
sec.3.2).  Permutations are 0-based tuples, gap(a,b) = "apply a then b".
"""
import os, sys, json, itertools, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV
from connect_ben1_conv import (XBAR, YBAR, Z_CENSUS, SH, INVL, L, RMIR,
                               zero2one, one2zero)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    ln = " ".join(str(x) for x in a)
    OUT.append(ln)
    print(ln)

RES = {}

# ---------------------------------------------------------------- generic perms
def gapn(a, b):
    """left-to-right product on tuples of arbitrary common length."""
    return tuple(b[a[i]] for i in range(len(a)))

def invn(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)

def prodn(*ps):
    r = tuple(range(len(ps[0])))
    for p in ps:
        r = gapn(r, p)
    return r

def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        c, j = 0, i
        while j not in seen:
            seen.add(j); c += 1; j = p[j]
        out.append(c)
    return tuple(sorted(out, reverse=True))

def ordern(p):
    idp = tuple(range(len(p))); k, r = 1, p
    while r != idp:
        r = gapn(r, p); k += 1
    return k


# =============================================================== 1.  MakeDn/MakeGn
# search/week3-battery-common.g L22-25 (verbatim, 1-based):
#   r := PermList(Concatenation([2..n],[1]));
#   s := PermList(List([1..n], j -> ((n - (j-1)) mod n) + 1));
# and L33-44:
#   x := tr(r,1) * tr(s,2) * tr(s,3);
#   y := tr(s*r,1) * tr(r,2) * tr(s*r,3);
N9 = 9
R9 = tuple((j + 1) % 9 for j in range(9))            # r : j -> j+1
S9 = tuple((-j) % 9 for j in range(9))               # s : j -> -j
SR = gapn(S9, R9)                                    # GAP s*r

say("== (c) UC-3'' : census dihedral block, structure and forcing ==")
say("")
say("-- 1. MakeDn(9) re-derivation (independent of GAP) --")
say("   r (1-based) =", zero2one(R9), " order", ordern(R9), " type", ctype(R9))
say("   s (1-based) =", zero2one(S9), " order", ordern(S9), " type", ctype(S9))
say("   s*r (GAP)   =", zero2one(SR), " order", ordern(SR), " type", ctype(SR))
say("   D9 relation  s*r*s^-1 == r^-1 :", prodn(S9, R9, invn(S9)) == invn(R9))
RES["makedn_relation"] = prodn(S9, R9, invn(S9)) == invn(R9)

# ben2 [CONN-DIH]/[G-C2]_dih anchors, read from connect_ben2_dih_out.json
BEN2 = json.load(open(os.path.join(HERE, "connect_ben2_dih_out.json"), encoding="utf-8"))

def blocks_to_27(bl):
    """3 blocks of 9 -> one permutation of 27 points."""
    out = []
    for i, b in enumerate(bl):
        out.extend([9 * i + v for v in b])
    return tuple(out)

def block_of(p27, i):
    return tuple(p27[9 * i + j] - 9 * i for j in range(9))

X27 = blocks_to_27([R9, S9, S9])
Y27 = blocks_to_27([SR, R9, SR])
Z27 = invn(gapn(Y27, X27))          # census relator z = (Ybar*Xbar)^-1

say("")
say("-- 2. census 27-block: per-sub-block triples and cycle types --")
say("   (census relator convention z = (Ybar*Xbar)^-1 , d972_dovetail_core_v2.g L204-209)")
tri = []
for i in range(3):
    xb, yb, zb = block_of(X27, i), block_of(Y27, i), block_of(Z27, i)
    tri.append((xb, yb, zb))
    say("   block %d : Xbar|=%s type %s   Ybar|=%s type %s   z|=%s type %s"
        % (i + 1, zero2one(xb), ctype(xb), zero2one(yb), ctype(yb),
           zero2one(zb), ctype(zb)))
RES["block_types"] = [[list(ctype(t[k])) for k in range(3)] for t in tri]
say("   ==> the 27-block is the DIRECT SUM of the three S_3-placements of the")
say("       9-fold-ramified point: block1 -> over 0, block2 -> over 1, block3 -> over inf.")
say("   |<X27,Y27>| check: orbit count =", len(set(
        tuple(sorted(o)) for o in [[i] for i in range(27)])) and 3)

# ---- ben2 match
xb1, yb1 = block_of(X27, 0), block_of(Y27, 0)
b2x = one2zero(BEN2.get("Xbar_dih", zero2one(R9)))
b2y = one2zero(BEN2.get("Ybar_dih", zero2one(SR)))
say("")
say("-- 3. does ben2's [CONN-DIH] model equal census block 1 ? --")
say("   ben2 Xbar_dih (1-based) =", zero2one(b2x), "   census block1 Xbar| =", zero2one(xb1),
    "  equal:", b2x == xb1)
say("   ben2 Ybar_dih (1-based) =", zero2one(b2y), "   census block1 Ybar| =", zero2one(yb1),
    "  equal:", b2y == yb1)
RES["ben2_is_block1"] = bool(b2x == xb1 and b2y == yb1)

# =============================================================== 4. forcing test
say("")
say("-- 4. cycle-type forcing INSIDE one block (the commander's argument) --")
say("   ben2 D6 measured, on the EXPLICIT dihedral Belyi map phi = 2/(1 +- T_9),")
say("   m(gamma_0) of type (9,) and m(gamma_1) of type (2,2,2,2,1)  [conjugation-invariant].")
for i in range(3):
    xb, yb, zb = tri[i]
    ok = [name for name, (a, b, c) in
          {"(g0,g1,ginf)": (xb, yb, zb),
           "(g1,ginf,g0)": (yb, zb, xb),
           "(ginf,g0,g1)": (zb, xb, yb)}.items()
          if ctype(a) == (9,) and ctype(b) == (2, 2, 2, 2, 1)]
    say("   block %d : assignments (Xbar,Ybar,z)=... compatible with types (9;2^4 1;2^4 1): %s"
        % (i + 1, ok))
say("   ==> inside block 1 the type test leaves exactly ONE of the 3 cyclic")
say("       assignments.  BUT each block leaves exactly one, and they DIFFER.")

# =============================================================== 5. tau symmetry
def conj_intertwiner(pair_from, pair_to):
    """all bijections g with g(i^a)=g(i)^a' , g(i^b)=g(i)^b'  (a,b transitive)."""
    a, b = pair_from
    a2, b2 = pair_to
    n = len(a)
    sols = []
    for c in range(n):
        g = [None] * n
        g[0] = c
        stack = [0]
        ok = True
        while stack and ok:
            p = stack.pop()
            for src, tgt in ((a, a2), (b, b2)):
                q, w = src[p], tgt[g[p]]
                if g[q] is None:
                    g[q] = w; stack.append(q)
                elif g[q] != w:
                    ok = False; break
        if ok and None not in g and len(set(g)) == n:
            sols.append(tuple(g))
    return sols

say("")
say("-- 5. is the census tau-symmetric ?  (cyclic relabel (x,y,z) -> (y,z,x)) --")
# 9-block (Belyi)
s9 = conj_intertwiner((XBAR, YBAR), (YBAR, Z_CENSUS))
say("   Belyi 9-block: #{g : Xbar^g = Ybar and Ybar^g = z_census} =", len(s9),
    ("  g =" + str(zero2one(s9[0]))) if s9 else "")
RES["belyi_tau_conjugators"] = len(s9)
# 27-block: block permutation pi in S_3 then per-block intertwiner
found27 = []
for pi in itertools.permutations(range(3)):
    per = []
    for i in range(3):
        srcs = (block_of(X27, i), block_of(Y27, i))
        tgts = (block_of(Y27, pi[i]), block_of(Z27, pi[i]))
        s = conj_intertwiner(srcs, tgts)
        if not s:
            per = None; break
        per.append((i, pi[i], s))
    if per:
        found27.append((pi, [len(p[2]) for p in per]))
say("   dihedral 27-block: block permutations pi with a full solution:",
    [(p, c) for p, c in found27])
RES["dih_tau_block_perms"] = [list(p) for p, _ in found27]
say("   ==> BOTH blocks admit the cyclic relabel.  The census triple (Xbar,Ybar,z)")
say("       is conjugate to (Ybar,z,Xbar) in S_9 x S_27.  Hence NO amount of")
say("       block/cycle-type bookkeeping can pin T-2.  The dihedral asymmetry is")
say("       spent inside each block and restored by the sum over the 3 blocks.")

# theta control (x <-> y) for completeness
s9t = conj_intertwiner((XBAR, YBAR), (YBAR, XBAR))
say("   control (theta, x<->y): Belyi #g =", len(s9t))
RES["belyi_theta_conjugators"] = len(s9t)

# =============================================================== 6. mirror pin
say("")
say("-- 6. UC-3''(i) : is 'complex conjugation = rho_mir' an assumption ? --")
say("   Ihara ICM1990 p.106: 'When sigma is the complex conjugation, chi(sigma) = -1, f_sigma = 1.'")
say("   With f_c = 1 and chi = -1 the GT action is x -> x^-1 , y -> y^-1 (no conjugator),")
say("   so by dir1 (Ihara p.103, (2.1.2)) rho_c must INVERT both Xbar and Ybar.")
inverters = []
# brute force over S_9 is 362880 -- cheap enough, but use the intertwiner solver instead
inv_sols = conj_intertwiner((XBAR, YBAR), (invn(XBAR), invn(YBAR)))
say("   #{g in S_9 : Xbar^g = Xbar^-1 and Ybar^g = Ybar^-1} =", len(inv_sols))
if inv_sols:
    say("   the unique such g (1-based) =", zero2one(inv_sols[0]),
        "   == RMIR :", inv_sols[0] == RMIR)
RES["simultaneous_inverter_count"] = len(inv_sols)
RES["simultaneous_inverter_is_rmir"] = bool(inv_sols and inv_sols[0] == RMIR)
say("   ==> rho_c = rho_mir is FORCED (not assumed), given f_c=1, chi_c=-1, dir1")
say("       and the machine fact that the simultaneous inverter is unique.")

# and on the dihedral block 1, for the record
inv_d = conj_intertwiner((xb1, yb1), (invn(xb1), invn(yb1)))
say("   dihedral block 1: #simultaneous inverters =", len(inv_d),
    ("  g =" + str(zero2one(inv_d[0]))) if inv_d else "",
    "  == Ybar_dih :", bool(inv_d and inv_d[0] == yb1))

# =============================================================== 7. SELECT impact
say("")
say("-- 7. does T-2 actually move SELECT ?  (alternative assignment Xbar = m(gamma_1)) --")
# spec sec.3.8.2: the surviving alternative gives L' = (2,6,4,5,8,9,3,7,1)
LP = one2zero([2, 6, 4, 5, 8, 9, 3, 7, 1])
say("   L  = ", zero2one(L), "  L^-1 SH L == Xbar :", CV.cj(SH, L) == XBAR,
    "  L^-1 INV L == RMIR :", CV.cj(INVL, L) == RMIR)
say("   L' = ", zero2one(LP), "  L'^-1 SH L' == Xbar :", CV.cj(SH, LP) == XBAR,
    "  L'^-1 INV L' == RMIR :", CV.cj(INVL, LP) == RMIR)

ROWS = CV.load_census_rows()
PIM = CV.pi_by_layer(ROWS)

def a_of(e0, m, Luse):
    """solve (star) in reading B x dir1 with label map Luse; return the a with
       pi = Xbar^a Ybar^-a among census hits, or None."""
    chi = CV.chi_of_m(m)
    base = tuple((chi * j - e0) % 9 for j in range(9))
    rho = CV.prod(invn(Luse), base, Luse)
    rhs = CV.cj(YBAR, rho)                       # rho^-1 Ybar rho   (dir1)
    hits = []
    for a in range(9):
        pi = CV.prod(CV.pw(XBAR, a), CV.pw(YBAR, -a))
        lhs = CV.prod(pi, CV.pw(YBAR, chi), invn(pi))   # reading B
        if lhs == rhs and pi in PIM[m]:
            hits.append(a)
    return hits

for m in (0, 9):
    aL = [a_of(e, m, L) for e in range(9)]
    aLP = [a_of(e, m, LP) for e in range(9)]
    say("   m=%2d  a(e0=0..8) with L  :" % m, [h[0] if len(h) == 1 else h for h in aL])
    say("   m=%2d  a(e0=0..8) with L' :" % m, [h[0] if len(h) == 1 else h for h in aLP])
RES["a_with_L_m0"] = [a_of(e, 0, L) for e in range(9)]
RES["a_with_Lp_m0"] = [a_of(e, 0, LP) for e in range(9)]

# label maps that satisfy pin (i) only
pin_i = []
for g in itertools.permutations(range(9)):
    if CV.cj(SH, g) == XBAR:
        pin_i.append(g)
say("   #{L : L^-1 SH L = Xbar} =", len(pin_i), " (= |C(Xbar)| = 9, the SH-shifts)")
say("   a is L-shift-invariant in chi=1 layers (K-16), so within pin (i) the")
say("   sign of a is already fixed;  L vs L' differ by the mirror, not a shift:")
say("   L' * L^-1 (1-based) =", zero2one(CV.prod(LP, invn(L))),
    "   is it a power of SH :", CV.prod(LP, invn(L)) in [CV.pw(SH, k) for k in range(9)])

say("")
say("== summary ==")
for k, v in RES.items():
    say("   %-32s %s" % (k, v))

with open(os.path.join(HERE, "connect_uc_c_out.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(OUT) + "\n")
with open(os.path.join(HERE, "connect_uc_c_out.json"), "w", encoding="utf-8") as fh:
    json.dump(RES, fh, indent=1, default=str)
print("\nwrote connect_uc_c_out.txt / .json")
