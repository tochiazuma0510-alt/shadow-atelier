#!/usr/bin/env python3
"""Independent checker for the Task195 actual-pair canary."""
from __future__ import annotations
import argparse, copy, hashlib, json
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[1]
SCHEMA="d972-r07-actual-pair-coinvariant-canary/v1"; SELFTEST_SCHEMA=SCHEMA+"/selftest"
COMMON="R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1"; UNKNOWN_INPUT="UNKNOWN_INPUT"; UNKNOWN_RESOURCE="UNKNOWN_RESOURCE"
FIXTURE=ROOT/"search/certs/d972_r07_actual_pair_coinvariant_canary_selftest_v1_20260828.json"
MUTATIONS=["input_word","context_order","left_translation","global_zero_merge","orbit_closure","kernel_generation","kernel_sign","coinvariant_dimension","reduction_map","multiplier_coefficient","boundary_ancestry","dual_annihilation","stale_round","checkpoint","resource_terminal"]
def canon(x:Any)->bytes:return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def digest(x:Any)->str:return hashlib.sha256(canon(x)).hexdigest()
def require(ok:bool,msg:str)->None:
    if not ok:raise RuntimeError(msg)
ID=(0,1,2); A=(1,0,2); B=(0,2,1)
def mm(a,b):return tuple(a[b[i]] for i in range(3))
def ii(a):
    z=[0,0,0]
    for i,j in enumerate(a):z[j]=i
    return tuple(z)
def closure(gs):
    out=[ID];seen={ID};todo=[ID]
    while todo:
        x=todo.pop(0)
        for g in gs:
            for h in (g,ii(g)):
                y=mm(x,h)
                if y not in seen:seen.add(y);out.append(y);todo.append(y)
    return out
def plus(a,b,k=1):return tuple((x+k*y)%3 for x,y in zip(a,b))
def scale(a,k):return tuple(k*x%3 for x in a)
def zero(a):return not any(a)
def action(r,g):
    z=[0]*len(r)
    for c in range(7):
        for i in range(3):z[c*3+g[i]]=r[c*3+i]
    return tuple(z)
def mkseed(i):
    z=[0]*21
    for c in range(7):z[3*c+i]=1
    return tuple(z)
def roof(i):z=[0]*3;z[i]=1;return tuple(z)
def row(r):return [[i,x] for i,x in enumerate(r) if x]
def reduce_(r,bs):
    w=tuple(r);co=[]
    for b in bs:
        p=next((i for i,x in enumerate(b) if x),None);v=0 if p is None else w[p]
        if v:w=plus(w,b,-v)
        co.append(v%3)
    return w,co
def span_(rs):
    bs=[]
    for r in rs:
        w,_=reduce_(r,bs)
        if not zero(w):
            p=next(i for i,x in enumerate(w) if x);bs.append(scale(w,1 if w[p]==1 else 2))
    return bs
def orb(r,gs):
    out=[r];seen={r};todo=[r]
    while todo:
        x=todo.pop(0)
        for g in gs+[ii(g) for g in gs]:
            y=action(x,g)
            if y not in seen:seen.add(y);out.append(y);todo.append(y)
    return out
def orb0(r,gs):
    out=[r];seen={r};todo=[r]
    while todo:
        x=todo.pop(0)
        for g in gs+[ii(g) for g in gs]:
            y=tuple(x[g[i]] for i in range(3))
            if y not in seen:seen.add(y);out.append(y);todo.append(y)
    return out
def pairing(a,b):return sum(x*y for x,y in zip(a,b))%3
def reconstruct(name):
    d=mkseed(0)
    if name=="pass":
        a=plus(action(d,B),d,-1); e=plus(a,plus(action(a,B),a,-1)); ks=[B]
    elif name=="saturation_fail": e=plus(action(d,A),d,-1); ks=[A]
    else: e=mkseed(1); ks=[ID]
    m1=span_(orb(d,[A,B])+orb(e,[A,B])); jk=span_([plus(action(r,s),r,-1) for s in ks for r in m1])
    m0=span_(orb0(roof(0),[] if name!="multiplier_fail" else [A])); i0=span_(orb(plus(action(d,ks[0]),d,-1),[A,B]))
    rem,_=reduce_(e,i0);member=zero(rem);du=None
    if not member:
        for i in range(len(e)):
            f=[0]*len(e);f[i]=1;f=tuple(f)
            if pairing(f,e) and all(pairing(f,r)==0 for r in i0):du=f;break
    # Recompute the literal coefficient chain independently rather than
    # treating the producer's chain as evidence.
    _, coeff=reduce_(e,i0); chain=[[i+1,c] for i,c in enumerate(coeff) if c]
    fast_rem,fast_coeff=reduce_(e,jk); fast_member=zero(fast_rem)
    alpha=[[2,1]] if name=="pass" else ([[1,1]] if name=="saturation_fail" else [])
    beta=[[2,1]] if name=="pass" else []
    beta_terms=[[[0,1]],[[2,1]],[[2,2]]] if name=="pass" else []
    return {"m1_dimension":len(m1),"jk_dimension":len(jk),"coinvariant_dimension":len(m1)-len(jk),"m0_dimension":len(m0),
        "pair_terminal":"PAIR_SATURATION_PASS" if len(m1)-len(jk)==len(m0) else "PAIR_SATURATION_FAIL","multiplier_member":member,
        "multiplier_terminal":"MEMBER" if member else "NONMEMBER","multiplier_chain":chain if member else [],"roof_coefficient":[],
        "pointed_fast_path":{"member":fast_member,"chain":[[i+1,c] for i,c in enumerate(fast_coeff) if c] if fast_member else [],"alpha_chain":alpha,"beta_chain":beta,
        "alpha_row":row(plus(action(d,B),d,-1)) if name=="pass" else (row(plus(action(d,A),d,-1)) if name=="saturation_fail" else []),
        "beta_row":row(plus(action(e,B),e,-1)) if name=="pass" else [],"finite_inverse":{"nilpotence_index":3,"terms":beta_terms,"power_rows":[row(e),row(plus(action(e,B),e,-1)),[]],"replay":row(e)} if name=="pass" else {"nilpotence_index":0,"terms":[],"power_rows":[],"replay":[]},"roof_coefficient":[]},
        "kernel_class":row(m1[0]) if len(m1)-len(jk)!=len(m0) else None,"m1_rows":[row(r) for r in m1],"jk_rows":[row(r) for r in jk],"i0d_rows":[row(r) for r in i0],"dual":None if du is None else row(du)}
def check_case(c):
    name=c.get("name"); require(name in ("pass","saturation_fail","multiplier_fail"),"case name")
    s=reconstruct(name); require(c.get("summary")==s,"independent arithmetic summary")
    fp=s["pointed_fast_path"]; got=c["summary"]["pointed_fast_path"]
    require(got==fp,"pointed fast-path certificate")
    if name=="pass":
        d=mkseed(0); a=plus(action(d,B),d,-1); e0=plus(a,plus(action(a,B),a,-1)); be=plus(action(e0,B),e0,-1)
        ee=plus(a,be); require(not zero(a) and not zero(be) and ee==e0,"alpha beta replay")
        require(fp["finite_inverse"]["nilpotence_index"]==3 and len(fp["finite_inverse"]["terms"])==3 and fp["finite_inverse"]["power_rows"]==[row(e0),row(be),[]] and fp["finite_inverse"]["replay"]==row(e0),"finite inverse replay")
    require(isinstance(c.get("rows"),list) and len(c["rows"])==2,"actual pair rows")
    d_expected=mkseed(0)
    if name=="pass":
        aa=plus(action(d_expected,B),d_expected,-1); e_expected=plus(aa,plus(action(aa,B),aa,-1))
    else: e_expected=plus(action(d_expected,A),d_expected,-1) if name=="saturation_fail" else mkseed(1)
    for expected,label in ((d_expected,"d1"),(e_expected,"e1")):
        item=next(x for x in c["rows"] if x.get("label")==label)
        require(item.get("row")==row(expected) and item.get("row_sha256")==digest(row(expected)),"literal row replay")
        require(item.get("source_word")==([760,1] if label=="d1" else [760,1,2]) and
                item.get("hexagon_substitutions")==[[1,2],[2,1]] and
                item.get("pentagon_substitutions")==[[1,2,3],[2,3,1],[3,1,2],[1,3,2],[3,2,1]] and
                item.get("affine_prefixes")==[[0,0],[1,0],[1,1]] and item.get("left_fox_signs")==[1,-1,1],"word/substitution replay")
        terms=sum(([[i,1],[i,2]] for i,v in enumerate(expected) if v),[])
        require(len(item.get("contexts",[]))==7 and item.get("D1")==terms and item.get("D1_zero") is True and item.get("roof_row")==row(roof(0)) and
                item.get("boundary_reduction")=={"row":row(expected),"ancestry":[["boundary-zero",1]],"remainder":row(expected)},"seven-context Fox replay")
        require([x.get("tag") for x in item["contexts"]]==list(range(7)) and all(x.get("row")==row(expected) for x in item["contexts"]),"context ordering")
    expected_actions=[]
    d_action=mkseed(0)
    if name=="pass":
        aa=plus(action(d_action,B),d_action,-1); e_action=plus(aa,plus(action(aa,B),aa,-1))
    else: e_action=plus(action(d_action,A),d_action,-1) if name=="saturation_fail" else mkseed(1)
    action_rows=orb(d_action,[A,B])+orb(e_action,[A,B])
    for i,r in enumerate(action_rows):expected_actions.append({"ordinal":i,"parent":None if i==0 else 0,"source_word":[i%3+1],"row":row(r),"context_images":[row(r)]*7,"boundary_ancestry":[["boundary-zero",1]]})
    require(c.get("actions")==expected_actions,"orbit action replay")
    expected_kernel_name="identity" if name=="multiplier_fail" else ("y" if name=="pass" else "x")
    expected_generator={"name":expected_kernel_name,"tree_parent":0,"signed_edge":1,"word":[0] if expected_kernel_name=="identity" else [2] if expected_kernel_name=="y" else [1],"roof_image":list(ID),"successor_image":list(ID) if expected_kernel_name=="identity" else list(B) if expected_kernel_name=="y" else list(A),"value":0}
    states=[list(g) for g in closure([A,B])]
    expected_kernel_states=states if expected_kernel_name!="identity" else [list(ID)]
    expected_delta0=[list(ID)] if expected_kernel_name!="identity" else states
    expected_map=[{"left":list(g),"right":list(h),"image":list(ID if expected_kernel_name!="identity" else g)} for g in closure([A,B]) for h in closure([A,B])]
    require(c.get("kernel",{}).get("marked_roof_states")==[list(g) for g in closure([A,B])] and
            c.get("kernel",{}).get("prefix_closed_source_section")==[[],[1],[2],[1,2]] and
            c.get("kernel",{}).get("generators")==[expected_generator] and
            c.get("kernel",{}).get("delta1_states")==states and c.get("kernel",{}).get("delta0_states")==expected_delta0 and
            c.get("kernel",{}).get("kernel_elements")==expected_kernel_states and c.get("kernel",{}).get("map_table")==expected_map,"kernel generation replay")
    kinfo=c.get("kernel",{}).get("normal_saturation",{}); require(kinfo=={"generator_count":1 if expected_kernel_name!="identity" else 1,"nilpotence_exponent_bound":3,"complete_exhaustive":True},"normal saturation certificate")
    require(c.get("complete_orbit") is True and c.get("complete_kernel") is True and c.get("boundary_roster")==[{"id":"boundary-zero","row":[],"translate":[]}],"complete spans")
    require(c.get("round")==1 and c.get("checkpoint")=={"safe_round":len(c.get("actions",[])),"complete":True},"checkpoint binding")
    require(c.get("resource_terminal")=={"status":"NONE"},"resource terminal")
def validate_selftest(receipt):
    body=dict(receipt);claimed=body.pop("self_digest",None)
    require(type(claimed) is str and claimed==digest(body),"receipt seal")
    require(receipt.get("schema")==SELFTEST_SCHEMA and receipt.get("status")=="PASS" and receipt.get("terminal")==COMMON+"_SELFTEST_PASS","selftest envelope")
    fixture=json.loads(FIXTURE.read_text(encoding="ascii")); cases=receipt.get("cases"); require(type(cases) is list and [x.get("name") for x in cases]==["pass","saturation_fail","multiplier_fail"],"case roster")
    expected=fixture["expected"]
    for c in cases:
        check_case(c)
        for key in ("m1_dimension","jk_dimension","coinvariant_dimension","m0_dimension","pair_terminal","multiplier_member","multiplier_terminal"):
            require(c["summary"].get(key)==expected["cases"][c["name"]].get(key),"fixture case summary:"+key)
    require(receipt.get("mutation_controls")==expected["mutation_controls"],"mutation receipt")
    # Independent mutation execution: each change enters this checker’s
    # arithmetic/replay validator, not a dictionary-equality shortcut.
    for source in cases:
        for name in MUTATIONS:
            m=copy.deepcopy(source)
            if name=="input_word":m["rows"][0]["source_word"][0]=761
            elif name=="context_order":m["rows"][0]["contexts"].reverse()
            elif name=="left_translation":m["actions"][1]["source_word"]=[3]
            elif name=="global_zero_merge":m["summary"]["m1_rows"].append([])
            elif name=="orbit_closure":m["complete_orbit"]=False
            elif name=="kernel_generation":m["kernel"]["generators"]=[]
            elif name=="kernel_sign":m["kernel"]["generators"][0]["signed_edge"]=-1
            elif name=="coinvariant_dimension":m["summary"]["coinvariant_dimension"]+=1
            elif name=="reduction_map":m["rows"][0]["roof_row"]=[]
            elif name=="multiplier_coefficient":m["summary"]["multiplier_member"]=not m["summary"]["multiplier_member"]
            elif name=="boundary_ancestry":m["rows"][0]["boundary_reduction"]["ancestry"]=[[1,1]]
            elif name=="dual_annihilation":m["summary"]["dual"]=[]
            elif name=="stale_round":m["round"]=2
            elif name=="checkpoint":m["checkpoint"]["complete"]=False
            elif name=="resource_terminal":m["resource_terminal"]={"status":"PAIR_SATURATION_FAIL"}
            try:check_case(m)
            except (RuntimeError,KeyError,TypeError,IndexError):continue
            raise RuntimeError("mutation accepted:"+name)
    return True
def validate_unknown(receipt):
    body=dict(receipt);claimed=body.pop("self_digest",None)
    require(type(claimed) is str and claimed==digest(body) and receipt.get("schema")==SCHEMA and receipt.get("status")==UNKNOWN_INPUT,"unknown envelope")
    require(type(receipt.get("reason")) is str and receipt["reason"] and receipt.get("terminal")=="UNKNOWN_INPUT:"+receipt["reason"],"unknown reason")
    require(receipt.get("claims")=={"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False} and "raw_task179_word" not in receipt,"unknown claims")
    require(set(receipt)=={"schema","status","terminal","reason","claims","self_digest"},"unknown exact fields")

def validate_production(receipt):
    body=dict(receipt); claimed=body.pop("self_digest",None)
    require(type(claimed) is str and claimed==digest(body),"production seal")
    require(receipt.get("schema")==SCHEMA and receipt.get("status")=="PASS","production envelope")
    require(receipt.get("terminal") in ("PAIR_SATURATION_PASS","PAIR_SATURATION_FAIL"),"production terminal")
    require(isinstance(receipt.get("exact_word"),list) and receipt["exact_word"],"exact word")
    for key in ("task192_identity","task193_identity"):
        x=receipt.get(key); require(isinstance(x,dict) and isinstance(x.get("path"),str) and type(x.get("bytes")) is int and len(x.get("sha256",""))==64 and isinstance(x.get("schema"),str) and isinstance(x.get("terminal"),str) and x.get("status") in ("PASS","COMMON_WORD"),"input identity")
    require(receipt["task192_identity"]["schema"]=="d972-r07-normalized-exact-cached-colgen/v3" and receipt["task193_identity"]["schema"]=="d972-r07-second-frattini-affine-prefix-compiler/v1","input schemas")
    rows=receipt.get("rows"); require(isinstance(rows,list) and rows and all(isinstance(x,dict) and x.get("label") in ("d1","e1") and isinstance(x.get("row"),dict) for x in rows),"typed seven-context rows")
    for x in rows:
        require(isinstance(x.get("contexts"),list) and len(x["contexts"])==7 and [q.get("tag") for q in x["contexts"]]==list(range(7)),"context roster")
        require(isinstance(x.get("source_word"),list) and x.get("source_word"),"source word replay")
        require(isinstance(x.get("D1"),dict) and x.get("boundary_reduction") is not None and x.get("row_sha256")==digest(sorted((str(k),int(v)%3) for k,v in x["row"].items() if int(v)%3)),"D1/boundary ancestry")
    cert=receipt.get("kernel"); require(isinstance(cert,dict) and cert.get("complete_exhaustive") is True and cert.get("generators") and cert.get("delta1_states") and cert.get("kernel_elements"),"word-bearing complete K certificate")
    states=cert["delta1_states"]; require(len({canon(x) for x in states})==len(states) and all(x in states for x in cert["kernel_elements"]),"K state replay")
    require(isinstance(cert.get("map_table"),list) and len(cert["map_table"])==len(states)*len(states),"Delta map completeness")
    sat=cert.get("normal_saturation"); require(isinstance(sat,dict) and sat.get("complete_exhaustive") is True and sat.get("generator_count")==len(cert["generators"]) and sat.get("nilpotence_exponent_bound")==2*len(cert["generators"])+1,"normal saturation bound")
    require(all(isinstance(g,dict) and isinstance(g.get("word"),list) and g["word"] for g in cert["generators"]),"K generator words")
    actions=receipt.get("diagonal_actions"); require(isinstance(actions,dict) and actions and receipt.get("complete_diagonal_orbit") is True,"full common diagonal action")
    # Independently replay rank arithmetic from the authenticated sparse rows.
    def basis(rs):
        bs={}
        for source in rs:
            w={str(k):int(v)%3 for k,v in source.items() if int(v)%3}
            while w:
                p=min(w)
                if p not in bs:
                    sc=1 if w[p]==1 else 2; bs[p]={k:sc*v%3 for k,v in w.items()}; break
                sc=w[p]; b=bs[p]
                for k,v in b.items():
                    w[k]=(w.get(k,0)-sc*v)%3
                    if not w[k]: w.pop(k)
        return [bs[k] for k in sorted(bs)]
    def rank(rs): return len(basis(rs))
    def apply(row, table):
        out={}
        for k,v in row.items():
            image=table.get(str(k)); require(isinstance(image,dict),"incomplete diagonal action")
            for q,a in image.items(): out[str(q)]=(out.get(str(q),0)+int(v)*int(a))%3
        return {k:v for k,v in out.items() if v}
    d=[x["row"] for x in rows if x["label"]=="d1"]; e=[x["row"] for x in rows if x["label"]=="e1"]; require(d and e,"d/e roster")
    translated=[apply(r,g) for r in d+e for g in actions.values()]
    m1basis=basis(d+e+translated); m1=len(m1basis)
    jk=rank([{k:(apply(r,g).get(k,0)-r.get(k,0))%3 for k in set(r)|set(apply(r,g)) if (apply(r,g).get(k,0)-r.get(k,0))%3} for r in m1basis for g in actions.values()])
    bset=receipt.get("boundary_quotient"); boundary_rows=[]
    for x in bset:
        boundary_rows.append(x.get("row",{str(x.get("key")):int(x.get("value",1))}) if isinstance(x,dict) else x)
    m0=rank(boundary_rows); require(receipt.get("m1_rank")==m1 and receipt.get("jk_rank")==jk and receipt.get("m0_rank")==m0,"independent rank replay")
    require(receipt.get("coinvariant_dimension")==m1-jk,"coinvariant replay")
    require(receipt.get("terminal")==("PAIR_SATURATION_PASS" if receipt["coinvariant_dimension"]==receipt["m0_rank"] else "PAIR_SATURATION_FAIL"),"pair decision")
    require(receipt.get("claims")=={"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False} and "raw_task179_word" not in receipt,"production claim gates")
def validate_resource(receipt):
    body=dict(receipt); claimed=body.pop("self_digest",None)
    require(type(claimed) is str and claimed==digest(body) and receipt.get("schema")==SCHEMA and receipt.get("status")==UNKNOWN_RESOURCE,"resource envelope")
    t=receipt.get("terminal",""); parts=t.split(":"); require(len(parts)==5 and parts[0]==UNKNOWN_RESOURCE and parts[1].startswith("phase=") and parts[2].startswith("cap=") and parts[3].startswith("value=") and parts[4].startswith("limit="),"resource grammar")
    value=int(parts[3][6:]); limit=int(parts[4][6:]); require(value>limit and isinstance(receipt.get("reason"),str) and receipt["reason"] and receipt.get("claims")=={"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False},"resource evidence")
def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("receipt",type=Path);p.add_argument("--selftest",action="store_true");a=p.parse_args(argv)
    try:
        r=json.loads(a.receipt.read_text(encoding="ascii"));
        if a.selftest: validate_selftest(r)
        elif r.get("status")=="UNKNOWN_INPUT": validate_unknown(r)
        elif r.get("status")=="PASS": validate_production(r)
        elif r.get("status")==UNKNOWN_RESOURCE: validate_resource(r)
        else: raise RuntimeError("unsupported terminal/status")
    except (OSError,ValueError,RuntimeError,KeyError,TypeError,IndexError) as exc:
        print(COMMON+"_CHECKER_FAIL "+str(exc));return 1
    print(COMMON+"_CHECKER_PASS terminal="+str(r.get("terminal")));return 0
if __name__=="__main__":raise SystemExit(main())
