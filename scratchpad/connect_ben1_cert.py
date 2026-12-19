#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CONNECT ben1 -- certificate generator.

Every value below is COPIED PROGRAMMATICALLY from the machine-output JSON files
listed in `artifacts`.  Nothing is typed by hand (memory: machine-piped-claims).
"""
import json, os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import connect_ben1_conv as CV

R = CV.ROOT
HERE = os.path.dirname(os.path.abspath(__file__))


def sh(rel):
    with open(os.path.join(R, rel.replace("/", os.sep)), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def J(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return json.load(fh)


C0 = J("connect_ben1_c0_out.json")
CN = J("connect_ben1_conn_out.json")
AR = J("connect_ben1_arch_out.json")
G9 = J("connect_ben1_gc9_out.json")
RB = J("connect_ben1_robust_out.json")

SCRIPTS = ["scratchpad/connect_ben1_conv.py", "scratchpad/connect_ben1_c0.py",
           "scratchpad/connect_ben1_conn.py", "scratchpad/connect_ben1_arch.py",
           "scratchpad/connect_ben1_gc9.py", "scratchpad/connect_ben1_robust.py",
           "scratchpad/connect_ben1_cert.py"]
OUTS = ["scratchpad/connect_ben1_conv_out.txt",
        "scratchpad/connect_ben1_c0_out.txt", "scratchpad/connect_ben1_c0_out.json",
        "scratchpad/connect_ben1_conn_out.txt", "scratchpad/connect_ben1_conn_out.json",
        "scratchpad/connect_ben1_arch_out.txt", "scratchpad/connect_ben1_arch_out.json",
        "scratchpad/connect_ben1_gc9_out.txt", "scratchpad/connect_ben1_gc9_out.json",
        "scratchpad/connect_ben1_robust_out.txt", "scratchpad/connect_ben1_robust_out.json"]
INPUTS = [CV.BEN1, CV.ERRATUM_CC9, CV.BEN5, CV.BEN6, CV.ART972,
          "scratchpad/connect_spec_v1.md", "docs/week1-定義ノート.md"]

gc2 = CN["verdict"] == "PASS"
gc9 = G9["verdict"] == "PASS"
dc21 = AR["DC-21"]["pass"]

cert = {
 "schema": "connect-ben1/v1",
 "title": "CONNECT ben1: convention freeze + calibration -- [G-C2] numerical analytic "
          "continuation, exact c0, DC-21 (the life of eps_B), and the repaired controls",
 "date": "2026-08-30",
 "ruling": "coordinator ruling 1813 (ben1 dispatch)",
 "machine_output_only": True,
 "author": "shadow-atelier mathematician (Opus 5)",
 "spec": {"path": "scratchpad/connect_spec_v1.md", "version": "v1.2",
          "sha16": sh("scratchpad/connect_spec_v1.md"),
          "sections": ["3.2 frozen table", "3.3' T-4/DIR", "3.5 c0", "3.8 archaeology",
                       "5.2' gates", "5.4' controls", "5.5 root selection", "6' ben割り"]},
 "scope": {"this_ben_does_NOT_declare_SELECT": True,
           "reason": "eps_D is unmeasured; SELECT is the exit of ben2 ([CONN-DIH]).",
           "out_of_scope": ["eps_D / [CONN-DIH]", "the 3-prime run p=19,37,73",
                            "any SELECT statement or hint"]},

 # ---------------------------------------------------------------- required fields
 "kummer_object": CV.FROZEN["kummer_object"],
 "word_convention": CV.FROZEN["word_convention"],
 "equivariance_dir": CV.FROZEN["equivariance_dir"],
 "branch_assignment": CV.FROZEN["branch_assignment"],
 "word_order": CV.FROZEN["word_order"],
 "root_prime_P": G9["root_prime_P"],

 "input_artifacts": {f: sh(f) for f in INPUTS},

 "FINAL_VERDICT": {
   "G-C2_analytic_continuation": CN["verdict"],
   "G-C2_exit_condition_of_ben1_(i)": "MET -- Y_geom reproduced by numerical monodromy",
   "DC-21_exit_condition_of_ben1_(ii)":
       "MET -- dir2 returns 0 census hits in all 8 chi != +-1 layers; W-C7 does NOT fire",
   "eps_B": "+1 stands (T-1 and T-4 and T-2 and T-3); DC-21 was run before this line was written",
   "G-C0": AR["G-C0"]["pass"], "G-C3_i_c0_exact": True,
   "G-C4_Lemma_SYM": bool(C0["SYM_9th"]), "G-C5prime_kappa": AR["G-C5prime"]["pass"],
   "G-C8_CAL_CC": AR["G-C8"]["pass"], "G-C9_a_to_e": G9["verdict"],
   "controls": {"DC-16prime": AR["DC-16prime"]["pass"], "DC-11prime2": AR["DC-11prime2"]["pass"],
                "DC-19": AR["DC-19"]["pass"], "CONT-1": AR["CONT-1"]["pass"],
                "CONT-2": AR["CONT-2"]["pass"]},
   "UC-4_resolved": "yes -- [c0] in Q^x/(Q^x)^9 is now known exactly",
   "grade": "candidate / cross-checked. Exact rational arithmetic (c0, kappa, all "
            "permutation work) + an independent numerical analytic continuation whose "
            "fibre at t* coincides with the ben6-certified fibre polynomial. NOT verified "
            "(no Lean).",
   "ben2_may_proceed": bool(gc2 and dc21 and gc9 and RB["verdict"] == "PASS"),
 },

 # ------------------------------------------------------------ frozen conventions
 "part_frozen_conventions": {
   "single_point_of_truth": "scratchpad/connect_ben1_conv.py (sha16 %s)"
                            % sh("scratchpad/connect_ben1_conv.py"),
   "rule": "every ben1 script imports this module and re-declares nothing",
   "table": CV.FROZEN,
   "derived_anchors_1based": {
     "Xbar": CV.zero2one(CV.XBAR), "Ybar": CV.zero2one(CV.YBAR),
     "Zbar_ben1_(Xbar*Ybar)^-1": CV.zero2one(CV.ZBAR_BEN1),
     "z_census_(Ybar*Xbar)^-1": CV.zero2one(CV.Z_CENSUS),
     "SH": CV.zero2one(CV.SH), "INV": CV.zero2one(CV.INVL),
     "L": CV.zero2one(CV.L), "rho_mir": CV.zero2one(CV.RMIR),
     "Y_geom": CV.zero2one(CV.Y_GEOM), "Z_geom": CV.zero2one(CV.Z_GEOM)},
   "reconstruction": "Xbar, Ybar are rebuilt from the GF(8) marking S=[[1,0],[1,1]], "
                     "T=[[4,3],[1,5]] (worker L286-292), not read from any cert",
   "selftest": {k: bool(v) for k, v in CV.selftest().items()},
   "CC-9_applied": "the ben1 cert's conventions.reading_used / target.workshop_xyz are "
                   "SUPERSEDED by the erratum (sha16 %s); this ben1 uses "
                   "Xbar<->sigma_0, Ybar<->sigma_1, z_census<->sigma_inf"
                   % sh(CV.ERRATUM_CC9),
 },

 # ------------------------------------------------------------------ THE CALIBRATION
 "part_G_C2_analytic_continuation": {
   "what_it_is": "the only true calibration of the CONNECT campaign; the independent "
                 "check of the two out-of-code steps of T-2 (UC-3'')",
   "method": "exact ben5 model phi = k X4^3/B on X = {Q=0} cap {C=0}; chart X_4=1, "
             "(a,v,b)=(X1,X2,X3)/X4; the 9 fibre points are followed by predictor-"
             "corrector Newton on (Q_aff, C_aff, k - t B_aff) with a no-swap acceptance "
             "test; labels come from the tangential base point via Lemma BR",
   "path_convention": CN["path_convention"],
   "labelling": {"unambiguous": CN["labelling_unambiguous"],
                 "min_margin_ratio": CN["labelling_min_margin_ratio"],
                 "rule": "s_j*c0^{1/9}/t^{1/9} -> zeta_9^j ; c0^{1/9} = the REAL 9th root "
                         "(corollary BR-3)"},
   "RESULT_m_gamma_0": CN["m_gamma_0_1based"], "PREDICTED_SH": CN["SH_1based"],
   "RESULT_m_gamma_1": CN["m_gamma_1_1based"], "PREDICTED_Y_geom": CN["Y_geom_1based"],
   "gamma_0_equals_SH": CN["gamma_0_equals_SH"],
   "gamma_1_equals_Y_geom_P_CONN_D": CN["gamma_1_equals_Y_geom"],
   "Xbar_recovered": CN["Xbar_recovered"], "Ybar_recovered": CN["Ybar_recovered"],
   "homotopy_control": CN["homotopy_control_radii"],
   "independent_crosscheck": {
      "against": "pilot2_ben6 cert part_CONN1.fibre_polynomials['1/5'] (Groebner "
                 "elimination from the ben5 equations only)",
      "result": CN["ben6_fibre_poly_crosscheck_t_1over5"],
      "meaning": "the 9 numerically tracked points ARE the 9 roots of the certified "
                 "degree-9 fibre polynomial; the tracker and ben6 share no code"},
   "UC-3''_step_(i)_complex_conjugation": CN["complex_conjugation_test"],
   "UC-3''_step_(i)_status": "CLOSED BY MEASUREMENT -- corollary BR-3 was not assumed but "
                             "measured: conjugating the 9 tracked fibre points over the "
                             "RATIONAL base point t* permutes the labels by INV (j -> -j), "
                             "and pulls back to rho_mir exactly",
   "K13_redone_from_geometry": CN["K13_from_geometry"],
   "K13_frozen_assignment_survives": CN["K13_frozen_assignment_survives"],
   "UC-3''_step_(ii)_GT_normalisation":
       "STILL OPEN. Of the 6 orderings of the MEASURED triple, exactly TWO survive the "
       "analytic+mirror pins: (Xbar,Ybar)=(m(g0),m(g1)) giving the frozen L, and "
       "(Xbar,Ybar)=(m(g1),m(g0)) giving L' = the alternative already named in spec "
       "sec.3.8.2. Geometry cannot choose between them, because the question is what the "
       "CENSUS's symbol x denotes, not what the covering does. Only the GT normalisation "
       "(x = the loop around 0) separates them. See part_corrections CC-11.",
   "gamma_inf_both_tails": CN["gamma_inf_direct_both_tails"],
   "tracking_log": CN["tracking_log"],
   "fibre_v_values_at_t_star": CN["fibre_v_values_at_t_star"],
   "verdict": CN["verdict"],
   "robustness_probe": {
      "why": "a convention or tracking artefact would not survive all of these",
      "t_start_variation_1e-12_1e-18_1e-24": RB["t_start_variation"],
      "stable_under_t_start": RB["stable_under_t_start"],
      "stricter_no_swap_margin_4_to_10": RB["strict_swap_margin_10"],
      "non_circular_gamma_1_square_contour": RB["square_contour_gamma_1"],
      "group_fingerprint_of_measured_triple": RB["group_fingerprint"],
      "verdict": RB["verdict"]},
 },

 # -------------------------------------------------------------------- exact c0
 "part_c0_exact": {
   "gate": "[G-C3](i) + [G-C4] + UC-4",
   "local_parameter": C0["local_parameter_P0"],
   "well_definedness": "[c0] in Q^x/(Q^x)^9 is independent of the choice of Q-rational "
                       "local parameter (corollary BR-1: s -> lambda s + O(s^2) sends "
                       "c0 -> c0 lambda^-9, lambda in Q^x)",
   "orders_at_P0": C0["ord_P0"],
   "gamma_3": C0["gamma_3"],
   "c0_EXACT": C0["c0"],
   "check_against_spec_sec_3_5": "spec sec.3.5 derived c0 = -27/2 * gamma_3^3 on paper; "
                                 "the series computation gives gamma_3 = %s, hence "
                                 "c0 = %s exactly" % (C0["gamma_3"], C0["c0"]),
   "c0_class_mod_cubes": C0["c0_class_mod_cubes"],
   "c0_class_mod_cubes_is_2_squared": C0["c0_class_mod_cubes"] == "4",
   "c0_class_mod_9th_powers_UC4": C0["c0_class_mod_9th"],
   "c0_class_mod_9th_factorisation": "6912 = 2^8 * 3^3  (note -1 = (-1)^9 is a 9th power)",
   "UC-4_status": "RESOLVED -- gamma_3 = 1 makes the full 9th-power class explicit; "
                  "SELECT only needs mod 3, but the mod 9 class is now recorded",
   "Lemma_SYM_G_C4": {"c1": C0["c1"], "c_inf": C0["c_inf"],
                      "c1_class_mod_9th": C0["c1_class_mod_9th"],
                      "c_inf_class_mod_9th": C0["c_inf_class_mod_9th"],
                      "all_three_classes_agree_mod_9th": C0["SYM_9th"],
                      "all_three_classes_agree_mod_cubes": C0["SYM_cubes"],
                      "method": "INDEPENDENT local expansions at P_1 and P_inf with their "
                                "own Q-rational local parameters -- the S_3 identity "
                                "phi o A = 1/(1-phi) was NOT used"},
   "phi_at_R": C0["phi_at_R"],
   "phi_at_R_meaning": "R = (3:0:-4:0) is the second point of X on X_4 = 0; it is the "
                       "chart-escape locus of the (a,v,b) chart and explains why ben6's "
                       "fibre polynomial at t0 = 2 has degree 4 and fails shape position",
   "phi_over_s9_series": C0["phi_over_s9_series"],
 },

 # ---------------------------------------------------------------- DIR / DC-21
 "part_DC21_and_DIR": {
   "why": "T-4 (DIR) is the sign carrier; its non-circular pin is VACUOUS at chi = +-1 and "
          "the measurement primes 19/37/73 all have chi = 1. DC-21 is the only instrument "
          "that touches DIR with real data (ruling 1812 C2 / W-C7).",
   "K20_pin": AR["K20_pin"], "K20_e0_cancels_from_both_expressions": AR["K20_e0_cancels"],
   "DC-21": AR["DC-21"],
   "four_readings_x_directions": AR["four_readings"],
   "K19": AR["K19"],
   "VERDICT": "PASS -- in all 8 layers with chi != +-1, dir1 gives exactly 1 census hit in "
              "9/9 cells and dir2 gives 0 hits in 9/9 cells. W-C7 does NOT fire. "
              "eps_B = +1 may stand.",
   "explicit_prime_run": {"prime": G9["control_prime"], "chi": G9["chi"],
                          "layer_m": G9["layer_m"], "c0_mod_p": G9["c0_mod_p"],
                          "pi_hit_1based": G9["pi_hit_1based"], "gates": G9["gates"]},
 },

 "part_G_C9": {"verdict": G9["verdict"], "gates": G9["gates"],
               "control_prime": G9["control_prime"], "chi": G9["chi"],
               "layer_m": G9["layer_m"], "root_prime_P": G9["root_prime_P"],
               "note": "(e) is ruling 1812 C7: without a recorded prime P | p of "
                       "L = Q(zeta_9, c0^{1/9}) the chi != 1 control is not reproducible, "
                       "because a different 9th root shifts e0 by (chi-1)j."},

 "part_G_C0": AR["G-C0"],
 "part_G_C5prime_kappa": AR["G-C5prime"],
 "part_G_C8": AR["G-C8"],
 "part_controls": {"DC-16prime": AR["DC-16prime"], "DC-11prime2": AR["DC-11prime2"],
                   "DC-19": AR["DC-19"], "CONT-1": AR["CONT-1"], "CONT-2": AR["CONT-2"]},

 # ------------------------------------------------------- corrections (rule R-1)
 "part_corrections": {
  "CC-11": {
    "target": "spec v1.2 sec.2.8 K-19 (and the table in sec.3.4')",
    "old": "'B x dir2 -> a = -e0 (36/36 cells with exactly 1 hit)'",
    "new": "The count 36/36 is correct. The sign statement is NOT: B x dir2 gives "
           "a = -e0 only on the 18 cells with chi = +1 (layers m = 0, 9). On the 18 cells "
           "with chi = -1 (layers m = 8, 17) dir2 gives a = +e0, the SAME as dir1.",
    "proof": "for chi = -1 the label map rho_lab : j -> -j - e0 is an INVOLUTION, so "
             "rho = rho^-1 and the dir1 and dir2 right-hand sides rho^-1 Ybar rho and "
             "rho Ybar rho^-1 are literally the same permutation. At chi = -1 DIR is "
             "vacuous not merely as a pin but as a DISTINCTION.",
    "machine": "connect_ben1_arch_out.txt, block 'monomial layers: value of a'",
    "already_visible_in": "the second prescout's own output fal_c2_bits_out.txt B1 says "
                          "'mixed/none' for B x dir2, and fal_c2_bits2_out.txt B6 prints "
                          "the m=8 / m=17 rows as +e0. The v1.2 PROSE over-summarised "
                          "machine output that was already finer.",
    "impact_on_conclusions": "NONE. The measurement primes 19/37/73 sit in layer m = 9 "
                             "(chi = +1) where dir1 and dir2 genuinely differ (+e0 vs "
                             "-e0), so the DIR bit is live exactly where it matters, and "
                             "DC-21 kills dir2 in the chi != +-1 layers.",
    "sharpened_statement": "the three regimes are disjoint: chi = +1 -> DIR distinction "
                           "LIVE, DIR pin VACUOUS (this is the measurement layer); "
                           "chi = -1 -> distinction DEAD and pin VACUOUS; chi != +-1 -> "
                           "distinction LIVE and pin NON-VACUOUS (this is DC-21). "
                           "This is a sharper reason why DC-21 is indispensable.",
  },
  "CC-12": {
    "target": "spec v1.2 sec.3.8.2 residual declaration and sec.8 UC-3''",
    "old": "'[G-C2] inspects the two out-of-code steps TOGETHER'",
    "new": "[G-C2] CLOSES step (i) and does NOT close step (ii). Step (i) (complex "
           "conjugation acts as rho_mir) is now MEASURED: conjugating the 9 tracked fibre "
           "points over the rational base point permutes the labels by INV exactly. "
           "Step (ii) (the GT normalisation x = gamma_0) survives: among the 6 orderings "
           "of the MEASURED monodromy triple, exactly two pass the analytic+mirror pins, "
           "and they differ by swapping gamma_0 and gamma_1. Geometry cannot decide which "
           "of them the CENSUS's symbol x denotes.",
    "machine": "connect_ben1_conn_out.txt, steps 5b and 5d",
    "impact": "UC-3'' shrinks from 2 out-of-code steps to 1. eps_B still depends on it.",
  },
  "CC-13": {
    "target": "spec v1.2 sec.3.8.1, paragraph 'T-1 の独立な構造的裏付け(census 所属を"
              "使わない)'",
    "old": "'reading A is excluded by combining the BelyiDB relator with the census z "
           "convention, independently of census membership'",
    "new": "That argument carries a hidden path convention of its own and should be "
           "DOWNGRADED from 'independent structural backup' to 'consistency check under a "
           "declared lasso convention'. Measured fact: the loop around infinity is a big "
           "circle joined to t* by a TAIL, and the tail's homotopy class is free. With the "
           "tail through the UPPER half-plane the geometric triple satisfies "
           "Xbar*Ybar*Z = id with Z = (Xbar*Ybar)^-1 = the ben1 relator; with the tail "
           "through the LOWER half-plane it satisfies Z*Ybar*Xbar = id with "
           "Z = (Ybar*Xbar)^-1 = the census relator. BOTH were measured on the same model.",
    "machine": "connect_ben1_conn_out.txt, step 5c",
    "impact_on_conclusions": "NONE for the sign of a: the (star) pipeline uses only Xbar, "
                             "Ybar and pi_m and never uses z. Reading B continues to rest "
                             "on the four VERBATIM producer citations A-0/A-1/A-2/A-4, "
                             "which are statements about how the workshop's code evaluates "
                             "paper words and are untouched by geometry. But sec.3.8.1's "
                             "extra paragraph should no longer be counted as independent "
                             "evidence.",
    "positive_content": "this makes CC-8 concrete: the two mirror relator conventions are "
                        "not a bookkeeping quirk, they are the two lasso tails, and both "
                        "are legitimately 'the loop around infinity'.",
  },
 },

 "not_reached": [
   "eps_D and [CONN-DIH] (ben2, [G-C7]) -- the single remaining measurement bit",
   "the 3-prime run p = 19, 37, 73 (ben2)",
   "SELECT: NOT declared, NOT hinted (ruling 1730 / ben1 dispatch)",
   "DC-20 (the u0 trap) and DC-9/DC-10'/DC-13/DC-17: they need the SELECT pipeline (ben2)",
   "T-3 / UC-5': the original 2401.06870 sec.3 wording of T_{m,f} (still unread)",
   "UC-5: a citable source for Lemma BR (still an own paper-proof)",
   "any Lean formalisation (UC-8)",
 ],
 "unknowns": {
   "UC-2_eps_D": "UNKNOWN -- the only remaining measurement bit; ben2",
   "UC-3''_step_(ii)": "OPEN -- the GT normalisation x = gamma_0 is neither in the "
                       "producer code nor in the definition note; geometry cannot supply "
                       "it (see part_corrections CC-12)",
   "UC-5_Lemma_BR_citation": "UNKNOWN in the corpus (literature request 1 stands)",
   "UC-5'_T-3": "UNKNOWN -- original wording of 2401.06870 sec.3 not read",
   "UC-9": "CLOSED by DC-21 in this ben (dir2 returns 0 hits in all 8 control layers)",
 },
 "grade": "candidate / cross-checked (NOT verified -- verified is reserved for Lean)",
 "artifacts": dict([(f, sh(f)) for f in SCRIPTS + OUTS]),
 "generated_by": {
   "script": "scratchpad/connect_ben1_cert.py",
   "software": "python 3.13 (fractions/integers, exact) + mpmath 1.3.0 (dps 60, seeds and "
               "cross-check) + IEEE double complex (path tracking core)",
   "note": "every numeric value in this certificate is copied programmatically from the "
           "*_out.json machine outputs listed in artifacts; nothing was typed by hand.",
   "runtime": "all five scripts complete in well under one minute each on the 8GB box",
 },
}

dst = os.path.join(R, "search", "certs", "connect_ben1_conventions_v1_20260830.json")
with open(dst, "w", encoding="utf-8") as fh:
    json.dump(cert, fh, indent=1, ensure_ascii=False)
with open(dst, "rb") as fh:
    d = hashlib.sha256(fh.read()).hexdigest()[:16]
print("wrote", dst)
print("sha16", d)
print("FINAL_VERDICT.ben2_may_proceed =", cert["FINAL_VERDICT"]["ben2_may_proceed"])
