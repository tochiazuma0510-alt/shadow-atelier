## Cross-check |(C3*C3)/gamma_4| via ANUPQ p-quotient algorithm (p=3, class 3)
## independent of the nq package's method used in mirror_all_432_486_probe.g
Read("search/gaplib_common.g");
Read("search/probe/wac_v1/gap_output_prelude.g");

if LoadPackage("anupq") <> true then
  Error("Failed to load GAP package anupq");
fi;

F := FreeGroup("x","y");;
xx := F.1;; yy := F.2;;
G := F / [xx^3, yy^3];;

pq := PQuotient(G, 3, 3);;   # p=3, class 3 -- gives G/gamma_4 as a 3-group
                              # (valid here since all generators + all lower
                              # central factors of C3*C3 are 3-torsion)
ordPQ := Size(PqEpimorphism(pq)!.Range);;
Print("|(C3*C3)/gamma_4| via ANUPQ PQuotient(p=3,class=3) = ", Size(Image(PqEpimorphism(pq))), "\n");
Print("ALL_DONE\n");
