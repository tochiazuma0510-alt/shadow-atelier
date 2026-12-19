#!/usr/bin/env python3
"""PILOT-2 ben3 / CAL -- [CAL-c] the P-FIELD judge on the GROUP layer for KMSV Example 5.27.

spec sec.3.4 row CAL-B claims: 336 generating triples, 2 classes of order 7 in PSL(2,7),
refined passports {(1,1,1),(2,2,2)} each rigid, N_{S_7}(G) = |G| = 168 (no outer fusion
available inside S_7), 2 dessins, the power map n=3 swaps the two classes  ==>  the judge
predicts a Galois orbit of size 2, i.e. field of moduli of degree 2 = Q(sqrt(-7)).

This is my OWN implementation (the spec's numbers came from the falsifier's run); the point
of re-deriving them here is that ben3's geometric side confirmed degree 2 independently, so
the two layers can be compared without a shared implementation.
"""
import itertools
import json
import os

N = 7
S0 = [2, 3, 4, 5, 6, 7, 1]                       # (1 2 3 4 5 6 7) as an image list
def cyc(c):
    p = list(range(1, N + 1))
    for i, a in enumerate(c):
        p[a - 1] = c[(i + 1) % len(c)]
    return p


S0 = cyc([1, 2, 3, 4, 5, 6, 7])
S1 = cyc([1, 6, 2, 5, 7, 3, 4])
SI = cyc([1, 5, 3, 6, 2, 4, 7])
comp = lambda p, q: [q[p[i] - 1] for i in range(N)]     # left-to-right
inv = lambda p: [p.index(i + 1) + 1 for i in range(N)]
ID = list(range(1, N + 1))
R = {}


def note(k, v):
    R[k] = v
    print(f"  {k:<56} {v}")


def ctype(p):
    seen = [False] * N; cs = []
    for i in range(N):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]:
                seen[j] = True; j = p[j] - 1; l += 1
            cs.append(l)
    return tuple(sorted(cs, reverse=True))


note("relator sigma_inf sigma_1 sigma_0 = id (left-to-right)", comp(comp(SI, S1), S0) == ID)
note("cycle types", (ctype(S0), ctype(S1), ctype(SI)))

# the group
G = {tuple(ID)}
front = [ID]
while front:
    nf = []
    for p in front:
        for g in (S0, S1):
            q = comp(p, g)
            if tuple(q) not in G:
                G.add(tuple(q)); nf.append(q)
    front = nf
G = [list(t) for t in G]
note("|G| = |<sigma_0, sigma_1>|", len(G))
note("G is PSL(2,7) (order 168)", len(G) == 168)

# conjugacy classes of G
def gconj(p, g):
    return comp(comp(inv(g), p), g)


classes = []
seen = set()
for p in G:
    if tuple(p) in seen:
        continue
    cl = set()
    for g in G:
        cl.add(tuple(gconj(p, g)))
    seen |= cl
    classes.append(sorted(cl))
note("number of G-conjugacy classes", len(classes))
ord7 = [c for c in classes if ctype(list(c[0])) == (7,)]
note("classes of 7-cycles in G", len(ord7))
note("their sizes", [len(c) for c in ord7])

# all generating triples with all three of order 7
cls_of = {}
for i, c in enumerate(ord7):
    for p in c:
        cls_of[p] = i
gen = 0
refined = {}
for x in [list(p) for c in ord7 for p in c]:
    for y in [list(p) for c in ord7 for p in c]:
        z = inv(comp(x, y))
        if ctype(z) != (7,):
            continue
        # generated group
        S = {tuple(ID)}; fr = [ID]
        while fr:
            nf = []
            for p in fr:
                for g in (x, y):
                    q = comp(p, g)
                    if tuple(q) not in S:
                        S.add(tuple(q)); nf.append(q)
            fr = nf
        if len(S) != 168:
            continue
        gen += 1
        key = (cls_of[tuple(x)], cls_of[tuple(y)], cls_of[tuple(z)])
        refined[key] = refined.get(key, 0) + 1
note("generating (7,7,7) triples (x,y with z=(xy)^{-1})", gen)
note("refined passports realised (ordered class triples)", sorted(refined))
note("size of each refined passport (G-orbit count = size/168)",
     {str(k): (v, v // 168) for k, v in sorted(refined.items())})
note("all refined passports RIGID (exactly one G-orbit)", all(v == 168 for v in refined.values()))

# normaliser of G in S_7
allp = [list(p) for p in itertools.permutations(range(1, N + 1))]
Gset = set(tuple(p) for p in G)
norm = [p for p in allp if set(tuple(gconj(q, p)) for q in G) == Gset]
cent = [p for p in allp if all(gconj(q, p) == q for q in G)]
note("|N_{S_7}(G)|", len(norm))
note("|N_{S_7}(G) / G|  (available outer fusion inside S_7)", len(norm) // len(G))
note("|C_{S_7}(G)| = |Aut(dessin)|", len(cent))

# the power map on the two classes of 7-cycles
def powmap(p, n):
    q = list(ID)
    for _ in range(n):
        q = comp(q, p)
    return q


rep = [list(c[0]) for c in ord7]
pm = {}
for n in range(1, 7):
    img = [cls_of[tuple(powmap(rep[i], n))] for i in range(2)]
    pm[n] = img
note("power map action on the two order-7 classes", pm)
swaps = [n for n, im in pm.items() if im == [1, 0]]
note("n with sigma -> sigma^n SWAPPING the classes", swaps)
note("(Z/7)^* orbit on the two classes has length 2", len(set(tuple(v) for v in pm.values())) == 2)

# the judge
orbit_len = 2 if swaps else 1
fused = orbit_len // max(1, len(norm) // len(G))
note("P-FIELD judge: power-map orbit length", orbit_len)
note("P-FIELD judge: divided by |N/G| (no fusion available: |N/G| = 1)", len(norm) // len(G))
note("P-FIELD judge: PREDICTED degree of the field of moduli", orbit_len // (len(norm) // len(G)))
note("number of dessins (S_7-classes) = 2", gen // (168 * (len(norm) // len(G))) if gen else None)

# comparison with the geometric side
HERE = os.path.dirname(os.path.abspath(__file__))
try:
    m = json.load(open(os.path.join(HERE, "pilot2_ben3_g_match_k2N418_out.json")))
    note("geometric side: branch chosen", m.get("G1 chosen branch (smaller discrepancy)"))
    note("geometric side: conjugate branch residual (control)",
         m.get("G1 other branch residual (control)"))
    note("geometric side: Q(sqrt(-7)) recognition all match", m.get("G6_all_match"))
    recs = m.get("G6_recognitions", {})
    irrational = [k for k, v in recs.items() if "0nu" not in v["recognised"]]
    note("recognised invariants with a NONZERO nu part", irrational)
    note("=> the field generated is exactly Q(sqrt(-7)), degree 2 (not 1)", len(irrational) > 0)
    note("[CAL-c] group prediction (2) == geometric measurement (2)",
         (orbit_len // (len(norm) // len(G))) == 2 and len(irrational) > 0)
    R["CAL_c_agree"] = bool((orbit_len // (len(norm) // len(G))) == 2 and len(irrational) > 0)
except FileNotFoundError:
    note("geometric side JSON not found", False)

with open(os.path.join(HERE, "pilot2_ben3_i_group_out.json"), "w") as fh:
    json.dump({k: (v if isinstance(v, (bool, int, str, list, dict)) else str(v))
               for k, v in R.items()}, fh, indent=1, default=str)
print("\nwrote pilot2_ben3_i_group_out.json")
