# PILOT-1 ben1 -- G-1 (L1-L2 gate): triple/cycle-type/order/conjugacy checks.
# Independent GAP-side construction, producer for the G1-d GAP<->Julia round trip.
LogTo();
if LoadPackage("json") <> true then Error("json package unavailable"); fi;

# --- LMFDB published triple (9T27-7.1.1_2.2.2.2.1_3.3.3-a), lambdas order [7.1.1, 2.2.2.2.1, 3.3.3] ---
lam1 := PermList([2,6,5,4,1,9,7,3,8]);;   # cycle type 7,1,1
lam2 := PermList([6,4,7,2,8,1,3,5,9]);;   # cycle type 2,2,2,2,1
lam3 := PermList([8,6,5,2,7,4,3,9,1]);;   # cycle type 3,3,3

Print("=== G1-a: cycle types ===\n");
Print("lam1 cycle type: ", CycleStructurePerm(lam1), "  order=", Order(lam1), "\n");
Print("lam2 cycle type: ", CycleStructurePerm(lam2), "  order=", Order(lam2), "\n");
Print("lam3 cycle type: ", CycleStructurePerm(lam3), "  order=", Order(lam3), "\n");
g1a := (Order(lam1)=7) and (Order(lam2)=2) and (Order(lam3)=3);;
Print("[G1-a] PASS : ", g1a, "\n");

Print("\n=== G1-b: search compose convention x branch assignment for sigma_inf*sigma_1*sigma_0=id ===\n");
# 2 compose conventions (left_to_right vs right_to_left realized via GAP's native i^(ab)=(i^a)^b
# vs the reverse i^(ab):=i^b then ^a, i.e. multiply in opposite order) x 6 branch assignments
# of {lam1,lam2,lam3} to (sigma_0,sigma_1,sigma_inf).
perms3 := [lam1,lam2,lam3];;
labels3 := ["lam1(7.1.1)","lam2(2.2.2.2.1)","lam3(3.3.3)"];;
assigns := PermutationsList([1,2,3]);;  # each entry [i0,i1,iinf] meaning sigma_0=perms3[i0] etc, 6 total
found := [];;
for asn in assigns do
  s0 := perms3[asn[1]];; s1 := perms3[asn[2]];; sinf := perms3[asn[3]];;
  # convention "left_to_right": GAP native product order sinf*s1*s0 (GAP mult IS left-to-right on points: i^(ab)=(i^a)^b)
  lhs_ltr := sinf*s1*s0;;
  # convention "right_to_left": test the reversed product s0*s1*sinf instead (equivalent to swapping which perm-mult-order counts as compose)
  lhs_rtl := s0*s1*sinf;;
  if lhs_ltr = () then
    Add(found, rec(compose:="left_to_right(GAP-native sinf*s1*s0)", branch:=asn, labels:=[labels3[asn[1]],labels3[asn[2]],labels3[asn[3]]]));;
  fi;
  if lhs_rtl = () then
    Add(found, rec(compose:="right_to_left(reversed product s0*s1*sinf)", branch:=asn, labels:=[labels3[asn[1]],labels3[asn[2]],labels3[asn[3]]]));;
  fi;
od;
Print("solutions found (compose-convention, branch_assignment) satisfying sigma_inf*sigma_1*sigma_0=id : ", Length(found), "\n");
for f in found do
  Print("  ", f.compose, "  branch=", f.branch, "  labels=", f.labels, "\n");
od;
g1b := Length(found) > 0;;
Print("[G1-b] PASS : ", g1b, "\n");

Print("\n=== G1-c: group order / transitivity / primitivity ===\n");
Gtriple := Group(lam1,lam2,lam3);;
ord := Size(Gtriple);;
trans := IsTransitive(Gtriple, [1..9]);;
prim := IsPrimitive(Gtriple, [1..9]);;
Print("|<lam1,lam2,lam3>| = ", ord, "  (expect 504)\n");
Print("transitive on 9 points ? ", trans, "\n");
Print("primitive on 9 points ? ", prim, "\n");
g1c := (ord=504) and trans and prim;;
Print("[G1-c] PASS : ", g1c, "\n");

Print("\n=== G1-e: Riemann-Hurwitz genus check ===\n");
d := 9;;
sumRam := (d-Order(lam1)) ;; # placeholder, real RH uses ramification per branch point (d - #cycles)
ncyc := function(p) return NrMovedPoints(Group(p))=0 and 0 or Length(Cycles(p,[1..9])); end;;
r1 := d - Length(Cycles(lam1,[1..9]));;
r2 := d - Length(Cycles(lam2,[1..9]));;
r3 := d - Length(Cycles(lam3,[1..9]));;
Print("ramification (d - #cycles) at each branch point: ", [r1,r2,r3], "\n");
twoG2 := -2*d + r1 + r2 + r3;;
Print("2g-2 = -2d + r1+r2+r3 = ", twoG2, "   => g = ", (twoG2+2)/2, "  (expect g=0 => 2g-2=-2)\n");
g1e := (twoG2 = -2);;
Print("[G1-e] PASS : ", g1e, "\n");

Print("\n=== G1-f: independent regeneration via native PSL(2,8) + S9-conjugacy check ===\n");
S := PSL(2,8);;
Print("NrMovedPoints(PSL(2,8)) = ", NrMovedPoints(S), "  |PSL(2,8)| = ", Size(S), "\n");
# find elements of the right orders in S with matching cycle types, generating S, product identity (any of the 6/2=12 combos)
elts7 := Filtered(Elements(S), x -> Order(x)=7);;
elts2 := Filtered(Elements(S), x -> Order(x)=2);;
elts3 := Filtered(Elements(S), x -> Order(x)=3 and CycleStructurePerm(x)=CycleStructurePerm(lam3));;
Print("candidates: order7=", Length(elts7), " order2=", Length(elts2), " order3(matching cycle type)=", Length(elts3), "\n");
# search small sample for a matching triple (full search could be large; cap search)
matchFound := fail;;
count := 0;;
for a in elts7 do
  for b in elts2 do
    c := (a*b)^-1;;
    if Order(c) = 3 and CycleStructurePerm(c) = CycleStructurePerm(lam3) then
      if Group(a,b,c) = S then
        matchFound := [a,b,c];;
        break;
      fi;
    fi;
    count := count + 1;;
  od;
  if matchFound <> fail then break; fi;
od;
Print("independent (order7,order2,order3) triple with product identity found : ", matchFound <> fail, "  (scanned ", count, " pairs)\n");
g1f := false;;
if matchFound <> fail then
  a := matchFound[1];; b := matchFound[2];; c := matchFound[3];;
  Print("own triple cycle types: ", CycleStructurePerm(a), " ", CycleStructurePerm(b), " ", CycleStructurePerm(c), "\n");
  # S9-conjugacy: simultaneous 3-tuple RepresentativeAction (a,b,c) -> (lam1,lam2,lam3)
  tau3 := RepresentativeAction(SymmetricGroup(9), [a,b,c], [lam1,lam2,lam3], OnTuples);;
  Print("S9 simultaneous 3-tuple conjugator (a,b,c)->(lam1,lam2,lam3) found : ", tau3 <> fail, "\n");
  if tau3 <> fail then
    Print("  tau3 = ", tau3, "\n");
    g1f := true;;
  else
    Print("  ordered (a,b,c)->(lam1,lam2,lam3) fails. Trying permutations of slots (order/branch-label ambiguity is exactly the T-a/T-b open question) and inverse variants...\n");
    slotPerms := PermutationsList([1,2,3]);;
    candTriples := [[a,b,c]];;
    invVariants := [[a,b,c],[a^-1,b^-1,c^-1]];;  # inversion variant (T-b style)
    for triple in invVariants do
      for sp in slotPerms do
        target := [triple[sp[1]], triple[sp[2]], triple[sp[3]]];;
        tau3 := RepresentativeAction(SymmetricGroup(9), target, [lam1,lam2,lam3], OnTuples);;
        if tau3 <> fail then
          Print("  MATCH: slotPerm=", sp, " inverted=", (triple[1]=a^-1), " tau3=", tau3, "\n");
          g1f := true;;
          break;
        fi;
      od;
      if g1f then break; fi;
    od;
    Print("  extended (permutation+inverse) scan result: g1f=", g1f, "\n");
  fi;
fi;
Print("[G1-f] PASS (independent construction + conjugacy check attempted) : ", g1f, "\n");

Print("\n=== overall G-1 ===\n");
Print("G1-a=",g1a," G1-b=",g1b," G1-c=",g1c," G1-e=",g1e," G1-f=",g1f,"\n");

# --- export for G1-d (GAP -> JSON -> Julia round trip) ---
exportRec := rec(
  lam1 := List([1..9], i -> i^lam1),
  lam2 := List([1..9], i -> i^lam2),
  lam3 := List([1..9], i -> i^lam3),
  labels := labels3,
  found_solutions := List(found, f -> rec(compose:=f.compose, branch:=f.branch, labels:=f.labels))
);;
FileString("scratchpad/pilot1_g1_export.json", GapToJsonString(exportRec));;
Print("\nexported: scratchpad/pilot1_g1_export.json\n");
Print("DONE\n");
QUIT;
