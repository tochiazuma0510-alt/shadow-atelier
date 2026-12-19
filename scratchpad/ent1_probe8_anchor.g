## Anchor check: does the lins-based filter reproduce K^(3) itself (index 648
## normal-in-B3 subgroup, PB3/K^(3) ~= G3 directly, kernel order 1) uniquely?
LoadPackage("lins");;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
F := FreeGroup("s1","s2");;
s1f := F.1;; s2f := F.2;;
B3 := F / [ s1f*s2f*s1f*(s2f*s1f*s2f)^-1 ];;
s1 := B3.1;; s2 := B3.2;;
S3 := SymmetricGroup(3);;
g3 := MakeGn(3);;

gr := LowIndexNormalSubgroupsSearchForIndex(B3, 648, infinity);;
subs := ComputedNormalSubgroups(gr);;
Print("count(index=648 exact)=", Length(subs), "\n");

hitcount := 0;;
for i in [1..Length(subs)] do
  H := Grp(subs[i]);;
  nat := NaturalHomomorphismByNormalSubgroup(B3, H);;
  Q := Image(nat);;
  b1 := Image(nat, s1);;
  b2 := Image(nat, s2);;
  rhoHom := GroupHomomorphismByImages(Q, S3, [b1,b2], [(1,2),(2,3)]);;
  if rhoHom = fail then continue; fi;
  xb := b1^2;; yb := b2^2;; cb := (b1*b2*b1)^2;;
  PB3img := Group(xb, yb, cb);;
  if Size(PB3img) <> 108 then continue; fi;
  isoHom := GroupHomomorphismByImages(PB3img, g3.G, [xb,yb,cb], [g3.x,g3.y,Identity(g3.G)]);;
  if isoHom = fail then continue; fi;
  isIso := Size(Kernel(isoHom)) = 1 and Image(isoHom) = g3.G;;
  if isIso then
    hitcount := hitcount + 1;
    Print("MATCH at cand ", i, ": this is (candidate for) K^(3) itself. |Q(=B3/H)|=", Size(Q), "\n");
  fi;
od;
Print("total K^(3)-matching candidates at index 648 = ", hitcount, "\n");
Print("ANCHOR_DONE\n");
QUIT;
