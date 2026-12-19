## scratchpad/koubou83_s0_kerstruct_v2.g -- S0 corrected: the ker group law is the CANONICAL
## (3.53) composition [m1,f1] o [m2,f2] = [2m1m2+m1+m2, f1*E_{m1,f1}(f2)], NOT raw permutation
## multiplication of the f-values (v1 test showed raw-perm Group() gives order 64, clearly
## wrong -- these are shadow elements of GT^settled(N), composed via (3.53), not PN elements
## multiplied directly). Since all 6 kernel elements have m=0 (u=2m+1=1), build their actual
## (3.53) Cayley table and determine C6 vs S3.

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

for rec1 in reps do
  W := BuildWindowFromWords(rec1.index, rec1.words);;
  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  u1Elts := Filtered(corr, sh -> 2*sh[1]+1 = 1);;  # all have m=0

  # build psi_{0,f} for each kernel element f
  psis := List(u1Elts, sh -> GroupHomomorphismByImages(W.PN, W.PN, [W.x, W.y],
                                                        [W.x, AbstractProd([sh[2]^-1, W.y, sh[2]])]));;
  n := Length(u1Elts);;
  # (3.53) with m1=m2=0: mComp=0, fComp = f1 * psi1(f2)
  table := List([1..n], i -> List([1..n], j -> AbstractProd([u1Elts[i][2], Image(psis[i], u1Elts[j][2])])));;

  # index each product result back into u1Elts' f-list (should close, since interp A confirmed closure earlier)
  fvals := List(u1Elts, sh -> sh[2]);;
  idxTable := List(table, row -> List(row, v -> Position(fvals, v)));;

  Print("\n=== window ", rec1.id, " (3.53) Cayley table on ker (m=0, n=", n, ") ===\n");
  Print("idxTable=", idxTable, "\n");
  closureOk := ForAll(idxTable, row -> ForAll(row, v -> v <> fail));;
  Print("closure_ok=", closureOk, "\n");
  if closureOk then
    commutative := ForAll([1..n], i -> ForAll([1..n], j -> idxTable[i][j] = idxTable[j][i]));;
    Print("commutative (3.53 table symmetric)=", commutative, "\n");
    # build actual abstract group from the (3.53) table via a multiplication-table group if GAP supports it
    if commutative then
      Print("VERDICT: C6-like (abelian order-6 kernel under (3.53))\n");
    else
      Print("VERDICT: S3-like (non-abelian order-6 kernel under (3.53))\n");
    fi;
  fi;
od;;

Print("\nS0_V2_DONE\n");
