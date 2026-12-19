# a0_v2_rungs.g : rungs 2 and 3 of the quotient tower (addendum §3.5): Q' = Q0/(1 x N), N = G9' and (G9')^3,
# |Q'|, Gamma_{Q'} = ker(Delta -> Q'), d3 = dim H_1(Gamma_{Q'}; F3), and H_1(N; F3) (= coker of rho'_* on Z by the five-term sequence).
Read("scratchpad/a0_v2_prelude.g");;
SetPrintFormattingStatus("*stdout*", false);;
T0 := Runtime();;
act9 := ActionHomomorphism(Q0, [1..9]);; Krad := Kernel(act9);;
toQ0 := CompositionMapping(c3proj, proj[1]);;
N2 := DerivedSubgroup(Krad);;
N3 := Subgroup(Krad, List(GeneratorsOfGroup(N2), g -> g^3));;
Print("A0V2R Krad_order ", Size(Krad), " Krad_abelian_invariants ", AbelianInvariants(Krad), " N2_order ", Size(N2), " N2_abelian_invariants ", AbelianInvariants(N2), " N2_abelian ", IsAbelian(N2), "\n");
Print("A0V2R N3_order ", Size(N3), " N3_abelian_invariants ", AbelianInvariants(N3), " N3_eq_cubes ", N3 = Subgroup(Krad, List(Elements(N2), g -> g^3)), " N3_char_check_normal_in_Q0 ", IsNormal(Q0, N3), " N2_normal_in_Q0 ", IsNormal(Q0, N2), "\n");
for pair in [["rung2", N2], ["rung3", N3]] do
  nh := NaturalHomomorphismByNormalSubgroup(Q0, pair[2]); Qp := Image(nh);
  GammaQ := Kernel(CompositionMapping(nh, toQ0));
  ai := AbelianInvariants(GammaQ);
  aiN := AbelianInvariants(pair[2]);
  Print("A0V2R ", pair[1], " Qprime_order ", Size(Qp), " GammaQ_order ", Size(GammaQ), " GammaQ_abelian_invariants ", ai, " d3 ", Number(ai, m -> m mod 3 = 0),
        " H1_N_F3_dim ", Number(aiN, m -> m mod 3 = 0), " time ", Runtime()-T0, "\n");
od;
Print("A0V2R_DONE\n");
QUIT;
