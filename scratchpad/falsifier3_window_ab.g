## falsifier 3rd pass probe 3: window-level A/B of the multiplication-order
## convention, on the 5 pre-registered calibration windows, both seeds.
## A = drophunt_checker_producer_v3.g's order (GAP-direct)
## B = search/wall-miner-v4.g CorrectedShadows order (AbstractProd = reversal),
##     which spec v2 (scratchpad/fib_ruling_and_fibre_checker_spec_v2.md) SS3 R-0
##     designates as the IMPLEMENTATION AUTHORITY.
Read("search/drophunt_checker_producer_v3.g");;
if LoadPackage("lins") <> true then Error("FW: LINS load failed"); fi;;

FWSearch := LowIndexNormalSubgroupsSearch(DCP3B3, 100);;
FWNodes := ComputedNormalSubgroups(FWSearch);;

FWTargets := [
  rec(bIndex:=96, expKord:=18, expF2:=2, label:="cheap1_fib2"),
  rec(bIndex:=12, expKord:=18, expF2:=3, label:="cheap2_fib3"),
  rec(bIndex:=18, expKord:=18, expF2:=3, label:="cheap3_fib3"),
  rec(bIndex:=3,  expKord:=18, expF2:=3, label:="L3_fib3_K2ingredient"),
  rec(bIndex:=48, expKord:=36, expF2:=2, label:="fib4_kordvalidated")
];;

## count valid candidates under a given (w-placement, product-order) variant
FWCount := function(qrec, seed, variant)
  local JF, Hl, cos, mC, n, m, p, u, w, ta, lhs, ok;
  JF := DCP3EvalWord(seed.letters, qrec.JX, qrec.JY, Identity(qrec.G));;
  Hl := Elements(qrec.H);;
  cos := List(Hl, h -> JF * h);;
  mC := List([0..(qrec.K_ord/qrec.M_ord)-1], t -> seed.m_seed + qrec.M_ord*t);;
  n := 0;;
  for m in mC do
    for p in cos do
      u := 2*m+1;;
      if Gcd(u, qrec.K_ord) <> 1 then continue; fi;
      if not (p in qrec.D) then continue; fi;
      ## (i) is order-insensitive (f*th(f)=1 <=> th(f)*f=1); keep as-is
      if p * Image(qrec.thetaHom, p) <> Identity(qrec.A) then continue; fi;
      if variant = "A_producer_v3" then
        w := qrec.JY^m * p;
        lhs := Image(qrec.tauHom, Image(qrec.tauHom, w)) * Image(qrec.tauHom, w) * w;
        ok := (lhs = qrec.JC^m) and
              (Size(Group(qrec.JX^u, p^-1*qrec.JY^u*p)) = Size(qrec.G));
      elif variant = "B_authority" then
        w := p * qrec.JY^m;
        lhs := w * Image(qrec.tauHom, w) * Image(qrec.tauHom, Image(qrec.tauHom, w));
        ok := (lhs = qrec.JC^m) and
              (Size(Group(qrec.JX^u, p*qrec.JY^u*p^-1)) = Size(qrec.G));
      else
        w := qrec.JY^m * p;
        lhs := w * Image(qrec.tauHom, w) * Image(qrec.tauHom, Image(qrec.tauHom, w));
        ok := (lhs = qrec.JC^m) and
              (Size(Group(qrec.JX^u, p^-1*qrec.JY^u*p)) = Size(qrec.G));
      fi;
      if ok then n := n + 1; fi;
    od;
  od;
  return n;
end;;

for FWTgt in FWTargets do
  FWM := Filtered(FWNodes, nn -> Index(nn) = FWTgt.bIndex);;
  for FWNode in FWM do
    FWQ := DCP3BuildWindow(Grp(FWNode));;
    if FWQ.K_ord = FWTgt.expKord and FWQ.F2 = FWTgt.expF2 then
      for FWSeed in DCP3Seeds do
        Print("FW ", FWTgt.label, " seed=", FWSeed.name,
          " c_in_K=", FWQ.c_in_K, " F3=", FWQ.F3,
          " | A_producer_v3=", FWCount(FWQ, FWSeed, "A_producer_v3"),
          " | B_authority=", FWCount(FWQ, FWSeed, "B_authority"),
          " | C_mixed=", FWCount(FWQ, FWSeed, "C_mixed"), "\n");
      od;
      break;
    fi;
  od;
od;
Print("FW_DONE\n");
QUIT;
