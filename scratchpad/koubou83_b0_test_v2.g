## scratchpad/koubou83_b0_test_v2.g -- B-0 retry: test the mathematician's TWO NAMED formulas
## literally (column-regime and row-regime, as verbatim given in the commander's B-0(c)
## message), NOT my original v3 A1/A2 code (which T-A/T-B already showed fails outright under
## both simple row/column readings -- see koubou83_b0_test_v1.g results).
##
## column-regime: A1 = S1^u + S1^u*(F^-1 S2^u F) + Id ; A2 = Id + (F^-1 S2^u F) + (F^-1 S2^u F)*S1^u
## row-regime:    full transpose + F<->F^-1 swap of the column formula (S(W) still built by
##                composing matrices in paper word order via right-multiplication accumulation).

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

SubstXYtoSigma := function(xyword)
  local out, l;
  out := [];
  for l in xyword do
    if l = 1 then Append(out, [1,1]); elif l = -1 then Append(out, [-1,-1]);
    elif l = 2 then Append(out, [2,2]); elif l = -2 then Append(out, [-2,-2]);
    else Error("bad xy letter ", l); fi;
  od;
  return out;;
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
  dimV := Length(KD) - rankU + 1;;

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
  Print("dimV=", dimV, " dBasis=", dBasis, "\n");

  redBasisCache := List(basisVecs, RedVec);;
  ExpressInBasis := function(fullvec)
    return SolutionMat(redBasisCache, RedVec(fullvec));;
  end;;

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
  S2 := ConjMatrix(2);;

  ## get order3 representative f = y*x^-1
  Nord := Lcm(Order(x), Order(y), Order(c));;
  charmingSet := Filtered([0..Nord-1], mm -> Gcd(2*mm+1,Nord)=1);;
  Dlt := s1*s2*s1;;  dlt := s1*s2;;
  TTfn := function(g) return dlt*g*dlt^-1; end;;
  THfn := function(g) return Dlt*g*Dlt^-1; end;;
  RtOfFn := function(m,f) local Wd; Wd := y^m*f; return TTfn(TTfn(Wd))*TTfn(Wd)*Wd; end;;
  corr := [];;
  for f in Elements(DerivedSubgroup(PN)) do
    if f*THfn(f) <> Identity(Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m+1;;
      if RtOfFn(m,f) <> c^m then continue; fi;
      if Size(Group(x^u, f^-1*y^u*f)) <> Size(PN) then continue; fi;
      Add(corr, [m,f]);;
    od;
  od;;
  u1elts := Filtered(Set(corr), sh -> 2*sh[1]+1=1);;
  fvals := List(u1elts, sh -> sh[2]);;
  psis := List(fvals, ff -> GroupHomomorphismByImages(PN,PN,[x,y],[x,ff^-1*y*ff]));;
  n6 := Length(fvals);;
  tab := List([1..n6], i->List([1..n6], j->fvals[i]*Image(psis[i],fvals[j])));;
  idxT := List(tab, row->List(row, v->Position(fvals,v)));;
  ords := [];;
  for i in [1..n6] do
    acc := i;; cnt := 1;;
    while acc <> 1 do acc := idxT[acc][i];; cnt := cnt+1;; od;
    Add(ords, cnt);;
  od;;
  order3pos := Position(ords,3);;
  f3 := fvals[order3pos];;
  fxy3 := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
            EpimorphismFromFreeGroup(PN : names:=["x","y"]), f3)));;
  F3sigma := SubstXYtoSigma(fxy3);;

  BuildSWord := function(word)
    local Sword, l;
    Sword := IdentityMat(dBasis, GF(2));;
    for l in word do
      if l=1 then Sword:=Sword*S1; elif l=-1 then Sword:=Sword*Inverse(S1);
      elif l=2 then Sword:=Sword*S2; elif l=-2 then Sword:=Sword*Inverse(S2); fi;
    od;
    return Sword;;
  end;;

  ## column-regime (u=1): CB = S(F^-1)*S2*S(F) ; A1=S1+S1*CB+Id ; A2=Id+CB+CB*S1
  CBcol := BuildSWord(Concatenation(InvWord(F3sigma), [2], F3sigma));;
  A1col := S1 + S1*CBcol + IdentityMat(dBasis,GF(2));;
  A2col := IdentityMat(dBasis,GF(2)) + CBcol + CBcol*S1;;

  ## row-regime: swap F<->F^-1 then transpose
  CBswap := BuildSWord(Concatenation(F3sigma, [2], InvWord(F3sigma)));;
  A1rowPre := S1 + S1*CBswap + IdentityMat(dBasis,GF(2));;
  A2rowPre := IdentityMat(dBasis,GF(2)) + CBswap + CBswap*S1;;
  A1row := TransposedMat(A1rowPre);;
  A2row := TransposedMat(A2rowPre);;

  BuildRword := function(Fsigma, wword)
    local candWord, lhs1, rhs1, R1w, lhs2, rhs2, R2w;
    candWord := FreeReduce(Concatenation(Fsigma, wword));;
    lhs1 := Concatenation([1], InvWord(candWord), [2], candWord);;
    rhs1 := Concatenation(InvWord(candWord), [1,2]);;
    R1w := FreeReduce(Concatenation(lhs1, InvWord(rhs1)));;
    lhs2 := Concatenation(InvWord(candWord), [2], candWord, [1]);;
    rhs2 := Concatenation([2,1], candWord);;
    R2w := FreeReduce(Concatenation(lhs2, InvWord(rhs2)));;
    return [R1w, R2w];;
  end;;

  RR0 := BuildRword(F3sigma, []);;
  phi10 := PhiMap(RR0[1]);;  phi20 := PhiMap(RR0[2]);;
  r1coeffs := ExpressInBasis(Concatenation(phi10[1],[phi10[2]*one]));;
  r2coeffs := ExpressInBasis(Concatenation(phi20[1],[phi20[2]*one]));;

  TestConvention := function(Amat1, Amat2, label)
    local TAfail, TAtotal, j, RRj, phi1j, phi2j, lhs1coeffs, lhs2coeffs, ej, predicted1, predicted2;
    TAfail := 0;;  TAtotal := 0;;
    for j in [1..dBasis] do
      RRj := BuildRword(F3sigma, basisWords[j]);;
      phi1j := PhiMap(RRj[1]);;  phi2j := PhiMap(RRj[2]);;
      lhs1coeffs := ExpressInBasis(Concatenation(phi1j[1],[phi1j[2]*one]));;
      lhs2coeffs := ExpressInBasis(Concatenation(phi2j[1],[phi2j[2]*one]));;
      ej := List([1..dBasis], k->zero);;  ej[j] := one;;
      predicted1 := r1coeffs + ej*Amat1;;
      predicted2 := r2coeffs + ej*Amat2;;
      TAtotal := TAtotal + 2;;
      if lhs1coeffs <> predicted1 then TAfail := TAfail + 1;; fi;
      if lhs2coeffs <> predicted2 then TAfail := TAfail + 1;; fi;
    od;
    Print("T-A [", label, "] (ROW: ej*Amat): fails=", TAfail, "/", TAtotal, "\n");
  end;;

  TestConvention(A1col, A2col, "column-regime");
  TestConvention(A1row, A2row, "row-regime (transpose+swap)");

  ## T-B on both
  w4sigma := [1,1,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1];;
  phiW4 := PhiMap(w4sigma);;
  w4coeffs := ExpressInBasis(Concatenation(phiW4[1],[phiW4[2]*one]));;
  Print("T-B [column-regime]: A1[w4]=0? ", IsZero(w4coeffs*A1col), "  A2[w4]=0? ", IsZero(w4coeffs*A2col), "\n");
  Print("T-B [row-regime]: A1[w4]=0? ", IsZero(w4coeffs*A1row), "  A2[w4]=0? ", IsZero(w4coeffs*A2row), "\n");
  Print("dim Ker A1col (left-null)=", Length(NullspaceMat(A1col)), " dim Ker A1row (left-null)=", Length(NullspaceMat(A1row)), "\n");
od;;

Print("\nB0_TEST_V2_DONE\n");
