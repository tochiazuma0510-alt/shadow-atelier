Read("search/probe/hsp7_mainrun/predicate_lib_laneV_cf.g");
r1 := SelfTestCF_Main();;
Print("Main: ok=", r1.ok, " mismatches=", r1.mismatches, " / ", r1.total, "\n");
r2 := SelfTestCF_Control();;
Print("Control: ok=", r2.ok, " mismatches=", r2.mismatches, " / ", r2.total, "\n");
QUIT;
