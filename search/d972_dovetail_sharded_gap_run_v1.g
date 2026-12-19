#############################################################################
## d972_dovetail_sharded_gap_run_v1.g
##
## One-shard adapter for the registered generic gap-run.yml workflow.  The
## source handoff/plan must already be staged under the fixed bundle root;
## this adapter cannot fetch a GitHub Actions artifact and therefore stops
## closed when that root is absent.  The staged plan is authoritative: no
## shard, H, Aut(H), or 972 target data is accepted from the preamble.
##
## The shell supervisor below is deliberately generated from fixed constants.
## It runs the existing v3 producer under the v3 DMTCP contract, preserves a
## resumable checkpoint on the fixed four-hour slice, and invokes the existing
## independent checker only after a producer-complete outcome.  A checker seal
## is copied into the driver receipt but never upgraded to global B.  The
## typed promotion is additionally rejected unless the independent hardening
## checker opens the marked-rho and per-gate evidence files.
##
## There is no QUIT: gap-run.yml reads this file as a normal GAP script.
#############################################################################

D972DGABundleRoot := "search/certs/d972_dovetail_shard_bundle_v3";;
D972DGARuntimeRoot := "ci/out/d972_dovetail_sharded_gap_runtime_v1";;
D972DGASupervisorPath := "ci/out/d972_dovetail_sharded_gap_supervisor_v1.sh";;
D972DGADriverReceiptPath := "ci/out/d972_dovetail_sharded_gap_run_v1.json";;
D972DGATypedPromotionPath := Concatenation(
  D972DGARuntimeRoot,"/typed-promotion.json");;
D972DGATypedGateStatusPath := Concatenation(
  D972DGARuntimeRoot,"/typed-promotion-check.rc");;
D972DGAHardeningStatusPath := Concatenation(
  D972DGARuntimeRoot,"/typed-promotion-hardening.rc");;
D972DGAOutcomePath := Concatenation(D972DGARuntimeRoot,"/supervisor.outcome");;
D972DGASupervisorRcPath := Concatenation(D972DGARuntimeRoot,"/supervisor.rc");;
D972DGACheckerStatusPath := "ci/out/d972_dovetail_sharded_gap_checker.status";;
D972DGASealStatusPath := "ci/out/d972_dovetail_sharded_gap_seal.status";;
D972DGAPlanCheckStatusPath := Concatenation(D972DGARuntimeRoot,"/plan-check.rc");;
D972DGAPlanCheckLogPath := Concatenation(D972DGARuntimeRoot,"/plan-check.log");;
D972DGASupervisorLogPath := "ci/out/d972_dovetail_sharded_gap_supervisor.log";;
D972DGACheckerLogPath := "ci/out/d972_dovetail_sharded_gap_checker.log";;
D972DGASealLogPath := "ci/out/d972_dovetail_sharded_gap_seal.log";;
D972DGADriverStatusPath := "ci/out/d972_dovetail_sharded_gap_driver.status";;
D972DGACheckerPath := "search/check_d972_dovetail_sharded_v3.py";;
D972DGAHardeningCheckerPath :=
  "search/check_d972_b4_typed_promotion_hardened_v1.py";;
D972DGAHardeningManifestPath :=
  "search/d972_b4_typed_promotion_hardening_manifest_v1.json";;
D972DGAProducerPath := "search/d972_dovetail_sharded_v3.py";;
D972DGAManifestPath := "search/d972_dovetail_sharded_manifest_v3.json";;
D972DGAV2ManifestPath := "search/d972_dovetail_manifest_v2.json";;
D972DGAV3Contract :=
  "8e597b101b3ba612b3ea3cc555fe74d14021b8dcf3e73b28bcf0539a8fd34acc";;
D972DGAV2Contract :=
  "7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df";;
D972DGAInputDigest :=
  "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969";;
D972DGAUniverse :=
  "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2";;
D972DGACampaign := "d972-roof-A-semidecision-sharded-v3";;

D972DGASelftest := 0;;
if IsBound(D972_SHARD_ADAPTER_SELFTEST) then
  D972DGASelftest := D972_SHARD_ADAPTER_SELFTEST;
fi;
if not IsInt(D972DGASelftest) or not D972DGASelftest in [0,1] then
  Error("D972 sharded gap adapter: SELFTEST must be integer 0 or 1");
fi;

D972DGAShellQuote := function(s)
  local c;
  if not IsString(s) then
    Error("D972 sharded gap adapter: shell path is not a string");
  fi;
  if Position(s,CharInt(96))<>fail then
    Error("D972 sharded gap adapter: unsafe shell path");
  fi;
  for c in ["'","$","\\","\n","\r",";","|","&",
            ">","<","(",")"] do
    if PositionSublist(s,c)<>fail then
      Error("D972 sharded gap adapter: unsafe shell path");
    fi;
  od;
  return Concatenation("'",s,"'");
end;;

D972DGAJoin := function(xs,sep)
  local z,i;
  if Length(xs)=0 then return ""; fi;
  z:=xs[1];
  if Length(xs)>1 then
    for i in [2..Length(xs)] do z:=Concatenation(z,sep,xs[i]); od;
  fi;
  return z;
end;;

D972DGAJson := function(x)
  local p,i,names;
  if x=true then return "true"; fi;
  if x=false then return "false"; fi;
  if x=fail then return "null"; fi;
  if IsInt(x) then return String(x); fi;
  if IsString(x) then
    return Concatenation("\"",ReplacedString(
      ReplacedString(x,"\\","\\\\"),"\"","\\\""),"\"");
  fi;
  if IsList(x) and Length(x)=0 then return "[]"; fi;
  if IsRecord(x) then
    names:=SortedList(RecNames(x));
    p:=List(names,i->Concatenation("\"",i,"\":",D972DGAJson(x.(i))));
    return Concatenation("{",D972DGAJoin(p,","),"}");
  fi;
  if not IsList(x) then
    Error("D972 sharded gap adapter: JSON type drift");
  fi;
  p:=List([1..Length(x)],i->D972DGAJson(x[i]));
  return Concatenation("[",D972DGAJoin(p,","),"]");
end;;

D972DGAWriteText := function(path,text)
  local f;
  f:=OutputTextFile(path,false);
  if f=fail then Error("D972 sharded gap adapter: cannot write text"); fi;
  SetPrintFormattingStatus(f,false);
  PrintTo(f,text);
  CloseStream(f);
end;;

D972DGAWriteJson := function(path,obj)
  D972DGAWriteText(path,Concatenation(D972DGAJson(obj),"\n"));
end;;

D972DGARead := function(path)
  return StringFile(path);
end;;

D972DGAFileSHA := function(path)
  local raw;
  raw:=D972DGARead(path);
  if raw=fail then return fail; fi;
  return HexSHA256(raw);
end;;

## Exec() has no portable return-value API in all GAP builds.  Each fixed
## command writes an explicit decimal/status token, while the GAP process stays
## alive so generic gap-run.yml still uploads ci/out on a fail-closed stop.
D972DGARunFixed := function(command,status_path,log_path)
  local full,raw;
  full:=Concatenation(
    "rm -f ",D972DGAShellQuote(status_path),"; ",command,
    " > ",D972DGAShellQuote(log_path)," 2>&1; ",
    "rc=$?; printf '%s' \"$rc\" > ",D972DGAShellQuote(status_path));
  Exec(full);
  raw:=D972DGARead(status_path);
  if raw=fail then return "MISSING"; fi;
  return raw;
end;;

## The script is written as separate fixed lines to keep shell quoting and
## checkpoint semantics auditable.  No value from the dispatch preamble enters
## this text.
D972DGASupervisorLines := [
  "#!/usr/bin/env bash",
  "set -u",
  "BUNDLE='search/certs/d972_dovetail_shard_bundle_v3'",
  "RUNTIME='ci/out/d972_dovetail_sharded_gap_runtime_v1'",
  "PRODUCER='search/d972_dovetail_sharded_v3.py'",
  "CHECKER='search/check_d972_dovetail_sharded_v3.py'",
  "HARDENING_CHECKER='search/check_d972_b4_typed_promotion_hardened_v1.py'",
  "HARDENING_MANIFEST='search/d972_b4_typed_promotion_hardening_manifest_v1.json'",
  "HANDOFF=\"$RUNTIME/handoff.json\"",
  "PLAN=\"$RUNTIME/plan.json\"",
  "STATE=\"$RUNTIME/state.json\"",
  "OUT=\"$RUNTIME/out\"",
  "SEAL=\"$RUNTIME/final-v3-seal.json\"",
  "TYPED_PROMOTION=\"$RUNTIME/typed-promotion.json\"",
  "PORT=''",
  "mkdir -p 'ci/out'",
  "rm -rf -- \"$RUNTIME\"",
  "mkdir -p \"$RUNTIME\"",
  "stop() {",
  "  label=\"$1\"; code=\"$2\";",
  "  printf '%s' \"$label\" > \"$RUNTIME/supervisor.outcome\"",
  "  printf '%s' \"$code\" > \"$RUNTIME/supervisor.rc\"",
  "  if [ -n \"${PORT:-}\" ]; then DMTCP_COORD_HOST=127.0.0.1 DMTCP_COORD_PORT=\"$PORT\" dmtcp_command --quit > \"$RUNTIME/coordinator-quit.log\" 2>&1 || true; fi",
  "  exit 0",
  "}",
  "if [ ! -d \"$BUNDLE\" ] || [ -L \"$BUNDLE\" ]; then stop SOURCE_BUNDLE_MISSING 10; fi",
  "if find \"$BUNDLE\" -type l -print -quit | grep -q .; then stop SOURCE_BUNDLE_SYMLINK_STOP 11; fi",
  "if [ ! -f \"$BUNDLE/handoff.json\" ] || [ ! -f \"$BUNDLE/plan.json\" ]; then stop SOURCE_HANDOFF_PLAN_MISSING 12; fi",
  "if ! cp -a \"$BUNDLE/.\" \"$RUNTIME/\"; then stop SOURCE_BUNDLE_COPY_STOP 13; fi",
  "if ! cmp --silent \"$BUNDLE/handoff.json\" \"$RUNTIME/handoff.json\"; then stop SOURCE_HANDOFF_COPY_DRIFT 14; fi",
  "if ! cmp --silent \"$BUNDLE/plan.json\" \"$RUNTIME/plan.json\"; then stop SOURCE_PLAN_COPY_DRIFT 15; fi",
  "if [ ! -f \"$TYPED_PROMOTION\" ]; then stop TYPED_PROMOTION_GATE_MISSING 16; fi",
  "python3 -B -c 'import json; x=json.load(open(\"ci/out/d972_dovetail_sharded_gap_runtime_v1/typed-promotion.json\")); c=x.get(\"canonical_binding\",{}); f=x.get(\"finite_image\",{}); required={\"UNKNOWN_NO_CANONICAL_F6_158_972\",\"UNKNOWN_NO_TYPED_FINITE_IMAGE\",\"UNKNOWN_NO_PB4_SEMANTIC_MAP\",\"UNKNOWN_NO_FIVE_COFASE_BINDING\",\"UNKNOWN_NO_M_BINDING\",\"UNKNOWN_NO_KERNEL_CORE_ISOLATED\",\"UNKNOWN_FACE_CORE_VACUOUS\",\"UNKNOWN_NO_FULL_FIBER_COMPLETENESS\",\"UNKNOWN_NO_PENTAGON_D_TILDE\",\"UNKNOWN_NO_B4_GT_PAIR\"}; gates=x.get(\"gates\",[]); d=x.get(\"defect_permutation\"); assert x.get(\"schema\")==\"d972-b4-typed-promotion/v1\" and x.get(\"status\")==\"B4_A_TYPED_FINITE_PROMOTED\" and x.get(\"global_status\")==\"GLOBAL_SURVIVAL_UNKNOWN\" and x.get(\"finite_scope\") is True; assert c.get(\"input_sha256\")==\"c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9\" and c.get(\"relator_sha256\")==\"12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e\" and c.get(\"roof_sha256\")==\"3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8\" and c.get(\"target_key_digest\")==\"9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62\" and c.get(\"norm_sha256\")==\"ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e\" and c.get(\"word_canonical_sha256\")==\"283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930\" and c.get(\"generator_count\")==6 and c.get(\"relator_count\")==158 and c.get(\"roof_count\")==972 and c.get(\"unique_norm_count\")==486; assert f.get(\"rho5\") is True and f.get(\"relators_all_pass\") is True and f.get(\"independent_status\")==\"B4_A_SIDE_CROSSCHECKED\"; assert isinstance(gates,list) and {g.get(\"code\") for g in gates}==required and all(g.get(\"status\")==\"PASS\" for g in gates); assert isinstance(d,list) and bool(d) and any(v != i+1 for i,v in enumerate(d))' > \"$RUNTIME/typed-promotion-check.log\" 2>&1",
  "typed_rc=$?",
  "printf '%s' \"$typed_rc\" > \"$RUNTIME/typed-promotion-check.rc\"",
  "if [ \"$typed_rc\" -ne 0 ]; then stop TYPED_PROMOTION_GATE_STOP 17; fi",
  "if [ ! -f \"$HARDENING_CHECKER\" ] || [ ! -f \"$HARDENING_MANIFEST\" ]; then stop TYPED_HARDENING_SOURCE_MISSING 30; fi",
  "python3 -B \"$HARDENING_CHECKER\" --verify --receipt \"$TYPED_PROMOTION\" --bundle-root \"$RUNTIME\" --manifest \"$HARDENING_MANIFEST\" > \"$RUNTIME/typed-promotion-hardening.log\" 2>&1",
  "hardening_rc=$?",
  "printf '%s' \"$hardening_rc\" > \"$RUNTIME/typed-promotion-hardening.rc\"",
  "if [ \"$hardening_rc\" -ne 0 ]; then stop TYPED_PROMOTION_HARDENING_STOP 31; fi",
  "python3 -B \"$CHECKER\" --validate-plan --handoff \"$HANDOFF\" --plan \"$PLAN\" > \"$RUNTIME/plan-check.log\" 2>&1",
  "plan_rc=$?",
  "printf '%s' \"$plan_rc\" > \"$RUNTIME/plan-check.rc\"",
  "if [ \"$plan_rc\" -ne 0 ]; then stop PLAN_VALIDATION_STOP 18; fi",
  "for command_name in python3 gap dmtcp dmtcp_coordinator dmtcp_launch dmtcp_restart dmtcp_command; do command -v \"$command_name\" >/dev/null 2>&1 || stop RUNTIME_TOOL_MISSING 19; done",
  "dmtcp_version=$(dmtcp_launch --version 2>&1)",
  "printf '%s\\n' \"$dmtcp_version\" > \"$RUNTIME/dmtcp-version.txt\"",
  "case \"$dmtcp_version\" in *DMTCP*4.2.0*) ;; *) stop DMTCP_VERSION_STOP 20 ;; esac",
  "source_run_id=$(python3 -B -c 'import json; x=json.load(open(\"ci/out/d972_dovetail_shard_runtime_v1/handoff.json\")); s=x.get(\"source\",{}).get(\"run_id\"); assert isinstance(s,str) and s.isdigit() and not s.startswith(\"0\"); print(s)' 2> \"$RUNTIME/source-run.log\")",
  "source_rc=$?",
  "printf '%s' \"$source_run_id\" > \"$RUNTIME/source-run-id\"",
  "if [ \"$source_rc\" -ne 0 ] || [ -z \"$source_run_id\" ]; then stop SOURCE_RUN_ID_STOP 21; fi",
  "CURRENT_RUN_ID=\"${GITHUB_RUN_ID:-}\"",
  "CURRENT_RUN_ATTEMPT=\"${GITHUB_RUN_ATTEMPT:-1}\"",
  "CURRENT_EVENT=\"${GITHUB_EVENT_NAME:-workflow_dispatch}\"",
  "CURRENT_COMMIT=\"${GITHUB_SHA:-}\"",
  "if [ -z \"$CURRENT_RUN_ID\" ] || [ -z \"$CURRENT_COMMIT\" ]; then stop GHA_METADATA_STOP 22; fi",
  "mkdir -p \"$RUNTIME/ckpt\" \"$RUNTIME/tmp\" \"$RUNTIME/home\" \"$OUT\"",
  "rm -f \"$RUNTIME/coordinator.port\"",
  "dmtcp_coordinator --daemon --coord-port 0 --port-file \"$RUNTIME/coordinator.port\" > \"$RUNTIME/coordinator.log\" 2>&1",
  "coordinator_rc=$?",
  "if [ \"$coordinator_rc\" -ne 0 ]; then stop DMTCP_COORDINATOR_STOP 23; fi",
  "i=0",
  "while [ \"$i\" -lt 100 ] && [ ! -s \"$RUNTIME/coordinator.port\" ]; do sleep 0.1; i=$((i+1)); done",
  "if [ ! -s \"$RUNTIME/coordinator.port\" ]; then stop DMTCP_PORT_STOP 24; fi",
  "PORT=$(cat \"$RUNTIME/coordinator.port\")",
  "case \"$PORT\" in ''|*[!0-9]*) stop DMTCP_PORT_MALFORMED 25 ;; esac",
  "if [ \"$PORT\" -le 0 ]; then stop DMTCP_PORT_MALFORMED 26; fi",
  "CKPT_DIR=\"$RUNTIME/ckpt/current\"",
  "mkdir -p \"$CKPT_DIR\"",
  "mapfile -t images < <(find \"$RUNTIME/ckpt\" -type f -name '*.dmtcp' -print | sort)",
  "if [ \"${#images[@]}\" -gt 0 ]; then",
  "  env -i PATH=\"$PATH\" HOME=\"$RUNTIME/home\" LANG=C.UTF-8 LC_ALL=C.UTF-8 PYTHONHASHSEED=0 TMPDIR=\"$RUNTIME/tmp\" D972_DMTCP_ENABLED=1 D972_DMTCP_CONTRACT_SHA256='7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df' D972_V3_CONTRACT_SHA256='8e597b101b3ba612b3ea3cc555fe74d14021b8dcf3e73b28bcf0539a8fd34acc' D972_DMTCP_VERSION=\"$dmtcp_version\" D972_DMTCP_GENERATION=1 DMTCP_COORD_HOST=127.0.0.1 DMTCP_COORD_PORT=\"$PORT\" DMTCP_CHECKPOINT_DIR=\"$CKPT_DIR\" DMTCP_CHECKPOINT_INTERVAL=0 DMTCP_GZIP=1 dmtcp_restart --join --ckptdir \"$CKPT_DIR\" \"${images[@]}\" > \"$RUNTIME/producer.log\" 2>&1 &",
  "else",
  "  env -i PATH=\"$PATH\" HOME=\"$RUNTIME/home\" LANG=C.UTF-8 LC_ALL=C.UTF-8 PYTHONHASHSEED=0 TMPDIR=\"$RUNTIME/tmp\" CURRENT_COMMIT=\"$CURRENT_COMMIT\" CURRENT_EVENT=\"$CURRENT_EVENT\" CURRENT_RUN_ATTEMPT=\"$CURRENT_RUN_ATTEMPT\" CURRENT_RUN_ID=\"$CURRENT_RUN_ID\" D972_SOURCE_COMMIT=\"$CURRENT_COMMIT\" SOURCE_RUN_ID=\"$source_run_id\" D972_DMTCP_ENABLED=1 D972_DMTCP_CONTRACT_SHA256='7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df' D972_V3_CONTRACT_SHA256='8e597b101b3ba612b3ea3cc555fe74d14021b8dcf3e73b28bcf0539a8fd34acc' D972_DMTCP_VERSION=\"$dmtcp_version\" D972_DMTCP_GENERATION=0 DMTCP_COORD_HOST=127.0.0.1 DMTCP_COORD_PORT=\"$PORT\" DMTCP_CHECKPOINT_DIR=\"$CKPT_DIR\" DMTCP_CHECKPOINT_INTERVAL=0 DMTCP_GZIP=1 dmtcp_launch --join --ckpt-open-files --ckptdir \"$CKPT_DIR\" python3 \"$PRODUCER\" --run --handoff \"$HANDOFF\" --plan \"$PLAN\" --state \"$STATE\" --out-dir \"$OUT\" > \"$RUNTIME/producer.log\" 2>&1 &",
  "fi",
  "producer_pid=$!",
  "deadline=$((SECONDS + 14400))",
  "while kill -0 \"$producer_pid\" 2>/dev/null && [ \"$SECONDS\" -lt \"$deadline\" ]; do sleep 20; done",
  "if kill -0 \"$producer_pid\" 2>/dev/null; then",
  "  DMTCP_COORD_HOST=127.0.0.1 DMTCP_COORD_PORT=\"$PORT\" dmtcp_command --kcheckpoint > \"$RUNTIME/checkpoint-command.txt\" 2>&1",
  "  checkpoint_rc=$?",
  "  printf '%s' \"$checkpoint_rc\" > \"$RUNTIME/checkpoint-command.rc\"",
  "  if [ \"$checkpoint_rc\" -ne 2 ] || ! grep -Fq -- 'Computation was checkpointed and killed.' \"$RUNTIME/checkpoint-command.txt\"; then wait \"$producer_pid\" 2>/dev/null || true; stop DMTCP_CHECKPOINT_STOP 27; fi",
  "  if [ ! -e \"$CKPT_DIR/dmtcp_restart_script.sh\" ]; then wait \"$producer_pid\" 2>/dev/null || true; stop DMTCP_RESTART_SCRIPT_MISSING 28; fi",
  "  if ! find \"$RUNTIME/ckpt\" -maxdepth 1 -type f -name '*.dmtcp' -print -quit | grep -q .; then wait \"$producer_pid\" 2>/dev/null || true; stop DMTCP_IMAGE_MISSING 29; fi",
  "  wait \"$producer_pid\" 2>/dev/null || true",
  "  DMTCP_COORD_HOST=127.0.0.1 DMTCP_COORD_PORT=\"$PORT\" dmtcp_command --quit > \"$RUNTIME/coordinator-quit.log\" 2>&1 || true",
  "  printf '%s' UNKNOWN_RESUME > \"$RUNTIME/supervisor.outcome\"",
  "  printf '%s' 0 > \"$RUNTIME/supervisor.rc\"",
  "  exit 0",
  "fi",
  "wait \"$producer_pid\"",
  "producer_rc=$?",
  "printf '%s' \"$producer_rc\" > \"$RUNTIME/producer.rc\"",
  "DMTCP_COORD_HOST=127.0.0.1 DMTCP_COORD_PORT=\"$PORT\" dmtcp_command --quit > \"$RUNTIME/coordinator-quit.log\" 2>&1 || true",
  "if [ \"$producer_rc\" -eq 0 ]; then printf '%s' PRODUCER_COMPLETE > \"$RUNTIME/supervisor.outcome\"; else printf '%s' PRODUCER_EXIT_NONZERO > \"$RUNTIME/supervisor.outcome\"; fi",
  "printf '%s' \"$producer_rc\" > \"$RUNTIME/supervisor.rc\"",
  "exit 0"
];;
D972DGASupervisorScript := Concatenation(
  D972DGAJoin(D972DGASupervisorLines,"\n"),"\n");;

if D972DGASelftest=1 then
  if D972DGABundleRoot<>"search/certs/d972_dovetail_shard_bundle_v3" or
     D972DGARuntimeRoot<>"ci/out/d972_dovetail_sharded_gap_runtime_v1" or
     D972DGACheckerPath<>"search/check_d972_dovetail_sharded_v3.py" or
     D972DGAHardeningCheckerPath<>"search/check_d972_b4_typed_promotion_hardened_v1.py" or
     D972DGAHardeningManifestPath<>"search/d972_b4_typed_promotion_hardening_manifest_v1.json" or
     D972DGAProducerPath<>"search/d972_dovetail_sharded_v3.py" or
     D972DGATypedPromotionPath<>"ci/out/d972_dovetail_sharded_gap_runtime_v1/typed-promotion.json" or
     PositionSublist(D972DGASupervisorScript,"dmtcp_launch")=fail or
     PositionSublist(D972DGASupervisorScript,"--verify --receipt")=fail or
     PositionSublist(D972DGASupervisorScript,"TYPED_PROMOTION_HARDENING_STOP")=fail or
     PositionSublist(D972DGASupervisorScript,"UNKNOWN_RESUME")=fail then
    Error("D972 sharded gap adapter: fixed path/contract selftest drift");
  fi;
  D972DGAWriteJson(D972DGADriverReceiptPath,rec(
    schema:="d972-dovetail-sharded-gap-run/v1",
    mode:="staged_bundle_one_shard",
    status:="SELFTEST_PASS",
    source_bundle_root:=D972DGABundleRoot,
    campaign_id:=D972DGACampaign,
    universe_id:=D972DGAUniverse,
    input_digest:=D972DGAInputDigest,
    terminal_claim:="NONE; selftest only",
    global_b_status:="UNKNOWN_NOT_GLOBAL_B"));
  Print("D972_DOVETAIL_SHARDED_GAP_RUN_FINAL_MARKER status=SELFTEST_PASS\n");
else
  D972DGAWriteText(D972DGASupervisorPath,D972DGASupervisorScript);
  D972DGASupervisorCommand:=Concatenation(
    "bash ",D972DGAShellQuote(D972DGASupervisorPath));
  D972DGASupervisorRc:=D972DGARunFixed(D972DGASupervisorCommand,
    D972DGADriverStatusPath,D972DGASupervisorLogPath);
  D972DGAOutcome:=D972DGARead(D972DGAOutcomePath);
  if D972DGAOutcome=fail then D972DGAOutcome:="MISSING"; fi;
  D972DGATypedStatus:=D972DGARead(D972DGATypedGateStatusPath);
  if D972DGATypedStatus=fail then D972DGATypedStatus:="MISSING"; fi;
  D972DGAHardeningStatus:=D972DGARead(D972DGAHardeningStatusPath);
  if D972DGAHardeningStatus=fail then D972DGAHardeningStatus:="MISSING"; fi;

  ## The checker is independent and is never run against a checkpoint slice.
  ## Its nonzero status remains visible even though the outer shell command
  ## exits zero so gap-run.yml uploads ci/out on a fail-closed result.
  D972DGACheckerCommand:=Concatenation(
    "outcome=$(cat ",D972DGAShellQuote(D972DGAOutcomePath),
    " 2>/dev/null || true); if [ \"$outcome\" = 'PRODUCER_COMPLETE' ]; then ",
    "python3 -B ",D972DGAShellQuote(D972DGACheckerPath),
    " --verify-shard --handoff ",D972DGAShellQuote(
      Concatenation(D972DGARuntimeRoot,"/handoff.json")),
    " --plan ",D972DGAShellQuote(Concatenation(D972DGARuntimeRoot,"/plan.json")),
    " --state ",D972DGAShellQuote(Concatenation(D972DGARuntimeRoot,"/state.json")),
    " --out-dir ",D972DGAShellQuote(Concatenation(D972DGARuntimeRoot,"/out")),
    " --seal-output ",D972DGAShellQuote(Concatenation(
      D972DGARuntimeRoot,"/final-v3-seal.json")),
    " > ",D972DGAShellQuote(D972DGACheckerLogPath)," 2>&1; ",
    "rc=$?; printf '%s' \"$rc\" > ",D972DGAShellQuote(D972DGACheckerStatusPath),
    "; else printf '%s' SKIPPED_RESUME_OR_STOP > ",
    D972DGAShellQuote(D972DGACheckerStatusPath),"; fi");
  D972DGACheckerRc:=D972DGARunFixed(D972DGACheckerCommand,
    D972DGADriverStatusPath,D972DGACheckerLogPath);

  ## Read only the checker seal status.  The Python checker remains the sole
  ## authority for A; this extraction cannot manufacture a seal.
  D972DGASealCommand:=Concatenation(
    "if [ -f ",D972DGAShellQuote(Concatenation(
      D972DGARuntimeRoot,"/final-v3-seal.json"))," ]; then ",
    "python3 -B -c 'import json,sys; x=json.load(open(\"ci/out/d972_dovetail_sharded_gap_runtime_v1/final-v3-seal.json\")); assert x.get(\"schema\") == \"d972-dovetail-shard-final-seal/v3\"; sys.stdout.write(str(x.get(\"status\",\"\")))' > ",
    D972DGAShellQuote(D972DGASealStatusPath)," 2> ",
    D972DGAShellQuote(D972DGASealLogPath),"; rc=$?; ",
    "if [ \"$rc\" -ne 0 ]; then printf '%s' INVALID > ",
    D972DGAShellQuote(D972DGASealStatusPath),"; fi; ",
    "else printf '%s' MISSING > ",D972DGAShellQuote(D972DGASealStatusPath),
    "; fi");
  D972DGASealRc:=D972DGARunFixed(D972DGASealCommand,
    D972DGADriverStatusPath,D972DGASealLogPath);
  D972DGASealStatus:=D972DGARead(D972DGASealStatusPath);
  if D972DGASealStatus=fail then D972DGASealStatus:="MISSING"; fi;
  D972DGAPlanStatus:=D972DGARead(D972DGAPlanCheckStatusPath);
  if D972DGAPlanStatus=fail then D972DGAPlanStatus:="MISSING"; fi;
  D972DGAOutcomeSHA:=D972DGAFileSHA(D972DGAOutcomePath);
  D972DGABundleHandoffSHA:=D972DGAFileSHA(
    Concatenation(D972DGABundleRoot,"/handoff.json"));
  D972DGABundlePlanSHA:=D972DGAFileSHA(
    Concatenation(D972DGABundleRoot,"/plan.json"));
  D972DGARuntimeHandoffSHA:=D972DGAFileSHA(
    Concatenation(D972DGARuntimeRoot,"/handoff.json"));
  D972DGARuntimePlanSHA:=D972DGAFileSHA(
    Concatenation(D972DGARuntimeRoot,"/plan.json"));
  D972DGATypedPromotionSHA:=D972DGAFileSHA(D972DGATypedPromotionPath);
  D972DGAStateSHA:=D972DGAFileSHA(
    Concatenation(D972DGARuntimeRoot,"/state.json"));
  D972DGASealSHA:=D972DGAFileSHA(
    Concatenation(D972DGARuntimeRoot,"/final-v3-seal.json"));
  D972DGASourceRunID:=D972DGARead(
    Concatenation(D972DGARuntimeRoot,"/source-run-id"));
  if D972DGASourceRunID=fail then D972DGASourceRunID:=""; fi;

  D972DGAFinalStatus:="FAIL_CLOSED_UNKNOWN";
  D972DGATerminalClaim:="NONE";
  if D972DGAOutcome="UNKNOWN_RESUME" then
    D972DGAFinalStatus:="UNKNOWN_RESUME";
  elif D972DGAOutcome="PRODUCER_COMPLETE" and D972DGACheckerRc="0" and
       D972DGATypedStatus="0" and D972DGAHardeningStatus="0" then
    if D972DGASealStatus="A_TERMINAL" then
      D972DGAFinalStatus:="A_TERMINAL_SEALED";
      D972DGATerminalClaim:="A_TERMINAL_SHARD_ONLY";
    elif D972DGASealStatus="UNKNOWN_SHARD_EXHAUSTED_NO_ZERO" or
         D972DGASealStatus="UNKNOWN_SHARD_EXHAUSTED_NONISOLATED_ZERO" then
      D972DGAFinalStatus:="UNKNOWN_SHARD_SEALED";
    fi;
  fi;
  D972DGAWriteJson(D972DGADriverReceiptPath,rec(
    schema:="d972-dovetail-sharded-gap-run/v1",
    mode:="staged_bundle_one_shard",
    status:=D972DGAFinalStatus,
    source_bundle_root:=D972DGABundleRoot,
    runtime_root:=D972DGARuntimeRoot,
    source_run_id:=D972DGASourceRunID,
    campaign_id:=D972DGACampaign,
    universe_id:=D972DGAUniverse,
    input_digest:=D972DGAInputDigest,
    v3_contract_sha256:=D972DGAV3Contract,
    v2_dmtcp_contract_sha256:=D972DGAV2Contract,
    plan_validation_exit_code:=D972DGAPlanStatus,
    supervisor_exit_code:=D972DGASupervisorRc,
    supervisor_outcome:=D972DGAOutcome,
    checker_exit_code:=D972DGACheckerRc,
    typed_gate_exit_code:=D972DGATypedStatus,
    typed_hardening_exit_code:=D972DGAHardeningStatus,
    typed_promotion_file_sha256:=D972DGATypedPromotionSHA,
    typed_hardening_checker_sha256:=D972DGAFileSHA(
      D972DGAHardeningCheckerPath),
    typed_hardening_manifest_sha256:=D972DGAFileSHA(
      D972DGAHardeningManifestPath),
    seal_status:=D972DGASealStatus,
    bundle_handoff_file_sha256:=D972DGABundleHandoffSHA,
    bundle_plan_file_sha256:=D972DGABundlePlanSHA,
    runtime_handoff_file_sha256:=D972DGARuntimeHandoffSHA,
    runtime_plan_file_sha256:=D972DGARuntimePlanSHA,
    runtime_state_file_sha256:=D972DGAStateSHA,
    seal_file_sha256:=D972DGASealSHA,
    outcome_file_sha256:=D972DGAOutcomeSHA,
    terminal_claim:=D972DGATerminalClaim,
    global_b_status:="UNKNOWN_NOT_GLOBAL_B",
    provenance:=
      "STAGED_HANDOFF_PLAN_ONLY; generic gap-run cannot fetch the completed v2 artifact"));
  Print("D972_DOVETAIL_SHARDED_GAP_RUN_FINAL_MARKER status=",
    D972DGAFinalStatus," outcome=",D972DGAOutcome,
    " checker=",D972DGACheckerRc," hardening=",D972DGAHardeningStatus,
    " seal=",D972DGASealStatus,"\n");
fi;
