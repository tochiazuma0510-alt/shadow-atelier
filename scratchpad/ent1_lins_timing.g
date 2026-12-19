## scratchpad/ent1_lins_timing.g -- lins のスケーリング感触を掴む予備計測。
## commit しない。ENT-1 本探索の前に、B3 上の LowIndexNormalSubgroupsSearchForIndex
## がどの指数まで現実的時間で終わるかを見る。
LoadPackage("lins");;
F := FreeGroup("s1","s2");;
s1 := F.1;; s2 := F.2;;
B3 := F / [ s1*s2*s1*(s2*s1*s2)^-1 ];;

for idx in [ 6, 12, 24, 48, 108, 216, 324, 648, 972, 1296, 1944 ] do
  t0 := Runtime();;
  gr := LowIndexNormalSubgroupsSearchForIndex(B3, idx, infinity);;
  t1 := Runtime();;
  cn := ComputedNormalSubgroups(gr);;
  Print("index=", idx, "  count=", Length(cn), "  time_ms=", t1-t0, "\n");
od;
Print("TIMING_DONE\n");
QUIT;
