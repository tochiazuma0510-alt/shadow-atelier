"""PILOT-2 ben6 auxiliary exact facts: the six involution fixed points of X, phi on them,
   and the arithmetic of the degenerate S_3-orbit {2, 1/2, -1}."""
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
R = sp.Matrix([sp.Rational(e) for e in J5["part_divisor_proof"]["R"]])
def ev(F, P): return sp.expand(F.subs(dict(zip(VARS, list(P)))))
def phi(P):
    n = ev(X4**3, P); d = ev(Bf, P)
    return None if d == 0 else sp.cancel(kk*n/d)
def clear(P):
    L = sp.lcm([sp.denom(sp.nsimplify(t)) for t in P]); P = P*L
    g = sp.gcd([sp.Integer(t) for t in P]); return P/g if g else P

out = {"schema": "pilot2-ben6-i-aux/v1"}
out["R_on_X"] = {"Q(R)": str(ev(Qf, R)), "C(R)": str(ev(Cf, R)), "on_X": bool(ev(Qf, R) == 0 and ev(Cf, R) == 0)}
out["R_is_iota_fixed"] = bool(sp.Matrix.hstack(IO*R, R).rank() == 1)
out["phi_R_proof"] = ("phi o iota = phi/(phi-1) (ben5, exact).  At an iota-fixed point p, "
                      "phi(p) = phi(p)/(phi(p)-1), so phi(p)^2 = 2 phi(p), i.e. phi(p) in {0,2}.  "
                      "div(phi) = 9P_0 - 9P_inf gives phi = 0 only at P_0, and R != P_0, hence phi(R) = 2.")
out["phi_R_direct"] = "0/0 at R (both X_4^3 and B vanish to order 9); the value is obtained by the argument above"
orb = []
for M, tag in [(sp.eye(4), "id"), (A, "A"), (A**2, "A^2")]:
    P = clear(M*R)
    orb.append({"g": tag, "point": [str(t) for t in P],
                "on_X": bool(ev(Qf, P) == 0 and ev(Cf, P) == 0),
                "phi": str(phi(P)) if phi(P) is not None else "0/0 (indeterminate form; see phi_R_proof)"})
out["S3_orbit_of_R"] = orb
out["six_involution_fixed_points"] = {
    "iota (fixes the branch point 0)": [[str(t) for t in P0], [str(t) for t in R]],
    "note": "the three involutions of S_3 fix, on P^1, the points 0&2, 1&(-1), infinity&(1/2) "
            "respectively; the corresponding fixed points on X are {P_0,R}, {P_1,A R or A^2 R}, "
            "{P_inf, the remaining one}.  All six are Q-rational."}
out["degenerate_t0_orbit"] = {
    "orbit": "{2, 1/2, -1}  (the S_3-orbit of 2 = the fixed points of the three involutions on P^1)",
    "why_bad": "phi^{-1}(2) contains the Q-rational point R, so f_2 (and by the Q-rational S_3-action "
               "also f_{1/2}, f_{-1}) has a rational root and is NOT irreducible: Gal is not transitive "
               "there.  Machine-confirmed: the t0=-1 fibre polynomial factors as 8+1.",
    "consequence": "CONN-1 must be tested at t0 outside this orbit.  We used t0 in {3,4,5,7,1/5,1/3,6,11}."}
# rational points found so far
pts = [("P_0", P0), ("P_1", P1), ("P_inf", Pi), ("R", R), ("A R", clear(A*R)), ("A^2 R", clear(A**2*R))]
out["known_rational_points_on_X"] = [{"name": n, "coords": [str(t) for t in P],
                                      "on_X": bool(ev(Qf, P) == 0 and ev(Cf, P) == 0)} for n, P in pts]
out["n_distinct_known_rational_points"] = len({tuple(str(t) for t in P) for _, P in pts})
# factorisations of the headline invariants
d = json.load(open(os.path.join(REPO, "scratchpad", "pilot2_ben6_d_invariants_out.json")))
jj = sp.Rational(d["baseline"]["S3_j_route_quartic"])
out["j_X_mod_S3"] = {"value": str(jj), "numerator_factorisation": str(sp.factorint(jj.p)),
                     "denominator_factorisation": str(sp.factorint(jj.q))}
path = os.path.join(REPO, "scratchpad", "pilot2_ben6_i_aux_out.json")
json.dump(out, open(path, "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
print("WROTE", path)
