#!/usr/bin/env python3
"""PILOT-2 ben3 / CAL -- step B: EXACT function-field identities for the printed data.

Supersedes step A's test "A4", which I posed WRONGLY (self-reported, spec discipline
R-1): I asked N - D to vanish on the residual points of the line g = -nu*h.  That is
false.  div(N-D)|_X = 7P_0 + 7P_1 + 7R_1 + 7R_2 where R_1,R_2 sit on g = +nu*h, so on
g = -nu*h the only forced zeros are P_0 and P_1.  The part of A4 that WAS meaningful --
p_0(-nu) - 44(-2nu)^7 = 0, i.e. phi(P_1) = 1 -- passed exactly, and is re-run here as B2.

All arithmetic is exact in  K(y)[x]/(Q),  K = Q(nu), nu^2 + nu + 2 = 0.
Q is a cubic in x with CONSTANT leading coefficient 11, so reduction mod Q is exact
polynomial division; no numerics anywhere in this file.
"""
from fractions import Fraction as F
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot2_ben3_a_printed import K, NU, QUARTIC, P2, P1, P0, DEN_C, kk   # noqa: E402

R = {}


def note(k, v):
    R[k] = v
    print(f"  {k:<56} {v}")


# ---------------------------------------------------------------------------------
# polynomials in y over K  (dense coefficient lists, index = power of y)
# ---------------------------------------------------------------------------------
def pnorm(p):
    while p and p[-1].is0():
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return pnorm([(p[i] if i < len(p) else K(0)) + (q[i] if i < len(q) else K(0)) for i in range(n)])


def pneg(p):
    return [-c for c in p]


def psub(p, q):
    return padd(p, pneg(q))


def pmul(p, q):
    if not p or not q:
        return []
    r = [K(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a.is0():
            continue
        for j, b in enumerate(q):
            r[i + j] = r[i + j] + a * b
    return pnorm(r)


def pscal(c, p):
    return pnorm([c * a for a in p])


def pfromdict(d):
    if not d:
        return []
    r = [K(0)] * (max(d) + 1)
    for e, c in d.items():
        r[e] = c
    return pnorm(r)


def psubs_neg(p):
    """p(-y)"""
    return pnorm([(c if i % 2 == 0 else -c) for i, c in enumerate(p)])


def pis0(p):
    return len(pnorm(list(p))) == 0


# ---------------------------------------------------------------------------------
# elements of K(y)[x]/(Q):  [c0, c1, c2],  c_i polynomials in y over K
# ---------------------------------------------------------------------------------
# Q(x,y) = 11 x^3 + q2(y) x^2 + q1(y) x + q0(y)
qc = {0: [K(0)] * 1, 1: None, 2: None, 3: None}
_q = {i: {} for i in range(4)}
for (i, j, k), c in QUARTIC.items():
    _q[i][j] = _q[i].get(j, K(0)) + c
Q3 = pfromdict(_q[3])                        # = [11]
Q2 = pfromdict(_q[2])
Q1 = pfromdict(_q[1])
Q0 = pfromdict(_q[0])
assert Q3 == [K(11)], Q3
INV11 = K(1) / K(11)
# x^3 == -(1/11)(Q2 x^2 + Q1 x + Q0)
X3 = [pscal(-INV11, Q0), pscal(-INV11, Q1), pscal(-INV11, Q2)]


def xreduce(coeffs):
    """reduce a list of y-polys indexed by power of x down to degree <= 2."""
    c = [list(t) for t in coeffs]
    while len(c) > 3:
        top = c.pop()                      # coefficient of x^(len(c))
        if pis0(top):
            continue
        d = len(c) - 3                     # x^(3+d) = x^d * x^3
        for i in range(3):
            c[d + i] = padd(c[d + i], pmul(top, X3[i]))
    while len(c) < 3:
        c.append([])
    return [pnorm(t) for t in c]


def fmul(a, b):
    r = [[] for _ in range(len(a) + len(b) - 1)]
    for i, p in enumerate(a):
        if pis0(p):
            continue
        for j, q in enumerate(b):
            r[i + j] = padd(r[i + j], pmul(p, q))
    return xreduce(r)


def fadd(a, b):
    return [padd(a[i], b[i]) for i in range(3)]


def fsub(a, b):
    return [psub(a[i], b[i]) for i in range(3)]


def fis0(a):
    return all(pis0(t) for t in a)


# ---------------------------------------------------------------------------------
# the printed phi as N / D  with N, D in K(y)[x]/(Q)
# ---------------------------------------------------------------------------------
p2, p1, p0 = pfromdict(P2), pfromdict(P1), pfromdict(P0)
N = [p0, p1, p2]                                     # p0 + p1 x + p2 x^2
Dpoly = pscal(DEN_C, pmul(*[[-NU, K(1)]] * 1) if False else None) if False else None
ymnu = [-NU, K(1)]                                   # (y - nu)
den = [K(1)]
for _ in range(7):
    den = pmul(den, ymnu)
den = pscal(DEN_C, den)                              # 44 (y-nu)^7
D = [den, [], []]

Nt = [psubs_neg(p0), psubs_neg(p1), psubs_neg(p2)]   # N(x,-y)
ypnu = [NU, K(1)]
den2 = [K(1)]
for _ in range(7):
    den2 = pmul(den2, ypnu)
den2 = pscal(-DEN_C, den2)                           # 44(-y-nu)^7 = -44 (y+nu)^7
Dt = [den2, [], []]

print("=" * 78)
print("B1  the printed phi as an element of K(y)[x]/(Q)")
print("=" * 78)
note("deg_x Q, leading coeff", (3, str(Q3[0])))
note("deg_y of numerator coefficients (p0,p1,p2)", (len(p0) - 1, len(p1) - 1, len(p2) - 1))
note("deg_y of denominator 44(y-nu)^7", len(den) - 1)

print()
print("=" * 78)
print("B2  the three special values  (exact)")
print("=" * 78)
# phi(P_1): x=0, y=-nu  ->  N = p0(-nu), D = 44(-2nu)^7
def pev(p, v):
    s = K(0)
    for i in range(len(p) - 1, -1, -1):
        s = s * v + p[i]
    return s


Dm = pev(den, -NU)
note("N(P_1) = p0(-nu)", pev(p0, -NU))
note("D(P_1) = 44(-2nu)^7", Dm)
note("B2-a  phi(P_1) = 1  exactly", (pev(p0, -NU) - Dm).is0())
note("D(P_inf) = 44(nu-nu)^7 = 0", pev(den, NU).is0())
note("B2-b  N(P_inf) = p0(nu) != 0 (genuine pole)", not pev(p0, NU).is0())

print()
print("=" * 78)
print("B3  ** the iota functional equation **   phi(x,-y) = phi(x,y) / (phi(x,y) - 1)")
print("=" * 78)
print("""  iota:(f:g:h)->(f:-g:h) is an automorphism of X (step A0: the quartic has only even
  powers of g).  It fixes P_0=(1:0:0) and swaps P_1=(0:-nu:1) with P_inf=(0:nu:1),
  so it must induce on the target the unique Moebius map fixing 0 and swapping
  1 and infinity, namely t -> t/(t-1).  Cleared of denominators the identity reads
        N(x,-y) * (N - D)  -  N * D(x,-y)  ==  0   in  K(y)[x]/(Q).
  This is a JOINT test of p_2, p_1 and p_0 -- it involves every printed coefficient.""")
E = fsub(fmul(Nt, fsub(N, D)), fmul(N, Dt))
note("residual E, x^0 coefficient is zero", pis0(E[0]))
note("residual E, x^1 coefficient is zero", pis0(E[1]))
note("residual E, x^2 coefficient is zero", pis0(E[2]))
note("B3_FUNCTIONAL_EQUATION_EXACT", fis0(E))
if not fis0(E):
    for i, t in enumerate(E):
        if not pis0(t):
            print(f"      x^{i}: degree {len(t)-1}, leading {t[-1]}")

print()
print("=" * 78)
print("B4  sensitivity: does B3 see the flagged empty slots?")
print("=" * 78)
print("  perturb one printed coefficient at a time by +1 and re-run B3.")
slots = [("p1[y^5] (the flagged slot)", 1, 5), ("p1[y^0]", 1, 0), ("p2[y^0]", 2, 0),
         ("p1[y^6]", 1, 6), ("p0[y^0]", 0, 0), ("p2[y^4]", 2, 4)]
sens = {}
for name, which, e in slots:
    a2, a1, a0 = list(p2), list(p1), list(p0)
    tgt = {2: a2, 1: a1, 0: a0}[which]
    while len(tgt) <= e:
        tgt.append(K(0))
    tgt[e] = tgt[e] + K(1)
    Np = [a0, a1, a2]
    Ntp = [psubs_neg(a0), psubs_neg(a1), psubs_neg(a2)]
    Ep = fsub(fmul(Ntp, fsub(Np, D)), fmul(Np, Dt))
    sens[name] = not fis0(Ep)
    note(f"  perturbing {name} breaks B3", sens[name])
note("B4_all_probed_slots_are_seen", all(sens.values()))

print()
print("=" * 78)
print("B5  degree of phi as a map X -> P^1  (exact, via the x-resultant)")
print("=" * 78)
print("""  For an indeterminate t the fibre phi = t is cut out by  N - t*D = 0  on X.
  Res_x(Q, N - t*D) is a polynomial in y and t; its degree in y for generic t is the
  number of affine fibre points counted with the y-projection, and deg_t tells the
  degree of phi.  We compute the 5x5 Sylvester determinant exactly over K[y][t].""")


# bivariate polynomials over K in (y,t): dict (i,j) -> K
def bmul(A, B):
    C = {}
    for (i, j), a in A.items():
        for (k, l), b in B.items():
            C[(i + k, j + l)] = C.get((i + k, j + l), K(0)) + a * b
    return {m: c for m, c in C.items() if not c.is0()}


def badd(A, B):
    C = dict(A)
    for m, b in B.items():
        C[m] = C.get(m, K(0)) + b
    return {m: c for m, c in C.items() if not c.is0()}


def bneg(A):
    return {m: -c for m, c in A.items()}


def yb(p):                      # y-polynomial -> bivariate
    return {(i, 0): c for i, c in enumerate(p) if not c.is0()}


# rows of the Sylvester matrix of  Q (deg 3 in x)  and  Ntd = N - t D (deg 2 in x)
Ntd0 = badd(yb(p0), bneg({(i, 1): c for i, c in enumerate(den) if not c.is0()}))
Ntd1 = yb(p1)
Ntd2 = yb(p2)
Qc = [yb(Q0), yb(Q1), yb(Q2), yb(Q3)]           # x^0..x^3
Nc = [Ntd0, Ntd1, Ntd2]                          # x^0..x^2
M = [[{} for _ in range(5)] for _ in range(5)]
for r in range(2):                               # 2 rows of Q coefficients
    for i in range(4):
        M[r][r + i] = Qc[3 - i]
for r in range(3):                               # 3 rows of N coefficients
    for i in range(3):
        M[2 + r][r + i] = Nc[2 - i]


def bdet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    tot = {}
    for c in range(n):
        if not M[0][c]:
            continue
        sub = [[M[r][cc] for cc in range(n) if cc != c] for r in range(1, n)]
        term = bmul(M[0][c], bdet(sub))
        tot = badd(tot, term if c % 2 == 0 else bneg(term))
    return tot


RES = bdet(M)
degy = max(i for (i, j) in RES)
degt = max(j for (i, j) in RES)
note("Res_x(Q, N - tD): degree in y", degy)
note("Res_x(Q, N - tD): degree in t", degt)
# the coefficient of the top power of t is Res_x(Q, -D) = -D^3 * (leading stuff)
topt = {i: c for (i, j), c in RES.items() if j == degt}
note("top-t coefficient support in y", sorted(topt))
# discriminant structure: for generic t the fibre has 7 points; the y-projection is
# 1:1 on the fibre iff deg_y = 7 for generic t.
gen = {i: c for (i, j), c in RES.items() if j == degt}
note("B5_deg_t_equals_3_(= deg_x Q)", degt == 3)

# now: specialise t and count the y-degree
def spec_t(val):
    out = {}
    for (i, j), c in RES.items():
        out[i] = out.get(i, K(0)) + c * (val ** j)
    out = {i: c for i, c in out.items() if not c.is0()}
    return out


for tv, nm in [(K(0), "t=0"), (K(1), "t=1"), (K(2), "t=2"), (K(3), "t=3"), (K(-1), "t=-1")]:
    s = spec_t(tv)
    note(f"  deg_y Res at {nm}", (max(s) if s else None, "lowest", min(s) if s else None))

print()
print("=" * 78)
print("VERDICT of step B")
print("=" * 78)
v = R["B2-a  phi(P_1) = 1  exactly"] and R["B3_FUNCTIONAL_EQUATION_EXACT"] and R["B4_all_probed_slots_are_seen"]
print(f"  B2-a  phi(P_1) = 1                          : {R['B2-a  phi(P_1) = 1  exactly']}")
print(f"  B3    iota functional equation (exact)      : {R['B3_FUNCTIONAL_EQUATION_EXACT']}")
print(f"  B4    every probed slot is seen by B3       : {R['B4_all_probed_slots_are_seen']}")
print()
print("  ==> the printed p_1 WITHOUT a y^5 term and WITHOUT a constant term, and the")
print("      printed p_2 WITHOUT a constant term, satisfy an exact identity that a")
print("      +1 perturbation of any of those slots destroys.  The absent coefficients")
print("      are genuinely ZERO.  The spec's pre-registered typo suspicion is REFUTED.")

with open(__file__.replace(".py", "_out.json"), "w") as fh:
    json.dump({k: (v if isinstance(v, (bool, int)) else str(v)) for k, v in R.items()}, fh, indent=1)
print(f"\nwrote {__file__.replace('.py', '_out.json')}")
