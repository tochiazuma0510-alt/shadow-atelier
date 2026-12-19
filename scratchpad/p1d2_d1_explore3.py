#!/usr/bin/env python3
import sympy as sp

I = sp.I
zeta3 = sp.Rational(-1,2) + sp.sqrt(3)/2*I

def cs(e):
    return sp.simplify(sp.expand(e))

A = -168 + 168*sp.sqrt(3)*I     # = 336*zeta3
B = sp.Integer(1664)

# short model S: (a1,a2,a3,a4,a6) = (0,0,0,A,B)
# target model T: (a1',a2',a3',a4',a6') = (3*zeta3, 0, 2, 0, 0)
u,r,s,t = sp.symbols('u r s t')

a1,a2,a3,a4,a6 = 0,0,0,A,B
a1p,a2p,a3p,a4p,a6p = 3*zeta3,0,2,0,0

eq1 = sp.Eq(u*a1p, a1+2*s)
eq2 = sp.Eq(u**2*a2p, a2 - s*a1 + 3*r - s**2)
eq3 = sp.Eq(u**3*a3p, a3 + r*a1 + 2*t)
eq4 = sp.Eq(u**4*a4p, a4 - s*a3 + 2*r*a2 - (t+r*s)*a1 + 3*r**2 - 2*s*t)
eq6 = sp.Eq(u**6*a6p, a6 + r*a4 + r**2*a2 + r**3 - t*a3 - t**2 - r*t*a1)

# from eq1: s = u*a1p/2  (since a1=0)
s_sol = cs(u*a1p/2)
# from eq2 (a1=a2=0, a2p=0): 0 = 3r - s^2 => r = s^2/3
r_sol = cs(s_sol**2/3)
# from eq3 (a1=0, a3p=2): u^3*2 = 2t => t = u^3
t_sol = u**3

print("s_sol =", s_sol)
print("r_sol =", r_sol)
print("t_sol =", t_sol)

eq4_sub = eq4.subs({s:s_sol, r:r_sol, t:t_sol})
eq4_sub = sp.Eq(cs(eq4_sub.lhs - eq4_sub.rhs), 0)
print("eq4 residual (should determine u):", sp.expand(eq4_sub.lhs))

sol_u4 = sp.solve(sp.Eq(eq4_sub.lhs,0), u**4)
print("u^4 candidates via direct solve for u:", sp.solve(sp.Eq(eq4_sub.lhs,0), u))

# try u^2 = -16 i.e. u = 4*I
for u_val in [4*I, -4*I]:
    s_v = cs(s_sol.subs(u,u_val))
    r_v = cs(r_sol.subs(u,u_val))
    t_v = cs(t_sol.subs(u,u_val))
    eq4_check = cs(eq4.lhs.subs(u,u_val) - eq4.rhs.subs({u:u_val,s:s_v,r:r_v,t:t_v}))
    eq6_check = cs(eq6.lhs.subs(u,u_val) - eq6.rhs.subs({u:u_val,s:s_v,r:r_v,t:t_v}))
    print(f"u={u_val}: s={s_v} r={r_v} t={t_v} eq4_check={eq4_check} eq6_check={eq6_check}")
