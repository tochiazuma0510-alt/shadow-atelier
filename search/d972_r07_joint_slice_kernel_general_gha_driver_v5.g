#############################################################################
## R07 task299 serial driver. ASCII only.
#############################################################################
if not IsBound(D299Mode) then Error("task299 MODE required"); fi;
if D299Mode<>"SELFTEST" and D299Mode<>"PRODUCTION" then Error("task299 MODE"); fi;
D299Producer:="search/d972_r07_joint_slice_kernel_general_v5.py";;
D299Checker:="crosscheck/check_d972_r07_joint_slice_kernel_general_v5.py";;
D299Fixture:="search/certs/d972_r07_joint_slice_kernel_general_selftest_v5_20260828.json";;
D299Receipt:="ci/out/d972_r07_joint_slice_kernel_general_v5.json";;
D299Verdict:="ci/out/d972_r07_joint_slice_kernel_general_v5.verdict.json";;
D299PLog:="ci/out/d972_r07_joint_slice_kernel_general_v5.producer.log";;
D299CLog:="ci/out/d972_r07_joint_slice_kernel_general_v5.checker.log";;
D299Sh:="ci/out/d972_r07_joint_slice_kernel_general_v5.sh";;
D299OK:="ci/out/d972_r07_joint_slice_kernel_general_v5.ok";;
D299Pins:=[[D299Producer,11068,"3aa70565ba899f575ccc7e3dfd721b0f2125704b407eb9ed39e5f652654172cd"],[D299Checker,20176,"27bcd293b1a00ba1c9287d82adc77e955eea2c3e1b36f9b2badead2879d3ffe6"],[D299Fixture,10313,"b2435019aaaf69321635a2d2ed8fd25400775dda90a6a619f8143c4535887525"]];;
D299Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task299 missing ",path); fi; return x; end;;
D299Pin:=function(row) local x; if row[2]=0 then Error("task299 unresolved pin ",row[1]); fi; x:=D299Read(row[1]); if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task299 pin drift ",row[1]); fi; end;;
for D299PinRow in D299Pins do D299Pin(D299PinRow); od;
if IsExistingFile(D299Receipt) or IsExistingFile(D299Verdict) or IsExistingFile(D299PLog) or IsExistingFile(D299CLog) or IsExistingFile(D299Sh) or IsExistingFile(D299OK) then Error("task299 stale output"); fi;
D299S:=OutputTextFile(D299Sh,false);; SetPrintFormattingStatus(D299S,false);;
PrintTo(D299S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D299Mode="SELFTEST" then
  PrintTo(D299S,"python3 -u -B ",D299Producer," --mode SELFTEST --fixture ",D299Fixture," --output ",D299Receipt," > ",D299PLog," 2>&1 || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V5_PRODUCER_SELFTEST_PASS' ",D299PLog," >/dev/null || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"python3 -u -B ",D299Checker," --mode SELFTEST --fixture ",D299Fixture," --receipt ",D299Receipt," --output ",D299Verdict," > ",D299CLog," 2>&1 || { cat ",D299CLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V5_CHECKER_SELFTEST_PASS mutation_attempted=19 mutation_rejected=19' ",D299CLog," >/dev/null || { cat ",D299CLog,"; exit 1; }\n");
else
  PrintTo(D299S,"python3 -u -B ",D299Producer," --mode PRODUCTION --output ",D299Receipt," > ",D299PLog," 2>&1 || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"python3 -u -B ",D299Checker," --mode PRODUCTION --receipt ",D299Receipt," --output ",D299Verdict," > ",D299CLog," 2>&1 || { cat ",D299CLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V5_PRODUCER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D299PLog," >/dev/null || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V5_CHECKER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D299CLog," >/dev/null || { cat ",D299CLog,"; exit 1; }\n");
fi;
PrintTo(D299S,"printf 'R07_JOINT_SLICE_KERNEL_GENERAL_V5_OK\\n' > ",D299OK,"\ntest -s ",D299OK,"\n"); CloseStream(D299S);;
Exec("bash ci/out/d972_r07_joint_slice_kernel_general_v5.sh");
if not IsExistingFile(D299OK) then Error("task299 missing completion"); fi;
Print("R07_JOINT_SLICE_KERNEL_GENERAL_V5_DRIVER_PASS\\n");
