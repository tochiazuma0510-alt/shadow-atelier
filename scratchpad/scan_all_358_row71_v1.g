## Scan ALL 358 windows (Mode A only, cheap per falsifier's <1min/358
## measurement) to find a REAL DROP/ANOMALY/BUG case among the full
## population, for testing the halt-receipt-emission fix on genuine data
## (none of the cheapest 40 by fib_K halt under the 1776 lattice).
Read("search/drophunt_checker_producer_v3.g");;
Read("search/drophunt_frozen_node_list_v1_gap.g");;
DLBWindows := [];; DLBDoneIndices := [];;
Read("search/certs/drophunt_lins_batch_v1_20260829.g");;
DSDBatchByNodeId := rec();;
for DSDW in DLBWindows do DSDBatchByNodeId.(DSDW.node_id) := DSDW;; od;;

DSDRebuildQrec := function(w)
  local deg, JX, JY, JC, G, A, pi0, H, thetaHom, tauHom;
  deg := w.degree;;
  JX := PermList(w.JX_one_line);; JY := PermList(w.JY_one_line);; JC := PermList(w.JC_one_line);;
  G := Group(JX, JY);; A := Group(JX, JY, JC);;
  pi0 := GroupHomomorphismByImages(G, DCP3MBlock, [JX,JY], [DCP3MX,DCP3MY]);;
  H := Kernel(pi0);;
  thetaHom := GroupHomomorphismByImages(A, A, [JX,JY,JC], [JY,JX,JC]);;
  tauHom := GroupHomomorphismByImages(A, A, [JX,JY,JC], [JY, JY^-1*JX^-1*JC, JC]);;
  return rec(G:=G, A:=A, JX:=JX, JY:=JY, JC:=JC, degL:=deg-DCP3MDegree, K_ord:=w.K_ord,
    M_ord:=18, F2:=w.F2_ratio, F3:=(w.K_ord/18)*w.F2_ratio, pi0:=pi0, H:=H, D:=DerivedSubgroup(G),
    c_in_K:=(JC=Identity(A)), thetaHom:=thetaHom, tauHom:=tauHom);;
end;;

DSDT0 := GAPLIB_WallElapsedMs();;
DSDFoundHalts := [];;
for DSDIdx in [1..Length(DSDFrozenWindows)] do
  DSDWin := DSDFrozenWindows[DSDIdx];;
  if DSDWin.b3_index > 2000 - 36 then continue; fi;;
  if not IsBound(DSDBatchByNodeId.(DSDWin.node_id)) then continue; fi;;
  DSDQrec := DSDRebuildQrec(DSDBatchByNodeId.(DSDWin.node_id));;
  DSDRes := DCP3EvalWindow(DSDQrec, DCP3Seeds[2]);;
  DSDMult := DCP3ComputeMultAnalysis(DSDQrec, DSDRes);;
  if DSDMult.verdict <> "PASS" then
    Add(DSDFoundHalts, rec(idx:=DSDIdx, node_id:=DSDWin.node_id, b3_index:=DSDWin.b3_index,
      fib_K:=DSDWin.fib_K, verdict:=DSDMult.verdict, mult:=DSDMult));;
    Print("HALT_CANDIDATE_FOUND idx=", DSDIdx, " node_id=", DSDWin.node_id, " b3_index=", DSDWin.b3_index,
      " fib_K=", DSDWin.fib_K, " verdict=", DSDMult.verdict, " lift_m=", DSDMult.lift_m,
      " F1_double_prime=", DSDMult.F1_double_prime, " mult_set=", DSDMult.mult_set, "\n");;
  fi;;
od;;
Print("SCAN_DONE total_scanned=", Length(DSDFrozenWindows), " halts_found=", Length(DSDFoundHalts),
  " elapsed_ms=", GAPLIB_WallElapsedMs()-DSDT0, "\n");;
Print("ALL_DONE\n");;
