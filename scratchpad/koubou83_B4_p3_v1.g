## scratchpad/koubou83_B4_p3_v1.g -- B-4: p=3 apparatus (commander instruction 2026-08-22,
## mathematician spec 6.2). V3 = H_1(N;F3) via Fox calculus mod 3 (SIGNS MATTER -- x^-1
## contributes -1, NOT +1 as in the mod-2 shortcut). D3 (384x192, GF(3)), Ker D3, U3=(phi-1)KerD3,
## [t] coordinate = k mod 3. Prediction: dim V3 ~ 97 (154161) / 49 (154163). Calibration: unit
## shadow [0,1] gives r=0; family y^n*x^-n (n=4, n=1 mod 3) gives r=0. If either calibration
## fails, STOP (do not proceed to verdicts).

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

  ## Fox derivative mod 3 -- SIGNS MATTER (x^-1 contributes -1, not +1)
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

  ## D3 matrix (384x192, GF(3)): row i (x-block) = +1 at Els[i]*x, -1 at Els[i] (i.e. u(x-1))
  D3mat := NullMat(2*n, n, GF(3));;
  for i in [1..n] do
    D3mat[i][posOf(Els[i]*x)] := D3mat[i][posOf(Els[i]*x)] + one3;
    D3mat[i][i] := D3mat[i][i] + negone3;
    D3mat[n+i][posOf(Els[i]*y)] := D3mat[n+i][posOf(Els[i]*y)] + one3;
    D3mat[n+i][i] := D3mat[n+i][i] + negone3;
  od;;
  rankD3 := RankMat(D3mat);;
  KD3 := NullspaceMat(D3mat);;
  Print("rank D3 = ", rankD3, " (expect ", n-1, ")   dim Ker D3 = ", Length(KD3), " (expect 193)\n");

  ## canary: Fox3(w)*D3 = e_{ev(w)} - e_1  (mod 3 version of the Fox identity: check sign)
  foxOk3 := true;;
  for tw in [[1,1],[2,2],[1,2,-1,-2],[1,1,2,2,2]] do
    lhs := Fox3(tw)*D3mat;;
    ev := evXY(tw, x, y);;
    rhs := List([1..n], i->zero3);;
    rhs[posOf(ev)] := rhs[posOf(ev)] + one3;;  rhs[1] := rhs[1] + negone3;;
    if lhs <> rhs then foxOk3 := false;; Print("  FOX3 IDENTITY FAIL on ", tw, " lhs=",lhs," rhs=",rhs,"\n"); fi;
  od;;
  Print("Fox3 identity (Fox3(w)*D3 = e_ev(w) - e_1) on 4 test words: ", foxOk3, "\n");
  if not foxOk3 then Error("Fox3 identity failed -- STOP before proceeding"); fi;

  ## phi3 = left mult by cinv=c^-1 on F3[G]^2
  cinv := c^-1;;
  P3mat := NullMat(2*n, 2*n, GF(3));;
  for i in [1..n] do
    P3mat[i][posOf(cinv*Els[i])] := one3;;
    P3mat[n+i][n+posOf(cinv*Els[i])] := one3;;
  od;;
  imgU3 := List(KD3, v -> v*P3mat - v);;
  rankU3 := RankMat(imgU3);;
  dimV3 := Length(KD3) - rankU3 + 1;;
  Print("rankU3=", rankU3, "  dim(KerD3/U3)=", Length(KD3)-rankU3, "  dim V3 = ", dimV3, "\n");
  if r1.id[2] = 154161 then predDimV3 := 97;; else predDimV3 := 49;; fi;
  Print("PREDICTED dim V3 = ", predDimV3, "  MATCH = ", dimV3 = predDimV3, "\n");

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
  Print("dBasis3 (from N's own generating words, F3) = ", dBasis3, " (expect dimV3=", dimV3, ")\n");

  ## ---------------- calibration 1: unit shadow [0,1] (m=0, f=identity) gives r=0 ----------------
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

  RRunit := BuildRword3([], [], 0, 1);;   ## f=identity (empty sigma word), m=0,u=1
  phi1u := PhiMap3(RRunit[1]);;  phi2u := PhiMap3(RRunit[2]);;
  v1u := RedVec3(Concatenation(phi1u[1],[phi1u[2]*one3]));;
  v2u := RedVec3(Concatenation(phi2u[1],[phi2u[2]*one3]));;
  Print("CALIBRATION 1 (unit shadow [0,1]): r1=0? ", IsZero(v1u), "  r2=0? ", IsZero(v2u), "\n");

  ## ---------------- calibration 2: family y^n x^-n, n=4 (n=1 mod 3), m=0,u=1 ----------------
  n4 := 4;;
  fam_xy := Concatenation(ListWithIdenticalEntries(n4,2), ListWithIdenticalEntries(n4,-1));;  ## y^4 x^-4
  fam_sigma := SubstXYtoSigma(fam_xy);;
  RRfam := BuildRword3(fam_sigma, [], 0, 1);;
  phi1f := PhiMap3(RRfam[1]);;  phi2f := PhiMap3(RRfam[2]);;
  v1f := RedVec3(Concatenation(phi1f[1],[phi1f[2]*one3]));;
  v2f := RedVec3(Concatenation(phi2f[1],[phi2f[2]*one3]));;
  Print("CALIBRATION 2 (y^4*x^-4, n=4=1 mod 3): r1=0? ", IsZero(v1f), "  r2=0? ", IsZero(v2f), "\n");

  calibOk := IsZero(v1u) and IsZero(v2u) and IsZero(v1f) and IsZero(v2f);;
  Print("CALIBRATION OVERALL PASS = ", calibOk, "\n");
  if not calibOk then
    Print("*** CALIBRATION FAILED -- STOPPING before any verdict for this window ***\n");
  fi;

  ## K3_ord: [x^12], [c^kappa] mod 3
  x12sigma := ListWithIdenticalEntries(24, 1);;
  ckappaSigma := RepWord([1,2,1,1,2,1], kappa);;
  evSigma := function(w)
    local acc, l;
    acc := s1^0;;
    for l in w do
      if l=1 then acc:=acc*s1; elif l=-1 then acc:=acc*s1^-1;
      elif l=2 then acc:=acc*s2; elif l=-2 then acc:=acc*s2^-1;
      else Error("bad sigma letter ", l); fi;
    od;
    return acc;;
  end;;
  x12inN := (evSigma(x12sigma) = Identity(Bq));;
  Print("[x^12] in_N = ", x12inN);;
  if x12inN then
    phix12 := PhiMap3(x12sigma);;
    vx12 := RedVec3(Concatenation(phix12[1],[phix12[2]*one3]));;
    Print("  Phi3_red([x^12]) is_zero=", IsZero(vx12));;
  fi;
  Print("\n");
  ckappainN := (evSigma(ckappaSigma) = Identity(Bq));;
  Print("[c^kappa] in_N = ", ckappainN);;
  if ckappainN then
    phick := PhiMap3(ckappaSigma);;
    vck := RedVec3(Concatenation(phick[1],[phick[2]*one3]));;
    Print("  Phi3_red([c^kappa]) is_zero=", IsZero(vck));;
  fi;
  Print("\n");
od;;

Print("\nB4_SETUP_CALIB_DONE\n");
