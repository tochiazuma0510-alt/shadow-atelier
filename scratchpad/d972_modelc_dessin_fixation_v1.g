## scratchpad/d972_modelc_dessin_fixation_v1.g
## Canary (independent, lightweight): does shadow [0, f2=y^2x^-2] fix the isomorphism class
## of model C's dessin (degree 9, PSL(2,8) monodromy, passport (3^3,3^3,(9)), rigid)?
## If it MOVES the class, either the rigidity pin (LOCAL-3's iota_C uniqueness) or the action
## implementation is wrong -- report immediately either way.
##
## Pin source: search/week3-psl-S4.g marked pair recipe (Smat/Tmat -> Sperm/Tperm), same as
## scratchpad/d972_idx3_pretask_v1.g TASK 1 and s4_settled54_v2 cert.

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

Print("############################################################\n");
Print("# d972_modelc_dessin_fixation_v1.g -- model C dessin fixation canary\n");
Print("############################################################\n");

## ================= frozen S4-window marked pair (verbatim, same recipe as prior scripts) =======
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
Swin := Group(Sperm, Tperm);;
Print("|Swin| = ", Size(Swin), " (expect 504)\n");
if Size(Swin) <> 504 then Error("Swin size mismatch -- refusing to answer"); fi;

## ================= locate a rigid (3^3,3^3,(9)) monodromy pair (g0,g1) inside Swin ==============
## Search order-3 elements with cycle type [3,3,3] on 9 points (fixed-point-free, 3 three-cycles),
## and pair them so that (g0*g1)^-1 is a single 9-cycle (passport (3^3,3^3,(9))).
CycleTypeOf9 := function(p)
  local cyc, lens;
  cyc := Cycles(p, [1..9]);;
  lens := SortedList(List(cyc, Length));;
  return lens;;
end;;

order3elts := Filtered(Elements(Swin), e -> Order(e) = 3 and CycleTypeOf9(e) = [3,3,3]);;
Print("count of order-3, cycle-type-3^3 elements in Swin = ", Length(order3elts), "\n");

found := fail;;
for cand0 in order3elts do
  for cand1 in order3elts do
    ginf := (cand0*cand1)^-1;;
    if CycleTypeOf9(ginf) = [9] and Group(cand0,cand1) = Swin then
      found := rec(g0:=cand0, g1:=cand1, ginf:=ginf);;
      break;;
    fi;
  od;
  if found <> fail then break; fi;
od;

if found = fail then
  Error("MODEL-C CANARY: could not locate a rigid (3^3,3^3,(9)) pair generating Swin -- refusing to answer");
fi;

g0 := found.g0;;  g1 := found.g1;;
Print("g0 = ", g0, "  cycle type ", CycleTypeOf9(g0), "\n");
Print("g1 = ", g1, "  cycle type ", CycleTypeOf9(g1), "\n");
Print("g_inf = (g0*g1)^-1 = ", found.ginf, "  cycle type ", CycleTypeOf9(found.ginf), " (expect [9])\n");
Print("<g0,g1> = Swin (order 504) : ", Group(g0,g1) = Swin, "\n");

## ================= apply shadow action (m=0, u=1, F=f2(g0,g1):=g1^2*g0^-2) ======================
Print("\n=== apply shadow [0, f2=y^2x^-2]: (g0,g1) -> (g0^u, F^-1 g1^u F), u=1 ===\n");
Fmat := g1^2 * g0^-2;;
u := 1;;
g0p := g0^u;;
g1p := Fmat^-1 * g1^u * Fmat;;
Print("F = f2(g0,g1) = g1^2*g0^-2 = ", Fmat, "\n");
Print("g0' = g0^1 = ", g0p, "  (equal to g0: ", g0p = g0, ")\n");
Print("g1' = F^-1 g1 F = ", g1p, "  cycle type ", CycleTypeOf9(g1p), "\n");

## ================= simultaneous S9-conjugacy check (dessin isomorphism test) ====================
Sym9 := SymmetricGroup(9);;
repAct := RepresentativeAction(Sym9, [g0,g1], [g0p,g1p], OnTuples);;
fixed := (repAct <> fail);;
Print("\nRepresentativeAction(Sym9,[g0,g1],[g0',g1'],OnTuples) = ", repAct, "\n");
Print("[", PF(fixed), "] dessin isomorphism class FIXED : ", fixed, "\n");
if fixed then
  Print("  witness h = ", repAct, "  (h*g0*h^-1=g0': ", g0^repAct = g0p, ", h*g1*h^-1=g1': ", g1^repAct = g1p, ")\n");
fi;

## ================= positive control: identity shadow [0,1] (F=1, u=1) ===========================
Print("\n=== CANARY positive control: identity shadow (F=1) ===\n");
g0id := g0^1;;  g1id := g1^1;;
repActId := RepresentativeAction(Sym9, [g0,g1], [g0id,g1id], OnTuples);;
posOk := (repActId <> fail);;
Print("  [", PF(posOk), "] identity shadow trivially fixes the pair : ", posOk, "\n");

## ================= destructive control: replace g1 by a NON-conjugate-compatible element ========
Print("\n=== CANARY destructive control: replace g1 with an unrelated order-3 elt (non-isomorphic pair) ===\n");
## pick another order-3, cycle-type-3^3 element that does NOT generate Swin together with g0
## (i.e. <g0, g1bad> a proper subgroup, or at least a genuinely different monodromy pair)
g1bad := fail;;
for cand in order3elts do
  if cand <> g1 and cand <> g0 and Group(g0,cand) <> Swin then
    g1bad := cand;;
    break;;
  fi;
od;
if g1bad = fail then
  ## fallback: just pick any order-3 elt not equal to g1 (still same cycle type, but a different
  ## element of Swin -- if it happens to also generate Swin, the destructive canary becomes
  ## a same-passport-different-pair test instead, which is reported honestly, not hidden)
  for cand in order3elts do
    if cand <> g1 then g1bad := cand; break; fi;
  od;
fi;
Print("  g1bad = ", g1bad, "  cycle type ", CycleTypeOf9(g1bad),
      "  <g0,g1bad>=Swin : ", Group(g0,g1bad) = Swin, "\n");
repActBad := RepresentativeAction(Sym9, [g0,g1], [g0,g1bad], OnTuples);;
badMoved := (repActBad = fail);;
Print("  [", PF(badMoved), "] destructive pair correctly NOT simultaneously conjugate to (g0,g1) : ", badMoved, "\n");

Print("\n=== SUMMARY ===\n");
Print("main_result_fixed_or_moved = ", fixed, "  (true=FIXED, false=MOVED)\n");
Print("positive_control_pass = ", posOk, "\n");
Print("destructive_control_pass = ", badMoved, "\n");
Print("pins_used: search/week3-psl-S4.g marked-pair recipe (Smat/Tmat), GAP Cycles/RepresentativeAction\n");

Print("D972_MODELC_DESSIN_FIXATION_V1_DONE\n");
QUIT;
