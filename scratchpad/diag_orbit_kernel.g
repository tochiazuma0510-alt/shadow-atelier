## scratchpad/diag_orbit_kernel.g -- test the marked-factor-map (Aut(PN)-orbit on generating
## pairs) methodology for kernel classification, on [1008,521] slot 1 AND K(9) positive control.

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
  if not (idxOk and isNormal) then Error("mismatch"); fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return MakeWindow(s1, s2);;
end;;

Read("search/iso_census83_deep15_data.g");;
entry := DEEP15[1];;
W := BuildWindowFromWords(entry.index, entry.words);;
Print("=== [1008,521] slot1: |PN|=", Size(W.PN), " Nord=", W.Nord, " z(order of c)=", Order(W.c), "\n");

charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
corr := CorrectedShadows(W, charmingSet);;
Print("shadow_total=", Length(corr), "\n");

# per-shadow (genA, genB) pair
pairs := List(corr, sh -> [sh[1], sh[2], W.x^(2*sh[1]+1), AbstractProd([sh[2]^-1, W.y^(2*sh[1]+1), sh[2]])]);;
# pairs[i] = [m, f, genA, genB]

Aut := AutomorphismGroup(W.PN);;
Print("|Aut(PN)| = ", Size(Aut), "\n");
autElts := Elements(Aut);;

# classify into orbits under diagonal Aut(PN) action on (genA,genB)
classes := [];;  # list of records: rep pair, members (indices)
assigned := List([1..Length(pairs)], i -> false);;
for i in [1..Length(pairs)] do
  if assigned[i] then continue; fi;
  gA := pairs[i][3];;  gB := pairs[i][4];;
  members := [i];;
  assigned[i] := true;;
  for j in [i+1..Length(pairs)] do
    if assigned[j] then continue; fi;
    hA := pairs[j][3];;  hB := pairs[j][4];;
    found := false;;
    for al in autElts do
      if Image(al, gA) = hA and Image(al, gB) = hB then found := true; break; fi;
    od;
    if found then Add(members, j); assigned[j] := true; fi;
  od;
  Add(classes, rec(rep_index := i, size := Length(members), members := members));;
od;;

Print("num classes (marked-factor-map / Aut(PN)-orbit) = ", Length(classes), "\n");
for c in classes do
  Print("  class size=", c.size, " rep m=", pairs[c.rep_index][1], "\n");
od;

QUIT;
