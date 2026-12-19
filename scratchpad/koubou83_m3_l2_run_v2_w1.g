## scratchpad/koubou83_m3_l2_run_v2_w1.g -- v2 (linear evaluation), window 1/3 ([1152,154161]),
## standalone GAP session. Split per-window because calling the same heavy group-construction
## machinery repeatedly within ONE GAP session was independently confirmed to degrade badly
## (session-level GAP cost, not an algorithmic issue in the per-window logic itself, which was
## separately measured at ~165ms in isolation).
Read("scratchpad/koubou83_m3_l2_lib_v2.g");;

RUNNER_PATH := "scratchpad/koubou83_m3_l2_run_v2_w1.g";;
RUNNER_RAW := StringFile(RUNNER_PATH);;
RUNNER_SHA256 := HexSHA256(RUNNER_RAW);;
LIB_PATH := "scratchpad/koubou83_m3_l2_lib_v2.g";;
LIB_RAW := StringFile(LIB_PATH);;
LIB_SHA256 := HexSHA256(LIB_RAW);;

Print("############################################################\n");
Print("# koubou83_m3_l2_run_v2_w1.g -- window [1152,154161] only (linear evaluation)\n");
Print("############################################################\n");

S154161 := BuildWindowFromWords(Rec154161.index, Rec154161.words);;
Wwin154161 := MakeWindow(S154161.s1, S154161.s2);;
if Size(Wwin154161.PN) <> 192 then Error("PIN: |G| != 192 for 154161"); fi;
if Wwin154161.Nord <> 12 then Error("PIN: N_ord != 12 for 154161"); fi;

RW := RunWindow(Wwin154161, "1152-154161");;
Print("  [1152-154161] self-test=", RW.self_test.zero_to_I and RW.self_test.f1_to_A and RW.self_test.f2_to_A2,
      " weil=", RW.weil_pass_count, "/48",
      " destructive_pass(expect0)=", RW.destructive_control_pass_count,
      " semilinear=", RW.semilinear_pass_count, "/48",
      " theta_t=", RW.theta_t_identification, "\n");

Aux := GL2Z4Aux(A_CONST);;
Print("  |Aut(Pab)|=", Aux.aut_pab_size, " |C(A)|=", Aux.centralizer_size,
      " |<A>|=", Aux.cyclic_A_size, " |N(<A>)|=", Aux.normalizer_size, "\n");

out := Concatenation(
  "{",
  "\"part_label\":\"1152-154161\",",
  "\"gap_version\":", JStr(GAPInfo.Version), ",",
  "\"provenance\":{",
    "\"input_data_file\":\"search/iso_census83_deep15_data.g\",",
    "\"input_data_sha256\":", JStr(INPUT_DATA_SHA256), ",",
    "\"input_week3_battery_common_sha256\":", JStr(INPUT_WBC_SHA256), ",",
    "\"input_gaplib_common_sha256\":", JStr(INPUT_GAPLIB_SHA256), ",",
    "\"input_prelude_sha256\":", JStr(INPUT_PRELUDE_SHA256), ",",
    "\"linear_spec_path\":", JStr(SPEC_PATH), ",",
    "\"linear_spec_sha256\":", JStr(SPEC_SHA256), ",",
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
  "\"ad_convention\":{",
    "\"paper_ad_x(u)\":\"x*u*x^-1\",",
    "\"gap_power_convention\":\"u^x = x^-1*u*x\",",
    "\"A_const\":", JMat(A_CONST),
  "},",
  "\"gl2z4_aux_universal\":{",
    "\"aut_pab_size\":", String(Aux.aut_pab_size), ",",
    "\"centralizer_A_size\":", String(Aux.centralizer_size), ",",
    "\"cyclic_A_size\":", String(Aux.cyclic_A_size), ",",
    "\"normalizer_cyclic_A_size\":", String(Aux.normalizer_size),
  "},",
  "\"run_window\":", JRunWindow(RW), ",",
  "\"elapsed_wall_ms\":", String(GAPLIB_WallElapsedMs() - t0Global),
  "}"
);;

WriteFile("search/certs/koubou83_m3_l2_indepcheck_v1_part_v2_w1_20260823.json", out);;
Print("\nWrote search/certs/koubou83_m3_l2_indepcheck_v1_part_v2_w1_20260823.json\n");
Print("KOUBOU83_M3_L2_RUN_V2_W1_DONE\n");
QUIT;
