#############################################################################
## Task478 A4 row-26 resumed-resource checker-only replay.  ASCII only.
## The release is authenticated before six members enter the checker owner.
#############################################################################
if not IsBound(D972_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_ONLY_V2_MODE) then
  Error("task478 driver: CHECKER_ONLY mode required");
fi;
if D972_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_ONLY_V2_MODE<>"CHECKER_ONLY" then
  Error("task478 driver: only CHECKER_ONLY is permitted");
fi;

D478Run:="33506331399";;
D478Job:="99851144256";;
D478Head:="5dbc895552efdaffb13bb7b10e595430026f4c3c";;
D478ArtifactID:="9809473723";;
D478ArtifactName:="gap-run-out";;
D478ArtifactSHA:="4a82302e49ddfdd7790df0e0082d0762de3238c0b4e0de23259d97bd1a2af445";;
D478Release:="https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9809473723_gap-run-out.a4-row26.zip";;
D478Zip:="ci/out/task478_artifact_9809473723.zip";;
D478Extract:="ci/out/task478_artifact_9809473723_extract";;
D478Checker:="crosscheck/check_d972_r07_word_independent_successor_kernel_v30.py";;
D478CheckerBytes:=19871;;
D478CheckerSHA:="660d71f34931d138a7d4fb9a4e3e2e17f7b10d3a73a32d59b90b85c9f2419529";;
D478ZipBytes:=56410;;
D478ZipSHA:="5771806de2bfa769ef7d83364acd65d618be2a663d02a74497943c746a3360e3";;
D478InternalSeconds:=14400;;
D478TimeoutSeconds:=15000;;
D478InternalRssBytes:=8000000000;;
D478RssLimitKiB:=8500000;;
D478Log:="ci/out/d972_r07_word_independent_successor_kernel_v30.checker.log";;
D478Output:="ci/out/d972_r07_word_independent_successor_kernel_v30.verdict.json";;
D478Receipt:="ci/out/d972_r07_word_independent_successor_kernel_v30.receipt.txt";;
D478Shell:="ci/out/d972_r07_word_independent_successor_kernel_v30.driver.sh";;
D478OK:="ci/out/d972_r07_word_independent_successor_kernel_v30.driver.ok";;
D478TerminalPrefix:="R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL";;
D478Terminal:="R07_WORD_INDEPENDENT_SUCCESSOR_KERNEL_V6_CHECKER_TERMINAL UNKNOWN_RESOURCE";;

D478Inputs:=[
 ["d972_r07_word_independent_successor_kernel_v40.json",9300,"7fd2ec4a308d155e73431ae19441b29a1860dedb6243d0ddfd91d24cc8faecc5"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.base.checkpoint.json",25581,"595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json",700,"910cc8afcca333dab56d9fefe35e63066eab764ac6325e3130c43a3c3d6f0114"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json.delta.00000001.json",3551,"d1f0ffdda299316ff1805f7a565ffe012fed63001bca74f0bc9e3ef2aeaf0e19"],
 ["d972_r07_word_independent_successor_kernel_v40.producer.head.checkpoint.json.delta.00000002.json",3625,"acb34c8c69863cc274df4a12c614b002101770d97292f2c0df8bb43158df8523"],
 ["d972_r07_word_independent_successor_kernel_v40.checker.checkpoint.json",8991,"b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2"]
];;
D478Authority:=[
 "ci/in/d972_r07_seven_context_roof_presentation_v1.json",
 "ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json",
 "ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt",
 "ci/in/d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt",
 "ci/in/d972_r07_seven_context_roof_presentation_v1.checker.verdict.json"
];;

D478Read:=function(path)
 local raw;
 raw:=StringFile(path);;
 if raw=fail then Error("task478 missing output ",path); fi;
 return raw;
end;;
D478Count:=function(raw,needle)
 local at,count;
 if Length(needle)=0 then Error("task478 empty needle"); fi;
 count:=0;; at:=PositionSublist(raw,needle);;
 while at<>fail do count:=count+1;; at:=PositionSublist(raw,needle,at+1);; od;
 return count;
end;;
D478Pin:=function(path,bytes,sha)
 local raw;
 raw:=D478Read(path);;
 if Length(raw)<>bytes or HexSHA256(raw)<>sha then
  Error("task478 member pin drift ",path);
 fi;
 return true;
end;;
D478ShellQuote:=function(path)
 if PositionSublist(path,"'")<>fail or PositionSublist(path,"\n")<>fail or
    PositionSublist(path,"\r")<>fail then Error("task478 unsafe path"); fi;
 return Concatenation("'",path,"'");
end;;
D478LiteralQuote:=function(text)
 if PositionSublist(text,"'")<>fail or PositionSublist(text,"\r")<>fail or
    PositionSublist(text,"\n")<>fail then Error("task478 unsafe literal"); fi;
 return Concatenation("'",text,"'");
end;;
D478Member:=function(name)
 local path;
 if Length(name)=0 or PositionSublist(name,"/")<>fail or
    PositionSublist(name,"\\")<>fail or PositionSublist(name,"..")<>fail then
  Error("task478 unsafe archive member");
 fi;
 path:=Concatenation(D478Extract,"/",name);
 if PositionSublist(path,Concatenation(D478Extract,"/"))<>1 then
  Error("task478 escaped extract root");
 fi;
 return path;
end;;

if Length(D478Inputs)<>6 then Error("task478 six replay members"); fi;
if D478Run<>"33506331399" or D478Job<>"99851144256" or
   D478Head<>"5dbc895552efdaffb13bb7b10e595430026f4c3c" or
   D478ArtifactID<>"9809473723" or D478ArtifactName<>"gap-run-out" or
   D478ArtifactSHA<>"4a82302e49ddfdd7790df0e0082d0762de3238c0b4e0de23259d97bd1a2af445" or
   D478Release<>"https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9809473723_gap-run-out.a4-row26.zip" then
 Error("task478 immutable run/artifact binding drift");
fi;
if D478TimeoutSeconds<=D478InternalSeconds or
   D478RssLimitKiB*1024<=D478InternalRssBytes then
 Error("task478 external timeout/RSS margin drift");
fi;
if not IsDirectoryPath("ci/out") then
 if CreateDir("ci/out")=fail then Error("task478 cannot create ci/out"); fi;
fi;
for D478AuthorityPath in D478Authority do
 if not IsExistingFile(D478AuthorityPath) or IsDirectoryPath(D478AuthorityPath) then
  Error("task478 authority input missing ",D478AuthorityPath);
 fi;
od;
for D478Input in D478Inputs do
 if IsExistingFile(Concatenation("ci/out/",D478Input[1])) then
  Error("task478 stale owned replay member ",D478Input[1]);
 fi;
od;
for D478Owned in [D478Zip,D478Log,D478Output,D478Receipt,D478Shell,D478OK] do
 if IsExistingFile(D478Owned) or IsDirectoryPath(D478Owned) then
  Error("task478 stale owned output ",D478Owned);
 fi;
od;
if IsDirectoryPath(D478Extract) then Error("task478 stale extraction root"); fi;

D478Script:=Concatenation(
 "set -euo pipefail\n",
 "command -v curl >/dev/null\n",
 "command -v unzip >/dev/null\n",
 "command -v sha256sum >/dev/null\n",
 "command -v timeout >/dev/null\n",
 "root=\"$(pwd -P)\"\n",
 "test -f \"$root/",D478Checker,"\"\n",
 "test \"$(realpath -- \"$root/",D478Checker,"\")\" = \"$root/",D478Checker,"\"\n",
 "zip=",D478ShellQuote(D478Zip),"\n",
 "extract=",D478ShellQuote(D478Extract),"\n",
 "test ! -e \"$zip\" && test ! -e \"$extract\"\n",
 "curl --fail --location --retry 3 --silent --show-error ",D478ShellQuote(D478Release)," -o \"$zip\"\n",
 "test \"$(wc -c < \"$zip\" | tr -d '[:space:]')\" = ",String(D478ZipBytes),"\n",
 "test \"$(sha256sum \"$zip\" | cut -d' ' -f1)\" = ",D478ZipSHA,"\n",
 "mkdir \"$extract\"\n",
 "unzip -q \"$zip\" -d \"$extract\"\n");
for D478Input in D478Inputs do
 D478Script:=Concatenation(D478Script,
  "test \"$(unzip -Z1 \"$zip\" | grep -Fxc -- ",D478LiteralQuote(D478Input[1])," || true)\" = 1\n",
  "test -f \"$extract/",D478Input[1],"\"\n",
  "test ! -L \"$extract/",D478Input[1],"\"\n",
  "test \"$(wc -c < \"$extract/",D478Input[1],"\" | tr -d '[:space:]')\" = ",String(D478Input[2]),"\n",
  "test \"$(sha256sum \"$extract/",D478Input[1],"\" | cut -d' ' -f1)\" = ",D478Input[3],"\n",
  "cp \"$extract/",D478Input[1],"\" \"$root/ci/out/",D478Input[1],"\"\n",
  "test \"$(wc -c < \"$root/ci/out/",D478Input[1],"\" | tr -d '[:space:]')\" = ",String(D478Input[2]),"\n",
  "test \"$(sha256sum \"$root/ci/out/",D478Input[1],"\" | cut -d' ' -f1)\" = ",D478Input[3],"\n");
od;
for D478AuthorityPath in D478Authority do
 D478Script:=Concatenation(D478Script,
  "test -f \"$root/",D478AuthorityPath,"\"\n",
  "test ! -L \"$root/",D478AuthorityPath,"\"\n");
od;
D478Script:=Concatenation(D478Script,
 "test \"$(wc -c < ",D478ShellQuote(D478Checker)," | tr -d '[:space:]')\" = ",String(D478CheckerBytes),"\n",
 "test \"$(sha256sum ",D478ShellQuote(D478Checker)," | cut -d' ' -f1)\" = ",D478CheckerSHA,"\n",
 "ulimit -v ",String(D478RssLimitKiB),"\n",
 "timeout --foreground --signal=TERM --kill-after=60s ",String(D478TimeoutSeconds),"s python3 -u -B \"$root/",D478Checker,"\"",
 " --input ci/in/d972_r07_seven_context_roof_presentation_v1.json",
 " --producer ci/out/d972_r07_word_independent_successor_kernel_v40.json",
 " --output ci/out/d972_r07_word_independent_successor_kernel_v30.verdict.json",
 " --checkpoint ci/out/d972_r07_word_independent_successor_kernel_v40.checker.checkpoint.json",
 " --resume ci/out/d972_r07_word_independent_successor_kernel_v40.checker.checkpoint.json",
 " --seconds ",String(D478InternalSeconds)," --rss-bytes ",String(D478InternalRssBytes),
 " --task198-receipt ci/in/d972_r07_seven_context_roof_presentation_v1.json",
 " --task198-manifest ci/in/d972_r07_seven_context_roof_presentation_v1.acceptance_v2.json",
 " --task198-producer ci/in/d972_r07_seven_context_roof_presentation_v1.producer.attestation.txt",
 " --task198-checker ci/in/d972_r07_seven_context_roof_presentation_v1.checker.attestation.txt",
 " --task198-verdict ci/in/d972_r07_seven_context_roof_presentation_v1.checker.verdict.json",
 " > \"$root/",D478Log,"\" 2>&1\n",
 "test \"$(grep -Ec '^",D478TerminalPrefix," ' \"$root/",D478Log,"\" || true)\" = 1\n",
 "test \"$(grep -Fxc ",D478LiteralQuote(D478Terminal)," \"$root/",D478Log,"\" || true)\" = 1\n",
 "test \"$(grep -Fc Traceback \"$root/",D478Log,"\" || true)\" = 0\n",
 "test \"$(grep -Fc STOP \"$root/",D478Log,"\" || true)\" = 0\n",
 "test -s \"$root/",D478Output,"\"\n",
 "test \"$(grep -Fo '\"status\":\"UNKNOWN_RESOURCE\"' \"$root/",D478Output,"\" | wc -l | tr -d '[:space:]')\" = 1\n",
 "test \"$(grep -Fo '\"terminal\":\"UNKNOWN_RESOURCE\"' \"$root/",D478Output,"\" | wc -l | tr -d '[:space:]')\" = 1\n",
 "test \"$(grep -o '\"self_digest_sha256\":\"[0-9a-f]\\{64\\}\"' \"$root/",D478Output,"\" | wc -l | tr -d '[:space:]')\" = 1\n",
 "verdict_bytes=\"$(wc -c < \"$root/",D478Output,"\" | tr -d '[:space:]')\"\n",
 "verdict_sha=\"$(sha256sum \"$root/",D478Output,"\" | cut -d' ' -f1)\"\n",
 "verdict_self_digest=\"$(grep -o ",D478LiteralQuote("\"self_digest_sha256\":\"[0-9a-f]\\{64\\}\"")," \"$root/",D478Output,"\" | cut -d ",D478LiteralQuote("\"")," -f4)\"\n",
 "test \"${#verdict_self_digest}\" = 64\n",
 "printf '%s\\n' ",D478LiteralQuote("schema=d972-r07-a4-row26-resumed-resource-checker-only/v2"),
 " ",D478LiteralQuote(Concatenation("run=",D478Run)),
 " ",D478LiteralQuote(Concatenation("job=",D478Job)),
 " ",D478LiteralQuote(Concatenation("head=",D478Head)),
 " ",D478LiteralQuote(Concatenation("artifact_id=",D478ArtifactID)),
 " ",D478LiteralQuote(Concatenation("artifact_name=",D478ArtifactName)),
 " ",D478LiteralQuote(Concatenation("artifact_sha256=",D478ArtifactSHA)),
 " ",D478LiteralQuote(Concatenation("release=",D478Release)),
 " ",D478LiteralQuote(Concatenation("asset_bytes=",String(D478ZipBytes))),
 " ",D478LiteralQuote(Concatenation("asset_sha256=",D478ZipSHA)),
 " ",D478LiteralQuote(Concatenation("checker=",D478Checker)),
 " ",D478LiteralQuote(Concatenation("checker_bytes=",String(D478CheckerBytes))),
 " ",D478LiteralQuote(Concatenation("checker_sha256=",D478CheckerSHA)),
 " ",D478LiteralQuote("terminal=UNKNOWN_RESOURCE"),
 " ",D478LiteralQuote("checker_terminal_lines=1"),
 " ",D478LiteralQuote("checker_processes=1"),
 " ",D478LiteralQuote("producer_processes=0"),
 " ",D478LiteralQuote(Concatenation("row26_head_sha256=",D478Inputs[3][3])),
 " ",D478LiteralQuote(Concatenation("row26_delta1_sha256=",D478Inputs[4][3])),
 " ",D478LiteralQuote(Concatenation("row26_delta2_sha256=",D478Inputs[5][3])),
 " > \"$root/",D478Receipt,"\"\n",
 "printf '%s\\n' \"verdict_bytes=$verdict_bytes\" \"verdict_sha256=$verdict_sha\" \"verdict_self_digest_sha256=$verdict_self_digest\" >> \"$root/",D478Receipt,"\"\n",
 "test -s \"$root/",D478Receipt,"\"\n",
 "printf '%s\\n' ",D478LiteralQuote("TASK478_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_V30_PASS"),
 " > \"$root/",D478OK,"\"\n");

D478Stream:=OutputTextFile(D478Shell,false);;
if D478Stream=fail then Error("task478 shell open"); fi;
SetPrintFormattingStatus(D478Stream,false);;
PrintTo(D478Stream,D478Script);;
CloseStream(D478Stream);;
Exec(Concatenation("bash ",D478Shell));;
if not IsExistingFile(D478OK) then Error("task478 shell failed or success marker missing"); fi;
D478OKRaw:=D478Read(D478OK);;
if D478OKRaw<>"TASK478_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_V30_PASS\n" then
 Error("task478 shell success marker drift");
fi;
D478ReceiptRaw:=D478Read(D478Receipt);;
if Length(D478ReceiptRaw)=0 or D478Count(D478ReceiptRaw,"schema=d972-r07-a4-row26-resumed-resource-checker-only/v2")<>1 or
   D478Count(D478ReceiptRaw,"run=33506331399")<>1 or D478Count(D478ReceiptRaw,"job=99851144256")<>1 or
   D478Count(D478ReceiptRaw,"head=5dbc895552efdaffb13bb7b10e595430026f4c3c")<>1 or
   D478Count(D478ReceiptRaw,"terminal=UNKNOWN_RESOURCE")<>1 or
   D478Count(D478ReceiptRaw,"checker_terminal_lines=1")<>1 or
   D478Count(D478ReceiptRaw,"checker_processes=1")<>1 or D478Count(D478ReceiptRaw,"producer_processes=0")<>1 or
   D478Count(D478ReceiptRaw,"verdict_self_digest_sha256=")<>1 or
   D478Count(D478ReceiptRaw,"row26_head_sha256=910cc8afcca333dab56d9fefe35e63066eab764ac6325e3130c43a3c3d6f0114")<>1 or
   D478Count(D478ReceiptRaw,"row26_delta1_sha256=d1f0ffdda299316ff1805f7a565ffe012fed63001bca74f0bc9e3ef2aeaf0e19")<>1 or
   D478Count(D478ReceiptRaw,"row26_delta2_sha256=acb34c8c69863cc274df4a12c614b002101770d97292f2c0df8bb43158df8523")<>1 then
 Error("task478 receipt binding failed");
fi;
Print("TASK478_R07_A4_ROW26_RESUMED_RESOURCE_CHECKER_V30_PASS terminal=UNKNOWN_RESOURCE process_count=1 producer_process_count=0\n");
