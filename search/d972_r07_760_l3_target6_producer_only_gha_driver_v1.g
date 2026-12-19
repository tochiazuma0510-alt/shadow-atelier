#############################################################################
## R07 g760 L3 target6 producer-only GHA driver v1.
## ASCII only.  Full mode runs exactly one already-pinned producer process.
## Every mathematical full result from this lane is CANDIDATE, never checked.
#############################################################################

D972POProducer := "search/d972_r07_760_l3_target6_v1.py";;
D972POPreflight :=
  "search/certs/d972_r07_760_l3_target6_preflight_v1_20260826.json";;
D972POArtifact :=
  "ci/out/d972_r07_760_l3_target6_producer_only_v1.json";;
D972POLog :=
  "ci/out/d972_r07_760_l3_target6_producer_only_v1.log";;
D972POTiming :=
  "ci/out/d972_r07_760_l3_target6_producer_only_v1_timing.txt";;
D972POOK :=
  "ci/out/d972_r07_760_l3_target6_producer_only_v1.ok";;
D972POProducerSeconds := 10200;;
D972POOuterSeconds := 10800;;
D972PODialogue := Concatenation("docs/",
  List([229,175,190,232,169,177,229,184,179],CharInt),".md");;

# This is the same clean-checkout pin boundary as the paired v1 driver.
# Checker/seedspan files are authenticated as packaging pins but are never
# executed or imported by this producer-only driver.
D972POPins := [
  [D972POProducer,
   "7048e73a02e76df5d49fd359c52d5be70ae99d70aa95ebe74b28c4a18f130fde",53284],
  ["crosscheck/check_d972_r07_760_l3_target6_v1.py",
   "355b01a67447cd371f6a1e2ebbaed73e1408181717d9ce857aecb8723bfe98ea",42005],
  [D972POPreflight,
   "4d305a1af415ffb5acf1d029a69c1b720961fce88dc86575d8fde2d504a787ab",663780],
  ["sol/luna_task_163_r07_760_l3_target6_v1.md",
   "9fcdf2f25b724e9dbc225f417b0036e126e7b5e37a0778dab5e0299ee2f74e12",9066],
  ["provenance/CLAIMS.md",
   "174ddbb50d1579c9373482552759ed2ec822846f1dd83c8d73b13c652ae77f64",66635],
  [D972PODialogue,
   "a5eadcc04468b593e0a1c7896409a59b55c6442ca489df6a91aac60d6e128a06",234377],
  ["sol/proof_r07_joint_derived_commutator_rebase_v92.md",
   "cc56e2187fac08ffa70fe3753e200627e776b5fa591738dee5da908e4d217387",5969],
  ["sol/audit_r07_uniform_explicit_lift_checkpoint_v95.md",
   "12877306446bcfe8b57b01751c929bdee78d15300c4f90a8311764ff2d7eeeae",5324],
  ["sol/luna_task_162_r07_760_commutator_affine_rhs_v3.md",
   "8ca38afc6f30e8e6074f191a17541f508f29ba1da58d3b286ba4fcf33406ae21",4053],
  ["sol/luna_reply_162_r07_760_commutator_affine_rhs_v3.md",
   "70ebb7bf433fafd77dc828efe5f71b9dd6dc982e7682a4c6397695b6a2e6bcf5",8833],
  ["search/certs/d972_r07_616_to_760_commutator_affine_rhs_preflight_v3_20260826.json",
   "55752b6c1a748fb0b25a86d6fc1a0381a82b203112568b0b1963c5665cef0408",184890],
  ["ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json",
   "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72",231570],
  ["search/d972_b345_seedspan_triple4_v1.py",
   "fe18fc31fdf3f9416ebb829112ccbd514c27e6a8d30fe24691842865277a0b29",535219]
];;

D972PORead := function(path,label)
  local raw;
  raw:=StringFile(path);;
  if raw=fail or Length(raw)=0 then
    Error("R07 producer-only driver: missing or empty ",label);
  fi;
  return raw;
end;;

D972POCount := function(raw,needle)
  local i,n,m,count;
  if not IsString(raw) or not IsString(needle) or Length(needle)=0 then
    Error("R07 producer-only driver: count input");
  fi;
  n:=Length(raw);; m:=Length(needle);; count:=0;;
  if n<m then return 0; fi;
  for i in [1..n-m+1] do
    if raw{[i..i+m-1]}=needle then count:=count+1;; fi;
  od;
  return count;
end;;

D972POPin := function(row)
  local raw,got;
  if not IsList(row) or Length(row)<>3 or not IsString(row[1]) or
     not IsString(row[2]) or Length(row[2])<>64 or
     not IsInt(row[3]) or row[3]<=0 then
    Error("R07 producer-only driver: malformed pin");
  fi;
  raw:=D972PORead(row[1],row[1]);; got:=HexSHA256(raw);;
  if got<>row[2] or Length(raw)<>row[3] then
    Error("R07 producer-only driver: pin drift ",row[1]," sha=",got,
          " bytes=",Length(raw));
  fi;
  return true;
end;;

D972POCleanLog := function(raw,label)
  local token;
  for token in ["Traceback (most recent call last):", "SyntaxError",
                "RuntimeError", "Error,", "Reject:", " FAIL ",
                " failed"] do
    if D972POCount(raw,token)<>0 then
      Error("R07 producer-only driver: forbidden log token ",label," ",token);
    fi;
  od;
  return true;
end;;

D972POShellQuote := function(path)
  if not IsString(path) or Length(path)=0 or
     PositionSublist(path,"\"")<>fail or
     PositionSublist(path,"\n")<>fail or
     PositionSublist(path,"\r")<>fail then
    Error("R07 producer-only driver: unsafe shell path");
  fi;
  return Concatenation("\"",path,"\"");
end;;

D972PORemoveOwn := function(paths)
  local path;
  if Length(Set(paths))<>Length(paths) then
    Error("R07 producer-only driver: duplicate cleanup path");
  fi;
  for path in paths do
    if IsExistingFile(path) then RemoveFile(path);; fi;
  od;
  if ForAny(paths,IsExistingFile) then
    Error("R07 producer-only driver: stale own output survived cleanup");
  fi;
  return true;
end;;

for D972POPinRow in D972POPins do D972POPin(D972POPinRow);; od;

D972POSelf :=
  IsBound(D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_SELFTEST) and
  D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_SELFTEST=true;;
D972PORun :=
  IsBound(D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_RUN) and
  D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_RUN=true;;
if D972POSelf=D972PORun then
  Error("R07 producer-only driver: select exactly one mode");
fi;

if IsBound(D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_PYTHON) then
  Error("R07 producer-only driver: obsolete string Python binding forbidden");
fi;
D972POUsePython3 := false;;
if IsBound(D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_USE_PYTHON3) then
  if not D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_USE_PYTHON3 in
      [true,false] then
    Error("R07 producer-only driver: USE_PYTHON3 must be boolean");
  fi;
  D972POUsePython3:=
    D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_USE_PYTHON3;;
fi;
D972POPython := "python";;
if D972POUsePython3 then D972POPython:="python3";; fi;
if D972PORun and not D972POUsePython3 then
  Error("R07 producer-only driver: full requires USE_PYTHON3=true");
fi;

if D972POSelf then
  D972POTempDirectory:=DirectoryTemporary();;
  if D972POTempDirectory=fail then
    Error("R07 producer-only driver: no external temporary directory");
  fi;
  D972POTempRoot:=Filename(D972POTempDirectory,"");;
  D972POSelfReceipt:=Filename(D972POTempDirectory,"preflight.json");;
  D972POSelfLog:=Filename(D972POTempDirectory,"selftest.log");;
  D972POSelfOK:=Filename(D972POTempDirectory,"selftest.ok");;
  D972PORepoRoot:=Filename(DirectoryCurrent(),"");;
  if Length(Set([D972POSelfReceipt,D972POSelfLog,D972POSelfOK]))<>3 or
     ForAny([D972POSelfReceipt,D972POSelfLog,D972POSelfOK],x->
       PositionSublist(x,D972POTempRoot)<>1 or
       PositionSublist(x,D972PORepoRoot)=1) then
    Error("R07 producer-only driver: selftest path boundary");
  fi;
  D972PORemoveOwn([D972POSelfReceipt,D972POSelfLog,D972POSelfOK]);;
  D972POSelfCommand:=Concatenation(
    D972POPython," -u -B \"",D972POProducer,"\" --self-test > ",
    D972POShellQuote(D972POSelfLog)," 2>&1 && ",
    D972POPython," -u -B \"",D972POProducer,
    "\" --preflight --output ",D972POShellQuote(D972POSelfReceipt)," >> ",
    D972POShellQuote(D972POSelfLog)," 2>&1 && echo ",
    "D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_SELFTEST_EXIT_ZERO > ",
    D972POShellQuote(D972POSelfOK));;
  if PositionSublist(D972POSelfCommand,"crosscheck/")<>fail or
     PositionSublist(D972POSelfCommand," --full ")<>fail then
    Error("R07 producer-only driver: contaminated selftest command");
  fi;
  Exec(D972POSelfCommand);;
  D972POSelfRaw:=D972PORead(D972POSelfLog,"selftest log");;
  D972POCleanLog(D972POSelfRaw,"selftest");;
  if D972POCount(D972PORead(D972POSelfOK,"selftest sentinel"),
       "D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_SELFTEST_EXIT_ZERO")<>1 or
     D972POCount(D972POSelfRaw,
       "R07_760_L3_TARGET6_V1_PRODUCER_SELFTEST_PASS")<>1 or
     D972POCount(D972POSelfRaw,
       "R07_760_L3_TARGET6_V1_PRODUCER_PASS preflight_state=R07_760_L3_TARGET6_PREFLIGHT_READY")<>1 then
    Error("R07 producer-only driver: selftest markers");
  fi;
  D972POSelfReceiptRaw:=D972PORead(D972POSelfReceipt,"selftest receipt");;
  D972POPinnedPreflightRaw:=D972PORead(D972POPreflight,"pinned preflight");;
  if D972POSelfReceiptRaw<>D972POPinnedPreflightRaw then
    Error("R07 producer-only driver: preflight reproduction mismatch");
  fi;
  D972POSelfReceiptSHA:=HexSHA256(D972POSelfReceiptRaw);;
  if D972POCount(D972POSelfRaw,
       Concatenation(" sha256=",D972POSelfReceiptSHA))<>1 or
     D972POCount(D972POSelfRaw,
       Concatenation(" bytes=",String(Length(D972POSelfReceiptRaw))))<>1 then
    Error("R07 producer-only driver: selftest receipt binding");
  fi;
  Print("R07_760_L3_TARGET6_PRODUCER_ONLY_V1_GHA_DRIVER_PASS ",
        "mode=selftest producer_processes=2 checker_processes=0 ",
        "grade=CANDIDATE preflight_sha256=",D972POSelfReceiptSHA,
        " bytes=",Length(D972POSelfReceiptRaw),"\n");;
else
  D972POOwnOutputs:=[D972POArtifact,D972POLog,D972POTiming,D972POOK];;
  D972PORemoveOwn(D972POOwnOutputs);;
  D972POFullCommand:=Concatenation(
    "mkdir -p 'ci/out' && bash -o pipefail -c '",
    "set -e; SECONDS=0; ",
    "python3 -u -B search/d972_r07_760_l3_target6_v1.py --full ",
    "--seconds 10200 --output ",D972POArtifact," ",
    "2>&1 | tee ",D972POLog,"; ",
    "producer_elapsed=$SECONDS; final_margin=$((10800-SECONDS)); ",
    "if [ $final_margin -le 0 ]; then exit 98; fi; ",
    "printf \"producer_elapsed=%s\\nfinal_margin=%s\\n",
    "producer_cap_seconds=10200\\nouter_seconds=10800\\n",
    "producer_processes=1\\nchecker_processes=0\\ngrade=CANDIDATE\\n\" ",
    "$producer_elapsed $final_margin > ",D972POTiming,"; ",
    "printf %s D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_EXIT_ZERO > ",
    D972POOK,"'");;
  if D972POCount(D972POFullCommand,D972POProducer)<>1 or
     D972POCount(D972POFullCommand,"python3 -u -B")<>1 or
     PositionSublist(D972POFullCommand,"crosscheck/")<>fail or
     PositionSublist(D972POFullCommand,"checker.py")<>fail then
    Error("R07 producer-only driver: full command is not producer-only");
  fi;
  Exec(D972POFullCommand);;
  if D972PORead(D972POOK,"full sentinel")<>
       "D972_R07_760_L3_TARGET6_PRODUCER_ONLY_V1_EXIT_ZERO" then
    Error("R07 producer-only driver: producer process");
  fi;
  D972PORaw:=D972PORead(D972POLog,"producer log");;
  D972POCleanLog(D972PORaw,"producer");;
  if D972POCount(D972PORaw,
       "R07_760_L3_TARGET6_V1_PRODUCER_PASS")<>1 then
    Error("R07 producer-only driver: producer marker count");
  fi;
  D972POReceiptRaw:=D972PORead(D972POArtifact,"producer receipt");;
  D972POReceiptSHA:=HexSHA256(D972POReceiptRaw);;
  if D972POCount(D972PORaw,
       Concatenation(" sha256=",D972POReceiptSHA))<>1 or
     D972POCount(D972PORaw,
       Concatenation(" bytes=",String(Length(D972POReceiptRaw))))<>1 then
    Error("R07 producer-only driver: receipt/log binding");
  fi;
  if D972POCount(D972POReceiptRaw,"\"mode\":\"full\"")<>1 or
     D972POCount(D972POReceiptRaw,
       "\"claims\":{\"actual_A18_occurrence\":false,\"all_bases_obstruction\":false,\"compatible_cofinal_lift\":false,\"ihara_witness\":false,\"normalized_Brunnian_class\":false}")<>1 then
    Error("R07 producer-only driver: receipt mode/global claims");
  fi;
  D972POTerminalCount:=0;; D972POTerminal:=fail;;
  for D972POToken in ["R07_760_L3_TARGET6_NONMEMBER",
      "R07_760_L3_TARGET6_MEMBER_INCONCLUSIVE",
      "R07_760_L3_TARGET6_UNKNOWN_RESOURCE",
      "R07_760_L3_TARGET6_INPUT_STOP"] do
    D972POLogCount:=D972POCount(D972PORaw,
      Concatenation("terminal=",D972POToken));;
    D972POReceiptCount:=D972POCount(D972POReceiptRaw,
      Concatenation("\"terminal_token\":\"",D972POToken,"\""));;
    if D972POLogCount=1 and D972POReceiptCount=1 then
      D972POTerminalCount:=D972POTerminalCount+1;;
      D972POTerminal:=D972POToken;;
    elif D972POLogCount<>0 or D972POReceiptCount<>0 then
      Error("R07 producer-only driver: log/receipt terminal mismatch");
    fi;
  od;
  if D972POTerminalCount<>1 or
     D972POCount(D972POReceiptRaw,
       Concatenation("\"status\":\"",D972POTerminal,"\""))<>1 or
     D972POCount(D972POReceiptRaw,
       Concatenation("\"state\":\"",D972POTerminal,"\""))<>1 then
    Error("R07 producer-only driver: exclusive terminal envelope");
  fi;
  if D972POTerminal in ["R07_760_L3_TARGET6_UNKNOWN_RESOURCE",
                        "R07_760_L3_TARGET6_INPUT_STOP"] then
    if D972POCount(D972POReceiptRaw,
         "\"mathematical_membership_claimed\":false")<>1 or
       D972POCount(D972POReceiptRaw,
         "\"mathematical_nonmembership_claimed\":false")<>1 or
       D972POCount(D972POReceiptRaw,"\"reason\":")<>1 or
       D972POCount(D972POReceiptRaw,"\"stage\":")<>1 then
      Error("R07 producer-only driver: claim-free stop envelope");
    fi;
  elif D972POTerminal="R07_760_L3_TARGET6_NONMEMBER" then
    if D972POCount(D972POReceiptRaw,
         "\"all_generated_rows_annihilated\":true")<>1 or
       D972POCount(D972POReceiptRaw,
         "\"target_pairing_nonzero\":true")<>1 then
      Error("R07 producer-only driver: candidate separator envelope");
    fi;
  fi;
  D972POTimingRaw:=D972PORead(D972POTiming,"timing ledger");;
  if D972POCount(D972POTimingRaw,"producer_cap_seconds=10200")<>1 or
     D972POCount(D972POTimingRaw,"outer_seconds=10800")<>1 or
     D972POCount(D972POTimingRaw,"producer_processes=1")<>1 or
     D972POCount(D972POTimingRaw,"checker_processes=0")<>1 or
     D972POCount(D972POTimingRaw,"grade=CANDIDATE")<>1 then
    Error("R07 producer-only driver: timing/grade ledger");
  fi;
  D972POLogSHA:=HexSHA256(D972PORaw);;
  D972POTimingSHA:=HexSHA256(D972POTimingRaw);;
  Print("R07_760_L3_TARGET6_PRODUCER_ONLY_V1_GHA_DRIVER_PASS ",
        "mode=full terminal=",D972POTerminal,
        " grade=CANDIDATE cross_checked=false producer_processes=1 ",
        "checker_processes=0 receipt=",D972POArtifact,
        " receipt_sha256=",D972POReceiptSHA,
        " receipt_bytes=",Length(D972POReceiptRaw),
        " log=",D972POLog," log_sha256=",D972POLogSHA,
        " log_bytes=",Length(D972PORaw),
        " timing=",D972POTiming," timing_sha256=",D972POTimingSHA,
        " timing_bytes=",Length(D972POTimingRaw),"\n");;
fi;
