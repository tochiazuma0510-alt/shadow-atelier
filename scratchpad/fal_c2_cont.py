import json, itertools
from collections import defaultdict
R="C:/Users/81905/Desktop/shadow-atelier/"
ID=tuple(range(9))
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
    n%=9;r=ID
    for _ in range(n): r=gp(r,a)
    return r
def cj(a,b): return gpn(inv(b),a,b)
def z2o(v): return tuple(x-1 for x in v)
b1=json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
art=json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
X,Y,Zb=(z2o(v) for v in b1['target']['census_X4_Y4_Z4'])
keys=[r[1] for r in art['rows']];M=[k[0] for k in keys];PI=[z2o(k[2]) for k in keys]
bym=defaultdict(list)
for i,m in enumerate(M): bym[m].append(i)
pim={m:set(PI[i] for i in bym[m]) for m in bym}
famB={gp(pw(X,a),pw(Y,-a)):a for a in range(9)}
SH=tuple((j+1)%9 for j in range(9));IV=tuple((-j)%9 for j in range(9))
S9=list(itertools.permutations(range(9)))
RM=[g for g in S9 if cj(X,g)==inv(X) and cj(Y,g)==inv(Y)][0]

def solve(Lp, chi, e0, m):
    rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,Lp); tgt=cj(Y,rho)
    h=[p for p in pim[m] if gpn(p,pw(Y,chi),inv(p))==tgt]
    return famB[h[0]] if (len(h)==1 and h[0] in famB) else None

print("C1. CONT-2  conjugate complex embedding:  zeta_9 -> zeta_9^-1")
print("    label frame flips  s_j -> s_-j  =>  SH -> SH^-1  AND  e0 -> -e0.")
print("    L must be RE-PINNED against the flipped shift.  Is a invariant?")
L1=[l for l in S9 if cj(SH,l)==X and cj(IV,l)==RM][0]
L2=[l for l in S9 if cj(inv(SH),l)==X and cj(IV,l)==RM][0]
print("    L (standard)  =",tuple(x+1 for x in L1))
print("    L' (conjugate)=",tuple(x+1 for x in L2))
for m in (0,9,8,17):
    chi=(2*m+1)%9
    r1=[solve(L1,chi,e,m) for e in range(9)]
    r2=[solve(L2,chi,(-e)%9,m) for e in range(9)]
    print("    m=%2d chi=%d : a(std,e0)=%s"%(m,chi,r1))
    print("             a(conj,-e0)=%s   INVARIANT: %s"%(r2, r1==r2))

print()
print("C2. CONT-2 with the flip applied to ONLY ONE of the two (a live trap check)")
for m in (0,9):
    chi=(2*m+1)%9
    print("    m=%2d  flip SH only (e0 kept) : %s"%(m,[solve(L2,chi,e,m) for e in range(9)]))
    print("    m=%2d  flip e0 only (SH kept) : %s"%(m,[solve(L1,chi,(-e)%9,m) for e in range(9)]))
print("    => each single-sided flip inverts a ; only the SIMULTANEOUS flip is a no-op.")

print()
print("C3. p=19 arithmetic  (K-17 / BR-2)  -- independent")
p=19
z9=[g for g in range(1,p) if pow(g,9,p)==1 and all(pow(g,d,p)!=1 for d in (1,3))]
print("    primitive 9th roots of 1 mod 19 :",sorted(z9))
c0num,c0den=1,2      # [c0]_3 = [1/2] = [2]^2 ; use c0 = 1/2 representative
c0=pow(c0den,-1,p)*c0num%p
udih=pow(pow(2,7,p),-1,p)%p       # u_dih = 2^-7
print("    c0 = 1/2 mod 19 =",c0,"  u_dih = 2^-7 mod 19 =",udih)
for zb in sorted(z9):
    tab={pow(zb,k,p):k for k in range(9)}
    e0=tab.get(pow(c0,(p-1)//9,p)); ed=tab.get(pow(udih,(p-1)//9,p))
    print("    zeta9bar=%2d : e0=%s e_dih=%s  e0-e_dih mod3=%s  e0 mod3=%s (!=0: %s)"
          %(zb,e0,ed,(e0-ed)%3,e0%3,e0%3!=0))
print("    (9th powers in F_19^*) =", sorted(set(pow(g,9,p) for g in range(1,p))))
print("    => sign of u_dih is invisible at p=19 (K-17) :", sorted(set(pow(g,9,p) for g in range(1,p)))==[1,18])
print()
print("C4. sec.5.5 root-selection: at chi=1 mod 9, e0 -> e0+(chi-1)j is a no-op")
for chi in (1,):
    print("    chi=1 : (chi-1)*j = 0 for all j -> e0 well-defined without choosing c0^{1/9} : True")
print("    at chi!=1 the spec demands a prime of Q(zeta9, c0^{1/9}); [G-C9] runs there.")
print("    CHECK: does the [G-C9] pass-condition mention fixing that prime?  (textual, see report)")
