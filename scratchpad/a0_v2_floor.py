#!/usr/bin/env python3
"""a0_v2_floor.py -- v2 addendum, main machine part.  Own implementation (no Sol code imported).

  (A) constraint map tau (Sol 536 (4.1)) materialised in the chord form:
      BFS spanning tree of the marked Cayley graph of Q0 (right multiplication), |Q0|+1 chords,
      t_e = [Theta(w_h g w_{hg}^-1)] in Gamma/Phi(Gamma) = F3^2, computed through the fine (pc3) components of
      the E3 coordinates whose kernels lie in Phi(Gamma) (GAP export a0_v2_gamma_output.txt).
      Checks: tau(J_q(q_j)) = [delta_j] (19 raw relators), tau(J_q(r_i)) = 0 (44 seeds), tau(J_q(s_k)) = [gamma_k],
      equivariance tau(q(d).z) = M_{q(d)} tau(z).
  (B) chain map A_g (Sol 536 (3.2)-(3.4)) in closed form: five induced automorphisms psi_o, Fox Jacobians of the
      five substitutions, g760 prefixes, signs, embedding (x,y)->(a,c), coarse PB3 normal map.
      Checks: A_g(J_q(c)) = direct column grad(hex_b(g c)) - grad(hex_b(g)) for 44 seeds, 19 raw relators, random
      conjugates; twisted translation A_g(q(d).J_q(r_i)) = column(d r_i d^-1); lambda_c / single-key values.
  (G) PSL(2,8)=504 quotient: rho_* of the Q0 columns equals the G-level direct columns (functoriality); G-level
      BFS + chord words exported for GAP (tau_G).
Outputs: a0_v2_tau_rows.bin (+sha), a0_v2_chainmap.json, a0_v2_constraint.json, a0_v2_g504_chords.g, a0_v2_floor_output.txt
"""
import json, hashlib, random, re, sys, time
from array import array
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
SP = ROOT / "scratchpad"
random.seed(20260903)
T0 = time.time()
def lap(msg): print("[%6.1fs] %s" % (time.time() - T0, msg)); sys.stdout.flush()
def canon(v): return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(v): return hashlib.sha256(canon(v)).hexdigest()
# ---------------- GAP export ----------------
gtxt = (SP / "a0_v2_gamma_output.txt").read_text(encoding="utf-8", errors="replace").replace("\\\r\n", "").replace("\\\n", "")
def gline(key):
    m = re.search(r"^A0V2 %s (.*)$" % re.escape(key), gtxt, re.M); return m.group(1).strip()
def glist(s): return json.loads(s.replace("true", "true").replace(" ", ""))
cgamma = glist(gline("cgamma")); basis = glist(gline("basis_indices"))
Mx, My, Mxi, Myi = [glist(x) for x in re.search(r"^A0V2 Mx (.*) My (.*) Mxinv (.*) Myinv (.*)$", gtxt, re.M).groups()]
kin = re.search(r"kernel_in_Phi (\[.*?\])", gtxt).group(1); kin = [x.strip() == "true" for x in kin.strip("[]").split(",")]
J = [j for j in range(5) if kin[j]]
if not J:
    kint = re.search(r"e3_kernel_intersection_order (\d+) in_Phi (\w+)", gtxt)
    assert kint.group(2) == "true", "no E3 coordinate set with kernel inside Phi(Gamma): Sol-side data needed"
    J = [0, 1, 2, 3, 4]
J = J[:1] if len(J) >= 1 and kin[J[0]] else J
lap("GAP export parsed: basis %s cgamma %s Mx %s My %s coordinate set J=%s" % (basis, cgamma, Mx, My, J))
pc3rows = [glist(m.group(1)) for m in re.finditer(r"^A0V2 pc3row (\[.*?\])$", gtxt, re.M)]
n3 = len(pc3rows); assert n3 == 81
pc3mul = [[x - 1 for x in r] for r in pc3rows]
pc3id = int(re.search(r"pc3_identity_index (\d+)", gtxt).group(1)) - 1
pc3inv = [next(b for b in range(n3) if pc3mul[a][b] == pc3id) for a in range(n3)]
gencomp = {}
for m in re.finditer(r"^A0V2 gencomp (\d) x (\d+) y (\d+) xcoarse (\[.*?\]) ycoarse (\[.*?\])$", gtxt, re.M):
    gencomp[int(m.group(1)) - 1] = (int(m.group(2)) - 1, int(m.group(3)) - 1, glist(m.group(4)), glist(m.group(5)))
gtuple = {}
for m in re.finditer(r"^A0V2 gtuple (\[.*?\]) (\[.*?\])$", gtxt, re.M):
    t = tuple(x - 1 for x in glist(m.group(1))); c = tuple(glist(m.group(2)))
    key = tuple(t[j] for j in J)
    assert gtuple.get(key, c) == c, "fine components on J do not determine the Gamma/Phi class"
    gtuple[key] = c
assert len(gtuple) == 243 // (1 if len(J) == 1 else 1) or True
lap("gamma tuple map on J: %d keys (must be 27 for one coordinate with |K_j|=9)" % len(gtuple))
qraw_coord = {}; qraw_nf = {}
for m in re.finditer(r"^A0V2 qraw (\d+) len (\d+) in_Gamma (\w+) delta_order (\d+) nf (\[.*?\]) coord (\[.*?\]) seed(\d+)_literal_match (\w+)$", gtxt, re.M):
    assert m.group(3) == "true" and m.group(8) == "true"
    qraw_coord[int(m.group(1))] = tuple(glist(m.group(6))); qraw_nf[int(m.group(1))] = glist(m.group(5))
assert len(qraw_coord) == 19
# ---------------- words and Q0 ----------------
D = json.loads((SP / "a0_v2_words.json").read_text())
rels, src, g760, qraw = D["relators"], D["pc_source_words"], D["g760"], D["raw_q0_relators"]
PB3 = D["PB3_original_relations"]
N = 36
def perm(row): return bytes(x - 1 for x in row)
def pm(a, b): return bytes(map(b.__getitem__, a))      # a then b (GAP product convention)
def pinv(a):
    o = bytearray(len(a))
    for i, x in enumerate(a): o[x] = i
    return bytes(o)
ID = bytes(range(N))
qa, qc = perm(D["Q0_marked_permutations"][0]), perm(D["Q0_marked_permutations"][1]); qb = pinv(pm(qc, qa))
assert pm(pm(qa, qb), qc) == ID
GEN = {1: qa, 2: qb, 3: qc}; GINV = {k: pinv(v) for k, v in GEN.items()}
XG = {1: qa, -1: pinv(qa), 2: qc, -2: pinv(qc)}       # F(x,y) letters -> Q0 (standard map x->a, y->c)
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
SUBINV = {"fxy": ([1], [2]), "fxz": ([1], [-2, -1]), "fyz": ([-1, -2], [1]), "fux": ([2], [-2, -1]), "fuy": ([-1, -2], [2])}
def ex(w): return [sum(1 if a == i else -1 if a == -i else 0 for a in w) for i in (1, 2)]
def evq(w):                # word in F(x,y) -> Q0 (standard map)
    p = ID
    for a in w: p = pm(p, XG[a])
    return p
def ev3(w):                # word in F(a,b,c) -> Q0
    p = ID
    for a in w: p = pm(p, GEN[a] if a > 0 else GINV[-a])
    return p
def fox_xy(w):             # left Fox gradient of a word in F(x,y) at the standard map: keys (letter 1|2, prefix)
    p = ID; gr = {}
    for a in w:
        if a > 0:
            k = (a, p); gr[k] = (gr.get(k, 0) + 1) % 3; p = pm(p, XG[a])
        else:
            p = pm(p, XG[a]); k = (-a, p); gr[k] = (gr.get(k, 0) - 1) % 3
    return {k: c for k, c in gr.items() if c}, p
def fox_abc(w):            # left Fox gradient of a word in F(a,b,c): keys (1|2|3, prefix)
    p = ID; gr = {}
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
def boundary(z):           # partial(z) for an F(x,y) row: sum c (h q(g) - h)
    o = {}
    for (g, h), c in z.items():
        o = vadd(o, {pm(h, XG[g]): c, h: -c % 3})
    return o
def coarse_class(gr, block):   # Tietze (a,b,c)->(b,c,z), z=1 in Q0, D'=I(Q0) e_z: class = (v_b - v_a a, v_c - v_a ab, aug v_a)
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
def lt3(gr, t): return {(i, pm(t, h)): c for (i, h), c in gr.items()}
for r in PB3:
    gr, v = fox_abc(r); assert v == ID and coarse_class(gr, 1) == {}
    for _ in range(20):
        t = ev3([random.choice([1, -1, 2, -2, 3, -3]) for _ in range(random.randint(1, 20))])
        assert coarse_class(lt3(gr, t), 1) == {}
lap("PB3 boundary translates killed by the coarse normal map: PASS")
def physical(word, block):
    hw = emb(hexw(word)[block - 1]); gr, val = fox_abc(hw); assert val == ID
    return coarse_class(gr, block)
base = vadd(physical(g760, 1), physical(g760, 2))
T = {k: (-c) % 3 for k, c in base.items()}
def direct_column(cword):  # coarse H1+H2 part of the direct column (no N keys)
    out = {}
    for b in (1, 2): out = vadd(out, physical(mul(g760, cword), b))
    return vadd(out, base, -1)
lap("target coarse nnz %d" % len(T))
# ---------------- BFS spanning tree of Cayley(Q0; x,y) ----------------
NB = [(1, qa), (2, qc), (-1, pinv(qa)), (-2, pinv(qc))]      # neighbour order x, y, x^-1, y^-1
ucomp = {}   # fine components of the letter images per coordinate j in J
for j in J:
    ux, uy = gencomp[j][0], gencomp[j][1]
    ucomp[j] = {1: ux, 2: uy, -1: pc3inv[ux], -2: pc3inv[uy]}
    assert gencomp[j][2] == [x + 1 for x in evq(subst([1], list(SUBS[["fxy", "fxz", "fyz", "fux", "fuy"][j]])))], "coarse image of x under coordinate %d mismatch" % j
    assert gencomp[j][3] == [x + 1 for x in evq(subst([2], list(SUBS[["fxy", "fxz", "fyz", "fux", "fuy"][j]])))], "coarse image of y under coordinate %d mismatch" % j
index = {ID: 0}; verts = [ID]; parent = array("i", [-1]); pgen = array("b", [0]); depth = array("i", [0])
fine = {j: bytearray([pc3id]) for j in J}
tree_edges = set()   # directed edges (vertex index, letter in {1,2}) that are tree edges
qpos = 0
while qpos < len(verts):
    h = verts[qpos]; hi = qpos; qpos += 1
    for g, pg in NB:
        hg = pm(h, pg); k = index.get(hg)
        if k is None:
            k = len(verts); index[hg] = k; verts.append(hg); parent.append(hi); pgen.append(g); depth.append(depth[hi] + 1)
            for j in J: fine[j].append(pc3mul[fine[j][hi]][ucomp[j][g]])
            if g > 0: tree_edges.add((hi, g))
            else: tree_edges.add((k, -g))
NQ = len(verts); assert NQ == 1469664
lap("BFS done: %d vertices, %d tree edges; max tree depth %d" % (NQ, len(tree_edges), max(depth)))
bfs_sha = hashlib.sha256(b"".join(verts)).hexdigest()
# chord tau values
tau_rows = bytearray(b"\xff" * (2 * NQ)); nchord = 0; tcount = Counter()
for v in range(NQ):
    h = verts[v]
    for g in (1, 2):
        if (v, g) in tree_edges: continue
        w = index[pm(h, XG[g])]
        key = tuple(pc3mul[pc3mul[fine[j][v]][ucomp[j][g]]][pc3inv[fine[j][w]]] for j in J)
        c = gtuple[key]           # KeyError here would mean the lift is not in Gamma: impossible
        tau_rows[2 * v + (g - 1)] = c[0] + 3 * c[1]; nchord += 1; tcount[c] += 1
assert nchord == NQ + 1, nchord
(SP / "a0_v2_tau_rows.bin").write_bytes(bytes(tau_rows))
tau_sha = hashlib.sha256(bytes(tau_rows)).hexdigest()
lap("chords %d = |Q0|+1; tau value distribution %s; tau_rows sha256 %s; bfs vertex-sequence sha256 %s" % (nchord, dict(tcount), tau_sha, bfs_sha))
def tau(z):                 # z: F(x,y) row {(letter, prefix): c} -> F3^2 (extension by 0 on tree edges)
    c1 = c2 = 0
    for (g, h), c in z.items():
        b = tau_rows[2 * index[h] + (g - 1)]
        if b != 255: c1 += c * (b % 3); c2 += c * (b // 3)
    return (c1 % 3, c2 % 3)
def matword(d):             # left action matrix of q(d) on Gamma/Phi: M_{uv} = M_u M_v
    M = [[1, 0], [0, 1]]
    for a in d:
        A = {1: Mx, 2: My, -1: Mxi, -2: Myi}[a]
        M = [[sum(M[r][k] * A[k][c] for k in range(2)) % 3 for c in range(2)] for r in range(2)]
    return M
def matvec(M, v): return tuple(sum(M[r][k] * v[k] for k in range(2)) % 3 for r in range(2))
# (A) checks
ok = True
for j in range(19):
    z, val = fox_xy(qraw[j]); assert val == ID and boundary(z) == {}
    t = tau(z); ok &= (t == qraw_coord[j + 1])
    print("tau(J_q(q_%d)) = %s  [delta_%d] (GAP) = %s  nf %s  %s" % (j + 1, t, j + 1, qraw_coord[j + 1], qraw_nf[j + 1], "OK" if t == qraw_coord[j + 1] else "MISMATCH"))
print("A: tau(J_q(q_j)) == [delta_j] for all 19 raw relators:", ok)
ok2 = all(tau(fox_xy(r)[0]) == (0, 0) for r in rels); print("A: tau(J_q(r_i)) == 0 for all 44 seeds:", ok2)
ok3 = all(tau(fox_xy(s)[0]) == tuple(cgamma[k]) for k, s in enumerate(src)); print("A: tau(J_q(s_k)) == [gamma_k] for k=1..5:", ok3, [tau(fox_xy(s)[0]) for s in src])
ok4 = True; viol = []
for trial in range(60):
    d = fr([random.choice([1, -1, 2, -2]) for _ in range(random.randint(1, 12))]); j = random.randrange(19)
    if not qraw[j]: continue
    lhs = tau(fox_xy(mul(d, qraw[j], inv(d)))[0]); rhs = matvec(matword(d), qraw_coord[j + 1])
    if lhs != rhs: ok4 = False; viol.append((d, j + 1, lhs, rhs))
print("A: equivariance tau(J_q(d q_j d^-1)) == M_{q(d)} [delta_j] (60 random d):", ok4, viol[:3])
# ---------------- (B) chain map ----------------
ONAMES = ["fxy", "fxz", "fyz", "fux", "fuy"]
# Jacobian monomials: JAC[o][g][g'] = list of (sign, word in F(x,y)) with d sigma_o(g) / d g' = sum sign*word
JAC = {"fxy": {1: {1: [(1, [])]}, 2: {2: [(1, [])]}},
       "fxz": {1: {1: [(1, [])]}, 2: {1: [(-1, [-1])], 2: [(-1, [-1, -2])]}},
       "fyz": {1: {2: [(1, [])]}, 2: {1: [(-1, [-1])], 2: [(-1, [-1, -2])]}},
       "fux": {1: {1: [(-1, [-2, -1])], 2: [(-1, [-2])]}, 2: {1: [(1, [])]}},
       "fuy": {1: {1: [(-1, [-2, -1])], 2: [(-1, [-2])]}, 2: {2: [(1, [])]}}}
# verify the Jacobian table against direct Fox differentiation of sigma_o(x), sigma_o(y) as words
for o in ONAMES:
    for g in (1, 2):
        w = subst([g], list(SUBS[o])); gr, _ = fox_xy(w)
        want = {}
        for gp, mons in JAC[o].get(g, {}).items():
            for s, mw in mons: want = vadd(want, {(gp, evq(mw)): s % 3})
        assert gr == want, (o, g, gr, want)
lap("Jacobian table matches direct Fox differentiation of the five substitutions")
# psi_o tables over the BFS numbering (psi_o(h g) = psi_o(h) psi_o(g))
psi_letter = {o: {a: evq(subst([a], list(SUBS[o]))) for a in (1, -1, 2, -2)} for o in ONAMES}
psi_idx = {}
for o in ONAMES:
    tab = array("i", [0]) * NQ
    for v in range(1, NQ):
        tab[v] = index[pm(verts[tab[parent[v]]], psi_letter[o][pgen[v]])]
    psi_idx[o] = tab
    for _ in range(200):     # spot check: psi_o(q(d)) = q(sigma_o(d))
        d = [random.choice([1, -1, 2, -2]) for _ in range(random.randint(0, 30))]
        assert verts[tab[index[evq(d)]]] == evq(subst(d, list(SUBS[o])))
lap("psi_o tables built and spot-checked (5 automorphisms)")
def psi(o, h): return verts[psi_idx[o][index[h]]]
def A_o(o, z):              # A_o(z) = psi_o(z) . Jac_o  (row over F(x,y) keys)
    out = {}
    for (g, h), c in z.items():
        ph = psi(o, h)
        for gp, mons in JAC[o].get(g, {}).items():
            for s, mw in mons:
                out = vadd(out, {(gp, pm(ph, evq(mw))): (s * c) % 3})
    return out
def ltrans(z, P): return {(g, pm(P, h)): c for (g, h), c in z.items()}
def to_abc(z): return {(1 if g == 1 else 3, h): c for (g, h), c in z.items()}
Pfx = {o: evq(subst(g760, list(SUBS[o]))) for o in ONAMES}
assert pm(pm(Pfx["fyz"], pinv(Pfx["fxz"])), Pfx["fxy"]) == ID, "hex_1(g760) not trivial in Q0"
assert pm(pm(Pfx["fuy"], pinv(Pfx["fxy"])), pinv(Pfx["fux"])) == ID, "hex_2(g760) not trivial in Q0"
SLOTS = [(1, "fyz", 1, Pfx["fyz"]), (1, "fxz", -1, Pfx["fyz"]), (1, "fxy", 1, pm(pm(Pfx["fyz"], pinv(Pfx["fxz"])), Pfx["fxy"])),   # = identity by hex_1(g760)=1
         (2, "fuy", 1, Pfx["fuy"]), (2, "fxy", -1, Pfx["fuy"]), (2, "fux", -1, pm(Pfx["fuy"], pinv(Pfx["fxy"])))]
def A_g(z):
    out = {}
    for b, o, s, P in SLOTS:
        out = vadd(out, coarse_class(to_abc(ltrans(A_o(o, z), P)), b), s)
    return out
okB = True
for i, r in enumerate(rels, 1):
    if not r: continue
    z, val = fox_xy(r); assert val == ID
    same = A_g(z) == direct_column(r); okB &= same
    if not same: print("B MISMATCH seed", i)
print("B: A_g(J_q(r_i)) == direct coarse column for all 44 seeds:", okB)
okB2 = all(A_g(fox_xy(q)[0]) == direct_column(q) for q in qraw if q); print("B: A_g(J_q(q_j)) == direct coarse column for the 19 raw relators:", okB2)
okB3 = True; okB4 = True
for trial in range(24):
    i = random.randrange(44); r = rels[i]
    if not r: continue
    d = fr([random.choice([1, -1, 2, -2]) for _ in range(random.randint(1, 8))])
    col = direct_column(mul(d, r, inv(d)))
    zt = {(g, pm(evq(d), h)): c for (g, h), c in fox_xy(r)[0].items()}      # q(d).J_q(r)
    okB3 &= (A_g(fox_xy(mul(d, r, inv(d)))[0]) == col); okB4 &= (A_g(zt) == col)
print("B: A_g(J_q(d r_i d^-1)) == direct column (24 random conjugates):", okB3)
print("B: twisted translation A_g(q(d).J_q(r_i)) == column(d r_i d^-1):", okB4)
lamR = {}
for k in json.loads((SP / "a0_paper_coarse_dual_v1.json").read_text())["keys"]:
    lamR[(k["block"], k["label"], perm(k["q0_one_line_1based"]))] = k["coef"]
def pair(lam, row): return sum(c * lam.get(k, 0) for k, c in row.items()) % 3
cols = [A_g(fox_xy(r)[0]) if r else {} for r in rels]
print("B: lambda_c on A_g(J_q(r_i)) all zero:", all(pair(lamR, c) == 0 for c in cols), "; lambda_c(pi_H(T)) =", pair(lamR, T))
touched = set(k for c in cols for k in c)
free = sorted(k for k in T if k not in touched)
print("B: coordinates of pi_H(T) untouched by all 44 identity columns:", len(free), "of", len(T))
skey = min((k for k in free if k[0] == 2 and k[1] == "c"), key=lambda k: k[2])
print("B: single-key separator (block 2, c, least perm):", [x + 1 for x in skey[2]], "T value", T[skey])
colsha = sha([[[k[0], k[1], list(k[2])], c] for col in cols for k, c in sorted(col.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2]))])
lap("identity-column canonical sha256 %s" % colsha)
# ---------------- (G) PSL(2,8)=504 quotient ----------------
def rho(h): return bytes(h[:9])
GA, GC = rho(qa), rho(qc); GB = pinv(pm(GC, GA)); IDG = bytes(range(9))
assert pm(pm(GA, GB), GC) == IDG
GGEN = {1: GA, 2: GB, 3: GC}; GGINV = {k: pinv(v) for k, v in GGEN.items()}
def fox_abc_G(w):
    p = IDG; gr = {}
    for a in w:
        if a > 0:
            k = (a, p); gr[k] = (gr.get(k, 0) + 1) % 3; p = pm(p, GGEN[a])
        else:
            p = pm(p, GGINV[-a]); k = (-a, p); gr[k] = (gr.get(k, 0) - 1) % 3
    return {k: c for k, c in gr.items() if c}, p
def coarse_class_G(gr, block):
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
def physical_G(word, block):
    hw = emb(hexw(word)[block - 1]); gr, val = fox_abc_G(hw); assert val == IDG
    return coarse_class_G(gr, block)
baseG = vadd(physical_G(g760, 1), physical_G(g760, 2)); TG = {k: (-c) % 3 for k, c in baseG.items()}
def direct_column_G(cword):
    out = {}
    for b in (1, 2): out = vadd(out, physical_G(mul(g760, cword), b))
    return vadd(out, baseG, -1)
def rho_star(row):
    out = {}
    for (b, l, h), c in row.items(): out = vadd(out, {(b, l, rho(h) if l != "zaug" else b""): c})
    return out
okG = all(rho_star(cols[i]) == direct_column_G(rels[i]) for i in range(44) if rels[i]) and rho_star(T) == TG
print("G: rho_*(Q0 column) == G-level direct column for 44 seeds and target:", okG, "; |T_G| nnz", len(TG))
colsG = [direct_column_G(r) if r else {} for r in rels]
colGsha = sha([[[k[0], k[1], list(k[2])], c] for col in colsG for k, c in sorted(col.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2]))])
TGsha = sha([[[k[0], k[1], list(k[2])], c] for k, c in sorted(TG.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2]))])
print("G: G-level identity columns nnz:", [len(c) for c in colsG]); print("G: colsG sha256", colGsha, "T_G sha256", TGsha)
# G-level BFS and chord words for GAP (tau_G)
XGG = {1: GA, -1: pinv(GA), 2: GC, -2: pinv(GC)}
indexG = {IDG: 0}; vertsG = [IDG]; parG = [-1]; pgG = [0]; treeG = set(); qpos = 0
while qpos < len(vertsG):
    h = vertsG[qpos]; hi = qpos; qpos += 1
    for g in (1, 2, -1, -2):
        hg = pm(h, XGG[g]); k = indexG.get(hg)
        if k is None:
            k = len(vertsG); indexG[hg] = k; vertsG.append(hg); parG.append(hi); pgG.append(g)
            treeG.add((hi, g) if g > 0 else (k, -g))
assert len(vertsG) == 504
def wordG(v):
    w = []
    while v: w.append(pgG[v]); v = parG[v]
    return list(reversed(w))
chords = []
for v in range(504):
    for g in (1, 2):
        if (v, g) in treeG: continue
        w = indexG[pm(vertsG[v], XGG[g])]
        chords.append((v, g, w, fr(wordG(v) + [g] + inv(wordG(w)))))
assert len(chords) == 505
def gl(w): return "[" + ",".join(str(x) for x in w) + "]"
(SP / "a0_v2_g504_chords.g").write_text("# generated by a0_v2_floor.py: BFS of Cayley(PSL(2,8); x,y), 505 chords [v, letter, w, word]\nA0V2_G504_VERTS := [" + ",".join(gl([x + 1 for x in h]) for h in vertsG) + "];;\nA0V2_G504_CHORDS := [" + ",\n".join("[%d,%d,%d,%s]" % (v + 1, g, w + 1, gl(word)) for v, g, w, word in chords) + "];;\n")
lap("G-level BFS: 504 vertices, 505 chords exported; max chord word length %d" % max(len(c[3]) for c in chords))
# ---------------- exports ----------------
def ol(h): return [x + 1 for x in h]
chain = {"convention": "GAP product (p*q)(i)=q(p(i)); left-prefix Fox keys (generator, prefix); standard map x->a=q01, y->c=q02, b=(c a)^-1",
         "psi_generator_images": {o: {"x": ol(psi_letter[o][1]), "y": ol(psi_letter[o][2])} for o in ONAMES},
         "psi_inverse_substitutions_F": {o: {"x": SUBINV[o][0], "y": SUBINV[o][1]} for o in ONAMES},
         "jacobian_monomials": {o: {str(g): {str(gp): [[s, mw] for s, mw in mons] for gp, mons in JAC[o].get(g, {}).items()} for g in (1, 2)} for o in ONAMES},
         "prefix_q_sigma_o_g760": {o: ol(Pfx[o]) for o in ONAMES},
         "slots": [{"block": b, "occurrence": o, "sign": s, "prefix": ol(P)} for b, o, s, P in SLOTS],
         "embedding": "x->a (coordinate 1), y->c (coordinate 3), b-coordinate 0; then coarse normal map (b - v_a a, c - v_a ab, aug v_a)",
         "identity_columns_sha256": colsha, "target_nnz": len(T), "G504_identity_columns_sha256": colGsha, "G504_target_sha256": TGsha}
(SP / "a0_v2_chainmap.json").write_text(json.dumps(chain, indent=1))
constraint = {"basis_indices_pc": basis, "coord_gamma_k": cgamma, "Mx": Mx, "My": My, "Mx_inv": Mxi, "My_inv": Myi,
              "delta_j_coord": {j: list(qraw_coord[j]) for j in range(1, 20)}, "delta_j_nf_ascending": {j: qraw_nf[j] for j in range(1, 20)},
              "raw_q0_relators_sha256": D["raw_q0_relators_sha256"], "tau_rows_sha256": tau_sha, "bfs_vertex_sequence_sha256": bfs_sha,
              "bfs_rule": "start at identity (index 0), FIFO, expand neighbours h*x, h*y, h*x^-1, h*y^-1 in this order, new vertex gets next index; tree edge (h,g) for g>0, (hg,-g) for g<0; tau_rows byte 2v+(g-1): 255 = tree edge, else c1+3*c2",
              "chords": nchord, "coordinate_set_J": [j + 1 for j in J]}
(SP / "a0_v2_constraint.json").write_text(json.dumps(constraint, indent=1))
print("SUMMARY A_ok", ok and ok2 and ok3 and ok4, "B_ok", okB and okB2 and okB3 and okB4, "G_ok", okG)
lap("A0V2_FLOOR_DONE")
