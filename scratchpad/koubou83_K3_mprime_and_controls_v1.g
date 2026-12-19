## scratchpad/koubou83_K3_mprime_and_controls_v1.g -- mathematician instruction 2026-08-22
## (via commander), integrating: NC-1 (bare f4, no correction), PC-1 (commutator, always
## charming), and the mandatory m'-sweep {m, m+12, m+24} for every DIES candidate now that
## K3_ord=36 is CONFIRMED (measured via koubou83_K3ord_probe_v1.g: x^12,x^24 not in K3,
## x^36 IS in K3, both windows). A candidate is genuine DIES-AT-K3 only if the augmented
## system (hexagon + legal + charming(a,b)) is INCONSISTENT for ALL THREE of m'=m,m+12,m+24
## (each with its own Fredholm cert + F3 T-A on the original system).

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

  ## returns rec(solvable:=bool, ...) for ONE m value using the augmented system
  SolveAugmented := function(Fsigma, m)
    local u, RR0, phi10, phi20, r1coeffs, r2coeffs, cols1, cols2, j, RRj, phi1j, phi2j,
          c1j, c2j, Amat1, Amat2, Mstack, target, abgF0, augMat, augTarget, xiAug,
          wr, witnessWord, support, wt, leftNullAug, foundLambdaAug, taFail, taTotal,
          ej, predicted1, predicted2, gamCanaryFail, gamCanaryTotal, gam1, gam2, gamExpect;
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
    ## gamma-canary (mathematician instruction 2026-08-22): gamma(A1.n_j) should equal
    ## +gamma(n_j), gamma(A2.n_j) should equal -gamma(n_j), for ALL basis n_j, where
    ## gamma(v)=v.GVec3 (v expressed in basis coords, GVec3[k]=gamma(basisWords3[k]) mod3).
    gamCanaryFail := 0;;  gamCanaryTotal := 0;;
    for j in [1..dBasis3] do
      gam1 := cols1[j]*GVec3;;  gam2 := cols2[j]*GVec3;;
      gamExpect := GVec3[j];;
      gamCanaryTotal := gamCanaryTotal + 2;;
      if gam1 <> gamExpect then gamCanaryFail := gamCanaryFail + 1;; fi;
      if gam2 <> -gamExpect then gamCanaryFail := gamCanaryFail + 1;; fi;
    od;
    Print("    [gamma-canary] fails=", gamCanaryFail, "/", gamCanaryTotal, "\n");
    Amat1 := TransposedMat(cols1);;  Amat2 := TransposedMat(cols2);;
    Mstack := Concatenation(Amat1, Amat2);;
    ## SIGN FIX (mathematician diagnosis, ruling 2026-08-22): the affine identity is
    ## Phi3(R_i(m,f.w)) = r_i + A_i.xi, so R_i(m,f.w) in K3 (=want this ZERO) requires
    ## A_i.xi = -r_i, NOT +r_i. Invisible under mod 2 (-r=r there); order3 SURVIVES was immune
    ## because its baseline r_i=0 already. Charming rows already used -a(f),-b(f) correctly.
    target := Concatenation(-r1coeffs, -r2coeffs);;
    abgF0 := ABGamma(Fsigma);;
    augMat := List([1..dBasis3], j -> Concatenation(TransposedMat(Mstack)[j],
              [ TVec3[j], GVec3[j], AVec3[j], BVec3[j] ]));;
    augTarget := Concatenation(target,
              [ zero3, zero3, (((-abgF0[1]) mod 3)*one3), (((-abgF0[2]) mod 3)*one3) ]);;
    xiAug := SolutionMat(augMat, augTarget);;
    if xiAug = fail then
      leftNullAug := NullspaceMat(TransposedMat(augMat));;
      foundLambdaAug := fail;;
      for lv in leftNullAug do
        if lv*augTarget <> zero3 then foundLambdaAug := lv;; break;; fi;
      od;;
      if foundLambdaAug = fail then
        return rec(solvable:=false, fredholm:=false);;
      fi;
      ## T-A(F3, all basis) -- FIXED to use cols1[j]/cols2[j] directly (the earlier
      ## ej*Amat1/ej*Amat2 form re-introduced the row/column swap this campaign already found
      ## and fixed once before; cols1[j] IS the j-th generator's column by construction).
      taFail := 0;;  taTotal := 0;;
      for j in [1..dBasis3] do
        RRj := BuildRword3(Fsigma, basisWords3[j], m, u);;
        phi1j := PhiMap3(RRj[1]);;  phi2j := PhiMap3(RRj[2]);;
        c1j := ExpressInBasis3(Concatenation(phi1j[1],[phi1j[2]*one3]));;
        c2j := ExpressInBasis3(Concatenation(phi2j[1],[phi2j[2]*one3]));;
        predicted1 := r1coeffs + cols1[j];;
        predicted2 := r2coeffs + cols2[j];;
        taTotal := taTotal + 2;;
        if c1j <> predicted1 then taFail := taFail + 1;; fi;
        if c2j <> predicted2 then taFail := taFail + 1;; fi;
      od;
      return rec(solvable:=false, fredholm:=true, fredholm_len:=Length(foundLambdaAug),
                 ta_fails:=taFail, ta_total:=taTotal);;
    else
      wr := WitnessFromXi(xiAug);;  witnessWord := wr[1];;  support := wr[2];;
      wt := TestWitness(Fsigma, witnessWord, m, u);;
      return rec(solvable:=true, witness_support:=Length(support), witness_word:=witnessWord,
                 legalOk:=wt.legalOk, charmOk:=wt.charmOk, directOk:=wt.directOk);;
    fi;
  end;;

  ## --- NC-1 and PC-1 (bare witness, w=[], no correction) ---
  Print("\n[NC-1] PC-fam-n4 (y^4 x^-4) BARE (w=[], no correction) charming filter:\n");
  fxy_nc1 := Concatenation(ListWithIdenticalEntries(4,2),ListWithIdenticalEntries(4,-1));;
  Fsig_nc1 := SubstXYtoSigma(fxy_nc1);;
  wt_nc1 := TestWitness(Fsig_nc1, [], 0, 1);;
  Print("  (a,b,gamma)_f=", wt_nc1.abgF, " legal=", wt_nc1.legalOk, " charming=", wt_nc1.charmOk,
        " direct_verify=", wt_nc1.directOk, "  [PREDICTION: charming must be FALSE]\n");

  ## PC-1: [x,y] as a RAW sigma-word is NOT itself guaranteed to be an N-element (PN=Group(x,y)
  ## is generally non-abelian in Bq, so the free commutator need not bookkeep into N). Instead,
  ## find a genuine N-basis word whose own (a,b) already reduces to (0,0) mod 3 -- this is the
  ## "class with trivial abelianization" the mathematician's example ([x,y]-type class) refers to.
  pc1idx := First([1..dBasis3], j -> AVec3[j]=zero3 and BVec3[j]=zero3);;
  Print("[PC-1] N-basis-word #", pc1idx, " with (a,b)=(0,0) mod3, BARE (w=[]) charming filter:\n");
  wt_pc1 := TestWitness(basisWords3[pc1idx], [], 0, 1);;
  Print("  (a,b,gamma)_f=", wt_pc1.abgF, " legal=", wt_pc1.legalOk, " charming=", wt_pc1.charmOk,
        " direct_verify=", wt_pc1.directOk, "  [PREDICTION: charming must be TRUE]\n");

  ## --- mandatory m'-sweep for the known DIES candidates (K3_ord=36 confirmed) ---
  Print("\n[m'-sweep] K3_ord=36 confirmed -- testing m'=m,m+12,m+24 for every prior DIES candidate\n");
  dieslist := [
    rec(label:="C6-elt4", m:=0, fxy:=fail),
    rec(label:="C6-elt5", m:=0, fxy:=fail),
    rec(label:="C6-elt6", m:=0, fxy:=fail),
    rec(label:="m6-elt1", m:=6, fxy:=m6list[1]),
    rec(label:="m6-elt2", m:=6, fxy:=m6list[2]),
    rec(label:="m6-elt3", m:=6, fxy:=m6list[3]),
    rec(label:="m6-elt4", m:=6, fxy:=m6list[4]),
    rec(label:="m6-elt5", m:=6, fxy:=m6list[5]),
    rec(label:="m6-elt6", m:=6, fxy:=m6list[6])
  ];;

  ## need the C6 elements' xy-words too (elt4,5,6 -- reuse the same u1elts/fvals construction)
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
  for i in [4..6] do
    fxy_i := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[i])));;
    dieslist[i-3].fxy := fxy_i;;
  od;;

  for dd in dieslist do
    Fsigma := SubstXYtoSigma(dd.fxy);;
    mprimes := [dd.m, dd.m+12, dd.m+24];;
    allInconsistent := true;;
    anySolvableInfo := fail;;
    Print("  [", dd.label, "] m_base=", dd.m, " testing m'=", mprimes, "\n");
    for mp in mprimes do
      res := SolveAugmented(Fsigma, mp);;
      if res.solvable then
        allInconsistent := false;;
        anySolvableInfo := rec(mp:=mp, res:=res);;
        Print("    m'=", mp, ": SOLVABLE -- witness_support=", res.witness_support,
              " legal=", res.legalOk, " charming=", res.charmOk, " direct_verify=", res.directOk, "\n");
      else
        if res.fredholm then
          Print("    m'=", mp, ": INCONSISTENT (Fredholm cert, fredholm_len=", res.fredholm_len,
                " T-A_fails=", res.ta_fails, "/", res.ta_total, ")\n");
        else
          Print("    m'=", mp, ": INCONSISTENT but NO FREDHOLM CERT FOUND (unexpected)\n");
          allInconsistent := false;;  ## don't claim genuine DIES without a cert
        fi;
      fi;
    od;
    if allInconsistent then
      Print("  -> [", dd.label, "] GENUINE DIES-AT-K3 confirmed: ALL THREE m'=", mprimes,
            " inconsistent with Fredholm+T-A certs.\n");
    else
      if anySolvableInfo <> fail and anySolvableInfo.res.legalOk and anySolvableInfo.res.charmOk
         and anySolvableInfo.res.directOk then
        Print("  -> [", dd.label, "] REVERSED TO SURVIVES-K3 at m'=", anySolvableInfo.mp,
              " (legal+charming+direct_verify all true)\n");
      else
        Print("  -> [", dd.label, "] INDETERMINATE: some m' solvable but witness failed ",
              "legal/charming/direct_verify gate, or a Fredholm cert was missing -- needs review\n");
      fi;
    fi;
  od;
od;;

Print("\nMPRIME_AND_CONTROLS_DONE\n");
