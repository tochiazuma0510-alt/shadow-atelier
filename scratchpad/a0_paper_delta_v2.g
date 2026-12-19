# a0_paper_delta_v2.g : small follow-up facts (pi_j(gamma_1) vs z3, gamma_2 class size, Delta/<gamma_1>).
Read("scratchpad/fuda1_a0_rmax_data.g");;
Read("scratchpad/a0_paper_words_v1.g");;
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
D3 := DirectProduct(Q0, Group(u3p));; f1 := Embedding(D3,1);; f2 := Embedding(D3,2);;
e3gens := [ Image(f1,q01)*Image(f2,u3p[1]), Image(f1,q0z)*Image(f2,u3p[2]), Image(f1,q02)*Image(f2,u3p[3]) ];;
e3 := Group(e3gens);;
D4 := DirectProduct(Q4, Group(u4p));; g1 := Embedding(D4,1);; g2 := Embedding(D4,2);;
e4gens := List([1..6], i -> Image(g1, q4perms[i])*Image(g2, u4p[i]));;
e4 := Group(e4gens);;
z3 := e3gens[1]*e3gens[2]*e3gens[3];; z4 := Product(e4gens);;
EvalWord := function(word, gens)
  local out, a;
  out := gens[1]^0;
  for a in word do
    if a > 0 then out := out * gens[a]; else out := out * gens[-a]^-1; fi;
  od;
  return out;
end;;
InvWord := w -> List(Reversed(w), a -> -a);;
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
Print("gamma_class_sizes_in_Delta=", List(gam, g -> Size(ConjugacyClass(DeltaJ, g))), "\n");
Print("gamma_i_central_in_Delta=", List(gam, g -> g in Centre(DeltaJ)), " Centre_Delta_order=", Size(Centre(DeltaJ)), "\n");
for j in [1..5] do
  im := E3imgE(A0P_SRC[1], E3pairs[j]);
  Print("E3 coord ", j-1, ": pi(gamma1) = z3 ? ", im = z3, "  = z3^2 ? ", im = z3^2, "  central_in_e3 ? ", im in Centre(e3), "\n");
  im2 := E3imgE(A0P_SRC[2], E3pairs[j]);
  Print("           pi(gamma2) trivial ? ", im2 = One(e3), "\n");
od;
for j in [1..5] do
  im := E4img(A0P_SRC[1], E4pairs[j]);
  Print("E4 coord ", j+4, ": pi(gamma1) = z4^k ? ", im = z4 or im = z4^2, "  central_in_e4 ? ", im in Centre(e4), " order=", Order(im), "\n");
od;
Q := DeltaJ / Group([gam[1]]);;
Print("Delta/<gamma1> order=", Size(Q), "\n");
Print("Sylow3_Delta_order=", Size(SylowSubgroup(DeltaJ,3)), " Gamma_exponent=", Exponent(Group(gam)), " Gamma_class=", NilpotencyClassOfGroup(Group(gam)), "\n");
Print("A0P_DELTA2_DONE\n");
QUIT;
