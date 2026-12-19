## scratchpad/koubou83_m3_l2_run_w1.g -- window 1/3 ([1152,154161]) only, standalone GAP session.
## Split out of koubou83_m3_l2_check_v1.g to keep each GAP process's resident memory small
## (this machine has an 8GB RAM constraint and was under heavy concurrent load from other
## sessions -- commander ruling 2026-08-23: per-window split, no algorithmic change).
Read("scratchpad/koubou83_m3_l2_lib_v1.g");;

RUNNER_PATH := "scratchpad/koubou83_m3_l2_run_w1.g";;
RUNNER_RAW := StringFile(RUNNER_PATH);;
RUNNER_SHA256 := HexSHA256(RUNNER_RAW);;
LIB_PATH := "scratchpad/koubou83_m3_l2_lib_v1.g";;
LIB_RAW := StringFile(LIB_PATH);;
LIB_SHA256 := HexSHA256(LIB_RAW);;

Print("############################################################\n");
Print("# koubou83_m3_l2_run_w1.g -- window [1152,154161] only\n");
Print("############################################################\n");

S154161 := BuildWindowFromWords(Rec154161.index, Rec154161.words);;
Wwin154161 := MakeWindow(S154161.s1, S154161.s2);;

## PIN assertions (fail-closed, structural pins) -- generator-type pin before any downstream use
if Size(Wwin154161.PN) <> 192 then Error("PIN: |G| != 192 for 154161"); fi;
if Wwin154161.Nord <> 12 then Error("PIN: N_ord != 12 for 154161"); fi;

SM_154161 := StructMeasure(Wwin154161, "1152-154161");;
if SM_154161.p_size <> 64 then Error("PIN: |P| != 64"); fi;
if SM_154161.pp_size <> 4 then Error("PIN: |[P,P]| != 4"); fi;
if not SM_154161.is_4_4 then Error("PIN: P^ab abelian invariants != [4,4]"); fi;

Print("  [", SM_154161.label, "] |G|=", SM_154161.g_order, " |P|=", SM_154161.p_size,
      " |[P,P]|=", SM_154161.pp_size, " |P^ab|=", SM_154161.pab_size,
      " invariants=", SM_154161.abelian_invariants,
      " x3,y3,z3 in [P,P]: ", [SM_154161.x3_in_PP, SM_154161.y3_in_PP, SM_154161.z3_in_PP],
      " <x3,y3,z3>^G = [P,P]: ", SM_154161.ncl_eq_PP,
      " Ad(x) matrix=", SM_154161.A_matrix, " det=", SM_154161.A_det, " trace=", SM_154161.A_trace,
      " order=", SM_154161.A_order, " fixed(nontrivial)=", SM_154161.A_fixed_nontrivial_count, "\n");

SS_154161 := ShadowSweep(SM_154161, "1152-154161");;
Print("  [", SS_154161.label, "] shadow_total=", SS_154161.shadow_total,
      " weil_pass=", SS_154161.weil_pass_count, "/", SS_154161.weil_total,
      " psi_image_size=", SS_154161.psi_image_size, " psi_kernel_size=", SS_154161.psi_kernel_size,
      " ker_chi_vir_size=", SS_154161.ker_chi_vir_size, " h0_size=", SS_154161.h0_size,
      " distinct_h0=", SS_154161.distinct_h0_matrix_count,
      " distinct_kerchi=", SS_154161.distinct_ker_chi_matrix_count,
      " kerchi_matches_target6=", SS_154161.theta_ab_kerchi_matches_target6,
      " t_candidates=", SS_154161.t_matrix, "\n");

Aux_154161 := GL2Z4Aux(SM_154161.A_matrix);;
Print("  [1152-154161] |Aut(Pab)|=", Aux_154161.aut_pab_size,
      " |C(AdX)|=", Aux_154161.centralizer_size, " |<AdX>|=", Aux_154161.cyclic_A_size,
      " |N(<AdX>)|=", Aux_154161.normalizer_size, "\n");

out := Concatenation(
  "{",
  "\"schema\":\"shadow-atelier/koubou83_m3_l2_indepcheck_v1/part\",",
  "\"part_label\":\"1152-154161\",",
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
  "\"task1_struct_measurement\":", JStructRow(SM_154161), ",",
  "\"task2_shadow_sweep\":", JShadowRow(SS_154161), ",",
  "\"task3_gl2z4_aux\":", JAuxRow("1152-154161", Aux_154161), ",",
  "\"elapsed_wall_ms\":", String(GAPLIB_WallElapsedMs() - t0Global),
  "}"
);;

WriteFile("search/certs/koubou83_m3_l2_indepcheck_v1_part_w1_20260823.json", out);;
Print("\nWrote search/certs/koubou83_m3_l2_indepcheck_v1_part_w1_20260823.json\n");
Print("KOUBOU83_M3_L2_RUN_W1_DONE\n");
QUIT;
