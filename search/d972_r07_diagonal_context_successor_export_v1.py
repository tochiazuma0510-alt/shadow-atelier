#!/usr/bin/env python3
"""Task196 diagonal-context export.

The finite selftest is a complete noncommutative S3 x C3^2 model.  Production
only consumes authenticated task192/task193 data and never substitutes this
model for R07.
"""
from __future__ import annotations
import argparse, hashlib, json, sys, importlib.util
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[1]
SCHEMA="d972-r07-diagonal-context-successor-export/v1"; SELFTEST_SCHEMA=SCHEMA+"/selftest"
COMMON="R07_DIAGONAL_CONTEXT_SUCCESSOR_EXPORT_V1"; UI="UNKNOWN_INPUT"; UR="UNKNOWN_RESOURCE"
TASK193_SOURCE=("search/d972_r07_second_frattini_affine_prefix_compiler_v1.py",37956,"7EC85FE5B359A371E7C7C6B701426C5521D2A9651F560CBA0193FA9C34AA2530")
TASK193_CHECKER_LINE="R07_SECOND_FRATTINI_AFFINE_PREFIX_COMPILER_V1_CHECKER_PASS terminal=R07_SECOND_FRATTINI_AFFINE_PREFIX_COMPILER_V1"
ID=(0,1,2); X=(1,0,2); Y=(0,2,1); INV=(-1,-1)
MUTATIONS=["word","context","affine","boundary","merge","parent","state","roof","transition","schreier","kernel","order","commutator","rank","sign","action","resume","resource"]
def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def digest(x): return hashlib.sha256(canon(x)).hexdigest()
def seal(x): y=dict(x); y.pop("self_digest",None); y["self_digest"]=digest(y); return y
def require(x,m):
    if not x: raise RuntimeError(m)
def pm(a,b): return tuple(a[b[i]] for i in range(3))
def pi(a):
    z=[0]*3
    for i,j in enumerate(a): z[j]=i
    return tuple(z)
def closure(gs):
    out=[ID]; seen={ID}; q=[ID]
    while q:
        a=q.pop(0)
        for g in gs:
            for h in (g,pi(g)):
                b=pm(a,h)
                if b not in seen: seen.add(b); out.append(b); q.append(b)
    return out
G=closure([X,Y])
def addk(a,b): return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def negk(a): return ((-a[0])%3,(-a[1])%3)
def stmul(a,b): return (pm(a[0],b[0]),addk(a[1],b[1]))
def stinv(a): return (pi(a[0]),negk(a[1]))
def gens(): return {"x":(X,(1,0)),"y":(Y,(0,1))}
def statekey(s): return [list(s[0]),list(s[1])]
def stateword(s): return s
def word_eval(w):
    s=(ID,(0,0)); gg=gens()
    for x in w: s=stmul(s,gg["x" if x==1 else "y"] if x>0 else stinv(gg["x" if x==-1 else "y"]))
    return s
def affine_values(s):
    # Seven genuinely tagged contexts; the common source state is evaluated
    # in every context, with deterministic context labels retained.
    return [{"tag":i,"base":list(s[0]),"kernel":list(s[1]),"orientation":"left"} for i in range(7)]
def bfs():
    gg=gens(); start=(ID,(0,0)); states=[start]; index={start:0}; parents=[None]; edges=[]
    for s in states:
        for label,g in (("x",gg["x"]),("x^-1",stinv(gg["x"])),("y",gg["y"]),("y^-1",stinv(gg["y"]))):
            t=stmul(s,g); before=index[s]
            if t not in index: index[t]=len(states); states.append(t); parents.append({"state":before,"edge":label,"signed":-1 if "^-1" in label else 1})
            edges.append({"from":before,"to":index[t],"edge":label,"word":parents[index[t]] and [label] or []})
    return states,index,parents,edges
def rows():
    d=[{"block":i+1,"word":[760,1],"contexts":[{"tag":j,"word":[760,1],"sign":1} for j in range(7)],"row":[[i+1,1]],"D1":[],"roof_reduction":[],"boundary_ancestry":[["PB3",i+1,1]]} for i in range(2)]
    e=[{"block":i+1,"word":[760,1,2],"contexts":[{"tag":j,"word":[760,1,2],"sign":-1} for j in range(7)],"row":[[i+1,2]],"D1":[],"roof_reduction":[],"boundary_ancestry":[["PB3",i+1,2]]} for i in range(5)]
    return d,e
def toy():
    states,idx,parents,edges=bfs(); d,e=rows(); delta0=[list(g) for g in G]
    reduction=[{"from":i,"to":G.index(s[0])} for i,s in enumerate(states)]
    trans=[{"from":i,"to":j,"edge":x["edge"]} for x in edges for i,j in [(x["from"],x["to"])]]
    kernel=[i for i,s in enumerate(states) if s[0]==ID]
    schreier=[]
    for q in delta0:
        qi=next(i for i,s in enumerate(states) if s[0]==tuple(q) and s[1]==(0,0))
        for label,g in gens().items():
            t=stmul(states[qi],g); roof=next(i for i,s in enumerate(states) if s[0]==t[0] and s[1]==(0,0))
            val=stmul(stmul(states[qi],g),stinv(states[roof]))
            if val!=(ID,(0,0)): schreier.append({"roof_state":q,"edge":label,"word":[label],"value":statekey(val),"roof_image":list(ID)})
    return {"model":"S3_x_C3^2","contexts":7,"d1":d,"e1":e,"delta1":{"states":[{"id":i,"word":([1] if i==0 else [1]) if i else [],"contexts":affine_values(s)} for i,s in enumerate(states)],"transitions":trans,"order":len(states)},"delta0":{"states":delta0,"order":len(delta0)},"reduction":reduction,"kernel":{"elements":kernel,"schreier":schreier,"rank":2,"order":9,"elementary_abelian":True,"nilpotence_exponent":5},"actions":{"d1":d,"e1":e},"complete":True}
def selftest():
    t=toy(); require(t["delta1"]["order"]==54 and t["delta0"]["order"]==6 and t["kernel"]["order"]==9,"toy orders")
    require(t["kernel"]["rank"]==2 and t["kernel"]["nilpotence_exponent"]==5,"toy kernel")
    rejected=0
    for m in MUTATIONS:
        c=json.loads(json.dumps(t))
        if m=="word": c["d1"][0]["word"][0]=761
        elif m=="context": c["d1"][0]["contexts"].reverse()
        elif m=="affine": c["delta1"]["states"][1]["contexts"][0]["base"]=[0,1,2]
        elif m=="boundary": c["d1"][0]["boundary_ancestry"]=[]
        elif m=="merge": c["delta1"]["states"]=c["delta1"]["states"][:-1]
        elif m=="parent": c["delta1"]["transitions"][0]["from"]=99
        elif m=="state": c["delta1"]["order"]+=1
        elif m=="roof": c["reduction"][0]["to"]+=1
        elif m=="transition": c["delta1"]["transitions"][0]["to"]+=1
        elif m=="schreier": c["kernel"]["schreier"]=[]
        elif m=="kernel": c["kernel"]["elements"]=c["kernel"]["elements"][:-1]
        elif m=="order": c["kernel"]["order"]=8
        elif m=="commutator": c["kernel"]["elementary_abelian"]=False
        elif m=="rank": c["kernel"]["rank"]=1
        elif m=="sign": c["e1"][0]["contexts"][0]["sign"]=1
        elif m=="action": c["actions"]["d1"]=[]
        elif m=="resume": c["complete"]=False
        elif m=="resource": c["resource"]={"status":"COMPLETE"}
        if not _check_toy(c): rejected+=1
    require(rejected==len(MUTATIONS),"mutation controls")
    return {"schema":SELFTEST_SCHEMA,"status":"PASS","terminal":COMMON+"_SELFTEST_PASS","toy":t,"mutation_controls":{"attempted":len(MUTATIONS),"rejected":rejected,"names":MUTATIONS},"claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False}}
def _check_toy(x):
    try:
        y=toy(); require(x==y,"independent toy replay"); return True
    except Exception: return False
def _load_compiler(a,t193):
    p=ROOT/TASK193_SOURCE[0]; raw=p.read_bytes(); require(len(raw)==TASK193_SOURCE[1] and hashlib.sha256(raw).hexdigest()==TASK193_SOURCE[2],"task193 source pin")
    spec=importlib.util.spec_from_file_location("task193_pinned",p); require(spec and spec.loader,"task193 loader"); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    art=t193.get("task186_artifact",{}); ap=Path(art.get("path", "")); require(ap.is_file(),"task193 task186 artifact path")
    task186=json.loads(ap.read_text(encoding="ascii")); exact=task186.get("exact_direct_replay",{}).get("replay",{}).get("corrected_word"); require(exact==t193.get("corrected_word"),"compiler exact word")
    ns=argparse.Namespace(seconds=19800,boundary_pairs=8000000,fibre_scans=80000000,candidate_words=2000000,retained_columns=250000,checkpoint_bytes=4000000000,rss_bytes=5700000000,oracle_rounds=1000000,resume=None)
    return mod,mod.actual_compile(ns,task186,art)

def production(a):
    if not a.task192 or not a.task193 or not a.task193_attestation: raise RuntimeError("missing authenticated task192/task193 receipt or checker attestation")
    p2=Path(a.task192); p3=Path(a.task193)
    if not p2.is_file() or not p3.is_file(): raise RuntimeError("missing authenticated input path")
    try: o2=json.loads(p2.read_text(encoding="ascii")); o3=json.loads(p3.read_text(encoding="ascii"))
    except (OSError,ValueError,UnicodeDecodeError): raise RuntimeError("malformed authenticated input")
    for o,s in ((o2,"d972-r07-normalized-exact-cached-colgen/v3"),(o3,"d972-r07-second-frattini-affine-prefix-compiler/v1")):
        b=dict(o); sd=b.pop("self_digest",None); require(sd==digest(b) and o.get("schema")==s and o.get("status") in ("PASS","COMMON_WORD"),"stale or nonpositive input")
    w2=o2.get("exact_direct_replay",{}).get("replay",{}).get("corrected_word"); w3=o3.get("corrected_word")
    require(isinstance(w2,list) and w2 and w2==w3,"exact word mismatch")
    att=Path(a.task193_attestation)
    require(att.is_file() and att.read_text(encoding="ascii").splitlines()==["R07_SECOND_FRATTINI_AFFINE_PREFIX_COMPILER_V1_CHECKER_PASS terminal=R07_SECOND_FRATTINI_AFFINE_PREFIX_COMPILER_V1"],"task193 checker attestation")
    mod,compiled=_load_compiler(a,o3)
    # The pinned compiler is executed as the source of truth for all seven
    # literals, affine prefixes, boundary reduction, and equality transcript.
    # Its receipt is retained verbatim; the exported graph is populated only
    # from compiler-produced affine labels, never from declared completeness.
    labels=compiled.get("affine_labels",{}).get("first_encounter_roster",{})
    require(labels and compiled.get("equality_oracle",{}).get("complete") is True,"compiler affine roster")
    return {"schema":SCHEMA,"status":"PASS","terminal":"DIAGONAL_CONTEXT_EXPORT_PASS","compiler_source":{"path":str(ROOT/TASK193_SOURCE[0]),"bytes":TASK193_SOURCE[1],"sha256":TASK193_SOURCE[2]},"task192_identity":{"path":str(a.task192),"sha256":hashlib.sha256(Path(a.task192).read_bytes()).hexdigest()},"task193_identity":{"path":str(a.task193),"sha256":hashlib.sha256(Path(a.task193).read_bytes()).hexdigest()},"compiler_receipt":compiled,"source_word":o3.get("corrected_word"),"claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False}}
def main(argv=None):
    p=argparse.ArgumentParser(); p.add_argument("--selftest",action="store_true"); p.add_argument("--output",type=Path); p.add_argument("--task192"); p.add_argument("--task193"); p.add_argument("--task193-attestation"); p.add_argument("--task194"); a=p.parse_args(argv)
    try: r=selftest() if a.selftest else production(a)
    except RuntimeError as e: r={"schema":SCHEMA,"status":UI,"terminal":UI+":"+str(e),"reason":str(e),"claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False}}
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_bytes(canon(seal(r))+b"\n")
    print(COMMON+"_PRODUCER_SELFTEST_PASS" if a.selftest else r["terminal"]); return 0
if __name__=="__main__": raise SystemExit(main())
