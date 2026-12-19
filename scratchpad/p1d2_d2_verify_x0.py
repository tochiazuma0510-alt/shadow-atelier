#!/usr/bin/env python3
import sympy as sp
I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
a1, a2, a3, a4, a6 = 3*zeta3, 0, 2, 0, 0

def cs(e):
    return sp.simplify(sp.expand(e))

def double(P):
    x,y = P
    lam = cs((3*x**2+2*a2*x+a4-a1*y)/(2*y+a1*x+a3))
    x3 = cs(lam**2+a1*lam-a2-2*x)
    y3 = cs(-(lam+a1)*x3-(y-lam*x)-a3)
    return (x3,y3)

print("double((0,-2)) =", double((sp.Integer(0), sp.Integer(-2))))
print("double((0,0))  =", double((sp.Integer(0), sp.Integer(0))))
