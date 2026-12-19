## scratchpad/diag_welldef.g -- diagnostic: is well_defined=false in iso_census83_deep15_v1
## a genuine "T_{m,f} is not a homomorphism" fact, or a GroupHomomorphismByImages limitation?
## Uses the SAME (F2) machinery (verbatim) on [1008,521] slot 1 (DEEP15[1]).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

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
    Error("index/normality mismatch");
  fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return MakeWindow(s1, s2);;
end;;

Read("search/iso_census83_deep15_data.g");;
entry := DEEP15[1];;
Print("entry.id = ", entry.id, " entry.index = ", entry.index, "\n");
W := BuildWindowFromWords(entry.index, entry.words);;
Print("|PN|=", Size(W.PN), " Nord=", W.Nord, "\n");

charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
corr := CorrectedShadows(W, charmingSet);;
Print("shadow_total=", Length(corr), "\n");

# classify each shadow: try GroupHomomorphismByImages, record well-defined-ness,
# AND independently double check via a completely different route:
# build the presentation of PN via IsomorphismFpGroupByGenerators([x,y]) and
# check the relators hold under substitution x->genA, y->genB.
fp := IsomorphismFpGroupByGenerators(W.PN, [W.x, W.y]);;
FPG := Image(fp);;
rels := RelatorsOfFpGroup(FPG);;
Print("num relators in presentation = ", Length(rels), "\n");
FreeF := FreeGroupOfFpGroup(FPG);;
fx := FreeF.1;;  fy := FreeF.2;;
relsFree := List(rels, r -> UnderlyingElement(r));;

CheckRelatorsHold := function(genA, genB)
  local r, w, ok;
  ok := true;
  for r in relsFree do
    w := MappedWord(r, [fx,fy], [genA, genB]);;
    if w <> Identity(W.PN) then ok := false; break; fi;
  od;
  return ok;
end;;

failCount := 0;;  wellDefCount := 0;;
mismatchCount := 0;;  # where GroupHomomorphismByImages says fail/ok but relator check disagrees
sampleFailIdx := fail;;
i := 0;;
for sh in corr do
  i := i + 1;;
  m := sh[1];;  u := 2*m+1;;  f := sh[2];;
  genA := W.x^u;;  genB := AbstractProd([f^-1, W.y^u, f]);;
  psi := GroupHomomorphismByImages(W.PN, W.PN, [W.x, W.y], [genA, genB]);;
  relOk := CheckRelatorsHold(genA, genB);;
  if psi = fail then
    failCount := failCount + 1;;
    if sampleFailIdx = fail then sampleFailIdx := i; fi;
    if relOk then
      Print("  [MISMATCH] shadow #", i, " m=", m, ": GroupHomomorphismByImages=fail BUT relator check says well-defined!\n");
      mismatchCount := mismatchCount + 1;;
    fi;
  else
    wellDefCount := wellDefCount + 1;;
    if not relOk then
      Print("  [MISMATCH] shadow #", i, " m=", m, ": GroupHomomorphismByImages=OK BUT relator check says NOT well-defined!\n");
      mismatchCount := mismatchCount + 1;;
    fi;
  fi;
od;;
Print("GHI-fail count=", failCount, " GHI-welldef count=", wellDefCount, " mismatch(GHI vs relator-check)=", mismatchCount, "\n");
QUIT;
