#############################################################################
## R07 task294 serial driver. ASCII only.
#############################################################################
if not IsBound(D294Mode) then Error("task294 MODE required"); fi;
if D294Mode<>"SELFTEST" and D294Mode<>"PRODUCTION" then Error("task294 MODE"); fi;
D294Producer:="search/d972_r07_joint_slice_kernel_general_v3.py";;
D294Checker:="crosscheck/check_d972_r07_joint_slice_kernel_general_v3.py";;
D294Fixture:="search/certs/d972_r07_joint_slice_kernel_general_selftest_v3_20260828.json";;
D294Receipt:="ci/out/d972_r07_joint_slice_kernel_general_v3.json";;
D294Verdict:="ci/out/d972_r07_joint_slice_kernel_general_v3.verdict.json";;
D294PLog:="ci/out/d972_r07_joint_slice_kernel_general_v3.producer.log";;
D294CLog:="ci/out/d972_r07_joint_slice_kernel_general_v3.checker.log";;
D294Sh:="ci/out/d972_r07_joint_slice_kernel_general_v3.sh";;
D294OK:="ci/out/d972_r07_joint_slice_kernel_general_v3.ok";;
D294Pins:=[[D294Producer,10522,"756c0a53f7ed9a39baef732744381a8588532642a0e4ab6c05e46269bfefec7e"],[D294Checker,19879,"dcc7e954746d66c1acfa532e265b6eab6c909240c66ff3b934e8dc4a830fd0c0"],[D294Fixture,10125,"e8bf126e8d82053f1a1173e24f6341c3d203e84af23a2b23ad1ed09be11c40be"]];;
D294Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task294 missing ",path); fi; return x; end;;
D294Pin:=function(row) local x; if row[2]=0 then Error("task294 unresolved pin ",row[1]); fi; x:=D294Read(row[1]); if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task294 pin drift ",row[1]); fi; end;;
for D294PinRow in D294Pins do D294Pin(D294PinRow); od;
if IsExistingFile(D294Receipt) or IsExistingFile(D294Verdict) or IsExistingFile(D294PLog) or IsExistingFile(D294CLog) or IsExistingFile(D294Sh) or IsExistingFile(D294OK) then Error("task294 stale output"); fi;
D294S:=OutputTextFile(D294Sh,false);; SetPrintFormattingStatus(D294S,false);;
PrintTo(D294S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D294Mode="SELFTEST" then
  PrintTo(D294S,"python3 -u -B ",D294Producer," --mode SELFTEST --fixture ",D294Fixture," --output ",D294Receipt," > ",D294PLog," 2>&1 || { cat ",D294PLog,"; exit 1; }\n");
  PrintTo(D294S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V3_PRODUCER_SELFTEST_PASS' ",D294PLog," >/dev/null || { cat ",D294PLog,"; exit 1; }\n");
  PrintTo(D294S,"python3 -u -B ",D294Checker," --mode SELFTEST --fixture ",D294Fixture," --receipt ",D294Receipt," --output ",D294Verdict," > ",D294CLog," 2>&1 || { cat ",D294CLog,"; exit 1; }\n");
  PrintTo(D294S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V3_CHECKER_SELFTEST_PASS mutation_attempted=19 mutation_rejected=19' ",D294CLog," >/dev/null || { cat ",D294CLog,"; exit 1; }\n");
else
  PrintTo(D294S,"python3 -u -B ",D294Producer," --mode PRODUCTION --output ",D294Receipt," > ",D294PLog," 2>&1 || { cat ",D294PLog,"; exit 1; }\n");
  PrintTo(D294S,"python3 -u -B ",D294Checker," --mode PRODUCTION --receipt ",D294Receipt," --output ",D294Verdict," > ",D294CLog," 2>&1 || { cat ",D294CLog,"; exit 1; }\n");
  PrintTo(D294S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V3_PRODUCER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D294PLog," >/dev/null || { cat ",D294PLog,"; exit 1; }\n");
  PrintTo(D294S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V3_CHECKER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D294CLog," >/dev/null || { cat ",D294CLog,"; exit 1; }\n");
fi;
PrintTo(D294S,"printf 'R07_JOINT_SLICE_KERNEL_GENERAL_V3_OK\\n' > ",D294OK,"\ntest -s ",D294OK,"\n"); CloseStream(D294S);;
Exec("bash ci/out/d972_r07_joint_slice_kernel_general_v3.sh");
if not IsExistingFile(D294OK) then Error("task294 missing completion"); fi;
Print("R07_JOINT_SLICE_KERNEL_GENERAL_V3_DRIVER_PASS\\n");
