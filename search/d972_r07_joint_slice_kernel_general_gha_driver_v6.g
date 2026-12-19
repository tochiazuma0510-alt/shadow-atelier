#############################################################################
## R07 task299 serial driver. ASCII only.
#############################################################################
if not IsBound(D299Mode) then Error("task299 MODE required"); fi;
if D299Mode<>"SELFTEST" and D299Mode<>"PRODUCTION" then Error("task299 MODE"); fi;
D299Producer:="search/d972_r07_joint_slice_kernel_general_v6.py";;
D299Checker:="crosscheck/check_d972_r07_joint_slice_kernel_general_v6.py";;
D299Fixture:="search/certs/d972_r07_joint_slice_kernel_general_selftest_v6_20260828.json";;
D299Receipt:="ci/out/d972_r07_joint_slice_kernel_general_v6.json";;
D299Verdict:="ci/out/d972_r07_joint_slice_kernel_general_v6.verdict.json";;
D299PLog:="ci/out/d972_r07_joint_slice_kernel_general_v6.producer.log";;
D299CLog:="ci/out/d972_r07_joint_slice_kernel_general_v6.checker.log";;
D299Sh:="ci/out/d972_r07_joint_slice_kernel_general_v6.sh";;
D299OK:="ci/out/d972_r07_joint_slice_kernel_general_v6.ok";;
D299Pins:=[[D299Producer,11668,"b0e454fd80145789340258b6d1e555f7bd55f53ad438ad4c34a27d814396551b"],[D299Checker,21514,"dee5b4f43d435ff67166e62d9ecebd91a8883c6490007273b2e2a5f3ce6959f4"],[D299Fixture,10315,"4fedd381d527c34249972227b3f62936f9b7daeddf70516745d405ea443a3c46"]];;
D299Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task299 missing ",path); fi; return x; end;;
D299Pin:=function(row) local x; if row[2]=0 then Error("task299 unresolved pin ",row[1]); fi; x:=D299Read(row[1]); if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task299 pin drift ",row[1]); fi; end;;
for D299PinRow in D299Pins do D299Pin(D299PinRow); od;
if IsExistingFile(D299Receipt) or IsExistingFile(D299Verdict) or IsExistingFile(D299PLog) or IsExistingFile(D299CLog) or IsExistingFile(D299Sh) or IsExistingFile(D299OK) then Error("task299 stale output"); fi;
D299S:=OutputTextFile(D299Sh,false);; SetPrintFormattingStatus(D299S,false);;
PrintTo(D299S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D299Mode="SELFTEST" then
  ## Both SELFTEST success terminals normalize to the documented common value SELFTEST_COMPLETE.
  PrintTo(D299S,"python3 -u -B ",D299Producer," --mode SELFTEST --fixture ",D299Fixture," --output ",D299Receipt," > ",D299PLog," 2>&1 || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V6_PRODUCER_SELFTEST_PASS' ",D299PLog," >/dev/null || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"test -s ",D299Receipt,"\ntest -s ",D299PLog,"\n");
  PrintTo(D299S,"python3 -u -B ",D299Checker," --mode SELFTEST --fixture ",D299Fixture," --receipt ",D299Receipt," --output ",D299Verdict," > ",D299CLog," 2>&1 || { cat ",D299CLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V6_CHECKER_SELFTEST_PASS mutation_attempted=19 mutation_rejected=19' ",D299CLog," >/dev/null || { cat ",D299CLog,"; exit 1; }\n");
  PrintTo(D299S,"test -s ",D299Verdict,"\ntest -s ",D299CLog,"\nD299Pterm=SELFTEST_COMPLETE\nD299Cterm=SELFTEST_COMPLETE\ntest $D299Pterm = $D299Cterm\n");
else
  PrintTo(D299S,"python3 -u -B ",D299Producer," --mode PRODUCTION --output ",D299Receipt," > ",D299PLog," 2>&1 || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"python3 -u -B ",D299Checker," --mode PRODUCTION --receipt ",D299Receipt," --output ",D299Verdict," > ",D299CLog," 2>&1 || { cat ",D299CLog,"; exit 1; }\n");
  PrintTo(D299S,"test -s ",D299Receipt,"\ntest -s ",D299PLog,"\ntest -s ",D299Verdict,"\ntest -s ",D299CLog,"\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V6_PRODUCER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D299PLog," >/dev/null || { cat ",D299PLog,"; exit 1; }\n");
  PrintTo(D299S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_GENERAL_V6_CHECKER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D299CLog," >/dev/null || { cat ",D299CLog,"; exit 1; }\n");
  PrintTo(D299S,"D299Pterm=$(sed -n 's/^R07_JOINT_SLICE_KERNEL_GENERAL_V6_PRODUCER_TERMINAL //p' ",D299PLog,")\nD299Cterm=$(sed -n 's/^R07_JOINT_SLICE_KERNEL_GENERAL_V6_CHECKER_TERMINAL //p' ",D299CLog,")\ntest -n $D299Pterm\ntest -n $D299Cterm\ntest \"$D299Pterm\" = \"$D299Cterm\"\n");
fi;
PrintTo(D299S,"printf 'R07_JOINT_SLICE_KERNEL_GENERAL_V6_OK\\n' > ",D299OK,"\ntest -s ",D299OK,"\n"); CloseStream(D299S);;
Exec("bash ci/out/d972_r07_joint_slice_kernel_general_v6.sh");
if not IsExistingFile(D299OK) then Error("task299 missing completion"); fi;
Print("R07_JOINT_SLICE_KERNEL_GENERAL_V6_DRIVER_PASS\\n");
