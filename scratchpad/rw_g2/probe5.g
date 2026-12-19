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
Print("Size(S3mat)=", Size(S3mat), "\n");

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
phiAinv := BuildAuto(A^-1);;

# direct function-application test of relation phiB(phiA(phiB(x))) = phiAinv(x)
gens := [f1,f2,f3];;
ok := true;;
for x in gens do
  lhs := Image(phiB, Image(phiA, Image(phiB, x)));
  rhs := Image(phiAinv, x);
  Print("x=",x," lhs=",lhs," rhs=",rhs," eq=",lhs=rhs,"\n");
  if lhs <> rhs then ok := false; fi;
od;
Print("relation phiB o phiA o phiB = phiA^-1 (applied left-to-right): ", ok, "\n");

# also test reversed application order phiB(phiA(phiB(x))) computed as compose right to left equivalent check
# check phiA^3 = id and phiB^2=id via direct application
ok2 := true;;
for x in gens do
  v := Image(phiA, Image(phiA, Image(phiA, x)));
  if v <> x then ok2:=false; fi;
  v2 := Image(phiB, Image(phiB, x));
  if v2 <> x then ok2:=false; fi;
od;
Print("phiA^3=id and phiB^2=id (direct application): ", ok2, "\n");

# build small automorphism-range group WITHOUT computing full AutomorphismGroup(H)
range := Group(phiA, phiB);;
Print("Size(range) = ", Size(range), "\n");
