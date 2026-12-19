#############################################################################
## Task423 v5 bounded quotient discovery driver.
#############################################################################
D423Producer:="search/d972_r07_a0_pb34_direct_quotient_owner_v5.py";;
D423ProducerBytes:=13350;; D423ProducerSHA:="08219283b8f65c34e81091c6078e4f6c1dff38352b9936c1e84252640e2a9b81";;
D423Checker:="crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v5.py";;
D423CheckerBytes:=6788;; D423CheckerSHA:="264be8d9f18da47a1c155cc8a07e8e70a7bf9bec3b1d347a26636caa006b7271";;
D423Artifact:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5.json";;
D423InputCheckpoint:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5_input.checkpoint";;
D423Checkpoint:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5.checkpoint";;
D423PL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5_producer.log";;
D423CL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5_checker.log";;
D423Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task423 missing ",p);fi;return x;end;;
D423Pin:=function(p,n,s)local x;x:=D423Read(p);if n<>Length(x) or Length(s)<>64 or HexSHA256(x)<>s then Error("task423 byte/SHA drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_PB34_V5_RUN) or D972_R07_A0_PB34_V5_RUN<>true then Error("task423 set D972_R07_A0_PB34_V5_RUN=true");fi;;
if D423ProducerSHA="PENDING" or D423CheckerSHA="PENDING" then Error("task423 pins pending");fi;;
D423Pin(D423Producer,D423ProducerBytes,D423ProducerSHA);;D423Pin(D423Checker,D423CheckerBytes,D423CheckerSHA);;
Exec("mkdir -p ci/out");; D423Resume:="";;
if IsExistingFile(D423Checkpoint) then D423Resume:=" --resume ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5.checkpoint";
elif IsExistingFile(D423InputCheckpoint) then D423Resume:=" --resume ci/out/d972_r07_a0_pb34_direct_quotient_owner_v5_input.checkpoint";fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D423Producer," --mode PRODUCTION --seconds 9000 --rss-bytes 4800000000 --output ",D423Artifact," --checkpoint ",D423Checkpoint,D423Resume," 2>&1 | tee ",D423PL));;
if PositionSublist(D423Read(D423PL),"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V5")=fail then Error("task423 producer marker");fi;;
D423A:=D423Read(D423Artifact);;
if PositionSublist(D423A,"UNKNOWN_RESOURCE")<>fail and not IsExistingFile(D423Checkpoint) then Error("task423 checkpoint missing");fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D423Checker," ",D423Artifact," --checkpoint ",D423Checkpoint," 2>&1 | tee ",D423CL));;
if PositionSublist(D423Read(D423CL),"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V5_PASS")=fail then Error("task423 checker marker");fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_V5_PASS artifact_sha256=",HexSHA256(D423A),"\n");;
