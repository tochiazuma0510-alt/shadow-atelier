import json
from pathlib import Path

p2 = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
d2 = json.loads(p2.read_text())

tb = d2["translation_block"]
print("column_count", tb["column_count"])
print("column_order", tb["column_order"])
cols = tb["columns"]
print("columns type", type(cols), len(cols) if isinstance(cols,list) else cols)
if isinstance(cols, list):
    print(json.dumps(cols[0], indent=1)[:1500])
print("rank_gain", tb.get("rank_gain"))
print("pivot_count_before_relator9", tb.get("pivot_count_before_relator9"))
print("pivot_count_after_relator9", tb.get("pivot_count_after_relator9"))
print("relator9_independent", tb.get("relator9_independent"))
print("lexfirst_active_provenance keys", list(tb.get("lexfirst_active_provenance",{}).keys()) if isinstance(tb.get("lexfirst_active_provenance"),dict) else tb.get("lexfirst_active_provenance"))

txt = json.dumps(d2)
for kw in ["cube","Cube","Gamma","CUBE","gamma_cube","inert"]:
    print(kw, "present:", kw in txt)
