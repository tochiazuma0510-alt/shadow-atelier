## scratchpad/koubou83_tref_export_v1.g -- raw data export for independent cross-checker
## (commander instruction 2026-08-22, Sol audit F6/P5 pre-step). Exports ONLY object-identity
## data (SmallGroup ID, generator images, N's generating words, disputed element) -- NO
## judgment-logic values (TT/TH/CorrectedShadows results) included, per instruction.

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

## serialize a permutation as its image list on [1..deg] (explicit, self-describing)
PermToImageList := function(p, deg)
  return List([1..deg], i -> i^p);;
end;;

targets := [154161, 154163];;
seenIds := [];;
reps := [];;
for rec1 in DEEP15 do
  if rec1.id[1] = 1152 and (rec1.id[2] in targets) and not (rec1.id in seenIds) then
    Add(seenIds, rec1.id); Add(reps, rec1);
  fi;
od;;

Print("EXPORT_BEGIN\n");
for rec1 in reps do
  W := BuildWindowFromWords(rec1.index, rec1.words);;
  deg := LargestMovedPoint(W.Bq);;
  Print("\n=== WINDOW ", rec1.id, " ===\n");
  Print("smallgroup_id=", rec1.id, "\n");
  Print("bq_order=", Size(W.Bq), " pn_order=", Size(W.PN), " degree_moved_points=", deg, "\n");
  Print("s1_image_list=", PermToImageList(W.s1, deg), "\n");
  Print("s2_image_list=", PermToImageList(W.s2, deg), "\n");
  Print("c_image_list=", PermToImageList(W.c, deg), "\n");
  Print("x12_image_list=", PermToImageList(W.x, deg), "\n");
  Print("x23_image_list=", PermToImageList(W.y, deg), "\n");
  Print("N_generating_words_in_B3(a,b)=", rec1.words, "\n");
  Print("N_generating_words_count=", Length(rec1.words), "\n");

  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  disputedElt := Filtered(corr, sh -> sh[1] = 2)[1];;
  Print("disputed_m=", disputedElt[1], " disputed_u=", 2*disputedElt[1]+1, "\n");
  Print("disputed_f_image_list=", PermToImageList(disputedElt[2], deg), "\n");
od;;
Print("\nEXPORT_END\n");
