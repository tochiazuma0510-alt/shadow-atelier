LoadPackage("lins");;
Read("search/gaplib_common.g");;
Read("search/week3-battery-common.g");;
F := FreeGroup("s1","s2");;
s1f := F.1;; s2f := F.2;;
B3 := F / [ s1f*s2f*s1f*(s2f*s1f*s2f)^-1 ];;
s1 := B3.1;; s2 := B3.2;;
S3 := SymmetricGroup(3);;
g3 := MakeGn(3);;

gr := LowIndexNormalSubgroupsSearchForIndex(B3, 1944, infinity);;
subs := ComputedNormalSubgroups(gr);;
Print("count(index=1944 exact)=", Length(subs), "\n");

rhoOKcount := 0;;
for i in [1..Length(subs)] do
  H := Grp(subs[i]);;
  nat := NaturalHomomorphismByNormalSubgroup(B3, H);;
  Q := Image(nat);;
  b1 := Image(nat, s1);;
  b2 := Image(nat, s2);;
  rhoOK := GroupHomomorphismByImages(Q, S3, [b1,b2], [(1,2),(2,3)]) <> fail;;
  if rhoOK then rhoOKcount := rhoOKcount+1; fi;
  Print("cand ", i, " |Q|=", Size(Q), " rhoOK=", rhoOK, "\n");
od;
Print("total factoring through PB3 (rho ok) = ", rhoOKcount, " / ", Length(subs), "\n");
Print("PROBE6_DONE\n");
QUIT;
