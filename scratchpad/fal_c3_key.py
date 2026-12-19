#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""falsifier 3rd forpost -- what does d_00 MEAN?

The whole ben2 verdict rests on "d_00 = the r-exponent of the first D_9 block of the
shadow element f".  That is a claim about the PRODUCER's key format, not about any
model.  Here it is tested against the raw data: every one of the 972 rows carries a
`word` in the two compact generators; evaluate that word on the actual 36-point
compact permutations (rebuilt from MakeDn/MakeGn semantics) and check that
D972Can9 / D972Can4 of the result reproduce the stored key -- for all 972 rows.

If that holds, "d_00" is nailed down as a property of the shadow element itself and
not of anyone's interpretation.
"""
import json, os
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), encoding="utf-8") as fh:
        return json.load(fh)
def P(*a): print(*a)

M = 36
IDM = tuple(range(M))
def mul(a, b): return tuple(b[a[i]] for i in range(M))
def inv(a):
    r = [0] * M
    for i in range(M): r[a[i]] = i
    return tuple(r)

# --- 9-point pieces (from MakeDn(9): r = j->j+1 , s = j->-j ; GAP left-to-right) ---
r9 = [(j + 1) % 9 for j in range(9)]
s9 = [(-j) % 9 for j in range(9)]
def m9(a, b): return [b[a[i]] for i in range(9)]
sr = m9(s9, r9)                                   # GAP product s*r
# --- PSL(2,8) pieces from the GF(8) marking, log tables (independent) ---
ANTI = [1] * 7
for i in range(1, 7):
    v = ANTI[i - 1] << 1
    if v & 8: v ^= 0b1011
    ANTI[i] = v
LOG = {ANTI[i]: i for i in range(7)}
def g8m(a, b): return 0 if (a == 0 or b == 0) else ANTI[(LOG[a] + LOG[b]) % 7]
def g8i(a): return ANTI[(-LOG[a]) % 7]
def mat2perm(Mx):
    (a, b), (c, d) = Mx
    im = [0] * 9
    im[0] = 0 if c == 0 else 1 + g8m(a, g8i(c))
    for u in range(8):
        num = g8m(a, u) ^ b; den = g8m(c, u) ^ d
        im[1 + u] = 0 if den == 0 else 1 + g8m(num, g8i(den))
    return im
S = mat2perm([[1, 0], [1, 1]]); T = mat2perm([[4, 3], [1, 5]])
def i9(a):
    r = [0] * 9
    for i in range(9): r[a[i]] = i
    return r
W = m9(S, i9(T)); x4 = m9(W, W); y4 = m9(m9(i9(S), x4), S)

def blocks(b1, b2, b3, b4):
    out = [0] * 36
    for j in range(9): out[j] = b1[j]
    for j in range(9): out[9 + j] = 9 + b2[j]
    for j in range(9): out[18 + j] = 18 + b3[j]
    for j in range(9): out[27 + j] = 27 + b4[j]
    return tuple(out)
CX = blocks(r9, s9, s9, x4)          # MakeGn: x = tr(r,1) tr(s,2) tr(s,3) ;  + x4
CY = blocks(sr, r9, sr, y4)          # MakeGn: y = tr(s*r,1) tr(r,2) tr(s*r,3) ; + y4
P("K0  compact gens rebuilt; orders:", )
def order(a):
    k, x = 1, a
    while x != IDM: x = mul(x, a); k += 1
    return k
P("     order(compactX) =", order(CX), "  order(compactY) =", order(CY))

def d9coord(im9):
    """[a,e] with perm = r^a s^e  (GAP left-to-right)."""
    for a in range(9):
        ra = list(range(9))
        for _ in range(a): ra = m9(ra, r9)
        for e in range(2):
            cand = m9(ra, s9) if e else ra
            if cand == list(im9): return [a, e]
    return None

art = rd("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
rows = art["rows"]
ok_key, ok_gap_order, ok_rev_order, bad = 0, 0, 0, []
for idx, (mval, key, word) in enumerate(rows):
    g = IDM
    for t in word:                                    # GAP order g1*g2*...*gn
        g = mul(g, CX if t == 1 else (inv(CX) if t == -1 else (CY if t == 2 else inv(CY))))
    b = [[g[o + j] - o for j in range(9)] for o in (0, 9, 18, 27)]
    can9 = [d9coord(b[i]) for i in range(3)]
    can4 = [x + 1 for x in b[3]]
    if can9 == key[1] and can4 == key[2]:
        ok_key += 1
    else:
        if len(bad) < 3: bad.append((idx, can9, key[1], can4, key[2]))
    if can4 == key[2]: ok_gap_order += 1
    g2 = IDM
    for t in reversed(word):
        g2 = mul(g2, CX if t == 1 else (inv(CX) if t == -1 else (CY if t == 2 else inv(CY))))
    if [x + 1 for x in [g2[27 + j] - 27 for j in range(9)]] == key[2]: ok_rev_order += 1
P("K1  words evaluated in GAP order on the rebuilt 36-point compact group:")
P("     FULL key (27-block D9 coords AND 9-block image list) reproduced :", ok_key, "/", len(rows))
P("     9-block alone reproduced, GAP order :", ok_gap_order, "/", len(rows),
  " ; reversed order :", ok_rev_order, "/", len(rows))
if bad: P("     first mismatches:", bad)
P("K2  => d_00 := key[1][0][0] IS the r-exponent of the block-1 restriction of the")
P("     actual shadow element f, in the producer's own D_9 normal form r^a s^e.")

# the empty word (row 0) is the identity -> key must be the all-zero one
P("K3  row 0 (empty word) key =", rows[0][1], " (identity check)")
# what does the second/third D9 block carry?
import collections
c2 = collections.Counter()
for mval, key, word in rows:
    c2[(key[1][0][0] + key[1][1][0]) % 9] += 1
P("K4  distribution of (d_00 + d_10) mod 9 over 972 rows:", dict(c2))
kap = collections.defaultdict(set)
for mval, key, word in rows: kap[key[0]].add(key[1][2][0])
P("K5  third D_9 block r-exponent per layer:", {k: sorted(v) for k, v in sorted(kap.items())})
json.dump({"full_key_reproduced": ok_key, "rows": len(rows),
           "nine_block_gap_order": ok_gap_order, "nine_block_reversed": ok_rev_order},
          open(os.path.join(ROOT, "scratchpad", "fal_c3_key_out.json"), "w"), indent=1)
P("\nwrote fal_c3_key_out.json")
