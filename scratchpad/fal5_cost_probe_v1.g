## falsifier 5th preflight -- COST PROBE (read-only measurement; writes no
## checkpoint, no lock, no receipt into search/certs). Times the producer's
## per-window predicate on windows from the EXPENSIVE TAIL of the frozen 358
## list, which the 40-window dry run never touched.
Read("search/drophunt_checker_producer_v3.g");;
Read("search/drophunt_frozen_node_list_v1_gap.g");;
DLBWindows := [];; DLBDoneIndices := [];;
Read("search/certs/drophunt_lins_batch_v1_20260829.g");;
FPBById := rec();;
for FPBw in DLBWindows do FPBById.(FPBw.node_id) := FPBw;; od;;

FPBRebuild := function(w)
  local deg, JX, JY, JC, G, A, pi0, H, thetaHom, tauHom;
  deg := w.degree;;
  JX := PermList(w.JX_one_line);; JY := PermList(w.JY_one_line);; JC := PermList(w.JC_one_line);;
  G := Group(JX, JY);; A := Group(JX, JY, JC);;
  pi0 := GroupHomomorphismByImages(G, DCP3MBlock, [JX,JY], [DCP3MX,DCP3MY]);;
  if pi0 = fail then Error("pi0 fail"); fi;
  H := Kernel(pi0);;
  thetaHom := GroupHomomorphismByImages(A, A, [JX,JY,JC], [JY,JX,JC]);;
  tauHom := GroupHomomorphismByImages(A, A, [JX,JY,JC], [JY, JY^-1*JX^-1*JC, JC]);;
  return rec(G:=G, A:=A, JX:=JX, JY:=JY, JC:=JC, degL:=deg-DCP3MDegree, K_ord:=w.K_ord,
    M_ord:=18, F2:=w.F2_ratio, F3:=(w.K_ord/18)*w.F2_ratio, pi0:=pi0, H:=H,
    D:=DerivedSubgroup(G), c_in_K:=false, thetaHom:=thetaHom, tauHom:=tauHom);;
end;;

## indices chosen: 1 (cheapest, control), 100, 200, 307 (max degree 1980,
## F2=81), 353 (max fib_K=100), 358 (fib_K=100, degree 516)
FPBIdx := [1, 100, 200, 307, 353, 358];;
for FPBi in FPBIdx do
  FPBWin := DSDFrozenWindows[FPBi];;
  if not IsBound(FPBById.(FPBWin.node_id)) then
    Print("FPB idx=", FPBi, " NOT_IN_BATCH\n");;
  else
    FPBBw := FPBById.(FPBWin.node_id);;
    FPBt0 := GAPLIB_WallElapsedMs();;
    FPBQ := FPBRebuild(FPBBw);;
    FPBt1 := GAPLIB_WallElapsedMs();;
    FPBRa := DCP3EvalWindow(FPBQ, DCP3Seeds[1]);;
    FPBt2 := GAPLIB_WallElapsedMs();;
    FPBRb := DCP3EvalWindow(FPBQ, DCP3Seeds[2]);;
    FPBt3 := GAPLIB_WallElapsedMs();;
    FPBMa := DCP3ComputeMultAnalysis(FPBQ, FPBRa);;
    FPBMb := DCP3ComputeMultAnalysis(FPBQ, FPBRb);;
    Print("FPB idx=", FPBi, " b3=", FPBWin.b3_index, " K=", FPBWin.K_ord,
      " F2=", FPBWin.F2_ratio, " fib=", FPBWin.fib_K, " deg=", FPBBw.degree,
      " |G|=", Size(FPBQ.G),
      " rebuild_ms=", FPBt1-FPBt0, " evalA_ms=", FPBt2-FPBt1, " evalB_ms=", FPBt3-FPBt2,
      " TOTAL_ms=", FPBt3-FPBt0,
      " verdictA=", FPBMa.verdict, " verdictB=", FPBMb.verdict,
      " per_mA=", FPBMa.per_m, " F1dpA=", FPBMa.F1_double_prime, "\n");;
  fi;;
od;;
Print("FPB_ALL_DONE\n");;
