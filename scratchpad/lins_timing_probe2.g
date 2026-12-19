## timing probe only -- not the real census script
BF3 := FreeGroup("a","b");;
aa := BF3.1;; bb := BF3.2;;
brel := aa*bb*aa*(bb*aa*bb)^-1;;
B3 := BF3/[brel];;
if LoadPackage("lins") <> true then Error("no lins"); fi;
t0 := Runtime();;
gr := LowIndexNormalSubgroupsSearch(B3, 2000);;
nodes := ComputedNormalSubgroups(gr);;
t1 := Runtime();;
Print("bound=2000 nodes=", Length(nodes), " ms=", t1-t0, "\n");
