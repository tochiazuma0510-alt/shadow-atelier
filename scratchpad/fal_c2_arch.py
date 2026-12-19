#!/usr/bin/env python3
"""FALSIFIER 2nd outpost -- non-participant reading of connect_spec_v1.md v1.1 (50444649707aec9e).

Independent implementation.  Shares no code with connect_arch_v11*.py.
Permutations = tuples p with p[i] = image of i, 0-based on {0..8}.
GAP product:  (a*b)[i] = b[a[i]]   (apply a, then b; left-to-right, GAP native)
GAP conj:     a^b = b^-1 a b
"""
import json, itertools
from collections import defaultdict

R = "C:/Users/81905/Desktop/shadow-atelier/"
ID = tuple(range(9))
def gp(a, b):  return tuple(b[a[i]] for i in range(9))          # GAP a*b
def gpn(*ps):
    r = ID
    for p in ps: r = gp(r, p)
    return r
def inv(a):
    r=[0]*9
    for i in range(9): r[a[i]]=i
    return tuple(r)
def pw(a,n):
    n%=9; r=ID
    for _ in range(n): r=gp(r,a)
    return r
def cj(a,b): return gpn(inv(b),a,b)                             # a^b
def ctype(a):
    seen=[0]*9;t=[]
    for i in range(9):
        if not seen[i]:
            l=0;j=i
            while not seen[j]: seen[j]=1;j=a[j];l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
def z2o(v): return tuple(x-1 for x in v)
def o2z(v): return tuple(x+1 for x in v)

b1  = json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json',encoding='utf-8'))
art = json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
rec = json.load(open(R+'search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json',encoding='utf-8'))

print("="*78); print("M0.  independent GF(8) reconstruction of Xbar,Ybar  (K-9)"); print("="*78)
# GF(8) = F2[t]/(t^3+t+1), elements coded 0..7 by bits (b0 + 2 b1 + 4 b2)
def gmul(a,b):
    r=0
    for i in range(3):
        if (b>>i)&1: r ^= a<<i
    for i in (5,4,3):
        if (r>>i)&1: r ^= 0b1011 << (i-3)
    return r & 7
def ginv(a):
    for b in range(1,8):
        if gmul(a,b)==1: return b
    raise ValueError
def mat2perm(M):   # points: 0 = infinity, 1+x for x in 0..7   (0-based)
    a,b,c,d = M[0][0],M[0][1],M[1][0],M[1][1]
    im=[0]*9
    im[0] = 0 if c==0 else 1+gmul(a,ginv(c))
    for x in range(8):
        num=gmul(a,x)^b; den=gmul(c,x)^d
        im[1+x] = 0 if den==0 else 1+gmul(num,ginv(den))
    return tuple(im)
S = mat2perm([[1,0],[1,1]]); T = mat2perm([[4,3],[1,5]])
w = gp(S, inv(T)); X = pw(w,2); Y = cj(X, S)            # y4 := S^-1 X S = X^S
Z_ben1 = inv(gp(X,Y))                                   # (X*Y)^-1
z_cens = inv(gp(Y,X))                                   # (Y*X)^-1   <- census zElt
Xc,Yc,Zc = (z2o(v) for v in b1['target']['census_X4_Y4_Z4'])
print("Xbar reconstructed == cert :", X==Xc, " Ybar :", Y==Yc, " Zbar :", Z_ben1==Zc)
print("orders (X,Y,Zben1,zcens) =", [next(n for n in range(1,10) if pw(p,n)==ID) for p in (X,Y,Z_ben1,z_cens)])
print("K-10  z_census = (Ybar*Xbar)^-1 =", o2z(z_cens), " != Zbar_ben1 =", o2z(Z_ben1), ":", z_cens!=Z_ben1)
print("      X*Y*Zben1 = id :", gpn(X,Y,Z_ben1)==ID, "   z*Y*X = id :", gpn(z_cens,Y,X)==ID)

print(); print("="*78); print("M1.  DB triple, 6 orderings, relator filter  (K-11 / K-12 / K-13)"); print("="*78)
lam = [z2o(v) for v in b1['target']['sigma_a_sigma_b_sigma_c']]     # (lam1,lam2,lam3)=(s0,s1,sinf) per KMSV
print("DB stored relator  lam3*lam2*lam1 = id :", gpn(lam[2],lam[1],lam[0])==ID)
print("other relator      lam1*lam2*lam3 = id :", gpn(lam[0],lam[1],lam[2])==ID)
S9 = list(itertools.permutations(range(9)))
names = {0:'s0',1:'s1',2:'sinf'}
SH  = tuple((j+1)%9 for j in range(9))          # label j -> j+1
INV = tuple((-j)%9 for j in range(9))           # label j -> -j
rows=[]
for perm in itertools.permutations(range(3)):
    a,b,c = (lam[i] for i in perm)
    conj = [g for g in S9 if cj(a,g)==X and cj(b,g)==Y]
    third = [cj(c,g) for g in conj]
    okc = [t==z_cens for t in third]; okb=[t==Z_ben1 for t in third]
    # mirror double pin with m(gamma_0) := X (always, by construction of conj)
    rows.append((tuple(names[i] for i in perm), len(conj),
                 any(okc), any(okb)))
print(" ordering (->Xbar,->Ybar,->3rd)      #conj  3rd==z_census  3rd==Zbar_ben1")
for nm,n,oc,ob in rows: print("  %-22s %5d      %-6s        %-6s" % (str(nm),n,oc,ob))
cyc = [r[0] for r in rows if r[2]]
print("K-12  census relator z=(YX)^-1 selects :", cyc)
print("K-12  ben1 relator  Z=(XY)^-1 selects :", [r[0] for r in rows if r[3]])

print(); print("--- mirror double pin (K-13):  L^-1 SH L = W  and  L^-1 INV L = RMIR ---")
RMIR = [g for g in S9 if cj(X,g)==inv(X) and cj(Y,g)==inv(Y)]
print("elements inverting both Xbar,Ybar :", len(RMIR), "->", o2z(RMIR[0]), "type", ctype(RMIR[0]))
RM = RMIR[0]
def Lpin(W):
    one = [L for L in S9 if cj(SH,L)==W]
    two = [L for L in one if cj(INV,L)==RM]
    return one, two
for lbl,W in (("Xbar",X),("Ybar",Y),("z_census",z_cens),("Zbar_ben1",Z_ben1),
              ("Xbar^-1",inv(X)),("Ybar^-1",inv(Y))):
    o,t = Lpin(W)
    print("  m(gamma_0)=%-10s  pin(i):%2d  pin(i)+(ii):%2d %s" % (lbl,len(o),len(t), o2z(t[0]) if t else ""))
_,Lt = Lpin(X); L = Lt[0]
print("L (spec says (2,5,9,6,7,4,1,8,3)) =", o2z(L), " match:", o2z(L)==(2,5,9,6,7,4,1,8,3))
Ygeom = gpn(L,Y,inv(L))
print("Y_geom = L Ybar L^-1 =", o2z(Ygeom), " spec (4,8,9,6,7,2,1,3,5):", o2z(Ygeom)==(4,8,9,6,7,2,1,3,5))

print(); print("="*78); print("M2.  Lemma EQ: is the equivariance direction pinned by sigma(x)=x^chi ?"); print("="*78)
print(" chi | rho_lab: j->chi*j-e0 | rho^-1 SH rho == SH^chi | rho SH rho^-1 == SH^chi | SH^(chi^-1)")
for chi in [c for c in range(1,9) if c%3!=0]:
    ok1=ok2=True; ci=pow(chi,-1,9)
    for e0 in range(9):
        rl = tuple((chi*j-e0)%9 for j in range(9))
        ok1 &= (cj(SH,rl) == pw(SH,chi))          # rho^-1 SH rho
        ok2 &= (gpn(rl,SH,inv(rl)) == pw(SH,chi)) # rho SH rho^-1
    ok3 = all(gpn(tuple((chi*j-e0)%9 for j in range(9)),SH,
                  inv(tuple((chi*j-e0)%9 for j in range(9))))==pw(SH,ci) for e0 in range(9))
    print("  %2d  |                     |  %-5s                  |  %-5s                 |  %-5s" % (chi,ok1,ok2,ok3))
print("=> the spec's direction m(sigma g)=rho^-1 m(g) rho is the ONLY one giving sigma(x)=x^chi,")
print("   EXCEPT when chi==chi^-1 (chi=+-1 mod 9), where the test is VACUOUS.")
print("   measurement primes p=19,37,73 all have chi==1  -> vacuous there (structural pin needed).")

print(); print("="*78); print("M3.  census layers, pi_m, famB   (K-1/K-2/K-5 re-derived)"); print("="*78)
keys=[r[1] for r in art['rows']]
M=[k[0] for k in keys]; D27=[k[1] for k in keys]; PI=[z2o(k[2]) for k in keys]
KK=[(5*d[0][0])%9 for d in D27]
cand={c['candidate_id']:set(c['row_indices']) for c in rec['finite_index3_census']['nonnormal_candidates']}
N09,N12=cand['IDX3-NN-09'],cand['IDX3-NN-12']
bym=defaultdict(list)
for i,m in enumerate(M): bym[m].append(i)
famB={gp(pw(X,a),pw(Y,-a)):a for a in range(9)}
pim={m:set(PI[i] for i in bym[m]) for m in bym}
mono=[m for m in sorted(bym) if pim[m]==set(famB)]
print("rows=%d  layers=%d  monomial layers (pi_m==famB) = %s" % (len(keys),len(bym),mono))
print("chi=2m+1 mod 9 on those layers :", [(m,(2*m+1)%9) for m in mono])
print("|<X> cap <Y>| =", len(set(pw(X,i) for i in range(9)) & set(pw(Y,i) for i in range(9))))

print(); print("="*78); print("M4.  (star) 108-cell table: reading B vs reading A   (K-14)"); print("="*78)
print("  reading B :  pi Ybar^chi pi^-1 = rho^-1 Ybar rho")
print("  reading A :  pi^-1 Ybar^chi pi = rho^-1 Ybar rho")
tabB=defaultdict(int); tabA=defaultdict(int); detail={}
sumB=sumA=0; badB=[]
for m in sorted(bym):
    chi=(2*m+1)%9
    for e0 in range(9):
        rl=tuple((chi*j-e0)%9 for j in range(9))
        rho=cj(rl,L)                    # rho = L^-1 rho_lab L
        tgt=cj(Y,rho)                   # rho^-1 Ybar rho
        hitB=[p for p in pim[m] if gpn(p,pw(Y,chi),inv(p))==tgt]
        hitA=[p for p in pim[m] if gpn(inv(p),pw(Y,chi),p)==tgt]
        tabB[len(hitB)]+=1; tabA[len(hitA)]+=1
        sumB+=len(hitB); sumA+=len(hitA)
        if m in mono:
            detail[(m,e0)]=(famB.get(hitB[0]) if len(hitB)==1 else None,
                            famB.get(hitA[0]) if len(hitA)==1 else None)
        if len(hitB)!=1: badB.append((m,e0,len(hitB)))
print("  reading B hit-count histogram over 108 cells :", dict(sorted(tabB.items())))
print("  reading A hit-count histogram over 108 cells :", dict(sorted(tabA.items())))
print("  cells where B != exactly 1 :", badB)
print("  monomial layers, a returned by reading B (should be +e0):")
for m in mono:
    print("    m=%2d chi=%d  e0->a :" % (m,(2*m+1)%9), [detail[(m,e)][0] for e in range(9)])
print("  monomial layers, a returned by reading A:")
for m in mono:
    print("    m=%2d chi=%d  e0->a :" % (m,(2*m+1)%9), [detail[(m,e)][1] for e in range(9)])

print(); print("="*78); print("M5.  what reading A actually solves to (is it excluded, or just off-family?)"); print("="*78)
for m in mono[:2]:
    chi=(2*m+1)%9
    for e0 in [1,2]:
        rl=tuple((chi*j-e0)%9 for j in range(9)); rho=cj(rl,L); tgt=cj(Y,rho)
        solB=[p for p in S9 if gpn(p,pw(Y,chi),inv(p))==tgt]
        solA=[p for p in S9 if gpn(inv(p),pw(Y,chi),p)==tgt]
        cB=set(gp(pw(X,e0),pw(Y,b)) for b in range(9))
        cA=set(gp(pw(Y,b),pw(X,-e0)) for b in range(9))
        print("  m=%2d e0=%d : |solB|=%d  == Xbar^e0<Ybar> : %s ;  |solA|=%d  == <Ybar>Xbar^-e0 : %s"
              % (m,e0,len(solB),set(solB)==cB,len(solA),set(solA)==cA))
        piA=gp(pw(Y,e0),pw(X,-e0))
        print("      reading A's 'natural' solution Ybar^e0 Xbar^-e0 in famB? ", piA in famB,
              "; in pi_m? ", piA in pim[m])
        # does the reduced-hexagon constraint theta(f)=f^-1 discriminate?
        th={X:Y,Y:X}
        def theta4(p):
            # theta_4 : Xbar<->Ybar ; well-defined only if it is an automorphism
            return None
        print("      theta_4(pi)=pi^-1 test:  B-sol Xbar^e0 Ybar^-e0 -> theta = Ybar^e0 Xbar^-e0 == inverse:",
              gp(pw(Y,e0),pw(X,-e0))==inv(gp(pw(X,e0),pw(Y,-e0))),
              "|  A-sol Ybar^e0 Xbar^-e0 -> theta = Xbar^e0 Ybar^-e0 == inverse:",
              gp(pw(X,e0),pw(Y,-e0))==inv(gp(pw(Y,e0),pw(X,-e0))))
print("  => theta(f)=f^-1 (reduced hexagon H-a) is satisfied by BOTH readings' solutions")
print("     -> the hexagon does NOT discriminate.  Only census membership does (circular).")

print(); print("="*78); print("M6.  K-15: are a=+e0 and a=-e0 rows both present?  (census blind to sign)"); print("="*78)
for m in mono:
    for e0 in [1,4]:
        pP=gp(pw(X,e0),pw(Y,-e0)); pM=gp(pw(X,-e0),pw(Y,e0))
        nP=sum(1 for i in bym[m] if PI[i]==pP); nM=sum(1 for i in bym[m] if PI[i]==pM)
        print("  m=%2d e0=%d : rows with a=+e0 : %d ; a=-e0 : %d" % (m,e0,nP,nM))

print(); print("="*78); print("M7.  K-16: L -> SH^b * L  moves rho?"); print("="*78)
for m in sorted(bym):
    chi=(2*m+1)%9; moved=0
    for b in range(1,9):
        Lb=gp(pw(SH,b),L)
        r0=cj(tuple((chi*j-1)%9 for j in range(9)),L)
        r1=cj(tuple((chi*j-1)%9 for j in range(9)),Lb)
        if r0!=r1: moved+=1
    print("  m=%2d chi=%d : rho moved for %d of 8 shifts" % (m,chi,moved))

print(); print("="*78); print("M8.  the coupling test: does reading A close with the DB relator?"); print("="*78)
print("  Given DB fact lam3*lam2*lam1 = id (GAP) and KMSV labels (lam1,lam2,lam3)=(s0,s1,sinf),")
print("  and GT normalisation x=gamma_0, y=gamma_1, z=gamma_inf with paper relator x y z = 1:")
g=[gg for gg in S9 if cj(lam[0],gg)==X and cj(lam[1],gg)==Y][0]
print("  conjugator with lam1->Xbar, lam2->Ybar exists and is unique:",
      len([gg for gg in S9 if cj(lam[0],gg)==X and cj(lam[1],gg)==Y])==1)
print("  then m(gamma_inf) = lam3^g =", o2z(cj(lam[2],g)))
print("    == z_census (YX)^-1 :", cj(lam[2],g)==z_cens, "   == Zbar_ben1 (XY)^-1 :", cj(lam[2],g)==Z_ben1)
print("  reading B needs paper xyz=1 -> GAP z*y*x=id -> z=(YX)^-1  : CONSISTENT" )
print("  reading A needs paper xyz=1 -> GAP x*y*z=id -> z=(XY)^-1  : requires lam3^g=(XY)^-1 -> ",
      cj(lam[2],g)==Z_ben1)
print()
print("  ben1 cert's own declared workshop order (x,y,z):")
wx = [z2o(v) for v in b1['target']['workshop_xyz']]
print("    workshop_xyz == (lam3,lam2,lam1) :", wx==[lam[2],lam[1],lam[0]])
print("    => ben1 cert asserts  Xbar <-> lam3 = sigma_inf , Ybar <-> lam2 = sigma_1")
print("    => spec v1.1 asserts  Xbar <-> lam1 = sigma_0   (T-2)   ** DIFFERENT ASSIGNMENT **")
gb=[gg for gg in S9 if cj(lam[2],gg)==X and cj(lam[1],gg)==Y]
print("    ben1 conjugator (lam3->Xbar,lam2->Ybar) count:",len(gb)," =",o2z(gb[0]) if gb else None,
      " cert says (2,8,6,7,4,9,3) cycle")
print("    under ben1's assignment, m(gamma_0)=lam1^g' =", o2z(cj(lam[0],gb[0])),
      "  == Zbar_ben1 :", cj(lam[0],gb[0])==Z_ben1)
