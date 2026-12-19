## scratchpad/gdyn_t_measure_v1.g
## T measurement per math source scratchpad/gdyn_t_measurement_spec_v1.md
## sha16 = a67ede0af140d49a
## Convention pin (sec.3.1): RIGHT cosets H_T r_u; g|_u := psi_T(r_u * g * r_{u*pi(g)}^-1).
## For g in N_1=H_T (pi(g)=1): g|_u = psi_T(r_u * g * r_u^-1).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_t_measure_v1.g -- T level-1/level-2 measurement (spec v1)\n");
Print("############################################################\n");

## ================= setup: A4, (a,b), F2/free presentation ========================================
A4 := AlternatingGroup(4);;
aa := (2,3,4);;  bb := (1,2,3);;
Print("a=",aa,"  b=",bb,"  ab=",aa*bb," (expect (1,2)(3,4), order 2)\n");
Print("order(a)=",Order(aa)," order(b)=",Order(bb)," order(ab)=",Order(aa*bb),"\n");
cc := (aa*bb)^-1;;
Print("c=(ab)^-1=",cc,"\n");

F := FreeGroup("x","y");;
Fp := F/[];;   ## trivial fp-presentation of F2 (needed for Kernel/PreImagesRepresentative tooling)
xg := Fp.1;;  yg := Fp.2;;

homT := GroupHomomorphismByImages(Fp, A4, [xg,yg], [aa,bb]);;
if homT = fail then Error("homT not well-defined -- refusing"); fi;
HT := Kernel(homT);;
Print("Image(homT)=A4 (size ",Size(Image(homT)),")\n");

## ================= G1: rho_a, rho_b, rho_z orbit structure (regular action of A4 on itself) ======
regHom := RegularActionHomomorphism(A4);;
rho_a := Image(regHom, aa);;  rho_b := Image(regHom, bb);;  rho_z := Image(regHom, cc);;
Print("\n=== G1 ===\n");
Print("rho_a cycle type: ", CycleStructurePerm(rho_a), "  (expect 4 x 3-cycles)\n");
Print("rho_b cycle type: ", CycleStructurePerm(rho_b), "  (expect 4 x 3-cycles)\n");
Print("rho_z cycle type: ", CycleStructurePerm(rho_z), "  (expect 6 x 2-cycles)\n");
g1ok := (rho_a*rho_b*rho_z = ());;
Print("rho_a*rho_b*rho_z = identity : ", g1ok, "\n");
if not g1ok then Error("G1 FAILED -- refusing to proceed"); fi;

## ================= transversal r_u: for each g in A4, an explicit Fp-word with homT(r_u)=g =======
## regHom maps A4 -> Sym(12) acting on points 1..12 = elements of A4 in GAP's own internal order.
## We need, for EACH POINT u (1..12), the actual A4-ELEMENT it represents, and a WORD r_u in x,y
## with homT(r_u) = that element. Use PreImagesRepresentative on homT directly (works since homT
## is defined on the free presentation Fp, giving genuine reduced words).
A4elts := Elements(A4);;   ## points of the regular action correspond to Elements(A4) in this order
Print("\n|A4elts|=", Length(A4elts), "\n");
rWords := [];;
for i in [1..12] do
  rWords[i] := PreImagesRepresentative(homT, A4elts[i]);;
od;
## sanity: homT(r_u) = A4elts[u] for all u, and r_u for u=identity should reduce to trivial word
idxOfIdentity := Position(A4elts, ());;
Print("identity is at A4elts index ", idxOfIdentity, "\n");
r1 := rWords[idxOfIdentity];;
Print("r_(identity) = ", r1, "  (word length check, not necessarily literally empty)\n");
sanityTrans := ForAll([1..12], i -> Image(homT, rWords[i]) = A4elts[i]);;
Print("[transversal sanity] Image(homT,r_u)=A4elts[u] for all u : ", sanityTrans, "\n");
if not sanityTrans then Error("transversal construction failed -- refusing"); fi;

Print("\nD972_GDYN_T_STEP1_DONE\n");

## ================= build the 14 inertia elements + G3 pin check ===================================
zg := (xg*yg)^-1;;
r0 := xg*yg*xg^-1;;
u0 := Image(homT, r0);;
Print("\n=== G3 pin check ===\n");
Print("u0 = homT(r0) = homT(x*y*x^-1) = ", u0, "\n");

## orbits of rho_a, rho_b, rho_z on points 1..12 (points = A4elts in GAP's internal order)
orbA := Orbits(Group(rho_a), [1..12]);;
orbB := Orbits(Group(rho_b), [1..12]);;
orbZ := Orbits(Group(rho_z), [1..12]);;
Print("num orbits: a=",Length(orbA)," b=",Length(orbB)," z=",Length(orbZ),
      "  (expect 4,4,6)\n");

idxOf := function(elt) return Position(A4elts, elt);; end;;
idx1 := idxOf(());;
idxU0 := idxOf(u0);;
Print("point-index of identity=",idx1,"  point-index of u0=",idxU0,"\n");

orbOf := function(orbList, pt)
  local o;
  for o in orbList do if pt in o then return o; fi; od;
  return fail;;
end;;

orbB_of_1 := orbOf(orbB, idx1);;
orbB_of_u0 := orbOf(orbB, idxU0);;
Print("rho_b-orbit of identity: ", orbB_of_1, "\n");
Print("rho_b-orbit of u0: ", orbB_of_u0, "\n");
g3_disjoint := Intersection(orbB_of_1, orbB_of_u0) = [];;
Print("[G3] rho_b-orbit(1) and rho_b-orbit(u0) are DISJOINT (u0 is a genuinely different y-orbit) : ",
      g3_disjoint, "\n");

## pin claim: Stab(u0) under rho_b = <a> -- i.e. the point u0, as an A4 elt, satisfies:
## the orbit-of-u0 under right-mult-by-b, when translated back to "which element stabilizes it
## under the FULL group action appropriately" -- per spec's abstract formulation:
## Stab(t=infty) = Stab(t=0) = <sigma> geometrically; the GAP-checkable form (spec sec.1.3(ii)):
## "orbit of sheet r0 under rho_b (= point t=inf)" is DISJOINT from "orbit of sheet 1 under rho_b
## (= point t=1)" -- exactly g3_disjoint above. This IS the spec's own G3 self-check (sec.6 table).
if not g3_disjoint then
  Error("G3 PIN CHECK FAILED -- refusing to proceed, stop and report per instruction");
fi;

## the 14 inertia elements (as explicit Fp words)
iotaReps := List(orbA, o -> o[1]);;   ## one representative point per a-orbit
jmathReps := List(orbB, o -> o[1]);;  ## one representative point per b-orbit
kappaReps := List(orbZ, o -> o[1]);;  ## one representative point per z-orbit

iotaWords := List(iotaReps, u -> rWords[u]*xg^3*rWords[u]^-1);;
## for jmath: use rWords[u] for the GENERIC orbits, but for the orbit containing u0, use r0
## itself (per spec sec.1.4/2, the special generator is r0*y^3*r0^-1 literally, not r_{u0}*y^3*r_{u0}^-1)
jmathWords := [];;
specialJIndex := 0;;
for i in [1..Length(jmathReps)] do
  u := jmathReps[i];;
  if u in orbB_of_u0 then
    jmathWords[i] := r0*yg^3*r0^-1;;
    specialJIndex := i;;
  else
    jmathWords[i] := rWords[u]*yg^3*rWords[u]^-1;;
  fi;
od;
Print("specialJIndex (orbit containing u0) = ", specialJIndex, "\n");
kappaWords := List(kappaReps, u -> rWords[u]*zg^2*rWords[u]^-1);;

Print("num inertia words: iota=",Length(iotaWords)," jmath=",Length(jmathWords),
      " kappa=",Length(kappaWords), " total=",
      Length(iotaWords)+Length(jmathWords)+Length(kappaWords), " (expect 14)\n");

## identify which iota is the "special" one (orbit containing identity point idx1)
specialIIndex := Position(iotaReps, First(iotaReps, u -> u in orbOf(orbA, idx1)));;
Print("specialIIndex (orbit containing identity) = ", specialIIndex, "\n");
specialJ1Index := Position(jmathReps, First(jmathReps, u -> u in orbB_of_1));;
Print("specialJ1Index (orbit containing identity, plain y^3) = ", specialJ1Index, "\n");

Print("\nD972_GDYN_T_STEP2_DONE\n");

## ================= build CHI := pi o psi_T : H_T -> A4 directly (sufficient for level-2 action) ===
## Rationale (documented in cert): for level-2 tower construction we only ever need pi(g|_u) for
## g in {x,y}, and g|_u = psi_T(r_u g r_{u pi(g)}^-1) with the argument always landing in H_T
## (domain of psi_T), so pi(g|_u) = CHI(argument) where CHI := pi o psi_T. Building CHI directly
## (target A4, not full F2) is sufficient and avoids constructing psi_T's F2-valued output.
allInertia := Concatenation(iotaWords, jmathWords, kappaWords);;
imI := List([1..4], function(i) if i=specialIIndex then return aa; else return (); fi; end);;
imJ := List([1..4], function(i)
  if i=specialJ1Index then return bb;
  elif i=specialJIndex then return cc;
  else return ();
  fi; end);;
imK := List([1..6], i -> ());;
allImages := Concatenation(imI, imJ, imK);;

Print("\n=== building CHI : H_T -> A4 ===\n");
Print("target images (14): ", allImages, "\n");
CHI := GroupHomomorphismByImages(Group(allInertia), A4, allInertia, allImages);;
chiOk := (CHI <> fail);;
Print("[well-defined] CHI well-defined (14-generator consistency, proxy for G2) : ", chiOk, "\n");
if not chiOk then
  Error("CHI construction FAILED -- the 14-generator assignment is inconsistent -- stop and report");
fi;

## sanity: Group(allInertia) should equal H_T -- check via a finite proxy: both should have the
## same IMAGE in G1 = F2/N1^sym (built independently in the earlier stage-2 script); cheap check
## here: verify Size(Group(allInertia)) matches expectations is not directly meaningful (infinite
## group), so instead verify each of the 14 words is actually in H_T (pi=1) as a basic sanity gate.
allInH := ForAll(allInertia, w -> Image(homT, w) = ());;
Print("[sanity] all 14 inertia words map to identity under homT (i.e. lie in H_T) : ", allInH, "\n");
if not allInH then Error("inertia words not in H_T -- refusing"); fi;

Print("\nD972_GDYN_T_STEP3_DONE\n");

## ================= level-2 action: need CHI(g|_u) for g in {x,y}, u in 1..12 (24 elements) =======
Print("\n=== level-2 transition elements ===\n");
xImgOfG := function(gword) return Image(homT, gword); end;;

transX := [];;  transY := [];;
for u in [1..12] do
  uElt := A4elts[u];;
  ## g=x: h = r_u * x * r_{u*a}^-1
  target_u := idxOf(uElt*aa);;
  h := rWords[u] * xg * rWords[target_u]^-1;;
  imgH := Image(homT, h);;
  if imgH <> () then Error("transition element (x, u=",u,") not in H_T -- bug"); fi;
  ## try CHI
  transX[u] := Image(CHI, h);;
  ## g=y
  target_u2 := idxOf(uElt*bb);;
  h2 := rWords[u] * yg * rWords[target_u2]^-1;;
  imgH2 := Image(homT, h2);;
  if imgH2 <> () then Error("transition element (y, u=",u,") not in H_T -- bug"); fi;
  transY[u] := Image(CHI, h2);;
od;
Print("transX (pi(g|_u) for g=x, u=1..12) = ", transX, "\n");
Print("transY (pi(g|_u) for g=y, u=1..12) = ", transY, "\n");
nontrivX := Filtered([1..12], u -> transX[u] <> ());;
nontrivY := Filtered([1..12], u -> transY[u] <> ());;
Print("nontrivial transX at u=", nontrivX, "  values=", List(nontrivX,u->transX[u]), "\n");
Print("nontrivial transY at u=", nontrivY, "  values=", List(nontrivY,u->transY[u]), "\n");

## ================= telescoping consistency sanity check (orbit of u0 under rho_b) ================
## Walk the orbit [10,11,12] (or whatever GAP found) via right-mult by b starting at point idxU0,
## and verify the COMPOSED transY values telescope to r_{idxU0} y^3 r_{idxU0}^-1 whose CHI-image
## should be CONJUGATE (same order, 2) to c -- confirms internal consistency of the r0-based
## special generator vs. the r_u-based single-step transitions used for the level-2 action.
Print("\n=== telescoping sanity check (special y-orbit) ===\n");
walkPts := [idxU0];;
cur := A4elts[idxU0];;
for i in [1,2] do
  cur := cur*bb;;
  Add(walkPts, idxOf(cur));;
od;
Print("walk order under right-mult-by-b starting at idxU0: ", walkPts, "\n");
prodVal := transY[walkPts[1]] * transY[walkPts[2]] * transY[walkPts[3]];;
Print("telescoped product CHI-value = ", prodVal, "  order=", Order(prodVal),
      "  (compare c=", cc, " order ", Order(cc), ")\n");
telescopeOk := (Order(prodVal) = Order(cc));;
Print("[sanity] telescoped order matches c's order : ", telescopeOk, "\n");

## ================= build level-2 permutation action on A4 x A4 (144 points) =======================
Print("\n=== level-2 action, 144 points ===\n");
## point encoding: (u,v) -> (u-1)*12 + v,  u,v in 1..12
ptEnc := function(u,v) return (u-1)*12+v; end;;
act2X := [];;  act2Y := [];;
for u in [1..12] do
  for v in [1..12] do
    p := ptEnc(u,v);;
    ## per act2 formula: (u,v) |-> (u*pi(g), v*pi(g|_u))
    newU_x := idxOf(A4elts[u]*aa);;
    newV_x := idxOf(A4elts[v]*transX[u]);;
    act2X[p] := ptEnc(newU_x, newV_x);;
    newU_y := idxOf(A4elts[u]*bb);;
    newV_y := idxOf(A4elts[v]*transY[u]);;
    act2Y[p] := ptEnc(newU_y, newV_y);;
  od;
od;
permX2 := PermList(act2X);;  permY2 := PermList(act2Y);;
Print("act2(x) well-defined perm : ", permX2 <> fail, "\n");
Print("act2(y) well-defined perm : ", permY2 <> fail, "\n");
Q2 := Group(permX2, permY2);;
sizeQ2 := Size(Q2);;
Print("|Q2| = |F2/N2| = ", sizeQ2, "  (spec: currently UNMEASURED quantity, crude bound <= 12^13)\n");

Print("\nD972_GDYN_T_STEP5_DONE\n");
QUIT;
