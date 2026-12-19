#############################################################################
## A0 v25 low-memory resume driver. ASCII only; fail closed.
#############################################################################
D405Producer:="search/d972_r07_history_free_positive_fast_resume_v24.py";;
D405ProducerBytes:=16956;;
D405ProducerSHA:="b151b6c858de556145bc58b13037ea8b193f068a93c3d0383c1769613c3cea74";;
D405Checker:="crosscheck/check_d972_r07_history_free_positive_fast_resume_v25.py";;
D405CheckerBytes:=1979;;
D405CheckerSHA:="f0056fc956bbf39e270526afb539a9559a564804e0aef60ec59cb0fe2382ee9c";;
D405Zip:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.zip";;
D405Member:="d972_r07_normalized_exact_common_word_cached_v3.json.checkpoint.json";;
D405Source:="ci/resume/d972_r07_history_free_positive_fast_resume_v20.raw.json";;
D405Manifest:="ci/in/d972_r07_normalized_exact_common_word_cached_v3_run33149728601_checkpoint.manifest.json";;
D405Resume:="ci/in/prior/d972_r07_history_free_positive_fast_resume_v24_checkpoint.json";;
D405Base:="ci/out/d972_r07_history_free_positive_fast_resume_v25_production";;
D405Receipt:=Concatenation(D405Base,".json");;
D405Checkpoint:=Concatenation(D405Receipt,".checkpoint.json");;
D405Verdict:=Concatenation(D405Base,".verdict.json");;
D405ProducerLog:=Concatenation(D405Base,".producer.log");;
D405CheckerLog:=Concatenation(D405Base,".checker.log");;
D405ProducerTerminal:=Concatenation(D405Base,".producer.terminal");;
D405CheckerTerminal:=Concatenation(D405Base,".checker.terminal");;
D405Shell:=Concatenation(D405Base,".sh");;
D405OK:=Concatenation(D405Base,".ok");;
D405Sentinel:="R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V25_DRIVER_PASS";;

for D405Path in [D405Receipt,D405Checkpoint,D405Verdict,D405ProducerLog,
                 D405CheckerLog,D405ProducerTerminal,D405CheckerTerminal,
                 D405Shell,D405OK] do
  if IsExistingFile(D405Path) then Error("task405 stale output ",D405Path); fi;
od;
if not IsExistingFile(D405Zip) or not IsExistingFile(D405Manifest) or
   not IsExistingFile(D405Resume) then Error("task405 missing input"); fi;
D405Stream:=OutputTextFile(D405Shell,false);;
if D405Stream=fail then Error("task405 shell open"); fi;
SetPrintFormattingStatus(D405Stream,false);;
PrintTo(D405Stream,"#!/usr/bin/env bash\nset -euo pipefail\n");
PrintTo(D405Stream,"for command in python3 timeout tee grep sed wc sha256sum unzip; do command -v \"$command\" >/dev/null; done\n");
PrintTo(D405Stream,"test \"$(wc -c < ",D405Producer,")\" = \"",String(D405ProducerBytes),"\"\n");
PrintTo(D405Stream,"test \"$(sha256sum ",D405Producer," | awk '{print $1}')\" = \"",D405ProducerSHA,"\"\n");
PrintTo(D405Stream,"test \"$(wc -c < ",D405Zip,")\" = \"5001811\"\n");
PrintTo(D405Stream,"test \"$(sha256sum ",D405Zip," | awk '{print $1}')\" = \"f3ac82a04907983d987cc2a42d06fe3b612ec2040555f40be81200969358f566\"\n");
PrintTo(D405Stream,"test \"$(wc -c < ",D405Manifest,")\" = \"1328\"\n");
PrintTo(D405Stream,"test \"$(sha256sum ",D405Manifest," | awk '{print $1}')\" = \"6911dfe822662a17ae95c896f97573e553d15325631f1606bd0bf7f550e88302\"\n");
PrintTo(D405Stream,"mkdir -p ci/resume\n");
PrintTo(D405Stream,"unzip -p ",D405Zip," ",D405Member," > ",D405Source,"\n");
PrintTo(D405Stream,"test \"$(wc -c < ",D405Source,")\" = \"86368039\"\n");
PrintTo(D405Stream,"test \"$(sha256sum ",D405Source," | awk '{print $1}')\" = \"c261aa967867a4870228eae467f46ee4afbfc236445890debd891bcef4a250ab\"\n");
PrintTo(D405Stream,"test -s ",D405Resume,"\n");
PrintTo(D405Stream,"test \"$(wc -c < ",D405Resume,")\" = \"1663424241\"\n");
PrintTo(D405Stream,"test \"$(sha256sum ",D405Resume," | awk '{print $1}')\" = \"55c463335e89fb7e67a04ec9c0405a8216f6f909b2ce67a0fe7a8a4afaf2014d\"\n");
PrintTo(D405Stream,"set +e\n");
PrintTo(D405Stream,"timeout --foreground 11100s python3 -u -B ",D405Producer,
  " --mode PRODUCTION --source ",D405Source," --manifest ",D405Manifest,
  " --output ",D405Receipt," --seconds 10800 --workers 2 --resume ",D405Resume,
  " 2>&1 | tee ",D405ProducerLog,"\n");
PrintTo(D405Stream,"producer_status=(\"$","{PIPESTATUS[@]}\")\n");
PrintTo(D405Stream,"test -s ",D405Receipt," -a -s ",D405ProducerLog,"\n");
PrintTo(D405Stream,"grep -E '^R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_PRODUCER_TERMINAL ' ",D405ProducerLog,
  " | sed 's/^R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_PRODUCER_TERMINAL //' > ",D405ProducerTerminal,"\n");
PrintTo(D405Stream,"  timeout --foreground 7500s python3 -u -B ",D405Checker,
  " --receipt ",D405Receipt," --verdict ",D405Verdict," 2>&1 | tee ",D405CheckerLog,"\n");
PrintTo(D405Stream,"checker_status=(\"$","{PIPESTATUS[@]}\")\n");
PrintTo(D405Stream,"  grep -E '^R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_CHECKER_TERMINAL ' ",D405CheckerLog,
  " | sed 's/^R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_CHECKER_TERMINAL //' > ",D405CheckerTerminal,"\n");
PrintTo(D405Stream,"set -e\n");
PrintTo(D405Stream,"test \"$","{producer_status[0]}\" -eq 0 -a \"$","{producer_status[1]}\" -eq 0\n");
PrintTo(D405Stream,"test \"$","{checker_status[0]}\" -eq 0 -a \"$","{checker_status[1]}\" -eq 0\n");
PrintTo(D405Stream,"test -s ",D405ProducerTerminal,"\n");
PrintTo(D405Stream,"if [ -s ",D405CheckerTerminal," ]; then cmp -s ",D405ProducerTerminal," ",D405CheckerTerminal,"; fi\n");
PrintTo(D405Stream,"printf '%s' '",D405Sentinel,"' > ",D405OK,"\n");
CloseStream(D405Stream);;
Exec(Concatenation("bash ",D405Shell));;
D405Observed:=StringFile(D405OK);;
if D405Observed<>D405Sentinel then Error("task405 sentinel mismatch"); fi;
Print(D405Sentinel,"\n");;
