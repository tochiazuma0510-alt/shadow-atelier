#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- FROZEN CONVENTIONS (single point of truth).

Author: shadow-atelier mathematician (Opus 5), 2026-08-30.
Spec: scratchpad/connect_spec_v1.md v1.2 (sha16 78da8fa13469955d), ruling 1813.

EVERY downstream ben1 script imports this module and reads its conventions from
here ONLY.  No downstream script may re-declare a convention.

Frozen table (spec v1.2 sec.3.2 + CC-8/CC-9/CC-10):
  base point        tangential 01vec (from 0 towards 1 along the real axis)
  zeta_9            exp(2*pi*i/9)  (fixed complex embedding)
  GT action         sigma(x) = x^chi ,  sigma(y) = f^-1 y^chi f
  reading           B  (T-1 / convention W-1: paper word "AB" = GAP B*A, anti-hom)
  equivariance dir  dir1: m(sigma g) = rho^-1 m(g) rho ,  rho: P -> sigma P
  L                 (2,5,9,6,7,4,1,8,3)   [1-based image list]
  CC-9 assignment   Xbar = m(gamma_0) <-> sigma_0 = lam1
                    Ybar = m(gamma_1) <-> sigma_1 = lam2
                    z_census = (Ybar*Xbar)^-1 = m(gamma_inf) <-> sigma_inf = lam3
  CC-8              ben1 relator Zbar = (Xbar*Ybar)^-1 is the MIRROR of z_census.
                    Both are legitimate; mixing them is forbidden.
  CC-10             d972 artifact cert `word` column is in GAP order g1*g2*...*gn
                    (distinct from convention W-3 = paper order for cert f_word).
  kummer object     c0 = (phi / s^9)(P_0)      [NOT the u0 = (t/s^9)(P_0) frame]
  perm composition  left-to-right (GAP):  gap(a,b) = "apply a then b"
                    conjugation a^b = b^-1 a b
  loop orientation  counter-clockwise (positive), consistent with zeta_9=exp(2pi i/9)

Permutation representation used throughout: 0-based tuple p with p[i] = image of i.
Branch labels j in Z/9 are carried as 0-based indices; the workshop's 1-based
image lists are converted at the boundary only (one2zero / zero2one).
"""

import json, os, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rpath(rel):
    return os.path.join(ROOT, rel.replace("/", os.sep))


def sha16(rel):
    with open(rpath(rel), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


# ---------------------------------------------------------------- permutations
N = 9
ID = tuple(range(N))


def gap(a, b):
    """GAP left-to-right product a*b: apply a, then b."""
    return tuple(b[a[i]] for i in range(N))


def inv(a):
    r = [0] * N
    for i in range(N):
        r[a[i]] = i
    return tuple(r)


def prod(*ps):
    r = ID
    for p in ps:
        r = gap(r, p)
    return r


def pw(a, n):
    n %= N
    r = ID
    for _ in range(n):
        r = gap(r, a)
    return r


def cj(a, b):
    """a^b = b^-1 a b."""
    return prod(inv(b), a, b)


def order(a):
    k, r = 1, a
    while r != ID:
        r = gap(r, a)
        k += 1
    return k


def one2zero(v):
    return tuple(x - 1 for x in v)


def zero2one(p):
    return [x + 1 for x in p]


def cycles(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j + 1)
            j = p[j]
        if len(c) > 1:
            out.append(tuple(c))
    return out


def cycle_type(p):
    seen, out = set(), []
    for i in range(N):
        if i in seen:
            continue
        L_ = 0
        j = i
        while j not in seen:
            seen.add(j)
            L_ += 1
            j = p[j]
        out.append(L_)
    return tuple(sorted(out, reverse=True))


# ------------------------------------------------- GF(8) marking -> Xbar, Ybar
def gf8mul(a, b):
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for i in (5, 4, 3):
        if (r >> i) & 1:
            r ^= 0b1011 << (i - 3)
    return r


def gf8inv(a):
    for b in range(1, 8):
        if gf8mul(a, b) == 1:
            return b
    raise ValueError("gf8inv(0)")


def mat_to_perm(M):
    """PSL(2,8) on P^1(F_8) = {inf} u F_8, encoded as 0 <-> inf, 1+u <-> u."""
    a, b = M[0]
    c, d = M[1]
    im = [0] * 9
    im[0] = 0 if c == 0 else 1 + gf8mul(a, gf8inv(c))
    for u in range(8):
        num = gf8mul(a, u) ^ b
        den = gf8mul(c, u) ^ d
        im[1 + u] = 0 if den == 0 else 1 + gf8mul(num, gf8inv(den))
    return tuple(im)


_S = mat_to_perm([[1, 0], [1, 1]])
_T = mat_to_perm([[4, 3], [1, 5]])
_W = gap(_S, inv(_T))

# --- census anchors (worker L286-292: w = S*T^-1 ; x4 = w^2 ; y4 = S^-1 x4 S) ---
XBAR = gap(_W, _W)
YBAR = prod(inv(_S), XBAR, _S)
ZBAR_BEN1 = inv(gap(XBAR, YBAR))        # CC-8: ben1 relator, (Xbar*Ybar)^-1
Z_CENSUS = inv(gap(YBAR, XBAR))         # CC-8/K-10: census relator, (Ybar*Xbar)^-1

# --------------------------------------------------------- branch-label frame
SH = tuple((j + 1) % 9 for j in range(9))    # j |-> j+1   (gamma_0 on labels)
INVL = tuple((-j) % 9 for j in range(9))     # j |-> -j    (complex conjugation)

L = one2zero([2, 5, 9, 6, 7, 4, 1, 8, 3])    # spec sec.2.2 (frozen)
RMIR = one2zero([6, 2, 5, 7, 3, 1, 4, 9, 8])  # spec sec.2.2 (frozen)

# L^-1 SH L = Xbar  and  L^-1 INV L = RMIR  (double pin);
# pulled back to branch labels:
Y_GEOM = prod(L, YBAR, inv(L))               # frozen prediction (4,8,9,6,7,2,1,3,5)
Z_GEOM = prod(L, Z_CENSUS, inv(L))
X_GEOM = prod(L, XBAR, inv(L))               # must equal SH

# ------------------------------------------------------------- frozen strings
FROZEN = {
    "base_point": "tangential 01vec (from 0 towards 1 along the real axis)",
    "generators": "x = loop around 0, y = loop around 1, xyz = 1 (paper word order)",
    "orientation": "zeta_9 = exp(2*pi*i/9) via the fixed complex embedding; loops counter-clockwise",
    "GT_action": "sigma(x) = x^chi ,  sigma(y) = f^-1 y^chi f",
    "word_convention": "W-1: paper AB = GAP B*A (anti-hom)",
    "equivariance_dir": "dir1: m(sigma g) = rho^-1 m(g) rho ; rho: P -> sigma P",
    "branch_assignment": "Xbar=m(g_0), Ybar=m(g_1), z_census=(Ybar*Xbar)^-1=m(g_inf)",
    "word_order": "gap_left_to_right",
    "kummer_object": "c0 = (phi/s^9)(P_0)",
    "perm_compose": "left_to_right (GAP) ; conjugation a^b = b^-1 a b",
    "galois_perm": "rho(sigma) : j^rho = label of sigma(s_j)   [Lemma BR]",
    "monodromy_equivariance": "m(sigma(gamma)) = rho(sigma)^-1 m(gamma) rho(sigma)",
    "L": zero2one(L),
    "rho_mir": zero2one(RMIR),
    "Y_geom_predicted": zero2one(Y_GEOM),
    "CC-8": "ben1 Zbar=(Xbar*Ybar)^-1 is the MIRROR of census z=(Ybar*Xbar)^-1; never mix",
    "CC-9": "supersedes pilot2_ben1 cert conventions.reading_used / target.workshop_xyz",
    "CC-10": "d972 artifact `word` column is GAP order (not the paper order of W-3)",
}

# ---------------------------------------------------- exact model (ben5 cert)
# phi = k * X_4^3 / B  on  X = {Q=0} cap {C=0} in P^3_Q.
BEN5 = "search/certs/pilot2_ben5_L7_v1_20260829.json"
BEN1 = "search/certs/pilot2_ben1_hyperbolic_v1_20260829.json"
BEN6 = "search/certs/pilot2_ben6_final_v1_20260829.json"
ART972 = "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
ERRATUM_CC9 = "search/certs/pilot2_ben1_hyperbolic_v1_20260829_ERRATUM_CC9.md"


def load_exact_model():
    with open(rpath(BEN5), encoding="utf-8") as fh:
        d = json.load(fh)
    pm, pp = d["part_exact_model"], d["part_phi"]
    return {
        "Q_mon": pm["Q"]["monomials"], "Q_cf": pm["Q"]["coeffs"],
        "C_mon": pm["C"]["monomials"], "C_cf": pm["C"]["coeffs"],
        "B_mon": pp["B_monomials"],   "B_cf": pp["B_coeffs"],
        "k": pp["k"],
        "P_0": pp["points"]["P_0"], "P_1": pp["points"]["P_1"],
        "P_inf": pp["points"]["P_inf"],
        "R": d["part_divisor_proof"]["R"],
        "A": pm["A"]["matrix"],
    }


def load_census_rows():
    """972 rows [m, key, word]; key = [m, 27-block canon, 9-block image list]."""
    with open(rpath(ART972), encoding="utf-8") as fh:
        d = json.load(fh)
    rows = d["rows"]
    out = []
    for r in rows:
        key = r[1]
        out.append({"m": key[0], "d27": key[1], "pi": one2zero(key[2]), "word": r[2]})
    return out


def pi_by_layer(rows):
    pim = {}
    for r in rows:
        pim.setdefault(r["m"], set()).add(r["pi"])
    return pim


def chi_of_m(m):
    """m = (chi-1)/2 mod 18  =>  chi = 2m+1 mod 9 (chi is read mod 9)."""
    return (2 * m + 1) % 9


# --------------------------------------------------------------- Lemma BR rho
def rho_of(chi, e0):
    """rho(sigma) = L^-1 (j |-> chi*j - e0) L   [Lemma BR + label map L]."""
    base = tuple((chi * j - e0) % 9 for j in range(9))
    return prod(inv(L), base, L)


def selftest():
    ok = {}
    ok["orders_9_9_9"] = (order(XBAR), order(YBAR), order(ZBAR_BEN1)) == (9, 9, 9)
    ok["XYZ_ben1_is_id"] = prod(XBAR, YBAR, ZBAR_BEN1) == ID
    ok["zyx_census_is_id"] = prod(Z_CENSUS, YBAR, XBAR) == ID
    ok["Zben1_ne_zcensus"] = ZBAR_BEN1 != Z_CENSUS
    ok["L_pin_i_SH_to_Xbar"] = cj(SH, L) == XBAR
    ok["L_pin_ii_INV_to_RMIR"] = cj(INVL, L) == RMIR
    ok["X_geom_is_SH"] = X_GEOM == SH
    ok["Y_geom_value"] = zero2one(Y_GEOM) == [4, 8, 9, 6, 7, 2, 1, 3, 5]
    ok["Zgeom_Ygeom_SH_is_id"] = prod(Z_GEOM, Y_GEOM, SH) == ID
    return ok


if __name__ == "__main__":
    print("== CONNECT ben1 frozen conventions ==")
    for k, v in FROZEN.items():
        print("  %-24s %s" % (k, v))
    print("\n-- derived anchors (from GF(8) marking S=[[1,0],[1,1]], T=[[4,3],[1,5]]) --")
    print("  Xbar        =", zero2one(XBAR))
    print("  Ybar        =", zero2one(YBAR))
    print("  Zbar_ben1   =", zero2one(ZBAR_BEN1), " (CC-8: (Xbar*Ybar)^-1)")
    print("  z_census    =", zero2one(Z_CENSUS), " (CC-8: (Ybar*Xbar)^-1)")
    print("  SH          =", zero2one(SH))
    print("  INV         =", zero2one(INVL))
    print("  L           =", zero2one(L))
    print("  rho_mir     =", zero2one(RMIR))
    print("  X_geom      =", zero2one(X_GEOM))
    print("  Y_geom      =", zero2one(Y_GEOM))
    print("  Z_geom      =", zero2one(Z_GEOM))
    print("\n-- selftest --")
    st = selftest()
    for k, v in st.items():
        print("  %-24s %s" % (k, v))
    print("  ALL_PASS =", all(st.values()))
    print("\n-- input sha16 --")
    for f in (BEN1, BEN5, BEN6, ART972, ERRATUM_CC9,
              "scratchpad/connect_spec_v1.md"):
        print("  %-62s %s" % (f, sha16(f)))
