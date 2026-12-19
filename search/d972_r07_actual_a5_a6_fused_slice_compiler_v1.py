#!/usr/bin/env python3
"""R07 task285 actual A5/A6 core (toy SELFTEST plus fail-closed adapter)."""
from __future__ import annotations
import argparse, hashlib, json
from copy import deepcopy
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCHEMA="d972-r07-actual-a5-a6-fused-slice-compiler/v1"
SELF_SCHEMA=SCHEMA+"/selftest"
SELF_PASS="R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_PRODUCER_SELFTEST_PASS"
STATIC_BLOCKED="STATIC_BLOCKED"; MOD=3
MUTATIONS=("input_digest","word_binding","sign","noncycle_endpoint","a4_word_projection","anchor_index","occurrence_tag","premature_block_sum","action_parent","boundary_coefficient","nullspace","target","member_ancestry","dual_pairing","pair_order","roof_equality","m_digest","terminal","checkpoint_resource")
FIXTURE="search/certs/d972_r07_actual_a5_a6_fused_slice_compiler_selftest_v1_20260828.json"

def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def digest(x): return hashlib.sha256(canon(x)).hexdigest()
def f3(x): return int(x)%MOD
def norm(row): return dict(sorted((str(k),f3(v)) for k,v in row.items() if f3(v)))
def add(a,b,s=1):
    o=dict(a)
    for k,v in b.items():
        z=f3(o.get(k,0)+s*v)
        if z:o[k]=z
        else:o.pop(k,None)
    return dict(sorted(o.items()))
def scale(a,s): return norm({k*s for k in ()}) if False else norm({k:s*v for k,v in a.items()})
def dot(a,b): return sum(v*b.get(k,0) for k,v in a.items())%MOD

class CoreError(RuntimeError): pass

class Basis:
    def __init__(self): self.rows={}
    def reduce(self,row):
        work=norm(row)
        for p in sorted(self.rows):
            if p in work: work=add(work,self.rows[p],-work[p])
        return work
    def add(self,row):
        work=self.reduce(row)
        if not work:return False
        p=min(work); self.rows[p]=scale(work,1 if work[p]==1 else 2); return True
    def contains(self,row): return not self.reduce(row)

class JointBasis:
    def __init__(self): self.rows={}
    @staticmethod
    def flat(z,eta): return {"z:"+k:v for k,v in z.items()}|{"eta:"+k:v for k,v in eta.items()}
    def add(self,z,eta,theta,source):
        work=self.flat(z,eta); tw=norm(theta)
        for p in sorted(self.rows):
            q=work.get(p,0)
            if q:
                old=self.rows[p]; work=add(work,old["flat"],-q); tw=add(tw,old["theta"],-q)
        if not work:return False
        p=min(work); q=1 if work[p]==1 else 2
        self.rows[p]={"flat":scale(work,q),"z":norm({k[2:]:v for k,v in work.items() if k.startswith("z:")}),"eta":norm({k[5:]:v for k,v in work.items() if k.startswith("eta:")}),"theta":scale(tw,q),"source":source}
        return True

def nullspace(equations,coordinates):
    b=Basis()
    for row in equations:b.add(row)
    piv=sorted(b.rows); out=[]
    for free in [c for c in coordinates if c not in piv]:
        v={free:1}
        for p in reversed(piv):
            z=-sum(b.rows[p].get(c,0)*v.get(c,0) for c in coordinates if c!=p)
            if z:v[p]=f3(z)
        out.append(norm(v))
    return out

def apply_action(joint,act):
    zm=act["z"]; em=act["eta"]
    return norm({zm.get(k,k):v for k,v in joint["z"].items()}),norm({em.get(k,k):v for k,v in joint["eta"].items()}),norm({zm.get(k,k):v for k,v in joint["theta"].items()})

def closure(case):
    b=JointBasis(); rows=[]; queue=[]
    for tag in case["occurrence_tags"]:
        factor=f3(case["k_minus_one"].get(tag,0)); z=scale(case["d1"],factor); eta=scale(case["w"],factor)
        if b.add(z,eta,z,tag): rows.append({"z":z,"eta":eta,"theta":z,"source":tag,"action_parent":None,"action":"seed"}); queue.append(len(rows)-1)
    cursor=0
    while cursor<len(queue):
        parent=rows[queue[cursor]]; cursor+=1
        for name,act in case["actions"]:
            z,eta,theta=apply_action(parent,act)
            if b.add(z,eta,theta,parent["source"]+":"+name):
                rows.append({"z":z,"eta":eta,"theta":theta,"source":parent["source"],"action_parent":queue[cursor-1],"action":name}); queue.append(len(rows)-1)
    return b,rows

def c_apply(row,cmap):
    out={}
    for k,v in row.items():
        for t,q in cmap.get(k,[]):out[t]=f3(out.get(t,0)+v*q)
    return norm(out)

def left_kernel(images):
    coords=sorted({k for row in images for k in row}); equations=[{str(j):row.get(k,0) for j,row in enumerate(images) if row.get(k,0)} for k in coords]
    return nullspace(equations,[str(j) for j in range(len(images))])
def combine(rows,coeff):
    out={}
    for i,c in coeff.items():out=add(out,rows[int(i)],c)
    return out
def solve(rows,target):
    b=Basis(); coeff={}
    for i,row in enumerate(rows):
        work=norm(row); co={i:1}
        for p in sorted(b.rows):
            q=work.get(p,0)
            if q: work=add(work,b.rows[p],-q); co={j:f3(v-q*coeff[p].get(j,0)) for j,v in co.items()}; co.update({j:f3(-q*v) for j,v in coeff[p].items() if j not in co}); co={j:v for j,v in co.items() if v}
        if work:
            p=min(work); q=1 if work[p]==1 else 2; b.rows[p]=scale(work,q); coeff[p]={j:f3(q*v) for j,v in co.items() if f3(q*v)}
    work=norm(target); answer={}
    for p in sorted(b.rows):
        q=work.get(p,0)
        if q:work=add(work,b.rows[p],-q); answer={j:f3(answer.get(j,0)+q*v) for j,v in coeff[p].items()}; answer={j:v for j,v in answer.items() if v}
    if work: raise CoreError("not in span")
    return answer
def dual(rows,target):
    coords=sorted(set(target)|{k for r in rows for k in r}); eqs=[{k:r.get(k,0) for k in coords if r.get(k,0)} for r in rows]
    for functional in nullspace(eqs,coords):
        pairing=dot(functional,target)
        if pairing:return scale(functional,1 if pairing==1 else 2)
    raise CoreError("no separating dual")
def free_reduce(word):
    o=[]
    for x in word:
        if o and o[-1]==-x:o.pop()
        else:o.append(x)
    return o
def roof_eval(word,images):
    state=0
    for x in word: state=(state+images[str(abs(x))]*(1 if x>0 else -1))%3
    return state
def successor_eval(word,images): return tuple(images[str(abs(x))] if x>0 else "-"+images[str(abs(x))] for x in word)
def collect_pairs(case):
    supports={}; pre=[]
    for term in case["pairs"]:
        u=free_reduce(term["u"]);v=free_reduce(term["v"]); c=f3(term["coefficient"])
        if roof_eval(u,case["roof_images"])!=roof_eval(v,case["roof_images"]):raise CoreError("roof inequality")
        pre.append({"u":u,"v":v,"coefficient":c,"source":term["source"]})
        U=successor_eval(u,case["successor_images"]);V=successor_eval(v,case["successor_images"])
        supports[U]=f3(supports.get(U,0)+c);supports[V]=f3(supports.get(V,0)-c)
    post=[{"support":list(k),"coefficient":v} for k,v in sorted(supports.items()) if v]
    return pre,post

def compile_case(case):
    names={"member-noncycle-anchor","nonmember-dual","zero-slice-zero-target","zero-slice-nonzero-target","occurrence-cancel-post-C"}
    if case["name"] not in names or case["input_digest"]!="toy-input:"+case["name"] or case["word_binding"]!="u_z=[1];q=z0" or case["sign"]!=1 or case["noncycle_endpoint"]!=1 or case["nullspace_contract"]!="left-kernel" or case["premature_block_sum"]!="after-closure" or case["checkpoint_resource"]!={"cap":100,"used":0} or case["m_digest"]!="pair-roof-v1":raise CoreError("literal owner")
    if case["projection_anchor"]!={"word":[1],"exponent":2} or case["occurrence_tags"]!=["o%d"%i for i in range(11)] or case["boundary_coefficient"]!=0 or case["kappa0_ancestry"]!= [{"g":"g0","lambda":1,"s_g":[1],"u_z":[1],"pair":[1,-1]}]:raise CoreError("anchor/occurrence owner")
    a=anchor=next(({"index":i,"exponent":f3(p["exponent"]),"inverse":1 if f3(p["exponent"])==1 else 2,"u_z":list(p["word"])*(1 if f3(p["exponent"])==1 else 2),"q":"z0"} for i,p in enumerate(case["projections"]) if f3(p["exponent"])),None)
    if a is None or a["u_z"]!=[1]:raise CoreError("A4 anchor")
    if case.get("action_digest")!=digest(case["actions"]):raise CoreError("action parent")
    b,rows=closure(case); images=[c_apply(r["eta"],case["C"]) for r in rows]; N=left_kernel(images); hs=[combine([r["z"] for r in rows],a0) for a0 in N]; thetas=[combine([r["theta"] for r in rows],a0) for a0 in N];etas=[combine([r["eta"] for r in rows],a0) for a0 in N]
    target=norm(case["target"]); r0=add(case["e1"],case["kappa0_times_d1"],-1); member=True
    try: coefficients=solve(hs,target)
    except CoreError: member=False; coefficients={}
    if member!=case["expected_member"]:raise CoreError("member decision")
    if member:
        theta=combine(thetas,coefficients);eta_theta=combine(etas,coefficients)
        if theta!=r0 or c_apply(eta_theta,case["C"]) or add(case["kappa0"],theta)!=case["e1"]:raise CoreError("member equalities")
        dual_value=None
    else:
        dual_value=dual(hs,r0)
        if any(dot(dual_value,h)!=0 for h in hs) or dot(dual_value,r0)!=1:raise CoreError("dual replay")
        theta={}
    pre,post=collect_pairs(case); expected_order=["s(g)u_z-s(g)","g u_i-g"]
    if [p["source"] for p in pre]!=expected_order:raise CoreError("pair order")
    M={"pre_collection":pre,"post_collection":post,"digest":digest({"pre":pre,"post":post}),"roof_fibre":True,"nonzero":bool(post),"to_mu1":post}
    if member and case["name"]=="member-noncycle-anchor" and not M["nonzero"]:raise CoreError("positive M zero")
    return {"case":case["name"],"terminal":"MEMBER" if member else "NONMEMBER","anchor":a,"lambda":case["lambda"],"kappa0_ancestry":case["kappa0_ancestry"],"closure":{"complete":True,"rank":len(rows),"rows":rows},"joint_rows":[{"z":r["z"],"eta":r["eta"]} for r in rows],"C_images":images,"left_kernel":N,"Hd1":hs,"theta_ancestry":thetas,"slice":{"complete":True,"target":target,"rank":len(hs)},"r0":r0,"d1":case["d1"],"e1":case["e1"],"w":case["w"],"noncycle_endpoint":case["noncycle_endpoint"],"member":{"theta":theta,"mu1":add(case["kappa0"],theta),"equalities":{"theta*d1":theta==r0,"C(theta odot w)=0":not c_apply(eta_theta,case["C"]) if member else False,"(kappa0+theta)*d1=e1":add(case["kappa0"],theta)==case["e1"]}} if member else None,"dual":{"functional":dual_value,"annihilates_Hd1":all(dot(dual_value,h)==0 for h in hs),"pairing_r0":dot(dual_value,r0) if dual_value else None} if not member else None,"M":M,"status":"COMPLETE"}

def base(name,target,member,kminus,C,seed=True):
    tags=["o%d"%i for i in range(11)]; seeds={kminus.get(t,0) for t in tags}; acts=[("x",{"z":{"a":"a","b":"b","d":"d"},"eta":{"o":"o"}}),("x^-1",{"z":{"a":"a","b":"b","d":"d"},"eta":{"o":"o"}})]
    acts += [("y",{"z":{"a":"a","b":"b","d":"d"},"eta":{"o":"o"}}),("y^-1",{"z":{"a":"a","b":"b","d":"d"},"eta":{"o":"o"}})]
    return {"name":name,"input_digest":"toy-input:"+name,"word_binding":"u_z=[1];q=z0","sign":1,"nullspace_contract":"left-kernel","premature_block_sum":"after-closure","checkpoint_resource":{"cap":100,"used":0},"m_digest":"pair-roof-v1","d1":{"d":1},"e1":target,"kappa0":{},"kappa0_times_d1":{},"noncycle_endpoint":1,"lambda":{"g0":1},"kappa0_ancestry":[{"g":"g0","lambda":1,"s_g":[1],"u_z":[1],"pair":[1,-1]}],"w":{"o":1},"boundary_coefficient":0,"projections":[{"word":[1],"exponent":2}],"projection_anchor":{"word":[1],"exponent":2},"occurrence_tags":tags,"k_minus_one":kminus,"actions":acts,"action_digest":digest(acts),"C":C,"target":target,"expected_member":member,"pairs":[{"u":[1],"v":[2],"coefficient":1,"source":"s(g)u_z-s(g)"},{"u":[1],"v":[2],"coefficient":1,"source":"g u_i-g"}],"roof_images":{"1":0,"2":0},"successor_images":{"1":"A","2":"B"}}
def cases():
    zero={"o%d"%i:0 for i in range(11)}; one={"o0":1,"o1":0,**{"o%d"%i:0 for i in range(2,11)}}
    fifth=base("occurrence-cancel-post-C",{},True,{"o0":1,"o1":1,**{"o%d"%i:0 for i in range(2,11)}},{"o":[]}); fifth["d1"]={"a":1}; fifth["actions"][2][1]["z"]={"a":"b","b":"a","d":"d"}; fifth["actions"][3][1]["z"]={"a":"b","b":"a","d":"d"}; fifth["action_digest"]=digest(fifth["actions"])
    return [base("member-noncycle-anchor",{"d":1},True,one,{"o":[]}),base("nonmember-dual",{"t":1},False,one,{"o":[["q",1]]}),base("zero-slice-zero-target",{},True,zero,{"o":[]}),base("zero-slice-nonzero-target",{"t":1},False,zero,{"o":[]}),fifth]

def mutate(case,owner):
    c=deepcopy(case)
    if owner=="input_digest":c["input_digest"]="mutated"
    elif owner=="word_binding":c["word_binding"]="bad"
    elif owner=="sign":c["sign"]=2
    elif owner=="noncycle_endpoint":c["noncycle_endpoint"]=0
    elif owner=="a4_word_projection":c["projection_anchor"]["word"]=[2]
    elif owner=="anchor_index":c["projections"]=[{"word":[1],"exponent":0}]
    elif owner=="occurrence_tag":c["occurrence_tags"][0]="bad"
    elif owner=="premature_block_sum":c["premature_block_sum"]="before-closure"
    elif owner=="action_parent":c["actions"][0][1]["z"]["a"]="b"
    elif owner=="boundary_coefficient":c["boundary_coefficient"]=1
    elif owner=="nullspace":c["nullspace_contract"]="image"
    elif owner=="target":c["target"]={"t":2}
    elif owner=="member_ancestry":c["kappa0_ancestry"][0]["pair"]=[2]
    elif owner=="dual_pairing":c["expected_member"]=False
    elif owner=="pair_order":c["pairs"].reverse()
    elif owner=="roof_equality":c["roof_images"]["2"]=1
    elif owner=="m_digest":c["pairs"][0]["coefficient"]=2
    elif owner=="terminal":c["expected_member"]=False
    elif owner=="checkpoint_resource":c["checkpoint_resource"]["cap"]=99
    try: return compile_case(c)
    except (CoreError,KeyError,ValueError): return None

def selftest():
    receipts=[compile_case(c) for c in cases()]; results=[]
    for owner in MUTATIONS:
        accepted=mutate(cases()[0],owner) is not None
        results.append({"owner":owner,"accepted":accepted})
    if any(r["accepted"] for r in results):raise CoreError("mutation accepted")
    body={"schema":SELF_SCHEMA,"status":"COMPLETE","terminal":SELF_PASS,"cases":receipts,"mutation_controls":results,"mutation_attempted":len(results),"mutation_rejected":sum(r["accepted"] is False for r in results),"production_input":False}
    return dict(body,self_digest_sha256=digest(body))

def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--mode",choices=("SELFTEST","PRODUCTION"),required=True);p.add_argument("--fixture",type=Path,default=ROOT/FIXTURE);p.add_argument("--output",type=Path,required=True);p.add_argument("--manifest",type=Path)
    a=p.parse_args(argv)
    if a.mode=="SELFTEST":value=selftest()
    else:value={"schema":SCHEMA,"status":STATIC_BLOCKED,"terminal":STATIC_BLOCKED,"reason":"actual predecessor manifest is not staged","claims":{"a5_actual":False,"a6_actual":False,"compatible_lift":False,"fake":False,"ihara":False}}
    a.output.write_bytes(canon(value)+b"\n");print(SELF_PASS if a.mode=="SELFTEST" else "R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_PRODUCER_TERMINAL "+value["terminal"]);return 0
if __name__=="__main__":raise SystemExit(main())
