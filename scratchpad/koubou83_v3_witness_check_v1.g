## scratchpad/koubou83_v3_witness_check_v1.g -- commander instruction 2026-08-22: convention-
## independent, Phi-ONLY word-level check of the crosschecker's witness for the order2/
## DIES-AT-K disagreement. NO A1/A2 matrices, NO Fredholm lambda used anywhere in this file --
## measurement only, per instruction ("すり合わせ・再解釈・Aの修正はするな").

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");
Read("scratchpad/witness_gap_data.g");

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
  if k >= 0 then
    for i in [1..k] do Append(out, w); od;
  else
    for i in [1..(-k)] do Append(out, InvWord(w)); od;
  fi;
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
      nexti := PB_next[i][letter];;
      val := PB_valw[i][letter];;  kx := PB_valk[i][letter];;
      Append(accW, val);;  acck := acck + kx;;
      i := nexti;;
    else
      nexti := PB_next[i][letter];;
      val := PB_valw[nexti][letter];;  kx := PB_valk[nexti][letter];;
      Append(accW, InvWord(val));;  acck := acck - kx;;
      i := nexti;;
    fi;
  od;
  if i <> 1 then Error("PBcoords: word not in PB3 (i_L<>1), i_L=", i); fi;
  return [FreeReduce(accW), acck];;
end;;

one := One(GF(2));;  zero := Zero(GF(2));;

targetKey := ["1152_154161", "1152_154163"];;

for r1 in reps do
  Print("\n\n================ WINDOW ", r1.id, " ================\n");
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

  if r1.id[2] = 154161 then m0xy := [-1,-1,-1,-1,-1,-1];;  wKey := "1152_154161";;
  else m0xy := RepWord([-1,-2], 3);;  wKey := "1152_154163";;
  fi;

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
  m0check := (evXY(m0xy, x, y) = c^-1);;
  Print("m0 check: ", m0check, "\n");
  if not m0check then Error("m0 pin failed"); fi;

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
  Print("dim Ker D = ", Length(KD), " (expect 193)\n");

  cinv := c^-1;;
  Pmat := NullMat(2*n, 2*n, GF(2));;
  for i in [1..n] do
    Pmat[i][posOf(cinv*Els[i])] := one;;
    Pmat[n+i][n+posOf(cinv*Els[i])] := one;;
  od;;
  imgU := List(KD, v -> v*Pmat - v);;
  rankU := RankMat(imgU);;
  Print("rankU = ", rankU, "\n");

  PhiMap := function(sigmaWord)
    local coords, w, k, mword, ev;
    coords := PBcoords(sigmaWord);;
    w := coords[1];;  k := coords[2];;
    mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
    ev := evXY(mword, x, y);;
    if ev <> Identity(PN) then Error("PhiMap: assertion ev(mword)=1 FAILED -- BOOKKEEPING-FAIL"); fi;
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
  Print("pivotsU built: ", Length(pivotsU), "\n");

  RedVec := function(vec)
    local v, p, col;
    v := ShallowCopy(vec);;
    for p in pivotsU do
      col := p[1];;
      if v[col] <> zero then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    return v;;
  end;;

  ## --------- the actual measurement (per commander instruction) ---------
  if wKey = "1152_154161" then Fpin := GAP_F_1152_154161;; Wexp := GAP_W_1152_154161;;
  else Fpin := GAP_F_1152_154163;; Wexp := GAP_W_1152_154163;;
  fi;

  ## sanity: does Fpin evaluate to a genuine element of PN and match this window's own
  ## order2 representative f_sigma_word pin (external check only, informational)
  Print("Fpin (exported f_sigma_word) length=", Length(Fpin), "\n");

  candWord := FreeReduce(Concatenation(Fpin, Wexp));;
  Print("f.w free-reduced length = ", Length(candWord), "\n");

  m := 0;;  u := 1;;
  lhs1 := Concatenation(ListWithIdenticalEntries(u,1), InvWord(candWord),
                        ListWithIdenticalEntries(u,2), candWord);;
  rhs1 := Concatenation(InvWord(candWord), [1,2]);;
  R1word := FreeReduce(Concatenation(lhs1, InvWord(rhs1)));;

  lhs2 := Concatenation(InvWord(candWord), ListWithIdenticalEntries(u,2), candWord,
                        ListWithIdenticalEntries(u,1));;
  rhs2 := Concatenation([2,1], candWord);;
  R2word := FreeReduce(Concatenation(lhs2, InvWord(rhs2)));;

  phi1 := PhiMap(R1word);;  phi2 := PhiMap(R2word);;
  v1 := RedVec(Concatenation(phi1[1], [phi1[2]*one]));;
  v2 := RedVec(Concatenation(phi2[1], [phi2[2]*one]));;

  Print("red(PhiMap(R1(f.w))) bits = ", List(v1, e->IntFFE(e)), "\n");
  Print("red(PhiMap(R1(f.w))) IS ZERO = ", IsZero(v1), "\n");
  Print("red(PhiMap(R2(f.w))) bits = ", List(v2, e->IntFFE(e)), "\n");
  Print("red(PhiMap(R2(f.w))) IS ZERO = ", IsZero(v2), "\n");
od;;

Print("\nWITNESS_CHECK_DONE\n");
