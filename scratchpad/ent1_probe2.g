## scratchpad/ent1_probe2.g -- ENT-1 候補の中身を覗く(本番前の設計確認・commitしない)
LoadPackage("lins");;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;

F := FreeGroup("s1","s2");;
s1 := F.1;; s2 := F.2;;
B3 := F / [ s1*s2*s1*(s2*s1*s2)^-1 ];;
S3 := SymmetricGroup(3);;
g3 := MakeGn(3);;
Print("|G3|=", Size(g3.G), "\n");

t0 := Runtime();;
gr := LowIndexNormalSubgroupsSearchForIndex(B3, 1944, infinity);;
Print("search time_ms=", Runtime()-t0, "\n");
subs := List(gr);;
Print("num candidates (index=1944) = ", Length(subs), "\n");

for i in [1..Length(subs)] do
  Nprime := subs[i];;
  Q := B3 / Nprime;;
  Print("-- cand ", i, "  |Q|=", Size(Q), "\n");
od;
Print("PROBE2_DONE\n");
QUIT;
