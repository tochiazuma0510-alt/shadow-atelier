## scratchpad/koubou83_m3_l2_run_w3.g -- window 3/3 ([1152,154163] record b) only, standalone GAP session.
## Split out of koubou83_m3_l2_check_v1.g to keep each GAP process's resident memory small
## (this machine has an 8GB RAM constraint and was under heavy concurrent load from other
## sessions -- commander ruling 2026-08-23: per-window split, no algorithmic change).
Read("scratchpad/koubou83_m3_l2_lib_v1.g");;

RUNNER_PATH := "scratchpad/koubou83_m3_l2_run_w3.g";;
RUNNER_RAW := StringFile(RUNNER_PATH);;
RUNNER_SHA256 := HexSHA256(RUNNER_RAW);;
LIB_PATH := "scratchpad/koubou83_m3_l2_lib_v1.g";;
LIB_RAW := StringFile(LIB_PATH);;
LIB_SHA256 := HexSHA256(LIB_RAW);;

Print("############################################################\n");
Print("# koubou83_m3_l2_run_w3.g -- window [1152,154163] (record b) only\n");
Print("############################################################\n");

S154163b := BuildWindowFromWords(Recs154163[2].index, Recs154163[2].words);;
Wwin154163b := MakeWindow(S154163b.s1, S154163b.s2);;

## PIN assertions (fail-closed, structural pins) -- generator-type pin before any downstream use
if Size(Wwin154163b.PN) <> 192 then Error("PIN: |G| != 192 for 154163b"); fi;
if Wwin154163b.Nord <> 12 then Error("PIN: N_ord != 12 for 154163b"); fi;

SM_154163b := StructMeasure(Wwin154163b, "1152-154163b");;
if SM_154163b.p_size <> 64 then Error("PIN: |P| != 64"); fi;
if SM_154163b.pp_size <> 4 then Error("PIN: |[P,P]| != 4"); fi;
if not SM_154163b.is_4_4 then Error("PIN: P^ab abelian invariants != [4,4]"); fi;

Print("  [", SM_154163b.label, "] |G|=", SM_154163b.g_order, " |P|=", SM_154163b.p_size,
      " |[P,P]|=", SM_154163b.pp_size, " |P^ab|=", SM_154163b.pab_size,
      " invariants=", SM_154163b.abelian_invariants,
      " x3,y3,z3 in [P,P]: ", [SM_154163b.x3_in_PP, SM_154163b.y3_in_PP, SM_154163b.z3_in_PP],
      " <x3,y3,z3>^G = [P,P]: ", SM_154163b.ncl_eq_PP,
      " Ad(x) matrix=", SM_154163b.A_matrix, " det=", SM_154163b.A_det, " trace=", SM_154163b.A_trace,
      " order=", SM_154163b.A_order, " fixed(nontrivial)=", SM_154163b.A_fixed_nontrivial_count, "\n");

SS_154163b := ShadowSweep(SM_154163b, "1152-154163b");;
Print("  [", SS_154163b.label, "] shadow_total=", SS_154163b.shadow_total,
      " weil_pass=", SS_154163b.weil_pass_count, "/", SS_154163b.weil_total,
      " psi_image_size=", SS_154163b.psi_image_size, " psi_kernel_size=", SS_154163b.psi_kernel_size,
      " ker_chi_vir_size=", SS_154163b.ker_chi_vir_size, " h0_size=", SS_154163b.h0_size,
      " distinct_h0=", SS_154163b.distinct_h0_matrix_count,
      " distinct_kerchi=", SS_154163b.distinct_ker_chi_matrix_count,
      " kerchi_matches_target6=", SS_154163b.theta_ab_kerchi_matches_target6,
      " t_candidates=", SS_154163b.t_matrix, "\n");

Aux_154163b := GL2Z4Aux(SM_154163b.A_matrix);;
Print("  [1152-154163b] |Aut(Pab)|=", Aux_154163b.aut_pab_size,
      " |C(AdX)|=", Aux_154163b.centralizer_size, " |<AdX>|=", Aux_154163b.cyclic_A_size,
      " |N(<AdX>)|=", Aux_154163b.normalizer_size, "\n");

out := Concatenation(
  "{",
  "\"schema\":\"shadow-atelier/koubou83_m3_l2_indepcheck_v1/part\",",
  "\"part_label\":\"1152-154163b\",",
  "\"gap_version\":", JStr(GAPInfo.Version), ",",
  "\"provenance\":{",
    "\"input_data_file\":\"search/iso_census83_deep15_data.g\",",
    "\"input_data_sha256\":", JStr(INPUT_DATA_SHA256), ",",
    "\"input_week3_battery_common_sha256\":", JStr(INPUT_WBC_SHA256), ",",
    "\"input_gaplib_common_sha256\":", JStr(INPUT_GAPLIB_SHA256), ",",
    "\"input_prelude_sha256\":", JStr(INPUT_PRELUDE_SHA256), ",",
    "\"lib_path\":", JStr(LIB_PATH), ",",
    "\"lib_sha256\":", JStr(LIB_SHA256), ",",
    "\"runner_path\":", JStr(RUNNER_PATH), ",",
    "\"runner_sha256\":", JStr(RUNNER_SHA256),
  "},",
  "\"w1_semantic_gate\":{",
    "\"gate_id\":", JStr(W1_GATE.gate_id), ",",
    "\"positive_identity_pass\":", JB(W1_GATE.positive_identity_pass), ",",
    "\"former_error_rejected\":", JB(W1_GATE.former_error_rejected), ",",
    "\"noncentral_fixture_pass\":", JB(W1_GATE.noncentral_fixture_pass), ",",
    "\"overall_pass\":", JB(W1_GATE.overall_pass),
  "},",
  "\"task1_struct_measurement\":", JStructRow(SM_154163b), ",",
  "\"task2_shadow_sweep\":", JShadowRow(SS_154163b), ",",
  "\"task3_gl2z4_aux\":", JAuxRow("1152-154163b", Aux_154163b), ",",
  "\"elapsed_wall_ms\":", String(GAPLIB_WallElapsedMs() - t0Global),
  "}"
);;

WriteFile("search/certs/koubou83_m3_l2_indepcheck_v1_part_w3_20260823.json", out);;
Print("\nWrote search/certs/koubou83_m3_l2_indepcheck_v1_part_w3_20260823.json\n");
Print("KOUBOU83_M3_L2_RUN_W3_DONE\n");
QUIT;
