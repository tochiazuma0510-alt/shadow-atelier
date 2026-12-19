#!/usr/bin/env python3
"""a0_paper: extract the 44 compact relators, pc source words s_1..s_5, and g760.

Machine transcription only (no new mathematics).  Reuses the frozen compact()
builder of search/d972_r07_a0_compact_pc_invariant_owner_v1.py and the g760
construction of search/check_d972_r07_616_to_760_commutator_affine_rhs_v3.py.
Output: scratchpad/a0_paper_words_v1.json
"""
import importlib.util, json, hashlib, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(rel, name):
    p = ROOT / rel
    s = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
co = load("search/d972_r07_a0_compact_pc_invariant_owner_v1.py", "a0paper_compact_owner")
receipt = json.loads((ROOT / co.JOINT).read_bytes())
q3 = json.loads((ROOT / co.Q3).read_bytes())
for rel, (n, h) in co.PINS.items():
    if rel in (str(co.JOINT), str(co.Q3)):
        b = (ROOT / rel).read_bytes(); assert len(b) == n and hashlib.sha256(b).hexdigest() == h, rel
pres = co.compact(receipt, q3)
rels = pres["relators"]; src = pres["pc_source_words"]; gens = pres["pc_generators"]
print("compact_relator_count", pres["compact_relator_count"], "internal", pres["pc_internal_relator_count"], "actions", pres["action_relator_count"], "defects", pres["q0_defect_count"])
print("relators_sha256", pres["relators_sha256"])
print("pc_generators(state ids)", gens)
print("len s_i", [len(w) for w in src])
print("len r_i", [len(w) for w in rels])
cube = co.mul_word(src[0], src[0], src[0])
print("r_1 == s_1^3 :", rels[0] == cube)
for i in range(5):
    w = co.mul_word(src[i], src[i], src[i])
    print("internal relator", i+1, "is pure cube of s_%d:" % (i+1), rels[i] == w, "len", len(rels[i]))
def expsum(w):
    return [sum(1 if a == i else -1 if a == -i else 0 for a in w) for i in (1, 2)]
print("expsum s_i", [expsum(w) for w in src])
print("expsum r_i (first 10)", [expsum(w) for w in rels[:10]])
# g760 as in the frozen checker
W2 = (1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-2,1,1,2,1,1,-2,1,1,2,1,1,2,1,1,-2,1,1,-2,1,1,2,2,-1,-1,-2,-1)
W3 = (1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-2,1,1,2,1,2,2,1,2,2,-1,2,2,1,2,1,1,2,2,-1,-1,-2,-1,-1,2,-1,-1,-2,-2,-2,-1,-2,-2,1,2,1,1,-2,1)
f = co.reduce_word(list(W2) + co.reduce_word(co.inv_word(list(W3)) + list(W2)) * 8)
r = [1] * 108 + [-2] * 36
g = co.reduce_word(f + co.inv_word(r))
print("len f, g:", len(f), len(g), "expsum g", expsum(g), "sha(canon g)", co.sha(g))
out = {"g760": g, "relators": rels, "pc_source_words": src, "pc_generators": gens,
       "relators_sha256": pres["relators_sha256"], "registered_q0_relators": pres["registered_q0_relators"]}
Path(ROOT / "scratchpad/a0_paper_words_v1.json").write_text(json.dumps(out, separators=(",", ":")))
print("wrote scratchpad/a0_paper_words_v1.json")
