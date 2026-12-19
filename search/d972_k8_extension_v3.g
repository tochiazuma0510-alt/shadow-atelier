#############################################################################
## d972_k8_extension_v3.g
##
## GHA-only adapter for the independent finite k=8 classifier.  The actual
## finite algorithm is in check_d972_k8_extension_v3.py so it can be audited
## without sharing GAP's group helpers.  This adapter does not use GAP to
## enumerate H^158 and does not dispatch the 972 worker by itself.
##
## Run through gap-run.yml with K8E3_OUTPUT=ci/out/d972_k8_classification.json.
#############################################################################

K8E3Output := "";;
if IsBound(K8E3_OUTPUT) then K8E3Output := K8E3_OUTPUT; fi;
if K8E3Output = "" then Error("K8E3_OUTPUT is required"); fi;
if not ForAll([1..Length(K8E3Output)],
    i -> K8E3Output[i] in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._/-") then
  Error("K8E3_OUTPUT contains an unsafe character");
fi;

K8E3Command := Concatenation(
  "python3 -B search/check_d972_k8_extension_v3.py --classify --output ",
  K8E3Output,
  " && test -s ", K8E3Output);
Exec(K8E3Command);
if not IsExistingFile(K8E3Output) then Error("k8 v3 classifier output missing"); fi;
Print("D972_K8_EXTENSION_V3_GHA_ADAPTER_PASS output=",K8E3Output,"\n");
