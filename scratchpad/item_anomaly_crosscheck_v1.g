## Cross-check: original DCP3BuildWindow(L)-via-LINS path vs. the NEW
## item-2 rebuild-from-stored-permutations path, for the b3_index=12 window
## that produced valid_count=3 > F1'=1 in the 20-window dry run.
Read("search/drophunt_checker_producer_v3.g");;
if LoadPackage("lins") <> true then Error("LINS load failed"); fi;;

DSDRebuildQrec := function(w)
  local deg, JX, JY, JC, G, A, pi0, H, thetaHom, tauHom;
  deg := w.degree;;
  JX := PermList(w.JX_one_line);; JY := PermList(w.JY_one_line);; JC := PermList(w.JC_one_line);;
  G := Group(JX, JY);; A := Group(JX, JY, JC);;
  pi0 := GroupHomomorphismByImages(G, DCP3MBlock, [JX,JY], [DCP3MX,DCP3MY]);;
  if pi0 = fail then Error("pi0 ill-defined"); fi;;
  H := Kernel(pi0);;
  thetaHom := GroupHomomorphismByImages(A, A, [JX,JY,JC], [JY,JX,JC]);;
  tauHom := GroupHomomorphismByImages(A, A, [JX,JY,JC], [JY, JY^-1*JX^-1*JC, JC]);;
  return rec(G:=G, A:=A, JX:=JX, JY:=JY, JC:=JC, degL:=deg-DCP3MDegree, K_ord:=w.K_ord,
    M_ord:=18, F2:=w.F2_ratio, F3:=(w.K_ord/18)*w.F2_ratio, pi0:=pi0, H:=H, D:=DerivedSubgroup(G),
    c_in_K:=(JC=Identity(A)), thetaHom:=thetaHom, tauHom:=tauHom);;
end;;

## Path 1: original, via LINS + DCP3BuildWindow(L)
DLBFound := LowIndexNormalSubgroupsSearchForIndex(DCP3B3, 12, infinity);;
DLBSubs := ComputedNormalSubgroups(DLBFound);;
DLBTargetNodeId := "90cf80d2abcf87fff25063e77dafc4a48c8c4eea74b1d9166774234c99fc812e";;
DLBMatchQrec := fail;;
for DLBSub in DLBSubs do
  DLBL := Grp(DLBSub);;
  DLBQ := DCP3BuildWindow(DLBL);;
  DLBGenWords := Set(List(GeneratorsOfGroup(DLBL), String));;
  DLBNid := HexSHA256(Concatenation("index=12\n", JoinC(DLBGenWords, "\n"), "\n"));;
  if DLBNid = DLBTargetNodeId then DLBMatchQrec := DLBQ; break; fi;;
od;;
if DLBMatchQrec = fail then Error("target node_id not found among b3_index=12 subgroups"); fi;;
Print("PATH1_ORIGINAL_FOUND K_ord=", DLBMatchQrec.K_ord, " F2=", DLBMatchQrec.F2, "\n");;
DLBResult1 := DCP3EvalWindow(DLBMatchQrec, DCP3Seeds[1]);;
Print("PATH1_ORIGINAL_VALID_COUNT=", DLBResult1.valid_count, "\n");;

## Path 2: item-2 rebuild-from-stored-permutations (read from the real batch file)
DLBWindows := [];; DLBDoneIndices := [];;
Read("search/certs/drophunt_lins_batch_v1_20260829.g");;
DLBBatchMatch := First(DLBWindows, w -> w.node_id = DLBTargetNodeId);;
if DLBBatchMatch = fail then Error("target node_id not found in batch file"); fi;;
DLBQrec2 := DSDRebuildQrec(DLBBatchMatch);;
Print("PATH2_REBUILT_FOUND K_ord=", DLBQrec2.K_ord, " F2=", DLBQrec2.F2, "\n");;
DLBResult2 := DCP3EvalWindow(DLBQrec2, DCP3Seeds[1]);;
Print("PATH2_REBUILT_VALID_COUNT=", DLBResult2.valid_count, "\n");;

Print("CROSSCHECK_AGREE=", DLBResult1.valid_count = DLBResult2.valid_count, "\n");;

## Also: are the JX/JY/JC of the two paths literally the SAME permutations
## (not just isomorphic)? A structural sanity check.
Print("JX_SAME=", DLBMatchQrec.JX = DLBQrec2.JX, " JY_SAME=", DLBMatchQrec.JY = DLBQrec2.JY,
  " JC_SAME=", DLBMatchQrec.JC = DLBQrec2.JC, "\n");;

## Are the 3 witnessing candidates genuinely distinct group elements (not a
## row-dedup bug), and do they differ pairwise?
DLBWitnesses := List(Filtered(DLBResult2.rows, r -> r.verdict), r -> r.perm);;
Print("NUM_WITNESSES=", Length(DLBWitnesses), " ALL_DISTINCT=", Length(Set(DLBWitnesses))=Length(DLBWitnesses), "\n");;
Print("ALL_DONE\n");;
