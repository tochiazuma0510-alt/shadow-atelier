## scratchpad/koubou83_endring_v1.g -- final closure measurement (mathematician instruction
## 2026-08-22, lemma KER-pi quantitative key): dim End_{F_p[Q]}(V_p), both windows, p in {2,3}.
## Q-action := conjugation by sigma1, sigma2 (the B3 generators) on V_p=H1(N;F_p), built via
## DIRECT per-basis-word conjugation (row j = image of e_j convention, matching this campaign's
## established, canary-validated construction -- NOT matrix composition of anything).
## End_{F_p[Q]}(V_p) = {M : M*rho(sigma1)=rho(sigma1)*M AND M*rho(sigma2)=rho(sigma2)*M}, solved as
## a linear system in the dBasis_p^2 entries of M via Kronecker product.
## Canary: Identity matrix and rho(z) (z=central element, here c=(sigma1 sigma2 sigma1)^2) must both
## lie in End -- so dim End >= 1 always (contains at least the scalars/identity).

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

  for p in [2,3] do
    Print("\n  ==== p=", p, " ====\n");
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
    Print("  dimVp=", dimVp, " dBasisp=", dBasisp, "\n");

    ## build rho(sigma1), rho(sigma2) as dBasisp x dBasisp matrices (row j = image of e_j,
    ## i.e. conjugation of basis word j by sigma_i, direct construction as established)
    BuildRhoSigma := function(genLetter)
      local M, j, nj, conj, phic, colc;
      M := [];;
      for j in [1..dBasisp] do
        nj := basisWordsp[j];;
        conj := FreeReduce(Concatenation([genLetter], nj, [-genLetter]));;
        phic := PhiMapp(conj);;
        colc := ExpressInBasisp(Concatenation(phic[1],[phic[2]*onep]));;
        Add(M, colc);;
      od;
      return M;;
    end;;
    RhoS1 := BuildRhoSigma(1);;
    RhoS2 := BuildRhoSigma(2);;

    ## commutant system: vec(M) with (I (x) RhoSi - RhoSi^T (x) I) . vec(M) = 0, for i=1,2
    ## (using GAP's KroneckerProduct; M represented as a length-dBasisp^2 vector, row-major)
    Idp := IdentityMat(dBasisp, GF(p));;
    K1 := KroneckerProduct(Idp, RhoS1) - KroneckerProduct(TransposedMat(RhoS1), Idp);;
    K2 := KroneckerProduct(Idp, RhoS2) - KroneckerProduct(TransposedMat(RhoS2), Idp);;
    FullSys := Concatenation(K1, K2);;
    ## FIX: we want the RIGHT nullspace {vec(M) : FullSys*vec(M)=0} (vec(M) as a column vector),
    ## but NullspaceMat(FullSys) gives the LEFT nullspace {v : v*FullSys=0} -- the same
    ## row/column convention bug this campaign has hit and fixed multiple times before. The
    ## correct call is NullspaceMat(TransposedMat(FullSys)).
    NS := NullspaceMat(TransposedMat(FullSys));;
    dimEnd := Length(NS);;
    Print("  dim End_{F", p, "[Q]}(V", p, ") = ", dimEnd, "\n");

    ## canary: Identity and rho(c) (central element z=c) must lie in End
    cSigmaWord := [1,2,1,1,2,1];;
    Mc := [];;
    for j in [1..dBasisp] do
      nj := basisWordsp[j];;
      conj := FreeReduce(Concatenation(cSigmaWord, nj, InvWord(cSigmaWord)));;
      phic := PhiMapp(conj);;
      colc := ExpressInBasisp(Concatenation(phic[1],[phic[2]*onep]));;
      Add(Mc, colc);;
    od;
    ## check Identity commutes (trivially true) and Mc (rho(c)) commutes with RhoS1,RhoS2
    commIdOK := (Idp*RhoS1 = RhoS1*Idp) and (Idp*RhoS2 = RhoS2*Idp);;
    commCOK := (Mc*RhoS1 = RhoS1*Mc) and (Mc*RhoS2 = RhoS2*Mc);;
    Print("  [canary] Identity in End: ", commIdOK, "   rho(c) in End: ", commCOK,
          "   dimEnd>=1: ", dimEnd>=1, "\n");
  od;
od;;

Print("\nENDRING_DONE\n");
