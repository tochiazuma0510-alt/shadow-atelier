Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
inv2 := (p+1)/2 mod p;;
H := ExtraspecialGroup(p^3, "+");;
pcgs := Pcgs(H);;
f1 := pcgs[1];; f2 := pcgs[2];; f3 := pcgs[3];;
F := GF(p);;
one := One(F);;
A := [[Zero(F), -one],[one,-one]] * one;;
B := [[Zero(F),one],[one,Zero(F)]] * one;;

BuildAuto := function(M)
    local m11,m12,m21,m22,det, img1, img2, img3, c1,c2;
    m11 := IntFFE(M[1][1]); m12 := IntFFE(M[1][2]);
    m21 := IntFFE(M[2][1]); m22 := IntFFE(M[2][2]);
    det := IntFFE(DeterminantMat(M)) mod p;
    c1 := (- inv2 * m11 * m21) mod p;
    c2 := (- inv2 * m12 * m22) mod p;
    img1 := f1^m11 * f2^m21 * f3^c1;
    img2 := f1^m12 * f2^m22 * f3^c2;
    img3 := f3^det;
    return GroupHomomorphismByImages(H,H,[f1,f2,f3],[img1,img2,img3]);
end;;

phiA := BuildAuto(A);;
phiB := BuildAuto(B);;
rangeG := Group(phiA,phiB);;
Print("rangeG size ", Size(rangeG), "\n");

S3perm := Group((1,2,3),(1,2));;
Print("S3perm size ", Size(S3perm), "\n");
Print("Pcgs S3perm: ", CanEasilyComputePcgs(S3perm), "\n");

act := GroupHomomorphismByImages(S3perm, rangeG, [(1,2,3),(1,2)], [phiA,phiB]);;
Print("act = fail? ", act = fail, "\n");
if act <> fail then
  Print("act is homomorphism, testing image of (1,3): ", Image(act,(1,3)), "\n");
fi;

Print("CanEasilyComputePcgs(H) = ", CanEasilyComputePcgs(H), "\n");

Print("Calling SplitExtension...\n");
G2 := SplitExtension(S3perm, act, H);;
Print("SplitExtension returned. Size(G2) = ", Size(G2), "\n");
Print("expected 6*p^3 = ", 6*p^3, "\n");
Print("IsPcGroup(G2) = ", IsPcGroup(G2), "\n");
