LoadPackage("lins");
F := FreeGroup("a", "b");
a := F.1;; b := F.2;;
rel := a * b * a * (b * a * b)^-1;
B3 := F / [rel];
gr := LowIndexNormalSubgroupsSearch(B3, 24);
nodes := ComputedNormalSubgroups(gr);
for i in [2 .. 5] do
    nd := nodes[i];
    N := Grp(nd);
    Print("--- i=", i, " index=", Index(nd), " ---\n");
    Q := FactorGroup(B3, N);
    Print("Q order = ", Order(Q), " struct=", StructureDescription(Q), " abinv=", AbelianInvariants(Q), "\n");
od;
QUIT;
