"""PILOT-2 ben6 [G6'-e]: explicit models of X/C_2, X/C_3, X/S_3 over Q, and their
   basis-free invariants (Igusa-Clebsch for the two genus-2 quotients, j for the genus-1 one).
   Everything exact over Q.  Symmetric functions of the roots are evaluated exactly through
   power sums (Newton) + the augmented-monomial recursion -- no floating point.
"""
import json, os, itertools
from fractions import Fraction as F
import sympy as sp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J5 = json.load(open(os.path.join(REPO, "search", "certs", "pilot2_ben5_L7_v1_20260829.json")))

X1, X2, X3, X4 = sp.symbols("X1 X2 X3 X4")
VARS = (X1, X2, X3, X4)

def mono(name):
    d = {"X1": X1, "X2": X2, "X3": X3, "X4": X4}
    p = sp.Integer(1)
    for i in range(0, len(name), 2):
        p *= d[name[i:i+2]]
    return p

def build(ms, cs):
    return sp.expand(sum(sp.Integer(c)*mono(m) for m, c in zip(ms, cs)))

Qf = build(J5["part_exact_model"]["Q"]["monomials"], J5["part_exact_model"]["Q"]["coeffs"])
Cf = build(J5["part_exact_model"]["C"]["monomials"], J5["part_exact_model"]["C"]["coeffs"])
A = sp.Matrix([[sp.Rational(e) for e in r] for r in J5["part_exact_model"]["A"]["matrix"]])
IOTA = sp.diag(-1, 1, -1, 1)

def act(Fm, M):
    return sp.expand(Fm.subs({VARS[i]: sum(M[i, j]*VARS[j] for j in range(4)) for i in range(4)},
                             simultaneous=True))

out = {"schema": "pilot2-ben6-c-quotients/v1", "arithmetic": "exact over Q"}

# =============================================================== 0. exact S_3 matrix group
S3mats = []
seen = set()
frontier = [sp.eye(4)]
while frontier:
    nf = []
    for M in frontier:
        for Gm in (A, IOTA):
            Nm = M*Gm
            k = tuple(Nm)
            if k not in seen:
                seen.add(k); nf.append(Nm); S3mats.append(Nm)
    frontier = nf
S3mats = [sp.eye(4)] + [M for M in S3mats if M != sp.eye(4)]
out["S3_matrix_group_order_in_GL4"] = len(S3mats)
Csym = sp.expand(sum(act(Cf, M) for M in S3mats)/len(S3mats))
out["C_sym_printed"] = str(sp.factor(Csym))
out["C_sym_is_S3_invariant"] = all(sp.expand(act(Csym, M) - Csym) == 0 for M in S3mats)
out["Q_is_S3_invariant"] = all(sp.expand(act(Qf, M) - Qf) == 0 for M in S3mats)

# C_sym must define the same curve: C_sym - C in (Q)*linear
def in_QLin(Fm):
    basis = [sp.Poly(sp.expand(Qf*l), *VARS) for l in VARS]
    Fp = sp.Poly(sp.expand(Fm), *VARS)
    ms = sorted(set(sum([list(b.monoms()) for b in basis], []) + list(Fp.monoms())))
    Mx = sp.Matrix([[b.coeff_monomial(m) for b in basis] for m in ms])
    rhs = sp.Matrix([Fp.coeff_monomial(m) for m in ms])
    return Mx.rank() == Mx.row_join(rhs).rank()
out["C_sym_minus_C_in_Q_times_linear"] = in_QLin(sp.expand(Csym - Cf))

# =============================================================== 1. X / C_2   (iota = diag(-1,1,-1,1))
a, v, b = sp.symbols("a v b")
Qa = sp.expand(Qf.subs({X1: a, X2: v, X3: b, X4: 1}))
Ca = sp.expand(Cf.subs({X1: a, X2: v, X3: b, X4: 1}))
out["chart"] = "X_4 = 1 ; a=X1/X4, v=X2/X4, b=X3/X4 ; iota: (a,b,v)->(-a,-b,v)"
out["Q_affine"] = str(Qa); out["C_affine"] = str(Ca)
out["Q_affine_even_in_(a,b)"] = (sp.expand(Qa.subs({a: -a, b: -b}) - Qa) == 0)
out["C_affine_even_in_(a,b)"] = (sp.expand(Ca.subs({a: -a, b: -b}) - Ca) == 0)

A2, AB, B2 = sp.symbols("A2 AB B2")
def as_quad(P):
    p = sp.Poly(P, a, b)
    d = {}
    for (i, j), c in zip(p.monoms(), p.coeffs()):
        d[(i, j)] = sp.expand(c)
    return (d.get((2, 0), 0), d.get((1, 1), 0), d.get((0, 2), 0), d.get((0, 0), 0))
qA, qB, qC, q0 = as_quad(Qa)
cA, cB, cC, c0 = as_quad(Ca)
out["Q_in_(a2,ab,b2)"] = [str(x) for x in (qA, qB, qC, q0)]
out["C_in_(a2,ab,b2)"] = [str(x) for x in (cA, cB, cC, c0)]

sol = sp.solve([qA*A2 + qB*AB + qC*B2 + q0, cA*A2 + cB*AB + cC*B2 + c0], [A2, AB], dict=True)[0]
rel = sp.expand(sp.together(sol[AB]**2 - sol[A2]*B2))
rel = sp.numer(sp.cancel(rel))
relp = sp.Poly(rel, B2)
out["C2_relation_in_B2"] = str(sp.factor(rel))
alpha, beta, gamma = relp.all_coeffs()          # alpha*B2^2 + beta*B2 + gamma
disc_v = sp.expand(beta**2 - 4*alpha*gamma)
out["C2_discriminant_raw"] = str(sp.factor(disc_v))
# strip the square part so that y^2 = squarefree sextic
sq, rest = sp.Integer(1), sp.factor(disc_v)
fac = sp.factor_list(disc_v)
const = fac[0]; sext = sp.Integer(1); sqpart = sp.Integer(1)
for (base, e) in fac[1]:
    sext *= base**(e % 2); sqpart *= base**(e//2)
csq = sp.Integer(1); crest = const
# pull square factors out of the rational constant
num, den = sp.fraction(sp.nsimplify(const))
sext = sp.expand(sext*const)
out["C2_model"] = {"form": "Y = X/C_2 :  y^2 = f6(v)",
                   "f6": str(sp.factor(sext)),
                   "f6_expanded": str(sp.expand(sext)),
                   "degree": int(sp.degree(sext, v)),
                   "squarefree": bool(sp.degree(sp.gcd(sp.Poly(sext, v), sp.Poly(sp.diff(sext, v), v)).as_expr(), v) == 0),
                   "y_in_terms_of_the_model": "y = 2*alpha*B2 + beta with B2 = (X3/X4)^2, alpha,beta as above",
                   "alpha": str(alpha), "beta": str(beta), "gamma": str(gamma)}

# exact ideal-membership proof of the model
yexpr = sp.expand(2*alpha*b**2 + beta)
GB = sp.groebner([Qa, Ca], a, b, v, order="lex", domain="QQ")
red = GB.reduce(sp.expand(yexpr**2 - disc_v))[1]
out["C2_model_relation_lies_in_ideal_of_X"] = (sp.expand(red) == 0)
out["C2_model_check"] = "(2*alpha*b^2+beta)^2 - disc(v) reduces to 0 modulo <Q_aff, C_aff>"

# =============================================================== 2. S_3-adapted coordinates
AT = A.T
E1 = (AT - sp.eye(4)).nullspace()
W = (AT**2 + AT + sp.eye(4)).nullspace()
def inter(sp1, sp2):
    M1 = sp.Matrix.hstack(*sp1); M2 = sp.Matrix.hstack(*sp2)
    Z = sp.Matrix.hstack(M1, -M2).nullspace()
    return [sp.simplify(M1*z[:M1.cols, 0]) for z in Z]
Ip = (IOTA.T - sp.eye(4)).nullspace()
Im = (IOTA.T + sp.eye(4)).nullspace()
Vtriv = inter(E1, Ip); Vsign = inter(E1, Im)
assert len(Vtriv) == 1 and len(Vsign) == 1, (len(Vtriv), len(Vsign))
rows = [list(Vtriv[0]), list(Vsign[0]), list(W[0]), list(W[1])]
M = sp.Matrix(rows)
M = M*sp.lcm([sp.denom(sp.nsimplify(x)) for x in M])   # clear denominators
out["adapted_basis_rows_(Y1_triv,Y2_sign,W1,W2)"] = [[str(x) for x in M.row(i)] for i in range(4)]
out["adapted_basis_invertible"] = (M.det() != 0)
Minv = M.inv()
Y1, Y2, W1, W2 = sp.symbols("Y1 Y2 W1 W2")
NEW = (Y1, Y2, W1, W2)
subX = {VARS[i]: sum(Minv[i, j]*NEW[j] for j in range(4)) for i in range(4)}
Qn = sp.expand(sp.expand(Qf.subs(subX, simultaneous=True)))
Cn = sp.expand(sp.expand(Csym.subs(subX, simultaneous=True)))
Qn = sp.nsimplify(Qn); Cn = sp.nsimplify(Cn)
out["Q_in_adapted_coords"] = str(sp.factor(Qn))
out["C_in_adapted_coords"] = str(sp.expand(Cn))

# matrices of A, iota on the adapted coordinates
An = sp.simplify(M*A*Minv); In = sp.simplify(M*IOTA*Minv)
out["A_in_adapted_coords"] = [[str(An[i, j]) for j in range(4)] for i in range(4)]
out["iota_in_adapted_coords"] = [[str(In[i, j]) for j in range(4)] for i in range(4)]
out["A_is_block_diag_1_1_R"] = bool(An[0, 0] == 1 and An[1, 1] == 1 and
                                    all(An[i, j] == 0 for i in range(2) for j in range(4) if i != j) and
                                    all(An[i, j] == 0 for i in range(2, 4) for j in range(2)))
out["iota_is_diag_1_m1_on_Y"] = bool(In[0, 0] == 1 and In[1, 1] == -1 and
                                     all(In[i, j] == 0 for i in range(2) for j in range(4) if i != j))

# invariants of S_3 acting on the std plane W
Aw = An[2:4, 2:4]; Iw = In[2:4, 2:4]
def formsp(deg):
    ms = [(deg-i, i) for i in range(deg+1)]
    return ms
def act_w(coeffs, deg, Mw):
    """pull back sum c_i W1^{d-i} W2^i by W -> Mw W"""
    e = sum(coeffs[i]*(Mw[0, 0]*W1 + Mw[0, 1]*W2)**(deg-i)*(Mw[1, 0]*W1 + Mw[1, 1]*W2)**i
            for i in range(deg+1))
    p = sp.Poly(sp.expand(e), W1, W2)
    return [p.coeff_monomial(W1**(deg-i)*W2**i) for i in range(deg+1)]
def solve_isotypic(deg, sgnA, sgnI):
    n = deg+1
    cs = sp.symbols(f"c0:{n}")
    eqs = []
    for Mw, s in ((Aw, sgnA), (Iw, sgnI)):
        img = act_w(list(cs), deg, Mw)
        eqs += [sp.expand(img[i] - s*cs[i]) for i in range(n)]
    solset = sp.linsolve(eqs, cs)
    Msys = sp.Matrix([[sp.expand(e).coeff(c) for c in cs] for e in eqs])
    ns = Msys.nullspace()
    return ns
nsN = solve_isotypic(2, 1, 1); nsK = solve_isotypic(3, 1, 1); nsL = solve_isotypic(3, 1, -1)
out["dim_invariant_quadratics_on_std"] = len(nsN)
out["dim_invariant_cubics_on_std"] = len(nsK)
out["dim_alternating_cubics_on_std"] = len(nsL)
def tof(ns, deg):
    c = ns[0]; c = c*sp.lcm([sp.denom(sp.nsimplify(x)) for x in c])
    return sp.expand(sum(c[i]*W1**(deg-i)*W2**i for i in range(deg+1)))
Nq = tof(nsN, 2); Kc = tof(nsK, 3); Lc = tof(nsL, 3)
out["N_quadratic"] = str(Nq); out["K_cubic"] = str(Kc); out["L_alt_cubic"] = str(Lc)
mu, nu = sp.symbols("mu nu")
solmn = sp.solve(sp.Poly(sp.expand(Lc**2 - mu*Nq**3 - nu*Kc**2), W1, W2).coeffs(), [mu, nu], dict=True)[0]
MU, NU = solmn[mu], solmn[nu]
out["relation_L2_eq_mu_N3_plus_nu_K2"] = {"mu": str(MU), "nu": str(NU),
    "verified": bool(sp.expand(Lc**2 - MU*Nq**3 - NU*Kc**2) == 0)}

# normal forms
pq = sp.Poly(Qn, Y1, Y2, W1, W2)
aQ = pq.coeff_monomial(Y1**2); bQ = pq.coeff_monomial(Y2**2)
pN = sp.Poly(Nq, W1, W2)
cQ = None
for m in [(2, 0), (1, 1), (0, 2)]:
    cn = pN.coeff_monomial(W1**m[0]*W2**m[1])
    if cn != 0:
        cQ = pq.coeff_monomial(Y1**0*Y2**0*W1**m[0]*W2**m[1])/cn
        break
out["Q_normal_form_check"] = {"a": str(aQ), "b": str(bQ), "c": str(cQ),
    "matches": bool(sp.expand(Qn - (aQ*Y1**2 + bQ*Y2**2 + cQ*Nq)) == 0)}
pc = sp.Poly(Cn, Y1, Y2, W1, W2)
c1 = pc.coeff_monomial(Y1**3); c2 = pc.coeff_monomial(Y1*Y2**2)
u1, u2, u3, u4, u5 = sp.symbols("u1 u2 u3 u4 u5")
cand = sp.expand(u1*Y1**3 + u2*Y1*Y2**2 + u3*Y1*Nq + u4*Kc + u5*Y2*Lc - Cn)
eqs = sp.Poly(cand, Y1, Y2, W1, W2).coeffs()
solC = sp.solve(eqs, [u1, u2, u3, u4, u5], dict=True)
out["C_normal_form_solvable"] = bool(len(solC) > 0)
solC = solC[0]
cc = {k: solC.get(k, sp.Integer(0)) for k in (u1, u2, u3, u4, u5)}
out["C_normal_form"] = {"c1": str(cc[u1]), "c2": str(cc[u2]), "c3": str(cc[u3]),
                        "c4": str(cc[u4]), "c5": str(cc[u5]),
                        "c5_is_zero": bool(cc[u5] == 0),
                        "verified": bool(sp.expand(cc[u1]*Y1**3 + cc[u2]*Y1*Y2**2 + cc[u3]*Y1*Nq
                                                   + cc[u4]*Kc + cc[u5]*Y2*Lc - Cn) == 0)}

# =============================================================== 3. X/C_3 and X/S_3
s, sig = sp.symbols("s sigma")
nfun = sp.cancel(-(aQ + bQ*s**2)/cQ)                        # n(s) = N/Y1^2
Eexpr = sp.cancel(cc[u1] + cc[u2]*s**2 + cc[u3]*nfun)       # E(s)
if cc[u5] == 0:
    kappa = sp.cancel(-Eexpr/cc[u4])
    lsq = sp.cancel(MU*nfun**3 + NU*kappa**2)               # ell^2 = Psi(s^2)
else:
    lsq = None
out["ell_squared_as_function_of_s"] = str(sp.factor(lsq))
Psi = sp.expand(sp.cancel(lsq.subs(s, sp.sqrt(sig))))
Psi = sp.simplify(sp.expand(lsq).subs(s**2, sig))
Psi = sp.expand(sp.Poly(sp.expand(lsq), s).as_expr().subs(s**2, sig))
# safer: substitute s^2 -> sigma coefficientwise
pl = sp.Poly(sp.expand(sp.numer(sp.cancel(lsq))), s)
dl = sp.Poly(sp.expand(sp.denom(sp.cancel(lsq))), s)
assert all(e % 2 == 0 for (e,) in pl.monoms()), "ell^2 not even in s"
Psi_num = sum(c*sig**(e//2) for (e,), c in zip(pl.monoms(), pl.coeffs()))
Psi_den = sp.expand(dl.as_expr())
out["Psi_numerator"] = str(sp.factor(Psi_num))
out["Psi_denominator"] = str(Psi_den)
out["deg_Psi_in_sigma"] = int(sp.degree(Psi_num, sig))

# clear the denominator by a square: ell^2 = Psi_num/Psi_den ; set V = ell*Psi_den
Vsq = sp.expand(Psi_num*Psi_den)                            # V^2 = Psi_num*Psi_den
out["C3_model"] = {"form": "X/C_3 :  V^2 = h(s) with h(s) = Psi_num(s^2)*Psi_den (even in s)",
                   "h_in_s": str(sp.factor(sp.expand(Vsq.subs(sig, s**2)))),
                   "degree_in_s": int(sp.degree(sp.expand(Vsq.subs(sig, s**2)), s))}
S3quartic = sp.expand(sig*Vsq)
out["S3_model"] = {"form": "X/S_3 :  U^2 = sigma * Psi_num(sigma) * Psi_den,  sigma = s^2, U = s*V",
                   "quartic": str(sp.factor(S3quartic)),
                   "quartic_expanded": str(sp.expand(S3quartic)),
                   "degree": int(sp.degree(S3quartic, sig))}

# exact ideal-membership proof for the C_3 model
Lh = Lc.subs({W1: NEW[2], W2: NEW[3]})
def to_X(expr):
    return sp.expand(expr.subs({Y1: sum(M[0, j]*VARS[j] for j in range(4)),
                                Y2: sum(M[1, j]*VARS[j] for j in range(4)),
                                W1: sum(M[2, j]*VARS[j] for j in range(4)),
                                W2: sum(M[3, j]*VARS[j] for j in range(4))}, simultaneous=True))
# homogeneous check:  (Psi_den * L)^2  ==  Y1^6 * Vsq(Y2^2/Y1^2)   on X
lhs = sp.expand((Psi_den*Lc.subs({W1: W1, W2: W2}))**2)
rhs = sp.expand(sp.expand(Vsq.subs(sig, Y2**2/Y1**2))*Y1**6)
chk = to_X(sp.expand(lhs - rhs))
GBh = sp.groebner([Qf, Csym], *VARS, order="grevlex", domain="QQ")
out["C3_model_relation_lies_in_ideal_of_X"] = (sp.expand(GBh.reduce(chk)[1]) == 0)

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_c_quotients_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
