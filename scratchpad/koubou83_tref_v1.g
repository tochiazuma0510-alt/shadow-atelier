## scratchpad/koubou83_tref_v1.g -- T-REF (commander instruction 2026-08-22): use the FROZEN,
## impartial, month-old cross-checked (3.3)/(3.4) formula (extracted verbatim from
## docs/notes/2401.06870-抽出ノート_v1.md L49-50, itself sourced from search/suite-wp1.g's
## N5-control section which implements the f=1 special case of the SAME formula) to judge the
## disputed m=2 settled element in both windows:
##
##   (3.3): sigma1^{2m+1} * f^-1 * sigma2^{2m+1} * f  ==  f^-1 * sigma1*sigma2 * x12^{-m} * c^m
##   (3.4): f^-1 * sigma2^{2m+1} * f * sigma1^{2m+1}  ==  sigma2*sigma1 * x23^{-m} * c^m * f
##
## (equality taken directly in Bq=B3/N, i.e. "mod N" is automatic since we work inside Bq).
##
## Verdict: does this frozen ground-truth formula match (a) the ORIGINAL census's shortcut-based
## "settled" classification, (b) my word-level H_theta/H_tau construction, (c) neither?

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
  Print("\n============ window ", rec1.id, " (T-REF) ============\n");

  ## the disputed m=2 element (u=5), take the FIRST one from the census's own settled list
  mNZelt := Filtered(corr, sh -> sh[1] = 2)[1];;
  m := mNZelt[1];;  f := mNZelt[2];;  u := 2*m+1;;
  Print("disputed element: m=", m, " u=", u, "\n");

  s1 := W.s1;;  s2 := W.s2;;  x12 := W.x;;  x23 := W.y;;  cc := W.c;;

  ## frozen canonical (3.3)/(3.4), verbatim from 2401.06870 extraction note L49-50
  lhs33 := AbstractProd([s1^u, f^-1, s2^u, f]);;
  rhs33 := AbstractProd([f^-1, s1, s2, x12^(-m), cc^m]);;
  hex33 := (lhs33 = rhs33);;

  lhs34 := AbstractProd([f^-1, s2^u, f, s1^u]);;
  rhs34 := AbstractProd([s2, s1, x23^(-m), cc^m, f]);;
  hex34 := (lhs34 = rhs34);;

  Print("TREF hex(3.3)=", hex33, "  hex(3.4)=", hex34, "\n");
  Print("TREF verdict: this element IS a genuine hexagon solution (frozen ground truth) = ",
        (hex33 and hex34), "\n");

  ## for comparison: what did the ORIGINAL census (shortcut TT/TH) say? -- it's IN corr, so by
  ## construction it passed the shortcut-based test (RtOf(W,m,f)=c^m via TT=Ad(delta)). record
  ## explicitly for the 3-way comparison.
  shortcutSaidSettled := true;;  # true by construction (f came from corr = CorrectedShadows output)
  Print("Original census (shortcut TT=Ad(delta)) said settled: ", shortcutSaidSettled, "\n");
od;;

Print("\nTREF_DONE\n");
