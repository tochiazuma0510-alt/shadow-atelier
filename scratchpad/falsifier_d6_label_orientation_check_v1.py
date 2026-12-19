#!/usr/bin/env python3
"""falsifier / CV-9 D-6 judgement (裁定 1724(b)) — re-runnable evidence.

Establishes, from repo data only:
  F1. IDX3-NN-jj labels are EXACTLY the lexicographic rank of tuple(sorted(row_indices))
      among the 12 nonnormal index-3 subgroups.  => labels carry NO sign semantics.
  F2. NN-09 and NN-12 share the SAME pi-classes (phi_m) and differ ONLY by lambda -> -lambda.
      => the label pair realises exactly the c' = +-1 bit, and nothing else.
  F3. ORIENT (e) reproduced: symdiff (432) is entirely k mod 3 != 0; intersection (108)
      is entirely k mod 3 == 0.
Run from repo root.
"""
import json
from collections import defaultdict

ART = "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
CEN = "search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json"

rows = json.load(open(ART, encoding="utf-8"))["rows"]
cands = json.load(open(CEN, encoding="utf-8"))["finite_index3_census"]["nonnormal_candidates"]

# ---- F1 -------------------------------------------------------------------
order = sorted(cands, key=lambda r: tuple(sorted(r["row_indices"])))
f1 = [r["candidate_id"] for r in order] == ["IDX3-NN-%02d" % j for j in range(1, 13)]
print("F1 label == lexicographic rank of sorted(row_indices) :", f1)

by = {r["candidate_id"]: set(r["row_indices"]) for r in cands}
n9, n12 = by["IDX3-NN-09"], by["IDX3-NN-12"]

# ---- key decode: row = [m, [m, delta, pi], word]; delta_1 = r^(2k), 2^-1 = 5 mod 9
inv2 = {(2 * k) % 9: k for k in range(9)}


def mkp(i):
    m, kap, _w = rows[i]
    delta, pi = kap[1], tuple(kap[2])
    assert all(e == 0 for _, e in delta)
    k = inv2[delta[0][0]]
    assert delta[1][0] == (-2 * k) % 9
    return m, k, pi


# ---- F3 -------------------------------------------------------------------
sym, inter = n9 ^ n12, n9 & n12
print("F3 |NN09|=%d |NN12|=%d |symdiff|=%d |inter|=%d" % (len(n9), len(n12), len(sym), len(inter)))
print("F3 symdiff all k mod 3 != 0 :", all(mkp(i)[1] % 3 != 0 for i in sym))
print("F3 inter   all k mod 3 == 0 :", all(mkp(i)[1] % 3 == 0 for i in inter))

# ---- F2 -------------------------------------------------------------------
def classes(S):
    out = {}
    for m in sorted({mkp(i)[0] for i in S}):
        g = defaultdict(set)
        for i in S:
            mm, k, pi = mkp(i)
            if mm == m:
                g[k % 3].add(pi)
        assert sorted(len(v) for v in g.values()) == [3, 3, 3], (m, [len(v) for v in g.values()])
        out[m] = {kk: frozenset(v) for kk, v in g.items()}
    return out


c9, c12 = classes(n9), classes(n12)
same_phi = all(set(c9[m].values()) == set(c12[m].values()) for m in c9)
swapped = all(c9[m][0] == c12[m][0] and c9[m][1] == c12[m][2] and c9[m][2] == c12[m][1] for m in c9)
print("F2 same pi-class partition (phi_m common to both) :", same_phi)
print("F2 differ exactly by lambda -> -lambda (k1<->k2)  :", swapped)

# ---- the two defining homs (the ONLY recorded per-roster definitions) ------
for r in cands:
    if r["candidate_id"] in ("IDX3-NN-09", "IDX3-NN-12"):
        print(r["candidate_id"], "hom(gens[1,9,81,162]) =", r["source_hom_generator_images_one_line"],
              " fixed_point =", r["source_hom_fixed_point_one_based"])
