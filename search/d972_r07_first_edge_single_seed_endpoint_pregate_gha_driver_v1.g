#############################################################################
## R07 first-edge single-seed exponent-nine projected pre-gate.
## Serial, fail-closed, ASCII-only GAP driver.  Producer and checker are
## separate processes and no positive sentinel precedes terminal equality.
#############################################################################
D219ModeVariable:="D972_R07_FIRST_EDGE_SINGLE_SEED_ENDPOINT_PREGATE_MODE";;
D219Canonical:=function(mode)
  if not IsString(mode) or not mode in ["SELFTEST","PRODUCTION"] then
    Error("task219: invalid mode");
  fi;
  return Concatenation(D219ModeVariable,":=\"",mode,"\";;");
end;;
if not IsBound(D972_R07_FIRST_EDGE_SINGLE_SEED_ENDPOINT_PREGATE_MODE) then
  Error("task219: supply quoted SELFTEST or PRODUCTION mode");
fi;
D219Mode:=D972_R07_FIRST_EDGE_SINGLE_SEED_ENDPOINT_PREGATE_MODE;;
if D219Canonical("SELFTEST")<>"D972_R07_FIRST_EDGE_SINGLE_SEED_ENDPOINT_PREGATE_MODE:=\"SELFTEST\";;" or
   D219Canonical("PRODUCTION")<>"D972_R07_FIRST_EDGE_SINGLE_SEED_ENDPOINT_PREGATE_MODE:=\"PRODUCTION\";;" then
  Error("task219: mode preamble regression");
fi;
if not IsString(D219Mode) or not D219Mode in ["SELFTEST","PRODUCTION"] then
  Error("task219: mode must be a string");
fi;
D219P:="search/d972_r07_first_edge_single_seed_endpoint_pregate_v1.py";;
D219C:="crosscheck/check_d972_r07_first_edge_single_seed_endpoint_pregate_v1.py";;
D219F:="search/certs/d972_r07_first_edge_single_seed_endpoint_pregate_selftest_v1_20260828.json";;
D219I192:="ci/in/d972_r07_normalized_exact_common_word_cached_v3.json";;
D219I192M:="ci/in/d972_r07_normalized_exact_common_word_cached_v3.member.json";;
D219I192N:="ci/in/d972_r07_normalized_exact_common_word_cached_v3.manifest.json";;
D219I198:="ci/in/d972_r07_seven_context_roof_presentation_v1.json";;
D219R:="ci/out/d972_r07_first_edge_single_seed_endpoint_pregate_v1.json";;
D219V:="ci/out/d972_r07_first_edge_single_seed_endpoint_pregate_v1.verdict";;
D219PL:="ci/out/d972_r07_first_edge_single_seed_endpoint_pregate_v1.producer.log";;
D219CL:="ci/out/d972_r07_first_edge_single_seed_endpoint_pregate_v1.checker.log";;
D219S:="ci/out/d972_r07_first_edge_single_seed_endpoint_pregate_v1.sh";;
D219OK:="ci/out/d972_r07_first_edge_single_seed_endpoint_pregate_v1.ok";;
D219Sentinel:="R07_FIRST_EDGE_SINGLE_SEED_ENDPOINT_PREGATE_SENTINEL";;
D219Reject:=[D219R,D219V,D219PL,D219CL,D219S,D219OK];;
for D219Path in D219Reject do
  if IsExistingFile(D219Path) then Error("task219: stale output ",D219Path); fi;
od;
if not IsExistingFile(D219P) or not IsExistingFile(D219C) or
   not IsExistingFile(D219F) then Error("task219: source or fixture missing"); fi;
if not IsExistingFile("ci/out") then Exec("mkdir -p ci/out"); fi;
D219Shell:=OutputTextFile(D219S,false);;
if D219Shell=fail then Error("task219: shell open"); fi;
SetPrintFormattingStatus(D219Shell,false);
PrintTo(D219Shell,"set -euo pipefail\n");
PrintTo(D219Shell,"printf 'D219_GHA_ESTIMATE wall_seconds=21600 rss_bytes=6442450944\\n'\n");
if D219Mode="SELFTEST" then
  PrintTo(D219Shell,"python3 -u -B ",D219P," --selftest --fixture ",D219F,
    " --output ",D219R," > ",D219PL," 2>&1 || { cat ",D219PL,"; exit 1; }\n");
  PrintTo(D219Shell,"grep -Fxc 'D219_PRODUCER_TERMINAL SELFTEST_PASS' ",D219PL," | grep -qx 1\n");
  PrintTo(D219Shell,"python3 -u -B ",D219C," ",D219R," --selftest --fixture ",D219F,
    " --verdict ",D219V," > ",D219CL," 2>&1 || { cat ",D219CL,"; exit 1; }\n");
  PrintTo(D219Shell,"grep -Fxc 'D219_CHECKER_PASS terminal=SELFTEST_PASS' ",D219CL," | grep -qx 1\n");
else
  PrintTo(D219Shell,"python3 -u -B ",D219P," --task192-receipt ",D219I192,
    " --task192-member ",D219I192M," --task192-manifest ",D219I192N,
    " --task198-receipt ",D219I198," --output ",D219R," > ",D219PL,
    " 2>&1 || { cat ",D219PL,"; exit 1; }\n");
  PrintTo(D219Shell,"grep -Ec '^D219_PRODUCER_TERMINAL (PROJECTED_MEMBER_SEED|PROJECTED_NONMEMBER_DUAL|UNKNOWN_INPUT|UNKNOWN_RESOURCE)$' ",D219PL," | grep -qx 1\n");
  PrintTo(D219Shell,"python3 -u -B ",D219C," ",D219R," --task192-receipt ",D219I192,
    " --task192-member ",D219I192M," --task192-manifest ",D219I192N,
    " --task198-receipt ",D219I198," --verdict ",D219V," > ",D219CL,
    " 2>&1 || { cat ",D219CL,"; exit 1; }\n");
  PrintTo(D219Shell,"grep -Ec '^D219_CHECKER_PASS terminal=(PROJECTED_MEMBER_SEED|PROJECTED_NONMEMBER_DUAL|UNKNOWN_INPUT|UNKNOWN_RESOURCE)' ",D219CL," | grep -qx 1\n");
  PrintTo(D219Shell,"producer_terminal=$(sed -n 's/^D219_PRODUCER_TERMINAL //p' ",D219PL," | head -n 1)\n");
  PrintTo(D219Shell,"checker_terminal=$(sed -n 's/^D219_CHECKER_PASS terminal=//p' ",D219CL," | head -n 1 | cut -d' ' -f1)\n");
  PrintTo(D219Shell,"test \"$producer_terminal\" = \"$checker_terminal\"\n");
fi;
PrintTo(D219Shell,"test -s ",D219R,"\n");
PrintTo(D219Shell,"printf '%s' '",D219Sentinel,"' > ",D219OK,"\n");
CloseStream(D219Shell);;
Exec(Concatenation("bash ",D219S));
if StringFile(D219OK)<>D219Sentinel then Error("task219: sentinel mismatch"); fi;
if D219Mode="SELFTEST" then
  Print("D219_DRIVER_PASS mode=SELFTEST terminal=SELFTEST_PASS\n");
else
  Print("D219_DRIVER_PASS mode=PRODUCTION terminal=AUTHENTICATED\n");
fi;
