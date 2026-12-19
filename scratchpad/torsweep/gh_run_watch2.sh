#!/bin/bash
cd "C:/Users/81905/Desktop/shadow-atelier"
gh run watch 31515932255 --exit-status > scratchpad/torsweep/gh_run_31515932255.log 2>&1
echo "GH_RUN_31515932255_EXIT_CODE=$?" >> scratchpad/torsweep/gh_run_31515932255.log
echo "=== GH_RUN_31515932255_RESOLVED ==="
tail -100 scratchpad/torsweep/gh_run_31515932255.log
