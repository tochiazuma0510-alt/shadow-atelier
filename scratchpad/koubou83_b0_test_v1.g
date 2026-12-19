## scratchpad/koubou83_b0_test_v1.g -- B-0 (commander instruction 2026-08-22, mathematician's
## operator-orientation arbitration). T-A: word-level check of Phi_red(R_i(f.w)) == r_i + A_i.[w]
## for w ranging over ALL basis words (N's own generating words kept as basis), using my
## EXISTING (unmodified) A1,A2,S1,S2 construction from koubou83_survival_v3_impl.g. T-B:
## w4 = x*y^3*x^-4 test on order3 (f=y*x^-1) representative -- A1[w4]=A2[w4]=0 ? and kernel dim.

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
  kappa := Order(c);;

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

  ExpressInBasis := function(fullvec)
    local redBasis;
    redBasis := List(basisVecs, RedVec);;
    return SolutionMat(redBasis, RedVec(fullvec));;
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

  ## get order2 and order3 representatives (same (3.53)-based selection as before)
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
  Print("order3 f_sigma_word = ", F3sigma, "  (expect y*x^-1 = [2,2,-1,-1])\n");

  ## build A1,A2 for order3 rep (m=0,u=1) -- EXACT SAME construction as original v3 run
  BuildA := function(Fsigma)
    local FsigmaInv, Qword, SQmat, Qpword, SQpmat, l, Amat1, Amat2;
    FsigmaInv := InvWord(Fsigma);;
    Qword := Concatenation(FsigmaInv, [1,2]);;
    SQmat := IdentityMat(dBasis, GF(2));;
    for l in Qword do
      if l=1 then SQmat:=SQmat*S1; elif l=-1 then SQmat:=SQmat*Inverse(S1);
      elif l=2 then SQmat:=SQmat*S2; elif l=-2 then SQmat:=SQmat*Inverse(S2); fi;
    od;
    Qpword := Concatenation([2,1], Fsigma);;
    SQpmat := IdentityMat(dBasis, GF(2));;
    for l in Qpword do
      if l=1 then SQpmat:=SQpmat*S1; elif l=-1 then SQpmat:=SQpmat*Inverse(S1);
      elif l=2 then SQpmat:=SQpmat*S2; elif l=-2 then SQpmat:=SQpmat*Inverse(S2); fi;
    od;
    Amat1 := S1 + SQmat + IdentityMat(dBasis, GF(2));;
    Amat2 := IdentityMat(dBasis, GF(2)) + SQpmat*Inverse(S1) + SQpmat;;
    return [Amat1, Amat2];;
  end;;

  AA := BuildA(F3sigma);;  Amat1 := AA[1];;  Amat2 := AA[2];;

  ## ---------------- T-A: word-level check for ALL basis words ----------------
  ## Phi_red(R_i(f.w_j)) == r_i + A_i[j]  (ROW j of A_i, matching my row-vector convention:
  ## coeffs*Amat means coeffs is a ROW vector, so basis vector e_j * Amat = ROW j of Amat)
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

  ## constant term r1,r2 (w=identity, i.e. empty wword)
  RR0 := BuildRword(F3sigma, []);;
  phi10 := PhiMap(RR0[1]);;  phi20 := PhiMap(RR0[2]);;
  r1vec := RedVec(Concatenation(phi10[1],[phi10[2]*one]));;
  r2vec := RedVec(Concatenation(phi20[1],[phi20[2]*one]));;
  r1coeffs := ExpressInBasis(Concatenation(phi10[1],[phi10[2]*one]));;
  r2coeffs := ExpressInBasis(Concatenation(phi20[1],[phi20[2]*one]));;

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
  od;;
  Print("T-A (order3, ROW convention, basis j=1..", dBasis, "): fails=", TAfail, "/", TAtotal, "\n");

  ## also test COLUMN convention: predicted = r + Amat*ej (Amat*column-vector)
  TAfailCol := 0;;
  for j in [1..dBasis] do
    RRj := BuildRword(F3sigma, basisWords[j]);;
    phi1j := PhiMap(RRj[1]);;  phi2j := PhiMap(RRj[2]);;
    lhs1coeffs := ExpressInBasis(Concatenation(phi1j[1],[phi1j[2]*one]));;
    lhs2coeffs := ExpressInBasis(Concatenation(phi2j[1],[phi2j[2]*one]));;
    ej := List([1..dBasis], k->zero);;  ej[j] := one;;
    predicted1c := r1coeffs + Amat1*ej;;
    predicted2c := r2coeffs + Amat2*ej;;
    if lhs1coeffs <> predicted1c then TAfailCol := TAfailCol + 1;; fi;
    if lhs2coeffs <> predicted2c then TAfailCol := TAfailCol + 1;; fi;
  od;;
  Print("T-A (order3, COLUMN convention Amat*ej): fails=", TAfailCol, "/", TAtotal, "\n");

  ## ---------------- T-B: w4 = x*y^3*x^-4, check A1[w4]=A2[w4]=0 ----------------
  w4sigma := [1,1,2,2,2,2,2,2,-1,-1,-1,-1,-1,-1,-1,-1];;
  phiW4 := PhiMap(w4sigma);;
  w4coeffs := ExpressInBasis(Concatenation(phiW4[1],[phiW4[2]*one]));;
  A1w4_row := w4coeffs*Amat1;;
  A2w4_row := w4coeffs*Amat2;;
  A1w4_col := Amat1*w4coeffs;;
  A2w4_col := Amat2*w4coeffs;;
  Print("T-B: [w4] nonzero coeffs = ", Number(w4coeffs, e->e<>zero), "\n");
  Print("T-B ROW: A1[w4]=0? ", IsZero(A1w4_row), "  A2[w4]=0? ", IsZero(A2w4_row), "\n");
  Print("T-B COL: A1[w4]=0? ", IsZero(A1w4_col), "  A2[w4]=0? ", IsZero(A2w4_col), "\n");
  Print("dim Ker(Amat1) [as row-map, i.e. left null space] = ", Length(NullspaceMat(Amat1)), "\n");
  Print("dim Ker(Amat1) [as col-map] = ", Length(NullspaceMat(TransposedMat(Amat1))), "\n");
od;;

Print("\nB0_TEST_DONE\n");
