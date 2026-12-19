#!/usr/bin/env python3
"""Extra independent sanity check (not part of the deliverable script):
directly build disc(R) = A0(R)^2*(-4*A0(R)-27*beta^2) for P1 and confirm it
vanishes at B1,B2 but is nonzero at a random generic point on E."""
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
I = sp.I
zeta3 = sp.Rational(-1,2)+sp.sqrt(3)/2*I
a1 = mp.mpc(str(sp.re(sp.N(3*zeta3,60))), str(sp.im(sp.N(3*zeta3,60))))
a3 = mp.mpc(2)

def neg(P):
    x,y=P
    return (x, -y-a1*x-a3)

def add(P1,P2):
    x1,y1=P1; x2,y2=P2
    if abs(x1-x2) < mp.mpf(10)**(-40):
        if abs(y1+y2+a1*x1+a3) < mp.mpf(10)**(-40):
            return None
        lam=(3*x1**2-a1*y1)/(2*y1+a1*x1+a3)
    else:
        lam=(y2-y1)/(x2-x1)
    nu=y1-lam*x1
    x3=lam**2+a1*lam-x1-x2
    y3=-(lam+a1)*x3-nu-a3
    return (x3,y3)

def on_curve(P):
    x,y=P
    return y**2+a1*x*y+a3*y-x**3

def A0_of(R,P):
    RmP = add(R, neg(P))
    return RmP[0]-P[0]

P1 = (mp.mpc(0), mp.mpc(-2))

# B1,B2 (from prior run, exact-derived, 30-digit printed) -- reconstruct via sympy quickly
zeta12 = sp.sqrt(3)/2+I/2
def cs(e): return sp.simplify(sp.expand(e))
y_B1=cs(-2*(1+I)/zeta12); y_B2=cs(-2*(1-I)/zeta12)
def w_of(s,yv): return cs(8*I*s+(4-6*zeta12*yv))
w_B1=w_of(1,y_B1); w_B2=w_of(-1,y_B2)
a_cov,b_cov,c_cov,d_cov=-16*I,36*zeta12**2,-48*zeta12,16
X1_B1,W_B1=cs(a_cov*y_B1),cs(a_cov*w_B1)
X1_B2,W_B2=cs(a_cov*y_B2),cs(a_cov*w_B2)
X1d_B1=cs(X1_B1+b_cov/3); X1d_B2=cs(X1_B2+b_cov/3)
u_val=4*I
s_val=cs(u_val*(3*zeta3)/2); r_val=cs(s_val**2/3); t_val=cs(u_val**3)
u2,u3=cs(u_val**2),cs(u_val**3)
def to_target(X_S,Y_S):
    X_T=cs((X_S-r_val)/u2)
    Y_T=cs((Y_S-u2*s_val*X_T-t_val)/u3)
    return X_T,Y_T
X_B1_sym,Y_B1_sym=to_target(X1d_B1,W_B1)
X_B2_sym,Y_B2_sym=to_target(X1d_B2,W_B2)
def to_mp(e):
    n=sp.N(e,60)
    return mp.mpc(str(sp.re(n)),str(sp.im(n)))
B1=(to_mp(X_B1_sym),to_mp(Y_B1_sym))
B2=(to_mp(X_B2_sym),to_mp(Y_B2_sym))

c_val = (A0_of(B1,P1)+A0_of(B2,P1))/2
beta_sq = -4*c_val/27

def disc(R):
    a0 = A0_of(R,P1)
    return a0**2*(-4*a0-27*beta_sq)

print("disc(B1) =", disc(B1))
print("disc(B2) =", disc(B2))
print("disc(Q0) =", disc((mp.mpc(0),mp.mpc(0))))

# generic random point on E (pick x, solve y via Newton from a guess)
xg = mp.mpc('3.7','1.3')
def curve_y(xv, guess):
    yv=guess
    for _ in range(60):
        f = yv**2+a1*xv*yv+a3*yv-xv**3
        fp = 2*yv+a1*xv+a3
        yv = yv-f/fp
    return yv
yg = curve_y(xg, mp.mpc(1,1))
Rgen = (xg,yg)
print("on_curve residual at generic R:", abs(on_curve(Rgen)))
print("disc(generic R) =", disc(Rgen))
