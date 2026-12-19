#############################################################################
## R07 task293 serial driver. ASCII only.
#############################################################################
if not IsBound(D293Mode) then Error("task293 MODE required"); fi;
if D293Mode<>"SELFTEST" and D293Mode<>"PRODUCTION" then Error("task293 MODE"); fi;
D293Producer:="search/d972_r07_joint_slice_kernel_minimal_v2.py";;
D293Checker:="crosscheck/check_d972_r07_joint_slice_kernel_minimal_v2.py";;
D293Fixture:="search/certs/d972_r07_joint_slice_kernel_minimal_selftest_v2_20260828.json";;
D293Receipt:="ci/out/d972_r07_joint_slice_kernel_minimal_v2.json";;
D293Verdict:="ci/out/d972_r07_joint_slice_kernel_minimal_v2.verdict.json";;
D293PLog:="ci/out/d972_r07_joint_slice_kernel_minimal_v2.producer.log";;
D293CLog:="ci/out/d972_r07_joint_slice_kernel_minimal_v2.checker.log";;
D293Sh:="ci/out/d972_r07_joint_slice_kernel_minimal_v2.sh";;
D293OK:="ci/out/d972_r07_joint_slice_kernel_minimal_v2.ok";;
D293Pins:=[[D293Producer,9717,"ca98d40e5b1d0fda1f5b48fa735d0cdd7b9c99bb360a9cea94bd53eb954e1146"],[D293Checker,17432,"400ae54e747d9443a00a30441a8645ab01aa34c186bf4b7bb473b7e1a542e52f"],[D293Fixture,9528,"23a3b01e288f030f6dea9b188c8989a74c31315942b462dba840cb8e99f281dd"]];;
D293Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task293 missing ",path); fi; return x; end;;
D293Pin:=function(row) local x; if row[2]=0 then Error("task293 unresolved pin ",row[1]); fi; x:=D293Read(row[1]); if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task293 pin drift ",row[1]); fi; end;;
for D293PinRow in D293Pins do D293Pin(D293PinRow); od;
if IsExistingFile(D293Receipt) or IsExistingFile(D293Verdict) or IsExistingFile(D293PLog) or IsExistingFile(D293CLog) or IsExistingFile(D293Sh) or IsExistingFile(D293OK) then Error("task293 stale output"); fi;
D293S:=OutputTextFile(D293Sh,false);; SetPrintFormattingStatus(D293S,false);;
PrintTo(D293S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D293Mode="SELFTEST" then
  PrintTo(D293S,"python3 -u -B ",D293Producer," --mode SELFTEST --fixture ",D293Fixture," --output ",D293Receipt," > ",D293PLog," 2>&1 || { cat ",D293PLog,"; exit 1; }\n");
  PrintTo(D293S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V2_PRODUCER_SELFTEST_PASS' ",D293PLog," >/dev/null || { cat ",D293PLog,"; exit 1; }\n");
  PrintTo(D293S,"python3 -u -B ",D293Checker," --mode SELFTEST --fixture ",D293Fixture," --receipt ",D293Receipt," --output ",D293Verdict," > ",D293CLog," 2>&1 || { cat ",D293CLog,"; exit 1; }\n");
  PrintTo(D293S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V2_CHECKER_SELFTEST_PASS mutation_attempted=16 mutation_rejected=16' ",D293CLog," >/dev/null || { cat ",D293CLog,"; exit 1; }\n");
else
  PrintTo(D293S,"python3 -u -B ",D293Producer," --mode PRODUCTION --output ",D293Receipt," > ",D293PLog," 2>&1 || { cat ",D293PLog,"; exit 1; }\n");
  PrintTo(D293S,"python3 -u -B ",D293Checker," --mode PRODUCTION --receipt ",D293Receipt," --output ",D293Verdict," > ",D293CLog," 2>&1 || { cat ",D293CLog,"; exit 1; }\n");
  PrintTo(D293S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V2_PRODUCER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D293PLog," >/dev/null || { cat ",D293PLog,"; exit 1; }\n");
  PrintTo(D293S,"grep -Fxc 'R07_JOINT_SLICE_KERNEL_MINIMAL_V2_CHECKER_TERMINAL STATIC_BLOCKED:actual typed matrices are not staged' ",D293CLog," >/dev/null || { cat ",D293CLog,"; exit 1; }\n");
fi;
PrintTo(D293S,"printf 'R07_JOINT_SLICE_KERNEL_MINIMAL_V2_OK\\n' > ",D293OK,"\ntest -s ",D293OK,"\n"); CloseStream(D293S);;
Exec("bash ci/out/d972_r07_joint_slice_kernel_minimal_v2.sh");
if not IsExistingFile(D293OK) then Error("task293 missing completion"); fi;
Print("R07_JOINT_SLICE_KERNEL_MINIMAL_V2_DRIVER_PASS\\n");
