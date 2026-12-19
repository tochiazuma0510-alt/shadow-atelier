## MIRROR-ALL 432/486 closure -- two quick measurements requested by mathematician
## (1) ord(sigma1 N) in B3/N for the index 432 and 486 census windows (both members)
## (2) |(C3*C3)/gamma_4| -- order of free-product C3*C3 modulo 4th lower central term
Read("search/gaplib_common.g");
Read("search/probe/wac_v1/gap_output_prelude.g");

BF3 := FreeGroup("a", "b");;
ga := BF3.1;;  gb := BF3.2;;
brel := ga * gb * ga * (gb * ga * gb)^-1;;
B3 := BF3 / [brel];;
ga := B3.1;;  gb := B3.2;;
a := ga;;  b := gb;;

Read("search/twin_witness_l2_data_v1_generated.g");   # defines L2Pairs

EvalWordB3 := function(wordStr) return EvalString(wordStr); end;;

Print("\n=== (1) ord(sigma1 N) for index 432 and 486 windows ===\n");
for pr in L2Pairs do
  if pr.index = 432 or pr.index = 486 then
    for lbl in ["A", "B"] do
      if lbl = "A" then words := pr.A; uid := pr.A_uid; else words := pr.B; uid := pr.B_uid; fi;
      gens := List(words, EvalWordB3);;
      Nsub := Subgroup(B3, gens);;
      hm := NaturalHomomorphismByNormalSubgroup(B3, Nsub);;
      Q := Image(hm);;
      qa := ImageElm(hm, ga);;
      ordQ := Size(Q);;
      ordSigma1 := Order(qa);;
      Print("  index=", pr.index, " member=", lbl, " uid=", uid,
            " |B3/N|=", ordQ, " ord(sigma1 N)=", ordSigma1, "\n");
    od;
  fi;
od;

Print("\n=== (2) |(C3*C3)/gamma_4| ===\n");
if LoadPackage("nq") <> true then
  Error("Failed to load GAP package nq");
fi;
FreeC3C3 := FreeGroup("x","y");;
xx := FreeC3C3.1;; yy := FreeC3C3.2;;
GC3C3 := FreeC3C3 / [xx^3, yy^3];;   # C3 * C3 (free product presentation)
Print("Presentation built: <x,y | x^3, y^3>\n");

nqEpi := NqEpimorphismNilpotentQuotient(GC3C3, 3);;   # class-3 quotient = G/gamma_4
Qnilp := Range(nqEpi);;
ordQnilp := Size(Qnilp);;
Print("|(C3*C3)/gamma_4| (class-3 quotient via nq package) = ", ordQnilp, "\n");

Print("ALL_DONE\n");
