## scratchpad/koubou83_Adiff_rebuild_v1.g -- A differential rebuild (commander instruction
## 2026-08-22, PERMANENT definition going forward): A_i's j-th COLUMN := Phi_red(R_i(m,f.n_j))
## - Phi_red(R_i(m,f))  (in basis coordinates). NO S1/S2 matrices, no word-order/transpose
## ambiguity -- 2*dBasis Phi evaluations per representative. Solve A1*xi=r1, A2*xi=r2 (column
## convention) for BOTH order2 and order3 representatives (m=0,u=1), both windows.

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

  redBasisCache := List(basisVecs, RedVec);;
  ExpressInBasis := function(fullvec)
    return SolutionMat(redBasisCache, RedVec(fullvec));;
  end;;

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
  order2pos := Position(ords,2);;  order3pos := Position(ords,3);;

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

  for repLab in [["order2", order2pos], ["order3", order3pos]] do
    f := fvals[repLab[2]];;
    fxy := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
             EpimorphismFromFreeGroup(PN : names:=["x","y"]), f)));;
    Fsigma := SubstXYtoSigma(fxy);;

    RR0 := BuildRword(Fsigma, []);;
    phi10 := PhiMap(RR0[1]);;  phi20 := PhiMap(RR0[2]);;
    r1coeffs := ExpressInBasis(Concatenation(phi10[1],[phi10[2]*one]));;
    r2coeffs := ExpressInBasis(Concatenation(phi20[1],[phi20[2]*one]));;

    ## build A1,A2 columns: col_j = Phi_red(R_i(f.n_j)) - Phi_red(R_i(f))  (in basis coords)
    cols1 := [];;  cols2 := [];;
    for j in [1..dBasis] do
      RRj := BuildRword(Fsigma, basisWords[j]);;
      phi1j := PhiMap(RRj[1]);;  phi2j := PhiMap(RRj[2]);;
      c1j := ExpressInBasis(Concatenation(phi1j[1],[phi1j[2]*one])) - r1coeffs;;
      c2j := ExpressInBasis(Concatenation(phi2j[1],[phi2j[2]*one])) - r2coeffs;;
      Add(cols1, c1j);;  Add(cols2, c2j);;
    od;;
    Amat1 := TransposedMat(cols1);;   ## rows = original "columns", so TransposedMat makes them actual columns
    Amat2 := TransposedMat(cols2);;

    ## solve Amat1 * xi = r1coeffs ,  Amat2 * xi = r2coeffs  (column-vector convention)
    combinedMat := TransposedMat(Concatenation(Amat1, Amat2));;   ## stack rows of A1,A2 -> then transpose
    ## careful: we want a single matrix M (2*dBasis x dBasis) such that M*xi = [r1;r2]
    Mstack := Concatenation(Amat1, Amat2);;  ## (2*dBasis) x dBasis, row-major, this is what we want directly
    target := Concatenation(r1coeffs, r2coeffs);;
    xi := SolutionMat(TransposedMat(Mstack), target);;

    solvable := (xi <> fail);;
    Print("  [", repLab[1], "] rank(Amat1)=", RankMat(Amat1), " rank(Amat2)=", RankMat(Amat2),
          " dim_ker(Amat1 as col-map)=", dBasis - RankMat(Amat1),
          " solvable(A_diff)=", solvable, "\n");

    if solvable then
      support := Filtered([1..dBasis], i -> xi[i] <> zero);;
      witnessWord := [];;
      for i in support do Append(witnessWord, basisWords[i]); od;;
      candWord := FreeReduce(Concatenation(Fsigma, witnessWord));;
      RRw := BuildRword(Fsigma, witnessWord);;
      phi1w := PhiMap(RRw[1]);;  phi2w := PhiMap(RRw[2]);;
      v1w := RedVec(Concatenation(phi1w[1],[phi1w[2]*one]));;
      v2w := RedVec(Concatenation(phi2w[1],[phi2w[2]*one]));;
      Print("    witness_support_size=", Length(support), " direct_verify(Phi(R_i(f.w))=0)=",
            IsZero(v1w) and IsZero(v2w), "\n");
    fi;
  od;
od;;

Print("\nADIFF_REBUILD_DONE\n");
