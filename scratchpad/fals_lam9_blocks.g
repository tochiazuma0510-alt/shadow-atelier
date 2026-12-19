# falsifier: passport を実現する各群のブロック系(ノート §4.1 の「(3,.)(9,2)」の判別力)
deg := 18;;
cyc := function(p) return SortedList(List(Cycles(p,[1..deg]), Length)); end;;
tX := [18];; tY := [1,1,2,2,2,2,2,2,2,2];;
hits := [140,199,233,245,260,417,427,460,468,611];;
for k in hits do
  G := TransitiveGroup(deg,k);
  bs := AllBlocks(G);
  szs := SSortedList(List(bs, b -> Length(b)));
  Print("T", k, "  |G|=", Size(G), "  ブロック長の集合 = ", szs, "\n");
od;
QUIT;
