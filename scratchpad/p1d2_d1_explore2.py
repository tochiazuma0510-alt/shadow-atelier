#!/usr/bin/env python3
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I
zeta12 = sp.sqrt(3)/2 + I/2

def cs(e):
    return sp.simplify(sp.expand(e))

y_B1 = -sp.sqrt(3) - 1 + I*(1 - sp.sqrt(3))
y_B2 = -sp.sqrt(3) + 1 + I*(1 + sp.sqrt(3))

# ---- Step (b): map (s,y) -> (y,w) double cover of P^1_y, per
# E_identification_and_cofinality_v1.md section 0:
#   4i*s^2 + (4-6*zeta12*y)*s + y^3 = 0   (quadratic in s)
#   w^2 = (4-6*zeta12*y)^2 - 16*i*y^3     (discriminant)
#   w := 8*i*s + (4-6*zeta12*y)           (branch consistent with quadratic formula)
def w_of(s, y):
    return cs(8*I*s + (4 - 6*zeta12*y))

w_B1 = w_of(1, y_B1)
w_B2 = w_of(-1, y_B2)
print("w_B1 =", w_B1)
print("w_B2 =", w_B2)

def RHS(y):
    return cs((4-6*zeta12*y)**2 - 16*I*y**3)

print("check w_B1^2 - RHS(y_B1) =", cs(w_B1**2 - RHS(y_B1)))
print("check w_B2^2 - RHS(y_B2) =", cs(w_B2**2 - RHS(y_B2)))

# ---- Step (c): cubic w^2 = a*y^3+b*y^2+c*y+d, a=-16i, b=36*zeta12^2, c=-48*zeta12, d=16
a = -16*I
b = 36*zeta12**2
c = -48*zeta12
d = 16
y, w = sp.symbols('y w')
lhs = w**2
rhs = a*y**3+b*y**2+c*y+d
print("cubic check (should be 0 as function of y,w on curve; just confirming coeffs):",
      cs(RHS(y) - rhs))

# X1 = a*y, W = a*w  =>  W^2 = X1^3 + b*X1^2 + a*c*X1 + a^2*d
X1, W = sp.symbols('X1 W')
# verify algebraically
check = cs((a*w)**2 - ( (a*y)**3 + b*(a*y)**2 + a*c*(a*y) + a**2*d ) - a**2*(w**2 - rhs))
print("scaling identity check (should be 0):", sp.expand(check))

X1_B1 = cs(a*y_B1); W_B1 = cs(a*w_B1)
X1_B2 = cs(a*y_B2); W_B2 = cs(a*w_B2)
print("X1_B1 =", X1_B1, " W_B1 =", W_B1)
print("X1_B2 =", X1_B2, " W_B2 =", W_B2)

# depress: X1 = X1d - b/3  =>  W^2 = X1d^3 + A*X1d + B_
X1d = sp.symbols('X1d')
poly = sp.expand( (X1d - b/3)**3 + b*(X1d-b/3)**2 + a*c*(X1d-b/3) + a**2*d )
poly = sp.expand(poly)
print("depressed poly in X1d:", poly)
coeffs = sp.Poly(poly, X1d).all_coeffs()
print("coeffs (deg3..0):", [cs(x) for x in coeffs])
A_coef = cs(coeffs[2])  # coeff of X1d^1  (all_coeffs order: [deg3,deg2,deg1,deg0])
B_coef = cs(coeffs[3])  # constant
print("A =", A_coef, " simplified:", sp.nsimplify(A_coef))
print("B =", B_coef, " simplified:", sp.nsimplify(B_coef))

X1d_B1 = cs(X1_B1 + b/3)
X1d_B2 = cs(X1_B2 + b/3)
print("X1d_B1 =", X1d_B1)
print("X1d_B2 =", X1d_B2)
# verify on short Weierstrass curve
print("check W_B1^2 - (X1d_B1^3+A*X1d_B1+B) =", cs(W_B1**2 - (X1d_B1**3 + A_coef*X1d_B1 + B_coef)))
print("check W_B2^2 - (X1d_B2^3+A*X1d_B2+B) =", cs(W_B2**2 - (X1d_B2**3 + A_coef*X1d_B2 + B_coef)))
