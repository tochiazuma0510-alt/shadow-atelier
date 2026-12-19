## scratchpad/koubou83_fdup_decisive_v1.g -- decisive f-duplication test (commander instruction
## 2026-08-22, mathematician spec): for each window, for pairs (m,f1),(m,f2) sharing the same m
## (hence same u), test whether f1*f2^-1 centralizes y^u (equivalently whether psi_{m,f1} and
## psi_{m,f2} are literally the SAME map on PN -- "trivial image" = interpretation B (duplicate
## record), "nontrivial" = interpretation A (genuinely distinct shadow)).
## Auxiliary test: build the (3.53) composition table on the settled subset (interpretation A,
## raw (m,f) pairs) and check group closure (does composing two settled elements via (3.53)
## always land back in the settled set?).
##
## Reuses verbatim: MakeWindow/TT/TH/RtOf/CorrectedShadows/BuildWindowFromWords from
## search/iso_census83_deep15_v1.g (same (F2) commutation-rule machinery, NOT re-derived).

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

## dedupe DEEP15 by id_group -- first occurrence per distinct group
seenIds := [];;
reps := [];;
for rec1 in DEEP15 do
  if not (rec1.id in seenIds) then
    Add(seenIds, rec1.id);
    Add(reps, rec1);
  fi;
od;;
Print("n_distinct_window_groups=", Length(reps), "\n");

results := [];;
for rec1 in reps do
  W := BuildWindowFromWords(rec1.index, rec1.words);;
  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;

  ## settled subset (interpretation A: raw distinct (m,f) pairs with well_defined+kernel_trivial)
  settledA := [];;
  psiCache := rec();;
  for sh in corr do
    m := sh[1];;  u := 2*m+1;;  f := sh[2];;
    psi := GroupHomomorphismByImages(W.PN, W.PN, [W.x, W.y], [W.x^u, AbstractProd([f^-1, W.y^u, f])]);;
    if psi <> fail then
      if Size(Kernel(psi)) = 1 then
        Add(settledA, [m, f, psi]);
      fi;
    fi;
  od;;

  ## group settledA by m
  msSeen := [];;
  fGroups := [];;
  for trip in settledA do
    pos := Position(msSeen, trip[1]);;
    if pos = fail then
      Add(msSeen, trip[1]);
      Add(fGroups, [trip]);
    else
      Add(fGroups[pos], trip);
    fi;
  od;;

  ## decisive test: for each m-group with >=2 f's, check ALL pairs f1,f2: does f1*f2^-1
  ## centralize y^u (i.e. do psi1, psi2 coincide as maps)?
  nPairsTested := 0;;  nTrivialImage := 0;;  nNontrivialImage := 0;;
  sameMapCount := 0;;  diffMapCount := 0;;
  for grp in fGroups do
    if Length(grp) >= 2 then
      for i in [1 .. Length(grp)-1] do
        for j in [i+1 .. Length(grp)] do
          f1 := grp[i][2];;  f2 := grp[j][2];;  u := 2*grp[i][1]+1;;
          w := AbstractProd([f1, f2^-1]);;
          isCentral := (AbstractProd([w, W.y^u, w^-1]) = W.y^u);;
          nPairsTested := nPairsTested + 1;;
          if isCentral then nTrivialImage := nTrivialImage + 1;; else nNontrivialImage := nNontrivialImage + 1;; fi;
          ## direct map-equality cross-check (should agree with centralizer test)
          if Image(grp[i][3], W.y) = Image(grp[j][3], W.y) then
            sameMapCount := sameMapCount + 1;;
          else
            diffMapCount := diffMapCount + 1;;
          fi;
        od;
      od;
    fi;
  od;;

  ## auxiliary test: (3.53) composition closure on settledA (interpretation A elements)
  nClosurePairsTested := 0;;  nClosureOk := 0;;  nClosureFail := 0;;
  settledPairsOnly := List(settledA, t -> [t[1], t[2]]);;
  for t1 in settledA do
    for t2 in settledA do
      m1 := t1[1];;  f1 := t1[2];;  psi1 := t1[3];;
      m2 := t2[1];;  f2 := t2[2];;
      mComp := (2*m1*m2 + m1 + m2) mod W.Nord;;
      fComp := AbstractProd([f1, Image(psi1, f2)]);;
      inSettled := ([mComp, fComp] in settledPairsOnly);;
      nClosurePairsTested := nClosurePairsTested + 1;;
      if inSettled then nClosureOk := nClosureOk + 1;; else nClosureFail := nClosureFail + 1;; fi;
    od;
  od;;

  Print("[", rec1.id, "] |settledA|=", Length(settledA),
        " nPairsTested(fdup)=", nPairsTested, " trivial_image(centralizes)=", nTrivialImage,
        " nontrivial_image=", nNontrivialImage,
        " sameMapCount=", sameMapCount, " diffMapCount=", diffMapCount,
        " closure_pairs=", nClosurePairsTested, " closure_ok=", nClosureOk, " closure_fail=", nClosureFail, "\n");

  Add(results, rec(id:=rec1.id, n_settledA:=Length(settledA), n_pairs_tested:=nPairsTested,
                    n_trivial_image:=nTrivialImage, n_nontrivial_image:=nNontrivialImage,
                    n_same_map:=sameMapCount, n_diff_map:=diffMapCount,
                    n_closure_pairs:=nClosurePairsTested, n_closure_ok:=nClosureOk, n_closure_fail:=nClosureFail));
od;;

Print("\nDONE_ALL_WINDOWS\n");
