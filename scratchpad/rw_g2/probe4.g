Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
H := ExtraspecialGroup(p^3, "+");;
pcgs := Pcgs(H);;
f1 := pcgs[1];; f2 := pcgs[2];; f3 := pcgs[3];;
F := GF(p);;
one := One(F);;
A := [[Zero(F), -one],[one,-one]] * one;;
B := [[Zero(F),one],[one,Zero(F)]] * one;;
S3mat := Group(A,B);;

BuildAuto := function(M)
    local m11,m12,m21,m22,det, img1, img2, img3;
    m11 := IntFFE(M[1][1]); m12 := IntFFE(M[1][2]);
    m21 := IntFFE(M[2][1]); m22 := IntFFE(M[2][2]);
    det := IntFFE(DeterminantMat(M)) mod p;
    img1 := f1^m11 * f2^m21;
    img2 := f1^m12 * f2^m22;
    img3 := f3^det;
    return GroupHomomorphismByImages(H,H,[f1,f2,f3],[img1,img2,img3]);
end;;

phiA := BuildAuto(A);;
phiB := BuildAuto(B);;

autH := AutomorphismGroup(H);;
Print("Trying to build hom S3mat -> Aut(H) ...\n");
act := GroupHomomorphismByImages(S3mat, autH, [A,B],[phiA,phiB]);;
Print("act = ", act, "\n");
Print("act = fail? ", act = fail, "\n");
if act <> fail then
  Print("IsGroupHomomorphism(act) = ", IsGroupHomomorphism(act), "\n");
fi;
