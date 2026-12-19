#!/bin/bash
set -u
cd "C:\Users\81905\Desktop\shadow-atelier"
CELLS="C_k8_m5 C_k8_m6"
MASTER_LOG="scratchpad/r4_resume_master.log"
: > "$MASTER_LOG"
for c in $CELLS; do
  echo "START $c $(date)" >> "$MASTER_LOG"
  powershell -Command ".\gap.ps1 search\probe\wac_v1\r4cells\r4_cell_${c}.g" >> "scratchpad/r4_cell_${c}_resume.log" 2>&1
  echo "CELL_COMPLETE $c $(date)" >> "$MASTER_LOG"
done
echo "ALL_RESUME_DONE $(date)" >> "$MASTER_LOG"
