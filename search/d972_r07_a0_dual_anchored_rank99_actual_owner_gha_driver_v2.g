#############################################################################
## R07 rank99 actual-owner v2 driver. ASCII only.
#############################################################################
if not IsBound(D972_R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_RUN) or
   D972_R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_RUN<>true then
 Error("task472 external run preamble required"); fi;
if not IsBound(D972_R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_INPUT) then
 D972_R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_INPUT:=
  "search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json";; fi;
D472Input:=D972_R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_INPUT;;
D472Producer:="search/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.py";;
D472Checker:="crosscheck/check_d972_r07_a0_dual_anchored_rank99_actual_owner_v2.py";;
D472Base:="search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json";;
D472Paper:="sol/proof_r07_rank99_actual_owner_transform_v424.md";;
D472ProducerBytes:=64344;; D472ProducerSHA:="24eededdb4f8d2718c9dc33eb090b1f2c8cbf6dfdf5c40c32e140cb61eae07f9";;
D472CheckerBytes:=47201;; D472CheckerSHA:="542a4d6cda7503d27e5247742cc3f44418cf3449235eb5073e61600f369d5418";;
D472BaseBytes:=173082;;
D472BaseSHA:="bc435660b299f9d72cb2ac10f9765da4ff7f3a16a75242264451c391f20bd358";;
D472PaperBytes:=7009;;
D472PaperSHA:="f2e2103f214e6d7c15f5d1c2bc84cd100cd37a69634c381793a42a20e8bad2d9";;
D472Receipt:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.json";;
D472Checkpoint:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.checkpoint";;
D472Verdict:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.checker.json";;
D472PLog:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.producer.log";;
D472CLog:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.checker.log";;
D472Script:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.sh";;
D472OK:="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.ok";;
D472Safe:=function(path)
 local tail,allowed,i;
 if not IsString(path) or Length(path)<19 or path{[1..13]}<>"search/certs/" then return false; fi;
 if PositionSublist(path,"..")<>fail then return false; fi;
 tail:=path{[14..Length(path)]};
 if Length(tail)<6 or tail{[Length(tail)-4..Length(tail)]}<>".json" then return false; fi;
 allowed:="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-";
 if Position(tail,"/")<>fail or Position(tail,"\\")<>fail then return false; fi;
 for i in [1..Length(tail)] do
  if Position(allowed,tail[i])=fail then return false; fi;
 od;
 return true;
end;;
if not D472Safe(D472Input) then Error("task472 unsafe resume input"); fi;
if IsExistingFile(D472Receipt) or IsExistingFile(D472Checkpoint) or IsExistingFile(D472Verdict) or
   IsExistingFile(D472PLog) or IsExistingFile(D472CLog) or IsExistingFile(D472Script) or IsExistingFile(D472OK) then
 Error("task472 stale output"); fi;
Exec("mkdir -p ci/out");;
D472S:=OutputTextFile(D472Script,false);; if D472S=fail then Error("task472 script open"); fi;
SetPrintFormattingStatus(D472S,false);;
PrintTo(D472S,"#!/usr/bin/env bash\nset -euo pipefail\numask 077\n");;
PrintTo(D472S,"test -f \"",D472Input,"\"\n");;
PrintTo(D472S,"test ! -L \"",D472Input,"\"\n");;
PrintTo(D472S,"test \"$(realpath -- \"",D472Input,"\")\" = \"$PWD/",D472Input,"\"\n");;
PrintTo(D472S,"test \"$(wc -c < ",D472Producer," | tr -d [:space:])\" = \"",String(D472ProducerBytes),"\"\n");;
PrintTo(D472S,"test \"$(sha256sum ",D472Producer," | cut -d \" \" -f1)\" = \"",D472ProducerSHA,"\"\n");;
PrintTo(D472S,"test \"$(wc -c < ",D472Checker," | tr -d [:space:])\" = \"",String(D472CheckerBytes),"\"\n");;
PrintTo(D472S,"test \"$(sha256sum ",D472Checker," | cut -d \" \" -f1)\" = \"",D472CheckerSHA,"\"\n");;
PrintTo(D472S,"test \"$(wc -c < ",D472Base," | tr -d [:space:])\" = \"",String(D472BaseBytes),"\"\n");;
PrintTo(D472S,"test \"$(sha256sum ",D472Base," | cut -d \" \" -f1)\" = \"",D472BaseSHA,"\"\n");;
PrintTo(D472S,"test \"$(wc -c < ",D472Paper," | tr -d [:space:])\" = \"",String(D472PaperBytes),"\"\n");;
PrintTo(D472S,"test \"$(sha256sum ",D472Paper," | cut -d \" \" -f1)\" = \"",D472PaperSHA,"\"\n");;
PrintTo(D472S,"ulimit -v 4687500\n");;
PrintTo(D472S,"timeout --foreground --kill-after=30s 14400s python3 -u -B ",D472Producer,
 " --resume ",D472Input," --output ",D472Receipt," --checkpoint ",D472Checkpoint,
 " --seconds 14340 --rss-bytes 4800000000 --max-rises 64 --batch-cap 16 2>&1 | tee ",D472PLog,"\n");;
PrintTo(D472S,"test \"$(grep -Ec '^R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2 status=' ",D472PLog,")\" = 1\n");;
PrintTo(D472S,"test -s ",D472Receipt," && test -s ",D472Checkpoint,"\n");;
PrintTo(D472S,"timeout --foreground --kill-after=30s 14400s python3 -u -B ",D472Checker,
 " ",D472Receipt," --verdict ",D472Verdict," 2>&1 | tee ",D472CLog,"\n");;
PrintTo(D472S,"test \"$(grep -Ec '^R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_CHECKER_PASS terminal=' ",D472CLog,")\" = 1\n");;
PrintTo(D472S,"test -s ",D472Verdict,"\n");;
PrintTo(D472S,"printf \"%s\\n\" \"R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_COMPLETE\" > ",D472OK,"\n");;
CloseStream(D472S);; Exec(Concatenation("bash ",D472Script));
if not IsExistingFile(D472OK) then Error("task472 missing success marker"); fi;
Print("R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2_COMPLETE\n");
