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
  ord := Size(PB3img);;
  Print("cand ", i, ": |PB3img|=", ord);
  if ord <> 324 then Print("\n"); continue; fi;
  k3hom := GroupHomomorphismByImages(PB3img, g3.G, [xb,yb,cb], [g3.x,g3.y,Identity(g3.G)]);;
  if k3hom = fail then
    Print("  K3hom=fail\n"); continue;
  fi;
  ker := Kernel(k3hom);;
  imgOK := Image(k3hom) = g3.G;;
  Print("  K3hom OK, |ker|=", Size(ker), " onto=", imgOK);
  if Size(ker) <> 3 or not imgOK then Print("\n"); continue; fi;
  # splitting test: does PB3img have a subgroup of order 108 meeting ker trivially?
  ccs := ConjugacyClassesSubgroups(PB3img);;
  splitFound := false;;
  for cc in ccs do
    rep := Representative(cc);;
    if Size(rep) = 108 and Size(Intersection(rep, ker)) = 1 then
      splitFound := true;
      break;
    fi;
  od;
  Print("  SPLIT=", splitFound, "\n");
od;
Print("PROBE7_DONE\n");
QUIT;
