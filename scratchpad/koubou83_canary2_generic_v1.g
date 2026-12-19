## scratchpad/koubou83_canary2_generic_v1.g -- canary-2 re-test on GENERIC (non-solution)
## elements of PN, to get a non-degenerate comparison of word-level theta/tau vs the
## Ad(Delta)/Ad(delta) shortcut (testing on a KNOWN solution f is uninformative since
## H_theta(f)=1 trivially under either convention by construction).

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
TH := function(W, g) return AbstractProd([W.Dlt, g, W.Dlt^-1]); end;;
TT := function(W, g) return AbstractProd([W.dlt, g, W.dlt^-1]); end;;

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
    Error("BuildWindowFromWords: index/normality mismatch");
  fi;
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
  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;
  Print("\n============ window ", rec1.id, " ============\n");

  # test theta on several GENERIC words (not settled solutions): x, y, xy, xyx^-1, x^2y^3, etc.
  testWords := [[1], [2], [1,2], [1,2,-1], [1,1,2,2,2], [-1,2,-1,2], [1,2,1,-2,-1,-2]];;
  for tw in testWords do
    elt := EvalWordInGroup(tw, W.x, W.y);;
    thetaWordVal := EvalWordInGroup(ThetaWord(tw), W.x, W.y);;
    thetaShortcutVal := TH(W, elt);;
    tauWordVal := EvalWordInGroup(TauWord(tw), W.x, W.y);;
    tauShortcutVal := TT(W, elt);;
    Print("word=", tw, " theta_match=", (thetaWordVal = thetaShortcutVal),
          " tau_match=", (tauWordVal = tauShortcutVal), "\n");
  od;
od;;

Print("\nCANARY2_GENERIC_DONE\n");
