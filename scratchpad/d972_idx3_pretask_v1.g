## scratchpad/d972_idx3_pretask_v1.g
## 3 小任務(司令塔発注・2026-08-23・972 狙撃レーン前処理):
##  1. pi(y^2 x^-2) の1行検査(S4窓の凍結生成対で評価・単位元か)
##  2. artifact 語の W-1 向き pin(row63/row36 の delta,k と両向き計算で照合)
##  3. n=1 サイズ見積り: |F2/K^(27)_F2| を直接計算(実行はここまで)
##
## 出所 pin:
##  - S4窓の凍結生成対 = search/week3-psl-S4.g(driver)+search/week3-psl-common.g(RunPSLWindow)
##    再実行実測 cert = search/certs/s4_settled54_v2_20260812.json
##  - artifact = search/certs/d972_b4_word_key_artifact_v1_20260816.json
##  - 数学正本 = scratchpad/d972_idx3_arith_datum_independent_v1.md #10/#11

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

Print("############################################################\n");
Print("# d972_idx3_pretask_v1.g -- 3 small tasks\n");
Print("############################################################\n");

## ================= provenance sha256 pins (recorded, not recomputed here) ====================
PIN_WEEK3_PSL_S4      := "72cc07454d35d1d371d095f5fa6b0c7044bdd8b509d4bfeceaaa482b6479a9f7";;
PIN_WEEK3_PSL_COMMON  := "e48e50d55562983415b5691d07e3d893182620b1f73b8fe35ea77815ad9695c4";;
PIN_S4_SETTLED54_CERT := "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38";;
PIN_ARTIFACT          := "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9";;
Print("\nPIN week3-psl-S4.g sha256      = ", PIN_WEEK3_PSL_S4, "\n");
Print("PIN week3-psl-common.g sha256  = ", PIN_WEEK3_PSL_COMMON, "\n");
Print("PIN s4_settled54_v2 cert sha256= ", PIN_S4_SETTLED54_CERT, "\n");
Print("PIN word-key artifact sha256   = ", PIN_ARTIFACT, "\n");

## ================= [TASK 1] pi(y^2 x^-2) in the frozen S4 marked pair ==========================
## Verbatim reconstruction of the S4-window marked generating pair, exactly as in
## search/week3-psl-S4.g (same Smat/Tmat/Sperm/Tperm/Xperm/Yperm construction; not re-read from
## any cert -- rebuilt from the frozen source so the pin is the SCRIPT, sha above).
Print("\n=== [TASK 1] pi(y^2 x^-2) in frozen N_S4 marked pair (degree-9 PSL(2,8) action) ===\n");

Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;

wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;

## sanity: reproduce the fixture facts already established by search/certs/s4_settled54_v2 (order S=2,
## T=3, w order 9, X order 9) before trusting Xperm_S4/Yperm_S4 as the marked x,y.
t1_ordS := Order(Sperm);;  t1_ordT := Order(Tperm);;
t1_ordW := Order(wPerm_S4);;  t1_ordX := Order(Xperm_S4);;
Print("  fixture: ord(S)=", t1_ordS, " (expect 2), ord(T)=", t1_ordT, " (expect 3), ",
      "ord(w)=", t1_ordW, " (expect 9), ord(X=x)=", t1_ordX, " (expect 9)\n");
t1_fixtureOk := (t1_ordS = 2 and t1_ordT = 3 and t1_ordW = 9 and t1_ordX = 9);;
if not t1_fixtureOk then
  Error("TASK1: fixture mismatch against s4_settled54_v2 facts -- refusing to answer");
fi;

t1_word := Yperm_S4^2 * Xperm_S4^-2;;
t1_isIdentity := (t1_word = ());;
Print("  y^2 x^-2 (as permutation of the degree-9 action) = ", t1_word, "\n");
Print("  [", PF(t1_isIdentity), "] pi(y^2 x^-2) = identity : ", t1_isIdentity, "\n");
if t1_isIdentity then
  Print("  ==> YES: [0,f2]=[0,y^2x^-2] has trivial S4/PSL projection ==> row-63 (T1 element) is\n");
  Print("      CONFIRMED as the eligible substitute for g* per md #11.1/#11.2 SWAP CONDITION.\n");
else
  Print("  ==> NO: pi(y^2 x^-2) is nontrivial ==> substitute condition FAILS; g*=row36 stands.\n");
fi;

## ================= [TASK 2] W-1 orientation pin via row 63 / row 36 (both directions) =========
Print("\n=== [TASK 2] W-1 orientation pin (artifact word column: paper order vs GAP order) ===\n");

## K^(9) dihedral tower window: G9 = PB3/K^(9), marked x9,y9 (verbatim MakeGn(9), own lineage).
g9rec := MakeGn(9);;
G9 := g9rec.G;;  x9 := g9rec.x;;  y9 := g9rec.y;;  r9 := g9rec.r;;  s9 := g9rec.s;;
Print("  |G9| = ", Size(G9), " (expect 2916)\n");
if Size(G9) <> 2916 then Error("TASK2: |G9| mismatch -- refusing to answer"); fi;

## letters: +1=x, -1=x^-1, +2=y, -2=y^-1 (per md #11.2 note)
LetterToGen9 := function(l)
  if l = 1 then return x9;
  elif l = -1 then return x9^-1;
  elif l = 2 then return y9;
  elif l = -2 then return y9^-1;
  else Error("LetterToGen9: unexpected letter ", l); fi;
end;;

## interpretation A ("natural/GAP order"): literal left-to-right product w1*w2*...*wk
EvalNaturalOrder := function(word)
  local g, l;
  g := Identity(G9);;
  for l in word do g := g * LetterToGen9(l); od;
  return g;;
end;;

## interpretation B ("paper order" translated via W-1, paper AB -> GAP B*A, generalized to a
## length-k word: paper w1 w2 ... wk -> GAP wk * w(k-1) * ... * w1). This is EXACTLY what the
## project's own AbstractProd() implements (week3-battery-common.g L47, same-letters-reversed).
EvalPaperOrderViaW1 := function(word)
  local gens;
  gens := List(word, LetterToGen9);;
  return AbstractProd(gens);;
end;;

## delta-triple readout: decompose a G9 element into its 3 D9 blocks -> [[a,eps],[a,eps],[a,eps]]
DeltaOf := function(elt)
  local i, out, blk, ae;
  out := [];;
  for i in [1,2,3] do
    blk := compOfFix(elt, i, 9);;
    ae := DnElemToAE(blk, r9, s9, 9);;
    Add(out, ae);;
  od;
  return out;;
end;;

## row 63 (from artifact, hardcoded from a direct node/JSON read of
## search/certs/d972_b4_word_key_artifact_v1_20260816.json rows[63]; the row's OWN 3rd field,
## re-typed here verbatim, no interpretation applied):
row63_word := [1,-2,1,1,2,-1,-2,-2,1,1,2,2,1,1,1,-2,1,1,2,-1,2,2,-1,-1];;
row63_delta_stored := [[7,0],[2,0],[0,0]];;

## row 36 (second, independent row, same treatment):
row36_word := [-2,-2,-1,-1,2,2,1,-2,-1,-1,2,2,2,-1,-2,-2,1,1,1,1];;
row36_delta_stored := [[4,0],[5,0],[0,0]];;

CheckRow := function(label, word, deltaStored)
  local eltA, deltaA, matchA, eltB, deltaB, matchB;
  eltA := EvalNaturalOrder(word);;
  deltaA := DeltaOf(eltA);;
  matchA := (deltaA = deltaStored);;
  eltB := EvalPaperOrderViaW1(word);;
  deltaB := DeltaOf(eltB);;
  matchB := (deltaB = deltaStored);;
  Print("  [", label, "] word length=", Length(word), " stored delta=", deltaStored, "\n");
  Print("  [", label, "]   natural/GAP-order  interpretation -> delta=", deltaA, "  match=", matchA, "\n");
  Print("  [", label, "]   paper-order (W-1)  interpretation -> delta=", deltaB, "  match=", matchB, "\n");
  return rec(label := label, matchNatural := matchA, matchPaper := matchB,
             deltaNatural := deltaA, deltaPaper := deltaB);;
end;;

t2_row63 := CheckRow("row63", row63_word, row63_delta_stored);;
t2_row36 := CheckRow("row36", row36_word, row36_delta_stored);;

t2_bothAgree := (t2_row63.matchNatural = t2_row36.matchNatural) and
                (t2_row63.matchPaper = t2_row36.matchPaper) and
                (t2_row63.matchNatural <> t2_row63.matchPaper);; # exactly one convention should win
Print("\n  [", PF(t2_bothAgree), "] both rows agree AND exactly one convention wins : ", t2_bothAgree, "\n");
if t2_row63.matchNatural and not t2_row63.matchPaper then
  Print("  ==> ORIENTATION PIN: artifact word column = NATURAL/GAP order (literal w1*w2*...*wk).\n");
elif t2_row63.matchPaper and not t2_row63.matchNatural then
  Print("  ==> ORIENTATION PIN: artifact word column = PAPER order (W-1 reversal needed: GAP = wk*...*w1).\n");
else
  Print("  ==> UNDECIDED/CONFLICT: neither or both conventions matched -- do not pin, report as-is.\n");
fi;

## ================= [TASK 3(a)] |F2/K^(27)_F2| -- estimate stops here, no search executed =======
Print("\n=== [TASK 3a] |F2/K^(27)_F2| (direct computation, n=1 tower base q1=9*3=27) ===\n");
g27rec := MakeGn(27);;
G27 := g27rec.G;;
size_G27 := Size(G27);;
Print("  |F2/K^(27)_F2| = |G_27| = ", size_G27, "\n");

## cross-check against the closed-form N_ord = lcm(27,2) = 54 and GT(K^(27)) cardinality formula
## from md #11.3 (informational only, not required for (a) itself):
Nord27 := Lcm(27, 2);;
charmingSet27 := Filtered([0..26], mm -> Gcd(2*mm+1, 27) = 1);;
Print("  (context) N_ord(K^(27)) = lcm(27,2) = ", Nord27, ", |charming m-set| = ", Length(charmingSet27),
      ", |GT(K^(27))| (Thm4.3 count) = ", Length(charmingSet27)*27, "\n");

Print("\n=== stop here per instruction: (b)(c) require N'_1 design choice (candidate only, see report) ===\n");
Print("D972_IDX3_PRETASK_V1_DONE\n");
QUIT;
