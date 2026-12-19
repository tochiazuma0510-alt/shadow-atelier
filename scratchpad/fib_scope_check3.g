## scratchpad/fib_scope_check3.g -- universe U = {6|n,n<=2000,NrSmallGroups(n)<=50000} scope+timing
Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");

U := [];;
skipped := [];;
totalU := 0;;
for n in [6,12..1998] do
  cnt := NumberSmallGroups(n);;
  if cnt <= 50000 then
    Add(U, n);
    totalU := totalU + cnt;
  else
    Add(skipped, [n, cnt]);
  fi;
od;
Print("|U| (orders) = ", Length(U), "\n");
Print("total groups in U = ", totalU, "\n");
Print("skipped (order,count) with count>50000: ", skipped, "\n");
Print("elapsed_ms=", GAPLIB_ElapsedMs(), "\n");
QUIT;
