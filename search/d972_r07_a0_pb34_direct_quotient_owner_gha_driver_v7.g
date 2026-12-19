#############################################################################
## Task425 v7 one-owner driver. Input/output checkpoints are immutable and distinct.
#############################################################################
D425Producer:="search/d972_r07_a0_pb34_direct_quotient_owner_v7.py";; D425ProducerBytes:=24883;; D425ProducerSHA:="397b3bcd5a0e1e9ac16dc78b5d6674df95baf2ac7f2732c373006cb70527aa98";;
D425Checker:="crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v7.py";; D425CheckerBytes:=6958;; D425CheckerSHA:="68777ea02e653f861ba2eb2ea63ce2a66b3fd00f4af60c6c538798c8ce9f127b";;
D425Artifact:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v7.json";;
D425Input:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v7_input.checkpoint";; D425Output:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v7_output.checkpoint";;
D425PL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v7_producer.log";; D425CL:="ci/out/d972_r07_a0_pb34_direct_quotient_owner_v7_checker.log";;
D425Read:=function(p)local x;x:=StringFile(p);if x=fail or Length(x)=0 then Error("task425 missing ",p);fi;return x;end;;
D425Pin:=function(p,n,s)local x;x:=D425Read(p);if n<>Length(x) or Length(s)<>64 or HexSHA256(x)<>s then Error("task425 pin drift ",p);fi;return true;end;;
if not IsBound(D972_R07_A0_PB34_V7_RUN) or D972_R07_A0_PB34_V7_RUN<>true then Error("task425 set D972_R07_A0_PB34_V7_RUN=true");fi;;
if D425ProducerSHA="PENDING" or D425CheckerSHA="PENDING" then Error("task425 pins pending");fi;;
D425Pin(D425Producer,D425ProducerBytes,D425ProducerSHA);;D425Pin(D425Checker,D425CheckerBytes,D425CheckerSHA);;
Exec("mkdir -p ci/out");;if IsExistingFile(D425Output) then Error("task425 output checkpoint already exists; archive it and choose a fresh output path");fi;;
D425Resume:="";;D425InputArg:="";;if IsExistingFile(D425Input) then D425Resume:=Concatenation(" --resume ",D425Input);D425InputArg:=D425Input;fi;;
D425CheckInput:="";;if D425InputArg<>"" then D425CheckInput:=Concatenation(" --input-checkpoint ",D425InputArg);fi;;
Exec(Concatenation("python3 -u -B ",D425Producer," --mode PRODUCTION --seconds 9000 --rss-bytes 4800000000 --output ",D425Artifact," --checkpoint ",D425Output,D425Resume," 2>&1 | tee ",D425PL));;
if PositionSublist(D425Read(D425PL),"R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V7")=fail then Error("task425 producer marker");fi;;
D425A:=D425Read(D425Artifact);;if PositionSublist(D425A,"UNKNOWN_RESOURCE")<>fail and not IsExistingFile(D425Output) then Error("task425 output checkpoint missing");fi;;
Exec(Concatenation("python3 -u -B ",D425Checker," ",D425Artifact,D425CheckInput," --output-checkpoint ",D425Output," 2>&1 | tee ",D425CL));;
if PositionSublist(D425Read(D425CL),"R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V7_PASS")=fail then Error("task425 checker marker");fi;;
Print("R07_A0_PB34_DIRECT_QUOTIENT_GHA_DRIVER_V7_PASS artifact_sha256=",HexSHA256(D425A),"\n");;
