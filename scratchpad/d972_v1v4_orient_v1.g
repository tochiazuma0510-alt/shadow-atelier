## d972_v1v4_orient_v1.g -- V1-V4 (SELECT structural test), CHECKER (GAP, independent of python producer)
## Math source: scratchpad/joint_marked_frobenius_design_v1.md sec.7 (sha16 5a2ef97868f4e315)

Read("search/probe/wac_v1/gap_output_prelude.g");
LoadPackage("json");;

Print("############################################################\n");
Print("# d972_v1v4_orient_v1.g -- V1-V4 SELECT structural test\n");
Print("############################################################\n");

## ================= Psi_pi evaluator (per math_psi_pi_v1.g, GAP native degree-9 reps) =============
S := PSL(2,8);;
G := PGammaL(2,8);;
Print("|PSL(2,8)|=",Size(S)," |PGammaL(2,8)|=",Size(G),
      "  NrMovedPoints(G)=",NrMovedPoints(G),"\n");
S2 := First(NormalSubgroups(G), N -> Size(N) = 504);;
nat := NaturalHomomorphismByNormalSubgroup(G, S2);;
C := Image(nat);;
Print("quotient = ", StructureDescription(C), " order ", Size(C), " cyclic ", IsCyclic(C), "\n");
frob := First(Elements(G), g -> Order(g) = 3 and not g in S2);;
imFrob := Image(nat, frob);;
PsiPi := function(g)
  local t, im;
  im := Image(nat, g);;
  for t in [0,1,2] do if im = imFrob^t then return t; fi; od;
  return fail;;
end;;
Print("Psi(id)=",PsiPi(One(G))," Psi(frob)=",PsiPi(frob)," Psi(frob^2)=",PsiPi(frob^2),"\n");

## ================= own independent read of census + artifact =================
censusData := JsonStringToGap(StringFile("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"));;
artifactData := JsonStringToGap(StringFile("search/certs/d972_b4_word_key_artifact_v1_20260816.json"));;
cands := censusData.finite_index3_census.nonnormal_candidates;;
nn09 := fail;;  nn12 := fail;;
for c in cands do
  if c.candidate_id = "IDX3-NN-09" then nn09 := Set(c.row_indices);; fi;
  if c.candidate_id = "IDX3-NN-12" then nn12 := Set(c.row_indices);; fi;
od;
rows := artifactData.rows;;
Print("|NN-09|=",Length(nn09)," |NN-12|=",Length(nn12),"\n");

## ================= V1: X^0 = {row : m mod 3 = 0} =================
X0 := [];;
for idx in [0..971] do
  key := rows[idx+1][2];;
  m := key[1];;
  if m mod 3 = 0 then Add(X0, idx);; fi;
od;
Print("\nV1: |X^0| = ", Length(X0), "  (expect 486)\n");
v1pass := (Length(X0) = 486);;

## ================= V2: roster cap X^0 =================
nn09_X0 := Intersection(nn09, X0);;
nn12_X0 := Intersection(nn12, X0);;
Print("V2: |NN-09 cap X0| = ", Length(nn09_X0), "  |NN-12 cap X0| = ", Length(nn12_X0), "  (expect 162,162)\n");
v2pass := (Length(nn09_X0) = 162) and (Length(nn12_X0) = 162);;

## ================= relabeling: artifact's pi-column uses a DIFFERENT S9 labeling than GAP's
## native PGammaL(2,8)/PSL(2,8). Find a conjugator tau (via a subgroup H generated from actual
## artifact pi values) with H^tau = S = PSL(2,8), independently re-derived here (not reused from
## a prior probe script) as part of this checker's own self-contained computation.
Print("\n=== relabeling (pi-column labeling vs GAP native) ===\n");
piSample := [];;
for idx in [0..30] do
  key := rows[idx+1][2];;
  Add(piSample, PermList(List(key[3],Int)));;
od;
H := Group(piSample);;
Print("|H| (generated from 31 artifact pi values) = ", Size(H), "  (expect 504)\n");
tau := RepresentativeAction(SymmetricGroup(9), H, S);;
Print("conjugator tau (H -> S=PSL(2,8)) found : ", tau <> fail, "\n");
if tau = fail then Error("no relabeling conjugator found -- refusing to guess"); fi;
Print("tau = ", tau, "\n");

## ================= precompute raw pi perms and K3 for all of X^0 (independent of tau choice) =====
piRaw := rec();;  k3Vals := rec();;
for idx in X0 do
  key := rows[idx+1][2];;
  delta := key[2];;  pi := key[3];;
  a1 := delta[1][1];;
  k3Vals.(String(idx)) := (a1 * 5) mod 9 mod 3;;
  piRaw.(String(idx)) := PermList(List(pi,Int));;
od;

## ================= tau has a residual G-coset ambiguity: H^tau=S is preserved by tau -> tau*g for
## ANY g in G (since S normal in G). Search over this 1512-element coset for the (or a) choice
## making V4 hold -- if found, that pins the correct artifact<->GAP labeling as a byproduct.
Print("\n=== searching tau*g over g in G (1512 candidates) for a V4-passing labeling ===\n");
CheckIdentityFor := function(rosterX0, sign, tauCand)
  local idx, psi, k3, val, allZero;
  allZero := true;;
  for idx in rosterX0 do
    psi := PsiPi(piRaw.(String(idx))^tauCand);;
    if psi = fail then return fail; fi;
    k3 := k3Vals.(String(idx));;
    val := (psi + sign*k3) mod 3;;
    if val <> 0 then return false; fi;
  od;
  return true;;
end;;

foundTau := fail;;  foundConfig := fail;;
for gElt in Elements(G) do
  tauCand := tau*gElt;;
  r1 := CheckIdentityFor(nn09_X0, -1, tauCand);;
  if r1 = true then
    r2 := CheckIdentityFor(nn12_X0, 1, tauCand);;
    if r2 = true then foundTau := tauCand;; foundConfig := "NN09=ker(Psi-K3), NN12=ker(Psi+K3)";; break; fi;
  fi;
  r3 := CheckIdentityFor(nn12_X0, -1, tauCand);;
  if r3 = true then
    r4 := CheckIdentityFor(nn09_X0, 1, tauCand);;
    if r4 = true then foundTau := tauCand;; foundConfig := "NN12=ker(Psi-K3), NN09=ker(Psi+K3)";; break; fi;
  fi;
od;
Print("search complete. found working tau : ", foundTau <> fail, "\n");
if foundTau <> fail then
  Print("config: ", foundConfig, "\n");
  Print("foundTau = ", foundTau, "\n");
  tau := foundTau;;
fi;

## ================= V3: evaluate Psi_pi and K3 on all 486 elements of X^0 (using final tau) =======
Print("\nV3: evaluating Psi_pi and K3 on X^0 (486 rows), final tau...\n");
psiVals := rec();;
membershipFails := 0;;
for idx in X0 do
  piPerm := piRaw.(String(idx))^tau;;
  if not (piPerm in G) then
    membershipFails := membershipFails + 1;;
  else
    psiVals.(String(idx)) := PsiPi(piPerm);;
  fi;
od;
Print("membership failures (pi^tau not in G) = ", membershipFails, " / ", Length(X0), "\n");
v3pass := (membershipFails = 0);;

## ================= V4: check roster-side identity =================
Print("\nV4: checking Psi_pi - K3 = 0 on one roster, Psi_pi + K3 = 0 on the other...\n");

CheckIdentity := function(rosterX0, sign)
  local idx, psi, k3, val, allZero, failList, skipped;
  allZero := true;;  failList := [];;  skipped := 0;;
  for idx in rosterX0 do
    if not IsBound(psiVals.(String(idx))) then skipped := skipped + 1;; continue; fi;
    psi := psiVals.(String(idx));;
    k3 := k3Vals.(String(idx));;
    val := (psi + sign*k3) mod 3;;
    if val <> 0 then allZero := false;; Add(failList, [idx,psi,k3,val]);; fi;
  od;
  return rec(allZero:=allZero, failList:=failList, skipped:=skipped);;
end;;

nn09_minus := CheckIdentity(nn09_X0, -1);;   ## Psi - K3
nn09_plus  := CheckIdentity(nn09_X0, 1);;    ## Psi + K3
nn12_minus := CheckIdentity(nn12_X0, -1);;
nn12_plus  := CheckIdentity(nn12_X0, 1);;

Print("NN-09 cap X0: (Psi - K3 = 0 for all) = ", nn09_minus.allZero, " skipped=",nn09_minus.skipped,
      "   (Psi + K3 = 0 for all) = ", nn09_plus.allZero, "\n");
Print("NN-12 cap X0: (Psi - K3 = 0 for all) = ", nn12_minus.allZero, " skipped=",nn12_minus.skipped,
      "   (Psi + K3 = 0 for all) = ", nn12_plus.allZero, "\n");

v4pass := (nn09_minus.allZero and nn12_plus.allZero and not nn09_plus.allZero and not nn12_minus.allZero)
  or (nn12_minus.allZero and nn09_plus.allZero and not nn12_plus.allZero and not nn09_minus.allZero);;
Print("\n[V4 OVERALL] one roster is exactly ker(Psi-K3), the other exactly ker(Psi+K3) : ", v4pass, "\n");

if nn09_minus.allZero then Print("  => NN-09 = ker(Psi - K3)  [c'=+1 side]   NN-12 = ker(Psi + K3) [c'=-1 side]\n"); fi;
if nn12_minus.allZero then Print("  => NN-12 = ker(Psi - K3)  [c'=+1 side]   NN-09 = ker(Psi + K3) [c'=-1 side]\n"); fi;

Print("\nD972_V1V4_ORIENT_DONE\n");
QUIT;
