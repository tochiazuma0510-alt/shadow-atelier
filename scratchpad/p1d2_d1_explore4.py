#!/usr/bin/env python3
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I

def cs(e):
    return sp.simplify(sp.expand(e))

X1d_B1 = 22 + 16*I + sp.sqrt(3)*(-16 + 22*I)
W_B1   = 320 - 256*I
X1d_B2 = 22 - 16*I + sp.sqrt(3)*(16 + 22*I)
W_B2   = -320 - 256*I

u = 4*I
u2 = cs(u**2); u3 = cs(u**3)
s = -3*sp.sqrt(3) - 3*I
r = 6 + 6*sp.sqrt(3)*I
t = -64*I

def to_target(X_S, Y_S):
    X_T = cs((X_S - r)/u2)
    Y_T = cs((Y_S - u2*s*X_T - t)/u3)
    return X_T, Y_T

X_B1, Y_B1 = to_target(X1d_B1, W_B1)
X_B2, Y_B2 = to_target(X1d_B2, W_B2)
print("B1 = (", X_B1, ",", Y_B1, ")")
print("B2 = (", X_B2, ",", Y_B2, ")")

# verify on target curve: Y^2+3*zeta3*X*Y+2*Y - X^3 == 0
def target_resid(X,Y):
    return cs(Y**2 + 3*zeta3*X*Y + 2*Y - X**3)

print("target curve residual at B1:", target_resid(X_B1, Y_B1))
print("target curve residual at B2:", target_resid(X_B2, Y_B2))
