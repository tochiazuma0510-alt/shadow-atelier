## scratchpad/gdyn_stage2_gt_n1_v1.g
## Stage 2 step 2: enumerate GT(N1) for N1 = the 3-fold S3-symmetrized T-kernel window.
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");

A4 := AlternatingGroup(4);;
found := fail;;
for aa in A4 do
  if Order(aa) <> 3 then continue; fi;
  for bb in A4 do
    if Order(bb) <> 3 then continue; fi;
    cc := (aa*bb)^-1;;
    if Order(cc) = 2 and Group(aa,bb) = A4 then
      found := rec(a:=aa,b:=bb,c:=cc);;
      break;;
    fi;
  od;
  if found <> fail then break; fi;
od;
a := found.a;;  b := found.b;;  c := found.c;;

reghom := RegularActionHomomorphism(A4);;
aR := Image(reghom, a);;  bR := Image(reghom, b);;  cR := Image(reghom, c);;

Xcomb := PermList(Concatenation(List([1..12], j-> j^aR), List([1..12], j-> 12+j^bR), List([1..12], j-> 24+j^cR)));;
Ycomb := PermList(Concatenation(List([1..12], j-> j^bR), List([1..12], j-> 12+j^cR), List([1..12], j-> 24+j^aR)));;
G1 := Group(Xcomb, Ycomb);;
Print("|G1| = ", Size(G1), "\n");
Print("Exponent(G1) = ", Exponent(G1), "\n");

D1 := DerivedSubgroup(G1);;
Print("|derived(G1)| = ", Size(D1), "  index=", Index(G1,D1), "\n");
Gab1 := G1/D1;;
Print("G1^ab structure: ", AbelianInvariants(Gab1), "\n");

## Use the existing EnumerateReducedHexagon machinery. qrec = rec(x,y,G) with c not needed
## (that function's zElt is computed internally). charmingSet: try full exponent range to be safe.
qrec1 := rec(x:=Xcomb, y:=Ycomb, G:=G1);;
nOrdTry := Exponent(G1);;
charmingSet1 := [0..nOrdTry-1];;
Print("trying charmingSet size = ", Length(charmingSet1), " (m in [0..", nOrdTry-1, "])\n");

t0 := Runtime();;
res1 := EnumerateReducedHexagon(qrec1, charmingSet1);;
Print("EnumerateReducedHexagon time_ms=", Runtime()-t0, "\n");
Print("candidate_total=", res1.candidate_total, "  dwords_count=", res1.dwords_count, "\n");
Print("h10_fail=", res1.h10_fail, "  h11_fail=", res1.h11_fail, "  generation_fail=", res1.generation_fail, "\n");
Print("|GT(N1)| (shadow_total, RAW before m-dedupe) = ", res1.shadow_total, "\n");

## dedupe by (m mod something, f) -- actually distinct (m,f) pairs with same automorphism should
## be considered once; report raw shadow list size and also the distinct-automorphism count.
distinctAuts := DuplicateFreeList(List(res1.shadows, s -> [s.m mod nOrdTry, s.f]));;
Print("|GT(N1)| distinct (m mod ", nOrdTry, ", f) pairs = ", Length(distinctAuts), "\n");

## save shadows for later stages (write to a data file GAP can re-Read, or just keep in memory
## for a follow-up script -- for now, print full list since G1 order 576 should keep shadow_total small)
Print("\nfull shadow list (m, f as word):\n");
for s in res1.shadows do
  Print("  m=", s.m, "  f_word=", s.word, "\n");
od;

Print("D972_GDYN_STAGE2_GT_N1_V1_DONE\n");
QUIT;
