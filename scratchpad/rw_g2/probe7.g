Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
H := ExtraspecialGroup(p^3, "+");;
pcgs := Pcgs(H);;
f1 := pcgs[1];; f2 := pcgs[2];; f3 := pcgs[3];;
Print("Comm(f1,f2) = ", Comm(f1,f2), "\n");
Print("Comm(f2,f1) = ", Comm(f2,f1), "\n");

F := GF(p);;
one := One(F);;
A := [[Zero(F), -one],[one,-one]] * one;;
B := [[Zero(F),one],[one,Zero(F)]] * one;;

BuildAutoImgs := function(M)
    local m11,m12,m21,m22, img1, img2;
    m11 := IntFFE(M[1][1]); m12 := IntFFE(M[1][2]);
    m21 := IntFFE(M[2][1]); m22 := IntFFE(M[2][2]);
    img1 := f1^m11 * f2^m21;
    img2 := f1^m12 * f2^m22;
    return [img1,img2];
end;;

imgsA := BuildAutoImgs(A);;
imgsB := BuildAutoImgs(B);;
Print("Comm(img1_A,img2_A) = ", Comm(imgsA[1],imgsA[2]), "  vs f3^detA(=f3^1)=", f3, "\n");
Print("Comm(img1_B,img2_B) = ", Comm(imgsB[1],imgsB[2]), "  vs f3^detB(=f3^690)=", f3^690, "\n");

# now build phiA, phiB with img3 = the ACTUAL Comm(img1,img2), not assumed formula
phiA := GroupHomomorphismByImages(H,H,[f1,f2,f3],[imgsA[1],imgsA[2],Comm(imgsA[1],imgsA[2])]);;
phiB := GroupHomomorphismByImages(H,H,[f1,f2,f3],[imgsB[1],imgsB[2],Comm(imgsB[1],imgsB[2])]);;
Print("phiA bijective: ", phiA<>fail and IsBijective(phiA), "\n");
Print("phiB bijective: ", phiB<>fail and IsBijective(phiB), "\n");

Ainv := A^-1;;
imgsAinv := BuildAutoImgs(Ainv);;
phiAinv := GroupHomomorphismByImages(H,H,[f1,f2,f3],[imgsAinv[1],imgsAinv[2],Comm(imgsAinv[1],imgsAinv[2])]);;

gens := [f1,f2,f3];;
ok := true;;
for x in gens do
  lhs := Image(phiB, Image(phiA, Image(phiB, x)));
  rhs := Image(phiAinv, x);
  Print("x=",x," lhs=",lhs," rhs=",rhs," eq=",lhs=rhs,"\n");
  if lhs<>rhs then ok:=false; fi;
od;
Print("relation holds now: ", ok, "\n");
