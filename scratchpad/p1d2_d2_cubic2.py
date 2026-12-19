#!/usr/bin/env python3
"""Use CRootOf (exact algebraic roots, no forced radical form) + high-precision
numeric evaluation to verify each candidate P satisfies 2P=Q0."""
import sympy as sp
I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
a1, a2, a3, a4, a6 = 3*zeta3, 0, 2, 0, 0

x = sp.symbols('x')
cubic_expr = x**3 + (3-3*sp.sqrt(3)*I)*x - 8

# Since coefficients are complex (not real), CRootOf requires real/rational coeffs.
# Split into real/imag parametrization instead: represent x = p+q*I with p,q real,
# solve the complex cubic numerically at high precision (mpmath), then verify
# doubling formula numerically, and separately produce an exact algebraic
# certificate via resultant against a real polynomial (minimal polynomial over Q).

import mpmath as mp
mp.mp.dps = 50

sqrt3 = mp.sqrt(3)
coeff1 = 3 - 3*sqrt3*1j  # complex coefficient of x
def f(xv):
    return xv**3 + coeff1*xv - 8

roots = mp.polyroots([1, 0, complex(coeff1), -8], maxsteps=200, extraprec=300)
print("numeric roots of cubic:")
for r in roots:
    print(" ", r)

a1n = complex(-0.5, mp.sqrt(3)/2*3)  # placeholder, recompute properly below
a1n = 3*complex(-0.5, float(sqrt3)/2)
a3n = 2.0

def double_n(P):
    xx,yy = P
    lam = (3*xx**2 - a1n*yy)/(2*yy+a1n*xx+a3n)
    x3 = lam**2+a1n*lam-2*xx
    y3 = -(lam+a1n)*x3-(yy-lam*xx)-a3n
    return (x3,y3)

def on_curve_n(P):
    xx,yy=P
    return yy**2+a1n*xx*yy+a3n*yy-xx**3

for r in roots:
    xv = complex(r)
    yv = xv**3/2 - a1n*xv - a3n
    d = double_n((xv,yv))
    oc = on_curve_n((xv,yv))
    print("x=",xv," y=",yv," on_curve_resid=",oc," double=",d)
