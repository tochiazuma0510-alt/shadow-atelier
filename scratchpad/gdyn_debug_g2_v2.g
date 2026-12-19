Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
Read("search/week3-battery-common.g");
Read("search/week3-psl-common.g");

g9rec := MakeGn(9);;
G9 := g9rec.G;;  x9 := g9rec.x;;  y9 := g9rec.y;;
Smat := MakeMatGF8(1,0,1,1);;
Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);;
Tperm := MatToPermGF8(Tmat);;
wPerm_S4 := Sperm * Tperm^-1;;
Xperm_S4 := wPerm_S4^2;;
Yperm_S4 := Sperm^-1 * Xperm_S4 * Sperm;;
Swin := Group(Xperm_S4, Yperm_S4);;

Xg := PermList(Concatenation(List([1..27], j -> j^x9), List([1..9], j -> 27 + j^Xperm_S4)));;
Yg := PermList(Concatenation(List([1..27], j -> j^y9), List([1..9], j -> 27 + j^Yperm_S4)));;
G := Group(Xg, Yg);;

Print("Order(x9)=", Order(x9), " Order(y9)=", Order(y9), "\n");
Print("Order(Xperm_S4)=", Order(Xperm_S4), " Order(Yperm_S4)=", Order(Yperm_S4), "\n");
Print("Order(Xg)=", Order(Xg), " Order(Yg)=", Order(Yg), "\n");

C2gen := (1,2);;
hom2 := GroupHomomorphismByImages(G, Group(C2gen), [Xg,Yg], [(), C2gen]);;
H2 := Kernel(hom2);;

g2a := Xg;;             t2a := Xg;;
g2b := Yg*Xg*Yg^-1;;      t2b := Yg;;
g2c := Yg^2;;            t2c := Identity(G);;
Print("Group(g2a,g2b,g2c)=H2 : ", Group(g2a,g2b,g2c) = H2, "\n");

iso2 := IsomorphismFpGroupByGenerators(H2, [g2a,g2b,g2c]);;
Fp2 := Image(iso2);;
relators2 := RelatorsOfFpGroup(Fp2);;
fgens2 := FreeGeneratorsOfFpGroup(Fp2);;
Print("num relators (H2) = ", Length(relators2), "\n");
bad2 := 0;;
for i in [1..Length(relators2)] do
  rel := relators2[i];;
  wLHS := MappedWord(rel, fgens2, [g2a,g2b,g2c]);;
  wRHS := MappedWord(rel, fgens2, [t2a,t2b,t2c]);;
  if wLHS <> Identity(G) then Print("  relator ",i," sanity FAIL\n"); fi;
  if wRHS <> Identity(G) then
    bad2 := bad2+1;;
    if bad2 <= 3 then Print("  relator ",i," violated: rel=",rel,"\n"); fi;
  fi;
od;
Print("total relators violated (H2/psi2) = ", bad2, " / ", Length(relators2), "\n");
QUIT;
