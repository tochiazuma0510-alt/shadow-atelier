## scratchpad/koubou83_weak_depth0_v1.g -- (1) weak/depth-0 survival search (commander instruction
## 2026-08-22): for each window's C6 representatives (order-2 elt + one order-3 elt, m=0),
## brute-force search over w in PN (all 192 elements, "depth-0 neighborhood") whether f*w
## satisfies BOTH (3.3) H_theta=1 and (3.4) H_tau(0,f*w)=c^0=1 exactly (word-level construction
## throughout, per GUARD-C). verdict: SURVIVES (solution found) / NO_SOLUTION_IN_W (no claim of
## fakeness -- never printed as "fake").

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

ReduceWord := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then Remove(out, Length(out)); else Add(out, l); fi;
  od;
  return out;
end;;
ThetaWord := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Add(out, 2); elif l = -1 then Add(out, -2);
    elif l = 2 then Add(out, 1); elif l = -2 then Add(out, -1);
    else Error("bad letter ", l); fi;
  od;
  return ReduceWord(out);
end;;
TauSubst := function(l)
  if l = 1 then return [2]; elif l = -1 then return [-2];
  elif l = 2 then return [-1, -2]; elif l = -2 then return [2, 1];
  else Error("bad letter ", l); fi;
end;;
TauWord := function(w)
  local out, l;
  out := [];
  for l in w do Append(out, TauSubst(l)); od;
  return ReduceWord(out);
end;;
EvalWordInGroup := function(w, xelt, yelt)
  local acc, l;
  acc := xelt^0;
  for l in w do
    if l = 1 then acc := acc * xelt; elif l = -1 then acc := acc * xelt^-1;
    elif l = 2 then acc := acc * yelt; elif l = -2 then acc := acc * yelt^-1;
    else Error("bad letter ", l); fi;
  od;
  return acc;
end;;

## (3.3)/(3.4) check on an arbitrary h in PN (m fixed to 0 here since reps are m=0)
CheckHexagon := function(W, freeEpi, h, m)
  local hword, Htheta, gword, tau1, tau2, gElt, tau1Elt, tau2Elt, Htau, target;
  hword := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(freeEpi, h)));;
  Htheta := AbstractProd([h, EvalWordInGroup(ThetaWord(hword), W.x, W.y)]);;
  if m >= 0 then
    gword := ReduceWord(Concatenation(ListWithIdenticalEntries(m, 2), hword));;
  else
    gword := ReduceWord(Concatenation(ListWithIdenticalEntries(-m, -2), hword));;
  fi;
  tau1 := TauWord(gword);;  tau2 := TauWord(tau1);;
  gElt := EvalWordInGroup(gword, W.x, W.y);;
  tau1Elt := EvalWordInGroup(tau1, W.x, W.y);;
  tau2Elt := EvalWordInGroup(tau2, W.x, W.y);;
  Htau := AbstractProd([tau2Elt, tau1Elt, gElt]);;
  target := W.c^m;;
  return (Htheta = Identity(W.Bq)) and (Htau = target);;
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
  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  u1Elts := Filtered(corr, sh -> 2*sh[1]+1 = 1);;  # m=0 kernel elements

  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;

  ## rebuild (3.53) table on the 6 kernel elts to get true orders and pick reps
  fvals := List(u1Elts, sh -> sh[2]);;
  psis := List(fvals, ff -> GroupHomomorphismByImages(W.PN, W.PN, [W.x, W.y],
                                                       [W.x, AbstractProd([ff^-1, W.y, ff])]));;
  n := Length(fvals);;
  table := List([1..n], i -> List([1..n], j -> AbstractProd([fvals[i], Image(psis[i], fvals[j])])));;
  idxTable := List(table, row -> List(row, v -> Position(fvals, v)));;
  orders := [];;
  for i in [1..n] do
    acc := i;;  cnt := 1;;
    while acc <> 1 do acc := idxTable[acc][i];; cnt := cnt + 1;; od;
    Add(orders, cnt);;
  od;;
  order2pos := Position(orders, 2);;
  order3pos := Position(orders, 3);;
  order2f := fvals[order2pos];;
  order3f := fvals[order3pos];;

  Print("\n============ window ", rec1.id, " ============\n");
  Print("orders=", orders, " order2_idx=", order2pos, " order3_idx=", order3pos, "\n");

  allPNelts := Elements(W.PN);;
  for repLabel in ["order2", "order3"] do
    if repLabel = "order2" then f := order2f;; else f := order3f;; fi;
    solFound := fail;;
    for w in allPNelts do
      h := AbstractProd([f, w]);;
      if CheckHexagon(W, freeEpi, h, 0) then
        solFound := w;;
        break;;
      fi;
    od;
    if solFound <> fail then
      Print("  ", repLabel, ": SURVIVES (solution w found in depth-0 neighborhood W=PN)\n");
    else
      Print("  ", repLabel, ": NO_SOLUTION_IN_W (searched all ", Length(allPNelts),
            " elements of PN -- no claim of fakeness)\n");
    fi;
  od;
od;;

Print("\nWEAK_DEPTH0_DONE\n");
