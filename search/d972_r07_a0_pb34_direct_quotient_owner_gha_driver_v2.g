#############################################################################
## Fresh same-job driver for task420; no v1 dispatch or checkpoint reuse.
#############################################################################
D420Producer:="search/d972_r07_a0_pb34_direct_quotient_owner_v2.py";;
D420ProducerSHA:="1c028c1fb2b19cf15b4818ed5fe20b6df3ea90b321f1360eab29c10c7c7e5006";;
D420Checker:="crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v2.py";;
D420CheckerSHA:="f201ad2009d58e6e86a49dc679c45a96247b6cac3807539c5d977af39e3c5909";;
D420Artifact:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.json";;
D420Checkpoint:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.checkpoint";;
D420PL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2_producer.log";;
D420CL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2_checker.log";;
D420Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task420 missing ",p);fi;return x;end;;
D420Pin:=function(p,s)local x;x:=D420Read(p);if Length(s)<>64 or HexSHA256(x)<>s then Error("task420 SHA drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_PB34_V2_RUN) or D972_R07_A0_PB34_V2_RUN<>true then Error("task420 set D972_R07_A0_PB34_V2_RUN=true");fi;;
if D420ProducerSHA="PENDING" or D420CheckerSHA="PENDING" then Error("task420 pins pending");fi;;
D420Pin(D420Producer,D420ProducerSHA);;D420Pin(D420Checker,D420CheckerSHA);;
Exec("mkdir -p ci/out && rm -f ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.json ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.checkpoint ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2_producer.log ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2_checker.log");;
Exec("set -o pipefail; python3 -u -B search/d972_r07_a0_pb34_direct_quotient_owner_v2.py --mode PRODUCTION --seconds 9000 --rss-bytes 5700000000 --output ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.json --checkpoint ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.checkpoint 2>&1 | tee ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2_producer.log");;
if PositionSublist(D420Read(D420PL),"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V2")=fail then Error("task420 producer marker");fi;;
Exec("set -o pipefail; python3 -u -B crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v2.py ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2.json 2>&1 | tee ci/out/d972_r07_a0_pb34_direct_quotient_owner_v2_checker.log");;
if PositionSublist(D420Read(D420CL),"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V2_PASS")=fail then Error("task420 checker marker");fi;;
if not IsExistingFile(D420Artifact) then Error("task420 artifact missing");fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_V2_PASS artifact_sha256=",HexSHA256(D420Read(D420Artifact)),"\n");;
