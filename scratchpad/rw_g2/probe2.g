Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
H := ExtraspecialGroup(p^3, "+");;
pcgs := Pcgs(H);;
f1 := pcgs[1];; f2 := pcgs[2];; f3 := pcgs[3];;

# S3 matrix generators over GF(p): a = 3-cycle (det=1), b = transposition (det=-1)
F := GF(p);;
one := One(F);; zero := Zero(F);;
A := [[zero, -one],[one,-one]] * one;;  # order 3, det 1
B := [[zero,one],[one,zero]] * one;;    # order 2, det -1
Print("det A = ", DeterminantMat(A), " det B = ", DeterminantMat(B), "\n");
S3mat := Group(A,B);;
Print("Size(S3mat) = ", Size(S3mat), "\n");
Print("Order A = ", Order(A), " Order B = ", Order(B), "\n");

# Build automorphism of H for a matrix M=[[m11,m12],[m21,m22]] over F, lifted to Z/p via IntFFE
BuildAuto := function(M)
    local m11,m12,m21,m22,det,i1,i2,i3,i4,idet, img1, img2, img3;
    m11 := IntFFE(M[1][1]); m12 := IntFFE(M[1][2]);
    m21 := IntFFE(M[2][1]); m22 := IntFFE(M[2][2]);
    det := IntFFE(DeterminantMat(M)) mod p;
    img1 := f1^m11 * f2^m21;   # image of f1: (x,y)->(x,y)M column convention: f1 -> f1^m11 f2^m21
    img2 := f1^m12 * f2^m22;   # image of f2
    img3 := f3^det;
    return GroupHomomorphismByImages(H,H,[f1,f2,f3],[img1,img2,img3]);
end;;

phiA := BuildAuto(A);;
phiB := BuildAuto(B);;
Print("phiA is bijective: ", phiA <> fail and IsBijective(phiA), "\n");
Print("phiB is bijective: ", phiB <> fail and IsBijective(phiB), "\n");
Print("phiA(f3) = ", Image(phiA,f3), "  phiB(f3) = ", Image(phiB,f3), "\n");

# check relations hold: phiA^3 = id, phiB^2=id, phiB*phiA*phiB = phiA^-1  (as automorphisms)
idH := IdentityMapping(H);;
Print("phiA^3 = id: ", phiA*phiA*phiA = idH, "\n");
Print("phiB^2 = id: ", phiB*phiB = idH, "\n");
Print("phiB*phiA*phiB = phiA^-1: ", phiB*phiA*phiB = phiA^-1, "\n");
