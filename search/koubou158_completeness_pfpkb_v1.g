Read("search/probe/wac_v1/gap_output_prelude.g");
LoadPackage("kbmag");;

F := FreeGroup("s1","s2","s3");;
Fs1 := F.1;; Fs2 := F.2;; Fs3 := F.3;;
B := F / [ Fs1*Fs2*Fs1*(Fs2*Fs1*Fs2)^-1, Fs2*Fs3*Fs2*(Fs3*Fs2*Fs3)^-1, Fs1*Fs3*(Fs3*Fs1)^-1 ];;
hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);;
P := Kernel(hom);;
iso := IsomorphismFpGroup(P);;
Pfp := Image(iso);;
Print("Pfp gens=", Length(GeneratorsOfGroup(Pfp)), " rels=", Length(RelatorsOfFpGroup(Pfp)), "\n");

Print("Trying KnuthBendix on Pfp...\n");
rws := KBMAGRewritingSystem(Pfp);;
kb := KnuthBendix(rws);;
Print("KB_RESULT=", kb, "\n");
Print("IsConfluent=", IsConfluent(rws), "\n");
Print("PFPKB_DONE\n");
