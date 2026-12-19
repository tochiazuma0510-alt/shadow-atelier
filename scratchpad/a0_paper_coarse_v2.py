#!/usr/bin/env python3
"""a0_paper coarse floor test (E3 blocks H1/H2 modulo the pc3 layer, plus N keys).

Independent re-implementation (no runtime bootstrap):
  * Q0 = <q01,q02> <= S_36 from scratchpad/fuda1_a0_rmax_data.g (q3_chief transcription),
    GAP product convention (a*b = apply a, then b).
  * PB3 generators a=A12->q01, b=A13->q0z=(q02*q01)^-1, c=A23->q02 (as in fuda1 v3.g / e3gens).
  * Left Fox gradient of a PB3 word in Q0 (same recurrence as fox_gradient_without_sections).
  * Coarse physical normal form: Tietze (a,b,c)->(b,c,z) [v401 (2.2)] with z=1 in Q0, and
    D' = I(Q0) e_z, so the class is (v_b, v_c, aug(v_z)).
  * Hexagon words hex_1, hex_2 exactly as seedspan.hexagon_words + embed_f2_pb3 (x->1,y->3).
  * Target T_bar = -grad(hex_b(g760)); identity column of seed i = grad(hex_b(g r_i)) - grad(hex_b(g)).
  * N keys: (exp/18) mod 3 of the relator (v399), target N = 0.
Question decided: is T_bar in span(coarse identity columns) + k*e_N1 ?   (e_N1 = constant image of
the whole seed-1 orbit, see reply section 4).  A negative answer is a separating functional.
Self-checks: PB3 boundary translates map to zero; hexagon words evaluate to identity; seed-1 orbit
rows vanish for sample conjugators; all relators evaluate to identity under all five substitutions.
"""
import json, random, re, sys, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
random.seed(20260902)

# ---------- Q0 permutations ----------
txt = (ROOT / "scratchpad/fuda1_a0_rmax_data.g").read_text()
m = re.search(r"FUDA1_Q0PERMS := \[\n(.*?)\n\];;", txt, re.S)
rows = [tuple(int(x) - 1 for x in r.strip().strip("[],").split(",")) for r in m.group(1).split("\n")]
assert len(rows) == 2 and all(len(r) == 36 for r in rows)
N = 36
def pmul(a, b): return tuple(b[i] for i in a)          # GAP: a*b = a then b
def pinv(a):
    out = [0] * N
    for i, x in enumerate(a): out[x] = i
    return tuple(out)
ID = tuple(range(N))
q01, q02 = rows
q0z = pinv(pmul(q02, q01))
GEN = {1: q01, 2: q0z, 3: q02}
GENINV = {k: pinv(v) for k, v in GEN.items()}
assert pmul(pmul(q01, q0z), q02) == ID, "z = abc must be trivial in Q0"

# ---------- words ----------
def reduce_word(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out
def inv_word(w): return reduce_word([-a for a in reversed(w)])
def word_substitute(word, images):
    out = []
    for a in word:
        out.extend(images[a - 1] if a > 0 else inv_word(images[-a - 1]))
    return reduce_word(out)
def pp_words(words): return reduce_word([x for w in reversed(words) for x in w])
def hexagon_words(f):
    x, y = [1], [2]
    z = inv_word(pp_words([x, y])); u = inv_word(pp_words([y, x]))
    fxy = word_substitute(f, [x, y]); fxz = word_substitute(f, [x, z]); fyz = word_substitute(f, [y, z])
    fux = word_substitute(f, [u, x]); fuy = word_substitute(f, [u, y])
    return [pp_words([fxy, inv_word(fxz), fyz]), pp_words([inv_word(fux), inv_word(fxy), fuy])]
def embed(word): return word_substitute(word, [[1], [3]])
def mul(*parts):
    out = []
    for p in parts: out = reduce_word(out + list(p))
    return out
def expsum(w): return [sum(1 if a == i else -1 if a == -i else 0 for a in w) for i in (1, 2)]

# ---------- Fox gradient in Q0 ----------
def fox(word):
    prefix = ID; grad = {}
    for a in word:
        if a > 0:
            k = (a, prefix); grad[k] = (grad.get(k, 0) + 1) % 3
            prefix = pmul(prefix, GEN[a])
        else:
            prefix = pmul(prefix, GENINV[-a])
            k = (-a, prefix); grad[k] = (grad.get(k, 0) + 2) % 3
    return {k: v for k, v in grad.items() if v}, prefix
def evalw(word):
    p = ID
    for a in word: p = pmul(p, GEN[a] if a > 0 else GENINV[-a])
    return p

# ---------- coarse normal form ----------
def coarse(grad, block):
    """(a,b,c) Fox row in Q0 -> class modulo PB3 boundary: keys (block,'b',h), (block,'c',h), (block,'zaug')."""
    out = {}
    def add(k, v):
        x = (out.get(k, 0) + v) % 3
        if x: out[k] = x
        else: out.pop(k, None)
    for (idx, h), c in grad.items():
        if idx == 1:   # h e_a -> h e_z - h a b e_c - h a e_b
            add((block, "zaug"), c)
            add((block, "b", pmul(h, q01)), -c)
            add((block, "c", pmul(pmul(h, q01), q0z)), -c)
        elif idx == 2: add((block, "b", h), c)
        else: add((block, "c", h), c)
    return out
def vadd(u, v, s=1):
    out = dict(u)
    for k, c in v.items():
        x = (out.get(k, 0) + s * c) % 3
        if x: out[k] = x
        else: out.pop(k, None)
    return out
def translate(grad, t):  # left translation by t
    return {(i, pmul(t, h)): c for (i, h), c in grad.items()}

# ---------- self-check 1: boundary translates vanish ----------
PB3_RELS = [[-1, 2, 1, 2, 3, -2, -3, -2], [-1, 3, 1, 2, -3, -2]]
elements = [ID, q01, q02, q0z]
for _ in range(40):
    w = [random.choice([1, -1, 2, -2, 3, -3]) for _ in range(random.randint(1, 30))]
    elements.append(evalw(w))
for rel in PB3_RELS:
    g, v = fox(rel); assert v == ID
    for t in elements:
        assert coarse(translate(g, t), 1) == {}, "boundary translate not killed"
print("selfcheck boundary_translates_zero: PASS (%d translates x 2 relators)" % len(elements))

# ---------- data ----------
D = json.loads((ROOT / "scratchpad/a0_paper_words_v1.json").read_text())
g = D["g760"]; rels = D["relators"]; src = D["pc_source_words"]
assert rels[0] == mul(src[0], src[0], src[0])
# self-check 2: relators trivial under the five substitutions, s_1 trivial too (coarse), s_i images
x, y = [1], [2]; z = inv_word(pp_words([x, y])); u = inv_word(pp_words([y, x]))
pairs = {"fxy": [x, y], "fxz": [x, z], "fyz": [y, z], "fux": [u, x], "fuy": [u, y]}
for name, pr in pairs.items():
    assert all(evalw(embed(word_substitute(r, pr))) == ID for r in rels), "relator nontrivial in Q0 under " + name
    print("coarse image of s_i under %s trivial? %s" % (name, [evalw(embed(word_substitute(s, pr))) == ID for s in src]))
print("selfcheck relators_trivial_in_Q0_all_five_substitutions: PASS")

def physical(word, block):
    hw = embed(hexagon_words(word)[block - 1])
    gr, val = fox(hw)
    assert val == ID, "hexagon word not identity in Q0"
    return coarse(gr, block), len(hw)
base = {}
for b in (1, 2):
    row, L = physical(g, b); base = vadd(base, row); print("hex_%d(g760) length %d, coarse nnz %d" % (b, L, len(row)))
target = {k: (-c) % 3 for k, c in base.items()}
print("target coarse nnz", len(target))

def column(word):
    """coarse physical column of the correction word (delta r delta^-1): corrected minus base, plus N keys."""
    corrected = mul(g, word)
    out = {}
    for b in (1, 2):
        row, _ = physical(corrected, b); out = vadd(out, row)
    out = vadd(out, base, -1)
    e1, e2 = expsum(word); assert e1 % 18 == 0 and e2 % 18 == 0
    if (e1 // 18) % 3: out[("N", 1)] = (e1 // 18) % 3
    if (e2 // 18) % 3: out[("N", 2)] = (e2 // 18) % 3
    return out

# self-check 3: seed-1 orbit rows are constant (= e_N1) for sample conjugators
samples = [[], [1], [2], [-1], [1, 2], [2, -1, 2], [-2, 1, 1, -2], [1, 1, 2, -1, -2, 2]]
for _ in range(6):
    samples.append(reduce_word([random.choice([1, -1, 2, -2]) for _ in range(random.randint(3, 12))]))
for d in samples:
    col = column(mul(d, rels[0], inv_word(d)))
    assert col == {("N", 1): 1}, ("seed-1 orbit row not constant coarse", d, len(col))
print("selfcheck seed1_orbit_rows_coarse_constant_eN1: PASS (%d conjugators)" % len(samples))

# ---------- identity columns and elimination ----------
cols = []
for i, r in enumerate(rels, 1):
    c = column(r) if r else {}
    cols.append(c)
    print("seed %2d len %4d nnz %5d N=%s" % (i, len(r), len(c), (c.get(("N", 1), 0), c.get(("N", 2), 0))))

class Ech:
    def __init__(self): self.rows = {}; self.order = []
    @staticmethod
    def key(k): return (0, k[0], k[1], b"") if k[0] == "N" else (1, k[0], k[1], b"" if k[1] == "zaug" else bytes(k[2]))
    def reduce(self, row):
        w = dict(row)
        for p in self.order:
            c = w.get(p, 0)
            if c:
                for k, v in self.rows[p].items():
                    x = (w.get(k, 0) - c * v) % 3
                    if x: w[k] = x
                    else: w.pop(k, None)
        return w
    def add(self, row):
        w = self.reduce(row)
        if not w: return False
        p = min(w, key=self.key); s = 1 if w[p] == 1 else 2
        self.rows[p] = {k: (s * v) % 3 for k, v in w.items()}; self.order.append(p); return True
    def dual(self, tgt):
        w = self.reduce(tgt)
        if not w: return None, w
        d = {min(w, key=self.key): 1}
        for p in sorted(self.order, key=self.key, reverse=True):
            xx = (-sum(v * d.get(k, 0) for k, v in self.rows[p].items() if k != p)) % 3
            if xx: d[p] = xx
        return d, w
E = Ech(); rank = 0
for c in cols:
    if E.add(c): rank += 1
print("rank of 44 coarse identity columns:", rank)
E.add({("N", 1): 1}); print("rank after adjoining e_N1 (seed-1 orbit image):", len(E.order))
d, w = E.dual(target)
if d is None:
    print("RESULT: coarse target IS in span(V0bar)+k e_N1  -> coarse floor inconclusive")
else:
    val = sum(v * d.get(k, 0) for k, v in target.items()) % 3
    chk = [sum(v * d.get(k, 0) for k, v in c.items()) % 3 for c in cols] + [d.get(("N", 1), 0)]
    print("RESULT: coarse target NOT in span(V0bar)+k e_N1 ; remainder nnz %d ; dual support %d ; dual(target)=%d ; dual on columns all zero: %s" % (len(w), len(d), val, all(x == 0 for x in chk)))
    supp = sorted(((k[0], k[1]) if k[0] == "N" else (k[0], k[1]) for k in d))
    from collections import Counter
    print("dual support by (block,label):", Counter(supp))
    pub = sorted(([str(k[0]), str(k[1])] + ([] if (k[0] == "N" or k[1] == "zaug") else [list(k[2])]) + [v]) for k, v in d.items())
    print("dual sha256(canonical) =", hashlib.sha256(json.dumps(pub, sort_keys=True, separators=(",", ":")).encode()).hexdigest())
print("A0P_COARSE_DONE")
# ================= v2 extension: export dual, stress seed-1 blindness, reachability by other seeds =================
if d is not None:
    dual_keys = []
    for k, v in sorted(d.items(), key=lambda kv: E.key(kv[0])):
        dual_keys.append({"block": k[0], "label": str(k[1]), "q0_one_line_1based": ([x + 1 for x in k[2]] if (k[0] != "N" and k[1] != "zaug") else None), "coef": v})
    Path(ROOT / "scratchpad/a0_paper_coarse_dual_v1.json").write_text(json.dumps({"description": "coarse separating functional on k[Q0]e_b (block 1); vanishes on 44 coarse identity columns, e_N1, hence on V0, D, all seed-1 orbit rows; value 1 on coarse target", "keys": dual_keys}, indent=1))
    print("dual keys written: scratchpad/a0_paper_coarse_dual_v1.json (%d keys)" % len(dual_keys))
    def pairing(col): return sum(v * d.get(k, 0) for k, v in col.items()) % 3
    # stress: 300 random conjugators up to length 40 for seed 1 and seed 2 (both pure cubes)
    bad = 0
    for trial in range(300):
        dd = reduce_word([random.choice([1, -1, 2, -2]) for _ in range(random.randint(0, 40))])
        for s in (0, 1):
            col = column(mul(dd, rels[s], inv_word(dd)))
            if pairing(col) != 0 or any(k[0] != "N" for k in col): bad += 1
    print("stress seed1/seed2 orbit rows coarse-blind (300 random conjugators, len<=40): violations =", bad)
    # reachability: which seeds have a conjugate with nonzero dual pairing (short conjugators)
    short = [[]] + [[a] for a in (1, -1, 2, -2)] + [[a, b] for a in (1, -1, 2, -2) for b in (1, -1, 2, -2) if a != -b]
    reach = {}
    for i, r in enumerate(rels, 1):
        if not r: continue
        hits = [dd for dd in short if pairing(column(mul(dd, r, inv_word(dd)))) != 0]
        reach[i] = len(hits)
    print("seeds with a dual-active conjugate among %d short conjugators: %s" % (len(short), {i: n for i, n in reach.items() if n}))
    print("seeds with no dual-active short conjugate:", [i for i, n in reach.items() if not n])
print("A0P_COARSE_V2_DONE")

