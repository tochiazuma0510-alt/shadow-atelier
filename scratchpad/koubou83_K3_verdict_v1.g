## scratchpad/koubou83_K3_verdict_v1.g -- B-4 verdict (commander instruction 2026-08-22,
## STOP lifted, dim gate = coinv(97/49) AND total(98/50) both matching structural prediction).
## Full V3=H1(N;F3) (98/50-dim, incl. [t3] coord = k mod 3). A1,A2 via F3 differential
## definition over the FULL basis. 22 candidates (5 nontrivial C6 + 6 m6, x2 windows) + 2
## positive controls. SURVIVES needs legality([t3]=0, gamma(w)=0 mod3, charming a,b=0 mod3) +
## direct Phi3 verification. DIES needs Fredholm lambda + F3 T-A (all basis) PASS (FRED-1).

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

## m=6 layer candidates (xy-letter lists), per window (same as F2 sweep)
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
  rankU3 := RankMat(imgU3);;
  dimV3 := Length(KD3) - rankU3 + 1;;
  Print("dimV3=", dimV3, "\n");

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
  Print("dBasis3=", dBasis3, "\n");

  redBasisCache3 := List(basisVecs3, RedVec3);;
  ExpressInBasis3 := function(fullvec)
    return SolutionMat(redBasisCache3, RedVec3(fullvec));;
  end;;

  ## Precompute per-basis-word (a,b,gamma,[t3]) as INTEGER homomorphism values (commander
  ## instruction 2026-08-22: legal([t3]=0,gamma=0 mod3) and charming(a,b=0 mod3) are F3-linear
  ## (affine) conditions on the witness coefficient vector xi, since a,b,gamma are Z-valued
  ## homomorphisms on PB3 (abelianization coordinates: PB3=F2xZ, H1=Z^3) and [t3] is the
  ## N -> N/M =~ Z projection (also a homomorphism) -- both are additive under concatenation,
  ## so their value mod 3 on a product depends only on the GF(3) coefficients, not on which
  ## integer representative is chosen for each basis word's multiplicity.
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

  ## Build a witness word from a coefficient vector xic (GF(3)^dBasis3), respecting
  ## multiplicity (coefficient 2 = basis word repeated twice), unlike the mod-2 shortcut.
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

  ## Evaluate legal/charming(3-cond)/direct_verify for one candidate witness.
  TestWitness := function(Fsigma, ww, m, u)
    local phiW, tCoordW, abgF, abgW, cond1, cond2, cond3, sum3, legalOk, charmOk,
          RRw, phi1w, phi2w, v1w, v2w, directOk;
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
    RRw := BuildRword3(Fsigma, ww, m, u);;
    phi1w := PhiMap3(RRw[1]);;  phi2w := PhiMap3(RRw[2]);;
    v1w := RedVec3(Concatenation(phi1w[1],[phi1w[2]*one3]));;
    v2w := RedVec3(Concatenation(phi2w[1],[phi2w[2]*one3]));;
    directOk := IsZero(v1w) and IsZero(v2w);;
    return rec(tCoordW:=tCoordW, abgF:=abgF, abgW:=abgW, legalOk:=legalOk, charmOk:=charmOk,
               directOk:=directOk, cond1:=cond1, cond2:=cond2, cond3:=cond3);;
  end;;

  ProcessRep3 := function(label, fxySigmaOrXY, isXY, m)
    local Fsigma, u, RR0, phi10, phi20, r1coeffs, r2coeffs, cols1, cols2, j, RRj, phi1j, phi2j,
          c1j, c2j, Amat1, Amat2, Mstack, target, xi, solvable, support, witnessWord, i,
          taFail, taTotal, ej, predicted1, predicted2, leftNull, foundLambda, lv,
          kerM, nker, wr, wt, found, triedCount, searchExhaustive, digits, idx, comb, cand,
          candXi, k2, base3rep, tmp, abgF0, augMat, augTarget, xiAug, augTAfail, augTAtotal,
          leftNullAug, foundLambdaAug;
    if isXY then Fsigma := SubstXYtoSigma(fxySigmaOrXY);; else Fsigma := fxySigmaOrXY;; fi;
    u := 2*m+1;;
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

    ## AUGMENTED system (commander instruction 2026-08-22): append 4 exact F3-linear rows for
    ## legal([t3]=0, gamma(w)=0 mod3) + charming(a(f)+a(w)=0, b(f)+b(w)=0 mod3) directly to the
    ## hexagon system, instead of solving hexagon alone then randomly re-searching its kernel.
    abgF0 := ABGamma(Fsigma);;
    augMat := List([1..dBasis3], j -> Concatenation(TransposedMat(Mstack)[j],
              [ TVec3[j], GVec3[j], AVec3[j], BVec3[j] ]));;
    augTarget := Concatenation(target,
              [ zero3, zero3, (((-abgF0[1]) mod 3)*one3), (((-abgF0[2]) mod 3)*one3) ]);;
    xiAug := SolutionMat(augMat, augTarget);;
    solvable := (xiAug <> fail);;

    Print("[", label, "] m=", m, " u=", u, " augmented_solvable=", solvable);
    if solvable then
      wr := WitnessFromXi(xiAug);;  witnessWord := wr[1];;  support := wr[2];;
      wt := TestWitness(Fsigma, witnessWord, m, u);;
      Print(" witness_support=", Length(support), " [t3]=", wt.tCoordW,
            " (a,b,gamma)_f=", wt.abgF, " (a,b,gamma)_w=", wt.abgW,
            " legal=", wt.legalOk, " charming=", wt.charmOk, " direct_verify=", wt.directOk, "\n");
      if wt.legalOk and wt.charmOk and wt.directOk then
        return rec(label:=label, verdict:="SURVIVES-K3", legal:=wt.legalOk, charming:=wt.charmOk,
                   direct_verify:=wt.directOk, support:=Length(support), search:="augmented_exact",
                   witness_word:=witnessWord);;
      fi;
      ## residual search: the augmented system's own kernel should now be small (commander
      ## expects the 3^23 problem to vanish entirely). Only cond3 (the mod-9 refinement, whose
      ## linearity is NOT independently established here) and direct_verify remain to check.
      kerM := NullspaceMat(TransposedMat(augMat));;
      nker := Length(kerM);;
      Print("    [residual] augmented solution failed cond3/direct_verify gate; ker(augMat) dim=", nker, "\n");
      found := false;;  triedCount := 0;;
      if nker <= 12 then
        searchExhaustive := true;;
        digits := 3^nker;;
        for idx in [0..digits-1] do
          tmp := idx;;  comb := List([1..nker], k2->zero3);;
          for k2 in [1..nker] do
            comb[k2] := (tmp mod 3)*one3;;  tmp := QuoInt(tmp,3);;
          od;
          candXi := ShallowCopy(xiAug);;
          for k2 in [1..nker] do candXi := candXi + comb[k2]*kerM[k2]; od;;
          triedCount := triedCount + 1;;
          cand := WitnessFromXi(candXi);;
          wt := TestWitness(Fsigma, cand[1], m, u);;
          if wt.legalOk and wt.charmOk and wt.directOk then
            found := true;;  witnessWord := cand[1];;  support := cand[2];;  break;;
          fi;
        od;
      else
        searchExhaustive := false;;
        for idx in [1..3000] do
          candXi := ShallowCopy(xiAug);;
          for k2 in [1..nker] do candXi := candXi + Random(GF(3))*kerM[k2]; od;;
          triedCount := triedCount + 1;;
          cand := WitnessFromXi(candXi);;
          wt := TestWitness(Fsigma, cand[1], m, u);;
          if wt.legalOk and wt.charmOk and wt.directOk then
            found := true;;  witnessWord := cand[1];;  support := cand[2];;  break;;
          fi;
        od;
      fi;
      Print("    [residual] tried=", triedCount, " exhaustive=", searchExhaustive,
            " found=", found, "\n");
      if found then
        Print(" -> RESCUED witness_support=", Length(support), " legal=", wt.legalOk,
              " charming=", wt.charmOk, " direct_verify=", wt.directOk, "\n");
        return rec(label:=label, verdict:="SURVIVES-K3", legal:=wt.legalOk, charming:=wt.charmOk,
                   direct_verify:=wt.directOk, support:=Length(support), search:="residual_rescue",
                   search_tried:=triedCount, search_exhaustive:=searchExhaustive,
                   witness_word:=witnessWord);;
      else
        Print(" -> NO WITNESS FOUND IN AUGMENTED-SYSTEM SOLUTION SPACE (residual ker dim=", nker,
              " tried=", triedCount, " exhaustive=", searchExhaustive, ")\n");
        return rec(label:=label, verdict:="INDETERMINATE-AUGMENTED-SOLVABLE-BUT-NO-GOOD-WITNESS",
                   legal:=false, charming:=false, direct_verify:=false, search_tried:=triedCount,
                   search_exhaustive:=searchExhaustive, ker_dim:=nker,
                   note:=Concatenation("augmented linear system (hexagon+legal+charming(a,b)) IS solvable, but no ",
                     "witness in the (possibly exhaustively) searched residual space also satisfies ",
                     "cond3(9-div) and direct_verify. This is NOT a Fredholm/FRED-1 DIES cert -- flagged ",
                     "for mathematician review rather than silently reclassified."));;
      fi;
    else
      ## Fredholm certificate on the AUGMENTED system (FRED-1, commander instruction 2026-08-22:
      ## lambda^T [augmented system] = 0 AND lambda^T [augmented RHS] = 1)
      leftNullAug := NullspaceMat(TransposedMat(augMat));;
      foundLambdaAug := fail;;
      for lv in leftNullAug do
        if lv*augTarget <> zero3 then foundLambdaAug := lv;; break;; fi;
      od;;
      Print(" DIES-AT-K3");;
      if foundLambdaAug = fail then
        Print(" *** NO FREDHOLM CERT FOUND ON AUGMENTED SYSTEM -- INCONSISTENT ***\n");
        return rec(label:=label, verdict:="INCONSISTENT", legal:=fail, charming:=fail);;
      fi;
      Print(" fredholm_len=", Length(foundLambdaAug));;
      ## T-A (F3 version, all basis) -- verify ground truth matches r_i + A_i*e_j for all j
      ## (on the ORIGINAL hexagon system; this validates the underlying A-differential
      ## linearization premise, independent of the legal/charming augmentation)
      taFail := 0;;  taTotal := 0;;
      for j in [1..dBasis3] do
        RRj := BuildRword3(Fsigma, basisWords3[j], m, u);;
        phi1j := PhiMap3(RRj[1]);;  phi2j := PhiMap3(RRj[2]);;
        c1j := ExpressInBasis3(Concatenation(phi1j[1],[phi1j[2]*one3]));;
        c2j := ExpressInBasis3(Concatenation(phi2j[1],[phi2j[2]*one3]));;
        ej := List([1..dBasis3], k->zero3);;  ej[j] := one3;;
        predicted1 := r1coeffs + ej*Amat1;;
        predicted2 := r2coeffs + ej*Amat2;;
        taTotal := taTotal + 2;;
        if c1j <> predicted1 then taFail := taFail + 1;; fi;
        if c2j <> predicted2 then taFail := taFail + 1;; fi;
      od;
      Print(" T-A(F3,all basis)_fails=", taFail, "/", taTotal, "\n");
      return rec(label:=label, verdict:="DIES-AT-K3", ta_fails:=taFail, ta_total:=taTotal,
                 fredholm_len:=Length(foundLambdaAug));;
    fi;
  end;;

  ## the C6 kernel elements (need all 6 to identify the 5 nontrivial ones, exclude identity)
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

  results := [];;
  ## positive control 1: identity (unit shadow)
  Add(results, ProcessRep3("PC-unit", [], false, 0));;
  ## positive control 2: y^4 x^-4 (n=4=1 mod 3)
  Add(results, ProcessRep3("PC-fam-n4", Concatenation(ListWithIdenticalEntries(4,2),ListWithIdenticalEntries(4,-1)), true, 0));;

  ## 5 nontrivial C6 elements (skip identity, i=1 was identity per earlier ords=[1,3,3,6,2,6])
  for i in [2..Length(fvals)] do
    fxy_i := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[i])));;
    Add(results, ProcessRep3(Concatenation("C6-elt", String(i)), fxy_i, true, 0));;
  od;;

  ## m=6 layer (u=13), 6 elements
  for i in [1..Length(m6list)] do
    Add(results, ProcessRep3(Concatenation("m6-elt", String(i)), m6list[i], true, 6));;
  od;;

  Print("\nWINDOW ", r1.id, " K3 SUMMARY:\n");
  for rr in results do
    Print("  ", rr.label, ": ", rr.verdict);;
    if rr.verdict = "SURVIVES-K3" then
      Print("  legal=", rr.legal, " charming=", rr.charming, " direct_verify=", rr.direct_verify,
            " search=", rr.search);;
      if IsBound(rr.search_tried) then Print(" search_tried=", rr.search_tried,
            " search_exhaustive=", rr.search_exhaustive); fi;
      if IsBound(rr.witness_word) then
        Print("\n    WITNESS_WORD[", rr.label, "]=", rr.witness_word);;
      fi;
    fi;
    if rr.verdict = "DIES-AT-K3" then Print("  ta_fails=", rr.ta_fails, "/", rr.ta_total, " fredholm_len=", rr.fredholm_len); fi;
    if rr.verdict = "INDETERMINATE-AUGMENTED-SOLVABLE-BUT-NO-GOOD-WITNESS" then
      Print("  ker_dim=", rr.ker_dim, " search_tried=", rr.search_tried,
            " search_exhaustive=", rr.search_exhaustive, " note=", rr.note);;
    fi;
    Print("\n");
  od;
od;;

Print("\nK3_VERDICT_DONE\n");
