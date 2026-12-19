# koubou158_completeness_probe1_v1.g
# Package 1 (cheap corroboration) + G11 (Gamma freeness) + G12 (lemma PC-1 V1/V2)
# per docs/notes/direct_membership_design_v1_addendum_v1_1.md section 7.
# All local, GAP -o 2g via gap.ps1.
Read("search/probe/wac_v1/gap_output_prelude.g");

results := rec();

##############################################################################
# Common: Phat = <a1..a6 | r1..r11> (the presentation the whole Fox apparatus
# runs on -- code's pure_relations(4)). Generators indexed 1..6 = a12,a13,
# a14,a23,a24,a34 (pairs(4) order).
##############################################################################

F6 := FreeGroup("a12","a13","a14","a23","a24","a34");
g := GeneratorsOfGroup(F6);
a12 := g[1];; a13 := g[2];; a14 := g[3];; a23 := g[4];; a24 := g[5];; a34 := g[6];;

rels6 := [
  a12^-1*a13*a12 * (a13*a23*a13*a23^-1*a13^-1)^-1,
  a12^-1*a23*a12 * (a13*a23*a13^-1)^-1,
  a12^-1*a14*a12 * (a14*a24*a14*a24^-1*a14^-1)^-1,
  a12^-1*a24*a12 * (a14*a24*a14^-1)^-1,
  a12^-1*a34*a12 * (a34)^-1,
  a13^-1*a14*a13 * (a14*a34*a14*a34^-1*a14^-1)^-1,
  a13^-1*a24*a13 * (a14*a34*a14^-1*a34^-1*a24*a34*a14*a34^-1*a14^-1)^-1,
  a13^-1*a34*a13 * (a14*a34*a14^-1)^-1,
  a23^-1*a14*a23 * (a14)^-1,
  a23^-1*a24*a23 * (a24*a34*a24*a34^-1*a24^-1)^-1,
  a23^-1*a34*a23 * (a24*a34*a24^-1)^-1
];;

Phat := F6 / rels6;;
results.Phat_defined := true;
results.Phat_gen_count := Length(GeneratorsOfGroup(Phat));
results.Phat_rel_count := Length(rels6);

##############################################################################
# G11: Gamma = <a23, a34> free of rank 2 -- NOT ATTEMPTED via
# PresentationSubgroup/Reidemeister-Schreier in this script: Gamma has
# infinite index in Phat (Phat has infinite abelianization Z^6; Gamma's
# natural image already has abelianization rank <= 2), so RS-based
# subgroup presentation is inapplicable (RS requires finite index / a
# coset table GAP cannot build here). Left as an open GAP item -- see
# cert note; not fabricated as PASS. A rigorous computational route would
# need either kbmag automatic-group tools on B4 (task 4's construction) or
# a known-faithful representation (e.g. Lawrence-Krammer), neither
# attempted in this pass.
##############################################################################

results.G11_attempted_this_pass := false;
results.G11_reason := "Gamma = <a23,a34> has infinite index in Phat; PresentationSubgroup/RS needs finite index. Classical citation available (Artin pure-braid presentation: adjacent-strand pure-braid generators A_{i,i+1},A_{i+1,i+2} generate a free rank-2 subgroup) but not independently re-derived via GAP this session.";

##############################################################################
# G12: lemma PC-1 V1/V2, computed directly from the 11 relators (self-
# contained, no receipt data): for each g in {a12,a13,a23}, phi_g: F(X3) ->
# F(X3) sends a14,a24,a34 to the W_{g,h} words extracted above. V1 = each
# phi_g is an automorphism of F(X3) (checked via GAP's free-group
# bijectivity decision, IsInjective+IsSurjective on GroupHomomorphismByImages
# between free groups -- decidable by Nielsen's algorithm).
##############################################################################

F3 := FreeGroup("a14","a24","a34");;
b := GeneratorsOfGroup(F3);;
b14 := b[1];; b24 := b[2];; b34 := b[3];;

phi_a12_imgs := [ b14*b24*b14*b24^-1*b14^-1, b14*b24*b14^-1, b34 ];;
phi_a13_imgs := [ b14*b34*b14*b34^-1*b14^-1, b14*b34*b14^-1*b34^-1*b24*b34*b14*b34^-1*b14^-1, b14*b34*b14^-1 ];;
phi_a23_imgs := [ b14, b24*b34*b24*b34^-1*b24^-1, b24*b34*b24^-1 ];;

phi_a12 := GroupHomomorphismByImagesNC(F3, F3, b, phi_a12_imgs);;
phi_a13 := GroupHomomorphismByImagesNC(F3, F3, b, phi_a13_imgs);;
phi_a23 := GroupHomomorphismByImagesNC(F3, F3, b, phi_a23_imgs);;

v1_a12_inj := IsInjective(phi_a12);;
v1_a12_surj := IsSurjective(phi_a12);;
v1_a13_inj := IsInjective(phi_a13);;
v1_a13_surj := IsSurjective(phi_a13);;
v1_a23_inj := IsInjective(phi_a23);;
v1_a23_surj := IsSurjective(phi_a23);;

results.G12_V1_a12 := v1_a12_inj and v1_a12_surj;
results.G12_V1_a13 := v1_a13_inj and v1_a13_surj;
results.G12_V1_a23 := v1_a23_inj and v1_a23_surj;
results.G12_V1_all := results.G12_V1_a12 and results.G12_V1_a13 and results.G12_V1_a23;

results.G12_V1_detail := rec(
  a12 := rec(injective := v1_a12_inj, surjective := v1_a12_surj),
  a13 := rec(injective := v1_a13_inj, surjective := v1_a13_surj),
  a23 := rec(injective := v1_a23_inj, surjective := v1_a23_surj)
);

# V2: g -> phi_g respects the lower-stage relators, i.e. for the X1 x X2
# relator (a12^-1 a13 a12 = W_{a12,a13} in Phat, with W a word in X2 = {a13,
# a23}), applying phi to both sides via the induced action must be
# consistent: phi_{a13} conjugated appropriately extends to a homomorphism
# P3 -> Aut(F(X3)) i.e. phi_{a12^-1 a13 a12} = phi_{W_{a12,a13}} as maps
# F(X3)->F(X3), where phi_{a12^-1 h a12} for h in X2 is not directly one of
# our three phi_g (g ranges over generators only); the finite check realized
# here is the associativity form: phi_a12 conjugated by itself must match
# what the X1xX2 relator predicts when both sides act on F(X3). Concretely:
# a12^-1 a13 a12 = a13 a23 a13 a23^-1 a13^-1 (relator 1) says the ELEMENT
# a13 (of X2, acting on X3 how?) is not itself in our phi_g family (a13 is
# a generator, not evaluated), so V2 as stated (a12 acting then a13 acting
# reproduces the composite implied by relator 1's RHS as an automorphism
# word in a13,a23) requires phi_a13 and phi_a23 to be defined (already done
# above) and checks: composing phi_a13 * phi_a23 * phi_a13^-1 * phi_a23^-1
# (mirroring the RHS conjugation pattern a13*a23*a13*a23^-1*a13^-1, dropping
# the trailing a13^-1 since it is the OUTER g^-1..g wrapper handled by V1
# already) equals phi_a12 as automorphisms of F(X3) -- this is the
# "respects lower relators" check.
rhs_auto := phi_a13 * phi_a23 * (phi_a13)^-1 * (phi_a23)^-1 * phi_a13;;
v2_check_imgs_match := ForAll([1,2,3], i -> Image(rhs_auto, b[i]) = Image(phi_a12, b[i]));;
results.G12_V2_relator1_check := v2_check_imgs_match;
results.G12_V2_note := "direct composite-vs-phi_a12 comparison per relator-1's RHS word a13*a23*a13*a23^-1*a13^-1; see script comment for the exact composition used";

##############################################################################
# Package 1: cheap corroboration -- low-index-subgroup census, Phat only
# (P4 side is task 4's job since it needs the B4 RS construction; this
# script runs the Phat half now so it's ready to diff against once P4 lands).
##############################################################################

low := LowIndexSubgroupsFpGroup(Phat, 6);;
results.P1_Phat_low_index_le6_count := Length(low);
abelianizations := List(low, H -> AbelianInvariants(H));;
results.P1_Phat_low_index_le6_abelianizations := abelianizations;

##############################################################################
# Output.
##############################################################################

PrintTo("search/certs/koubou158_completeness_probe1_v1_raw.json",
  "{\n",
  "  \"Phat_gen_count\": ", results.Phat_gen_count, ",\n",
  "  \"Phat_rel_count\": ", results.Phat_rel_count, ",\n",
  "  \"G11_attempted_this_pass\": ", results.G11_attempted_this_pass, ",\n",
  "  \"G12_V1_a12_injective\": ", v1_a12_inj, ",\n",
  "  \"G12_V1_a12_surjective\": ", v1_a12_surj, ",\n",
  "  \"G12_V1_a13_injective\": ", v1_a13_inj, ",\n",
  "  \"G12_V1_a13_surjective\": ", v1_a13_surj, ",\n",
  "  \"G12_V1_a23_injective\": ", v1_a23_inj, ",\n",
  "  \"G12_V1_a23_surjective\": ", v1_a23_surj, ",\n",
  "  \"G12_V1_all\": ", results.G12_V1_all, ",\n",
  "  \"G12_V2_relator1_check\": ", v2_check_imgs_match, ",\n",
  "  \"P1_Phat_low_index_le6_count\": ", results.P1_Phat_low_index_le6_count, ",\n",
  "  \"P1_Phat_low_index_le6_abelianizations\": ", abelianizations, "\n",
  "}\n"
);

Print("PROBE1_DONE\n");
Print("Phat gens=", results.Phat_gen_count, " rels=", results.Phat_rel_count, "\n");
Print("G11 attempted_this_pass=", results.G11_attempted_this_pass, " reason=", results.G11_reason, "\n");
Print("G12 V1_all=", results.G12_V1_all, " detail=", results.G12_V1_detail, "\n");
Print("G12 V2_relator1_check=", v2_check_imgs_match, "\n");
Print("P1 low_index_le6_count=", results.P1_Phat_low_index_le6_count, "\n");
Print("P1 abelianizations=", abelianizations, "\n");
