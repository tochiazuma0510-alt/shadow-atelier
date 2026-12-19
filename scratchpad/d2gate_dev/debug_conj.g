Read("search/certs/d2_gate_v1_track_20260813.gens.g");;

CycleFrom := function(perm, start, n)
  local seq, cur;
  seq := [start];;
  cur := start^perm;;
  while cur <> start do
    Add(seq, cur);;
    cur := cur^perm;;
  od;
  return seq;;
end;;

myCycle := CycleFrom(sigma0_P1, 1, 18);;
Print("myCycle = ", myCycle, "\n");
Print("Length = ", Length(myCycle), "\n");

lam9_cycle := [1,11,8,13,6,15,4,17,2,10,9,12,7,14,5,16,3,18];;
lam9_sigma0 := PermList(lam9_cycle);;
lam9_sigma1 := (2,9)(3,8)(4,7)(5,6)(10,17)(11,16)(12,15)(13,14);;

k := 7;;
gList := [];;
for i in [1..18] do
  gList[myCycle[i]] := lam9_cycle[((i - 1 + k) mod 18) + 1];;
od;
Print("gList = ", gList, "\n");
g := PermList(gList);;
Print("g = ", g, "\n");
Print("s0^g = ", sigma0_P1^g, "\n");
Print("lam9_sigma0 = ", lam9_sigma0, "\n");
Print("equal s0? ", sigma0_P1^g = lam9_sigma0, "\n");
Print("s1^g = ", sigma1_P1^g, "\n");
Print("lam9_sigma1 = ", lam9_sigma1, "\n");
Print("equal s1? ", sigma1_P1^g = lam9_sigma1, "\n");
QUIT;
