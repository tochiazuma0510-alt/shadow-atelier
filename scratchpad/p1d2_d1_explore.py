#!/usr/bin/env python3
"""Exploration script (scratchpad, not a deliverable) for [P1-D2 v2] step [D2-1] /
[D2-GAP-2]: derive B1,B2's (X,Y) coordinates in the target Weierstrass model
E: Y^2+3*zeta3*X*Y+2*Y = X^3, starting from their (s,y) coordinates in the OLD
model y^3-6*zeta12*s*y+4i*s^2+4s=0 (w9_E_model_v1.md), via the double-cover
construction of E_identification_and_cofinality_v1.md section 0.
"""
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I     # e^{2pi i /3}
zeta12 = sp.sqrt(3)/2 + I/2                     # e^{i pi/6} = e^{2pi i/12}

def simp(e):
    return sp.nsimplify(sp.simplify(sp.expand_complex(sp.simplify(e))))

# sanity: zeta3**3==1, zeta12**12==1
print("zeta3**3 - 1 =", sp.simplify(zeta3**3 - 1))
print("zeta12**12 - 1 =", sp.simplify(zeta12**12 - 1))
print("zeta12**3 - I =", sp.simplify(zeta12**3 - I))  # should be 0 (used in derivation)

# ---- Step (a): B1,B2 in OLD (s,y) coords ----
# cubic at s=1: y^3 - 6*zeta12*y + 4i + 4 = 0 ; double root r_d with r_d**2 = 2*zeta12
# simple root (sum of 3 roots = 0, since no y^2 term): y_simple = -2*r_d
r_d1 = (1+I)/zeta12   # = sqrt(2*zeta12) branch consistent with derivation above
print("r_d1**2 - 2*zeta12 =", sp.simplify(r_d1**2 - 2*zeta12))
y_B1 = sp.simplify(-2*r_d1)
# verify y_B1 solves the s=1 cubic
resid1 = sp.simplify(y_B1**3 - 6*zeta12*y_B1 + 4*I + 4)
print("s=1 cubic residual at y_B1:", resid1)

r_d2 = (1-I)/zeta12   # sqrt(-2*zeta12) branch
print("r_d2**2 + 2*zeta12 =", sp.simplify(r_d2**2 + 2*zeta12))
y_B2 = sp.simplify(-2*r_d2)
resid2 = sp.simplify(y_B2**3 + 6*zeta12*y_B2 + 4*I - 4)
print("s=-1 cubic residual at y_B2:", resid2)

print("y_B1 =", y_B1, " simplified:", sp.nsimplify(sp.radsimp(y_B1)))
print("y_B2 =", y_B2, " simplified:", sp.nsimplify(sp.radsimp(y_B2)))

# double-check B1,B2 solve the ORIGINAL 2-variable curve F(s,y)=0
def F(s,y):
    return y**3 - 6*zeta12*s*y + 4*I*s**2 + 4*s

print("F(1,y_B1) =", sp.simplify(F(1,y_B1)))
print("F(-1,y_B2) =", sp.simplify(F(-1,y_B2)))
