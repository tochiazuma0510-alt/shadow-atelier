# a0_v2_prelude.g : shared construction (joint roof group DeltaJ, Gamma, coordinate maps) for the v2 addendum.
# Same construction as a0_paper_delta_v1.g (v1, cross-checked by the falsifier's fal_a0p_delta.g).
# Inputs: scratchpad/fuda1_a0_rmax_data.g (q3_chief transcription), scratchpad/a0_paper_words_v1.g (44 relators, s_i, g760),
#         scratchpad/a0_v2_qraw.g (19 raw Q0 relators, own rebuild).
Read("scratchpad/fuda1_a0_rmax_data.g");;
Read("scratchpad/a0_paper_words_v1.g");;
Read("scratchpad/a0_v2_qraw.g");;
MakePc := function(data)
  local F, coll, n, x, w, k;
  n := data.n; F := FreeGroup(n);
  coll := SingleCollector(F, ListWithIdenticalEntries(n, 3));
  for x in data.conj do
    w := One(F);
    for k in [1..n] do
      if x[3][k] > 0 then w := w * GeneratorsOfGroup(F)[k]^x[3][k]; fi;
    od;
    SetConjugate(coll, x[1], x[2], w);
  od;
  return GroupByRwsNC(coll);
end;;
pc3 := MakePc(FUDA1_PC3);; pc4 := MakePc(FUDA1_PC4);;
u3 := GeneratorsOfGroup(pc3);; u4 := GeneratorsOfGroup(pc4);;
q0perms := List(FUDA1_Q0PERMS, PermList);; q4perms := List(FUDA1_Q4PERMS, PermList);;
q01 := q0perms[1];; q02 := q0perms[2];; q0z := (q02*q01)^-1;;
Q0 := Group([q01, q02]);; Q4 := Group(q4perms);;
iso3 := IsomorphismPermGroup(pc3);; iso4 := IsomorphismPermGroup(pc4);;
u3p := List(u3, g -> Image(iso3, g));; u4p := List(u4, g -> Image(iso4, g));;
pc3p := Group(u3p);; pc4p := Group(u4p);;
D3 := DirectProduct(Q0, pc3p);; f1 := Embedding(D3,1);; f2 := Embedding(D3,2);;
e3gens := [ Image(f1,q01)*Image(f2,u3p[1]), Image(f1,q0z)*Image(f2,u3p[2]), Image(f1,q02)*Image(f2,u3p[3]) ];;
e3 := Group(e3gens);;
D4 := DirectProduct(Q4, pc4p);; g1 := Embedding(D4,1);; g2 := Embedding(D4,2);;
e4gens := List([1..6], i -> Image(g1, q4perms[i])*Image(g2, u4p[i]));;
e4 := Group(e4gens);;
z3 := e3gens[1]*e3gens[2]*e3gens[3];;
EvalWord := function(word, gens)
  local out, a;
  out := gens[1]^0;
  for a in word do
    if a > 0 then out := out * gens[a]; else out := out * gens[-a]^-1; fi;
  od;
  return out;
end;;
InvWord := w -> List(Reversed(w), a -> -a);;
FreeReduce := function(w)
  local out, a;
  out := [];
  for a in w do
    if Length(out) > 0 and out[Length(out)] = -a then Remove(out); else Add(out, a); fi;
  od;
  return out;
end;;
SubstWord := function(word, images)
  local out, a;
  out := [];
  for a in word do
    if a > 0 then Append(out, images[a]); else Append(out, InvWord(images[-a])); fi;
  od;
  return out;
end;;
zz := [-1,-2];; uu := [-2,-1];;
E3pairs := [ [[1],[2]], [[1],zz], [[2],zz], [uu,[1]], [uu,[2]] ];;
E3names := ["fxy","fxz","fyz","fux","fuy"];;
E4pairs := [ [[4],[6]], [[2,1],[6,5]], [[1],[4]], [[4,2],[6]], [[1],[5,4]] ];;
E3imgE := function(word, pr) return EvalWord(SubstWord(SubstWord(word, pr), [[1],[3]]), e3gens); end;;
E4img := function(word, pr) return EvalWord(SubstWord(word, pr), e4gens); end;;
DD := DirectProduct(e3,e3,e3,e3,e3,e4,e4,e4,e4,e4);;
emb := List([1..10], j -> Embedding(DD, j));;
JointImg := function(word)
  local out, j;
  out := One(DD);
  for j in [1..5] do out := out * Image(emb[j], E3imgE(word, E3pairs[j])); od;
  for j in [1..5] do out := out * Image(emb[5+j], E4img(word, E4pairs[j])); od;
  return out;
end;;
XX := JointImg([1]);; YY := JointImg([2]);;
DeltaJ := Group([XX, YY]);;
gam := List(A0P_SRC, w -> JointImg(w));;
Gam := Group(gam);;
proj := List([1..10], j -> RestrictedMapping(Projection(DD, j), DeltaJ));;
c3proj := RestrictedMapping(Projection(D3,1), e3);;   # e3 -> Q0 (coarse)
p3proj := RestrictedMapping(Projection(D3,2), e3);;   # e3 -> pc3p (fine)
Print("A0V2 prelude Delta_order ", Size(DeltaJ), " Gamma_order ", Size(Gam), " moved_points ", NrMovedPoints(DeltaJ), "\n");
