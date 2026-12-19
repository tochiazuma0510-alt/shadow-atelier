#############################################################################
## A0 v19 hot-path production driver. ASCII only; fail closed.
#############################################################################
D363Producer:="search/d972_r07_history_free_positive_fast_resume_v19.py";;
D363ProducerBytes:=7726;;
D363ProducerSHA:="9677e891df9b21870de9000d8d33f88bd56ca217e82892a07e75c5dba6972fc2";;
D363Checker:="crosscheck/check_d972_r07_history_free_positive_fast_resume_v19.py";;
D363CheckerBytes:=3169;;
D363CheckerSHA:="0bfc4905574669bb29ed122283165a236f6965674d6d887b497a5bc9efea5a64";;
D363Zip:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.zip";;
D363Manifest:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.manifest.json";;
D363Member:="d972_r07_normalized_exact_common_word_cached_v3.json.checkpoint.json";;
D363Raw:="ci/resume/d972_r07_history_free_positive_fast_resume_v19.raw.json";;
D363Base:="ci/out/d972_r07_history_free_positive_fast_resume_v19_production";;
D363Receipt:=Concatenation(D363Base,".json");;
D363Checkpoint:=Concatenation(D363Receipt,".checkpoint.json");;
D363Verdict:=Concatenation(D363Base,".verdict.json");;
D363ProducerLog:=Concatenation(D363Base,".producer.log");;
D363CheckerLog:=Concatenation(D363Base,".checker.log");;
D363ProducerTerminal:=Concatenation(D363Base,".producer.terminal");;
D363CheckerTerminal:=Concatenation(D363Base,".checker.terminal");;
D363Shell:=Concatenation(D363Base,".sh");;
D363OK:=Concatenation(D363Base,".ok");;
D363Common:="R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_COMMON_WORD";;
D363ProducerPrefix:="R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_PRODUCER_TERMINAL";;
D363CheckerPrefix:="R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_CHECKER_TERMINAL";;
D363Sentinel:="R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V19_DRIVER_PASS";;

if D363ProducerBytes=0 or D363CheckerBytes=0 then
  Error("task363 final source pins required");
fi;
for D363Path in [D363Receipt,D363Checkpoint,D363Verdict,D363ProducerLog,
                 D363CheckerLog,D363ProducerTerminal,D363CheckerTerminal,
                 D363Shell,D363OK,D363Raw] do
  if IsExistingFile(D363Path) then Error("task363 stale output ",D363Path); fi;
od;

Exec("mkdir -p ci/out ci/resume");;
D363Stream:=OutputTextFile(D363Shell,false);;
if D363Stream=fail then Error("task363 shell open"); fi;
SetPrintFormattingStatus(D363Stream,false);;
PrintTo(D363Stream,"#!/usr/bin/env bash\nset -euo pipefail\n");
PrintTo(D363Stream,"for command in python3 timeout tee grep sed cmp wc sha256sum unzip nproc; do command -v \"$command\" >/dev/null; done\n");
PrintTo(D363Stream,"test \"$(wc -c < ",D363Producer,
  ")\" = \"",String(D363ProducerBytes),"\"\n");
PrintTo(D363Stream,"test \"$(sha256sum ",D363Producer,
  " | awk '{print $1}')\" = \"",D363ProducerSHA,"\"\n");
PrintTo(D363Stream,"test \"$(wc -c < ",D363Checker,
  ")\" = \"",String(D363CheckerBytes),"\"\n");
PrintTo(D363Stream,"test \"$(sha256sum ",D363Checker,
  " | awk '{print $1}')\" = \"",D363CheckerSHA,"\"\n");
PrintTo(D363Stream,"test \"$(wc -c < ",D363Zip,
  ")\" = \"5001811\"\n");
PrintTo(D363Stream,"test \"$(sha256sum ",D363Zip,
  " | awk '{print $1}')\" = \"f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566\"\n");
PrintTo(D363Stream,"test \"$(wc -c < ",D363Manifest,
  ")\" = \"1328\"\n");
PrintTo(D363Stream,"test \"$(sha256sum ",D363Manifest,
  " | awk '{print $1}')\" = \"6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302\"\n");
PrintTo(D363Stream,"unzip -p ",D363Zip," ",D363Member," > ",D363Raw,"\n");
PrintTo(D363Stream,"test \"$(wc -c < ",D363Raw,
  ")\" = \"86368039\"\n");
PrintTo(D363Stream,"test \"$(sha256sum ",D363Raw,
  " | awk '{print $1}')\" = \"c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab\"\n");
PrintTo(D363Stream,"available=$(nproc 2>/dev/null || printf 2)\n");
PrintTo(D363Stream,"if [ \"$available\" -ge 4 ]; then workers=4; else workers=2; fi\n");
PrintTo(D363Stream,"set +e\n");
PrintTo(D363Stream,"timeout --foreground 11100s python3 -u -B ",D363Producer,
  " --mode PRODUCTION --source ",D363Raw,
  " --manifest ",D363Manifest," --output ",D363Receipt,
  " --seconds 10800 --workers \"$workers\" 2>&1 | tee ",D363ProducerLog,"\n");
PrintTo(D363Stream,"producer_pipeline_status=(\"$","{PIPESTATUS[@]}\")\n");
PrintTo(D363Stream,"set -e\n");
PrintTo(D363Stream,"if [ \"$","{producer_pipeline_status[0]}\" -ne 0 ]; then exit \"$","{producer_pipeline_status[0]}\"; fi\n");
PrintTo(D363Stream,"if [ \"$","{producer_pipeline_status[1]}\" -ne 0 ]; then exit \"$","{producer_pipeline_status[1]}\"; fi\n");
PrintTo(D363Stream,"test -s ",D363Receipt," -a -s ",D363ProducerLog,"\n");
PrintTo(D363Stream,"test \"$(grep -c '^",D363ProducerPrefix," ' ",
  D363ProducerLog,")\" -eq 1\n");
PrintTo(D363Stream,"grep -E '^",D363ProducerPrefix," ' ",D363ProducerLog,
  " | sed 's/^",D363ProducerPrefix," //' > ",D363ProducerTerminal,"\n");
PrintTo(D363Stream,"set +e\n");
PrintTo(D363Stream,"timeout --foreground 7500s python3 -u -B ",D363Checker,
  " --receipt ",D363Receipt," --verdict ",D363Verdict,
  " 2>&1 | tee ",D363CheckerLog,"\n");
PrintTo(D363Stream,"checker_pipeline_status=(\"$","{PIPESTATUS[@]}\")\n");
PrintTo(D363Stream,"set -e\n");
PrintTo(D363Stream,"if [ \"$","{checker_pipeline_status[0]}\" -ne 0 ]; then exit \"$","{checker_pipeline_status[0]}\"; fi\n");
PrintTo(D363Stream,"if [ \"$","{checker_pipeline_status[1]}\" -ne 0 ]; then exit \"$","{checker_pipeline_status[1]}\"; fi\n");
PrintTo(D363Stream,"test -s ",D363Verdict," -a -s ",D363CheckerLog,"\n");
PrintTo(D363Stream,"test \"$(grep -c '^",D363CheckerPrefix," ' ",
  D363CheckerLog,")\" -eq 1\n");
PrintTo(D363Stream,"grep -E '^",D363CheckerPrefix," ' ",D363CheckerLog,
  " | sed 's/^",D363CheckerPrefix," //' > ",D363CheckerTerminal,"\n");
PrintTo(D363Stream,"test \"$(wc -l < ",D363ProducerTerminal,")\" -eq 1\n");
PrintTo(D363Stream,"test \"$(wc -l < ",D363CheckerTerminal,")\" -eq 1\n");
PrintTo(D363Stream,"cmp -s ",D363ProducerTerminal," ",D363CheckerTerminal,"\n");
PrintTo(D363Stream,"terminal=$(tr -d '\\n' < ",D363ProducerTerminal,")\n");
PrintTo(D363Stream,"case \"$terminal\" in\n");
PrintTo(D363Stream,"  ",D363Common,") test ! -e ",D363Checkpoint," ;;\n");
PrintTo(D363Stream,"  UNKNOWN_INPUT:*) [[ \"$terminal\" =~ ^UNKNOWN_INPUT:[-A-Za-z0-9_.=,+:]+$ ]] && test ! -e ",D363Checkpoint," ;;\n");
PrintTo(D363Stream,"  UNKNOWN_RESOURCE:phase=*) [[ \"$terminal\" =~ ^UNKNOWN_RESOURCE:phase=[A-Za-z0-9_]+:cap=[A-Za-z0-9_]+:value=[0-9]+([.][0-9]+)?:limit=[0-9]+([.][0-9]+)?$ ]] && ( test -s ",D363Checkpoint," || grep -Fq '\"checkpoint_required\":false' ",D363Receipt," ) ;;\n");
PrintTo(D363Stream,"  *) exit 1 ;;\n");
PrintTo(D363Stream,"esac\n");
PrintTo(D363Stream,"printf '%s' '",D363Sentinel,"' > ",D363OK,"\n");
CloseStream(D363Stream);;
Exec(Concatenation("bash ",D363Shell));;
D363Observed:=StringFile(D363OK);;
if D363Observed<>D363Sentinel then Error("task363 sentinel mismatch"); fi;
Print(D363Sentinel,"\n");;
