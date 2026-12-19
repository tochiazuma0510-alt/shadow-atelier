## item 4 (裁定1773 GO条件4): run the b3_index=5 window (fib_K=25, degree=41,
## K_ord=90, F2_ratio=5, F1=K_ord/M_ord=5 -- the FIRST frozen window with
## F1>1, i.e. more than one m-residue class) through DCP3EvalWindow for real,
## to demonstrate the sweep predicate genuinely evaluates JC^m for m != 0
## (all previously-run windows had K_ord=M_ord=18, i.e. F1=1, so only m=0 was
## ever tested and JC^0=identity trivially -- the hex311 RHS's nontrivial-
## power branch of the code was never actually exercised end-to-end before).
Read("search/drophunt_checker_producer_v3.g");;
if LoadPackage("lins") <> true then Error("item4: LINS load failed"); fi;;
DLBFound := LowIndexNormalSubgroupsSearchForIndex(DCP3B3, 5, infinity);;
DLBSubs := ComputedNormalSubgroups(DLBFound);;
Print("ITEM4_FOUND_SUBGROUPS_AT_INDEX5=", Length(DLBSubs), "\n");;
DLBSub := DLBSubs[1];;
DLBL := Grp(DLBSub);;
DLBQrec := DCP3BuildWindow(DLBL);;
DLBGenWords := Set(List(GeneratorsOfGroup(DLBL), String));;
DLBNodeId := HexSHA256(Concatenation("index=5\n", JoinC(DLBGenWords, "\n"), "\n"));;
Print("ITEM4_NODE_ID=", DLBNodeId, "\n");;
Print("ITEM4_EXPECTED_NODE_ID=0f4dcbc35781e157e9904500deb3e2c579507f9097efcc8392131a4251672706\n");;
Print("ITEM4_NODE_ID_MATCH=", DLBNodeId = "0f4dcbc35781e157e9904500deb3e2c579507f9097efcc8392131a4251672706", "\n");;
Print("ITEM4_K_ORD=", DLBQrec.K_ord, " F2=", DLBQrec.F2, " degree=", DCP3MDegree+DLBQrec.degL, "\n");;

## Directly verify JC has nontrivial powers at the m-values this window will
## actually test (m in {0,18,36,54,72}), BEFORE running the predicate --
## this is the concrete claim item 4 asks to be demonstrated.
DLBJcPowers := List([0,18,36,54,72], m -> DLBQrec.JC^m = Identity(DLBQrec.A));;
Print("ITEM4_JC_POW_M_IS_IDENTITY(m=0,18,36,54,72)=", DLBJcPowers, "\n");;

DLBResult := DCP3EvalWindow(DLBQrec, DCP3Seeds[1]);;   # row36
Print("ITEM4_MODE_A_ROW36 valid=", DLBResult.valid_count, " evaluated=", DLBResult.evaluated_count, "\n");;
for DLBRow in DLBResult.rows do
  Print("ITEM4_ROW m=", DLBRow.m, " charming=", DLBRow.charming, " hex310=", DLBRow.hex310,
    " hex311=", DLBRow.hex311, " onto=", DLBRow.onto, " verdict=", DLBRow.verdict,
    " JCpow_m_eq_id=", (DLBQrec.JC^DLBRow.m = Identity(DLBQrec.A)), "\n");;
od;;

DLBResultB := DCP3EvalWindow(DLBQrec, DCP3Seeds[2]);;   # row71
Print("ITEM4_MODE_B_ROW71 valid=", DLBResultB.valid_count, " evaluated=", DLBResultB.evaluated_count, "\n");;

DLBEmitA := DCP3EmitReceipt("search/certs/drophunt_item4_b3index5_row36_v1_20260829.json",
  DLBNodeId, 5, DLBQrec, "row36", DCP3Seeds[1].codes, DLBResult, 0);;
DLBEmitB := DCP3EmitReceipt("search/certs/drophunt_item4_b3index5_row71_v1_20260829.json",
  DLBNodeId, 5, DLBQrec, "row71", DCP3Seeds[2].codes, DLBResultB, 0);;
Print("ITEM4_RECEIPTS pathA=", DLBEmitA.path, " sha256A=", DLBEmitA.sha256,
  " pathB=", DLBEmitB.path, " sha256B=", DLBEmitB.sha256, "\n");;
Print("ALL_DONE\n");;
