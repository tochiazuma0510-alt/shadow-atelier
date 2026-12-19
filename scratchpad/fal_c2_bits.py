#!/usr/bin/env python3
"""FALSIFIER 2nd outpost -- WHICH BIT actually sets the sign of a?

Two independent binary conventions feed eps_B:
  T-1  (spec sec.3.8.1, closed by W-1):  m hom (reading A)  vs  m antihom (reading B)
  DIR  (spec sec.3.3' Lemma EQ / E-3):   m(sigma g) = rho^-1 m(g) rho   (dir1)
                                    vs   m(sigma g) = rho   m(g) rho^-1 (dir2)
The spec's headline (sec.0) attributes the closure of eps_B to W-1 alone.
This script tests all four combinations against the census.
"""
import json, itertools
from collections import defaultdict
R = "C:/Users/81905/Desktop/shadow-atelier/"
ID = tuple(range(9))
def gp(a,b): return tuple(b[a[i]] for i in range(9))
def gpn(*ps):
    r=ID
    for p in ps: r=gp(r,p)
    return r
def inv(a):
    r=[0]*9
    for i in range(9): r[a[i]]=i
    return tuple(r)
def pw(a,n):
    n%=9; r=ID
    for _ in range(n): r=gp(r,a)
    return r
def cj(a,b): return gpn(inv(b),a,b)
def z2o(v): return tuple(x-1 for x in v)

b1  = json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
art = json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
X,Y,Zb = (z2o(v) for v in b1['target']['census_X4_Y4_Z4'])
keys=[r[1] for r in art['rows']]
M=[k[0] for k in keys]; PI=[z2o(k[2]) for k in keys]
bym=defaultdict(list)
for i,m in enumerate(M): bym[m].append(i)
pim={m:set(PI[i] for i in bym[m]) for m in bym}
famB={gp(pw(X,a),pw(Y,-a)):a for a in range(9)}
SH=tuple((j+1)%9 for j in range(9)); INVp=tuple((-j)%9 for j in range(9))
S9=list(itertools.permutations(range(9)))
RM=[g for g in S9 if cj(X,g)==inv(X) and cj(Y,g)==inv(Y)][0]
L=[l for l in S9 if cj(SH,l)==X and cj(INVp,l)==RM][0]
mono=[m for m in sorted(bym) if pim[m]==set(famB)]

print("="*78)
print("B1.  four combinations  (T-1 reading) x (DIR equivariance)  -- census hits + a")
print("="*78)
print("  monomial layers m in", mono, " (chi = +-1 mod 9); e0 = 1..8")
hdr = "  %-28s | %-22s | %s" % ("combination","hits over 4x8 cells","a as a function of e0")
print(hdr); print("  "+"-"*len(hdr))
for rd in ("B (antihom, pi Y^chi pi^-1)","A (hom, pi^-1 Y^chi pi)"):
    for dr in ("dir1 rho^-1 Y rho","dir2 rho Y rho^-1"):
        tot=defaultdict(int); avals=[]
        for m in mono:
            chi=(2*m+1)%9; row=[]
            for e0 in range(1,9):
                rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,L)
                tgt = cj(Y,rho) if dr.startswith("dir1") else gpn(rho,Y,inv(rho))
                if rd.startswith("B"): hit=[p for p in pim[m] if gpn(p,pw(Y,chi),inv(p))==tgt]
                else:                  hit=[p for p in pim[m] if gpn(inv(p),pw(Y,chi),p)==tgt]
                tot[len(hit)]+=1
                row.append(famB[hit[0]] if len(hit)==1 else None)
            avals.append((m,row))
        sig = "+e0" if all(r==[1,2,3,4,5,6,7,8] for _,r in avals) else (
              "-e0" if all(r==[8,7,6,5,4,3,2,1] for _,r in avals) else "mixed/none")
        print("  %-28s | %-22s | %s" % (rd.split()[0]+" x "+dr.split()[0], dict(sorted(tot.items())), sig))
print()
print("  READ-OFF:")
print("   * reading A is killed by the census in BOTH DIR settings (0 hits).")
print("   * reading B survives in BOTH DIR settings, with a = +e0 (dir1) or a = -e0 (dir2).")
print("   => W-1 / T-1 decides A-vs-B (structure), NOT the sign of a.")
print("   => the SIGN of a is set by DIR = Lemma EQ's direction (spec sec.3.3', repair E-3).")

print()
print("="*78)
print("B2.  is DIR pinned?  the only non-vacuous internal test is sigma(x)=x^chi at chi != +-1")
print("="*78)
print("   rho_lab = (j -> chi j - e0)  [Lemma BR];  SH = m(gamma_0) on labels")
print("   chi | dir1: rho^-1 SH rho | dir2: rho SH rho^-1 | sigma(x)=x^chi selects")
for chi in [c for c in range(1,9) if c%3]:
    e0=3
    rl=tuple((chi*j-e0)%9 for j in range(9))
    d1=cj(SH,rl); d2=gpn(rl,SH,inv(rl))
    e1=[k for k in range(9) if pw(SH,k)==d1][0]
    e2=[k for k in range(9) if pw(SH,k)==d2][0]
    sel = "dir1 only" if e1==chi and e2!=chi else ("both (VACUOUS)" if e1==chi and e2==chi else "??")
    print("   %2d  | SH^%d              | SH^%d               | %s" % (chi,e1,e2,sel))
print("   => vacuous exactly at chi = +-1 mod 9, i.e. on ALL FOUR monomial layers m in [0,8,9,17],")
print("      i.e. at every prime the measurement can use (p=19,37,73 have chi=1).")
print("      The census-hit gate [DC-19] tests A-vs-B only; it is BLIND to DIR (see B1).")

print()
print("="*78)
print("B3.  does any *other* registered gate separate dir1 from dir2 ?")
print("="*78)
for m in mono:
    chi=(2*m+1)%9
    for e0 in (1,2,5):
        rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,L)
        p1=gp(pw(X,e0),pw(Y,-e0)); p2=gp(pw(X,-e0),pw(Y,e0))
        # theta(f)=f^-1 (H-a reduced hexagon), applied to the PSL block
        t1 = gp(pw(Y,e0),pw(X,-e0))==inv(p1); t2 = gp(pw(Y,-e0),pw(X,e0))==inv(p2)
        print("   m=%2d e0=%d : a=+e0 pi=%s theta-test %s | a=-e0 pi=%s theta-test %s | both in pi_m: %s"
              % (m,e0,"X^e Y^-e",t1,"X^-e Y^e",t2,(p1 in pim[m] and p2 in pim[m])))
    break
print("   => the reduced hexagon theta(f)=f^-1 holds for BOTH signs; no separation.")
print("   => [G-C8]/DC-13 sit at e0=0 (BR-3) -> no separation.  [G-C2] pins L, not DIR.")
print("   => [G-C9]/DC-14' runs chi != +-1 : that IS where DIR becomes testable, but the")
print("      registered pass-condition (1 hit / non-monomial / L-shift moves) does NOT")
print("      compare dir1 vs dir2.")

print()
print("="*78)
print("B4.  proposed missing control DC-21: at chi != +-1, does dir2 fail the census?")
print("="*78)
for m in [mm for mm in sorted(bym) if mm not in mono]:
    chi=(2*m+1)%9; h1=defaultdict(int); h2=defaultdict(int)
    for e0 in range(9):
        rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,L)
        t1=cj(Y,rho); t2=gpn(rho,Y,inv(rho))
        h1[len([p for p in pim[m] if gpn(p,pw(Y,chi),inv(p))==t1])]+=1
        h2[len([p for p in pim[m] if gpn(p,pw(Y,chi),inv(p))==t2])]+=1
    print("   m=%2d chi=%d : dir1 hits %s | dir2 hits %s" % (m,chi,dict(sorted(h1.items())),dict(sorted(h2.items()))))
