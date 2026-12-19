## scratchpad/koubou83_htau_check_v1.g -- CRITICAL CHECK: does a genuine settled kernel
## element f1 (found via the ORIGINAL wall-miner shortcut machinery, TT=Ad(delta)) actually
## satisfy the WORD-LEVEL H_tau(m,f)=tau^2(g)*tau(g)*g = c^m condition (g=y^m*f), using the
## NEW spec's word-level tau (x->y, y->(yx)^-1), NOT the shortcut?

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
  Print("\n============ window ", rec1.id, " ============\n");

  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;

  # test on m=0 kernel elements (u=1) AND on a m!=0 element too, for coverage
  testSet := Concatenation(Filtered(corr, sh -> sh[1] = 0){[1..2]}, Filtered(corr, sh -> sh[1] <> 0){[1..2]});;
  for sh in testSet do
    m := sh[1];;  f := sh[2];;  u := 2*m+1;;
    # g_word: y^m * f, as an explicit x,y-word
    fword := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(freeEpi, f)));;
    gword := ReduceWord(Concatenation(ListWithIdenticalEntries(m, 2), fword));;  # y^m then f -- only valid m>=0 append; handle m via loop
    if m < 0 then
      gword := ReduceWord(Concatenation(ListWithIdenticalEntries(-m, -2), fword));;
    fi;
    tau1 := TauWord(gword);;
    tau2 := TauWord(tau1);;
    # H_tau(m,f) [word-level] = tau2(g) * tau(g) * g, evaluate each piece then multiply in the group
    gElt := EvalWordInGroup(gword, W.x, W.y);;
    tau1Elt := EvalWordInGroup(tau1, W.x, W.y);;
    tau2Elt := EvalWordInGroup(tau2, W.x, W.y);;
    HtauWordLevel := AbstractProd([tau2Elt, tau1Elt, gElt]);;
    target := W.c^m;;
    Print("m=", m, " u=", u, " H_tau_word_level == c^m ? ", (HtauWordLevel = target), "\n");
  od;
od;;

Print("\nHTAU_CHECK_DONE\n");
