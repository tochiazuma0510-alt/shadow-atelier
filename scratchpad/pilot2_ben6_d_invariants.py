"""PILOT-2 ben6 [G6'-e]: exact basis-free invariants of the quotient curves + MU-Q'.

Igusa-Clebsch invariants are computed from their CLASSICAL root-difference definitions,
evaluated EXACTLY (no floating point) via Newton power sums + the augmented-monomial
symmetric-function recursion.  Definitions used (a0 = leading coefficient of the sextic,
(ij) := alpha_i - alpha_j):

  I2  = a0^2  * sum over the 15 partitions of {1..6} into 3 pairs   of (12)^2(34)^2(56)^2
  I4  = a0^4  * sum over the 10 partitions into 2 triples           of prod of the 6 inner (ij)^2
  I6  = a0^6  * sum over the 60 (partition into 2 triples + bijection) of those 6 and the 3 cross (ij)^2
  I10 = a0^10 * prod_{i<j} (ij)^2          [ = discriminant of the sextic ]

Absolute (weight-0) invariants: i1 = I2^5/I10 , i2 = I2^3 I4/I10 , i3 = I2^2 I6/I10.
"""
import json, os, itertools
from fractions import Fraction as Fr
import sympy as sp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J5 = json.load(open(os.path.join(REPO, "search", "certs", "pilot2_ben5_L7_v1_20260829.json")))

# =============================================================== exact symmetric machinery
def newton_power_sums(e, n, kmax):
    """e[1..n] elementary symmetric values (Fractions); return p[1..kmax]."""
    # Newton:  k<=n :  p_k = sum_{i=1}^{k-1} (-1)^{i-1} e_i p_{k-i} + (-1)^{k-1} k e_k
    #           k> n :  p_k = sum_{i=1}^{n}   (-1)^{i-1} e_i p_{k-i}
    p = [Fr(0)]*(kmax+1)
    for k in range(1, kmax+1):
        s = Fr(0)
        for i in range(1, min(k-1, n)+1):
            s += Fr((-1)**(i-1))*e[i]*p[k-i]
        if k <= n:
            s += Fr((-1)**(k-1))*k*e[k]
        p[k] = s
    return p

class SymEval:
    """exact evaluation of symmetric polynomials in n roots, given the power sums."""
    def __init__(self, p, n):
        self.p = p; self.n = n; self.memo = {(): Fr(1)}
    def Mtilde(self, lam):
        """augmented monomial symmetric function: sum over ORDERED tuples of DISTINCT indices."""
        lam = tuple(sorted(lam, reverse=True))
        if len(lam) > self.n:
            return Fr(0)
        if lam in self.memo:
            return self.memo[lam]
        a = lam[-1]; rest = lam[:-1]
        val = self.p[a]*self.Mtilde(rest)
        for j in range(len(rest)):
            nl = list(rest); nl[j] += a
            val -= self.Mtilde(tuple(nl))
        self.memo[lam] = val
        return val
    def eval_dict(self, d):
        """d : {exponent-tuple(len n) : Fraction} of a SYMMETRIC polynomial."""
        seen = {}
        for exp, c in d.items():
            lam = tuple(sorted([x for x in exp if x > 0], reverse=True))
            seen.setdefault(lam, []).append((exp, c))
        tot = Fr(0)
        for lam, items in seen.items():
            cs = set(items[i][1] for i in range(len(items)))
            assert len(cs) == 1, f"not symmetric at {lam}: {cs}"
            c = items[0][1]
            aut = 1
            for v in set(lam):
                k = lam.count(v)
                for t in range(2, k+1):
                    aut *= t
            m_lam = self.Mtilde(lam)/aut
            tot += c*m_lam
        return tot

def pmul(d1, d2, n):
    r = {}
    for e1, c1 in d1.items():
        for e2, c2 in d2.items():
            e = tuple(e1[i]+e2[i] for i in range(n))
            r[e] = r.get(e, Fr(0)) + c1*c2
    return {k: v for k, v in r.items() if v != 0}

def sqdiff(i, j, n):
    ei = tuple(1 if t == i else 0 for t in range(n))
    ej = tuple(1 if t == j else 0 for t in range(n))
    e2i = tuple(2 if t == i else 0 for t in range(n))
    e2j = tuple(2 if t == j else 0 for t in range(n))
    eij = tuple((1 if t == i else 0)+(1 if t == j else 0) for t in range(n))
    return {e2i: Fr(1), eij: Fr(-2), e2j: Fr(1)}

def prod_sqdiffs(pairs, n):
    r = {tuple([0]*n): Fr(1)}
    for (i, j) in pairs:
        r = pmul(r, sqdiff(i, j, n), n)
    return r

def add_into(acc, d):
    for k, v in d.items():
        acc[k] = acc.get(k, Fr(0)) + v
    return acc

N6 = 6
def pairings():
    idx = list(range(6)); res = []
    def rec(rem, cur):
        if not rem:
            res.append(list(cur)); return
        a = rem[0]
        for k in range(1, len(rem)):
            rec(rem[1:k]+rem[k+1:], cur+[(a, rem[k])])
    rec(idx, [])
    return res            # 15

def triple_splits():
    res = []
    for T in itertools.combinations(range(6), 3):
        if 0 in T:
            res.append((T, tuple(x for x in range(6) if x not in T)))
    return res            # 10

def I_dicts():
    I2 = {}
    for pr in pairings():
        add_into(I2, prod_sqdiffs(pr, N6))
    I4 = {}
    for (T, U) in triple_splits():
        pr = [(T[0], T[1]), (T[1], T[2]), (T[2], T[0]),
              (U[0], U[1]), (U[1], U[2]), (U[2], U[0])]
        add_into(I4, prod_sqdiffs(pr, N6))
    I6 = {}
    for (T, U) in triple_splits():
        base = [(T[0], T[1]), (T[1], T[2]), (T[2], T[0]),
                (U[0], U[1]), (U[1], U[2]), (U[2], U[0])]
        for perm in itertools.permutations(range(3)):
            pr = base + [(T[0], U[perm[0]]), (T[1], U[perm[1]]), (T[2], U[perm[2]])]
            add_into(I6, prod_sqdiffs(pr, N6))
    return I2, I4, I6

_ID2, _ID4, _ID6 = I_dicts()

def igusa_clebsch(coeffs):
    """coeffs = [a0..a6] of the sextic a0 x^6 + ... + a6 (Fractions).  Exact I2,I4,I6,I10."""
    a0 = Fr(coeffs[0])
    e = [Fr(0)]*7
    for k in range(1, 7):
        e[k] = Fr((-1)**k)*Fr(coeffs[k])/a0
    p = newton_power_sums(e, 6, 20)
    S = SymEval(p, 6)
    I2 = a0**2*S.eval_dict(_ID2)
    I4 = a0**4*S.eval_dict(_ID4)
    I6 = a0**6*S.eval_dict(_ID6)
    x = sp.Symbol("x")
    f = sum(sp.Rational(coeffs[k].numerator, coeffs[k].denominator)*x**(6-k) for k in range(7))
    disc = sp.discriminant(sp.Poly(f, x))
    I10 = Fr(sp.Rational(disc).p, sp.Rational(disc).q)
    return I2, I4, I6, I10

def unit_test():
    """roots 1..6 : check against brute force with exact Fractions."""
    x = sp.Symbol("x")
    f = sp.expand(sp.prod([(x - k) for k in range(1, 7)]))
    cs = [Fr(int(sp.Poly(f, x).coeff_monomial(x**(6-k)))) for k in range(7)]
    I2, I4, I6, I10 = igusa_clebsch(cs)
    al = [Fr(k) for k in range(1, 7)]
    b2 = sum(sp.prod([(al[i]-al[j])**2 for (i, j) in pr]) for pr in pairings())
    b4 = Fr(0)
    for (T, U) in triple_splits():
        pr = [(T[0], T[1]), (T[1], T[2]), (T[2], T[0]), (U[0], U[1]), (U[1], U[2]), (U[2], U[0])]
        b4 += sp.prod([(al[i]-al[j])**2 for (i, j) in pr])
    b6 = Fr(0)
    for (T, U) in triple_splits():
        base = [(T[0], T[1]), (T[1], T[2]), (T[2], T[0]), (U[0], U[1]), (U[1], U[2]), (U[2], U[0])]
        for perm in itertools.permutations(range(3)):
            pr = base + [(T[0], U[perm[0]]), (T[1], U[perm[1]]), (T[2], U[perm[2]])]
            b6 += sp.prod([(al[i]-al[j])**2 for (i, j) in pr])
    b10 = sp.prod([(al[i]-al[j])**2 for i in range(6) for j in range(i+1, 6)])
    return {"I2_ok": I2 == Fr(b2), "I4_ok": I4 == Fr(b4), "I6_ok": I6 == Fr(b6),
            "I10_ok": I10 == Fr(b10),
            "values": [str(I2), str(I4), str(I6), str(I10)]}

def sextic_coeffs(expr, var):
    p = sp.Poly(sp.expand(expr), var)
    d = sp.degree(p.as_expr(), var)
    assert d in (5, 6), d
    return [Fr(sp.Rational(p.coeff_monomial(var**(6-k))).p,
               sp.Rational(p.coeff_monomial(var**(6-k))).q) for k in range(7)]

def absolute_invariants(I2, I4, I6, I10):
    return {"i1_I2^5/I10": str(I2**5/I10), "i2_I2^3I4/I10": str(I2**3*I4/I10),
            "i3_I2^2I6/I10": str(I2**2*I6/I10)}

# =============================================================== genus-1 j invariant
def j_from_quartic(A, B, C, D, E):
    """y^2 = A x^4 + B x^3 + C x^2 + D x + E ; classical invariants I, J."""
    I = 12*A*E - 3*B*D + C**2
    J = 72*A*C*E + 9*B*C*D - 27*A*D**2 - 27*E*B**2 - 2*C**3
    den = 4*I**3 - J**2
    return sp.Rational(6912)*I**3/den, I, J, den

def j_from_cubic(a, b, c, d):
    """u^2 = a x^3 + b x^2 + c x + d  ->  Y^2 = X^3 + b X^2 + a c X + a^2 d"""
    a2, a4, a6 = b, a*c, a**2*d
    b2 = 4*a2; b4 = 2*a4; b6 = 4*a6; b8 = 4*a2*a6 - a4**2
    c4 = b2**2 - 24*b4
    delta = -b2**2*b8 - 8*b4**3 - 27*b6**2 + 9*b2*b4*b6
    return sp.Rational(c4**3, 1)/delta, delta

# =============================================================== pipeline
X1, X2, X3, X4 = sp.symbols("X1 X2 X3 X4"); VARS = (X1, X2, X3, X4)
def mono(name):
    d = {"X1": X1, "X2": X2, "X3": X3, "X4": X4}; p = sp.Integer(1)
    for i in range(0, len(name), 2):
        p *= d[name[i:i+2]]
    return p
def build(ms, cs):
    return sp.expand(sum(sp.Integer(c)*mono(m) for m, c in zip(ms, cs)))
def act(Fm, M, vs=VARS):
    return sp.expand(Fm.subs({vs[i]: sum(M[i, j]*vs[j] for j in range(4)) for i in range(4)},
                             simultaneous=True))

Qf0 = build(J5["part_exact_model"]["Q"]["monomials"], J5["part_exact_model"]["Q"]["coeffs"])
Cf0 = build(J5["part_exact_model"]["C"]["monomials"], J5["part_exact_model"]["C"]["coeffs"])
A0 = sp.Matrix([[sp.Rational(e) for e in r] for r in J5["part_exact_model"]["A"]["matrix"]])
I0 = sp.diag(-1, 1, -1, 1)

def pipeline(Qf, Cf, A, IO, tag):
    res = {"tag": tag}
    # exact S_3 matrix group and the symmetrised cubic
    mats = [sp.eye(4)]; frontier = [sp.eye(4)]; seen = {tuple(sp.eye(4))}
    while frontier:
        nf = []
        for M in frontier:
            for Gm in (A, IO):
                Nm = M*Gm; k = tuple(Nm)
                if k not in seen:
                    seen.add(k); nf.append(Nm); mats.append(Nm)
        frontier = nf
    res["S3_order"] = len(mats)
    Csym = sp.expand(sum(act(Cf, M) for M in mats)/len(mats))

    # ---------- X / C_2  : eigenforms of the involution (forms transform by IO^T)
    Ep = (IO.T - sp.eye(4)).nullspace(); Em = (IO.T + sp.eye(4)).nullspace()
    assert len(Ep) == 2 and len(Em) == 2
    rows = [list(Ep[0]), list(Ep[1]), list(Em[0]), list(Em[1])]
    Mc = sp.Matrix(rows); Mc = Mc*sp.lcm([sp.denom(sp.nsimplify(t)) for t in Mc])
    Mi = Mc.inv()
    Z1, Z2, Z3, Z4 = sp.symbols("Z1 Z2 Z3 Z4"); NZ = (Z1, Z2, Z3, Z4)
    sub = {VARS[i]: sum(Mi[i, j]*NZ[j] for j in range(4)) for i in range(4)}
    Qz = sp.expand(Qf.subs(sub, simultaneous=True)); Cz = sp.expand(Csym.subs(sub, simultaneous=True))
    got = None
    for chart, other in ((Z1, Z2), (Z2, Z1)):
        vv, aa, bb = sp.symbols("vv aa bb")
        s2 = {chart: 1, other: vv, Z3: aa, Z4: bb}
        Qa = sp.expand(Qz.subs(s2, simultaneous=True)); Ca = sp.expand(Cz.subs(s2, simultaneous=True))
        if sp.expand(Qa.subs({aa: -aa, bb: -bb}) - Qa) != 0:
            continue
        def quad(P):
            p = sp.Poly(P, aa, bb); d = {m: sp.expand(c) for m, c in zip(p.monoms(), p.coeffs())}
            return (d.get((2, 0), 0), d.get((1, 1), 0), d.get((0, 2), 0), d.get((0, 0), 0))
        qA, qB, qC, q0 = quad(Qa); cA, cB, cC, c0 = quad(Ca)
        A2, AB, B2 = sp.symbols("A2 AB B2")
        for free, solvefor in ((B2, [A2, AB]), (A2, [AB, B2]), (AB, [A2, B2])):
            try:
                sol = sp.solve([qA*A2+qB*AB+qC*B2+q0, cA*A2+cB*AB+cC*B2+c0], solvefor, dict=True)
            except Exception:
                sol = []
            if not sol:
                continue
            sol = sol[0]
            if any(t not in sol for t in solvefor):
                continue
            ex = {A2: A2, AB: AB, B2: B2}; ex.update(sol)
            relE = sp.cancel(sp.together(ex[AB]**2 - ex[A2]*ex[B2]))
            rel = sp.expand(sp.numer(relE))
            pr = sp.Poly(rel, free)
            if sp.degree(pr.as_expr(), free) != 2:
                continue
            al, be, ga = pr.all_coeffs()
            dv = sp.expand(be**2 - 4*al*ga)
            if dv == 0:
                continue
            # strip even-multiplicity factors (y -> y/prod(base^(e//2)) is an isomorphism)
            fl = sp.factor_list(dv)
            sqf = fl[0]; strip = sp.Integer(1)
            for (bs, ee) in fl[1]:
                sqf *= bs**(ee % 2); strip *= bs**(ee//2)
            sqf = sp.expand(sqf)
            d = sp.degree(sqf, vv)
            if d == 5:                       # move the point at infinity in
                cf = sp.Poly(sqf, vv).all_coeffs()[::-1]
                sqf = sp.expand(sum(cf[i]*vv**(6-i) for i in range(6)))
                d = sp.degree(sqf, vv)
            if d == 6:
                got = (vv, sqf, al, be, ga, free, str(sp.factor(strip)))
                break
        if got:
            break
    assert got, "C_2 quotient elimination failed"
    vv, dv, al, be, ga, free, stripped = got
    res["C2_square_factor_stripped"] = stripped
    res["C2_sextic"] = str(sp.factor(dv))
    res["C2_sextic_degree"] = int(sp.degree(dv, vv))
    res["C2_sextic_squarefree"] = bool(sp.degree(sp.gcd(sp.Poly(dv, vv), sp.Poly(sp.diff(dv, vv), vv)).as_expr(), vv) == 0)
    I2, I4, I6, I10 = igusa_clebsch(sextic_coeffs(dv, vv))
    res["C2_IgusaClebsch"] = [str(I2), str(I4), str(I6), str(I10)]
    res["C2_absolute"] = absolute_invariants(I2, I4, I6, I10)

    # ---------- adapted basis (triv, sign, std) -> X/C_3, X/S_3
    AT = A.T
    E1 = (AT - sp.eye(4)).nullspace(); Wsp = (AT**2 + AT + sp.eye(4)).nullspace()
    def inter(s1, s2):
        M1 = sp.Matrix.hstack(*s1); M2 = sp.Matrix.hstack(*s2)
        Z = sp.Matrix.hstack(M1, -M2).nullspace()
        return [sp.simplify(M1*z[:M1.cols, 0]) for z in Z]
    Vt = inter(E1, (IO.T - sp.eye(4)).nullspace()); Vs = inter(E1, (IO.T + sp.eye(4)).nullspace())
    Mm = sp.Matrix([list(Vt[0]), list(Vs[0]), list(Wsp[0]), list(Wsp[1])])
    Mm = Mm*sp.lcm([sp.denom(sp.nsimplify(t)) for t in Mm])
    Mv = Mm.inv()
    Y1, Y2, W1, W2 = sp.symbols("Y1 Y2 W1 W2"); NW = (Y1, Y2, W1, W2)
    sub = {VARS[i]: sum(Mv[i, j]*NW[j] for j in range(4)) for i in range(4)}
    Qn = sp.expand(Qf.subs(sub, simultaneous=True)); Cn = sp.expand(Csym.subs(sub, simultaneous=True))
    An = sp.simplify(Mm*A*Mv); In = sp.simplify(Mm*IO*Mv)
    Aw = An[2:4, 2:4]; Iw = In[2:4, 2:4]
    def isot(deg, sA, sI):
        n = deg+1; cs = sp.symbols(f"q0:{n}"); eqs = []
        for Mw, s in ((Aw, sA), (Iw, sI)):
            e = sum(cs[i]*(Mw[0, 0]*W1+Mw[0, 1]*W2)**(deg-i)*(Mw[1, 0]*W1+Mw[1, 1]*W2)**i for i in range(n))
            p = sp.Poly(sp.expand(e), W1, W2)
            eqs += [sp.expand(p.coeff_monomial(W1**(deg-i)*W2**i) - s*cs[i]) for i in range(n)]
        Ms = sp.Matrix([[sp.expand(q).coeff(c) for c in cs] for q in eqs])
        ns = Ms.nullspace()
        c = ns[0]; c = c*sp.lcm([sp.denom(sp.nsimplify(t)) for t in c])
        return sp.expand(sum(c[i]*W1**(deg-i)*W2**i for i in range(n))), len(ns)
    Nq, dN = isot(2, 1, 1); Kc, dK = isot(3, 1, 1); Lc, dL = isot(3, 1, -1)
    res["dims_(N,K,L)"] = [dN, dK, dL]
    mu, nu = sp.symbols("mu nu")
    sm = sp.solve(sp.Poly(sp.expand(Lc**2 - mu*Nq**3 - nu*Kc**2), W1, W2).coeffs(), [mu, nu], dict=True)[0]
    MU, NU = sm[mu], sm[nu]
    pq = sp.Poly(Qn, Y1, Y2, W1, W2)
    aQ = pq.coeff_monomial(Y1**2); bQ = pq.coeff_monomial(Y2**2)
    pN = sp.Poly(Nq, W1, W2); cQ = None
    for m in [(2, 0), (1, 1), (0, 2)]:
        cn = pN.coeff_monomial(W1**m[0]*W2**m[1])
        if cn != 0:
            cQ = pq.coeff_monomial(W1**m[0]*W2**m[1])/cn; break
    u1, u2, u3, u4, u5 = sp.symbols("u1 u2 u3 u4 u5")
    eqs = sp.Poly(sp.expand(u1*Y1**3+u2*Y1*Y2**2+u3*Y1*Nq+u4*Kc+u5*Y2*Lc - Cn), Y1, Y2, W1, W2).coeffs()
    sC = sp.solve(eqs, [u1, u2, u3, u4, u5], dict=True)[0]
    cc = {k: sC.get(k, sp.Integer(0)) for k in (u1, u2, u3, u4, u5)}
    res["c5_is_zero"] = bool(cc[u5] == 0)
    s, sig = sp.symbols("s sigma")
    nfun = sp.cancel(-(aQ + bQ*s**2)/cQ)
    Ee = sp.cancel(cc[u1] + cc[u2]*s**2 + cc[u3]*nfun)
    lsq = sp.cancel(MU*nfun**3 + NU*(-Ee/cc[u4])**2)
    pl = sp.Poly(sp.expand(sp.numer(sp.cancel(lsq))), s); dl = sp.expand(sp.denom(sp.cancel(lsq)))
    assert all(e % 2 == 0 for (e,) in pl.monoms())
    Psi = sum(c*sig**(e//2) for (e,), c in zip(pl.monoms(), pl.coeffs()))
    Vsq = sp.expand(Psi*dl)
    h_s = sp.expand(Vsq.subs(sig, s**2))
    fl = sp.factor_list(h_s); h2 = fl[0]; strip3 = sp.Integer(1)
    for (bs, ee) in fl[1]:
        h2 *= bs**(ee % 2); strip3 *= bs**(ee//2)
    h_s = sp.expand(h2)
    if sp.degree(h_s, s) == 5:
        cf = sp.Poly(h_s, s).all_coeffs()[::-1]
        h_s = sp.expand(sum(cf[i]*s**(6-i) for i in range(6)))
    res["C3_square_factor_stripped"] = str(sp.factor(strip3))
    res["C3_sextic"] = str(sp.factor(h_s))
    res["C3_sextic_degree"] = int(sp.degree(h_s, s))
    res["C3_sextic_squarefree"] = bool(sp.degree(sp.gcd(sp.Poly(h_s, s), sp.Poly(sp.diff(h_s, s), s)).as_expr(), s) == 0)
    J2, J4, J6, J10 = igusa_clebsch(sextic_coeffs(h_s, s))
    res["C3_IgusaClebsch"] = [str(J2), str(J4), str(J6), str(J10)]
    res["C3_absolute"] = absolute_invariants(J2, J4, J6, J10)

    quart = sp.expand(sig*Vsq)
    fl = sp.factor_list(quart); q2 = fl[0]; strips = sp.Integer(1)
    for (bs, ee) in fl[1]:
        q2 *= bs**(ee % 2); strips *= bs**(ee//2)
    quart = sp.expand(q2)
    res["S3_square_factor_stripped"] = str(sp.factor(strips))
    res["S3_quartic"] = str(sp.factor(quart))
    pq4 = sp.Poly(quart, sig)
    Aq = pq4.coeff_monomial(sig**4); Bq = pq4.coeff_monomial(sig**3)
    Cq = pq4.coeff_monomial(sig**2); Dq = pq4.coeff_monomial(sig); Eq = pq4.coeff_monomial(1)
    res["S3_quartic_squarefree"] = bool(sp.degree(sp.gcd(sp.Poly(quart, sig), sp.Poly(sp.diff(quart, sig), sig)).as_expr(), sig) == 0)
    jq, Iq, Jq, denq = j_from_quartic(sp.nsimplify(Aq), sp.nsimplify(Bq), sp.nsimplify(Cq),
                                      sp.nsimplify(Dq), sp.nsimplify(Eq))
    res["S3_quartic_I_J"] = [str(sp.nsimplify(Iq)), str(sp.nsimplify(Jq))]
    res["S3_j_route_quartic"] = str(sp.nsimplify(jq))
    # second route: sigma = 1/x (E = 0 so sigma = 0 is a rational root)
    if Eq == 0:
        jc, dl2 = j_from_cubic(sp.nsimplify(Dq), sp.nsimplify(Cq), sp.nsimplify(Bq), sp.nsimplify(Aq))
        res["S3_j_route_cubic"] = str(sp.nsimplify(jc))
        res["S3_j_two_routes_agree"] = bool(sp.simplify(sp.nsimplify(jq) - sp.nsimplify(jc)) == 0)
    return res

out = {"schema": "pilot2-ben6-d-invariants/v1",
       "definitions": __doc__.strip(),
       "unit_test_roots_1_to_6": unit_test()}
out["baseline"] = pipeline(Qf0, Cf0, A0, I0, "baseline (ben5 coordinates)")

# ---------------------------------------------------------------- MU-Q'
muq = []
Gs = [sp.Matrix([[1, 2, 0, -1], [0, 1, 3, 1], [2, 0, 1, 0], [-1, 1, 1, 2]]),
      sp.Matrix([[0, 1, 1, 0], [3, -1, 0, 2], [1, 1, -2, 1], [0, 0, 1, 5]])]
for gi, G in enumerate(Gs):
    assert G.det() != 0
    Gi = G.inv()
    Qg = act(Qf0, Gi); Cg = act(Cf0, Gi)
    Ag = G*A0*Gi; Ig = G*I0*Gi
    muq.append(pipeline(sp.expand(Qg), sp.expand(Cg), Ag, Ig, f"MU-Q' random GL_4 #{gi+1}"))
out["MU_Q_prime"] = muq
base = out["baseline"]
out["MU_Q_prime_verdict"] = {
    "C2_absolute_invariant_under_GL4": all(m["C2_absolute"] == base["C2_absolute"] for m in muq),
    "C3_absolute_invariant_under_GL4": all(m["C3_absolute"] == base["C3_absolute"] for m in muq),
    "S3_j_invariant_under_GL4": all(m["S3_j_route_quartic"] == base["S3_j_route_quartic"] for m in muq),
    "C2_sextic_coefficients_changed": any(m["C2_sextic"] != base["C2_sextic"] for m in muq),
}

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_d_invariants_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
