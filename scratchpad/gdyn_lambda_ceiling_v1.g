## scratchpad/gdyn_lambda_ceiling_v1.g
## Task 1 (highest priority): one-sided ceiling test via Lambda_{N_k} stationarity.
## Math source: scratchpad/gdyn_t_measurement_spec_v1_3.md sha16=a5f961292835e5c5 sec.10.6(3)
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_lambda_ceiling_v1.g -- one-sided ceiling test (Lambda_Nk)\n");
Print("############################################################\n");

A4 := AlternatingGroup(4);;
aa := (2,3,4);;  bb := (1,2,3);;  cc := (aa*bb)^-1;;

F := FreeGroup("x","y");;
Fp := F/[];;  xg := Fp.1;;  yg := Fp.2;;
homT := GroupHomomorphismByImages(Fp, A4, [xg,yg], [aa,bb]);;
A4elts := Elements(A4);;
idxOf := function(elt) return Position(A4elts, elt);; end;;
rWords := [];;
for i in [1..12] do rWords[i] := PreImagesRepresentative(homT, A4elts[i]);; od;
idx1 := idxOf(());;
zg := (xg*yg)^-1;;
r0 := xg*yg*xg^-1;;
u0 := Image(homT, r0);;

reghom := RegularActionHomomorphism(A4);;
rho_a := Image(reghom, aa);;  rho_b := Image(reghom, bb);;  rho_z := Image(reghom, cc);;
orbA := Orbits(Group(rho_a), [1..12]);;
orbB := Orbits(Group(rho_b), [1..12]);;
orbZ := Orbits(Group(rho_z), [1..12]);;
orbOf := function(orbList, pt) local o; for o in orbList do if pt in o then return o; fi; od; return fail; end;;
orbB_of_1 := orbOf(orbB, idx1);;
orbB_of_u0 := orbOf(orbB, idxOf(u0));;
if Intersection(orbB_of_1, orbB_of_u0) <> [] then Error("G3 self-check failed"); fi;

iotaReps := List(orbA, o -> o[1]);;
jmathReps := List(orbB, o -> o[1]);;
kappaReps := List(orbZ, o -> o[1]);;
iotaWords := List(iotaReps, u -> rWords[u]*xg^3*rWords[u]^-1);;
jmathWords := [];;  specialJIndex := 0;;
for i in [1..Length(jmathReps)] do
  u := jmathReps[i];;
  if u in orbB_of_u0 then jmathWords[i] := r0*yg^3*r0^-1;; specialJIndex := i;;
  else jmathWords[i] := rWords[u]*yg^3*rWords[u]^-1;; fi;
od;
kappaWords := List(kappaReps, u -> rWords[u]*zg^2*rWords[u]^-1);;
specialIIndex := Position(iotaReps, First(iotaReps, u -> u in orbOf(orbA, idx1)));;
specialJ1Index := Position(jmathReps, First(jmathReps, u -> u in orbB_of_1));;
allInertia := Concatenation(iotaWords, jmathWords, kappaWords);;

imI := List([1..4], function(ii) if ii=specialIIndex then return aa; else return (); fi; end);;
imJ := List([1..4], function(ii)
  if ii=specialJ1Index then return bb;
  elif ii=specialJIndex then return cc;
  else return (); fi; end);;
imK := List([1..6], ii -> ());;
allImages := Concatenation(imI, imJ, imK);;
CHI := GroupHomomorphismByImages(Group(allInertia), A4, allInertia, allImages);;
if CHI = fail then Error("CHI not well-defined"); fi;

## level-2 transition elements + Q2
transX := [];;  transY := [];;
for u in [1..12] do
  uElt := A4elts[u];;
  target_u := idxOf(uElt*aa);;
  h := rWords[u] * xg * rWords[target_u]^-1;;
  if Image(homT, h) <> () then Error("bad transition x"); fi;
  transX[u] := Image(CHI, h);;
  target_u2 := idxOf(uElt*bb);;
  h2 := rWords[u] * yg * rWords[target_u2]^-1;;
  if Image(homT, h2) <> () then Error("bad transition y"); fi;
  transY[u] := Image(CHI, h2);;
od;

ptEnc := function(u,v) return (u-1)*12+v; end;;
act2X := [];;  act2Y := [];;
for u in [1..12] do
  for v in [1..12] do
    p := ptEnc(u,v);;
    newU_x := idxOf(A4elts[u]*aa);;  newV_x := idxOf(A4elts[v]*transX[u]);;
    act2X[p] := ptEnc(newU_x, newV_x);;
    newU_y := idxOf(A4elts[u]*bb);;  newV_y := idxOf(A4elts[v]*transY[u]);;
    act2Y[p] := ptEnc(newU_y, newV_y);;
  od;
od;
permX2 := PermList(act2X);;  permY2 := PermList(act2Y);;
Q2 := Group(permX2, permY2);;
Print("|Q2| = ", Size(Q2), "  (expect 440301256704)\n");
if Size(Q2) <> 440301256704 then Error("Q2 size mismatch -- refusing"); fi;

## ================= Lambda_N1 (known, sanity) =================
Print("\n=== Lambda_N1 (known/sanity) ===\n");
Print("Lambda_N1 = {(m,n): m==n mod 3}  (index 3, from F2^ab -> A4^ab=C3, (m,n)->m-n)\n");

## ================= Lambda_N2 : ker(Z^2 -> Q2^ab) =================
Print("\n=== Lambda_N2 computation ===\n");
t0 := Runtime();;
D2 := DerivedSubgroup(Q2);;
Print("DerivedSubgroup(Q2) computed  time_ms=", Runtime()-t0, "\n");
t0 := Runtime();;
Q2ab := Q2/D2;;
Print("|Q2^ab| = ", Size(Q2ab), "  AbelianInvariants = ", AbelianInvariants(Q2ab), "  time_ms=", Runtime()-t0, "\n");

nat2 := NaturalHomomorphismByNormalSubgroup(Q2, D2);;
xbar2 := Image(nat2, permX2);;  ybar2 := Image(nat2, permY2);;
Print("order(xbar2) = ", Order(xbar2), "  order(ybar2) = ", Order(ybar2), "\n");

## Lambda_N2 = {(m,n) in Z^2 : xbar2^m * ybar2^n = 1}. Since Q2ab may not be simply Z/k x Z/l with
## x,y as generators necessarily independent -- compute via AbelianInvariants + explicit relation.
## Determine the subgroup <xbar2,ybar2> of Q2ab and find the kernel of Z^2 -> <xbar2,ybar2>.
genGrp := Group(xbar2, ybar2);;
Print("<xbar2,ybar2> = Q2ab entirely? ", genGrp = Q2ab, "  |genGrp|=", Size(genGrp), "\n");

## brute-force small relation search: find minimal (m,n) generating the kernel lattice, by scanning
## a modest search range and checking xbar2^m*ybar2^n=identity; since Q2ab is a f.g. abelian group
## realized in GAP as a poss. non-obviously-structured group, use exponents up to the group exponent.
expQ2ab := Exponent(Q2ab);;
Print("Exponent(Q2ab) = ", expQ2ab, "\n");
relations := [];;
for m in [0..expQ2ab-1] do
  for n in [0..expQ2ab-1] do
    if (m=0 and n=0) then continue; fi;
    if xbar2^m * ybar2^n = Identity(Q2ab) then
      Add(relations, [m,n]);;
    fi;
  od;
od;
Print("relations (m,n) in [0,", expQ2ab-1, "]^2 with x^m y^n = 1 in Q2ab (excluding (0,0)): ", Length(relations), " found\n");
if Length(relations) <= 20 then Print("  list: ", relations, "\n"); fi;

## check specifically whether Lambda_N1's generators are satisfied: is (1,-1) [i.e. m=1,n=expQ2ab-1] a relation?
mEq3 := (xbar2^1 * ybar2^(expQ2ab-1) = Identity(Q2ab));;
Print("\nis (1,-1) [i.e. m==n condition, same as Lambda_N1's generator] in Lambda_N2 ? ", mEq3, "\n");
## also check (3,0) and (0,3) [Lambda_N1 is generated by (1,1) and (3,0) OR equivalently {m-n=0 mod3}]
m1n1 := (xbar2^1*ybar2^1 = Identity(Q2ab));;
Print("is (1,1) in Lambda_N2 ? ", m1n1, "  (Lambda_N1 requires (1,1) since 1==1 mod3... wait check def)\n");

Print("\nD972_GDYN_LAMBDA_CEILING_V1_DONE\n");
QUIT;
