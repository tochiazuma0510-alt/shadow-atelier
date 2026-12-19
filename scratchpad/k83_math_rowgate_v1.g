## Gate check: R1(m,f), R2(m,f) in N  for ALL u=1 settled f (all 6 per window),
## so the constant terms of the R-b affine system are well defined regardless of
## which representative the implementer's enumeration picks.

Read("search/iso_census83_deep15_data.g");

BF3 := FreeGroup("a","b");;
brel := BF3.1*BF3.2*BF3.1*BF3.2^-1*BF3.1^-1*BF3.2^-1;;
B3 := BF3/[brel];;
a := B3.1;; b := B3.2;;

targets := [154161, 154163];;
seen := [];; reps := [];;
for r1 in DEEP15 do
  if r1.id[1] = 1152 and (r1.id[2] in targets) and not (r1.id in seen) then
    Add(seen, r1.id); Add(reps, r1);
  fi;
od;;

for r1 in reps do
  Print("\n======== window ", r1.id, "\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, a));;  s2 := Image(iso, Image(hm, b));;
  Bq := Group(s1,s2);;
  x := s1^2;; y := s2^2;; c := (s1*s2*s1)^2;;
  PN := Group(x,y);;
  Nord := Lcm(Order(x), Order(y), Order(c));;
  charming := Filtered([0..Nord-1], mm -> Gcd(2*mm+1, Nord) = 1);;
  Dlt := s1*s2*s1;; dlt := s1*s2;;
  TT := function(g) return dlt*g*dlt^-1; end;;
  TH := function(g) return Dlt*g*Dlt^-1; end;;
  RtOf := function(m, f) local Wd; Wd := y^m*f; return TT(TT(Wd))*TT(Wd)*Wd; end;;
  corr := [];;
  for f in Elements(DerivedSubgroup(PN)) do
    if f*TH(f) <> Identity(Bq) then continue; fi;
    for m in charming do
      u := 2*m+1;
      if RtOf(m,f) <> c^m then continue; fi;
      if Size(Group(x^u, f^-1*y^u*f)) <> Size(PN) then continue; fi;
      Add(corr, [m,f]);
    od;
  od;;
  allset := Set(corr);;
  Print("#settled (all m) = ", Length(allset), "\n");
  for sh in allset do
    m := sh[1];; f := sh[2];; u := 2*m+1;;
    R1 := (s1^u*f^-1*s2^u*f) * (f^-1*s1*s2*x^(-m)*c^m)^-1;;
    R2 := (f^-1*s2^u*f*s1^u) * (s2*s1*y^(-m)*c^m*f)^-1;;
    Print("  m=", m, " u=", u, " : R1_in_N=", R1 = Identity(Bq),
          " R2_in_N=", R2 = Identity(Bq), "\n");
  od;
od;;

Print("\nK83_ROWGATE_DONE\n");
