## scratchpad/gdyn_t_measure_v2.g
## Full pipeline: build the level-2 tower for all 3 cyclic S3-relabelings of (a,b,c), combine into
## the symmetrized level-2 window Q2sym, then test DYN lift existence for the 8 GT(N1sym) shadows.
## Math source: scratchpad/gdyn_t_measurement_spec_v1.md sha16=a67ede0af140d49a

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_t_measure_v2.g -- full S3-symmetrized level-1/level-2 T tower + DYN lift test\n");
Print("############################################################\n");

A4 := AlternatingGroup(4);;
F := FreeGroup("x","y");;
Fp := F/[];;
xg := Fp.1;;  yg := Fp.2;;

## ================= reusable builder: given (pa,pb) [images of x,y in A4], build everything =======
BuildTower := function(pa, pb)
  local pc, homT, regHom, rho_a, rho_b, rho_z, A4elts, idxOf, rWords, i, idx1,
        zg, r0, u0, orbA, orbB, orbZ, orbOf, orbB_of_1, orbB_of_u0, iotaReps, jmathReps,
        kappaReps, iotaWords, jmathWords, kappaWords, specialJIndex, u, specialIIndex,
        specialJ1Index, allInertia, imI, imJ, imK, allImages, CHI, transX, transY,
        uElt, target_u, h, imgH, target_u2, h2, imgH2, g1ok;
  pc := (pa*pb)^-1;;
  Print("  [BuildTower] pa=",pa," pb=",pb," pc=",pc,"\n");
  homT := GroupHomomorphismByImages(Fp, A4, [xg,yg], [pa,pb]);;
  if homT = fail then Error("homT not well-defined"); fi;
  Print("  [BuildTower] homT built\n");
  regHom := RegularActionHomomorphism(A4);;
  rho_a := Image(regHom, pa);;  rho_b := Image(regHom, pb);;  rho_z := Image(regHom, pc);;
  g1ok := (rho_a*rho_b*rho_z = ());;
  if not g1ok then Error("G1 FAILED for this relabeling"); fi;
  A4elts := Elements(A4);;
  idxOf := function(elt) return Position(A4elts, elt);; end;;
  Print("  [BuildTower] regHom/rho built, A4elts size=",Length(A4elts),"\n");
  rWords := [];;
  for i in [1..12] do rWords[i] := PreImagesRepresentative(homT, A4elts[i]);; od;
  Print("  [BuildTower] transversal words built\n");
  if not ForAll([1..12], i -> Image(homT, rWords[i]) = A4elts[i]) then
    Error("transversal sanity failed");
  fi;
  Print("  [BuildTower] transversal sanity OK\n");
  idx1 := idxOf(());;
  zg := (xg*yg)^-1;;
  r0 := xg*yg*xg^-1;;
  u0 := Image(homT, r0);;
  orbA := Orbits(Group(rho_a), [1..12]);;
  orbB := Orbits(Group(rho_b), [1..12]);;
  orbZ := Orbits(Group(rho_z), [1..12]);;
  orbOf := function(orbList, pt) local o; for o in orbList do if pt in o then return o; fi; od; return fail; end;;
  orbB_of_1 := orbOf(orbB, idx1);;
  orbB_of_u0 := orbOf(orbB, idxOf(u0));;
  if Intersection(orbB_of_1, orbB_of_u0) <> [] then
    Error("G3 PIN CHECK FAILED for this relabeling -- stop and report");
  fi;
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
  imI := List([1..4], function(ii) if ii=specialIIndex then return pa; else return (); fi; end);;
  imJ := List([1..4], function(ii)
    if ii=specialJ1Index then return pb;
    elif ii=specialJIndex then return pc;
    else return (); fi; end);;
  imK := List([1..6], ii -> ());;
  allImages := Concatenation(imI, imJ, imK);;
  Print("  [BuildTower] about to build CHI (14-gen consistency check)...\n");
  CHI := GroupHomomorphismByImages(Group(allInertia), A4, allInertia, allImages);;
  if CHI = fail then Error("CHI not well-defined for this relabeling -- stop and report"); fi;
  Print("  [BuildTower] CHI built OK\n");
  transX := [];;  transY := [];;
  for u in [1..12] do
    uElt := A4elts[u];;
    target_u := idxOf(uElt*pa);;
    h := rWords[u] * xg * rWords[target_u]^-1;;
    imgH := Image(homT, h);;
    if imgH <> () then Error("transition (x) not in H_T"); fi;
    transX[u] := Image(CHI, h);;
    target_u2 := idxOf(uElt*pb);;
    h2 := rWords[u] * yg * rWords[target_u2]^-1;;
    imgH2 := Image(homT, h2);;
    if imgH2 <> () then Error("transition (y) not in H_T"); fi;
    transY[u] := Image(CHI, h2);;
  od;
  return rec(pa:=pa, pb:=pb, pc:=pc, A4elts:=A4elts, idxOf:=idxOf, transX:=transX, transY:=transY);;
end;;

## ================= (a,b,c) fixed to the SAME pair validated in gdyn_t_measure_v1.g ================
## (a,b) = ((2,3,4),(1,2,3)) -- matches spec sec.4's own worked example verbatim, and matches the
## already fully machine-validated single-tower run (G1/G3/CHI well-defined/telescoping all PASS).
aa := (2,3,4);;  bb := (1,2,3);;  cc := (aa*bb)^-1;;
Print("(a,b,c) = (",aa,",",bb,",",cc,")\n");
Print("order(a)=",Order(aa)," order(b)=",Order(bb)," order(c)=",Order(cc),
      " <a,b>=A4: ", Group(aa,bb)=A4, "\n");

t0 := Runtime();;
tower1 := BuildTower(aa, bb);;
tower2 := BuildTower(bb, cc);;
tower3 := BuildTower(cc, aa);;
Print("3 towers built, time_ms=", Runtime()-t0, "\n");

## level-2 permutation (144 pts) for each tower
Make144Perms := function(tw)
  local ptEnc, act2X, act2Y, u, v, p, newU_x, newV_x, newU_y, newV_y;
  ptEnc := function(u,v) return (u-1)*12+v; end;;
  act2X := [];;  act2Y := [];;
  for u in [1..12] do
    for v in [1..12] do
      p := ptEnc(u,v);;
      newU_x := tw.idxOf(tw.A4elts[u]*tw.pa);;
      newV_x := tw.idxOf(tw.A4elts[v]*tw.transX[u]);;
      act2X[p] := ptEnc(newU_x, newV_x);;
      newU_y := tw.idxOf(tw.A4elts[u]*tw.pb);;
      newV_y := tw.idxOf(tw.A4elts[v]*tw.transY[u]);;
      act2Y[p] := ptEnc(newU_y, newV_y);;
    od;
  od;
  return rec(px := PermList(act2X), py := PermList(act2Y));;
end;;

p1 := Make144Perms(tower1);;
p2 := Make144Perms(tower2);;
p3 := Make144Perms(tower3);;
Print("144-pt perms built for all 3 towers\n");

## sanity: tower1 alone should reproduce |Q2|=440301256704 from the single-tower script
Q2single := Group(p1.px, p1.py);;
Print("|Q2| (tower1 alone) = ", Size(Q2single), "  (expect 440301256704, cross-check vs earlier run)\n");

## combine into degree-432 permutation representation (3 blocks of 144)
XcombQ2 := PermList(Concatenation(
  List([1..144], j -> j^p1.px), List([1..144], j -> 144+j^p2.px), List([1..144], j -> 288+j^p3.px)));;
YcombQ2 := PermList(Concatenation(
  List([1..144], j -> j^p1.py), List([1..144], j -> 144+j^p2.py), List([1..144], j -> 288+j^p3.py)));;

t0 := Runtime();;
Q2sym := Group(XcombQ2, YcombQ2);;
sizeQ2sym := Size(Q2sym);;
Print("|Q2sym| = ", sizeQ2sym, "  time_ms=", Runtime()-t0, "\n");

Print("\nD972_GDYN_T_V2_STEP1_DONE\n");
QUIT;
