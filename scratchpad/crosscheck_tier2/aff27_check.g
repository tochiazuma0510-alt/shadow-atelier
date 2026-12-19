BuildAff := function(n)
  local g, t, u, G;
  g := PrimitiveRootMod(n);;
  t := PermList(List([0..n-1], x -> ((x+1) mod n) + 1));;
  u := PermList(List([0..n-1], x -> ((g*x) mod n) + 1));;
  G := Group(t, u);;
  return rec(n:=n, g:=g, t:=t, u:=u, G:=G);;
end;;
aff27 := BuildAff(27);;
G27 := DirectProduct(aff27.G, CyclicGroup(2));;
Print("|G27|=", Size(G27), " (expect 972)\n");
phi := FrattiniSubgroup(G27);;
Print("|Phi|=", Size(phi), " (v3 shadow-composition gave 27)\n");
q := G27/phi;;
Print("|X/Phi|=", Size(q), " IdGroup=", IdGroup(q), " (v3 gave 36, [36,12])\n");
QUIT;
