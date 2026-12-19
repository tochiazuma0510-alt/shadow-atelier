out := "C:/Users/81905/Desktop/shadow-atelier/scratchpad/pilot2_ben6_f1_groups_out.txt";;
PrintTo(out, "");
psl := PSL(2,8);;
pgl := PGammaL(2,8);;
AppendTo(out, "PSL(2,8) order ", Size(psl), "   PGammaL(2,8) order ", Size(pgl), "\n");
AppendTo(out, "--- degree-9 transitive groups with 7 dividing the order ---\n");
for i in [1..NrTransitiveGroups(9)] do
  g := TransitiveGroup(9,i);
  if Size(g) mod 7 = 0 then
    AppendTo(out, "  9T",i," order ",Size(g),
      "  isoPSL28=", Size(g)=504 and IsomorphismGroups(g,psl)<>fail,
      "  isoPGammaL28=", Size(g)=1512 and IsomorphismGroups(g,pgl)<>fail, "\n");
  fi;
od;
x2 := PermList([2,9,5,8,4,7,1,6,3]);;
y2 := PermList([3,4,8,9,2,1,5,7,6]);;
G := Group(x2,y2);;
AppendTo(out, "target G  order ",Size(G),"  9T id ",TransitiveIdentification(G),"\n");
NN := Normalizer(SymmetricGroup(9),G);;
AppendTo(out, "N_S9(G)   order ",Size(NN),"  9T id ",TransitiveIdentification(NN),"\n");
AppendTo(out, "N is PGammaL(2,8): ", IsomorphismGroups(NN,pgl)<>fail, "\n");
AppendTo(out, "N inside A9: ", IsSubgroup(AlternatingGroup(9), NN), "\n");
AppendTo(out, "cycle types in G: ", Set(List(ConjugacyClasses(G), c -> CycleStructurePerm(Representative(c)))), "\n");
AppendTo(out, "DONE\n");
QUIT;
