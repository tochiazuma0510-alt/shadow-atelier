import json
d = json.loads(open('ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json', encoding='utf-8').read())
rows = d["canonical_roof_powers"]["rows"]
print("n roof rows", len(rows))
for i, r in enumerate(rows):
    print(i, "exponent", r.get("exponent"), "row_index", r.get("row_index"), "word_len", len(r["word"]))

recs = d["correction_fibre"]["records"]
print("n correction records", len(recs))
print("keys of record0", list(recs[0].keys()))
for i in range(3):
    print(i, "word_len", len(recs[i]["word"]), {k: v for k, v in recs[i].items() if k != "word"})
lens = [len(r["word"]) for r in recs]
print("correction word len min/max", min(lens), max(lens))
