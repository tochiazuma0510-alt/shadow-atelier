#############################################################################
## Task321 task192 cached-v3 boundary adapter v5 driver.
## ASCII only.  The v5 commission is STATIC_BLOCKED until the owner emits
## boundary_epoch_history.  The driver still authenticates every dependency,
## executes each child once, compares one exact terminal, and writes one
## sentinel last.  Its own identity is pinned externally by the parent.
#############################################################################
D321ModeVariable:="D972_R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_MODE";;
D321Mode:= "SELFTEST";;
if IsBound(GetEnv) then
  D321EnvMode:=GetEnv(D321ModeVariable);;
  if D321EnvMode<>fail and D321EnvMode<>"" then D321Mode:=D321EnvMode;; fi;
fi;
if not IsString(D321Mode) or
   (D321Mode<>"SELFTEST" and D321Mode<>"PRODUCTION") then
  Error("task321 mode must be SELFTEST or PRODUCTION");
fi;

D321Producer:="search/d972_r07_normalized_exact_common_word_cached_parallel_v5.py";;
D321Checker:="crosscheck/check_d972_r07_normalized_exact_common_word_cached_parallel_v5.py";;
D321Fixture:="search/certs/d972_r07_normalized_exact_common_word_cached_parallel_selftest_v2_20260828.json";;
D321Resume:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.zip";;
D321Manifest:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.manifest.json";;
D321Expected:="BLOCKED:cached-v3-owner-missing-boundary_epoch_history";;
D321ProducerPrefix:="R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_PRODUCER_TERMINAL";;
D321CheckerPrefix:="R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_CHECKER_TERMINAL";;
D321CheckerBlocked:="R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_CHECKER_BLOCKED";;
D321Sentinel:="R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_DRIVER_SENTINEL";;

if D321Mode="SELFTEST" then D321Tag:="selftest";;
else D321Tag:="production";; fi;
D321Receipt:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".json");;
D321Verdict:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".verdict.json");;
D321ProducerLog:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".producer.log");;
D321CheckerLog:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".checker.log");;
D321Shell:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".sh");;
D321Transcript:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".transcript");;
D321Checkpoint:=Concatenation(D321Receipt,".checkpoint.json");;
D321OK:=Concatenation("ci/out/d972_r07_normalized_exact_common_word_cached_parallel_v5_",D321Tag,".ok");;

# The final producer/checker/fixture rows are intentionally literal.  The
# parent records these three values after closing the files, then makes the
# corresponding external workflow input immutable.
D321Pins:=[
 [D321Producer,11404,"ae7619df4f884a4430f6a102661fd39bea10317cfc806f9b8c8d2404b04109fb"],
 [D321Checker,12617,"4842d11b17942a3a354ddb10c7acb3289999a36adbe77487aa14a80178e2369b"],
 [D321Fixture,1624,"89fbd0dcbf2b9a3fea28752dc4a2c194b9d4eed671fb708bf7b986d31ef7bf30"],
 ["search/d972_r07_normalized_exact_common_word_cached_v3.py",193704,"f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37"],
 ["crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py",154009,"dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10"],
 ["search/d972_r07_normalized_exact_common_word_cached_gha_driver_v3.g",11548,"2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d"],
 ["search/certs/d972_r07_normalized_exact_common_word_cached_selftest_v3_20260827.json",276,"c49f434ad3daf1cc661ba45563dbb9557d436f91dca78c8ee0f47ed70332da12"],
 ["search/d972_r07_normalized_exact_common_word_parallel_v5.py",39234,"19a2970fcf072c25c606d0305fd999c8481353e0be20879de4be2aa26f6fb90c"],
 ["crosscheck/check_d972_r07_normalized_exact_common_word_parallel_v5.py",32486,"530d67c854017a538fa2185b8bc5c48834a785f5bd6db38452db3551695cf1df"],
 ["search/d972_r07_normalized_exact_common_word_parallel_gha_driver_v5.g",7971,"0ac1b26d1844fdc16cc2701c536f50fd5415a7ef2479e030ebde96af79af4902"],
 ["search/certs/d972_r07_normalized_exact_common_word_parallel_selftest_v5_20260828.json",1195,"4d481ba84e3c452c79f344e66a0eea5322ec8b64c15a81f1a290c22ce18e3fc9"],
 ["sol/proof_r07_frozen_dual_boundary_mapreduce_v254.md",6195,"e9fc7a69525200e8e1c0e8152652229227877ba923378ade8afa199c4f4ee1a0"],
 ["sol/proof_r07_boundary_adapter_state_and_local_provenance_v255.md",8814,"06c93c46b48b681e0316d302058b72bc0b76fe9d12888cde3f7e45dc3a93ffa0"],
 ["sol/audit_r07_task192_cumulative_pairs_and_persistent_pool_v256.md",4790,"f5a0c6e625e5113e4213b62762267fc9a5437cafd9f9751e603b055c549c1251"],
 ["search/d972_r07_normalized_exact_common_word_cached_resume_gha_driver_v2.g",19682,"169da7aa149d68907abb435f380b9ec2994c2bc285c6a17f13431614a388f5ad"],
 [D321Resume,5001811,"f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566"],
 [D321Manifest,1328,"6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302"]
];;

D321Read:=function(path)
  local raw;
  raw:=StringFile(path);;
  if raw=fail or Length(raw)=0 then Error("task321 missing ",path); fi;
  return raw;
end;;
D321Pin:=function(row)
  local raw;
  if row[2]=0 then Error("task321 final pin was not recorded ",row[1]); fi;
  raw:=D321Read(row[1]);;
  if Length(raw)<>row[2] or HexSHA256(raw)<>row[3] then
    Error("task321 pin drift ",row[1]);
  fi;
end;;
for D321Row in D321Pins do D321Pin(D321Row);; od;

D321Outputs:=[D321Receipt,D321Verdict,D321ProducerLog,D321CheckerLog,
 D321Shell,D321Transcript,D321Checkpoint,D321OK];;
for D321Path in D321Outputs do
  if IsExistingFile(D321Path) then Error("task321 stale output ",D321Path); fi;
od;
Exec("mkdir -p ci/out");;
D321Stream:=OutputTextFile(D321Shell,false);;
if D321Stream=fail then Error("task321 shell open"); fi;
SetPrintFormattingStatus(D321Stream,false);;
PrintTo(D321Stream,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
PrintTo(D321Stream,"workers=$(nproc 2>/dev/null || printf 2)\n");
PrintTo(D321Stream,"if [ \"$workers\" -lt 2 ]; then workers=2; fi\n");
PrintTo(D321Stream,"if [ \"$workers\" -gt 4 ]; then workers=4; fi\n");
if D321Mode="SELFTEST" then
  PrintTo(D321Stream,"python3 -u -B ",D321Producer,
    " --mode SELFTEST --fixture ",D321Fixture,
    " --boundary-workers \"$workers\" --output ",D321Receipt,
    " > ",D321ProducerLog," 2>&1\n");
else
  PrintTo(D321Stream,"python3 -u -B ",D321Producer,
    " --mode PRODUCTION --resume ",D321Resume,
    " --fixture ",D321Fixture," --boundary-workers \"$workers\"",
    " --seconds 10800 --boundary-pairs 8000000 --fibre-scans 80000000",
    " --candidate-words 2000000 --retained-columns 250000",
    " --checkpoint-bytes 4000000000 --rss-bytes 5700000000 --oracle-rounds 1",
    " --output ",D321Receipt," > ",D321ProducerLog," 2>&1\n");
fi;
PrintTo(D321Stream,"test -s ",D321Receipt," -a -s ",D321ProducerLog,"\n");
PrintTo(D321Stream,"grep -Fxc '",D321ProducerPrefix," ",D321Expected,"' ",D321ProducerLog," | grep -qx 1\n");
PrintTo(D321Stream,"python3 -u -B ",D321Checker,
  " --mode ",D321Mode," --fixture ",D321Fixture,
  " --receipt ",D321Receipt," --output ",D321Verdict,
  " > ",D321CheckerLog," 2>&1\n");
PrintTo(D321Stream,"test -s ",D321Verdict," -a -s ",D321CheckerLog,"\n");
PrintTo(D321Stream,"grep -Fxc '",D321CheckerBlocked,"' ",D321CheckerLog," | grep -qx 1\n");
PrintTo(D321Stream,"grep -Fxc '",D321CheckerPrefix," terminal=",D321Expected,"' ",D321CheckerLog," | grep -qx 1\n");
PrintTo(D321Stream,"producer_terminal=$(grep -F '",D321ProducerPrefix,"' ",D321ProducerLog,
  " | sed 's/^",D321ProducerPrefix," //')\n");
PrintTo(D321Stream,"checker_terminal=$(grep -F '",D321CheckerPrefix," terminal=' ",D321CheckerLog,
  " | sed 's/^",D321CheckerPrefix," terminal=//')\n");
PrintTo(D321Stream,"test \"$producer_terminal\" = \"$checker_terminal\"\n");
PrintTo(D321Stream,"test ! -e ",D321Checkpoint," -a ! -e ",D321Transcript,"\n");
PrintTo(D321Stream,"printf '%s' '",D321Sentinel,"' > ",D321OK,"\n");
PrintTo(D321Stream,"test -s ",D321OK,"\n");
CloseStream(D321Stream);;

Exec(Concatenation("bash ",D321Shell));;
D321Observed:=D321Read(D321OK);;
if D321Observed<>D321Sentinel then Error("task321 sentinel mismatch"); fi;
Print("R07_NORMALIZED_EXACT_COMMON_WORD_CACHED_PARALLEL_V5_DRIVER_BLOCKED mode=",D321Mode,
  " terminal=",D321Expected,"\n");
