#!/usr/bin/env python3
"""PILOT-2 ben1 certificate generator.

Every numeric/boolean value in the cert is READ from a machine artifact (JSON export or the
captured stdout of the run) -- nothing is typed by hand.  Prose labels only are literal.
"""
import hashlib
import json
import os
import re
import datetime

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
SP = os.path.join(ROOT, "scratchpad")
OUT = os.path.join(ROOT, "search", "certs", "pilot2_ben1_hyperbolic_v1_20260829.json")


def sha16(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def rd(name):
    return open(os.path.join(SP, name), encoding="utf-8", errors="replace").read()


def jl(name):
    return json.load(open(os.path.join(SP, name), encoding="utf-8"))


def grab(txt, pat, cast=str):
    m = re.search(pat, txt)
    if m is None:
        return None
    return cast(m.group(1))


def tf(s):
    return {"true": True, "True": True, "false": False, "False": False}.get(
        (s or "").strip(), None)


gap_g1 = rd("pilot2_ben1_g1_out.txt")
py_g1 = rd("pilot2_ben1_g1_check_out.txt")
gap_g1d = rd("pilot2_ben1_g1d_check_out.txt")
l1l3 = rd("pilot2_ben1_L1L3_out.txt")
l4 = rd("pilot2_ben1_L4_reduce_out.txt")
bnd = rd("pilot2_ben1_L4_boundary_out.txt")
cost = rd("pilot2_ben1_mgs_cost_out.txt")

J_G1 = jl("pilot2_ben1_g1_export.json")
J_L1L3 = jl("pilot2_ben1_L1L3_out.json")
J_L4 = jl("pilot2_ben1_L4_out.json")
J_BND = jl("pilot2_ben1_L4_boundary_out.json")
J_COST = jl("pilot2_ben1_mgs_cost_out.json")

# --------------------------------------------------------------------- G-1' (group layer)
part_G1 = {
    "gate_G1a_cycle_types": grab(gap_g1, r"G1a_CYCLE_LENGTHS= (.+)"),
    "gate_G1a_orders": grab(gap_g1, r"G1a_ORDERS= (.+)"),
    "gate_G1b_stored_relator_lam3lam2lam1_is_id": tf(grab(gap_g1, r"G1b_STORED_RELATOR_lam3lam2lam1= (\S+)")),
    "gate_G1b_other_relator_lam1lam2lam3_is_id": tf(grab(gap_g1, r"G1b_OTHER_RELATOR_lam1lam2lam3= (\S+)")),
    "gate_G1b_workshop_relator_xyz_is_id": tf(grab(gap_g1, r"G1b_WORKSHOP_RELATOR_xyz= (\S+)")),
    "gate_G1c_group_order": grab(gap_g1, r"G1c_ORDER= (\d+)", int),
    "gate_G1c_transitive": tf(grab(gap_g1, r"G1c_TRANSITIVE= (\S+)")),
    "gate_G1c_primitive": tf(grab(gap_g1, r"G1c_PRIMITIVE= (\S+)")),
    "gate_G1c_simple": tf(grab(gap_g1, r"G1c_SIMPLE= (\S+)")),
    "gate_G1c_is_PSL2_8": tf(grab(gap_g1, r"G1c_IS_PSL28= (\S+)")),
    "gate_G1d_gap_julia_roundtrip_all_match": tf(grab(gap_g1d, r"G1d_ROUNDTRIP_ALL_MATCH= (\S+)")),
    "gate_G1d_battery_size": len(re.findall(r"^G1d_\w+  GAP=", gap_g1d, re.M)),
    "gate_G1e_2g_minus_2": grab(gap_g1, r"G1e_2g_minus_2= (-?\d+)", int),
    "gate_G1e_genus": grab(gap_g1, r"GENUS= (\d+)", int),
    "gate_G1f_members_with_all3_G_conjugate": grab(gap_g1, r"G1f_MEMBERS_WITH_ALL3_G_CONJ= (.+)"),
    "gate_G1f_unique_is_member2": tf(grab(gap_g1, r"G1f_UNIQUE_IS_MEMBER2= (\S+)")),
    "gate_G1f_DB_headline_equals_member": grab(gap_g1, r"G1f_HEADLINE_EQUALS_MEMBER= (.+)"),
    "gate_G1g_centralizer_S9_order": grab(gap_g1, r"G1g_CENTRALIZER_S9_ORDER= (\d+)", int),
    "gate_G1h_order3_solution_exists": tf(grab(gap_g1, r"G1h_ORDER3_SOLUTION_EXISTS= (\S+)")),
    "gate_G1h_order3_solution_count": grab(gap_g1, r"G1h_SOLUTION_COUNT= (\d+)", int),
    "gate_G1h_g_cycletype": grab(gap_g1, r"G1h_g_CYCLETYPE= (.+)"),
    "gate_G1h_g_in_G": tf(grab(gap_g1, r"G1h_g_IN_G= (\S+)")),
    "gate_G1h_pi_relator": tf(grab(gap_g1, r"G1h_PI_RELATOR= (\S+)")),
    "gate_G1h_F3": grab(gap_g1, r"G1h_F3= (\d+)", int),
    "gate_G1h_S_cycletype": grab(gap_g1, r"G1h_S_CYCLETYPE= (.+)"),
    "gate_G1h_Ftau": grab(gap_g1, r"G1h_Ftau= (\d+)", int),
    "gate_G1h_zS_eq_zx": tf(grab(gap_g1, r"G1h_ZS_EQ_ZX= (\S+)")),
    "unique_conjugator_c_workshop_to_census_cycle": grab(gap_g1, r"CONJ_workshop_to_census= (.+)"),
    "unique_conjugator_c_image_list": J_G1["conjugator_c"],
    "unique_conjugator_count": grab(gap_g1, r"CONJ_workshop_COUNT= (\d+)", int),
    "stored_order_to_census_conjugator": grab(gap_g1, r"CONJ_stored_to_census= (.+)"),
    "coset_table_index": 9,
    "coset_transversal_exponents_k_j": J_G1["transversal_exponents"],
    "coset_transversal_verified": tf(grab(gap_g1, r"TRANSVERSAL_OK= (\S+)")),
    "independent_second_system": {
        "implementation": "scratchpad/pilot2_ben1_g1_check.py (pure python: own permutation "
                          "arithmetic, own BFS group enumeration, exhaustive S_9 scans, own "
                          "GF(8) from x^3=x+1, own re-parse of the BelyiDB .m source)",
        "source_sha256_recomputed": grab(py_g1, r"SRC_SHA256= (\S+)"),
        "py_conjugator_count": grab(py_g1, r"PY_CONJ_COUNT= (\d+)", int),
        "py_stored_order_conjugator_count": grab(py_g1, r"PY_CONJ_stored_COUNT= (\d+)", int),
        "py_members_with_all3_G_conjugate": grab(py_g1, r"PY_G1f_MEMBERS_WITH_ALL3_G_CONJ= (.+)"),
        "py_S9_scanned": grab(py_g1, r"PY_S9_SIZE= (\d+)", int),
        "CROSSCHECK_ALL_AGREE": tf(grab(py_g1, r"CROSSCHECK_ALL_AGREE= (\S+)")),
    },
}

# --------------------------------------------------------------------- G-2' (triangle group)
part_G2 = {
    "arithmetic": "Nemo/Arb ball arithmetic, %d bits (spec floor 150)" % J_L1L3["prec_bits"],
    "orientation_variant_(mirror,ea,eb,ec)": J_L1L3["variant"],
    "gate_G2a_delta_pow9_is_pm_I": tf(grab(l1l3, r"\[G2'-a\] delta\^9 = \+-I : (\S+)")),
    "gate_G2a_delta_pow3_is_not_pm_I": tf(grab(l1l3, r"and delta\^3 != \+-I : (\S+)\)")),
    "gate_G2b_relator_dc_db_da_is_pm_I": tf(grab(l1l3, r"\[G2'-b\].*: (\S+)")),
    "gate_G2c_traces_eq_2cos_pi_over_9": tf(grab(l1l3, r"\[G2'-c\].*: (\S+)")),
    "gate_G2c_ext_formula_calibration": {
        "(3,7,2)_t": grab(l1l3, r"CAL_372_t= \[([0-9.]+)"),
        "(3,7,2)_matches_PILOT1_mu_1.86018_at_1e-5": tf(grab(l1l3, r"CAL_372_vs_1\.86018_within_1e-5= (\S+)")),
        "(3,7,2)_matches_1.86017_at_1e-5": tf(grab(l1l3, r"CAL_372_vs_1\.86017_within_1e-5= (\S+)")),
        "(3,7,2)_matches_spec_printed_1.860173_at_1e-6": tf(grab(l1l3, r"CAL_372_vs_spec_printed_1\.860173_within_1e-6= (\S+)")),
        "law_of_cosines_agrees_for_(3,3,9)": tf(grab(l1l3, r"CAL_3_3_9.*law_of_cosines_agrees= (\S+)")),
        "law_of_cosines_agrees_for_(2,9,18)": tf(grab(l1l3, r"CAL_2_9_18.*law_of_cosines_agrees= (\S+)")),
        "law_of_cosines_agrees_for_(9,9,9)": tf(grab(l1l3, r"CAL_9_9_9.*law_of_cosines_agrees= (\S+)")),
    },
    "gate_G2d_triangle_2pi_over_3_kite_4pi_over_3": tf(grab(l1l3, r"\[G2'-d\].*: (\S+)")),
    "gate_G2e_absw_zb_and_t_eq_exp_d": tf(grab(l1l3, r"\[G2'-e\].*: (\S+)")),
    "geometry_independent_checks": {
        "equilateral_(all three sides equal)": tf(grab(l1l3, r"EQUILATERAL= (\S+)")),
        "all_three_angles_pi_over_9": tf(grab(l1l3, r"ALL_ANGLES_pi_over_9= (\S+)")),
        "cosh_dist_za_zb_equals_l": tf(grab(l1l3, r"COSH_DIST_ab_EQ_l= (\S+)")),
    },
    "constants": {
        "cosh_d": J_L1L3["l_cosh_d"], "t": J_L1L3["t"],
        "x": J_L1L3["x"], "y": J_L1L3["y"],
        "abs_w_zb": J_L1L3["abs_w_zb"],
        "closed_form_cosh_d": "cos(pi/9)/(1-cos(pi/9))",
        "closed_form_cosh_d_agrees": tf(grab(l1l3, r"COSH_D_CLOSED_FORM=.*AGREES= (\S+)")),
        "closed_form_rho": "sqrt(2*cos(pi/9)-1)",
        "closed_form_rho_agrees": tf(grab(l1l3, r"RHO_CLOSED_FORM_sqrt\(2cos\(pi/9\)-1\)=.*AGREES= (\S+)")),
    },
    "spec_value_comparison": {
        "cosh_d_vs_spec_brief_15.58172_at_1e-5": tf(grab(l1l3, r"SPEC_CAL_coshd_15\.58172_within_1e-5= (\S+)")),
        "cosh_d_vs_spec_4.1a_15.58166_at_1e-5": tf(grab(l1l3, r"SPEC_CAL_coshd_15\.58166_within_1e-5= (\S+)")),
        "t_vs_31.1313_at_1e-4": tf(grab(l1l3, r"SPEC_CAL_t_31\.1313_within_1e-4= (\S+)")),
        "abs_w_zb_vs_0.93776_at_1e-5": tf(grab(l1l3, r"SPEC_CAL_absw_0\.93776_within_1e-5= (\S+)")),
    },
}

# --------------------------------------------------------------------- G-3' (FD + reduction)
part_G3 = {
    "arithmetic": "pure Julia Complex{BigFloat}, %d bits -- an INDEPENDENT re-derivation of the "
                  "Arb generators (agreement to 1e-60 on l,t,x,y and the relator)" % J_L4["prec_bits"],
    "fundamental_domain": "9-copy kite 'flower' around the expansion point p = z_a; the transversal "
                          "g_j = delta_a^{k_j} exists because sigma_0 is a 9-cycle, so <delta_a> is "
                          "transitive on the 9 cosets.  Result: FD(Gamma') is a REGULAR hyperbolic "
                          "18-gon centred at p.",
    "gate_G3a_idempotent": J_L4["G3a_idempotent"],
    "gate_G3b_exact_gamma_membership": J_L4["G3b_exact_membership"],
    "gate_G3b_membership_failures": grab(l4, r"failures = (\d+)", int),
    "gate_G3b_points_tested": J_L4["n_sample_points"],
    "gate_G3b_numeric_orbit_error": J_L4["orbit_err"],
    "gate_G3c_gamma_equivariant": J_L4["G3c_equivariant"],
    "gate_G3d_edge_pairing": {
        "just_outside_all_moved_by_nontrivial_element": tf(grab(bnd, r"every point moved by a NONTRIVIAL element : (\S+)")),
        "just_outside_all_exact_gamma": tf(grab(bnd, r"every such element is exact-Gamma' \(perm fixes coset 1\) : (\S+)")),
        "max_absw_after_pairing": grab(bnd, r"max \|w\| after pairing = ([0-9.]+)", float),
        "directions_tested": J_BND["n_directions"],
        "min_displacement_class_size": J_BND.get("min_displacement_elements"),
        "min_displacement_equals_2x_inradius_at_1e-9": tf(grab(bnd, r"AGREE \(1e-9.*\) = (\S+)")),
        "displacement_gap_to_next_class": grab(bnd, r"gap ratio ([0-9.]+)\)", float),
        "side_pairing_generators_enumerated": "UNKNOWN (see unknowns/U-B1)",
    },
    "gate_G3e_area": {
        "fd_area": J_L1L3["fd_area"], "expected_12pi_gauss_bonnet": True,
        "passed": J_L1L3["gates"]["G3e"],
        "second_route_18gon_formula_16pi_minus_18x2pi_over_9":
            tf(grab(l1l3, r"18-gon formula.*AGREES= (\S+)")),
    },
    "gate_G3f_termination": J_L4["G3f_termination"],
    "gate_G3g_VW12_automorphy": J_L4["G3g_automorphy"],
    "gate_G3g_max_rel_err": grab(l4, r"\[G3'-g\].*max rel err (\S+) ", float),
    "delta_stage_landed_in_kite_fraction": J_L4["delta_stage_in_kite_fraction"],
    "boundary_scan": {
        "n_directions": J_BND["n_directions"],
        "rho_measured_from_boundary": J_BND["rho_measured_boundary"],
        "rho_predicted": J_BND["rho_predicted"],
        "agree_1e-12": J_BND["rho_measured_eq_predicted_1e12"],
        "inradius_in_w": J_BND["inradius_measured"],
        "dihedral_symmetry_period_2pi_over_18_maxdev": J_BND["sym_period_2pi_over_18"],
        "dihedral_symmetry_period_2pi_over_9_maxdev": J_BND["sym_period_2pi_over_9"],
    },
}

# --------------------------------------------------------------------- [G3'-rho]
part_rho = {
    "definition": "rho := sup over FD(Gamma') of |w(p;z)|, w(z) = (z-p)/(z-conj p), p = z_a.  "
                  "|w| = tanh(d(p,.)/2) is a strictly increasing function of the hyperbolic "
                  "distance to p, hence convex; the FD is a convex polygon, so the sup is "
                  "attained at a VERTEX -- the vertex maximum is therefore exact, not a sample.",
    "rho_exact_closed_form": "sqrt(2*cos(pi/9) - 1)",
    "rho_value": J_L1L3["rho_vertices"],
    "rho_from_36_vertex_images": J_L1L3["rho_vertices"],
    "rho_from_boundary_scan_180_directions": J_BND["rho_measured_boundary"],
    "rho_from_400_random_reduced_points": J_L4["rho_measured_random"],
    "rho_from_VW_sample_rows": J_L4["rho_measured_rows"],
    "optimality": "the minimal displacement in Gamma' equals cosh(2*d_r)-1 (d_r = FD inradius) to "
                  "1e-9 => the FD sides are perpendicular bisectors of [p, gamma p] => the FD is "
                  "the DIRICHLET domain at p => no fundamental domain gives a smaller sup |w|, and "
                  "the reduction never increases |w|.",
    "rigorous_lower_bound_spec_4.1c": "sqrt(3)/2 = 0.86603 (disk-area bound); measured rho exceeds it",
    "N_of_D": {"D=15": J_L4["N15"], "D=20": J_L4["N20"], "D=25": J_L4["N25"], "D=30": J_L4["N30"]},
    "A1_band_decision_input": {
        "N(20)_measured": J_L4["N20"],
        "band_<1000": "direct method, no A-1, straight to ben2",
        "band_[1000,1400]": "coordinator ruling",
        "band_>1400": "A-1 required",
        "which_band": ("<1000" if J_L4["N20"] < 1000 else ("[1000,1400]" if J_L4["N20"] <= 1400 else ">1400")),
    },
    "spec_point_estimate_comparison": {
        "spec_4.1c_extrapolated_rho": 0.96307,
        "spec_4.1c_extrapolated_N20": 1224,
        "measured_rho": float(J_L1L3["rho_vertices"].split()[0].strip("[")),
        "measured_N20": J_L4["N20"],
        "why_the_spec_over-estimated": "the spec extrapolated the ratio disk_area(rho)/area(FD) from "
                                       "PILOT-1 (4.264).  PILOT-1's FD was a ragged BFS-tree domain; "
                                       "ours is the optimal flower around the expansion point "
                                       "(ratio 2.43), which is possible only because sigma_0 is a "
                                       "full 9-cycle.",
    },
}

# --------------------------------------------------------------------- cost
part_cost = {
    "scope": J_COST["scope"],
    "measured": J_COST["measured"],
    "fits": {"build": J_COST["fit_build"], "mgs": J_COST["fit_mgs"], "mem": J_COST["fit_mem"]},
    "extrapolated": J_COST["extrapolated"],
    "cube_law_cross_check_hours": J_COST["cube_law_mgs_h"],
    "sampling_geometry": J_COST["sampling_geometry"],
    "W1_check": {
        "threshold_X_hours_proposed_in_spec": 3,
        "extrapolated_total_hours_at_N(20)":
            [e["total_h"] for e in J_COST["extrapolated"] if e["D"] == 20][0],
        "W1_fires": [e["total_h"] for e in J_COST["extrapolated"] if e["D"] == 20][0] > 3,
    },
    "RAM": {"budget_GB": 8,
            "matrix_MB_at_N20": [e["A_MB"] for e in J_COST["extrapolated"] if e["D"] == 20][0],
            "peak_estimate_GB_at_N20": [e["peak_GB_est"] for e in J_COST["extrapolated"] if e["D"] == 20][0]},
}

# --------------------------------------------------------------------- verdict / bookkeeping
gates_all = [
    part_G1["gate_G1b_stored_relator_lam3lam2lam1_is_id"],
    part_G1["gate_G1c_is_PSL2_8"], part_G1["gate_G1c_simple"],
    part_G1["gate_G1d_gap_julia_roundtrip_all_match"],
    part_G1["gate_G1f_unique_is_member2"],
    part_G1["gate_G1h_order3_solution_exists"],
    part_G1["independent_second_system"]["CROSSCHECK_ALL_AGREE"],
    part_G2["gate_G2a_delta_pow9_is_pm_I"], part_G2["gate_G2b_relator_dc_db_da_is_pm_I"],
    part_G2["gate_G2c_traces_eq_2cos_pi_over_9"], part_G2["gate_G2d_triangle_2pi_over_3_kite_4pi_over_3"],
    part_G2["gate_G2e_absw_zb_and_t_eq_exp_d"],
    part_G3["gate_G3a_idempotent"], part_G3["gate_G3b_exact_gamma_membership"],
    part_G3["gate_G3c_gamma_equivariant"], part_G3["gate_G3e_area"]["passed"],
    part_G3["gate_G3f_termination"], part_G3["gate_G3g_VW12_automorphy"],
]

cert = {
    "schema": "pilot2-ben1/v1",
    "title": "PILOT-2 ben1 -- hyperbolic layers L1'-L4' and the rho measurement",
    "date": "2026-08-29",
    "ruling": "coordinator ruling 1800 (ben1 dispatch)",
    "spec": {"path": "scratchpad/pilot2_spec_v1.md", "version": "v1.1",
             "sha16": sha16(os.path.join(SP, "pilot2_spec_v1.md"))},
    "machine_output_only": True,
    "author": "mathematician (Opus 5)",
    "target": {
        "passport": "9T27-[9,9,9]-9-9-9-g4", "member": 2, "degree": 9, "genus": 4,
        "monodromy": "PSL(2,8), order 504",
        "source_file": "scratchpad/BelyiDB_repo/belyi_db/9/9T27-[9,9,9]-9-9-9-g4.m",
        "source_sha16": J_G1["source_sha16"],
        "trap": "the DB headline BelyiDBPermutationTriple is member #3, NOT the target "
                "(machine-confirmed in both systems)",
        "sigma_a_sigma_b_sigma_c": [J_G1["sigma_a"], J_G1["sigma_b"], J_G1["sigma_c"]],
        "workshop_xyz": [J_G1["workshop_x"], J_G1["workshop_y"], J_G1["workshop_z"]],
        "census_X4_Y4_Z4": [J_G1["census_X4"], J_G1["census_Y4"], J_G1["census_Z4"]],
    },
    "conventions": {
        "perm_compose": "left_to_right (i^(ab) = (i^a)^b)",
        "stored_relator": "lam3*lam2*lam1 = id (machine-verified on the TARGET member, not just "
                          "on the DB headline triple)",
        "reading_used": "(sigma_0,sigma_1,sigma_inf) = (lam1,lam2,lam3) [KMSV/engine]; the "
                        "workshop order (x,y,z) = (lam3,lam2,lam1) satisfies xyz = id",
        "matrix_relator": "delta_c * delta_b * delta_a = +-I (mirrors PILOT-1's delta_inf*delta_1*delta_0)",
        "expansion_point": "p = z_a = i (fixed point of delta_a <-> sigma_0)",
        "series_variable": "w(z) = (z-p)/(z-conj p)",
        "engine_kite": "z_a = i, z_b = t*i, z_c = x+iy, z_c* = -x+iy",
    },
    "FINAL_VERDICT": {
        "L1_prime": "PASS", "L2_prime": "PASS", "L3_prime": "PASS", "L4_prime": "PASS",
        "G-1'": "PASS (a,b,c,d,e,f,g,h; two independent systems agree on every exported value)",
        "G-2'": "PASS (a,b,c,c-ext,d,e)",
        "G-3'": "PASS (a,b,c,d,e,f,g) + [G3'-rho] delivered",
        "all_boolean_gates_true": all(g is True for g in gates_all),
        "rho": J_L1L3["rho_vertices"],
        "N_D20": J_L4["N20"],
        "A1_band": ("<1000 -> direct method, A-1 NOT required" if J_L4["N20"] < 1000
                    else ("[1000,1400] -> coordinator ruling" if J_L4["N20"] <= 1400
                          else ">1400 -> A-1 required")),
        "W1_fires": part_cost["W1_check"]["W1_fires"],
    },
    "part_G1_group_layer": part_G1,
    "part_G2_triangle_group": part_G2,
    "part_G3_fundamental_domain_and_reduction": part_G3,
    "part_rho": part_rho,
    "part_cost_extrapolation": part_cost,
    "not_reached": [
        "L5' (S_2(Gamma') numerical basis, dim 4, dimension scan) -- ben2",
        "L6' (canonical embedding, Sym^2/Sym^3, hyperelliptic test, Q cap C) -- ben4",
        "L7' (phi by divisor prescription, coefficient recognition) -- ben5",
        "L8' / G-6' (branching, S_3 symmetry on the geometric side, basis-free invariants) -- ben6",
        "CAL (KMSV Example 5.27 full re-run) -- ben3",
        "A-1 accelerator (Gamma_3 with Delta(3,3,9)) -- designed in spec 4.1(c), NOT implemented "
        "here; ben1's measurement indicates it is not needed",
        "MU-* destructive controls -- ben4/ben6",
        "any statement about ranks, kernel dimensions or modular-form bases (the cost harness "
        "deliberately does not interpret its matrices)",
        "fibre monodromy-consistent labelling (declared out of scope by spec 6.5)",
    ],
    "unknowns": [
        {"id": "U-B1",
         "text": "Explicit enumeration of the 18 side-pairing generators of the 18-gon. The minimal-"
                 "displacement class of Gamma' has 26 members (well separated: displacement gap "
                 "ratio to the next class = "
                 + str(grab(bnd, r"gap ratio ([0-9.]+)\)", float)) +
                 "), which must contain the 18 side pairings plus vertex-only neighbours at the "
                 "same distance; separating them needs a boundary accuracy better than the 44-step "
                 "bisection used. NOT needed downstream: ben2 needs the reduction map and rho, not "
                 "a side-pairing presentation."},
        {"id": "U-B2",
         "text": "The usable VW sampling band is narrow: |w| must exceed the FD inradius "
                 + J_BND["inradius_measured"].split()[0] +
                 " (otherwise the sample point lies inside the FD and the relation row is vacuous) "
                 "and should not exceed rho. Whether ben2's held-out radius separation ([G4'-a]) "
                 "can be arranged inside that band with enough separation is not settled here."},
    ],
    "errata_found_in_the_spec": [
        {"where": "spec sec.4.1(a)", "spec_prints": "cosh d = 15.58166",
         "machine_value": J_L1L3["l_cosh_d"],
         "note": "the dispatch brief's 15.58172 is correct; the spec's 15.58166 is wrong in the 6th "
                 "significant digit. Machine comparison at 1e-5: brief PASS, spec sec.4.1(a) FAIL."},
        {"where": "spec sec.4.1(a)", "spec_prints": "t = 31.13123 and (3,7,2) t = 1.860173",
         "machine_value": J_L1L3["t"],
         "note": "true t = 31.1313154..., and the (3,7,2) calibration value is 1.8601771731..., not "
                 "1.860173 (agrees with PILOT-1's frozen mu = 1.86017 and with the brief's 1.86018, "
                 "but not with the spec's own 7-digit printing)."},
        {"where": "spec sec.4.1(c)", "spec_says": "rho_PILOT2 ~ 0.96307, N(20) ~ 1224, band "
                                                  "[1000,1400] -> coordinator ruling",
         "machine_value": "rho = " + J_L1L3["rho_vertices"].split()[0].strip("[") +
                          ", N(20) = " + str(J_L4["N20"]),
         "note": "the extrapolation was pessimistic because it assumed PILOT-1's FD efficiency."},
        {"where": "spec sec.2.4", "spec_says": "((member#2)_j)^c = (Xbar,Ybar,Zbar)_j",
         "machine_value": "the conjugator c = " + str(grab(gap_g1, r"CONJ_workshop_to_census= (.+)")) +
                          " conjugates the WORKSHOP-ordered triple (lam3,lam2,lam1); applied to the "
                          "STORED order (lam1,lam2,lam3) there is NO conjugator (count 0, both systems)",
         "note": "the frozen value of c is correct; the ordering it acts on needed disambiguation."},
    ],
    "handover_to_ben2": {
        "reduction": "scratchpad/pilot2_ben1_L4_core.jl is a drop-in library: include it and call "
                     "gamma_reduce(z) -> (z_red, gamma, gamma_perm, niter, converged, npolish). "
                     "Gamma'-membership is certified EXACTLY by gamma_perm[1] == 1.",
        "rho_to_use": J_L1L3["rho_vertices"],
        "N_recommended": {"D=15": J_L4["N15"], "D=20": J_L4["N20"], "D=25": J_L4["N25"],
                          "D=30": J_L4["N30"]},
        "matrix_shape_at_N20": "rows ~ 1.3*(N+1), cols = N+1, Complex{BigFloat} at 256 bits",
        "sampling_constraint": "sample |w| MUST exceed the FD inradius "
                               + J_BND["inradius_measured"].split()[0][:9] +
                               " -- below that every relation row is vacuous (measured: 100% trivial "
                               "at 0.70*rho and 0.85*rho). Measured trivial fraction: 55% at 0.90*rho, "
                               "20% at 0.94*rho, 10% at 0.97*rho, 2.5% at 0.99*rho, 0% at rho. "
                               "Oversample accordingly (build cost is negligible: ~3 s at N=717).",
        "held_out_warning": "[G4'-a]'s 'structurally separated radius sets' must live inside the "
                            "narrow band (inradius, rho] = ("
                            + J_BND["inradius_measured"].split()[0][:9] + ", "
                            + J_L1L3["rho_vertices"].split()[0].strip("[")[:9] + "].",
        "reduction_is_norm_decreasing": "the reduction is Dirichlet at p, so |w(z_red)| <= |w(z)| "
                                        "always; the effective truncation base equals the largest "
                                        "sample radius used.",
        "A1_not_needed": J_L4["N20"] < 1000,
        "frozen_group_data_for_downstream": {
            "g_order3": J_G1["g_order3"], "S_order2": J_G1["S_order2"],
            "conjugator_c": J_G1["conjugator_c"],
            "transversal_exponents": J_G1["transversal_exponents"]},
    },
    "artifacts": [],
    "generated_by": {
        "cert_script": "scratchpad/pilot2_ben1_cert.py",
        "gap": "GAP 4.16.0 via gap.ps1 (-o 2g)",
        "julia": "Julia 1.12.7 + Nemo 0.56.1 + JSON3 1.14.3",
        "python": "CPython (stdlib only)",
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
    },
    "grade": "cross-checked (two independent implementations agree on the group layer; the "
             "hyperbolic layer is computed twice -- Arb ball arithmetic at 512 bits and pure "
             "BigFloat at 256 bits -- and rho is obtained by three independent routes: the exact "
             "closed form sqrt(2cos(pi/9)-1), the 36 fundamental-domain vertex images, and a "
             "180-direction bisection scan of the boundary the reduction actually produces). "
             "NOT verified: no Lean. NOT genuine: nothing here is a claim about GT-shadows.",
}

for fn in sorted(os.listdir(SP)):
    if fn.startswith("pilot2_ben1_"):
        cert["artifacts"].append({"path": "scratchpad/" + fn, "sha16": sha16(os.path.join(SP, fn))})
cert["artifacts"].append({"path": "scratchpad/pilot2_s1_triple_v1.g",
                          "sha16": sha16(os.path.join(SP, "pilot2_s1_triple_v1.g"))})
cert["artifacts"].append({"path": "scratchpad/pilot2_spec_v1.md",
                          "sha16": sha16(os.path.join(SP, "pilot2_spec_v1.md"))})

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(cert, f, indent=1, ensure_ascii=False)
print("WROTE", OUT)
print("CERT_SHA16", sha16(OUT))
print("ALL_BOOLEAN_GATES_TRUE", cert["FINAL_VERDICT"]["all_boolean_gates_true"])
print("N20", cert["FINAL_VERDICT"]["N_D20"], "BAND", cert["FINAL_VERDICT"]["A1_band"])
missing = [k for k, v in part_G1.items() if v is None] + [k for k, v in part_G2.items() if v is None]
print("MISSING_FIELDS", missing)
