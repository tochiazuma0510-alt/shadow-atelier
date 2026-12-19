## scratchpad/koubou83_K5_apparatus_v1.g -- B-5: p=5 apparatus (mathematician instruction 2026-08-22
## via commander, item 2 of the "83-window priority pair"). Cheap, prediction-first test of C-83
## at a THIRD prime. Mirrors the (now sign-fixed) F3 A-differential machine exactly, generalized
## to GF(5), with the lessons from the F3 sign-bug episode applied proactively:
##   - CHAR-1 sign table written out BEFORE coding (per instruction), not left implicit.
##   - Fox derivative negative-letter contribution is -1 (not +1) for ANY odd prime p -- this was
##     the mod-2-shortcut trap for p=3 and applies identically for p=5.
##   - Aug system solves A.xi = -r_i (NOT +r_i) from the start (the p=3 sign bug, fixed proactively
##     here rather than rediscovered).
##   - charming rows use -a(f) mod5, -b(f) mod5 as their RHS (same convention as p=3).
##   - gamma-canary (gamma(A1.n_j)=+gamma(n_j), gamma(A2.n_j)=-gamma(n_j), ALL basis n_j) run BEFORE
##     trusting any candidate's solve, for every m tested.
##
## CHAR-1 sign table (F5 Fox derivative, written out before implementation):
##   letter l=+1 (x):   Dx[pos(pre)] += +1,  pre := pre*x
##   letter l=-1 (x^-1): pre := pre*x^-1,     Dx[pos(pre)] += -1   (= 4 in GF(5), NOT +1)
##   letter l=+2 (y):   Dy[pos(pre)] += +1,  pre := pre*y
##   letter l=-2 (y^-1): pre := pre*y^-1,     Dy[pos(pre)] += -1   (= 4 in GF(5), NOT +1)
## D5mat row i (for basis element Els[i]):
##   D5mat[i][pos(Els[i]*x)] += +1 ;  D5mat[i][i] += -1        (x-derivative relation row)
##   D5mat[n+i][pos(Els[i]*y)] += +1 ;  D5mat[n+i][i] += -1    (y-derivative relation row)
## Charming (Lambda_K5 = 5*Lambda_N, per commander instruction -- ONLY 2 conditions, no mod-25
## refinement was specified for p=5, unlike p=3's 3rd condition):
##   a(f)+a(w) === 0 (mod 5),  b(f)+b(w) === 0 (mod 5)
## Legal: [t5]=0 (k mod 5 =0) AND gamma(w) === 0 (mod 5)
## Augmented system target (SIGN FIX applied from the start): A.xi = -r_i (hexagon rows),
##   charming rows RHS = -a(f) mod5, -b(f) mod5 (both already negated, matching p=3 fixed convention)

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

one5 := One(GF(5));;  zero5 := Zero(GF(5));;  negone5 := -one5;;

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

  ## Fox5: F5 Fox derivative -- CHAR-1 table applied exactly (negative letter contributes -1)
  Fox5 := function(w)
    local Dx, Dy, pre, l;
    Dx := List([1..n], i->zero5);;  Dy := List([1..n], i->zero5);;
    pre := Identity(PN);;
    for l in w do
      if l = 1 then Dx[posOf(pre)] := Dx[posOf(pre)] + one5;  pre := pre*x;
      elif l = -1 then pre := pre*x^-1;  Dx[posOf(pre)] := Dx[posOf(pre)] + negone5;
      elif l = 2 then Dy[posOf(pre)] := Dy[posOf(pre)] + one5;  pre := pre*y;
      elif l = -2 then pre := pre*y^-1;  Dy[posOf(pre)] := Dy[posOf(pre)] + negone5;
      else Error("bad xy letter ", l); fi;
    od;
    return Concatenation(Dx, Dy);;
  end;;

  D5mat := NullMat(2*n, n, GF(5));;
  for i in [1..n] do
    D5mat[i][posOf(Els[i]*x)] := D5mat[i][posOf(Els[i]*x)] + one5;
    D5mat[i][i] := D5mat[i][i] + negone5;
    D5mat[n+i][posOf(Els[i]*y)] := D5mat[n+i][posOf(Els[i]*y)] + one5;
    D5mat[n+i][i] := D5mat[n+i][i] + negone5;
  od;;
  KD5 := NullspaceMat(D5mat);;

  ## Fox5 identity canary: Fox5(w)*D5 = e_ev(w) - e_1 (mirror of the F3 canary, MINUS on RHS)
  canaryWords := [ [1,2,-1,-2], [1,1,1], [2,-1,2,-1], [-1,-2,1,2] ];;
  canaryFail := 0;;
  for cw in canaryWords do
    ev := evXY(cw, x, y);;
    lhs := Fox5(cw)*D5mat;;
    rhs := List([1..n], i->zero5);;  rhs[posOf(ev)] := rhs[posOf(ev)] + one5;;
    rhs[posOf(Identity(PN))] := rhs[posOf(Identity(PN))] - one5;;
    if lhs <> rhs then canaryFail := canaryFail + 1;; fi;
  od;
  Print("Fox5 identity canary fails=", canaryFail, "/", Length(canaryWords), "\n");

  cinv := c^-1;;
  P5mat := NullMat(2*n, 2*n, GF(5));;
  for i in [1..n] do
    P5mat[i][posOf(cinv*Els[i])] := one5;;
    P5mat[n+i][n+posOf(cinv*Els[i])] := one5;;
  od;;
  imgU5 := List(KD5, v -> v*P5mat - v);;
  rankU5 := RankMat(imgU5);;
  dimV5 := Length(KD5) - rankU5 + 1;;
  Print("dimV5=", dimV5, "\n");

  PhiMap5 := function(sigmaWord)
    local coords, w, k, mword, ev;
    coords := PBcoords(sigmaWord);;
    w := coords[1];;  k := coords[2];;
    mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
    ev := evXY(mword, x, y);;
    if ev <> Identity(PN) then Error("PhiMap5 BOOKKEEPING-FAIL"); fi;
    return [Fox5(mword), k mod 5];;
  end;;

  RankTrackerAdd5 := function(pivots, vec)
    local v, col, p;
    v := ShallowCopy(vec);;
    for p in pivots do
      col := p[1];;
      if v[col] <> zero5 then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    col := PositionNonZero(v);;
    if col <= Length(v) then Add(pivots, [col, v]); fi;
    return pivots;;
  end;;

  pivotsU5 := [];;
  for uv in imgU5 do pivotsU5 := RankTrackerAdd5(pivotsU5, Concatenation(uv, [zero5])); od;;

  RedVec5 := function(vec)
    local v, p, col;
    v := ShallowCopy(vec);;
    for p in pivotsU5 do
      col := p[1];;
      if v[col] <> zero5 then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    return v;;
  end;;

  pivotsFull5 := ShallowCopy(pivotsU5);;
  basisWords5 := [];;  basisVecs5 := [];;
  for wstr in r1.words do
    sw := EvalString(wstr);;
    fw := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
            EpimorphismFromFreeGroup(B3 : names:=["a","b"]), sw)));;
    phiv := PhiMap5(fw);;
    fullvec := Concatenation(phiv[1], [phiv[2]*one5]);;
    before := Length(pivotsFull5);;
    pivotsFull5 := RankTrackerAdd5(pivotsFull5, fullvec);;
    if Length(pivotsFull5) > before then Add(basisWords5, fw);; Add(basisVecs5, fullvec);; fi;
  od;;
  dBasis5 := Length(basisWords5);;
  Print("dBasis5=", dBasis5, "\n");

  redBasisCache5 := List(basisVecs5, RedVec5);;
  ExpressInBasis5 := function(fullvec)
    return SolutionMat(redBasisCache5, RedVec5(fullvec));;
  end;;

  TVec5 := [];;  GVec5 := [];;  AVec5 := [];;  BVec5 := [];;
  for j in [1..dBasis5] do
    abgj := ABGamma(basisWords5[j]);;
    Add(AVec5, (abgj[1] mod 5)*one5);;
    Add(BVec5, (abgj[2] mod 5)*one5);;
    Add(GVec5, (abgj[3] mod 5)*one5);;
    Add(TVec5, (PhiMap5(basisWords5[j])[2] mod 5)*one5);;
  od;;

  BuildRword5 := function(Fsigma, wword, m, u)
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

  WitnessFromXi5 := function(xic)
    local supp, i, cnt, r, ww;
    supp := Filtered([1..dBasis5], i -> xic[i] <> zero5);;
    ww := [];;
    for i in supp do
      cnt := IntFFE(xic[i]);;
      for r in [1..cnt] do Append(ww, basisWords5[i]); od;;
    od;
    return [ww, supp];;
  end;;

  TestWitness5 := function(Fsigma, ww, m, u)
    local phiW, tCoordW, abgF, abgW, cond1, cond2, legalOk, charmOk,
          RRw, phi1w, phi2w, v1w, v2w, directOk;
    phiW := PhiMap5(ww);;
    tCoordW := phiW[2] mod 5;;
    abgF := ABGamma(Fsigma);;
    abgW := ABGamma(ww);;
    legalOk := (tCoordW = 0) and (abgW[3] mod 5 = 0);;
    cond1 := (abgF[1]+abgW[1]) mod 5 = 0;;
    cond2 := (abgF[2]+abgW[2]) mod 5 = 0;;
    charmOk := cond1 and cond2;;  ## Lambda_K5=5Lambda_N -- ONLY 2 conditions per commander spec
    RRw := BuildRword5(Fsigma, ww, m, u);;
    phi1w := PhiMap5(RRw[1]);;  phi2w := PhiMap5(RRw[2]);;
    v1w := RedVec5(Concatenation(phi1w[1],[phi1w[2]*one5]));;
    v2w := RedVec5(Concatenation(phi2w[1],[phi2w[2]*one5]));;
    directOk := IsZero(v1w) and IsZero(v2w);;
    return rec(tCoordW:=tCoordW, abgF:=abgF, abgW:=abgW, legalOk:=legalOk, charmOk:=charmOk,
               directOk:=directOk, cond1:=cond1, cond2:=cond2);;
  end;;

  ## returns rec(solvable:=bool,...) using the SIGN-FIXED augmented system from the start
  SolveAugmented5 := function(Fsigma, m)
    local u, RR0, phi10, phi20, r1coeffs, r2coeffs, cols1, cols2, j, RRj, phi1j, phi2j,
          c1j, c2j, Amat1, Amat2, Mstack, target, abgF0, augMat, augTarget, xiAug,
          wr, witnessWord, support, wt, leftNullAug, foundLambdaAug, taFail, taTotal,
          predicted1, predicted2, gamCanaryFail, gamCanaryTotal, gam1, gam2, gamExpect;
    u := 2*m+1;;
    RR0 := BuildRword5(Fsigma, [], m, u);;
    phi10 := PhiMap5(RR0[1]);;  phi20 := PhiMap5(RR0[2]);;
    r1coeffs := ExpressInBasis5(Concatenation(phi10[1],[phi10[2]*one5]));;
    r2coeffs := ExpressInBasis5(Concatenation(phi20[1],[phi20[2]*one5]));;
    cols1 := [];;  cols2 := [];;
    for j in [1..dBasis5] do
      RRj := BuildRword5(Fsigma, basisWords5[j], m, u);;
      phi1j := PhiMap5(RRj[1]);;  phi2j := PhiMap5(RRj[2]);;
      c1j := ExpressInBasis5(Concatenation(phi1j[1],[phi1j[2]*one5])) - r1coeffs;;
      c2j := ExpressInBasis5(Concatenation(phi2j[1],[phi2j[2]*one5])) - r2coeffs;;
      Add(cols1, c1j);;  Add(cols2, c2j);;
    od;
    ## gamma-canary BEFORE trusting the solve (per instruction)
    gamCanaryFail := 0;;  gamCanaryTotal := 0;;
    for j in [1..dBasis5] do
      gam1 := cols1[j]*GVec5;;  gam2 := cols2[j]*GVec5;;  gamExpect := GVec5[j];;
      gamCanaryTotal := gamCanaryTotal + 2;;
      if gam1 <> gamExpect then gamCanaryFail := gamCanaryFail + 1;; fi;
      if gam2 <> -gamExpect then gamCanaryFail := gamCanaryFail + 1;; fi;
    od;
    Print("    [gamma-canary,F5] fails=", gamCanaryFail, "/", gamCanaryTotal, "\n");

    Amat1 := TransposedMat(cols1);;  Amat2 := TransposedMat(cols2);;
    Mstack := Concatenation(Amat1, Amat2);;
    target := Concatenation(-r1coeffs, -r2coeffs);;  ## SIGN FIX applied from the start
    abgF0 := ABGamma(Fsigma);;
    augMat := List([1..dBasis5], j -> Concatenation(TransposedMat(Mstack)[j],
              [ TVec5[j], GVec5[j], AVec5[j], BVec5[j] ]));;
    augTarget := Concatenation(target,
              [ zero5, zero5, (((-abgF0[1]) mod 5)*one5), (((-abgF0[2]) mod 5)*one5) ]);;
    xiAug := SolutionMat(augMat, augTarget);;
    if xiAug = fail then
      leftNullAug := NullspaceMat(TransposedMat(augMat));;
      foundLambdaAug := fail;;
      for lv in leftNullAug do
        if lv*augTarget <> zero5 then foundLambdaAug := lv;; break;; fi;
      od;;
      if foundLambdaAug = fail then
        return rec(solvable:=false, fredholm:=false);;
      fi;
      taFail := 0;;  taTotal := 0;;
      for j in [1..dBasis5] do
        RRj := BuildRword5(Fsigma, basisWords5[j], m, u);;
        phi1j := PhiMap5(RRj[1]);;  phi2j := PhiMap5(RRj[2]);;
        c1j := ExpressInBasis5(Concatenation(phi1j[1],[phi1j[2]*one5]));;
        c2j := ExpressInBasis5(Concatenation(phi2j[1],[phi2j[2]*one5]));;
        predicted1 := r1coeffs + cols1[j];;
        predicted2 := r2coeffs + cols2[j];;
        taTotal := taTotal + 2;;
        if c1j <> predicted1 then taFail := taFail + 1;; fi;
        if c2j <> predicted2 then taFail := taFail + 1;; fi;
      od;
      return rec(solvable:=false, fredholm:=true, fredholm_len:=Length(foundLambdaAug),
                 ta_fails:=taFail, ta_total:=taTotal);;
    else
      wr := WitnessFromXi5(xiAug);;  witnessWord := wr[1];;  support := wr[2];;
      wt := TestWitness5(Fsigma, witnessWord, m, u);;
      return rec(solvable:=true, witness_support:=Length(support), witness_word:=witnessWord,
                 legalOk:=wt.legalOk, charmOk:=wt.charmOk, directOk:=wt.directOk);;
    fi;
  end;;

  ## ---- calibration 1: unit shadow (empty f, m=0, u=1) ----
  res_unit := SolveAugmented5([], 0);;
  Print("[CAL-unit] solvable=", res_unit.solvable);;
  if res_unit.solvable then
    Print(" legal=", res_unit.legalOk, " charming=", res_unit.charmOk,
          " direct_verify=", res_unit.directOk, " witness_support=", res_unit.witness_support, "\n");
  else Print(" *** UNEXPECTED FAIL ***\n"); fi;

  ## ---- calibration 2: family y^4 x^-4 (n=4=-1 mod5 -- NOT 1 mod5! use n=6=1 mod5 instead) ----
  ## NOTE: mathematician's earlier F3 calibration used n=4=1 mod3; for F5 the analogous "n=1 mod5"
  ## choice is n=6 (y^6 x^-6). Using n=6 here (n=4 would NOT be 1 mod5: 4 mod5=4).
  fxy_fam := Concatenation(ListWithIdenticalEntries(6,2),ListWithIdenticalEntries(6,-1));;
  Fsig_fam := SubstXYtoSigma(fxy_fam);;
  res_fam := SolveAugmented5(Fsig_fam, 0);;
  Print("[CAL-fam-n6] solvable=", res_fam.solvable);;
  if res_fam.solvable then
    Print(" legal=", res_fam.legalOk, " charming=", res_fam.charmOk,
          " direct_verify=", res_fam.directOk, " witness_support=", res_fam.witness_support, "\n");
  else Print(" *** UNEXPECTED FAIL ***\n"); fi;

  ## ---- the C6 kernel elements + m=6 layer (same construction as p=3) ----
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
  for i in [2..Length(fvals)] do
    fxy_i := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[i])));;
    Fsigma := SubstXYtoSigma(fxy_i);;
    res := SolveAugmented5(Fsigma, 0);;
    Print("[C6-elt", i, "] solvable=", res.solvable);;
    if res.solvable then
      Print(" legal=", res.legalOk, " charming=", res.charmOk, " direct_verify=", res.directOk,
            " witness_support=", res.witness_support, "\n");
      Add(results, rec(label:=Concatenation("C6-elt",String(i)), verdict:="SURVIVES-K5",
                       legal:=res.legalOk, charming:=res.charmOk, direct_verify:=res.directOk));;
    else
      Print(" DIES-AT-K5 fredholm=", res.fredholm);;
      if res.fredholm then Print(" fredholm_len=", res.fredholm_len,
                                  " ta_fails=", res.ta_fails, "/", res.ta_total); fi;
      Print("\n");
      Add(results, rec(label:=Concatenation("C6-elt",String(i)), verdict:="DIES-AT-K5"));;
    fi;
  od;;

  for i in [1..Length(m6list)] do
    Fsigma := SubstXYtoSigma(m6list[i]);;
    res := SolveAugmented5(Fsigma, 6);;
    Print("[m6-elt", i, "] solvable=", res.solvable);;
    if res.solvable then
      Print(" legal=", res.legalOk, " charming=", res.charmOk, " direct_verify=", res.directOk,
            " witness_support=", res.witness_support, "\n");
      Add(results, rec(label:=Concatenation("m6-elt",String(i)), verdict:="SURVIVES-K5",
                       legal:=res.legalOk, charming:=res.charmOk, direct_verify:=res.directOk));;
    else
      Print(" DIES-AT-K5 fredholm=", res.fredholm);;
      if res.fredholm then Print(" fredholm_len=", res.fredholm_len,
                                  " ta_fails=", res.ta_fails, "/", res.ta_total); fi;
      Print("\n");
      Add(results, rec(label:=Concatenation("m6-elt",String(i)), verdict:="DIES-AT-K5"));;
    fi;
  od;;

  Print("\nWINDOW ", r1.id, " K5 SUMMARY:\n");
  for rr in results do
    Print("  ", rr.label, ": ", rr.verdict);;
    if rr.verdict = "SURVIVES-K5" then
      Print("  legal=", rr.legal, " charming=", rr.charming, " direct_verify=", rr.direct_verify);;
    fi;
    Print("\n");
  od;
od;;

Print("\nK5_APPARATUS_DONE\n");
