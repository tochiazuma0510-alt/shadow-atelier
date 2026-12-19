# a0_v2_g504.g : tau_G on the 505 chords of Cayley(PSL(2,8); x,y) -- the constraint (4.1) descended to Sol 537's 504 quotient.
# Gamma_G = ker(Delta -> Q0 -> G), H_1(Gamma_G; F3) via MaximalAbelianQuotient; chord words from a0_v2_floor.py.
Read("scratchpad/a0_v2_prelude.g");;
SetPrintFormattingStatus("*stdout*", false);;
Read("scratchpad/a0_v2_g504_chords.g");;
T0 := Runtime();;
act9 := ActionHomomorphism(Q0, [1..9]);; G504 := Image(act9);;
toQ0 := CompositionMapping(c3proj, proj[1]);; toG := CompositionMapping(act9, toQ0);;
GammaG := Kernel(toG);;
Print("A0V2G G_order ", Size(G504), " GammaG_order ", Size(GammaG), "\n");
# BFS vertex list check: vertex v = image of its tree word; chord words must close (image 1 in G)
gx := Image(act9, q01);; gy := Image(act9, q02);;
Print("A0V2G gens_x ", ListPerm(gx, 9), " gens_y ", ListPerm(gy, 9), "\n");
mab := MaximalAbelianQuotient(GammaG);; A := Image(mab);;
igens := IndependentGeneratorsOfAbelianGroup(A);; ords := List(igens, Order);;
Print("A0V2G abelian_invariants ", ords, " d3 ", Number(ords, m -> m mod 3 = 0), "\n");
Print("A0V2G time_after_mab ", Runtime()-T0, "\n");
Print("A0V2G gamma_k_exponents ", List(gam, g -> IndependentGeneratorExponents(A, Image(mab, g))), "\n");
Print("A0V2G qraw_exponents ", List(A0V2_QRAW, w -> IndependentGeneratorExponents(A, Image(mab, JointImg(w)))), "\n");
Print("A0V2G seed_exponents_all_zero ", ForAll(A0P_RELS, w -> ForAll(IndependentGeneratorExponents(A, Image(mab, JointImg(w))), e -> e = 0)), "\n");
allok := true;;
for ch in A0V2_G504_CHORDS do
  g := JointImg(ch[4]);
  ok := Image(toG, g) = One(G504);
  if not ok then allok := false; fi;
  Print("A0V2G chord ", ch[1], " ", ch[2], " ", ch[3], " ", ok, " ", IndependentGeneratorExponents(A, Image(mab, g)), "\n");
od;
Print("A0V2G all_chords_closed ", allok, "\n");
# the PSL(2,8) factor acts trivially on H_1(Gamma_G;F3)?  (conjugation action of Delta on the abelianisation)
ActMat := function(X)
  return List(igens, b -> IndependentGeneratorExponents(A, Image(mab, X * PreImagesRepresentative(mab, b) * X^-1)));
end;;
Print("A0V2G act_x ", ActMat(XX), "\n");
Print("A0V2G act_y ", ActMat(YY), "\n");
Print("A0V2G act_split ", List(A0V2_SPLIT, w -> ActMat(JointImg(w))), "\n");
Print("A0V2G time_total ", Runtime()-T0, "\n");
Print("A0V2G_DONE\n");
QUIT;
