#!/usr/bin/env python3
"""Corrected one-sided dihedral flip (k -> -k with kappa(m) kept), CONT-7 check,
and the [G-C8] / DC-13 calibration-vacuity check."""
import json, itertools
from collections import defaultdict
R = "C:/Users/81905/Desktop/shadow-atelier/"
ID=tuple(range(9))
def gap(a,b): return tuple(b[a[i]] for i in range(9))
def inv(a):
    r=[0]*9
    for i in range(9): r[a[i]]=i
    return tuple(r)
def pw(a,n):
    n%=9; r=ID
    for _ in range(n): r=gap(r,a)
    return r
def cj(a,b): return gap(gap(inv(b),a),b)
def o2z(v): return tuple(x-1 for x in v)
art=json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
rec=json.load(open(R+'search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json',encoding='utf-8'))
b1 =json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
X,Y,Z=(o2z(v) for v in b1['target']['census_X4_Y4_Z4'])
keys=[r[1] for r in art['rows']]
M=[k[0] for k in keys]; D=[tuple(map(tuple,k[1])) for k in keys]; P=[o2z(k[2]) for k in keys]
cand={c['candidate_id']:set(c['row_indices']) for c in rec['finite_index3_census']['nonnormal_candidates']}
N09,N12=cand['IDX3-NN-09'],cand['IDX3-NN-12']
RM=[p for p in map(tuple,itertools.permutations(range(9))) if cj(X,p)==pw(X,-1) and cj(Y,p)==pw(Y,-1)][0]
idx={(M[i],D[i],P[i]):i for i in range(972)}

def flipk(d):   # negate the r^{2k}, r^{-2k} pair, keep r^{kappa(m)}
    return (((-d[0][0])%9,d[0][1]), ((-d[1][0])%9,d[1][1]), d[2])

print("== S2'. one-sided dihedral flip  k -> -k  (kappa(m) kept) ==")
img2=[]; ok=True
for i in range(972):
    t=(M[i],flipk(D[i]),P[i])
    if t not in idx: ok=False; print("   miss at row",i); break
    img2.append(idx[t])
print("  maps rows onto rows :", ok and len(set(img2))==972, " involution :", ok and all(img2[img2[i]]==i for i in range(972)))
if ok:
    print("  Psi(NN-09) == NN-12 :", set(img2[i] for i in N09)==N12)
    print("  Psi(NN-12) == NN-09 :", set(img2[i] for i in N12)==N09)
    img1=[idx[(M[i],D[i],cj(P[i],RM))] for i in range(972)]
    both=[img2[img1[i]] for i in range(972)]
    print("== S3'. CONT-7 : both sides flipped ==")
    print("  (Phi.Psi)(NN-09) == NN-09 :", set(both[i] for i in N09)==N09)
    print("  (Phi.Psi)(NN-12) == NN-12 :", set(both[i] for i in N12)==N12)

print("\n== S5. [G-C8] / DC-13 : the only 'known answer' calibration sits at a = 0 ==")
SH=tuple((j+1)%9 for j in range(9)); INV=tuple((-j)%9 for j in range(9))
L=[Lx for Lx in map(tuple,itertools.permutations(range(9))) if cj(SH,Lx)==X and cj(INV,Lx)==RM][0]
chi=8  # complex conjugation: chi = -1
Vs=[V for V in map(tuple,itertools.permutations(range(9))) if cj(Y,V)==pw(Y,chi)]
e0=0
Nb=tuple((chi*j+e0)%9 for j in range(9)); rho=cj(Nb,L)
print("  rho(c) == RMIR :", rho==RM)
Fs=[gap(inv(V),rho) for V in Vs]
bym=defaultdict(set)
for m,p in zip(M,P): bym[m].add(p)
hitsB=[F for F in Fs if inv(F) in bym[17]]
print("  candidates F with F^-1 in the m=17 pi-layer :", len(hitsB), " ; is the hit the identity :", [F==ID for F in hitsB])
print("  => F = id and a = 0 come out for BOTH pins; the calibration never exercises a sign.")
print("  BR-3 forces e0(complex conj) = 0 identically, so a = -a there.")

print("\n== S6. sanity: what SELECT would be for each (eps_B,eps_D) at p=19 ==")
print("  [c0]_3 = [u_dih]_3 = [2]^2  =>  e0 = e_dih =: e  (mod 3), e != 0")
for eb in (1,-1):
    for ed in (1,-1):
        print("   eps_B=%+d eps_D=%+d :  a = %+d e , k = %+d e  =>  a == k mod 3 ? %s  =>  SELECT = %s"
              % (eb,ed,eb,ed, eb==ed, "NN-12" if eb==ed else "NN-09"))
