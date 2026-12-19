#############################################################################
## R07 task286 serial GHA driver. ASCII only.
#############################################################################
if not IsBound(D286Mode) then Error("task286 MODE required"); fi;
if D286Mode<>"SELFTEST" and D286Mode<>"PRODUCTION" then Error("task286 MODE"); fi;

D286Producer:="search/d972_r07_actual_three_exact_pb_endpoints_v1.py";;
D286Checker:="crosscheck/check_d972_r07_actual_three_exact_pb_endpoints_v1.py";;
D286Fixture:="search/certs/d972_r07_actual_three_exact_pb_endpoints_selftest_v1_20260828.json";;
D286Receipt:="ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.json";;
D286Verdict:="ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.verdict.json";;
D286PLog:="ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.producer.log";;
D286CLog:="ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.checker.log";;
D286Sh:="ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.sh";;
D286OK:="ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.ok";;

D286Pins:=[
 [D286Producer,43584,"3ca03bb64748dd3e2ee9dd11d2be82834fb580c45b23c13c0d82c62921ac3de4"],
 [D286Checker,50025,"939bb5d9c21ef2ff5fe37ac5fd998b13737a889c50de586e7620c40af26bee27"],
 [D286Fixture,1693,"1bda8d8f425a0bcc1ca3144fc85b262a3c999c4a2afce85c8f0e342f972ea889"],
 ["search/d972_r07_actual_a5_a6_fused_slice_compiler_v1.py",14840,"31d444a8346472f7534644932c5504922e96e46466e67fa633aca3d26af0cd61"],
 ["crosscheck/check_d972_r07_actual_a5_a6_fused_slice_compiler_v1.py",4980,"40512e6f0fe26235994e3ed2243c78c4f1488188bf11a6b272d64c241d6af812"],
 ["search/d972_r07_actual_a5_a6_fused_slice_compiler_gha_driver_v1.g",5809,"0ae888c434ef508e61c34d32aecda43194c5d72baf84b81cb9750399bb413c9b"],
 ["search/certs/d972_r07_actual_a5_a6_fused_slice_compiler_selftest_v1_20260828.json",6028,"71ee5538cde4a9481b8cc3ffde498e38ce9bc87b397049aff266f25e7d87bee2"],
 ["search/d972_r07_normalized_exact_common_word_cached_v3.py",193704,"f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37"],
 ["crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py",154009,"dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10"],
 ["search/d972_r07_second_frattini_affine_prefix_compiler_v1.py",37956,"7ec85fe5b359a371e7c7c6b701426c5521d2a9651f560cba0193fa9c34aa2530"],
 ["crosscheck/check_d972_r07_second_frattini_affine_prefix_compiler_v1.py",33149,"278903c62c8f742cb985f44267f5f428c12dac9c514117f91eb6ae0daea17940"],
 ["search/d972_r07_actual_two_word_endpoint_specializer_v2.py",40556,"a1532740a7343bd8166c17947f6bd95203a4abdaaafd8e0d9607d3cdf202e6fb"],
 ["crosscheck/check_d972_r07_actual_two_word_endpoint_specializer_v2.py",35463,"e49e4ee24b56e35f8c8120bad7579865e497d94f57b2af51664d562f50ffaa44"],
 ["search/d972_r07_seven_context_roof_presentation_v1.py",137169,"6b2645b80f97256a659af81e856c086cca724b36e2a22ae70335b29ffa95d44c"],
 ["crosscheck/check_d972_r07_seven_context_roof_presentation_v1.py",157253,"001277d44dbbc2acd7e03c6ecb6c6419df84996ae188cbb4be7b18f7cfb56ca1"]
];;

D286Read:=function(path)
 local value;
 value:=StringFile(path);
 if value=fail or Length(value)=0 then Error("task286 missing ",path); fi;
 return value;
end;;

D286Pin:=function(row)
 local value;
 value:=D286Read(row[1]);
 if Length(value)<>row[2] or HexSHA256(value)<>row[3] then
  Error("task286 pin drift ",row[1]);
 fi;
end;;

for D286PinRow in D286Pins do D286Pin(D286PinRow); od;
if IsExistingFile(D286Receipt) or IsExistingFile(D286Verdict) or
   IsExistingFile(D286PLog) or IsExistingFile(D286CLog) or
   IsExistingFile(D286Sh) or IsExistingFile(D286OK) then
 Error("task286 stale output");
fi;

D286S:=OutputTextFile(D286Sh,false);;
SetPrintFormattingStatus(D286S,false);;
PrintTo(D286S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D286Mode="SELFTEST" then
 PrintTo(D286S,"python3 -u -B ",D286Producer," ",D286Receipt,
   " --selftest --fixture ",D286Fixture," > ",D286PLog," 2>&1\n");
 PrintTo(D286S,"python3 -u -B ",D286Checker," ",D286Receipt,
   " --selftest --fixture ",D286Fixture," --verdict ",D286Verdict,
   " > ",D286CLog," 2>&1\n");
else
 PrintTo(D286S,"python3 -u -B ",D286Producer," ",D286Receipt,
   " > ",D286PLog," 2>&1\n");
 PrintTo(D286S,"python3 -u -B ",D286Checker," ",D286Receipt,
   " --verdict ",D286Verdict," > ",D286CLog," 2>&1\n");
fi;
PrintTo(D286S,"cat ",D286PLog,"\ncat ",D286CLog,"\n");
PrintTo(D286S,"test \"$(grep -c '^D286_PRODUCER_PASS terminal=' ",D286PLog,
  ")\" -eq 1\n");
PrintTo(D286S,"test \"$(grep -c '^D286_CHECKER_PASS terminal=' ",D286CLog,
  ")\" -eq 1\n");
PrintTo(D286S,"pline=$(grep '^D286_PRODUCER_PASS terminal=' ",D286PLog,
  ")\ncline=$(grep '^D286_CHECKER_PASS terminal=' ",D286CLog,")\n");
PrintTo(D286S,"pt=${pline#D286_PRODUCER_PASS terminal=}\nct=${cline#D286_CHECKER_PASS terminal=}\n");
PrintTo(D286S,"test \"$pt\" = \"$ct\"\n");
PrintTo(D286S,"if [[ \"$pt\" == 'R07_THREE_EXACT_PB_ENDPOINTS_ZERO' ]]; then :; ");
PrintTo(D286S,"elif [[ \"$pt\" =~ ^R07_THREE_EXACT_PB_ENDPOINTS_NONZERO\\ block=(H1|H2|P)$ ]]; then :; ");
PrintTo(D286S,"elif [[ \"$pt\" =~ ^UNKNOWN_INPUT:.+$ ]]; then :; ");
PrintTo(D286S,"elif [[ \"$pt\" =~ ^UNKNOWN_RESOURCE:phase=[^:]+:cap=[^:]+:value=[0-9]+:limit=[0-9]+$ ]]; then :; ");
PrintTo(D286S,"else exit 1; fi\n");
if D286Mode="SELFTEST" then
 PrintTo(D286S,"test \"$pt\" = 'R07_THREE_EXACT_PB_ENDPOINTS_ZERO'\n");
fi;
PrintTo(D286S,"test -s ",D286Receipt," -a -s ",D286Verdict,"\n");
PrintTo(D286S,"sentinel='R07_THREE_EXACT_PB_ENDPOINTS_V1_DRIVER_PASS'\n");
PrintTo(D286S,"printf '%s\\n' \"$sentinel\" | tee ",D286OK,"\n");
PrintTo(D286S,"test \"$(grep -Fxc \"$sentinel\" ",D286OK,")\" -eq 1\n");
CloseStream(D286S);;
Exec("bash ci/out/d972_r07_actual_three_exact_pb_endpoints_v1.sh");
if not IsExistingFile(D286OK) then Error("task286 missing completion"); fi;
