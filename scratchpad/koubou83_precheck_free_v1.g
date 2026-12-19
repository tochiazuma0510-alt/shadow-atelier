## scratchpad/koubou83_precheck_free_v1.g -- PRECHECK-FREE (commander instruction 2026-08-22,
## mathematician's corrected spec, discarding the earlier theta_*/tau_* linearization attempts).
##
## For each of the 4 representatives (order-2, order-3, x2 windows), build
##   R1(m,f) = [sigma1^u f^-1 sigma2^u f] . [f^-1 sigma1 sigma2 x12^{-m} c^m]^-1
##   R2(m,f) = [f^-1 sigma2^u f sigma1^u] . [sigma2 sigma1 x23^{-m} c^m f]^-1
## as EXPLICIT WORDS in the free letters {1=sigma1, -1, 2=sigma2, -2} (NOT evaluated in any
## group -- x12=sigma1^2, x23=sigma2^2, c=(sigma1 sigma2 sigma1)^2, and f is expressed as a
## sigma1,sigma2-word by first getting its x,y-word via EpimorphismFromFreeGroup(PN) and then
## substituting x->[1,1], y->[2,2]), then perform FREE REDUCTION ONLY (cancel adjacent inverse
## letter pairs -- no group relation of any kind imposed) and check if the result is the empty
## word. TRUE = universal (free-group-level) identity = survives at every possible depth/
## refinement = hexagon-based fake-judgment is impossible for that element.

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
  if not (idxOk and isNormal) then Error("mismatch"); fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return MakeWindow(s1, s2);;
end;;

FreeReduce := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then Remove(out, Length(out)); else Add(out, l); fi;
  od;
  return out;
end;;

## substitute an x,y-word (1=x,-1,2=y,-2) into a sigma1,sigma2-word (1=sigma1,-1,2=sigma2,-2),
## using x=sigma1^2, y=sigma2^2 (so x -> [1,1], x^-1 -> [-1,-1], y -> [2,2], y^-1 -> [-2,-2]).
SubstXYtoSigma := function(xyword)
  local out, l;
  out := [];
  for l in xyword do
    if l = 1 then Append(out, [1,1]);
    elif l = -1 then Append(out, [-1,-1]);
    elif l = 2 then Append(out, [2,2]);
    elif l = -2 then Append(out, [-2,-2]);
    else Error("bad letter ", l);
    fi;
  od;
  return out;;
end;;

InvWordLetters := function(w)
  return List(Reversed(w), l -> -l);;
end;;

## explicit word (in sigma1,sigma2 letters) for c = (sigma1 sigma2 sigma1)^2
CWordLetters := function()
  return [1,2,1,1,2,1];;
end;;

targets := [154161, 154163];;
seenIds := [];;
reps := [];;
for rec1 in DEEP15 do
  if rec1.id[1] = 1152 and (rec1.id[2] in targets) and not (rec1.id in seenIds) then
    Add(seenIds, rec1.id); Add(reps, rec1);
  fi;
od;;

for rec1 in reps do
  W := BuildWindowFromWords(rec1.index, rec1.words);;
  Print("\n============ window ", rec1.id, " ============\n");
  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;

  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  u1Elts := Filtered(corr, sh -> 2*sh[1]+1 = 1);;
  fvals := List(u1Elts, sh -> sh[2]);;
  psis := List(fvals, ff -> GroupHomomorphismByImages(W.PN, W.PN, [W.x, W.y],
                                                       [W.x, AbstractProd([ff^-1, W.y, ff])]));;
  n6 := Length(fvals);;
  table := List([1..n6], i -> List([1..n6], j -> AbstractProd([fvals[i], Image(psis[i], fvals[j])])));;
  idxTable := List(table, row -> List(row, v -> Position(fvals, v)));;
  orders := [];;
  for i in [1..n6] do
    acc := i;;  cnt := 1;;
    while acc <> 1 do acc := idxTable[acc][i];; cnt := cnt + 1;; od;
    Add(orders, cnt);;
  od;;
  order2pos := Position(orders, 2);;  order3pos := Position(orders, 3);;

  for repLabel in ["order2", "order3"] do
    if repLabel = "order2" then f := fvals[order2pos];; else f := fvals[order3pos];; fi;
    m := 0;;  u := 2*m+1;;   # our representatives are all m=0 kernel elements
    fxy := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(freeEpi, f)));;
    fSigma := SubstXYtoSigma(fxy);;
    fSigmaInv := InvWordLetters(fSigma);;
    x12Sigma := [1,1];;  x12SigmaInv := [-1,-1];;  # x12^{-m}: m=0 -> empty anyway
    x23Sigma := [2,2];;
    cSigma := CWordLetters();;
    cSigmaInv := InvWordLetters(cSigma);;

    ## R1 = [sigma1^u f^-1 sigma2^u f] . [f^-1 sigma1 sigma2 x12^{-m} c^m]^-1
    sigma1u := ListWithIdenticalEntries(u, 1);;   # u>=1 always here (u=1)
    sigma2u := ListWithIdenticalEntries(u, 2);;
    lhs1 := Concatenation(sigma1u, fSigmaInv, sigma2u, fSigma);;
    ## m=0 -> x12^{-m}=[] , c^m=[]
    rhs1 := Concatenation(fSigmaInv, [1], [2]);;   # sigma1 sigma2 (x12^0 c^0 = empty)
    R1 := FreeReduce(Concatenation(lhs1, InvWordLetters(rhs1)));;

    ## R2 = [f^-1 sigma2^u f sigma1^u] . [sigma2 sigma1 x23^{-m} c^m f]^-1
    lhs2 := Concatenation(fSigmaInv, sigma2u, fSigma, sigma1u);;
    rhs2 := Concatenation([2], [1], fSigma);;   # sigma2 sigma1 (x23^0 c^0 = empty) f
    R2 := FreeReduce(Concatenation(lhs2, InvWordLetters(rhs2)));;

    Print("  ", repLabel, " (m=", m, ", u=", u, "): |R1|_reduced=", Length(R1),
          " R1_is_empty(free)=", (R1 = []), "  |R2|_reduced=", Length(R2),
          " R2_is_empty(free)=", (R2 = []), "\n");
  od;
od;;

Print("\nPRECHECK_FREE_DONE\n");
