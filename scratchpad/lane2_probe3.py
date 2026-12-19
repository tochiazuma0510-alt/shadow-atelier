import json
from pathlib import Path
from collections import Counter

p2 = Path("ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json")
d2 = json.loads(p2.read_text())

tb = d2["translation_block"]
cols = tb["columns"]
print("column_count", tb["column_count"], "len(cols)", len(cols))
print("rank_gain", tb["rank_gain"])
indep = [c["independent"] for c in cols]
print("independent flags", indep, "all True:", all(indep))
relidx = [c["relator_index"] for c in cols]
print("relator_index order", relidx)

per_col_keys = []
per_col_entrycount = []
for c in cols:
    rr = c["pivot"]["reduced_row"]["entries"]
    keys = set((e[0], e[1]) for e in rr)
    per_col_keys.append(keys)
    per_col_entrycount.append(len(rr))
print("entries per column:", per_col_entrycount)
print("unique keys per column:", [len(k) for k in per_col_keys])

n = len(per_col_keys)
overlap_counts = {}
union_all = set()
for i in range(n):
    union_all |= per_col_keys[i]
    for j in range(i+1, n):
        ov = len(per_col_keys[i] & per_col_keys[j])
        if ov:
            overlap_counts[(cols[i]["relator_index"], cols[j]["relator_index"])] = ov
print("nonzero pairwise overlaps count:", len(overlap_counts))
print(sorted(overlap_counts.items(), key=lambda kv: -kv[1])[:15])
print("union of all reduced-row keys across 11 columns:", len(union_all))
print("sum of per-column unique keys:", sum(len(k) for k in per_col_keys))

bc = d2["base_columns"]
occ = bc["occurrences"]
print()
print("base_columns occurrence_count", bc["occurrence_count"], "len(occ)", len(occ))
print("per_relator_counts", bc["per_relator_counts"], "sum", sum(bc["per_relator_counts"]))
print("per_component_counts", bc["per_component_counts"], "sum", sum(bc["per_component_counts"]))
print("sample occurrence keys", sorted(occ[0].keys()))

elem_counter = Counter((o["component"], o["element_hex"]) for o in occ)
dups = {k: v for k, v in elem_counter.items() if v > 1}
print("distinct (component,element) pairs among 76 occurrences:", len(elem_counter))
print("duplicated across relators (count>1):", len(dups), "example:", list(dups.items())[:5])

# pivot element reused across columns?
pivot_keys = [(c["pivot"]["component"], c["pivot"]["element_hex"]) for c in cols]
print("distinct pivot (component,element) across 11 columns:", len(set(pivot_keys)))
