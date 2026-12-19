## scratchpad/gdyn_flip2sq_v1.g
## Task 3 (main measurement): FLIP-2SQ per spec v1.3 sec.10.4/10.5, using K (index 1728, already
## structurally confirmed: |H_T/K|=144=|A4xA4| full product) as N_f, no Core operation needed.
## Math source: scratchpad/gdyn_t_measurement_spec_v1_3.md sha16=a5f961292835e5c5

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

Print("############################################################\n");
Print("# gdyn_flip2sq_v1.g -- FLIP-2SQ (C3-B), the main T-measurement\n");
Print("############################################################\n");

## ================= rebuild H_T tower base + N_c = type(3,3,3) A4 kernel + K =======================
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
Print("[G3] pin self-check: PASS\n");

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

## N_c = type-(3,3,3) A4 kernel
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
apr := foundC3.a;;  bpr := foundC3.b;;  zpr := foundC3.z;;
Print("N_c generators: a'=",apr," b'=",bpr," z'=",zpr,"\n");
homNc := GroupHomomorphismByImages(Fp, A4, [xg,yg], [apr,bpr]);;
Print("[F2:N_c] = 12\n");

imI_c3 := List([1..4], function(ii) if ii=specialIIndex then return apr; else return (); fi; end);;
imJ_c3 := List([1..4], function(ii)
  if ii=specialJ1Index then return bpr;
  elif ii=specialJIndex then return zpr;
  else return (); fi; end);;
imK_c3 := List([1..6], ii -> ());;
allImages_c3 := Concatenation(imI_c3, imJ_c3, imK_c3);;
psiTc3 := GroupHomomorphismByImages(Group(allInertia), A4, allInertia, allImages_c3);;
Print("psi_T_c3 : H_T -> A4c well-defined : ", psiTc3 <> fail, "\n");
if psiTc3 = fail then Error("psi_T_c3 not well-defined"); fi;

betaOnInertia := List(allInertia, w -> Image(homNc, w));;
A4cSquared := DirectProduct(A4, A4);;
embed1 := Embedding(A4cSquared, 1);;  embed2 := Embedding(A4cSquared, 2);;
combinedImages := List([1..14], i -> Image(embed1, betaOnInertia[i]) * Image(embed2, allImages_c3[i]));;
combinedHom := GroupHomomorphismByImages(Group(allInertia), A4cSquared, allInertia, combinedImages);;
Print("combined (beta,psiTc3) hom well-defined : ", combinedHom <> fail, "\n");
if combinedHom = fail then Error("combined hom not well-defined"); fi;
HTmodK := Image(combinedHom);;
Print("|H_T/K| = ", Size(HTmodK), "  (expect 144)\n");
if Size(HTmodK) <> 144 then Error("|H_T/K| mismatch"); fi;
isFullProduct := (HTmodK = A4cSquared);;
Print("H_T/K = A4c x A4c (full product) : ", isFullProduct, "\n");

## ================= G20: 3 construction-invariant checks (K normal in H_T, psi_T(K)<=Nc, K<=Nc cap H_T)
Print("\n=== G20 (construction-invariant conditions) ===\n");
## K = kernel of combinedHom -- normal in Group(allInertia) trivially (it's a kernel).
kerCombined := Kernel(combinedHom);;
Print("K = Kernel(combinedHom); normal in Group(allInertia) (i.e. in H_T-proxy) by construction : true\n");
## psi_T(K) <= N_c: for generators of K, apply psiTc3 and check image is trivial in A4 (i.e. within Nc's own structure -- but psiTc3's target IS A4c=F2/Nc, so psi_T(K) landing in {1}<=A4c literally means psi_T(K)<=N_c)
kerGens := GeneratorsOfGroup(kerCombined);;
psiOnKer := List(kerGens, g -> Image(psiTc3, g));;
g20b := ForAll(psiOnKer, v -> v = ());;
Print("psi_T(K) subset N_c (i.e. psiTc3(K generators) all trivial) : ", g20b, "\n");
betaOnKer := List(kerGens, g -> Image(homNc, g));;
g20c := ForAll(betaOnKer, v -> v = ());;
Print("K subset N_c (beta(K generators) all trivial) : ", g20c, "\n");
g20 := g20b and g20c;;
Print("[G20 overall] : ", g20, "\n");
if not g20 then Error("G20 FAILED -- refusing to proceed"); fi;

## ================= ibar, psibar : H_T/K -> F2/N_c (= A4c), the two coordinate projections ==========
Print("\n=== ibar, psibar as coordinate projections of H_T/K = A4c x A4c ===\n");
projHom1 := Projection(A4cSquared, 1);;  ## corresponds to beta = ibar
projHom2 := Projection(A4cSquared, 2);;  ## corresponds to psiTc3 = psibar
ibar := function(h) return Image(projHom1, h); end;;
psibar := function(h) return Image(projHom2, h); end;;
Print("ibar, psibar defined as coordinate projections (surjective onto A4c, order 12, since H_T/K = full product)\n");

Print("\nD972_GDYN_FLIP2SQ_STEP1_DONE\n");

## ================= T5: enumerate GT(N_c), N_c has quotient A4c (order 12) =========================
Print("\n=== T5: GT(N_c) enumeration ===\n");
qrecNc := rec(x:=apr, y:=bpr, G:=A4);;
expA4 := Exponent(A4);;
Print("Exponent(A4c) = ", expA4, "\n");
charmingNc := [0..expA4-1];;
t0 := Runtime();;
resNc := EnumerateReducedHexagon(qrecNc, charmingNc);;
Print("EnumerateReducedHexagon time_ms=", Runtime()-t0, "\n");
Print("candidate_total=",resNc.candidate_total," dwords=",resNc.dwords_count,
      " h10_fail=",resNc.h10_fail," h11_fail=",resNc.h11_fail," gen_fail=",resNc.generation_fail,"\n");
Print("|GT(N_c)| (raw shadow_total) = ", resNc.shadow_total, "\n");
for s in resNc.shadows do Print("  m=",s.m,"  f_word=",s.word,"\n"); od;

## ================= Aut(H_T/K) = Aut(A4 x A4) ========================================================
Print("\n=== Aut(H_T/K) ===\n");
t0 := Runtime();;
AutHTK := AutomorphismGroup(A4cSquared);;
Print("|Aut(H_T/K)| = ", Size(AutHTK), "  time_ms=", Runtime()-t0, "\n");
autList := Elements(AutHTK);;
Print("enumerated ", Length(autList), " automorphisms\n");

Print("\nD972_GDYN_FLIP2SQ_STEP2_DONE\n");

## ================= T7: DYN^2sq test for each g in GT(N_c) ==========================================
Print("\n=== T7: DYN^2sq_T(N_c) test ===\n");
gensHTK := GeneratorsOfGroup(A4cSquared);;
Print("generators of H_T/K: ", Length(gensHTK), "\n");

## word format from EnumerateReducedHexagon/BFSWords: list of [symbolstring, exponent] pairs
LetterToGenNc := function(l)
  if l[1] = "x" then return apr^l[2];
  elif l[1] = "y" then return bpr^l[2];
  else Error("bad letter ", l); fi;
end;;
EvalWordNc := function(word)
  local g,l;
  g := Identity(A4);;
  for l in word do g := g*LetterToGenNc(l); od;
  return g;;
end;;

dynResults := [];;
dynCount := 0;;
for s in resNc.shadows do
  m := s.m;;  fWord := s.word;;
  u := 2*m+1;;
  fElt := EvalWordNc(fWord);;
  phiG := function(v) return v^0; end;;  ## placeholder, replaced below per-element via direct formula
  ## phi_g on A4c: x -> x^u, y -> f^-1 y^u f. Build as explicit hom for correctness/well-defined check.
  phiGHom := GroupHomomorphismByImages(A4, A4, [apr,bpr], [apr^u, fElt^-1*bpr^u*fElt]);;
  phiGok := (phiGHom <> fail) and (Size(Kernel(phiGHom))=1);;
  if not phiGok then
    Add(dynResults, rec(m:=m, f:=fWord, pass:=false, reason:="phi_g_not_automorphism"));;
    continue;;
  fi;
  found := false;;
  for Psi in autList do
    ok := true;;
    for gg in gensHTK do
      lhs1 := ibar(Image(Psi, gg));;
      rhs1 := Image(phiGHom, ibar(gg));;
      if lhs1 <> rhs1 then ok := false; break; fi;
      lhs2 := psibar(Image(Psi, gg));;
      rhs2 := Image(phiGHom, psibar(gg));;
      if lhs2 <> rhs2 then ok := false; break; fi;
    od;
    if ok then found := true; break; fi;
  od;
  if found then dynCount := dynCount + 1; fi;
  Add(dynResults, rec(m:=m, f:=fWord, pass:=found));;
od;

Print("\n=== DYN^2sq RESULTS (per shadow) ===\n");
for r in dynResults do Print("  ", r, "\n"); od;
Print("\n|GT(N_c)| = ", resNc.shadow_total, "\n");
Print("|DYN^2sq_T(N_c)| = ", dynCount, "\n");
Print("|Aut(H_T/K)| = ", Size(AutHTK), "\n");

## ================= G9 controls: unit shadow (m=0,f=1) and complex-conj-type (u=-1 mod exp) =========
Print("\n=== G9 controls ===\n");
unitRes := First(dynResults, r -> r.m=0 and r.f=[]);;
Print("unit shadow (m=0,f=[]) in DYN^2sq : ", unitRes.pass, "\n");
## complex conjugation: u=-1 mod Exponent(A4)=6 => u=5 => m=2 (2m+1=5)
ccCandidates := Filtered(dynResults, r -> r.m=2);;
Print("m=2 (u=5=-1 mod 6, complex-conj-type) candidates: ", ccCandidates, "\n");

## ================= G10 destructive control: deliberately WRONG special-jmath assignment ===========
Print("\n=== G10 destructive control (wrong psi_T special-generator assignment) ===\n");
## pick a WRONG jmath index for "r0" (not specialJIndex) -- e.g. any other index in [1..4]
wrongJIndex := First([1..4], i -> i <> specialJIndex and i <> specialJ1Index);;
Print("using WRONG special-r0 index = ", wrongJIndex, " instead of correct ", specialJIndex, "\n");
imJ_bad := List([1..4], function(ii)
  if ii=specialJ1Index then return bpr;
  elif ii=wrongJIndex then return zpr;
  else return (); fi; end);;
allImages_bad := Concatenation(imI_c3, imJ_bad, imK_c3);;
psiTc3_bad := GroupHomomorphismByImages(Group(allInertia), A4, allInertia, allImages_bad);;
Print("psi_T_c3_BAD well-defined : ", psiTc3_bad <> fail, "\n");
if psiTc3_bad = fail then
  Print("  ==> destructive control changes the judgment (construction itself breaks) : PASS (sensitivity confirmed)\n");
else
  ## if it stays well-defined, rebuild combinedHom_bad and rerun the full DYN test with it, compare counts
  betaOnInertia2 := betaOnInertia;;
  combinedImages_bad := List([1..14], i -> Image(embed1, betaOnInertia2[i]) * Image(embed2, allImages_bad[i]));;
  combinedHom_bad := GroupHomomorphismByImages(Group(allInertia), A4cSquared, allInertia, combinedImages_bad);;
  Print("combinedHom_bad well-defined : ", combinedHom_bad <> fail, "\n");
  if combinedHom_bad = fail then
    Print("  ==> destructive control changes the judgment (combined hom breaks) : PASS (sensitivity confirmed)\n");
  else
    HTmodK_bad := Image(combinedHom_bad);;
    Print("|H_T/K_bad| = ", Size(HTmodK_bad), "\n");
    ibar_bad := function(h) return Image(projHom1, h); end;;
    psibar_bad := function(h) return Image(projHom2, h); end;;
    dynCount_bad := 0;;
    for s in resNc.shadows do
      m := s.m;;  fWord := s.word;;
      u := 2*m+1;;
      fElt := EvalWordNc(fWord);;
      phiGHom := GroupHomomorphismByImages(A4, A4, [apr,bpr], [apr^u, fElt^-1*bpr^u*fElt]);;
      if phiGHom = fail or Size(Kernel(phiGHom))<>1 then continue; fi;
      found := false;;
      for Psi in autList do
        ok := true;;
        for gg in gensHTK do
          if ibar_bad(Image(Psi,gg)) <> Image(phiGHom, ibar_bad(gg)) then ok:=false; break; fi;
          if psibar_bad(Image(Psi,gg)) <> Image(phiGHom, psibar_bad(gg)) then ok:=false; break; fi;
        od;
        if ok then found := true; break; fi;
      od;
      if found then dynCount_bad := dynCount_bad+1; fi;
    od;
    Print("|DYN^2sq| with BAD psi_T assignment = ", dynCount_bad, "  (correct version gave ", dynCount, ")\n");
    Print("  ==> judgment changes : ", dynCount_bad <> dynCount, "\n");
  fi;
fi;

Print("\nD972_GDYN_FLIP2SQ_STEP4_DONE\n");
QUIT;
