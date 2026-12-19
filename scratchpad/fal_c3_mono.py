#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""falsifier 3rd forpost -- the only floating-point step of ben2, re-done two ways.

M1  ANALYTIC monodromy of the Chebyshev cover via x = (z + 1/z)/2 (NO root tracking,
    NO floating point in the argument -- only in the confirmation).
M2  independent numerical tracking through the z-parametrisation (different from the
    cert's numpy.roots + nearest-neighbour matching).
M3  the "is a sign ever chosen by the census?" question, machine-answered.
"""
import cmath, math, json, os, itertools
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
def P(*a): print(*a)
Z9 = cmath.exp(2j * cmath.pi / 9)

P("M1  ANALYTIC argument (exact, no numerics):")
P("    T_9((z+1/z)/2) = (z^9 + 1/z^9)/2.  Put u = z^9.  Then T_9 = w  <=>  u + 1/u = 2w,")
P("    i.e. u = w +- sqrt(w^2-1), and the 9 sheets are z_j = zeta_9^j u^{1/9}, with")
P("    x_j = (z_j + 1/z_j)/2 invariant under z -> 1/z.")
P("    mu1: phi = 2/(1+T_9), so w(t) = 2/t - 1.")
P("    * t -> 0 :  w ~ 2/t , u ~ 4/t , so s_j = 1/x_j ~ 2 (t/4)^{1/9} zeta_9^{-j}.")
P("      Lemma BR says s_j = zeta_9^j c^{-1/9} t^{1/9}; c^{-1/9} = 128^{1/9} = 2^{7/9}")
P("      and 2*4^{-1/9} = 2^{1-2/9} = 2^{7/9}  -- MATCH, with j_BR = -j_param.")
P("      2*4^(-1/9) =", 2 * 4 ** (-1 / 9), "   128^(1/9) =", 128 ** (1 / 9))
P("    * gamma_0 (t -> t e^{2 pi i}) : u ~ 4/t picks up e^{-2 pi i}, u^{1/9} -> zeta_9^-1 u^{1/9},")
P("      z_j -> z_{j-1}; in BR labels j_BR -> j_BR + 1.  => m(gamma_0) = SH  (a THEOREM).")
P("    * gamma_1 (loop around t=1) : w -> 1 and u -> 1 is exactly the branch point of")
P("      u = w + sqrt(w^2-1); the monodromy is u -> 1/u, and since the loop stays in a")
P("      neighbourhood of u=1 where the 9th root is single valued and ~1, u^{1/9} -> u^{-1/9}")
P("      with NO extra zeta_9.  Hence x_j = (zeta^j u^{1/9} + zeta^-j u^{-1/9})/2 -> x_{-j}.")
P("      => m(gamma_1) = INV  EXACTLY.  c = 0 in 'j -> c - j'.  No floating point used.")
P("    * the fixed point of m(gamma_1) is j=0, and along real t in (0,1) x_0 is real and")
P("      -> 1 as t -> 1 : x=1 is precisely the SIMPLE root of T_9 - 1.  Consistent.")

P("")
P("M2  numerical confirmation through the SAME parametrisation (independent of the")
P("    cert's numpy.roots tracker):")
def u_of_w(w, prev=None):
    a = w + cmath.sqrt(w * w - 1)
    b = w - cmath.sqrt(w * w - 1)
    if prev is None:
        return a if abs(a) >= abs(b) else b
    return a if abs(a - prev) <= abs(b - prev) else b
def track(path, mu=1, n=4000):
    """continue u(t) and u^{1/9} along the path; return the final u^{1/9}/u0^{1/9} ratio
    and the induced label permutation."""
    ts = []
    for k in range(len(path) - 1):
        for i in range(n):
            ts.append(path[k] + (path[k + 1] - path[k]) * i / n)
    ts.append(path[-1])
    w = lambda t: (2.0 / t - 1.0) if mu == 1 else (1.0 - 2.0 / t)
    u = u_of_w(w(ts[0]))
    r9 = u ** (1 / 9)                      # principal branch at the start
    for t in ts[1:]:
        un = u_of_w(w(t), u)
        # continue the 9th root: pick the 9th root of un closest to the previous one
        cands = [abs(un) ** (1 / 9) * cmath.exp(1j * (cmath.phase(un) + 2 * cmath.pi * k) / 9)
                 for k in range(9)]
        r9 = min(cands, key=lambda c: abs(c - r9))
        u = un
    return u, r9
t0 = 0.2
u0, r0 = track([t0])
# gamma_0 : t0 -> 0.05, circle ccw, back
g0 = [t0, 0.05] + [0.05 * cmath.exp(2j * cmath.pi * i / 400) for i in range(1, 401)] + [t0]
u1, r1 = track(g0)
rot0 = r1 / r0
k0 = round(cmath.phase(rot0) / (2 * cmath.pi / 9)) % 9
P("    gamma_0 : u^{1/9} multiplied by zeta_9^%d  (|ratio|-1 = %.2e)"
  % (k0, abs(abs(rot0) - 1)))
P("    => z_j -> z_{j+%d}, i.e. in BR labels m(gamma_0) = SH^%d" % (k0, (-k0) % 9))
# gamma_1 : t0 -> 0.9, circle around 1 of radius 0.1, back
g1 = [t0, 0.9] + [1 + 0.1 * cmath.exp(1j * (cmath.pi + 2 * cmath.pi * i / 400))
                  for i in range(1, 401)] + [0.9, t0]
u2, r2 = track(g1)
P("    gamma_1 : u -> %s (u0 = %s) ; u*u0 = %s  => u -> 1/u :" %
  ("%.6f%+.6fj" % (u2.real, u2.imag), "%.6f%+.6fj" % (u0.real, u0.imag),
   "%.9f%+.9fj" % ((u2 * u0).real, (u2 * u0).imag)), abs(u2 * u0 - 1) < 1e-6)
P("    gamma_1 : u^{1/9} -> %s ; (r2*r0) = %s => r2 = 1/r0 (no extra zeta_9) :"
  % ("%.6f%+.6fj" % (r2.real, r2.imag), "%.9f%+.9fj" % ((r2 * r0).real, (r2 * r0).imag)),
  abs(r2 * r0 - 1) < 1e-6)
xj0 = [(Z9 ** j * r0 + Z9 ** (-j) / r0) / 2 for j in range(9)]
xj1 = [(Z9 ** j * r2 + Z9 ** (-j) / r2) / 2 for j in range(9)]
perm = [min(range(9), key=lambda k: abs(xj1[j] - xj0[k])) for j in range(9)]
P("    induced permutation of the 9 sheets by gamma_1 :", [x for x in perm],
  "  == INV (j -> -j) :", perm == [(-j) % 9 for j in range(9)])
P("    complex conjugation on the fibre at real t: x_j real-conjugates to x_{-j} since")
P("    r0 is real (>0) and conj(zeta^j) = zeta^-j  =>  c.c. = INV  (BR-3, c_dih > 0).")
P("    r0 imaginary part = %.2e (real)" % abs(r0.imag))

P("")
P("M3  is a SIGN ever chosen by the census/roster anywhere?")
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
cx = {pw(XB, a) for a in range(9)}; cy = {pw(YB, a) for a in range(9)}
P("    <Xbar> cap <Ybar> = identity only :", cx & cy == {tuple(range(9))})
P("    => the coset Xbar^{e} <Ybar> contains Xbar^a Ybar^-a for exactly a = e,")
P("       and NEVER for a = -e (e != 0).  The census is never offered a +/- choice.")
SH = tuple((j + 1) % 9 for j in range(9)); INVL = tuple((-j) % 9 for j in range(9))
YD = mul(INVL, SH)
D9 = {mul(pw(SH, a), (INVL if e else tuple(range(9)))): (a, e)
      for a in range(9) for e in range(2)}
cen = [g for g in D9 if mul(mul(inv(g), YD), g) == YD]
P("    C_{D9}(Ybar_dih) =", sorted(D9[g] for g in cen),
  " => the coset r^{e} C contains r^{e} and r^{e+8}s, NEVER r^{-e} (e != 0):",
  all(D9[mul(pw(SH, e), g)][0] != (-e) % 9 or e == 0 for e in range(1, 9) for g in cen
      if D9[mul(pw(SH, e), g)][1] == 0))
P("    Psi' (k -> -k) maps rotations to rotations, so 'the component is a rotation'")
P("    is invariant under the roster-swapping involution and carries NO orientation.")
json.dump({"gamma0_zeta_power": k0, "gamma1_is_INV": perm == [(-j) % 9 for j in range(9)],
           "u_inverts": bool(abs(u2 * u0 - 1) < 1e-6),
           "r9_inverts_no_extra_zeta": bool(abs(r2 * r0 - 1) < 1e-6),
           "X_cap_Y_trivial": bool(cx & cy == {tuple(range(9))})},
          open(os.path.join(ROOT, "scratchpad", "fal_c3_mono_out.json"), "w"), indent=1)
P("\nwrote fal_c3_mono_out.json")
