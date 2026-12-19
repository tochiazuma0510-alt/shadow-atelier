## scratchpad/koubou83_check48_v1.g -- quick diagnostic: does |corr| (the full hexagon-satisfying
## (m,f) set built in koubou83_getords_v1.g / the main sweep scripts) equal 48 for either window?
## This checks a hypothesis before committing to the A-1/A-2 "48 shadow" implementation.

Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/iso_census83_deep15_data.g");

BF3 := FreeGroup("a","b");;
brel := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3/[brel];;
aB3 := B3.1;; bB3 := B3.2;;
a := aB3;; b := bB3;;

targets := [154161, 154163];;
seen := [];; reps := [];;
for r1 in DEEP15 do
  if r1.id[1] = 1152 and (r1.id[2] in targets) and not (r1.id in seen) then
    Add(seen, r1.id); Add(reps, r1);
  fi;
od;;

for r1 in reps do
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, aB3));;  s2 := Image(iso, Image(hm, bB3));;
  Bq := Group(s1,s2);;
  x := s1^2;;  y := s2^2;;  c := (s1*s2*s1)^2;;
  PN := Group(x,y);;
  Nord := Lcm(Order(x), Order(y), Order(c));;
  charmingSet := Filtered([0..Nord-1], mm -> Gcd(2*mm+1,Nord)=1);;
  Dlt := s1*s2*s1;;  dlt := s1*s2;;
  TTfn := function(g) return dlt*g*dlt^-1; end;;
  THfn := function(g) return Dlt*g*Dlt^-1; end;;
  RtOfFn := function(m,f) local Wd; Wd := y^m*f; return TTfn(TTfn(Wd))*TTfn(Wd)*Wd; end;;
  corr := [];;
  for f in Elements(DerivedSubgroup(PN)) do
    if f*THfn(f) <> Identity(Bq) then continue; fi;
    for m in charmingSet do
      u := 2*m+1;;
      if RtOfFn(m,f) <> c^m then continue; fi;
      if Size(Group(x^u, f^-1*y^u*f)) <> Size(PN) then continue; fi;
      Add(corr, [m,f]);;
    od;
  od;;
  Print(r1.id, ": kappa=Order(c)=", Order(c), " Nord=", Nord, " |charmingSet|=", Length(charmingSet),
        " |DerivedSubgroup(PN)|=", Size(DerivedSubgroup(PN)), " |corr|=", Length(Set(corr)), "\n");
  ## also print distinct m-values appearing, and distinct f-values (up to Set)
  distinctM := Set(List(corr, sh->sh[1]));;
  distinctF := Set(List(corr, sh->sh[2]));;
  Print("  distinct m-values in corr: ", distinctM, "  (count=", Length(distinctM), ")\n");
  Print("  distinct f-values in corr: count=", Length(distinctF), "\n");
od;;

Print("\nCHECK48_DONE\n");
