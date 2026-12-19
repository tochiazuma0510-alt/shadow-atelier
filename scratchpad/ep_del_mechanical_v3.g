## scratchpad/ep_del_mechanical_v3.g
## EP-DEL mechanical check v3, per ep_del_wiring_memo_v1.md sec.10 (sha16 cef221c14f43c5a5)
## and ruling 1735. G-Q1->G-Q2->G-Q3, 40-test, EP-G2.

Read("search/probe/wac_v1/gap_output_prelude.g");;
if LoadPackage("json") <> true then Error("json package unavailable"); fi;
Read("search/koubou157f_q3_chief_lib_v1.g");;

Print("############################################################\n");
Print("# ep_del_mechanical_v3.g\n");
Print("############################################################\n");

q3raw := StringFile("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_q3_chief_v1.json");;
if HexSHA256(q3raw) <> "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72" then
  Error("A2 SHA drift");
fi;
q3 := JsonStringToGap(q3raw);;
Print("[A2 pin] OK\n");

## ================= G-Q1: Q0 =================
q0x := PermList(List(q3.coarse_models.Q0.marked_permutations[1], Int));;
q0y := PermList(List(q3.coarse_models.Q0.marked_permutations[2], Int));;
Q0 := Group(q0x, q0y);;
Print("\n=== G-Q1 ===\n");
Print("|Q0| = ", Size(Q0), "  (expect 1469664)\n");
gq1 := (Size(Q0) = 1469664);;
Print("[G-Q1] pass = ", gq1, "\n");
if not gq1 then Error("G-Q1 FAILED -- stop and report"); fi;

## ================= G-Q2: let GAP decide a13's image =================
Print("\n=== G-Q2 ===\n");
## D972Q3BuildPureFp(3) gives ONLY 3 generators (a12,a13,a23; no 'c') -- the memo's literal
## code assumes a 4-generator presentation with c central and a12*a13*a23=c. Build this
## extended presentation explicitly (relations = the 3 pure-braid relations among a12,a13,a23,
## rewritten to use only those 3 generator-indices, PLUS the defining relation for c).
P3rec := D972Q3BuildPureFp(3);;
Print("P3rec pairs = ", P3rec.pairs, "  labels = ", P3rec.labels, "  relation_count=", P3rec.relation_count, "\n");
Fext := FreeGroup("a12","a13","a23","c");;
fg := GeneratorsOfGroup(Fext);;
pureRelsAsWords := List(P3rec.relations, w -> D972Q3EvalGroupWord(w, [fg[1],fg[2],fg[3]]));;
cDefRelator := fg[1]*fg[2]*fg[3]*fg[4]^-1;;
P3 := Fext / Concatenation(pureRelsAsWords, [cDefRelator]);;
g3 := GeneratorsOfGroup(P3);;
cands := [ (q0y*q0x)^-1, (q0x*q0y)^-1 ];;
ok := [];;
for z in cands do
  h := GroupHomomorphismByImages(P3, Q0, g3, [q0x, z, q0y, One(Q0)]);;
  Print("  candidate z=", z=(q0y*q0x)^-1, "?(qy*qx)^-1 : well-defined=", h<>fail, "\n");
  if h <> fail then Add(ok, z); fi;
od;
Print("survivors: ", Length(ok), "\n");
gq2 := (Length(ok) = 1);;
Print("[G-Q2] pass (exactly one survivor) = ", gq2, "\n");
if not gq2 then
  Print("*** G-Q2 FAILED: ", Length(ok), " survivors -- STOP AND REPORT ***\n");
  Error("D972_EP_DEL_V3_GQ2_FAIL");
fi;
imA13 := ok[1];;
imA13_is_qy_qx := (imA13 = (q0y*q0x)^-1);;
imA13_is_qx_qy := (imA13 = (q0x*q0y)^-1);;
Print("imA13 = (qy*qx)^-1 : ", imA13_is_qy_qx, "   imA13 = (qx*qy)^-1 : ", imA13_is_qx_qy, "\n");

## ================= G-Q3: d_i (Q4 -> Q0) via chief_lib deletion words =================
Print("\n=== G-Q3 ===\n");
q4marks := List(q3.coarse_models.Q4.marked_permutations, r -> PermList(List(r,Int)));;
Q4 := Group(q4marks);;
Print("|Q4| = ", Size(Q4), "  (expect 583152628325845597028352)\n");
del := D972Q3Deletions(4);;
imgs3 := [ q0x, imA13, q0y ];;
dQ := [];;
gq3 := true;;
for s in [1..4] do
  dQ[s] := GroupHomomorphismByImages(Q4, Q0, q4marks,
             List([1..6], k -> D972Q3EvalGroupWord(del[s][k], imgs3)));;
  Print("  strand ", s, ": dQ[", s, "] well-defined = ", dQ[s]<>fail, "\n");
  if dQ[s] = fail then gq3 := false;; fi;
od;
Print("[G-Q3] pass (all 4 well-defined) = ", gq3, "\n");
if not gq3 then
  Print("*** G-Q3 FAILED for at least one strand: deletion does NOT descend Q4->Q0 -- ");
  Print("this is a first-class NEGATIVE result, not an implementation error. STOP AND REPORT. ***\n");
  Error("D972_EP_DEL_V3_GQ3_FAIL");
fi;

## G-Q4 (sanity, already independently confirmed in v2, re-confirm here)
gq4ok := true;;
pairs4 := D972Q3PairList(4);;
for s in [1..4] do
  for p in pairs4 do
    if (s in p) <> (del[s][Position(pairs4,p)] = []) then gq4ok := false;; fi;
  od;
od;
Print("[G-Q4] pass = ", gq4ok, "\n");

## ================= Pi-component (already established well-defined in v2; rebuild here) ===========
BuildPiFromReceipt := function(pb)
  local F, gensF, orders, coll, i, con, Pi, pcgs, marks;
  F := FreeGroup(pb.generator_count);;
  gensF := GeneratorsOfGroup(F);;
  orders := List([1..pb.generator_count], i -> 3);;
  coll := SingleCollector(F, orders);;
  for i in [1..pb.generator_count] do
    SetPower(coll, i, D972I0C_WordFromCoordsLocal2(List(pb.power_relations[i],Int), gensF));;
  od;
  for con in pb.conjugate_relations do
    SetConjugate(coll, con.i, con.j, D972I0C_WordFromCoordsLocal2(List(con.coords,Int), gensF));;
  od;
  Pi := GroupByRwsNC(coll);;
  pcgs := Pcgs(Pi);;
  marks := List(pb.marked_generators, row -> PcElementByExponents(pcgs, List(row.coords,Int)));;
  return rec(Pi:=Pi, pcgs:=pcgs, marks:=marks, labels:=List(pb.marked_generators, r->r.label));;
end;;
D972I0C_WordFromCoordsLocal2 := function(coords, gens)
  local z, k;
  z := One(gens[1]);;
  for k in [1..Length(coords)] do z := z * gens[k]^coords[k];; od;
  return z;;
end;;

pi3data := BuildPiFromReceipt(q3.groups.PB3);;  Pi3 := pi3data.Pi;;  m3 := pi3data.marks;;
pi4data := BuildPiFromReceipt(q3.groups.PB4);;  Pi4 := pi4data.Pi;;  m4 := pi4data.marks;;
Print("|Pi3[3]| = ", Size(Pi3), "  |Pi4[3]| = ", Size(Pi4), "\n");

dPi := [];;
for s in [1..4] do
  imagesPi := [];;
  for m in [1..6] do
    target := del[s][m];;
    if target = [] then Add(imagesPi, One(Pi3));;
    else Add(imagesPi, m3[target[1]]);; fi;
  od;
  dPi[s] := GroupHomomorphismByImages(Pi4, Pi3, m4, imagesPi);;
  Print("  dPi[", s, "] well-defined = ", dPi[s]<>fail, "\n");
od;

Print("\nD972_EP_DEL_V3_GQ_ALL_PASS\n");

## ================= 40-test =================
Print("\n############################################################\n");
Print("# 40-test\n");
Print("############################################################\n");

hexQpairs := D972Q3HexPairs(q0x, q0y);;
hexPipairs := D972Q3HexPairs(m3[1], m3[3]);;
pentQpairs := D972Q3Pairs(q4marks);;
pentPipairs := D972Q3Pairs(m4);;
Print("hex contexts (E3-native): ", Length(hexQpairs), "\n");
Print("pentagon contexts (E4-native): ", Length(pentQpairs), "\n");

results40 := [];;
commCount := 0;;
noncommList := [];;

## hex (E3-native) -- test IsAbelian directly, same for all 4 "i" (documented convention)
for o in [1..5] do
  gxQ := hexQpairs[o][1];;  gyQ := hexQpairs[o][2];;
  gxPi := hexPipairs[o][1];;  gyPi := hexPipairs[o][2];;
  abQ := IsAbelian(Group(gxQ,gyQ));;
  abPi := IsAbelian(Group(gxPi,gyPi));;
  ab := abQ and abPi;;
  for i in [1..4] do
    Add(results40, rec(kind:="hex", o:=o, i:=i, abelian:=ab, abQ:=abQ, abPi:=abPi));;
    if ab then commCount:=commCount+1;; else Add(noncommList,[Concatenation("hex",String(o)),i]);; fi;
  od;
od;

## pentagon (E4-native) -- apply (dQ[i],dPi[i]), test IsAbelian in E3
for o in [1..5] do
  gxQ := pentQpairs[o][1];;  gyQ := pentQpairs[o][2];;
  gxPi := pentPipairs[o][1];;  gyPi := pentPipairs[o][2];;
  for i in [1..4] do
    dgxQ := Image(dQ[i], gxQ);;  dgyQ := Image(dQ[i], gyQ);;
    dgxPi := Image(dPi[i], gxPi);;  dgyPi := Image(dPi[i], gyPi);;
    abQ := IsAbelian(Group(dgxQ,dgyQ));;
    abPi := IsAbelian(Group(dgxPi,dgyPi));;
    ab := abQ and abPi;;
    Add(results40, rec(kind:="pentagon", o:=o, i:=i, abelian:=ab, abQ:=abQ, abPi:=abPi));;
    if ab then commCount:=commCount+1;; else Add(noncommList,[Concatenation("pent",String(o)),i]);; fi;
  od;
od;

Print("\n=== 40-test results ===\n");
for r in results40 do
  Print("  ", r.kind, " o=", r.o, " i=", r.i, "  abelian=", r.abelian,
        " (Q-part=", r.abQ, " Pi-part=", r.abPi, ")\n");
od;
Print("\ncommutative count = ", commCount, " / 40\n");
Print("noncommutative (o,i) list = ", noncommList, "\n");

Print("\nD972_EP_DEL_V3_40TEST_DONE\n");

## ================= EP-G2 =================
Print("\n############################################################\n");
Print("# EP-G2\n");
Print("############################################################\n");

srcWord := List(q3.selected_solution.typed_source_word, Int);;
Print("typed_source_word = ", srcWord, "\n");
Print("correction_word = ", q3.selected_solution.correction_word, "  (empty, per memo)\n");

## Reading A: pentagon-relator recomputation (fresh, via chief_lib's own native D972Q3Pairs order,
## matching the ALREADY-known pentagon_exact=true flag -- independent recomputation, not a JSON read)
pqVals := List(pentQpairs, p -> D972Q3EvalGroupWord(srcWord, p));;
ppVals := List(pentPipairs, p -> D972Q3EvalGroupWord(srcWord, p));;
pentQV_A := D972Q3PentFromValues(pqVals);;
pentPV_A := D972Q3PentFromValues(ppVals);;
Print("\n=== Reading A: pentagon relator (chief_lib native order) ===\n");
Print("pentQV = identity : ", IsOne(pentQV_A), "   pentPV = identity : ", IsOne(pentPV_A), "\n");
Print("(cross-check vs receipt's pentagon_exact flag = ", q3.selected_solution.pentagon_exact, ")\n");

epg2_A := [];;
for i in [1..4] do
  dQV := Image(dQ[i], pentQV_A);;  dPiV := Image(dPi[i], pentPV_A);;
  pass := IsOne(dQV) and IsOne(dPiV);;
  Add(epg2_A, pass);;
  Print("  EP-G2 (Reading A) strand ", i, " : d_i(w_e)=1 ? ", pass, "\n");
od;

## Reading B: typed_source_word evaluated directly via the coface-4 embedding (x=q4marks[1]=a12,
## y=q4marks[4]=a23), consistent with the q0x/q0y and m3[1]/m3[3] pattern established elsewhere
w_e_Q_B := D972Q3EvalGroupWord(srcWord, [q4marks[1], q4marks[4]]);;
w_e_Pi_B := D972Q3EvalGroupWord(srcWord, [m4[1], m4[4]]);;
Print("\n=== Reading B: typed_source_word via coface-4 embedding (x=a12,y=a23 in Q4/Pi4) ===\n");
Print("w_e (Q-part) = identity already? ", IsOne(w_e_Q_B), "   (Pi-part) = identity already? ", IsOne(w_e_Pi_B), "\n");
epg2_B := [];;
for i in [1..4] do
  dQV := Image(dQ[i], w_e_Q_B);;  dPiV := Image(dPi[i], w_e_Pi_B);;
  pass := IsOne(dQV) and IsOne(dPiV);;
  Add(epg2_B, pass);;
  Print("  EP-G2 (Reading B) strand ", i, " : d_i(w_e)=1 ? ", pass, "\n");
od;

Print("\nReading A pass count: ", Length(Filtered(epg2_A,x->x)), "/4\n");
Print("Reading B pass count: ", Length(Filtered(epg2_B,x->x)), "/4\n");

Print("\nD972_EP_DEL_V3_EPG2_DONE\n");

## ================= evaluator prep (E3-a/E3-b only, per instruction item 4 scope) =================
Print("\n############################################################\n");
Print("# evaluator prep (M candidates, E3-a/E3-b substitute roof condition only)\n");
Print("############################################################\n");

## candidate commutator words in F(x,y), letters 1=x,2=y (matching srcWord convention)
UVcands := [
  rec(name:="[x,y] vs 1", U:=[1,2,-1,-2], V:=[]),
  rec(name:="[x,y^2] vs 1", U:=[1,2,2,-1,-2,-2], V:=[]),
  rec(name:="[x^2,y] vs 1", U:=[1,1,2,-1,-1,-2], V:=[]),
  rec(name:="[[x,y],x] vs 1", U:=[1,2,-1,-2,1,-2,1,-1,-2,-1], V:=[]),
  rec(name:="[[x,y],y] vs 1", U:=[1,2,-1,-2,2,-2,-1,2,-1,-2], V:=[])
];;

## all 10 (x,y) context pairs, combined: 5 hex (Q,Pi) + 5 pentagon (Q,Pi)
allContextsQ := Concatenation(hexQpairs, pentQpairs);;
allContextsPi := Concatenation(hexPipairs, pentPipairs);;

evalPrep := [];;
for cand in UVcands do
  allMatch := true;;
  for ci in [1..10] do
    uQ := D972Q3EvalGroupWord(cand.U, allContextsQ[ci]);;
    vQ := D972Q3EvalGroupWord(cand.V, allContextsQ[ci]);;
    uPi := D972Q3EvalGroupWord(cand.U, allContextsPi[ci]);;
    vPi := D972Q3EvalGroupWord(cand.V, allContextsPi[ci]);;
    if uQ<>vQ or uPi<>vPi then allMatch := false;; fi;
  od;
  Print("  ", cand.name, " : rho_o(U)=rho_o(V) for all 10 contexts ? ", allMatch, "\n");
  Add(evalPrep, rec(name:=cand.name, roof_substitute_condition_holds:=allMatch));;
od;

Print("\nD972_EP_DEL_V3_EVALPREP_DONE\n");
QUIT;
