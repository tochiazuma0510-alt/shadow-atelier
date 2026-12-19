#!/usr/bin/env python3
import sympy as sp
I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
a1, a2, a3, a4, a6 = 3*zeta3, 0, 2, 0, 0

def cs(e):
    return sp.simplify(sp.expand(e))

x = sp.symbols('x')
cubic = x**3 + (3-3*sp.sqrt(3)*I)*x - 8
roots = sp.solve(sp.Eq(cubic,0), x)
print("num cubic roots:", len(roots))
for r in roots:
    print("x =", sp.simplify(r), " radsimp:", sp.nsimplify(sp.radsimp(r)))

def double(P):
    xx,yy = P
    lam = cs((3*xx**2+2*a2*xx+a4-a1*yy)/(2*yy+a1*xx+a3))
    x3 = cs(lam**2+a1*lam-a2-2*xx)
    y3 = cs(-(lam+a1)*x3-(yy-lam*xx)-a3)
    return (x3,y3)

def on_curve(P):
    xx,yy=P
    return cs(yy**2+a1*xx*yy+a3*yy-xx**3)

for r in roots:
    xv = sp.simplify(r)
    yv = cs(xv**3/2 - a1*xv - a3)
    print("---")
    print("x=",xv," y=",yv)
    print("on_curve:", on_curve((xv,yv)))
    print("double:", double((xv,yv)))
