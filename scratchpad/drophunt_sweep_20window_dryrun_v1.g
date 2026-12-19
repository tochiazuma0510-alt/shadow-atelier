## item 8 (裁定1773): 20-window re-dry-run using the item-2 design (v3 driver,
## batch file already built for all 358 windows -- see
## search/certs/drophunt_lins_batch_v1_20260829.g / DLB_STATUS=BATCH_COMPLETE).
## Separate checkpoint/lock paths from the real launch so this dry run never
## contaminates the eventual real-launch checkpoint state.
DSDCheckpointPath := "scratchpad/drophunt_sweep_20window_checkpoint_v1.g";;
DSDDropLockPath := "scratchpad/drophunt_sweep_20window_droplock_v1.g";;
DSDDryRunLimit := 20;;
Read("search/drophunt_sweep_driver_v3.g");;
