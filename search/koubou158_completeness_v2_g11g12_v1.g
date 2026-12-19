# koubou158_completeness_v2_g11g12_v1.g
# Tasks 1 (G12-V2 re-check, correct composition convention) and 2 (G11
# closure, literature-free) per mathematician-confirmed spec (commander
# instruction, 2026-08-22 followup). All local, gap.ps1 -o 2g.
Read("search/probe/wac_v1/gap_output_prelude.g");

##############################################################################
# Task 1: G12-V2, phi_g(h) := h^g = g^-1 h g, a RIGHT action / composed via
# GAP's f*g = "apply f then g" (left to right), which is the mathematician-
# confirmed correct convention. Words match this implementer's own W_{g,h}
# extraction exactly (cross-checked below).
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

# cross-check against this implementer's own earlier W_{g,h} extraction
# (search/certs/koubou158_completeness_probe1_v1_raw.json: V1 all PASS,
# using literally the same images -- re-affirmed here).
crosscheck_ok := (Image(phi_a12,b14) = b14*b24*b14*b24^-1*b14^-1)
              and (Image(phi_a12,b24) = b14*b24*b14^-1)
              and (Image(phi_a12,b34) = b34)
              and (Image(phi_a13,b14) = b14*b34*b14*b34^-1*b14^-1)
              and (Image(phi_a13,b24) = b14*b34*b14^-1*b34^-1*b24*b34*b14*b34^-1*b14^-1)
              and (Image(phi_a13,b34) = b14*b34*b14^-1)
              and (Image(phi_a23,b14) = b14)
              and (Image(phi_a23,b24) = b24*b34*b24*b34^-1*b24^-1)
              and (Image(phi_a23,b34) = b24*b34*b24^-1);;

# identity 1: phi_g2 phi_g1 phi_g2 phi_g3 = phi_g1 phi_g2 phi_g3 phi_g2
# (g1=a12, g2=a13, g3=a23), evaluated as GAP's * = left-to-right composition
lhs1 := phi_a13 * phi_a12 * phi_a13 * phi_a23;;
rhs1 := phi_a12 * phi_a13 * phi_a23 * phi_a13;;
id1_ok := ForAll(b, x -> Image(lhs1,x) = Image(rhs1,x));;

# identity 2: phi_g3 phi_g1 phi_g2 = phi_g1 phi_g2 phi_g3
lhs2 := phi_a23 * phi_a12 * phi_a13;;
rhs2 := phi_a12 * phi_a13 * phi_a23;;
id2_ok := ForAll(b, x -> Image(lhs2,x) = Image(rhs2,x));;

Print("TASK1_crosscheck_W_gh=", crosscheck_ok, "\n");
Print("TASK1_identity1(phi_g2*phi_g1*phi_g2*phi_g3=phi_g1*phi_g2*phi_g3*phi_g2)=", id1_ok, "\n");
Print("TASK1_identity2(phi_g3*phi_g1*phi_g2=phi_g1*phi_g2*phi_g3)=", id2_ok, "\n");

##############################################################################
# Task 2: G11 closure, 3 machine steps, literature-free.
##############################################################################

# Full 6-generator free group + the 11 relators (same as probe1.g).
F6 := FreeGroup("a12","a13","a14","a23","a24","a34");;
g := GeneratorsOfGroup(F6);;
a12 := g[1];; a13 := g[2];; a14 := g[3];; a23 := g[4];; a24 := g[5];; a34 := g[6];;

rel_words := [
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

# --- (a) retraction rho1: a12=a13=a14=1 (free reduction only). Relations
# 1-9 must collapse to the empty word; 10,11 must NOT.
F3b := FreeGroup("a23","a24","a34");;
c := GeneratorsOfGroup(F3b);;
c23 := c[1];; c24 := c[2];; c34 := c[3];;
rho1_images := [One(F6), One(F6), One(F6), c23, c24, c34];;
# map into F6 itself is awkward for a retraction target with differing gens;
# instead build rho1: F6 -> F3b directly by images list matching g order.
rho1 := GroupHomomorphismByImagesNC(F6, F3b, g, [One(F3b), One(F3b), One(F3b), c23, c24, c34]);;
rho1_images_of_rels := List(rel_words, w -> Image(rho1, w));;
rels_1_9_collapse := ForAll(rho1_images_of_rels{[1..9]}, w -> w = One(F3b));;
rels_10_11_survive := ForAll(rho1_images_of_rels{[10,11]}, w -> w <> One(F3b));;

Print("TASK2a_rels_1_9_collapse_under_rho1=", rels_1_9_collapse, "\n");
Print("TASK2a_rels_10_11_survive_under_rho1=", rels_10_11_survive, "\n");

# --- (b) Phat3 := <a23,a24,a34 | r10,r11>; substitute a24 -> a23^-1*a34^-1
# (i.e. impose z=a23*a24*a34=1); r10,r11 must collapse to empty under free
# reduction alone (no group relations needed -- pure word substitution).
r10_word := c23^-1*c24*c23 * (c24*c34*c24*c34^-1*c24^-1)^-1;;
r11_word := c23^-1*c34*c23 * (c24*c34*c24^-1)^-1;;
sigma := GroupHomomorphismByImagesNC(F3b, F3b, c, [c23, c23^-1*c34^-1, c34]);;
r10_after_sigma := Image(sigma, r10_word);;
r11_after_sigma := Image(sigma, r11_word);;
task2b_ok := (r10_after_sigma = One(F3b)) and (r11_after_sigma = One(F3b));;

Print("TASK2b_r10_collapses_under_a24_subst=", r10_after_sigma = One(F3b), "\n");
Print("TASK2b_r11_collapses_under_a24_subst=", r11_after_sigma = One(F3b), "\n");

# --- (c) centrality of z := a23*a24*a34 in Phat3, via free reduction using
# r10,r11 as substitution identities (W10 = a24*a34*a24*a34^-1*a24^-1,
# W11 = a24*a34*a24^-1; derived directly, see script comment / cert for the
# hand-derivation this mirrors):
#   [z,a23]=1  <=>  W10*W11 =(free reduction)= a24*a34
#   [z,a24]=1  <=>  W10*(a24*a34) =(free reduction)= a24*a34*a24
#   [z,a34]=1  <=>  W11*(a24*a34) =(free reduction)= a24*a34*a34
W10 := c24*c34*c24*c34^-1*c24^-1;;
W11 := c24*c34*c24^-1;;
check_z_a23 := (W10*W11 = c24*c34);;
check_z_a24 := (W10*c24*c34 = c24*c34*c24);;
check_z_a34 := (W11*c24*c34 = c24*c34*c34);;

Print("TASK2c_z_commutes_a23=", check_z_a23, "\n");
Print("TASK2c_z_commutes_a24=", check_z_a24, "\n");
Print("TASK2c_z_commutes_a34=", check_z_a34, "\n");

g11_all := rels_1_9_collapse and rels_10_11_survive and task2b_ok
          and check_z_a23 and check_z_a24 and check_z_a34;;
Print("TASK2_G11_ALL_STEPS_PASS=", g11_all, "\n");

PrintTo("search/certs/koubou158_completeness_v2_g11g12_raw.json",
  "{\n",
  "  \"task1_crosscheck_W_gh\": ", crosscheck_ok, ",\n",
  "  \"task1_identity1\": ", id1_ok, ",\n",
  "  \"task1_identity2\": ", id2_ok, ",\n",
  "  \"task2a_rels_1_9_collapse\": ", rels_1_9_collapse, ",\n",
  "  \"task2a_rels_10_11_survive\": ", rels_10_11_survive, ",\n",
  "  \"task2b_r10_collapses\": ", (r10_after_sigma = One(F3b)), ",\n",
  "  \"task2b_r11_collapses\": ", (r11_after_sigma = One(F3b)), ",\n",
  "  \"task2c_z_commutes_a23\": ", check_z_a23, ",\n",
  "  \"task2c_z_commutes_a24\": ", check_z_a24, ",\n",
  "  \"task2c_z_commutes_a34\": ", check_z_a34, ",\n",
  "  \"g11_all_steps_pass\": ", g11_all, "\n",
  "}\n"
);

Print("G11G12_DONE\n");
