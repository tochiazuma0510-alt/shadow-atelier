#!/usr/bin/env python3
"""a0_v2_seedcoef504.py (early-stop variant, 2026-09-03) -- errata R3: convert the 504-level chord solution into SEED COEFFICIENTS.

Unknowns c_{i,g} (i = seed 1..44, g in G = PSL(2,8) in BFS order): T_G = sum_{i,g} c_{i,g} A_g^G(g . J_G(r_i)).
Columns are the correlated rows C_i(g) of v437 (one shared g through the five induced automorphisms), computed as the
DIRECT G-level column of d_g r_i d_g^-1 with d_g the BFS tree word of g.  Zero columns are skipped in the elimination
but counted.  Incremental echelon over F3 with combination tracking (numpy int8), so the solution uses only
rank-raising generator rows.  Then: nu bookkeeping, the canonical Q0-lift z_0 (same words over Q0, direct columns),
T_res = pi_H(T) - A_g(z_0), rho_*(T_res) = 0 check.  Own implementation.  Early stop: the elimination order (seeds ascending, g in BFS order) is fixed, so
stopping at the first seed after which T_G lies in the span gives the same pivot set and the same solution as the full loop.
"""
import json, hashlib, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; SP = ROOT / "scratchpad"; T0 = time.time()
def lap(m): print("[%6.1fs] %s" % (time.time() - T0, m)); sys.stdout.flush()
def canon(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(v): return hashlib.sha256(canon(v)).hexdigest()
D = json.loads((SP / "a0_v2_words.json").read_text()); rels, g760 = D["relators"], D["g760"]
def perm(row): return bytes(x - 1 for x in row)
def pm(a, b): return bytes(map(b.__getitem__, a))
def pinv(a):
    o = bytearray(len(a))
    for i, x in enumerate(a): o[x] = i
    return bytes(o)
def fr(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def mul(*ws):
    o = []
    for w in ws: o = fr(o + list(w))
    return o
def subst(w, imgs):
    o = []
    for a in w: o.extend(imgs[a - 1] if a > 0 else inv(imgs[-a - 1]))
    return fr(o)
def pp(ws): return fr([x for w in reversed(ws) for x in w])
def emb(w): return subst(w, [[1], [3]])
def hexw(f):
    x, y = [1], [2]; z = inv(pp([x, y])); u = inv(pp([y, x]))
    fxy = subst(f, [x, y]); fxz = subst(f, [x, z]); fyz = subst(f, [y, z]); fux = subst(f, [u, x]); fuy = subst(f, [u, y])
    return [pp([fxy, inv(fxz), fyz]), pp([inv(fux), inv(fxy), fuy])]
def ex(w): return [sum(1 if a == i else -1 if a == -i else 0 for a in w) for i in (1, 2)]
def vadd(u, w, s=1):
    o = dict(u)
    for k, c in w.items():
        x = (o.get(k, 0) + s * c) % 3
        if x: o[k] = x
        else: o.pop(k, None)
    return o
class Ctx:   # marked group context (Q0 or G): a, b, c perms; Fox rows; coarse class; direct columns
    def __init__(self, qa, qc):
        self.a, self.c = qa, qc; self.b = pinv(pm(qc, qa)); n = len(qa); self.ID = bytes(range(n))
        assert pm(pm(self.a, self.b), self.c) == self.ID
        self.GEN = {1: self.a, 2: self.b, 3: self.c}; self.GINV = {k: pinv(v) for k, v in self.GEN.items()}
        self.XG = {1: self.a, -1: pinv(self.a), 2: self.c, -2: pinv(self.c)}
        self._base = None
    def evq(self, w):
        p = self.ID
        for a in w: p = pm(p, self.XG[a])
        return p
    def fox_abc(self, w):
        p = self.ID; gr = {}
        for a in w:
            if a > 0:
                k = (a, p); gr[k] = (gr.get(k, 0) + 1) % 3; p = pm(p, self.GEN[a])
            else:
                p = pm(p, self.GINV[-a]); k = (-a, p); gr[k] = (gr.get(k, 0) - 1) % 3
        return {k: c for k, c in gr.items() if c}, p
    def coarse_class(self, gr, block):
        out = {}
        def add(k, c):
            x = (out.get(k, 0) + c) % 3
            if x: out[k] = x
            else: out.pop(k, None)
        for (idx, h), c in gr.items():
            if idx == 1:
                add((block, "zaug", b""), c); add((block, "b", pm(h, self.a)), -c); add((block, "c", pm(pm(h, self.a), self.b)), -c)
            elif idx == 2: add((block, "b", h), c)
            else: add((block, "c", h), c)
        return out
    def physical(self, word, block):
        hw = emb(hexw(word)[block - 1]); gr, val = self.fox_abc(hw); assert val == self.ID
        return self.coarse_class(gr, block)
    def base(self):
        if self._base is None: self._base = vadd(self.physical(g760, 1), self.physical(g760, 2))
        return self._base
    def target(self): return {k: (-c) % 3 for k, c in self.base().items()}
    def direct_column(self, cword):
        out = {}
        for b in (1, 2): out = vadd(out, self.physical(mul(g760, cword), b))
        return vadd(out, self.base(), -1)
qa36, qc36 = perm(D["Q0_marked_permutations"][0]), perm(D["Q0_marked_permutations"][1])
Q = Ctx(qa36, qc36); G = Ctx(bytes(qa36[:9]), bytes(qc36[:9]))
TG = G.target(); TQ = Q.target()
# BFS over G (same rule as before) -> tree words d_g
index = {G.ID: 0}; verts = [G.ID]; parent = [-1]; pgen = [0]; qpos = 0
while qpos < len(verts):
    h = verts[qpos]; hi = qpos; qpos += 1
    for g in (1, 2, -1, -2):
        hg = pm(h, G.XG[g])
        if hg not in index: index[hg] = len(verts); verts.append(hg); parent.append(hi); pgen.append(g)
assert len(verts) == 504
def wordv(v):
    w = []
    while v: w.append(pgen[v]); v = parent[v]
    return list(reversed(w))
words = [wordv(v) for v in range(504)]
assert all(G.evq(words[v]) == verts[v] for v in range(504))
allkeys = [(b, l, h) for b in (1, 2) for l in ("b", "c") for h in sorted(verts)] + [(1, "zaug", b""), (2, "zaug", b"")]
kidx = {k: i for i, k in enumerate(allkeys)}; R = len(allkeys)
def vec(row):
    v = np.zeros(R, dtype=np.int8)
    for k, c in row.items(): v[kidx[k]] = c
    return v
pivots = []          # (pivot index, vector, combo dict {col_id: coef}) ; vector = sum_{cid} coef * column(cid)
def reduce(v, combo):
    for p, pv, pc in pivots:
        c = int(v[p])
        if c:
            v = (v - c * pv) % 3
            for cid, cc in pc.items():
                x = (combo.get(cid, 0) - c * cc) % 3
                if x: combo[cid] = x
                else: combo.pop(cid, None)
    return v, combo
ncols = 0; nzero = 0; rank = 0
for i, r in enumerate(rels, 1):
    if not r: nzero += 504; ncols += 504; continue
    for v in range(504):
        ncols += 1
        col = G.direct_column(mul(words[v], r, inv(words[v])))
        if not col: nzero += 1; continue
        cid = (i, v)
        w, combo = reduce(vec(col), {cid: 1})
        nz = np.nonzero(w)[0]
        if len(nz) == 0: continue
        p = int(nz[0])
        if w[p] == 2: w = (2 * w) % 3; combo = {k: (2 * c) % 3 for k, c in combo.items()}
        pivots.append((p, w, combo)); rank += 1
    tw, tcombo = reduce(vec(TG), {})
    lap("seed %2d done: rank %d (columns so far %d, zero columns %d); T_G remainder nnz %d" % (i, rank, ncols, nzero, int(np.count_nonzero(tw))))
    if not np.any(tw):
        lap("EARLY STOP: T_G already in the span after seed %d (rank %d = dim A_g^G(K_G) of the chord route; later seeds cannot raise it)" % (i, rank)); break
if np.any(tw):
    print("T_G NOT in the span of the correlated seed rows (contradiction with the chord route) -- STOP"); sys.exit(1)
# T_G - sum_k c_k * pivot_k == 0  =>  T_G = sum_k c_k * pivot_k = sum_cid (sum_k c_k combo_k[cid]) column(cid)
coef = {cid: (-c) % 3 for cid, c in tcombo.items()}
acc = {}
for (i, v), c in coef.items(): acc = vadd(acc, G.direct_column(mul(words[v], rels[i - 1], inv(words[v]))), c)
assert acc == TG, "seed-coefficient solution does not reproduce T_G"
terms = sorted(([i, v, [x + 1 for x in verts[v]], words[v], c] for (i, v), c in coef.items()), key=lambda t: (t[0], t[1]))
sol_sha = sha(terms)
print("SEED-COEFFICIENT SOLUTION at rung 1: %d terms (c in {1,2}), seeds used %s" % (len(terms), sorted(set(t[0] for t in terms))))
print("  canonical sha256 of [[seed, g_index, g_one_line, tree_word, coef]] :", sol_sha)
print("  first terms:", terms[:6])
nu = [sum(c * ((ex(rels[i - 1])[k] // 18) % 3) for (i, v), c in coef.items()) % 3 for k in range(2)]
print("  nu of the literal correction word = %s ; cancel by r_1^m1 r_2^m2 : m1*(1,0)+m2*(2,2) = -nu" % nu)
z0cols = {}
for (i, v), c in coef.items(): z0cols = vadd(z0cols, Q.direct_column(mul(words[v], rels[i - 1], inv(words[v]))), c)
Tres = vadd(TQ, z0cols, -1)
def rho_star(row):
    out = {}
    for (b, l, h), c in row.items(): out = vadd(out, {(b, l, bytes(h[:9]) if l != "zaug" else b""): c})
    return out
print("  Q0-level canonical lift z_0 (same words over Q0): A_g(z_0) nnz %d ; T_res = pi_H(T) - A_g(z_0): nnz %d ; rho_*(T_res) == 0: %s"
      % (len(z0cols), len(Tres), rho_star(Tres) == {}))
pub = sorted([[k[0], k[1], [x + 1 for x in k[2]], c] for k, c in Tres.items()])
print("  T_res canonical sha256:", sha(pub), "; support by (block,label):", {str(bl): sum(1 for k in Tres if (k[0], k[1]) == bl) for bl in sorted(set((k[0], k[1]) for k in Tres))})
(SP / "a0_v2_seedcoef504.json").write_text(json.dumps({"terms": terms, "sha256": sol_sha, "rank_of_correlated_rows": rank, "columns": ncols, "zero_columns": nzero, "nu": nu, "T_res_sha256": sha(pub), "T_res_nnz": len(Tres)}, indent=0))
lap("A0V2_SEEDCOEF504_DONE")
