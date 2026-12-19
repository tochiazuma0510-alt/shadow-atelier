Read("search/gaplib_common.g");;
F := FreeGroup("a","b");;
B3 := F / [F.1*F.2*F.1*(F.2*F.1*F.2)^-1];;
if LoadPackage("lins") <> true then Error("no lins"); fi;;
for bnd in [100, 300, 600] do
  t0 := GAPLIB_WallElapsedMs();;
  S := LowIndexNormalSubgroupsSearch(B3, bnd);;
  N := ComputedNormalSubgroups(S);;
  Print("LINS bound=", bnd, " nodes=", Length(N), " ms=", GAPLIB_WallElapsedMs()-t0, "\n");;
od;;
Print("ALL_DONE\n");;
