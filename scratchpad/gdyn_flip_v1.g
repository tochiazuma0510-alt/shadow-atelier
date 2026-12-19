## scratchpad/gdyn_flip_v1.g
## FLIP design (spec v1.1 sec.8.6/8.7) -- reversed two-window DYN test, all inside G:=F2/N1sym (576).
## Math source: scratchpad/gdyn_t_measurement_spec_v1_1.md sha16=fcf8d9a1ab183a81
## PRIORITY per instruction: G8 must be computed and reported FIRST, independently, before anything else.

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_flip_v1.g -- FLIP design, G8 first\n");
Print("############################################################\n");

## ================= rebuild N_f = N1^sym window, G := F2/N_f (order 576) ===========================
A4 := AlternatingGroup(4);;
aa := (2,3,4);;  bb := (1,2,3);;  cc := (aa*bb)^-1;;
Print("a=",aa," b=",bb," c=",cc,"\n");

reghom := RegularActionHomomorphism(A4);;
aR := Image(reghom, aa);;  bR := Image(reghom, bb);;  cR := Image(reghom, cc);;

Xcomb := PermList(Concatenation(List([1..12], j-> j^aR), List([1..12], j-> 12+j^bR), List([1..12], j-> 24+j^cR)));;
Ycomb := PermList(Concatenation(List([1..12], j-> j^bR), List([1..12], j-> 12+j^cR), List([1..12], j-> 24+j^aR)));;
G := Group(Xcomb, Ycomb);;
Print("|G|=|F2/N1sym| = ", Size(G), "  (expect 576)\n");
if Size(G) <> 576 then Error("G size mismatch -- refusing"); fi;
idG := IdGroup(G);;
Print("IdGroup(G) = ", idG, "  (expect [576,8664])\n");
Gab := G/DerivedSubgroup(G);;
Print("AbelianInvariants(G) = ", AbelianInvariants(Gab), "  (expect [3,3])\n");
if idG <> [576,8664] then Error("IdGroup mismatch -- refusing to proceed"); fi;

## ================= F2 free presentation, homToG ===================================================
F := FreeGroup("x","y");;
Fp := F/[];;  xg := Fp.1;;  yg := Fp.2;;
homToG := GroupHomomorphismByImages(Fp, G, [xg,yg], [Xcomb,Ycomb]);;
if homToG = fail then Error("homToG not well-defined"); fi;

## ================= H_T tower data (for psibar_T : H_T -> G) =======================================
homT := GroupHomomorphismByImages(Fp, A4, [xg,yg], [aa,bb]);;
A4elts := Elements(A4);;
idxOf := function(elt) return Position(A4elts, elt);; end;;
rWords := [];;
for i in [1..12] do rWords[i] := PreImagesRepresentative(homT, A4elts[i]);; od;

idx1 := idxOf(());;
zg := (xg*yg)^-1;;
r0 := xg*yg*xg^-1;;
u0 := Image(homT, r0);;

rho_a := Image(reghom, aa);;  rho_b := Image(reghom, bb);;  rho_z := Image(reghom, cc);;
orbA := Orbits(Group(rho_a), [1..12]);;
orbB := Orbits(Group(rho_b), [1..12]);;
orbZ := Orbits(Group(rho_z), [1..12]);;
orbOf := function(orbList, pt) local o; for o in orbList do if pt in o then return o; fi; od; return fail; end;;
orbB_of_1 := orbOf(orbB, idx1);;
orbB_of_u0 := orbOf(orbB, idxOf(u0));;
if Intersection(orbB_of_1, orbB_of_u0) <> [] then Error("G3 self-check failed"); fi;
Print("[G3] disjoint orbits check: PASS\n");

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

## ================= psibar_T : H_T -> G  (target G this time, not A4) ==============================
Zcomb := (Xcomb*Ycomb)^-1;;
imI_G := List([1..4], function(ii) if ii=specialIIndex then return Xcomb; else return Identity(G); fi; end);;
imJ_G := List([1..4], function(ii)
  if ii=specialJ1Index then return Ycomb;
  elif ii=specialJIndex then return Zcomb;
  else return Identity(G); fi; end);;
imK_G := List([1..6], ii -> Identity(G));;
allImages_G := Concatenation(imI_G, imJ_G, imK_G);;
psibarT := GroupHomomorphismByImages(Group(allInertia), G, allInertia, allImages_G);;
Print("[psibar_T well-defined into G] : ", psibarT <> fail, "\n");
if psibarT = fail then Error("psibar_T not well-defined -- refusing"); fi;

## ================= Hbar := H_T / N_f  (subgroup of G, order 48) ===================================
piBar := GroupHomomorphismByImages(G, A4, [Xcomb,Ycomb], [aa,bb]);;
Print("piBar (G->A4) well-defined : ", piBar <> fail, "\n");
Hbar := Kernel(piBar);;
Print("|Hbar| = |H_T/N_f| = ", Size(Hbar), "  (expect 48)\n");
if Size(Hbar) <> 48 then Error("|Hbar| mismatch -- refusing"); fi;

Print("\nD972_GDYN_FLIP_STEP1_DONE (window + psibar_T + Hbar all built)\n");

## ================= S1: 577 Schreier generators of N_f (BFS over G tracking F2-words) ==============
Print("\n=== S1: Schreier generators of N_f ===\n");
t0 := Runtime();;
wordOf := NewDictionary(Identity(G), true);;
AddDictionary(wordOf, Identity(G), Identity(Fp));;
queue := [Identity(G)];;  qi := 1;;
while qi <= Length(queue) do
  cur := queue[qi];;  qi := qi+1;;
  curWord := LookupDictionary(wordOf, cur);;
  for step in [ rec(im:=Xcomb, letter:=xg), rec(im:=Ycomb, letter:=yg) ] do
    nv := cur * step.im;;
    if LookupDictionary(wordOf, nv) = fail then
      AddDictionary(wordOf, nv, curWord * step.letter);;
      Add(queue, nv);;
    fi;
  od;
od;
Print("BFS covered ", Length(queue), " elements of G (expect 576)  time_ms=", Runtime()-t0, "\n");
if Length(queue) <> 576 then Error("BFS did not cover all of G -- refusing"); fi;

## Schreier generators: for g in G, letter in {x,y}: gen = wordOf[g]*letter*wordOf[g*image(letter)]^-1
t0 := Runtime();;
schreierGens := [];;
for g in queue do
  wg := LookupDictionary(wordOf, g);;
  for step in [ rec(im:=Xcomb, letter:=xg), rec(im:=Ycomb, letter:=yg) ] do
    gTarget := g * step.im;;
    wTarget := LookupDictionary(wordOf, gTarget);;
    cand := wg * step.letter * wTarget^-1;;
    if cand <> Identity(Fp) then
      Add(schreierGens, cand);;
    fi;
  od;
od;
Print("raw nontrivial Schreier generators: ", Length(schreierGens), "  (expect 577)  time_ms=", Runtime()-t0, "\n");
if Length(schreierGens) <> 577 then Error("Schreier generator count mismatch -- refusing"); fi;

## sanity: all should map to Identity(G) under homToG (i.e. lie in N_f)
allInNf := ForAll(schreierGens, w -> Image(homToG, w) = Identity(G));;
Print("[sanity] all 577 generators map to identity in G (lie in N_f) : ", allInNf, "\n");
if not allInNf then Error("Schreier generators not in N_f -- refusing"); fi;

Print("\nD972_GDYN_FLIP_S1_DONE\n");

## ================= S2: S := image of N_f's Schreier generators under psibar_T =====================
Print("\n=== S2: S = psibar_T(N_f generators) ===\n");
t0 := Runtime();;
sImages := List(schreierGens, w -> Image(psibarT, w));;
Print("all 577 images computed  time_ms=", Runtime()-t0, "\n");
SGrp := Group(sImages);;
Print("|S| = ", Size(SGrp), "\n");

## ================= build theta, omega automorphisms of G ==========================================
Print("\n=== theta, omega automorphisms of G ===\n");
## theta: x->y, y->y^-1*x^-1 (matches spec sec.3.3/sec.4: th := (x,y)->(y, y^-1 x^-1))
thetaHom := GroupHomomorphismByImages(G, G, [Xcomb,Ycomb], [Ycomb, Ycomb^-1*Xcomb^-1]);;
Print("theta well-defined : ", thetaHom <> fail, "\n");
Print("theta bijective (automorphism) : ", (thetaHom<>fail) and (Size(Kernel(thetaHom))=1), "\n");
omegaHom := GroupHomomorphismByImages(G, G, [Xcomb,Ycomb], [Ycomb, Xcomb]);;
Print("omega well-defined : ", omegaHom <> fail, "\n");
Print("omega bijective (automorphism) : ", (omegaHom<>fail) and (Size(Kernel(omegaHom))=1), "\n");
if thetaHom=fail or omegaHom=fail or Size(Kernel(thetaHom))<>1 or Size(Kernel(omegaHom))<>1 then
  Error("theta/omega not valid automorphisms -- refusing");
fi;

## ================= S3: Nbar_c = normal closure in G of S3-orbit of S ==============================
Print("\n=== S3: Nbar_c construction ===\n");
theta2Hom := thetaHom*thetaHom;;   ## GAP convention: apply thetaHom first, then thetaHom again
thetaOmegaHom := thetaHom*omegaHom;;
theta2OmegaHom := theta2Hom*omegaHom;;

sImThetaS  := List(sImages, s -> Image(thetaHom, s));;
sImTheta2S := List(sImages, s -> Image(theta2Hom, s));;
sImOmegaS  := List(sImages, s -> Image(omegaHom, s));;
sImThOmS   := List(sImages, s -> Image(thetaOmegaHom, s));;
sImTh2OmS  := List(sImages, s -> Image(theta2OmegaHom, s));;

allGens := Concatenation(sImages, sImThetaS, sImTheta2S, sImOmegaS, sImThOmS, sImTh2OmS);;
t0 := Runtime();;
NbarC := NormalClosure(G, Group(allGens));;
Print("|Nbar_c| = ", Size(NbarC), "  time_ms=", Runtime()-t0, "\n");

## ================= G8: Nbar_c <> G (MUST run first per instruction; reported explicitly) ==========
Print("\n=== G8 (INDEPENDENT REPRODUCTION) ===\n");
g8pass := (Size(NbarC) <> Size(G));;
Print("|G|=", Size(G), "   |S| (before S3-union/closure)=", Size(SGrp), "   |Nbar_c|=", Size(NbarC), "\n");
Print("[G8] Nbar_c != G : ", g8pass, "\n");
if g8pass then
  Print("\nD972_GDYN_FLIP_G8_PASS\n");
else
  Print("\n*** G8 FAILS: Nbar_c = G -- the (GT(N_f), psi_T) pair is VOID for this N_f. ***\n");
  Print("*** STOPPING per instruction: do not proceed to measurement; report immediately. ***\n");
  Print("D972_GDYN_FLIP_G8_FAIL\n");
fi;
QUIT;
