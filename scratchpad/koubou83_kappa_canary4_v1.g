## scratchpad/koubou83_kappa_canary4_v1.g -- mathematician instruction 2026-08-22:
## 1. kappa := ord(cbar in PB3/N) measurement (= Order(W.c), already computed but re-derive
##    cleanly here for the cert).
## 2. canary-4: full (3.3)/(3.4) verbatim check, word-level, on ONE m=0 and ONE m!=0 element,
##    testing whether the target for H_tau should be c^m OR x^{-m}*c^m (the "bookkeeping"
##    hypothesis the mathematician flagged).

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

  ## measurement 1/canary-3: kappa := ord(cbar in Bq=PB3/N)
  kappa := Order(W.c);;
  Print("kappa := Order(c in Bq) = ", kappa, "\n");

  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;

  ## canary-4: one m=0 and one m!=0 element, test H_theta=1 (word-level) and
  ## H_tau =?= c^m  vs  H_tau =?= x^{-m}*c^m  (bookkeeping hypothesis)
  m0elt := Filtered(corr, sh -> sh[1] = 0)[1];;
  mNZelt := Filtered(corr, sh -> sh[1] <> 0)[1];;
  for sh in [m0elt, mNZelt] do
    m := sh[1];;  f := sh[2];;
    fword := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(freeEpi, f)));;

    ## H_theta(f) = f * theta(f), word-level
    Htheta := AbstractProd([f, EvalWordInGroup(ThetaWord(fword), W.x, W.y)]);;
    HthetaOk := (Htheta = Identity(W.Bq));;

    ## H_tau(m,f) = tau^2(g)*tau(g)*g, g = y^m * f, word-level
    if m >= 0 then
      gword := ReduceWord(Concatenation(ListWithIdenticalEntries(m, 2), fword));;
    else
      gword := ReduceWord(Concatenation(ListWithIdenticalEntries(-m, -2), fword));;
    fi;
    tau1 := TauWord(gword);;  tau2 := TauWord(tau1);;
    gElt := EvalWordInGroup(gword, W.x, W.y);;
    tau1Elt := EvalWordInGroup(tau1, W.x, W.y);;
    tau2Elt := EvalWordInGroup(tau2, W.x, W.y);;
    Htau := AbstractProd([tau2Elt, tau1Elt, gElt]);;

    targetPlain := W.c^m;;
    targetBookkeep := AbstractProd([W.x^(-m), W.c^m]);;
    targetBookkeep2 := AbstractProd([W.c^m, W.x^(-m)]);;  # try other side too

    Print("  m=", m, " H_theta==1? ", HthetaOk,
          "  H_tau==c^m? ", (Htau = targetPlain),
          "  H_tau==x^-m*c^m? ", (Htau = targetBookkeep),
          "  H_tau==c^m*x^-m? ", (Htau = targetBookkeep2), "\n");
  od;
od;;

Print("\nKAPPA_CANARY4_DONE\n");
