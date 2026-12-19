## scratchpad/koubou83_diag_v1.g -- ruling response (commander 2026-08-22):
## (1) PC-1 rerun with a TRUE (a,b)=(0,0)-EXACT commutator [basisWords3[1],basisWords3[2]]
##     (guaranteed exact-zero by the homomorphism argument, not just mod 3).
## (2) Minimal counterexample export for ONE DIES candidate (C6-elt4, window154161, m'=0):
##     xi raw, witness word w, [w]=Phi3(w), direct eval Phi3(R_i(f*w)), predicted r_i+A_i*xi,
##     difference vector, PLUS explicit T-A(F3, all basis) pass/fail count for this candidate.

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

ComputeLinking := function(sigmaWord)
  local perm, lk12, lk13, lk23, l, k, s, sA, sB, pr, tmp;
  perm := [1,2,3];;
  lk12 := 0;; lk13 := 0;; lk23 := 0;;
  for l in sigmaWord do
    k := AbsInt(l);;  s := SignInt(l);;
    sA := perm[k];;  sB := perm[k+1];;
    pr := Set([sA, sB]);;
    if pr = [1,2] then lk12 := lk12 + s;
    elif pr = [1,3] then lk13 := lk13 + s;
    elif pr = [2,3] then lk23 := lk23 + s;
    else Error("bad strand pair ", pr); fi;
    tmp := perm[k];;  perm[k] := perm[k+1];;  perm[k+1] := tmp;;
  od;
  return [lk12, lk13, lk23];;
end;;
ABGamma := function(sigmaWord)
  local lk;
  lk := ComputeLinking(sigmaWord);;
  return [lk[1]-lk[2], lk[3]-lk[2], lk[2]];;
end;;

one3 := One(GF(3));;  zero3 := Zero(GF(3));;  negone3 := -one3;;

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
  Els := Elements(PN);;  n := Length(Els);;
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

  Fox3 := function(w)
    local Dx, Dy, pre, l;
    Dx := List([1..n], i->zero3);;  Dy := List([1..n], i->zero3);;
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

  D3mat := NullMat(2*n, n, GF(3));;
  for i in [1..n] do
    D3mat[i][posOf(Els[i]*x)] := D3mat[i][posOf(Els[i]*x)] + one3;
    D3mat[i][i] := D3mat[i][i] + negone3;
    D3mat[n+i][posOf(Els[i]*y)] := D3mat[n+i][posOf(Els[i]*y)] + one3;
    D3mat[n+i][i] := D3mat[n+i][i] + negone3;
  od;;
  KD3 := NullspaceMat(D3mat);;

  cinv := c^-1;;
  P3mat := NullMat(2*n, 2*n, GF(3));;
  for i in [1..n] do
    P3mat[i][posOf(cinv*Els[i])] := one3;;
    P3mat[n+i][n+posOf(cinv*Els[i])] := one3;;
  od;;
  imgU3 := List(KD3, v -> v*P3mat - v);;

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

  redBasisCache3 := List(basisVecs3, RedVec3);;
  ExpressInBasis3 := function(fullvec)
    return SolutionMat(redBasisCache3, RedVec3(fullvec));;
  end;;

  TVec3 := [];;  GVec3 := [];;  AVec3 := [];;  BVec3 := [];;
  for j in [1..dBasis3] do
    abgj := ABGamma(basisWords3[j]);;
    Add(AVec3, (abgj[1] mod 3)*one3);;
    Add(BVec3, (abgj[2] mod 3)*one3);;
    Add(GVec3, (abgj[3] mod 3)*one3);;
    Add(TVec3, (PhiMap3(basisWords3[j])[2] mod 3)*one3);;
  od;;

  BuildRword3 := function(Fsigma, wword, m, u)
    local candWord, xm, ym, cm, lhs1, rhs1, R1w, lhs2, rhs2, R2w;
    candWord := FreeReduce(Concatenation(Fsigma, wword));;
    if m = 0 then xm := []; else xm := ListWithIdenticalEntries(2*AbsInt(m), SignInt(-m)); fi;
    cm := RepWord([1,2,1,1,2,1], m);;
    lhs1 := Concatenation(ListWithIdenticalEntries(u,1), InvWord(candWord),
                          ListWithIdenticalEntries(u,2), candWord);;
    rhs1 := Concatenation(InvWord(candWord), [1,2], xm, cm);;
    R1w := FreeReduce(Concatenation(lhs1, InvWord(rhs1)));;
    lhs2 := Concatenation(InvWord(candWord), ListWithIdenticalEntries(u,2), candWord,
                          ListWithIdenticalEntries(u,1));;
    if m = 0 then ym := []; else
      if m > 0 then ym := ListWithIdenticalEntries(2*m, -2); else ym := ListWithIdenticalEntries(2*(-m), 2); fi;
    fi;
    rhs2 := Concatenation([2,1], ym, cm, candWord);;
    R2w := FreeReduce(Concatenation(lhs2, InvWord(rhs2)));;
    return [R1w, R2w];;
  end;;

  WitnessFromXi := function(xic)
    local supp, i, cnt, r, ww;
    supp := Filtered([1..dBasis3], i -> xic[i] <> zero3);;
    ww := [];;
    for i in supp do
      cnt := IntFFE(xic[i]);;
      for r in [1..cnt] do Append(ww, basisWords3[i]); od;;
    od;
    return [ww, supp];;
  end;;

  TestWitness := function(Fsigma, ww, m, u)
    local phiW, tCoordW, abgF, abgW, cond1, cond2, cond3, sum3, legalOk, charmOk;
    phiW := PhiMap3(ww);;
    tCoordW := phiW[2] mod 3;;
    abgF := ABGamma(Fsigma);;
    abgW := ABGamma(ww);;
    legalOk := (tCoordW = 0) and (abgW[3] mod 3 = 0);;
    cond1 := (abgF[1]+abgW[1]) mod 3 = 0;;
    cond2 := (abgF[2]+abgW[2]) mod 3 = 0;;
    if cond1 and cond2 then
      sum3 := (abgF[1]+abgW[1]+abgF[2]+abgW[2])/3;;
      cond3 := (sum3 mod 3) = 0;;
    else
      cond3 := false;;
    fi;
    charmOk := cond1 and cond2 and cond3;;
    return rec(tCoordW:=tCoordW, abgF:=abgF, abgW:=abgW, legalOk:=legalOk, charmOk:=charmOk,
               cond1:=cond1, cond2:=cond2, cond3:=cond3);;
  end;;

  ## ---- (1) PC-1 rerun: TRUE (a,b)=(0,0)-exact commutator of two basis words ----
  gcomm := FreeReduce(Concatenation(basisWords3[1],
             Concatenation(basisWords3[2],
               Concatenation(InvWord(basisWords3[1]), InvWord(basisWords3[2])))));;
  Print("\n[PC-1-v2] true commutator [basisWords3[1],basisWords3[2]] (a,b EXACT by homomorphism argument):\n");
  abgComm := ABGamma(gcomm);;
  Print("  (a,b,gamma)_f = ", abgComm, "  (a,b must be EXACTLY (0,0) -- sanity check)\n");
  wt_pc1v2 := TestWitness(gcomm, [], 0, 1);;
  Print("  legal=", wt_pc1v2.legalOk, " charming=", wt_pc1v2.charmOk,
        " cond1=", wt_pc1v2.cond1, " cond2=", wt_pc1v2.cond2, " cond3=", wt_pc1v2.cond3,
        "  [PREDICTION: charming must be TRUE]\n");

  ## ---- (2) minimal counterexample export: ONE candidate (C6-elt4) at m'=0 ----
  if r1.id[2] = 154161 then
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
    fxy_4 := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[4])));;
    Fsigma := SubstXYtoSigma(fxy_4);;
    m := 0;;  u := 2*m+1;;

    RR0 := BuildRword3(Fsigma, [], m, u);;
    phi10 := PhiMap3(RR0[1]);;  phi20 := PhiMap3(RR0[2]);;
    r1coeffs := ExpressInBasis3(Concatenation(phi10[1],[phi10[2]*one3]));;
    r2coeffs := ExpressInBasis3(Concatenation(phi20[1],[phi20[2]*one3]));;
    cols1 := [];;  cols2 := [];;
    for j in [1..dBasis3] do
      RRj := BuildRword3(Fsigma, basisWords3[j], m, u);;
      phi1j := PhiMap3(RRj[1]);;  phi2j := PhiMap3(RRj[2]);;
      c1j := ExpressInBasis3(Concatenation(phi1j[1],[phi1j[2]*one3])) - r1coeffs;;
      c2j := ExpressInBasis3(Concatenation(phi2j[1],[phi2j[2]*one3])) - r2coeffs;;
      Add(cols1, c1j);;  Add(cols2, c2j);;
    od;
    Amat1 := TransposedMat(cols1);;  Amat2 := TransposedMat(cols2);;
    Mstack := Concatenation(Amat1, Amat2);;
    target := Concatenation(r1coeffs, r2coeffs);;
    abgF0 := ABGamma(Fsigma);;
    augMat := List([1..dBasis3], j -> Concatenation(TransposedMat(Mstack)[j],
              [ TVec3[j], GVec3[j], AVec3[j], BVec3[j] ]));;
    augTarget := Concatenation(target,
              [ zero3, zero3, (((-abgF0[1]) mod 3)*one3), (((-abgF0[2]) mod 3)*one3) ]);;
    xiAug := SolutionMat(augMat, augTarget);;

    Print("\n[MINIMAL COUNTEREXAMPLE EXPORT] C6-elt4, window154161, m'=0:\n");
    Print("xi_raw = ", xiAug, "\n");
    wr := WitnessFromXi(xiAug);;  witnessWord := wr[1];;  support := wr[2];;
    Print("witness_support_indices = ", support, "\n");
    Print("witness_word (sigma, construction order) = ", witnessWord, "\n");
    phiW := PhiMap3(witnessWord);;
    Print("[w]=Phi3(w) = (Fox3vec=", phiW[1], ", t3=", phiW[2] mod 3, ")\n");

    RRw := BuildRword3(Fsigma, witnessWord, m, u);;
    phi1w := PhiMap3(RRw[1]);;  phi2w := PhiMap3(RRw[2]);;
    actual1_full := Concatenation(phi1w[1],[phi1w[2]*one3]);;
    actual2_full := Concatenation(phi2w[1],[phi2w[2]*one3]);;
    actual1_basis := ExpressInBasis3(actual1_full);;
    actual2_basis := ExpressInBasis3(actual2_full);;
    Print("direct_eval Phi3_red(R1(f.w))_basis = ", actual1_basis, "\n");
    Print("direct_eval Phi3_red(R2(f.w))_basis = ", actual2_basis, "\n");

    ## FIX (found during this diagnostic run): use cols1/cols2 DIRECTLY (xiAug*cols1, treating
    ## cols1 as a plain list-of-rows matrix), NOT xiAug*Amat1 -- Amat1:=TransposedMat(cols1) is
    ## the orientation needed for SolutionMat's convention in the SOLVE step, but re-applying it
    ## here for verification silently re-introduces the row/column swap this campaign already
    ## found and fixed once before (L2 forensic). xiAug*cols1 is the correct sum_i xi[i]*cols1[i].
    predicted1 := r1coeffs + xiAug*cols1;;
    predicted2 := r2coeffs + xiAug*cols2;;
    Print("predicted1 = r1coeffs + xi*cols1 (CORRECTED) = ", predicted1, "\n");
    Print("predicted2 = r2coeffs + xi*cols2 (CORRECTED) = ", predicted2, "\n");
    diff1 := actual1_basis - predicted1;;
    diff2 := actual2_basis - predicted2;;
    Print("diff1 (actual-predicted) = ", diff1, "\n");
    Print("diff2 (actual-predicted) = ", diff2, "\n");
    Print("diff1_is_zero=", IsZero(diff1), " diff2_is_zero=", IsZero(diff2), "\n");

    ## explicit T-A(F3, all basis) for THIS candidate
    taFail := 0;;  taTotal := 0;;  taFailList := [];;
    for j in [1..dBasis3] do
      RRj := BuildRword3(Fsigma, basisWords3[j], m, u);;
      phi1j := PhiMap3(RRj[1]);;  phi2j := PhiMap3(RRj[2]);;
      c1j := ExpressInBasis3(Concatenation(phi1j[1],[phi1j[2]*one3]));;
      c2j := ExpressInBasis3(Concatenation(phi2j[1],[phi2j[2]*one3]));;
      ## FIX: cols1[j]/cols2[j] directly (see fix note above the predicted1/predicted2 block)
      predicted1j := r1coeffs + cols1[j];;
      predicted2j := r2coeffs + cols2[j];;
      taTotal := taTotal + 2;;
      if c1j <> predicted1j then taFail := taFail + 1;; Add(taFailList, [j,1]);; fi;
      if c2j <> predicted2j then taFail := taFail + 1;; Add(taFailList, [j,2]);; fi;
    od;
    Print("T-A(F3,all basis,SINGLE-generator)_fails=", taFail, "/", taTotal, "\n");
    if taFail > 0 then
      Print("T-A fail list (first 10) = ", taFailList{[1..Minimum(10,Length(taFailList))]}, "\n");
    fi;
  fi;
od;;

Print("\nDIAG_DONE\n");
