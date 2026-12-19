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
L=[l for l in S9 if cj(SH,l)==X and cj(IV,l)==RM][0]
print("B5. full 4-combination x 12-layer census-hit table (9 e0 each)")
print("   layer chi | B.dir1 | B.dir2 | A.dir1 | A.dir2   (n cells with exactly 1 hit, /9)")
for m in sorted(bym):
    chi=(2*m+1)%9; c={}
    for rd in "BA":
        for dr in (1,2):
            n=0
            for e0 in range(9):
                rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,L)
                tgt=cj(Y,rho) if dr==1 else gpn(rho,Y,inv(rho))
                h=[p for p in pim[m] if (gpn(p,pw(Y,chi),inv(p)) if rd=="B" else gpn(inv(p),pw(Y,chi),p))==tgt]
                n+=(len(h)==1)
            c[(rd,dr)]=n
    print("   m=%2d  %d  |   %d/9  |   %d/9  |   %d/9  |   %d/9  %s"%(m,chi,c[('B',1)],c[('B',2)],c[('A',1)],c[('A',2)],
          "<- chi=+-1 (monomial, measurement layers)" if chi in (1,8) else ""))
print()
print("B6. sign of a at the MEASUREMENT layers (chi=1: m=0,9) for B.dir1 vs B.dir2")
for m in (0,9,8,17):
    chi=(2*m+1)%9
    for dr in (1,2):
        row=[]
        for e0 in range(9):
            rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,L)
            tgt=cj(Y,rho) if dr==1 else gpn(rho,Y,inv(rho))
            h=[p for p in pim[m] if gpn(p,pw(Y,chi),inv(p))==tgt]
            row.append(famB[h[0]] if len(h)==1 else None)
        print("   m=%2d chi=%d dir%d : e0->a = %s   %s"%(m,chi,dr,row,
              "= +e0" if row==list(range(9)) else ("= -e0" if row==[(-e)%9 for e in range(9)] else "")))
print()
print("B7. SELECT impact: a mod 3 for dir1 vs dir2 at p=19 (m=9, e0 = e, e!=0 mod 3)")
print("   dir1 -> a=+e ; dir2 -> a=-e ; k=eps_D*e ;  SELECT=NN-12 iff a==k mod 3")
for dr,s in ((1,+1),(2,-1)):
    for eD in (+1,-1):
        print("   dir%d (eps_B=%+d) x eps_D=%+d : a==k mod3 ? %s -> SELECT=%s"
              %(dr,s,eD,s==eD,"NN-12" if s==eD else "NN-09"))
