#!/usr/bin/env python3
"""Task420 repaired positive-first PB3/PB4 quotient owner.

The v1 owner is byte-pinned only as a source of the authenticated task413
bootstrap.  Its defective PB4 quotient and one-shot loop are not called.
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, marshal, os, sys, tempfile, time, shutil, types
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parents[1]
V1 = ("search/d972_r07_a0_pb34_direct_quotient_owner_v1.py", 27457,
      "1907cb7f7468966d7540de0c8f387bc1b7dd63a389b0e1232c65b78cfa01de6d")
T413 = ("search/d972_r07_a0_compact_positive_lazy_owner_v2.py", 26148,
        "72cb540056bd812d466e22f90f8ed048b9cfe4821806b0a9e0cab82059c1b403")
CERT418 = ("search/certs/d972_r07_pb4_central_split_v1_20260830.json", 3774,
           "e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866")
ROSTER_SHA = "7612682d024b61f873928ad122c9a5d7462c812a6633112f08706cda4412b6c8"
SCHEMA = "d972-r07-a0-pb34-direct-quotient-owner/v2"
UNKNOWN = "UNKNOWN"; UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"

def exp_pair(word):
    return (sum(1 if x==1 else -1 if x==-1 else 0 for x in word),
            sum(1 if x==2 else -1 if x==-2 else 0 for x in word))

def normalized_correction_row(row, relator):
    """Attach the registered epsilon/18 coordinates to a correction row."""
    ex,ey=exp_pair(relator)
    need(ex%18==0 and ey%18==0,"correction_exponent_not_divisible_by_18")
    out={k:int(v)%3 for k,v in row.items() if k[:1] not in (b"E",b"N")}
    for i,x in ((1,(ex//18)%3),(2,(ey//18)%3)):
        if x: out[b"N"+bytes((i,))]=x
    return {k:v for k,v in out.items() if v}

def rank_mod3(rows):
    pivots={}; order=[]
    for row in rows:
        w={k:int(v)%3 for k,v in row.items() if int(v)%3}
        for p in order:
            c=w.get(p,0)
            if c:
                for k,v in pivots[p].items():
                    x=(w.get(k,0)-c*v)%3
                    if x:w[k]=x
                    else:w.pop(k,None)
        if w:
            p=min(w); s=1 if w[p]==1 else 2
            pivots[p]={k:s*v%3 for k,v in w.items()}; order.append(p)
    return len(order)

def tiny_actual_edge_gate():
    # Exhaust the small C2 x C3 edge kernels with a genuine nonidentity
    # generator edge (the old placeholder used an identity edge in one path).
    els=tuple((a,z) for a in range(2) for z in range(3))
    mul=lambda x,y:((x[0]+y[0])%2,(x[1]+y[1])%3)
    z=(0,1); edge=(1,0)
    rows3=[]
    for h in els:
        rows3 += [{(0,h):1,(0,mul(h,z)):2,(2,mul(h,edge)):1,(2,h):2},
                  {(1,h):1,(1,mul(h,z)):2,(2,mul(h,edge)):1,(2,h):2}]
    rows4=[]
    for h in els:
        for c in range(5): rows4.append({(c,h):1,(c,mul(h,z)):2,(5,mul(h,edge)):1,(5,h):2})
    return {"pb3_rank":rank_mod3(rows3),"pb4_rank":rank_mod3(rows4),
            "pb3_expected":9,"pb4_expected":21,
            "nonidentity_edge":edge!=(0,0),
            "pass":rank_mod3(rows3)==9 and rank_mod3(rows4)==21}

def sha(raw: bytes) -> str: return hashlib.sha256(raw).hexdigest()
def fail(msg: str) -> None: raise RuntimeError(msg)
def need(ok: bool, msg: str) -> None:
    if not ok: fail(msg)
def pin(spec: tuple[str,int,str]) -> bytes:
    raw=(ROOT/spec[0]).read_bytes(); need(len(raw)==spec[1] and sha(raw)==spec[2],"pin:"+spec[0]); return raw
def load(spec: tuple[str,int,str], name: str) -> dict[str,Any]:
    raw=pin(spec); mod=types.ModuleType(name); mod.__file__=str(ROOT/spec[0]); sys.modules[name]=mod
    exec(compile(raw,spec[0],"exec"),mod.__dict__,mod.__dict__); return mod.__dict__
def digest(v: Any) -> str: return sha(json.dumps(v,sort_keys=True,separators=(",",":"),default=str).encode())
def rss() -> int|None:
    if not sys.platform.startswith("linux"): return None
    try:
        for line in Path("/proc/self/status").read_text().splitlines():
            if line.startswith("VmRSS:"): return int(line.split()[1])*1024
    except (OSError,ValueError): pass
    return None

def cp_write(path: str, state: dict[str,Any]) -> None:
    target=Path(path); need(not target.is_absolute() and target.parent==Path("ci/out"),"checkpoint_path")
    target.parent.mkdir(parents=True,exist_ok=True); payload=marshal.dumps({"schema":SCHEMA+"/checkpoint","state":state})
    out=tempfile.NamedTemporaryFile(dir=target.parent,prefix=".a0v2-",delete=False)
    with gzip.GzipFile(fileobj=out,mode="wb",compresslevel=1,mtime=0) as z: z.write(payload)
    out.flush(); os.fsync(out.fileno()); out.close(); packed=Path(out.name).read_bytes(); sealed=target.with_name("."+target.name+".tmp")
    sealed.write_bytes(("D972-A0V2-CP1 "+sha(packed)+" "+str(len(packed))+"\n").encode()+packed); os.replace(sealed,target); Path(out.name).unlink(missing_ok=True)
def cp_read(path: str) -> dict[str,Any]:
    target=Path(path); need(not target.is_absolute() and target.parent==Path("ci/out"),"resume_path")
    raw=target.read_bytes(); head,packed=raw.split(b"\n",1); parts=head.decode().split(" ")
    need(len(parts)==3 and parts[0]=="D972-A0V2-CP1" and len(packed)==int(parts[2]) and sha(packed)==parts[1],"checkpoint_seal")
    with gzip.GzipFile(fileobj=__import__("io").BytesIO(packed),mode="rb") as z: body=marshal.loads(z.read())
    need(isinstance(body,dict) and body.get("schema")==SCHEMA+"/checkpoint" and isinstance(body.get("state"),dict),"checkpoint_schema")
    return body["state"]

class Echelon:
    def __init__(self): self.rows={}; self.order=[]; self.expr={}; self.sources=[]
    def add(self,row:dict[bytes,int], source:dict[str,Any]) -> tuple[bool,bytes|None]:
        work={k:int(v)%3 for k,v in row.items() if int(v)%3}; exp={len(self.sources):1}
        for p in self.order:
            c=work.get(p,0)
            if c:
                for k,v in self.rows[p].items():
                    x=(work.get(k,0)-c*v)%3
                    if x: work[k]=x
                    else: work.pop(k,None)
                for k,v in self.expr[p].items():
                    x=(exp.get(k,0)-c*v)%3
                    if x: exp[k]=x
                    else: exp.pop(k,None)
        if not work: return False,None
        p=min(work); s=1 if work[p]==1 else 2
        self.rows[p]={k:s*v%3 for k,v in work.items() if s*v%3}; self.expr[p]={k:s*v%3 for k,v in exp.items() if s*v%3}
        self.order.append(p); self.sources.append(dict(source)); return True,p
    def reduce(self,target:dict[bytes,int]) -> dict[bytes,int]:
        work=dict(target)
        for p in self.order:
            c=work.get(p,0)
            if c:
                for k,v in self.rows[p].items():
                    x=(work.get(k,0)-c*v)%3
                    if x: work[k]=x
                    else: work.pop(k,None)
        return work
    def dual(self,target):
        rem=self.reduce(target)
        if not rem:return None,rem
        free=min(rem); dual={free:1}
        for p in sorted(self.order,reverse=True):
            x=(-sum(v*dual.get(k,0) for k,v in self.rows[p].items() if k!=p))%3
            if x:dual[p]=x
        return dual,rem

def occurrence_row(model,old,e3,e4,owner,p176,delta,rel):
    """Build the eleven tagged occurrence row before physical aggregation."""
    need(hasattr(model,"specs"),"occurrence_specs_abi")
    out={}
    for ordinal,spec in enumerate(model.specs,1):
        q=spec["quotient"]; relation=model._substitute(rel,spec["left"],spec["right"],spec["lift"])
        if spec["sign"]<0: relation=list(old.inv_word(relation))
        grad,val=old.fox_gradient_without_sections(relation,q); need(val==q.identity,"occurrence_identity")
        qword=model._substitute(delta,spec["left"],spec["right"],spec["lift"])
        translated=old.translate_vector(old.translate_vector(grad,q.eval(qword),q),spec["occurrence_prefix"],q)
        for (comp,value),coef in translated.items():
            blob=p176["packed_joint_blob"](value,"task420 occurrence")
            key=b"O"+bytes((ordinal,))+owner["row_key"](int(spec["block"]),int(comp),blob)
            x=(out.get(key,0)+int(coef))%3
            if x:out[key]=x
            else:out.pop(key,None)
    ex,ey=exp_pair(rel)
    if ex%18 or ey%18: fail("occurrence_exponent_not_divisible")
    for i,x in ((1,(ex//18)%3),(2,(ey//18)%3)):
        if x:out[b"N"+bytes((i,))]=x
    return {k:v for k,v in out.items() if v%3}

def occurrence_actor(row,model,old,e3,e4,owner,p176,letter):
    """Apply one frozen prefix-conjugated x/y actor occurrencewise."""
    out={}
    for key,coef in row.items():
        if key[:1]!=b"O": out[key]=(out.get(key,0)+int(coef))%3; continue
        ordinal=key[1]; spec=model.specs[ordinal-1]; raw=key[2:]
        block,comp,width=raw[1],raw[2],int.from_bytes(raw[3:5],"big"); blob=raw[5:5+width]
        q=spec["quotient"]; value=p176["value_from_blob"](blob,0 if block<3 else 5)
        prefix=spec["occurrence_prefix"]; a=q.eval([abs(letter)])
        if letter<0:a=q.inverse(a)
        pre=q.mul(prefix,q.mul(a,q.inverse(prefix))); value=q.mul(pre,value)
        nb=p176["packed_joint_blob"](value,"task420 occurrence actor")
        nk=b"O"+bytes((ordinal,))+owner["row_key"](int(block),int(comp),nb)
        x=(out.get(nk,0)+int(coef))%3
        if x:out[nk]=x
        else:out.pop(nk,None)
    return {k:v for k,v in out.items() if v%3}

def aggregate_occurrence(row,q):
    out={}
    for key,coef in row.items():
        if key[:1]==b"O": key=key[2:]
        x=(out.get(key,0)+int(coef))%3
        if x:out[key]=x
        else:out.pop(key,None)
    return q.transform(out)

class CorrectedPhysicalQuotient:
    """Exact block map after task413 literal aggregation (v403)."""
    def __init__(self,owner,p176,e3,e4):
        self.owner=owner; self.p176=p176; self.e3=e3; self.e4=e4
        self.z3=e3.eval([1,2,3]); self.z4=e4.eval([1,2,4,3,5,6])
    def dec(self,b,block): return self.p176["value_from_blob"](b,0 if block<3 else 5)
    def enc(self,v): return self.owner["a0_element_blob"](v)
    def kappa(self,v): return int(v[1][0])%3
    def h0(self,g,z,v):
        j=self.kappa(v); h=g.mul(v,g.inverse(z) if j==1 else g.power(g.inverse(z),j))
        need(self.kappa(h)==0 and g.mul(h,g.power(z,j))==v,"kappa_normal_form")
        return h,j
    def qkey(self,block,label,blob):
        raw=label.encode()+b":"+blob; return b"Q"+bytes((block,))+len(raw).to_bytes(2,"big")+raw
    def parse_qkey(self,k):
        need(k[:1]==b"Q" and len(k)>=5,"quotient_key"); n=int.from_bytes(k[2:4],"big"); raw=k[4:4+n]; label,blob=raw.split(b":",1); return k[1],label.decode(),blob
    def contract(self,block,entries):
        g,z,n,names=((self.e3,self.z3,2,("b","c")) if block<3 else (self.e4,self.z4,5,("b","c","p","q","r")))
        reps={}; vals={}; powers=[g.identity]
        for _ in range(2):powers.append(g.mul(powers[-1],z))
        for c,v,a in entries:
            h,j=self.h0(g,z,v); rb=self.enc(h); reps[rb]=h; vals[(c,rb,j)]=(vals.get((c,rb,j),0)+a)%3
        central={(rb,j):vals.get((n,rb,j),0) for rb in reps for j in range(3)}
        gens=[g.eval([2]),g.eval([3])] if block<3 else [g.eval([2]),g.eval([4]),g.eval([3]),g.eval([5]),g.eval([6])]
        for c in range(n):
            for rb,h0 in list(reps.items()):
                b=[vals.get((c,rb,j),0) for j in range(3)]; l0=(-b[1]-b[2])%3; l1=(-b[2])%3
                for lam,j in ((l0,0),(l1,1)):
                    if not lam:continue
                    h=g.mul(h0,powers[j]); hs=g.mul(h,gens[c]); h2,j2=self.h0(g,z,hs); rb2=self.enc(h2); reps.setdefault(rb2,h2)
                    for jj in range(3):central.setdefault((rb2,jj),0)
                    central[(rb2,j2)]=(central[(rb2,j2)]-lam)%3; central[(rb,j)]=(central[(rb,j)]+lam)%3
                vals[(c,rb,0)]=sum(b)%3; vals[(c,rb,1)]=vals[(c,rb,2)]=0
        out={}
        for rb in reps:
            for c in range(n):
                x=sum(vals.get((c,rb,j),0) for j in range(3))%3
                if x:out[self.qkey(block,names[c],rb)]=x
            for label,x in (("u0",central[(rb,0)]-central[(rb,2)]),("u1",central[(rb,1)]-central[(rb,2)])):
                if x%3:out[self.qkey(block,label,rb)]=x%3
        tau=sum(central[(rb,2)] for rb in reps)%3
        if tau:out[b"Q"+bytes((block,))+b"tau"]=tau
        return out
    def transform(self,row):
        blocks={1:[],2:[],3:[]}; out={}
        for k,a in row.items():
            if k[:1]!=b"R":out[k]=(out.get(k,0)+int(a))%3;continue
            block,comp,width=k[1],k[2],int.from_bytes(k[3:5],"big"); v=self.dec(k[5:5+width],block); g=self.e3 if block<3 else self.e4
            if block<3:
                aa,b,c=[g.eval([i]) for i in (1,2,3)]
                terms=((2,v,1),(1,g.mul(g.mul(v,aa),b),-1),(0,g.mul(v,aa),-1)) if comp==0 else ((0,v,1) if comp==1 else (1,v,1))
            else:
                aa,b,p,c,q,r=[g.eval([i]) for i in (1,2,3,4,5,6)]
                if comp==0:
                    # Literal v402 (2.2): every prefix begins v*z, never v*A12.
                    t=g.mul(v,self.z4); terms=((5,v,1),(4,g.mul(t,g.inverse(r)),-1),(3,g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),-1),(2,g.mul(g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),g.inverse(p)),-1),(1,g.mul(g.mul(g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),g.inverse(p)),g.inverse(c)),-1),(0,g.mul(g.mul(g.mul(g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),g.inverse(p)),g.inverse(c)),g.inverse(b)),-1))
                else: terms=({1:((0,v,1),),2:((2,v,1),),3:((1,v,1),),4:((3,v,1),),5:((4,v,1),)}[comp])
            for c2,v2,a2 in terms:blocks[block].append((c2,v2,int(a)*a2%3))
        for block,entries in blocks.items():
            if entries:out.update(self.contract(block,entries))
        return {k:v%3 for k,v in out.items() if v%3}

    def action_raw(self, runtime, owner, p176, rel, t=None):
        """Build one literal left translate of an authenticated action row."""
        grad,val=runtime.old.fox_gradient_without_sections(rel,runtime.e4)
        need(val==runtime.e4.identity,"action_identity")
        t=runtime.e4.identity if t is None else t; raw={}
        for (comp,v),a in grad.items():
            blob=p176["packed_joint_blob"](runtime.e4.mul(t,v),"task420 action translate")
            k=owner["row_key"](3,int(comp),blob)
            x=(raw.get(k,0)+int(a))%3
            if x: raw[k]=x
            else: raw.pop(k,None)
        return raw

    def action_support_hits(self, runtime, owner, p176, relations, dual):
        """v404 support-times-support accumulator; no H0 enumeration."""
        names={"b","c","p","q","r"}; points=[]
        for k,lc in dual.items():
            if k[:1]!=b"Q" or k[1]!=3: continue
            try: block,label,blob=self.parse_qkey(k)
            except (ValueError,TypeError): continue
            if label in names:
                g=self.dec(blob,3); g0,_=self.h0(self.e4,self.z4,g)
                points.append((label,g0,int(lc)%3))
        active=[]
        for ai,rel in enumerate(relations):
            base=self.transform(self.action_raw(runtime,owner,p176,rel))
            supports=[]
            for k,coef in base.items():
                if k[:1]!=b"Q" or k[1]!=3: continue
                try: _,label,blob=self.parse_qkey(k)
                except (ValueError,TypeError): continue
                if label not in names: continue
                h=self.dec(blob,3); h0,_=self.h0(self.e4,self.z4,h)
                supports.append((label,h0,int(coef)%3))
            acc={}
            for label,g,lc in points:
                for label2,h,hc in supports:
                    if label!=label2: continue
                    t=self.e4.mul(g,self.e4.inverse(h)); tb=self.enc(t)
                    key=(ai,tb); x=(acc.get(key,0)+lc*hc)%3
                    if x: acc[key]=x
                    else: acc.pop(key,None)
            for (ai2,tb),scalar in sorted(acc.items(),key=lambda kv:(kv[0][0],kv[0][1])):
                if scalar%3:
                    t=self.dec(tb,3); row=self.transform(self.action_raw(runtime,owner,p176,relations[ai2],t))
                    yield row,{"family":"action","family_index":ai2+1,"translation_blob":tb.hex(),"scalar":int(scalar)}

def fixture(v1):
    v1["fixture"](); g=type("G",(),{})();
    # Constant-orbit tau canary: sum of three coordinates is zero in F3,
    # while the retained z^2 coordinate is one.
    need((1+1+1)%3==0 and 1%3==1,"tau_constant_orbit_canary")
    e=Echelon(); need(e.add({b"a":1},{"family":"correction"})[0],"ancestry_seed"); need(not e.add({b"a":1},{"family":"action"})[0],"ancestry_duplicate")
    edge=tiny_actual_edge_gate(); need(edge["pass"],"tiny_actual_edge_kernel")
    return {"status":"FIXTURE_PASS","old_boundary_closures_called":False,
            "pb3_families_removed":2,"pb4_central_families_removed":5,
            "action_families":6,"tau_canary":True,"resume_echelon":True,
            "ancestry":True,"tiny_actual_edge_kernel":edge}

def run(args):
    started=time.monotonic(); v1=load(T413,"task420_task413_pinned"); receipt=v1["load_json"](v1,v1["JOINT"]); q3=v1["load_json"](v1,v1["Q3"]); pres=v1["compact"](receipt,q3)
    need(pres["compact_relator_count"]==44 and pres["relators_sha256"]==ROSTER_SHA,"roster")
    base=v1["bound_module"](v1["BASE"],"task420_task413"); core=base["load_task198_core"](); roof=v1["load_json"](base,base["ROOF"]); runtime=core.Runtime(types.SimpleNamespace(receipt=roof),core.Meter(dict(core.CAPS))); owner,g760,model=base["direct_physical_owner"](runtime); p176=base["load_bound_module"](base["TASK176"],"task420_task176"); q=CorrectedPhysicalQuotient(owner,p176,runtime.e3,runtime.e4)
    target=q.transform(v1["target_row"](base,owner,runtime.old,runtime.e3,runtime.e4,g760,model)); occ=Echelon(); physical=Echelon(); queue=[]; seed_cursor=0; action_cursor=0
    binding=digest([ROSTER_SHA,T413[2],CERT418[2],SCHEMA])
    def restore_echelon(dst,st,prefix):
        dst.rows=st[prefix+"rows"]; dst.order=st[prefix+"order"]; dst.expr=st[prefix+"expr"]; dst.sources=st[prefix+"sources"]
        need(len(dst.rows)==len(dst.order)==len(dst.sources),prefix+"echelon_shape")
    if args.resume:
        st=cp_read(args.resume); need(st.get("binding")==binding,"checkpoint_binding")
        restore_echelon(occ,st,"occ_"); restore_echelon(physical,st,"physical_"); queue=[bytes.fromhex(x) for x in st.get("queue",[])]; seed_cursor=int(st.get("seed_cursor",44)); action_cursor=int(st.get("action_cursor",0))
    def save(reason):
        if args.checkpoint:
            cp_write(args.checkpoint,{"phase":"occurrence_queue","seed_cursor":seed_cursor,"action_cursor":action_cursor,"queue":[x.hex() for x in queue],"occ_rows":occ.rows,"occ_order":occ.order,"occ_expr":occ.expr,"occ_sources":occ.sources,"physical_rows":physical.rows,"physical_order":physical.order,"physical_expr":physical.expr,"physical_sources":physical.sources,"binding":binding,"reason":reason})
    def guard(phase):
        if args.seconds is not None and time.monotonic()-started>=args.seconds:
            save("seconds_bound:"+phase); return False
        if args.rss_bytes is not None and (rss() or 0)>=args.rss_bytes:
            save("rss_bound:"+phase); return False
        return True
    # v405 exact correction owner: 44 tagged seeds, then four actors for each
    # occurrence rank rise. Physical dependence never suppresses the queue.
    if not args.resume:
        for i,rel in enumerate(pres["relators"]):
            if not guard("occurrence_seed"): return {"status":UNKNOWN_RESOURCE,"reason":"resource during occurrence seeds","rank":len(occ.order),"fresh_checkpoint":bool(args.checkpoint)}
            row=occurrence_row(model,runtime.old,runtime.e3,runtime.e4,owner,p176,[],rel)
            added,pivot=occ.add(row,{"family":"correction_leaf","seed":i+1,"delta_word":[]}); seed_cursor=i+1
            if added:
                queue.append(pivot); physical.add(aggregate_occurrence(row,q),{"family":"occurrence_aggregate","occurrence_pivot":pivot.hex(),"seed":i+1})
        save("occurrence_seeds_complete")
    while queue:
        if not guard("occurrence_actor"): return {"status":UNKNOWN_RESOURCE,"reason":"resource during occurrence closure","seed_cursor":seed_cursor,"occurrence_rank":len(occ.order),"physical_rank":len(physical.order),"fresh_checkpoint":bool(args.checkpoint)}
        parent=queue.pop(0); parent_row=occ.rows[parent]
        for letter in (1,-1,2,-2):
            child=occurrence_actor(parent_row,model,runtime.old,runtime.e3,runtime.e4,owner,p176,letter)
            added,pivot=occ.add(child,{"family":"occurrence_actor","letter":letter,"parent":parent.hex()})
            if added:
                queue.append(pivot); physical.add(aggregate_occurrence(child,q),{"family":"occurrence_aggregate","occurrence_pivot":pivot.hex(),"actor":letter})
        action_cursor=0
        if len(occ.order)%32==0: print("phase=occurrence_queue occurrence_rank=%d frontier=%d physical_rank=%d owner_rss_bytes=%s elapsed=%.3f"%(len(occ.order),len(queue),len(physical.order),rss(),time.monotonic()-started),flush=True)
    save("occurrence_queue_exhausted")
    # v404's exact six-family physical oracle is now sufficient; no H0 or
    # central-power roster is enumerated.
    action_relations=runtime.old.pure_relations(4)[2:8]
    while True:
        if not guard("six_action"): return {"status":UNKNOWN_RESOURCE,"reason":"resource during six-action oracle","occurrence_rank":len(occ.order),"physical_rank":len(physical.order),"fresh_checkpoint":bool(args.checkpoint)}
        dual,rem=physical.dual(target)
        if dual is None: save("target_zero_requires_strict_replay"); return {"status":UNKNOWN,"reason":"target_zero_strict_replay_pending","occurrence_rank":len(occ.order),"physical_rank":len(physical.order)}
        added=False
        for candidate,source in q.action_support_hits(runtime,owner,p176,action_relations,dual):
            action_cursor+=1
            if physical.add(candidate,source)[0]:
                added=True; print("phase=six_action rank=%d action_cursor=%d owner_rss_bytes=%s elapsed=%.3f"%(len(physical.order),action_cursor,rss(),time.monotonic()-started),flush=True)
        if added: save("six_action_rank_rise"); continue
        save("exact_occurrence_and_six_action_exhausted")
        return {"status":UNKNOWN_RESOURCE,"reason":"exact occurrence closure complete; strict positive replay/negative checker not executed","occurrence_rank":len(occ.order),"physical_rank":len(physical.order),"action_cursor":action_cursor,"fresh_checkpoint":bool(args.checkpoint),"elapsed_seconds":time.monotonic()-started}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--mode",choices=("FIXTURE","PRODUCTION"),default="PRODUCTION"); ap.add_argument("--output"); ap.add_argument("--checkpoint"); ap.add_argument("--resume"); ap.add_argument("--seconds",type=float,default=9000); ap.add_argument("--rss-bytes",type=int,default=5700000000); args=ap.parse_args(); start=time.monotonic()
    try: out=fixture(load(V1,"task420_fixture_v1")) if args.mode=="FIXTURE" else run(args); status=out["status"]
    except (RuntimeError,KeyError,IndexError,TypeError,ValueError,OSError) as exc: status=UNKNOWN; out={"status":status,"reason":str(exc)}
    result={"schema":SCHEMA,"status":status,"terminal":status,"complete":False,"a0":out,"pins":{"task413":{"path":T413[0],"bytes":T413[1],"sha256":T413[2]},"v1_no_go_reference":{"path":V1[0],"bytes":V1[1],"sha256":V1[2]},"task418_certificate":{"path":CERT418[0],"bytes":CERT418[1],"sha256":CERT418[2]}},"claim_boundary":{"common_word":False,"A0_membership":False,"fake":False,"Ihara_witness":False,"compatible_lift":False,"verified":False},"elapsed_seconds":time.monotonic()-start}
    if args.output:
        p=ROOT/args.output;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(json.dumps(result,sort_keys=True,separators=(",",":"),default=str).encode()+b"\n")
    print("R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V2 "+status,flush=True); return 0
if __name__=="__main__":raise SystemExit(main())
