# GAP cross-check of d = |gamma2(P)/gamma3(P)| for the C2 windows.
# paper word "AB"  <->  GAP  B*A   (規約 W-1).  paper [x,y] <-> GAP Comm(Y,X).

MakeXY := function(n)
  local r, s, rs, mk, X, Y;
  r := PermList(Concatenation(List([1..n-1], i -> i+1), [1]));
  s := PermList(List([1..n], i -> ((n - (i-1)) mod n) + 1));
  if s*r*s^-1 <> r^-1 then Error("dihedral relation failed"); fi;
  rs := s*r;                       # paper product "r s" = GAP s*r
  mk := function(p0, p1, p2)
    local l, i;
    l := [];
    for i in [1..n] do l[i] := i^p0; od;
    for i in [1..n] do l[n+i] := n + i^p1; od;
    for i in [1..n] do l[2*n+i] := 2*n + i^p2; od;
    return PermList(l);
  end;
  X := mk(r, s, s);
  Y := mk(rs, r, rs);
  return [X, Y];
end;

Report := function(name, X, Y)
  local P, g2, g3, d, cbar, hom, dc;
  P  := Group(X, Y);
  g2 := DerivedSubgroup(P);
  g3 := CommutatorSubgroup(P, g2);
  d  := Size(g2)/Size(g3);
  cbar := Comm(Y, X);
  hom := NaturalHomomorphismByNormalSubgroup(g2, g3);
  dc := Order(Image(hom, cbar));
  Print(name, "  |P|=", Size(P), " |g2|=", Size(g2), " |g3|=", Size(g3),
        "  d=", d, "  ord([x,y] mod g3)=", dc,
        "  cyclic_by_xy=", dc = d,
        "  ord(x)=", Order(X), " ord(y)=", Order(Y), "\n");
  return [P, g2, g3, d, cbar];
end;

for n in [3,4,5,6,7,8,9,10,11,12,16,20,24,32,36] do
  xy := MakeXY(n);
  Report(Concatenation("K^(", String(n), ")"), xy[1], xy[2]);
od;

Print("\n");
XA := (1,3,2,4,5);; YA := (1,3,4,5,2);;
Print("A5-CONV  X^-1*Y = ", XA^-1*YA, "   (expect (1,2,4))\n");
Report("N_A(A5)", XA, YA);

Print("\n# Q8 reference\n");
Q := QuaternionGroup(IsPermGroup, 8);;
gg := GeneratorsOfGroup(Q);;
Report("Q8", gg[1], gg[2]);
QUIT;
