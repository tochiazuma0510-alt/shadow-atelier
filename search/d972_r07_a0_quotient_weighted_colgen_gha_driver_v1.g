#############################################################################
## R07 A0 quotient-weighted compact column generation v1.
## The preamble is supplied by the workflow; this file never self-enables it.
#############################################################################
D434Producer:="search/d972_r07_a0_quotient_weighted_colgen_v1.py";;
D434Checker:="crosscheck/check_d972_r07_a0_quotient_weighted_colgen_v1.py";;
D434Artifact:="ci/out/d972_r07_a0_quotient_weighted_colgen_v1.json";;
D434Checkpoint:="ci/out/d972_r07_a0_quotient_weighted_colgen_v1_output.checkpoint";;
D434ProducerBytes:=22162;; D434ProducerSHA:="1060052a5c286ea0f2fc3d125af20148c9b410842c9817ab955396962b9351dc";;
D434CheckerBytes:=6520;; D434CheckerSHA:="9619eac0d23096ed20fd7c73dcefe2ddf1ceb8f7b9a098f9f19be9f1ae471b57";;
D434Log:="ci/out/d972_r07_a0_quotient_weighted_colgen_v1_producer.log";;
D434CheckerLog:="ci/out/d972_r07_a0_quotient_weighted_colgen_v1_checker.log";;
D434Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task434 missing ",p);fi;return x;end;;
D434Pin:=function(p,n,s)local x;x:=D434Read(p);if s="PENDING" or n=0 then Error("task434 pins pending");fi;if Length(x)<>n or Length(s)<>64 or HexSHA256(x)<>s then Error("task434 pin drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_RUN) or D972_R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_RUN<>true then Error("task434 external preamble required");fi;;
if D434ProducerBytes=0 or D434CheckerBytes=0 then Error("task434 pins not installed");fi;;
D434Pin(D434Producer,D434ProducerBytes,D434ProducerSHA);;D434Pin(D434Checker,D434CheckerBytes,D434CheckerSHA);;
Exec("mkdir -p ci/out");;
if IsExistingFile(D434Artifact) or IsExistingFile(D434Checkpoint) then Error("task434 output path is not fresh");fi;;
Exec(Concatenation("python3 -u -B ",D434Producer," --mode PRODUCTION --seconds 9000 --rss-bytes 4800000000 --output ",D434Artifact," --checkpoint ",D434Checkpoint," 2>&1 | tee ",D434Log));;
if not IsExistingFile(D434Artifact) then Error("task434 producer artifact missing");fi;;
if PositionSublist(D434Read(D434Log),"R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1")=fail then Error("task434 producer marker");fi;;
Exec(Concatenation("python3 -u -B ",D434Checker," ",D434Artifact," --input-checkpoint ",D434Checkpoint," 2>&1 | tee ",D434CheckerLog));;
if PositionSublist(D434Read(D434CheckerLog),"R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_CHECKER_PASS")=fail then Error("task434 checker marker");fi;;
Print("R07_A0_QUOTIENT_WEIGHTED_COLGEN_V1_DRIVER_PASS\n");;
