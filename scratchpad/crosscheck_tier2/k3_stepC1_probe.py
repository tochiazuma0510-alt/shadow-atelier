import sympy as sp

w, a, b = sp.symbols("w a b")
g_syms = sp.symbols("g0 g1 g2 g3 g4 g5 g6 g7")
g = w**8 + sum(g_syms[i] * w**i for i in range(8))

target = sp.expand((w - a) * (w - b) * g**2)
target_poly = sp.Poly(target, w)
print("target degree:", target_poly.degree())

# boundary from (w^6+1)^3 = w^18+3w^12+3w^6+1
boundary = {18: 1, 12: 3, 6: 3, 0: 1}

# solve degrees 17..12 sequentially for g7..g2 (attempt)
subs = {}
order = [g_syms[7], g_syms[6], g_syms[5], g_syms[4], g_syms[3], g_syms[2]]
for i, deg in enumerate(range(17, 11, -1)):
    coeff = target_poly.nth(deg)
    coeff_sub = coeff.subs(subs)
    rhs = boundary.get(deg, 0)
    eq = sp.Eq(coeff_sub, rhs)
    var = order[i]
    sol = sp.solve(eq, var)
    print(f"deg={deg}: solving for {var}: found {len(sol)} solution(s)")
    if len(sol) != 1:
        print("  DEGENERATE or multiple solutions:", sol)
        break
    subs[var] = sp.simplify(sol[0])

print()
print("subs found for:", list(subs.keys()))
print("remaining free unknowns: a, b, g1, g0")
print("dimension of (a,b,g) system =", 10 - len(subs))
