#############################################################################
## B3-only generic gap-run adapter.  It invokes the versioned Python finite
## shard runner and never reads a B4 typed-promotion artifact.
#############################################################################
D972B3Selftest:=0;;
if IsBound(D972_B3_SHARD_ADAPTER_SELFTEST) then D972B3Selftest:=D972_B3_SHARD_ADAPTER_SELFTEST; fi;
if not IsInt(D972B3Selftest) or not D972B3Selftest in [0,1] then
  Error("B3 shard adapter: SELFTEST must be 0 or 1");
fi;
D972B3Py:="search/d972_dovetail_b3_shard_adapter_v2.py";;
D972B3Out:="ci/out/d972_dovetail_b3_shard_v2";;
D972B3Log:="ci/out/d972_dovetail_b3_shard_adapter_v2.log";;
D972B3Status:="ci/out/d972_dovetail_b3_shard_adapter_v2.status";;
D972B3Bundle:="search/certs/d972_dovetail_b3_shard_bundle_v2";;
D972B3OutOverride:="";;
if IsBound(D972_B3_SHARD_BUNDLE) then D972B3Bundle:=D972_B3_SHARD_BUNDLE; fi;
if IsBound(D972_B3_SHARD_OUT) then D972B3OutOverride:=D972_B3_SHARD_OUT; fi;
D972B3Quote:=function(s)
  local c;
  for c in ["'","`","$","\\","\n","\r",";","|","&",">","<","(",")"] do
    if Position(s,c)<>fail then Error("B3 shard adapter: unsafe fixed path"); fi;
  od;
  return Concatenation("'",s,"'");
end;;
if D972B3Selftest=1 then
  D972B3Command:=Concatenation("python3 -B ",D972B3Quote(D972B3Py)," --self-test");;
else
  if not IsString(D972B3Bundle) or D972B3Bundle="" then Error("B3 shard adapter: bundle path missing"); fi;
  D972B3Quote(D972B3Bundle);;
  if D972B3OutOverride<>"" then
    D972B3Quote(D972B3OutOverride);;
    D972B3Out:=D972B3OutOverride;
  fi;
  D972B3Command:=Concatenation("python3 -B ",D972B3Quote(D972B3Py),
    " --run --bundle ",D972B3Quote(D972B3Bundle)," --out-dir ",D972B3Quote(D972B3Out));;
fi;
D972B3Full:=Concatenation("rm -f ",D972B3Quote(D972B3Status),"; ",D972B3Command,
  " > ",D972B3Quote(D972B3Log)," 2>&1; rc=$?; printf '%s' \"$rc\" > ",
  D972B3Quote(D972B3Status),"; exit \"$rc\"");;
Exec(D972B3Full);;
D972B3Raw:=StringFile(D972B3Status);;
if D972B3Raw=fail then
  Print("D972_B3_SHARD_ADAPTER_FINAL_MARKER status=MALFORMED_RECEIPT\n");
elif D972B3Raw="0" then
  Print("D972_B3_SHARD_ADAPTER_FINAL_MARKER status=PASS\n");
else
  Print("D972_B3_SHARD_ADAPTER_FINAL_MARKER status=UNKNOWN_OR_STOP exit=",D972B3Raw,"\n");
fi;
