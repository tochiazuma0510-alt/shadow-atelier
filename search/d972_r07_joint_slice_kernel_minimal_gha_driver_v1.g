#############################################################################
## R07 task291 serial driver. ASCII only.
#############################################################################
if not IsBound(D291Mode) then Error("task291 MODE required"); fi;
if D291Mode<>"SELFTEST" and D291Mode<>"PRODUCTION" then Error("task291 MODE"); fi;
D291Producer:="search/d972_r07_joint_slice_kernel_minimal_v1.py";;
D291Checker:="crosscheck/check_d972_r07_joint_slice_kernel_minimal_v1.py";;
D291Fixture:="search/certs/d972_r07_joint_slice_kernel_minimal_selftest_v1_20260828.json";;
D291Receipt:="ci/out/d972_r07_joint_slice_kernel_minimal_v1.json";;
D291Verdict:="ci/out/d972_r07_joint_slice_kernel_minimal_v1.verdict.json";;
D291PLog:="ci/out/d972_r07_joint_slice_kernel_minimal_v1.producer.log";;
D291CLog:="ci/out/d972_r07_joint_slice_kernel_minimal_v1.checker.log";;
D291Sh:="ci/out/d972_r07_joint_slice_kernel_minimal_v1.sh";;
D291OK:="ci/out/d972_r07_joint_slice_kernel_minimal_v1.ok";;
D291Pins:=[[D291Producer,8987,"eda44fa6109f869a953ddfd6bd9fff6f8e56bbae5a6e001a260a2c3eca203265"],[D291Checker,14651,"977c6627e4815e207a3b1cfe1b4a324f6eb62dddd370c165c6c94cd84647bec8"],[D291Fixture,9020,"c4473e3d6deeea45942b3f38d0ce83ad903e8cd18930867c4636b9a6d1305b5a"]];;
D291Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task291 missing ",path); fi; return x; end;;
D291Pin:=function(row) local x; if row[2]=0 then Error("task291 unresolved pin ",row[1]); fi; x:=D291Read(row[1]); if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task291 pin drift ",row[1]); fi; end;;
for D291PinRow in D291Pins do D291Pin(D291PinRow); od;
if IsExistingFile(D291Receipt) or IsExistingFile(D291Verdict) or IsExistingFile(D291PLog) or IsExistingFile(D291CLog) or IsExistingFile(D291Sh) or IsExistingFile(D291OK) then Error("task291 stale output"); fi;
D291S:=OutputTextFile(D291Sh,false);; SetPrintFormattingStatus(D291S,false);;
PrintTo(D291S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D291Mode="SELFTEST" then
  PrintTo(D291S,"python3 -u -B ",D291Producer," --mode SELFTEST --fixture ",D291Fixture," --output ",D291Receipt," > ",D291PLog," 2>&1 || { cat ",D291PLog,"; exit 1; }\n");
  PrintTo(D291S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V1_PRODUCER_SELFTEST_PASS' ",D291PLog," >/dev/null || { cat ",D291PLog,"; exit 1; }\n");
  PrintTo(D291S,"python3 -u -B ",D291Checker," --mode SELFTEST --fixture ",D291Fixture," --receipt ",D291Receipt," --output ",D291Verdict," > ",D291CLog," 2>&1 || { cat ",D291CLog,"; exit 1; }\n");
  PrintTo(D291S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V1_CHECKER_SELFTEST_PASS mutation_attempted=16 mutation_rejected=16' ",D291CLog," >/dev/null || { cat ",D291CLog,"; exit 1; }\n");
else
  PrintTo(D291S,"python3 -u -B ",D291Producer," --mode PRODUCTION --output ",D291Receipt," > ",D291PLog," 2>&1 || { cat ",D291PLog,"; exit 1; }\n");
  PrintTo(D291S,"python3 -u -B ",D291Checker," --mode PRODUCTION --receipt ",D291Receipt," --output ",D291Verdict," > ",D291CLog," 2>&1 || { cat ",D291CLog,"; exit 1; }\n");
  PrintTo(D291S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V1_PRODUCER_TERMINAL STATIC_BLOCKED' ",D291PLog," >/dev/null || { cat ",D291PLog,"; exit 1; }\n");
  PrintTo(D291S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V1_CHECKER_TERMINAL STATIC_BLOCKED' ",D291CLog," >/dev/null || { cat ",D291CLog,"; exit 1; }\n");
fi;
PrintTo(D291S,"printf 'R07_JOINT_SLICE_KERNEL_MINIMAL_V1_OK\\n' > ",D291OK,"\ntest -s ",D291OK,"\n"); CloseStream(D291S);;
Exec("bash ci/out/d972_r07_joint_slice_kernel_minimal_v1.sh");
if not IsExistingFile(D291OK) then Error("task291 missing completion"); fi;
Print("R07_JOINT_SLICE_KERNEL_MINIMAL_V1_DRIVER_PASS\\n");
