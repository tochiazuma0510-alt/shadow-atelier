## scratchpad/koubou83_leg1_h2_w2_v1.g -- mathematician's revised ruling 2026-08-22, items (1)-(4):
## (1) LEG-1 normalization (w -> w.t^-gamma) + normal representative f'' construction
##     (f'' := f.w'.k with gamma(f'')=0 and [f'']=(0,0) EXACTLY) + retroactive LEG-GAP-1 audit
##     of the v3.1 (mod-2, K-depth) witnesses.
## (2) dim H^2(B3,V_p;F_p) = dim V_p - rank(im(1+rho_Delta) + im(1+rho_delta+rho_delta^2)),
##     built via DIRECT basis-word-level conjugation (Delta=sigma1 sigma2 sigma1,
##     delta=sigma1 sigma2), NOT via matrix composition (explicit warning heeded).
##     Run for BOTH p=3 (this campaign) and p=2 (retest against the known 23/11).
## (3) W-2 proper: f'' in F2 (gamma=0) -> rewrite via PBcoords to an xy-word (k-component must
##     be exactly 0) -> apply the EXISTING xy-word theta/tau free-group test.
## (4) W-1: record only, no further action (already ruled: (-72,-18) in 3*Lambda_N confirms
##     P-83-3's first claim).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");
Read("scratchpad/v31_witness_data.g");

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

## xy-word theta/tau (reused verbatim from koubou83_taskZ_v1.g)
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

Dsig := [1,2,1];;   ## Delta = sigma1 sigma2 sigma1
dsig := [1,2];;     ## delta = sigma1 sigma2
d2sig := FreeReduce(Concatenation([1,2],[1,2]));;  ## delta^2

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
  t_sigma := FreeReduce(Concatenation(SubstXYtoSigma(m0xy), [1,2,1,1,2,1]));;  ## t = m0*c
  t_ab_full := ABGamma(t_sigma);;
  t_ab_is_zero := (t_ab_full[1]=0) and (t_ab_full[2]=0);;
  Print("ABGamma(t) = ", t_ab_full, " (a,b)=(0,0) exactly: ", t_ab_is_zero, "\n");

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

  ## ===== generic prime-p machinery builder =====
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

  mach3 := BuildPrimeMachinery(3);;
  mach2 := BuildPrimeMachinery(2);;
  Print("dimV3=", mach3.dimVp, " dBasis3=", mach3.dBasisp,
        "   dimV2=", mach2.dimVp, " dBasis2=", mach2.dBasisp, "\n");

  ## ===== H^2 dimension: direct basis-word-level conjugation (no matrix composition) =====
  ComputeH2Dim := function(mach)
    local M1, M2, j, nj, conjD, conjd, conjd2, phiD, phid, phid2, colD, cold, cold2,
          ej, rowM1, rowM2;
    M1 := [];;  M2 := [];;
    for j in [1..mach.dBasisp] do
      nj := mach.basisWordsp[j];;
      conjD := FreeReduce(Concatenation(Dsig, nj, InvWord(Dsig)));;
      conjd := FreeReduce(Concatenation(dsig, nj, InvWord(dsig)));;
      conjd2 := FreeReduce(Concatenation(d2sig, nj, InvWord(d2sig)));;
      phiD := mach.PhiMapp(conjD);;  colD := mach.ExpressInBasisp(Concatenation(phiD[1],[phiD[2]*mach.onep]));;
      phid := mach.PhiMapp(conjd);;  cold := mach.ExpressInBasisp(Concatenation(phid[1],[phid[2]*mach.onep]));;
      phid2 := mach.PhiMapp(conjd2);; cold2 := mach.ExpressInBasisp(Concatenation(phid2[1],[phid2[2]*mach.onep]));;
      ej := List([1..mach.dBasisp], kk->mach.zerop);;  ej[j] := mach.onep;;
      rowM1 := ej + colD;;
      rowM2 := ej + cold + cold2;;
      Add(M1, rowM1);;  Add(M2, rowM2);;
    od;
    return rec(rank_combined := RankMat(Concatenation(M1,M2)), dimH2 := mach.dBasisp - RankMat(Concatenation(M1,M2)));;
  end;;

  h2res3 := ComputeH2Dim(mach3);;
  Print("H2(B3,V3;F3): rank(im(1+D)+im(1+d+d2))=", h2res3.rank_combined,
        "  dimH2 = dBasis3 - rank = ", h2res3.dimH2, "\n");
  h2res2 := ComputeH2Dim(mach2);;
  Print("H2(B3,V2;F2): rank(im(1+D)+im(1+d+d2))=", h2res2.rank_combined,
        "  dimH2 = dBasis2 - rank = ", h2res2.dimH2, "\n");

  ## ===== LEG-GAP-1 retroactive audit: v3.1 (mod-2, K-depth) witnesses =====
  if r1.id[2] = 154161 then
    Print("\n[LEG-GAP-1] v3.1 K-depth (mod2) witness gamma audit, window154161:\n");
    Print("  order2: gamma(w) = ", ABGamma(V31_W154161_order2_W)[3], "\n");
    Print("  order3: gamma(w) = ", ABGamma(V31_W154161_order3_W)[3], " (witness is empty=[])\n");
  else
    Print("\n[LEG-GAP-1] v3.1 K-depth (mod2) witness gamma audit, window154163:\n");
    Print("  order2: gamma(w) = ", ABGamma(V31_W154163_order2_W)[3], "\n");
    Print("  order3: gamma(w) = ", ABGamma(V31_W154163_order3_W)[3], " (witness is empty=[])\n");
  fi;

  ## ===== per-candidate: SolveAugmentedBase (p=3, sign-fixed) -> LEG-1 normalize -> f'' =====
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
  WitnessFromXi3 := function(xic)
    local supp, i, cnt, r, ww;
    supp := Filtered([1..mach3.dBasisp], i -> xic[i] <> mach3.zerop);;
    ww := [];;
    for i in supp do
      cnt := IntFFE(xic[i]);;
      for r in [1..cnt] do Append(ww, mach3.basisWordsp[i]); od;;
    od;
    return ww;;
  end;;
  TVec3 := [];;  GVec3 := [];;  AVec3 := [];;  BVec3 := [];;  ABGammaExact3 := [];;
  for j in [1..mach3.dBasisp] do
    abgj := ABGamma(mach3.basisWordsp[j]);;
    Add(ABGammaExact3, abgj);;
    Add(AVec3, (abgj[1] mod 3)*mach3.onep);;
    Add(BVec3, (abgj[2] mod 3)*mach3.onep);;
    Add(GVec3, (abgj[3] mod 3)*mach3.onep);;
    Add(TVec3, (mach3.PhiMapp(mach3.basisWordsp[j])[2] mod 3)*mach3.onep);;
  od;;
  ## integer (a,b,gamma) lattice matrix for exact k-construction (3 columns, not just 2 --
  ## found empirically that t itself has (a,b)!=(0,0), so a t-alone correction cannot
  ## independently zero gamma; gamma is an exact additive homomorphism just like a,b, so a
  ## single 3D integer solve targeting (a,b,gamma)=(0,0,0) simultaneously is the correct fix.)
  ABGIntMat := List(ABGammaExact3, v -> [v[1],v[2],v[3]]);;

  SolveAugmentedBase3 := function(Fsigma, m)
    local u, RR0, phi10, phi20, r1coeffs, r2coeffs, cols1, cols2, j, RRj, phi1j, phi2j,
          c1j, c2j, Amat1, Amat2, Mstack, target, abgF0, augMat, augTarget, xiAug;
    u := 2*m+1;;
    RR0 := BuildRword3(Fsigma, [], m, u);;
    phi10 := mach3.PhiMapp(RR0[1]);;  phi20 := mach3.PhiMapp(RR0[2]);;
    r1coeffs := mach3.ExpressInBasisp(Concatenation(phi10[1],[phi10[2]*mach3.onep]));;
    r2coeffs := mach3.ExpressInBasisp(Concatenation(phi20[1],[phi20[2]*mach3.onep]));;
    cols1 := [];;  cols2 := [];;
    for j in [1..mach3.dBasisp] do
      RRj := BuildRword3(Fsigma, mach3.basisWordsp[j], m, u);;
      phi1j := mach3.PhiMapp(RRj[1]);;  phi2j := mach3.PhiMapp(RRj[2]);;
      c1j := mach3.ExpressInBasisp(Concatenation(phi1j[1],[phi1j[2]*mach3.onep])) - r1coeffs;;
      c2j := mach3.ExpressInBasisp(Concatenation(phi2j[1],[phi2j[2]*mach3.onep])) - r2coeffs;;
      Add(cols1, c1j);;  Add(cols2, c2j);;
    od;
    Amat1 := TransposedMat(cols1);;  Amat2 := TransposedMat(cols2);;
    Mstack := Concatenation(Amat1, Amat2);;
    target := Concatenation(-r1coeffs, -r2coeffs);;
    abgF0 := ABGamma(Fsigma);;
    augMat := List([1..mach3.dBasisp], j -> Concatenation(TransposedMat(Mstack)[j],
              [ TVec3[j], GVec3[j], AVec3[j], BVec3[j] ]));;
    augTarget := Concatenation(target,
              [ mach3.zerop, mach3.zerop, (((-abgF0[1]) mod 3)*mach3.onep), (((-abgF0[2]) mod 3)*mach3.onep) ]);;
    xiAug := SolutionMat(augMat, augTarget);;
    if xiAug = fail then return fail; fi;
    return WitnessFromXi3(xiAug);;
  end;;

  ## builds f'' from f (sigma) and its found witness w: solve for k exactly in ALL THREE
  ## (a,b,gamma) invariants simultaneously (gamma is an exact additive homomorphism just like
  ## a,b -- found empirically that t alone has (a,b)!=(0,0), so a t-only correction cannot
  ## independently zero gamma; a single 3D integer solve is the correct, general fix).
  BuildNormalRep := function(label, Fsigma, w)
    local fw, abgFw, target_k, kcoeffs, kword, i, cnt, r, fpp, abFpp, gammaFpp, ok;
    fw := FreeReduce(Concatenation(Fsigma, w));;
    abgFw := ABGamma(fw);;
    target_k := [ -abgFw[1], -abgFw[2], -abgFw[3] ];;
    kcoeffs := SolutionIntMat(ABGIntMat, target_k);;
    Print("  [", label, "] [f.w]=(a,b,gamma)=", abgFw, " kcoeffs_found=", kcoeffs <> fail, "\n");
    if kcoeffs = fail then
      Print("    *** SolutionIntMat FAILED -- target not in the integer span of basisWords3's (a,b,gamma) ***\n");
      return fail;;
    fi;
    kword := [];;
    for i in [1..Length(kcoeffs)] do
      cnt := kcoeffs[i];;
      if cnt > 0 then for r in [1..cnt] do Append(kword, mach3.basisWordsp[i]); od;;
      elif cnt < 0 then for r in [1..(-cnt)] do Append(kword, InvWord(mach3.basisWordsp[i])); od;; fi;
    od;
    fpp := FreeReduce(Concatenation(fw, kword));;
    abFpp := ABGamma(fpp);;
    gammaFpp := abFpp[3];;
    ok := (abFpp[1]=0) and (abFpp[2]=0) and (gammaFpp=0);;
    Print("    f''=(f.w.k): (a,b,gamma)=", abFpp, "  EXACT-ZERO-CHECK=", ok, "\n");
    Print("    RAWEXPORT[", label, "] f_sigma=", Fsigma, "\n");
    Print("    RAWEXPORT[", label, "] w=", w, "\n");
    Print("    RAWEXPORT[", label, "] k=", kword, "\n");
    Print("    RAWEXPORT[", label, "] fpp=", fpp, "\n");
    return rec(fpp:=fpp, kword:=kword, ab_exact:=abFpp, ok:=ok);;
  end;;

  ## W-2 proper test on a normalized representative f'' (gamma=0, must rewrite cleanly to xy)
  RunW2 := function(label, fpp)
    local coords, xyw, kcomp, Htheta, tau1, tau2, Htau;
    coords := PBcoords(fpp);;
    xyw := coords[1];;  kcomp := coords[2];;
    Print("  [W-2][", label, "] PBcoords k-component=", kcomp, " (must be 0)\n");
    if kcomp <> 0 then
      Print("    *** k-component nonzero -- f'' is NOT purely in F2 side, W-2 not applicable ***\n");
      return fail;;
    fi;
    Htheta := FreeReduce(Concatenation(xyw, ThetaWordFree(xyw)));;
    tau1 := TauWordFree(xyw);;
    tau2 := TauWordFree(tau1);;
    Htau := FreeReduce(Concatenation(tau2, Concatenation(tau1, xyw)));;
    Print("    f''*theta(f'')=1(free): ", Htheta = [], "   tau^2(f'')*tau(f'')*f''=1(free): ", Htau = [], "\n");
    return rec(theta_ok := Htheta=[], tau_ok := Htau=[]);;
  end;;

  ## ===== the 26-row candidate list (base m, sign-fixed augmented solve) =====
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

  Print("\n[LEG-1 + f'' + W-2] per candidate (base m):\n");
  ## PC-fam-n4 (the interesting case that motivated all of this)
  fxy_fam := Concatenation(ListWithIdenticalEntries(4,2),ListWithIdenticalEntries(4,-1));;
  Fsig_fam := SubstXYtoSigma(fxy_fam);;
  w_fam := SolveAugmentedBase3(Fsig_fam, 0);;
  if w_fam <> fail then
    nr := BuildNormalRep("PC-fam-n4", Fsig_fam, w_fam);;
    if nr <> fail and nr.ok then RunW2("PC-fam-n4", nr.fpp);; fi;
  fi;

  ## C6-elt2..6
  for i in [2..Length(fvals)] do
    fxy_i := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
               EpimorphismFromFreeGroup(PN : names:=["x","y"]), fvals[i])));;
    Fsigma_i := SubstXYtoSigma(fxy_i);;
    w_i := SolveAugmentedBase3(Fsigma_i, 0);;
    if w_i <> fail then
      nr := BuildNormalRep(Concatenation("C6-elt",String(i)), Fsigma_i, w_i);;
      if nr <> fail and nr.ok then RunW2(Concatenation("C6-elt",String(i)), nr.fpp);; fi;
    else
      Print("  [C6-elt", i, "] SolveAugmentedBase3 FAILED at base m\n");
    fi;
  od;;

  ## m6-elt1..6
  for i in [1..Length(m6list)] do
    Fsigma_i := SubstXYtoSigma(m6list[i]);;
    w_i := SolveAugmentedBase3(Fsigma_i, 6);;
    if w_i <> fail then
      nr := BuildNormalRep(Concatenation("m6-elt",String(i)), Fsigma_i, w_i);;
      if nr <> fail and nr.ok then RunW2(Concatenation("m6-elt",String(i)), nr.fpp);; fi;
    else
      Print("  [m6-elt", i, "] SolveAugmentedBase3 FAILED at base m\n");
    fi;
  od;;
od;;

Print("\nLEG1_H2_W2_DONE\n");
