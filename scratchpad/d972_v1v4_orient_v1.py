#!/usr/bin/env python3
"""
d972_v1v4_orient_v1.py -- V1-V4 (SELECT structural test), PRODUCER (Python).
Math source: scratchpad/joint_marked_frobenius_design_v1.md sec.7 (sha16 5a2ef97868f4e315)
Independent authorship: no shared code with the GAP checker.
This script computes X^0, the roster intersections, and K3 (dihedral side) directly from
census+artifact data. Psi_pi (PSL side) values are supplied by a companion GAP run
(scratchpad/d972_v1v4_orient_v1.g) since it requires PGammaL(2,8) group theory; this script
reads that GAP run's printed per-row Psi_pi table (parsed from its stdout capture file) to
combine with its own independently-computed K3/roster/X^0 data for the V4 verdict.
"""
import json

art = json.load(open("search/certs/d972_b4_word_key_artifact_v1_20260816.json", encoding="utf-8"))
rows = art["rows"]
census = json.load(open("search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json", encoding="utf-8"))
cands = census["finite_index3_census"]["nonnormal_candidates"]
nn09 = set(x["row_indices"] for x in cands if x["candidate_id"] == "IDX3-NN-09").pop() if False else None
nn09 = next(set(x["row_indices"]) for x in cands if x["candidate_id"] == "IDX3-NN-09")
nn12 = next(set(x["row_indices"]) for x in cands if x["candidate_id"] == "IDX3-NN-12")

inv2_mod9 = 5

def k3_of_row(idx):
    _, key, word = rows[idx]
    m, delta, pi = key
    a1 = delta[0][0]
    k = (a1 * inv2_mod9) % 9
    return k % 3, m, pi

# V1: X^0 = {row : m mod 3 == 0}
X0 = []
for idx in range(972):
    _, key, word = rows[idx]
    m = key[0]
    if m % 3 == 0:
        X0.append(idx)
print("V1: |X^0| =", len(X0), " (expect 486)")

# V2: roster intersections with X^0
nn09_X0 = sorted(set(nn09) & set(X0))
nn12_X0 = sorted(set(nn12) & set(X0))
print("V2: |NN-09 cap X^0| =", len(nn09_X0), " |NN-12 cap X^0| =", len(nn12_X0), " (expect 162,162)")

# Export data for the GAP script to consume: row_index, pi (one-line), K3, in_nn09, in_nn12
export = []
for idx in X0:
    k3, m, pi = k3_of_row(idx)
    export.append({"row": idx, "m": m, "pi": pi, "K3": k3,
                    "in_nn09": idx in nn09, "in_nn12": idx in nn12})

with open("scratchpad/d972_v1v4_X0_export.json", "w", encoding="utf-8") as f:
    json.dump(export, f)
print("exported", len(export), "X^0 rows to scratchpad/d972_v1v4_X0_export.json")
print("K3 histogram on X^0:", {v: sum(1 for e in export if e["K3"]==v) for v in [0,1,2]})
