#!/usr/bin/env python3
"""A5 exhaustiveness / CONT-3: the spec's sec.5.1 claims that "which branch point is
read as 0" (the S3 relabelling x<->y<->z) is HARMLESS, with lemma SYM as the ground.
Lemma SYM only proves [c0]=[c1]=[c_inf].  The GT relation sigma(x)=x^chi ,
sigma(y)=f^-1 y^chi f is NOT symmetric in x,y, so the claim needs a separate test.

Here: for each of the 6 ordered pairs (A,B) drawn from {Xbar,Ybar,Zbar} with A*B*C=id,
re-run the whole sec.3.3 + sec.3.4 machine (pin L by the two conditions relative to A,B;
enumerate F = V^-1 rho ; intersect with the layer's pi values) and report hit counts.
If some non-standard assignment also produces unique hits, the 4-reading enumeration of
[CONN-CONV] is not exhaustive.
"""
import json, itertools
from collections import defaultdict
R="C:/Users/81905/Desktop/shadow-atelier/"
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
b1 =json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
X,Y,Z=(o2z(v) for v in b1['target']['census_X4_Y4_Z4'])
keys=[r[1] for r in art['rows']]
bym=defaultdict(set)
for k in keys: bym[k[0]].add(o2z(k[2]))
ALL=list(map(tuple,itertools.permutations(range(9))))
SH=tuple((j+1)%9 for j in range(9)); INV=tuple((-j)%9 for j in range(9))

names={X:'X',Y:'Y',Z:'Z'}
print("check X*Y*Z=id :", gap(gap(X,Y),Z)==ID)
print("\n(A,B) = (the generator read as m(x), the one read as m(y));  C = (AB)^-1 must be the third")
print("For each assignment: pin L by  L^-1 SH L = A  and  L^-1 INV L = RM(A,B) ; then count census hits.")
print("hits are reported as  (#reading pi=F , #reading pi=F^-1)  aggregated over the 9 possible e0,")
print("as 'u' = number of e0 giving exactly one hit.\n")
hdr="  (A,B)   RM exists | " + "  ".join("m=%-2d"%m for m in sorted(bym))
print(hdr)
for A,B in itertools.permutations((X,Y,Z),2):
    C=inv(gap(A,B))
    if C not in (X,Y,Z):
        print("  (%s,%s) : third element not in the triple -- skipped"%(names[A],names[B])); continue
    RMs=[p for p in ALL if cj(A,p)==pw(A,-1) and cj(B,p)==pw(B,-1)]
    if len(RMs)!=1:
        print("  (%s,%s) : |mirror|=%d -> L cannot be pinned"%(names[A],names[B],len(RMs))); continue
    RM=RMs[0]
    Ls=[L for L in ALL if cj(SH,L)==A and cj(INV,L)==RM]
    if len(Ls)!=1:
        print("  (%s,%s) : |L|=%d"%(names[A],names[B],len(Ls))); continue
    L=Ls[0]
    line="  (%s,%s)      yes     | "%(names[A],names[B])
    for m in sorted(bym):
        chi=(2*m+1)%9
        Vs=[V for V in ALL if cj(B,V)==pw(B,chi)]
        uA=uB=0
        for b in range(9):
            Nb=tuple((chi*j+b)%9 for j in range(9)); rho=cj(Nb,L)
            Fs=[gap(inv(V),rho) for V in Vs]
            if sum(1 for F in Fs if F in bym[m])==1: uA+=1
            if sum(1 for F in Fs if inv(F) in bym[m])==1: uB+=1
        line+="%d/%d  "%(uA,uB)
    print(line)
print("\nlegend: 'uA/uB' = (# of the 9 possible e0 for which reading pi=F resp. pi=F^-1 gives exactly one census hit)")
print("standard assignment is (X,Y).  If any other row shows a large uB, CONT-3 is a live, undetected convention bit.")
