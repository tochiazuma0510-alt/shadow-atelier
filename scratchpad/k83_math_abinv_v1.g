## Fully independent cross-check of dim V = dim H_1(N;F2):
## GAP's own Reidemeister-Schreier / abelian-invariants machinery on the index-1152
## subgroup N <= B3 (no structure theory used).  dim H_1(N;F2) = #zeros + #even invariants.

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
  ai := AbelianInvariantsSubgroupFpGroup(B3, N);;
  Print("free rank = ", Number(ai, u -> u = 0), "\n");
  Print("#even torsion = ", Number(ai, u -> u <> 0 and u mod 2 = 0), "\n");
  Print("dim H1(N;F2) = ", Number(ai, u -> u = 0) + Number(ai, u -> u <> 0 and u mod 2 = 0), "\n");
  Print("invariants (sorted, first 60) = ", SortedList(ai){[1..Minimum(60,Length(ai))]}, "\n");
od;;

Print("\nK83_ABINV_DONE\n");
