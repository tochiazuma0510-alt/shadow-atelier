a1 := ( 2,11)( 3, 8)( 4, 5)( 6, 7)( 9,10);;
b1 := ( 1, 9,11)( 2,10, 8)( 3, 7, 5);;
G := Group(a1,b1);;
Print("size = ", Size(G), "\n");
Print("A11 size = ", Size(AlternatingGroup(11)), "\n");
Print("is subgroup of A11 (even perms)? ", SignPerm(a1), " ", SignPerm(b1), "\n");
Print("transitive? ", IsTransitive(G, [1..11]), "\n");
Print("primitive? ", IsPrimitive(G, [1..11]), "\n");
QUIT;
