#!/usr/bin/env python3
"""FALSIFIER: the census's own orientation-reversing symmetry, and the ben6 ledger forensics.

Claim under test: the involution  Phi : (m, delta, pi) -> (m, delta, pi^RMIR)
(i.e. a -> -a, k unchanged) maps the 972 rows onto themselves and EXCHANGES the two
324-key rosters NN-09 and NN-12.  If so, no census-membership test can ever fix the
Belyi-side orientation eps_B: the answer is a pure external input.
"""
import json, itertools
from fractions import Fraction
from collections import defaultdict
R = "C:/Users/81905/Desktop/shadow-atelier/"
ID = tuple(range(9))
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
M=[k[0] for k in keys]; D=[k[1] for k in keys]; P=[o2z(k[2]) for k in keys]
cand={c['candidate_id']:set(c['row_indices']) for c in rec['finite_index3_census']['nonnormal_candidates']}
N09,N12=cand['IDX3-NN-09'],cand['IDX3-NN-12']
RM=[p for p in map(tuple,itertools.permutations(range(9))) if cj(X,p)==pw(X,-1) and cj(Y,p)==pw(Y,-1)][0]
idx={}
for i in range(972): idx[(M[i],tuple(map(tuple,D[i])),P[i])]=i

def negdelta(d): return tuple((( -pr[0])%9, pr[1]) for pr in d)

print("== S1. Phi : pi -> pi^RMIR , delta unchanged  (one-sided orientation flip on the Belyi block) ==")
img=[]; ok=True
for i in range(972):
    t=(M[i],tuple(map(tuple,D[i])),cj(P[i],RM))
    if t not in idx: ok=False; break
    img.append(idx[t])
print("  Phi maps the 972 rows into the 972 rows :", ok)
if ok:
    S=set(img); print("  Phi is a bijection of the row set :", len(S)==972, " involution :", all(img[img[i]]==i for i in range(972)))
    print("  Phi(NN-09) == NN-12 :", set(img[i] for i in N09)==N12)
    print("  Phi(NN-12) == NN-09 :", set(img[i] for i in N12)==N09)
    print("  Phi(cap)   == cap   :", set(img[i] for i in (N09&N12))==(N09&N12))

print("\n== S2. Psi : delta -> delta^-1 (k -> -k), pi unchanged  (one-sided flip on the dihedral block) ==")
img2=[]; ok2=True
for i in range(972):
    t=(M[i],negdelta(tuple(map(tuple,D[i]))),P[i])
    if t not in idx: ok2=False; break
    img2.append(idx[t])
print("  Psi maps rows into rows :", ok2)
if ok2:
    print("  Psi(NN-09) == NN-12 :", set(img2[i] for i in N09)==N12)
    print("  Psi(NN-12) == NN-09 :", set(img2[i] for i in N12)==N09)

print("\n== S3. Phi o Psi (both sides flipped simultaneously = CONT-7) ==")
if ok and ok2:
    both=[img2[img[i]] for i in range(972)]
    print("  (Phi.Psi)(NN-09) == NN-09 :", set(both[i] for i in N09)==N09)
    print("  (Phi.Psi)(NN-12) == NN-12 :", set(both[i] for i in N12)==N12)
print("  => SELECT depends ONLY on the relative sign eps_B*eps_D; each one-sided flip swaps the answer.")

print("\n== S4. ben6 ledger forensics (UC-6) ==")
b6=json.load(open(R+'search/certs/pilot2_ben6_final_v1_20260829.json',encoding='utf-8'))
mods=b6['part_CONN1']['reduced_monic_models']; fc=b6['part_CONN1']['frobenius_census']
def sieve(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(n+1) if s[i]]
pr=sieve(20000); print("  pi(20000) =", len(pr))
def discmod(co,q):
    asc=[c%q for c in reversed(co)]
    if asc[-1]%q==0: return 0
    n=len(asc)-1; der=[(i*asc[i])%q for i in range(1,len(asc))]
    f=[c for c in reversed(asc)]; g=[c for c in reversed(der)]
    nn,mm=len(f)-1,len(g)-1; N=nn+mm
    Mx=[[0]*N for _ in range(N)]
    for i in range(mm):
        for j,c in enumerate(f): Mx[i][i+j]=c%q
    for i in range(nn):
        for j,c in enumerate(g): Mx[mm+i][i+j]=c%q
    det=1
    for col in range(N):
        piv=next((r for r in range(col,N) if Mx[r][col]%q),None)
        if piv is None: return 0
        if piv!=col: Mx[col],Mx[piv]=Mx[piv],Mx[col]; det=(-det)%q
        det=det*Mx[col][col]%q; ivp=pow(Mx[col][col],q-2,q)
        for r in range(col+1,N):
            if Mx[r][col]%q:
                fa=Mx[r][col]*ivp%q
                for c2 in range(col,N): Mx[r][c2]=(Mx[r][c2]-fa*Mx[col][c2])%q
    return det%q
for t0 in ['5','1/5']:
    m=mods[t0]; co=m['primitive_coeffs_desc']
    dps=[p for p in m['disc_primes'] if p<=20000]
    print("  t0=%-4s scaling_c=%s  lead=%s  lead mod19=%d  Res(f,f') mod 19 = %d  disc_primes<=20000=%s  count=%d"
          % (t0, m.get('scaling_c'), co[0], co[0]%19, discmod(co,19), dps, len(dps)))
    print("        cert good_primes=%d ;  pi(20000)-|disc_primes<=20000| = %d ;  difference = %d"
          % (fc[t0]['good_primes'], len(pr)-len(dps), fc[t0]['good_primes']-(len(pr)-len(dps))))
    print("        19 in cert's psl_only example list :", 19 in fc[t0]['example_primes_psl_only'])
