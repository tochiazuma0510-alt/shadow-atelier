## scratchpad/gdyn_topdown_v1.g
## Top-down FLIP design (spec v1.2 sec.9.4). Math source:
## scratchpad/gdyn_t_measurement_spec_v1_2.md sha16=a410825508373519
## Order of execution per instruction: G16 calibration bundle FIRST (full pass required),
## then G15 VAC precheck, then C1/C2 calibration, then C3 (the real measurement), then C5 (probe only).

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_topdown_v1.g -- top-down FLIP, G16 calibration first\n");
Print("############################################################\n");

## ================= H_T tower base data (a,b)=((2,3,4),(1,2,3)), reused verbatim =================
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
Print("special indices (0-pt, 1-pt, inf-pt) = [", specialIIndex, ",", 4+specialJ1Index, ",", 4+specialJIndex, "]  (expect [1,5,8])\n");

## ================= OLD N_f = N1^sym (order 576), G := F2/N_f, for G16 calibration ================
aR := Image(reghom, aa);;  bR := Image(reghom, bb);;  cR := Image(reghom, cc);;
Xcomb := PermList(Concatenation(List([1..12], j-> j^aR), List([1..12], j-> 12+j^bR), List([1..12], j-> 24+j^cR)));;
Ycomb := PermList(Concatenation(List([1..12], j-> j^bR), List([1..12], j-> 12+j^cR), List([1..12], j-> 24+j^aR)));;
G576 := Group(Xcomb, Ycomb);;
Print("|G576|=", Size(G576), "  IdGroup=", IdGroup(G576), "\n");

piBar := GroupHomomorphismByImages(G576, A4, [Xcomb,Ycomb], [aa,bb]);;
Hbar := Kernel(piBar);;
Print("|Hbar|=", Size(Hbar), "  IdGroup=", IdGroup(Hbar), "\n");
HbarAb := Hbar/DerivedSubgroup(Hbar);;
Print("Hbar^ab = ", AbelianInvariants(HbarAb), "  (expect [3])\n");

## ================= G16: common quotients of G576 and Hbar (order<=48) ============================
Print("\n=== G16 calibration bundle ===\n");
NormalSubgroupsUpTo := function(grp, bound)
  local ns, out, n;
  ns := NormalSubgroups(grp);;
  out := [];;
  for n in ns do
    if Size(grp)/Size(n) > 1 and Size(grp)/Size(n) <= bound then
      Add(out, IdGroup(grp/n));;
    fi;
  od;
  return DuplicateFreeList(out);;
end;;
qG := NormalSubgroupsUpTo(G576, 48);;
qH := NormalSubgroupsUpTo(Hbar, 48);;
Print("nontrivial quotients of G (order<=48): ", qG, "\n");
Print("nontrivial quotients of Hbar          : ", qH, "\n");
commonQ := Intersection(qG, qH);;
Print("COMMON NONTRIVIAL QUOTIENTS = ", commonQ, "  (expect [[3,1],[12,3]])\n");
g16_common_ok := (Set(commonQ) = Set([[3,1],[12,3]]));;
Print("[G16-common] matches : ", g16_common_ok, "\n");

## ================= chi: G576/Hbar mod-3 abelianization character, pulled back to 14 gens ==========
## chi comes from Hbar^ab tensor F3 = F3 (cyclic order 3); need a hom Hbar -> F3 and evaluate on
## the 14 inertia words (reduced into G576 via homToG576, since inertia words ARE in H_T subset Hbar... )
homToG576 := GroupHomomorphismByImages(Fp, G576, [xg,yg], [Xcomb,Ycomb]);;
natHbarAb := NaturalHomomorphismByNormalSubgroup(Hbar, DerivedSubgroup(Hbar));;
## Hbar^ab has AbelianInvariants [3] -- get F3 image directly via natHbarAb (target IS C3 already)
chiVals := [];;
for w in allInertia do
  imgInG := Image(homToG576, w);;
  if not (imgInG in Hbar) then Error("inertia word not in Hbar -- bug"); fi;
  imgAb := Image(natHbarAb, imgInG);;
  ## encode as element of C3 = {0,1,2}; use Log w.r.t. a fixed generator of Image(natHbarAb)
  Add(chiVals, imgAb);;
od;
genC3 := First(Image(natHbarAb), e -> Order(e)=3);;
logC3 := function(e)
  local k;
  if e = Identity(Image(natHbarAb)) then return 0; fi;
  for k in [1,2] do if genC3^k = e then return k; fi; od;
  Error("logC3: element not a power of genC3");;
end;;
chiInts := List(chiVals, logC3);;
Print("chi (14-vector, mod 3) = ", chiInts, "\n");
Print("sum(chi) mod 3 = ", Sum(chiInts) mod 3, "  (expect 0)\n");
suppChi := Filtered([1..14], i -> chiInts[i] <> 0);;
Print("support(chi) = ", suppChi, "  (expect [9..14])\n");

## ================= lambda1, lambda2: nu o psi_T on the 14 inertia generators (mod 3, (x,y)-coords) =
## nu(x)=(1,0), nu(y)=(0,1), nu(z)=nu((xy)^-1)=(-1,-1)=(2,2) mod 3.
## psi_T(iota_special)=x -> (1,0); psi_T(jmath_1)=y -> (0,1); psi_T(jmath_r0)=z -> (2,2); others->(0,0)
lambda1 := List([1..14], i -> 0);;  lambda2 := List([1..14], i -> 0);;
lambda1[specialIIndex] := 1;;         lambda2[specialIIndex] := 0;;
lambda1[4+specialJ1Index] := 0;;      lambda2[4+specialJ1Index] := 1;;
lambda1[4+specialJIndex] := 2;;       lambda2[4+specialJIndex] := 2;;
Print("lambda1 = ", lambda1, "\n");
Print("lambda2 = ", lambda2, "\n");
Print("sum(lambda1) mod 3=", Sum(lambda1) mod 3, "  sum(lambda2) mod 3=", Sum(lambda2) mod 3, "  (expect 0,0)\n");
suppLambda := Filtered([1..14], i -> lambda1[i]<>0 or lambda2[i]<>0);;
Print("support(lambda) = ", suppLambda, "  (expect [1,5,8])\n");

## rank of {lambda1,lambda2} and {lambda1,lambda2,chi} over F3, and chi in span check
matLL := [lambda1, lambda2] * One(GF(3));;
matLLC := [lambda1, lambda2, chiInts] * One(GF(3));;
rankLL := RankMat(matLL);;
rankLLC := RankMat(matLLC);;
Print("rank{lambda1,lambda2} = ", rankLL, "  rank{lambda1,lambda2,chi} = ", rankLLC, "\n");
chiInSpan := (rankLLC = rankLL);;
Print("chi in span{lambda1,lambda2} ? ", chiInSpan, "  (expect false)\n");

g16_ok := g16_common_ok and (Size(Hbar)=48) and (IdGroup(Hbar)=[48,50]) and (AbelianInvariants(HbarAb)=[3])
          and (suppChi = [9,10,11,12,13,14]) and (suppLambda=[1,5,8]) and (not chiInSpan);;
Print("\n[G16 OVERALL] all calibration values match : ", g16_ok, "\n");
if not g16_ok then
  Error("G16 CALIBRATION BUNDLE FAILED -- stop and report per instruction");
fi;

Print("\nD972_GDYN_TOPDOWN_G16_DONE\n");

## ================= C3: N_c = K^(3,3,3), the type-(3,3,3) A4 kernel (index 12) ====================
Print("\n=== C3: build N_c = type-(3,3,3) A4 kernel ===\n");
foundC3 := fail;;
for apc in A4 do
  if Order(apc) <> 3 then continue; fi;
  for bpc in A4 do
    if Order(bpc) <> 3 then continue; fi;
    zpc := (apc*bpc)^-1;;
    if Order(zpc) = 3 and Group(apc,bpc) = A4 then foundC3 := rec(a:=apc,b:=bpc,z:=zpc); break; fi;
  od;
  if foundC3 <> fail then break; fi;
od;
if foundC3 = fail then Error("no type-(3,3,3) pair found"); fi;
apr := foundC3.a;;  bpr := foundC3.b;;  zpr := foundC3.z;;
Print("A4c triple: a'=",apr," b'=",bpr," z'=(a'b')^-1=",zpr,"  (all order 3, type (3,3,3))\n");

homNc := GroupHomomorphismByImages(Fp, A4, [xg,yg], [apr,bpr]);;
if homNc = fail then Error("homNc not well-defined"); fi;
Print("[F2:N_c] = 12 (Nc = ker(homNc))\n");

## ================= psi_T_c3 : H_T -> A4c (14-inertia domain, target A4c) ==========================
imI_c3 := List([1..4], function(ii) if ii=specialIIndex then return apr; else return (); fi; end);;
imJ_c3 := List([1..4], function(ii)
  if ii=specialJ1Index then return bpr;
  elif ii=specialJIndex then return zpr;
  else return (); fi; end);;
imK_c3 := List([1..6], ii -> ());;
allImages_c3 := Concatenation(imI_c3, imJ_c3, imK_c3);;
psiTc3 := GroupHomomorphismByImages(Group(allInertia), A4, allInertia, allImages_c3);;
Print("psi_T_c3 : H_T -> A4c well-defined : ", psiTc3 <> fail, "\n");
if psiTc3 = fail then Error("psi_T_c3 not well-defined -- refusing"); fi;

## beta : F2 -> A4c (=homNc), evaluated on the 14 inertia words (as elements of A4c, for the
## combined kernel construction below)
betaOnInertia := List(allInertia, w -> Image(homNc, w));;

## combined hom Group(allInertia) -> A4c x A4c : w -> (beta(w), psiTc3(w))
A4cSquared := DirectProduct(A4, A4);;
embed1 := Embedding(A4cSquared, 1);;  embed2 := Embedding(A4cSquared, 2);;
combinedImages := List([1..14], i -> Image(embed1, betaOnInertia[i]) * Image(embed2, allImages_c3[i]));;
combinedHom := GroupHomomorphismByImages(Group(allInertia), A4cSquared, allInertia, combinedImages);;
Print("combined (beta,psiTc3) hom well-defined : ", combinedHom <> fail, "\n");
if combinedHom = fail then Error("combined hom not well-defined -- refusing"); fi;
imgCombined := Image(combinedHom);;
Print("|Image(beta,psiTc3)| = ", Size(imgCombined), "  (<=144; H_T/K has this order)\n");

Print("\nD972_GDYN_TOPDOWN_C3_STEP1_DONE\n");

## ================= build degree-1728 action of F2 on cosets of K = N_c cap psi_T^-1(N_c) ==========
## (u,w) points: u in 1..12 (H_T-cosets via pi), w in 1..144 (H_T-internal K-cosets via combinedHom).
## action: g |-> (u*pi(g), w*[combinedHom-image of g|_u]),  g|_u := psi_T(r_u g r_{u pi(g)}^-1).
Print("\n=== building degree-1728 action (F2 on cosets of K) ===\n");
A4cSqElts := Elements(A4cSquared);;
idxOfCS := function(elt) return Position(A4cSqElts, elt);; end;;

## transX/transY: combinedHom-image of (x|_u), (y|_u) for u=1..12 (reuse the g|_u pattern)
transXc := [];;  transYc := [];;
for u in [1..12] do
  uElt := A4elts[u];;
  target_ux := idxOf(uElt*aa);;
  hx := rWords[u] * xg * rWords[target_ux]^-1;;
  if Image(homT, hx) <> () then Error("transition (x) not in H_T"); fi;
  transXc[u] := Image(combinedHom, hx);;
  target_uy := idxOf(uElt*bb);;
  hy := rWords[u] * yg * rWords[target_uy]^-1;;
  if Image(homT, hy) <> () then Error("transition (y) not in H_T"); fi;
  transYc[u] := Image(combinedHom, hy);;
od;
Print("transXc/transYc (in A4xA4, index form) computed for all 12 u\n");

ptEnc1728 := function(u,w) return (u-1)*144+w; end;;
act1728X := [];;  act1728Y := [];;
for u in [1..12] do
  for w in [1..144] do
    p := ptEnc1728(u,w);;
    newU_x := idxOf(A4elts[u]*aa);;
    newW_x := idxOfCS(A4cSqElts[w]*transXc[u]);;
    act1728X[p] := ptEnc1728(newU_x, newW_x);;
    newU_y := idxOf(A4elts[u]*bb);;
    newW_y := idxOfCS(A4cSqElts[w]*transYc[u]);;
    act1728Y[p] := ptEnc1728(newU_y, newW_y);;
  od;
od;
PX1728 := PermList(act1728X);;  PY1728 := PermList(act1728Y);;
Print("PX1728/PY1728 well-defined perms : ", PX1728<>fail, " ", PY1728<>fail, "\n");
Q1728 := Group(PX1728, PY1728);;
Print("|F2/Core(K)| = ", Size(Q1728), "  (<=1728)\n");

## ================= theta automorphism words: theta(x)=y, theta(y)=y^-1x^-1 ; theta^2(x)=y^-1x^-1, theta^2(y)=x
Print("\n=== S3 (C3) symmetrization: combine 3 copies via theta ===\n");
## copy1 (id): (PX1728, PY1728)
## copy2 (ker(rho o theta^-1) = theta(Core(K))): x-image=rho(theta^2(x))=rho(y^-1x^-1), y-image=rho(theta^2(y))=rho(x)
PX2 := PY1728^-1 * PX1728^-1;;   PY2 := PX1728;;
## copy3 (ker(rho o theta^-2) = theta^2(Core(K))): x-image=rho(theta(x))=rho(y), y-image=rho(theta(y))=rho(y^-1x^-1)
PX3 := PY1728;;                   PY3 := PY1728^-1 * PX1728^-1;;

XcombNf := PermList(Concatenation(
  List([1..1728], j -> j^PX1728), List([1..1728], j -> 1728+j^PX2), List([1..1728], j -> 3456+j^PX3)));;
YcombNf := PermList(Concatenation(
  List([1..1728], j -> j^PY1728), List([1..1728], j -> 1728+j^PY2), List([1..1728], j -> 3456+j^PY3)));;
QNf := Group(XcombNf, YcombNf);;
sizeNf := Size(QNf);;
Print("|F2/N_f| = ", sizeNf, "  (spec upper bound 5184; expect exact value <= that)\n");

Print("\nD972_GDYN_TOPDOWN_C3_NF_DONE\n");
QUIT;
