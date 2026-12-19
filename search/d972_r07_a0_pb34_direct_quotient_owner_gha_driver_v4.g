#############################################################################
## Task422 v4 driver: authenticated producer/checker and resumable checkpoint.
#############################################################################
D422Producer:="search/d972_r07_a0_pb34_direct_quotient_owner_v4.py";;
D422ProducerBytes:=16305;;
D422ProducerSHA:="4fbc8041085748a85ad784c74c5f2b27dae0078ad5d7ecbf324112ebaf2b6bb9";;
D422Checker:="crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v4.py";;
D422CheckerBytes:=7189;;
D422CheckerSHA:="52afb84d999c38d50c522eea92b5a7044bfda77d957903c20b05889f7811b026";;
D422Artifact:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v4.json";;
D422Checkpoint:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v4.checkpoint";;
D422PL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v4_producer.log";;
D422CL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v4_checker.log";;
D422Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task422 missing ",p);fi;return x;end;;
D422Pin:=function(p,n,s)local x;x:=D422Read(p);if n<>Length(x) or Length(s)<>64 or HexSHA256(x)<>s then Error("task422 byte/SHA drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_PB34_V4_RUN) or D972_R07_A0_PB34_V4_RUN<>true then Error("task422 set D972_R07_A0_PB34_V4_RUN=true");fi;;
if D422ProducerSHA="PENDING" or D422CheckerSHA="PENDING" then Error("task422 pins pending");fi;;
D422Pin(D422Producer,D422ProducerBytes,D422ProducerSHA);;D422Pin(D422Checker,D422CheckerBytes,D422CheckerSHA);;
Exec("mkdir -p ci/out");;
D422Resume:="";;
if IsExistingFile(D422Checkpoint) then D422Resume:=" --resume ci/out/d972_r07_a0_pb34_direct_quotient_owner_v4.checkpoint";fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D422Producer," --mode PRODUCTION --seconds 9000 --rss-bytes 5700000000 --output ",D422Artifact," --checkpoint ",D422Checkpoint,D422Resume," 2>&1 | tee ",D422PL));;
if PositionSublist(D422Read(D422PL),"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V4")=fail then Error("task422 producer marker");fi;;
D422A:=D422Read(D422Artifact);;
if PositionSublist(D422A,"UNKNOWN_RESOURCE")<>fail and not IsExistingFile(D422Checkpoint) then Error("task422 resource checkpoint missing");fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D422Checker," ",D422Artifact," --checkpoint ",D422Checkpoint," 2>&1 | tee ",D422CL));;
if PositionSublist(D422Read(D422CL),"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V4_PASS")=fail then Error("task422 checker marker");fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_V4_PASS artifact_sha256=",HexSHA256(D422A),"\n");;
