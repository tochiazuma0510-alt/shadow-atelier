#!/bin/bash
K12_LOG="scratchpad/torsweep/k12_v3_t4t5_run_r4.log"
while true; do
  if grep -qE "DONE\.|STOP:|Traceback" "$K12_LOG" 2>/dev/null; then
    echo "=== K12_T4T5_R4_RESOLVED ==="
    tail -150 "$K12_LOG"
    break
  fi
  sleep 45
done
