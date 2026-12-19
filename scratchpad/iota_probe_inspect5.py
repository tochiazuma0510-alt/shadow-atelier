import json
from pathlib import Path

p = Path("ci/b345_157ed_artifacts_32342044284/d972_b345_triple_cube_raw_lambda_census_v1.json")
d = json.loads(p.read_text())

def dump(name, v, depth=0):
    ind = "  "*depth
    if isinstance(v, dict):
        print(f"{ind}{name}: dict")
        for k2,v2 in v.items():
            if isinstance(v2,(dict,list)):
                print(f"{ind}  {k2}: {type(v2).__name__} len={len(v2)}")
            else:
                print(f"{ind}  {k2} = {json.dumps(v2)[:200]}")
    elif isinstance(v, list):
        print(f"{ind}{name}: list len={len(v)} sample={json.dumps(v[0])[:300] if v else None}")

for key in ["cube_universe","census","claim_flags","lambda_oracle","predecessor_target6","formula_canaries"]:
    dump(key, d[key])
    print()
