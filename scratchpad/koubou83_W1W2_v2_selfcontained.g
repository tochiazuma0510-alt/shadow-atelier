## scratchpad/koubou83_W1W2_v2_selfcontained.g -- self-contained W-1/W-2 (mathematician instruction
## 2026-08-22): rebuilds C6-elt2/C6-elt3's Fsigma + re-solves the (deterministic, non-random)
## augmented system for their witness, then computes:
##   W-1: (a,b) of f'=Fsigma*witness (the ACTUAL PRODUCT) -- prediction P-83-3: (0,0)
##   W-2: free-group (no relations) test f'*theta(f')=1 and tau^2(f')*tau(f')*f'=1 -- prediction FALSE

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

UndoubleSigmaToXY := function(sigmaWord)
  local out, i, l1, l2;
  out := [];
  i := 1;;
  while i <= Length(sigmaWord) do
    l1 := sigmaWord[i];;  l2 := sigmaWord[i+1];;
    if l1 <> l2 then Error("UndoubleSigmaToXY: not a valid doubling at position ", i, ": ", l1, ",", l2); fi;
    if l1 = 1 then Add(out, 1); elif l1 = -1 then Add(out, -1);
    elif l1 = 2 then Add(out, 2); elif l1 = -2 then Add(out, -2);
    else Error("bad sigma letter ", l1); fi;
    i := i + 2;;
  od;
  return out;;
end;;

ThetaWordFree := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Add(out, 2); elif l = -1 then Add(out, -2);
    elif l = 2 then Add(out, 1); elif l = -2 then Add(out, -1);
    else Error("bad xy letter ", l); fi;
  od;
  return FreeReduce(out);;
end;;

TauWordFree := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Append(out, [2]);
    elif l = -1 then Append(out, [-2]);
    elif l = 2 then Append(out, [-2,-1]);
    elif l = -2 then Append(out, [1,2]);
    else Error("bad xy letter ", l); fi;
  od;
  return FreeReduce(out);;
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

  SolveAugmented := function(Fsigma, m)
    local u, RR0, phi10, phi20, r1coeffs, r2coeffs, cols1, cols2, j, RRj, phi1j, phi2j,
          c1j, c2j, Amat1, Amat2, Mstack, target, abgF0, augMat, augTarget, xiAug, wr;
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
    abgF0 := ABGamma(Fsigma);;
    augMat := List([1..dBasis3], j -> Concatenation(TransposedMat(Mstack)[j],
              [ TVec3[j], GVec3[j], AVec3[j], BVec3[j] ]));;
    augTarget := Concatenation(target,
              [ zero3, zero3, (((-abgF0[1]) mod 3)*one3), (((-abgF0[2]) mod 3)*one3) ]);;
    xiAug := SolutionMat(augMat, augTarget);;
    if xiAug = fail then return rec(solvable:=false);; fi;
    wr := WitnessFromXi(xiAug);;
    return rec(solvable:=true, witness_word:=wr[1]);;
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

  RunW1W2 := function(label, Fsigma, witnessWord)
    local fprime, ab, fxyprime, Htheta, tau1, tau2, Htau;
    fprime := FreeReduce(Concatenation(Fsigma, witnessWord));;
    ab := ABGamma(fprime);;
    Print("[W-1][", label, "] (a,b,gamma)_f' = ", ab, "  [PREDICTION P-83-3: (0,0)]\n");
    fxyprime := UndoubleSigmaToXY(fprime);;
    Htheta := FreeReduce(Concatenation(fxyprime, ThetaWordFree(fxyprime)));;
    tau1 := TauWordFree(fxyprime);;
    tau2 := TauWordFree(tau1);;
    Htau := FreeReduce(Concatenation(tau2, Concatenation(tau1, fxyprime)));;
    Print("[W-2][", label, "] f'*theta(f')=1(free): ", Htheta = [],
          "   tau^2(f')*tau(f')*f'=1(free): ", Htau = [],
          "  [PREDICTION: both FALSE]\n");
  end;;

  for i in [2,3] do
    fxy_i := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[i])));;
    Fsigma_i := SubstXYtoSigma(fxy_i);;
    res := SolveAugmented(Fsigma_i, 0);;
    Print("[C6-elt", i, "] SolveAugmented(m=0) solvable=", res.solvable, "\n");
    if res.solvable then
      RunW1W2(Concatenation("C6-elt", String(i)), Fsigma_i, res.witness_word);;
    else
      Print("  *** UNEXPECTED: main sweep found this solvable but rebuild here did not ***\n");
    fi;
  od;
od;;

Print("\nW1W2_DONE\n");
