#############################################################################
## Dedicated A0-v18 to task193 adapter v2. ASCII only; production only.
#############################################################################
if not IsBound(D359Mode) then Error("task359 MODE required"); fi;
if D359Mode<>"PRODUCTION" then Error("task359 production-only mode"); fi;
if not IsBound(D359A0Receipt) then Error("task359 A0 receipt path required"); fi;
if not IsBound(D359A0Verdict) then Error("task359 A0 verdict path required"); fi;

D359Producer:="search/d972_r07_history_free_task193_compat_adapter_v2.py";;
D359ProducerBytes:=8904;;
D359ProducerSHA:="e86b25eff84cd99c5f8a0c0aff266409987a64a5e1e4bc5f77cb7770eb348248";;
D359Checker:="crosscheck/check_d972_r07_history_free_task193_compat_adapter_v2.py";;
D359CheckerBytes:=11751;;
D359CheckerSHA:="fc86283e3b92db7cf4c789805b11d15bd95f939f227262033441df2b149d1239";;
if not IsBound(D359AdapterReceipt) then D359AdapterReceipt:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.json";; fi;
if not IsBound(D359Attestation) then D359Attestation:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.attestation";; fi;
if not IsBound(D359CheckerVerdict) then D359CheckerVerdict:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.checker.json";; fi;
D359OK:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.ok";;
D359Log:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.producer.log";;
D359CheckLog:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.checker.log";;
D359Script:="ci/out/d972_r07_history_free_task193_compat_adapter_v2.sh";;

D359Safe:=function(path)
  local bad;
  if not IsString(path) or Length(path)=0 then return false; fi;
  if Length(path)<7 or path{[1..7]}<>"ci/in/" then return false; fi;
  for bad in [" ","'","\"",";","&","|","`","$","(",")","<",">"] do
    if Position(path,bad[1])<>fail then return false; fi;
  od;
  return true;
end;;
if not D359Safe(D359A0Receipt) or not D359Safe(D359A0Verdict) then
  Error("task359 A0 path outside fixed allowlist");
fi;
for D359Path in [D359AdapterReceipt,D359Attestation,D359CheckerVerdict,D359OK,D359Log,D359CheckLog,D359Script] do
  if IsExistingFile(D359Path) then Error("task359 stale output ",D359Path); fi;
od;

Exec("mkdir -p ci/out");;
D359S:=OutputTextFile(D359Script,false);;
if D359S=fail then Error("task359 script open"); fi;
SetPrintFormattingStatus(D359S,false);;
PrintTo(D359S,"#!/usr/bin/env bash\nset -euo pipefail\n");;
PrintTo(D359S,"python3 -u -B ",D359Producer,
  " --a0-receipt ",D359A0Receipt,
  " --a0-verdict ",D359A0Verdict,
  " --output ",D359AdapterReceipt,
  " --attestation-output ",D359Attestation,
  " > ",D359Log," 2>&1\n");;
PrintTo(D359S,"cat ",D359Log,"\n");;
PrintTo(D359S,"python3 -u -B ",D359Checker,
  " --a0-receipt ",D359A0Receipt,
  " --a0-verdict ",D359A0Verdict,
  " --adapter-receipt ",D359AdapterReceipt,
  " --attestation ",D359Attestation,
  " --output ",D359CheckerVerdict,
  " > ",D359CheckLog," 2>&1\n");;
PrintTo(D359S,"cat ",D359CheckLog,"\n");;
PrintTo(D359S,"p=$(sed -n 's/^R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_TERMINAL //p' ",D359Log,");\n");;
PrintTo(D359S,"c=$(sed -n 's/^R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_CHECKER terminal=//p' ",D359CheckLog,");\n");;
PrintTo(D359S,"test -n \"$p\" && test \"$p\" = \"$c\"\n");;
PrintTo(D359S,"case \"$p\" in ACCEPTED|UNKNOWN_INPUT:*) ;; *) echo terminal-not-allowed >&2; exit 1;; esac\n");;
PrintTo(D359S,"test -s ",D359AdapterReceipt," && test -s ",D359Attestation," && test -s ",D359CheckerVerdict,"\n");;
PrintTo(D359S,"printf '%s\\n' 'R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_DRIVER_COMPLETE' > ",D359OK,"\n");;
CloseStream(D359S);;
Exec(Concatenation("bash ",D359Script));;
if not IsExistingFile(D359OK) then Error("task359 missing success marker after Exec"); fi;
Print("R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_DRIVER_COMPLETE\n");;
