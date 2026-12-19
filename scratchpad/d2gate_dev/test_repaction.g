S18 := SymmetricGroup(18);;
s0 := PermList([2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,1]);;
s1 := (1,2);;
target0 := PermList([1,11,8,13,6,15,4,17,2,10,9,12,7,14,5,16,3,18]);;
target1 := (2,9)(3,8)(4,7)(5,6)(10,17)(11,16)(12,15)(13,14);;

conjAction := function(pair, g)
  return [pair[1]^g, pair[2]^g];
end;;

g := RepresentativeAction(S18, [s0, s1], [target0, target1], conjAction);;
Print("found: ", g <> fail, "\n");
if g <> fail then
  Print("check0: ", s0^g = target0, "\n");
  Print("check1: ", s1^g = target1, "\n");
fi;
QUIT;
