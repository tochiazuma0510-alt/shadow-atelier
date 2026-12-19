#############################################################################
## R07 task285 serial driver. ASCII only; static blocked handoff.
#############################################################################
if not IsBound(D285Mode) then Error("task285 MODE required"); fi;
if D285Mode<>"SELFTEST" and D285Mode<>"PRODUCTION" then Error("task285 MODE"); fi;
D285Producer:="search/d972_r07_actual_a5_a6_fused_slice_compiler_v1.py";;
D285Checker:="crosscheck/check_d972_r07_actual_a5_a6_fused_slice_compiler_v1.py";;
D285Fixture:="search/certs/d972_r07_actual_a5_a6_fused_slice_compiler_selftest_v1_20260828.json";;
D285Receipt:="ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.json";;
D285Verdict:="ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.verdict.json";;
D285PLog:="ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.producer.log";;
D285CLog:="ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.checker.log";;
D285Sh:="ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.sh";;
D285OK:="ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.ok";;
D285Pins:=[
 [D285Producer,14840,"31d444a8346472f7534644932c5504922e96e46466e67fa633aca3d26af0cd61"],
 [D285Checker,4980,"40512e6f0fe26235994e3ed2243c78c4f1488188bf11a6b272d64c241d6af812"],
 [D285Fixture,6028,"71ee5538cde4a9481b8cc3ffde498e38ce9bc87b397049aff266f25e7d87bee2"],
 ["search/d972_r07_normalized_exact_common_word_cached_v3.py",193704,"f27b4971351832b8730fb8cce4e782e893a958dfb850203cc735c7bc3aa31f37"],
 ["crosscheck/check_d972_r07_normalized_exact_common_word_cached_v3.py",154009,"dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10"],
 ["search/d972_r07_second_frattini_affine_prefix_compiler_v1.py",37956,"7ec85fe5b359a371e7c7c6b701426c5521d2a9651f560cba0193fa9c34aa2530"],
 ["crosscheck/check_d972_r07_second_frattini_affine_prefix_compiler_v1.py",33149,"278903c62c8f742cb985f44267f5f428c12dac9c514117f91eb6ae0daea17940"],
 ["search/d972_r07_actual_two_word_endpoint_specializer_v2.py",40556,"a1532740a7343bd8166c17947f6bd95203a4abdaaafd8e0d9607d3cdf202e6fb"],
 ["crosscheck/check_d972_r07_actual_two_word_endpoint_specializer_v2.py",35463,"e49e4ee24b56e35f8c8120bad7579865e497d94f57b2af51664d562f50ffaa44"],
 ["search/d972_r07_typed_single_seed_endpoint_consumer_v2.py",47135,"755ba97e55266bcdb51796cc1a89a562efa782db48475d0e3479e82e325cde8e"],
 ["crosscheck/check_d972_r07_typed_single_seed_endpoint_consumer_v2.py",34200,"028e615bd71276c22cea2180b8ff59e53d8e9ee745c84a1912c862f217f2bb95"],
 ["search/d972_r07_word_independent_successor_kernel_v1.py",89162,"fe5dcf38b774b15c1a2907e70f8e6f90beca90b887aef1e0ea661f486817b862"],
 ["crosscheck/check_d972_r07_word_independent_successor_kernel_v1.py",55388,"157c61927884eeb3d7a01d1f6e8df6755e52dc708353fdb38eb7ad57239333d2"],
 ["search/d972_r07_seven_context_roof_presentation_v1.py",137169,"6b2645b80f97256a659af81e856c086cca724b36e2a22ae70335b29ffa95d44c"],
 ["crosscheck/check_d972_r07_seven_context_roof_presentation_v1.py",157253,"001277d44dbbc2acd7e03c6ecb6c6419df84996ae188cbb4be7b18f7cfb56ca1"]
];;
D285Read:=function(path) local x; x:=StringFile(path); if x=fail or Length(x)=0 then Error("task285 missing ",path); fi; return x; end;;
D285Pin:=function(row) local x; x:=D285Read(row[1]); if Length(x)<>row[2] or HexSHA256(x)<>row[3] then Error("task285 pin drift ",row[1]); fi; end;;
for D285PinRow in D285Pins do D285Pin(D285PinRow); od;
if IsExistingFile(D285Receipt) or IsExistingFile(D285Verdict) or IsExistingFile(D285PLog) or IsExistingFile(D285CLog) or IsExistingFile(D285Sh) or IsExistingFile(D285OK) then Error("task285 stale output"); fi;
D285S:=OutputTextFile(D285Sh,false);; SetPrintFormattingStatus(D285S,false);;
PrintTo(D285S,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D285Mode="SELFTEST" then
  PrintTo(D285S,"if ! python3 -u -B ",D285Producer," --mode SELFTEST --fixture ",D285Fixture," --output ",D285Receipt," > ",D285PLog," 2>&1; then cat ",D285PLog,"; exit 1; fi\ncat ",D285PLog,"\n");
  PrintTo(D285S,"grep -Fxc 'R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_PRODUCER_SELFTEST_PASS' ",D285PLog," >/dev/null || { cat ",D285PLog,"; exit 1; }\n");
  PrintTo(D285S,"if ! python3 -u -B ",D285Checker," --mode SELFTEST --fixture ",D285Fixture," --receipt ",D285Receipt," --output ",D285Verdict," > ",D285CLog," 2>&1; then cat ",D285CLog,"; exit 1; fi\ncat ",D285CLog,"\n");
else
  PrintTo(D285S,"if ! python3 -u -B ",D285Producer," --mode PRODUCTION --manifest ci/in/d972_r07_actual_a5_a6_fused_slice_compiler_v1.manifest.json --output ",D285Receipt," > ",D285PLog," 2>&1; then cat ",D285PLog,"; exit 1; fi\ncat ",D285PLog,"\n");
  PrintTo(D285S,"if ! python3 -u -B ",D285Checker," --mode PRODUCTION --receipt ",D285Receipt," --output ",D285Verdict," > ",D285CLog," 2>&1; then cat ",D285CLog,"; exit 1; fi\ncat ",D285CLog,"\n");
fi;
if D285Mode="SELFTEST" then
  PrintTo(D285S,"grep -Fxc 'R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_CHECKER_SELFTEST_PASS mutation_attempted=19 mutation_rejected=19' ",D285CLog," >/dev/null || { cat ",D285CLog,"; exit 1; }\n");
else
  PrintTo(D285S,"grep -Fxc 'R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_PRODUCER_TERMINAL STATIC_BLOCKED' ",D285PLog," >/dev/null || { cat ",D285PLog,"; exit 1; }\n");
  PrintTo(D285S,"grep -Fxc 'R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_CHECKER_PASS terminal=STATIC_BLOCKED' ",D285CLog," >/dev/null || { cat ",D285CLog,"; exit 1; }\n");
fi;
PrintTo(D285S,"test -s ",D285Receipt," -a -s ",D285Verdict,"\n");
PrintTo(D285S,"printf 'R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_OK\\n' > ",D285OK,"\ntest -s ",D285OK,"\n"); CloseStream(D285S);;
Exec("bash ci/out/d972_r07_actual_a5_a6_fused_slice_compiler_v1.sh");
if not IsExistingFile(D285OK) then Error("task285 missing completion"); fi;
Print("R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_DRIVER_PASS\\n");
