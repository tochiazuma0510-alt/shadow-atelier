#############################################################################
## Task194 intra-GHA sharded complete-correlation driver v3. ASCII only.
#############################################################################
if not IsBound(D972_R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_MODE) then Error("task194 driver: MODE must be SELFTEST or PRODUCTION"); fi;
D194Mode:=D972_R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_MODE;;
if not IsString(D194Mode) or (D194Mode<>"SELFTEST" and D194Mode<>"PRODUCTION") then Error("task194 driver: invalid MODE"); fi;
D194Resume:="";;
if IsBound(D972_R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_RESUME) then D194Resume:=D972_R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_RESUME; fi;
D194SafeResume:=function(path) local c;
  if not IsString(path) then Error("task194 driver: invalid RESUME type"); fi;
  if path="" then return true; fi;
  if Position("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_",path[1])=fail or PositionSublist(path,"..")<>fail then Error("task194 driver: unsafe RESUME path"); fi;
  for c in path do if Position("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_./-",c)=fail then Error("task194 driver: unsafe RESUME path"); fi; od;
  return true;
end;;
D194SafeResume(D194Resume);;
if D194Mode="SELFTEST" and D194Resume<>"" then Error("task194 driver: SELFTEST cannot resume"); fi;
D194ResumeArg:="";; if D194Resume<>"" then D194ResumeArg:=Concatenation(" --resume ",D194Resume); fi;
D194Producer:="search/d972_r07_u0v0_boundary_preimage_sharded_v3.py";;
D194Checker:="crosscheck/check_d972_r07_u0v0_boundary_preimage_sharded_v3.py";;
D194Driver:="search/d972_r07_u0v0_boundary_preimage_sharded_gha_driver_v3.g";;
D194Fixture:="search/certs/d972_r07_u0v0_boundary_preimage_sharded_selftest_v3_20260828.json";;
D194Receipt:="ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.json";;
D194ProducerLog:="ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.producer.log";;
D194CheckerLog:="ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.checker.log";;
D194Shell:="ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.sh";;
D194OK:="ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.ok";;
D194Checkpoint:="ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.checkpoint.json";;
D194Common:="R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3";;
D194ResourceTerminal:="UNKNOWN_RESOURCE:(task175_reconstruction:(wall_seconds|rss_bytes)|fine_deletion:(wall_seconds|rss_bytes)|Q0_positive_shortlex_section:(wall_seconds|rss_bytes)|Q0_discovery:(wall_seconds|rss_bytes)|A_L_membership_scan:(wall_seconds|rss_bytes)|L_subgroup_closure:(wall_seconds|rss_bytes)|typed_singleton_equality:(wall_seconds|rss_bytes)|runtime_reconstruction:(wall_seconds|rss_bytes)|complete_boundary_correlation:(wall_seconds|rss_bytes|boundary_pairs|oracle_rounds)|boundary_echelon:(wall_seconds|rss_bytes|retained_columns)|checkpoint_serialization:(checkpoint_bytes)):[-+0-9.eE]+>[-+0-9.eE]+";;
D194InputTerminal:="UNKNOWN_INPUT:(pin:|v1 loader|task179:).*";;
D194Terminal:=Concatenation("(",D194Common,"|",D194ResourceTerminal,"|",D194InputTerminal,")");;
D194Current:=[
  [D194Producer,81323,"11bc0baefde43647bd0ea5f838ea36822292702f835753ad1dd72e27b794a83c"],
  [D194Checker,107622,"f9285a7dc9f4bd04b2338c38e3f87059ecd354fecc3335a7e43804ee6c0265be"],
 [D194Fixture,1391,"d6767470ffed1f5778d7aaf1ecb409c8154dcf5ea4665db5f0f34aa8ff8ce690"]
];;
D194Predecessor:=[
 ["search/d972_r07_u0v0_boundary_preimage_batch_v2.py",93042,"dc258cae05b909df07458e80aa41ae0d7d7dbea44c43bd291980de9e10856830"],
 ["crosscheck/check_d972_r07_u0v0_boundary_preimage_batch_v2.py",68826,"f0823119e1ab69bc2cb58b88f134eef72b169f82c9ce118bea1507036f76a07d"],
 ["search/d972_r07_u0v0_boundary_preimage_batch_gha_driver_v2.g",9041,"5b1289ab44cc0d35fb7a998530044b58ae966d3be3d9ade7e94b3182fd92b481"],
 ["search/certs/d972_r07_u0v0_boundary_preimage_batch_selftest_v2_20260827.json",1396,"fe5e2adbb35d7594ea3ddebff654772a906236067623ac0d5f34bc5ad3e73b34"]
];;
D194Read:=function(path) local raw; raw:=StringFile(path); if raw=fail or Length(raw)=0 then Error("task194 driver: missing ",path); fi; return raw; end;;
D194Pin:=function(row) local raw; raw:=D194Read(row[1]); if Length(raw)<>row[2] or HexSHA256(raw)<>row[3] then Error("task194 driver: pin drift ",row[1]); fi; end;;
D194Reject:=function(paths) local p; if Length(paths)<>Length(Set(paths)) then Error("task194 driver: duplicate output"); fi; for p in paths do if IsExistingFile(p) then Error("task194 driver: stale output ",p); fi; od; end;;
for D194Row in D194Predecessor do D194Pin(D194Row); od; for D194Row in D194Current do D194Pin(D194Row); od;
D194Reject([D194Receipt,D194ProducerLog,D194CheckerLog,D194Shell,D194OK,D194Checkpoint]);
if D194Resume<>"" then if not IsExistingFile(D194Resume) then Error("task194 driver: missing RESUME input ",D194Resume); fi; if D194Resume=D194Checkpoint then Error("task194 driver: RESUME must differ from output checkpoint"); fi; fi;
D194Stream:=OutputTextFile(D194Shell,false);; if D194Stream=fail then Error("task194 driver: shell open"); fi; SetPrintFormattingStatus(D194Stream,false);
PrintTo(D194Stream,"#!/usr/bin/env bash\nset -euo pipefail\nmkdir -p ci/out\n");
if D194Mode="SELFTEST" then
  PrintTo(D194Stream,"if ! python3 -u -B ",D194Producer," --selftest --workers 4 --output ",D194Receipt," > ",D194ProducerLog," 2>&1; then cat ",D194ProducerLog,"; exit 1; fi\ncat ",D194ProducerLog,"\nprintf 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_STAGE=producer_process\\n'\ngrep -Fxc 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_PRODUCER_SELFTEST_PASS' ",D194ProducerLog," | grep -qx 1\n");
  PrintTo(D194Stream,"if ! python3 -u -B ",D194Checker," ",D194Receipt," --selftest --workers 4 > ",D194CheckerLog," 2>&1; then cat ",D194CheckerLog,"; exit 1; fi\ncat ",D194CheckerLog,"\nprintf 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_STAGE=checker_process\\n'\nIFS= read -r checker_line < ",D194CheckerLog,"\ntest \"$checker_line\" = 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_CHECKER_PASS terminal=R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_SELFTEST_PASS'\ntest \"$(wc -l < ",D194CheckerLog,")\" -eq 1\n");
else
  PrintTo(D194Stream,"if ! python3 -u -B ",D194Producer," --mode PRODUCTION --workers 4 --output ",D194Receipt," --checkpoint ",D194Checkpoint," --seconds 19800 --boundary-pairs 8000000 --fibre-scans 80000000 --candidate-words 2000000 --retained-columns 250000 --checkpoint-bytes 4000000000 --oracle-rounds 1000000 --rss-bytes 5700000000",D194ResumeArg," > ",D194ProducerLog," 2>&1; then cat ",D194ProducerLog,"; exit 1; fi\ncat ",D194ProducerLog,"\nprintf 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_STAGE=producer_process\\n'\ngrep -Ec '^R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_PRODUCER_TERMINAL ",D194Terminal,"$' ",D194ProducerLog," | grep -qx 1\n");
  PrintTo(D194Stream,"if ! python3 -u -B ",D194Checker," ",D194Receipt," --workers 4 > ",D194CheckerLog," 2>&1; then cat ",D194CheckerLog,"; exit 1; fi\ncat ",D194CheckerLog,"\nprintf 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_STAGE=checker_process\\n'\ngrep -Ec '^R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_CHECKER_PASS terminal=",D194Terminal,"$' ",D194CheckerLog," | grep -qx 1\nproducer_terminal=$(grep -E '^R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_PRODUCER_TERMINAL ' ",D194ProducerLog," | sed -E 's/^R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_PRODUCER_TERMINAL //'); test $(printf '%s\\n' \"$producer_terminal\" | wc -l) -eq 1\nchecker_terminal=$(grep -E '^R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_CHECKER_PASS terminal=' ",D194CheckerLog," | sed -E 's/^R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_CHECKER_PASS terminal=//'); test $(printf '%s\\n' \"$checker_terminal\" | wc -l) -eq 1\ntest \"$producer_terminal\" = \"$checker_terminal\"\n");
fi;
PrintTo(D194Stream,"printf 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_OK\\n' > ",D194OK,"\n"); PrintTo(D194Stream,"test \"$(wc -l < ",D194OK,")\" -eq 1\ntest \"$(cat ",D194OK,")\" = 'R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_OK'\n"); CloseStream(D194Stream);
Exec(Concatenation("bash ",D194Shell));
D194Sentinel:=D194Read(D194OK);;
if D194Sentinel<>"R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_OK\n" then Error("task194 driver: invalid completion sentinel"); fi;
if D194Mode="SELFTEST" then Print("R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_GHA_DRIVER_PASS mode=SELFTEST terminal=R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_SELFTEST_PASS\n"); else Print("R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3_GHA_DRIVER_PASS mode=PRODUCTION terminal=AUTHENTICATED_CHECKER_TERMINAL\n"); fi;
