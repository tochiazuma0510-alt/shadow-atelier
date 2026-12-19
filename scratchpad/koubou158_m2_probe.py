"""Ad hoc probe (not the final cert-writer) for koubou158 M2 task.

Computes, using ONLY the shared core (search/koubou158_L3_core_v1_1.py):
  (A) L_ord = order of a12 (marks index 1, PB4 label 'a12') in E4.
  (B) outside_residues_complete_mod9 cross-check: does the receipt's
      6-element set {1,2,4,5,7,8} equal {m mod 9 : gcd(2m+1,9)=1} for
      m=0..8?
  (C) standalone enumeration of Pi4[3] (pc-only, ignoring the Q4/perm
      component) to get its order directly (for task 2's cross-check).

Does NOT attempt the roofkey(m1, FIXED_WORD) sweep -- that convention is
not resolvable from the receipt without guessing (see final report).
"""
import json
import sys
from pathlib import Path
from collections import deque
from math import gcd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search"))
import koubou158_L3_core_v1_1 as core

ROOT = Path(__file__).resolve().parents[1]
q3_path = ROOT / core.Q3_CHIEF
sha = core.sha_file(q3_path)
size = q3_path.stat().st_size
print("q3_chief sha256:", sha, "bytes:", size)
assert sha == core.Q3_CHIEF_SHA, "SHA MISMATCH"
assert size == core.Q3_CHIEF_BYTES, "SIZE MISMATCH"

q3 = json.loads(q3_path.read_text(encoding="utf-8"))
e4 = core.E4(q3)

# (A) L_ord of a12 = e4.gen(1)
a12 = e4.gen(1)
cur = a12
L_ord = 1
seen_perm_pc = {(a12[0], a12[1])}
while True:
    cur = e4.mul(cur, a12)
    if cur == e4.identity:
        L_ord += 1
        break
    L_ord += 1
    if L_ord > 10000:
        raise RuntimeError("order search exceeded 10000 -- something is off")
print("L_ord (order of a12 in E4) =", L_ord)

# double check via component orders for sanity (not a substitute for direct order)
perm_only_order = 1
p = a12[0]
cp = p
while cp != core.perm_one(e4.degree):
    cp = core.perm_mul(cp, p)
    perm_only_order += 1
pc_only_order = 1
pcur = a12[1]
while pcur != e4.pc.one():
    pcur = e4.pc.mul(pcur, a12[1])
    pc_only_order += 1
print("perm-component-only order of a12 (in Q4 alone) =", perm_only_order)
print("pc-component-only order of a12 (in Pi4[3] alone) =", pc_only_order)

# (B) outside_residues_complete_mod9 cross-check
receipt_set = set(q3["canonical_roof_powers"]["outside_residues_complete_mod9"])
candidate_set = {m % 9 for m in range(9) if gcd(2 * m + 1, 9) == 1}
print("receipt outside_residues_complete_mod9 =", sorted(receipt_set))
print("{m mod 9 : gcd(2m+1,9)=1} for m=0..8   =", sorted(candidate_set))
print("MATCH:", receipt_set == candidate_set)

# also try the "exponent not divisible by 3" reading (what the GAP producer
# actually computes: all{[1,2,4,5,7,8]} i.e. exponents 1..8 not div by 3)
alt_set = {e for e in range(9) if e % 3 != 0} - {0}
print("{e in 1..8 : e mod 3 != 0}            =", sorted(alt_set))

# (C) standalone Pi4[3] enumeration (pc-only BFS)
pc = e4.pc
seen = {pc.one()}
queue = deque([pc.one()])
gens = [core.gen_pcvec(i) for i in range(1, core.N_GEN + 1)]
while queue:
    v = queue.popleft()
    for g in gens:
        nv = pc.mul(v, g)
        if nv not in seen:
            seen.add(nv)
            queue.append(nv)
print("standalone |Pi4[3]| via pc BFS =", len(seen))
print("receipt PB4 order_decimal      =", q3["groups"]["PB4"]["order_decimal"])
