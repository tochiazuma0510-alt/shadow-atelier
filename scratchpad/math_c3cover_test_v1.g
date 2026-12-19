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
  Print("\n==== window ", r1.id, "\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  iso := IsomorphismPermGroup(Image(hm));;
  s1 := Image(iso, Image(hm, a));;  s2 := Image(iso, Image(hm, b));;
  x := s1^2;; y := s2^2;; c := (s1*s2*s1)^2;;
  G := Group(x,y);;
  Print("|G|=", Size(G), " ordx=",Order(x)," ordy=",Order(y)," ordc=",Order(c), " ordz=", Order((x*y)^-1), "\n");
  Print("Gab=", AbelianInvariants(G), "  IsNilpotent(G)=", IsNilpotent(G), "\n");
  P := DerivedSubgroup(G);;
  Print("|P|=", Size(P), " lcs=", List(LowerCentralSeriesOfGroup(G), Size), "\n");
  FrP := FrattiniSubgroup(P);;
  Print("|Phi(P)|=", Size(FrP), " d(P)=", LogInt(Size(P)/Size(FrP),2), "\n");
  Print("x^3 in P: ", x^3 in P, " ord(x^3)=", Order(x^3), " ord(y^3)=", Order(y^3), "\n");
  W := NormalClosure(G, Subgroup(G,[x^3,y^3]));;
  WF := ClosureGroup(FrP, W);;
  Print("|W|=", Size(W), " |W.Phi(P)|=", Size(WF), " index_in_P=", Size(P)/Size(WF), "\n");
  Print("  ==> E2-part survives (index>1)? ", Size(P)/Size(WF) > 1, "\n");
  # extra: maximal nilpotent quotient check
  Print("gamma2=gamma3? ", Size(P)=Size(DerivedSubgroup(G)) and Size(LowerCentralSeriesOfGroup(G)[2])=Size(LowerCentralSeriesOfGroup(G)[3]), "\n");
  # max 3-quotient and max 2-quotient
  Print("Ol(G) test: |G/O^3(G)| = ", Size(G)/Size(PCore(G,3)), " (informational)\n");
od;
QUIT_GAP(0);
