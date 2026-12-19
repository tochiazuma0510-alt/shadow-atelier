#############################################################################
## R07 zero-base A5/A6 production driver. ASCII only.
#############################################################################
if not IsBound(D360Mode) then Error("task360 MODE required"); fi;
if D360Mode<>"PRODUCTION" then Error("task360 production-only mode"); fi;

D360Producer:="search/d972_r07_zero_base_a5_a6_compiler_v2.py";;
D360Checker:="crosscheck/check_d972_r07_zero_base_a5_a6_compiler_v2.py";;
D360ProducerBytes:=52881;;
D360ProducerSHA:="69849892fcedbeb0b2812e16e05db6d8ed3f9cc04ee3a9a0a14d587c704cf6e1";;
D360CheckerBytes:=31508;;
D360CheckerSHA:="9c6b4499492557bdeb23b773f2aacd5114a53a766c8cea71cda6719a45e544f7";;
if not IsBound(D360Manifest) then
  D360Manifest:="ci/in/d972_r07_zero_base_a5_a6_compiler_v2.actual-input-manifest.json";;
fi;
D360Receipt:="ci/out/d972_r07_zero_base_a5_a6_compiler_v2.json";;
D360Verdict:="ci/out/d972_r07_zero_base_a5_a6_compiler_v2.checker.json";;
D360ProducerLog:="ci/out/d972_r07_zero_base_a5_a6_compiler_v2.producer.log";;
D360CheckerLog:="ci/out/d972_r07_zero_base_a5_a6_compiler_v2.checker.log";;
D360Script:="ci/out/d972_r07_zero_base_a5_a6_compiler_v2.sh";;
D360OK:="ci/out/d972_r07_zero_base_a5_a6_compiler_v2.ok";;

D360Safe:=function(path)
  local bad;
  if not IsString(path) or Length(path)=0 then return false; fi;
  if Length(path)<7 or path{[1..7]}<>"ci/in/" then return false; fi;
  for bad in [" ","'","\"",";","&","|","$","(",")","<",">"] do
    if Position(path,bad[1])<>fail then return false; fi;
  od;
  if Position(path,CharInt(96))<>fail then return false; fi;
  return true;
end;;
if not D360Safe(D360Manifest) then Error("task360 manifest outside allowlist"); fi;
for D360Path in [D360Receipt,D360Verdict,D360ProducerLog,D360CheckerLog,
                 D360Script,D360OK] do
  if IsExistingFile(D360Path) then Error("task360 stale output ",D360Path); fi;
od;
Exec("mkdir -p ci/out");;
D360S:=OutputTextFile(D360Script,false);;
if D360S=fail then Error("task360 script open"); fi;
SetPrintFormattingStatus(D360S,false);;
PrintTo(D360S,"#!/usr/bin/env bash\nset -euo pipefail\n");;
PrintTo(D360S,"test \"$(wc -c < ",D360Producer,
  ")\" = \"",String(D360ProducerBytes),"\"\n");;
PrintTo(D360S,"test \"$(sha256sum ",D360Producer,
  " | awk '{print $1}')\" = \"",D360ProducerSHA,"\"\n");;
PrintTo(D360S,"test \"$(wc -c < ",D360Checker,
  ")\" = \"",String(D360CheckerBytes),"\"\n");;
PrintTo(D360S,"test \"$(sha256sum ",D360Checker,
  " | awk '{print $1}')\" = \"",D360CheckerSHA,"\"\n");;
PrintTo(D360S,"python3 -u -B ",D360Producer,
  " --manifest ",D360Manifest,
  " --output ",D360Receipt,
  " > ",D360ProducerLog," 2>&1\n");;
PrintTo(D360S,"cat ",D360ProducerLog,"\n");;
PrintTo(D360S,"p=$(sed -n 's/^R07_ZERO_BASE_A5_A6_COMPILER_V2_PRODUCER_TERMINAL //p' ",
  D360ProducerLog,");\n");;
PrintTo(D360S,"test -n \"$p\"\n");;
PrintTo(D360S,"case \"$p\" in R07_ZERO_BASE_A5_A6_MEMBER|R07_ZERO_BASE_A5_A6_NONMEMBER) ;; *) exit 1;; esac\n");;
PrintTo(D360S,"grep -q '\"status\":\"COMPLETE\"' ",D360Receipt,"\n");;
PrintTo(D360S,"python3 -u -B ",D360Checker,
  " --manifest ",D360Manifest,
  " --receipt ",D360Receipt,
  " --output ",D360Verdict,
  " > ",D360CheckerLog," 2>&1\n");;
PrintTo(D360S,"cat ",D360CheckerLog,"\n");;
PrintTo(D360S,"c=$(sed -n 's/^R07_ZERO_BASE_A5_A6_COMPILER_V2_CHECKER terminal=//p' ",
  D360CheckerLog,");\n");;
PrintTo(D360S,"test \"$c\" = \"$p\"\n");;
PrintTo(D360S,"grep -q '\"status\":\"ACCEPTED\"' ",D360Verdict,"\n");;
PrintTo(D360S,"grep -q '\"terminal\":\"'\"$p\"'\"' ",D360Verdict,"\n");;
PrintTo(D360S,"test -s ",D360Receipt," && test -s ",D360Verdict,"\n");;
PrintTo(D360S,"printf '%s\\n' 'R07_ZERO_BASE_A5_A6_COMPILER_V2_DRIVER_COMPLETE' > ",D360OK,"\n");;
CloseStream(D360S);;
Exec(Concatenation("bash ",D360Script));;
if not IsExistingFile(D360OK) then Error("task360 missing success marker"); fi;
Print("R07_ZERO_BASE_A5_A6_COMPILER_V2_DRIVER_COMPLETE\n");;
