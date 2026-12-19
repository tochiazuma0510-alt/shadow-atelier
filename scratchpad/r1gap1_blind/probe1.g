Read("search/probe/wac_v1/gap_output_prelude.g");
tbl := CharacterTable("Symmetric",18);;
Print("num classes: ", NrConjugacyClasses(tbl), "\n");
ords := OrdersClassRepresentatives(tbl);;
sizes := SizesConjugacyClasses(tbl);;
# cycle type (18) = single 18-cycle: order 18, size = 18!/18 = 17!
# cycle type (2^8,1^2): order 2, size = 18!/(2^8*8!*2!)
fact18 := Factorial(18);;
fact17 := Factorial(17);;
target1size := fact17;;
target2size := fact18/(2^8*Factorial(8)*Factorial(2));;
Print("target1size (18-cycle class size) = ", target1size, "\n");
Print("target2size (2^8 1^2 class size) = ", target2size, "\n");
i1 := 0;; i2 := 0;;
for i in [1..NrConjugacyClasses(tbl)] do
  if ords[i] = 18 and sizes[i] = target1size then i1 := i; fi;
  if ords[i] = 2 and sizes[i] = target2size then i2 := i; fi;
od;
Print("i1 = ", i1, " i2 = ", i2, "\n");
if i1 = 0 or i2 = 0 then
  Print("WARNING: could not uniquely identify by order+size, listing candidates\n");
  for i in [1..NrConjugacyClasses(tbl)] do
    if ords[i] = 18 then Print("order18 class ", i, " size=", sizes[i], "\n"); fi;
    if ords[i] = 2 then Print("order2 class ", i, " size=", sizes[i], "\n"); fi;
  od;
fi;
