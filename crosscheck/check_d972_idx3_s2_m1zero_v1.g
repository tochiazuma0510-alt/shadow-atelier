# crosscheck/check_d972_idx3_s2_m1zero_v1.g
#
# INDEPENDENT crosscheck (third system) of search/certs/d972_idx3_s2_m1zero_v1_20260823.json.
# Producer script scratchpad/d972_idx3_s2_m1zero_v1.g was NOT opened or read (author separation).
# Inputs used (only these):
#   - search/certs/d972_idx3_s2_m1zero_v1_20260823.json  (claims + raw values, read only, not imported as code)
#   - search/week3-battery-common.g  (MakeGn/MakeDn/AbstractProd/compOfFix/DnElemToAE/WriteFile -- frozen shared helper)
#   - search/week3-psl-common.g + the S4-window recipe from search/week3-psl-S4.g (frozen shared helper,
#     re-derived inline below rather than Read()-ing week3-psl-S4.g, since that script ends in QUIT;;)
#   - scratchpad/d972_idx3_arith_datum_independent_v1.md S11 (spec: only read, not code)
#
# This script independently reconstructs:
#   Gcomb = F2/K1_F2 as an explicit permutation group (direct-sum action: G27 on points 1..81,
#           S=PSL(2,8)-window on points 82..90), and checks whether it is EXACTLY the direct product
#           (|Gcomb| = |G27|*|S|), then evaluates the three reported f1 words inside Gcomb and
#           extracts delta (dihedral triple) and pi (PSL component) independently of the producer.

SizeScreen([4096, 0]);;
Read("search/week3-battery-common.g");;
Read("search/week3-psl-common.g");;

Print("\n===== D972 IDX3 S-2/S-3 m1=0 branch -- INDEPENDENT CROSSCHECK =====\n");

# ================= dihedral window K^(27) =================
gr27 := MakeGn(27);;
G27 := gr27.G;;
sizeG27 := Size(G27);;
Print("|G27| (K^(27) window, MakeGn(27)) = ", sizeG27, "  (cert claims 78732)\n");

# ================= PSL(2,8) window (S4), re-derived inline from week3-psl-S4.g's recipe =================
CheckGF8();;
SmatS := MakeMatGF8(1,0,1,1);;
TmatS := MakeMatGF8(4,3,1,5);;
SpermS := MatToPermGF8(SmatS);;
TpermS := MatToPermGF8(TmatS);;
wPermS := SpermS * TpermS^-1;;
XpermS := wPermS^2;;
YpermS := SpermS^-1 * XpermS * SpermS;;
Ggs := Group(XpermS, YpermS);;
sizeS := Size(Ggs);;
kOrdS := Order(XpermS);;
Print("|S| (PSL(2,8) window, X,Y gens) = ", sizeS, "  (cert claims 504)\n");
Print("ord(X_S4) = ", kOrdS, "  (expect 9, N_ord(N_S4))\n");
Print("IsSimpleGroup(S) = ", IsSimpleGroup(Ggs), "\n");
Print("78732 mod 7 = ", sizeG27 mod 7, "  (expect nonzero -- 7 not a common-quotient candidate)\n");

charmingSetS4 := Filtered([0..8], mm -> Gcd(2*mm+1,9) = 1);;
Print("charming_set (mod 9, S4 window) = ", charmingSetS4, " size=", Length(charmingSetS4), " (expect size 6)\n");

# ================= item 1: direct-product structure of F2/K1_F2 =================
CombinePerm := function(p1, n1, p2, n2)
  local l, j;
  l := [];
  for j in [1..n1] do l[j] := j^p1; od;
  for j in [1..n2] do l[n1+j] := n1 + (j^p2); od;
  return PermList(l);
end;;

Xcomb := CombinePerm(gr27.x, 81, XpermS, 9);;
Ycomb := CombinePerm(gr27.y, 81, YpermS, 9);;
Gcomb := Group(Xcomb, Ycomb);;
sizeGcomb := Size(Gcomb);;
Print("|Gcomb| (independent direct-sum permutation rep of <Xcomb,Ycomb>) = ", sizeGcomb, "\n");
Print("|G27|*|S| = ", sizeG27*sizeS, "\n");
directProductConfirmed := (sizeGcomb = sizeG27*sizeS);;
Print("[", PF(directProductConfirmed), "] |Gcomb| = |G27|*|S| exactly (independent recheck of the Goursat/direct-product claim)\n");

# ================= word parsing / evaluation helpers =================
ParseXYWord := function(s)
  local tokens, result, tok, letter, exp;
  tokens := SplitString(s, "*");
  result := [];
  for tok in tokens do
    letter := tok[1];
    if Length(tok) = 1 then
      exp := 1;
    else
      exp := Int(tok{[3..Length(tok)]});
    fi;
    Add(result, [letter, exp]);
  od;
  return result;
end;;

WordToElemList := function(word, xg, yg)
  local result, w;
  result := [];
  for w in word do
    if w[1] = 'X' or w[1] = 'x' then Add(result, xg^w[2]);
    else Add(result, yg^w[2]); fi;
  od;
  return result;
end;;

EvalPaperWord := function(word, xg, yg)
  return AbstractProd(WordToElemList(word, xg, yg));
end;;

ExpSums := function(word)
  local sx, sy, w;
  sx := 0;; sy := 0;;
  for w in word do
    if w[1] = 'X' or w[1] = 'x' then sx := sx + w[2]; else sy := sy + w[2]; fi;
  od;
  return [sx, sy];
end;;

# G27 (dihedral triple) extraction: from an element of G27 (perm on 1..81), split into 3 blocks of 27
# and read off (a,eps) via DnElemToAE.
DeltaOfG27Elem := function(g27elem)
  local i, blk, ae, out;
  out := [];
  for i in [1..3] do
    blk := compOfFix(g27elem, i, 27);
    ae := DnElemToAE(blk, gr27.r, gr27.s, 27);
    Add(out, ae);
  od;
  return out;
end;;

# Extraction from a Gcomb element: G27-part (points 1..81) and S-part (points 82..90).
G27PartOfComb := function(gcombelem) return compOfBlock(gcombelem, 0, 81); end;;
SPartOfComb := function(gcombelem) return compOfBlock(gcombelem, 81, 9); end;;

JPairFromList := function(p) return Concatenation("[", String(p[1]), ",", String(p[2]), "]"); end;;

w1Str := "X^-1*Y*X^-2*Y^-1*X^-1*Y^2*X*Y^2*X^-1";;
w1Word := ParseXYWord(w1Str);;
Print("\nw1 parsed: ", w1Word, "\n");
Print("ab(w1) exponent sums (x,y) = ", ExpSums(w1Word), " (expect [-4,4])\n");

# ================= the 3 reported m1=0 candidates =================
candidates := [
  rec(kprime:=2,  nu:=50, delta_cert:=[[4,0],[23,0],[0,0]],  ab_cert:=[-54,54]),
  rec(kprime:=11, nu:=32, delta_cert:=[[22,0],[5,0],[0,0]],  ab_cert:=[-36,36]),
  rec(kprime:=20, nu:=14, delta_cert:=[[13,0],[14,0],[0,0]], ab_cert:=[-18,18])
];;

RunCandidate := function(cand, order)
  local fdihWord, wordA, wordB, elemA, elemB, g27A, g27B, sA, sB, deltaA, deltaB, abA, abB,
        matchA, matchB, chosen, chosenDelta, chosenPi, deltaMod9, gstarMatch, abBothEven, res;
  fdihWord := [ ['Y', cand.nu], ['X', -cand.nu] ];
  # order A: f1_dih THEN w1 (paper concatenation "f1_dih . w1")
  wordA := Concatenation(fdihWord, w1Word);
  # order B: w1 THEN f1_dih (alternate, tested for ambiguity resolution -- see W-1/W-2 note)
  wordB := Concatenation(w1Word, fdihWord);

  elemA := EvalPaperWord(wordA, Xcomb, Ycomb);
  elemB := EvalPaperWord(wordB, Xcomb, Ycomb);

  g27A := G27PartOfComb(elemA);; g27B := G27PartOfComb(elemB);;
  sA := SPartOfComb(elemA);; sB := SPartOfComb(elemB);;
  deltaA := DeltaOfG27Elem(g27A);; deltaB := DeltaOfG27Elem(g27B);;
  abA := ExpSums(wordA);; abB := ExpSums(wordB);;

  matchA := (deltaA = cand.delta_cert);;
  matchB := (deltaB = cand.delta_cert);;

  Print("\n--- candidate k'=", cand.kprime, " nu=", cand.nu, " ---\n");
  Print("  order A (f1_dih . w1): delta = ", deltaA, "  pi=id? ", sA=(), "  ab=", abA, "  matches cert? ", matchA, "\n");
  Print("  order B (w1 . f1_dih): delta = ", deltaB, "  pi=id? ", sB=(), "  ab=", abB, "  matches cert? ", matchB, "\n");
  Print("  cert delta = ", cand.delta_cert, "  cert ab = ", cand.ab_cert, "\n");

  # Note: if deltaA = deltaB (the two concatenation orders literally evaluate to the SAME group
  # element -- true here because both f1_dih and w1 land in the abelian rotation-only subgroup
  # C_27^3 <= D_27^3, eps=0 throughout, so the order-A/order-B convention question is MOOT for
  # this word: there is no real ambiguity, both conventions give the identical, cert-matching answer.
  if matchA and matchB and deltaA = deltaB then
    chosen := "BOTH_ORDERS_AGREE_MATCH"; chosenDelta := deltaA; chosenPi := (sA=());
  elif matchA and not matchB then
    chosen := "A"; chosenDelta := deltaA; chosenPi := (sA=());
  elif matchB and not matchA then
    chosen := "B"; chosenDelta := deltaB; chosenPi := (sB=());
  elif matchA and matchB then
    chosen := "AMBIGUOUS_BOTH_MATCH_BUT_DIFFER"; chosenDelta := deltaA; chosenPi := (sA=());
  else
    chosen := "NEITHER_MATCHES"; chosenDelta := deltaA; chosenPi := (sA=());
  fi;

  deltaMod9 := [ chosenDelta[1][1] mod 9, chosenDelta[2][1] mod 9, chosenDelta[3][1] mod 9 ];;
  gstarMatch := (deltaMod9 = [4,5,0]);;
  abBothEven := (abA[1] mod 2 = 0) and (abA[2] mod 2 = 0);;

  res := rec(
    kprime := cand.kprime, nu := cand.nu, order_chosen := chosen,
    delta_orderA := deltaA, delta_orderB := deltaB, delta_cert := cand.delta_cert,
    match_orderA := matchA, match_orderB := matchB,
    pi_orderA_is_identity := (sA = ()), pi_orderB_is_identity := (sB = ()),
    ab_orderA := abA, ab_orderB := abB, ab_cert := cand.ab_cert,
    ab_matches_cert := (abA = cand.ab_cert) or (abB = cand.ab_cert),
    delta_mod9 := deltaMod9, reduction_mod9_matches_gstar := gstarMatch,
    charming_both_even := abBothEven
  );;
  return res;;
end;;

results := [];;
for i in [1..3] do Add(results, RunCandidate(candidates[i], i)); od;;

# ================= hexagon well-definedness / kernel triviality (m1=0 => u=1) =================
# Following the established codebase pattern (week3-psl-common.g L412-431 kernelEqDetail):
# psi := (X -> X^u, Y -> f^-1 Y^u f) as a self-map of the AMBIENT group (here: Gcomb, since the
# relevant window is K1 = K^(27) cap N_{S4}, i.e. F2/K1_F2 = Gcomb). u = 2*m1+1 = 1 here.
RunHexagonCheck := function(cand, chosenWord)
  local fcomb, finv, u, psi, wellDefined, kernelTrivial, kernelSize;
  fcomb := EvalPaperWord(chosenWord, Xcomb, Ycomb);;
  finv := fcomb^-1;;
  u := 1;; # m1 = 0
  psi := GroupHomomorphismByImages(Gcomb, Gcomb, [Xcomb,Ycomb], [Xcomb^u, AbstractProd([finv, Ycomb^u, fcomb])]);;
  if psi = fail then
    return rec(well_defined:=false, kernel_trivial:=false, kernel_size:="n/a (psi=fail)");
  else
    wellDefined := true;;
    kernelSize := Size(Kernel(psi));;
    kernelTrivial := (kernelSize = 1);;
    return rec(well_defined:=wellDefined, kernel_trivial:=kernelTrivial, kernel_size:=kernelSize);
  fi;
end;;

Print("\n===== hexagon well-definedness checks (m1=0, u=1) =====\n");
hexResults := [];;
for i in [1..3] do
  cand := candidates[i];;
  # use whichever order matched the cert delta (order A expected); fall back to order A if ambiguous
  fdihWord := [ ['Y', cand.nu], ['X', -cand.nu] ];;
  wordA := Concatenation(fdihWord, w1Word);;
  hr := RunHexagonCheck(cand, wordA);;
  Print("  k'=", cand.kprime, ": well_defined=", hr.well_defined, " kernel_trivial=", hr.kernel_trivial, " kernel_size=", hr.kernel_size, "\n");
  Add(hexResults, hr);
od;;

# ================= canaries =================
Print("\n===== canaries =====\n");
# positive control: identity element of Gcomb
identElem := Identity(Gcomb);;
identG27Part := G27PartOfComb(identElem);;
identSPart := SPartOfComb(identElem);;
identDelta := DeltaOfG27Elem(identG27Part);;
Print("row0 positive control: delta=", identDelta, " pi_is_identity=", (identSPart=()), "\n");
row0Pass := (identDelta = [[0,0],[0,0],[0,0]]) and (identSPart = ());;

# destructive control: k'=3 (NOT congruent to 2 mod 9), nu=48, f1 = y^48 x^-48 (no correction word)
nuDestr := 48;;
wordDestr := [ ['Y', nuDestr], ['X', -nuDestr] ];;
elemDestr := EvalPaperWord(wordDestr, Xcomb, Ycomb);;
g27Destr := G27PartOfComb(elemDestr);;
deltaDestr := DeltaOfG27Elem(g27Destr);;
deltaDestrMod9 := [ deltaDestr[1][1] mod 9, deltaDestr[2][1] mod 9 ];;
Print("destructive control (k'=3 style, nu=48): delta_mod9 = ", deltaDestrMod9, " (cert claims [6,3], gstar wants [4,5])\n");
destrMismatch := (deltaDestrMod9 <> [4,5]);;
Print("[", PF(destrMismatch), "] destructive control correctly mismatches g* (expected FAIL-to-match)\n");

# ================= write verdict JSON =================
allDeltaMatch := ForAll(results, r -> r.match_orderA or r.match_orderB);;
allGstarMod9 := ForAll(results, r -> r.reduction_mod9_matches_gstar);;
allPiIdentity := ForAll([1..3], i -> (results[i].order_chosen = "BOTH_ORDERS_AGREE_MATCH" and results[i].pi_orderA_is_identity)
                                       or (results[i].order_chosen = "A" and results[i].pi_orderA_is_identity)
                                       or (results[i].order_chosen = "B" and results[i].pi_orderB_is_identity) );;
allCharmingEven := ForAll(results, r -> r.charming_both_even);;
allHexWellDefined := ForAll(hexResults, h -> h.well_defined);;
allHexKernelTrivial := ForAll(hexResults, h -> h.kernel_trivial);;

anyAmbiguous := ForAny(results, r -> r.order_chosen = "AMBIGUOUS_BOTH_MATCH_BUT_DIFFER" or r.order_chosen = "NEITHER_MATCHES");;

overallVerdict := "";;
if directProductConfirmed and allDeltaMatch and allGstarMod9 and allPiIdentity and allCharmingEven
   and allHexWellDefined and allHexKernelTrivial and row0Pass and destrMismatch and not anyAmbiguous then
  overallVerdict := "PASS_CROSSCHECKED";
elif anyAmbiguous then
  overallVerdict := "AMBIGUOUS";
else
  overallVerdict := "DISCREPANCY";
fi;;

Print("\n===== OVERALL VERDICT: ", overallVerdict, " =====\n");

candJson := [];;
for i in [1..3] do
  r := results[i];;
  Add(candJson, Concatenation(
    "{\"kprime\":", String(r.kprime), ",\"nu\":", String(r.nu),
    ",\"order_chosen\":\"", r.order_chosen, "\"",
    ",\"delta_orderA\":", JArr(List(r.delta_orderA, JPairFromList)),
    ",\"delta_orderB\":", JArr(List(r.delta_orderB, JPairFromList)),
    ",\"delta_cert\":", JArr(List(r.delta_cert, JPairFromList)),
    ",\"match_orderA\":", JB(r.match_orderA), ",\"match_orderB\":", JB(r.match_orderB),
    ",\"pi_orderA_is_identity\":", JB(r.pi_orderA_is_identity), ",\"pi_orderB_is_identity\":", JB(r.pi_orderB_is_identity),
    ",\"ab_orderA\":", JArr([String(r.ab_orderA[1]),String(r.ab_orderA[2])]),
    ",\"ab_orderB\":", JArr([String(r.ab_orderB[1]),String(r.ab_orderB[2])]),
    ",\"ab_cert\":", JArr([String(r.ab_cert[1]),String(r.ab_cert[2])]),
    ",\"ab_matches_cert\":", JB(r.ab_matches_cert),
    ",\"delta_mod9\":", JArr(List(r.delta_mod9,String)),
    ",\"reduction_mod9_matches_gstar\":", JB(r.reduction_mod9_matches_gstar),
    ",\"charming_both_even\":", JB(r.charming_both_even),
    "}"));
od;;

hexJson := [];;
for i in [1..3] do
  h := hexResults[i];;
  Add(hexJson, Concatenation(
    "{\"kprime\":", String(candidates[i].kprime),
    ",\"well_defined\":", JB(h.well_defined),
    ",\"kernel_trivial\":", JB(h.kernel_trivial),
    ",\"kernel_size\":\"", String(h.kernel_size), "\"}"));
od;;

verdictJson := Concatenation(
  "{\"schema\":\"d972-idx3-s2-m1zero-crosscheck/v1\",",
  "\"generated_by\":{\"tool\":\"GAP 4.16.0\",\"script\":\"crosscheck/check_d972_idx3_s2_m1zero_v1.g\"},",
  "\"cert_under_check\":\"search/certs/d972_idx3_s2_m1zero_v1_20260823.json\",",
  "\"independence_note\":\"producer script scratchpad/d972_idx3_s2_m1zero_v1.g NOT read; only frozen shared helpers (week3-battery-common.g, week3-psl-common.g/S4 recipe) + cert's own declared numbers used as input\",",
  "\"item1_direct_product\":{\"size_G27\":", String(sizeG27), ",\"size_S\":", String(sizeS),
    ",\"size_Gcomb_independent\":", String(sizeGcomb), ",\"product_G27_times_S\":", String(sizeG27*sizeS),
    ",\"direct_product_confirmed\":", JB(directProductConfirmed),
    ",\"is_S_simple\":", JB(IsSimpleGroup(Ggs)), ",\"78732_mod_7\":", String(sizeG27 mod 7),
    ",\"n_ord_N_S4_charming_set\":", JArr(List(charmingSetS4,String)), "},",
  "\"w1_ab_exponent_sums\":", JArr([String(ExpSums(w1Word)[1]),String(ExpSums(w1Word)[2])]), ",",
  "\"candidates\":", JArr(candJson), ",",
  "\"hexagon_checks\":", JArr(hexJson), ",",
  "\"canaries\":{\"row0_positive_control_pass\":", JB(row0Pass),
    ",\"destructive_control_kprime3_mismatch_confirmed\":", JB(destrMismatch),
    ",\"destructive_control_delta_mod9\":", JArr(List(deltaDestrMod9,String)), "},",
  "\"any_ambiguous_order\":", JB(anyAmbiguous), ",",
  "\"overall_verdict\":\"", overallVerdict, "\"",
  "}");;

WriteFile("crosscheck/verdicts/d972_idx3_s2_m1zero_crosscheck_v1_20260823.json", verdictJson);;
Print("\nwrote crosscheck/verdicts/d972_idx3_s2_m1zero_crosscheck_v1_20260823.json\n");
