# fuda1 v3: exact orders of e4 and translation subgroups T_o via
# perm-representation of pc4 + direct product + Schreier-Sims (no coset enum).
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
u3 := GeneratorsOfGroup(pc3);;
u4 := GeneratorsOfGroup(pc4);;

q0perms := List(FUDA1_Q0PERMS, PermList);;
q4perms := List(FUDA1_Q4PERMS, PermList);;
q01 := q0perms[1];; q02 := q0perms[2];;
q0z := (q02*q01)^-1;;
Q0marked := [q01, q0z, q02];;
Q4grp := Group(q4perms);;

iso3 := IsomorphismPermGroup(pc3);;
iso4 := IsomorphismPermGroup(pc4);;
u3p := List(u3, g -> Image(iso3, g));;
u4p := List(u4, g -> Image(iso4, g));;
Print("pc3_perm_degree=", NrMovedPoints(Group(u3p)), "\n");
Print("pc4_perm_degree=", NrMovedPoints(Group(u4p)), "\n");

D3 := DirectProduct(Group(Q0marked), Group(u3p));;
f1 := Embedding(D3, 1);; f2 := Embedding(D3, 2);;
e3gens := [ Image(f1,q01)*Image(f2,u3p[1]),
            Image(f1,q0z)*Image(f2,u3p[2]),
            Image(f1,q02)*Image(f2,u3p[3]) ];;
e3size := Size(Group(e3gens));;
Print("e3_order_exact=", e3size, "\n");
T3size := Size(Group([e3gens[1], e3gens[3]]));;
Print("T3_order_exact=", T3size, "\n");

D4 := DirectProduct(Q4grp, Group(u4p));;
g1 := Embedding(D4, 1);; g2 := Embedding(D4, 2);;
e4gens := List([1..6], i -> Image(g1, q4perms[i])*Image(g2, u4p[i]));;
e4size := Size(Group(e4gens));;
Print("e4_order_exact=", e4size, "\n");
Print("e4_fibre=", e4size/Size(Q4grp), "\n");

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
T4sizes := [];;
for pr in E4pairs do
  s := Size(Group([EvalWord(pr[2][1], e4gens), EvalWord(pr[2][2], e4gens)]));;
  Print("T4_", pr[1], "_exact=", s, "\n");
  Add(T4sizes, s);
od;

# assemble exact bounds
tv3 := e3size/3;;  tv4 := e4size/3;;
dimQ12 := 4*tv3 + 1;;
dimQ3 := 7*tv4 + 1;;
ambient := 2 + 6*dimQ12 + 5*dimQ3;;
mod12 := Minimum(dimQ12, 44*T3size);;
modE4 := List(T4sizes, t -> Minimum(dimQ3, 44*t));;
module_bound := 2 + 6*mod12 + Sum(modE4);;
Print("dimQ_block12_each=", dimQ12, "\n");
Print("dimQ_block3_each=", dimQ3, "\n");
Print("ambient_exact=", ambient, "\n");
Print("module_bound_E3each=", mod12, "\n");
Print("module_bound_E4list=", modE4, "\n");
Print("module_bound_exact=", module_bound, "\n");
Print("r_max_exact=", Minimum(ambient, module_bound), "\n");
Print("FUDA1_V3_DONE\n");
QUIT;
