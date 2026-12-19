#############################################################################
## Task851 A4 direct production repair v10. ASCII only; generator, no execute.
#############################################################################
P:="search/d972_r07_word_independent_successor_kernel_v35.py";; PB:=105735;; PS:="707d0c0f092c78762f29cb385ae51734de6796361f5cfa8222ff7fe09de11ce4";;
C:="crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py";; CB:=175026;; CS:="c96e39a9804a4cf7ae6ed69b1465be8e2f739452c7b53d67e82ab03395ec4d87";;
O:=[
 ["search/d972_r07_word_independent_successor_kernel_v31.py",79623,"906c3a8e8eb799ee8404e0ee635eedb7ef5f32edcf40f20af43d2a59a02a6bba"],
 ["crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py",105891,"e2f3f2a448c06ba7c734e23688b73a746281ed5b830741397c51c3fa40e9162e"],
 ["search/d972_r07_word_independent_successor_kernel_v30.py",126082,"e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d"],
 ["crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py",123232,"32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f"],
 ["search/d972_r07_word_independent_successor_kernel_v28.py",88560,"60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb"],
 ["crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py",39762,"7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb"],
 ["search/d972_r07_word_independent_successor_kernel_v26.py",83978,"63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3"],
 ["search/d972_r07_word_independent_successor_kernel_v25.py",27075,"8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f"],
 ["crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py",10246,"c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7"],
 ["search/d972_r07_word_independent_successor_kernel_v35.py",105735,"707d0c0f092c78762f29cb385ae51734de6796361f5cfa8222ff7fe09de11ce4"],
 ["crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py",175026,"c96e39a9804a4cf7ae6ed69b1465be8e2f739452c7b53d67e82ab03395ec4d87"],
 ["sol/proof_r07_boundary_quotient_bordered_echelon_v434.md",10042,"78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d"] ];;
I:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";; IB:=31017244;; IS:="82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5";;
A:="ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json";; AB:=2722;; AS:="cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4";;
U:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip";; UB:=841367330;; US:="2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7";;
S:="#!/usr/bin/env bash\nset -euo pipefail\numask 077\ncommand -v python3 >/dev/null; command -v sha256sum >/dev/null; command -v timeout >/dev/null\nroot=\"$(pwd -P)\"\n";;
S:=Concatenation(S,"test \"$(wc -c < ",P,")\" = ",String(PB),"; test \"$(sha256sum ",P," | cut -d' ' -f1)\" = ",PS,"\n");;
S:=Concatenation(S,"test \"$(wc -c < ",C,")\" = ",String(CB),"; test \"$(sha256sum ",C," | cut -d' ' -f1)\" = ",CS,"\n");;
for x in O do S:=Concatenation(S,"test \"$(wc -c < ",x[1],")\" = ",String(x[2]),"; test \"$(sha256sum ",x[1]," | cut -d' ' -f1)\" = ",x[3],"\n"); od;
S:=Concatenation(S,"test -f ",I,"; test \"$(wc -c < ",I,")\" = ",String(IB),"; test \"$(sha256sum ",I," | cut -d' ' -f1)\" = ",IS,"\n");
S:=Concatenation(S,"test -f ",A,"; test \"$(wc -c < ",A,")\" = ",String(AB),"; test \"$(sha256sum ",A," | cut -d' ' -f1)\" = ",AS,"\n");
S:=Concatenation(S,"# The generated shell is inert until explicitly launched.\n# A timeout is never converted to a typed terminal.\n");
S:=Concatenation(S,"producer_status=0\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",P," --input ",I," --output ci/out/task851_v35_producer.json --checkpoint ci/out/task851_ordinary --resume ci/out/task851_ordinary --physical-root ci/out/task851_v35_physical --base-zip ci/out/task851_row27_base.zip --base-release-url ",U," --seconds 14400 --rss-bytes 8000000000 > ci/out/task851_v35_producer.log 2>&1 || producer_status=$?\ntest \"$producer_status\" = 0\ntest \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PRODUCER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ci/out/task851_v35_producer.log || true)\" = 1\n");
S:=Concatenation(S,"checker_status=0\ntimeout --foreground --signal=TERM --kill-after=60s 15000s python3 -u -B ",C," --input ",I," --producer ci/out/task851_v35_producer.json --output ci/out/task851_v45_checker.json --checkpoint ci/out/task851_v45_checker.checkpoint.json --base-zip ci/out/task851_row27_base.zip --seconds 14400 --rss-bytes 8000000000 > ci/out/task851_v45_checker.log 2>&1 || checker_status=$?\ntest \"$checker_status\" = 0\ntest \"$(grep -Ec '^R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL (R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_PASS|UNKNOWN_RESOURCE)$' ci/out/task851_v45_checker.log || true)\" = 1\n");
S:=Concatenation(S,"python3 - ci/out/task851_v35_producer.json ci/out/task851_v45_checker.json <<'PY'\nimport json,sys\np=json.load(open(sys.argv[1])); c=json.load(open(sys.argv[2]))\nassert p.get('status') in ('COMPLETE','UNKNOWN_RESOURCE') and c.get('status') in ('COMPLETE','UNKNOWN_RESOURCE')\nif p['status']=='UNKNOWN_RESOURCE': assert c['status']=='UNKNOWN_RESOURCE' and not c.get('complete',False)\nelse: assert p['status']==c['status']=='COMPLETE' and p.get('complete') is True and c.get('complete') is True\nPY\n");
D:="../task851_v57.sh";;
Out:=OutputTextFile(D,false);; if Out=fail then Error("task851 driver open"); fi; SetPrintFormattingStatus(Out,false); PrintTo(Out,S); CloseStream(Out); Print("A4_DIRECT_PRODUCTION_REPAIR_V10_DRIVER_CANDIDATE_WRITTEN ",D,"\n");
