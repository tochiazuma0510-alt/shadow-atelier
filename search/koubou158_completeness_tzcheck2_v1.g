Read("search/probe/wac_v1/gap_output_prelude.g");

F := FreeGroup("s1","s2","s3");;
s1 := F.1;; s2 := F.2;; s3 := F.3;;
B := F / [ s1*s2*s1*(s2*s1*s2)^-1, s2*s3*s2*(s3*s2*s3)^-1, s1*s3*(s3*s1)^-1 ];;
hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
P := Kernel(hom);;
iso := IsomorphismFpGroup(P);;
Pfp := Image(iso);;
gensPfp := GeneratorsOfGroup(Pfp);;
Print("Pfp gens=", Length(gensPfp), " rels=", Length(RelatorsOfFpGroup(Pfp)), "\n");
rels := RelatorsOfFpGroup(Pfp);;
for i in [1..Length(rels)] do
  Print(i, ": ", rels[i], "\n");
od;
Print("TZCHECK2_DONE\n");
