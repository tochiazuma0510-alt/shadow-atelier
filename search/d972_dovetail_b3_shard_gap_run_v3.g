#############################################################################
## B3 v3 generic gap-run adapter. Linux generic-gap-run is the deployment
## target; on Windows the Python worker selects repository gap.ps1.
## Every path used by the adapter is recorded in one collected manifest.
#############################################################################
D972B3Selftest:=0;;
if IsBound(D972_B3_SHARD_ADAPTER_SELFTEST_V3) then D972B3Selftest:=D972_B3_SHARD_ADAPTER_SELFTEST_V3; fi;
if not IsInt(D972B3Selftest) or not D972B3Selftest in [0,1] then Error("B3 v3: SELFTEST must be 0 or 1"); fi;
D972B3Py:="search/d972_dovetail_b3_shard_adapter_v3.py";;
D972B3Out:="ci/out/d972_dovetail_b3_shard_v3";;
D972B3Log:="ci/out/d972_dovetail_b3_shard_adapter_v3.log";;
D972B3Status:="ci/out/d972_dovetail_b3_shard_adapter_v3.status";;
D972B3Bundle:="search/certs/d972_dovetail_b3_shard_bundle_v3";;
D972B3ArtifactRoot:="ci/out";;
if IsBound(D972_B3_SHARD_BUNDLE_V3) then D972B3Bundle:=D972_B3_SHARD_BUNDLE_V3; fi;
if IsBound(D972_B3_SHARD_OUT_V3) then D972B3Out:=D972_B3_SHARD_OUT_V3; fi;
if IsBound(D972_B3_SHARD_ARTIFACT_ROOT_V3) then D972B3ArtifactRoot:=D972_B3_SHARD_ARTIFACT_ROOT_V3; fi;
D972B3Quote:=function(s)
  local c;
  if not IsString(s) or s="" then Error("B3 v3: empty path"); fi;
  for c in ["'","`","$","\\","\n","\r",";","|","&",">","<","(",")"] do
    if Position(s,c)<>fail then Error("B3 v3: unsafe fixed path"); fi;
  od;
  return Concatenation("'",s,"'");
end;;
D972B3Quote(D972B3ArtifactRoot);; D972B3Quote(D972B3Out);;
if D972B3Selftest=1 then
  D972B3Command:=Concatenation("python3 -B ",D972B3Quote(D972B3Py)," --self-test");;
else
  D972B3Command:=Concatenation("python3 -B ",D972B3Quote(D972B3Py),
    " --run --bundle ",D972B3Quote(D972B3Bundle),
    " --out-dir ",D972B3Quote(D972B3Out),
    " --artifact-root ",D972B3Quote(D972B3ArtifactRoot));;
fi;
## The status file is overwritten after every run; no broad/destructive rm is
## needed. The Python manifest names exact bundle/output/log/status paths.
D972B3Full:=Concatenation(D972B3Command,
  " > ",D972B3Quote(D972B3Log)," 2>&1; rc=$?; printf '%s' \"$rc\" > ",
  D972B3Quote(D972B3Status),"; exit \"$rc\"");;
Exec(D972B3Full);;
D972B3Raw:=StringFile(D972B3Status);;
if D972B3Raw=fail then
  Print("D972_B3_SHARD_ADAPTER_V3_FINAL_MARKER status=MALFORMED_RECEIPT\n");
elif D972B3Raw="0" then
  Print("D972_B3_SHARD_ADAPTER_V3_FINAL_MARKER status=PASS\n");
else
  Print("D972_B3_SHARD_ADAPTER_V3_FINAL_MARKER status=UNKNOWN_OR_STOP exit=",D972B3Raw,"\n");
fi;
