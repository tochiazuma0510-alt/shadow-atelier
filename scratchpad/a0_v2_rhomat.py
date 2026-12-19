#!/usr/bin/env python3
"""a0_v2_rhomat.py -- errata R1(b): the matrix M_rho of rho_*: Z -> Z_G in the chord bases (BFS tree T of Cayley(Q0),
BFS tree T_G of Cayley(G)); column of a Q0-chord = signed traversal counts of the projected closed walk on the G-chords.
Executed part: scan Q0-chords in BFS order until the columns span Z_G (rank 505), record the 505 pivot chords.
Not executed: the expansion b(e) = P^-1 M_rho(e) of the remaining 1,469,160 chords (specification in the errata)."""
import json, hashlib, sys, time
from array import array
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; SP = ROOT / "scratchpad"; T0 = time.time()
def lap(m): print("[%6.1fs] %s" % (time.time() - T0, m)); sys.stdout.flush()
def canon(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(v): return hashlib.sha256(canon(v)).hexdigest()
D = json.loads((SP / "a0_v2_words.json").read_text())
def perm(row): return bytes(x - 1 for x in row)
def pm(a, b): return bytes(map(b.__getitem__, a))
def pinv(a):
    o = bytearray(len(a))
    for i, x in enumerate(a): o[x] = i
    return bytes(o)
qa, qc = perm(D["Q0_marked_permutations"][0]), perm(D["Q0_marked_permutations"][1])
ID = bytes(range(36)); XG = {1: qa, -1: pinv(qa), 2: qc, -2: pinv(qc)}
GA, GC = bytes(qa[:9]), bytes(qc[:9]); IDG = bytes(range(9)); XGG = {1: GA, -1: pinv(GA), 2: GC, -2: pinv(GC)}
def bfs(start, XGm):
    index = {start: 0}; verts = [start]; parent = array("i", [-1]); pgen = array("b", [0]); tree = set(); qpos = 0
    while qpos < len(verts):
        h = verts[qpos]; hi = qpos; qpos += 1
        for g in (1, 2, -1, -2):
            hg = pm(h, XGm[g]); k = index.get(hg)
            if k is None:
                k = len(verts); index[hg] = k; verts.append(hg); parent.append(hi); pgen.append(g); tree.add((hi, g) if g > 0 else (k, -g))
    return index, verts, parent, pgen, tree
indexG, vertsG, parG, pgG, treeG = bfs(IDG, XGG); assert len(vertsG) == 504
chordsG = [(v, g) for v in range(504) for g in (1, 2) if (v, g) not in treeG]; assert len(chordsG) == 505
cidx = {e: i for i, e in enumerate(chordsG)}
index, verts, parent, pgen, tree = bfs(ID, XG); NQ = len(verts); assert NQ == 1469664
lap("both BFS done")
def wordv(v):
    w = []
    while v: w.append(pgen[v]); v = parent[v]
    return list(reversed(w))
def column(v, g):
    """M_rho column of the Q0-chord (v,g): signed G-chord traversal counts of rho(w_v g w_{vg}^-1)"""
    w = index[pm(verts[v], XG[g])]
    walk = wordv(v) + [g] + [-a for a in reversed(wordv(w))]
    col = np.zeros(505, dtype=np.int8); u = indexG[bytes(verts[v][:9])] if False else 0
    u = 0   # walks start at the identity of G
    for a in walk:
        if a > 0:
            e = (u, a); u = indexG[pm(vertsG[u], XGG[a])]
            if e in cidx: col[cidx[e]] = (col[cidx[e]] + 1) % 3
        else:
            u = indexG[pm(vertsG[u], XGG[a])]; e = (u, -a)
            if e in cidx: col[cidx[e]] = (col[cidx[e]] - 1) % 3
    assert u == 0
    return col
pivots = []   # (pivot coordinate, normalized vector)
def reduce(v):
    for p, pv in pivots:
        c = int(v[p])
        if c: v = (v - c * pv) % 3
    return v
piv_chords = []; scanned = 0; rank = 0
for v in range(NQ):
    for g in (1, 2):
        if (v, g) in tree: continue
        scanned += 1
        w = reduce(column(v, g))
        nz = np.nonzero(w)[0]
        if len(nz) == 0: continue
        p = int(nz[0])
        if w[p] == 2: w = (2 * w) % 3
        pivots.append((p, w)); piv_chords.append([v, g, [x + 1 for x in verts[v]]]); rank += 1
        if rank == 505: break
    if rank == 505: break
lap("rank %d reached after scanning %d Q0-chords (BFS order); last pivot chord vertex index %d" % (rank, scanned, piv_chords[-1][0]))
print("pivot chord list canonical sha256:", sha(piv_chords))
(SP / "a0_v2_rhomat_pivots.json").write_text(json.dumps({"rank": rank, "scanned": scanned, "pivot_chords": piv_chords}, indent=0))
lap("A0V2_RHOMAT_DONE")
