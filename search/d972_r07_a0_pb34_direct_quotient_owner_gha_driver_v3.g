#############################################################################
## Task421 fresh v3 driver.  v2 is never dispatched or reused as a producer.
#############################################################################
D421Producer:="search/d972_r07_a0_pb34_direct_quotient_owner_v3.py";;
D421ProducerSHA:="1f7c94d3b949431c17013dd1a26fb917b8dbd109f8df75405f6e7fe7abdef9f0";;
D421Checker:="crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v3.py";;
D421CheckerSHA:="f115bda42bb725f357cf3506c8308757b32504f68b2964bf1e18a805fe45b93f";;
D421Artifact:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v3.json";;
D421Checkpoint:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v3.checkpoint";;
D421PL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v3_producer.log";;
D421CL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v3_checker.log";;
D421Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task421 missing ",p);fi;return x;end;;
D421Pin:=function(p,s)local x;x:=D421Read(p);if Length(s)<>64 or HexSHA256(x)<>s then Error("task421 SHA drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_PB34_V3_RUN) or D972_R07_A0_PB34_V3_RUN<>true then Error("task421 set D972_R07_A0_PB34_V3_RUN=true");fi;;
if D421ProducerSHA="PENDING" or D421CheckerSHA="PENDING" then Error("task421 pins pending");fi;;
D421Pin(D421Producer,D421ProducerSHA);;D421Pin(D421Checker,D421CheckerSHA);;
Exec("mkdir -p ci/out");;
D421Resume:="";;
if IsExistingFile(D421Checkpoint) then D421Resume:=" --resume ci/out/d972_r07_a0_pb34_direct_quotient_owner_v3.checkpoint";fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D421Producer," --mode PRODUCTION --seconds 9000 --rss-bytes 5700000000 --output ",D421Artifact," --checkpoint ",D421Checkpoint,D421Resume," 2>&1 | tee ",D421PL));;
if PositionSublist(D421Read(D421PL),"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V3")=fail then Error("task421 producer marker");fi;;
Exec(Concatenation("set -o pipefail; python3 -u -B ",D421Checker," ",D421Artifact," 2>&1 | tee ",D421CL));;
if PositionSublist(D421Read(D421CL),"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V3_PASS")=fail then Error("task421 checker marker");fi;;
if not IsExistingFile(D421Artifact) then Error("task421 artifact missing");fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_V3_PASS artifact_sha256=",HexSHA256(D421Read(D421Artifact)),"\n");;
