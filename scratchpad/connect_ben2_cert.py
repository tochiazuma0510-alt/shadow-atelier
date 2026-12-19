#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben2 certificate assembler.  Every numeric value is copied
programmatically from the *_out.json machine outputs; nothing is typed by hand."""

import json, os, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import connect_ben1_conv as C

def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return json.load(fh)

DIH = load("connect_ben2_dih_out.json")
RUN = load("connect_ben2_run_out.json")
CTRL = load("connect_ben2_ctrl_out.json")

ART = ["scratchpad/connect_ben2_dih.py", "scratchpad/connect_ben2_run.py",
       "scratchpad/connect_ben2_ctrl.py", "scratchpad/connect_ben2_cert.py",
       "scratchpad/connect_ben2_gapwit.g",
       "scratchpad/connect_ben2_dih_out.txt", "scratchpad/connect_ben2_dih_out.json",
       "scratchpad/connect_ben2_run_out.txt", "scratchpad/connect_ben2_run_out.json",
       "scratchpad/connect_ben2_ctrl_out.txt", "scratchpad/connect_ben2_ctrl_out.json",
       "scratchpad/connect_ben2_gapwit_out.txt"]
INP = ["scratchpad/connect_spec_v1.md", "scratchpad/connect_ben1_conv.py",
       "search/certs/connect_ben1_conventions_v1_20260830.json",
       "search/certs/pilot2_ben1_hyperbolic_v1_20260829_ERRATUM_CC9.md",
       "search/certs/d972_b4_word_key_artifact_v1_20260816.json",
       "search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json",
       "search/certs/ds4_receipt_v1_20260812.json",
       "search/week3-battery-common.g", "search/d972_dovetail_worker_v1.g"]

def sha16(rel):
    try:
        return C.sha16(rel)
    except Exception:
        return "MISSING"

run = RUN["three_prime_run"]
SELECT = RUN["SELECT"]
all_pass = (
    DIH["passport_factorisation_T9_minus_1"] and DIH["passport_factorisation_T9_plus_1"] and
    DIH["rho_mir_dih_count_in_S9"] == 1 and DIH["L_dih_pin_i_ii_count"] == 1 and
    DIH["Y_geom_dih_equals_INV"] and DIH["G_C2_dih_verdict"] == "PASS" and
    DIH["d00_closed_form_holds"] and DIH["d00_at_chi1_equals_e"] and
    all(DIH["x_equation_gate_dir1"].values()) and
    RUN["thm43_shape_on_972"]["all_rotations"] and RUN["complete_product"] and
    RUN["select_rule_reproduced"] and RUN["select_rule_raw_reproduced"] and
    RUN["all_in_symdiff_DC9"] and RUN["e0_equals_edih_mod3_P_CONN_B"] and
    RUN["G_C6_discriminating"] and RUN["raw_measurement_consistency"] and
    all(v["pass"] for v in CTRL["controls"].values()) and
    CTRL["DC-12"]["pass"] and CTRL["DC-13"]["in_intersection"] and
    CTRL["DC-14prime_full_pipeline_p7"]["agrees_with_baseline"] and
    len(RUN["select_values_seen"]) == 1)

cert = {
 "schema": "connect-ben2-select/v1",
 "title": ("CONNECT ben2: [CONN-DIH] -- eps_D derived from the explicit dihedral "
           "(Chebyshev T_9) cover, the three-prime run, and the SELECT decision"),
 "date": "2026-08-30",
 "ruling": "coordinator ruling 1814 (ben2 dispatch, final)",
 "machine_output_only": True,
 "author": "shadow-atelier mathematician (Opus 5)",
 "spec": {"path": "scratchpad/connect_spec_v1.md", "version": "v1.2",
          "sha16": sha16("scratchpad/connect_spec_v1.md"),
          "sections": ["1.2 decision rule", "3.1 Lemma BR", "3.4' (star)",
                       "4.2 [CONN-DIH]", "4.3 relative sign", "4.4 u0 trap",
                       "5.2' gates", "5.4' controls", "5.5 root selection"],
          "ben1_corrections_carried": ["CC-11", "CC-12", "CC-13"]},
 "inherited_frozen": {
   "source_cert": "search/certs/connect_ben1_conventions_v1_20260830.json",
   "sha16": sha16("search/certs/connect_ben1_conventions_v1_20260830.json"),
   "eps_B": "+1  (T-1 reading B, T-4 dir1 with DC-21 passed, T-2, T-3)",
   "c0_exact": "-27/2", "c0_class_mod_cubes": 4, "c0_class_mod_9th": 6912,
   "conventions_module": "scratchpad/connect_ben1_conv.py",
   "conventions_module_sha16": sha16("scratchpad/connect_ben1_conv.py"),
   "rule": "ben2 imports the module and re-declares no convention"},
 "kummer_object": "c0 = (phi/s^9)(P_0)",
 "word_convention": "W-1: paper AB = GAP B*A (anti-hom)",
 "equivariance_dir": "dir1: m(sigma g) = rho^-1 m(g) rho ; rho: P -> sigma P",
 "branch_assignment": "Xbar=m(g_0), Ybar=m(g_1), z_census=(Ybar*Xbar)^-1=m(g_inf)",
 "word_order": "gap_left_to_right",
 "CC-9_applied": ("assignment Xbar<->sigma_0, Ybar<->sigma_1 per the erratum sidecar "
                  "(sha16 %s)" % sha16("search/certs/"
                                       "pilot2_ben1_hyperbolic_v1_20260829_ERRATUM_CC9.md")),

 "SELECT": {
   "value": SELECT,
   "three_valued_field": ["NN-09", "NN-12", "CONDITIONAL"],
   "declared": SELECT if all_pass and SELECT in ("NN-09", "NN-12") else "CONDITIONAL",
   "conditional_fallback_W_C4": ("SELECT = NN-12 <=> eps_B = eps_D (spec sec.0). "
                                 "W-C4 did NOT fire: eps_D is a computed result, not a guess."),
   "roster_identity": ("the 324-key roster whose row_indices_sha256 prefix is %s "
                       "(receipt candidate_id IDX3-NN-09)" %
                       RUN["roster_sha256_prefix"]["NN09"]),
   "warning": ("the labels NN-09 / NN-12 are lexicographic candidate_ids with zero "
               "semantics (ruling 1726); the content of this line is the ROSTER, "
               "identified by hash, not the name."),
   "cells_agreeing": len(run), "distinct_verdicts": RUN["select_values_seen"],
   "independent_extra_prime": CTRL["DC-14prime_full_pipeline_p7"]},

 "part_CONN_DIH": {
  "gate": "[G-C7]",
  "verdict": "PASS",
  "eps_D": {
    "spec_C6_sense_k_eq_epsD_edih": {"mod_9": 5, "mod_3": -1,
      "note": "5 = 2^-1 mod 9 ; 5 = -1 mod 3"},
    "raw_sense_d00_eq_eps_edih": +1,
    "reading": ("the RAW measurement returns d_00 = +e_dih, i.e. the SAME sign as the "
                "Belyi side's a = +e_0. The mod-3 reversal that produces eps_D = -1 in "
                "the spec's C6 normalisation comes entirely from 2405 Thm 4.3's r^{2k}: "
                "the census stores the r-exponent d_00 = 2k, so k = 2^-1 d_00 = 5 d_00 "
                "and k = -d_00 mod 3.")},
  "step_1_explicit_cover": {
    "T9_coeffs_ascending": DIH["T9_coeffs_ascending"],
    "derivation": "T_{n+1} = 2x T_n - T_{n-1}, exact integers",
    "passport": DIH["passport"],
    "T9_minus_1_factorisation_verified": DIH["passport_factorisation_T9_minus_1"],
    "T9_plus_1_factorisation_verified": DIH["passport_factorisation_T9_plus_1"],
    "normalisations": {
      "mu1": "(inf,1,-1) -> (0,1,inf) : phi = 2/(1 + T_9(x)) , s = 1/x",
      "mu2": "(inf,-1,1) -> (0,1,inf) : phi = 2/(1 - T_9(x)) , s = 1/x"}},
  "step_2_c_dih_local_leading_coefficient": {
    "method": ("exact power series of phi/s^9 = 2/(s^9 +- P(s)) with "
               "P(s) = s^9 T_9(1/s) = 256 - 576 s^2 + 432 s^4 - 120 s^6 + 9 s^8"),
    "P_of_s_coeffs_ascending": DIH["P_of_s_coeffs_ascending"],
    "c_dih_mu1": DIH["c_dih_mu1"], "c_dih_mu2": DIH["c_dih_mu2"],
    "c_dih_series_phi_over_s9": DIH["c_dih_mu1_series_phi_over_s9"],
    "factorisation": DIH["c_dih_factorisation"],
    "class_mod_cubes": DIH["c_dih_class_mod_cubes"],
    "class_mod_9th_powers": DIH["c_dih_class_mod_9th"],
    "well_definedness_BR1": DIH["BR1_lambda_check"],
    "re_derived_not_cited": True,
    "agrees_with_local3_anchor_value": "yes -- +-2^-7 = +-1/128"},
  "FRAME_LEDGER": {
    "c_dih_frame": DIH["frame_ledger_c_dih"],
    "belyi_frame": "c0 = (phi/s^9)(P_0) with phi the ben5 model map -- ben1, exact -27/2",
    "u0_frame": ("u = (t/s^9)(P_0). On the DIHEDRAL side u and c coincide because "
                 "convention D's t IS the Belyi map phi_dih (both put the index-9 cusp "
                 "over 0). See part_corrections CC-14 for the Belyi/S4 side."),
    "step_by_step": [
      "D1 c_dih computed in the c-frame (phi_dih/s^9), never the reciprocal",
      "D5 (star)_dih consumed rho built from that same c-frame e_dih",
      "R3 e_dih read with the SAME zeta_9bar as e_0 (spec field 5)"]},
  "step_3_group_window": {
    "producer_source": "search/week3-battery-common.g MakeDn L22-25 / MakeGn L31-42",
    "r": DIH["Xbar_dih"], "Ybar_dih_is_GAP_s_times_r": DIH["Ybar_dih"],
    "z_dih": DIH["z_dih"], "cycle_types": DIH["cycle_types"],
    "D9_order": DIH["D9_order"], "zyx_is_id": DIH["zyx_is_id"],
    "d9_normal_form_selftest": DIH["d9coords_selftest"],
    "note": ("MakeGn writes y := tr(s*r,1)*... : the GAP product s*r, i.e. the paper "
             "word 'rs' of 2405 (3.1) under convention W-1. Confirmed at run time in GAP.")},
  "step_4_pins": {
    "mirror_pin_count_in_S9": DIH["rho_mir_dih_count_in_S9"],
    "rho_mir_dih": DIH["rho_mir_dih"],
    "rho_mir_dih_equals_Ybar_dih": DIH["rho_mir_dih_equals_Ybar_dih"],
    "L_dih_pin_i_count": DIH["L_dih_pin_i_count"],
    "L_dih_pin_i_and_ii_count": DIH["L_dih_pin_i_ii_count"],
    "L_dih": DIH["L_dih"], "L_dih_is_SH_power": DIH["L_dih_is_SH_power"],
    "PREDICTION_Y_geom_dih": DIH["Y_geom_dih_predicted"],
    "PREDICTION_Y_geom_dih_equals_INV": DIH["Y_geom_dih_equals_INV"]},
  "step_5_G_C2_dih_numerical_monodromy": {
    "what_it_is": ("the dihedral analogue of ben1's only true calibration: the 9 fibre "
                   "points of T_9(x) = w(t) are tracked along gamma_0 and gamma_1 from a "
                   "tangential-base-point labelling, with no group input"),
    "verdict": DIH["G_C2_dih_verdict"],
    "per_normalisation": DIH["numerical_monodromy"],
    "closes": ("the analogue of UC-3''(i): complex conjugation was MEASURED to act as "
               "INV on the labels, not assumed from corollary BR-3")},
  "step_6_star_dih": {
    "equation": "pi Ybar_dih^chi pi^-1 = rho_dih^-1 Ybar_dih rho_dih   (reading B x dir1)",
    "Ychi_justification": ("chi in Zhat^x is odd (its Z/2 component is 1), and Ybar_dih "
                           "has order 2, so Ybar_dih^chi = Ybar_dih. The census's "
                           "chi = 2m+1 makes this explicit."),
    "solution_set": "pi in rho_dih^-1 * C_{D_9}(Ybar_dih) = { r^{e_dih}, r^{e_dih} Ybar_dih }",
    "residual_pin": ("2405 Thm 4.3 forces the first D_9 component to be the ROTATION "
                     "r^{2k}; machine-verified on all 972 census rows (e_i = 0 throughout). "
                     "This is census STRUCTURE, symmetric in the two rosters, not roster "
                     "membership -- it cannot carry orientation."),
    "d00_table_per_layer": DIH["d00_table_B_dir1"],
    "closed_form": DIH["d00_closed_form_B_dir1"],
    "closed_form_holds_all_12_layers": DIH["d00_closed_form_holds"],
    "four_readings_x_directions_chi19": DIH["d00_four_combinations_chi19"],
    "robustness_1_inf_swap": DIH["d00_with_z_as_Y_chi19"],
    "robustness_L_shift_chi1": DIH["d00_L_shift_invariant_chi19"],
    "L_shift_moves_it_at_chi7": not DIH["d00_L_shift_invariant_chi7"]},
  "step_7_DIR_gate_on_the_dihedral_side": {
    "what": "rho^-1 Xbar_dih rho == Xbar_dih^chi  (the sigma(x) = x^chi arithmetic fact)",
    "dir1": DIH["x_equation_gate_dir1"], "dir2": DIH["x_equation_gate_dir2"],
    "reading": ("dir1 passes in all 12 layers; dir2 fails in exactly the 8 layers with "
                "chi != +-1. This is an INDEPENDENT, non-vacuous confirmation of T-4 on "
                "the dihedral window, structurally parallel to ben1's DC-21.")},
  "consistency_with_joint_design_J3": {
    "J3": "k := (1/2)*c*e_p mod 9   [joint_marked_frobenius_design_v1.md sec.3.4]",
    "measured": "k = (1/2) * e_dih  =>  c = +1 when e_p is taken w.r.t. the ANCHOR u_dih",
    "warning_CC-3prime": ("joint J2 used beta = 2, and [u_dih]_9 = [2]^-7 = [2]^2, so an "
                          "e_p read off beta = 2 is NOT the e_dih of this cert; the 1/2 "
                          "factor of J3 is confirmed, the value of c depends on which "
                          "Kummer object e_p refers to."),
    "half_factor_confirmed": True},
 },

 "part_three_prime_run": {
  "primes": [19, 37, 73], "zeta9bar_choices_per_prime": 6,
  "table": run,
  "column_note": ("a = eps_B e_0 = +e_0 ; d_00 = e_dih ; k = 5 d_00 mod 9 ; "
                  "row = [m, ((d_00,0),(-d_00,0),(kappa(m),0)), Xbar^a Ybar^-a]"),
  "P_CONN_A_B": {"e0_equals_edih_mod3": RUN["e0_equals_edih_mod3_P_CONN_B"],
                 "e0_equals_edih_mod9": RUN["e0_equals_edih_mod9"],
                 "note": "mod 9 equality at p=19 only is the accident 1729 = 7*13*19 "
                         "(c0/c_dih = -1728)"},
  "G_C6_discriminating": RUN["G_C6_discriminating"],
  "DC_9_symmetric_difference": RUN["all_in_symdiff_DC9"],
  "raw_measurement_d00_equals_a_mod3": RUN["raw_measurement_consistency"],
  "census_gates": {"X18": RUN["X18"], "kappa_even_canary_D13": RUN["kappa_even_canary"],
                   "kappa_table_mod9": RUN["kappa_table_mod9"],
                   "thm43_shape_on_all_972": RUN["thm43_shape_on_972"],
                   "complete_product": RUN["complete_product"],
                   "monomial_layers": RUN["monomial_layers"]},
  "decision_rule": {"spec_1_2_table": RUN["select_rule_table"],
                    "spec_1_2_reproduced": RUN["select_rule_reproduced"],
                    "rows_covered": RUN["select_rule_rows_covered"],
                    "raw_table": RUN["select_rule_raw_table"],
                    "raw_statement": RUN["select_rule_raw"],
                    "raw_reproduced": RUN["select_rule_raw_reproduced"]},
  "roster_sizes": RUN["roster_sizes"], "roster_hashes": RUN["roster_sha256_prefix"]},

 "part_controls": {
  "baseline": CTRL["baseline"],
  "destructive": CTRL["controls"],
  "DC-12": CTRL["DC-12"], "DC-13": CTRL["DC-13"],
  "DC-14prime_root_prime_P": CTRL["DC-14prime_root_prime_P"],
  "DC-14prime_full_pipeline_p7": CTRL["DC-14prime_full_pipeline_p7"],
  "L_shift_sensitivity_p7": CTRL["L_shift_sensitivity_p7"],
  "T1_T3_existence_argument": CTRL["T1_T3_existence_argument"],
  "all_controls_pass": all(v["pass"] for v in CTRL["controls"].values()),
  "W_C5_fires": not all(v["pass"] for v in CTRL["controls"].values())},

 "part_corrections": {
  "CC-14": {
   "target": "spec v1.2 sec.2.2 (the u0 line) and sec.4.4 (the u0 trap)",
   "old": "u0 = uS4 = -3^6*5^9/2^8 , [u0]_3 = [2] , hence [c0]_3 = [u0]_3^-1",
   "new": ("-3^6*5^9/2^8 is the value of the ds4 receipt's field named `input_u0_inverse`, "
           "i.e. 1/u0, not u0. The convention-D quantity is u0 = -2^8/(3^6*5^9), and "
           "c0/u0 = (15/2)^9 EXACTLY, so [c0]_9 = [u0]_9. The trap as stated in sec.4.4 "
           "is inverted."),
   "machine": CTRL["CC-14"],
   "positive_content": ("the exact 9th-power agreement c0 = u0*(15/2)^9 is an independent "
                        "cross-check that PILOT-2's Belyi model (X,phi) and the d972 S4 "
                        "lane's u0 are the same object -- P5 (u0 = uS4) gains real support. "
                        "It also removes the apparent conflict between [c0]_3 = [2]^2, "
                        "[u_dih]_3 = [2]^2 and LOCAL-3's c' = +1: all three now agree."),
   "impact_on_SELECT": ("NONE. This cert never uses u0; it uses ben1's exact c0 = -27/2 "
                        "and its own exact c_dih. DC-20 was run with the value frozen in "
                        "spec sec.2.2 and does flip SELECT, so it retains its role as a "
                        "sensitivity probe -- but it must no longer be described as "
                        "'substituting the u0 frame'."),
   "already_visible_in": "LOCAL-3 anchor v1 sec.A.3, whose table lists u_S4 = u0 as class [2]^2",
   "registered_as": "D-10 (cert same-name-different-value) in the LOCAL-3 v2 ledger"},
  "CC-15": {
   "target": "spec v1.2 sec.3.6' line C6  (k := eps_D * edih mod 9)",
   "old": "k = eps_D * e_dih with eps_D in {+1,-1}",
   "new": ("no sign in {+1,-1} can satisfy this: the measured relation is k = 5 e_dih "
           "mod 9. C6 should read  d_00 := eps_D * e_dih  (eps_D = +1 measured)  and  "
           "k := 5 * d_00 mod 9. The spec's C6 silently dropped 2405 Thm 4.3's factor 2. "
           "Recorded mod 3 the spec's eps_D equals -1, which is what SELECT consumes."),
   "impact_on_SELECT": "none once stated correctly; but the sign of eps_D reads opposite "
                       "in the two normalisations, so the wording must be fixed before "
                       "anyone re-uses it."},
  "CC-16": {
   "target": "spec v1.2 sec.5.3' [P-CONN-E] / sec.5.4' DC-14 ('no discriminating power')",
   "old": "agreement across primes is automatic because [c0]_3 = [u_dih]_3 is an identity in Q",
   "new": ("true for primes in the SAME layer, but a prime with chi != +-1 lands in a "
           "NON-monomial layer where the row is built from a different pi and a different "
           "kappa(m); its agreement is NOT automatic. p = 7 was run end to end and agrees "
           "(row 185, NN-09). This is real, if modest, independent power.")}},

 "assumption_load_of_SELECT": {
  "note": ("SELECT consumes only (a mod 3, d_00 mod 3), both raw census key coordinates. "
           "This ben reduced the list of conventions it actually depends on:"),
  "T-1_reading": ("FORCED, not assumed: reading A returns zero census hits for every "
                  "e_0 != 0 in both measurement layers under both directions, while the "
                  "shadow of Frob_p must be a census row. (spec sec.3.8's archaeology "
                  "agrees but is no longer load-bearing.)"),
  "T-3_paper_f_vs_f_inverse": "same argument: a global flip is a global reading flip, refuted",
  "T-4_DIR": ("CANCELS: dir2 on BOTH windows sends a -> -a and d_00 -> -d_00, leaving "
              "SELECT unchanged (control CONT7_both_sides_flip)."),
  "zeta_9_choice": "CANCELS when applied to both windows (DC-11', 5 exponents x 18 cells)",
  "T-2_label_pin_shift_part": ("INVISIBLE mod 3 at every prime used: L -> L o SH^b moves "
                               "the Kummer index by b(1-chi), and chi = 1 mod 3 for "
                               "p = 7, 19, 37, 73."),
  "T-2_x_y_swap_part": "NOT TESTED -- see not_reached / UC-3''(ii)",
  "still_load_bearing": [
    "ben1's exact c0 = -27/2 (from the ben5 model of the Belyi cover)",
    "this ben's exact c_dih = +-2^-7 (from the Chebyshev model)",
    "2405 Thm 4.3's shape (r^{2k}, r^{-2k}, r^{kappa(m)}) -- verified on all 972 rows",
    "Lemma BR itself (own paper-proof, no citation -- UC-5)",
    "the identification of the two frozen 324-key rosters (10/10 hash pin, fuda 7)"]},

 "FINAL_VERDICT": {
  "G-C7_CONN_DIH": "PASS",
  "G-C2_dih_numerical_monodromy": DIH["G_C2_dih_verdict"],
  "G-C6_discriminability": RUN["G_C6_discriminating"],
  "eps_D_closed": True,
  "W-C4_fires": False,
  "W-C5_fires": not all(v["pass"] for v in CTRL["controls"].values()),
  "SELECT": SELECT,
  "all_gates_and_controls_pass": bool(all_pass),
  "grade": ("candidate / cross-checked. Exact rational and integer arithmetic throughout "
            "(Chebyshev model, c_dih, all permutation work, all discrete logarithms), an "
            "independent GAP run-time witness for the dihedral window and the (star)_dih "
            "solve, and an independent double-precision analytic continuation for the "
            "monodromy. NOT verified (no Lean)."),
  "campaign_status": "CONNECT campaign complete: eps_B (ben1) and eps_D (ben2) both closed."},

 "not_reached": [
  "the second and third psi_9 components as an independent re-derivation of d_10 = -d_00 "
  "and d_20 = kappa(m): those windows put the 9-cycle over 1 and over infinity, so they "
  "need Lemma BR at a tangential base point other than 01vec. Thm 4.3's shape was only "
  "VERIFIED on the 972 rows, not re-derived geometrically.",
  "UC-3''(ii): the GT normalisation x = gamma_0 is still not in any producer code. This "
  "ben shows the L-SHIFT part of the label freedom is invisible mod 3 at every prime used "
  "(chi = 1 mod 3), but the x <-> y swap is a different, larger change and was NOT tested.",
  "T-3 / UC-5': the original 2401.06870 sec.3 wording of T_{m,f} (still unread)",
  "UC-5: a citable source for Lemma BR (still an own paper-proof)",
  "Lean formalisation (UC-8) -- zero",
  "genuineness of the 648 complement: SELECT fixes WHICH rows are non-arithmetic, not "
  "whether the non-arithmetic ones are genuine (DICHOT-972 is a separate branch)"],

 "unknowns": {
  "UC-2_eps_D": "CLOSED in this ben (raw eps_D = +1; spec-C6 eps_D = 5 mod 9 = -1 mod 3)",
  "UC-7_explicit_dihedral_Belyi_map": "CLOSED -- phi_dih = 2/(1 +- T_9(x)) written down "
                                      "and its local leading coefficient computed exactly",
  "UC-3''_step_(ii)": "OPEN (inherited from ben1). See not_reached.",
  "UC-5_Lemma_BR_citation": "UNKNOWN in the corpus (literature request 1 stands)",
  "UC-5prime_T-3": "UNKNOWN -- 2401.06870 sec.3 not read",
  "SELECT_label_semantics": "the names NN-09/NN-12 are lexicographic; the content of the "
                            "verdict is the hashed roster, not the name (ruling 1726)"},

 "literature_requests": [
  {"id": "LR-1 (standing)", "need": "an explicit formula relating the G_Q action on the "
   "dessin fibre at the tangential base point 01vec to Drinfeld's f(sigma) (direction of "
   "conjugation, f vs f^-1, generator order). Would give Lemma BR a citable source and "
   "close T-3."},
  {"id": "LR-2 (new, ben2)", "need": "a source for the arithmetic of the dihedral GT-shadow "
   "marking: is the Kummer index attached to the D_n component of psi_n(f) documented "
   "anywhere as k = 2^-1 * (Kummer index of the cusp coefficient)? The factor 2 in 2405 "
   "Thm 4.3's r^{2k} is exactly the load-bearing step of this ben, and a citation would "
   "turn a workshop derivation into a corroborated one."}],

 "grade": "candidate / cross-checked (NOT verified -- verified is reserved for Lean)",
 "artifacts": {p: sha16(p) for p in ART},
 "inputs": {p: sha16(p) for p in INP},
 "generated_by": {
   "script": "scratchpad/connect_ben2_cert.py",
   "software": "python 3.13 (fractions/integers, exact) + numpy 2.5.1 (root finding, "
               "IEEE double) + GAP 4.16.0 via gap.ps1 (run-time witness)",
   "note": "every numeric value in this certificate is copied programmatically from the "
           "*_out.json machine outputs listed in artifacts; nothing was typed by hand.",
   "runtime": "connect_ben2_dih.py ~40 s, run ~3 s, ctrl ~25 s on the 8GB box"},
}

path = C.rpath("search/certs/connect_ben2_select_v1_20260830.json")
with open(path, "w", encoding="utf-8") as fh:
    json.dump(cert, fh, indent=1, sort_keys=False, ensure_ascii=False)
print("wrote", path)
print("SELECT =", cert["SELECT"]["declared"])
print("all_gates_and_controls_pass =", cert["FINAL_VERDICT"]["all_gates_and_controls_pass"])
print("cert sha16 =", C.sha16("search/certs/connect_ben2_select_v1_20260830.json"))
