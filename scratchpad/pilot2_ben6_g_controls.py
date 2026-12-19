"""PILOT-2 ben6 destruction controls that live on the EXACT model layer:
   MU-S'(exact)  scale perturbation of phi (the ben6 analogue of the kappa perturbation)
   MU-A'(exact)  convention flip of the order-3 matrix (A -> A^T)
   MU-B'(exact)  a matrix that is NOT in the S_3 (wrong involution / wrong order-3 element)
   All exact over Q.
"""
import json, os
import sympy as sp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J5 = json.load(open(os.path.join(REPO, "search", "certs", "pilot2_ben5_L7_v1_20260829.json")))
X1, X2, X3, X4 = sp.symbols("X1 X2 X3 X4"); VARS = (X1, X2, X3, X4)
def mono(n):
    d = {"X1": X1, "X2": X2, "X3": X3, "X4": X4}; p = sp.Integer(1)
    for i in range(0, len(n), 2): p *= d[n[i:i+2]]
    return p
def build(ms, cs): return sp.expand(sum(sp.Integer(c)*mono(m) for m, c in zip(ms, cs)))
Qf = build(J5["part_exact_model"]["Q"]["monomials"], J5["part_exact_model"]["Q"]["coeffs"])
Cf = build(J5["part_exact_model"]["C"]["monomials"], J5["part_exact_model"]["C"]["coeffs"])
Bf = build(J5["part_phi"]["B_monomials"], J5["part_phi"]["B_coeffs"])
kk = sp.Integer(J5["part_phi"]["k"])
A = sp.Matrix([[sp.Rational(e) for e in r] for r in J5["part_exact_model"]["A"]["matrix"]])
IO = sp.diag(-1, 1, -1, 1)
pt = lambda key: sp.Matrix([sp.Rational(e) for e in J5["part_phi"]["points"][key]])
P0, P1, Pi = pt("P_0"), pt("P_1"), pt("P_inf")
def act(Fm, M):
    return sp.expand(Fm.subs({VARS[i]: sum(M[i, j]*VARS[j] for j in range(4)) for i in range(4)},
                             simultaneous=True))
def ev(Fm, P): return sp.expand(Fm.subs(dict(zip(VARS, list(P)))))
def phi_at(P, scale=1):
    return sp.cancel(sp.Rational(1)*scale*kk*ev(X4**3, P)/ev(Bf, P))

out = {"schema": "pilot2-ben6-g-controls/v1", "arithmetic": "exact over Q"}

# ---------------------------------------------------------------- baseline
base = {"phi_P0": str(phi_at(P0)), "phi_P1": str(phi_at(P1)),
        "B_at_Pinf": str(ev(Bf, Pi)), "X4cubed_at_Pinf": str(ev(X4**3, Pi)),
        "phi_at_A_P0": str(phi_at(A*P0))}
out["baseline"] = base

# ---------------------------------------------------------------- MU-S'(exact): scale perturbation
eps_list = [sp.Rational(1, 10**3), sp.Rational(1, 10**6), sp.Rational(1, 10**9)]
rows = []
for e in eps_list:
    sc = 1 + e
    # gate 1: phi(P_1) must be 1
    g1 = sp.cancel(phi_at(P1, sc) - 1)
    # gate 2: the S_3 relation  (phi o A)*(1 - phi) = 1  evaluated at P_0
    r = sp.cancel(phi_at(A*P0, sc)*(1 - phi_at(P0, sc)) - 1)
    # gate 3: perturb B instead (B -> B + eps*X4^3): the polar divisor of phi collapses
    Be = sp.expand(Bf + e*X4**3)
    g3 = sp.cancel(ev(Be, Pi))
    rows.append({"eps": str(e), "phi(P1)-1": str(g1), "phi(P1)-1 over eps": str(sp.cancel(g1/e)),
                 "S3_relation_residual_at_P0": str(r), "residual over eps": str(sp.cancel(r/e)),
                 "B_eps(P_inf)": str(g3), "B_eps(P_inf) over eps": str(sp.cancel(g3/e)),
                 "ord_Pinf_B_eps": 0})
out["MU_S_prime_exact"] = {
    "what": "the ben6 analogue of spec sec.4.6 MU-S' (kappa perturbed by relative 1e-3/1e-6/1e-9).  "
            "ben5's phi was NOT built from the Delta-side series, so kappa never entered; the exact "
            "quantity playing kappa's role is the overall scale of phi (fixed by phi(P_1)=1) and the "
            "coefficients of B.  Both are perturbed here.",
    "rows": rows,
    "reading": "every gate residual is EXACTLY linear in eps (the 'over eps' columns are constants), "
               "and the polar-divisor gate collapses from ord_{P_inf}=9 to 0 for every eps != 0.",
    "linear_response_exact": (len(set(r['phi(P1)-1 over eps'] for r in rows)) == 1
                              and len(set(r['residual over eps'] for r in rows)) == 1
                              and len(set(r['B_eps(P_inf) over eps'] for r in rows)) == 1),
    "caveat": "this is NOT the literal series-side kappa perturbation of spec sec.4.6; that control "
              "belongs to a series layer which ben6 does not run.  Declared, not hidden."}

# ---------------------------------------------------------------- MU-A'(exact): convention flip
def gate_report(M, tag):
    d = {"tag": tag}
    d["order_3_or_2"] = str(sp.simplify((M**3 - sp.eye(4)).norm())) + "/" + str(sp.simplify((M**2 - sp.eye(4)).norm()))
    QA = act(Qf, M)
    d["preserves_Q_up_to_scalar"] = bool(sp.simplify(sp.cancel(QA/Qf)).is_number) if sp.simplify(sp.cancel(QA/Qf)).is_number else False
    d["Q_o_M_minus_Q_is_zero"] = bool(sp.expand(QA - Qf) == 0)
    # C modulo (Q)*linear
    basis = [sp.Poly(sp.expand(Qf*l), *VARS) for l in VARS]
    Fp = sp.Poly(sp.expand(act(Cf, M) - Cf), *VARS)
    ms = sorted(set(sum([list(bb.monoms()) for bb in basis], []) + list(Fp.monoms())))
    Mx = sp.Matrix([[bb.coeff_monomial(m) for bb in basis] for m in ms])
    rhs = sp.Matrix([Fp.coeff_monomial(m) for m in ms])
    d["C_o_M_minus_C_in_Q_times_linear"] = (Mx.rank() == Mx.row_join(rhs).rank())
    def peq(u, w): return sp.Matrix.hstack(u, w).rank() == 1
    d["permutes_{P0,P1,Pinf}"] = all(any(peq(M*P, R) for R in (P0, P1, Pi)) for P in (P0, P1, Pi))
    d["ALL_GATES_PASS"] = bool(d["Q_o_M_minus_Q_is_zero"] and d["C_o_M_minus_C_in_Q_times_linear"]
                               and d["permutes_{P0,P1,Pinf}"])
    return d

ctrl = [gate_report(A, "baseline A (order 3)"),
        gate_report(IO, "baseline iota (order 2)"),
        gate_report(A.T, "MU-A'(exact): A -> A^T (index/convention flip)"),
        gate_report(A**-1, "reference: A -> A^{-1} (NOT a defect: the other C_3 generator)"),
        gate_report(sp.diag(1, -1, -1, 1), "MU-B'(exact): wrong involution diag(1,-1,-1,1)"),
        gate_report(sp.diag(-1, -1, 1, 1), "MU-B'(exact): wrong involution diag(-1,-1,1,1)"),
        gate_report(sp.Matrix([[0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 0, 1]]),
                    "MU-B'(exact): a random order-3 permutation matrix (not in Aut(X))")]
out["MU_A_and_B_prime_exact"] = ctrl
out["MU_A_B_verdict"] = {
    "baseline_A_passes": ctrl[0]["ALL_GATES_PASS"],
    "baseline_iota_passes": ctrl[1]["ALL_GATES_PASS"],
    "A_transpose_fails": not ctrl[2]["ALL_GATES_PASS"],
    "A_inverse_passes_as_expected": ctrl[3]["ALL_GATES_PASS"],
    "wrong_involutions_fail": (not ctrl[4]["ALL_GATES_PASS"]) and (not ctrl[5]["ALL_GATES_PASS"]),
    "random_order3_fails": not ctrl[6]["ALL_GATES_PASS"]}

out["vacuous_by_pre_registration"] = {
    "MU-1'": "T-a/T-b swap: declared vacuous in spec sec.4.6 BEFORE any computation (sec.2.2: the stored "
             "triple satisfies lam3*lam2*lam1=id, so T-a/T-b are not even homomorphisms).  Not run.",
    "MU-P'": "relabelling of the target: declared vacuous in spec sec.4.6 BEFORE any computation "
             "(sec.3.2 proves the 12 readings all give member #2).  Not run.",
    "discipline": "both were declared vacuous in the frozen spec; they are not post-hoc excuses."}

path = os.path.join(REPO, "scratchpad", "pilot2_ben6_g_controls_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
