#!/usr/bin/env python3
"""[D2-2] explore: find the 4 points P with [2]P = Q0 = (0,0) on
E: Y^2+3*zeta3*X*Y+2*Y = X^3."""
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
a1, a2, a3, a4, a6 = 3*zeta3, 0, 2, 0, 0

x, y = sp.symbols('x y')
curve = sp.Eq(y**2 + a1*x*y + a3*y, x**3 + a2*x**2 + a4*x + a6)

lam = (3*x**2 + 2*a2*x + a4 - a1*y) / (2*y + a1*x + a3)
x3 = lam**2 + a1*lam - a2 - 2*x
y3 = -(lam + a1)*x3 - (y - lam*x) - a3

# system: curve holds, and doubling gives (0,0)
eqs = [sp.Eq(x3, 0), sp.Eq(y3, 0), curve]
sols = sp.solve(eqs, [x, y], dict=True)
print("num raw solutions:", len(sols))
for s in sols:
    print(s)
