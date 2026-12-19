BuildAff := function(n)
  local g, t, u, G;
  g := PrimitiveRootMod(n);;
  t := PermList(List([0..n-1], x -> ((x+1) mod n) + 1));;
  u := PermList(List([0..n-1], x -> ((g*x) mod n) + 1));;
  G := Group(t, u);;
  return rec(n:=n, g:=g, t:=t, u:=u, G:=G);;
end;;
aff3 := BuildAff(3);;
XX := DirectProduct(aff3.G, CyclicGroup(2));;
phi := FrattiniSubgroup(XX);;
Xbar := XX/phi;;
Print("|Xbar|=", Size(Xbar), "\n");
classes := ConjugacyClassesMaximalSubgroups(Xbar);;
for i in [1..Length(classes)] do
  cls := classes[i];;
  Mc := Representative(cls);;
  coreC := Core(Xbar, Mc);;
  normalC := (coreC = Mc);;
  Print("class ", i, ": |Mc|=", Size(Mc), " |core|=", Size(coreC), " normal=", normalC, "\n");
  quotHom := NaturalHomomorphismByNormalSubgroup(Xbar, coreC);;
  Qc := Image(quotHom);;
  McImg := Image(quotHom, Mc);;
  Print("  |Qc|=", Size(Qc), " |McImg|=", Size(McImg), "\n");
  if normalC then
    Aimg := Image(quotHom, Mc);;
    Print("  normal test on self: IsTrivial(Image(Mc)) = ", IsTrivial(Aimg), " (|Aimg|=", Size(Aimg), ")\n");
  else
    cosetActHom := FactorCosetAction(Qc, McImg);;
    QcPerm := Image(cosetActHom);;
    deg := Index(Qc, McImg);;
    Print("  nonnormal: deg=", deg, "\n");
    AimgPerm := Image(cosetActHom, McImg);;
    Print("  AimgPerm (image of McImg itself) = ", AimgPerm, "\n");
    fixed := ForAny([1..deg], pt -> ForAll(GeneratorsOfGroup(AimgPerm), g -> pt^g = pt));;
    Print("  self fixed point test = ", fixed, "\n");
  fi;
od;
QUIT;
