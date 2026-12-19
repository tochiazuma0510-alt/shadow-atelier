A6 := AlternatingGroup(6);;
AutA6 := AutomorphismGroup(A6);;
Print("|Aut(A6)|=", Size(AutA6), " struct=", StructureDescription(AutA6), "\n");
InnA6 := InnerAutomorphismsAutomorphismGroup(AutA6);;
Print("|Inn(A6)|=", Size(InnA6), "\n");
subs720 := Filtered(AllSubgroups(AutA6), s -> Size(s) = 720 and IsSubset(s, InnA6));;
Print("num order-720 subgroups containing Inn(A6): ", Length(subs720), "\n");
for s in subs720 do
  Print("  id=", IdGroup(s), " struct=", StructureDescription(s), "\n");
od;
QUIT;
