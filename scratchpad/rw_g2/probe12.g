Read("search/probe/wac_v1/gap_output_prelude.g");
p := 691;;
inv2 := (p+1)/2 mod p;;
H := ExtraspecialGroup(p^3, "+");;
pcgs := Pcgs(H);;
f1 := pcgs[1];; f2 := pcgs[2];; f3 := pcgs[3];;
F := GF(p);;
one := One(F);;
A := [[Zero(F), -one],[one,-one]] * one;;  # order 3, det 1
B := [[Zero(F),one],[one,Zero(F)]] * one;; # order 2, det -1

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

phiA := BuildAuto(A);;   # order-3 automorphism (det=1)
phiB := BuildAuto(B);;   # order-2 automorphism (det=-1)

# SmallGroup(6,1) pc presentation: check its generator orders and relation
S3pc := SmallGroup(6,1);;
pcgsS := Pcgs(S3pc);;
Print("S3pc pcgs: ", pcgsS, "\n");
Print("Orders: ", List(pcgsS, Order), "\n");
r := pcgsS[1];; s := pcgsS[2];;
Print("r order ", Order(r), " s order ", Order(s), "\n");
Print("s^r = ", s^r, "  (expect s^2 if r order2,s order3 std S3 pc)\n");
Print("StructureDescription(S3pc) = ", StructureDescription(S3pc), "\n");

# r should correspond to an order-2 automorphism (phiB), s to order-3 (phiA)
# verify relation phiB-conj: (phiB^-1) phiA (phiB) = phiA^2  <-> matches s^r=s^2 pattern
# direct application check using generators of H
gensH := [f1,f2,f3];;
ok := true;;
for x in gensH do
  lhs := Image(phiB, Image(phiA, Image(phiB, x)));  # phiB o phiA o phiB (apply phiB, then phiA, then phiB)
  rhs := Image(phiA, Image(phiA,x));                # phiA^2
  if lhs <> rhs then ok := false;
     Print("mismatch x=",x," lhs=",lhs," rhs=",rhs,"\n");
  fi;
od;
Print("relation phiB.phiA.phiB = phiA^2 (i.e. matches s^r=s^2 pattern with r<->phiB,s<->phiA): ", ok, "\n");

autH := Group(phiA, phiB);;
Print("Size(autH-subgroup) = ", Size(autH), "\n");

act := GroupHomomorphismByImages(S3pc, autH, [r,s], [phiB, phiA]);;
Print("act = fail? ", act = fail, "\n");
if act <> fail then
  Print("act built OK. sample: Image(act,r*s) = ", Image(act, r*s), "\n");
fi;
