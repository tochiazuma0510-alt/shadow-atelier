# Probe: what does GAP's PresentationSubgroup/Tietze machinery expose for
# recovering, for each FINAL (post-simplification) generator of a subgroup
# presentation, an explicit word in the ORIGINAL ambient group's generators?
Read("search/probe/wac_v1/gap_output_prelude.g");

F := FreeGroup("s1","s2","s3");;
s1 := F.1;; s2 := F.2;; s3 := F.3;;
B := F / [ s1*s2*s1*(s2*s1*s2)^-1, s2*s3*s2*(s3*s2*s3)^-1, s1*s3*(s3*s1)^-1 ];;
hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
P := Kernel(hom);;

pres := PresentationSubgroup(B, P);;
Print("Before TzGoGo: gens=", pres!.tietze[TZ_NUMGENS], "\n");
Print("TZ_GENERATORS: ", pres!.tietze[TZ_GENERATORS], "\n");
TzGoGo(pres);;
Print("After TzGoGo: gens=", pres!.tietze[TZ_NUMGENS], "\n");

# Robust route: IsomorphismFpGroup on the concrete subgroup P,
# which should let us go both ways explicitly via Image/PreImagesRepresentative.
Print("Trying IsomorphismFpGroup(P)...\n");
iso := IsomorphismFpGroup(P);;
Pfp := Image(iso);;
Print("Pfp gens=", Length(GeneratorsOfGroup(Pfp)), " rels=", Length(RelatorsOfFpGroup(Pfp)), "\n");
preims := List(GeneratorsOfGroup(Pfp), x -> PreImagesRepresentative(iso, x));;
Print("First preimage (word in s1,s2,s3): ", preims[1], "\n");
Print("PREIMAGES_ALL: ", preims, "\n");

Print("TZCHECK_DONE\n");
