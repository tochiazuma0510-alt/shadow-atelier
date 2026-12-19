# quick probe: build Aff(Z/n) as permutation group on n points, verify order
BuildAff := function(n)
  local g, images, i, t, u, G;
  g := PrimitiveRootMod(n);;
  if g = fail then Error("no primitive root mod ", n); fi;
  t := PermList(List([0..n-1], x -> ((x+1) mod n) + 1));;
  u := PermList(List([0..n-1], x -> ((g*x) mod n) + 1));;
  G := Group(t, u);;
  return rec(n:=n, g:=g, t:=t, u:=u, G:=G);;
end;;

a81 := BuildAff(81);;
Print("Aff(Z/81): |G| = ", Size(a81.G), " (expect 81*phi(81)=", 81*54, ")\n");
a125 := BuildAff(125);;
Print("Aff(Z/125): |G| = ", Size(a125.G), " (expect 125*phi(125)=", 125*100, ")\n");
QUIT;
