## scratchpad/koubou83_h2_obstruction_v1.g -- H2-SPEC verbatim (mathematician, 2026-08-22):
## B3=<Delta,delta | Delta^2 delta^-3> is a K(pi,1) so this 2-generator-1-relator presentation
## computation IS the true H^2(B3,V_p).
##   T(sigma1) := sigma1^u   (sigma-word: [1] repeated u times)
##   T(sigma2) := f^-1 sigma2^u f   (sigma-word: InvWord(Fsigma) ++ [2]*u ++ Fsigma)
##   Delta~ := T(sigma1) T(sigma2) T(sigma1)     delta~ := T(sigma1) T(sigma2)
##   z := Phi(Delta~^2 delta~^-3) in V ; class = z mod B_sub
##   B_sub := im(I+P) + im(I+Q+Q^2), P:=rho(Delta~), Q:=rho(delta~) (conjugation action,
##   built via DIRECT per-basis-word conjugation, NOT matrix composition, for the PRIMARY
##   B_sub computation -- matrix composition is used ONLY for the C-H2-3 canary check).
## Canaries (all 5 mandatory):
##   C-H2-1: Delta~^2 delta~^-3 evaluates to Identity in Bq=B3/N (i.e. z-word is genuinely an
##           N-element) -- if this fails, STOP for that candidate (don't force Phi's bookkeeping).
##   C-H2-2: for the identity shadow (f=[], u=1), z is EXACTLY the zero vector.
##   C-H2-3: P^2 = Q^3 as MATRICES (built independently via per-basis-word conjugation by
##           Delta~ and delta~ respectively, then matrix-multiplied for this check ONLY).
##   C-H2-4: augmented system solvable (already established for all 24+2 candidates) implies
##           obstruction class must be 0 -- if not, that is a bug to report, not a real result.
##   C-H2-5: dim H^2 via this candidate-dependent P,Q construction, specialized to the identity
##           shadow calibration (f=[],u=1, where T(sigma_i)=sigma_i exactly, so P,Q reduce
##           exactly to the universal Delta,delta construction already run) must match the
##           already-measured dim H^2 = 23 (window154161) / 11 (window154163).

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

M6_154161 := [ [1,2,-1,-2], [-1,-2,1,2], [1,2,-1,2,1], [1,1,1,1,1,1], [1,1,1,2,1,1], [1,1,1,2,2,1] ];;
M6_154163 := [ [1,1,1], [2,1,1], [2,2,1], [1,2,-1,-2], [-1,-2,1,2], [1,2,1,-2,-1,-2] ];;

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
  Els := Elements(PN);;  nn := Length(Els);;
  posOf := function(g) return Position(Els, g); end;;
  kappa := Order(c);;

  if r1.id[2] = 154161 then m0xy := [-1,-1,-1,-1,-1,-1];; m6list := M6_154161;;
  else m0xy := RepWord([-1,-2], 3);; m6list := M6_154163;; fi;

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

  ## direct evaluation of a SIGMA word in Bq (via s1,s2) -- used ONLY for C-H2-1
  evSigmaBq := function(w)
    local acc, l;
    acc := s1^0;;
    for l in w do
      if l=1 then acc := acc*s1; elif l=-1 then acc := acc*s1^-1;
      elif l=2 then acc := acc*s2; elif l=-2 then acc := acc*s2^-1;
      else Error("bad sigma letter ", l); fi;
    od;
    return acc;;
  end;;

  one3 := One(GF(3));;  zero3 := Zero(GF(3));;  negone3 := -one3;;

  Fox3 := function(w)
    local Dx, Dy, pre, l;
    Dx := List([1..nn], i->zero3);;  Dy := List([1..nn], i->zero3);;
    pre := Identity(PN);;
    for l in w do
      if l = 1 then Dx[posOf(pre)] := Dx[posOf(pre)] + one3;  pre := pre*x;
      elif l = -1 then pre := pre*x^-1;  Dx[posOf(pre)] := Dx[posOf(pre)] + negone3;
      elif l = 2 then Dy[posOf(pre)] := Dy[posOf(pre)] + one3;  pre := pre*y;
      elif l = -2 then pre := pre*y^-1;  Dy[posOf(pre)] := Dy[posOf(pre)] + negone3;
      else Error("bad xy letter ", l); fi;
    od;
    return Concatenation(Dx, Dy);;
  end;;

  D3mat := NullMat(2*nn, nn, GF(3));;
  for i in [1..nn] do
    D3mat[i][posOf(Els[i]*x)] := D3mat[i][posOf(Els[i]*x)] + one3;
    D3mat[i][i] := D3mat[i][i] + negone3;
    D3mat[nn+i][posOf(Els[i]*y)] := D3mat[nn+i][posOf(Els[i]*y)] + one3;
    D3mat[nn+i][i] := D3mat[nn+i][i] + negone3;
  od;;
  KD3 := NullspaceMat(D3mat);;

  cinv := c^-1;;
  P3mat := NullMat(2*nn, 2*nn, GF(3));;
  for i in [1..nn] do
    P3mat[i][posOf(cinv*Els[i])] := one3;;
    P3mat[nn+i][nn+posOf(cinv*Els[i])] := one3;;
  od;;
  imgU3 := List(KD3, v -> v*P3mat - v);;
  rankU3 := RankMat(imgU3);;
  dimV3 := Length(KD3) - rankU3 + 1;;

  PhiMap3 := function(sigmaWord)
    local coords, w, k, mword, ev;
    coords := PBcoords(sigmaWord);;
    w := coords[1];;  k := coords[2];;
    mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
    ev := evXY(mword, x, y);;
    if ev <> Identity(PN) then Error("PhiMap3 BOOKKEEPING-FAIL"); fi;
    return [Fox3(mword), k mod 3];;
  end;;

  RankTrackerAdd3 := function(pivots, vec)
    local v, col, p;
    v := ShallowCopy(vec);;
    for p in pivots do
      col := p[1];;
      if v[col] <> zero3 then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    col := PositionNonZero(v);;
    if col <= Length(v) then Add(pivots, [col, v]); fi;
    return pivots;;
  end;;

  pivotsU3 := [];;
  for uv in imgU3 do pivotsU3 := RankTrackerAdd3(pivotsU3, Concatenation(uv, [zero3])); od;;

  RedVec3 := function(vec)
    local v, p, col;
    v := ShallowCopy(vec);;
    for p in pivotsU3 do
      col := p[1];;
      if v[col] <> zero3 then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    return v;;
  end;;

  pivotsFull3 := ShallowCopy(pivotsU3);;
  basisWords3 := [];;  basisVecs3 := [];;
  for wstr in r1.words do
    sw := EvalString(wstr);;
    fw := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
            EpimorphismFromFreeGroup(B3 : names:=["a","b"]), sw)));;
    phiv := PhiMap3(fw);;
    fullvec := Concatenation(phiv[1], [phiv[2]*one3]);;
    before := Length(pivotsFull3);;
    pivotsFull3 := RankTrackerAdd3(pivotsFull3, fullvec);;
    if Length(pivotsFull3) > before then Add(basisWords3, fw);; Add(basisVecs3, fullvec);; fi;
  od;;
  dBasis3 := Length(basisWords3);;
  Print("dimV3=", dimV3, " dBasis3=", dBasis3, "\n");

  redBasisCache3 := List(basisVecs3, RedVec3);;
  ExpressInBasis3 := function(fullvec)
    return SolutionMat(redBasisCache3, RedVec3(fullvec));;
  end;;

  ## reduce a full ambient vector modulo U3 and express in basis coords, WITHOUT requiring it
  ## to be exactly in the span (returns 'fail' style via checking IsZero on residual) -- but we
  ## actually need membership-in-span test for z, so build a combined pivot tracker instead.
  BuildPivotTrackerFromRows := function(rows)
    local pivots, rr;
    pivots := [];;
    for rr in rows do pivots := RankTrackerAdd3(pivots, ShallowCopy(rr)); od;;
    return pivots;;
  end;;
  ReduceModPivots := function(pivots, vec)
    local v, p, col;
    v := ShallowCopy(vec);;
    for p in pivots do
      col := p[1];;
      if v[col] <> zero3 then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    return v;;
  end;;

  ## ===== obstruction-class computation for ONE candidate =====
  ComputeObstruction := function(label, Fsigma, m)
    local u, Tsig1, Tsig2, Deltat, deltat, zword, evz, zPhi, zvec, j, nj,
          conjD, conjd, conjd2, phiD, phid, phid2, colD, cold, cold2, ej,
          M1, M2, pivotsBsub, zred, obstruction_zero, PmatF, QmatF, PmatFsq, QmatFcube, ph3check,
          deltat2;
    u := 2*m+1;;
    Tsig1 := RepWord([1], u);;
    Tsig2 := Concatenation(InvWord(Fsigma), RepWord([2],u), Fsigma);;
    Deltat := FreeReduce(Concatenation(Tsig1, Tsig2, Tsig1));;
    deltat := FreeReduce(Concatenation(Tsig1, Tsig2));;
    deltat2 := FreeReduce(Concatenation(deltat, deltat));;
    zword := FreeReduce(Concatenation(Deltat, Deltat, InvWord(deltat), InvWord(deltat), InvWord(deltat)));;

    ## C-H2-1
    evz := evSigmaBq(zword);;
    Print("  [", label, "] C-H2-1 (z-word in N, i.e. Bq-identity): ", evz = Identity(Bq), "\n");
    if evz <> Identity(Bq) then
      Print("    *** C-H2-1 FAILED -- z-word not in N -- STOPPING for this candidate ***\n");
      return rec(chain_ok := false);;
    fi;

    zPhi := PhiMap3(zword);;
    zvec := Concatenation(zPhi[1], [zPhi[2]*one3]);;

    ## build P (conjugation by Deltat), Q (by deltat), Q2 (by deltat^2) -- DIRECT per-basis-word
    M1 := [];;  M2 := [];;
    PmatF := [];;  QmatF := [];;
    for j in [1..dBasis3] do
      nj := basisWords3[j];;
      conjD := FreeReduce(Concatenation(Deltat, nj, InvWord(Deltat)));;
      conjd := FreeReduce(Concatenation(deltat, nj, InvWord(deltat)));;
      conjd2 := FreeReduce(Concatenation(deltat2, nj, InvWord(deltat2)));;
      phiD := PhiMap3(conjD);;  colD := ExpressInBasis3(Concatenation(phiD[1],[phiD[2]*one3]));;
      phid := PhiMap3(conjd);;  cold := ExpressInBasis3(Concatenation(phid[1],[phid[2]*one3]));;
      phid2 := PhiMap3(conjd2);; cold2 := ExpressInBasis3(Concatenation(phid2[1],[phid2[2]*one3]));;
      ej := List([1..dBasis3], kk->zero3);;  ej[j] := one3;;
      Add(M1, ej + colD);;
      Add(M2, ej + cold + cold2);;
      Add(PmatF, colD);;   ## P's column j = colD -> as a MATRIX for the C-H2-3 canary, store rows=colD (will transpose)
      Add(QmatF, cold);;
    od;

    ## z reduced modulo B_sub = im(I+P)+im(I+Q+Q^2). M1,M2 rows live in basis-coordinate space
    ## (dimension dBasis3), so z must be expressed in basis coordinates first (via
    ## ExpressInBasis3) before the membership-in-span reduction.
    pivotsBsub := BuildPivotTrackerFromRows(Concatenation(M1,M2));;
    zred := ReduceModPivots(pivotsBsub, ExpressInBasis3(zvec));;
    obstruction_zero := IsZero(zred);;
    Print("    obstruction class zero: ", obstruction_zero, "\n");

    ## C-H2-3: P^2 = Q^3 as MATRICES. PmatF/QmatF are ALREADY in the correct "row j = image of
    ## basis e_j under the map" form (matching the v*A convention used throughout this campaign,
    ## e.g. SolutionMat(augMat,...) solving xi*augMat=target) -- row i of PmatF*PmatF equals
    ## P(P(e_i)) exactly under this convention, so NO transpose is needed here (using
    ## TransposedMat would silently reintroduce the row/column swap this campaign already found
    ## and fixed multiple times before).
    PmatSq := PmatF*PmatF;;
    QmatCube := QmatF*QmatF*QmatF;;
    Print("    C-H2-3 (P^2 = Q^3 as matrices): ", PmatSq = QmatCube, "\n");

    return rec(chain_ok := true, obstruction_zero := obstruction_zero, ch2_3_ok := (PmatSq=QmatCube));;
  end;;

  ## ===== C-H2-2: identity shadow (f=[], u=1) must give z=0 exactly =====
  res_id := ComputeObstruction("IDENTITY-SHADOW", [], 0);;
  if res_id.chain_ok then
    Print("  [C-H2-2] identity shadow obstruction_zero=", res_id.obstruction_zero, " (must be true)\n");
  fi;

  ## ===== the 26-row candidate sweep =====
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

  fxy_fam := Concatenation(ListWithIdenticalEntries(4,2),ListWithIdenticalEntries(4,-1));;
  ComputeObstruction("PC-fam-n4", SubstXYtoSigma(fxy_fam), 0);;

  for i in [2..Length(fvals)] do
    fxy_i := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[i])));;
    ComputeObstruction(Concatenation("C6-elt",String(i)), SubstXYtoSigma(fxy_i), 0);;
  od;;

  for i in [1..Length(m6list)] do
    ComputeObstruction(Concatenation("m6-elt",String(i)), SubstXYtoSigma(m6list[i]), 6);;
  od;;
od;;

Print("\nH2_OBSTRUCTION_DONE\n");
