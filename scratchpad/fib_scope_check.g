## scratchpad/fib_scope_check.g -- scope/timing probe for FIB-SWEEP (not a cert-producing script)
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

total := 0;;
unavail := [];;
for n in [6,12..1998] do
  if not SmallGroupsAvailable(n) then
    Add(unavail, n);
  else
    total := total + NumberSmallGroups(n);
  fi;
od;
Print("total groups (order div by 6, <=2000): ", total, "\n");
Print("unavailable orders: ", unavail, "\n");
Print("elapsed_ms=", GAPLIB_ElapsedMs(), "\n");
QUIT;
