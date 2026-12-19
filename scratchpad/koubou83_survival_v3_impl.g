## scratchpad/koubou83_survival_v3_impl.g -- FULL implementation of the mathematician's
## R-b/rec-1 recipe (2026-08-22), sections 1-9. Independent implementation (not a copy of
## k83_math_*.g, though cross-checked against their published numeric results as canaries).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");

## ===================== 1. fixed objects =====================
BF3 := FreeGroup("a","b");;
brel := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3/[brel];;
aB3 := B3.1;; bB3 := B3.2;;
a := aB3;; b := bB3;;   ## bare global bindings -- required because r1.words strings (e.g.
## "a^-3*b*a^-1") are evaluated via EvalString, which looks up bare identifiers a,b in the
## current global scope (matches convention used throughout this session's other scripts).

targets := [154161, 154163];;
seen := [];; reps := [];;
for r1 in DEEP15 do
  if r1.id[1] = 1152 and (r1.id[2] in targets) and not (r1.id in seen) then
    Add(seen, r1.id); Add(reps, r1);
  fi;
od;;

## ===================== helpers: free reduction, word arithmetic =====================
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
  ## w^k for xy-word w, k possibly negative
  local out, i;
  out := [];
  if k >= 0 then
    for i in [1..k] do Append(out, w); od;
  else
    for i in [1..(-k)] do Append(out, InvWord(w)); od;
  fi;
  return out;
end;;

## ===================== 3. index-6 transversal / PBcoords table (sec 4.2) =====================
## states 1..6 = eps, s1, s2, s1s2, s2s1, s1s2s1 ; letters 1=s1, 2=s2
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
      nexti := PB_next[i][letter];;   ## involution: same transition table entry
      val := PB_valw[nexti][letter];;  kx := PB_valk[nexti][letter];;
      Append(accW, InvWord(val));;  acck := acck - kx;;
      i := nexti;;
    fi;
  od;
  if i <> 1 then Error("PBcoords: word not in PB3 (i_L<>1), i_L=", i); fi;
  return [FreeReduce(accW), acck];;
end;;

## fixture tests (sec 4.2, verbatim from spec)
Print("=== PBcoords fixtures ===\n");
f1 := PBcoords([1,1]);;             Print("[1,1] -> ", f1, "  expect (x,0)=([1],0): ", f1=[[1],0], "\n");
f2 := PBcoords([2,2]);;             Print("[2,2] -> ", f2, "  expect (y,0)=([2],0): ", f2=[[2],0], "\n");
f3 := PBcoords([1,2,1,2,1,2]);;     Print("[1,2,1,2,1,2] -> ", f3, "  expect (eps,1)=([],1): ", f3=[[],1], "\n");
f4 := PBcoords([1,2,2,-1]);;        Print("[1,2,2,-1] -> ", f4, "  expect (y^-1x^-1,1)=([-2,-1],1): ", f4=[[-2,-1],1], "\n");
f5 := PBcoords([2,1,1,-2]);;        Print("[2,1,1,-2] -> ", f5, "  expect (x^-1y^-1,1)=([-1,-2],1): ", f5=[[-1,-2],1], "\n");
allFixOk := (f1=[[1],0]) and (f2=[[2],0]) and (f3=[[],1]) and (f4=[[-2,-1],1]) and (f5=[[-1,-2],1]);;
Print("ALL PBcoords FIXTURES PASS = ", allFixOk, "\n");
if not allFixOk then Error("PBcoords fixture failure -- STOP"); fi;

## exponent-sum identity check (C4), general: e_sigma(W) = 2*expsum(xyword) + 6*k
SignedSum := function(w) return Sum(w, SignInt); end;;   ## sign-only (each letter contributes
## +-1 regardless of whether it names generator "1" or "2") -- NOT the literal letter value.
CheckExpSumIdentity := function(W)
  local coords, esig;
  coords := PBcoords(W);;
  esig := SignedSum(W);;
  return esig = 2*SignedSum(coords[1]) + 6*coords[2];;
end;;
Print("C4 exp-sum identity on 5 fixtures: ",
      CheckExpSumIdentity([1,1]) and CheckExpSumIdentity([2,2]) and
      CheckExpSumIdentity([1,2,1,2,1,2]) and CheckExpSumIdentity([1,2,2,-1]) and
      CheckExpSumIdentity([2,1,1,-2]), "\n");

## sigma-word substitution for xy-letters (x->[1,1], y->[2,2]) -- used to build R1/R2 as
## sigma-words when we need f (an xy-word) embedded in a sigma-word expression.
SubstXYtoSigma := function(xyword)
  local out, l;
  out := [];
  for l in xyword do
    if l = 1 then Append(out, [1,1]);
    elif l = -1 then Append(out, [-1,-1]);
    elif l = 2 then Append(out, [2,2]);
    elif l = -2 then Append(out, [-2,-2]);
    else Error("bad xy letter ", l);
    fi;
  od;
  return out;;
end;;

one := One(GF(2));;  zero := Zero(GF(2));;

## ===================== main per-window pipeline =====================
resultsAll := [];;
for r1 in reps do
  Print("\n\n################ WINDOW ", r1.id, " ################\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  require1 := (Index(B3,N) = r1.id[1]) and IsNormal(B3,N);;
  Print("index=", Index(B3,N), " normal=", IsNormal(B3,N), " nwords=", Length(r1.words),
        " words[1]=", r1.words[1], "\n");
  if not require1 then Error("window construction failed"); fi;

  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, aB3));;  s2 := Image(iso, Image(hm, bB3));;
  Bq := Group(s1,s2);;
  x := s1^2;;  y := s2^2;;  c := (s1*s2*s1)^2;;
  PN := Group(x,y);;
  Els := Elements(PN);;  n := Length(Els);;
  posOf := function(g) return Position(Els, g); end;;
  kappa := Order(c);;
  Print("|Bq|=", Size(Bq), " |PN|=", n, " kappa=", kappa, " Els[1..3]=", Els{[1..3]}, "\n");
  Print("Els[1]=Identity? ", Els[1] = Identity(PN), "\n");

  ## m0 : per pin table
  if r1.id[2] = 154161 then m0xy := [-1,-1,-1,-1,-1,-1];;   ## x^-6
  else m0xy := RepWord([-1,-2], 3);;                         ## (x^-1 y^-1)^3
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
  Print("m0 = ", m0xy, "  ev(m0)=c^-1 check: ", m0check, "\n");
  if not m0check then Error("m0 pin failed -- STOP"); fi;

  ## ===================== sec 4.3: Fox2 mod 2, D matrix, Ker D (C1) =====================
  Fox2 := function(w)
    local Dx, Dy, pre, cur, l;
    Dx := List([1..n], i->zero);;  Dy := List([1..n], i->zero);;
    pre := Identity(PN);;
    for l in w do
      if l = 1 then Dx[posOf(pre)] := Dx[posOf(pre)] + one;  pre := pre*x;
      elif l = -1 then pre := pre*x^-1;  Dx[posOf(pre)] := Dx[posOf(pre)] + one;
      elif l = 2 then Dy[posOf(pre)] := Dy[posOf(pre)] + one;  pre := pre*y;
      elif l = -2 then pre := pre*y^-1;  Dy[posOf(pre)] := Dy[posOf(pre)] + one;
      else Error("bad xy letter ", l); fi;
    od;
    return Concatenation(Dx, Dy);;   ## length 2n = 384
  end;;

  Dmat := NullMat(2*n, n, GF(2));;
  for i in [1..n] do
    Dmat[i][posOf(Els[i]*x)] := Dmat[i][posOf(Els[i]*x)] + one;
    Dmat[i][i] := Dmat[i][i] + one;
    Dmat[n+i][posOf(Els[i]*y)] := Dmat[n+i][posOf(Els[i]*y)] + one;
    Dmat[n+i][i] := Dmat[n+i][i] + one;
  od;;
  rankD := RankMat(Dmat);;
  KD := NullspaceMat(Dmat);;
  Print("C1a: rank D = ", rankD, " (expect ", n-1, ")   dim Ker D = ", Length(KD), " (expect 193)\n");

  ## Fox identity canary (C5, part 1): Fox2(w)*D = e_{ev(w)} + e_1  for a few test words
  foxIdOk := true;;
  for tw in [[1,1],[2,2],[1,2,-1,-2],[1,1,2,2,2]] do
    lhs := Fox2(tw)*Dmat;;
    ev := evXY(tw, x, y);;
    rhs := List([1..n], i->zero);;  rhs[posOf(ev)] := rhs[posOf(ev)] + one;;  rhs[1] := rhs[1] + one;;
    if lhs <> rhs then foxIdOk := false;; Print("  FOX IDENTITY FAIL on ", tw, "\n"); fi;
  od;;
  Print("C5a: Fox2(w)*D = e_ev(w)+e_1 identity on 4 test words: ", foxIdOk, "\n");

  ## phi = left mult by cinv=m0-image=c^-1, acting on F2[G]^2 (both blocks the same 192x192 perm)
  cinv := c^-1;;
  Pmat := NullMat(2*n, 2*n, GF(2));;
  for i in [1..n] do
    Pmat[i][posOf(cinv*Els[i])] := one;;
    Pmat[n+i][n+posOf(cinv*Els[i])] := one;;
  od;;
  imgU := List(KD, v -> v*Pmat - v);;
  rankU := RankMat(imgU);;
  Print("C1b: kappa=", kappa, " rank((phi-1)|KerD)=", rankU, " dim(KerD/U)=", Length(KD)-rankU,
        "  dim V = ", Length(KD)-rankU+1, "\n");

  predDimV := n/kappa + 2;;
  dimV := Length(KD) - rankU + 1;;
  Print("PREDICTION MATCH dim V = ", predDimV, " ? ", dimV = predDimV, "\n");
  if dimV <> predDimV then Error("dim V mismatch vs prediction -- STOP"); fi;

  ## ===================== sec 5: PhiMap(n) and basis of V from N's generating words =====================
  PhiMap := function(sigmaWord)
    local coords, w, k, mword, ev;
    coords := PBcoords(sigmaWord);;
    w := coords[1];;  k := coords[2];;
    mword := FreeReduce(Concatenation(w, RepWord(m0xy, -k)));;
    ev := evXY(mword, x, y);;
    if ev <> Identity(PN) then Error("PhiMap: assertion ev(mword)=1 FAILED -- BOOKKEEPING-FAIL"); fi;
    return [Fox2(mword), k mod 2];;   ## (384-vec in KerD, k-bit)
  end;;

  ## rank tracker over GF(2) for 385-dim vectors [KerD-coord(384) ++ kbit(1)], seeded with U
  ## (embedded with kbit=0) so independence is measured MOD U automatically.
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

  ## pivotsU: FIXED reduction basis for "mod U" (never touched after this point) --
  ## used by RedVec to reduce arbitrary vectors to their canonical U-coset representative.
  pivotsU := [];;
  for uv in imgU do pivotsU := RankTrackerAdd(pivotsU, Concatenation(uv, [zero])); od;;
  Print("pivotsU (U alone): ", Length(pivotsU), " (expect ", rankU, ")\n");

  ## pivotsFull: starts as a COPY of pivotsU, then grows as basis words are found independent
  ## mod U -- used ONLY for the independence test during basis extraction, kept separate from
  ## pivotsU so that RedVec (mod U only) is never contaminated by basis vectors.
  pivotsFull := ShallowCopy(pivotsU);;

  basisWords := [];;   ## sigma-words (from r1.words) that increase rank mod U -- basis of V
  basisVecs := [];;    ## their 385-dim PhiMap vectors (RAW, not yet reduced)
  for wstr in r1.words do
    sw := EvalString(wstr);;
    ## need sigma-word as signed-letter list; EvalString gives a B3 elt, not a letter list.
    ## Reconstruct the letter list directly from wstr via the SAME free-word letter
    ## representation used elsewhere this session.
    fw := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
            EpimorphismFromFreeGroup(B3 : names:=["a","b"]), sw)));;
    phiv := PhiMap(fw);;
    fullvec := Concatenation(phiv[1], [phiv[2]*one]);;
    before := Length(pivotsFull);;
    pivotsFull := RankTrackerAdd(pivotsFull, fullvec);;
    if Length(pivotsFull) > before then
      Add(basisWords, fw);;
      Add(basisVecs, fullvec);;
    fi;
  od;;
  dBasis := Length(basisWords);;
  Print("C1c: basis of V extracted from N's generating words: d=", dBasis, " (expect dim V=", dimV, ")\n");
  if dBasis <> dimV then Error("basis extraction dimension mismatch -- STOP"); fi;

  ## "red": reduce a 385-dim vector (384 KerD-coord-space + kbit) against pivotsU ONLY
  ## (U's rows, defined below) -- returns the canonical U-coset representative. RedVec is
  ## only ever CALLED after pivotsU has been built (later in this same window iteration),
  ## and GAP resolves the free variable `pivotsU` at call time against the enclosing scope.
  RedVec := function(vec)
    local v, p, col;
    v := ShallowCopy(vec);;
    for p in pivotsU do
      col := p[1];;
      if v[col] <> zero then v := v - v[col]/p[2][col] * p[2]; fi;
    od;
    return v;;
  end;;

  ## ===================== sec 6: conjugation action matrices S1, S2 (canaries C2,C3) ====
  ## basis representatives are sigma-words (basisWords); conjugating n_i by s1 (or s2) means
  ## building the sigma-word [j]++n_i++[-j], computing its PhiMap-image, reducing mod U (RedVec),
  ## and expressing the result in the basisVecs (mod U) as a d-dim coefficient row.
  ExpressInBasis := function(fullvec)
    ## fullvec already reduced (RedVec); express as combination of basisVecs (also reduced)
    local target, coeffs, i, redBasis, rv;
    redBasis := List(basisVecs, RedVec);;
    coeffs := SolutionMat(redBasis, RedVec(fullvec));;
    if coeffs = fail then Error("ExpressInBasis: vector not in span of basis (mod U) -- STOP"); fi;
    return coeffs;;
  end;;

  ConjMatrix := function(letter)
    ## letter = 1 (sigma1) or 2 (sigma2); returns d x d GF(2) matrix, row i = coeffs of
    ## conj_{sigma_letter}(n_i) in the basis
    local rows, i, conjWord, phiv, fullvec, coeffs;
    rows := [];;
    for i in [1..dBasis] do
      conjWord := Concatenation([letter], basisWords[i], [-letter]);;
      phiv := PhiMap(conjWord);;
      fullvec := Concatenation(phiv[1], [phiv[2]*one]);;
      coeffs := ExpressInBasis(fullvec);;
      Add(rows, coeffs);;
    od;
    return rows;;   ## list of row vectors; row-vector * matrix convention: w*S
  end;;

  S1 := ConjMatrix(1);;
  S2 := ConjMatrix(2);;

  ## C2: S1*S2*S1 = S2*S1*S2 (braid relation on the action)
  c2ok := (S1*S2*S1 = S2*S1*S2);;
  Print("C2: S1*S2*S1 = S2*S1*S2 : ", c2ok, "\n");

  ## C3: N's own defining words act as identity (S(word)=I) -- test ALL words, not just basis
  c3ok := true;;
  for wstr in r1.words do
    sw := EvalString(wstr);;
    fw := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
            EpimorphismFromFreeGroup(B3 : names:=["a","b"]), sw)));;
    ## S(word): conjugate EACH basis rep by `word` -- but word itself may not be a single
    ## generator; build the conjugation matrix for this arbitrary sigma-word by composing
    ## per-letter conjugations (S1/S2/S1^-1/S2^-1) in sequence, matching word's letters L->R
    ## acting as conj_{word}(n) = word . n . word^-1 -- compose as product of per-letter mats
    Sword := IdentityMat(dBasis, GF(2));;
    for l in fw do
      if l = 1 then Sword := Sword*S1;
      elif l = -1 then Sword := Sword*Inverse(S1);
      elif l = 2 then Sword := Sword*S2;
      elif l = -2 then Sword := Sword*Inverse(S2);
      else Error("bad sigma letter ", l); fi;
    od;
    if Sword <> IdentityMat(dBasis, GF(2)) then c3ok := false;; fi;
  od;;
  Print("C3: S(word)=I for ALL ", Length(r1.words), " defining words : ", c3ok, "\n");

  if not (c2ok and c3ok) then Error("C2/C3 FAILED -- STOP before solving"); fi;

  ## ===================== sec 4/7: the 4 representatives, constant terms r1,r2 ===========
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
  psis := List(fvals, ff -> GroupHomomorphismByImages(PN,PN,[x,y],[x,ff^-1*y*ff]));;
  n6 := Length(fvals);;
  tab := List([1..n6], i->List([1..n6], j->fvals[i]*Image(psis[i],fvals[j])));;
  idxT := List(tab, row->List(row, v->Position(fvals,v)));;
  ords := [];;
  for i in [1..n6] do
    acc := i;; cnt := 1;;
    while acc <> 1 do acc := idxT[acc][i];; cnt := cnt+1;; od;
    Add(ords, cnt);;
  od;;
  order2pos := Position(ords,2);;  order3pos := Position(ords,3);;

  windowVerdicts := [];;
  for repLab in [["order2", order2pos], ["order3", order3pos]] do
    f := fvals[repLab[2]];;
    m := 0;;  u := 1;;
    fxy := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(
             EpimorphismFromFreeGroup(PN : names:=["x","y"]), f)));;
    Fsigma := SubstXYtoSigma(fxy);;
    FsigmaInv := InvWord(Fsigma);;

    ## R1 = [s1^u f^-1 s2^u f] . [f^-1 s1 s2]^-1   (m=0: x^-m=c^m=eps)
    lhs1 := Concatenation(ListWithIdenticalEntries(u,1), FsigmaInv,
                          ListWithIdenticalEntries(u,2), Fsigma);;
    rhs1 := Concatenation(FsigmaInv, [1,2]);;
    R1word := FreeReduce(Concatenation(lhs1, InvWord(rhs1)));;

    ## R2 = [f^-1 s2^u f s1^u] . [s2 s1 f]^-1
    lhs2 := Concatenation(FsigmaInv, ListWithIdenticalEntries(u,2), Fsigma,
                          ListWithIdenticalEntries(u,1));;
    rhs2 := Concatenation([2,1], Fsigma);;
    R2word := FreeReduce(Concatenation(lhs2, InvWord(rhs2)));;

    phi1 := PhiMap(R1word);;  phi2 := PhiMap(R2word);;
    r1vec := Concatenation(phi1[1], [phi1[2]*one]);;
    r2vec := Concatenation(phi2[1], [phi2[2]*one]);;
    r1coeffs := ExpressInBasis(r1vec);;
    r2coeffs := ExpressInBasis(r2vec);;

    ## A1 = S1^u + S(Q) + I ; A2 = I + S(Q')*(S1^-1)^u + S(Q')   [m=0,u=1 special case per spec]
    ## Q = f^-1 s1 s2 (m=0);  Q' = s2 s1 f (m=0)
    Qword := Concatenation(FsigmaInv, [1,2]);;
    SQmat := IdentityMat(dBasis, GF(2));;
    for l in Qword do
      if l=1 then SQmat:=SQmat*S1; elif l=-1 then SQmat:=SQmat*Inverse(S1);
      elif l=2 then SQmat:=SQmat*S2; elif l=-2 then SQmat:=SQmat*Inverse(S2); fi;
    od;
    Qpword := Concatenation([2,1], Fsigma);;
    SQpmat := IdentityMat(dBasis, GF(2));;
    for l in Qpword do
      if l=1 then SQpmat:=SQpmat*S1; elif l=-1 then SQpmat:=SQpmat*Inverse(S1);
      elif l=2 then SQpmat:=SQpmat*S2; elif l=-2 then SQpmat:=SQpmat*Inverse(S2); fi;
    od;

    Amat1 := S1 + SQmat + IdentityMat(dBasis, GF(2));;
    Amat2 := IdentityMat(dBasis, GF(2)) + SQpmat*Inverse(S1) + SQpmat;;

    ## solve: w*Amat1 = r1coeffs  AND  w*Amat2 = r2coeffs  (over shared w, dBasis unknowns)
    ## combined: w * [Amat1 | Amat2] = [r1coeffs | r2coeffs]  (horizontal concat of matrices/targets)
    combinedMat := TransposedMat(Concatenation(TransposedMat(Amat1), TransposedMat(Amat2)));;
    combinedTarget := Concatenation(r1coeffs, r2coeffs);;
    wsol := SolutionMat(combinedMat, combinedTarget);;

    solvable := (wsol <> fail);;
    verdictRec := rec(window:=r1.id, rep:=repLab[1], m:=m, u:=u, solvable:=solvable,
                       Amat1_bits:=List(Amat1, row->List(row, e->IntFFE(e))),
                       Amat2_bits:=List(Amat2, row->List(row, e->IntFFE(e))),
                       r1coeffs_bits:=List(r1coeffs, e->IntFFE(e)),
                       r2coeffs_bits:=List(r2coeffs, e->IntFFE(e)),
                       f_sigma_word:=Fsigma);;

    if solvable then
      ## build witness word from wsol (support indices, ascending) via basisWords
      support := Filtered([1..dBasis], i -> wsol[i] <> zero);;
      witnessWord := [];;
      for i in support do Append(witnessWord, basisWords[i]); od;;
      ## direct verification: red(PhiMap(R_i(m, f.w))) = 0  using PhiMap directly (not A matrices)
      candWord := Concatenation(Fsigma, witnessWord);;
      lhs1v := Concatenation(ListWithIdenticalEntries(u,1), InvWord(candWord),
                             ListWithIdenticalEntries(u,2), candWord);;
      rhs1v := Concatenation(InvWord(candWord), [1,2]);;
      R1c := FreeReduce(Concatenation(lhs1v, InvWord(rhs1v)));;
      lhs2v := Concatenation(InvWord(candWord), ListWithIdenticalEntries(u,2), candWord,
                             ListWithIdenticalEntries(u,1));;
      rhs2v := Concatenation([2,1], candWord);;
      R2c := FreeReduce(Concatenation(lhs2v, InvWord(rhs2v)));;
      phi1c := PhiMap(R1c);;  phi2c := PhiMap(R2c);;
      v1c := RedVec(Concatenation(phi1c[1],[phi1c[2]*one]));;
      v2c := RedVec(Concatenation(phi2c[1],[phi2c[2]*one]));;
      directOk := IsZero(v1c) and IsZero(v2c);;
      verdictRec.verdict := "SURVIVES-K";;
      verdictRec.witness_support_size := Length(support);;
      verdictRec.direct_verification_zero := directOk;;
      Print("  [", r1.id, "/", repLab[1], "] SURVIVES-K  witness_support=", Length(support),
            "  direct_verify(PhiMap(R_i(f.w))=0)=", directOk, "\n");
    else
      ## Fredholm certificate: lambda in left-nullspace of combinedMat with lambda.target=1
      leftNull := NullspaceMat(TransposedMat(combinedMat));;
      foundLambda := fail;;
      for lv in leftNull do
        if lv*combinedTarget <> zero then foundLambda := lv;; break;; fi;
      od;;
      if foundLambda = fail then
        ## span check: is target in row space at all combos? (should not happen if solvable=false)
        Error("DIES-AT-K claimed but no separating Fredholm certificate found -- INCONSISTENT, STOP");
      fi;
      verdictRec.verdict := "DIES-AT-K";;
      verdictRec.fredholm_lambda_len := Length(foundLambda);;
      verdictRec.fredholm_lambda_bits := List(foundLambda, e->IntFFE(e));;
      verdictRec.fredholm_check_lambda_dot_target := IntFFE(foundLambda*combinedTarget);;
      Print("  [", r1.id, "/", repLab[1], "] DIES-AT-K  Fredholm certificate found (len=",
            Length(foundLambda), ")\n");
    fi;
    Add(windowVerdicts, verdictRec);;
  od;;

  Add(resultsAll, rec(id:=r1.id, dimV:=dimV, dBasis:=dBasis, kappa:=kappa, m0xy:=m0xy,
                       nWords:=Length(r1.words), firstWord:=r1.words[1],
                       Els1to3_perm_str:=List(Els{[1..3]}, String),
                       c2ok:=c2ok, c3ok:=c3ok, rankD:=rankD, dimKerD:=Length(KD), rankU:=rankU,
                       S1_bits:=List(S1, row->List(row, e->IntFFE(e))),
                       S2_bits:=List(S2, row->List(row, e->IntFFE(e))),
                       basisWords:=basisWords,
                       verdicts:=windowVerdicts));;
od;;

Print("\nALL_PHASES_DONE\n");
for rr in resultsAll do
  Print(rr.id, " dimV=", rr.dimV, " dBasis=", rr.dBasis, " kappa=", rr.kappa,
        " C2=", rr.c2ok, " C3=", rr.c3ok, "\n");
  for vv in rr.verdicts do
    Print("  ", vv.rep, ": ", vv.verdict, "\n");
  od;
od;;

Print("\nCERT_DUMP_BEGIN\n");
for rr in resultsAll do
  Print("WINDOW_ID=", rr.id, "\n");
  Print("dimV=", rr.dimV, "\n");
  Print("dBasis=", rr.dBasis, "\n");
  Print("kappa=", rr.kappa, "\n");
  Print("m0xy=", rr.m0xy, "\n");
  Print("nWords=", rr.nWords, "\n");
  Print("firstWord=\"", rr.firstWord, "\"\n");
  Print("rankD=", rr.rankD, "\n");
  Print("dimKerD=", rr.dimKerD, "\n");
  Print("rankU=", rr.rankU, "\n");
  Print("C2=", rr.c2ok, "\n");
  Print("C3=", rr.c3ok, "\n");
  Print("basisWords=", rr.basisWords, "\n");
  Print("S1_bits=", rr.S1_bits, "\n");
  Print("S2_bits=", rr.S2_bits, "\n");
  for vv in rr.verdicts do
    Print("REP_START rep=", vv.rep, " m=", vv.m, " u=", vv.u, " verdict=\"", vv.verdict, "\"\n");
    Print("f_sigma_word=", vv.f_sigma_word, "\n");
    Print("Amat1_bits=", vv.Amat1_bits, "\n");
    Print("Amat2_bits=", vv.Amat2_bits, "\n");
    Print("r1coeffs_bits=", vv.r1coeffs_bits, "\n");
    Print("r2coeffs_bits=", vv.r2coeffs_bits, "\n");
    if vv.verdict = "SURVIVES-K" then
      Print("witness_support_size=", vv.witness_support_size, "\n");
      Print("direct_verification_zero=", vv.direct_verification_zero, "\n");
    else
      Print("fredholm_lambda_len=", vv.fredholm_lambda_len, "\n");
      Print("fredholm_lambda_bits=", vv.fredholm_lambda_bits, "\n");
      Print("fredholm_check_lambda_dot_target=", vv.fredholm_check_lambda_dot_target, "\n");
    fi;
    Print("REP_END\n");
  od;
od;;
Print("CERT_DUMP_END\n");
Print("\nV3_IMPL_DONE\n");
