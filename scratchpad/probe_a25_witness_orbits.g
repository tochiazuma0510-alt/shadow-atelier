a_images := [ 21, 7, 23, 5, 4, 22, 2, 20, 17, 18, 15, 24, 13, 25, 11, 19, 9, 10, 16, 8, 1, 6, 3, 12, 14 ];;
b_images := [ 20, 6, 22, 4, 3, 23, 1, 21, 16, 19, 14, 25, 12, 24, 10, 18, 8, 9, 15, 7, 17, 5, 2, 11, 13 ];;
a1 := PermList(a_images);;
b1 := PermList(b_images);;
G := Group(a1,b1);;
Print("orbits=", SortedList(List(Orbits(G,[1..25]),Length)), "\n");
Print("transitive=", IsTransitive(G,[1..25]), "\n");
if IsTransitive(G,[1..25]) then
  Print("2transitive=", IsPrimitive(G,[1..25]), " (primitive, not nec 2-trans)\n");
  Print("size=", Size(G), "\n");
fi;
QUIT;
