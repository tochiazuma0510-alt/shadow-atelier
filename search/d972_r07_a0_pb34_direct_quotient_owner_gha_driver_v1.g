#############################################################################
## Thin GHA driver for the fresh PB3/PB4 physical-quotient A0 owner.
#############################################################################
D419Producer := "search/d972_r07_a0_pb34_direct_quotient_owner_v1.py";;
D419ProducerSHA := "1907cb7f7468966d7540de0c8f387bc1b7dd63a389b0e1232c65b78cfa01de6d";;
D419Checker := "crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v1.py";;
D419CheckerSHA := "d16d002444757b67ebc6ce17ffe8cd94014ab101a82d6ac745ff5dfd8216f21d";;
D419Artifact := "ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.json";;
D419Checkpoint := "ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.checkpoint";;
D419ProducerLog := "ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1_producer.log";;
D419CheckerLog := "ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1_checker.log";;

D419Read := function(path)
  local raw;
  raw:=StringFile(path);;
  if raw=fail or Length(raw)=0 then Error("task419 driver: missing ",path); fi;
  return raw;
end;;
D419Require := function(path,expected)
  local raw;
  raw:=D419Read(path);;
  if Length(expected)<>64 or HexSHA256(raw)<>expected then
    Error("task419 driver: SHA pin drift ",path);
  fi;
end;;

if not IsBound(D972_R07_A0_PB34_RUN) or D972_R07_A0_PB34_RUN<>true then
  Error("task419 driver: set D972_R07_A0_PB34_RUN=true");
fi;;
D419Require(D419Producer,D419ProducerSHA);;
D419Require(D419Checker,D419CheckerSHA);;
Exec("mkdir -p ci/out && rm -f ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.json ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.checkpoint ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1_producer.log ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1_checker.log");;
Exec("set -o pipefail; python3 -u -B search/d972_r07_a0_pb34_direct_quotient_owner_v1.py --mode PRODUCTION --seconds 9000 --rss-bytes 5700000000 --output ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.json --checkpoint ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.checkpoint 2>&1 | tee ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1_producer.log");;
D419ProducerRaw:=D419Read(D419ProducerLog);;
if PositionSublist(D419ProducerRaw,"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V1")=fail then
  Error("task419 driver: producer terminal missing"); fi;;
Exec("set -o pipefail; python3 -u -B crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v1.py ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1.json 2>&1 | tee ci/out/d972_r07_a0_pb34_direct_quotient_owner_v1_checker.log");;
D419CheckerRaw:=D419Read(D419CheckerLog);;
if PositionSublist(D419CheckerRaw,"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_PASS")=fail then
  Error("task419 driver: independent checker failed"); fi;;
if not IsExistingFile(D419Artifact) then Error("task419 driver: artifact missing"); fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_PASS artifact_sha256=",HexSHA256(D419Read(D419Artifact)),"\n");;
