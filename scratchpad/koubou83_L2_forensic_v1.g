## scratchpad/koubou83_L2_forensic_v1.g -- L2 forensic (commander instruction 2026-08-22,
## post-hoc root-cause record, NOT used to gate any verdict): compare v+_j := red(Phi(s1 n_j
## s1^-1)) and v-_j := red(Phi(s1^-1 n_j s1)) against the STORED S1 matrix's j-th column/row
## and S1^-1's j-th column/row, for a sample of basis indices j, both windows, order3 rep
## context (S1/S2 don't depend on which representative f is chosen -- purely window-level).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");

BF3 := FreeGroup("a","b");;
brel := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3/[brel];;
aB3 := B3.1;; bB3 := B3.2;;
a := aB3;; b := bB3;;

targets := [154161, 154163];;
seen := [];; reps := [];;
for r1 in DEEP15 do
  if r1.id[1] = 1152 and (r1.id[2] in targets) and not (r1.id in seen) then
    Add(seen, r1.id); Add(reps, r1);
  fi;
od;;

FreeReduce := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then Remove(out, Length(out)); else Add(out, l); fi;
  od;
  return out;
end;;
InvWord := function(w) return List(Reversed(w), l -> -l); end;;
RepWord := function(w, k)
  local out, i;
  out := [];
  if k >= 0 then for i in [1..k] do Append(out, w); od;
  else for i in [1..(-k)] do Append(out, InvWord(w)); od; fi;
  return out;
end;;

PB_next := [ [2,3], [1,4], [5,1], [6,2], [3,6], [4,5] ];;
PB_valw := [ [ [], [] ], [ [1], [] ], [ [], [2] ], [ [], [-2,-1] ], [ [-1,-2], [] ], [ [2], [1] ] ];;
PB_valk := [ [0,0], [0,0], [0,0], [0,1], [1,0], [0,0] ];;
PBcoords := function(W)
  local i, accW, acck, l, letter, nexti, val, kx;
  i := 1;;  accW := [];;  acck := 0;;
  for l in W do
    letter := AbsInt(l);;
    if l > 0 then
      nexti := PB_next[i][letter];;  val := PB_valw[i][letter];;  kx := PB_valk[i][letter];;
      Append(accW, val);;  acck := acck + kx;;  i := nexti;;
    else
      nexti := PB_next[i][letter];;  val := PB_valw[nexti][letter];;  kx := PB_valk[nexti][letter];;
      Append(accW, InvWord(val));;  acck := acck - kx;;  i := nexti;;
    fi;
  od;
  if i <> 1 then Error("PBcoords: not in PB3"); fi;
  return [FreeReduce(accW), acck];;
end;;

one := One(GF(2));;  zero := Zero(GF(2));;

for r1 in reps do
  Print("\n\n################ WINDOW ", r1.id, " ################\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, aB3));;  s2 := Image(iso, Image(hm, bB3));;
  Bq := Group(s1,s2);;
  x := s1^2;;  y := s2^2;;  c := (s1*s2*s1)^2;;
  PN := Group(x,y);;
  Els := Elements(PN);;  n := Length(Els);;
  posOf := function(g) return Position(Els, g); end;;

  if r1.id[2] = 154161 then m0xy := [-1,-1,-1,-1,-1,-1];;
  else m0xy := RepWord([-1,-2], 3);; fi;

  evXY := function(w, xelt, yelt)
    local acc, l;
    acc := xelt^0;;
    for l in w do
      if l=1 then acc := acc*xelt; elif l=-1 then acc := acc*xelt^-1;
      elif l=2 then acc := acc*yelt; elif l=-2 then acc := acc*yelt^-1;
      else Error("bad xy letter ", l); fi;
    od;
    return acc;;
  end;;
  if evXY(m0xy, x, y) <> c^-1 then Error("m0 pin failed"); fi;

  Fox2 := function(w)
    local Dx, Dy, pre, l;
    Dx := List([1..n], i->zero);;  Dy := List([1..n], i->zero);;
    pre := Identity(PN);;
    for l in w do
      if l = 1 then Dx[posOf(pre)] := Dx[posOf(pre)] + one;  pre := pre*x;
      elif l = -1 then pre := pre*x^-1;  Dx[posOf(pre)] := Dx[posOf(pre)] + one;
      elif l = 2 then Dy[posOf(pre)] := Dy[posOf(pre)] + one;  pre := pre*y;
      elif l = -2 then pre := pre*y^-1;  Dy[posOf(pre)] := Dy[posOf(pre)] + one;
      else Error("bad xy letter ", l); fi;
    od;
    return Concatenation(Dx, Dy);;
  end;;

  Dmat := NullMat(2*n, n, GF(2));;
  for i in [1..n] do
    Dmat[i][posOf(Els[i]*x)] := Dmat[i][posOf(Els[i]*x)] + one;
    Dmat[i][i] := Dmat[i][i] + one;
    Dmat[n+i][posOf(Els[i]*y)] := Dmat[n+i][posOf(Els[i]*y)] + one;
    Dmat[n+i][i] := Dmat[n+i][i] + one;
  od;;
  KD := NullspaceMat(Dmat);;

  cinv := c^-1;;
  Pmat := NullMat(2*n, 2*n, GF(2));;
  for i in [1..n] do
    Pmat[i][posOf(cinv*Els[i])] := one;;
    Pmat[n+i][n+posOf(cinv*Els[i])] := one;;
  od;;
  imgU := List(KD, v -> v*Pmat - v);;
  rankU := RankMat(imgU);;

  PhiMap := function(sigmaWord)
    local coords, w, k, mword, ev;
    coords := PBcoords(sigmaWord);;
    w := coords[1];;  k := coords[2];;
    mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
    ev := evXY(mword, x, y);;
    if ev <> Identity(PN) then Error("PhiMap BOOKKEEPING-FAIL"); fi;
    return [Fox2(mword), k mod 2];;
  end;;

  RankTrackerAdd := function(pivots, vec)
    local v, col, p;
    v := ShallowCopy(vec);;
    for p in pivots do
      col := p[1];;
      if v[col] <> zero then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    col := PositionNonZero(v);;
    if col <= Length(v) then Add(pivots, [col, v]); fi;
    return pivots;;
  end;;

  pivotsU := [];;
  for uv in imgU do pivotsU := RankTrackerAdd(pivotsU, Concatenation(uv, [zero])); od;;

  RedVec := function(vec)
    local v, p, col;
    v := ShallowCopy(vec);;
    for p in pivotsU do
      col := p[1];;
      if v[col] <> zero then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    return v;;
  end;;

  pivotsFull := ShallowCopy(pivotsU);;
  basisWords := [];;  basisVecs := [];;
  for wstr in r1.words do
    sw := EvalString(wstr);;
    fw := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
            EpimorphismFromFreeGroup(B3 : names:=["a","b"]), sw)));;
    phiv := PhiMap(fw);;
    fullvec := Concatenation(phiv[1], [phiv[2]*one]);;
    before := Length(pivotsFull);;
    pivotsFull := RankTrackerAdd(pivotsFull, fullvec);;
    if Length(pivotsFull) > before then Add(basisWords, fw);; Add(basisVecs, fullvec);; fi;
  od;;
  dBasis := Length(basisWords);;

  redBasisCache := List(basisVecs, RedVec);;
  ExpressInBasis := function(fullvec)
    return SolutionMat(redBasisCache, RedVec(fullvec));;
  end;;

  ## the ORIGINAL ConjMatrix construction (as used in the discarded row/col orientation guesses)
  ConjMatrix := function(letter)
    local rows, i, conjWord, phiv, fullvec, coeffs;
    rows := [];;
    for i in [1..dBasis] do
      conjWord := Concatenation([letter], basisWords[i], [-letter]);;
      phiv := PhiMap(conjWord);;
      fullvec := Concatenation(phiv[1], [phiv[2]*one]);;
      coeffs := ExpressInBasis(fullvec);;
      Add(rows, coeffs);;
    od;
    return rows;;
  end;;
  S1 := ConjMatrix(1);;
  S1inv := Inverse(S1);;

  ## sample a few j (first 5, or all if dBasis small)
  sampleJ := [1..Minimum(5, dBasis)];;
  for j in sampleJ do
    vplus := ExpressInBasis(Concatenation(
      PhiMap(Concatenation([1], basisWords[j], [-1]))[1] * 1,
      [PhiMap(Concatenation([1], basisWords[j], [-1]))[2]*one]));;
    ## (recompute cleanly)
    phivplus := PhiMap(Concatenation([1], basisWords[j], [-1]));;
    vplus := ExpressInBasis(Concatenation(phivplus[1], [phivplus[2]*one]));;
    phivminus := PhiMap(Concatenation([-1], basisWords[j], [1]));;
    vminus := ExpressInBasis(Concatenation(phivminus[1], [phivminus[2]*one]));;

    S1col_j := List(S1, row -> row[j]);;    ## j-th COLUMN of stored S1
    S1row_j := S1[j];;                       ## j-th ROW of stored S1
    S1invcol_j := List(S1inv, row -> row[j]);;
    S1invrow_j := S1inv[j];;

    Print("j=", j, " v+=col_S1? ", vplus=S1col_j, " v+=row_S1? ", vplus=S1row_j,
          " v+=col_S1inv? ", vplus=S1invcol_j, " v+=row_S1inv? ", vplus=S1invrow_j, "\n");
    Print("     v-=col_S1? ", vminus=S1col_j, " v-=row_S1? ", vminus=S1row_j,
          " v-=col_S1inv? ", vminus=S1invcol_j, " v-=row_S1inv? ", vminus=S1invrow_j, "\n");
  od;
od;;

Print("\nL2_FORENSIC_DONE\n");
