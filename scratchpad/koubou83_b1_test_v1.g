## scratchpad/koubou83_b1_test_v1.g -- B-1 (commander instruction 2026-08-22, A-independent):
## measure Phi_red([x^12]), Phi_red([y^12]), Phi_red([c^kappa]) and neighboring powers, check
## the identity t^2 = x^-12 c^2 (mod K), to help determine K_ord in {12,24}. Uses ONLY the
## Phi/PBcoords/Fox2/RedVec sub-pipeline (no A1/A2, per the frozen matrix-lane instruction).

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

one := One(GF(2));;  zero := Zero(GF(2));;
CsigmaWord := [1,2,1,1,2,1];;   ## c = (s1 s2 s1)^2 as a sigma-word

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
  Print("kappa=", kappa, "\n");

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
  Print("dimV=", dimV, "\n");

  PhiMap := function(sigmaWord)
    local coords, w, k, mword, ev;
    coords := PBcoords(sigmaWord);;
    w := coords[1];;  k := coords[2];;
    mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
    ev := evXY(mword, x, y);;
    if ev <> Identity(PN) then Error("PhiMap BOOKKEEPING-FAIL -- element not in N"); fi;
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

  ## sigma-level membership check (Bq): is a given sigma-word's evaluation the identity of Bq?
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

  MeasureElt := function(label, sigmaWord)
    local inN, phiv, redv;
    inN := (evSigma(sigmaWord) = Identity(Bq));;
    Print(label, ": sigma-word length=", Length(sigmaWord), " in_N(Bq)=", inN);
    if inN then
      phiv := PhiMap(sigmaWord);;
      redv := RedVec(Concatenation(phiv[1],[phiv[2]*one]));;
      Print("  Phi_red_weight=", Number(redv, e->e<>zero), " k_bit=", phiv[2] mod 2,
            " Phi_red_is_zero=", IsZero(redv));
      Print("\n");
      return redv;;
    else
      Print("  (NOT in N -- skipped Phi)\n");
      return fail;;
    fi;
  end;;

  ## x^12, x^24, y^12, y^24 as sigma-words (x=[1,1], so x^12 = [1]*24 letters)
  x12sigma := ListWithIdenticalEntries(24, 1);;   ## x^12 = (s1^2)^12 = s1^24
  x24sigma := ListWithIdenticalEntries(48, 1);;
  y12sigma := ListWithIdenticalEntries(24, 2);;
  y24sigma := ListWithIdenticalEntries(48, 2);;
  ckappaSigma := RepWord(CsigmaWord, kappa);;
  c2kappaSigma := RepWord(CsigmaWord, 2*kappa);;

  redX12 := MeasureElt("[x^12]", x12sigma);;
  redX24 := MeasureElt("[x^24]", x24sigma);;
  redY12 := MeasureElt("[y^12]", y12sigma);;
  redY24 := MeasureElt("[y^24]", y24sigma);;
  redCkappa := MeasureElt("[c^kappa]", ckappaSigma);;
  redC2kappa := MeasureElt("[c^2kappa]", c2kappaSigma);;

  ## c^2 as a sigma-word (may or may not be in N depending on kappa)
  c2sigma := RepWord(CsigmaWord, 2);;
  redC2 := MeasureElt("[c^2]", c2sigma);;

  ## t := m0 * c ; check t in N, then t^2 vs x^-12 c^2
  SubstXYtoSigmaLocal := function(xyword)
    local out, l;
    out := [];
    for l in xyword do
      if l = 1 then Append(out, [1,1]); elif l = -1 then Append(out, [-1,-1]);
      elif l = 2 then Append(out, [2,2]); elif l = -2 then Append(out, [-2,-2]);
      else Error("bad xy letter ", l); fi;
    od;
    return out;;
  end;;
  m0sigma := SubstXYtoSigmaLocal(m0xy);;
  tsigma := FreeReduce(Concatenation(m0sigma, CsigmaWord));;
  Print("t = m0*c : in_N(Bq)=", evSigma(tsigma) = Identity(Bq), "\n");
  t2sigma := FreeReduce(Concatenation(tsigma, tsigma));;
  redT2 := MeasureElt("[t^2]", t2sigma);;

  ## identity check: t^2 =?= x^-12 * c^2  (as elements of Bq, exact -- not just mod K)
  xInv12c2sigma := FreeReduce(Concatenation(InvWord(x12sigma), c2sigma));;
  Print("t^2 == x^-12*c^2 (exact, in Bq) : ", evSigma(t2sigma) = evSigma(xInv12c2sigma), "\n");
  if evSigma(xInv12c2sigma) = Identity(Bq) then
    redXInv12C2 := MeasureElt("[x^-12*c^2]", xInv12c2sigma);;
  fi;

  ## [x^12] =?= [c^2] check (both as V-classes, if both in N)
  if redX12 <> fail and redC2 <> fail then
    Print("[x^12] == [c^2] (as V-classes) : ", redX12 = redC2, "\n");
  else
    Print("[x^12] == [c^2] check: SKIPPED (one or both not in N)\n");
  fi;
od;;

Print("\nB1_TEST_DONE\n");
