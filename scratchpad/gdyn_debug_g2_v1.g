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

C2gen := (1,2);;
hom1 := GroupHomomorphismByImages(G, Group(C2gen), [Xg,Yg], [C2gen, ()]);;
H1 := Kernel(hom1);;

g1a := Xg^2;;  t1a := Xg;;
g1b := Yg;;     t1b := Yg;;
g1c := Xg*Yg*Xg^-1;;  t1c := Identity(G);;

## find an fp presentation of H1 in terms of g1a,g1b,g1c and test the relators against t1a,t1b,t1c
iso := IsomorphismFpGroupByGenerators(H1, [g1a,g1b,g1c]);;
Fp := Image(iso);;
relators := RelatorsOfFpGroup(Fp);;
Print("num relators = ", Length(relators), "\n");
fgens := FreeGeneratorsOfFpGroup(Fp);;
Print("checking each relator against target images...\n");
badcount := 0;;
for i in [1..Length(relators)] do
  rel := relators[i];;
  ## evaluate rel as a word in g1a,g1b,g1c (should give identity in G, sanity)
  wLHS := MappedWord(rel, fgens, [g1a,g1b,g1c]);;
  wRHS := MappedWord(rel, fgens, [t1a,t1b,t1c]);;
  if wLHS <> Identity(G) then
    Print("  relator ", i, " sanity FAIL: does not evaluate to identity on generators themselves!\n");
  fi;
  if wRHS <> Identity(G) then
    badcount := badcount + 1;;
    if badcount <= 5 then
      Print("  relator ", i, " VIOLATED by target images: rel=", rel, "  image=", wRHS, "\n");
    fi;
  fi;
od;
Print("total relators violated by target assignment = ", badcount, " / ", Length(relators), "\n");
QUIT;
