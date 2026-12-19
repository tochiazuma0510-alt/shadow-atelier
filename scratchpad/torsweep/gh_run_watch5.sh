#!/bin/bash
cd "C:/Users/81905/Desktop/shadow-atelier"
remaining=$(gh api rate_limit --jq '.rate.remaining' 2>/dev/null)
if [ -z "$remaining" ] || [ "$remaining" -lt 100 ]; then
  while true; do
    remaining=$(gh api rate_limit --jq '.rate.remaining' 2>/dev/null)
    if [ -n "$remaining" ] && [ "$remaining" -gt 100 ]; then break; fi
    sleep 20
  done
fi
gh run watch 31537900578 --exit-status -i 30 > scratchpad/torsweep/gh_run_31537900578.log 2>&1
echo "GH_RUN_31537900578_EXIT_CODE=$?" >> scratchpad/torsweep/gh_run_31537900578.log
echo "=== GH_RUN_31537900578_RESOLVED ==="
tail -150 scratchpad/torsweep/gh_run_31537900578.log
