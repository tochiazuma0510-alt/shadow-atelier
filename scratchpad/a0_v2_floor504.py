#!/usr/bin/env python3
"""a0_v2_floor504.py -- the exact linear system (3.4) of Sol 536, assembled and solved on Sol 537's PSL(2,8)=504 quotient.

This is the small-quotient verification of the (3.4) machinery: Z_G = cycle space of Cayley(G; x,y) (dim 505),
tau_G : Z_G -> H_1(Gamma_G; F3) in chord form (GAP: a0_v2_g504_output.txt), K_G = ker tau_G, A_g^G the chain map in
closed form (five induced automorphisms of G, Fox Jacobians, rho(prefixes), signs, coarse PB3 normal map), and the
question  T_G in A_g^G(K_G) ?  decided by Gaussian elimination over F3 (numpy).  Own implementation; no Sol code.
It is a second, formulation-independent route to the 504 floor of Sol 537/v437 (whose route is the exhaustive
seed-orbit closure); it is NOT that closure and does not replace Task538.
"""
import json, hashlib, random, re, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; SP = ROOT / "scratchpad"
random.seed(20260904); T0 = time.time()
def lap(msg): print("[%6.1fs] %s" % (time.time() - T0, msg)); sys.stdout.flush()
def canon(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(v): return hashlib.sha256(canon(v)).hexdigest()
# ---------------- GAP export (tau_G) ----------------
gtxt = (SP / "a0_v2_g504_output.txt").read_text(encoding="utf-8", errors="replace").replace("\\\r\n", "").replace("\\\n", "")
def glist(s): return json.loads(s.replace(" ", ""))
ords = glist(re.search(r"^A0V2G abelian_invariants (\[.*?\]) d3", gtxt, re.M).group(1))
tidx = [k for k, m in enumerate(ords) if m % 3 == 0]; d3 = len(tidx)
gens_x = glist(re.search(r"gens_x (\[.*?\]) gens_y", gtxt).group(1)); gens_y = glist(re.search(r"gens_y (\[.*?\])$", gtxt, re.M).group(1))
gam_exp = glist(re.search(r"^A0V2G gamma_k_exponents (.*)$", gtxt, re.M).group(1))
qraw_exp = glist(re.search(r"^A0V2G qraw_exponents (.*)$", gtxt, re.M).group(1))
act_x = glist(re.search(r"^A0V2G act_x (.*)$", gtxt, re.M).group(1)); act_y = glist(re.search(r"^A0V2G act_y (.*)$", gtxt, re.M).group(1))
assert re.search(r"all_chords_closed true", gtxt) and re.search(r"seed_exponents_all_zero true", gtxt)
chord_tau = {}
for m in re.finditer(r"^A0V2G chord (\d+) (\d) (\d+) true (\[.*?\])$", gtxt, re.M):
    e = glist(m.group(4)); chord_tau[(int(m.group(1)) - 1, int(m.group(2)))] = tuple(e[k] % 3 for k in tidx)
assert len(chord_tau) == 505
def red3(e): return tuple(e[k] % 3 for k in tidx)
lap("tau_G data: Gamma_G^ab invariants %s, d3=%d, [gamma_k] in H_1(Gamma_G;F3) = %s" % (ords, d3, [red3(e) for e in gam_exp]))
# ---------------- words, G ----------------
D = json.loads((SP / "a0_v2_words.json").read_text())
rels, src, g760, qraw = D["relators"], D["pc_source_words"], D["g760"], D["raw_q0_relators"]
def perm(row): return bytes(x - 1 for x in row)
def pm(a, b): return bytes(map(b.__getitem__, a))
def pinv(a):
    o = bytearray(len(a))
    for i, x in enumerate(a): o[x] = i
    return bytes(o)
qa36, qc36 = perm(D["Q0_marked_permutations"][0]), perm(D["Q0_marked_permutations"][1])
GA, GC = bytes(qa36[:9]), bytes(qc36[:9]); GB = pinv(pm(GC, GA)); IDG = bytes(range(9))
assert [x + 1 for x in GA] == gens_x and [x + 1 for x in GC] == gens_y, "G generators differ from GAP's action on [1..9]"
assert pm(pm(GA, GB), GC) == IDG
GEN = {1: GA, 2: GB, 3: GC}; GINV = {k: pinv(v) for k, v in GEN.items()}; XG = {1: GA, -1: pinv(GA), 2: GC, -2: pinv(GC)}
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
SUBS = {"fxy": ([1], [2]), "fxz": ([1], [-1, -2]), "fyz": ([2], [-1, -2]), "fux": ([-2, -1], [1]), "fuy": ([-2, -1], [2])}
def evq(w):
    p = IDG
    for a in w: p = pm(p, XG[a])
    return p
def fox_xy(w):
    p = IDG; gr = {}
    for a in w:
        if a > 0:
            k = (a, p); gr[k] = (gr.get(k, 0) + 1) % 3; p = pm(p, XG[a])
        else:
            p = pm(p, XG[a]); k = (-a, p); gr[k] = (gr.get(k, 0) - 1) % 3
    return {k: c for k, c in gr.items() if c}, p
def fox_abc(w):
    p = IDG; gr = {}
    for a in w:
        if a > 0:
            k = (a, p); gr[k] = (gr.get(k, 0) + 1) % 3; p = pm(p, GEN[a])
        else:
            p = pm(p, GINV[-a]); k = (-a, p); gr[k] = (gr.get(k, 0) - 1) % 3
    return {k: c for k, c in gr.items() if c}, p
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
            add((block, "zaug", b""), c); add((block, "b", pm(h, GA)), -c); add((block, "c", pm(pm(h, GA), GB)), -c)
        elif idx == 2: add((block, "b", h), c)
        else: add((block, "c", h), c)
    return out
def physical(word, block):
    hw = emb(hexw(word)[block - 1]); gr, val = fox_abc(hw); assert val == IDG
    return coarse_class(gr, block)
base = vadd(physical(g760, 1), physical(g760, 2)); TG = {k: (-c) % 3 for k, c in base.items()}
def direct_column(cword):
    out = {}
    for b in (1, 2): out = vadd(out, physical(mul(g760, cword), b))
    return vadd(out, base, -1)
# ---------------- BFS over G, chords, tau_G on rows ----------------
index = {IDG: 0}; verts = [IDG]; parent = [-1]; pgen = [0]; tree = set(); qpos = 0
while qpos < len(verts):
    h = verts[qpos]; hi = qpos; qpos += 1
    for g in (1, 2, -1, -2):
        hg = pm(h, XG[g]); k = index.get(hg)
        if k is None:
            k = len(verts); index[hg] = k; verts.append(hg); parent.append(hi); pgen.append(g); tree.add((hi, g) if g > 0 else (k, -g))
NG = len(verts); assert NG == 504
def wordv(v):
    w = []
    while v: w.append(pgen[v]); v = parent[v]
    return list(reversed(w))
chords = [(v, g) for v in range(NG) for g in (1, 2) if (v, g) not in tree]
assert len(chords) == 505 and set(chords) == set(chord_tau)
cyc = {}
for v, g in chords:
    w = index[pm(verts[v], XG[g])]; z, val = fox_xy(fr(wordv(v) + [g] + inv(wordv(w)))); assert val == IDG
    assert z.get((g, verts[v])) == 1 and all(((index[h], gg) in tree) or (index[h], gg) == (v, g) for (gg, h) in z), "fundamental cycle support"
    cyc[(v, g)] = z
def tauG(z):
    acc = [0] * d3
    for (g, h), c in z.items():
        t = chord_tau.get((index[h], g))
        if t:
            for k in range(d3): acc[k] += c * t[k]
    return tuple(a % 3 for a in acc)
ok1 = all(tauG(fox_xy(r)[0]) == (0,) * d3 for r in rels); print("tau_G(J_G(r_i)) == 0 for the 44 seeds:", ok1)
ok2 = all(tauG(fox_xy(q)[0]) == red3(qraw_exp[j]) for j, q in enumerate(qraw)); print("tau_G(J_G(q_j)) == [Theta(q_j)] in H_1(Gamma_G;F3) for the 19 raw relators:", ok2, [tauG(fox_xy(q)[0]) for q in qraw])
ok3 = all(tauG(fox_xy(s)[0]) == red3(gam_exp[k]) for k, s in enumerate(src)); print("tau_G(J_G(s_k)) == [gamma_k] for k=1..5:", ok3)
# ---------------- chain map A_g^G ----------------
ONAMES = ["fxy", "fxz", "fyz", "fux", "fuy"]
JAC = {"fxy": {1: {1: [(1, [])]}, 2: {2: [(1, [])]}},
       "fxz": {1: {1: [(1, [])]}, 2: {1: [(-1, [-1])], 2: [(-1, [-1, -2])]}},
       "fyz": {1: {2: [(1, [])]}, 2: {1: [(-1, [-1])], 2: [(-1, [-1, -2])]}},
       "fux": {1: {1: [(-1, [-2, -1])], 2: [(-1, [-2])]}, 2: {1: [(1, [])]}},
       "fuy": {1: {1: [(-1, [-2, -1])], 2: [(-1, [-2])]}, 2: {2: [(1, [])]}}}
psi_letter = {o: {a: evq(subst([a], list(SUBS[o]))) for a in (1, -1, 2, -2)} for o in ONAMES}
psi_idx = {}
for o in ONAMES:
    tab = [0] * NG
    for v in range(1, NG): tab[v] = index[pm(verts[tab[parent[v]]], psi_letter[o][pgen[v]])]
    assert len(set(tab)) == NG, "psi_o^G not bijective"
    psi_idx[o] = tab
def psi(o, h): return verts[psi_idx[o][index[h]]]
def A_o(o, z):
    out = {}
    for (g, h), c in z.items():
        ph = psi(o, h)
        for gp, mons in JAC[o].get(g, {}).items():
            for s, mw in mons: out = vadd(out, {(gp, pm(ph, evq(mw))): (s * c) % 3})
    return out
def ltrans(z, P): return {(g, pm(P, h)): c for (g, h), c in z.items()}
def to_abc(z): return {(1 if g == 1 else 3, h): c for (g, h), c in z.items()}
Pfx = {o: evq(subst(g760, list(SUBS[o]))) for o in ONAMES}
SLOTS = [(1, "fyz", 1, Pfx["fyz"]), (1, "fxz", -1, Pfx["fyz"]), (1, "fxy", 1, pm(pm(Pfx["fyz"], pinv(Pfx["fxz"])), Pfx["fxy"])),   # = identity by hex_1(g760)=1
         (2, "fuy", 1, Pfx["fuy"]), (2, "fxy", -1, Pfx["fuy"]), (2, "fux", -1, pm(Pfx["fuy"], pinv(Pfx["fxy"])))]
def A_g(z):
    out = {}
    for b, o, s, P in SLOTS: out = vadd(out, coarse_class(to_abc(ltrans(A_o(o, z), P)), b), s)
    return out
cols = [A_g(fox_xy(r)[0]) if r else {} for r in rels]
ok4 = all(cols[i] == direct_column(rels[i]) for i in range(44) if rels[i]); print("A_g^G(J_G(r_i)) == direct G-level column for the 44 seeds:", ok4)
ok5 = all(A_g(fox_xy(q)[0]) == direct_column(q) for q in qraw if q); print("A_g^G(J_G(q_j)) == direct G-level column for the 19 raw relators:", ok5)
lap("chain map A_g^G verified")
# ---------------- assemble (3.4)_G and solve over F3 ----------------
keys = sorted(set(k for c in cols for k in c) | set(TG) | set(k for e in chords for k in A_g(cyc[e])), key=lambda k: (k[0], k[1], k[2]))
allkeys = [(b, l, h) for b in (1, 2) for l in ("b", "c") for h in sorted(verts)] + [(1, "zaug", b""), (2, "zaug", b"")]
kidx = {k: i for i, k in enumerate(allkeys)}; assert all(k in kidx for k in keys)
R = len(allkeys) + d3; C = len(chords)
M = np.zeros((R, C), dtype=np.int64)
for ci, e in enumerate(chords):
    for k, c in A_g(cyc[e]).items(): M[kidx[k], ci] = c
    for t in range(d3): M[len(allkeys) + t, ci] = chord_tau[e][t]
rhs = np.zeros((R, 45), dtype=np.int64)          # column 0 = T_G, columns 1..44 = the seed columns (must be members)
for k, c in TG.items(): rhs[kidx[k], 0] = c
for i in range(44):
    for k, c in cols[i].items(): rhs[kidx[k], i + 1] = c
def eliminate(A):
    """row-reduce A over F3 (in place copy); returns (reduced, pivot columns, transformation E with E A_orig = reduced)"""
    A = A.copy() % 3; n, m = A.shape; E = np.eye(n, dtype=np.int64); r = 0; piv = []
    for c in range(m):
        rows = np.nonzero(A[r:, c])[0]
        if len(rows) == 0: continue
        p = r + rows[0]
        if p != r: A[[r, p]] = A[[p, r]]; E[[r, p]] = E[[p, r]]
        if A[r, c] == 2: A[r] = (2 * A[r]) % 3; E[r] = (2 * E[r]) % 3
        f = A[:, c].copy(); f[r] = 0
        nz = np.nonzero(f)[0]
        if len(nz): A[nz] = (A[nz] - np.outer(f[nz], A[r])) % 3; E[nz] = (E[nz] - np.outer(f[nz], E[r])) % 3
        piv.append(c); r += 1
        if r == n: break
    return A, piv, E
Aug = np.concatenate([M, rhs], axis=1)
Red, piv, E = eliminate(Aug)
rank_M = sum(1 for p in piv if p < C)
rank_tau = int(np.linalg.matrix_rank(M[len(allkeys):, :].astype(float))) if d3 else 0
# rank of tau rows over F3 (small): direct
tau_rows = M[len(allkeys):, :]
rt, _, _ = eliminate(tau_rows); rank_tau = int((rt.sum(axis=1) > 0).sum())
rank_A_only = len(eliminate(M[:len(allkeys), :])[1])
inconsistent = [p - C for p in piv if p >= C]           # rhs columns that became pivots (=> not in the column space)
print("dim Z_G = %d ; rank tau_G rows = %d ; dim K_G = %d ; rank [A;tau] = %d ; dim A_g^G(K_G) = %d ; rank A_g^G(Z_G) = %d ; dim ker(A_g^G|K_G) = %d"
      % (C, rank_tau, C - rank_tau, rank_M, rank_M - rank_tau, rank_A_only, (C - rank_tau) - (rank_M - rank_tau)))
member = [i not in inconsistent for i in range(45)]
print("seed columns (44) all members of A_g^G(K_G):", all(member[1:]), "; non-members:", [i for i in range(1, 45) if not member[i]])
print("T_G in A_g^G(K_G) ? ->", "YES" if member[0] else "NO")
if member[0]:
    # extract a solution: back-substitute from the reduced system restricted to columns [M | T_G]
    Red2, piv2, E2 = eliminate(np.concatenate([M, rhs[:, :1]], axis=1))
    sol = np.zeros(C, dtype=np.int64)
    for r, p in enumerate(piv2): sol[p] = Red2[r, C]
    z = {}
    for ci, e in enumerate(chords):
        if sol[ci]: z = vadd(z, cyc[e], int(sol[ci]))
    okz = (A_g(z) == TG) and (tauG(z) == (0,) * d3)
    print("solution z: %d nonzero chord coefficients, A_g^G(z) == T_G and tau_G(z) == 0 :" % int((sol != 0).sum()), okz, "; sha256 of coefficient vector", hashlib.sha256(bytes(int(x) for x in sol)).hexdigest())
    print("READING: quotient membership only (Sol 537 F3): the 504 floor does not decide A0; the Q0-level system (3.4) is the next exact stage")
else:
    # certificate: a row of E that is zero on the M-part and nonzero on the T_G column
    zero_rows = [r for r in range(R) if not Red[r, :C].any() and Red[r, C] != 0]
    lam = E[zero_rows[0]] % 3
    assert not ((lam @ M) % 3).any() and (lam @ rhs[:, 0]) % 3 != 0
    lamH = {allkeys[i]: int(lam[i]) for i in range(len(allkeys)) if lam[i]}; mu = [int(lam[len(allkeys) + t]) for t in range(d3)]
    val = sum(c * TG.get(k, 0) for k, c in lamH.items()) % 3
    print("CERTIFICATE (3.5)_G: lambda_H support %d keys, mu = %s, lambda_H(T_G) = %d, lambda_H on 44 seed columns all zero: %s"
          % (len(lamH), mu, val, all(sum(c * col.get(k, 0) for k, c in lamH.items()) % 3 == 0 for col in cols)))
    supp = {}
    for (b, l, h) in lamH: supp[(b, l)] = supp.get((b, l), 0) + 1
    print("lambda_H support by (block,label):", supp)
    pub = sorted([[k[0], k[1], [x + 1 for x in k[2]], c] for k, c in lamH.items()])
    (SP / "a0_v2_g504_certificate.json").write_text(json.dumps({"lambda_H": pub, "mu": mu, "value_on_T_G": val}, indent=0))
    print("certificate sha256", sha({"lambda_H": pub, "mu": mu}))
    print("READING: T_G notin A_g^G(K_G) => (Sol 537 Thm 4.1) exact A0 NONMEMBER *candidate* -- single implementation; the independent second system is the exhaustive seed-orbit closure (Task538)")
lap("A0V2_FLOOR504_DONE")
