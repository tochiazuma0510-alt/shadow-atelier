import json
from pathlib import Path

p = Path("ci/b345_157ed_artifacts_32342044284/d972_b345_triple_cube_raw_lambda_census_v1.json")
d = json.loads(p.read_text())
print("top keys", list(d.keys()))
for k,v in d.items():
    if isinstance(v, (dict,list)):
        print(k, type(v).__name__, len(v))
    else:
        print(k, "=", json.dumps(v)[:200])
