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
print("independent flags", indep)
print("all independent:", all(indep))

# collect reduced_row entries per column: (component, element_hex) -> coeff
per_col_keys = []
for c in cols:
    rr = c["reduced_row"]["entries"]
    keys = set((e[0], e[1]) for e in rr)
    per_col_keys.append(keys)
    print("col entries:", len(rr), "unique keys:", len(keys))

# overlap matrix
n = len(per_col_keys)
overlap_counts = {}
for i in range(n):
    for j in range(i+1, n):
        ov = len(per_col_keys[i] & per_col_keys[j])
        if ov:
            overlap_counts[(i+1, j+1)] = ov
print("nonzero pairwise overlaps:", len(overlap_counts))
print(sorted(overlap_counts.items(), key=lambda kv: -kv[1])[:10])

bc = d2["base_columns"]
occ = bc["occurrences"]
print("base_columns occurrence_count", bc["occurrence_count"], "len(occ)", len(occ))
print("per_relator_counts", bc["per_relator_counts"], "sum", sum(bc["per_relator_counts"]))
print("per_component_counts", bc["per_component_counts"], "sum", sum(bc["per_component_counts"]))
print("sample occurrence", occ[0])

# duplicate elements across relators in base_columns occurrences
elem_counter = Counter((o["component"], o["element_hex"]) for o in occ)
dups = {k: v for k, v in elem_counter.items() if v > 1}
print("distinct (component,element) pairs:", len(elem_counter), "occurrences total:", len(occ))
print("duplicated across relators (count>1):", len(dups))
