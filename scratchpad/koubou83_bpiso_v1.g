## scratchpad/koubou83_bpiso_v1.g -- BP-ISO measurement (commander instruction 2026-08-22)
## Targets: [1152,154161], [1152,154163] (the 2 isolated windows, |X|=48 both, confirmed
## interpretation A). Measurement 1: N_ord candidates (orders of the various marked
## generators, to identify which matches the mathematician's N_ord concept -- phi(N_ord)
## should equal 48 if the prediction phi(N_ord)=48,N_ord=144 is right).
## Measurement 2: #{distinct u} among the 48 settled elements (kernel = 48/#{u}).
## Measurement 3 (if ker!=1): prime-factor the kernel size + list the u=1 settled elements.

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");
Read("search/iso_census83_deep15_data.g");

MakeWindow := function(s1, s2)
  local xx, yy, DD, dd, cc, zz;
  xx := s1^2;  yy := s2^2;
  DD := AbstractProd([s1, s2, s1]);  dd := AbstractProd([s1, s2]);
  cc := DD^2;  zz := AbstractProd([xx, yy])^-1;
  return rec(s1 := s1, s2 := s2, x := xx, y := yy, Dlt := DD, dlt := dd, c := cc, z := zz,
             Bq := Group(s1, s2), PN := Group(xx, yy),
             Nord := Lcm(Order(xx), Order(yy), Order(cc)));
end;;

TT := function(W, g) return AbstractProd([W.dlt, g, W.dlt^-1]); end;;
TH := function(W, g) return AbstractProd([W.Dlt, g, W.Dlt^-1]); end;;
RtOf := function(W, m, f)
  local Wd;
  Wd := AbstractProd([W.y^m, f]);
  return AbstractProd([TT(W, TT(W, Wd)), TT(W, Wd), Wd]);
end;;

CorrectedShadows := function(W, charmingSet)
  local out, f, m, u;
  out := [];
  for f in Elements(DerivedSubgroup(W.PN)) do
    if AbstractProd([f, TH(W, f)]) <> Identity(W.Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m + 1;
      if RtOf(W, m, f) <> W.c^m then continue; fi;
      if Size(Group(W.x^u, AbstractProd([f^-1, W.y^u, f]))) <> Size(W.PN) then continue; fi;
      Add(out, [m, f]);
    od;
  od;
  return Set(out);
end;;

BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

BuildWindowFromWords := function(indexExpected, words)
  local genElts, N, idxOk, isNormal, hm, Gimg, isoQ, s1, s2;
  genElts := List(words, w -> EvalString(w));;
  N := Subgroup(B3, genElts);;
  idxOk := (Index(B3, N) = indexExpected);;
  isNormal := IsNormal(B3, N);;
  if not (idxOk and isNormal) then
    Error("BuildWindowFromWords: index/normality mismatch, idx_ok=", idxOk, " is_normal=", isNormal);
  fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return MakeWindow(s1, s2);;
end;;

targets := [154161, 154163];;
seenIds := [];;
reps := [];;
for rec1 in DEEP15 do
  if rec1.id[1] = 1152 and (rec1.id[2] in targets) and not (rec1.id in seenIds) then
    Add(seenIds, rec1.id);
    Add(reps, rec1);
  fi;
od;;
Print("n_target_windows=", Length(reps), "\n");

for rec1 in reps do
  W := BuildWindowFromWords(rec1.index, rec1.words);;
  Print("\n=== window ", rec1.id, " ===\n");
  Print("|Bq|=", Size(W.Bq), " |PN|=", Size(W.PN), "\n");
  Print("Order(s1)=", Order(W.s1), " Order(s2)=", Order(W.s2), "\n");
  Print("Order(x=s1^2)=", Order(W.x), " Order(y=s2^2)=", Order(W.y), "\n");
  Print("Order(Dlt)=", Order(W.Dlt), " Order(dlt)=", Order(W.dlt), "\n");
  Print("Order(c=Dlt^2)=", Order(W.c), " Order(z)=", Order(W.z), "\n");
  Print("W.Nord(Lcm-based, census field)=", W.Nord, "\n");
  Print("PhiOrderS1=", Phi(Order(W.s1)), " PhiOrderX=", Phi(Order(W.x)), " PhiPNorder=", Phi(Size(W.PN)), " PhiBqOrder=", Phi(Size(W.Bq)), "\n");

  ## measurement 2: distinct u among the settled elements (== all 48 shadows here, all_kernel_trivial=true)
  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  uList := List(corr, sh -> 2*sh[1]+1);;
  distinctU := Set(uList);;
  Print("shadow_total=", Length(corr), " distinct_u_count=", Length(distinctU), " distinct_u_values=", distinctU, "\n");
  Print("|ker| = shadow_total/distinct_u_count = ", Length(corr)/Length(distinctU), "\n");

  ## measurement 3: if ker != 1, list the u=1 (settled) elements' f values (as words not available --
  ## report as permutation images for identification)
  u1Elts := Filtered(corr, sh -> 2*sh[1]+1 = 1);;
  Print("n_u_eq_1_elements=", Length(u1Elts), "\n");
  if Length(u1Elts) > 1 then
    Print("ker_size_factorization=", FactorsInt(Length(u1Elts)), "\n");
    for sh in u1Elts do
      Print("  u1_elt f=", sh[2], "\n");
    od;
  fi;
od;;

Print("\nBPISO_DONE\n");
