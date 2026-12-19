import sympy as sp
x = sp.symbols('x')
a_coeffs = ["0","0","2","-2","-2","-1"]
p_coeffs = ["-2","-2","-1"]
f6_coeffs = ["4","-8","8","-4","0","0","1"]
def poly(coeffs):
    return sum(sp.Rational(c)*x**i for i,c in enumerate(coeffs))
a = poly(a_coeffs); p = poly(p_coeffs); f6 = poly(f6_coeffs)
print("a=",sp.expand(a))
print("p=",sp.expand(p))
print("f6=",sp.expand(f6))
C = sp.expand(a**2 - f6*p**2)
print("C(should be const)=", C)
ap = sp.diff(a,x)
d = sp.gcd(a,ap)
print("d=gcd(a,ap)=", d, "deg", sp.degree(d,x))
dp = sp.Poly(d, x)
roots = dp.all_roots()
print("roots of d:", roots)
for r in roots:
    print(type(r), r)
