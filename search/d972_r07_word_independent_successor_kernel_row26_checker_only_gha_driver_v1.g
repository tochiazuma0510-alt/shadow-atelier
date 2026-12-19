#############################################################################
## Task469 A4 row-26 checker-only replay.  ASCII only.
## The immutable row-26 artifact is authenticated in bash; v29 is invoked once.
#############################################################################
if not IsBound(D972_R07_A4_ROW26_RESOURCE_CHECKER_ONLY_V1_MODE) then
  Error("task469 driver: CHECKER_ONLY mode required");
fi;
if D972_R07_A4_ROW26_RESOURCE_CHECKER_ONLY_V1_MODE<>"CHECKER_ONLY" then
  Error("task469 driver: only CHECKER_ONLY is permitted");
fi;

D469Run:="33506331399";;
D469Job:="99851144256";;
D469Head:="5dbc895552efdaffb13bb7b10e595430026f4c3c";;
D469ArtifactID:="9809473723";;
D469ArtifactName:="gap-run-out";;
D469Release:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9809473723_gap-run-out.a4-row26.zip";;
D469Zip:="ci/out/task469_artifact_9809473723.zip";;
D469Extract:="ci/out/task469_extract";;
D469Work:="ci/out/task469_work";;
D469Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v29.py";;
D469CheckerBytes:=8298;;
D469CheckerSHA:="8ce2c39c45ebd8403e4fcd51a098dddec31b2136a273975e9846cf4dd2151291";;
D469ZipBytes:=56410;;
D469ZipSHA:="5771806de2bfa769ef7d83364acd65d618be2a663d02a74497943c746a3360e3";;
D469ArtifactSHA:="4a82302e49ddfdd7790df0e0082d0762de3238c0b4e0de23259d97bd1a2af445";;
D469CheckerLog:="ci/out/task469_row26_checker.log";;
D469Receipt:="ci/out/task469_row26_checker_only.receipt.txt";;
D469Shell:="ci/out/task469_row26_checker_only.sh";;
D469Terminal:="R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL UNKNOWN_RESOURCE";;

D469Inputs:=[
 ["d972_r07_word_independent_successor_kernel_v40.json",9300,"7fd2ec4a308d155e73431ae19441b29a1860dedb6243d0ddfd91d24cc8faecc5"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.base.checkpoint.json",25581,"595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json",700,"910cc8afcca333dab56d9fefe35e63066eab764ac6325e3130c43a3c3d6f0114"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json.delta.00000001.json",3551,"d1f0ffdda299316ff1805f7a565ffe012fed63001bca74f0bc9e3ef2aeaf0e19"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json.delta.00000002.json",3625,"acb34c8c69863cc274df4a12c614b002101770d97292f2c0df8bb43158df8523"],
 ["d972_r07_word_independent_successor_kernel_v40.checker.checkpoint.json",8991,"b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2"]
];;

D469Read:=function(path)
 local raw;
 raw:=StringFile(path);;
 if raw=fail then Error("task469 missing output ",path); fi;
 return raw;
end;;
D469Count:=function(raw,needle)
 local at,count;
 if Length(needle)=0 then Error("task469 empty needle"); fi;
 count:=0;; at:=PositionSublist(raw,needle);;
 while at<>fail do count:=count+1;; at:=PositionSublist(raw,needle,at+1);; od;
 return count;
end;;
D469Pin:=function(path,bytes,sha)
 local raw;
 raw:=D469Read(path);;
 if Length(raw)<>bytes or HexSHA256(raw)<>sha then
  Error("task469 checker pin drift ",path);
 fi;
 return true;
end;;
D469ShellQuote:=function(path)
 if PositionSublist(path,"'")<>fail or PositionSublist(path,"\n")<>fail or
    PositionSublist(path,"\r")<>fail then Error("task469 unsafe path"); fi;
 return Concatenation("'",path,"'");
end;;
D469LiteralQuote:=function(text)
 if PositionSublist(text,"'")<>fail or PositionSublist(text,"\r")<>fail then
  Error("task469 unsafe literal");
 fi;
 return Concatenation("'",text,"'");
end;;

if not IsDirectoryPath("ci/out") then
 if CreateDir("ci/out")=fail then Error("task469 cannot create ci/out"); fi;
fi;
if not D469Pin(D469Checker,D469CheckerBytes,D469CheckerSHA) then
 Error("task469 checker authentication failed");
fi;
for D469Input in D469Inputs do
 if IsExistingFile(Concatenation("ci/out/",D469Input[1])) then
  Error("task469 stale owned input ",D469Input[1]);
 fi;
od;
for D469Owned in [D469Zip,D469CheckerLog,D469Receipt,D469Shell] do
 if IsExistingFile(D469Owned) then Error("task469 stale owned output ",D469Owned); fi;
od;
if IsDirectoryPath(D469Extract) or IsDirectoryPath(D469Work) then
 Error("task469 stale isolated root");
fi;

D469Script:=Concatenation(
 "set -euo pipefail\n",
 "command -v curl >/dev/null\n",
 "command -v unzip >/dev/null\n",
 "command -v sha256sum >/dev/null\n",
 "command -v timeout >/dev/null\n",
 "root=\"$(pwd)\"\n",
 "zip=",D469ShellQuote(D469Zip),"\n",
 "extract=",D469ShellQuote(D469Extract),"\n",
 "work=",D469ShellQuote(D469Work),"\n",
 "test ! -e \"$zip\" && test ! -e \"$extract\" && test ! -e \"$work\"\n",
 "curl --fail --location --retry 3 --silent --show-error ",D469ShellQuote(D469Release)," -o \"$zip\"\n",
 "test \"$(wc -c < \"$zip\" | tr -d '[:space:]')\" = ",String(D469ZipBytes),"\n",
 "test \"$(sha256sum \"$zip\" | cut -d' ' -f1)\" = ",D469ZipSHA,"\n",
 "mkdir \"$extract\"\n",
 "unzip -q \"$zip\" -d \"$extract\"\n",
 "mkdir -p \"$work/ci/out\"\n",
 "test \"$(find \"$extract\" -type f | wc -l | tr -d '[:space:]')\" -ge 6\n");
for D469Input in D469Inputs do
 D469Script:=Concatenation(D469Script,
  "test -f \"$extract/",D469Input[1],"\"\n",
  "test \"$(wc -c < \"$extract/",D469Input[1],"\" | tr -d '[:space:]')\" = ",String(D469Input[2]),"\n",
  "test \"$(sha256sum \"$extract/",D469Input[1],"\" | cut -d' ' -f1)\" = ",D469Input[3],"\n",
  "cp \"$extract/",D469Input[1],"\" \"$work/ci/out/",D469Input[1],"\"\n");
od;
D469Script:=Concatenation(D469Script,
 "test \"$(wc -c < ",D469ShellQuote(D469Checker)," | tr -d '[:space:]')\" = ",String(D469CheckerBytes),"\n",
 "test \"$(sha256sum ",D469ShellQuote(D469Checker)," | cut -d' ' -f1)\" = ",D469CheckerSHA,"\n",
 "cd \"$work\"\n",
 "ulimit -v 4800000\n",
 "timeout --foreground --signal=TERM --kill-after=60s 6600s python3 -u -B \"$root/",D469Checker,"\" > \"$root/",D469CheckerLog,"\" 2>&1\n",
 "test \"$(grep -Fxc ",D469ShellQuote(D469Terminal)," \"$root/",D469CheckerLog,"\" || true)\" = 1\n",
 "test \"$(grep -Fc Traceback \"$root/",D469CheckerLog,"\" || true)\" = 0\n",
 "printf '%s\\n' ",D469LiteralQuote(Concatenation(
  "schema=d972-r07-a4-row26-resource-checker-only/v1\n",
  "run=33506331399\njob=99851144256\nhead=5dbc895552efdaffb13bb7b10e595430026f4c3c\n",
  "artifact_id=9809473723\nartifact_name=gap-run-out\n",
  "artifact_digest_sha256=4a82302e49ddfdd7790df0e0082d0762de3238c0b4e0de23259d97bd1a2af445\n",
  "release=",D469Release,"\nasset_bytes=56410\nasset_sha256=5771806de2bfa769ef7d83364acd65d618be2a663d02a74497943c746a3360e3\n",
  "checker=",D469Checker,"\nchecker_bytes=8298\nchecker_sha256=8ce2c39c45ebd8403e4fcd51a098dddec31b2136a273975e9846cf4dd2151291\n",
  "terminal=UNKNOWN_RESOURCE\nrow26_head_sha256=910cc8afcca333dab56d9fefe35e63066eab764ac6325e3130c43a3c3d6f0114\n",
  "row26_delta1_sha256=d1f0ffdda299316ff1805f7a565ffe012fed63001bca74f0bc9e3ef2aeaf0e19\n",
  "row26_delta2_sha256=acb34c8c69863cc274df4a12c614b002101770d97292f2c0df8bb43158df8523\n",
  "checker_processes=1\nproducer_processes=0")," > \"$root/",D469Receipt,"\"\n",
 "test \"$(wc -c < \"$root/",D469Receipt,"\" | tr -d '[:space:]')\" -gt 0\n");;

D469Stream:=OutputTextFile(D469Shell,false);;
if D469Stream=fail then Error("task469 shell open"); fi;
SetPrintFormattingStatus(D469Stream,false);;
PrintTo(D469Stream,D469Script);;
CloseStream(D469Stream);;
Exec(Concatenation("bash ",D469Shell));;
D469ReceiptRaw:=D469Read(D469Receipt);;
if D469Count(D469ReceiptRaw,"schema=d972-r07-a4-row26-resource-checker-only/v1")<>1 or
   D469Count(D469ReceiptRaw,"run=33506331399")<>1 or
   D469Count(D469ReceiptRaw,"terminal=UNKNOWN_RESOURCE")<>1 or
   D469Count(D469ReceiptRaw,"checker_processes=1")<>1 or
   D469Count(D469ReceiptRaw,"producer_processes=0")<>1 or
   D469Count(D469ReceiptRaw,"row26_head_sha256=910cc8afcca333dab56d9fefe35e63066eab764ac6325e3130c43a3c3d6f0114")<>1 or
   D469Count(D469ReceiptRaw,"row26_delta1_sha256=d1f0ffdda299316ff1805f7a565ffe012fed63001bca74f0bc9e3ef2aeaf0e19")<>1 or
   D469Count(D469ReceiptRaw,"row26_delta2_sha256=acb34c8c69863cc274df4a12c614b002101770d97292f2c0df8bb43158df8523")<>1 then
 Error("task469 receipt binding failed");
fi;
Print("TASK469_R07_A4_ROW26_RESOURCE_CHECKER_ONLY_PASS terminal=UNKNOWN_RESOURCE process_count=1\n");
