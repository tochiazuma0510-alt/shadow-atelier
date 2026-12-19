## G_link stress test (calibration on the KNOWN factor X1 = GT(K^(9)) = Aff(Z/9) x C2)
pts := [0..8];;
aff := function(a,b) return PermList(List(pts, t -> ((a*t+b) mod 9)+1)); end;;
A := Group([ aff(1,1), aff(2,0) ]);;
Print("|Aff(Z/9)| = ", Size(A), "\n");
G := DirectProduct(A, CyclicGroup(IsPermGroup,2));;
e1 := Embedding(G,1);; e2 := Embedding(G,2);;
Print("|X1 model| = ", Size(G), "  (expect 108)\n");
## chi_vir = (a-part); kernel N = translations x C2, order 18
N := ClosureGroup( Image(e2), Image(e1, aff(1,1)) );;
Print("|ker chi| = ", Size(N), "  normal? ", IsNormal(G,N), "\n");
q := NaturalHomomorphismByNormalSubgroup(G,N);;
Print("G/ker chi = ", StructureDescription(Image(q)), "\n");
Aut := AutomorphismGroup(G);;
Print("|Aut(X1)| = ", Size(Aut), "\n");
Inn := InnerAutomorphismsAutomorphismGroup(Aut);;
Print("|Inn(X1)| = ", Size(Inn), "  |Out| = ", Size(Aut)/Size(Inn), "\n");
gg := GeneratorsOfGroup(G);;
chiStab := Filtered(Elements(Aut), a -> ForAll(gg, g -> Image(q, Image(a,g)) = Image(q,g)));;
Print("|Stab_Aut(chi)| = ", Length(chiStab), "\n");
S := Subgroup(Aut, chiStab);;
Print("chiStab structure = ", StructureDescription(S), "\n");
Print("Inn <= chiStab ? ", IsSubgroup(S, Inn), "\n");
if IsSubgroup(S,Inn) then
  Print("|chiStab / Inn| = ", Size(S)/Size(Inn), "\n");
fi;
Print("Z(X1) = ", StructureDescription(Centre(G)), " order ", Size(Centre(G)), "\n");
QUIT_GAP(0);
