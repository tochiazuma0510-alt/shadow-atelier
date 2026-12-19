#############################################################################
## Independent K2 checker launcher.  ASCII only; GAP is only the CI broker.
#############################################################################
src := "crosscheck/check_d972_k2_total_fibre_independent_v1.py";;
out := "ci/out/d972_k2_total_fibre_independent_v1_20260825.json";;
selflog := "ci/out/d972_k2_total_fibre_independent_v1_selftest.log";;
fulllog := "ci/out/d972_k2_total_fibre_independent_v1_full.log";;
if GAPInfo.Version <> "4.16.0" then
  Error("D972_K2_INDEPENDENT_STOP GAP version=", GAPInfo.Version);
fi;
if StringFile(src) = fail then
  Error("D972_K2_INDEPENDENT_STOP missing checker");
fi;
Exec("mkdir -p ci/out");;
Exec(Concatenation("python3 -u -B '",src,"' --selftest > '",selflog,"' 2>&1"));;
if StringFile(selflog) = fail or
   PositionSublist(StringFile(selflog),
     "D972_K2_INDEPENDENT_SELFTEST_PASS") = fail then
  Error("D972_K2_INDEPENDENT_STOP selftest; inspect ",selflog);
fi;
Print("D972_K2_INDEPENDENT_SELFTEST_PASS\n");
Exec(Concatenation("python3 -u -B '",src,"' --execute --output '",out,
  "' > '",fulllog,"' 2>&1"));;
if StringFile(fulllog) = fail or
   PositionSublist(StringFile(fulllog),"D972_K2_INDEPENDENT_FINAL") = fail then
  Error("D972_K2_INDEPENDENT_STOP full; inspect ",fulllog);
fi;
if StringFile(out) = fail or Length(StringFile(out)) = 0 then
  Error("D972_K2_INDEPENDENT_STOP result missing");
fi;
Print("D972_K2_TOTAL_FIBRE_INDEPENDENT_GHA_V1_FINAL result=",out,"\n");
QUIT;
