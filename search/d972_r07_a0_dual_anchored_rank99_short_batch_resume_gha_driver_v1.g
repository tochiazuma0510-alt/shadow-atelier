#############################################################################
## R07 rank99 delayed literal short-batch resume driver. ASCII only.
#############################################################################
if not IsBound(D972_R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_RUN) or
   D972_R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_RUN<>true then
 Error("task468 external run preamble required"); fi;
if not IsBound(D972_R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_INPUT) then
 D972_R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_INPUT:=
  "search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json";; fi;
D468Input:=D972_R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_INPUT;;
D468Producer:="search/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.py";;
D468Checker:="crosscheck/check_d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.py";;
D468Base:="search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json";;
D468ProducerBytes:=9597;; D468ProducerSHA:="4fd58c82e5d6b457330392f4ca2dc1504c573d20f2956b5bcc56669849a06d77";;
D468CheckerBytes:=7629;; D468CheckerSHA:="9f6e6072e55144953f27f05320f588b04de94ef1cf70fe48e204f0232b017477";;
D468BaseBytes:=173082;;
D468BaseSHA:="bc435660b299f9d72cb2ac10f9765da4ff7f3a16a75242264451c391f20bd358";;
D468Receipt:="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.json";;
D468Checkpoint:="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.checkpoint";;
D468Verdict:="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.checker.json";;
D468PLog:="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.producer.log";;
D468CLog:="ci/out/d972_r07_dual_anchored_rank99_short_batch_resume_v1.checker.log";;
D468Script:="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.sh";;
D468OK:="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.ok";;
D468Safe:=function(path)
 local tail,allowed,i;
 if not IsString(path) or Length(path)<19 or path{[1..13]}<>"search/certs/" then return false; fi;
 tail:=path{[14..Length(path)]}; allowed:="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-";
 if Position(tail,"/")<>fail or Position(tail,"..")<>fail or Length(tail)<6 then return false; fi;
 for i in [1..Length(tail)] do if Position(allowed,tail[i])=fail then return false; fi; od;
 return true;
end;;
if not D468Safe(D468Input) then Error("task468 unsafe resume input"); fi;
if IsExistingFile(D468Receipt) or IsExistingFile(D468Checkpoint) or IsExistingFile(D468Verdict) or
   IsExistingFile(D468PLog) or IsExistingFile(D468CLog) or IsExistingFile(D468Script) or IsExistingFile(D468OK) then
 Error("task468 stale output"); fi;
Exec("mkdir -p ci/out");;
D468S:=OutputTextFile(D468Script,false);; if D468S=fail then Error("task468 script open"); fi;
SetPrintFormattingStatus(D468S,false);;
PrintTo(D468S,"#!/usr/bin/env bash\nset -euo pipefail\n");;
PrintTo(D468S,"test \"$(wc -c < ",D468Producer,")\" = \"",String(D468ProducerBytes),"\"\n");;
PrintTo(D468S,"test \"$(sha256sum ",D468Producer," | awk '{print $1}')\" = \"",D468ProducerSHA,"\"\n");;
PrintTo(D468S,"test \"$(wc -c < ",D468Checker,")\" = \"",String(D468CheckerBytes),"\"\n");;
PrintTo(D468S,"test \"$(sha256sum ",D468Checker," | awk '{print $1}')\" = \"",D468CheckerSHA,"\"\n");;
PrintTo(D468S,"test \"$(wc -c < ",D468Base,")\" = \"",String(D468BaseBytes),"\"\n");;
PrintTo(D468S,"test \"$(sha256sum ",D468Base," | awk '{print $1}')\" = \"",D468BaseSHA,"\"\n");;
PrintTo(D468S,"ulimit -v 4687500\n");;
PrintTo(D468S,"timeout --foreground --kill-after=30s 14400s python3 -u -B ",D468Producer,
 " --resume ",D468Input," --output ",D468Receipt," --checkpoint ",D468Checkpoint,
 " --max-rises 64 --batch-cap 16 2>&1 | tee ",D468PLog,"\n");;
PrintTo(D468S,"test \"$(grep -Ec '^R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1 status=' ",D468PLog,")\" = 1\n");;
PrintTo(D468S,"test -s ",D468Receipt," && test -s ",D468Checkpoint,"\n");;
PrintTo(D468S,"timeout --foreground --kill-after=30s 14400s python3 -u -B ",D468Checker," ",D468Receipt," 2>&1 | tee ",D468CLog,"\n");;
PrintTo(D468S,"test \"$(grep -Ec '^R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_CHECKER status=PASS terminal=' ",D468CLog,")\" = 1\n");;
PrintTo(D468S,"printf '%s\\n' 'R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_COMPLETE' > ",D468OK,"\n");;
CloseStream(D468S);; Exec(Concatenation("bash ",D468Script));;
if not IsExistingFile(D468OK) then Error("task468 missing success marker"); fi;
Print("R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_COMPLETE\n");
