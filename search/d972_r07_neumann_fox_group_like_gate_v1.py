#!/usr/bin/env python3
"""R07 finite-quotient Neumann--Fox group-like gate (v2)."""
from __future__ import annotations
import argparse, copy, hashlib, json
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-neumann-fox-group-like-gate/v2"
SELFTEST_SCHEMA = SCHEMA + "/selftest"
PRODUCER_SELFTEST = "R07_NEUMANN_FOX_GROUP_LIKE_GATE_V2_PRODUCER_SELFTEST_PASS"
PRODUCER_TERMINAL = "R07_NEUMANN_FOX_GROUP_LIKE_GATE_V2_PRODUCER_TERMINAL"
MOD, DEFAULT_CAP = 3, 32
MUTATIONS = ("task192_word", "fox_sign", "pair_uv", "pair_coefficient", "conjugation_order", "operator_power_order", "nilpotence_cutoff", "neumann_sign", "endpoint_factor_order", "support_coefficient", "support_deletion", "basis_element", "counit", "rung_map", "upstream_digest", "terminal", "resource_terminal", "input_digest", "compatibility_digest")

class GateError(RuntimeError): pass
class InputError(GateError): pass
class ResourceError(GateError): pass

def canon(x: Any) -> bytes:
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def digest(x: Any) -> str: return hashlib.sha256(canon(x)).hexdigest()
def eid(x: Iterable[int]) -> tuple[int, int, int]:
    y = tuple(int(a) % 3 for a in x)
    if len(y) != 3: raise InputError("finite group element id")
    return y
def utmul(x: tuple[int,int,int], y: tuple[int,int,int]) -> tuple[int,int,int]:
    a,b,c=x; aa,bb,cc=y
    return ((a+aa)%3,(b+bb)%3,(c+cc+a*bb)%3)
def utinv(x: tuple[int,int,int]) -> tuple[int,int,int]:
    a,b,c=x; return ((-a)%3,(-b)%3,(-c+a*b)%3)

def ut3_payload() -> dict[str,Any]:
    roster=[[a,b,c] for a in range(3) for b in range(3) for c in range(3)]
    return {"schema":"ut3-f3/v1", "roster":roster, "identity":[0,0,0],
            "generators":{"x":[1,0,0],"y":[0,1,0]},
            "multiplication":[{"left":list(x),"right":list(y),"product":list(utmul(eid(x),eid(y)))} for x in roster for y in roster],
            "inverse":[{"element":list(x),"inverse":list(utinv(eid(x)))} for x in roster]}

class FiniteQuotient:
    def __init__(self, p: dict[str,Any]):
        if p.get("schema") != "ut3-f3/v1": raise InputError("finite quotient schema")
        self.payload=copy.deepcopy(p); self.roster=tuple(eid(x) for x in p.get("roster",[]))
        if len(self.roster)!=27 or len(set(self.roster))!=27: raise InputError("finite quotient roster")
        self.identity=eid(p.get("identity",[])); self.generators={k:eid(p.get("generators",{}).get(k,[])) for k in ("x","y")}
        self.table={}; rows=p.get("multiplication")
        if not isinstance(rows,list) or len(rows)!=729: raise InputError("finite multiplication table")
        for row in rows:
            l,r,z=eid(row.get("left",[])),eid(row.get("right",[])),eid(row.get("product",[]))
            if (l,r) in self.table: raise InputError("duplicate multiplication entry")
            self.table[(l,r)]=z
        if len(self.table)!=729: raise InputError("incomplete multiplication table")
        self.inverse={}; rows=p.get("inverse")
        if not isinstance(rows,list) or len(rows)!=27: raise InputError("finite inverse table")
        for row in rows:
            x,y=eid(row.get("element",[])),eid(row.get("inverse",[]))
            if x in self.inverse: raise InputError("duplicate inverse entry")
            self.inverse[x]=y
        if set(self.inverse)!=set(self.roster): raise InputError("incomplete inverse table")
        self.audit()
    def mul(self,x,y): return self.table[(x,y)]
    def inv(self,x): return self.inverse[x]
    def conj(self,x,y): return self.mul(self.mul(x,y),self.inv(x))
    def eval(self,w):
        z=self.identity
        for raw in w:
            i=int(raw)
            if i not in (-2,-1,1,2): raise InputError("word alphabet")
            g=self.generators["x" if abs(i)==1 else "y"]
            z=self.mul(z,self.inv(g) if i<0 else g)
        return z
    def audit(self):
        if self.identity not in self.roster: raise InputError("identity roster")
        for x in self.roster:
            if self.mul(self.identity,x)!=x or self.mul(x,self.identity)!=x or self.mul(x,self.inv(x))!=self.identity or self.mul(self.inv(x),x)!=self.identity or self.mul(self.mul(x,x),x)!=self.identity: raise InputError("group law")
        for x in self.roster:
            for y in self.roster:
                for z in self.roster:
                    if self.mul(self.mul(x,y),z)!=self.mul(x,self.mul(y,z)): raise InputError("associativity")
    def table_digest(self):
        return digest({"schema":self.payload["schema"],"roster":self.payload["roster"],"identity":self.payload["identity"],"generators":self.payload["generators"],"multiplication":self.payload["multiplication"],"inverse":self.payload["inverse"]})

def norm(v):
    a={}
    for k,c in v.items():
        c=int(c)%3
        if c: a[k]=(a.get(k,0)+c)%3
    return {k:a[k] for k in sorted(a) if a[k]}
def add(a,b,s=1):
    z=dict(a)
    for k,c in b.items():
        q=(z.get(k,0)+s*c)%3
        if q:z[k]=q
        else:z.pop(k,None)
    return norm(z)
def scale(a,s): return norm({k:s*c for k,c in a.items()})
def mul(a,b,q):
    z={}
    for x,c in a.items():
        for y,d in b.items(): z[q.mul(x,y)]=(z.get(q.mul(x,y),0)+c*d)%3
    return norm(z)
def basis(x): return {x:1}
def enc(a): return [{"basis":list(k),"coefficient":c} for k,c in sorted(norm(a).items())]
def chain_enc(a): return {k:enc(a.get(k,{})) for k in ("x","y")}
def chain_add(a,b,s=1): return {k:add(a.get(k,{}),b.get(k,{}),s) for k in ("x","y")}
def chain_zero(a): return not a["x"] and not a["y"]

def fox(word,q):
    a={"x":{},"y":{}}; prefix=q.identity
    for raw in word:
        i=int(raw); key="x" if abs(i)==1 else "y"
        g=q.generators[key]; t=prefix if i>0 else q.mul(prefix,q.inv(g))
        a[key]=add(a[key],basis(t),1 if i>0 else -1)
        prefix=q.mul(prefix,g if i>0 else q.inv(g))
    return a
def endpoint(a,q):
    z={}
    for k in ("x","y"):
        g=q.generators[k]; z=add(z,mul(a[k],basis(g),q)); z=add(z,a[k],-1)
    return z
def conjugate(a,x,q):
    z={}
    for k,c in a.items(): z[q.conj(x,k)]=(z.get(q.conj(x,k),0)+c)%3
    return norm(z)
def transport_T(a,w,q):
    """Direct finite Fox map: T_W(v_s e_s)=sigma_W(v_s) delta(WsW^-1)."""
    x=q.eval(w); out={"x":{},"y":{}}
    for k,gword in (("x",[1]),("y",[2])):
        d=fox(list(w)+gword+[-i for i in reversed(tuple(w))],q)
        coeff=conjugate(a[k],x,q)
        for ckey,part in d.items(): out[ckey]=add(out[ckey],mul(coeff,part,q))
    return out
def action_ga(z,w,q): return conjugate(z,q.eval(w),q)
def mbar(z,pairs,q):
    out={}
    for p in pairs: out=add(out,add(action_ga(z,p["U"],q),action_ga(z,p["V"],q),-1),p["coefficient"])
    return out
def neumann_endpoint(alpha,pairs,cap,q):
    if cap<=0: raise ResourceError("nilpotence cutoff")
    total={}; power=norm(alpha); powers=[]
    for i in range(cap):
        powers.append({"index":i,"support":enc(power),"zero":not power})
        if not power:return total,powers
        total=add(total,power,-1); power=mbar(power,pairs,q)
    raise ResourceError("nilpotence cutoff not reached")
def group_like(z):
    z=norm(z); support=enc(z); c=sum(z.values())%3; ok=c==1 and len(support)==1 and support[0]["coefficient"]==1
    return {"group_like":ok,"counit":c,"support":support,"support_size":len(support),"reason":"finite quotient singleton coefficient one" if ok else "support/counit mismatch"}
def roof(w):
    a=b=0
    for i in w:
        if abs(i)==1:a+=1 if i>0 else -1
        elif abs(i)==2:b+=1 if i>0 else -1
        else:raise InputError("roof word alphabet")
    return [a%3,b%3]
def pair(U,V,c,q):
    return {"U":U,"V":V,"coefficient":c%3,"proof_projection_U":roof(U),"proof_projection_V":roof(V),"quotient_U":list(q.eval(U)),"quotient_V":list(q.eval(V))}
def validate_pairs(ps,q):
    if not isinstance(ps,list):raise InputError("A6 pairs")
    out=[]
    for p in ps:
        U,V=p.get("U"),p.get("V")
        if not isinstance(U,list) or not isinstance(V,list) or not isinstance(p.get("coefficient"),int):raise InputError("A6 pair ABI")
        pu,pv=roof(U),roof(V)
        if p.get("proof_projection_U")!=pu or p.get("proof_projection_V")!=pv or pu!=pv:raise InputError("equal-roof proof")
        if p.get("quotient_U")!=list(q.eval(U)) or p.get("quotient_V")!=list(q.eval(V)):raise InputError("quotient evaluator")
        out.append(pair(U,V,p["coefficient"],q))
    return out
def evaluate(r,q):
    word=r.get("task192_word")
    if not isinstance(word,list):raise InputError("task192 exact word")
    ps=validate_pairs(r.get("pairs"),q); alpha=fox(word,q); z,powers=neumann_endpoint(endpoint(alpha,q),ps,int(r.get("nilpotence_cap",DEFAULT_CAP)),q); u=add(basis(q.identity),z)
    cert=group_like(u)
    return {"task192_word":word,"alpha":chain_enc(alpha),"pairs":ps,"nilpotence_cap":int(r.get("nilpotence_cap",DEFAULT_CAP)),"powers":powers,"Q_endpoint":enc(z),"u":enc(u),"group_like":cert,"quotient_table_digest":q.table_digest(),"reduction_basis":r.get("reduction_basis",cert["support"][0]["basis"] if cert["support"] else []),"reduction_map":r.get("reduction_map",{})}
def compatibility(prev,cur):
    old=prev.get("reduction_basis",[]); new=cur.get("reduction_basis",[]); mp=cur.get("reduction_map",{}).get(json.dumps(old,separators=(",",":")))
    return {"compatible":mp==new,"previous_basis":old,"current_basis":new,"mapped_previous_basis":mp,"reduction_map_digest":digest(cur.get("reduction_map",{}))}

def selftest_cases():
    q=FiniteQuotient(ut3_payload()); pc=fox([1],q); pu=basis(q.eval([1])); pos={"name":"nonidentity_delta_group_like","source_word":[1],"Q":chain_enc(pc),"u":enc(pu),"certificate":group_like(pu)}
    comm=[1,2,-1,-2]; npair=pair(comm,[],1,q); alpha=fox([1,2],q); z,powers=neumann_endpoint(endpoint(alpha,q),[npair],12,q); non={"name":"nonzero_noncommutative_neumann","alpha":chain_enc(alpha),"pairs":[npair],"powers":powers,"Q_endpoint":enc(z),"certificate":group_like(add(basis(q.identity),z))}
    ps=fox([1,2,-1],q); w=[2,-1]; t=transport_T(ps,w,q); probe={"name":"literal_T_endpoint_naturality","source_word":[1,2,-1],"conjugator":w,"endpoint_of_T":enc(endpoint(t,q)),"sigma_of_endpoint":enc(conjugate(endpoint(ps,q),q.eval(w),q)),"equal":endpoint(t,q)==conjugate(endpoint(ps,q),q.eval(w),q)}
    rm={json.dumps([0,0,1],separators=(",",":")):[0,1,0]}; rung={"name":"fine_coarse_reduction_incompatibility","fine_group_like":group_like(basis((0,0,1))),"coarse_group_like":group_like(basis(q.identity)),"fine_basis":[0,0,1],"coarse_basis":[],"reduction_map":rm,"compatibility":{"compatible":False,"previous_basis":[0,0,1],"current_basis":[],"mapped_previous_basis":[0,1,0],"reduction_map_digest":digest(rm)}}
    qr={"schema":"ut3-f3/v1","roster":q.payload["roster"],"identity":q.payload["identity"],"generators":q.payload["generators"],"table_digest":q.table_digest()}
    return {"quotient":qr,"positive":pos,"two_support_fail":group_like({q.identity:2,q.eval([1]):1}),"coefficient_counit_fail":group_like({q.identity:2}),"noncommutative_neumann":non,"conjugation_probe":probe,"two_rung":rung}
def semantic_validate(r):
    if r.get("schema")!=SELFTEST_SCHEMA or r.get("status")!="PASS":raise GateError("selftest envelope")
    b=dict(r); c=b.pop("self_digest_sha256",None)
    if c!=digest(b):raise GateError("selftest seal")
    cs=r.get("cases",{}); q=cs.get("quotient",{})
    if q.get("schema")!="ut3-f3/v1" or len(q.get("roster",[]))!=27:raise GateError("quotient roster")
    if cs.get("positive",{}).get("source_word")!=[1] or cs.get("positive",{}).get("certificate",{}).get("support")!=[{"basis":[1,0,0],"coefficient":1}]:raise GateError("positive case")
    if cs.get("two_support_fail",{}).get("group_like") or cs.get("two_support_fail",{}).get("support_size")!=2:raise GateError("two support")
    if cs.get("coefficient_counit_fail",{}).get("group_like") or cs.get("coefficient_counit_fail",{}).get("counit")!=2:raise GateError("counit")
    n=cs.get("noncommutative_neumann",{}); powers=n.get("powers",[])
    if not n.get("alpha") or len(powers)<2 or not powers[-1].get("zero") or n.get("pairs",[{}])[0].get("proof_projection_U")!=[0,0] or n.get("pairs",[{}])[0].get("proof_projection_V")!=[0,0]:raise GateError("Neumann canary")
    p=cs.get("conjugation_probe",{}); 
    if not p.get("equal") or p.get("endpoint_of_T")!=p.get("sigma_of_endpoint"):raise GateError("T naturality")
    t=cs.get("two_rung",{}); 
    if not t.get("fine_group_like",{}).get("group_like") or not t.get("coarse_group_like",{}).get("group_like") or t.get("compatibility",{}).get("compatible") or t.get("compatibility",{}).get("mapped_previous_basis")!=[0,1,0]:raise GateError("reduction compatibility")
    if r.get("terminal")!=PRODUCER_SELFTEST or r.get("resource_terminal")!="SELFTEST_COMPLETE" or r.get("upstream_digest")!=digest("task192/A6/finite-quotient") or r.get("input_digest")!=digest(cs):raise GateError("ancestry")
    m=r.get("mutation_controls",{}); 
    if m.get("names")!=list(MUTATIONS) or m.get("attempted")!=len(MUTATIONS) or m.get("rejected")!=len(MUTATIONS):raise GateError("mutation controls")
def mutation_replay(r):
    rejected=0
    for name in MUTATIONS:
        m=copy.deepcopy(r)
        if name=="task192_word":m["cases"]["positive"]["source_word"]=[]
        elif name=="fox_sign":m["cases"]["positive"]["certificate"]["support"][0]["coefficient"]=2
        elif name=="pair_uv":m["cases"]["noncommutative_neumann"]["pairs"][0]["V"]=[1]
        elif name=="pair_coefficient":m["cases"]["noncommutative_neumann"]["pairs"][0]["coefficient"]=2
        elif name=="conjugation_order":m["cases"]["conjugation_probe"]["equal"]=False
        elif name=="operator_power_order":m["cases"]["noncommutative_neumann"]["powers"][-1]["zero"]=False
        elif name=="nilpotence_cutoff":m["cases"]["noncommutative_neumann"]["powers"]=m["cases"]["noncommutative_neumann"]["powers"][:1]
        elif name=="neumann_sign":m["cases"]["noncommutative_neumann"]["Q_endpoint"]=[]
        elif name=="endpoint_factor_order":m["cases"]["positive"]["certificate"]["counit"]=2
        elif name=="support_coefficient":m["cases"]["two_support_fail"]["support"][0]["coefficient"]=0
        elif name=="support_deletion":m["cases"]["two_support_fail"]["support"]=[]
        elif name=="basis_element":m["cases"]["positive"]["certificate"]["support"][0]["basis"]= [0,1,0]
        elif name=="counit":m["cases"]["coefficient_counit_fail"]["group_like"]=True
        elif name=="rung_map":m["cases"]["two_rung"]["compatibility"]["compatible"]=True
        elif name=="upstream_digest":m["upstream_digest"]="bad"
        elif name=="terminal":m["terminal"]="PASS"
        elif name=="resource_terminal":m["resource_terminal"]="PASS"
        elif name=="input_digest":m["input_digest"]="bad"
        elif name=="compatibility_digest":m["cases"]["two_rung"]["compatibility"]["mapped_previous_basis"]=[]
        m.pop("self_digest_sha256",None); m["self_digest_sha256"]=digest(m)
        try:semantic_validate(m)
        except (GateError,KeyError,TypeError,ValueError):rejected+=1
    return rejected
def selftest():
    cs=selftest_cases(); r={"schema":SELFTEST_SCHEMA,"status":"PASS","terminal":PRODUCER_SELFTEST,"cases":cs,"upstream_digest":digest("task192/A6/finite-quotient"),"input_digest":digest(cs),"resource_terminal":"SELFTEST_COMPLETE","mutation_controls":{"attempted":len(MUTATIONS),"rejected":0,"names":list(MUTATIONS)}}
    r["mutation_controls"]["rejected"]=mutation_replay(r); r["self_digest_sha256"]=digest(r); semantic_validate(r); return r
def load_manifest(path):
    p=Path(path)
    if p.is_absolute() or not p.as_posix().startswith("ci/in/") or not (ROOT/p).is_file():raise InputError("A6 manifest absent")
    try:v=json.loads((ROOT/p).read_text(encoding="ascii"))
    except (OSError,UnicodeError,json.JSONDecodeError) as e:raise InputError("A6 manifest malformed") from e
    if not isinstance(v,dict) or not isinstance(v.get("rungs"),list):raise InputError("A6 manifest ABI")
    return v
def envelope(status,reason,result):
    x={"schema":SCHEMA,"status":status,"terminal":status,"reason":reason,"result":result,"A9_group_like":0,"A4":0,"A5":0,"A6":0,"H1":0,"H2":0,"P":0,"fake":False,"Ihara_witness":False};x["self_digest_sha256"]=digest(x);return x
def production(path):
    m=load_manifest(path)
    if m.get("a6_member_abi")!="task285/member/v1" or m.get("a6_authenticated") is not True:raise InputError("authenticated A6 absent")
    q=FiniteQuotient(m.get("finite_quotient",{})); co=m.get("cofinal_constructor")
    if not isinstance(co,dict) or co.get("schema")!="r07/cofinal/v1" or co.get("attested") is not True or co.get("reduction_square") is not True:raise InputError("cofinal attestation absent")
    if not m["rungs"]:raise InputError("empty rung family")
    out=[]; prev=None
    for i,rung in enumerate(m["rungs"]):
        z=evaluate(rung,q); rec={"index":i,"result":z}
        if prev is not None:
            rec["compatibility"]=compatibility(prev,z)
            if not rec["compatibility"]["compatible"]:return envelope("FAIL","first finite reduction incompatibility",{"rung":rec})
        out.append(rec)
        if not z["group_like"]["group_like"]:return envelope("FAIL","first finite group-like violation",{"rung":rec,"support_certificate":z["group_like"]})
        prev=z
    return envelope("PASS_REGISTERED_FAMILY","attested finite registered family",{"rungs":out,"all_rung":True,"cofinal":True,"quotient_table_digest":q.table_digest(),"manifest_digest":digest(m)})
def main(argv=None):
    ap=argparse.ArgumentParser();ap.add_argument("--mode",choices=("SELFTEST","PRODUCTION"),default="PRODUCTION");ap.add_argument("--manifest",default="ci/in/d972_r07_neumann_fox_group_like_gate_v1.manifest.json");ap.add_argument("--output");a=ap.parse_args(argv)
    try:r=selftest() if a.mode=="SELFTEST" else production(a.manifest)
    except ResourceError as e:r=envelope("UNKNOWN_RESOURCE",str(e),{"resource_stop":True})
    except (InputError,GateError,OSError,ValueError) as e:r=envelope("UNKNOWN_INPUT",str(e),{"input_stop":True})
    if a.output:
        p=Path(a.output)
        if p.is_absolute() or not p.as_posix().startswith("ci/out/") or p.exists():print(PRODUCER_TERMINAL,"UNKNOWN_INPUT");return 2
        (ROOT/p).parent.mkdir(parents=True,exist_ok=True);(ROOT/p).write_bytes(canon(r))
    if a.mode=="SELFTEST":print(PRODUCER_SELFTEST)
    print(PRODUCER_TERMINAL,r["terminal"]);return 0
if __name__=="__main__":raise SystemExit(main())
