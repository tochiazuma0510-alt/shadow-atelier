import json
with open('search/certs/koubou83_survival_v3_20260822.json', encoding='utf-8') as f:
    d = json.load(f)
print(type(d))
if isinstance(d, dict):
    print(list(d.keys()))
