#!/usr/bin/env python3
"""CONNECT v1.1 -- producer archaeology, machine verification.

Author: mathematician (Opus 5), 2026-08-30.  All integer arithmetic.
Independent re-implementation of the GAP conventions read verbatim from
  search/week3-psl-common.g            (GF8*, MatToPermGF8)
  search/week3-battery-common.g        (MakeDn, MakeGn, AbstractProd)
  search/d972_dovetail_core_v2.g       (D972BuildBase / BlockRestrict / Can4 / ScanCalibrationBase)
  search/d972_b4_word_key_artifact_v1.g(B4WKsecond)
  scratchpad/pilot2_ben1_g1.g          (census X4/Y4/Z4 + conjugator)

Permutation convention here == GAP: p is a tuple with p[i] = image of i (0-based),
and gap(a,b) = "a then b", i.e. i^(ab) = (i^a)^b.
"""
import json, itertools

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
def prod(*ps):
    r=ID
    for p in ps: r=gap(r,p)
    return r
def cj(a,b): return prod(inv(b),a,b)          # a^b = b^-1 a b
def ctype(a):
    seen=[0]*9; t=[]
    for i in range(9):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=1; j=a[j]; l+=1
            t.append(l)
    return tuple(sorted(t,reverse=True))
def one2zero(v): return tuple(x-1 for x in v)
def zero2one(v): return [x+1 for x in v]

# ---------------------------------------------------------------- GF(8), verbatim from week3-psl-common.g
def gf8mul(a,b):                       # carryless mul then reduce by x^3+x+1
    r=0
    for i in range(3):
        if (b>>i)&1: r ^= a<<i
    for i in (5,4,3):
        if (r>>i)&1: r ^= 0b1011 << (i-3)
    return r
def gf8inv(a):
    for b in range(1,8):
        if gf8mul(a,b)==1: return b
    raise ValueError
assert gf8mul(2,2)==4 and gf8mul(4,2)==3          # CheckGF8: x^2=4, x^3=x+1=3

def mat_to_perm(M):
    """MatToPermGF8: P^1(GF8) with index 0 = infinity, index 1+u for u in 0..7 (0-based here)."""
    a,b = M[0]; c,d = M[1]
    im=[0]*9
    im[0] = 0 if c==0 else 1+gf8mul(a,gf8inv(c))
    for u in range(8):
        num = gf8mul(a,u)^b
        den = gf8mul(c,u)^d
        im[1+u] = 0 if den==0 else 1+gf8mul(num,gf8inv(den))
    return tuple(im)

print("="*78)
print("M1.  census (X4,Y4,Z4) rebuilt from the GF(8) marking  [d972 core L85-92 / ben1 L87-89]")
print("="*78)
S = mat_to_perm([[1,0],[1,1]])
T = mat_to_perm([[4,3],[1,5]])
W = gap(S, inv(T))                     # Wp := Sperm*Tperm^-1
X4 = gap(W,W)                          # X4 := Wp^2
Y4 = prod(inv(S), X4, S)               # Y4 := Sperm^-1*X4*Sperm
Z4 = inv(gap(X4,Y4))                   # ben1 L89 : Z4 := (X4*Y4)^-1        [GAP-native reading]
Zr = inv(gap(Y4,X4))                   # d972 core L205: zElt := AbstractProd([x,y])^-1 = (y*x)^-1
b1 = json.load(open(R+'search/certs/pilot2_ben1_hyperbolic_v1_20260829.json', encoding='utf-8'))
cX,cY,cZ = (one2zero(v) for v in b1['target']['census_X4_Y4_Z4'])
print("  rebuilt X4 =", zero2one(X4), " cert:", zero2one(cX), " MATCH:", X4==cX)
print("  rebuilt Y4 =", zero2one(Y4), " cert:", zero2one(cY), " MATCH:", Y4==cY)
print("  rebuilt Z4 =", zero2one(Z4), " cert:", zero2one(cZ), " MATCH:", Z4==cZ)
print("  orders     =", [next(n for n in range(1,10) if pw(p,n)==ID) for p in (X4,Y4,Z4)])
print("  Zrev = (Y4*X4)^-1 =", zero2one(Zr), "   Zrev == Z4 :", Zr==Z4)
print("  X4*Y4*Z4 == id (GAP)          :", prod(X4,Y4,Z4)==ID)
print("  Zrev*Y4*X4 == id (GAP)        :", prod(Zr,Y4,X4)==ID, "  <= the AbstractProd relator")
print("  cycle type of Zrev            :", ctype(Zr))

print()
print("="*78)
print("M2.  which geometric loop is x4 ?   (lam1,lam2,lam3)=(sig_0,sig_1,sig_inf) from BelyiDB")
print("="*78)
lam = [one2zero(v) for v in b1['target']['sigma_a_sigma_b_sigma_c']]
L1,L2,L3 = lam
wsx,wsy,wsz = (one2zero(v) for v in b1['target']['workshop_xyz'])
print("  lam1(sig_0)=",zero2one(L1)," lam2(sig_1)=",zero2one(L2)," lam3(sig_inf)=",zero2one(L3))
print("  ben1 workshop (x,y,z) = (lam3,lam2,lam1) :", (wsx,wsy,wsz)==(L3,L2,L1))
print("  lam3*lam2*lam1 == id (GAP stored relator) :", prod(L3,L2,L1)==ID)
print("  lam1*lam2*lam3 == id                      :", prod(L1,L2,L3)==ID)
S9 = list(map(tuple, itertools.permutations(range(9))))
def conjugators(src, tgt):
    return [c for c in S9 if all(cj(s,c)==t for s,t in zip(src,tgt))]
tests = [
  ("(lam3,lam2)->(X4,Y4)   [ben1 / GAP-native hom reading, x ~ sigma_inf]", (L3,L2), (X4,Y4)),
  ("(lam1,lam2)->(X4,Y4)   [AbstractProd anti-hom reading, x ~ sigma_0  ]", (L1,L2), (X4,Y4)),
  ("(lam2,lam1)->(X4,Y4)", (L2,L1), (X4,Y4)),
  ("(lam2,lam3)->(X4,Y4)", (L2,L3), (X4,Y4)),
  ("(lam1,lam3)->(X4,Y4)", (L1,L3), (X4,Y4)),
  ("(lam3,lam1)->(X4,Y4)", (L3,L1), (X4,Y4)),
]
for name, src, tgt in tests:
    cs = conjugators(src,tgt)
    extra=""
    if cs:
        c=cs[0]
        extra = "  c=%s  third: lam_other^c = %s" % (zero2one(c), "")
    print("  %-70s : %d conjugator(s)%s" % (name, len(cs), extra))
cW = conjugators((L3,L2),(X4,Y4))
if cW:
    print("  ben1 reported conjugator_c_image_list =", b1['part_G1_group_layer']['unique_conjugator_c_image_list'],
          "  rebuilt:", zero2one(cW[0]), " MATCH:", zero2one(cW[0])==b1['part_G1_group_layer']['unique_conjugator_c_image_list'])
cA = conjugators((L1,L2),(X4,Y4))
if cA:
    c=cA[0]
    print("  anti-hom conjugator c' =", zero2one(c), "  ; (lam3)^c' =", zero2one(cj(L3,c)),
          " == Zrev :", cj(L3,c)==Zr, " == Z4 :", cj(L3,c)==Z4)

print()
print("="*78)
print("M3.  the (star) equation from the producer:  pi * Ybar^chi * pi^-1 = rho^-1 Ybar rho")
print("="*78)
art = json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json', encoding='utf-8'))
rec = json.load(open(R+'search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json', encoding='utf-8'))
keys=[r[1] for r in art['rows']]
Ms=[k[0] for k in keys]; D27=[k[1] for k in keys]; PI=[one2zero(k[2]) for k in keys]
cand={c['candidate_id']:set(c['row_indices']) for c in rec['finite_index3_census']['nonnormal_candidates']}
N09,N12=cand['IDX3-NN-09'],cand['IDX3-NN-12']
pi_by_m={}
for i,(m,p) in enumerate(zip(Ms,PI)): pi_by_m.setdefault(m,set()).add(p)
charm=sorted(pi_by_m)
# label map L : branch labels Z/9 -> census labels, pinned by  L^-1 SH L = X4  and  L^-1 INV L = RMIR
SH  = tuple((j+1)%9 for j in range(9))
INV = tuple((-j)%9 for j in range(9))
RM  = [p for p in S9 if cj(X4,p)==inv(X4) and cj(Y4,p)==inv(Y4)]
assert len(RM)==1
RMIR=RM[0]
Ls=[p for p in S9 if cj(SH,p)==X4]
Lboth=[p for p in Ls if cj(INV,p)==RMIR]
print("  #L with SH^L = X4 :", len(Ls), " ; adding INV^L = RMIR :", len(Lboth))
Lab=Lboth[0]
print("  L (1-based) =", zero2one(Lab), "   RMIR =", zero2one(RMIR))
print("  Y_geom = Ybar pulled back to branch labels =", zero2one(cj(Y4,inv(Lab))))

def rho_of(chi,e0):
    """Lemma BR: sigma(s_j) = s_{chi*j - e0}.  rho on branch labels, then to census labels."""
    r = tuple((chi*j - e0) % 9 for j in range(9))
    return cj(r, Lab)

print()
print("  orientation test, all 12 layers x all 9 e0 :")
print("   m  chi | e0:  0    1    2    3    4    5    6    7    8    (hits of pi in pi_m)")
for m in charm:
    chi=(2*m+1)%9
    rowA=[];rowB=[]
    for e0 in range(9):
        rho=rho_of(chi,e0)
        # (star):  pi Y^chi pi^-1 = rho^-1 Y rho    ->   pi in { g : Y^{chi,g^-1} = Y^rho }
        hitsB=[p for p in pi_by_m[m] if prod(p,pw(Y4,chi),inv(p))==cj(Y4,rho)]
        # naive reading A:  pi^-1 Y^chi pi = rho^-1 Y rho
        hitsA=[p for p in pi_by_m[m] if prod(inv(p),pw(Y4,chi),p)==cj(Y4,rho)]
        rowA.append(len(hitsA)); rowB.append(len(hitsB))
    print("  %2d  %d  | A:%s" % (m,chi," ".join("%4d"%v for v in rowA)))
    print("        | B:%s" % (" ".join("%4d"%v for v in rowB),))

print()
print("  monomial layers: the a that reading B (star) returns, per e0")
famB={a:prod(pw(X4,a),pw(Y4,-a)) for a in range(9)}
inv_famB={v:k for k,v in famB.items()}
for m in [0,8,9,17]:
    chi=(2*m+1)%9
    outB=[];outA=[]
    for e0 in range(9):
        rho=rho_of(chi,e0)
        hb=[p for p in pi_by_m[m] if prod(p,pw(Y4,chi),inv(p))==cj(Y4,rho)]
        ha=[p for p in pi_by_m[m] if prod(inv(p),pw(Y4,chi),p)==cj(Y4,rho)]
        outB.append(inv_famB.get(hb[0],'?') if len(hb)==1 else ('x%d'%len(hb)))
        outA.append(inv_famB.get(ha[0],'?') if len(ha)==1 else ('x%d'%len(ha)))
    print("   m=%2d  readingB a(e0)= %s" % (m,outB))
    print("         readingA a(e0)= %s" % (outA,))

print()
print("  coset statement:  pi in X4^{e0} <Y4>  (reading B)   vs   <Y4> X4^{-e0}  (reading A)")
for e0 in range(9):
    cosB=set(prod(pw(X4,e0),pw(Y4,d)) for d in range(9))
    cosA=set(prod(pw(Y4,d),pw(X4,-e0)) for d in range(9))
    hb=cosB & pi_by_m[9]; ha=cosA & pi_by_m[9]
    print("   e0=%d  |X4^e0<Y4> cap pi_9| = %d  (a=%s) ;  |<Y4>X4^-e0 cap pi_9| = %d"
          % (e0,len(hb),[inv_famB.get(x,'?') for x in hb],len(ha)))

print()
print("="*78)
print("M4.  can census membership decide the orientation?   (mirror image of the falsifier's Phi)")
print("="*78)
for e0 in range(1,9):
    a_plus  = e0 % 9
    a_minus = (-e0) % 9
    rows_p = [i for i in range(len(keys)) if Ms[i]==9 and PI[i]==famB[a_plus]]
    rows_m = [i for i in range(len(keys)) if Ms[i]==9 and PI[i]==famB[a_minus]]
    print("   e0=%d : rows with a=+e0 : %d   rows with a=-e0 : %d   -> both exist, census is blind"
          % (e0,len(rows_p),len(rows_m)))

print()
print("="*78)
print("M5.  DC-16 replacement : layers where L -> L o SH^b actually moves rho")
print("="*78)
for m in charm:
    chi=(2*m+1)%9
    moved=0
    for b in range(1,9):
        Lb=gap(tuple((j+b)%9 for j in range(9)),Lab)     # L o SH^b
        r0=cj(tuple((chi*j)%9 for j in range(9)),Lab)
        rb=cj(tuple((chi*j)%9 for j in range(9)),Lb)
        if r0!=rb: moved+=1
    print("   m=%2d chi=%d : L-shift moves rho for %d of 8 shifts   %s"
          % (m,chi,moved,"<-- USABLE" if moved>0 else "<-- no-op, unusable as a control"))

print()
print("="*78)
print("M6.  e0 mod 3 at p=19 for every choice of the prime above 19 (= every zeta9 image)")
print("="*78)
p=19
zetas=[z for z in range(1,p) if pow(z,9,p)==1 and pow(z,3,p)!=1]
c0=2*2   # [c0]_3 = [2]^2 ; only c0 mod cubes matters for e0 mod 3
print("  order-9 elements of F_19^* :",zetas)
for z in zetas:
    val=pow(c0,(p-1)//9,p)
    e0=next(e for e in range(9) if pow(z,e,p)==val)
    print("   zeta9bar=%2d :  c0^2 mod 19 = %2d  ->  e0 = %d ,  e0 mod 3 = %d" % (z,val,e0,e0%3))
udih=pow(2,-7,p)
print("  u_dih = 2^-7 mod 19 =",udih)
for z in zetas:
    val=pow(udih,(p-1)//9,p)
    ed=next(e for e in range(9) if pow(z,e,p)==val)
    print("   zeta9bar=%2d :  u_dih^2 mod 19 = %2d  ->  e_dih = %d , mod 3 = %d" % (z,val,ed,ed%3))
