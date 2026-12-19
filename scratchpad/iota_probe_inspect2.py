import json
from pathlib import Path

p1 = Path("ci/b345_157eg_artifacts_32374248796/d972_b345_full_d2_dual_correlation_v2.json")
d1 = json.loads(p1.read_text())

ls = d1["lambda_support"]
print("lambda_support.count", ls["count"])
print("lambda_support.order", ls["order"])
print("lambda_support.rows type", type(ls["rows"]))
if isinstance(ls["rows"], list):
    print("rows len", len(ls["rows"]))
    print("row0", json.dumps(ls["rows"][0])[:500])
print()
lo = d1["lambda_oracle"]
for k,v in lo.items():
    if isinstance(v, (dict,list)):
        print(k, type(v).__name__, len(v))
    else:
        print(k, "=", v)
print()
corr = d1["correlation"]
for k,v in corr.items():
    if isinstance(v, (dict,list)):
        print(k, type(v).__name__, len(v), json.dumps(v)[:200] if isinstance(v,dict) else "")
    else:
        print(k, "=", v)
