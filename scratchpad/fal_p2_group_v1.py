#!/usr/bin/env python3
# fal_p2_group_v1.py -- FALSIFIER independent re-computation for PILOT-2 spec v1.
# Shares NO code with pilot2_s1_parse_v1.py / pilot2_s1_probe_v*.g:
#   - the .m parser is a recursive-descent bracket parser (not a regex scan)
#   - all group theory is brute force / propagation (no GAP)
# Convention: permutations are 0-based tuples p with p[i] = image of i.
#   composition is LEFT-TO-RIGHT:  (a*b)[i] = b[a[i]]   (GAP / Magma).

import hashlib, os, itertools
from collections import defaultdict

ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
SRC  = os.path.join(ROOT, "scratchpad", "BelyiDB_repo", "belyi_db", "9",
                    "9T27-[9,9,9]-9-9-9-g4.m")
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)

# ---------------------------------------------------------------- parser ----
def strip_comments(t):
    out = []; i = 0
    while i < len(t):
        if t.startswith("/*", i):
            j = t.find("*/", i+2); i = (len(t) if j < 0 else j+2)
        else:
            out.append(t[i]); i += 1
    return "".join(out)

class P:
    def __init__(s, t): s.t = t; s.i = 0
    def ws(s):
        while s.i < len(s.t) and s.t[s.i] in " \t\r\n": s.i += 1
    def lst(s):
        s.ws(); marked = False
        if s.t[s.i] == "\\": marked = True; s.i += 1; s.ws()
        assert s.t[s.i] == "["
        s.i += 1; items = []
        while True:
            s.ws(); c = s.t[s.i]
            if c == "]": s.i += 1; break
            if c == ",": s.i += 1; continue
            if c in "[\\": items.append(s.lst()); continue
            d = 0; j = s.i
            while j < len(s.t):
                ch = s.t[j]
                if ch == "<": d += 1
                elif ch == ">": d -= 1
                elif d == 0 and ch in ",][\\": break
                j += 1
            atom = s.t[s.i:j].strip(); s.i = j
            if atom: items.append(("atom", atom))
        return ("list", marked, items)

def field_body(text, name):
    key = "s`" + name + " :="
    i = text.index(key) + len(key); d = 0; j = i
    while j < len(text):
        c = text[j]
        if c in "[<": d += 1
        elif c in "]>": d -= 1
        elif c == ";" and d == 0: break
        j += 1
    return text[i:j]

def perms_of(node):
    res = []
    def walk(n):
        _, marked, items = n
        ints = all(it[0] == "atom" and it[1].isdigit() for it in items)
        if ints and len(items) == 9 and not marked:
            res.append(tuple(int(it[1]) - 1 for it in items))
        for it in items:
            if it[0] == "list": walk(it)
    walk(node); return res

raw = open(SRC, "rb").read(); sha = hashlib.sha256(raw).hexdigest()
text = strip_comments(raw.decode("utf-8", "replace"))
say("SRC_SHA16", sha[:16], "(spec claims 26bc39a21b1936b5)")
headline = perms_of(P(field_body(text, "BelyiDBPermutationTriple")).lst())
pp_flat  = perms_of(P(field_body(text, "BelyiDBPassport")).lst())
pt_flat  = perms_of(P(field_body(text, "BelyiDBPointedPassport")).lst())
say("HEADLINE_N", len(headline), "PASSPORT_N", len(pp_flat), "POINTED_N", len(pt_flat))
members = [tuple(pp_flat[3*i:3*i+3]) for i in range(6)]
say("HEADLINE", [[x+1 for x in p] for p in headline])
say("BASE_FIELD_DATA_PRESENT", "BelyiDBBaseField" in text)

# --------------------------------------------------------------- perms ------
ID = tuple(range(9))
def mul(a, b):  return tuple(b[a[i]] for i in range(9))
def rmul(a, b): return tuple(a[b[i]] for i in range(9))
def inv(a):
    r = [0]*9
    for i, x in enumerate(a): r[x] = i
    return tuple(r)
def conj(a, g):
    gi = inv(g); return tuple(g[a[gi[i]]] for i in range(9))
def order(a):
    n, x = 1, a
    while x != ID: x = mul(x, a); n += 1
    return n
def ctype(a):
    seen = [False]*9; ct = []
    for i in range(9):
        if seen[i]: continue
        L = 0; j = i
        while not seen[j]: seen[j] = True; j = a[j]; L += 1
        ct.append(L)
    return tuple(sorted(ct, reverse=True))
def cyc_str(a):
    seen = [False]*9; out = ""
    for i in range(9):
        if seen[i] or a[i] == i: seen[i] = True; continue
        c = []; j = i
        while not seen[j]: seen[j] = True; c.append(j+1); j = a[j]
        out += "(" + ",".join(map(str, c)) + ")"
    return out or "()"

l1, l2, l3 = headline
say("REL lam1*lam2*lam3==id (L->R):", mul(mul(l1,l2),l3) == ID)
say("REL lam3*lam2*lam1==id (L->R):", mul(mul(l3,l2),l1) == ID)
say("REL lam1.lam2.lam3==id (R->L):", rmul(rmul(l1,l2),l3) == ID)
say("REL lam3.lam2.lam1==id (R->L):", rmul(rmul(l3,l2),l1) == ID)
dbw = [(m[2], m[1], m[0]) for m in members]
say("DBW_ALL_xyz_id", all(mul(mul(t[0],t[1]),t[2]) == ID for t in dbw))
say("HEADLINE_EQUALS_MEMBER", [i+1 for i, m in enumerate(members) if m == tuple(headline)])

def closure(gens, cap=None):
    S = {ID}; fr = [ID]
    while fr:
        nf = []
        for a in fr:
            for g in gens:
                b = mul(a, g)
                if b not in S:
                    S.add(b); nf.append(b)
                    if cap and len(S) > cap: return S
        fr = nf
    return S

G = closure([l1, l2]); Glist = list(G)
say("G_ORDER", len(G))
say("G_TRANSITIVE", len(set(g[0] for g in G)) == 9)

cent = []; norm = []
for g in itertools.permutations(range(9)):
    gi = [0]*9
    for i, x in enumerate(g): gi[x] = i
    a = tuple(g[l1[gi[i]]] for i in range(9))
    if a not in G: continue
    b = tuple(g[l2[gi[i]]] for i in range(9))
    if b not in G: continue
    norm.append(g)
    if a == l1 and b == l2: cent.append(g)
say("CENTRALIZER_S9(G)_ORDER", len(cent))
say("NORMALIZER_S9(G)_ORDER", len(norm))

els9 = [x for x in G if order(x) == 9]
say("N_ELEMENTS_ORDER_9", len(els9))
cls = []; seen = set()
for x in els9:
    if x in seen: continue
    orb = set(conj(x, g) for g in Glist); seen |= orb; cls.append(orb)
say("N_G_CLASSES_ORDER_9", len(cls), "sizes", sorted(len(c) for c in cls))
gg = els9[0]; ref = [gg, mul(gg, gg), mul(mul(gg, gg), mul(gg, gg))]
lab = {}
for i, r in enumerate(ref):
    for c in cls:
        if r in c:
            for z in c: lab[z] = i+1
assert len(lab) == len(els9)
def rp(t): return (lab[t[0]], lab[t[1]], lab[t[2]])

set9 = set(els9); good = []; nonGen = []
for x in els9:
    for y in els9:
        z = mul(x, y)
        if z in set9:
            H = closure([x, y])
            if len(H) == 504: good.append((x, y, inv(z)))
            else: nonGen.append(len(H))
say("N_ORDER9_TRIPLES_TOTAL", len(good) + len(nonGen))
say("N_GENERATING_TRIPLES", len(good))
say("NON_GENERATING", len(nonGen), "their subgroup orders", sorted(set(nonGen)))
rps = defaultdict(list)
for t in good: rps[rp(t)].append(t)
say("N_REFINED_PASSPORTS", len(rps), "of 27 ordered class triples;",
    "structure-constant-zero:", 27 - len(rps))
say("RIGIDITY_ALL_504", all(len(v) == 504 for v in rps.values()),
    "orbit counts", sorted(set(len(v) for v in rps.values())))

cos = [ID]
for p in norm:
    if all(mul(p, inv(c)) not in G for c in cos): cos.append(p)
say("N_COSET_REPS_of_G_in_N", len(cos))
dessins = []; assigned = {}
for t in good:
    if t in assigned: continue
    orb = set()
    for c in cos:
        base = tuple(conj(u, c) for u in t)
        for g in Glist: orb.add(tuple(conj(u, g) for u in base))
    k = len(dessins)
    for u in orb: assigned[u] = k
    dessins.append(orb)
say("N_DESSINS", len(dessins), "orbit sizes", sorted(set(len(d) for d in dessins)))
part1 = sorted(tuple(sorted(set(rp(u) for u in d))) for d in dessins)
say("PARTITION_by_normaliser", part1)
def powlab(i, n):
    z = ref[i-1]; w = ID
    for _ in range(n): w = mul(w, z)
    return lab[w]
say("POWERMAP_ON_CLASSES  n=2:", [powlab(i,2) for i in (1,2,3)],
    " n=4:", [powlab(i,4) for i in (1,2,3)], " n=8:", [powlab(i,8) for i in (1,2,3)])
def psh(r): return tuple(powlab(i,2) for i in r)
blocks2 = sorted({tuple(sorted({r, psh(r), psh(psh(r))})) for r in rps})
say("PARTITION_by_powermap_n2", blocks2)
say("PARTITIONS_EQUAL", part1 == blocks2)
for c in cos[1:]:
    say("COSET_REP", cyc_str(c), "acts on the 3 order-9 classes as",
        [lab[conj(ref[i], c)] for i in range(3)])

say("DBW_REFINED_PASSPORTS", [rp(t) for t in dbw])
say("MEMBERS_WITH_CCC", [i+1 for i, t in enumerate(dbw) if len(set(rp(t))) == 1])
say("MEMBER_TO_DESSIN", [assigned[t] for t in dbw])

# ------------------------------------------------------------ census --------
def gf8mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 8: a ^= 0b1011
    return r
def gf8inv(a):
    for b in range(1, 8):
        if gf8mul(a, b) == 1: return b
    raise ZeroDivisionError
def mat2perm(M):
    a, b = M[0]; c, d = M[1]; im = [0]*9
    im[0] = 0 if c == 0 else 1 + gf8mul(a, gf8inv(c))
    for x in range(8):
        num = gf8mul(a, x) ^ b; den = gf8mul(c, x) ^ d
        im[1+x] = 0 if den == 0 else 1 + gf8mul(num, gf8inv(den))
    return tuple(im)
def matmul(M, N):
    return [[gf8mul(M[0][0],N[0][0])^gf8mul(M[0][1],N[1][0]),
             gf8mul(M[0][0],N[0][1])^gf8mul(M[0][1],N[1][1])],
            [gf8mul(M[1][0],N[0][0])^gf8mul(M[1][1],N[1][0]),
             gf8mul(M[1][0],N[0][1])^gf8mul(M[1][1],N[1][1])]]
Smat = [[1,0],[1,1]]; Tmat = [[4,3],[1,5]]
Sp, Tp = mat2perm(Smat), mat2perm(Tmat)
say("MAT2PERM homomorphism?", mat2perm(matmul(Smat,Tmat)) == mul(Sp,Tp),
    " anti-homomorphism?", mat2perm(matmul(Smat,Tmat)) == mul(Tp,Sp))
W = mul(Sp, inv(Tp)); X4 = mul(W, W)
Y4 = mul(mul(inv(Sp), X4), Sp); Z4 = inv(mul(X4, Y4))
P4 = closure([X4, Y4])
say("CENSUS_P4_ORDER", len(P4), "ORDERS", [order(X4), order(Y4), order(Z4)],
    "CTYPES", [ctype(X4), ctype(Y4), ctype(Z4)])
say("CENSUS_X4", cyc_str(X4), "Y4", cyc_str(Y4), "Z4", cyc_str(Z4))
say("CENSUS_P4_EQUALS_G", P4 == G)
P4l = list(P4)
say("CENSUS_X4~Y4", any(conj(X4,g) == Y4 for g in P4l),
    "X4~Z4", any(conj(X4,g) == Z4 for g in P4l))

def simconj(t, u):
    """all g in S9 with t^g = u, via propagation (t transitive)."""
    res = []
    for a in range(9):
        g = [None]*9; g[0] = a; fr = [0]; ok = True
        while fr and ok:
            nf = []
            for x in fr:
                for k in range(3):
                    y = t[k][x]; gy = u[k][g[x]]
                    if g[y] is None: g[y] = gy; nf.append(y)
                    elif g[y] != gy: ok = False; break
                if not ok: break
            fr = nf
        if ok and None not in g and len(set(g)) == 9:
            gt = tuple(g)
            if tuple(conj(v, gt) for v in t) == u: res.append(gt)
    return res

tt = (X4, Y4, Z4)
def relabel(t, p):
    a, b = t[p[0]], t[p[1]]; return (a, b, inv(mul(a, b)))
S3 = list(itertools.permutations(range(3)))
readings = {"R1_(X,Y)": (X4, Y4, inv(mul(X4, Y4))),
            "R2_(Y,X)": (Y4, X4, inv(mul(Y4, X4))),
            "R3_(Xi,Yi)": (inv(X4), inv(Y4), inv(mul(inv(X4), inv(Y4)))),
            "R4_(Yi,Xi)": (inv(Y4), inv(X4), inv(mul(inv(Y4), inv(X4))))}
for nm, rt in readings.items():
    hits = [(i+1, p) for i, m in enumerate(dbw) for p in S3 if simconj(relabel(m, p), rt)]
    say("READING", nm, "-> DB members", sorted(set(h[0] for h in hits)),
        "n_(member,relabel) hits", len(hits))
cs = simconj(dbw[1], tt)
say("ANCHOR_CONJUGATOR member=2  n_conjugators", len(cs),
    " c =", cyc_str(cs[0]) if cs else None)

def mirror(t):
    x, y, z = t
    return (inv(x), mul(mul(x, inv(y)), inv(x)),
            mul(mul(mul(x, y), inv(z)), inv(mul(x, y))))
say("MIRROR_preserves_relator",
    all(mul(mul(mirror(t)[0], mirror(t)[1]), mirror(t)[2]) == ID for t in good))
say("MIRROR_preserves_rp", all(rp(mirror(t)) == rp(t) for t in good))
say("MIRROR_same_dessin_ALL", all(assigned[mirror(t)] == assigned[t] for t in good))

say("--- S3 relabelling action, per DB member ---")
for i, m in enumerate(dbw):
    img = [assigned[relabel(m, p)] for p in S3]
    fx = [p for p, d in zip(S3, img) if d == assigned[m]]
    say("MEMBER", i+1, "rp", rp(m), "dessin", assigned[m],
        "images", img, "n_fixing", len(fx), "fixed_by", fx)

say("--- relabel conjugators = Aut(X) elements, per DB member ---")
for i, m in enumerate(dbw):
    for name, p in (("rho3_(012)", (1,2,0)), ("rho2_(01)", (1,0,2)),
                    ("rho2_(12)", (0,2,1)), ("rho2_(02)", (2,1,0))):
        cc = simconj(relabel(m, p), m)
        if cc:
            h = cc[0]
            say("MEMBER", i+1, name, cyc_str(h), "order", order(h), "ctype", ctype(h),
                "fixed_pts", sum(1 for k in range(9) if h[k] == k), "in_G", h in G,
                "n_conj", len(cc))
        else:
            say("MEMBER", i+1, name, "NONE (dessin not invariant)")

open(os.path.join(ROOT, "scratchpad", "fal_p2_group_v1_out.txt"), "w",
     encoding="ascii", errors="replace").write("\n".join(OUT) + "\n")
