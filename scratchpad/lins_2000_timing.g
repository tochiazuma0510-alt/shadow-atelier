## scratchpad/lins_2000_timing.g -- timing probe for LINS at bound=2000 (裁定805 [4] LINS-2000
## resource gate: 2h/4GB check before committing to the real run).
Read("search/gaplib_common.g");
Read("search/probe/wac_v1/gap_output_prelude.g");

BF3 := FreeGroup("a", "b");;
aa := BF3.1;;  bb := BF3.2;;
brel := aa * bb * aa * (bb * aa * bb)^-1;;
B3 := BF3 / [brel];;

t0 := GAPLIB_WallElapsedMs();;
if LoadPackage("lins") <> true then
  Error("Failed to load GAP package LINS.");
fi;
gr := LowIndexNormalSubgroupsSearch(B3, 2000);;
nodes := ComputedNormalSubgroups(gr);;
t1 := GAPLIB_WallElapsedMs();;
Print("bound=2000 nodes=", Length(nodes), " elapsed_ms=", t1-t0, "\n");
QUIT;
