#############################################################################
## R07 compact-K/immediate-A5 two-level owner v2 GHA driver. ASCII only.
#############################################################################
if not IsBound(D466Mode) then Error("task466 MODE required"); fi;
if D466Mode<>"PRODUCTION" and D466Mode<>"RESUME" then Error("task466 MODE must be PRODUCTION or RESUME"); fi;
if not IsBound(D466Task193Receipt) then Error("task466 task193 receipt required"); fi;
if not IsBound(D466Task193Verdict) then Error("task466 task193 verdict required"); fi;
if D466Mode="RESUME" and not IsBound(D466Resume) then Error("task466 resume input required"); fi;
if not IsBound(D466Seconds) then D466Seconds:=13800; fi;
if not IsBound(D466MaxOperations) then D466MaxOperations:=500000000; fi;
if not IsInt(D466Seconds) or D466Seconds<1 or not IsInt(D466MaxOperations) or D466MaxOperations<1 then Error("task466 invalid resource cap"); fi;
D466Producer:="search/d972_r07_compact_k_a5_two_level_owner_v2.py";;
D466Checker:="crosscheck/check_d972_r07_compact_k_a5_two_level_owner_v2.py";;
D466ProducerBytes:=48248;;
D466ProducerSHA:="1168d18278a29225bf857de9d8f784bd81153f80bc815307aa4f279bdadd797c";;
D466CheckerBytes:=40374;;
D466CheckerSHA:="127c3c4729c41fa09ab07dc384769c96f4d8dd18ab47b64a37ec1e0447290421";;
D466Receipt:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2.json";;
D466Verdict:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2.checker.json";;
D466Checkpoint:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2_checkpoint.json";;
D466ProducerLog:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2.producer.log";;
D466CheckerLog:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2.checker.log";;
D466Script:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2.sh";;
D466OK:="ci/out/d972_r07_compact_k_a5_two_level_owner_v2.ok";;
D466SafeInput:=function(path)
 local bad,tail,allowed,i;
 if not IsString(path) or Length(path)<7 or path{[1..6]}<>"ci/in/" then return false; fi;
 tail:=path{[7..Length(path)]};
 allowed:="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-";
 if Position(tail,"/")<>fail or Position(tail,"..")<>fail or Length(tail)=0 then return false; fi;
 for i in [1..Length(tail)] do if Position(allowed,tail[i])=fail then return false; fi; od;
 for bad in [" ","'","\"",";","&","|","$","(",")","<",">","*","?","[","]","{","}",CharInt(96),CharInt(9),CharInt(10),CharInt(13)] do
  if Position(path,bad[1])<>fail then return false; fi;
 od;
 return true;
end;;
if not D466SafeInput(D466Task193Receipt) then Error("task466 bad task193 receipt path"); fi;
if not D466SafeInput(D466Task193Verdict) then Error("task466 bad task193 verdict path"); fi;
if D466Mode="RESUME" and not D466SafeInput(D466Resume) then Error("task466 bad resume path"); fi;
for D466Path in [D466Receipt,D466Verdict,D466ProducerLog,D466CheckerLog,D466Script,D466OK,D466Checkpoint] do
 if IsExistingFile(D466Path) then Error("task466 stale output ",D466Path); fi;
od;
Exec("mkdir -p ci/out");;
D466S:=OutputTextFile(D466Script,false);;
if D466S=fail then Error("task466 script open"); fi;
SetPrintFormattingStatus(D466S,false);;
PrintTo(D466S,"#!/usr/bin/env bash\nset -euo pipefail\n");;
PrintTo(D466S,"test \"$(wc -c < ",D466Producer,")\" = \"",String(D466ProducerBytes),"\"\n");;
PrintTo(D466S,"test \"$(sha256sum ",D466Producer," | awk '{print $1}')\" = \"",D466ProducerSHA,"\"\n");;
PrintTo(D466S,"test \"$(wc -c < ",D466Checker,")\" = \"",String(D466CheckerBytes),"\"\n");;
PrintTo(D466S,"test \"$(sha256sum ",D466Checker," | awk '{print $1}')\" = \"",D466CheckerSHA,"\"\n");;
if D466Mode="RESUME" then PrintTo(D466S,"cp -- ",D466Resume," ",D466Checkpoint,"\n"); fi;
PrintTo(D466S,"python3 -u -B ",D466Producer," --task193-receipt ",D466Task193Receipt," --task193-verdict ",D466Task193Verdict," --output ",D466Receipt," --checkpoint ",D466Checkpoint," --seconds ",String(D466Seconds)," --rss-bytes 5600000000 --max-operations ",String(D466MaxOperations)," --word-cap 4000000");;
if D466Mode="RESUME" then PrintTo(D466S," --resume ",D466Checkpoint); fi;
PrintTo(D466S," 2>&1 | tee ",D466ProducerLog,"\n");;
PrintTo(D466S,"grep -Eq '^R07_COMPACT_K_A5_TWO_LEVEL_OWNER_V2 status=(MEMBER|NONMEMBER|UNKNOWN_RESOURCE:)' ",D466ProducerLog,"\n");;
PrintTo(D466S,"if grep -q 'status=UNKNOWN_RESOURCE:' ",D466ProducerLog,"; then test -s ",D466Checkpoint,"; fi\n");;
PrintTo(D466S,"test -s ",D466Receipt,"\n");;
PrintTo(D466S,"python3 -u -B ",D466Checker," --task193-receipt ",D466Task193Receipt," --task193-verdict ",D466Task193Verdict," --receipt ",D466Receipt," --output ",D466Verdict," --seconds ",String(D466Seconds)," --rss-bytes 5600000000 --word-cap 4000000 2>&1 | tee ",D466CheckerLog,"\n");;
PrintTo(D466S,"grep -q '^R07_COMPACT_K_A5_TWO_LEVEL_CHECKER_V2 status=PASS terminal=' ",D466CheckerLog,"\n");;
PrintTo(D466S,"grep -q '\"status\":\"PASS\"' ",D466Verdict,"\n");;
PrintTo(D466S,"test -s ",D466Verdict," && test -s ",D466ProducerLog," && test -s ",D466CheckerLog,"\n");;
PrintTo(D466S,"printf '%s\\n' 'R07_COMPACT_K_A5_TWO_LEVEL_DRIVER_V2_COMPLETE' > ",D466OK,"\n");;
CloseStream(D466S);;
Exec(Concatenation("bash ",D466Script));;
if not IsExistingFile(D466OK) then Error("task466 missing success marker"); fi;
Print("R07_COMPACT_K_A5_TWO_LEVEL_DRIVER_V2_COMPLETE\n");
