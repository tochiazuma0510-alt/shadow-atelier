import json
from pathlib import Path

p1 = Path("ci/b345_157eg_artifacts_32374248796/d972_b345_full_d2_dual_correlation_v2.json")
p2 = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")

d1 = json.loads(p1.read_text())
d2 = json.loads(p2.read_text())

def show(d, path, keys):
    print("====", path, "====")
    for k in keys:
        v = d.get(k)
        t = type(v).__name__
        if isinstance(v, dict):
            print(f"  {k}: dict keys={list(v.keys())[:20]}")
        elif isinstance(v, list):
            print(f"  {k}: list len={len(v)} sample0={json.dumps(v[0])[:300] if v else None}")
        else:
            print(f"  {k}: {t} = {json.dumps(v)[:300]}")

show(d1, p1, ["correlation","normalized_dual","lambda_support","lambda_oracle","status","terminal_token","reason","claims"])
print()
show(d2, p2, ["correlation","translation_block","base_columns","lambda_support","lambda_oracle","status","terminal_token","claims","directed_base_support","directed_surgery","prefix"])
