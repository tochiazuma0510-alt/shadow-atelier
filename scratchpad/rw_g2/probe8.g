Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
inv2 := (p+1)/2 mod p;;
Print("inv2=",inv2," check 2*inv2 mod p=", (2*inv2) mod p, "\n");
H := ExtraspecialGroup(p^3, "+");;
pcgs := Pcgs(H);;
f1 := pcgs[1];; f2 := pcgs[2];; f3 := pcgs[3];;
F := GF(p);;
one := One(F);;
A := [[Zero(F), -one],[one,-one]] * one;;
B := [[Zero(F),one],[one,Zero(F)]] * one;;
S3mat := Group(A,B);;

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
Print("phiA bijective: ", phiA<>fail and IsBijective(phiA), "\n");
Print("phiB bijective: ", phiB<>fail and IsBijective(phiB), "\n");

Ainv := A^-1;;
phiAinv := BuildAuto(Ainv);;

gens := [f1,f2,f3];;
ok := true;;
for x in gens do
  lhs := Image(phiB, Image(phiA, Image(phiB, x)));
  rhs := Image(phiAinv, x);
  Print("x=",x," lhs=",lhs," rhs=",rhs," eq=",lhs=rhs,"\n");
  if lhs<>rhs then ok:=false; fi;
od;
Print("relation phiB phiA phiB = phiAinv holds: ", ok, "\n");

# also test on a bunch of random elements, not just generators
gens2 := [];;
for i in [1..5] do
  Add(gens2, f1^Random(0,p-1) * f2^Random(0,p-1) * f3^Random(0,p-1));
od;
ok2 := true;;
for x in gens2 do
  lhs := Image(phiB, Image(phiA, Image(phiB, x)));
  rhs := Image(phiAinv, x);
  if lhs<>rhs then ok2:=false; Print("MISMATCH x=",x," lhs=",lhs," rhs=",rhs,"\n"); fi;
od;
Print("relation on random elements holds: ", ok2, "\n");

# check phiA^3=id, phiB^2=id on random elements too
ok3 := true;;
for x in gens2 do
  v := Image(phiA, Image(phiA, Image(phiA, x)));
  if v<>x then ok3:=false; Print("phiA^3 fail at ",x," -> ",v,"\n"); fi;
  v2 := Image(phiB, Image(phiB, x));
  if v2<>x then ok3:=false; Print("phiB^2 fail at ",x," -> ",v2,"\n"); fi;
od;
Print("phiA^3=id, phiB^2=id on random elements: ", ok3, "\n");
