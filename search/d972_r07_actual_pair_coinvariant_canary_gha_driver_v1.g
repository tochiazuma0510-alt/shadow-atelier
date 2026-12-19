#############################################################################
## Task195 actual-pair coinvariant canary driver. ASCII only; serial.
#############################################################################
if not IsBound(D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_MODE) then Error("task195 MODE is required"); fi;
D195Mode:=D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_MODE;;
if not IsString(D195Mode) or (D195Mode<>"SELFTEST" and D195Mode<>"PRODUCTION") then Error("task195 invalid MODE"); fi;
D195Producer:="search/d972_r07_actual_pair_coinvariant_canary_v1.py";;
D195Checker:="crosscheck/check_d972_r07_actual_pair_coinvariant_canary_v1.py";;
D195Fixture:="search/certs/d972_r07_actual_pair_coinvariant_canary_selftest_v1_20260828.json";;
D195Receipt:="ci/out/d972_r07_actual_pair_coinvariant_canary_v1.json";;
D195ProducerLog:="ci/out/d972_r07_actual_pair_coinvariant_canary_v1.producer.log";;
D195CheckerLog:="ci/out/d972_r07_actual_pair_coinvariant_canary_v1.checker.log";;
D195Shell:="ci/out/d972_r07_actual_pair_coinvariant_canary_v1.sh";;
D195OK:="ci/out/d972_r07_actual_pair_coinvariant_canary_v1.ok";;
D195Terminal:="ci/out/d972_r07_actual_pair_coinvariant_canary_v1.terminal";;
D195Read:=function(path) local raw; raw:=StringFile(path); if raw=fail or Length(raw)=0 then Error("task195 missing ",path); fi; return raw; end;;
D195Pin:=function(path,bytes,sha) local raw; raw:=D195Read(path); if bytes>0 and (Length(raw)<>bytes or HexSHA256(raw)<>sha) then Error("task195 pin drift ",path); fi; end;;
D195Reject:=function(paths) local p; for p in paths do if IsExistingFile(p) then Error("task195 stale output ",p); fi; od; end;;
D195Safe:=function(path) local c; if not IsString(path) or path="" or PositionSublist(path,"..")<>fail then Error("task195 unsafe input path"); fi; for c in path do if Position("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_./-",c)=fail then Error("task195 unsafe input path"); fi; od; return true; end;;
# Current source/fixture identities; the driver deliberately does not pin its own bytes.
D195Pin(D195Producer,23130,"2CE9436D8BD5CAA9EF11FF98EA2401ADFA920D12B1B8C9DED8F2246F4B0C0136");
D195Pin(D195Checker,19759,"7A793B4D76F36F9005097A0180D1F205F2E990DE81ED2F0F77D5B55A6E443BB3");
D195Pin(D195Fixture,1285,"A78B7868C937DCF90716403CC56481CDD41A036A50A03BAC067A01AD603F4935");
D195Reject([D195Receipt,D195ProducerLog,D195CheckerLog,D195Shell,D195OK,D195Terminal]);
if D195Mode="PRODUCTION" then
  if not IsBound(D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_TASK192) or not IsBound(D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_TASK193) then Error("task195 production inputs required"); fi;
  D195Safe(D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_TASK192);; D195Safe(D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_TASK193);
fi;
D195Stream:=OutputTextFile(D195Shell,false);; if D195Stream=fail then Error("task195 shell open"); fi; SetPrintFormattingStatus(D195Stream,false);
PrintTo(D195Stream,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D195Mode="SELFTEST" then
  PrintTo(D195Stream,"if ! python3 -u -B ",D195Producer," --selftest --output ",D195Receipt," > ",D195ProducerLog," 2>&1; then cat ",D195ProducerLog,"; exit 1; fi\ncat ",D195ProducerLog,"\ngrep -Fxc 'R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_PRODUCER_SELFTEST_PASS' ",D195ProducerLog," | grep -qx 1\n");
  PrintTo(D195Stream,"if ! python3 -u -B ",D195Checker," ",D195Receipt," --selftest > ",D195CheckerLog," 2>&1; then cat ",D195CheckerLog,"; exit 1; fi\ncat ",D195CheckerLog,"\ngrep -Fxc 'R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_CHECKER_PASS terminal=R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_SELFTEST_PASS' ",D195CheckerLog," | grep -qx 1\n");
else
  D195T192:=D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_TASK192;; D195T193:=D972_R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_TASK193;;
  PrintTo(D195Stream,"if ! python3 -u -B ",D195Producer," --task192 ",D195T192," --task193 ",D195T193," --output ",D195Receipt," > ",D195ProducerLog," 2>&1; then cat ",D195ProducerLog,"; exit 1; fi\ncat ",D195ProducerLog,"\nproducer_terminal=$(grep -E '^(PAIR_SATURATION_(PASS|FAIL)|UNKNOWN_INPUT:[^[:space:]].*|UNKNOWN_RESOURCE:phase=[A-Za-z0-9_]+:cap=[A-Za-z0-9_]+:value=[0-9]+:limit=[0-9]+)$' ",D195ProducerLog," | tail -n 1)\ntest \"$(grep -Ecx '^(PAIR_SATURATION_(PASS|FAIL)|UNKNOWN_INPUT:[^[:space:]].*|UNKNOWN_RESOURCE:phase=[A-Za-z0-9_]+:cap=[A-Za-z0-9_]+:value=[0-9]+:limit=[0-9]+)$' ",D195ProducerLog,")\" -eq 1\n");
  PrintTo(D195Stream,"if ! python3 -u -B ",D195Checker," ",D195Receipt," > ",D195CheckerLog," 2>&1; then cat ",D195CheckerLog,"; exit 1; fi\ncat ",D195CheckerLog,"\nchecker_terminal=$(tail -n 1 ",D195CheckerLog," | sed -E 's/^R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_CHECKER_PASS terminal=//')\ntest \"$(grep -Ecx '^R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_CHECKER_PASS terminal=(PAIR_SATURATION_(PASS|FAIL)|UNKNOWN_INPUT:[^[:space:]].*|UNKNOWN_RESOURCE:phase=[A-Za-z0-9_]+:cap=[A-Za-z0-9_]+:value=[0-9]+:limit=[0-9]+)$' ",D195CheckerLog,")\" -eq 1\ntest \"$producer_terminal\" = \"$checker_terminal\"\nprintf '%s\\n' \"$producer_terminal\" > ",D195Terminal,"\n");
fi;
PrintTo(D195Stream,"printf 'R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_OK\\n' > ",D195OK,"\ntest \"$(cat ",D195OK,")\" = 'R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_OK'\n"); CloseStream(D195Stream);
Exec(Concatenation("bash ",D195Shell));
if D195Read(D195OK)<>"R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_OK\n" then Error("task195 invalid sentinel"); fi;
if D195Mode="SELFTEST" then Print("R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_GHA_DRIVER_PASS mode=SELFTEST terminal=R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_SELFTEST_PASS\n");
else D195ActualTerminal:=D195Read(D195Terminal); D195ActualTerminal:=D195ActualTerminal{[1..Length(D195ActualTerminal)-1]}; Print("R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1_GHA_DRIVER_PASS mode=PRODUCTION terminal=",D195ActualTerminal,"\n"); fi;
