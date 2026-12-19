# a0_v2_gamma.g : materialisation of the constraint (4.1) of Sol 536 -- Gamma/PhiG(Gamma), [delta_j] for the 19 raw
# Q0 relators, the Q0-action matrices, literal cross-checks against the compact defect tails (seeds 26-44) and the
# marked action relators (seeds 16-25), coordinate kernels vs PhiG(Gamma), pc3 export for the chord form of tau,
# and the PSL(2,8)=504 quotient data (Gamma_G and its mod-3 abelianisation).
Read("scratchpad/a0_v2_prelude.g");;
SetPrintFormattingStatus("*stdout*", false);;
T0 := Runtime();;
PhiG := FrattiniSubgroup(Gam);;
Print("A0V2 Phi_order ", Size(PhiG), " Gamma_derived_order ", Size(DerivedSubgroup(Gam)), " Gamma_cube_order ", Size(Group(List(Elements(Gam), g -> g^3))), " Phi_eq_derived_times_cubes ", PhiG = ClosureGroup(DerivedSubgroup(Gam), List(Elements(Gam), g -> g^3)), "\n");
nh := NaturalHomomorphismByNormalSubgroup(Gam, PhiG);; Qf := Image(nh);;
Print("A0V2 Gamma_mod_Phi_invariants ", AbelianInvariants(Qf), "\n");
imgs := List(gam, g -> Image(nh, g));;
i1 := First([1..5], k -> imgs[k] <> One(Qf));;
i2 := First([i1+1..5], k -> not imgs[k] in Group(imgs[i1]));;
b1 := imgs[i1];; b2 := imgs[i2];;
combos := [];;
for a in [0..2] do for b in [0..2] do Add(combos, [b1^a*b2^b, [a,b]]); od; od;
Coord := function(g)   # g in Gam -> [a,b] with [g] = a*[gamma_i1] + b*[gamma_i2] in Gamma/PhiG
  local im, c;
  im := Image(nh, g);
  for c in combos do if c[1] = im then return c[2]; fi; od;
  Error("coord");
end;;
Print("A0V2 basis_indices ", [i1, i2], "\n");
Print("A0V2 cgamma ", List(gam, Coord), "\n");
Print("A0V2 gamma_in_Phi ", List(gam, g -> g in PhiG), "\n");
# ascending normal form table of Gamma: delta = gamma_1^e1 ... gamma_5^e5
nfElts := [];; nfExps := [];;
for e1 in [0..2] do for e2 in [0..2] do for e3x in [0..2] do for e4 in [0..2] do for e5 in [0..2] do
  Add(nfElts, gam[1]^e1*gam[2]^e2*gam[3]^e3x*gam[4]^e4*gam[5]^e5); Add(nfExps, [e1,e2,e3x,e4,e5]);
od; od; od; od; od;
Print("A0V2 nf_table_complete ", Length(Set(nfElts)) = 243, "\n");
NFexp := function(g) return nfExps[Position(nfElts, g)]; end;;
TailWord := function(e)   # literal pc tail s_1^e1 ... s_5^e5 (freely reduced)
  local w, k, t;
  w := [];
  for k in [1..5] do for t in [1..e[k]] do Append(w, A0P_SRC[k]); od; od;
  return FreeReduce(w);
end;;
# ---- 19 raw Q0 relators: delta_j, [delta_j], defect tails, literal seed cross-check ----
okdef := true;;
for j in [1..19] do
  d := JointImg(A0V2_QRAW[j]);
  e := NFexp(d);
  lit := FreeReduce(Concatenation(A0V2_QRAW[j], InvWord(TailWord(e))));
  same := lit = A0P_RELS[25+j];
  if not same then okdef := false; fi;
  Print("A0V2 qraw ", j, " len ", Length(A0V2_QRAW[j]), " in_Gamma ", d in Gam, " delta_order ", Order(d), " nf ", e, " coord ", Coord(d), " seed", 25+j, "_literal_match ", same, "\n");
od;
Print("A0V2 all_defect_seeds_literal_match ", okdef, "\n");
# ---- action relators (seeds 16-25): letter^-1 s_i letter = tail(NFexp(X^-1 gamma_i X)) ----
okact := true;;
lets := [[1, XX], [2, YY]];;
for i in [1..5] do for l in [1..2] do
  t := lets[l][2]^-1 * gam[i] * lets[l][2];
  e := NFexp(t);
  lit := FreeReduce(Concatenation([-lets[l][1]], A0P_SRC[i], [lets[l][1]], InvWord(TailWord(e))));
  idx := 15 + 2*(i-1) + l;
  same := lit = A0P_RELS[idx];
  if not same then okact := false; fi;
  Print("A0V2 action i ", i, " letter ", lets[l][1], " nf ", e, " coord ", Coord(t), " seed", idx, "_literal_match ", same, "\n");
od; od;
Print("A0V2 all_action_seeds_literal_match ", okact, "\n");
# ---- Q0-action on Gamma/PhiG: left action g.[d] = [X d X^-1]; matrix columns = images of basis ----
ActMat := function(X)
  local c1, c2;
  c1 := Coord(X * gam[i1] * X^-1); c2 := Coord(X * gam[i2] * X^-1);
  return [[c1[1], c2[1]], [c1[2], c2[2]]];
end;;
Mx := ActMat(XX);; My := ActMat(YY);; Mxi := ActMat(XX^-1);; Myi := ActMat(YY^-1);;
Print("A0V2 Mx ", Mx, " My ", My, " Mxinv ", Mxi, " Myinv ", Myi, "\n");
MatGrp := Group([Mx*One(GF(3)), My*One(GF(3))]);;
Print("A0V2 action_image_order ", Size(MatGrp), "\n");
Print("A0V2 split_words_action ", List(A0V2_SPLIT, w -> ActMat(JointImg(w))), "\n");
Print("A0V2 Gamma_acts_trivially ", ForAll(gam, g -> ActMat(g) = [[1,0],[0,1]]), "\n");
# ---- coordinate kernels vs PhiG ----
Ks := List([1..5], j -> Kernel(proj[j]));;
Print("A0V2 kernel_orders ", List(Ks, Size), " kernel_in_Phi ", List(Ks, K -> IsSubgroup(PhiG, K)), "\n");
Kint := Intersection(Ks);;
Print("A0V2 e3_kernel_intersection_order ", Size(Kint), " in_Phi ", IsSubgroup(PhiG, Kint), "\n");
Print("A0V2 K1capK2_order ", Size(Intersection(Ks[1], Ks[2])), " in_Phi ", IsSubgroup(PhiG, Intersection(Ks[1], Ks[2])), "\n");
Print("A0V2 time_after_kernels ", Runtime()-T0, "\n");
# ---- pc3 export (fine factor of e3 = Q0 x pc3p) ----
elts3 := AsSSortedList(pc3p);;
Print("A0V2 pc3_order ", Length(elts3), " pc3_identity_index ", Position(elts3, One(pc3p)), "\n");
Print("A0V2 pc3_table_rows_begin\n");
for a in elts3 do Print("A0V2 pc3row ", List(elts3, b -> Position(elts3, a*b)), "\n"); od;
Print("A0V2 pc3_table_rows_end\n");
# generator fine components per E3 coordinate j (x=[1], y=[2]) and coarse images
for j in [1..5] do
  Print("A0V2 gencomp ", j, " x ", Position(elts3, Image(p3proj, E3imgE([1], E3pairs[j]))), " y ", Position(elts3, Image(p3proj, E3imgE([2], E3pairs[j]))),
        " xcoarse ", ListPerm(Image(c3proj, E3imgE([1], E3pairs[j])), 36), " ycoarse ", ListPerm(Image(c3proj, E3imgE([2], E3pairs[j])), 36), "\n");
od;
# Gamma elements: 5-tuple of fine components and coordinates
for g in Elements(Gam) do
  Print("A0V2 gtuple ", List([1..5], j -> Position(elts3, Image(p3proj, Image(proj[j], g)))), " ", Coord(g), "\n");
od;
Print("A0V2 time_after_export ", Runtime()-T0, "\n");
# ---- PSL(2,8) = 504 quotient ----
act9 := ActionHomomorphism(Q0, [1..9]);; G504 := Image(act9);;
Print("A0V2 G504_order ", Size(G504), " Krho_order ", Size(Kernel(act9)), " Krho_eq_radical ", Kernel(act9) = RadicalGroup(Q0), "\n");
toQ0 := CompositionMapping(c3proj, proj[1]);;   # Delta -> Q0 (coordinate 1 coarse)
toG := CompositionMapping(act9, toQ0);;
GammaG := Kernel(toG);;
Print("A0V2 GammaG_order ", Size(GammaG), " contains_Gamma ", IsSubgroup(GammaG, Gam), "\n");
Print("A0V2 time_before_abinv ", Runtime()-T0, "\n");
ai := AbelianInvariants(GammaG);;
Print("A0V2 GammaG_abelian_invariants ", ai, " d3 ", Number(ai, m -> m mod 3 = 0), "\n");
Print("A0V2 time_total ", Runtime()-T0, "\n");
Print("A0V2_GAMMA_DONE\n");
QUIT;
