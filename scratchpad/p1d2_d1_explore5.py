#!/usr/bin/env python3
"""Group law addition B1+B2 on E: Y^2+3*zeta3*X*Y+2*Y=X^3, check against Q0=(0,0)."""
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
a1, a2, a3, a4, a6 = 3*zeta3, 0, 2, 0, 0

def cs(e):
    return sp.simplify(sp.expand(sp.radsimp(e)))

X_B1 = -1 - I + sp.sqrt(3)*(1 - I)
Y_B1 = 2*I
X_B2 = -1 + I - sp.sqrt(3)*(1 + I)
Y_B2 = -2*I

def add(P1, P2):
    x1,y1 = P1; x2,y2 = P2
    if cs(x1-x2) == 0:
        # doubling or vertical line
        if cs(y1+y2+a1*x1+a3) == 0:
            return None  # point at infinity
        lam = cs((3*x1**2+2*a2*x1+a4-a1*y1)/(2*y1+a1*x1+a3))
    else:
        lam = cs((y2-y1)/(x2-x1))
    nu = cs(y1 - lam*x1)
    x3 = cs(lam**2 + a1*lam - a2 - x1 - x2)
    y3 = cs(-(lam+a1)*x3 - nu - a3)
    return (cs(x3), cs(y3))

def on_curve(P):
    x,y = P
    return cs(y**2 + a1*x*y + a3*y - x**3)

print("B1 on curve:", on_curve((X_B1,Y_B1)))
print("B2 on curve:", on_curve((X_B2,Y_B2)))

S = add((X_B1,Y_B1), (X_B2,Y_B2))
print("B1+B2 =", S)
if S is not None:
    print("on curve check:", on_curve(S))
    print("equals Q0=(0,0)? diff:", (cs(S[0]-0), cs(S[1]-0)))
