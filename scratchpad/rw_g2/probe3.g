Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
F := GF(p);;
one := One(F);;
A := [[Zero(F), -one],[one,-one]] * one;;
B := [[Zero(F),one],[one,Zero(F)]] * one;;
Print("A^-1 = ", A^-1, "\n");
Print("B*A*B = ", B*A*B, "\n");
Print("B*A*B = A^-1 (matrix): ", B*A*B = A^-1, "\n");
# also check GAP mapping composition convention on a simple example
S3p := SymmetricGroup(3);;
g1 := (1,2,3);; g2:=(1,2);;
