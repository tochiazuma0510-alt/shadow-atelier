Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

t0 := Runtime();;
g27rec := MakeGn(27);;
G27 := g27rec.G;; x27 := g27rec.x;; y27 := g27rec.y;; r27 := g27rec.r;; s27 := g27rec.s;;
Print("|G27|=", Size(G27), " time_ms=", Runtime()-t0, "\n");

t0 := Runtime();;
P27 := DerivedSubgroup(G27);;
Print("|[G27,G27]|=", Size(P27), " time_ms=", Runtime()-t0, "\n");

## S4 side (from earlier task)
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;
Print("ord(Xperm_S4)=", Order(Xperm_S4), " ord(Yperm_S4)=", Order(Yperm_S4), "\n");

## build the combined degree-90 permutation representation of F2 -> G27 x PSL(2,8)
Xcomb := PermList(Concatenation(List([1..81], j -> j^x27), List([1..9], j -> 81 + j^Xperm_S4)));;
Ycomb := PermList(Concatenation(List([1..81], j -> j^y27), List([1..9], j -> 81 + j^Yperm_S4)));;
Print("Xcomb well-defined degree 90 perm: ", Xcomb <> fail, "\n");

t0 := Runtime();;
Gcomb := Group(Xcomb, Ycomb);;
sizeComb := Size(Gcomb);;
t1 := Runtime();;
Print("|F2/K1_F2| (combined image order) = ", sizeComb, " (expect 6613488) time_ms=", t1-t0, "\n");
Print("SANITY_GATE_PASS = ", sizeComb = 6613488, "\n");

Print("D972_K1_PROBE_V1_DONE\n");
QUIT;
