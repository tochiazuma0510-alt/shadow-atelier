#!/usr/bin/env python3
"""FALSIFIER attack A5 -- discriminating power of [CONN-CONV] (connect_spec_v1 sec.4.1).

The spec's procedure: for a prime with chi = p mod 9 not in {1,-1}, read e0, build
rho_pm = L^-1 (j -> chi*j -/+ e0) L, enumerate the 9 candidates F = V^-1 rho with
V^-1 Ybar V = Ybar^chi, and intersect {F} and {F^-1} with the layer's 9 census pi
values.  Pass condition: exactly ONE of the 4 readings gives a unique hit, the
others 0.

Attack 1 (symmetry): rho_- = rho_+ ^ RMIR and the V-set is RMIR-stable, so the
candidate set for -e0 is the RMIR-conjugate of the one for +e0.  fal_c1_census
showed every layer's pi-set is RMIR-conjugation-closed.  => hit counts are EQUAL.

Attack 2 (root ambiguity): for chi != 1 mod 9 the Kummer index e0 depends on the
choice of the 9th root of c0 mod p; changing the root shifts e0 by u*(chi-1).
Enumerate ALL shifts b and show what the test would see.
"""
import json, itertools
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
def one2zero(v): return tuple(x-1 for x in v)

art = json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
b1  = json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
X,Y,Z = (one2zero(v) for v in b1['target']['census_X4_Y4_Z4'])
keys = [r[1] for r in art['rows']]
M    = [k[0] for k in keys]
PI   = [one2zero(k[2]) for k in keys]
bym  = defaultdict(set)
for m,p in zip(M,PI): bym[m].add(p)

G = {ID}; fr=[ID]
while fr:
    nf=[]
    for g in fr:
        for h in (X,Y):
            t=gap(g,h)
            if t not in G: G.add(t); nf.append(t)
    fr=nf

ALL = list(map(tuple, itertools.permutations(range(9))))
RM  = [p for p in ALL if cj(X,p)==pw(X,-1) and cj(Y,p)==pw(Y,-1)][0]
SH  = tuple((j+1)%9 for j in range(9))
INV = tuple((-j)%9 for j in range(9))
Ls  = [L for L in ALL if cj(SH,L)==X and cj(INV,L)==RM]
assert len(Ls)==1
L = Ls[0]
print("L (1-based) =", tuple(x+1 for x in L), "   RMIR (1-based) =", tuple(x+1 for x in RM))
print("Y_geom = Ybar in branch labels (1-based) :", tuple(x+1 for x in cj(Y, inv(L))))

def Vset(chi):
    Yc = pw(Y, chi)
    return [V for V in ALL if cj(Y,V)==Yc]

print("\n== A5-1. RMIR pairing of the four readings (exact symmetry argument, machine-checked) ==")
for m in sorted(bym):
    chi = (2*m+1)%9
    Vs  = Vset(chi)
    Vs_stable = set(cj(V,RM) for V in Vs)==set(Vs)
    piset = bym[m]
    pi_stable = set(cj(p,RM) for p in piset)==piset
    print("  m=%2d chi=%d : |V|=%d  V-set RMIR-stable:%-5s  pi_m RMIR-stable:%-5s" %
          (m,chi,len(Vs),Vs_stable,pi_stable))

print("\n== A5-2. FULL hit table: for every layer and EVERY possible e0, all 4 readings ==")
print("  rows: b = -e0 used inside rho = L^-1 (j -> chi*j + b) L")
print("  cell: (#hits reading pi=F , #hits reading pi=F^-1)")
hdr = "  m  chi | " + " ".join("b=%d      " % b for b in range(9))
for m in sorted(bym):
    chi = (2*m+1)%9
    Vs  = Vset(chi)
    piset = bym[m]
    line = "  %2d   %d  | " % (m,chi)
    cnts = []
    for b in range(9):
        Nb  = tuple((chi*j + b) % 9 for j in range(9))
        rho = cj(Nb, L)
        Fs  = [gap(inv(V), rho) for V in Vs]
        hA  = sum(1 for F in Fs if F in piset)
        hB  = sum(1 for F in Fs if inv(F) in piset)
        cnts.append((hA,hB))
        line += "(%d,%d)     " % (hA,hB)
    if m==sorted(bym)[0]: print(hdr)
    print(line)

print("\n== A5-3. the decisive consequence: are readings (+e0) and (-e0) ever distinguishable? ==")
worst = []
for m in sorted(bym):
    chi=(2*m+1)%9; Vs=Vset(chi); piset=bym[m]
    for e0 in range(9):
        res={}
        for sgn,lab in ((-1,'+e0'),(+1,'-e0')):     # rho uses  chi*j + sgn*e0
            Nb  = tuple((chi*j + sgn*e0) % 9 for j in range(9))
            rho = cj(Nb,L); Fs=[gap(inv(V),rho) for V in Vs]
            res[(lab,'F')]    = sum(1 for F in Fs if F in piset)
            res[(lab,'Finv')] = sum(1 for F in Fs if inv(F) in piset)
        same_F    = res[('+e0','F')]    == res[('-e0','F')]
        same_Finv = res[('+e0','Finv')] == res[('-e0','Finv')]
        if not (same_F and same_Finv): worst.append((m,e0,res))
print("layers/e0 where the +e0 and -e0 readings give DIFFERENT hit counts :", len(worst))
print("  (0 means the sign of e0 is provably invisible to [CONN-CONV])")

print("\n== A5-4. does the F vs F^-1 bit at least separate? ==")
for m in sorted(bym):
    chi=(2*m+1)%9; Vs=Vset(chi); piset=bym[m]
    prof=[]
    for b in range(9):
        Nb=tuple((chi*j+b)%9 for j in range(9)); rho=cj(Nb,L)
        Fs=[gap(inv(V),rho) for V in Vs]
        prof.append((sum(1 for F in Fs if F in piset), sum(1 for F in Fs if inv(F) in piset)))
    uniqA = sum(1 for a,b_ in prof if a==1); uniqB = sum(1 for a,b_ in prof if b_==1)
    zeroA = sum(1 for a,b_ in prof if a==0); zeroB = sum(1 for a,b_ in prof if b_==0)
    print("  m=%2d chi=%d : reading F  unique/zero over the 9 e0 = %d/%d ;  reading F^-1 unique/zero = %d/%d"
          % (m,chi,uniqA,zeroA,uniqB,zeroB))

print("\n== A5-5. are the 9 candidates even inside PSL(2,8)? (arithmetic monodromy check) ==")
for m in sorted(bym):
    chi=(2*m+1)%9; Vs=Vset(chi)
    Nb=tuple((chi*j)%9 for j in range(9)); rho=cj(Nb,L)
    Fs=[gap(inv(V),rho) for V in Vs]
    print("  m=%2d chi=%d : rho in <X,Y>=PSL(2,8) : %-5s ; candidates F inside PSL : %d/9"
          % (m,chi,rho in G,sum(1 for F in Fs if F in G)))

print("\n== A5-6. DC-16 control: relabelling L by a shift ==")
for m in sorted(bym):
    chi=(2*m+1)%9
    changed=[]
    for u in range(1,9):
        Lu = gap(pw(SH,u), L)                     # relabel branches by a shift
        Nb = tuple((chi*j) % 9 for j in range(9))
        changed.append(cj(Nb,Lu) != cj(Nb,L))
    print("  m=%2d chi=%d : rho changes under some L-shift : %s (%d of 8 shifts)"
          % (m,chi,any(changed),sum(changed)))
