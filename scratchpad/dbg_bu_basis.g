Read("search/probe/wac_v1/gap_output_prelude.g");
sig1 := (1,4,2,5,3)(6,11)(7,12,10,15)(8,13,9,14);;
sig2 := (1,12,2,11)(3,15,5,13)(4,14)(6,9,7,10,8);;
DeltaHat := sig1*sig2*sig1;;
deltaHat := sig1*sig2;;
Ghat5 := Group(sig1, sig2);;

G5loc := Group(sig1^2, sig2^2);;
Amod := DerivedSubgroup(G5loc);;
Print("Size(Amod)=", Size(Amod), "\n");

g1 := (1,2,3,4,5);;
g2 := (6,7,8,9,10);;
g3 := (11,12,13,14,15);;
Print("g1 in Amod: ", g1 in Amod, "\n");
Print("g2 in Amod: ", g2 in Amod, "\n");
Print("g3 in Amod: ", g3 in Amod, "\n");
Bgrp := Group(g1,g2,g3);;
Print("Size(Group(g1,g2,g3))=", Size(Bgrp), "\n");
Print("Group(g1,g2,g3) = Amod : ", Bgrp = Amod, "\n");

CoordA := function(h)
  local e1,e2,e3;
  e1 := (1^h - 1) mod 5;
  e2 := (6^h - 6) mod 5;
  e3 := (11^h - 11) mod 5;
  return [e1,e2,e3];
end;;

Print("coord g1=",CoordA(g1)," g2=",CoordA(g2)," g3=",CoordA(g3),"\n");

## try convention A: x -> g^-1 * x * g  (GAP ^ operator: x^g)
AdMatColsA := List([g1,g2,g3], gi -> CoordA(gi^DeltaHat));;
AdMatA := TransposedMat(AdMatColsA);;
Print("Ad(Delta) convention A (x^g): ", AdMatA, "\n");

## try convention B: x -> g * x * g^-1
AdMatColsB := List([g1,g2,g3], gi -> CoordA(gi^(DeltaHat^-1)));;
AdMatB := TransposedMat(AdMatColsB);;
Print("Ad(Delta) convention B (g x g^-1): ", AdMatB, "\n");

Print("Theta expected: [[0,1,0],[1,0,0],[0,0,-1 mod 5=4]]\n");

## for delta (tau side)
AdMatColsA_tau := List([g1,g2,g3], gi -> CoordA(gi^deltaHat));;
AdMatA_tau := TransposedMat(AdMatColsA_tau);;
Print("Ad(delta) convention A (x^g): ", AdMatA_tau, "\n");

AdMatColsB_tau := List([g1,g2,g3], gi -> CoordA(gi^(deltaHat^-1)));;
AdMatB_tau := TransposedMat(AdMatColsB_tau);;
Print("Ad(delta) convention B (g x g^-1): ", AdMatB_tau, "\n");

Print("T expected (canon): [[0,0,1],[1,0,0],[0,1,0]]\n");
Print("dTd expected (MakeGn, d=diag(1,1,-1 mod5=4)): via matrix mult\n");
d := [[1,0,0],[0,1,0],[0,0,4]]*Z(5)^0;;
Tcanon := [[0,0,1],[1,0,0],[0,1,0]]*Z(5)^0;;
Print("dTd = ", d*Tcanon*d, "\n");

QUIT;
