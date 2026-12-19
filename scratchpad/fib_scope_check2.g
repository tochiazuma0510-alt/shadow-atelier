## scratchpad/fib_scope_check2.g -- per-order breakdown, orders with count > 100000
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

big := [];;
total := 0;;
for n in [6,12..1998] do
  cnt := NumberSmallGroups(n);;
  total := total + cnt;;
  if cnt > 100000 then
    Add(big, [n, cnt]);
  fi;
od;
Print("total: ", total, "\n");
Print("orders with >100000 groups: ", big, "\n");
Print("elapsed_ms=", GAPLIB_ElapsedMs(), "\n");
QUIT;
