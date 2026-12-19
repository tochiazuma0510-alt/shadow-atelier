# fuda1: A0 occurrence-closure terminal-rank upper bound r_max
# Input: scratchpad/fuda1_a0_rmax_data.g (machine-generated from d972_b345_q3_chief_v1.json)
# Model read from Sol's code (v12 actor_v12 / v3 occurrence_actor + AllSevenModel):
#   e3 = <(q0[a12],u1),(q0z,u2),(q0[a23],u3)> <= Q0perm x pc3   (matched subdirect)
#   e4 = <(q4[i],ui) : i=1..6>                <= Q4perm x pc4
#   actor letter l acts on occurrence o as left translation by
#     t_{o,l} = prefix_o * eval(subst([l],left_o,right_o))^{+-1} * prefix_o^-1
#   => translation subgroup T_o = <eval(left_o), eval(right_o)> up to conjugacy.
# Upper bound assembled at the end; all arithmetic inside GAP (no hand copying).

Read("scratchpad/fuda1_a0_rmax_data.g");;

MakePc := function(data)
  local F, coll, n, x, w, k, G;
  n := data.n;
  F := FreeGroup(n);
  coll := SingleCollector(F, ListWithIdenticalEntries(n, 3));
  for x in data.conj do
    # x = [i, j, coords] with i > j, canonical form of g_i^(g_j)
    w := One(F);
    for k in [1..n] do
      if x[3][k] > 0 then w := w * GeneratorsOfGroup(F)[k]^x[3][k]; fi;
    od;
    SetConjugate(coll, x[1], x[2], w);
  od;
  G := GroupByRwsNC(coll);
  return G;
end;;

pc3 := MakePc(FUDA1_PC3);;
pc4 := MakePc(FUDA1_PC4);;
Print("pc3_order=", Size(pc3), "\n");
Print("pc4_order=", Size(pc4), "\n");

u3 := GeneratorsOfGroup(pc3);;  # u3[1..4]
u4 := GeneratorsOfGroup(pc4);;  # u4[1..10]

q0perms := List(FUDA1_Q0PERMS, PermList);;
q4perms := List(FUDA1_Q4PERMS, PermList);;
# python perm_mul(a,b) = "a first, then b" = GAP a*b; perm_inv = ^-1
q01 := q0perms[1];; q02 := q0perms[2];;
q0z := (q02*q01)^-1;;   # reconstruct_quotients: q0z = perm_inv(perm_mul(q0[1],q0[0]))

Q0marked := [q01, q0z, q02];;   # e3 marked gens (a12, a13, a23) - perm parts
PC3marked := [u3[1], u3[2], u3[3]];;
Q4marked := q4perms;;           # e4 marked gens (a12,a13,a14,a23,a24,a34) - perm parts
PC4marked := [u4[1], u4[2], u4[3], u4[4], u4[5], u4[6]];;

Print("Q0_perm_group_order=", Size(Group(q0perms)), "\n");
Print("Q0_marked_group_order=", Size(Group(Q0marked)), "\n");
Print("Q4_perm_group_order=", Size(Group(Q4marked)), "\n");

# order of matched subdirect product <(qi,pi)> = |<qi>| * |fibre|,
# fibre = image in pc of ker(F -> Qperm) = normal closure (under <pc gens>)
# of pc-evaluated relators of a presentation of <qi> on exactly those gens.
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

r := SubdirectOrder(Q4marked, PC4marked, pc4);;
Print("e4_proj=", r[1], " e4_fibre=", r[2], " e4_order=", r[3], "\n");
e4order := r[3];;

# central element orders (z3 = eval([1,2,3]) in e3, z4 = eval([1,2,4,3,5,6]) in e4)
# word eval convention: letters left-to-right, out := out * m(letter)  => plain GAP product
z3perm := Q0marked[1]*Q0marked[2]*Q0marked[3];;
z3pc   := PC3marked[1]*PC3marked[2]*PC3marked[3];;
Print("z3_perm_order=", Order(z3perm), " z3_pc_order=", Order(z3pc), "\n");
Print("z3_perm_central_in_Q0marked=", ForAll(Q0marked, g -> g*z3perm = z3perm*g),
      " z3_pc_central=", ForAll(PC3marked, g -> g*z3pc = z3pc*g), "\n");
z4perm := Q4marked[1]*Q4marked[2]*Q4marked[4]*Q4marked[3]*Q4marked[5]*Q4marked[6];;
z4pc   := PC4marked[1]*PC4marked[2]*PC4marked[4]*PC4marked[3]*PC4marked[5]*PC4marked[6];;
Print("z4_perm_order=", Order(z4perm), " z4_pc_order=", Order(z4pc), "\n");
Print("z4_perm_central_in_Q4marked=", ForAll(Q4marked, g -> g*z4perm = z4perm*g),
      " z4_pc_central=", ForAll(PC4marked, g -> g*z4pc = z4pc*g), "\n");

# translation subgroups T_o (conjugation by prefix does not change order)
# E3 contexts (all six reduce to <a12bar, a23bar>; computed for the two distinct
# generating sets that occur, as a sanity check):
r := SubdirectOrder([Q0marked[1], Q0marked[3]], [PC3marked[1], PC3marked[3]], pc3);;
Print("T3_xy_proj=", r[1], " fibre=", r[2], " order=", r[3], "\n");
T3order := r[3];;
# H1_fxz pair: L = a12, R = (a12*a23)^-1  -- embed of z=[-1,-2] is [-1,-3]:
#   word [-1,-3] evaluates to m1^-1 * m3^-1
r := SubdirectOrder([Q0marked[1], Q0marked[1]^-1*Q0marked[3]^-1],
                    [PC3marked[1], PC3marked[1]^-1*PC3marked[3]^-1], pc3);;
Print("T3_xz_order=", r[3], "\n");

# E4 contexts (letters are PB4 marked gens 1..6 = a12,a13,a14,a23,a24,a34):
# word [a,b] evaluates to m_a*m_b in GAP order (left letter first = left factor)
E4pairs := [
  ["P_b1",     [ [4], [6] ]],
  ["P_b2",     [ [2,1], [6,5] ]],
  ["P_b3",     [ [1], [4] ]],
  ["P_b5_inv", [ [4,2], [6] ]],
  ["P_b4_inv", [ [1], [5,4] ]]
];;
EvalWord := function(word, gens)
  local out, a;
  out := gens[1]^0;
  for a in word do
    if a > 0 then out := out * gens[a]; else out := out * gens[-a]^-1; fi;
  od;
  return out;
end;;
T4orders := [];;
for pr in E4pairs do
  L := pr[2][1];; R := pr[2][2];;
  r := SubdirectOrder([EvalWord(L, Q4marked), EvalWord(R, Q4marked)],
                      [EvalWord(L, PC4marked), EvalWord(R, PC4marked)], pc4);;
  Print("T4_", pr[1], "_proj=", r[1], " fibre=", r[2], " order=", r[3], "\n");
  Add(T4orders, r[3]);
od;

# ---- assemble bounds ------------------------------------------------------
# transversal counts (z-coset representatives): |e|/3, using z order 3 (checked above)
tv3 := e3order/3;;
tv4 := e4order/3;;
dimQ12 := 4*tv3 + 1;;   # labels b,c,u0,u1 per representative + tau (block 1 or 2)
dimQ3  := 7*tv4 + 1;;   # labels b,c,p,q,r,u0,u1 per representative + tau (block 3)
ambient := 2 + 6*dimQ12 + 5*dimQ3;;   # N1,N2 + 6 E3-occurrences + 5 E4-occurrences
Print("dimQ_block12_each=", dimQ12, "\n");
Print("dimQ_block3_each=", dimQ3, "\n");
Print("ambient_bound=", ambient, "\n");

# module (cyclic) bound: each of 44 seeds contributes a cyclic F_3[T_o]-module
# of dim <= |T_o| per occurrence; capped by the ambient block dimension.
mod12 := Minimum(dimQ12, 44*T3order);;
modE4 := List(T4orders, t -> Minimum(dimQ3, 44*t));;
module_bound := 2 + 6*mod12 + Sum(modE4);;
Print("module_bound_terms: E3each=", mod12, " E4list=", modE4, "\n");
Print("module_bound=", module_bound, "\n");
Print("r_max=", Minimum(ambient, module_bound), "\n");
QUIT;
