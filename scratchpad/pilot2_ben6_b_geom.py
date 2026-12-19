"""PILOT-2 ben6 [G6'-c] part 2/3 (geometry side) + [G6'-d] (quotient genera), EXACT over Q.

All inputs are read programmatically from the ben5 certificate (no hand transcription).
sympy Rational arithmetic only; no floating point anywhere in the verdicts.
"""
import json, os, itertools, hashlib
import sympy as sp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT5 = os.path.join(REPO, "search", "certs", "pilot2_ben5_L7_v1_20260829.json")
J5 = json.load(open(CERT5))

X1, X2, X3, X4 = sp.symbols("X1 X2 X3 X4")
VARS = (X1, X2, X3, X4)

def mono(name):
    """'X1X2X4' -> product of the named variables (names are 2-char tokens)."""
    toks = [name[i:i+2] for i in range(0, len(name), 2)]
    d = {"X1": X1, "X2": X2, "X3": X3, "X4": X4}
    p = sp.Integer(1)
    for t in toks:
        p *= d[t]
    return p

def build(monos, coeffs):
    return sp.expand(sum(sp.Integer(c)*mono(m) for m, c in zip(monos, coeffs)))

Qf = build(J5["part_exact_model"]["Q"]["monomials"], J5["part_exact_model"]["Q"]["coeffs"])
Cf = build(J5["part_exact_model"]["C"]["monomials"], J5["part_exact_model"]["C"]["coeffs"])
Bf = build(J5["part_phi"]["B_monomials"], J5["part_phi"]["B_coeffs"])
kk = sp.Integer(J5["part_phi"]["k"])
A = sp.Matrix([[sp.Rational(e) for e in row] for row in J5["part_exact_model"]["A"]["matrix"]])
IOTA = sp.diag(-1, 1, -1, 1)
pt = lambda key: sp.Matrix([sp.Rational(e) for e in J5["part_phi"]["points"][key]])
P0, P1, Pi = pt("P_0"), pt("P_1"), pt("P_inf")
R = sp.Matrix([sp.Rational(e) for e in J5["part_divisor_proof"]["R"]])

out = {"schema": "pilot2-ben6-b-geom/v1",
       "inputs": {"cert": "search/certs/pilot2_ben5_L7_v1_20260829.json",
                  "Q_printed": J5["part_exact_model"]["Q"]["printed"],
                  "C_printed": J5["part_exact_model"]["C"]["printed"]},
       "arithmetic": "exact sympy Rational; no floats in any verdict"}

# ---------------------------------------------------------------- action convention
def act_form(F, M):
    """pullback of the form F by the point map p -> M p :  (M^*F)(p) = F(Mp)."""
    sub = {VARS[i]: sum(M[i, j]*VARS[j] for j in range(4)) for i in range(4)}
    return sp.expand(F.subs(sub, simultaneous=True))

def proj_eq(u, v):
    """u ~ v in P^3 (exact)."""
    M = sp.Matrix.hstack(u, v)
    return M.rank() == 1

conv = {}
conv["A_cubed_is_identity"] = (A**3 == sp.eye(4))
conv["A_order"] = 3 if A**3 == sp.eye(4) and A != sp.eye(4) else None
conv["iota_squared_is_identity"] = (IOTA**2 == sp.eye(4))
conv["A_P0_is_P1"] = proj_eq(A*P0, P1)
conv["A_P1_is_Pinf"] = proj_eq(A*P1, Pi)
conv["A_Pinf_is_P0"] = proj_eq(A*Pi, P0)
conv["iota_fixes_P0"] = proj_eq(IOTA*P0, P0)
conv["iota_swaps_P1_Pinf"] = proj_eq(IOTA*P1, Pi) and proj_eq(IOTA*Pi, P1)
conv["point_action_convention"] = "p |-> M p (column); confirmed by A*P_0 ~ P_1 exactly"
out["convention_check"] = conv

# ---------------------------------------------------------------- invariance of Q and C
QA = act_form(Qf, A); Qi = act_form(Qf, IOTA)
inv = {}
inv["Q_o_A_over_Q"] = str(sp.simplify(sp.cancel(QA/Qf)))
inv["Q_o_A_equals_Q"] = (sp.expand(QA - Qf) == 0)
inv["Q_o_iota_equals_Q"] = (sp.expand(Qi - Qf) == 0)

# C is only defined modulo Q * (linear forms).  Test membership in that 4-dim space.
LIN = [X1, X2, X3, X4]
def in_QLinear(F):
    """is F in the span of {Q*X_l}?  exact linear algebra on cubic monomials."""
    cub = sorted(sp.Poly(sum(v for v in VARS)**3, *VARS).monoms())
    basis = [sp.Poly(sp.expand(Qf*l), *VARS) for l in LIN]
    Fp = sp.Poly(sp.expand(F), *VARS)
    monos = sorted(set(sum([list(b.monoms()) for b in basis], []) + list(Fp.monoms())))
    Mx = sp.Matrix([[b.coeff_monomial(m) for b in basis] for m in monos])
    rhs = sp.Matrix([Fp.coeff_monomial(m) for m in monos])
    aug = Mx.row_join(rhs)
    return Mx.rank() == aug.rank()

CA = act_form(Cf, A); Ci = act_form(Cf, IOTA)
inv["C_o_A_minus_C_in_Q_times_linear"] = in_QLinear(sp.expand(CA - Cf))
inv["C_o_iota_minus_C_in_Q_times_linear"] = in_QLinear(sp.expand(Ci - Cf))
inv["C_o_A_equals_C_exactly"] = (sp.expand(CA - Cf) == 0)
inv["C_o_iota_equals_C_exactly"] = (sp.expand(Ci - Cf) == 0)
out["invariance"] = inv

# ---------------------------------------------------------------- S_3 in PGL_4
def pgl_key(M):
    """canonical representative of M modulo scalars (exact)."""
    for i in range(4):
        for j in range(4):
            if M[i, j] != 0:
                Mn = M/M[i, j]
                return tuple(sp.nsimplify(Mn[a, b]) for a in range(4) for b in range(4))
    return None

grp = {}
grp["iota_A_iota_equals_A_inverse"] = (IOTA*A*IOTA == A**-1)
grp["iota_A_iota_equals_A_inverse_projectively"] = (pgl_key(IOTA*A*IOTA) == pgl_key(A**-1))
# closure of <A, iota> in PGL_4
seen = {pgl_key(sp.eye(4)): sp.eye(4)}
frontier = [sp.eye(4)]
while frontier:
    nf = []
    for M in frontier:
        for Gm in (A, IOTA):
            Nm = M*Gm
            k = pgl_key(Nm)
            if k not in seen:
                seen[k] = Nm; nf.append(Nm)
    frontier = nf
grp["order_of_group_generated_in_PGL4"] = len(seen)
grp["is_S3"] = (len(seen) == 6)
orders = []
for k, M in seen.items():
    o = 1; T = M
    while pgl_key(T) != pgl_key(sp.eye(4)):
        T = T*M; o += 1
    orders.append(o)
grp["element_orders_in_PGL4"] = sorted(orders)
grp["order_multiset_is_S3"] = (sorted(orders) == [1, 2, 2, 2, 3, 3])
out["S3_in_PGL4"] = grp

# the three involutions and the branch point each fixes
invols = []
for k, M in seen.items():
    o = 1; T = M
    while pgl_key(T) != pgl_key(sp.eye(4)):
        T = T*M; o += 1
    if o == 2:
        d = {"matrix": [[str(M[i, j]) for j in range(4)] for i in range(4)],
             "fixes_P0": proj_eq(M*P0, P0), "fixes_P1": proj_eq(M*P1, P1),
             "fixes_Pinf": proj_eq(M*Pi, Pi)}
        invols.append((M, d))
out["three_involutions"] = [d for _, d in invols]
out["each_involution_fixes_exactly_one_of_P0_P1_Pinf"] = all(
    sum([d["fixes_P0"], d["fixes_P1"], d["fixes_Pinf"]]) == 1 for _, d in invols)

# ---------------------------------------------------------------- (iii) eigenvalue multiplicities
t = sp.symbols("t")
chp = sp.factor(sp.expand((A - t*sp.eye(4)).det()))
eig = {}
eig["char_poly_of_A_factored"] = str(chp)
eig["char_poly_expanded"] = str(sp.expand((t*sp.eye(4) - A).det()))
eig["char_poly_is_(t-1)^2(t^2+t+1)"] = (sp.expand((t*sp.eye(4)-A).det() - (t-1)**2*(t**2+t+1)) == 0)
eig["dim_ker_A_minus_I"] = 4 - (A - sp.eye(4)).rank()
eig["dim_ker_A2_plus_A_plus_I"] = 4 - (A**2 + A + sp.eye(4)).rank()
eig["multiplicities_(triv,chi,chi2)"] = [eig["dim_ker_A_minus_I"], 1, 1]
eig["matches_Chevalley_Weil_2_1_1"] = (eig["dim_ker_A_minus_I"] == 2
                                       and eig["dim_ker_A2_plus_A_plus_I"] == 2)
eig["trace_A"] = str(A.trace())
eig["trace_iota"] = str(IOTA.trace())
# S_3 character of H^0(K) = span(X_1..X_4):  chi(1)=4, chi(3cyc)=tr A, chi(transp)=tr iota
eig["S3_character_(1,3cyc,transp)"] = [4, int(A.trace()), int(IOTA.trace())]
# decomposition into triv, sign, std  (characters (1,1,1), (1,1,-1), (2,-1,0))
m_triv = sp.Rational(1, 6)*(4*1 + 2*int(A.trace())*1 + 3*int(IOTA.trace())*1)
m_sign = sp.Rational(1, 6)*(4*1 + 2*int(A.trace())*1 - 3*int(IOTA.trace())*1)
m_std = sp.Rational(1, 6)*(4*2 + 2*int(A.trace())*(-1) + 0)
eig["S3_decomposition_(triv,sign,std)"] = [int(m_triv), int(m_sign), int(m_std)]
eig["H0K_is_triv+sign+std"] = ([int(m_triv), int(m_sign), int(m_std)] == [1, 1, 1])
out["eigen_and_character"] = eig

# ---------------------------------------------------------------- [G6'-d] genera by invariant differentials
#  H^0(Omega_{X/G}) = H^0(Omega_X)^G  (standard).  The action on H^0(K) has matrix M^T.
def fixdim(mats):
    """dim of the common fixed subspace of the given matrices acting on H^0(K)."""
    rows = []
    for M in mats:
        D = M.T - sp.eye(4)
        rows.extend([list(D.row(i)) for i in range(4)])
    return 4 - sp.Matrix(rows).rank()

gen = {}
gen["g_X"] = 4
gen["dim_H0K_fixed_by_C3"] = fixdim([A])
gen["dim_H0K_fixed_by_C2"] = fixdim([IOTA])
gen["dim_H0K_fixed_by_S3"] = fixdim([A, IOTA])
gen["genus_X_mod_C3_by_invariant_differentials"] = gen["dim_H0K_fixed_by_C3"]
gen["genus_X_mod_C2_by_invariant_differentials"] = gen["dim_H0K_fixed_by_C2"]
gen["genus_X_mod_S3_by_invariant_differentials"] = gen["dim_H0K_fixed_by_S3"]

# ---------------------------------------------------------------- fixed points on X (exact)
def points_on_X_in_subspace(basis):
    """all points of X lying on the projective subspace spanned by the given column vectors.
       basis: list of 4-vectors.  Returns a description + count (exact)."""
    if len(basis) == 1:
        v = basis[0]
        onX = (sp.expand(Qf.subs(dict(zip(VARS, list(v))))) == 0 and
               sp.expand(Cf.subs(dict(zip(VARS, list(v))))) == 0)
        return {"kind": "point", "on_X": bool(onX), "count": 1 if onX else 0}
    if len(basis) == 2:
        s, u = sp.symbols("s u")
        v = basis[0]*s + basis[1]*u
        q = sp.expand(sp.Poly(Qf.subs(dict(zip(VARS, list(v)))), s, u).as_expr())
        c = sp.expand(sp.Poly(Cf.subs(dict(zip(VARS, list(v)))), s, u).as_expr())
        if q == 0 and c == 0:
            return {"kind": "line", "line_inside_X": True, "count": "infinite"}
        res = sp.resultant(sp.Poly(q, s, u).as_expr(), sp.Poly(c, s, u).as_expr(), s)
        # homogeneous binary forms: common zeros <=> resultant vanishes identically
        common = sp.factor(sp.gcd(sp.Poly(q, s), sp.Poly(u*0 + c, s)))
        g = sp.gcd(sp.Poly(q, s, u), sp.Poly(c, s, u))
        return {"kind": "line", "Q_on_line": str(sp.factor(q)), "C_on_line": str(sp.factor(c)),
                "gcd": str(g.as_expr()), "n_common_points": (0 if g.as_expr().is_number
                                                             else sp.degree(g.as_expr(), s))}
    raise ValueError

# Fix(A) in P^3 = P(E_1) [a line] union the two conjugate points P(E_omega), P(E_omegabar)
E1 = (A - sp.eye(4)).nullspace()
Ew = (A**2 + A + sp.eye(4)).nullspace()      # the 2-dim rational plane carrying omega, omegabar
fx = {}
fx["dim_E1"] = len(E1)
fx["E1_basis"] = [[str(x) for x in v] for v in E1]
fx["X_meets_line_P(E1)"] = points_on_X_in_subspace(E1)
# the two isolated fixed points live on P(Ew) and are the zeros of a quadratic over Q;
# they are on X iff Q and C both vanish there.  Restrict Q,C to P(Ew) and to the
# A-eigen-directions: A restricted to Ew has no rational eigenvector, so instead test
# whether the two (conjugate) eigenpoints satisfy Q=C=0 by an exact resultant over Q(omega).
w = sp.symbols("w")
om = sp.Rational(-1, 2) + sp.sqrt(-3)/2
Aw = sp.Matrix.hstack(*Ew)
# eigenvector of A in Ew for eigenvalue omega:
Msmall = (Aw.T*Aw).inv()*Aw.T*(A*Aw)          # matrix of A|_Ew in the basis Ew
ev = (Msmall - om*sp.eye(2)).nullspace()
fx["A_restricted_to_Ew_charpoly"] = str(sp.factor(sp.expand((Msmall - t*sp.eye(2)).det())))
if ev:
    vec = sp.simplify(Aw*ev[0])
    subs = dict(zip(VARS, [sp.simplify(x) for x in vec]))
    fx["Q_at_omega_eigenpoint"] = str(sp.simplify(sp.expand(Qf.subs(subs))))
    fx["C_at_omega_eigenpoint"] = str(sp.simplify(sp.expand(Cf.subs(subs))))
    fx["omega_eigenpoint_on_X"] = bool(sp.simplify(Qf.subs(subs)) == 0 and sp.simplify(Cf.subs(subs)) == 0)
out["fix_A"] = fx

# Fix(iota) = two lines; count X-intersections exactly
def line_meet_X(b1, b2, tag):
    s, u = sp.symbols("s u")
    v = sp.Matrix(b1)*s + sp.Matrix(b2)*u
    q = sp.expand(Qf.subs(dict(zip(VARS, list(v)))))
    c = sp.expand(Cf.subs(dict(zip(VARS, list(v)))))
    g = sp.gcd(sp.Poly(q, s, u), sp.Poly(c, s, u)).as_expr()
    n = 0 if g.is_number else sp.total_degree(g)
    return {"tag": tag, "Q_on_line": str(sp.factor(q)), "C_on_line": str(sp.factor(c)),
            "gcd_of_the_two_restrictions": str(sp.factor(g)), "n_intersection_points_with_multiplicity": int(n),
            "gcd_squarefree": bool(g.is_number or sp.degree(sp.gcd(g, sp.diff(g, s)), s) == 0)}

fi = []
for M, d in invols:
    Ep = (M - sp.eye(4)).nullspace()
    Em = (M + sp.eye(4)).nullspace()
    rec = {"involution": d["matrix"], "dim_plus": len(Ep), "dim_minus": len(Em)}
    rec["plus_line"] = line_meet_X(Ep[0], Ep[1], "+1 eigenline") if len(Ep) == 2 else None
    rec["minus_line"] = line_meet_X(Em[0], Em[1], "-1 eigenline") if len(Em) == 2 else None
    rec["F_tau"] = (rec["plus_line"]["n_intersection_points_with_multiplicity"]
                    + rec["minus_line"]["n_intersection_points_with_multiplicity"])
    fi.append(rec)
out["fix_involutions"] = fi
out["F_tau_list"] = [r["F_tau"] for r in fi]

# ---------------------------------------------------------------- Riemann-Hurwitz cross-check
F3 = 0 if fx["X_meets_line_P(E1)"].get("n_common_points", 1) == 0 and not fx.get("omega_eigenpoint_on_X", True) else None
gen["F3_geometric"] = F3
if F3 == 0:
    gen["genus_X_mod_C3_by_RH"] = sp.Rational(6 - 2*F3, 3)/2 + 1
Ft = fi[0]["F_tau"] if fi else None
gen["F_tau_geometric"] = Ft
if Ft is not None and (6 - Ft) % 2 == 0:
    gen["genus_X_mod_C2_by_RH"] = sp.Rational(6 - Ft, 2)/2 + 1
# X -> X/S_3 : deg 6, ramification only at the 6 involution fixed points (stabiliser order 2)
totalfix = sum(r["F_tau"] for r in fi)
gen["total_involution_fixed_points"] = totalfix
if totalfix is not None:
    gen["genus_X_mod_S3_by_RH"] = sp.Rational(6 - totalfix, 6)/2 + 1
out["genera"] = {k: (str(v) if isinstance(v, sp.Basic) else v) for k, v in gen.items()}

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_b_geom_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
