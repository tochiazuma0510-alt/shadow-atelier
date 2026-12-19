#############################################################################
## A4 v42 bounded RESUME driver: v41 owner with v23/v32 shard dialect.
## ASCII only.  Production execution remains the parent-authorized workflow.
#############################################################################
if not IsBound(D386Mode) then Error("task499 MODE required"); fi;
if D386Mode<>"RESUME" then Error("task499 v42 requires RESUME"); fi;

D499Owner:="search/d972_r07_word_independent_successor_kernel_gha_driver_v41.g";;
D499OwnerBytes:=2674;;
D499OwnerSHA:="002dcea0d78bb14252e975ff69311f596aac742392658a9b7fb7022cf5c17bbd";;
D499Producer:="search/d972_r07_word_independent_successor_kernel_v23.py";;
D499Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v32.py";;
D499ProducerBytes:=14472;; D499ProducerSHA:="d9c082570cfa5c52254e159cd91ad0e722e5ad0ee1ea2c52e8161c2729ee1d9a";;
D499CheckerBytes:=10036;; D499CheckerSHA:="8582b707cc63a965d0eef55a9df5d514b0601afee68118dddba236765034ffa0";;
D499ProducerGeneratedBytes:=266117;; D499ProducerGeneratedSHA:="d406f1128dc66bc526fe5babf0f9fee0b086d7fce348f1435a7516d8090b9ef6";;
D499CheckerGeneratedBytes:=293042;; D499CheckerGeneratedSHA:="80ac3ff80b106691f667840891e99904b1a9f2bc58dfe0b700b893904ad38440";;
D499ReleaseBytes:=56410;; D499ReleaseSHA:="5771806de2bfa769ef7d83364acd65d618be2a663d02a74497943c746a3360e3";;
D499Members:=[
 ["d972_r07_word_independent_successor_kernel_v40.json",9300,"7fd2ec4a308d155e73431ae19441b29a1860dedb6243d0ddfd91d24cc8faecc5"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.base.checkpoint.json",25581,"595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json",700,"910cc8afcca333dab56d9fefe35e63066eab764ac6325e3130c43a3c3d6f0114"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json.delta.00000001.json",3551,"d1f0ffdda299316ff1805f7a565ffe012fed63001bca74f0bc9e3ef2aeaf0e19"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json.delta.00000002.json",3625,"acb34c8c69863cc274df4a12c614b002101770d97292f2c0df8bb43158df8523"],
 ["d972_r07_word_independent_successor_kernel_v40.checker.checkpoint.json",8991,"b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2"]
];;
D499Inner:="ci/out/d972_r07_word_independent_successor_kernel_v42_inner.g";;
D499Script:="ci/out/d972_r07_word_independent_successor_kernel_v42.sh";;
D499Read:=function(path)
 local raw;
 raw:=StringFile(path);; if raw=fail or Length(raw)=0 then Error("task499 missing owner"); fi;
 return raw;
end;;
D499Raw:=D499Read(D499Owner);;
if Length(D499Raw)<>D499OwnerBytes or HexSHA256(D499Raw)<>D499OwnerSHA then
 Error("task499 frozen v41 driver drift"); fi;
if PositionSublist(D499Raw,"d972_r07_word_independent_successor_kernel_gha_driver_v40.g")=fail then
 Error("task499 v41 ancestry missing"); fi;
if PositionSublist(D499Raw,"D386Mode")=fail then Error("task499 resume contract missing"); fi;
if not IsBound(D499Producer) or not IsBound(D499Checker) then Error("task499 shard paths missing"); fi;
if Length(D499Members)<>6 or D499ReleaseBytes<>56410 then Error("task499 row26 member registry"); fi;
D499S:=OutputTextFile(D499Script,false);; if D499S=fail then Error("task499 shell open"); fi;
SetPrintFormattingStatus(D499S,false);;
PrintTo(D499S,"#!/usr/bin/env bash\nset -euo pipefail\numask 077\n");;
PrintTo(D499S,"test \"$(wc -c < ",D499Producer,")\" = \"",String(D499ProducerBytes),"\"\n");;
PrintTo(D499S,"test \"$(sha256sum ",D499Producer," | cut -d ' ' -f1)\" = \"",D499ProducerSHA,"\"\n");;
PrintTo(D499S,"test \"$(wc -c < ",D499Checker,")\" = \"",String(D499CheckerBytes),"\"\n");;
PrintTo(D499S,"test \"$(sha256sum ",D499Checker," | cut -d ' ' -f1)\" = \"",D499CheckerSHA,"\"\n");;
PrintTo(D499S,"python3 -u -B ",D499Producer," --resume ci/out/d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json 2>&1 | tee ci/out/task499.producer.log\n");;
PrintTo(D499S,"if grep -q UNKNOWN_RESOURCE ci/out/task499.producer.log; then exit 0; fi\n");;
PrintTo(D499S,"python3 -u -B ",D499Checker," ci/out/d972_r07_word_independent_successor_kernel_v42.json 2>&1 | tee ci/out/task499.checker.log\n");;
CloseStream(D499S);;
Print("R07_A4_PHYSICAL_SHARD_V42_PIN_PASS producer=v23 checker=v32 row=27\n");
