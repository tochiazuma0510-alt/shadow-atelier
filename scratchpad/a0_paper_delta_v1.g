# a0_paper_delta_v1.g : joint roof group DeltaJ, pc generators gamma_i, coordinate kernels.
# Input: scratchpad/fuda1_a0_rmax_data.g (q3_chief transcription), scratchpad/a0_paper_words_v1.g
# Checks: |DeltaJ|, order of gamma_1, r_1 = s_1^3 consequences, coordinate images of gamma_i,
#         kernels K_j, coarse kernels, normal closures.  No new mathematics beyond finite group facts.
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
Print("e3_order=", Size(e3), " e4_order=", Size(e4), "\n");
z3 := e3gens[1]*e3gens[2]*e3gens[3];; z4 := Product(e4gens);;
Print("z3_order=", Order(z3), " z3_central=", z3 in Centre(e3), " z4_order=", Order(z4), " z4_central=", z4 in Centre(e4), "\n");

EvalWord := function(word, gens)
  local out, a;
  out := gens[1]^0;
  for a in word do
    if a > 0 then out := out * gens[a]; else out := out * gens[-a]^-1; fi;
  od;
  return out;
end;;
InvWord := w -> List(Reversed(w), a -> -a);;
SubstWord := function(word, images)   # images[k] = word for letter k
  local out, a;
  out := [];
  for a in word do
    if a > 0 then Append(out, images[a]); else Append(out, InvWord(images[-a])); fi;
  od;
  return out;
end;;
# E3 substitutions in F(x,y): (x,y),(x,z),(y,z),(u,x),(u,y), z = x^-1 y^-1, u = y^-1 x^-1 ; then embed x->1, y->3 in PB3
zz := [-1,-2];; uu := [-2,-1];;
E3pairs := [ [[1],[2]], [[1],zz], [[2],zz], [uu,[1]], [uu,[2]] ];;
E3names := ["c0_fxy","c1_fxz","c2_fyz","c3_fux","c4_fuy"];;
E4pairs := [ [[4],[6]], [[2,1],[6,5]], [[1],[4]], [[4,2],[6]], [[1],[5,4]] ];;
E4names := ["c5_P_b1","c6_P_b2","c7_P_b3","c8_P_b5inv","c9_P_b4inv"];;
E3img := function(word, pr)   # word in F(x,y) -> element of e3 via pair pr
  return EvalWord(SubstWord(SubstWord(word, pr), [[1],[2],[3]]), [e3gens[1], e3gens[2], e3gens[3]]);
end;;
# embed: x->A12 (gen1), y->A23 (gen3)
E3imgE := function(word, pr)
  return EvalWord(SubstWord(SubstWord(word, pr), [[1],[3]]), e3gens);
end;;
E4img := function(word, pr)
  return EvalWord(SubstWord(word, pr), e4gens);
end;;
# joint group as subdirect product in DD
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
Print("Delta_order=", Size(DeltaJ), "\n");
Print("Delta_order_factors=", Collected(Factors(Size(DeltaJ))), "\n");
gam := List(A0P_SRC, w -> JointImg(w));;
Print("gamma_orders=", List(gam, Order), "\n");
Gam := Group(gam);;
Print("Gamma_order=", Size(Gam), " normal_in_Delta=", IsNormal(DeltaJ, Gam), "\n");
Print("gamma1_in_Centre_Gamma=", gam[1] in Centre(Gam), " Centre_Gamma_order=", Size(Centre(Gam)), "\n");
Print("gamma1_class_size_in_Delta=", Size(ConjugacyClass(DeltaJ, gam[1])), "\n");
Print("Delta_mod_gamma1_cosets=", Size(DeltaJ)/Order(gam[1]), "\n");
# relators evaluate trivially in DeltaJ?
relimgs := List(A0P_RELS, w -> JointImg(w));;
Print("relators_trivial_in_Delta=", ForAll(relimgs, x -> x = One(DD)), "\n");
# coordinate maps and kernels
for j in [1..10] do
  pj := RestrictedMapping(Projection(DD, j), DeltaJ);
  K := Kernel(pj);
  nm := Concatenation(E3names, E4names)[j];
  Print("coord ", nm, " kernel_order=", Size(K), " gamma_in_kernel=", List(gam, g -> g in K), "\n");
  # images of gamma_i
  Print("   gamma_image_orders=", List(gam, g -> Order(Image(pj, g))), "\n");
  if j <= 5 then
    # coarse part: e3 -> Q0
    cj := RestrictedMapping(Projection(D3,1), e3);
    Print("   coarse_gamma_image_orders=", List(gam, g -> Order(Image(cj, Image(pj, g)))), "\n");
    Kc := Kernel(CompositionMapping(cj, pj));
    Print("   coarse_kernel_order=", Size(Kc), " equals_Gamma=", Kc = Gam, "\n");
    # normal closure of pi_j(gamma_1) in e3
    Print("   normal_closure_of_pi(gamma1)_in_e3_order=", Size(NormalClosure(e3, Group(Image(pj, gam[1])))), "\n");
  else
    cj := RestrictedMapping(Projection(D4,1), e4);
    Print("   coarse(Q4)_gamma_image_orders=", List(gam, g -> Order(Image(cj, Image(pj, g)))), "\n");
    Kc := Kernel(CompositionMapping(cj, pj));
    Print("   coarse(Q4)_kernel_order=", Size(Kc), " subset_Gamma=", IsSubgroup(Gam, Kc), "\n");
  fi;
od;
Print("A0P_DELTA_DONE\n");
QUIT;
