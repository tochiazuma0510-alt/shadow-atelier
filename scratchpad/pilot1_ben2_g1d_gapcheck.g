# PILOT-1 ben2 -- G1-d closing leg: GAP re-imports Julia's composed permutation, confirms
# equality with GAP's own native computation of sigma_inf*sigma_1*sigma_0 as PermGroup elements.
LogTo();
if LoadPackage("json") <> true then Error("json package unavailable"); fi;

lam1 := PermList([2,6,5,4,1,9,7,3,8]);;
lam2 := PermList([6,4,7,2,8,1,3,5,9]);;
lam3 := PermList([8,6,5,2,7,4,3,9,1]);;

nativeProd := lam3*lam2*lam1;;   # GAP native compose (i^(ab)=(i^a)^b), matches left_to_right convention
Print("GAP native lam3*lam2*lam1 = ", nativeProd, "   is identity ? ", nativeProd = (), "\n");

roundtrip := JsonStringToGap(StringFile("scratchpad/pilot1_ben2_g1d_export.json"));;
juliaProdList := List(roundtrip.prod_julia, Int);;
juliaProdPerm := PermList(juliaProdList);;
Print("Julia round-trip result (as GAP perm) = ", juliaProdPerm, "\n");

matchOk := (juliaProdPerm = nativeProd);;
Print("GAP native == Julia round-trip (as GAP permutation objects) ? ", matchOk, "\n");
Print("[G1-d] PASS : ", matchOk and (nativeProd = ()), "\n");
Print("DONE\n");
QUIT;
