# Task192 v4 driver. ASCII only; writes and runs one guarded bash script.
D297Producer:="search/d972_r07_normalized_exact_common_word_parallel_v4.py";;
D297Checker:="crosscheck/check_d972_r07_normalized_exact_common_word_parallel_v4.py";;
D297Fixture:="search/certs/d972_r07_normalized_exact_common_word_parallel_selftest_v4_20260828.json";;
D297Receipt:="ci/out/d972_r07_normalized_exact_common_word_parallel_v4.selftest.json";;
D297Verdict:="ci/out/d972_r07_normalized_exact_common_word_parallel_v4.verdict.json";;
D297Shell:="ci/out/d972_r07_normalized_exact_common_word_parallel_v4.sh";;
D297Log:="ci/out/d972_r07_normalized_exact_common_word_parallel_v4.log";;
D297OK:="ci/out/d972_r07_normalized_exact_common_word_parallel_v4.ok";;
D297Sentinel:="R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_DRIVER_PASS";;
D297Current:=[
 [D297Producer,12845,"517953fde4c930cea706a26630d67651fdd7dc3ff1522045e240a7637c536170"],
 [D297Checker,9103,"339433f0c1b677c6276079f740f44609e67754f0cd9f7a8552d9fed8d4e3661f"],
 [D297Fixture,280,"64b565fa910b0a66a06ee29258d523d79702d37f9d38b101a805e69f560dc1ec"]
];;
D297V3:=[
 ["search/d972_r07_normalized_exact_common_word_cached_v3.py",193704,"f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37"],
 ["crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py",154009,"dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10"],
 ["search/d972_r07_normalized_exact_common_word_cached_gha_driver_v3.g",11548,"2f7ff7b459e46d014268907ff5ba5f03c035836e8f8df79a2c5f4cdc3b75351d"],
 ["search/certs/d972_r07_normalized_exact_common_word_cached_selftest_v3_20260827.json",276,"c49f434ad3daf1cc661ba45563dbb9557d436f91dca78c8ee0f47ed70332da12"]
];;
D297Read:=function(path)
 local raw;
 raw:=StringFile(path);;
 if raw=fail then Error("task192 v4 missing input ",path); fi;
 return raw;
end;;
D297Pin:=function(row)
 local raw;
 if row[2]=0 or row[3]="UNPINNED" then Error("task192 v4 unpinned input ",row[1]); fi;
 raw:=D297Read(row[1]);;
 if Length(raw)<>row[2] or HexSHA256(raw)<>row[3] then Error("task192 v4 pin drift ",row[1]); fi;
end;;
for D297Row in Concatenation(D297V3,D297Current) do D297Pin(D297Row);; od;
if Length(Set([D297Receipt,D297Verdict,D297Shell,D297Log,D297OK]))<>5 then Error("task192 v4 duplicate output"); fi;
for D297Path in [D297Receipt,D297Verdict,D297Shell,D297Log,D297OK] do if IsExistingFile(D297Path) then Error("task192 v4 stale output ",D297Path); fi; od;
D297Mode:="SELFTEST";;
if IsBoundGlobal("GetEnv") and GetEnv("D297_MODE")<>fail and GetEnv("D297_MODE")<>"" then D297Mode:=GetEnv("D297_MODE"); fi;
if D297Mode<>"SELFTEST" and D297Mode<>"PRODUCTION" then Error("task192 v4 invalid mode"); fi;
D297Stream:=OutputTextFile(D297Shell,false);;
SetPrintFormattingStatus(D297Stream,false);
PrintTo(D297Stream,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
PrintTo(D297Stream,"nproc_count=$(nproc)\nworkers=$(( nproc_count < 4 ? nproc_count : 4 ))\ntest \"$workers\" -ge 2\n");
if D297Mode="SELFTEST" then
  PrintTo(D297Stream,"if ! python3 -u -B ",D297Producer," --mode SELFTEST --boundary-workers \"$workers\" --output ",D297Receipt," > ",D297Log," 2>&1; then cat ",D297Log,"; exit 1; fi\n");
  PrintTo(D297Stream,"grep -Fxc 'R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_SELFTEST_PASS' ",D297Log," | grep -qx 1\n");
  PrintTo(D297Stream,"if ! python3 -u -B ",D297Checker," --mode SELFTEST --fixture ",D297Fixture," --receipt ",D297Receipt," --output ",D297Verdict," >> ",D297Log," 2>&1; then cat ",D297Log,"; exit 1; fi\n");
  PrintTo(D297Stream,"grep -Fxc 'R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_PASS' ",D297Log," | grep -qx 1\n");
  PrintTo(D297Stream,"grep -Fxc 'R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_TERMINAL PASS' ",D297Log," | grep -qx 1\n");
  PrintTo(D297Stream,"grep -Fxc 'R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_TERMINAL PASS' ",D297Log," | grep -qx 1\n");
else
  PrintTo(D297Stream,"test -n \"${D297_RESUME:-}\"\ncase \"$D297_RESUME\" in ci/in/*) ;; *) exit 1 ;; esac\n");
  PrintTo(D297Stream,"if ! python3 -u -B ",D297Producer," --mode PRODUCTION --boundary-workers \"$workers\" --resume \"$D297_RESUME\" --output ",D297Receipt," --seconds 19800 --boundary-pairs 8000000 --fibre-scans 80000000 --candidate-words 2000000 --retained-columns 250000 --checkpoint-bytes 4000000000 --rss-bytes 5700000000 --oracle-rounds 1 > ",D297Log," 2>&1; then cat ",D297Log,"; exit 1; fi\n");
  PrintTo(D297Stream,"if ! python3 -u -B ",D297Checker," --mode PRODUCTION --receipt ",D297Receipt," >> ",D297Log," 2>&1; then cat ",D297Log,"; exit 1; fi\n");
  PrintTo(D297Stream,"grep -Ec '^R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_TERMINAL (UNKNOWN_INPUT|UNKNOWN_RESOURCE|FAIL|PASS_REGISTERED_FAMILY)$' ",D297Log," | grep -qx 1\n");
  PrintTo(D297Stream,"grep -Ec '^R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_TERMINAL (UNKNOWN_INPUT|UNKNOWN_RESOURCE|FAIL|PASS_REGISTERED_FAMILY)$' ",D297Log," | grep -qx 1\n");
  PrintTo(D297Stream,"producer_terminal=$(grep -E '^R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_TERMINAL ' ",D297Log," | sed 's/^R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_TERMINAL //'); checker_terminal=$(grep -E '^R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_TERMINAL ' ",D297Log," | sed 's/^R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_TERMINAL //'); test \"$producer_terminal\" = \"$checker_terminal\"\n");
fi;
PrintTo(D297Stream,"printf '%s' '",D297Sentinel,"' > ",D297OK,"\n");
CloseStream(D297Stream);;
Exec(Concatenation("bash ",D297Shell));;
if D297Read(D297OK)<>D297Sentinel then Error("task192 v4 sentinel mismatch"); fi;
Print(D297Sentinel," mode=",D297Mode,"\n");
