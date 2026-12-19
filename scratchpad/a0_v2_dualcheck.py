#!/usr/bin/env python3
"""a0_v2_dualcheck.py -- position of the small-support separators (12-key lambda_c, single-key lambda_1) in (3.5).

Lemma (addendum D.2): tau is Q0-invariant (M_x = M_y = 1), so K^perp = span(tau_1, tau_2) consists of Q0-invariant
functionals on Z.  A functional lambda on Ybar^2 is a (3.5) certificate iff A_g^* lambda restricted to Z lies in that
span.  If A_g^* lambda (as a functional on the edge space R^2) has support S with |S| * (max fundamental-cycle
length) < |Q0|, then Q0-invariance forces A_g^* lambda|_Z = 0, i.e. A_g^* lambda is a coboundary; if Cayley(Q0) minus
S is connected this forces A_g^* lambda = 0 on R^2.  So: lambda is a certificate  <=>  A_g^* lambda = 0 on R^2.
This script computes S for both functionals (exactly, through the inverse automorphisms), checks A_g^* lambda != 0,
and checks connectivity of Cayley(Q0) minus S.  Own implementation.
"""
import json, re, sys, time
from array import array
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; SP = ROOT / "scratchpad"; T0 = time.time()
def lap(m): print("[%6.1fs] %s" % (time.time() - T0, m)); sys.stdout.flush()
D = json.loads((SP / "a0_v2_words.json").read_text()); rels, g760 = D["relators"], D["g760"]
N = 36
def perm(row): return bytes(x - 1 for x in row)
def pm(a, b): return bytes(map(b.__getitem__, a))
def pinv(a):
    o = bytearray(len(a))
    for i, x in enumerate(a): o[x] = i
    return bytes(o)
ID = bytes(range(N)); qa, qc = perm(D["Q0_marked_permutations"][0]), perm(D["Q0_marked_permutations"][1]); qb = pinv(pm(qc, qa))
XG = {1: qa, -1: pinv(qa), 2: qc, -2: pinv(qc)}
def fr(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def subst(w, imgs):
    o = []
    for a in w: o.extend(imgs[a - 1] if a > 0 else inv(imgs[-a - 1]))
    return fr(o)
SUBS = {"fxy": ([1], [2]), "fxz": ([1], [-1, -2]), "fyz": ([2], [-1, -2]), "fux": ([-2, -1], [1]), "fuy": ([-2, -1], [2])}
SUBINV = {"fxy": ([1], [2]), "fxz": ([1], [-2, -1]), "fyz": ([-1, -2], [1]), "fux": ([2], [-2, -1]), "fuy": ([-1, -2], [2])}
def evq(w):
    p = ID
    for a in w: p = pm(p, XG[a])
    return p
for o in SUBS:   # sigma_o^-1 really inverts sigma_o on F(x,y)
    assert subst(subst([1], list(SUBS[o])), list(SUBINV[o])) == [1] and subst(subst([2], list(SUBS[o])), list(SUBINV[o])) == [2]
def vadd(u, w, s=1):
    o = dict(u)
    for k, c in w.items():
        x = (o.get(k, 0) + s * c) % 3
        if x: o[k] = x
        else: o.pop(k, None)
    return o
def coarse_class(gr, block):
    out = {}
    def add(k, c):
        x = (out.get(k, 0) + c) % 3
        if x: out[k] = x
        else: out.pop(k, None)
    for (idx, h), c in gr.items():
        if idx == 1:
            add((block, "zaug", b""), c); add((block, "b", pm(h, qa)), -c); add((block, "c", pm(pm(h, qa), qb)), -c)
        elif idx == 2: add((block, "b", h), c)
        else: add((block, "c", h), c)
    return out
# BFS (same rule as a0_v2_floor.py)
index = {ID: 0}; verts = [ID]; parent = array("i", [-1]); pgen = array("b", [0]); qpos = 0
while qpos < len(verts):
    h = verts[qpos]; hi = qpos; qpos += 1
    for g in (1, 2, -1, -2):
        hg = pm(h, XG[g])
        if hg not in index:
            index[hg] = len(verts); verts.append(hg); parent.append(hi); pgen.append(g)
NQ = len(verts); assert NQ == 1469664; lap("BFS done")
def wordv(v):
    w = []
    while v: w.append(pgen[v]); v = parent[v]
    return list(reversed(w))
ONAMES = ["fxy", "fxz", "fyz", "fux", "fuy"]
JAC = {"fxy": {1: {1: [(1, [])]}, 2: {2: [(1, [])]}},
       "fxz": {1: {1: [(1, [])]}, 2: {1: [(-1, [-1])], 2: [(-1, [-1, -2])]}},
       "fyz": {1: {2: [(1, [])]}, 2: {1: [(-1, [-1])], 2: [(-1, [-1, -2])]}},
       "fux": {1: {1: [(-1, [-2, -1])], 2: [(-1, [-2])]}, 2: {1: [(1, [])]}},
       "fuy": {1: {1: [(-1, [-2, -1])], 2: [(-1, [-2])]}, 2: {2: [(1, [])]}}}
def psi(o, h): return evq(subst(wordv(index[h]), list(SUBS[o])))       # psi_o(h) via the BFS word
def psi_inv(o, u): return evq(subst(wordv(index[u]), list(SUBINV[o])))  # psi_o^-1(u)
for o in ONAMES:
    for v in (7, 1234, 99999): assert psi(o, psi_inv(o, verts[v])) == verts[v] and psi_inv(o, psi(o, verts[v])) == verts[v]
def A_o_key(o, g, h):   # A_o(e_{(g,h)}) as a row over F(x,y) keys
    out = {}; ph = psi(o, h)
    for gp, mons in JAC[o].get(g, {}).items():
        for s, mw in mons: out = vadd(out, {(gp, pm(ph, evq(mw))): s % 3})
    return out
Pfx = {o: evq(subst(g760, list(SUBS[o]))) for o in ONAMES}
SLOTS = [(1, "fyz", 1, Pfx["fyz"]), (1, "fxz", -1, Pfx["fyz"]), (1, "fxy", 1, pm(pm(Pfx["fyz"], pinv(Pfx["fxz"])), Pfx["fxy"])),
         (2, "fuy", 1, Pfx["fuy"]), (2, "fxy", -1, Pfx["fuy"]), (2, "fux", -1, pm(Pfx["fuy"], pinv(Pfx["fxy"])))]
def A_g_edge(g, h):
    out = {}
    for b, o, s, P in SLOTS:
        row = {(1 if gg == 1 else 3, pm(P, hh)): c for (gg, hh), c in A_o_key(o, g, h).items()}
        out = vadd(out, coarse_class(row, b), s)
    return out
def pullback_support(lam):
    """candidate edges e=(g,h) with lambda(A_g(e)) possibly nonzero, then exact coefficients."""
    cand = set()
    for (b, l, k) in lam:
        if l == "zaug": raise SystemExit("zaug key not handled (not needed)")
        for bb, o, s, P in SLOTS:
            if bb != b: continue
            for g in (1, 2):
                for gp, mons in JAC[o].get(g, {}).items():
                    for sg, mw in mons:
                        m = evq(mw)
                        targets = []
                        if gp == 2 and l == "c": targets.append(k)                              # c-key at k
                        if gp == 1 and l == "c": targets.append(pm(k, pinv(pm(qa, qb))))         # a-key at k (ab)^-1
                        if gp == 1 and l == "b": targets.append(pm(k, pinv(qa)))                 # a-key at k a^-1
                        for t in targets:
                            u = pm(pinv(P), pm(t, pinv(m)))         # psi_o(h) = P^-1 t m^-1
                            cand.add((g, psi_inv(o, u)))
    S = {}
    for (g, h) in cand:
        v = sum(c * lam.get(kk, 0) for kk, c in A_g_edge(g, h).items()) % 3
        if v: S[(g, h)] = v
    return S, len(cand)
lam1 = {(2, "c", perm([1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 10, 23, 22, 21, 20, 19, 27, 26, 25, 24, 32, 31, 30, 29, 28, 36, 35, 34, 33])): 1}
lamc = {(k["block"], k["label"], perm(k["q0_one_line_1based"])): k["coef"] for k in json.loads((SP / "a0_paper_coarse_dual_v1.json").read_text())["keys"]}
def connected_minus(S):
    bad = set(S)
    seen = bytearray(NQ); seen[0] = 1; stack = [0]; n = 1
    while stack:
        v = stack.pop(); h = verts[v]
        for g in (1, 2, -1, -2):
            if g > 0 and (g, h) in bad: continue
            hg = pm(h, XG[g])
            if g < 0 and (-g, hg) in bad: continue
            w = index[hg]
            if not seen[w]: seen[w] = 1; n += 1; stack.append(w)
    return n == NQ, n
for name, lam in (("lambda_1 (single key, block 2 c)", lam1), ("lambda_c (12 keys)", lamc)):
    S, ncand = pullback_support(lam)
    conn, n = connected_minus(S)
    print("%s: pullback A_g^*lambda on the edge space: support %d edges (from %d candidates), nonzero: %s ; Cayley(Q0) minus S connected: %s (%d vertices reached)"
          % (name, len(S), ncand, len(S) > 0, conn, n))
    print("   support edges (letter, prefix one-line): ", [(g, [x + 1 for x in h], c) for (g, h), c in list(S.items())[:14]])
lap("A0V2_DUALCHECK_DONE")
