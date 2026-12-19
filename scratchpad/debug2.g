LoadPackage("lins");
F := FreeGroup("a", "b");
a := F.1;; b := F.2;;
rel := a * b * a * (b * a * b)^-1;
B3 := F / [rel];
ga := B3.1;; gb := B3.2;;
Print("B3 built ok\n");
t0 := Runtime();
gr := LowIndexNormalSubgroupsSearch(B3, 24);
t1 := Runtime();
Print("search done, elapsed ms=", t1-t0, "\n");
nodes := ComputedNormalSubgroups(gr);
Print("num nodes = ", Length(nodes), "\n");
for nd in nodes do
    Print("index = ", Index(nd), "\n");
od;
QUIT;
