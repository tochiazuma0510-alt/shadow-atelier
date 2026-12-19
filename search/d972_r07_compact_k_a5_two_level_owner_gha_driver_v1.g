#############################################################################
## R07 compact-K/immediate-A5 two-level owner v1 GHA driver. ASCII only.
#############################################################################
if not IsBound(D459Mode) then Error("task459 MODE required"); fi;
if D459Mode<>"PRODUCTION" and D459Mode<>"RESUME" then
 Error("task459 MODE must be PRODUCTION or RESUME");
fi;
if not IsBound(D459Task193Receipt) then Error("task459 task193 receipt required"); fi;
if not IsBound(D459Task193Verdict) then Error("task459 task193 verdict required"); fi;
if D459Mode="RESUME" and not IsBound(D459Resume) then
 Error("task459 resume input required");
fi;
if not IsBound(D459Seconds) then D459Seconds:=13800; fi;
if not IsBound(D459MaxOperations) then D459MaxOperations:=500000000; fi;
if not IsInt(D459Seconds) or D459Seconds<1 or
   not IsInt(D459MaxOperations) or D459MaxOperations<1 then
 Error("task459 invalid resource cap");
fi;

D459Producer:="search/d972_r07_compact_k_a5_two_level_owner_v1.py";;
D459Checker:="crosscheck/check_d972_r07_compact_k_a5_two_level_owner_v1.py";;
D459ProducerBytes:=37897;;
D459ProducerSHA:="bb66f16b85c9d8652f32e70a8360c6f085e6b4fb258307ec75020206c8833612";;
D459CheckerBytes:=37587;;
D459CheckerSHA:="95954bc8c6f2b190d373491d8cf2592dd272c0fcb400774851dcfd09daab8107";;
D459Receipt:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1.json";;
D459Verdict:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1.checker.json";;
D459Checkpoint:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1_checkpoint.json";;
D459ProducerLog:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1.producer.log";;
D459CheckerLog:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1.checker.log";;
D459Script:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1.sh";;
D459OK:="ci/out/d972_r07_compact_k_a5_two_level_owner_v1.ok";;

D459SafeInput:=function(path)
 local bad;
 if not IsString(path) or Length(path)<7 or path{[1..6]}<>"ci/in/" then
  return false;
 fi;
 for bad in [" ","'","\"",";","&","|","$","(",")","<",">"] do
  if Position(path,bad[1])<>fail then return false; fi;
 od;
 if Position(path,CharInt(96))<>fail then return false; fi;
 return true;
end;;
if not D459SafeInput(D459Task193Receipt) then
 Error("task459 bad task193 receipt path");
fi;
if not D459SafeInput(D459Task193Verdict) then
 Error("task459 bad task193 verdict path");
fi;
if D459Mode="RESUME" and not D459SafeInput(D459Resume) then
 Error("task459 bad resume path");
fi;

for D459Path in [D459Receipt,D459Verdict,D459ProducerLog,D459CheckerLog,
                 D459Script,D459OK,D459Checkpoint] do
 if IsExistingFile(D459Path) then Error("task459 stale output ",D459Path); fi;
od;
Exec("mkdir -p ci/out");;
D459S:=OutputTextFile(D459Script,false);;
if D459S=fail then Error("task459 script open"); fi;
SetPrintFormattingStatus(D459S,false);;
PrintTo(D459S,"#!/usr/bin/env bash\nset -euo pipefail\n");;
PrintTo(D459S,"test \"$(wc -c < ",D459Producer,")\" = \"",
 String(D459ProducerBytes),"\"\n");;
PrintTo(D459S,"test \"$(sha256sum ",D459Producer,
 " | awk '{print $1}')\" = \"",D459ProducerSHA,"\"\n");;
PrintTo(D459S,"test \"$(wc -c < ",D459Checker,")\" = \"",
 String(D459CheckerBytes),"\"\n");;
PrintTo(D459S,"test \"$(sha256sum ",D459Checker,
 " | awk '{print $1}')\" = \"",D459CheckerSHA,"\"\n");;
if D459Mode="RESUME" then
 PrintTo(D459S,"cp -- ",D459Resume," ",D459Checkpoint,"\n");;
fi;
PrintTo(D459S,"python3 -u -B ",D459Producer,
 " --task193-receipt ",D459Task193Receipt,
 " --task193-verdict ",D459Task193Verdict,
 " --output ",D459Receipt," --checkpoint ",D459Checkpoint,
 " --seconds ",String(D459Seconds)," --rss-bytes 5600000000",
 " --max-operations ",String(D459MaxOperations)," --word-cap 4000000");;
if D459Mode="RESUME" then
 PrintTo(D459S," --resume ",D459Checkpoint);;
fi;
PrintTo(D459S," 2>&1 | tee ",D459ProducerLog,"\n");;
PrintTo(D459S,"grep -Eq '^R07_COMPACT_K_A5_TWO_LEVEL_OWNER_V1 status=(MEMBER|NONMEMBER|UNKNOWN_RESOURCE:)' ",
 D459ProducerLog,"\n");;
PrintTo(D459S,"test -s ",D459Receipt,"\n");;
PrintTo(D459S,"python3 -u -B ",D459Checker,
 " --task193-receipt ",D459Task193Receipt,
 " --task193-verdict ",D459Task193Verdict,
 " --receipt ",D459Receipt," --output ",D459Verdict,
 " --seconds ",String(D459Seconds)," --rss-bytes 5600000000 --word-cap 4000000",
 " 2>&1 | tee ",D459CheckerLog,"\n");;
PrintTo(D459S,"grep -q '^R07_COMPACT_K_A5_TWO_LEVEL_CHECKER_V1 status=PASS terminal=' ",
 D459CheckerLog,"\n");;
PrintTo(D459S,"grep -q '\"status\":\"PASS\"' ",D459Verdict,"\n");;
PrintTo(D459S,"test -s ",D459Verdict," && test -s ",D459ProducerLog,
 " && test -s ",D459CheckerLog,"\n");;
PrintTo(D459S,"printf '%s\\n' 'R07_COMPACT_K_A5_TWO_LEVEL_DRIVER_V1_COMPLETE' > ",
 D459OK,"\n");;
CloseStream(D459S);;
Exec(Concatenation("bash ",D459Script));;
if not IsExistingFile(D459OK) then Error("task459 missing success marker"); fi;
Print("R07_COMPACT_K_A5_TWO_LEVEL_DRIVER_V1_COMPLETE\n");
