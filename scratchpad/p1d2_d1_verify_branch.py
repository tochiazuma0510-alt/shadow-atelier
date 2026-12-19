#!/usr/bin/env python3
"""Independent verification of which branch is the DOUBLE root at s=+-1,
by direct factoring/multiplicity check (not trusting the earlier hand-derivation
of which sign of sqrt(2*zeta12) is the double root)."""
import sympy as sp

I = sp.I
zeta12 = sp.sqrt(3)/2 + I/2

y = sp.symbols('y')

def cs(e):
    return sp.simplify(sp.expand(e))

# s=1 cubic
g1 = y**3 - 6*zeta12*y + 4*I + 4
g1p = sp.diff(g1, y)

roots1 = sp.solve(sp.Eq(g1, 0), y)
print("roots at s=1:", [sp.nsimplify(sp.radsimp(r)) for r in roots1])
for r in roots1:
    print("  root:", sp.simplify(r), " g1=",cs(g1.subs(y,r)), " g1'=", cs(g1p.subs(y,r)))

g2 = y**3 + 6*zeta12*y + 4*I - 4
g2p = sp.diff(g2, y)
roots2 = sp.solve(sp.Eq(g2, 0), y)
print("roots at s=-1:", [sp.nsimplify(sp.radsimp(r)) for r in roots2])
for r in roots2:
    print("  root:", sp.simplify(r), " g2=",cs(g2.subs(y,r)), " g2'=", cs(g2p.subs(y,r)))
