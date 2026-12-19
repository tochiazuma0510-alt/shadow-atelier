#!/usr/bin/env python3
# fal_p2_calC_v2.py -- FALSIFIER, corrected bookkeeping.
# BelyiDB records ONE number field per computed Belyi map, so a Galois orbit of
# size k shows up as k members each carrying a degree-k field.
# Method under test = PILOT-2 spec v1 §3.3: Galois orbit of a dessin is contained
# in the orbit of its refined passport under <diagonal power maps, N_{S_d}(G)-fusion>.
# It is an UPPER bound; a refutation = a true orbit that does not fit inside a
# predicted one.  Focus case = predicted orbit of size 1 ("field of moduli = Q"),
# which is exactly the PILOT-2 target's configuration and is untested by CAL-A/B.
import os, re, itertools, collections, math
ROOT = r"C:\Users\81905\Desktop\shadow-atelier"
DB   = os.path.join(ROOT, "scratchpad", "BelyiDB_repo", "belyi_db")
MAXDEG = 7
OUT=[]
def say(*a):
    s=" ".join(str(x) for x in a); OUT.append(s); print(s,flush=True)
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
        _,mk,items=x
        if all(it[0]=="atom" and it[1].isdigit() for it in items) and len(items)==n and not mk:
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
def kdegrees(t):
    """{K index: degree} from the BaseFieldData declarations"""
    d={}
    for m in re.finditer(r"K(\d+)<[^>]*>\s*:=\s*([^;]*);",t):
        i=int(m.group(1)); rhs=m.group(2)
        if "RationalsAsNumberField" in rhs: d[i]=1
        elif "NumberField" in rhs:
            mm=re.search(r"RationalField\(\)\s*\|([^\]]*)\]",rhs)
            if mm:
                co=[c for c in mm.group(1).split(",") if c.strip()!=""]
                d[i]=len(co)-1
    return d
def fits(true_sizes,pred_sizes):
    """can the true orbits be packed into the predicted orbits (refinement)?"""
    true_sizes=sorted(true_sizes,reverse=True); pred=sorted(pred_sizes,reverse=True)
    def rec(ts,bins):
        if not ts: return True
        x=ts[0]
        for i,b in enumerate(bins):
            if b>=x:
                nb=list(bins); nb[i]-=x
                if rec(ts[1:],nb): return True
        return False
    return rec(true_sizes,list(pred))

rows=[]; skipped=[]; refut=[]
for d in sorted(os.listdir(DB),key=lambda s:(len(s),s)):
    dd=os.path.join(DB,d)
    if not os.path.isdir(dd): continue
    for fn in sorted(os.listdir(dd)):
        if not fn.endswith(".m"): continue
        t=strip_comments(open(os.path.join(dd,fn),encoding="utf-8",errors="replace").read())
        if "BelyiDBBaseFieldData" not in t: continue
        n=int(re.search(r"s`BelyiDBDegree\s*:=\s*(\d+);",t).group(1))
        if n>MAXDEG or n<2: continue
        siz=int(re.search(r"s`BelyiDBSize\s*:=\s*(\d+);",t).group(1))
        if siz<2: continue
        body=field_body(t,"BelyiDBPassport")
        if body is None: continue
        flat=perms_of(P(body).lst(),n)
        if len(flat)!=3*siz: skipped.append((fn,"passport",len(flat),siz)); continue
        mem=[tuple(flat[3*i:3*i+3]) for i in range(siz)]
        kd=kdegrees(t)
        degs=sorted(kd.values())
        if len(degs)!=siz: skipped.append((fn,"n_fields",len(degs),siz)); continue
        # a degree-k field carried by k members = one true Galois orbit of size k
        c=collections.Counter(degs); true_sizes=[]
        bad=False
        for k,v in c.items():
            if v % k: bad=True
            true_sizes += [k]*(v//k)
        if bad or sum(true_sizes)!=siz:
            skipped.append((fn,"degree pattern",degs,siz)); continue
        G=closure([mem[0][0],mem[0][1]],n)
        if len(G)>30000: skipped.append((fn,"G",len(G))); continue
        Gl=list(G); cls=[]; seen=set()
        for a in Gl:
            if a in seen: continue
            o=frozenset(conj(a,g) for g in Gl); seen|=set(o); cls.append(o)
        cls.sort(key=lambda cc:(order(next(iter(cc))),len(cc),sorted(cc)[0]))
        lab={}
        for i,cc in enumerate(cls):
            for z in cc: lab[z]=i
        Sn=list(itertools.permutations(range(n)))
        NG=[g for g in Sn if conj(mem[0][0],g) in G and conj(mem[0][1],g) in G]
        acts_gen=set()
        for g in NG:
            acts_gen.add(tuple(lab[conj(next(iter(cc)),g)] for cc in cls))
        N=1
        for cc in cls: N=N*order(next(iter(cc)))//math.gcd(N,order(next(iter(cc))))
        for k in range(1,N):
            if math.gcd(k,N)==1:
                acts_gen.add(tuple(lab[power(next(iter(cc)),k)] for cc in cls))
        acts={tuple(range(len(cls)))}; fr=list(acts); gens=list(acts_gen)
        while fr:
            nf=[]
            for a in fr:
                for g in gens:
                    b=tuple(g[a[i]] for i in range(len(cls)))
                    if b not in acts: acts.add(b); nf.append(b)
            fr=nf
        rps=[tuple(lab[v] for v in x) for x in mem]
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
                for j in idx.get(tuple(A[cc] for cc in r),[]): uni(i,j)
        for v in idx.values():
            for j in v[1:]: uni(v[0],j)
        pred=sorted(collections.Counter(find(i) for i in range(siz)).values())
        ok=fits(true_sizes,pred)
        rows.append((fn[:-2],n,siz,pred,sorted(true_sizes),ok))
        if not ok: refut.append(rows[-1])

say("SCANNED (degree<=%d, Size>=2, base field recorded):"%MAXDEG,len(rows))
say("CONSISTENT (true Galois orbits fit inside the predicted upper bound):",
    sum(1 for r in rows if r[5]),"/",len(rows))
say("REFUTATIONS of the method:",len(refut))
say("SHARP (predicted == true):",sum(1 for r in rows if r[3]==r[4]))
one=[r for r in rows if 1 in r[3]]
say("")
say("### the PILOT-2 configuration: entries where the method predicts an orbit of")
say("### size 1 (i.e. 'field of moduli = Q') for at least one member")
say("count:",len(one))
sharp1=[r for r in one if collections.Counter(r[3])[1] == collections.Counter(r[4])[1]]
say("of which the recorded base field really is Q for the same number of members:",
    len(sharp1))
for r in one[:25]:
    say("  %-42s d=%d size=%d predicted=%s true_orbits=%s %s"%(r[0],r[1],r[2],r[3],r[4],"OK" if r[5] else "REFUTED"))
say("")
say("--- refutations ---")
for r in refut[:20]: say("  ",r)
say("")
say("--- non-sharp (method conservative) ---")
k=0
for r in rows:
    if r[3]!=r[4]:
        say("  %-42s d=%d size=%d predicted=%s true=%s"%(r[0],r[1],r[2],r[3],r[4])); k+=1
    if k>=20: break
say("")
say("SKIPPED",len(skipped))
for s in skipped[:10]: say("  ",s)
open(os.path.join(ROOT,"scratchpad","fal_p2_calC_v2_out.txt"),"w",
     encoding="ascii",errors="replace").write("\n".join(OUT)+"\n")
