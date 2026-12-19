BuildAff := function(n)
  local g, t, u, G;
  g := PrimitiveRootMod(n);;
  t := PermList(List([0..n-1], x -> ((x+1) mod n) + 1));;
  u := PermList(List([0..n-1], x -> ((g*x) mod n) + 1));;
  G := Group(t, u);;
  return rec(n:=n, g:=g, t:=t, u:=u, G:=G);;
end;;

aff9 := BuildAff(9);;
aff3 := BuildAff(3);;
G9 := DirectProduct(aff9.G, CyclicGroup(2));;
G3 := DirectProduct(aff3.G, CyclicGroup(2));;
Print("G9 built, size=", Size(G9), "\n");
Print("G3 built, size=", Size(G3), "\n");

emb9_1 := Embedding(G9, 1);;  emb9_2 := Embedding(G9, 2);;
t9img := Image(emb9_1, aff9.t);;  u9img := Image(emb9_1, aff9.u);;
Print("t9img family: ", FamilyObj(t9img), "\n");
c2gens := GeneratorsOfGroup(CyclicGroup(2));;
Print("c2gens = ", c2gens, "\n");
c9img := Image(emb9_2, c2gens[1]);;
Print("c9img = ", c9img, "\n");

emb3_1 := Embedding(G3, 1);;  emb3_2 := Embedding(G3, 2);;
t3img := Image(emb3_1, aff3.t);;  u3img := Image(emb3_1, aff3.u);;
c3img := Image(emb3_2, c2gens[1]);;
Print("t3img=", t3img, " u3img=", u3img, " c3img=", c3img, "\n");

g9mod3 := aff9.g mod 3;;
kFound := fail;;
for kk in [0..1] do
  if PowerMod(aff3.g, kk, 3) = g9mod3 then kFound := kk; break; fi;
od;
Print("kFound = ", kFound, "\n");
u9targetImg := u3img^kFound;;
Print("u9targetImg = ", u9targetImg, "\n");

Print("attempting hom construction...\n");
R9to3 := GroupHomomorphismByImages(G9, G3, [t9img, u9img, c9img], [t3img, u9targetImg, c3img]);;
Print("R9to3 = ", R9to3, "\n");
QUIT;
