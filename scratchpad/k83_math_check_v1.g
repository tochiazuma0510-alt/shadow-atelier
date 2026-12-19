## mathematician's own verification for the koubou83 survival R-b recipe (2026-08-22)
## Checks: |PN|, kappa=ord(cbar), cbar in PN?, N <= PB3?, dictionary identities in Bq,
## R1/R2 in N for the 4 representatives, m0 word, dim V prediction = 192/kappa + 2.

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
  Print("\n======== window ", r1.id, " nwords=", Length(r1.words), " first=", r1.words[1], "\n");
  gens := List(r1.words, w -> EvalString(w));;
  N := Subgroup(B3, gens);;
  Print("index=", Index(B3,N), " normal=", IsNormal(B3,N), "\n");
  hm := NaturalHomomorphismByNormalSubgroup(B3, N);;
  Q := Image(hm);;
  iso := IsomorphismPermGroup(Q);;
  s1 := Image(iso, Image(hm, a));;
  s2 := Image(iso, Image(hm, b));;
  Bq := Group(s1,s2);;
  x := s1^2;; y := s2^2;; c := (s1*s2*s1)^2;;
  PN := Group(x,y);;
  Print("|Bq|=", Size(Bq), " |PN|=", Size(PN), " kappa=ord(cbar)=", Order(c),
        " c_in_PN=", c in PN, " |<x,y,c>|=", Size(Group(x,y,c)), "\n");
  Print("c central in Bq = ", ForAll([s1,s2], g -> g*c = c*g), "\n");
  ## dictionary canaries (identities proven in B3; here transcription-checked in Bq)
  Print("D1  c = x*(s2*x*s2^-1)*y            : ", c = x*(s2*x*s2^-1)*y, "\n");
  Print("D2  s1*y*s1^-1 = c*y^-1*x^-1        : ", s1*y*s1^-1 = c*y^-1*x^-1, "\n");
  Print("D3  s2*x*s2^-1 = c*x^-1*y^-1        : ", s2*x*s2^-1 = c*x^-1*y^-1, "\n");
  Print("D4  s1*x*s1^-1 = x, s2*y*s2^-1 = y  : ", s1*x*s1^-1 = x and s2*y*s2^-1 = y, "\n");
  Print("D5  (s1*s2*s1)^2 = (s1*s2)^3        : ", c = (s1*s2)^3, "\n");
  ## settled shadows with u=1 (m=0), per the census recipe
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
  u1 := Filtered(Set(corr), sh -> 2*sh[1]+1 = 1);;
  fvals := List(u1, sh -> sh[2]);;
  Print("#u=1 settled f = ", Length(fvals), "\n");
  ## (3.53) orders
  psis := List(fvals, ff -> GroupHomomorphismByImages(PN, PN, [x,y], [x, ff^-1*y*ff]));;
  n6 := Length(fvals);;
  tab := List([1..n6], i -> List([1..n6], j -> fvals[i]*Image(psis[i], fvals[j])));;
  idx := List(tab, row -> List(row, v -> Position(fvals, v)));;
  ords := [];;
  for i in [1..n6] do
    acc := i;; cnt := 1;;
    while acc <> 1 do acc := idx[acc][i];; cnt := cnt+1;; od;
    Add(ords, cnt);
  od;;
  Print("orders under (3.53) = ", ords, "\n");
  for lab in [["order2", Position(ords,2)], ["order3", Position(ords,3)]] do
    f := fvals[lab[2]];;
    R1 := s1*f^-1*s2*f*(f^-1*s1*s2)^-1;;
    R2 := f^-1*s2*f*s1*(s2*s1*f)^-1;;
    Print("  rep ", lab[1], " : R1_in_N(=id in Bq)=", R1 = Identity(Bq),
          "  R2_in_N=", R2 = Identity(Bq), "\n");
  od;
  ## m0 : an x,y-word with image cbar^-1
  epi := EpimorphismFromFreeGroup(PN : names := ["x","y"]);;
  m0 := PreImagesRepresentative(epi, c^-1);;
  Print("m0 = ", m0, "   check ev(m0)=c^-1 : ",
        MappedWord(m0, GeneratorsOfGroup(Source(epi)), [x,y]) = c^-1, "\n");
  Print("PREDICTED dim V = 192/kappa + 2 = ", Size(PN)/Order(c) + 2, "\n");
  Print("|G''| = |PN/<cbar>| = ", Size(PN)/Order(c), "\n");
od;;

Print("\nK83_MATH_CHECK_V1_DONE\n");
