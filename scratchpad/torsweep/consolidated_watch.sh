#!/bin/bash
K12_LOG="scratchpad/torsweep/k12_v3_t4t5_run.log"
K13_LOG="scratchpad/torsweep/k13_hnf_construct_v1.log"
k12_done=0
k13_done=0
while true; do
  if [ "$k12_done" -eq 0 ] && grep -qE "DONE\.|STOP:|Traceback" "$K12_LOG" 2>/dev/null; then
    echo "=== K12_T4T5_RESOLVED ==="
    tail -100 "$K12_LOG"
    k12_done=1
  fi
  if [ "$k13_done" -eq 0 ] && grep -qE "DONE\.|STOP:|Traceback" "$K13_LOG" 2>/dev/null; then
    echo "=== K13_HNF_RESOLVED ==="
    tail -100 "$K13_LOG"
    k13_done=1
  fi
  if [ "$k12_done" -eq 1 ] && [ "$k13_done" -eq 1 ]; then
    echo "=== BOTH_LANES_RESOLVED ==="
    break
  fi
  sleep 45
done
