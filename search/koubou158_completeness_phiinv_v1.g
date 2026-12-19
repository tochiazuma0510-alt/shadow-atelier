# Compute phi_g^-1(h) for g in {a12,a13,a23} on F(a14,a24,a34), and
# separately for a12 acting on F(a13,a23) (the X1xX2 relations 1,2), to
# fill in the missing rewrite-rule directions for the PC-1 normal-form
# search (search/koubou158_completeness_d1_python_v1.py's reduce_via_pc1
# was only using 4 of 8 sign/order combinations).
Read("search/probe/wac_v1/gap_output_prelude.g");

F3 := FreeGroup("a14","a24","a34");;
b := GeneratorsOfGroup(F3);;
b14 := b[1];; b24 := b[2];; b34 := b[3];;

phi_a12_imgs := [ b14*b24*b14*b24^-1*b14^-1, b14*b24*b14^-1, b34 ];;
phi_a13_imgs := [ b14*b34*b14*b34^-1*b14^-1, b14*b34*b14^-1*b34^-1*b24*b34*b14*b34^-1*b14^-1, b14*b34*b14^-1 ];;
phi_a23_imgs := [ b14, b24*b34*b24*b34^-1*b24^-1, b24*b34*b24^-1 ];;

phi_a12 := GroupHomomorphismByImagesNC(F3, F3, b, phi_a12_imgs);;
phi_a13 := GroupHomomorphismByImagesNC(F3, F3, b, phi_a13_imgs);;
phi_a23 := GroupHomomorphismByImagesNC(F3, F3, b, phi_a23_imgs);;

inv_a12 := InverseGeneralMapping(phi_a12);;
inv_a13 := InverseGeneralMapping(phi_a13);;
inv_a23 := InverseGeneralMapping(phi_a23);;

Print("phi_a12_inv(a14)=", Image(inv_a12,b14), "\n");
Print("phi_a12_inv(a24)=", Image(inv_a12,b24), "\n");
Print("phi_a12_inv(a34)=", Image(inv_a12,b34), "\n");
Print("phi_a13_inv(a14)=", Image(inv_a13,b14), "\n");
Print("phi_a13_inv(a24)=", Image(inv_a13,b24), "\n");
Print("phi_a13_inv(a34)=", Image(inv_a13,b34), "\n");
Print("phi_a23_inv(a14)=", Image(inv_a23,b14), "\n");
Print("phi_a23_inv(a24)=", Image(inv_a23,b24), "\n");
Print("phi_a23_inv(a34)=", Image(inv_a23,b34), "\n");

# X1xX2 level: a12 acting on F(a13,a23) via relators 1,2.
F2 := FreeGroup("a13","a23");;
c := GeneratorsOfGroup(F2);;
c13 := c[1];; c23 := c[2];;
psi_a12_imgs := [ c13*c23*c13*c23^-1*c13^-1, c13*c23*c13^-1 ];;
psi_a12 := GroupHomomorphismByImagesNC(F2, F2, c, psi_a12_imgs);;
inv_psi_a12 := InverseGeneralMapping(psi_a12);;
Print("psi_a12_inv(a13)=", Image(inv_psi_a12,c13), "\n");
Print("psi_a12_inv(a23)=", Image(inv_psi_a12,c23), "\n");

Print("PHIINV_DONE\n");
