#!/usr/bin/env python3
"""FALSIFIER attack on connect_spec_v1.md -- A2 / A4 / vacuity probes.

Independent re-implementation.  Shares NO code with connect_s0_struct_v1.py:
permutations are handled as dicts on 0..8 with explicit function composition,
and every structural claim is re-derived from the certs.

Convention declared up front (and checked against the spec's):
  a permutation is a tuple p with p[i] = image of i,  i in 0..8 (0-based).
  "GAP product"  ab  means  (ab)[i] = b[a[i]]   (apply a, then b).
"""
import json, itertools, hashlib
from collections import defaultdict

R = "C:/Users/81905/Desktop/shadow-atelier/"
ID = tuple(range(9))
def gap(a, b):            # a then b
    return tuple(b[a[i]] for i in range(9))
def inv(a):
    r = [0]*9
    for i in range(9): r[a[i]] = i
    return tuple(r)
def pw(a, n):
    n %= 9; r = ID
    for _ in range(n): r = gap(r, a)
    return r
def cj(a, b):             # a^b = b^-1 a b   (GAP)
    return gap(gap(inv(b), a), b)
def ctype(a):
    seen=[0]*9; t=[]
    for i in range(9):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=a[j]; l+=1
            t.append(l)
    return tuple(sorted(t, reverse=True))
def one2zero(v): return tuple(x-1 for x in v)

art = json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json', encoding='utf-8'))
rec = json.load(open(R+'search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json', encoding='utf-8'))
b1  = json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json', encoding='utf-8'))

X, Y, Z = (one2zero(v) for v in b1['target']['census_X4_Y4_Z4'])
print("== A0. inputs (independent parse) ==")
print("X,Y,Z (0-based) =", X, Y, Z)
print("orders =", [next(n for n in range(1,10) if pw(p,n)==ID) for p in (X,Y,Z)])
print("X*Y*Z == id (GAP l->r) :", gap(gap(X,Y),Z)==ID)
G = {ID}
frontier=[ID]
while frontier:
    nf=[]
    for g in frontier:
        for h in (X,Y):
            t=gap(g,h)
            if t not in G: G.add(t); nf.append(t)
    frontier=nf
print("|<X,Y>| =", len(G))
CENT = [p for p in map(tuple, itertools.permutations(range(9))) if all(gap(p,g)==gap(g,p) for g in (X,Y))]
print("|C_S9(<X,Y>)| =", len(CENT))

keys  = [r[1] for r in art['rows']]
M     = [k[0] for k in keys]
D27   = [k[1] for k in keys]
PI    = [one2zero(k[2]) for k in keys]
cand  = {c['candidate_id']: set(c['row_indices']) for c in rec['finite_index3_census']['nonnormal_candidates']}
N09, N12 = cand['IDX3-NN-09'], cand['IDX3-NN-12']
print("rows=%d |NN09|=%d |NN12|=%d |cap|=%d |symdiff|=%d" % (len(keys),len(N09),len(N12),len(N09&N12),len(N09^N12)))

print("\n== A2a. structure of the 27-block (Thm 4.3 delta = (r^2k, r^-2k, r^kappa)) ==")
shapes = set(tuple(tuple(p) for p in d) for d in D27)
bad_s  = [d for d in D27 if len(d)!=3 or any(len(p)!=2 for p in d)]
print("27-block is always 3 pairs :", not bad_s, "  distinct 27-blocks :", len(shapes))
sflag  = all(p[1]==0 for d in D27 for p in d)
print("all s-exponents are 0 :", sflag)
anti   = all((d[0][0]+d[1][0]) % 9 == 0 for d in D27)
print("d[1][0] == -d[0][0] mod 9 (the r^2k / r^-2k pattern) :", anti)
even   = all(d[0][0] % 1 == 0 for d in D27)
kap    = defaultdict(set)
for m,d in zip(M,D27): kap[m].add(d[2][0])
print("kappa(m) determined by m :", all(len(v)==1 for v in kap.values()), {m:sorted(v) for m,v in sorted(kap.items())})
KK = [ (5*d[0][0]) % 9 for d in D27 ]      # k = d00/2 ; 5 = 2^-1 mod 9
print("k = 5*d00 mod 9 ; set of d00 values =", sorted(set(d[0][0] for d in D27)))
print("  -> d00 always even? ", all(d[0][0]%2==0 for d in D27), "  (if not, 'd00 = 2k' needs mod-9 halving, which is what 5* does)")

print("\n== A2b. layer / parametrisation (K-5) ==")
bym = defaultdict(list)
for i,m in enumerate(M): bym[m].append(i)
print("charming m =", sorted(bym), " sizes =", sorted(set(len(v) for v in bym.values())))
famB = {pw_: a for a,pw_ in ((a, gap(pw(X,a), pw(Y,-a))) for a in range(9))}
famA = {pw_: a for a,pw_ in ((a, gap(pw(Y,-a), pw(X,a))) for a in range(9))}
mono81 = {}
coll = 0
for al in range(9):
    for be in range(9):
        t = gap(pw(X,al), pw(Y,be))
        if t in mono81: coll += 1
        mono81[t] = (al,be)
print("X^a Y^b : 81 products distinct :", coll==0, " (collisions=%d)"%coll)
PIset = sorted(set(PI))
print("distinct pi = %d ; of the form X^a Y^b : %d ; of the form Y^b X^a : %d" %
      (len(PIset), sum(1 for p in PIset if p in mono81),
       sum(1 for p in PIset if inv(p) in mono81)))
print("famB subset piset :", all(f in set(PIset) for f in famB))
print("famA cap piset : a in", sorted(famA[f] for f in famA if f in set(PIset)))
for m in sorted(bym):
    pm = set(PI[i] for i in bym[m])
    pairs = set((KK[i], PI[i]) for i in bym[m])
    print("  m=%2d chi=%d |rows|=%3d |pi_m|=%d  pi_m==famB:%-5s  (k,pi) distinct:%-5s  bijection onto 9x9:%s"
          % (m, (2*m+1)%9, len(bym[m]), len(pm), pm==set(famB), len(pairs)==len(bym[m]), len(pairs)==81))

print("\n== A2c. the decision rule -- and where it comes from ==")
# Psi' as the spec defines it: read off the NN-12-only rows.  <-- roster input
psi = {}
for i in range(len(keys)):
    if i in N12 and i not in N09: psi[PI[i]] = KK[i] % 3
PSI = {p: psi.get(p, 0) for p in PIset}
print("Psi' defined on %d of 27 pi values from NN-12-only rows (roster INPUT)" % len(psi))
print("Psi' on famB (a -> Psi') :", {famB[p]: PSI[p] for p in sorted(famB, key=lambda q: famB[q])})
bad = 0
for i in range(len(keys)):
    k3 = KK[i] % 3; P = PSI[PI[i]]
    if ((i in N12 and i not in N09) != (k3 == P and k3 != 0)): bad += 1
    if ((i in N09 and i not in N12) != (k3 == (-P) % 3 and k3 != 0)): bad += 1
print("violations of  NN12<=>Psi'=K3!=0 , NN09<=>Psi'=-K3!=0  :", bad, "/", 2*len(keys))
# spec's boxed rule, restricted to the monomial layers, stated in (k,a)
print("\n(k mod3, a mod3) -> membership, monomial layers:")
for m in [0,8,9,17]:
    tab = defaultdict(set)
    for i in bym[m]:
        key = (KK[i]%3, famB[PI[i]]%3)
        tag = 'BOTH' if (i in N09 and i in N12) else ('NN-09' if i in N09 else ('NN-12' if i in N12 else 'none'))
        tab[key].add(tag)
    print("  m=%2d :"%m, {k:sorted(v) for k,v in sorted(tab.items())})
print("pi-value range of NN-09 rows == that of NN-12 rows :",
      set(PI[i] for i in N09) == set(PI[i] for i in N12))
print("  |pi(NN09)|=%d |pi(NN12)|=%d |pi(all)|=%d" %
      (len(set(PI[i] for i in N09)), len(set(PI[i] for i in N12)), len(PIset)))

print("\n== A4/A5 KILLER. is the pi-column closed under the mirror conjugation? ==")
mir = [p for p in map(tuple, itertools.permutations(range(9)))
       if cj(X,p)==pw(X,-1) and cj(Y,p)==pw(Y,-1)]
print("elements inverting both X and Y :", len(mir), [tuple(x+1 for x in p) for p in mir])
RM = mir[0]
print("RMIR cycle type", ctype(RM))
print("pi-set closed under conj by RMIR :", set(cj(p,RM) for p in PIset)==set(PIset))
for m in sorted(bym):
    pm = set(PI[i] for i in bym[m])
    print("   m=%2d chi=%d : pi_m closed under RMIR-conj : %-5s ; closed under inverse : %s"
          % (m, (2*m+1)%9, set(cj(p,RM) for p in pm)==pm, set(inv(p) for p in pm)==pm))
print("whole pi-set closed under inverse :", set(inv(p) for p in PIset)==set(PIset))

print("\n== A2d. does the FULL row set factor as (m) x (k) x (pi_m)?  [G-C5] vacuity ==")
allfac = True
for m in sorted(bym):
    ks = sorted(set(KK[i] for i in bym[m])); ps = sorted(set(PI[i] for i in bym[m]))
    got = set((KK[i], PI[i]) for i in bym[m])
    full = len(got) == len(ks)*len(ps)
    allfac &= full
    if not full: print("   m=%2d NOT a full product (%d of %d)" % (m, len(got), len(ks)*len(ps)))
print("every layer is the FULL cartesian product k x pi_m :", allfac)
print("  => any (m in charming, k in Z/9, a in Z/9) IS a census row  => C11/[G-C5] cannot fail")
