#############################################################################
## R07 task315 v2 serial driver.  ASCII only; no workflow edit is required.
#############################################################################
if not IsBound(D315Mode) then Error("task315 MODE required"); fi;
if D315Mode<>"SELFTEST" and D315Mode<>"PRODUCTION" then Error("task315 MODE"); fi;
D315Producer:="search/d972_r07_word_independent_successor_kernel_v2.py";;
D315Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v2.py";;
D315Fixture:="search/certs/d972_r07_word_independent_successor_kernel_selftest_v2_20260828.json";;
D315Receipt:="ci/out/d972_r07_word_independent_successor_kernel_v2.json";;
D315OK:="ci/out/d972_r07_word_independent_successor_kernel_v2.ok";;
D315PLog:="ci/out/d972_r07_word_independent_successor_kernel_v2.producer.log";;
D315CLog:="ci/out/d972_r07_word_independent_successor_kernel_v2.checker.log";;
D315Sh:="ci/out/d972_r07_word_independent_successor_kernel_v2.sh";;
D315Pins:=[[D315Producer,108706,"02455b61f400076133cdee7b692a3e96a64b5400f6d97ad69a0ffa660f7baa4d"],[D315Checker,82533,"44b2a632a8292854d499287527faf3f7e8b8eafee0348bb90a31d6324ec47ffd"],[D315Fixture,1070,"0a7d94678bb0fa933469938a2953cde396a30a77a1aa43ae6544ba3cf57788aa"]];;
D315Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task315 missing ",path); fi; return x; end;;
D315Pin:=function(row) local x; x:=D315Read(row[1]); if row[2]=0 or row[3]="PENDING" then Error("task315 unsealed pin ",row[1]); fi; if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task315 pin drift ",row[1]); fi; end;;
for D315PinRow in D315Pins do D315Pin(D315PinRow); od;
if IsExistingFile(D315Receipt) or IsExistingFile(D315OK) or IsExistingFile(D315PLog) or IsExistingFile(D315CLog) or IsExistingFile(D315Sh) then Error("task315 stale output"); fi;
D315S:=OutputTextFile(D315Sh,false);; SetPrintFormattingStatus(D315S,false);;
PrintTo(D315S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D315Mode="SELFTEST" then
  PrintTo(D315S,"if ! python3 -B -u ",D315Producer," --selftest --fixture ",D315Fixture," --output ",D315Receipt," > ",D315PLog," 2>&1; then cat ",D315PLog,"; exit 1; fi\ncat ",D315PLog,"\n");
  PrintTo(D315S,"test -s ",D315Receipt,"\n");
  PrintTo(D315S,"test \"$(grep -Fxc 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_SELFTEST_PASS' ",D315PLog," || true)\" -eq 1\n");
  PrintTo(D315S,"if ! python3 -B -u ",D315Checker," --selftest --fixture ",D315Fixture," --producer-receipt ",D315Receipt," > ",D315CLog," 2>&1; then cat ",D315CLog,"; exit 1; fi\ncat ",D315CLog,"\n");
  PrintTo(D315S,"test \"$(grep -Fxc 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_PASS terminal=SELFTEST_COMPLETE mutation_attempted=20 mutation_rejected=20' ",D315CLog," || true)\" -eq 1\n");
else
  PrintTo(D315S,"if ! python3 -B -u ",D315Producer," --output ",D315Receipt," > ",D315PLog," 2>&1; then cat ",D315PLog,"; exit 1; fi\ncat ",D315PLog,"\n");
  PrintTo(D315S,"test -s ",D315Receipt,"\n");
  PrintTo(D315S,"D315_P_COUNT=\$(grep -E -c '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_TERMINAL (UNKNOWN_INPUT|UNKNOWN_RESOURCE|STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED|R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS)\$' ",D315PLog," || true)\ntest \"\$D315_P_COUNT\" -eq 1\nD315_PRODUCER_TERMINAL=\$(grep -E '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_TERMINAL (UNKNOWN_INPUT|UNKNOWN_RESOURCE|STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED|R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS)\$' ",D315PLog," | sed 's/^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PRODUCER_TERMINAL //')\n");
  PrintTo(D315S,"if ! python3 -B -u ",D315Checker," --producer-receipt ",D315Receipt," > ",D315CLog," 2>&1; then cat ",D315CLog,"; exit 1; fi\ncat ",D315CLog,"\n");
  PrintTo(D315S,"D315_C_COUNT=\$(grep -E -c '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_PASS terminal=(UNKNOWN_INPUT|UNKNOWN_RESOURCE|STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED|R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS)\$' ",D315CLog," || true)\ntest \"\$D315_C_COUNT\" -eq 1\nD315_CHECKER_TERMINAL=\$(grep -E '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_PASS terminal=(UNKNOWN_INPUT|UNKNOWN_RESOURCE|STATIC_BLOCKED:TASK198_AUTHORITY_NOT_STAGED|R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_PASS)\$' ",D315CLog," | sed 's/^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_CHECKER_PASS terminal=//')\ntest -n \"\$D315_PRODUCER_TERMINAL\" -a -n \"\$D315_CHECKER_TERMINAL\"\ntest \"\$D315_PRODUCER_TERMINAL\" = \"\$D315_CHECKER_TERMINAL\"\n");
fi;
PrintTo(D315S,"printf 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_OK\\n' > ",D315OK,"\ntest \"$(wc -l < ",D315OK,")\" -eq 1\ntest \"$(grep -Fxc 'R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_OK' ",D315OK," || true)\" -eq 1\n");
CloseStream(D315S);;
Exec("bash ci/out/d972_r07_word_independent_successor_kernel_v2.sh");
if not IsExistingFile(D315OK) then Error("task315 missing completion"); fi;
Print("R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V2_DRIVER_PASS\n");
