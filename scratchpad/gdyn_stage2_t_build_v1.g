## scratchpad/gdyn_stage2_t_build_v1.g
## Stage 2 build step 1: construct A4 triple (a,b,c), H_T=ker(F2->A4), the 3-fold S3-orbit
## symmetrization N1^sym = ker(F2 -> A4 x A4 x A4 via cyclic rotation), and G1:=F2/N1^sym.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

A4 := AlternatingGroup(4);;
Print("|A4|=", Size(A4), "\n");

## find (a,b) order-3 pair generating A4 with c:=(a*b)^-1 order 2
found := fail;;
for aa in A4 do
  if Order(aa) <> 3 then continue; fi;
  for bb in A4 do
    if Order(bb) <> 3 then continue; fi;
    cc := (aa*bb)^-1;;
    if Order(cc) = 2 and Group(aa,bb) = A4 then
      found := rec(a:=aa,b:=bb,c:=cc);;
      break;;
    fi;
  od;
  if found <> fail then break; fi;
od;
if found = fail then Error("no valid (a,b,c) triple found"); fi;
a := found.a;;  b := found.b;;  c := found.c;;
Print("a=",a," (order ",Order(a),")\n");
Print("b=",b," (order ",Order(b),")\n");
Print("c=(ab)^-1=",c," (order ",Order(c),")\n");
Print("a*b*c = ", a*b*c, " (expect identity)\n");

## Realize A4 in its REGULAR representation (degree 12) so cosets of H_T = ker(hom) correspond
## exactly to points 1..12, with the identity point = coset of H_T itself (basepoint).
reghom := RegularActionHomomorphism(A4);;
regA4 := Image(reghom);;
aR := Image(reghom, a);;  bR := Image(reghom, b);;  cR := Image(reghom, c);;
Print("|regA4|=", Size(regA4), "  degree=", LargestMovedPoint(regA4), "\n");
Print("aR=",aR,"\n bR=",bR,"\n cR=",cR,"\n");

## combined degree-36 perm rep for the 3-fold S3-orbit symmetrization:
## Xcomb acts as aR on block1(pts1-12), bR on block2(pts13-24), cR on block3(pts25-36)
##   [ hom1:(x,y)->(a,b); hom2:(x,y)->(b,c); hom3:(x,y)->(c,a) ]
Xcomb := PermList(Concatenation(List([1..12], j-> j^aR), List([1..12], j-> 12+j^bR), List([1..12], j-> 24+j^cR)));;
Ycomb := PermList(Concatenation(List([1..12], j-> j^bR), List([1..12], j-> 12+j^cR), List([1..12], j-> 24+j^aR)));;
G1 := Group(Xcomb, Ycomb);;
Print("|G1| = |F2/N1^sym| = ", Size(G1), "  (crude bound <= 1728)\n");

Print("D972_GDYN_STAGE2_T_BUILD_V1_DONE\n");
QUIT;
