# CONNECT ben2 -- GAP run-time witness for the dihedral window (ruling 1814).
# Reads the producer's own helpers and prints the block-1 generators of MakeGn(9)
# plus the D9 normal-form coordinates the census key uses.  Nothing is asserted
# here that is not printed.
Read("search/week3-battery-common.g");;

rs := MakeDn(9);;  r := rs[1];;  s := rs[2];;
Print("MakeDn(9): r = ", r, "   s = ", s, "\n");
Print("  order(r) = ", Order(r), "  order(s) = ", Order(s),
      "  s*r*s^-1 = r^-1 : ", s*r*s^-1 = r^-1, "\n");
Print("  r as image list = ", ListPerm(r,9), "\n");
Print("  s as image list = ", ListPerm(s,9), "\n");

g9 := MakeGn(9);;
x9 := g9.x;;  y9 := g9.y;;
BR := function(perm, offset, size)
  local images, j;
  images:=[];
  for j in [1..size] do images[j]:=(offset+j)^perm-offset; od;
  return PermList(images);
end;;
xb := BR(x9,0,9);;  yb := BR(y9,0,9);;  zb := (yb*xb)^-1;;
Print("MakeGn(9) block 1:  x -> ", ListPerm(xb,9), "   y -> ", ListPerm(yb,9), "\n");
Print("  x block1 = r        : ", xb = r, "\n");
Print("  y block1 = s*r      : ", yb = s*r, "   ( = r*s ? ", yb = r*s, " )\n");
Print("  z := (y*x)^-1       = ", ListPerm(zb,9), "  order ", Order(zb), "\n");
Print("  z*y*x = id          : ", zb*yb*xb = (), "\n");
Print("  cycle types x,y,z   : ", CycleStructurePerm(xb), " ", CycleStructurePerm(yb),
      " ", CycleStructurePerm(zb), "\n");
Print("  |<x,y>| block1      = ", Size(Group(xb,yb)), "\n");
Print("  block 2:  x -> ", ListPerm(BR(x9,9,9),9), "  y -> ", ListPerm(BR(y9,9,9),9), "\n");
Print("  block 3:  x -> ", ListPerm(BR(x9,18,9),9), "  y -> ", ListPerm(BR(y9,18,9),9), "\n");

D9Coord := function(perm)
  local a,e;
  for a in [0..8] do for e in [0..1] do
    if perm = r^a*s^e then return [a,e]; fi;
  od; od;
  return fail;
end;;
Print("D972D9Coordinates-style normal form:  r -> ", D9Coord(r), "  s -> ", D9Coord(s),
      "  y_block1 -> ", D9Coord(yb), "  z -> ", D9Coord(zb), "\n");

# the (star)_dih solve, done independently in GAP for chi = 19 (the measurement value)
S9 := SymmetricGroup(9);;
SH := r;;  INVL := s;;
L := SH^5;;
Print("mirror pin: #{g in S9 : x^g = x^-1 and y^g = y^-1} = ",
      Number(Elements(S9), g -> xb^g = xb^-1 and yb^g = yb^-1), "\n");
Print("L pin (i) count = ", Number(Elements(S9), g -> SH^g = xb),
      "   (i)+(ii) count = ",
      Number(Elements(S9), g -> SH^g = xb and INVL^g = yb), "\n");
Print("L = SH^5 satisfies both pins : ", SH^L = xb and INVL^L = yb, "\n");
res := [];;
for e in [0..8] do
  rho := L^-1 * PermList(List([1..9], j -> ((19*(j-1) - e) mod 9) + 1)) * L;;
  rhs := yb^rho;;
  Append(res, [First(List([0..8], a -> r^a), pi -> pi*yb*pi^-1 = rhs)]);
od;
Print("(star)_dih chi=19 dir1 readingB: pi(e) = ", List(res, p -> D9Coord(p)[1]), "\n");
Print("   (expected d_00 = e = [0..8])\n");
QUIT_GAP(0);
