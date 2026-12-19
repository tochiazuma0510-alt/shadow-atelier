#############################################################################
## Task-169 registered joint-kernel coefficient intersection driver v1.
## ASCII only.  Producer and helper-nonshared checker are always serial.
#############################################################################

D972JK1Producer :=
  "search/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_v1.py";;
D972JK1Checker :=
  "crosscheck/check_d972_r07_760_l3_target6_joint_kernel_coeff_intersection_v1.py";;
D972JK1Preflight :=
  "search/certs/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_preflight_v1_20260827.json";;
D972JK1Artifact :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_v1.json";;
D972JK1Verdict :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_check_v1.json";;
D972JK1ProducerLog :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_producer_v1.log";;
D972JK1CheckerLog :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_checker_v1.log";;
D972JK1Timing :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_timing_v1.txt";;
D972JK1Hashes :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_hashes_v1.txt";;
D972JK1OK :=
  "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_v1.ok";;
D972JK1CheckpointDir :=
  "ci/out/d972_r07_760_l3_target6_delta_resume_v5_checkpoints";;
D972JK1InnerSeconds := 18000;;
D972JK1ProducerOuterSeconds := 19200;;
D972JK1CheckerOuterSeconds := 1200;;
D972JK1WorkflowSeconds := 21600;;
D972JK1MaxNewRelators := 11;;

## Finalized only after source and twice-identical preflight are frozen.
D972JK1Pins := [
  [D972JK1Producer,"TO_BE_FINALIZED",0],
  [D972JK1Checker,"TO_BE_FINALIZED",0],
  [D972JK1Preflight,"TO_BE_FINALIZED",0],
  ["sol/luna_task_169_r07_joint_kernel_coeff_intersection_v1.md",
   "6223245e9e3ec7476b5b0c55631d7bcea254c7890c5220f2b5866b9f31b22fa7",10445],
  ["sol/proof_r07_joint_kernel_coefficient_intersection_v107.md",
   "81f83d16abac3a8ffa59b6747b4b36e10796f353916ee4078c8c29c2ad2b07cd",9359],
  ["sol/proof_pb4_eleven_relator_presentation_equality_v108.md",
   "4a228f2b055fae7657ac5ca5b2e242eb05afcb04f6fb75ae79e9e776b3bca42f",6742],
  ["sol/proof_r07_full_e4_joint_orbit_selector_v109.md",
   "3224f0be545ac1ffe1d3c674087b30f55c0eb97fda0bd7702eb5f85b768255f0",11228],
  ["sol/luna_task_168_r07_jennings_legal_coefficients_v1.md",
   "4d85fd8f9ec69a618828c06498aa22922cf5372e21d10ed65280ca2468f5b7f1",7262],
  ["sol/luna_reply_168_r07_jennings_legal_coefficients_v1.md",
   "d22bed5ee8331fd5eb1d84256813699d0985df5a5bdf9a31152fdc448f847940",10692],
  ["search/d972_r07_760_l3_target6_legal_coefficients_v1.py",
   "7db4e174dec13e2f69f4011b09abcc52320699261b164b5eedb18a53fa64b962",57792],
  ["crosscheck/check_d972_r07_760_l3_target6_legal_coefficients_v1.py",
   "a54383185601e8251b7cbac87b6c57f89d3a8df8519cb93014b08a3893825e25",49633],
  ["search/d972_r07_760_l3_target6_legal_coefficients_gha_driver_v1.g",
   "bad7911b0958983aacd541bb682b0f14a2903de02cecfc01043b593b17ab1e16",19176],
  ["search/certs/d972_r07_760_l3_target6_legal_coefficients_preflight_v1_20260827.json",
   "f390f53e6fc840f41009eb31beab519e36b4989b49ac70f9c8f4df7b32776138",6833],
  ["sol/luna_task_157ee_b345_joint_kernel_qstar_closure.md",
   "64a32c0b7e3d4efc41ddb8e0e7036282b0b5430d9ab46bbfe125b588478a95d4",11226],
  ["sol/luna_reply_157ee_b345_joint_kernel_qstar_closure.md",
   "53f20c2cb1395b8ff59ee961e1d5a14d55156a488eb6fa49edefed5dd7619eee",4118],
  ["sol/luna_task_157ef_b345_joint_kernel_checker_repair.md",
   "e626802b32e9577e35f5543b252830abdc4461b409972c9f5536ea29d8bb14ed",3235],
  ["sol/luna_reply_157ef_b345_joint_kernel_checker_repair.md",
   "71ba794479eea934c6ae06d94333f890983e53c909813dd17bab26039bce80e0",4541],
  ["search/d972_b345_joint_kernel_qstar_closure_v1.py",
   "06ba6cf361957db3e339d48d14b3d4fbc689de9642e3f96273fbe8f3160e76dc",67945],
  ["search/check_d972_b345_joint_kernel_qstar_closure_v2.py",
   "5c3b03af26a47f00fbfbd8484e17c591c5399ac708e566506d726d5dbd03ba88",5942],
  ["search/d972_b345_joint_kernel_qstar_closure_gha_driver_v2.g",
   "8ff80ba97f3801daf28ad61b19d2f0a01572a5720c13578f11c56bf0d7ad26e7",3912],
  ["ci/b345_157ee_artifacts_32359956713/d972_b345_joint_kernel_qstar_closure_v1.json",
   "1c3ad7a7124cee152eb40968cf212c14641a9f8720063c85f70533864898d0df",2166036],
  ["ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json",
   "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72",231570]
];;

D972JK1Terminals := [
  "R07_760_JOINT_COEFF_INTERSECTION_NONEMPTY",
  "R07_760_JOINT_COEFF_INTERSECTION_EMPTY",
  "R07_760_JOINT_COEFF_UNKNOWN_RESOURCE",
  "R07_760_JOINT_COEFF_INPUT_STOP"
];;

D972JK1Read := function(path,label)
  local raw;
  raw:=StringFile(path);;
  if raw=fail or Length(raw)=0 then
    Error("task169 driver: missing or empty ",label);
  fi;
  return raw;
end;;

D972JK1Count := function(raw,needle)
  local i,n,m,count;
  if not IsString(raw) or not IsString(needle) or Length(needle)=0 then
    Error("task169 driver: count input");
  fi;
  n:=Length(raw);; m:=Length(needle);; count:=0;;
  if n<m then return 0; fi;
  for i in [1..n-m+1] do
    if raw{[i..i+m-1]}=needle then count:=count+1;; fi;
  od;
  return count;
end;;

D972JK1ReplaceFirst := function(raw,old,new)
  local at,before,after;
  at:=PositionSublist(raw,old);;
  if at=fail then Error("task169 driver: mutation needle"); fi;
  before:="";; after:="";;
  if at>1 then before:=raw{[1..at-1]};; fi;
  if at+Length(old)<=Length(raw) then
    after:=raw{[at+Length(old)..Length(raw)]};;
  fi;
  return Concatenation(before,new,after);
end;;

D972JK1Pin := function(row)
  local raw;
  if not IsList(row) or Length(row)<>3 or
     not IsString(row[1]) or not IsString(row[2]) or
     Length(row[2])<>64 or not IsInt(row[3]) or row[3]<=0 then
    Error("task169 driver: malformed pin");
  fi;
  raw:=D972JK1Read(row[1],row[1]);;
  if Length(raw)<>row[3] or HexSHA256(raw)<>row[2] then
    Error("task169 driver: pin drift ",row[1]);
  fi;
  return true;
end;;

D972JK1ShellQuote := function(path)
  if not IsString(path) or Length(path)=0 or
     PositionSublist(path,"\"")<>fail or
     PositionSublist(path,"\n")<>fail or
     PositionSublist(path,"\r")<>fail then
    Error("task169 driver: unsafe shell path");
  fi;
  return Concatenation("\"",path,"\"");
end;;

D972JK1CleanLog := function(raw,label)
  local token;
  for token in ["Traceback (most recent call last):", "SyntaxError",
                "RuntimeError", "Error,", "Reject:", " FAIL ",
                " failed"] do
    if D972JK1Count(raw,token)<>0 then
      Error("task169 driver: forbidden log token ",label," ",token);
    fi;
  od;
  return true;
end;;

D972JK1RemoveOwn := function(paths)
  local path;
  if Length(Set(paths))<>Length(paths) then
    Error("task169 driver: duplicate cleanup path");
  fi;
  for path in paths do
    if IsExistingFile(path) then RemoveFile(path);; fi;
  od;
  if ForAny(paths,IsExistingFile) then
    Error("task169 driver: stale own output");
  fi;
  return true;
end;;

D972JK1DeltaPath := function(j,r)
  local js,rs;
  if not j in [9..12] or not r in [1..11] then
    Error("task169 driver: delta index");
  fi;
  js:=String(j);; rs:=String(r);;
  if j<10 then js:=Concatenation("0",js);; fi;
  if r<10 then rs:=Concatenation("0",rs);; fi;
  return Concatenation(D972JK1CheckpointDir,
    "/d972_r07_760_l3_target6_delta_resume_v5_j",js,
    "_r",rs,".delta.jsonl.gz");
end;;

D972JK1JPath := function(j)
  local js;
  if not j in [9..12] then Error("task169 driver: j index"); fi;
  js:=String(j);;
  if j<10 then js:=Concatenation("0",js);; fi;
  return Concatenation(D972JK1CheckpointDir,
    "/d972_r07_760_l3_target6_delta_resume_v5_j",js,".json");
end;;

D972JK1AuditPreflight := function(raw)
  return D972JK1Count(raw,
    "\"schema\":\"d972-r07-760-l3-target6-joint-kernel-coeff-intersection/v1\"")=1 and
    D972JK1Count(raw,"\"mode\":\"preflight\"")=1 and
    D972JK1Count(raw,"\"preflight_state\":\"R07_760_JOINT_COEFF_INTERSECTION_V1_PREFLIGHT_READY\"")=1 and
    D972JK1Count(raw,"\"mutation_tests_rejected\":19")=1 and
    D972JK1Count(raw,"\"all_31_context_ids\":31")=1 and
    D972JK1Count(raw,"\"all_46_named_aliases\":46")=1 and
    D972JK1Count(raw,"\"all_27_transversals\":27")=1 and
    D972JK1Count(raw,"\"all_28_schreier_sign_rows\":28")=1 and
    D972JK1Count(raw,"\"all_56_exponent_entries\":56")=1 and
    D972JK1Count(raw,"\"relation_count\":6441")>=1 and
    D972JK1Count(raw,"\"input_row_count\":173907")=1 and
    D972JK1Count(raw,"\"rank_B_joint\":")>=1 and
    D972JK1Count(raw,"\"rank_B_legal_value\":")>=1 and
    D972JK1Count(raw,"\"full_j9_run_locally\":false")=1 and
    D972JK1Count(raw,"\"parallel_local_computation\":false")>=1 and
    D972JK1Count(raw,"\"full_E4_positive_class_reconstructed\":true")=0 and
    D972JK1Count(raw,"\"true_PB4_D2_equality_used\":true")=0 and
    D972JK1Count(raw,"\"literal_A18_replayed\":true")=0 and
    D972JK1Count(raw,"\"two_hexagons_replayed_as_joint_system\":true")=0 and
    D972JK1Count(raw,"\"HT1_HT5_all_edges_proved\":true")=0 and
    D972JK1Count(raw,"\"cofinal_compatibility_proved\":true")=0 and
    D972JK1Count(raw,"\"actual_A18_lift\":true")=0 and
    D972JK1Count(raw,"\"fake\":true")=0 and
    D972JK1Count(raw,"\"cofinal_lift\":true")=0 and
    D972JK1Count(raw,"\"Ihara_witness\":true")=0;
end;;

D972JK1DriverFixtureSelftest := function()
  local raw,bad,rejected;
  raw:=D972JK1Read(D972JK1Preflight,"preflight");;
  if not D972JK1AuditPreflight(raw) then
    Error("task169 driver: valid preflight");
  fi;
  rejected:=0;;
  bad:=D972JK1ReplaceFirst(raw,"\"fake\":false","\"fake\":true");;
  if not D972JK1AuditPreflight(bad) then rejected:=rejected+1;; fi;
  bad:=D972JK1ReplaceFirst(raw,
    "\"full_E4_positive_class_reconstructed\":false",
    "\"full_E4_positive_class_reconstructed\":true");;
  if not D972JK1AuditPreflight(bad) then rejected:=rejected+1;; fi;
  bad:=D972JK1ReplaceFirst(raw,"\"true_PB4_D2_equality_used\":false",
                               "\"true_PB4_D2_equality_used\":true");;
  if not D972JK1AuditPreflight(bad) then rejected:=rejected+1;; fi;
  bad:=D972JK1ReplaceFirst(raw,"\"literal_A18_replayed\":false",
                               "\"literal_A18_replayed\":true");;
  if not D972JK1AuditPreflight(bad) then rejected:=rejected+1;; fi;
  bad:=D972JK1ReplaceFirst(raw,"\"mutation_tests_rejected\":19",
                               "\"mutation_tests_rejected\":18");;
  if not D972JK1AuditPreflight(bad) then rejected:=rejected+1;; fi;
  bad:=D972JK1ReplaceFirst(raw,"\"relation_count\":6441",
                               "\"relation_count\":6440");;
  if not D972JK1AuditPreflight(bad) then rejected:=rejected+1;; fi;
  if rejected<>6 then
    Error("task169 driver: fixture mutations ",rejected);
  fi;
  return rejected;
end;;

for D972JK1PinRow in D972JK1Pins do D972JK1Pin(D972JK1PinRow);; od;

D972JK1Self :=
  IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_SELFTEST) and
  D972_R07_JOINT_COEFF_INTERSECTION_V1_SELFTEST=true;;
D972JK1Run :=
  IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_RUN) and
  D972_R07_JOINT_COEFF_INTERSECTION_V1_RUN=true;;
if D972JK1Self=D972JK1Run then
  Error("task169 driver: select exactly one mode");
fi;

D972JK1UsePython3 := false;;
if IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_USE_PYTHON3) then
  if not D972_R07_JOINT_COEFF_INTERSECTION_V1_USE_PYTHON3 in [true,false] then
    Error("task169 driver: USE_PYTHON3 boolean");
  fi;
  D972JK1UsePython3:=D972_R07_JOINT_COEFF_INTERSECTION_V1_USE_PYTHON3;;
fi;
D972JK1Python:="python";;
if D972JK1UsePython3 then D972JK1Python:="python3";; fi;
if D972JK1Run and not D972JK1UsePython3 then
  Error("task169 driver: full requires python3");
fi;

D972JK1ResumeDelta :=
  IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_DELTA_J) or
  IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_DELTA_R);;
D972JK1ResumeJ := IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_J);;
if D972JK1ResumeDelta and not (
   IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_DELTA_J) and
   IsBound(D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_DELTA_R)) then
  Error("task169 driver: incomplete delta resume pair");
fi;
if D972JK1ResumeDelta and D972JK1ResumeJ then
  Error("task169 driver: two resume modes");
fi;
D972JK1ResumePath:=fail;;
if D972JK1ResumeDelta then
  D972JK1ResumePath:=D972JK1DeltaPath(
    D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_DELTA_J,
    D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_DELTA_R);;
elif D972JK1ResumeJ then
  D972JK1ResumePath:=D972JK1JPath(
    D972_R07_JOINT_COEFF_INTERSECTION_V1_RESUME_J);;
fi;

if D972JK1Self then
  if D972JK1ResumePath<>fail then
    Error("task169 driver: selftest cannot resume");
  fi;
  D972JK1Tmp:=DirectoryTemporary();;
  if D972JK1Tmp=fail then Error("task169 driver: no temp directory"); fi;
  D972JK1SelfLog:=Filename(D972JK1Tmp,"selftest.log");;
  D972JK1SelfOK:=Filename(D972JK1Tmp,"selftest.ok");;
  D972JK1RemoveOwn([D972JK1SelfLog,D972JK1SelfOK]);;
  D972JK1FixtureMutations:=D972JK1DriverFixtureSelftest();;
  D972JK1SelfCommand:=Concatenation(
    D972JK1Python," -u -B ",D972JK1ShellQuote(D972JK1Producer),
    " --self-test > ",D972JK1ShellQuote(D972JK1SelfLog)," 2>&1 && ",
    D972JK1Python," -u -B ",D972JK1ShellQuote(D972JK1Checker),
    " --self-test >> ",D972JK1ShellQuote(D972JK1SelfLog)," 2>&1 && ",
    "echo D972_R07_JOINT_COEFF_INTERSECTION_V1_SELFTEST_EXIT_ZERO > ",
    D972JK1ShellQuote(D972JK1SelfOK));;
  if D972JK1Count(D972JK1SelfCommand,D972JK1Producer)<>1 or
     D972JK1Count(D972JK1SelfCommand,D972JK1Checker)<>1 then
    Error("task169 driver: selftest command shape");
  fi;
  Exec(D972JK1SelfCommand);;
  D972JK1SelfRaw:=D972JK1Read(D972JK1SelfLog,"selftest log");;
  D972JK1CleanLog(D972JK1SelfRaw,"selftest");;
  if D972JK1Count(D972JK1Read(D972JK1SelfOK,"selftest sentinel"),
       "D972_R07_JOINT_COEFF_INTERSECTION_V1_SELFTEST_EXIT_ZERO")<>1 or
     D972JK1Count(D972JK1SelfRaw,
       "R07_760_JOINT_COEFF_INTERSECTION_V1_PRODUCER_PASS_SELFTEST_PASS")<>1 or
     D972JK1Count(D972JK1SelfRaw,
       "R07_760_JOINT_COEFF_INTERSECTION_V1_CHECKER_PASS_SELFTEST_PASS")<>1 or
     D972JK1Count(D972JK1SelfRaw,"relations=6441")<>2 or
     D972JK1Count(D972JK1SelfRaw,"RS_rows=173907")<>2 or
     D972JK1Count(D972JK1SelfRaw,"mutations=19")<>2 or
     D972JK1Count(D972JK1SelfRaw,"full_j9_local=false")<>1 or
     D972JK1Count(D972JK1SelfRaw,"full_j9_recomputed=false")<>1 then
    Error("task169 driver: selftest markers");
  fi;
  Print("R07_760_JOINT_COEFF_INTERSECTION_V1_GHA_DRIVER_PASS ",
        "mode=selftest producer_processes=1 checker_processes=1 ",
        "driver_fixture_mutations=",D972JK1FixtureMutations,
        " grade=CANDIDATE helper_shared=false fixture_full_j9=false\n");;
else
  D972JK1OwnOutputs:=[D972JK1Artifact,D972JK1Verdict,
    D972JK1ProducerLog,D972JK1CheckerLog,D972JK1Timing,
    D972JK1Hashes,D972JK1OK];;
  for D972JK1J in [9..12] do
    D972JK1JS:=String(D972JK1J);;
    if D972JK1J<10 then D972JK1JS:=Concatenation("0",D972JK1JS);; fi;
    Add(D972JK1OwnOutputs,Concatenation(
      "ci/out/d972_r07_760_l3_target6_joint_kernel_coeff_intersection_v1_j",
      D972JK1JS,".json"));;
  od;
  D972JK1RemoveOwn(D972JK1OwnOutputs);;
  Exec(Concatenation("mkdir -p ",D972JK1ShellQuote(D972JK1CheckpointDir)));;
  if D972JK1ResumePath=fail then
    D972JK1CheckpointOutputs:=[];;
    for D972JK1J in [9..12] do
      for D972JK1R in [1..11] do
        Add(D972JK1CheckpointOutputs,
            D972JK1DeltaPath(D972JK1J,D972JK1R));;
      od;
      Add(D972JK1CheckpointOutputs,D972JK1JPath(D972JK1J));;
    od;
    D972JK1RemoveOwn(D972JK1CheckpointOutputs);;
    D972JK1ResumeArg:="";; D972JK1ResumeMode:="initial";;
  else
    if not IsExistingFile(D972JK1ResumePath) then
      Error("task169 driver: resume artifact absent");
    fi;
    D972JK1ResumeArg:=Concatenation(
      " --resume-checkpoint ",D972JK1ShellQuote(D972JK1ResumePath));;
    D972JK1ResumeMode:="preseeded";;
  fi;
  D972JK1FullCommand:=Concatenation(
    "bash -o pipefail -c 'set -e; SECONDS=0; ",
    "timeout --signal=TERM 19200s python3 -u -B ",D972JK1Producer,
    " --full --seconds 18000 --max-new-relators 11 --checkpoint-dir ",
    D972JK1CheckpointDir," --coefficient-dir ci/out --output ",
    D972JK1Artifact,D972JK1ResumeArg," 2>&1 | tee ",
    D972JK1ProducerLog,"; producer_elapsed=$SECONDS; ",
    "timeout --signal=TERM 1200s python3 -u -B ",D972JK1Checker,
    " --check --receipt ",D972JK1Artifact," --checkpoint-dir ",
    D972JK1CheckpointDir," --output ",D972JK1Verdict,
    " 2>&1 | tee ",D972JK1CheckerLog,
    "; checker_elapsed=$((SECONDS-producer_elapsed)); ",
    "workflow_margin=$((21600-SECONDS)); ",
    "if [ $workflow_margin -lt 600 ]; then exit 98; fi; ",
    "find ci/out -maxdepth 2 -type f -print0 | sort -z | ",
    "xargs -0 -r sha256sum > ",D972JK1Hashes,"; ",
    "printf \"producer_elapsed=%s\\nchecker_elapsed=%s\\n",
    "workflow_margin=%s\\ninner_seconds=18000\\n",
    "producer_outer_seconds=19200\\nchecker_outer_seconds=1200\\n",
    "workflow_seconds=21600\\nproducer_processes=1\\n",
    "checker_processes=1\\nmax_new_relators=11\\nresume_mode=%s\\n\" ",
    "$producer_elapsed $checker_elapsed $workflow_margin ",
    D972JK1ResumeMode," > ",D972JK1Timing,"; ",
    "printf %s D972_R07_JOINT_COEFF_INTERSECTION_V1_EXIT_ZERO > ",
    D972JK1OK,"'");;
  if D972JK1Count(D972JK1FullCommand,
       Concatenation("python3 -u -B ",D972JK1Producer))<>1 or
     D972JK1Count(D972JK1FullCommand,
       Concatenation("python3 -u -B ",D972JK1Checker))<>1 or
     D972JK1Count(D972JK1FullCommand,"--max-new-relators 11")<>1 then
    Error("task169 driver: full command shape");
  fi;
  Exec(D972JK1FullCommand);;
  if D972JK1Read(D972JK1OK,"full sentinel")<>
       "D972_R07_JOINT_COEFF_INTERSECTION_V1_EXIT_ZERO" then
    Error("task169 driver: process failure");
  fi;
  D972JK1ProducerRaw:=D972JK1Read(D972JK1ProducerLog,"producer log");;
  D972JK1CheckerRaw:=D972JK1Read(D972JK1CheckerLog,"checker log");;
  D972JK1CleanLog(D972JK1ProducerRaw,"producer");;
  D972JK1CleanLog(D972JK1CheckerRaw,"checker");;
  if D972JK1Count(D972JK1ProducerRaw,
       "R07_760_JOINT_COEFF_INTERSECTION_V1_PRODUCER_PASS")<>1 or
     D972JK1Count(D972JK1CheckerRaw,
       "R07_760_JOINT_COEFF_INTERSECTION_V1_CHECKER_PASS")<>1 then
    Error("task169 driver: process markers");
  fi;
  D972JK1ReceiptRaw:=D972JK1Read(D972JK1Artifact,"producer receipt");;
  D972JK1VerdictRaw:=D972JK1Read(D972JK1Verdict,"checker verdict");;
  D972JK1TerminalCount:=0;; D972JK1Terminal:=fail;;
  for D972JK1Token in D972JK1Terminals do
    if D972JK1Count(D972JK1ReceiptRaw,
         Concatenation("\"terminal_token\":\"",D972JK1Token,"\""))=1 and
       D972JK1Count(D972JK1CheckerRaw,
         Concatenation("terminal=",D972JK1Token))=1 and
       D972JK1Count(D972JK1VerdictRaw,
         Concatenation("\"target_terminal_token\":\"",D972JK1Token,"\""))=1 then
      D972JK1TerminalCount:=D972JK1TerminalCount+1;;
      D972JK1Terminal:=D972JK1Token;;
    fi;
  od;
  if D972JK1TerminalCount<>1 or
     D972JK1Count(D972JK1ReceiptRaw,
       "\"full_E4_positive_class_reconstructed\":true")<>0 or
     D972JK1Count(D972JK1ReceiptRaw,
       "\"true_PB4_D2_equality_used\":true")<>0 or
     D972JK1Count(D972JK1ReceiptRaw,
       "\"literal_A18_replayed\":true")<>0 or
     D972JK1Count(D972JK1VerdictRaw,
       "\"helper_shared_with_task169_producer\":false")<>1 then
    Error("task169 driver: terminal/boundary audit");
  fi;
  if D972JK1Terminal in [
       "R07_760_JOINT_COEFF_INTERSECTION_NONEMPTY",
       "R07_760_JOINT_COEFF_INTERSECTION_EMPTY"] and not (
     D972JK1Count(D972JK1ReceiptRaw,
       "\"task168_completed_in_same_invocation\":true")=1 and
     D972JK1Count(D972JK1ReceiptRaw,
       "\"completed_task168_j_values\":[9")=1) then
    Error("task169 driver: completed task168 j9 same-invocation gate");
  fi;
  D972JK1SameInvocationLabel:="false";;
  if D972JK1Terminal in [
       "R07_760_JOINT_COEFF_INTERSECTION_NONEMPTY",
       "R07_760_JOINT_COEFF_INTERSECTION_EMPTY"] then
    D972JK1SameInvocationLabel:="true";;
  fi;
  D972JK1TimingRaw:=D972JK1Read(D972JK1Timing,"timing");;
  if D972JK1Count(D972JK1TimingRaw,"inner_seconds=18000")<>1 or
     D972JK1Count(D972JK1TimingRaw,"producer_outer_seconds=19200")<>1 or
     D972JK1Count(D972JK1TimingRaw,"checker_outer_seconds=1200")<>1 or
     D972JK1Count(D972JK1TimingRaw,"workflow_seconds=21600")<>1 or
     D972JK1Count(D972JK1TimingRaw,"producer_processes=1")<>1 or
     D972JK1Count(D972JK1TimingRaw,"checker_processes=1")<>1 or
     D972JK1Count(D972JK1TimingRaw,"max_new_relators=11")<>1 then
    Error("task169 driver: timing audit");
  fi;
  Print("R07_760_JOINT_COEFF_INTERSECTION_V1_GHA_DRIVER_PASS ",
        "mode=full terminal=",D972JK1Terminal,
        " grade=CROSS_CHECKED producer_processes=1 checker_processes=1 ",
        "conditional_on_authenticated_task168_D2=true ",
        "task168_j9_same_invocation=",D972JK1SameInvocationLabel,
        " checker_full_j9_recomputed=false ",
        "receipt_sha256=",HexSHA256(D972JK1ReceiptRaw),
        " verdict_sha256=",HexSHA256(D972JK1VerdictRaw),
        " timing_sha256=",HexSHA256(D972JK1TimingRaw),"\n");;
fi;
