## Simulates the exact failure mode item3 fixes: set DSDDryRunLimit as a
## dry-run wrapper would, THEN apply the SAME Unbind() calls the real launch
## script issues, and confirm the leaked binding is neutralized -- WITHOUT
## actually invoking the full driver (which would start the real 358-window
## sweep; out of scope for this syntax/mechanism test).
DSDDryRunLimit := 20;;
DSDCheckpointPath := "scratchpad/leaked_checkpoint_should_not_be_used.g";;
DSDDropLockPath := "scratchpad/leaked_lock_should_not_be_used.g";;
Print("BEFORE_UNBIND: DryRunLimit_bound=", IsBound(DSDDryRunLimit),
  " CheckpointPath_bound=", IsBound(DSDCheckpointPath),
  " DropLockPath_bound=", IsBound(DSDDropLockPath), "\n");;

## exact lines from drophunt_sweep_launch_v1.g:
Unbind(DSDDryRunLimit);;
Unbind(DSDCheckpointPath);;
Unbind(DSDDropLockPath);;

Print("AFTER_UNBIND: DryRunLimit_bound=", IsBound(DSDDryRunLimit),
  " CheckpointPath_bound=", IsBound(DSDCheckpointPath),
  " DropLockPath_bound=", IsBound(DSDDropLockPath), "\n");;
Print("ALL_DONE\n");;
