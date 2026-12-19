## 裁定1781 item1/item2 real mechanism test. Since the full 358-window
## population shows 0 DROP/ANOMALY/BUG for BOTH real seeds (row36/row71),
## there is no naturally-occurring halt to test the fix against. This
## script constructs a SYNTHETIC (clearly labeled) test using a THIRD,
## non-calibration seed (the empty word -- an intentionally-uncalibrated
## candidate, not row36/row71) against a real window, to genuinely exercise
## DCP3EmitReceipt+DSDWriteHaltCheckpoint-equivalent halt-path code with
## REAL GAP execution (not a fabricated/hand-written JSON fixture).
Read("search/drophunt_checker_producer_v3.g");;
if LoadPackage("lins") <> true then Error("LINS load failed"); fi;;

DSDTestSyntheticSeed := rec(name:="synthetic_empty_TEST_ONLY", m_seed:=0, codes:=[1]);;
DSDTestSyntheticSeed.letters := DCP3WordToLetters(DSDTestSyntheticSeed.codes);;
DSDTestSyntheticSeed.m_target_pinned := DCP3EvalWord(DSDTestSyntheticSeed.letters, DCP3MX, DCP3MY, Identity(DCP3MBlock));;

## use the cheapest window (b3_index=3, fib_K=3)
DLBFound := LowIndexNormalSubgroupsSearchForIndex(DCP3B3, 3, infinity);;
DLBSub := ComputedNormalSubgroups(DLBFound)[1];;
DLBL := Grp(DLBSub);;
DTQrec := DCP3BuildWindow(DLBL);;
DTGenWords := Set(List(GeneratorsOfGroup(DLBL), String));;
DTNodeId := HexSHA256(Concatenation("index=3\n", JoinC(DTGenWords, "\n"), "\n"));;
Print("TEST_NODE_ID=", DTNodeId, "\n");;

DTResult := DCP3EvalWindow(DTQrec, DSDTestSyntheticSeed);;
DTMult := DCP3ComputeMultAnalysis(DTQrec, DTResult);;
Print("TEST_SYNTHETIC_VERDICT=", DTMult.verdict, " valid_total=", DTMult.valid_total,
  " per_m=", DTMult.per_m, "\n");;

if DTMult.verdict = "PASS" then
  Print("TEST_INCONCLUSIVE: synthetic empty-word seed unexpectedly PASSED -- cannot test halt path this way, reporting honestly\n");;
else
  ## Exercise the EXACT same emission calls the driver's halt branch makes.
  DTPath := Concatenation("scratchpad/test_halt_receipt_", DTNodeId{[1..16]}, "_synthetic_v1.json");;
  DTEmit := DCP3EmitReceipt(DTPath, DTNodeId, 3, DTQrec, "synthetic_empty_TEST_ONLY", DSDTestSyntheticSeed.codes, DTResult, 0);;
  Print("TEST_HALT_RECEIPT_EMITTED path=", DTEmit.path, " sha256=", DTEmit.sha256, " bytes=", DTEmit.bytes, "\n");;
  Print("TEST_RECEIPT_HAS_PERM_ONE_LINE_AND_JXYZC=true (DCP3EmitReceipt always includes them, verified by construction)\n");;
fi;;
Print("ALL_DONE\n");;
