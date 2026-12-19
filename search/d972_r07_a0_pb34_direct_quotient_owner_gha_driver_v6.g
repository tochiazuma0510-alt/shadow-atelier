#############################################################################
## Task424 v6 GO-repair driver.  Input and output checkpoints are distinct.
#############################################################################
D424Producer:="search/d972_r07_a0_pb34_direct_quotient_owner_v6.py";; D424ProducerBytes:=20643;; D424ProducerSHA:="387b2a89ac729ed8ec14f76c4ff97d252df0a1c3152acda24b42c2ec974d2c65";;
D424Checker:="crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v6.py";; D424CheckerBytes:=6505;; D424CheckerSHA:="f10d87184e7a77329b6e68c8a61b6a5d5cf9327dd9bc487e180a0600f896ce26";;
D424Artifact:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6.json";;
D424Input:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_input.checkpoint";; D424Output:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_output.checkpoint";;
D424PL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_producer.log";; D424CL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_checker.log";;
D424Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task424 missing ",p);fi;return x;end;;
D424Pin:=function(p,n,s)local x;x:=D424Read(p);if n<>Length(x) or Length(s)<>64 or HexSHA256(x)<>s then Error("task424 pin drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_PB34_V6_RUN) or D972_R07_A0_PB34_V6_RUN<>true then Error("task424 set D972_R07_A0_PB34_V6_RUN=true");fi;;
if D424ProducerSHA="PENDING" or D424CheckerSHA="PENDING" then Error("task424 pins pending");fi;; D424Pin(D424Producer,D424ProducerBytes,D424ProducerSHA);; D424Pin(D424Checker,D424CheckerBytes,D424CheckerSHA);;
Exec("mkdir -p ci/out");; if IsExistingFile(D424Output) then Error("task424 output checkpoint already exists; archive it and choose a fresh output path");fi;; D424Resume:="";; D424InputArg:="";;
if IsExistingFile(D424Input) then D424Resume:=" --resume ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_input.checkpoint";D424InputArg:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_input.checkpoint";fi;; D424CheckInput:="";; if D424InputArg<>"" then D424CheckInput:=Concatenation(" --input-checkpoint ",D424InputArg);fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D424Producer," --mode PRODUCTION --seconds 9000 --rss-bytes 4800000000 --output ",D424Artifact," --checkpoint ",D424Output,D424Resume," 2>&1 | tee ",D424PL));;
if PositionSublist(D424Read(D424PL),"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V6")=fail then Error("task424 producer marker");fi;;
D424A:=D424Read(D424Artifact);; if PositionSublist(D424A,"UNKNOWN_RESOURCE")<>fail and not IsExistingFile(D424Output) then Error("task424 output checkpoint missing");fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D424Checker," ",D424Artifact,D424CheckInput," --output-checkpoint ci/out/d972_r07_a0_pb34_direct_quotient_owner_v6_output.checkpoint 2>&1 | tee ",D424CL));;
if PositionSublist(D424Read(D424CL),"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V6_PASS")=fail then Error("task424 checker marker");fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_V6_PASS artifact_sha256=",HexSHA256(D424A),"\n");;
