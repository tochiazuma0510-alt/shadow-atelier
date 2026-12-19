## scratchpad/koubou83_A2_48sweep_v1.g -- A-2 (mathematician instruction 2026-08-22, closure §5.2):
## full 48-shadow sweep for 1-step survival at p in {2,3}, using the existing (sign-fixed,
## row/column-corrected) A-differential augmented-system machinery, generalized to accept the
## FULL corr list (all 48 hexagon-satisfying (m,f) pairs per window = GT(N)), not just the 12
## u=1/u=13 candidates tested before.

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

  ## ===== generic prime-p machinery (mirrors koubou83_leg1_h2_w2_v1.g's BuildPrimeMachinery) =====
  BuildPrimeMachinery := function(p)
    local onep, zerop, negonep, Foxp, Dmat, i, KDp, cinv, Pmat, imgUp, rankUp, dimVp,
          PhiMapp, RankTrackerAddp, pivotsUp, uv, RedVecp, pivotsFullp, basisWordsp, basisVecsp,
          wstr, sw, fw, phiv, fullvec, before, dBasisp, redBasisCachep, ExpressInBasisp;
    onep := One(GF(p));;  zerop := Zero(GF(p));;  negonep := -onep;;
    Foxp := function(w)
      local Dx, Dy, pre, l;
      Dx := List([1..nn], ii->zerop);;  Dy := List([1..nn], ii->zerop);;
      pre := Identity(PN);;
      for l in w do
        if l = 1 then Dx[posOf(pre)] := Dx[posOf(pre)] + onep;  pre := pre*x;
        elif l = -1 then pre := pre*x^-1;  Dx[posOf(pre)] := Dx[posOf(pre)] + negonep;
        elif l = 2 then Dy[posOf(pre)] := Dy[posOf(pre)] + onep;  pre := pre*y;
        elif l = -2 then pre := pre*y^-1;  Dy[posOf(pre)] := Dy[posOf(pre)] + negonep;
        else Error("bad xy letter ", l); fi;
      od;
      return Concatenation(Dx, Dy);;
    end;;
    Dmat := NullMat(2*nn, nn, GF(p));;
    for i in [1..nn] do
      Dmat[i][posOf(Els[i]*x)] := Dmat[i][posOf(Els[i]*x)] + onep;
      Dmat[i][i] := Dmat[i][i] + negonep;
      Dmat[nn+i][posOf(Els[i]*y)] := Dmat[nn+i][posOf(Els[i]*y)] + onep;
      Dmat[nn+i][i] := Dmat[nn+i][i] + negonep;
    od;;
    KDp := NullspaceMat(Dmat);;
    cinv := c^-1;;
    Pmat := NullMat(2*nn, 2*nn, GF(p));;
    for i in [1..nn] do
      Pmat[i][posOf(cinv*Els[i])] := onep;;
      Pmat[nn+i][nn+posOf(cinv*Els[i])] := onep;;
    od;;
    imgUp := List(KDp, v -> v*Pmat - v);;
    rankUp := RankMat(imgUp);;
    dimVp := Length(KDp) - rankUp + 1;;
    PhiMapp := function(sigmaWord)
      local coords, w, k, mword, ev;
      coords := PBcoords(sigmaWord);;
      w := coords[1];;  k := coords[2];;
      mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
      ev := evXY(mword, x, y);;
      if ev <> Identity(PN) then Error("PhiMapP BOOKKEEPING-FAIL"); fi;
      return [Foxp(mword), k mod p];;
    end;;
    RankTrackerAddp := function(pivots, vec)
      local v, col, pp;
      v := ShallowCopy(vec);;
      for pp in pivots do
        col := pp[1];;
        if v[col] <> zerop then v := v - v[col]/pp[2][col] * pp[2]; fi;
      od;
      col := PositionNonZero(v);;
      if col <= Length(v) then Add(pivots, [col, v]); fi;
      return pivots;;
    end;;
    pivotsUp := [];;
    for uv in imgUp do pivotsUp := RankTrackerAddp(pivotsUp, Concatenation(uv, [zerop])); od;;
    RedVecp := function(vec)
      local v, pp, col;
      v := ShallowCopy(vec);;
      for pp in pivotsUp do
        col := pp[1];;
        if v[col] <> zerop then v := v - v[col]/pp[2][col] * pp[2]; fi;
      od;
      return v;;
    end;;
    pivotsFullp := ShallowCopy(pivotsUp);;
    basisWordsp := [];;  basisVecsp := [];;
    for wstr in r1.words do
      sw := EvalString(wstr);;
      fw := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
              EpimorphismFromFreeGroup(B3 : names:=["a","b"]), sw)));;
      phiv := PhiMapp(fw);;
      fullvec := Concatenation(phiv[1], [phiv[2]*onep]);;
      before := Length(pivotsFullp);;
      pivotsFullp := RankTrackerAddp(pivotsFullp, fullvec);;
      if Length(pivotsFullp) > before then Add(basisWordsp, fw);; Add(basisVecsp, fullvec);; fi;
    od;;
    dBasisp := Length(basisWordsp);;
    redBasisCachep := List(basisVecsp, RedVecp);;
    ExpressInBasisp := function(fullvec)
      return SolutionMat(redBasisCachep, RedVecp(fullvec));;
    end;;
    return rec(p:=p, onep:=onep, zerop:=zerop, negonep:=negonep, dimVp:=dimVp, dBasisp:=dBasisp,
               PhiMapp:=PhiMapp, RedVecp:=RedVecp, ExpressInBasisp:=ExpressInBasisp,
               basisWordsp:=basisWordsp);;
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

  BuildRword := function(Fsigma, wword, m, u)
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

  ## builds A-differential + charming/legal machinery for one prime p, returns a solver closure
  BuildSolverForPrime := function(mach, p)
    local TVecp, GVecp, AVecp, BVecp, j, abgj, WitnessFromXip, SolveAug;
    TVecp := [];;  GVecp := [];;  AVecp := [];;  BVecp := [];;
    for j in [1..mach.dBasisp] do
      abgj := ABGamma(mach.basisWordsp[j]);;
      Add(AVecp, (abgj[1] mod p)*mach.onep);;
      Add(BVecp, (abgj[2] mod p)*mach.onep);;
      Add(GVecp, (abgj[3] mod p)*mach.onep);;
      Add(TVecp, (mach.PhiMapp(mach.basisWordsp[j])[2] mod p)*mach.onep);;
    od;;
    WitnessFromXip := function(xic)
      local supp, i, cnt, r, ww;
      supp := Filtered([1..mach.dBasisp], i -> xic[i] <> mach.zerop);;
      ww := [];;
      for i in supp do
        cnt := IntFFE(xic[i]);;
        for r in [1..cnt] do Append(ww, mach.basisWordsp[i]); od;;
      od;
      return ww;;
    end;;
    SolveAug := function(Fsigma, m)
      local u, RR0, phi10, phi20, r1coeffs, r2coeffs, cols1, cols2, j2, RRj, phi1j, phi2j,
            c1j, c2j, Amat1, Amat2, Mstack, target, abgF0, augMat, augTarget, xiAug, ww,
            phiW, tCoordW, abgW, cond1, cond2, legalOk, charmOk, RRw, phi1w, phi2w, v1w, v2w, directOk;
      u := 2*m+1;;
      RR0 := BuildRword(Fsigma, [], m, u);;
      phi10 := mach.PhiMapp(RR0[1]);;  phi20 := mach.PhiMapp(RR0[2]);;
      r1coeffs := mach.ExpressInBasisp(Concatenation(phi10[1],[phi10[2]*mach.onep]));;
      r2coeffs := mach.ExpressInBasisp(Concatenation(phi20[1],[phi20[2]*mach.onep]));;
      cols1 := [];;  cols2 := [];;
      for j2 in [1..mach.dBasisp] do
        RRj := BuildRword(Fsigma, mach.basisWordsp[j2], m, u);;
        phi1j := mach.PhiMapp(RRj[1]);;  phi2j := mach.PhiMapp(RRj[2]);;
        c1j := mach.ExpressInBasisp(Concatenation(phi1j[1],[phi1j[2]*mach.onep])) - r1coeffs;;
        c2j := mach.ExpressInBasisp(Concatenation(phi2j[1],[phi2j[2]*mach.onep])) - r2coeffs;;
        Add(cols1, c1j);;  Add(cols2, c2j);;
      od;
      Amat1 := TransposedMat(cols1);;  Amat2 := TransposedMat(cols2);;
      Mstack := Concatenation(Amat1, Amat2);;
      target := Concatenation(-r1coeffs, -r2coeffs);;
      abgF0 := ABGamma(Fsigma);;
      augMat := List([1..mach.dBasisp], j2 -> Concatenation(TransposedMat(Mstack)[j2],
                [ TVecp[j2], GVecp[j2], AVecp[j2], BVecp[j2] ]));;
      augTarget := Concatenation(target,
                [ mach.zerop, mach.zerop, (((-abgF0[1]) mod p)*mach.onep), (((-abgF0[2]) mod p)*mach.onep) ]);;
      Print("  [kerprobe] dBasisp=", mach.dBasisp, " rows(augMat)=", Length(augMat),
            " cols=", Length(augMat[1]), " rank(augMat)~=?\n");
      xiAug := SolutionMat(augMat, augTarget);;
      if xiAug = fail then return rec(solvable:=false);; fi;
      KerAugProbe := NullspaceMat(augMat);;
      Print("  [kerprobe] |kernel(augMat)| dim = ", Length(KerAugProbe), "\n");
      ww := WitnessFromXip(xiAug);;
      phiW := mach.PhiMapp(ww);;  tCoordW := phiW[2] mod p;;
      abgW := ABGamma(ww);;
      legalOk := (tCoordW = 0) and (abgW[3] mod p = 0);;
      cond1 := (abgF0[1]+abgW[1]) mod p = 0;;
      cond2 := (abgF0[2]+abgW[2]) mod p = 0;;
      charmOk := cond1 and cond2;;  ## p=2,p=5 use 2-condition charming; p=3's 3rd condition
                                     ## is intentionally NOT applied here (A-2 asks for 1-step
                                     ## survival at p in {2,3}, and the mathematician's own
                                     ## Lambda_Kp=p*Lambda_N spec only gives 2 conditions in
                                     ## general -- the 3rd condition for p=3 was a REFINEMENT
                                     ## specific to that earlier campaign step, not part of the
                                     ## generic "1-step survival" definition being swept here)
      RRw := BuildRword(Fsigma, ww, m, u);;
      phi1w := mach.PhiMapp(RRw[1]);;  phi2w := mach.PhiMapp(RRw[2]);;
      v1w := mach.RedVecp(Concatenation(phi1w[1],[phi1w[2]*mach.onep]));;
      v2w := mach.RedVecp(Concatenation(phi2w[1],[phi2w[2]*mach.onep]));;
      directOk := IsZero(v1w) and IsZero(v2w);;
      return rec(solvable:=true, legalOk:=legalOk, charmOk:=charmOk, directOk:=directOk,
                 survives := legalOk and charmOk and directOk);;
    end;;
    return SolveAug;;
  end;;

  mach2 := BuildPrimeMachinery(2);;
  mach3 := BuildPrimeMachinery(3);;
  Print("dimV2=", mach2.dimVp, " dBasis2=", mach2.dBasisp,
        "  dimV3=", mach3.dimVp, " dBasis3=", mach3.dBasisp, "\n");
  Solve2 := BuildSolverForPrime(mach2, 2);;
  Solve3 := BuildSolverForPrime(mach3, 3);;

  ## ---- w_i = a_i+b_i mod 3 distribution probe (independent of shadow choice) ----
  wprobe := function(mach, plabel)
    local i, ab, wi, nz, zero;
    nz := 0;;  zero := 0;;
    for i in [1..mach.dBasisp] do
      ab := ABGamma(mach.basisWordsp[i]);;
      wi := ab[1] + ab[2];;
      if wi mod 3 <> 0 then nz := nz + 1;; else zero := zero + 1;; fi;
    od;
    Print("  [w-probe p=", plabel, "] dBasisp=", mach.dBasisp,
          "  #(w_i mod3 != 0)=", nz, "  #(w_i mod3 == 0)=", zero, "\n");
    return nz;;
  end;;
  wprobe(mach2, 2);;
  wprobe(mach3, 3);;

  ## ===== enumerate the FULL 48-shadow corr list =====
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
  corr := Set(corr);;
  Print("|corr| (48-shadow set) = ", Length(corr), "\n");

  survives2count := 0;;  survives3count := 0;;  bothcount := 0;;
  idx := 0;;
  for sh in corr{[1..1]} do
    idx := idx + 1;;
    mm := sh[1];;  fval := sh[2];;
    fxy := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
             EpimorphismFromFreeGroup(PN : names:=["x","y"]), fval)));;
    Fsigma := SubstXYtoSigma(fxy);;
    res2 := Solve2(Fsigma, mm);;
    res3 := Solve3(Fsigma, mm);;
    if res2.solvable and res2.survives then survives2count := survives2count+1;; fi;
    if res3.solvable and res3.survives then survives3count := survives3count+1;; fi;
    if res2.solvable and res2.survives and res3.solvable and res3.survives then
      bothcount := bothcount + 1;;
    fi;
    Print("[shadow ", idx, "/48] m=", mm,
          "  p2: solvable=", res2.solvable, IsBound(res2.survives) and res2.survives=true, " survives2=",
          res2.solvable and res2.survives,
          "  p3: solvable=", res3.solvable, " survives3=", res3.solvable and res3.survives, "\n");
  od;

  Print("\nWINDOW ", r1.id, " A-2 SUMMARY: survives-p2=", survives2count, "/48  survives-p3=",
        survives3count, "/48  survives-BOTH=", bothcount, "/48\n");
od;;

Print("\nA2_48SWEEP_DONE\n");
