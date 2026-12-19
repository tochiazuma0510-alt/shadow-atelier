x := Indeterminate(Rationals,"x");;
f := x^5-x-1;;
Print("IsBound GaloisType: ", IsBound(GaloisType), "\n");
if IsBound(GaloisType) then
  Print("GaloisType(x^5-x-1) = ", GaloisType(f), "\n");
fi;
Print("NrTransitiveGroups(9) = ", NrTransitiveGroups(9), "\n");
for i in [1..NrTransitiveGroups(9)] do
  g := TransitiveGroup(9,i);
  if Size(g) mod 7 = 0 then
    Print("  9T",i," order ",Size(g)," ",TransitiveGroupDescription(9,i),"\n");
  fi;
od;
QUIT;
