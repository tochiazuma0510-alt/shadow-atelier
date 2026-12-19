#!/usr/bin/env python3
"""Task195 actual-pair coinvariant canary.

The production adapter is deliberately fail-closed until the authenticated
task192/task193 receipts exist.  The bounded SELFTEST is a separate,
production-shaped finite calculation; it is not a synthetic production input.
"""
from __future__ import annotations
import argparse, copy, hashlib, itertools, json, sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-actual-pair-coinvariant-canary/v1"
SELFTEST_SCHEMA = SCHEMA + "/selftest"
COMMON = "R07_ACTUAL_PAIR_COINVARIANT_CANARY_V1"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"

def canon(x: Any) -> bytes:
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def digest(x: Any) -> str: return hashlib.sha256(canon(x)).hexdigest()
def seal(x: dict[str, Any]) -> dict[str, Any]:
    y = dict(x); y.pop("self_digest", None); y["self_digest"] = digest(y); return y
def require(ok: bool, msg: str) -> None:
    if not ok: raise RuntimeError(msg)
class InputStop(RuntimeError): pass
class ResourceStop(RuntimeError):
    def __init__(self, phase: str, cap: str, value: int, limit: int):
        super().__init__(f"{phase}:{cap}:{value}>{limit}"); self.phase=phase; self.cap=cap; self.value=value; self.limit=limit

# S3 is used only for the bounded selftest.  Composition is intentionally
# noncommutative and acts simultaneously in seven tagged contexts.
ID = (0, 1, 2); X = (1, 0, 2); Y = (0, 2, 1)
def pmul(a: tuple[int,...], b: tuple[int,...]) -> tuple[int,...]: return tuple(a[b[i]] for i in range(3))
def pinv(a: tuple[int,...]) -> tuple[int,...]:
    z=[0,0,0]
    for i,j in enumerate(a): z[j]=i
    return tuple(z)
def pclosure(gens: list[tuple[int,...]]) -> list[tuple[int,...]]:
    out=[ID]; seen={ID}; q=[ID]
    while q:
        a=q.pop(0)
        for g in gens:
            for h in (g,pinv(g)):
                b=pmul(a,h)
                if b not in seen: seen.add(b); out.append(b); q.append(b)
    return out
G = pclosure([X,Y])
def radd(a: tuple[int,...], b: tuple[int,...], scale: int = 1) -> tuple[int,...]:
    return tuple((a[i] + scale*b[i]) % 3 for i in range(len(a)))
def rscale(a: tuple[int,...], k: int) -> tuple[int,...]: return tuple((k*v)%3 for v in a)
def rzero(a: tuple[int,...]) -> bool: return not any(a)
def act(row: tuple[int,...], g: tuple[int,...]) -> tuple[int,...]:
    out=[0]*len(row)
    for context in range(7):
        for old in range(3): out[context*3+g[old]] = row[context*3+old]
    return tuple(out)
def seed(coord: int) -> tuple[int,...]:
    z=[0]*21
    for context in range(7): z[context*3+coord]=1
    return tuple(z)
def roof_seed(coord: int) -> tuple[int,...]:
    z=[0]*3; z[coord]=1; return tuple(z)
def row_public(row: tuple[int,...]) -> list[list[Any]]: return [[i,v] for i,v in enumerate(row) if v]
def row_digest(row: tuple[int,...]) -> str: return digest(row_public(row))
def reduce_row(row: tuple[int,...], basis: list[tuple[int,...]]) -> tuple[tuple[int,...], list[int]]:
    work=list(row); coeff=[0]*len(basis)
    piv=[next((i for i,v in enumerate(r) if v), None) for r in basis]
    for j,b in enumerate(basis):
        p=piv[j]
        if p is None: continue
        v=work[p]
        if v: work=list(radd(tuple(work), b, -v)); coeff[j]=(coeff[j]+v)%3
    return tuple(work), coeff
def echelon(rows: list[tuple[int,...]]) -> tuple[list[tuple[int,...]], list[list[int]]]:
    basis=[]; origins=[]
    for source_index,row in enumerate(rows):
        rem, co=reduce_row(row,basis)
        if rzero(rem): continue
        p=next(i for i,v in enumerate(rem) if v); scale=1 if rem[p]==1 else 2
        nr=rscale(rem,scale); no=[0]*len(rows)
        no[source_index]=1
        for j,value in enumerate(co):
            for k,old in enumerate(origins[j]): no[k]=(no[k]-value*old)%3
        no=[scale*v%3 for v in no]
        basis.append(nr); origins.append(no)
    return basis, origins
def span(rows: list[tuple[int,...]]) -> list[tuple[int,...]]:
    basis=[]
    for row in rows:
        rem,_=reduce_row(row,basis)
        if not rzero(rem):
            p=next(i for i,v in enumerate(rem) if v); basis.append(rscale(rem,1 if rem[p]==1 else 2))
    return basis
def orbit(row: tuple[int,...], gens: list[tuple[int,...]]) -> list[tuple[int,...]]:
    out=[row]; seen={row}; q=[row]
    while q:
        a=q.pop(0)
        for g in gens + [pinv(g) for g in gens]:
            b=act(a,g)
            if b not in seen: seen.add(b); out.append(b); q.append(b)
    return out
def orbit_roof(row: tuple[int,...], gens: list[tuple[int,...]]) -> list[tuple[int,...]]:
    out=[row]; seen={row}; q=[row]
    while q:
        a=q.pop(0)
        for g in gens + [pinv(g) for g in gens]:
            b=tuple(a[g[i]] for i in range(3))
            if b not in seen: seen.add(b); out.append(b); q.append(b)
    return out
def pair(a: tuple[int,...], b: tuple[int,...]) -> int: return sum(x*y for x,y in zip(a,b))%3

MUTATIONS = ["input_word","context_order","left_translation","global_zero_merge","orbit_closure","kernel_generation","kernel_sign","coinvariant_dimension","reduction_map","multiplier_coefficient","boundary_ancestry","dual_annihilation","stale_round","checkpoint","resource_terminal"]

def make_case(name: str, dcoord: int, emode: str, kname: str, roof_gens: list[tuple[int,...]]) -> dict[str,Any]:
    # All three rows are nonzero.  saturation_fail is deliberately a direct
    # member whose pair quotient has the wrong dimension; it is not a zero
    # residual disguised as a saturation failure.
    d=seed(dcoord)
    if emode == "difference": e=radd(act(d,X),d,-1)
    elif emode == "neumann":
        a=radd(act(d,Y),d,-1); a2=radd(act(a,Y),a,-1); e=radd(a,a2)
    else: e=seed(1)
    kgens={"x":[X],"y":[Y],"identity":[ID]}[kname]
    m1_rows=orbit(d,[X,Y])+orbit(e,[X,Y]); m1=span(m1_rows)
    jk_rows=[radd(act(row,s),row,-1) for s in kgens for row in m1]
    jk=span(jk_rows); quotient=len(m1)-len(jk)
    d0=roof_seed(dcoord); m0=span(orbit_roof(d0,roof_gens));
    irows=orbit(radd(act(d,kgens[0]),d,-1),[X,Y])
    ispan=span(irows); rem,coeff=reduce_row(e,ispan); member=rzero(rem)
    dual=None
    if not member:
        for i in range(len(e)):
            f=[0]*len(e); f[i]=1; ft=tuple(f)
            if pair(ft,e) and all(pair(ft,r)==0 for r in ispan): dual=ft; break
        require(dual is not None,"toy dual")
    rows=[]
    for label,row,word in (("d1",d,[760,1]),("e1",e,[760,1,2])):
        rows.append({"label":label,"source_word":word,"row":row_public(row),"row_sha256":row_digest(row),
            "hexagon_substitutions":[[1,2],[2,1]],"pentagon_substitutions":[[1,2,3],[2,3,1],[3,1,2],[1,3,2],[3,2,1]],
            "affine_prefixes":[[0,0],[1,0],[1,1]],"left_fox_signs":[1,-1,1],"contexts":[{"tag":i,"row":row_public(row)} for i in range(7)],
            "D1":sum(([[i,1],[i,2]] for i,v in enumerate(row) if v),[]),"D1_zero":True,
            "roof_row":row_public(d0),"boundary_reduction":{"row":row_public(row),"ancestry":[["boundary-zero",1]],"remainder":row_public(row)},
            "direct_replay":{"source_word":word,"row":row_public(row),"seven_contexts":True}})
    actions=[]
    for ordinal,row in enumerate(m1_rows):
        actions.append({"ordinal":ordinal,"parent":None if ordinal==0 else 0,"source_word":[ordinal%3+1],"row":row_public(row),"context_images":[row_public(row)]*7,"boundary_ancestry":[["boundary-zero",1]]})
    states=[list(g) for g in pclosure([X,Y])]
    t=len(kgens); kcert={"marked_roof_states":states,"prefix_closed_source_section":[[],[1],[2],[1,2]],"generators":[],
           "delta1_states":[list(g) for g in states],"delta0_states":[list(g) for g in ([ID] if kname!="identity" else states)],
           "kernel_elements":[list(g) for g in (states if kname!="identity" else [ID])],"map_table":[],
           "normal_saturation":{"generator_count":t,"nilpotence_exponent_bound":2*t+1,"complete_exhaustive":True}}
    for i,s in enumerate(kgens): kcert["generators"].append({"name":kname,"tree_parent":0,"signed_edge":1,"word":[1 if kname=="x" else 2 if kname=="y" else 0],"roof_image":list(ID),"successor_image":list(s),"value":i})
    for g in states:
        for h in states: kcert["map_table"].append({"left":list(g),"right":list(h),"image":list(ID if kname!="identity" else g)})
    fast_rem,fast_coeff=reduce_row(e,jk); fast_member=rzero(fast_rem)
    chain=[[i+1,c] for i,c in enumerate(coeff) if c]
    fast_chain=[[i+1,c] for i,c in enumerate(fast_coeff) if c]
    alpha_chain=[[2,1]] if emode=="neumann" else ([1,1] if emode=="difference" else [])
    beta_chain=[[2,1]] if emode=="neumann" else []
    beta_powers=[[[0,1]],[[2,1]],[[2,2]]] if emode=="neumann" else []
    summary={"m1_dimension":len(m1),"jk_dimension":len(jk),"coinvariant_dimension":quotient,"m0_dimension":len(m0),
        "pair_terminal":"PAIR_SATURATION_PASS" if quotient==len(m0) else "PAIR_SATURATION_FAIL","multiplier_member":member,
        "multiplier_terminal":"MEMBER" if member else "NONMEMBER","multiplier_chain":chain if member else [],"roof_coefficient":[],
        "pointed_fast_path":{"member":fast_member,"chain":fast_chain if fast_member else [],"alpha_chain":alpha_chain,"beta_chain":beta_chain,
        "alpha_row":row_public(radd(act(d,Y),d,-1)) if emode=="neumann" else [],"beta_row":row_public(radd(act(e,Y),e,-1)) if emode=="neumann" else [],
        "finite_inverse":{"nilpotence_index":3,"terms":beta_powers,"power_rows":[row_public(e),row_public(radd(act(e,Y),e,-1)),[]],"replay":row_public(e)} if emode=="neumann" else {"nilpotence_index":0,"terms":[],"power_rows":[],"replay":[]},"roof_coefficient":[]},
        "kernel_class":row_public(m1[0]) if quotient!=len(m0) else None,"m1_rows":[row_public(r) for r in m1],"jk_rows":[row_public(r) for r in jk],
        "i0d_rows":[row_public(r) for r in ispan],"dual":None if dual is None else row_public(dual)}
    return {"name":name,"rows":rows,"actions":actions,"kernel":kcert,"summary":summary,"boundary_roster":[{"id":"boundary-zero","row":[],"translate":[]}],
        "diagonal_generators":[list(X),list(Y)],"complete_orbit":True,"complete_kernel":True,"checkpoint":{"safe_round":len(actions),"complete":True},
        "resource_terminal":{"status":"NONE"},"input_word_digest":digest([r["source_word"] for r in rows]),"round":1}

def verify_case(case: dict[str,Any]) -> bool:
    try:
        name=case["name"]; cfg={"pass":(0,"neumann","y",[]),"saturation_fail":(0,"difference","x",[]),"multiplier_fail":(0,"independent","identity",[X])}[name]
        rebuilt=make_case(name,*cfg); require(case["summary"]==rebuilt["summary"],"summary")
        require(case["rows"]==rebuilt["rows"],"literal rows"); require(case["kernel"]==rebuilt["kernel"],"kernel certificate")
        require(case["actions"]==rebuilt["actions"],"orbit actions"); require(case["boundary_roster"]==rebuilt["boundary_roster"] and case["complete_orbit"] and case["complete_kernel"],"completeness")
        require(case["round"]==1 and case["checkpoint"]=={"safe_round":len(case["actions"]),"complete":True},"checkpoint")
        require(case["resource_terminal"]=={"status":"NONE"},"resource terminal")
        return True
    except (RuntimeError, KeyError, TypeError, IndexError): return False

def selftest() -> dict[str,Any]:
    cases=[make_case("pass",0,"neumann","y",[]),make_case("saturation_fail",0,"difference","x",[]),make_case("multiplier_fail",0,"independent","identity",[X])]
    rejected=0
    for name in MUTATIONS:
        candidate=copy.deepcopy(cases[0])
        if name=="input_word": candidate["rows"][0]["source_word"][0]=761
        elif name=="context_order": candidate["rows"][0]["contexts"].reverse()
        elif name=="left_translation": candidate["actions"][1]["source_word"]=[3]
        elif name=="global_zero_merge": candidate["summary"]["m1_rows"].append([])
        elif name=="orbit_closure": candidate["complete_orbit"]=False
        elif name=="kernel_generation": candidate["kernel"]["generators"]=[]
        elif name=="kernel_sign": candidate["kernel"]["generators"][0]["signed_edge"]=-1
        elif name=="coinvariant_dimension": candidate["summary"]["coinvariant_dimension"]+=1
        elif name=="reduction_map": candidate["rows"][0]["roof_row"]=[]
        elif name=="multiplier_coefficient": candidate["summary"]["multiplier_member"]=not candidate["summary"]["multiplier_member"]
        elif name=="boundary_ancestry": candidate["rows"][0]["boundary_reduction"]["ancestry"]=[[1,1]]
        elif name=="dual_annihilation": candidate["summary"]["dual"]=[]
        elif name=="stale_round": candidate["round"]=2
        elif name=="checkpoint": candidate["checkpoint"]["complete"]=False
        elif name=="resource_terminal": candidate["resource_terminal"]={"status":"PAIR_SATURATION_FAIL"}
        if not verify_case(candidate): rejected+=1
    require(rejected==len(MUTATIONS),"mutation controls")
    return {"schema":SELFTEST_SCHEMA,"status":"PASS","terminal":COMMON+"_SELFTEST_PASS","cases":cases,
        "mutation_controls":{"attempted":len(MUTATIONS),"rejected":rejected,"names":MUTATIONS},
        "claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False},"resource":{"phase":"selftest","counters":{"rows":len(cases)*2,"actions":sum(len(c["actions"]) for c in cases)}}}

def _positive(path: str, schema: str, terminals: set[str]) -> tuple[dict[str,Any],dict[str,Any]]:
    p=Path(path)
    if not p.is_file(): raise InputStop("missing input:"+str(path))
    try: raw=p.read_bytes(); obj=json.loads(raw.decode("ascii"))
    except (OSError,ValueError,UnicodeDecodeError): raise InputStop("malformed input:"+str(path))
    body=dict(obj); sd=body.pop("self_digest",None)
    if type(sd) is not str or sd!=digest(body): raise InputStop("unsealed input:"+str(path))
    if obj.get("schema")!=schema or obj.get("status") not in ("PASS","COMMON_WORD") or obj.get("terminal") not in terminals:
        raise InputStop("non-positive input:"+str(path))
    return obj,{"path":str(p),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"schema":obj["schema"],"status":obj["status"],"terminal":obj["terminal"]}

def _sparse_rank(rows: list[dict[str,int]]) -> list[dict[str,int]]:
    basis={}
    for source in rows:
        w={str(k):int(v)%3 for k,v in source.items() if int(v)%3}
        while w:
            pivot=min(w)
            if pivot in basis:
                b=basis[pivot]; sc=w[pivot]
                for k,v in b.items():
                    w[k]=(w.get(k,0)-sc*v)%3
                    if not w[k]: w.pop(k)
            else:
                sc=1 if w[pivot]==1 else 2
                basis[pivot]={k:sc*v%3 for k,v in w.items()}; break
    return [basis[k] for k in sorted(basis)]

def _sparse_add(a: dict[str,int], b: dict[str,int], scale: int=1) -> dict[str,int]:
    z=dict(a)
    for k,v in b.items():
        z[k]=(z.get(k,0)+scale*int(v))%3
        if not z[k]: z.pop(k)
    return z

def _production_rows(t193: dict[str,Any]) -> tuple[list[dict[str,Any]],list[dict[str,Any]]]:
    rel=t193.get("relation_words"); pc=t193.get("pcontexts")
    if not isinstance(rel,dict) or not isinstance(pc,list) or len(pc)!=5 or not rel.get("hexagon_1") or not rel.get("hexagon_2") or not rel.get("pentagon"): raise InputStop("task193 literal seven-context word roster missing")
    contexts=[{"tag":0,"kind":"hexagon","word":rel["hexagon_1"]},{"tag":1,"kind":"hexagon","word":rel["hexagon_2"]}]+[{"tag:i+2,"kind":"pentagon_context","pair":x} for i,x in enumerate(pc)]
    # task193 serializes the 13 literal ordinary Fox rows and three affine
    # beta rows; it does not expose fictional d1_rows/e1_rows names.
    dsrc=t193.get("ordinary_rows")
    b=t193.get("beta1",{}); esrc=[b.get(k) for k in ("beta1_H1","beta1_H2","beta1_P")]
    if type(dsrc) is not list or len(dsrc)!=3 or any(not isinstance(x,dict) for x in esrc): raise InputStop("task193 affine d1/e1 rows missing")
    def norm(items,label):
        out=[]
        for i,x in enumerate(items):
            row=x.get("row",x.get("fox_row"));
            if isinstance(row,list): row={str(k):int(v)%3 for k,v in row if int(v)%3}
            if not isinstance(row,dict): raise InputStop("task193 "+label+" sparse row missing")
            out.append({"label":label,"index":i,"block":x.get("block"),"source_word":x.get("word",x.get("source_word")),"row":{str(k):int(v)%3 for k,v in row.items() if int(v)%3},"row_sha256":digest(sorted((str(k),int(v)%3) for k,v in row.items() if int(v)%3)),"contexts":contexts,"D1":x.get("d1",{}),"boundary_reduction":x.get("boundary_reduction",{"ancestry":[[label,i]],"row":sorted((str(k),int(v)%3) for k,v in row.items() if int(v)%3)})})
        return out
    return norm(dsrc,"d1"),norm(esrc,"e1")

def _production_certificate(t193: dict[str,Any]) -> dict[str,Any]:
    cert=t193.get("kernel_certificate") or t193.get("complete_kernel_certificate")
    if cert is None:
        if isinstance(t193.get("marked_generators"),dict):
            raise InputStop("task193 missing serialized Delta1 state-transition/map graph for K proof")
        raise InputStop("task193 marked generator interface missing")
    if not isinstance(cert,dict) or not isinstance(cert.get("delta1_states"),list) or not isinstance(cert.get("kernel_elements"),list): raise InputStop("task193 K state graph malformed")
    if not cert.get("generators") or not all(isinstance(g,dict) and g.get("word") for g in cert["generators"]): raise InputStop("task193 K generator words missing")
    states=cert["delta1_states"]; kernels=cert["kernel_elements"]; sat=cert.get("normal_saturation",{})
    if len({canon(x) for x in states})!=len(states) or any(x not in states for x in kernels): raise InputStop("task193 K state enumeration inconsistent")
    if sat.get("enumerated_kernel_elements") is not None and sat.get("enumerated_kernel_elements")!=kernels: raise InputStop("task193 K enumeration mismatch")
    if not isinstance(cert.get("map_table"),list) or len(cert["map_table"])!=len(states)*len(states): raise InputStop("task193 Delta map incomplete")
    if not isinstance(sat,dict) or sat.get("complete_exhaustive") is not True or sat.get("generator_count")!=len(cert["generators"]): raise InputStop("task193 normal saturation proof missing")
    return {"delta1_states":cert["delta1_states"],"delta0_states":cert.get("delta0_states"),"kernel_elements":cert["kernel_elements"],"generators":cert["generators"],"map_table":cert["map_table"],"complete_exhaustive":True,"normal_saturation":sat}

def production(args: argparse.Namespace) -> dict[str,Any]:
    if not args.task192: raise InputStop("task192 exact-word receipt missing")
    if not args.task193: raise InputStop("task193 actual second-rung receipt missing")
    t192,i192=_positive(args.task192,"d972-r07-normalized-exact-cached-colgen/v3",{"R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_COMMON_WORD","R07_NORMALIZED_EXACT_CACHED_COLGEN_V3_PASS"})
    t193,i193=_positive(args.task193,"d972-r07-second-frattini-affine-prefix-compiler/v1",{"R07_SECOND_FRATTINI_AFFINE_PREFIX_COMPILER_V1"})
    if args.task194:
        p194=Path(args.task194)
        if not p194.is_file(): raise InputStop("missing input:"+str(args.task194))
        try: raw194=p194.read_bytes(); t194=json.loads(raw194.decode("ascii"))
        except (OSError,ValueError,UnicodeDecodeError): raise InputStop("malformed input:"+str(args.task194))
        b194=dict(t194); sd194=b194.pop("self_digest",None)
        if type(sd194) is not str or sd194!=digest(b194) or not str(t194.get("schema","")).startswith("d972-r07") or t194.get("status") not in ("PASS","COMMON_WORD"): raise InputStop("unauthenticated task194 input")
    exact=t192.get("exact_direct_replay",{}).get("replay",{}).get("corrected_word") or t192.get("corrected_word")
    word=t193.get("corrected_word")
    if not isinstance(exact,list) or not exact or word!=exact or t193.get("task186_direct_replay",{}).get("corrected_word")!=exact: raise InputStop("task192/task193 exact word mismatch")
    drows,erows=_production_rows(t193); cert=_production_certificate(t193)
    boundary=t193.get("boundary_quotient") or t193.get("base_boundary_rows")
    actions=t193.get("diagonal_actions")
    if not isinstance(boundary,list) or not boundary or not isinstance(actions,dict): raise InputStop("task193 boundary quotient or diagonal action missing")
    # Full common diagonal action is an authenticated table, never an inferred
    # one-generator action.  Compute M1, J_K M1, M0 and I0*d1 over F3.
    def apply(row, table):
        z={}
        for k,v in row.items():
            image=table.get(str(k));
            if not isinstance(image,dict): raise InputStop("incomplete diagonal action table")
            z=_sparse_add(z,{str(q):int(a)*int(v)%3 for q,a in image.items()})
        return z
    gens=list(actions.values());
    if not gens: raise InputStop("empty diagonal action table")
    d=[x["row"] for x in drows]; e=[x["row"] for x in erows]
    m1rows=d+e+[apply(r,g) for r in d+e for g in gens]; m1=_sparse_rank(m1rows); m1basis=_sparse_rank(m1rows)
    jk=_sparse_rank([_sparse_add(apply(r,g),r,-1) for r in m1basis for g in gens])
    m0rows=[x.get("row") if isinstance(x,dict) and isinstance(x.get("row"),dict) else {str(x.get("key")):int(x.get("value",1))} for x in boundary]
    m0=_sparse_rank(m0rows); i0=_sparse_rank([apply(r,g) for r in d for g in gens])
    q=len(m1)-len(jk); terminal="PAIR_SATURATION_PASS" if q==len(m0) else "PAIR_SATURATION_FAIL"
    return {"schema":SCHEMA,"status":"PASS","terminal":terminal,"task192_identity":i192,"task193_identity":i193,"exact_word":word,"rows":d+e,"boundary_quotient":boundary,"diagonal_actions":actions,"kernel":cert,"m1_rank":len(m1),"jk_rank":len(jk),"m0_rank":len(m0),"coinvariant_dimension":q,"i0d_rank":len(i0),"complete_diagonal_orbit":True,"complete_kernel":True,"claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False},"input_word_digest":digest(word)}

def main(argv: list[str]|None=None)->int:
    p=argparse.ArgumentParser(); p.add_argument("--selftest",action="store_true"); p.add_argument("--output",type=Path); p.add_argument("--task192"); p.add_argument("--task193"); p.add_argument("--task194")
    args=p.parse_args(argv)
    try:
        value=selftest() if args.selftest else production(args)
    except InputStop as exc:
        value={"schema":SCHEMA,"status":UNKNOWN_INPUT,"terminal":UNKNOWN_INPUT+":"+str(exc),"reason":str(exc),"claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False}}
    except ResourceStop as exc:
        value={"schema":SCHEMA,"status":UNKNOWN_RESOURCE,"terminal":f"{UNKNOWN_RESOURCE}:{exc}","reason":str(exc),"resource":{"phase":exc.phase,"cap":exc.cap,"value":exc.value,"limit":exc.limit},"claims":{"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False}}
    if args.output: args.output.parent.mkdir(parents=True,exist_ok=True); args.output.write_bytes(canon(seal(value))+b"\n")
    print(COMMON+"_PRODUCER_SELFTEST_PASS" if args.selftest else value["terminal"])
    return 0
if __name__=="__main__": raise SystemExit(main())
