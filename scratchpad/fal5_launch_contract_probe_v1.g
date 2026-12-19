## falsifier 5th preflight -- LAUNCH CONTRACT PROBE.
## (1) Does search/drophunt_sweep_launch_v1.g ("the REAL launch script")
##     inherit a previously-bound DSDDryRunLimit / checkpoint / lock path?
## (2) After a DROP/ANOMALY/BUG halt (which writes LastIndex := idx-1) and a
##     human lock-clear, does resume continue PAST the halt window, as the
##     clear-procedure header claims -- or back ONTO it?
## All state is written to scratchpad paths; search/certs/ is never touched.

## --- simulate the state a halt at index 6 leaves behind -------------------
PrintTo("scratchpad/fal5_probe_checkpoint.g",
  "DSDCheckpointSummary := rec(processed:=5, valid36_total:=7, valid71_total:=7, drops:=1, anomalies:=0, unknown:=0, bugs:=0);;\n",
  "DSDCheckpointLastIndex := 5;;\n");;
## (a halt at index 6 writes LastIndex := 6-1 = 5 and drops := 1)

## --- leak the dry-run harness's bindings, exactly as a same-session run would
DSDCheckpointPath := "scratchpad/fal5_probe_checkpoint.g";;
DSDDropLockPath   := "scratchpad/fal5_probe_droplock.g";;
DSDDryRunLimit    := 1;;

Print("FAL5_PRE_LAUNCH_BINDINGS ckpt=", DSDCheckpointPath, " lock=", DSDDropLockPath,
      " dryrunlimit=", DSDDryRunLimit, "\n");;
Print("FAL5_NOW_READING_THE_REAL_LAUNCH_SCRIPT\n");;
Read("search/drophunt_sweep_launch_v1.g");;
Print("FAL5_POST_LAUNCH_BINDINGS ckpt=", DSDCheckpointPath, " lock=", DSDDropLockPath,
      " dryrunlimit=", DSDDryRunLimit, "\n");;
Print("FAL5_RESUME_INDEX_WAS=", DSDResumeFrom, " (halt at 6 wrote last_completed=5)\n");;
Print("FAL5_SUMMARY_AFTER=", DSDSummary, "\n");;
Print("FAL5_PROBE_DONE\n");;
