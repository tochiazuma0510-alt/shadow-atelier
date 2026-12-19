Read("search/probe/wac_v1/gap_output_prelude.g");
Read("scratchpad/r1gap1_blind/reps_sample2000.g");
sigma0 := PermList(Concatenation([2..18],[1]));;
t0 := Runtime();;
orders := [];;
for i in [1..Length(sample)] do
  tau := PermList(sample[i]);
  G := Group(sigma0, tau);
  Add(orders, Size(G));
od;
t1 := Runtime();;
Print("elapsed ms: ", t1-t0, "\n");
Print("distinct orders: ", Set(orders), "\n");
Print("count: ", Length(orders), "\n");
