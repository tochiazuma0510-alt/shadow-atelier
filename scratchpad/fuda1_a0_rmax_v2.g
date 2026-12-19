# fuda1 v2: A0 occurrence-closure terminal-rank upper bound r_max
# Change from v1: e4 fibre via fp-presentation is DROPPED (|Q4| ~ 5.8e23 makes
# coset enumeration infeasible); e4 and the five E4 translation subgroups are
# bracketed as [proj, proj*3^10].  All perm-group sizes are Schreier-Sims (fast).
# Input: scratchpad/fuda1_a0_rmax_data.g (machine-generated from q3 receipt).

Read("scratchpad/fuda1_a0_rmax_data.g");;

MakePc := function(data)
  local F, coll, n, x, w, k;
  n := data.n;
  F := FreeGroup(n);
  coll := SingleCollector(F, ListWithIdenticalEntries(n, 3));
  for x in data.conj do
    w := One(F);
    for k in [1..n] do
      if x[3][k] > 0 then w := w * GeneratorsOfGroup(F)[k]^x[3][k]; fi;
    od;
    SetConjugate(coll, x[1], x[2], w);
  od;
  return GroupByRwsNC(coll);
end;;

pc3 := MakePc(FUDA1_PC3);;
pc4 := MakePc(FUDA1_PC4);;
Print("pc3_order=", Size(pc3), "\n");
Print("pc4_order=", Size(pc4), "\n");
u3 := GeneratorsOfGroup(pc3);;
u4 := GeneratorsOfGroup(pc4);;

q0perms := List(FUDA1_Q0PERMS, PermList);;
q4perms := List(FUDA1_Q4PERMS, PermList);;
q01 := q0perms[1];; q02 := q0perms[2];;
q0z := (q02*q01)^-1;;
Q0marked := [q01, q0z, q02];;
PC3marked := [u3[1], u3[2], u3[3]];;
Q4marked := q4perms;;
PC4marked := [u4[1], u4[2], u4[3], u4[4], u4[5], u4[6]];;

Q0size := Size(Group(Q0marked));;
Q4size := Size(Group(Q4marked));;
Print("Q0_order=", Q0size, "\n");
Print("Q4_order=", Q4size, "\n");
Print("Q4_order_factored=", Collected(Factors(Q4size)), "\n");

# e3 exact order via fibre (Q0 fp presentation went through in v1)
SubdirectOrder := function(permgens, pcgens, pcgrp)
  local Q, iso, H, rels, fgens, imgs, K, N;
  Q := Group(permgens);
  iso := IsomorphismFpGroupByGenerators(Q, permgens);
  H := Range(iso);
  rels := RelatorsOfFpGroup(H);
  fgens := FreeGeneratorsOfFpGroup(H);
  imgs := List(rels, w -> MappedWord(w, fgens, pcgens));
  if Length(imgs) = 0 then
    K := TrivialSubgroup(pcgrp);
  else
    K := Subgroup(pcgrp, imgs);
  fi;
  N := NormalClosure(Subgroup(pcgrp, pcgens), K);
  return [Size(Q), Size(N), Size(Q)*Size(N)];
end;;
r := SubdirectOrder(Q0marked, PC3marked, pc3);;
Print("e3_proj=", r[1], " e3_fibre=", r[2], " e3_order=", r[3], "\n");
e3order := r[3];;

# e4 bracket: proj <= |e4| <= proj * 3^10
e4lo := Q4size;;
e4hi := Q4size * Size(pc4);;
Print("e4_order_lo=", e4lo, " e4_order_hi=", e4hi, "\n");

# central elements
z3perm := Q0marked[1]*Q0marked[2]*Q0marked[3];;
z3pc   := PC3marked[1]*PC3marked[2]*PC3marked[3];;
Print("z3_perm_order=", Order(z3perm), " z3_pc_order=", Order(z3pc),
      " z3_central=", ForAll(Q0marked, g -> g*z3perm = z3perm*g) and
                      ForAll(PC3marked, g -> g*z3pc = z3pc*g), "\n");
z4perm := Q4marked[1]*Q4marked[2]*Q4marked[4]*Q4marked[3]*Q4marked[5]*Q4marked[6];;
z4pc   := PC4marked[1]*PC4marked[2]*PC4marked[4]*PC4marked[3]*PC4marked[5]*PC4marked[6];;
Print("z4_perm_order=", Order(z4perm), " z4_pc_order=", Order(z4pc),
      " z4_central=", ForAll(Q4marked, g -> g*z4perm = z4perm*g) and
                      ForAll(PC4marked, g -> g*z4pc = z4pc*g), "\n");

# translation subgroups: perm projections (exact, fast); pc fibre in [1, 3^k]
T3proj := Size(Group([q01, q02]));;
Print("T3_proj=", T3proj, " (equals_Q0=", T3proj = Q0size, ")\n");

EvalWord := function(word, gens)
  local out, a;
  out := gens[1]^0;
  for a in word do
    if a > 0 then out := out * gens[a]; else out := out * gens[-a]^-1; fi;
  od;
  return out;
end;;
E4pairs := [
  ["P_b1",     [ [4], [6] ]],
  ["P_b2",     [ [2,1], [6,5] ]],
  ["P_b3",     [ [1], [4] ]],
  ["P_b5_inv", [ [4,2], [6] ]],
  ["P_b4_inv", [ [1], [5,4] ]]
];;
T4projs := [];;
for pr in E4pairs do
  s := Size(Group([EvalWord(pr[2][1], Q4marked), EvalWord(pr[2][2], Q4marked)]));;
  Print("T4_", pr[1], "_proj=", s, "\n");
  Add(T4projs, s);
od;

# ---- assemble bounds ------------------------------------------------------
tv3 := e3order/3;;
dimQ12 := 4*tv3 + 1;;
tv4lo := e4lo/3;; tv4hi := e4hi/3;;
dimQ3lo := 7*tv4lo + 1;; dimQ3hi := 7*tv4hi + 1;;
ambient_lo := 2 + 6*dimQ12 + 5*dimQ3lo;;
ambient_hi := 2 + 6*dimQ12 + 5*dimQ3hi;;
Print("dimQ_block12_each=", dimQ12, "\n");
Print("dimQ_block3_each_lo=", dimQ3lo, " hi=", dimQ3hi, "\n");
Print("ambient_lo=", ambient_lo, " ambient_hi=", ambient_hi, "\n");

# module bound with translation-subgroup brackets:
# |T3| in [T3proj, T3proj*81]; |T4_o| in [proj, proj*59049]
mod12lo := Minimum(dimQ12, 44*T3proj);;
mod12hi := Minimum(dimQ12, 44*T3proj*81);;
modE4lo := List(T4projs, t -> Minimum(dimQ3lo, 44*t));;
modE4hi := List(T4projs, t -> Minimum(dimQ3hi, 44*t*59049));;
module_lo := 2 + 6*mod12lo + Sum(modE4lo);;
module_hi := 2 + 6*mod12hi + Sum(modE4hi);;
Print("module_bound_E3each_lo=", mod12lo, " hi=", mod12hi, "\n");
Print("module_bound_E4list_lo=", modE4lo, "\n");
Print("module_bound_E4list_hi=", modE4hi, "\n");
Print("module_bound_lo=", module_lo, " module_bound_hi=", module_hi, "\n");
Print("r_max_lo=", Minimum(ambient_lo, module_lo), "\n");
Print("r_max_hi=", Minimum(ambient_hi, module_hi), "\n");
Print("FUDA1_V2_DONE\n");
QUIT;
