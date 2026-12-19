#!/usr/bin/env python3
"""CONNECT v1.2 -- DIR (Lemma EQ direction) pin, DC-21, CONT-2, word-order.
Author: mathematician (Opus 5), 2026-08-30.  Exact integer arithmetic only.
Independent of scratchpad/fal_c2_*.py (own permutation layer, own GF(8)).
Convention: p is a tuple with p[i] = image of i (0-based); gap(a,b) = "a then b".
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
def cj(a,b): return prod(inv(b),a,b)
def one2zero(v): return tuple(x-1 for x in v)
def zero2one(v): return [x+1 for x in v]

def gf8mul(a,b):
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
def mat_to_perm(M):
    a,b=M[0]; c,d=M[1]
    im=[0]*9
    im[0]=0 if c==0 else 1+gf8mul(a,gf8inv(c))
    for u in range(8):
        num=gf8mul(a,u)^b; den=gf8mul(c,u)^d
        im[1+u]=0 if den==0 else 1+gf8mul(num,gf8inv(den))
    return tuple(im)

S=mat_to_perm([[1,0],[1,1]]); T=mat_to_perm([[4,3],[1,5]])
W=gap(S,inv(T)); X4=gap(W,W); Y4=prod(inv(S),X4,S)
Z4=inv(gap(X4,Y4)); ZC=inv(gap(Y4,X4))

art=json.load(open(R+'search/certs/d972_b4_word_key_artifact_v1_20260816.json',encoding='utf-8'))
keys=[r[1] for r in art['rows']]
Ms=[k[0] for k in keys]; PI=[one2zero(k[2]) for k in keys]
pim={}
for m,p in zip(Ms,PI): pim.setdefault(m,set()).add(p)
charm=sorted(pim)

S9=list(map(tuple,itertools.permutations(range(9))))
SH=tuple((j+1)%9 for j in range(9)); INV=tuple((-j)%9 for j in range(9))
RMIR=[p for p in S9 if cj(X4,p)==inv(X4) and cj(Y4,p)==inv(Y4)][0]
LAB=[p for p in S9 if cj(SH,p)==X4 and cj(INV,p)==RMIR][0]
famB={a:prod(pw(X4,a),pw(Y4,-a)) for a in range(9)}
ifam={v:k for k,v in famB.items()}

print("="*78)
print("D1.  DIR is pinned by sigma(x)=x^chi  -- NON-CIRCULAR form (C1)")
print("="*78)
print("  rho on branch labels (Lemma BR) :  j -> chi*j - e0")
print("  dir1 : m(sigma g) = rho^-1 m(g) rho     dir2 : m(sigma g) = rho m(g) rho^-1")
print("  the test is on the EXPLICIT rho, then sigma(x)=x^chi selects.  e0 drops out.")
print()
print("  chi | rho^-1 SH rho | rho SH rho^-1 | SH^chi | dir1 ok | dir2 ok | verdict")
for chi in [1,2,4,5,7,8]:
    ok1=set(); ok2=set(); v1=set(); v2=set()
    for e0 in range(9):
        rl=tuple((chi*j-e0)%9 for j in range(9))
        c1=cj(SH,rl)          # rho^-1 SH rho
        c2=prod(rl,SH,inv(rl))# rho SH rho^-1
        v1.add(next(k for k in range(9) if pw(SH,k)==c1))
        v2.add(next(k for k in range(9) if pw(SH,k)==c2))
        ok1.add(c1==pw(SH,chi)); ok2.add(c2==pw(SH,chi))
    chinv=pow(chi,-1,9)
    print("   %d  |    SH^%s      |    SH^%s      |  SH^%d  |  %-5s  |  %-5s  | %s"
          %(chi,sorted(v1),sorted(v2),chi,ok1=={True},ok2=={True},
            "dir1 only" if ok1=={True} and ok2=={False} else ("VACUOUS (chi=chi^-1)" if chi==chinv else "??")))
print()
print("  => dir1 for every chi ; dir2 only when chi == chi^-1 (chi = +-1 mod 9).")
print("  => at the MEASUREMENT primes p=19,37,73 (chi=1) the test is VACUOUS.")
print("  joint-flip check: (rho -> rho^-1) together with (dir1 -> dir2) is a no-op:")
for chi in [2,5]:
    for e0 in [3]:
        rl=tuple((chi*j-e0)%9 for j in range(9))
        lhs=cj(SH,rl); rhs=prod(inv(rl),SH,rl)
        print("    chi=%d e0=%d : dir1 with rho == dir2 with rho^-1 : %s" % (chi,e0,lhs==rhs))

print()
print("="*78)
print("D2.  what the two DIR give for a  (C1: the sign carrier)")
print("="*78)
def a_of(chi,e0,direction,reading):
    rl=tuple((chi*j-e0)%9 for j in range(9))
    rho=cj(rl,LAB)
    tw = cj(Y4,rho) if direction==1 else prod(rho,Y4,inv(rho))
    if reading=='B': sol=[p for p in pim[m] if prod(p,pw(Y4,chi),inv(p))==tw]
    else:            sol=[p for p in pim[m] if prod(inv(p),pw(Y4,chi),p)==tw]
    if len(sol)!=1: return ('x%d'%len(sol))
    return ifam.get(sol[0],'nonmono')
for m in [0,9]:
    chi=(2*m+1)%9
    print("  m=%2d chi=%d  B.dir1 a(e0) = %s" % (m,chi,[a_of(chi,e,1,'B') for e in range(9)]))
    print("            B.dir2 a(e0) = %s" % ([a_of(chi,e,2,'B') for e in range(9)],))
    print("            A.dir1 a(e0) = %s" % ([a_of(chi,e,1,'A') for e in range(9)],))
    print("            A.dir2 a(e0) = %s" % ([a_of(chi,e,2,'A') for e in range(9)],))

print()
print("="*78)
print("D3.  DC-21 : at chi != +-1, dir2 must give ZERO census hits (C2)")
print("="*78)
print("   m  chi | B.dir1 cells with 1 hit /9 | B.dir2 cells with 1 hit /9 | B.dir2 zero-hit /9")
for m in charm:
    chi=(2*m+1)%9
    h1=h2=z2=0
    for e0 in range(9):
        rl=tuple((chi*j-e0)%9 for j in range(9))
        rho=cj(rl,LAB)
        t1=cj(Y4,rho); t2=prod(rho,Y4,inv(rho))
        s1=[p for p in pim[m] if prod(p,pw(Y4,chi),inv(p))==t1]
        s2=[p for p in pim[m] if prod(p,pw(Y4,chi),inv(p))==t2]
        h1+= (len(s1)==1); h2+= (len(s2)==1); z2+= (len(s2)==0)
    tag = "  <-- DC-21 USABLE" if z2==9 else ("  <-- vacuous (chi=+-1)" if h2==9 else "")
    print("  %2d   %d  |          %d/9              |          %d/9              |       %d/9 %s"%(m,chi,h1,h2,z2,tag))

print()
print("="*78)
print("D4.  CONT-2 : conjugate embedding zeta9 -> zeta9^-1  (C5)")
print("="*78)
LABc=[p for p in S9 if cj(inv(SH),p)==X4 and cj(INV,p)==RMIR][0]
print("  L  (standard, SH^L = Xbar)      =",zero2one(LAB))
print("  L' (conjugate, (SH^-1)^L' = Xbar)=",zero2one(LABc))
def a_frame(m,chi,e0,lab,sh):
    rl=tuple((chi*j-e0)%9 for j in range(9))     # in the frame where 'sh' is the shift
    rho=cj(rl,lab)
    sol=[p for p in pim[m] if prod(p,pw(Y4,chi),inv(p))==cj(Y4,rho)]
    return ifam.get(sol[0],'nonmono') if len(sol)==1 else 'x%d'%len(sol)
for m in [0,9]:
    chi=(2*m+1)%9
    std=[a_frame(m,chi,e,LAB,SH) for e in range(9)]
    both=[a_frame(m,chi,(-e)%9,LABc,inv(SH)) for e in range(9)]
    onlyL=[a_frame(m,chi,e,LABc,inv(SH)) for e in range(9)]
    print("  m=%2d  a(std, e0)                 = %s"%(m,std))
    print("        a(both flipped: L' , -e0)   = %s   INVARIANT: %s"%(both,both==std))
    print("        a(L' only, e0 kept)         = %s   -> one-sided flip INVERTS a"%(onlyL,))

print()
print("="*78)
print("D5.  cert word order (C8) : is the stored word a GAP-order or paper-order word?")
print("="*78)
rows=art['rows']
def ev_gap(word):
    r=ID
    for g in word: r=gap(r, X4 if g==1 else (inv(X4) if g==-1 else (Y4 if g==2 else inv(Y4))))
    return r
def ev_rev(word):
    r=ID
    for g in reversed(word): r=gap(r, X4 if g==1 else (inv(X4) if g==-1 else (Y4 if g==2 else inv(Y4))))
    return r
okg=okr=0
for r in rows:
    m,key,word=r[0],r[1],r[2]
    p=one2zero(key[2])
    okg+= (ev_gap(word)==p); okr+= (ev_rev(word)==p)
print("  pi == evaluate(word) with GAP order  g1*g2*...*gn : %d / %d" % (okg,len(rows)))
print("  pi == evaluate(word) reversed        gn*...*g1    : %d / %d" % (okr,len(rows)))
print("  => the cert's `word` field is a GAP-order word (NOT the paper order of W-3).")
print("     digest self-check: frozen_tuple_sha256 present :", 'frozen_tuple_sha256' in art)

print()
print("="*78)
print("D6.  C9 : week3-psl-common.g PU-F3 asserts Z*Y*X = id and calls it 'XYZ=1'")
print("="*78)
src=open(R+"search/week3-psl-common.g",encoding='utf-8').read().split("\n")
print("  L289: %s" % src[288].strip())
print("  L292: %s" % src[291].strip())
print("  => the PSL window framework uses the reversal relator (paper xyz=1 -> GAP Z*Y*X=id),")
print("     i.e. the SAME convention as the census z=(Y*X)^-1.  ben1's Z4=(X4*Y4)^-1 is the outlier.")
print("  check on the census pair : ZC*Y4*X4 == id :", prod(ZC,Y4,X4)==ID,
      " ; Z4*Y4*X4 == id :", prod(Z4,Y4,X4)==ID)
