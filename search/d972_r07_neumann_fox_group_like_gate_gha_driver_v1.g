# R07 Neumann-Fox group-like gate driver. ASCII only.

PRODUCER := "search/d972_r07_neumann_fox_group_like_gate_v1.py";
CHECKER := "crosscheck/check_d972_r07_neumann_fox_group_like_gate_v1.py";
FIXTURE := "search/certs/d972_r07_neumann_fox_group_like_gate_selftest_v1_20260828.json";
SELFTEST_OUT := "ci/out/d972_r07_neumann_fox_group_like_gate_v1.producer.selftest.json";
PRODUCTION_OUT := "ci/out/d972_r07_neumann_fox_group_like_gate_v1.producer.json";
SELF_CHECK_OUT := "ci/out/d972_r07_neumann_fox_group_like_gate_v1.checker.selftest.json";
PROD_CHECK_OUT := "ci/out/d972_r07_neumann_fox_group_like_gate_v1.checker.json";
SELF_LOG := "ci/out/d972_r07_neumann_fox_group_like_gate_v1.selftest.log";
PROD_LOG := "ci/out/d972_r07_neumann_fox_group_like_gate_v1.production.log";
SENTINEL := "R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_DRIVER_PASS";

# Refresh these three pins whenever an authorized source is edited.
PIN_PRODUCER_BYTES := 23708;
PIN_PRODUCER_SHA256 := "d0d877d9c0c1eed5d27bec3e5580cbc6e081bb8aefae657b39a0d81302e6d8a4";
PIN_CHECKER_BYTES := 14941;
PIN_CHECKER_SHA256 := "4100430a8b6316e1f1b76beea1f8d61f919ececd2c6a5077ee850b3fed22703e";
PIN_FIXTURE_BYTES := 250;
PIN_FIXTURE_SHA256 := "1be22c09742fab4b702e5ce9727e4684acffea1db763fc5c3cdbf6a5c9761f81";

if PIN_PRODUCER_BYTES = 0 or PIN_CHECKER_BYTES = 0 or PIN_FIXTURE_BYTES = 0 or
   PIN_PRODUCER_SHA256 = "UNPINNED" or PIN_CHECKER_SHA256 = "UNPINNED" or
   PIN_FIXTURE_SHA256 = "UNPINNED" then
  Error("unpinned task288 source");
fi;
if IsExistingFile(SELFTEST_OUT) or IsExistingFile(PRODUCTION_OUT) or
   IsExistingFile(SELF_CHECK_OUT) or IsExistingFile(PROD_CHECK_OUT) or
   IsExistingFile(SELF_LOG) or IsExistingFile(PROD_LOG) then
  Error("stale task288 output; refuse overwrite");
fi;

RunSelfTest := function()
  local producer_cmd, checker_cmd;
  producer_cmd := Concatenation("python ", PRODUCER,
    " --mode SELFTEST --output ", SELFTEST_OUT);
  checker_cmd := Concatenation("python ", CHECKER,
    " --mode SELFTEST --fixture ", FIXTURE,
    " --producer-receipt ", SELFTEST_OUT,
    " --output ", SELF_CHECK_OUT);
  Exec(Concatenation(producer_cmd, " > ", SELF_LOG));
  Exec(Concatenation(checker_cmd, " >> ", SELF_LOG));
  Exec(Concatenation("findstr /C:\"R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_PRODUCER_SELFTEST_PASS\" /C:\"R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_PRODUCER_TERMINAL PASS\" /C:\"R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_CHECKER_SELFTEST_PASS mutation_attempted=19 mutation_rejected=19\" /C:\"R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_CHECKER_TERMINAL PASS\" ", SELF_LOG));
end;

RunProduction := function()
  local producer_cmd, checker_cmd;
  producer_cmd := Concatenation("python ", PRODUCER,
    " --mode PRODUCTION --output ", PRODUCTION_OUT,
    " --manifest ci/in/d972_r07_neumann_fox_group_like_gate_v1.manifest.json");
  checker_cmd := Concatenation("python ", CHECKER,
    " --mode PRODUCTION --producer-receipt ", PRODUCTION_OUT,
    " --output ", PROD_CHECK_OUT);
  Exec(Concatenation(producer_cmd, " > ", PROD_LOG));
  Exec(Concatenation(checker_cmd, " >> ", PROD_LOG));
  Exec(Concatenation("findstr /R /C:\"R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_PRODUCER_TERMINAL UNKNOWN_INPUT\|R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_PRODUCER_TERMINAL UNKNOWN_RESOURCE\|R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_PRODUCER_TERMINAL FAIL\|R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_PRODUCER_TERMINAL PASS\" ", PROD_LOG));
  Exec(Concatenation("findstr /R /C:\"R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_CHECKER_TERMINAL UNKNOWN_INPUT\|R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_CHECKER_TERMINAL UNKNOWN_RESOURCE\|R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_CHECKER_TERMINAL FAIL\|R07_NEUMANN_FOX_GROUP_LIKE_GATE_V1_CHECKER_TERMINAL PASS\" ", PROD_LOG));
end;

RunSelfTest();
RunProduction();
Print(SENTINEL, "\n");
