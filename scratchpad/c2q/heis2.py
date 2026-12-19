# -*- coding: utf-8 -*-
"""class-2 free nilpotent quotient F2/gamma3 = Heisenberg over Z.
coords (a,b,k) <-> x^a y^b c^k, c = [x,y] = x y x^-1 y^-1 (paper convention, words read L-to-R).
product: (a,b,k)*(a',b',k') = (a+a', b+b', k+k' - a'*b)
"""
import sympy as sp

a, b, k, m = sp.symbols('a b k m', integer=True)
E = lambda t: sp.expand(t)

def mul(u, v):
    return (E(u[0]+v[0]), E(u[1]+v[1]), E(u[2]+v[2]-v[0]*u[1]))

def inv(u):
    return (E(-u[0]), E(-u[1]), E(-u[2]-u[0]*u[1]))

def prod(*us):
    r = (sp.Integer(0), sp.Integer(0), sp.Integer(0))
    for u in us:
        r = mul(r, u)
    return r

def power(u, n):
    return (E(n*u[0]), E(n*u[1]), E(n*u[2] - sp.Rational(1,2)*n*(n-1)*u[0]*u[1]))

X = (sp.Integer(1), sp.Integer(0), sp.Integer(0))
Y = (sp.Integer(0), sp.Integer(1), sp.Integer(0))
C = (sp.Integer(0), sp.Integer(0), sp.Integer(1))

def comm(u, v):                      # paper [u,v] = u v u^-1 v^-1
    return prod(u, v, inv(u), inv(v))

# ---- sanity ----
assert mul(X, inv(X)) == (0, 0, 0) and mul(Y, inv(Y)) == (0, 0, 0)
assert comm(X, Y) == (0, 0, 1), comm(X, Y)
assert comm(Y, X) == (0, 0, -1), comm(Y, X)
for n in range(-4, 6):
    u = (sp.Integer(3), sp.Integer(-2), sp.Integer(5))
    r = (sp.Integer(0),)*3
    for _ in range(abs(n)):
        r = mul(r, u if n > 0 else inv(u))
    assert r == power(u, n), (n, r, power(u, n))
print("sanity: inverse / commutator / power-closed-form  OK")

Z = inv(mul(X, Y))
print("z = (xy)^-1 =", Z, "(expect (-1,-1,-1))")
assert Z == (-1, -1, -1)

def subst(u, ix, iy):
    """apply the endomorphism x->ix, y->iy to the normal form (a,b,k)."""
    A, B, K = u
    return prod(power(ix, A), power(iy, B), power(comm(ix, iy), K))

tau    = lambda u: subst(u, Y, Z)     # x->y, y->z
theta  = lambda u: subst(u, Y, X)     # x<->y

assert tau(X) == Y and tau(Y) == Z and tau(Z) == X and tau(C) == C
assert theta(C) == (0, 0, -1)
gen = (a, b, k)
assert tau(tau(tau(gen))) == gen, tau(tau(tau(gen)))
assert theta(theta(gen)) == gen
print("tau/theta: tau^3=1, theta^2=1, tau(c)=c, theta(c)=c^-1  OK")

# ================= hexagon (3.11): tau^2(y^m f) * tau(y^m f) * (y^m f) =================
f = (a, b, k)
u = mul(power(Y, m), f)
W = prod(tau(tau(u)), tau(u), u)
print()
print("=== (3.11) LHS, general word f = x^a y^b c^k ===")
print("  ab(W) = (%s, %s)" % (sp.factor(W[0]), sp.factor(W[1])))
print("  kappa(W) = %s" % sp.factor(E(W[2])))
W0 = [E(t.subs({a: 0, b: 0})) for t in W]
print("  restricted to f in gamma2 (a=b=0):  kappa(W) = %s" % sp.factor(W0[2]))

# ================= hexagon (3.10): f * theta(f) =================
V = mul(f, theta(f))
print()
print("=== (3.10) LHS f*theta(f) ===")
print("  ab = (%s, %s)   kappa = %s" % (V[0], V[1], sp.factor(E(V[2]))))
print("  restricted to a=b=0: %s" % [E(t.subs({a: 0, b: 0})) for t in V])

# ================= solve =================
c2 = sp.symbols('c2', integer=True)
rel = E(W0[2].subs(k, c2))
sol = sp.solve(sp.Eq(rel, 0), c2)[0]
print()
print("relation from (3.11):  %s = 0   <=>  c2 = %s,  i.e. 6*c2 = %s"
      % (sp.factor(rel), sp.factor(sol), sp.expand(6*sol)))
lam = 2*m + 1
print("lambda^2 - (24*c2+1) with that c2  =  %s   (0 means lambda^2 = 24 c2 + 1)"
      % sp.expand(lam**2 - (24*sol + 1)))

# ================= (3.11) with f only charming: f = g*n, ab(f)=(a,b) =================
print()
print("=== correction term when ab(f) != 0 (c not in N case is handled separately) ===")
full = sp.factor(E(W[2]))
diff = sp.factor(E(W[2] - W0[2].subs(k, k)))
print("  kappa(W) - kappa(W)|_{a=b=0} = %s" % diff)

# ================= structural identity x^m z^m y^m =================
P3 = prod(power(X, m), power(Z, m), power(Y, m))
print()
print("x^m z^m y^m = %s  (kappa = %s = binom(m,2)-m^2)" % (P3, sp.factor(E(P3[2]))))
assert E(P3[2] - (sp.Rational(1,2)*m*(m-1) - m**2)) == 0
print("OK: kappa = binom(m,2) - m^2")

# ================= z^n = 1 constraint  =================
n0 = sp.symbols('n0', integer=True, positive=True)
print()
print("z^{n0} in a class-2 group with x^{n0}=y^{n0}=1: c-exponent = %s"
      % sp.factor(E(power(Z, n0)[2])))
