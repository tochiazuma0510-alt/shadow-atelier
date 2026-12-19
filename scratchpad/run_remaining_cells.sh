#!/bin/bash
set -u
cd "C:\Users\81905\Desktop\shadow-atelier"
CELLS="A_k8_m4 A_k8_m5 A_k8_m6 A_k10_m6 B_k7_m5 B_k7_m6 B_k9_m4 B_k9_m5 B_k9_m6 C_k8_m5 C_k8_m6 C_k10_m4 C_k10_m5 C_k10_m6"
MASTER_LOG="scratchpad/r4_batch_master.log"
: > "$MASTER_LOG"
for c in $CELLS; do
  echo "START $c $(date)" >> "$MASTER_LOG"
  powershell -Command ".\gap.ps1 search\probe\wac_v1\r4cells\r4_cell_${c}.g" >> "scratchpad/r4_cell_${c}.log" 2>&1
  echo "CELL_COMPLETE $c $(date)" >> "$MASTER_LOG"
done
echo "ALL_CELLS_DONE $(date)" >> "$MASTER_LOG"
