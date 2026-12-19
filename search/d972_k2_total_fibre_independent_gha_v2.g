#############################################################################
## K2 independent checker v2 CI broker. ASCII only.
#############################################################################
src := "crosscheck/check_d972_k2_total_fibre_independent_v2.py";;
out := "ci/out/d972_k2_total_fibre_independent_v2_20260825.json";;
baseout := "ci/out/d972_k2_total_fibre_independent_v2_base.json";;
sl := "ci/out/d972_k2_total_fibre_independent_v2_selftest.log";;
fl := "ci/out/d972_k2_total_fibre_independent_v2_full.log";;

NeedPin := function(path,n,h)
  local b,g;
  b := StringFile(path);;
  if b = fail then Error("D972_K2_INDEPENDENT_V2_STOP missing ",path); fi;
  g := HexSHA256(b);;
  if Length(b) <> n or g <> h then
    Error("D972_K2_INDEPENDENT_V2_STOP pin ",path," bytes=",Length(b)," sha=",g);
  fi;
end;;
Absent := function(path)
  if StringFile(path) <> fail then Error("D972_K2_INDEPENDENT_V2_STOP preexisting ",path); fi;
end;;
Count := function(raw,needle)
  local i,c;
  c:=0;;
  for i in [1..Length(raw)-Length(needle)+1] do
    if raw{[i..i+Length(needle)-1]}=needle then c:=c+1; fi;
  od;
  return c;
end;;
ShowLog := function(path,phase)
  local r;
  r:=StringFile(path);;
  Print("D972_K2_INDEPENDENT_V2_FAILURE_LOG_BEGIN phase=",phase,"\n");
  if r=fail then Print("<missing log>\n"); else Print(r); fi;
  Print("D972_K2_INDEPENDENT_V2_FAILURE_LOG_END phase=",phase,"\n");
end;;
if GAPInfo.Version <> "4.16.0" then Error("D972_K2_INDEPENDENT_V2_STOP GAP version"); fi;
Exec("mkdir -p ci/out");;

NeedPin(src,8543,"18a46193f06cd8f4f96562e2ae809006ff745024570f199978c66e36cabcd6b3");;
NeedPin("crosscheck/check_d972_k2_total_fibre_independent_v1.py",18686,"f75f981a98449a6d27546a7da367fde4bd88105ef167467b02ad5dbfd8fa22b7");;
NeedPin("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json",249817,"1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9");;
NeedPin("crosscheck/d972_idx3_arithmetic_crosscheck_report_v2_20260823.md",1752,"223b5e769816d2ded1c683b0952791aacf114411c34b31b10cd04b9ab3b3f30e");;
NeedPin("search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json",10559,"94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d");;
NeedPin("search/certs/d972_b4_word_key_artifact_v1_20260816.json",176474,"564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9");;
NeedPin("search/certs/nf972_sourcemap_a_tuples_v2_20260804.json",43751,"cfa1f3a917e2cd9d21ceaa7f77539633ccb22e8585da8b3248609008d0391801");;
NeedPin("search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json",46928,"1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656");;
NeedPin("ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json",62680,"48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9");;
NeedPin("certificates/K36.v1.json",727834,"feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719");;
NeedPin("crosscheck/verdicts/K36.v1.verdict.json",71093,"4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b");;
NeedPin("certificates/K9.v1.json",173224,"ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e");;
NeedPin("crosscheck/verdicts/K9.v1.verdict.json",20991,"9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9");;
NeedPin("certificates/S4.v2.json",287984,"c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d");;
NeedPin("crosscheck/verdicts/S4.psl.verdict.json",470,"8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28");;
Absent(out);; Absent(baseout);; Absent(sl);; Absent(fl);;
Exec(Concatenation("python3 -u -B '",src,"' --selftest > '",sl,"' 2>&1"));;
if StringFile(sl)=fail or Count(StringFile(sl),"D972_K2_INDEPENDENT_V2_SELFTEST_PASS")<>1 then ShowLog(sl,"selftest"); Error("D972_K2_INDEPENDENT_V2_STOP selftest"); fi;
Exec(Concatenation("python3 -u -B '",src,"' --execute --output '",out,"' > '",fl,"' 2>&1"));;
if StringFile(fl)=fail or Count(StringFile(fl),"D972_K2_TOTAL_FIBRE_INDEPENDENT_V2_FINAL")<>1 then ShowLog(fl,"full"); Error("D972_K2_INDEPENDENT_V2_STOP full"); fi;
if StringFile(out)=fail then ShowLog(fl,"result"); Error("D972_K2_INDEPENDENT_V2_STOP result missing"); fi;
raw:=StringFile(out);;
if Count(raw,"\"schema\":\"d972-k2-total-fibre-independent/v2\"")<>1 or
   Count(raw,"\"status\":\"CANDIDATE_INDEPENDENT_CHECKER\"")<>1 or
   Count(raw,"\"raw_count\":46656")<>1 or
   PositionSublist(raw,"\"complete\":true")=fail or
   PositionSublist(raw,"\"arithmetic_selection\":\"BLOCKED_UNKNOWN\"")=fail then
  ShowLog(fl,"json-gate"); Error("D972_K2_INDEPENDENT_V2_STOP JSON coverage/status gate");
fi;
Print("D972_K2_TOTAL_FIBRE_INDEPENDENT_GHA_V2_FINAL result=",out,"\n");
QUIT;
