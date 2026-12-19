Read("search/gaplib_common.g");
Read("search/probe/wac_v1/gap_output_prelude.g");
if LoadPackage("nq") <> true then Error("nq load failed"); fi;

F := FreeGroup("x","y");;
xx := F.1;; yy := F.2;;
G := F / [xx^3, yy^3];;

for cl in [1,2,3,4] do
  epi := NqEpimorphismNilpotentQuotient(G, cl);;
  Q := Range(epi);;
  Print("class<=", cl, " (G/gamma_", cl+1, "): |Q|=", Size(Q), "\n");
od;
Print("ALL_DONE\n");
