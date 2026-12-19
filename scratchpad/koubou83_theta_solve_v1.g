## scratchpad/koubou83_theta_solve_v1.g -- (2) theta-row full linearization, continued:
## build THETA_STAR (193x193, F2), the conjugation-by-theta(f)^-1 action matrix (per f),
## the constant vector [H_theta(f)], and solve the linear system
##   (conj_thetaFinv + THETA_STAR) * w = [H_theta(f)]   over GF(2)
## for each of the 4 representative elements (order-2, order-3, both windows).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");
Read("search/iso_census83_deep15_data.g");

MakeWindow := function(s1, s2)
  local xx, yy, DD, dd, cc, zz;
  xx := s1^2;  yy := s2^2;
  DD := AbstractProd([s1, s2, s1]);  dd := AbstractProd([s1, s2]);
  cc := DD^2;  zz := AbstractProd([xx, yy])^-1;
  return rec(s1 := s1, s2 := s2, x := xx, y := yy, Dlt := DD, dlt := dd, c := cc, z := zz,
             Bq := Group(s1, s2), PN := Group(xx, yy),
             Nord := Lcm(Order(xx), Order(yy), Order(cc)));
end;;
TT := function(W, g) return AbstractProd([W.dlt, g, W.dlt^-1]); end;;
TH := function(W, g) return AbstractProd([W.Dlt, g, W.Dlt^-1]); end;;
RtOf := function(W, m, f)
  local Wd;
  Wd := AbstractProd([W.y^m, f]);
  return AbstractProd([TT(W, TT(W, Wd)), TT(W, Wd), Wd]);
end;;
CorrectedShadows := function(W, charmingSet)
  local out, f, m, u;
  out := [];
  for f in Elements(DerivedSubgroup(W.PN)) do
    if AbstractProd([f, TH(W, f)]) <> Identity(W.Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m + 1;
      if RtOf(W, m, f) <> W.c^m then continue; fi;
      if Size(Group(W.x^u, AbstractProd([f^-1, W.y^u, f]))) <> Size(W.PN) then continue; fi;
      Add(out, [m, f]);
    od;
  od;
  return Set(out);
end;;

BF3 := FreeGroup("a", "b");;
brelD := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3 / [brelD];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;
BuildWindowFromWords := function(indexExpected, words)
  local genElts, N, idxOk, isNormal, hm, Gimg, isoQ, s1, s2;
  genElts := List(words, w -> EvalString(w));;
  N := Subgroup(B3, genElts);;
  idxOk := (Index(B3, N) = indexExpected);;
  isNormal := IsNormal(B3, N);;
  if not (idxOk and isNormal) then Error("mismatch"); fi;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Gimg := Image(hm);;
  isoQ := IsomorphismPermGroup(Gimg);;
  s1 := Image(isoQ, Image(hm, ga));;
  s2 := Image(isoQ, Image(hm, gb));;
  return MakeWindow(s1, s2);;
end;;

ReduceWord := function(w)
  local out, l;
  out := [];
  for l in w do
    if Length(out) > 0 and out[Length(out)] = -l then Remove(out, Length(out)); else Add(out, l); fi;
  od;
  return out;
end;;
ThetaWord := function(w)
  local out, l;
  out := [];
  for l in w do
    if l = 1 then Add(out, 2); elif l = -1 then Add(out, -2);
    elif l = 2 then Add(out, 1); elif l = -2 then Add(out, -1);
    else Error("bad letter ", l); fi;
  od;
  return ReduceWord(out);
end;;
EvalWordInGroup := function(w, xelt, yelt)
  local acc, l;
  acc := xelt^0;
  for l in w do
    if l = 1 then acc := acc * xelt; elif l = -1 then acc := acc * xelt^-1;
    elif l = 2 then acc := acc * yelt; elif l = -2 then acc := acc * yelt^-1;
    else Error("bad letter ", l); fi;
  od;
  return acc;
end;;

BuildSchreierScaffold := function(W)
  local elts, n, idOf, xelt, yelt, transWord, order, queue, cur, nxt, letter,
        schreierGens, genIndex, treeEdge, curIdx, nxtIdx, i;
  elts := Elements(W.PN);;
  n := Length(elts);;
  idOf := function(g) return Position(elts, g); end;;
  xelt := W.x;;  yelt := W.y;;

  transWord := List([1..n], i -> fail);;
  transWord[idOf(Identity(W.PN))] := [];;
  order := [Identity(W.PN)];;
  treeEdge := List([1..n], i -> [false, false]);;
  queue := [Identity(W.PN)];;
  while Length(queue) > 0 do
    cur := queue[1];;  Remove(queue, 1);;
    curIdx := idOf(cur);;
    for letter in [1, 2] do
      if letter = 1 then nxt := cur * xelt; else nxt := cur * yelt; fi;
      nxtIdx := idOf(nxt);;
      if transWord[nxtIdx] = fail then
        transWord[nxtIdx] := Concatenation(transWord[curIdx], [letter]);;
        treeEdge[curIdx][letter] := true;;
        Add(queue, nxt);;
        Add(order, nxt);;
      fi;
    od;
  od;;
  if Length(order) <> n then Error("BFS did not reach all of PN"); fi;

  schreierGens := [];;
  genIndex := List([1..n], i -> [fail, fail]);;
  for cur in elts do
    curIdx := idOf(cur);;
    for letter in [1, 2] do
      if letter = 1 then nxt := cur * xelt; else nxt := cur * yelt; fi;
      nxtIdx := idOf(nxt);;
      if not treeEdge[curIdx][letter] then
        Add(schreierGens, Concatenation(transWord[curIdx], [letter],
                                          List(Reversed(transWord[nxtIdx]), l -> -l)));;
        genIndex[curIdx][letter] := Length(schreierGens);;
      fi;
    od;
  od;;

  return rec(elts := elts, idOf := idOf, transWord := transWord, treeEdge := treeEdge,
             genIndex := genIndex, schreierGens := schreierGens, xelt := xelt, yelt := yelt,
             idIdx := idOf(Identity(W.PN)));;
end;;

RewriteWordToVector := function(scaf, w)
  local vec, curIdx, letter, nxtIdx, genIdx, r;
  r := Length(scaf.schreierGens);;
  vec := List([1..r], i -> 0);;
  curIdx := scaf.idIdx;;
  for letter in w do
    if letter = 1 then
      genIdx := scaf.genIndex[curIdx][1];;
      if genIdx <> fail then vec[genIdx] := (vec[genIdx] + 1) mod 2; fi;
      curIdx := scaf.idOf(scaf.elts[curIdx] * scaf.xelt);;
    elif letter = 2 then
      genIdx := scaf.genIndex[curIdx][2];;
      if genIdx <> fail then vec[genIdx] := (vec[genIdx] + 1) mod 2; fi;
      curIdx := scaf.idOf(scaf.elts[curIdx] * scaf.yelt);;
    elif letter = -1 then
      nxtIdx := scaf.idOf(scaf.elts[curIdx] * scaf.xelt^-1);;
      genIdx := scaf.genIndex[nxtIdx][1];;
      if genIdx <> fail then vec[genIdx] := (vec[genIdx] + 1) mod 2; fi;
      curIdx := nxtIdx;;
    elif letter = -2 then
      nxtIdx := scaf.idOf(scaf.elts[curIdx] * scaf.yelt^-1);;
      genIdx := scaf.genIndex[nxtIdx][2];;
      if genIdx <> fail then vec[genIdx] := (vec[genIdx] + 1) mod 2; fi;
      curIdx := nxtIdx;;
    else Error("bad letter ", letter);
    fi;
  od;
  if curIdx <> scaf.idIdx then
    Error("RewriteWordToVector: word does not return to identity -- not in N_F2!");
  fi;
  return vec;;
end;;

## conjugate a word ww by group element g (given as a word gword, g^-1 . ww . g)
ConjugateWordByElt := function(gword, ww)
  local ginv;
  ginv := List(Reversed(gword), l -> -l);;
  return Concatenation(ginv, ww, gword);;
end;;

targets := [154161, 154163];;
seenIds := [];;
reps := [];;
for rec1 in DEEP15 do
  if rec1.id[1] = 1152 and (rec1.id[2] in targets) and not (rec1.id in seenIds) then
    Add(seenIds, rec1.id); Add(reps, rec1);
  fi;
od;;

for rec1 in reps do
  W := BuildWindowFromWords(rec1.index, rec1.words);;
  Print("\n============ window ", rec1.id, " ============\n");
  scaf := BuildSchreierScaffold(W);;
  r := Length(scaf.schreierGens);;
  freeEpi := EpimorphismFromFreeGroup(W.PN : names := ["x","y"]);;

  ## build THETA_STAR (r x r, F2): column i = RewriteWordToVector(theta(schreierGens[i]))
  thetaStar := [];;
  for i in [1..r] do
    Add(thetaStar, RewriteWordToVector(scaf, ThetaWord(scaf.schreierGens[i])));;
  od;;
  ## thetaStar is currently a list of ROW vectors (image of gen i); we'll treat action as
  ## w -> sum_i w[i] * thetaStar[i]  (i.e. thetaStar as a matrix acting on the RIGHT via
  ## row-vector * matrix, standard GAP convention for v*M)
  thetaStarMat := thetaStar * Z(2)^0;;  # coerce to GF(2) matrix

  Print("THETA_STAR built (", r, "x", r, ", GF(2))\n");

  charmingSet := Filtered([0 .. W.Nord - 1], mm -> Gcd(2*mm+1, W.Nord) = 1);;
  corr := CorrectedShadows(W, charmingSet);;
  u1Elts := Filtered(corr, sh -> 2*sh[1]+1 = 1);;
  fvals := List(u1Elts, sh -> sh[2]);;
  psis := List(fvals, ff -> GroupHomomorphismByImages(W.PN, W.PN, [W.x, W.y],
                                                       [W.x, AbstractProd([ff^-1, W.y, ff])]));;
  n6 := Length(fvals);;
  table := List([1..n6], i -> List([1..n6], j -> AbstractProd([fvals[i], Image(psis[i], fvals[j])])));;
  idxTable := List(table, row -> List(row, v -> Position(fvals, v)));;
  orders := [];;
  for i in [1..n6] do
    acc := i;;  cnt := 1;;
    while acc <> 1 do acc := idxTable[acc][i];; cnt := cnt + 1;; od;
    Add(orders, cnt);;
  od;;
  order2pos := Position(orders, 2);;  order3pos := Position(orders, 3);;

  for repLabel in ["order2", "order3"] do
    if repLabel = "order2" then f := fvals[order2pos];; else f := fvals[order3pos];; fi;

    fword := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(freeEpi, f)));;
    thetaFword := ThetaWord(fword);;
    thetaFelt := EvalWordInGroup(thetaFword, W.x, W.y);;

    ## [H_theta(f)]: the word f_word . theta(f_word) (unreduced concatenation as the actual
    ## N_F2 representative), rewritten to a vector
    Hthetaword := Concatenation(fword, thetaFword);;
    HthetaVec := RewriteWordToVector(scaf, Hthetaword) * Z(2)^0;;

    ## conjugation-by-theta(f)^-1 action matrix: column i = rewrite(conj_{theta(f)^-1}(gen_i))
    thetaFinvWord := LetterRepAssocWord(UnderlyingElement(PreImagesRepresentative(freeEpi, thetaFelt^-1)));;
    conjMat := [];;
    for i in [1..r] do
      Add(conjMat, RewriteWordToVector(scaf, ConjugateWordByElt(thetaFinvWord, scaf.schreierGens[i])));;
    od;;
    conjMatGF2 := conjMat * Z(2)^0;;

    ## system matrix M = conjMat + thetaStar (row-vector convention: w*M = w*conj + w*theta)
    Mmat := conjMatGF2 + thetaStarMat;;

    ## solve w * M = HthetaVec  (row-vector times matrix)
    sol := SolutionMat(Mmat, HthetaVec);;
    hasSol := (sol <> fail);;

    Print("  ", repLabel, " (f order under (3.53)=", orders[Position(fvals,f)], "): ",
          "H_theta constant vector weight=", Number(HthetaVec, x -> x <> Zero(GF(2))),
          "  Rank(M)=", RankMat(Mmat), "  solvable=", hasSol, "\n");
  od;
od;;

Print("\nTHETA_SOLVE_DONE\n");
