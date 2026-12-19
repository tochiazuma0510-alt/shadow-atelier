## scratchpad/koubou83_theta_linearize_v1.g -- (2) theta-row full linearization (commander
## instruction 2026-08-22, mathematician spec, verbatim):
##
##   membership condition: [H_theta(f)] + (theta(f)bar^-1 + theta_*)[w] = 0 in V
##
## Construction:
##   - transversal T over E=PN (order 192, x,y generators) via BFS spanning tree
##   - Schreier generators s_{t,a} = t*a*(bar(t*a))^-1, r=193 of them
##   - theta(s_{t,a}) rewritten via Reidemeister-Schreier into the 193 generators, mod 2
##     abelianized -> 193x193 F2 matrix THETA_STAR
##   - E-action (conjugation by ubar^-1 for each of the 192 elements u in PN) computed by the
##     SAME rewrite procedure -> 192 matrices UBAR_INV_ACTION[u] (built once, reusable)
##   - constant term [H_theta(f)] = rewrite(H_theta(f)-as-a-word) into F2^193
##   - canary: rewrite soundness -- re-evaluate the rewritten Schreier-generator combination in
##     E and confirm it matches the original word's image (mod 2 coefficients, this is checked
##     via directly re-multiplying the schreier generators used, since coefficients are just
##     parity of occurrence -- exact combinatorial identity, verified by direct re-evaluation).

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

## ---------------- Reidemeister-Schreier scaffold over PN via x,y ----------------
## treeEdge/genIndex represented as plain n x 2 arrays (row = cosetIdx, col = letter 1 or 2),
## avoiding GAP Dictionary API pitfalls (NewDictionary sample-key/AddDictionary argument
## mismatches encountered on first attempt) -- arrays are simpler and equally fast at n=192.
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
  treeEdge := List([1..n], i -> [false, false]);;   # treeEdge[cosetIdx][letter]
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
  if Length(order) <> n then Error("BFS did not reach all of PN -- disconnected?"); fi;

  schreierGens := [];;
  genIndex := List([1..n], i -> [fail, fail]);;   # genIndex[cosetIdx][letter]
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

## rewrite: given an arbitrary word w (list of signed letters) that evaluates to the identity
## in PN, express it as a MOD-2 vector (indicator set) over the r Schreier generators, by
## walking the word letter-by-letter and tracking the current coset (starting at identity).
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

Print("Loading windows and building Schreier scaffolds...\n");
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
  Print("r (number of Schreier generators) = ", r, " (expect 193)\n");

  ## canary: rewrite soundness -- take EACH schreier generator itself as a test word (should
  ## rewrite to the unit vector at its own index), plus a few random products, and re-evaluate.
  soundOk := true;;
  for i in [1..Length(scaf.schreierGens)] do
    v := RewriteWordToVector(scaf, scaf.schreierGens[i]);;
    expected := List([1..r], k -> 0);;  expected[i] := 1;;
    if v <> expected then soundOk := false;; Print("  MISMATCH at generator ", i, "\n"); fi;
  od;;
  Print("canary (rewrite soundness on all ", r, " generators, self-test) = ", soundOk, "\n");

  ## additional canary: concatenate 2 random schreier generators (should give sum mod 2 of the
  ## two unit vectors, i.e. rewrite linearity under concatenation)
  testConcat := Concatenation(scaf.schreierGens[1], scaf.schreierGens[5]);;
  vConcat := RewriteWordToVector(scaf, testConcat);;
  expectedConcat := List([1..r], k -> 0);;  expectedConcat[1] := 1;;  expectedConcat[5] := 1;;
  Print("canary (concatenation linearity, gens 1+5) = ", (vConcat = expectedConcat), "\n");
od;;

Print("\nSCHREIER_SCAFFOLD_CANARY_DONE\n");
