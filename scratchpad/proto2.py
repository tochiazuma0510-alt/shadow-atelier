import sympy as sp
x, t = sp.symbols('x t')

a_coeffs = ["192/1","352/1","252/1","88/1","15/1","1/1"]
p_coeffs = ["44/5","6/1","1/1"]
f6_coeffs = ["59504/125","27408/25","25628/25","2484/5","657/5","18/1","1/1"]

def poly(coeffs, var=x):
    return sum(sp.Rational(c)*var**i for i,c in enumerate(coeffs))

a = poly(a_coeffs); p = poly(p_coeffs); f6 = poly(f6_coeffs)
C = sp.nsimplify(sp.expand(a**2 - f6*p**2))
print("C =", C)
ap = sp.diff(a, x)
d = sp.gcd(a, ap)
d = sp.Poly(sp.expand(d), x).monic()
print("d =", d.as_expr(), "deg", d.degree())
roots = d.all_roots()
print("roots:", roots)

s = sp.sqrt(-C)
print("s =", s, "s^2=-C check:", sp.simplify(s**2 + C))

pts = []
for r in roots:
    pr = p.subs(x, r)
    pr = sp.simplify(pr)
    y_s = sp.simplify(s / pr)
    y_ms = sp.simplify(-s / pr)
    pts.append((r, y_s, y_ms))
    print("root", r, "p(root)=", pr, "y(+s)=", y_s, "y(-s)=", y_ms)

# sanity: check these points lie on curve y^2=f6(x) and satisfy a+py=v
for (r,y_s,y_ms) in pts:
    lhs = sp.simplify(y_s**2 - f6.subs(x,r))
    print("curve check (should be 0):", lhs)
    mu_val = sp.simplify(a.subs(x,r) + p.subs(x,r)*y_s)
    print("mu value (should = s =", s, "):", mu_val)

# infinity analysis
a5 = a_coeffs[-1]; p2 = p_coeffs[-1]
print("a5,p2:", a5, p2)

# g(t) = t^6 f6(1/t) = reverse coeffs of f6
f6_rev = list(reversed([sp.Rational(c) for c in f6_coeffs]))
g = sum(c*t**i for i,c in enumerate(f6_rev))
print("g(t) =", g, "g(0)=", g.subs(t,0))

N = 16
Yplus = sp.series(sp.sqrt(g), t, 0, N).removeO()
print("Yplus series:", Yplus)

A_rev = list(reversed([sp.Rational(c) for c in a_coeffs]))
A = sum(c*t**i for i,c in enumerate(A_rev))
P_rev = list(reversed([sp.Rational(c) for c in p_coeffs]))
P = sum(c*t**i for i,c in enumerate(P_rev))
print("A(t)=",A,"P(t)=",P)

Mplus = sp.expand(A + P*Yplus)
Mminus = sp.expand(A - P*Yplus)

def leading_order(expr, N):
    poly_e = sp.Poly(sp.series(expr, t, 0, N).removeO(), t)
    for k in range(N):
        c = poly_e.coeff_monomial(t**k) if k>0 else poly_e.coeff_monomial(1)
        if c != 0:
            return k, c
    return None, None

jp, cp = leading_order(Mplus, N)
jm, cm = leading_order(Mminus, N)
print("plus branch: leading order j=",jp,"coeff=",cp, "-> local order of mu =", (jp-5) if jp is not None else None)
print("minus branch: leading order j=",jm,"coeff=",cm, "-> local order of mu =", (jm-5) if jm is not None else None)
