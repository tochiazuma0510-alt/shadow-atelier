#!/bin/bash
cd "C:/Users/81905/Desktop/shadow-atelier"
# rate limit was exhausted (0/5000) around 17:59 UTC, reset ~18:01:42 UTC.
# Wait until remaining>0 before starting the watch to avoid an immediate
# repeat failure, then use a longer poll interval (30s vs default 3s) to
# avoid re-exhausting it over a long-running (many-job) workflow watch.
while true; do
  remaining=$(gh api rate_limit --jq '.rate.remaining' 2>/dev/null)
  if [ -n "$remaining" ] && [ "$remaining" -gt 100 ]; then
    break
  fi
  sleep 20
done
echo "rate limit OK (remaining=$remaining), starting watch with -i 30"
gh run watch 31515932255 --exit-status -i 30 > scratchpad/torsweep/gh_run_31515932255_v2.log 2>&1
echo "GH_RUN_31515932255_EXIT_CODE=$?" >> scratchpad/torsweep/gh_run_31515932255_v2.log
echo "=== GH_RUN_31515932255_RESOLVED ==="
tail -150 scratchpad/torsweep/gh_run_31515932255_v2.log
