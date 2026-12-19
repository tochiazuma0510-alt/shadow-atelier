#!/usr/bin/env python3
# fal_p2_calC_v1.py -- FALSIFIER: the calibration the PILOT-2 spec does NOT have.
#
# The spec's field-of-moduli method (v1 §3.3) predicts the Galois orbits of the
# dessins in a passport as the orbits of  <diagonal power maps>  on refined
# passports, modulo the fusion induced by N_{S_d}(G).  CAL-A (Size=1) cannot
# falsify it and CAL-B has trivial fusion.  BelyiDB ships 773 entries with
# Size>=2 AND a computed base field -- i.e. 773 instances with a KNOWN answer.
#
# Test: multiset of predicted Galois-orbit sizes  vs  multiset of the degrees of
# the recorded base fields (one number field per computed Belyi map).
# A predicted orbit STRICTLY SMALLER than a true field degree refutes the method.
import os, re, itertools, collections
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
DB   = os.path.join(ROOT, "scratchpad", "BelyiDB_repo", "belyi_db")
MAXDEG = 7
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s, flush=True)

# ---- minimal magma-ish reader (same recursive parser as fal_p2_group_v1) ----
def strip_comments(t):
    o=[];i=0
    while i<len(t):
        if t.startswith("/*",i):
            j=t.find("*/",i+2); i=(len(t) if j<0 else j+2)
        else: o.append(t[i]); i+=1
    return "".join(o)
class P:
    def __init__(s,t): s.t=t; s.i=0
    def ws(s):
        while s.i<len(s.t) and s.t[s.i] in " \t\r\n": s.i+=1
    def lst(s):
        s.ws(); marked=False
        if s.t[s.i]=="\\": marked=True; s.i+=1; s.ws()
        assert s.t[s.i]=="["
        s.i+=1; items=[]
        while True:
            s.ws(); c=s.t[s.i]
            if c=="]": s.i+=1; break
            if c==",": s.i+=1; continue
            if c in "[\\": items.append(s.lst()); continue
            d=0;j=s.i
            while j<len(s.t):
                ch=s.t[j]
                if ch=="<": d+=1
                elif ch==">": d-=1
                elif d==0 and ch in ",][\\": break
                j+=1
            a=s.t[s.i:j].strip(); s.i=j
            if a: items.append(("atom",a))
        return ("list",marked,items)
def field_body(t,name):
    key="s`"+name+" :="
    if key not in t: return None
    i=t.index(key)+len(key); d=0; j=i
    while j<len(t):
        c=t[j]
        if c in "[<": d+=1
        elif c in "]>": d-=1
        elif c==";" and d==0: break
        j+=1
    return t[i:j]
def perms_of(node,n):
    res=[]
    def walk(x):
        _,marked,items=x
        ints=all(it[0]=="atom" and it[1].isdigit() for it in items)
        if ints and len(items)==n and not marked:
            res.append(tuple(int(it[1])-1 for it in items))
        for it in items:
            if it[0]=="list": walk(it)
    walk(node); return res

def mul(a,b): return tuple(b[a[i]] for i in range(len(a)))
def inv(a):
    r=[0]*len(a)
    for i,x in enumerate(a): r[x]=i
    return tuple(r)
def conj(a,g):
    gi=inv(g); return tuple(g[a[gi[i]]] for i in range(len(a)))
def order(a):
    idd=tuple(range(len(a))); n,x=1,a
    while x!=idd: x=mul(x,a); n+=1
    return n
def closure(gens,n):
    idd=tuple(range(n)); S={idd}; fr=[idd]
    while fr:
        nf=[]
        for a in fr:
            for g in gens:
                b=mul(a,g)
                if b not in S: S.add(b); nf.append(b)
        fr=nf
    return S
def power(a,k):
    r=tuple(range(len(a)))
    for _ in range(k): r=mul(r,a)
    return r

def field_degrees(t):
    """degree of every base field K_i in the BaseFieldData block"""
    degs=[]
    for m in re.finditer(r"K(\d+)<[^>]*>\s*:=\s*([^;]*);", t):
        rhs=m.group(2)
        if "RationalsAsNumberField" in rhs: degs.append(1)
        elif "NumberField" in rhs:
            mm=re.search(r"RationalField\(\)\s*\|([^\]]*)\]", rhs)
            if mm:
                co=[c for c in mm.group(1).split(",") if c.strip()!=""]
                degs.append(len(co)-1)
            else: degs.append(None)
        # 'K1<nu1> := K1;' re-declarations carry no info
    return degs

results=[]; refuted=[]; skipped=[]
for d in sorted(os.listdir(DB), key=lambda s:(len(s),s)):
    dd=os.path.join(DB,d)
    if not os.path.isdir(dd): continue
    for fn in sorted(os.listdir(dd)):
        if not fn.endswith(".m"): continue
        t=strip_comments(open(os.path.join(dd,fn),encoding="utf-8",errors="replace").read())
        if "BelyiDBBaseFieldData" not in t: continue
        m=re.search(r"s`BelyiDBDegree\s*:=\s*(\d+);",t); n=int(m.group(1))
        if n>MAXDEG or n<2: continue
        siz=int(re.search(r"s`BelyiDBSize\s*:=\s*(\d+);",t).group(1))
        if siz<2: continue
        body=field_body(t,"BelyiDBPassport")
        if body is None: continue
        flat=perms_of(P(body).lst(),n)
        if len(flat)!=3*siz: skipped.append((fn,"passport parse",len(flat))); continue
        mem=[tuple(flat[3*i:3*i+3]) for i in range(siz)]
        degs=sorted(x for x in field_degrees(t) if x is not None)
        # dedupe: each field is declared twice (base-field block + maps block)
        cnt=collections.Counter(degs)
        degs=sorted(sum([[k]*(v//2) for k,v in cnt.items()],[]))
        if sum(degs)!=siz: skipped.append((fn,"field-degree bookkeeping",degs,siz)); continue
        G=closure([mem[0][0],mem[0][1]],n)
        if len(G)>20000: skipped.append((fn,"group too big",len(G))); continue
        Gl=list(G)
        # conjugacy classes of G, canonically labelled by (order, sorted orbit key)
        cls=[]; seen=set()
        for a in Gl:
            if a in seen: continue
            o=frozenset(conj(a,g) for g in Gl); seen|=set(o); cls.append(o)
        cls.sort(key=lambda c: (order(next(iter(c))), len(c), sorted(c)[0]))
        lab={}
        for i,c in enumerate(cls):
            for z in c: lab[z]=i
        def rp(tr): return tuple(lab[v] for v in tr)
        # N_{S_n}(G): brute force
        Sn=list(itertools.permutations(range(n)))
        if len(Sn)>200000: skipped.append((fn,"S_n too big",n)); continue
        NG=[g for g in Sn if conj(mem[0][0],g) in G and conj(mem[0][1],g) in G]
        # induced permutation of class labels by each normaliser element
        fus=set()
        for g in NG:
            fus.add(tuple(lab[conj(next(iter(c)),g)] for c in cls))
        # diagonal power maps on class labels
        N=1
        for c in cls: N=N*order(next(iter(c)))//__import__("math").gcd(N,order(next(iter(c))))
        pmaps=set()
        for k in range(1,N):
            if __import__("math").gcd(k,N)!=1: continue
            pmaps.add(tuple(lab[power(next(iter(c)),k)] for c in cls))
        # group generated by fusion and power maps, acting on class labels
        acts={tuple(range(len(cls)))}
        fr=list(acts)
        gens=list(fus|pmaps)
        while fr:
            nf=[]
            for a in fr:
                for g in gens:
                    b=tuple(g[a[i]] for i in range(len(cls)))
                    if b not in acts: acts.add(b); nf.append(b)
            fr=nf
        # predicted Galois orbits on the members, via rp orbits
        rps=[rp(x) for x in mem]
        idx={}
        for i,r in enumerate(rps): idx.setdefault(r,[]).append(i)
        parent=list(range(siz))
        def find(a):
            while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
            return a
        def uni(a,b):
            a,b=find(a),find(b)
            if a!=b: parent[a]=b
        for i,r in enumerate(rps):
            for A in acts:
                r2=tuple(A[c] for c in r)
                for j in idx.get(r2,[]): uni(i,j)
        # members sharing a refined passport are also merged (cannot be separated)
        for v in idx.values():
            for j in v[1:]: uni(v[0],j)
        orb=collections.Counter(find(i) for i in range(siz))
        pred=sorted(orb.values())
        ok = (pred==degs)
        cons = all(p>=q for p,q in zip(pred,degs)) if len(pred)==len(degs) else None
        results.append((fn[:-2],n,siz,pred,degs,ok))
        if not ok and sum(pred)==sum(degs):
            # a predicted orbit strictly finer than the truth = refutation
            if len(pred)>len(degs): refuted.append((fn[:-2],n,siz,pred,degs))

say("SCANNED (degree<=%d, Size>=2, base field present):"%MAXDEG, len(results))
say("EXACT_MATCH  predicted-orbit-sizes == recorded-field-degrees:",
    sum(1 for r in results if r[5]), "/", len(results))
say("MISMATCH:", sum(1 for r in results if not r[5]))
say("REFUTATIONS (prediction strictly finer than truth = method WRONG):", len(refuted))
say("SKIPPED:", len(skipped))
say("")
say("--- mismatches (first 30) ---")
k=0
for nm,n,siz,pred,degs,ok in results:
    if ok: continue
    say("  %-42s d=%d size=%d predicted=%s  truth=%s" % (nm,n,siz,pred,degs)); k+=1
    if k>=30: break
say("")
say("--- refutations ---")
for r in refuted[:30]: say("  ",r)
say("")
say("--- a sample of exact matches with NON-trivial fusion collapse ---")
k=0
for nm,n,siz,pred,degs,ok in results:
    if ok and 1 in pred and max(pred)>1:
        say("  %-42s d=%d size=%d predicted=%s truth=%s" % (nm,n,siz,pred,degs)); k+=1
    if k>=15: break
say("")
say("--- skipped reasons (first 15) ---")
for s in skipped[:15]: say("  ",s)
open(os.path.join(ROOT,"scratchpad","fal_p2_calC_v1_out.txt"),"w",
     encoding="ascii",errors="replace").write("\n".join(OUT)+"\n")
