import json
from pathlib import Path

p2 = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
d2 = json.loads(p2.read_text())
cols = d2["translation_block"]["columns"]
for i, c in enumerate(cols, 1):
    print(i, sorted(c.keys()), "pivot_component" if "pivot" in c else None,
          len(c["reduced_row"]["entries"]) if "reduced_row" in c else "NO_REDUCED_ROW")
