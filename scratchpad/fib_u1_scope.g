Read("search/probe/wac_v1/gap_output_prelude.g");
Read("search/gaplib_common.g");
total := 0;;
orders := [];;
for n in [6,12..600] do
  if SmallGroupsAvailable(n) then
    cnt := NumberSmallGroups(n);;
    if cnt <= 50000 then
      Add(orders, n);
      total := total + cnt;
    fi;
  fi;
od;
Print("U1 |orders|=", Length(orders), " total groups=", total, "\n");
QUIT;
