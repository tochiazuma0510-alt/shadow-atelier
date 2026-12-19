#!/usr/bin/env python3
"""[D2-2] faster approach: derive y = x^3/2 - a1*x - 2 (from y3=0 condition combined
with the doubling formula, algebraically simplified by hand -- see chat derivation),
then substitute into the curve equation to get a single polynomial in x."""
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
a1, a3 = 3*zeta3, sp.Integer(2)

x = sp.symbols('x')
y_expr = x**3/2 - a1*x - a3   # from a3*(y+a1*x+a3) = x^3

curve_lhs = y_expr**2 + a1*x*y_expr + a3*y_expr
curve_rhs = x**3
poly = sp.expand(curve_lhs - curve_rhs)
poly = sp.simplify(poly)
print("poly in x (degree?):", sp.degree(poly, x))
poly_collected = sp.Poly(poly, x)
print("poly coeffs:", [sp.nsimplify(sp.radsimp(c)) for c in poly_collected.all_coeffs()])

roots = sp.solve(sp.Eq(poly,0), x)
print("num roots:", len(roots))
for r in roots:
    rs = sp.simplify(r)
    print("x =", rs)
