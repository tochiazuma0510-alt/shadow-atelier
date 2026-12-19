#!/usr/bin/env python3
"""Independent finite-UT3 checker for the R07 gate; no producer import."""
from __future__ import annotations
import copy, hashlib, json, sys
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[1]; MOD=3
SCHEMA="d972-r07-neumann-fox-group-like-gate/v2"; SELF=SCHEMA+"/selftest"
SELF_LINE="R07_NEUMANN_FOX_GROUP_LIKE_GATE_V2_CHECKER_SELFTEST_PASS"; TERM="R07_NEUMANN_FOX_GROUP_LIKE_GATE_V2_CHECKER_TERMINAL"
MUTATIONS=("task192_word","fox_sign","pair_uv","pair_coefficient","conjugation_order","operator_power_order","nilpotence_cutoff","neumann_sign","endpoint_factor_order","support_coefficient","support_deletion","basis_element","counit","rung_map","upstream_digest","terminal","resource_terminal","input_digest","compatibility_digest")
class CheckError(RuntimeError): pass
def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def sha(x): return hashlib.sha256(canon(x)).hexdigest()
def eid(x):
    z=tuple(int(a)%3 for a in x)
    if len(z)!=3:raise CheckError("element id")
    return z
def prod(x,y):
    a,b,c=x;aa,bb,cc=y;return ((a+aa)%3,(b+bb)%3,(c+cc+a*bb)%3)
def inv(x):
    a,b,c=x;return ((-a)%3,(-b)%3,(-c+a*b)%3)
def payload():
    roster=[[a,b,c] for a in range(3) for b in range(3) for c in range(3)]
    return {"schema":"ut3-f3/v1","roster":roster,"identity":[0,0,0],"generators":{"x":[1,0,0],"y":[0,1,0]},"multiplication":[{"left":list(x),"right":list(y),"product":list(prod(eid(x),eid(y)))} for x in roster for y in roster],"inverse":[{"element":list(x),"inverse":list(inv(eid(x)))} for x in roster]}
class Q:
    def __init__(self,p):
        if p.get("schema")!="ut3-f3/v1" or len(p.get("roster",[]))!=27:raise CheckError("quotient roster")
        self.p=p;self.R=tuple(eid(x) for x in p["roster"]);self.I=eid(p["identity"]);self.G={k:eid(p["generators"][k]) for k in ("x","y")};self.T={}
        for row in p.get("multiplication",[]):
            x,y,z=eid(row["left"]),eid(row["right"]),eid(row["product"])
            if (x,y) in self.T:raise CheckError("table duplicate")
            self.T[x,y]=z
        self.V={eid(row["element"]):eid(row["inverse"]) for row in p.get("inverse",[])}
        if len(self.T)!=729 or len(self.V)!=27:raise CheckError("table completeness")
        self.audit()
    def m(self,x,y):return self.T[x,y]
    def i(self,x):return self.V[x]
    def c(self,x,y):return self.m(self.m(x,y),self.i(x))
    def w(self,w):
        z=self.I
        for a in w:
            g=self.G["x" if abs(int(a))==1 else "y"];z=self.m(z,self.i(g) if int(a)<0 else g)
        return z
    def audit(self):
        if self.I not in self.R:raise CheckError("identity")
        for x in self.R:
            if self.m(self.I,x)!=x or self.m(x,self.I)!=x or self.m(x,self.i(x))!=self.I or self.m(self.i(x),x)!=self.I or self.m(self.m(x,x),x)!=self.I:raise CheckError("group law")
        for x in self.R:
            for y in self.R:
                for z in self.R:
                    if self.m(self.m(x,y),z)!=self.m(x,self.m(y,z)):raise CheckError("associativity")
    def td(self):return sha({"schema":self.p["schema"],"roster":self.p["roster"],"identity":self.p["identity"],"generators":self.p["generators"],"multiplication":self.p["multiplication"],"inverse":self.p["inverse"]})
def norm(a):
    z={}
    for k,v in a.items():
        v=int(v)%3
        if v:z[k]=(z.get(k,0)+v)%3
    return {k:z[k] for k in sorted(z) if z[k]}
def add(a,b,s=1):
    z=dict(a)
    for k,v in b.items():
        n=(z.get(k,0)+s*v)%3
        if n:z[k]=n
        else:z.pop(k,None)
    return norm(z)
def gm(a,b,q):
    z={}
    for x,c in a.items():
        for y,d in b.items():z[q.m(x,y)]=(z.get(q.m(x,y),0)+c*d)%3
    return norm(z)
def basis(x):return {x:1}
def enc(a):return [{"basis":list(k),"coefficient":v} for k,v in sorted(norm(a).items())]
def fox(w,q):
    a={"x":{},"y":{}};p=q.I
    for raw in w:
        i=int(raw);k="x" if abs(i)==1 else "y";g=q.G[k];t=p if i>0 else q.m(p,q.i(g));a[k]=add(a[k],basis(t),1 if i>0 else -1);p=q.m(p,g if i>0 else q.i(g))
    return a
def end(a,q):
    z={}
    for k in ("x","y"):z=add(z,gm(a[k],basis(q.G[k]),q));z=add(z,a[k],-1)
    return z
def conj(a,x,q):
    z={}
    for k,v in a.items():z[q.c(x,k)]=(z.get(q.c(x,k),0)+v)%3
    return norm(z)
def transport(a,w,q):
    x=q.w(w);o={"x":{},"y":{}}
    for k,g in (("x",[1]),("y",[2])):
        d=fox(list(w)+g+[-i for i in reversed(tuple(w))],q);co=conj(a[k],x,q)
        for j,v in d.items():o[j]=add(o[j],gm(co,v,q))
    return o
def roof(w):
    a=b=0
    for i in w:
        if abs(i)==1:a+=1 if i>0 else -1
        elif abs(i)==2:b+=1 if i>0 else -1
        else:raise CheckError("roof alphabet")
    return [a%3,b%3]
def gl(a):
    a=norm(a);s=enc(a);return {"group_like":sum(a.values())%3==1 and len(s)==1 and s[0]["coefficient"]==1,"counit":sum(a.values())%3,"support":s,"support_size":len(s),"reason":"finite quotient singleton coefficient one" if sum(a.values())%3==1 and len(s)==1 and s[0]["coefficient"]==1 else "support/counit mismatch"}
def fixture(path):
    p=Path(path)
    if p.is_absolute() or not (p.as_posix().startswith("search/certs/") or p.as_posix().startswith("ci/in/")):raise CheckError("fixture path")
    x=json.loads((ROOT/p).read_text(encoding="ascii"));e=x.get("expected",{})
    if x.get("schema")!=SCHEMA+"/fixture/v2" or e.get("cases")!=6 or e.get("mutations")!=len(MUTATIONS):raise CheckError("fixture contract")
def validate(r):
    if r.get("schema")!=SELF or r.get("status")!="PASS":raise CheckError("self envelope")
    b=dict(r)
    if b.pop("self_digest_sha256",None)!=sha(b):raise CheckError("self seal")
    cs=r.get("cases",{});q=Q(payload())
    if cs.get("quotient",{}).get("table_digest")!=q.td() or len(cs.get("quotient",{}).get("roster",[]))!=27:raise CheckError("quotient digest")
    p=cs.get("positive",{});expected=gl(basis(q.w([1])))
    if p.get("source_word")!=[1] or p.get("certificate")!=expected or p.get("u")!=enc(basis(q.w([1]))):raise CheckError("positive replay")
    t=cs.get("two_support_fail",{}); e2=enc({q.I:2,q.w([1]):1})
    if t.get("group_like") or t.get("support")!=e2 or t.get("support_size")!=2:raise CheckError("support replay")
    c=cs.get("coefficient_counit_fail",{}); 
    if c.get("group_like") or c.get("counit")!=2:raise CheckError("counit replay")
    n=cs.get("noncommutative_neumann",{});ps=n.get("pairs",[]); powers=n.get("powers",[])
    if n.get("alpha")!= {"x":[{"basis":[0,0,0],"coefficient":1}],"y":[{"basis":[1,0,0],"coefficient":1}]} or len(powers)<2 or not powers[-1].get("zero") or len(ps)!=1 or ps[0].get("U")!=[1,2,-1,-2] or ps[0].get("V")!=[]:raise CheckError("Neumann replay")
    p=cs.get("conjugation_probe",{});a=fox(p.get("source_word",[]),q);expected_probe=conj(end(a,q),q.w(p.get("conjugator",[])),q)
    if not p.get("equal") or p.get("endpoint_of_T")!=p.get("sigma_of_endpoint") or p.get("endpoint_of_T")!=enc(expected_probe):raise CheckError("T replay")
    t=cs.get("two_rung",{}); 
    if not t.get("fine_group_like",{}).get("group_like") or not t.get("coarse_group_like",{}).get("group_like") or t.get("compatibility",{}).get("compatible") or t.get("compatibility",{}).get("mapped_previous_basis")!=[0,1,0]:raise CheckError("reduction replay")
    if r.get("terminal")!="R07_NEUMANN_FOX_GROUP_LIKE_GATE_V2_PRODUCER_SELFTEST_PASS" or r.get("resource_terminal")!="SELFTEST_COMPLETE" or r.get("upstream_digest")!=sha("task192/A6/finite-quotient") or r.get("input_digest")!=sha(cs):raise CheckError("ancestry")
    m=r.get("mutation_controls",{}); 
    if m.get("names")!=list(MUTATIONS) or m.get("attempted")!=19 or m.get("rejected")!=19:raise CheckError("mutation controls")
def mutate(r):
    n=0
    for x in MUTATIONS:
        m=copy.deepcopy(r)
        if x=="task192_word":m["cases"]["positive"]["source_word"]=[]
        elif x=="fox_sign":m["cases"]["positive"]["certificate"]["support"][0]["coefficient"]=2
        elif x=="pair_uv":m["cases"]["noncommutative_neumann"]["pairs"][0]["V"]=[1]
        elif x=="pair_coefficient":m["cases"]["noncommutative_neumann"]["pairs"][0]["coefficient"]=2
        elif x=="conjugation_order":m["cases"]["conjugation_probe"]["equal"]=False
        elif x=="operator_power_order":m["cases"]["noncommutative_neumann"]["powers"][-1]["zero"]=False
        elif x=="nilpotence_cutoff":m["cases"]["noncommutative_neumann"]["powers"]=m["cases"]["noncommutative_neumann"]["powers"][:1]
        elif x=="neumann_sign":m["cases"]["noncommutative_neumann"]["Q_endpoint"]=[]
        elif x=="endpoint_factor_order":m["cases"]["positive"]["certificate"]["counit"]=2
        elif x=="support_coefficient":m["cases"]["two_support_fail"]["support"][0]["coefficient"]=0
        elif x=="support_deletion":m["cases"]["two_support_fail"]["support"]=[]
        elif x=="basis_element":m["cases"]["positive"]["certificate"]["support"][0]["basis"]= [0,1,0]
        elif x=="counit":m["cases"]["coefficient_counit_fail"]["group_like"]=True
        elif x=="rung_map":m["cases"]["two_rung"]["compatibility"]["compatible"]=True
        elif x=="upstream_digest":m["upstream_digest"]="bad"
        elif x=="terminal":m["terminal"]="PASS"
        elif x=="resource_terminal":m["resource_terminal"]="PASS"
        elif x=="input_digest":m["input_digest"]="bad"
        elif x=="compatibility_digest":m["cases"]["two_rung"]["compatibility"]["mapped_previous_basis"]=[]
        m.pop("self_digest_sha256",None);m["self_digest_sha256"]=sha(m)
        try:validate(m)
        except (CheckError,KeyError,TypeError,ValueError):n+=1
    return n
def read(path):
    p=Path(path)
    if p.is_absolute() or not p.as_posix().startswith("ci/out/"):raise CheckError("receipt path")
    return json.loads((ROOT/p).read_text(encoding="ascii"))
def write(path,v):
    p=Path(path)
    if p.is_absolute() or not p.as_posix().startswith("ci/out/") or p.exists():raise CheckError("stale output")
    (ROOT/p).parent.mkdir(parents=True,exist_ok=True);(ROOT/p).write_bytes(canon(v))
def main(argv):
    mode="PRODUCTION";fp="search/certs/d972_r07_neumann_fox_group_like_gate_selftest_v1_20260828.json";rp="ci/out/d972_r07_neumann_fox_group_like_gate_v1.producer.selftest.json";op=None;manifest=None
    for i,a in enumerate(argv):
        if a=="--mode":mode=argv[i+1]
        elif a=="--fixture":fp=argv[i+1]
        elif a=="--producer-receipt":rp=argv[i+1]
        elif a=="--output":op=argv[i+1]
        elif a=="--manifest":manifest=argv[i+1]
    try:
        r=read(rp)
        if mode=="SELFTEST":
            fixture(fp);validate(r)
            if mutate(r)!=19:raise CheckError("mutation replay")
            out={"schema":SCHEMA+"/checker-selftest","status":"PASS","terminal":SELF_LINE,"mutation_attempted":19,"mutation_rejected":19,"producer_digest":sha(r)}
            if op:write(op,out)
            print(SELF_LINE,"mutation_attempted=19","mutation_rejected=19");print(TERM,"PASS");return 0
        if r.get("schema")!=SCHEMA:raise CheckError("production schema")
        b=dict(r)
        if b.pop("self_digest_sha256",None)!=sha(b):raise CheckError("production seal")
        if r.get("terminal") not in ("UNKNOWN_INPUT","UNKNOWN_RESOURCE","FAIL","PASS_REGISTERED_FAMILY"):raise CheckError("production terminal")
        if r.get("terminal")=="PASS_REGISTERED_FAMILY" and not r.get("result",{}).get("cofinal"):raise CheckError("cofinal result")
        out={"schema":SCHEMA+"/checker-production","status":r["terminal"],"terminal":r["terminal"],"producer_digest":sha(r)}
        if op:write(op,out)
        print(TERM,r["terminal"]);return 0
    except (OSError,UnicodeError,json.JSONDecodeError,CheckError,IndexError,ValueError) as e:print(TERM,"UNKNOWN_INPUT",str(e));return 2
if __name__=="__main__":raise SystemExit(main(sys.argv[1:]))
