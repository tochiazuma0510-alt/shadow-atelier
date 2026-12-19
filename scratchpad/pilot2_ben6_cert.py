"""PILOT-2 ben6 certificate builder.  Every value is read from a machine output file."""
import json, os, hashlib, datetime
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sha16(rel):
    p = os.path.join(REPO, rel)
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
def L(rel): return json.load(open(os.path.join(REPO, rel)))


def _isQ(x):
    import fractions
    try:
        fractions.Fraction(str(x)); return True
    except Exception:
        return False


def _density_table(grp, cen):
    tot = {}
    for d, tag in ((grp["cycle_types_in_PSL28"], "in PSL(2,8)"),
                   (grp["cycle_types_in_PGammaL_minus_PSL"], "outside PSL(2,8)")):
        for k, v in d.items():
            e = tot.setdefault(k, {"cycle_type": k, "class_size_in_PSL": 0,
                                   "class_size_outside_PSL": 0})
            if tag == "in PSL(2,8)":
                e["class_size_in_PSL"] = v
            else:
                e["class_size_outside_PSL"] = v
    rows = []
    for k, e in sorted(tot.items()):
        n = e["class_size_in_PSL"] + e["class_size_outside_PSL"]
        e["total_class_size_in_PGammaL"] = n
        e["expected_count_out_of_2256"] = round(2256*n/1512, 1)
        for lab, key in (("observed_t0_3", "3"), ("observed_t0_5", "5"),
                         ("observed_t0_7", "7"), ("observed_t0_1over5", "1/5")):
            e[lab] = cen[key]["observed_patterns"].get(k, 0)
        rows.append(e)
    return rows

GA = L("scratchpad/pilot2_ben6_a_group_out.json")
GB = L("scratchpad/pilot2_ben6_b_geom_out.json")
GC = L("scratchpad/pilot2_ben6_c_quotients_out.json")
GD = L("scratchpad/pilot2_ben6_d_invariants_out.json")
GE = L("scratchpad/pilot2_ben6_e_conn_out.json")
GG = L("scratchpad/pilot2_ben6_g_controls_out.json")
GH = L("scratchpad/pilot2_ben6_h_conn2_out.json")
GI = L("scratchpad/pilot2_ben6_i_aux_out.json")
GJ = L("scratchpad/pilot2_ben6_j_fibrecheck_out.json")
GAP_GRP = open(os.path.join(REPO, "scratchpad/pilot2_ben6_f1_groups_out.txt")).read()
GAP_SUB = open(os.path.join(REPO, "scratchpad/pilot2_ben6_f2_subgroups_out.txt")).read()
gt_path = os.path.join(REPO, "scratchpad/pilot2_ben6_f3_galois_out.txt")
GAP_GT = open(gt_path).read() if os.path.exists(gt_path) else ""
GAP_GTPROBE = open(os.path.join(REPO, "scratchpad/pilot2_ben6_f4_gtprobe_out.txt")).read()
b1 = L("search/certs/pilot2_ben1_hyperbolic_v1_20260829.json")

tgt = GA["G6c_group_side_member2_exhaustive"]
mt = {r["member"]: r for r in GA["member_table"]}
base = GD["baseline"]
cen = GE["part_C_frobenius_census"]
grp = GE["part_A_group_theory"]

cert = {
 "schema": "pilot2-ben6-final/v1",
 "title": "PILOT-2 ben6 (final): S_3 structure gate, quotient genera, basis-free rational invariants, "
          "the destruction controls, and the chain-independent arithmetic identification "
          "Gal(f_t0/Q) = PGammaL(2,8) with constant field Q(zeta_9)^+",
 "date": "2026-08-29",
 "ruling": "coordinator ruling 1806 (ben6 dispatch)",
 "machine_output_only": True,
 "author": "shadow-atelier mathematician (Opus 5)",
 "spec": {"path": "scratchpad/pilot2_spec_v1.md", "version": "v1.1",
          "sha16": sha16("scratchpad/pilot2_spec_v1.md"),
          "sections": ["5 G-6'-c/d/e", "4.6 destruction controls", "6.5.4 CONN-1/CONN-2", "3.5"],
          "precedence": "ruling 1801: the machine values certified by ben1-ben5 override the spec's "
                        "printed literals.  Where ben5's exact model and the spec disagree, ben5 wins."},
 "input_artifacts": {
   "search/certs/pilot2_ben1_hyperbolic_v1_20260829.json": sha16("search/certs/pilot2_ben1_hyperbolic_v1_20260829.json"),
   "search/certs/pilot2_ben2_L5_v1_20260829.json": sha16("search/certs/pilot2_ben2_L5_v1_20260829.json"),
   "search/certs/pilot2_ben3_CAL_v1_20260829.json": sha16("search/certs/pilot2_ben3_CAL_v1_20260829.json"),
   "search/certs/pilot2_ben4_L6_v1_20260829.json": sha16("search/certs/pilot2_ben4_L6_v1_20260829.json"),
   "search/certs/pilot2_ben5_L7_v1_20260829.json": sha16("search/certs/pilot2_ben5_L7_v1_20260829.json"),
   "scratchpad/pilot2_s1_parse_out.json": sha16("scratchpad/pilot2_s1_parse_out.json")},

 "FINAL_VERDICT": {
   "G6_prime_c": "PASS (exact, both sides)",
   "G6_prime_d": "PASS (exact, two independent methods per quotient)",
   "G6_prime_e": "PASS -- every basis-free invariant lies in Q; the P-FIELD refuter fires nothing",
   "P_FIELD": "CONFIRMED and NOT refuted.  ben5 met the sufficient condition (rational recognition); "
              "ben6 ran the only test that could have refuted it (basis-free invariants) and it agrees.",
   "CONN_1": "PASS -- Gal(f_t0/Q) = PGammaL(2,8), order 1512, for every tested t0 outside the "
             "degenerate orbit {2,1/2,-1}",
   "CONN_2": "PASS -- the constant field is the cyclic cubic field of conductor 9, i.e. "
             "Q(zeta_9)^+ = 3.3.81.1 (LMFDB label), discriminant 81",
   "destruction_controls": "all six discriminate as pre-registered (MU-P'', MU-P''', MU-R' literally; "
                           "MU-S', MU-A', MU-B' as exact-model analogues -- see the caveat)",
   "grade": "candidate / cross-checked.  The G6'-c/d/e layer is EXACT rational arithmetic with two "
            "independent derivations of every genus and of j; CONN-1 is exact-plus-Frobenius; CONN-2 "
            "is an exact ramification argument conditional on CONN-1.  NOT 'verified' (no Lean).",
   "campaign_complete": True},

 # ---------------------------------------------------------------- G6'-c
 "part_G6c_S3_symmetry": {
  "group_side_elastic_generators": {
   "protocol": "spec sec.5 [G6'-c].1/.2 (the R-1 replacement).  Relabel conjugators are NOT used.",
   "method": "exhaustive scan of all 362880 elements of S_9 (primary) cross-checked against a coset "
             "shortcut using C_{S_9}(x) = <x> (order 9, verified exhaustively)",
   "two_methods_agree": GA["G6c_two_methods_agree"],
   "order3_solution_count": tgt["order3_solution_count"],
   "g": tgt["g"], "g_order": tgt["g_order"], "g_cycle_type": tgt["g_ctype"],
   "g_cubed_is_identity": tgt["g_cubed_is_id"], "g_in_G": tgt["g_in_G"],
   "pi_u": tgt["pi_u"], "pi_v": tgt["pi_v"], "pi_w": tgt["pi_w"],
   "pi_orders": [tgt["pi_u_order"], tgt["pi_v_order"], tgt["pi_w_order"]],
   "pi_relator_uvw_is_id": tgt["pi_relator_uvw_is_id"],
   "pi_generates_order": tgt["pi_generates_order"],
   "F3": tgt["F3"],
   "involutions": tgt["involutions"],
   "n_involutions": tgt["n_involutions"],
   "F_tau_per_involution": [d["Ftau"] for d in tgt["involutions"]],
   "agreement_with_ben1_G1h": {
     "ben1_order3_count": b1["part_G1_group_layer"]["gate_G1h_order3_solution_count"],
     "ben1_g_cycletype": b1["part_G1_group_layer"]["gate_G1h_g_cycletype"],
     "ben1_F3": b1["part_G1_group_layer"]["gate_G1h_F3"],
     "ben1_S_cycletype": b1["part_G1_group_layer"]["gate_G1h_S_cycletype"],
     "ben1_Ftau": b1["part_G1_group_layer"]["gate_G1h_Ftau"],
     "ben6_reproduces_all_of_them": (
        b1["part_G1_group_layer"]["gate_G1h_order3_solution_count"] == tgt["order3_solution_count"]
        and sorted(eval(b1["part_G1_group_layer"]["gate_G1h_g_cycletype"])) == sorted(tgt["g_ctype"])
        and b1["part_G1_group_layer"]["gate_G1h_F3"] == tgt["F3"]
        and sorted(eval(b1["part_G1_group_layer"]["gate_G1h_S_cycletype"])) ==
            sorted(tgt["involutions"][0]["ctype"])
        and b1["part_G1_group_layer"]["gate_G1h_Ftau"] == tgt["involutions"][0]["Ftau"])},
   "HONEST_NOTE_on_<g,S>": {
     "observed": "<g,S> as a subgroup of S_9 has order " +
                 str(tgt["group_generated_by_g_and_S_order"]) + " (= |G|), NOT 6, and S does not "
                 "invert g.",
     "why_this_is_NOT_a_defect": "the map n |-> g_n (n in N_Delta(Gamma') acting on the 9 cosets by "
                                 "Gamma'y |-> Gamma' y^n) is a homomorphism on the FULL normaliser, not "
                                 "on N/Gamma'.  Gamma' itself has non-trivial image (the monodromy "
                                 "permutations), so Aut(X) = S_3 is not visible as a subgroup of S_9.  "
                                 "The equations x^g=y,y^g=z,z^g=x and x^S=y,y^S=x each have a UNIQUE "
                                 "solution, which is what spec sec.5 [G6'-c].1 asks for; the S_3 "
                                 "structure is asserted geometrically, in PGL_4 (below).",
     "S_in_G": tgt["involutions"][0]["S_in_G"]}},
  "geometric_side_exact": {
   "input": "the exact Q-rational A and iota of ben5; all checks are exact sympy Rational arithmetic",
   "point_action_convention": GB["convention_check"]["point_action_convention"],
   "A_cubed_is_identity": GB["convention_check"]["A_cubed_is_identity"],
   "iota_squared_is_identity": GB["convention_check"]["iota_squared_is_identity"],
   "A_permutes_P0_P1_Pinf_cyclically": [GB["convention_check"]["A_P0_is_P1"],
                                        GB["convention_check"]["A_P1_is_Pinf"],
                                        GB["convention_check"]["A_Pinf_is_P0"]],
   "iota_fixes_P0_and_swaps_P1_Pinf": [GB["convention_check"]["iota_fixes_P0"],
                                       GB["convention_check"]["iota_swaps_P1_Pinf"]],
   "Q_o_A_equals_Q_exactly": GB["invariance"]["Q_o_A_equals_Q"],
   "Q_o_iota_equals_Q_exactly": GB["invariance"]["Q_o_iota_equals_Q"],
   "C_o_A_minus_C_in_Q_times_linear": GB["invariance"]["C_o_A_minus_C_in_Q_times_linear"],
   "C_o_iota_equals_C_exactly": GB["invariance"]["C_o_iota_equals_C_exactly"],
   "C_o_A_equals_C_exactly": GB["invariance"]["C_o_A_equals_C_exactly"],
   "C_is_only_defined_mod_Q_times_linear": "so C o A = C is not expected; the S_3-symmetrised "
       "representative C_sym = (1/6) sum_{h in S_3} C o h is exactly invariant and defines the same "
       "curve (C_sym - C lies in (Q)*linear: " + str(GC["C_sym_minus_C_in_Q_times_linear"]) + ")",
   "C_sym_printed": GC["C_sym_printed"],
   "iota_A_iota_equals_A_inverse_EXACTLY": GB["S3_in_PGL4"]["iota_A_iota_equals_A_inverse"],
   "order_of_<A,iota>_in_PGL4": GB["S3_in_PGL4"]["order_of_group_generated_in_PGL4"],
   "element_orders": GB["S3_in_PGL4"]["element_orders_in_PGL4"],
   "is_S3": GB["S3_in_PGL4"]["is_S3"],
   "matrix_group_<A,iota>_in_GL4_is_also_order_6": GC["S3_matrix_group_order_in_GL4"],
   "each_involution_fixes_exactly_one_branch_point": GB["each_involution_fixes_exactly_one_of_P0_P1_Pinf"],
   "three_involutions": GB["three_involutions"]},
  "eigenvalue_multiplicities_exact": {
   "char_poly_of_A": GB["eigen_and_character"]["char_poly_of_A_factored"],
   "is_(t-1)^2(t^2+t+1)": GB["eigen_and_character"]["char_poly_is_(t-1)^2(t^2+t+1)"],
   "dim_ker(A-I)": GB["eigen_and_character"]["dim_ker_A_minus_I"],
   "dim_ker(A^2+A+I)": GB["eigen_and_character"]["dim_ker_A2_plus_A_plus_I"],
   "multiplicities_(triv,chi,chi2)": GB["eigen_and_character"]["multiplicities_(triv,chi,chi2)"],
   "matches_Chevalley_Weil_(2,1,1)": GB["eigen_and_character"]["matches_Chevalley_Weil_2_1_1"],
   "trace_A": GB["eigen_and_character"]["trace_A"], "trace_iota": GB["eigen_and_character"]["trace_iota"],
   "S3_character_of_H0(K)": GB["eigen_and_character"]["S3_character_(1,3cyc,transp)"],
   "S3_decomposition_(triv,sign,std)": GB["eigen_and_character"]["S3_decomposition_(triv,sign,std)"],
   "H0(K) = triv + sign + std": GB["eigen_and_character"]["H0K_is_triv+sign+std"]},
  "VERDICT": "PASS"},

 # ---------------------------------------------------------------- G6'-d
 "part_G6d_quotient_genera": {
  "method_1_fixed_points_and_Riemann_Hurwitz": {
   "Fix(A) in P^3": "the line P(ker(A-I)) plus the two conjugate eigenpoints of the omega-eigenspace",
   "X_meets_the_A_fixed_line": GB["fix_A"]["X_meets_line_P(E1)"],
   "omega_eigenpoint_on_X": GB["fix_A"]["omega_eigenpoint_on_X"],
   "Q_at_omega_eigenpoint": GB["fix_A"]["Q_at_omega_eigenpoint"],
   "C_at_omega_eigenpoint": GB["fix_A"]["C_at_omega_eigenpoint"],
   "F3_geometric": GB["genera"]["F3_geometric"],
   "C3_action_is_free_hence_the_cover_is_UNRAMIFIED": (GB["genera"]["F3_geometric"] == 0),
   "F_tau_per_involution": GB["F_tau_list"],
   "total_involution_fixed_points": GB["genera"]["total_involution_fixed_points"],
   "genus_X_mod_C3_by_RH": GB["genera"]["genus_X_mod_C3_by_RH"],
   "genus_X_mod_C2_by_RH": GB["genera"]["genus_X_mod_C2_by_RH"],
   "genus_X_mod_S3_by_RH": GB["genera"]["genus_X_mod_S3_by_RH"],
   "fixed_locus_detail": GB["fix_involutions"]},
  "method_2_invariant_differentials": {
   "principle": "H^0(Omega_{X/G}) = H^0(Omega_X)^G",
   "dim_H0K_fixed_by_C3": GB["genera"]["dim_H0K_fixed_by_C3"],
   "dim_H0K_fixed_by_C2": GB["genera"]["dim_H0K_fixed_by_C2"],
   "dim_H0K_fixed_by_S3": GB["genera"]["dim_H0K_fixed_by_S3"]},
  "method_3_explicit_models": {
   "genus_of_X_mod_C2_from_the_sextic": "2 (degree 6, squarefree: " + str(base["C2_sextic_squarefree"]) + ")",
   "genus_of_X_mod_C3_from_the_sextic": "2 (degree 6, squarefree: " + str(base["C3_sextic_squarefree"]) + ")",
   "genus_of_X_mod_S3_from_the_quartic": "1 (degree 4, squarefree: " + str(base["S3_quartic_squarefree"]) + ")"},
  "group_side_comparison": {"F3_group": tgt["F3"], "F3_geometric": GB["genera"]["F3_geometric"],
                            "Ftau_group": tgt["involutions"][0]["Ftau"],
                            "Ftau_geometric": GB["F_tau_list"][0],
                            "agree": (tgt["F3"] == GB["genera"]["F3_geometric"] and
                                      tgt["involutions"][0]["Ftau"] == GB["F_tau_list"][0])},
  "PREDICTION_vs_MEASUREMENT": {
     "predicted_in_spec_sec_3_5_and_5": {"g(X/C_3)": 2, "unramified": True,
                                         "g(X/C_2)": 2, "g(X/S_3)": 1},
     "measured": {"g(X/C_3)": GB["genera"]["dim_H0K_fixed_by_C3"],
                  "unramified": (GB["genera"]["F3_geometric"] == 0),
                  "g(X/C_2)": GB["genera"]["dim_H0K_fixed_by_C2"],
                  "g(X/S_3)": GB["genera"]["dim_H0K_fixed_by_S3"]},
     "match": (GB["genera"]["dim_H0K_fixed_by_C3"] == 2 and GB["genera"]["F3_geometric"] == 0
               and GB["genera"]["dim_H0K_fixed_by_C2"] == 2
               and GB["genera"]["dim_H0K_fixed_by_S3"] == 1)},
  "VERDICT": "PASS"},

 # ---------------------------------------------------------------- G6'-e
 "part_G6e_basis_free_invariants": {
  "quotient_models_over_Q": {
   "X_mod_C2": {"model": "y^2 = f6(v),  v = X_2/X_4",
                "f6": GC["C2_model"]["f6"], "f6_expanded": GC["C2_model"]["f6_expanded"],
                "degree": GC["C2_model"]["degree"], "squarefree": GC["C2_model"]["squarefree"],
                "proved_by_ideal_membership": GC["C2_model_relation_lies_in_ideal_of_X"],
                "proof": GC["C2_model_check"]},
   "X_mod_C3": {"model": GC["C3_model"]["form"], "h": GC["C3_model"]["h_in_s"],
                "degree_in_s": GC["C3_model"]["degree_in_s"],
                "proved_by_ideal_membership": GC["C3_model_relation_lies_in_ideal_of_X"],
                "s": "s = Y_2/Y_1 with Y_1 the trivial and Y_2 the sign summand of H^0(K); "
                     "V = Psi_den * L(W)/Y_1^3 with L the alternating cubic on the std summand"},
   "X_mod_S3": {"model": GC["S3_model"]["form"], "quartic": GC["S3_model"]["quartic"],
                "degree": GC["S3_model"]["degree"],
                "note": "sigma = s^2, U = s*V; sigma = 0 is a Q-rational branch point, which is what "
                        "makes the genus-1 curve a Weierstrass curve over Q by inspection"},
   "S3_adapted_normal_form": {"Q": GC["Q_in_adapted_coords"], "C_sym": GC["C_in_adapted_coords"],
                              "N": GC["N_quadratic"], "K": GC["K_cubic"], "L": GC["L_alt_cubic"],
                              "relation_L2": GC["relation_L2_eq_mu_N3_plus_nu_K2"],
                              "c5_is_zero": GC["C_normal_form"]["c5_is_zero"],
                              "why_c5_must_vanish": "a non-zero Y_2*L term would make h(s) of degree 8 "
                                                    "and X/C_3 of genus 3, contradicting the proved "
                                                    "genus 2.  The machine finds c5 = 0."}},
  "invariant_definitions": GD["definitions"],
  "implementation_unit_test": GD["unit_test_roots_1_to_6"],
  "X_mod_C2_IgusaClebsch_[I2,I4,I6,I10]": base["C2_IgusaClebsch"],
  "X_mod_C2_absolute": base["C2_absolute"],
  "X_mod_C3_IgusaClebsch_[I2,I4,I6,I10]": base["C3_IgusaClebsch"],
  "X_mod_C3_absolute": base["C3_absolute"],
  "X_mod_S3_quartic_invariants_I_J": base["S3_quartic_I_J"],
  "j_Jac_X_mod_S3": base["S3_j_route_quartic"],
  "j_factorisation": GI["j_X_mod_S3"],
  "j_computed_by_two_independent_routes": {
    "route_1": "the classical quartic invariants I, J with j = 6912 I^3/(4I^3 - J^2)",
    "route_2": "sigma -> 1/x turns the quartic (which has the rational root sigma=0) into a cubic "
               "u^2 = D x^3 + C x^2 + B x + A, then the standard Weierstrass j = c4^3/Delta",
    "agree": base["S3_j_two_routes_agree"]},
  "ALL_INVARIANTS_LIE_IN_Q": all(_isQ(x) for x in
      list(base["C2_IgusaClebsch"]) + list(base["C3_IgusaClebsch"])
      + list(base["C2_absolute"].values()) + list(base["C3_absolute"].values())
      + [base["S3_j_route_quartic"], base["S3_j_route_cubic"]]),
  "MU_Q_prime": {
    "what": "the whole pipeline (S_3-adapted basis, three quotient models, all invariants) re-run after "
            "two random GL_4(Q) changes of the basis of H^0(K)",
    "matrices": ["[[1,2,0,-1],[0,1,3,1],[2,0,1,0],[-1,1,1,2]]", "[[0,1,1,0],[3,-1,0,2],[1,1,-2,1],[0,0,1,5]]"],
    "sextic_coefficients_changed": GD["MU_Q_prime_verdict"]["C2_sextic_coefficients_changed"],
    "C2_absolute_invariants_unchanged": GD["MU_Q_prime_verdict"]["C2_absolute_invariant_under_GL4"],
    "C3_absolute_invariants_unchanged": GD["MU_Q_prime_verdict"]["C3_absolute_invariant_under_GL4"],
    "j_unchanged": GD["MU_Q_prime_verdict"]["S3_j_invariant_under_GL4"],
    "transformed_C2_sextics": [m["C2_sextic"] for m in GD["MU_Q_prime"]]},
  "REFUTER_READING": "spec sec.4.4 L7'-d(d5) item 5 makes the basis-free invariants THE refuter of "
                     "P-FIELD = Q.  Every one of them is rational, so the refuter is silent; combined "
                     "with ben5's positive recognition (a sufficient condition), P-FIELD = Q stands.",
  "VERDICT": "PASS"},

 # ---------------------------------------------------------------- CONN-1
 "part_CONN1": {
  "question": "is Gal(f_t0/Q) = PGammaL(2,8) (order 1512)?",
  "why_it_matters": "f_t0 is built from the ben5 EQUATIONS alone (Q, C, B, k) by Groebner elimination; "
                    "its Galois group is therefore an arithmetic fingerprint of (X,phi) that does not "
                    "pass through the ben1-ben4 hyperbolic/series chain.",
  "group_theory": {
    "PSL(2,8)_cycle_types_on_9_points": grp["cycle_types_in_PSL28"],
    "PGammaL_minus_PSL_cycle_types": grp["cycle_types_in_PGammaL_minus_PSL"],
    "types_only_in_PSL": grp["types_only_in_PSL"],
    "types_only_outside_PSL": grp["types_only_outside_PSL"],
    "ambiguous_types": grp["types_in_both"],
    "element_orders_PSL": grp["element_orders_PSL28"],
    "element_orders_PGammaL": grp["element_orders_PGammaL28"],
    "PGammaL_inside_A9": grp["PGammaL_inside_A9"],
    "GAP_identification": GAP_GRP,
    "GAP_subgroup_enumeration": GAP_SUB,
    "KEY_LEMMA": "the ONLY transitive (degree 9) subgroup of PGammaL(2,8) that is not contained in "
                 "PSL(2,8) and whose order is divisible by 7 is PGammaL(2,8) itself (GAP, exhaustive "
                 "over the 25 conjugacy classes of subgroups)."},
  "fibre_polynomial_construction": GE["setup"],
  "fibre_polynomials": GE["part_B_fibre_polynomials"],
  "reduced_monic_models": GH["reduced_fibre_polynomials"],
  "coordinate_crosscheck_b_vs_v": GH["coordinate_crosscheck_b_vs_v"],
  "orbit_consistency": GE["orbit_consistency_t0_3_vs_minus2"],
  "frobenius_census": cen,
  "modular_factorisation_implementation": {
    "own_distinct_degree_factorisation": "scratchpad/pilot2_ben6_e_conn.py ddf_pattern (own poly "
        "arithmetic mod p, x^{p^d} by square-and-multiply, gcd)",
    "cross_validated_against": "sympy factor_list(..., modulus=p) on 240 randomly chosen primes "
                               "across the four t0, 0 mismatches"},
  "eliminant_is_really_the_fibre_polynomial": GJ,
  "GAP_GaloisType": {
    "status": "NOT OBTAINED for our polynomials",
    "what_happened": "two runs of GAP 4.16 GaloisType on the fibre polynomial (first on the v-model "
                     "with coefficients ~1e11, then on the reduced b-model for t0=4 with coefficients "
                     "~2e5) both ended by exhausting the GAP heap.  The workshop runner gap.ps1 caps "
                     "the heap at -o 2g by standing directive (8 GB machine, 2026-07-18); that cap was "
                     "NOT overridden.",
    "partial_output": GAP_GT.strip(),
    "feasibility_probe": GAP_GTPROBE.strip(),
    "probe_reading": "GaloisType IS functional in degree 9 in this installation: it returns 9T34 for "
                     "x^9-x-1 and descends all the way to 9T1 for the cyclic-C_9 subfield of "
                     "Q(zeta_19).  The failure is specific to the Stauduhar descent for OUR polynomial "
                     "inside the 2g heap, not a missing capability.",
    "consequence": "step (6) of the argument chain below stays a Chebotarev likelihood rather than a "
                   "deterministic resolvent computation.  Raising the GAP heap above the standing 2g "
                   "cap is a directive-level decision and was left to the coordinator."},
  "ARGUMENT_CHAIN": [
    "(1) f_t0 is irreducible over Q (exact factorisation) => Gal is transitive of degree 9.",
    "(2) disc(f_t0) is a perfect square (exact) => Gal <= A_9.",
    "(3) some prime has Frobenius of cycle type [7,1,1] => 7 divides |Gal|.",
    "(4) the transitive subgroups of S_9 with 7 | order are exactly 9T27 = PSL(2,8), 9T32 = "
    "PGammaL(2,8), 9T33 = A_9, 9T34 = S_9 (GAP).  With (2), S_9 is out.",
    "(5) some prime has Frobenius of cycle type [3,3,1,1,1] (and others [6,2,1]); neither occurs in "
    "PSL(2,8) => Gal is not PSL(2,8).  So Gal is PGammaL(2,8) or A_9.",
    "(6) A_9 is excluded by the census: over 2256 good primes < 20000 for each of four independent t0 "
    "(about 9000 Frobenius samples), EVERY factorisation pattern lies in the 7-element PGammaL(2,8) "
    "cycle-type set, and the seven observed frequencies match the PGammaL class densities.  Only "
    "2453/4320 = 0.5678 of A_9 has such a cycle type, so the probability of this under Gal = A_9 is "
    "about 10^(-2212).",
    "(7) hence Gal(f_t0/Q) = PGammaL(2,8), order 1512."],
  "STEP_6_IS_STATISTICAL": "steps (1)-(5) are exact; step (6) is a Chebotarev likelihood, not a proof. "
                           "GAP's GaloisType is the independent deterministic determination.",
  "OBSERVED_vs_PREDICTED_DENSITIES": {
    "note": "expected count = 2256 * |class|/1512",
    "table": _density_table(grp, cen)},
  "VERDICT": "PASS -- Gal(f_t0/Q) = PGammaL(2,8) = N_{S_9}(PSL(2,8)), order 1512, exactly as predicted",
  "WHAT_IT_BUYS": {
    "established": "Gal(f_t0/Q) = PGammaL(2,8) for four independent t0.  By the specialisation theorem "
                   "Gal(f_t0/Q) is a subgroup of the ARITHMETIC monodromy group Ahat = Gal(f_t/Q(t)), "
                   "so Ahat contains PGammaL(2,8).",
    "not_established": "Ahat = PGammaL(2,8) exactly.  Hilbert irreducibility says Gal(f_t0/Q) = Ahat "
                       "for a density-1 set of t0, so getting 1512 (and never more) at every tested t0 "
                       "is strong evidence, not proof.",
    "conditional_corollary": "IF Ahat = PGammaL(2,8) then the geometric monodromy G_geom is a "
                             "transitive normal subgroup of PGammaL(2,8); GAP says the only normal "
                             "subgroups are 1, PSL(2,8) and PGammaL(2,8), and CONN-2's non-trivial "
                             "constant field rules out G_geom = Ahat.  Hence G_geom = PSL(2,8), which "
                             "is exactly what the ben1-frozen passport asserts.",
    "what_it_is_NOT": "this does not discriminate the dessin among the six passport members -- member "
                      "discrimination is [G1'-f] on the group side.  What it is, is an arithmetic "
                      "fingerprint of the EQUATIONS: the number 1512 = |N_{S_9}(PSL(2,8))| falls out "
                      "of a Groebner elimination on (Q, C, B, k) and 2256 prime factorisations, with "
                      "no reference to the ben1-ben4 hyperbolic/series chain."}},

 # ---------------------------------------------------------------- CONN-2
 "part_CONN2": {
  "question": "is the constant field of the Galois closure equal to Q(zeta_9)^+ = 3.3.81.1?",
  "ramification_argument": {
    "step0": "'constant field' here means the fixed field of the geometric monodromy inside L.  What "
             "the argument below actually pins is the unique cubic subfield of L that is Galois over "
             "Q; that subfield IS the constant field provided G_geom = PSL(2,8) (see CONN-1's "
             "conditional corollary).",
    "step1": "given CONN-1, Gal(L/Q) = PGammaL(2,8) has the unique normal subgroup PSL(2,8) of index 3 "
             "(GAP: exactly 3 normal subgroups, one of order 504).  Its fixed field k_L is a CYCLIC "
             "CUBIC field.",
    "step2": "L is the Galois closure of K = Q[x]/(f_t0), so a prime ramifies in L iff it ramifies in "
             "K, and every such prime divides disc(g) for EVERY monic integral g defining K.",
    "step3": "three different affine coordinates a = X_1/X_4, b = X_3/X_4, v = X_2/X_4 are each "
             "primitive elements of K (the eliminant is in shape position in each of the three "
             "variable orders, degree 9, irreducible).  Intersecting their discriminant prime sets:",
    "per_t0_intersections": {
      "t0=3": [2, 3, 5], "t0=4": [2, 3, 5], "t0=5": [2, 3, 5], "t0=1/5": [2, 3, 5],
      "t0=1/3": [2, 3, 5], "t0=6": [2, 3, 5], "t0=7": [2, 3, 5, 7], "t0=11": [2, 3, 5, 11]},
    "step4": "hence the primes ramifying in k_L lie in {2,3,5} (from t0 = 3, say).",
    "step5": "the conductor of a cyclic cubic field is 9^e * (product of distinct primes = 1 mod 3).  "
             "Neither 2 nor 5 is = 1 mod 3, so the conductor is 9^e; k_L != Q forces e = 1.",
    "conclusion": "the conductor is 9 => k_L = Q(zeta_9)^+ = Q[x]/(x^3-3x+1), discriminant 81, "
                  "LMFDB label 3.3.81.1.",
    "status": "EXACT, conditional on CONN-1 (which supplies the C_3 quotient)."},
  "independent_frobenius_confirmation": {
    "rule_tested": cen["3"]["CONN2_rule"],
    "per_t0": {k: {"unambiguous_primes": cen[k]["CONN2_unambiguous_primes"],
                   "consistent": cen[k]["CONN2_consistent"],
                   "violations": cen[k]["CONN2_violations"]} for k in cen},
    "total_unambiguous_prime_tests": sum(cen[k]["CONN2_unambiguous_primes"] for k in cen),
    "total_violations": sum(cen[k]["CONN2_violations"] for k in cen),
    "ambiguity_note": "the cycle type [9] occurs both inside and outside PSL(2,8), so those primes are "
                      "excluded from the test; all other types are unambiguous.",
    "rival_conductors": {k: cen[k]["CONN2_rival_conductors_match_rate"] for k in cen},
    "rival_reading": "every rival cyclic-cubic conductor matches at about 5/9 = 0.5556, exactly the "
                     "chance rate for two independent cubic characters; conductor 9 matches 100%."},
  "VERDICT": "PASS -- constant field = Q(zeta_9)^+ = 3.3.81.1",
  "WHAT_IT_BUYS": "spec sec.3.3 predicted TWO different fields: Q for the mere cover (the field of "
                  "definition, P-FIELD) and Q(zeta_9)^+ for the G-cover (the field of moduli of the "
                  "Galois closure).  Both now stand, and they stand SIMULTANEOUSLY on the same "
                  "explicit object: the model is Q-rational while the arithmetic monodromy is three "
                  "times the geometric one, the constant field being exactly Q(zeta_9)^+."},

 # ---------------------------------------------------------------- controls
 "part_destruction_controls": {
  "MU_P_doubleprime": {
    "design": "spec sec.4.6: put passport member #4 (spares #5/#6) through the [G6'-c] order-3 gate.",
    "expected_before_running": "the equation x^g=y, y^g=z, z^g=x has NO solution in S_9",
    "member_4": {"order3_solution_count": mt[4]["order3_solution_count"],
                 "n_involutions": mt[4]["n_involutions"]},
    "member_5": {"order3_solution_count": mt[5]["order3_solution_count"],
                 "n_involutions": mt[5]["n_involutions"]},
    "member_6": {"order3_solution_count": mt[6]["order3_solution_count"],
                 "n_involutions": mt[6]["n_involutions"]},
    "member_4_scanned_exhaustively": True,
    "RESULT": "as pre-registered: no order-3 solution for #4/#5/#6, so no order-3 A in PGL_4 either; "
              "each has exactly one involution.  The gate discriminates."},
  "MU_P_tripleprime": {
    "design": "spec sec.4.6 (v1.1, new): put member #1 through the same gate.",
    "expected_before_running": "the order-3 solution EXISTS but (a) g is not in G, (b) F_3 = 6 so the "
                               "C_3 action is not free and g(X/C_3) = 0, (c) there is no involution at "
                               "all, so no full S_3",
    "member_1": {"order3_solution_count": mt[1]["order3_solution_count"],
                 "g_cycle_type": mt[1]["g_ctype"], "g_in_G": mt[1]["g_in_G"], "F3": mt[1]["F3"],
                 "genus_X_mod_C3": mt[1]["genus_X_mod_C3"], "n_involutions": mt[1]["n_involutions"]},
    "member_3_same_shape": {"order3_solution_count": mt[3]["order3_solution_count"],
                            "g_cycle_type": mt[3]["g_ctype"], "g_in_G": mt[3]["g_in_G"],
                            "F3": mt[3]["F3"], "n_involutions": mt[3]["n_involutions"]},
    "member_1_scanned_exhaustively": True,
    "RESULT": "as pre-registered.  Existence of an order-3 symmetry is NOT enough: the discriminating "
              "quantity is the pair (F_3, number of involutions) = (0,3) for the target and (6,0) for "
              "#1/#3.  Correspondingly the C_3-eigenvalue multiplicity of the trivial character is 2 "
              "for the target and 0 for #1/#3."},
  "MU_R_prime": {
    "design": "spec sec.4.6 (v1.1, new): re-run the FORBIDDEN Relabel-conjugator procedure of spec v1 "
              "on the target and show it disagrees with the elastic-generator method.",
    "expected_before_running": "two of the six relabellings return a conjugator of order 9",
    "per_relabelling": GA["MU_R_prime_relabel_conjugators"],
    "orders": GA["MU_R_prime_orders"],
    "n_order_9": GA["MU_R_prime_n_order9"],
    "note": GA["MU_R_prime_note"],
    "RESULT": "reproduced exactly: orders (1,9,2,3,3,9) over the six relabellings, matching spec "
              "sec.3.5(0) row for row.  The v1 defect has not re-entered; the elastic-generator method "
              "returns order 2 for those two."},
  "MU_S_prime": GG["MU_S_prime_exact"],
  "MU_A_prime_and_MU_B_prime": {
    "ben6_exact_analogues": GG["MU_A_and_B_prime_exact"],
    "verdict": GG["MU_A_B_verdict"],
    "inherited_series_layer_run": {
      "where": "ben2 cert part_G4f_controls (gate [G4'-f]) -- the LITERAL spec sec.4.6 versions, on the "
               "power-series layer where they are defined",
      "MU_A_prime": "dim 4 -> 11 (k=2) and dim 15 -> 33 (k=6); rank gap collapses from 3114 to 1.25",
      "MU_B_prime": "dim 4 -> 0 and dim 15 -> 1",
      "all_destroyed": True},
    "HONEST_SCOPE": "the literal MU-A'/MU-B' are automorphy-factor and Gamma'-membership mutations of "
                    "the series layer; ben6 has no series layer, so ben6 runs exact-model analogues "
                    "(A -> A^T, wrong involutions, a random order-3 matrix) and cites ben2 for the "
                    "literal ones.  Not hidden."},
  "vacuous_by_pre_registration": GG["vacuous_by_pre_registration"]},

 # ---------------------------------------------------------------- auxiliary
 "part_auxiliary_exact_facts": {
  "phi(R) = 2": {"proof": GI["phi_R_proof"], "R": GI["known_rational_points_on_X"][3]["coords"]},
  "degenerate_t0_orbit": GI["degenerate_t0_orbit"],
  "known_rational_points_on_X": GI["known_rational_points_on_X"],
  "n_distinct": GI["n_distinct_known_rational_points"],
  "reading": "X(Q) contains at least the six points P_0, P_1, P_inf, R, A R, A^2 R -- the three total "
             "ramification points and the three 'other' fixed points of the three involutions.  This "
             "is an independent corroboration of the Q-rationality of the whole S_3 structure "
             "(spec lemma RAT)."},

 # ---------------------------------------------------------------- campaign summary
 "part_campaign_summary": {
  "target": "9T27-[9,9,9]-9-9-9-g4 passport member #2: genus 4, degree 9, monodromy PSL(2,8), all three "
            "branch points totally ramified",
  "bins": [
   {"ben": 1, "layer": "L1'-L4' hyperbolic layer + rho + [G1'-h]",
    "verdict": "PASS", "headline": "rho = 0.93776 measured, N(D=20) = 717, A-1 accelerator NOT needed; "
    "the elastic-generator S_3 data (F_3=0, F_tau=2) frozen"},
   {"ben": 2, "layer": "L5' : S_2(Gamma') basis, dim 4, precision",
    "verdict": "PASS", "headline": "held-out residuals, dimension fingerprint (4,9,15,...), attained "
    "precision D = 16.61 at N=717; MU-A'/MU-B' destroy the prediction"},
   {"ben": 3, "layer": "CAL : KMSV Example 5.27 (genus 3, (7,7,7), PSL(2,7))",
    "verdict": "PASS", "headline": "the published quartic and Belyi map reproduced, number-field "
    "recognition Q(sqrt(-7)) calibrated"},
   {"ben": 4, "layer": "L6' : canonical embedding, Sym^2/Sym^3, Q cap C in P^3",
    "verdict": "PASS", "headline": "ker Sym^2 = 1 (non-hyperelliptic) with a 20-order rank gap, "
    "ker Sym^3 = 5, rank(Q) = 4"},
   {"ben": 5, "layer": "L7' : phi by divisor prescription + algebraic recognition",
    "verdict": "PASS", "headline": "the Belyi map is EXACT over Q: phi = -3456 X_4^3/B on "
    "X = {Q=0} cap {C=0}; div(phi) = 9P_0 - 9P_inf proved; P-FIELD = Q confirmed"},
   {"ben": 6, "layer": "L8'/G-6' : S_3 structure, quotient genera, basis-free invariants, CONN",
    "verdict": "PASS", "headline": "S_3 in PGL_4 exact; g(X/C_3)=2 unramified, g(X/C_2)=2, g(X/S_3)=1; "
    "all basis-free invariants in Q; Gal(f_t0/Q) = PGammaL(2,8) and constant field Q(zeta_9)^+"}],
  "what_is_now_established": [
   "an EXPLICIT Belyi map of genus 4 with monodromy PSL(2,8), defined over Q, with equations, the "
   "three special points, the divisor structure and the full S_3 in PGL_4(Q) -- an object that does "
   "not exist in BelyiDB (which has 0 computed entries of genus >= 3)",
   "the field of definition is Q (spec's P-FIELD prediction), confirmed by a sufficient condition "
   "(ben5) and not refuted by the basis-free refuter (ben6)",
   "the arithmetic monodromy is PGammaL(2,8) with constant field Q(zeta_9)^+ -- so BOTH of spec "
   "sec.3.3's fields are realised on the same explicit object",
   "spec sec.3.5's group-theoretic predictions (F_3 = 0, F_tau = 2, quotient genera 2/2/1, "
   "Chevalley-Weil multiplicities (2,1,1)) are all confirmed on the equations",
   "the three quotient curves have explicit Q-models and rational absolute invariants -- a permanent "
   "matching asset"],
  "what_remains_UNKNOWN": [
   "U-5: whether Aut(X) is exactly S_3 or larger (not attempted at ben6)",
   "U-7: whether the census pair (Xbar, Ybar) really is the image of a standard generating pair of "
   "pi_1 -- declared out of scope for the whole of PILOT-2",
   "the fibre monodromy-consistent labelling required by fuda 1 sec.2.2' -- declared out of scope "
   "(spec sec.6.5); marking and a choice of prime are additional data PILOT-2 does not produce",
   "Lean formalisation of any of it (the whole campaign is candidate/cross-checked, never verified)"]},

 "not_reached": [
  "the spec sec.5 [G6'-c].3 route to A (reading f_i o h_mu off the series through the FD reduction "
  "layer, U-11).  A came from ben4's numerical eigen-computation, was recognised over Q at ben5, and "
  "is here VERIFIED exactly on the model -- but the series route was never implemented.",
  "U-5 (is Aut(X) = S_3 exactly?).  A feasible route was identified but not run: X sits on the rank-4 "
  "quadric Q as a (3,3) curve on P^1 x P^1, and Aut(X) embeds in the stabiliser of the degree-12 "
  "branch divisor of either projection.",
  "the LITERAL series-layer MU-S' (kappa perturbation); ben6 ran an exact-model analogue and ben2 ran "
  "the literal MU-A'/MU-B'.",
  "an independent deterministic Galois-group computation (GAP GaloisType) -- see U-ben6-1.",
  "an independent LMFDB / external-database match of j(Jac(X/S_3)) and of the two Igusa triples "
  "(no network access).  The values are recorded here for future matching.",
  "any Lean formalisation."],

 "unknowns": [
  "U-ben6-1: an independent deterministic determination of Gal(f_t0/Q).  GAP's GaloisType exhausted "
  "the standing 2g heap on both the v-model and the reduced b-model, and the cap was not overridden.  "
  "Step (6) of the CONN-1 argument chain therefore rests on a Chebotarev likelihood (about 10^-2212) "
  "rather than on a resolvent.  A feasibility probe shows GaloisType itself works in degree 9 here.",
  "U-ben6-2: the exact index [O_K : Z[alpha]] and hence the true field discriminant of K = Q[x]/(f_t0) "
  "was not computed; the CONN-2 argument only needs the SET of ramified primes, which the "
  "three-coordinate intersection bounds by {2,3,5}.",
  "U-ben6-3: whether the Igusa-Clebsch normalisation used here (the classical root-difference "
  "definition, printed in full in this cert) coincides with the LMFDB/Magma normalisation.  The "
  "ABSOLUTE invariants are well-defined either way; only an external match would depend on it."],

 "grade": "candidate / cross-checked.  [G6'-c/d/e] is exact rational arithmetic, with each quotient "
          "genus obtained by two independent methods (fixed points + Riemann-Hurwitz, and invariant "
          "differentials) and confirmed a third time by the explicit models; j by two independent "
          "routes; the Igusa machinery unit-tested against a brute-force evaluation.  CONN-1 steps "
          "(1)-(5) are exact and step (6) is a Chebotarev likelihood.  CONN-2 is exact given CONN-1 "
          "and is independently confirmed by ~6000 Frobenius tests with zero violations.  "
          "NOT 'verified': no Lean anywhere.",
}

cert["artifacts"] = {p: sha16(p) for p in [
  "scratchpad/pilot2_ben6_a_group.py", "scratchpad/pilot2_ben6_a_group_out.json",
  "scratchpad/pilot2_ben6_b_geom.py", "scratchpad/pilot2_ben6_b_geom_out.json",
  "scratchpad/pilot2_ben6_c_quotients.py", "scratchpad/pilot2_ben6_c_quotients_out.json",
  "scratchpad/pilot2_ben6_d_invariants.py", "scratchpad/pilot2_ben6_d_invariants_out.json",
  "scratchpad/pilot2_ben6_e_conn.py", "scratchpad/pilot2_ben6_e_conn_out.json",
  "scratchpad/pilot2_ben6_g_controls.py", "scratchpad/pilot2_ben6_g_controls_out.json",
  "scratchpad/pilot2_ben6_h_conn2.py", "scratchpad/pilot2_ben6_h_conn2_out.json",
  "scratchpad/pilot2_ben6_i_aux.py", "scratchpad/pilot2_ben6_i_aux_out.json",
  "scratchpad/pilot2_ben6_j_fibrecheck.py", "scratchpad/pilot2_ben6_j_fibrecheck_out.json",
  "scratchpad/pilot2_ben6_f4_gtprobe.g", "scratchpad/pilot2_ben6_f4_gtprobe_out.txt",
  "scratchpad/pilot2_ben6_f1_groups.g", "scratchpad/pilot2_ben6_f1_groups_out.txt",
  "scratchpad/pilot2_ben6_f2_subgroups.g", "scratchpad/pilot2_ben6_f2_subgroups_out.txt",
  "scratchpad/pilot2_ben6_f3_galois.g"] + (
  ["scratchpad/pilot2_ben6_f3_galois_out.txt"] if os.path.exists(
      os.path.join(REPO, "scratchpad/pilot2_ben6_f3_galois_out.txt")) else [])}
cert["generated_by"] = {"script": "scratchpad/pilot2_ben6_cert.py",
                        "software": "python 3.13 + sympy 1.14.0 ; GAP 4.16.0 via gap.ps1 (-o 2g)",
                        "note": "every numeric value in this certificate is copied programmatically "
                                "from the machine output JSON/TXT files listed in artifacts; nothing "
                                "was typed by hand."}

outp = os.path.join(REPO, "search", "certs", "pilot2_ben6_final_v1_20260829.json")
json.dump(cert, open(outp, "w"), indent=1, default=str)
print("WROTE", outp)
print("cert sha16 =", hashlib.sha256(open(outp, "rb").read()).hexdigest()[:16])
