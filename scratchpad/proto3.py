import sympy as sp
x = sp.symbols('x')
for coeffs in [(1,1,1), (-2,0,1), (3,5,7)]:
    p = sp.Poly(list(coeffs), x)  # highest degree first for Poly(list,...)
    print(p.as_expr(), "->", p.all_roots())
    for r in p.all_roots():
        print("  type:", type(r), "srepr:", sp.srepr(r))
