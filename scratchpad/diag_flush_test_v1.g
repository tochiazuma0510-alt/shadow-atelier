## scratchpad/diag_flush_test_v1.g -- does AppendTo actually reach disk while GAP is still running?
LogStep := function(msg)
  AppendTo("scratchpad/diag_flush_test_v1.log", msg, "\n");
end;;
PrintTo("scratchpad/diag_flush_test_v1.log", "start\n");
LogStep("checkpoint 1");
# busy loop: waste real time without an external Sleep call
x := 0;;
for i in [1 .. 3000000000] do x := x + 1; od;
LogStep("checkpoint 2 (after busy loop)");
QUIT;
