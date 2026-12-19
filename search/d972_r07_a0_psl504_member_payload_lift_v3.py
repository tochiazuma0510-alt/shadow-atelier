#!/usr/bin/env python3
"""Canonical v3 producer for the bounded PSL504 literal payload repair."""
import ast, hashlib, json, re
from collections import defaultdict
from pathlib import Path

R = Path(__file__).resolve().parents[1]
V2 = R / "search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json"
W = R / "scratchpad/a0_v2_words.json"
G = R / "scratchpad/fuda1_a0_rmax_data.g"
T543 = R / "sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md"
CAP = Path(r"C:\Users\81905\AppData\Local\Temp\task539_psl504_producer_stdout.json")
V2_PIN = (9701, "29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2")
WORDS_PIN = (106133, "fb191e30d269b5392acbebfce914905eeb0d10ed4292eac31bbbcb928ae62612")
CAP_PIN = (3799820, "0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2")
RAW_DIGEST = "1b21f56f2309793719a9b004df1b1a7b157bac413ede22edb5adc39b6b2ba142"
TASK543_SHA = "680771157c6e0f4ec06f5f111c213c9d4ac11603268f70205df442501c6cf1b9"
QRES_SHA = "922995928c0616177a0c6dff45b1b7366b07258c4f202409e3e97f5080cd60fa"
I9, I36 = tuple(range(9)), tuple(range(36))
OO = [((1,), (2,)), ((1,), (-1,-2)), ((2,), (-1,-2)), ((-2,-1),(1,)), ((1,),(2,)), ((-2,-1),(2,))]

def H(x): return hashlib.sha256(x).hexdigest()
def M(a,b): return tuple(b[x] for x in a)
def V(a):
    z = [0] * len(a)
    for i,j in enumerate(a): z[j] = i
    return tuple(z)
def wi(w): return tuple(-x for x in w[::-1])
def wm(*pp):
    z = []
    for p in pp:
        for x in p:
            if z and z[-1] == -x: z.pop()
            else: z.append(x)
    return tuple(z)
def sub(w,x,y): return wm(*[x if q == 1 else y if q == 2 else wi(x) if q == -1 else wi(y) for q in w])
def ev(w,im):
    z = tuple(range(len(im[0])))
    for q in w: z = M(z, im[abs(q)-1] if q > 0 else V(im[abs(q)-1]))
    return z
def fx(w,im,ix):
    out, p = {}, tuple(range(len(im[0])))
    for q in w:
        j = abs(q)-1
        if q > 0: k, d, p = (j,ix[p]), 1, M(p,im[j])
        else: p = M(p,V(im[j])); k, d = (j,ix[p]), -1
        out[k] = (out.get(k,0) + d) % 3
        if not out[k]: out.pop(k)
    return out
def norm(w,ma,mc,pb,ix):
    out = {}
    for (j,h),v in fx(w,(ma,mc),ix).items():
        p = E_LIST[h]
        if j == 0:
            for k,d in [((0,0),1), ((1,ix[M(p,ma)]),-1), ((2,ix[M(M(p,ma),pb)]),-1)]:
                out[k] = (out.get(k,0) + d*v) % 3
                if not out[k]: out.pop(k)
        else: out[(2,h)] = (out.get((2,h),0) + v) % 3
    return out
def tagged(w,a,c,pb,ix):
    out = {}
    for t,(x,y) in enumerate(OO):
        for k,v in norm(sub(w,x,y),a,c,pb,ix).items():
            q = (t,k[0],k[1]); out[q] = (out.get(q,0) + v) % 3
            if not out[q]: out.pop(q)
    return out
def add(a,b,s=1):
    out = dict(a)
    for k,v in b.items():
        q = (out.get(k,0) + s*v) % 3
        if q: out[k] = q
        else: out.pop(k,None)
    return out
def agg(r,sh):
    out = {}
    for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
        for (tt,j,h),v in r.items():
            if tt == t:
                k = (bl,j,sh[t][h]); out[k] = (out.get(k,0) + sg*v) % 3
                if not out[k]: out.pop(k)
    return out
def canonical(raw):
    d = defaultdict(int)
    for i,w,v in raw:
        z = []
        for q in w:
            if z and z[-1] == -q: z.pop()
            else: z.append(q)
        d[(int(i),tuple(z))] = (d[(int(i),tuple(z))] + int(v)) % 3
    return [(i,w,v) for (i,w),v in sorted(d.items()) if v]

def main():
    global ES, E_LIST
    if CAP.stat().st_size != CAP_PIN[0] or H(CAP.read_bytes()) != CAP_PIN[1]: raise RuntimeError("capture_pin")
    if V2.stat().st_size != V2_PIN[0] or H(V2.read_bytes()) != V2_PIN[1]: raise RuntimeError("v2_certificate_pin")
    if W.stat().st_size != WORDS_PIN[0] or H(W.read_bytes()) != WORDS_PIN[1]: raise RuntimeError("words_pin")
    old = json.loads(V2.read_text()); D = json.loads(W.read_text())
    raw = [(int(i),tuple(w),int(v)) for i,w,v in old["literal_terms"]]
    raw_ser = [[i,list(w),v] for i,w,v in raw]
    if len(raw) != 553 or H(json.dumps(raw_ser,separators=(",",":" )).encode()) != RAW_DIGEST: raise RuntimeError("raw_payload_pin")
    q36 = [tuple(x-1 for x in row) for row in D["Q0_marked_permutations"]]
    aq,cq = q36; a,c = aq[:9],cq[:9]; b = V(M(c,a));
    if M(M(a,b),c) != I9: raise RuntimeError("marked_psl_relation")
    ES = {I9:0}; els = [I9]; todo = [I9]
    while todo:
        p = todo.pop()
        for g in (a,c,V(a),V(c)):
            z = M(p,g)
            if z not in ES: ES[z] = len(els); els.append(z); todo.append(z)
    if len(els) != 504: raise RuntimeError("group_size")
    E_LIST = els
    rels = D["relators"]
    # PB3 boundary gate: actual Fox rows, followed by the exact Tietze map.
    bq = V(M(cq,aq))
    GEN, GINV = (aq,bq,cq), (V(aq),V(bq),V(cq))
    def fox_abc(w):
        out, p = {}, I36
        for q in w:
            j=abs(q)-1
            if q > 0: k,d,p=(j,p),1,M(p,GEN[j])
            else: p=M(p,GINV[j]); k,d=(j,p),-1
            out[k]=(out.get(k,0)+d)%3
            if not out[k]: out.pop(k)
        return out,p
    def coarse(gr):
        out={}
        for (j,p),v in gr.items():
            keys = [((0,I36),v), ((1,M(p,aq)),-v), ((2,M(M(p,aq),bq)),-v)] if j==0 else [((1,p),v)] if j==1 else [((2,p),v)]
            for k,d in keys:
                out[k]=(out.get(k,0)+d)%3
                if not out[k]: out.pop(k)
        return out
    def left_translate(gr,t): return {(j,M(t,p)):v for (j,p),v in gr.items()}
    for pb3 in D["PB3_original_relations"]:
        row,value=fox_abc(pb3)
        if value != I36 or coarse(row): raise RuntimeError("pb3_boundary")
        # The coarse map is left-equivariant; hence a zero base row has zero
        # coarse image for every left translate (the listed generators are a canary).
        if any(coarse(left_translate(row,t)) for t in (I36,aq,cq,V(aq),V(cq))): raise RuntimeError("pb3_equivariance")
    # Six-occurrence compact seed identities in Q0.
    seed_ids = 0
    for w in rels:
        for x,y in OO:
            if ev(sub(w,x,y),(aq,cq)) != I36: raise RuntimeError("q0_seed_identity")
            seed_ids += 1
    # Actor equivariance for every seed (PSL504 and Q0 checks use the same convention).
    def actor_occurrence(l,x,y):
        return x if l == 1 else wi(x) if l == -1 else y if l == 2 else wi(y)
    imgs = {}
    for l in (1,-1,2,-2):
        imgs[l] = tuple(tuple(ES[M(els[ES[ev(actor_occurrence(l,x,y),(a,c))]],els[h])] for h in range(504)) for x,y in OO)
    for i,w in enumerate(rels):
        base = tagged(w,a,c,b,ES)
        for l in (1,-1,2,-2):
            lhs = { (t,j,imgs[l][t][h]):v for (t,j,h),v in base.items() }
            rhs = tagged(wm((l,),w,wi((l,))),a,c,b,ES)
            if lhs != rhs: raise RuntimeError("actor_identity")
    lit = canonical(raw)
    lit_ser = [[i,list(w),v] for i,w,v in lit]
    lit_digest = H(json.dumps(lit_ser,separators=(",",":" )).encode())
    if len(lit) != 388 or lit_digest != "a795b9e00c464af4339835d456439a483a4c908bb9411be0829d92a9f8696148": raise RuntimeError("canonical_count_digest")
    literal_q0_ids = 0
    for i,w,v in lit:
        cw = wm(w,rels[i-1],wi(w))
        for x,y in OO:
            if ev(sub(cw,x,y),(aq,cq)) != I36: raise RuntimeError("q0_literal_identity")
            literal_q0_ids += 1
    # PSL target and replay.
    g = D["g760"]
    sh = [tuple(ES[M(els[ES[ev(sub(g,x,y),(a,c))]],els[h])] for h in range(504)) for x,y in OO]
    ps = {}
    for i,w,v in lit: ps = add(ps,agg(tagged(wm(w,rels[i-1],wi(w)),a,c,b,ES),sh),v)
    h1 = wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0])); h2 = wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3]))); target = {}
    for k,v in norm(h1,a,c,b,ES).items(): target[(0,k[0],k[1])] = (-v) % 3
    for k,v in norm(h2,a,c,b,ES).items(): target[(1,k[0],k[1])] = (target.get((1,k[0],k[1]),0)-v) % 3
    target = {k:v for k,v in target.items() if v}
    if ps != target: raise RuntimeError("psl_replay")
    # Exact coefficient-by-coefficient divisibility and normalized exponent.
    ne = [0,0]
    for i,w,v in lit:
        ex = [sum(1 if q==j else -1 if q==-j else 0 for q in rels[i-1]) for j in (1,2)]
        if any(e % 18 for e in ex): raise RuntimeError("exponent_divisibility")
        ne = [(ne[j] + v*(ex[j]//18)) % 3 for j in (0,1)]
    if tuple(ne) != (0,0): raise RuntimeError("normalized_exponent")
    # Q0 residual, independently materialised sparsely.
    def fxf(w):
        out,p = {},I36
        for q in w:
            j=abs(q)-1
            if q>0: k,d,p=(j,p),1,M(p,(aq,cq)[j])
            else: p=M(p,V((aq,cq)[j])); k,d=(j,p),-1
            out[k]=(out.get(k,0)+d)%3
            if not out[k]: out.pop(k)
        return out
    def nf(w):
        out={}
        for (j,p),v in fxf(w).items():
            if j==0:
                for k,d in [((0,0),1),((1,M(p,aq)),-1),((2,M(M(p,aq),bq)),-1)]: out[k]=(out.get(k,0)+d*v)%3; out.pop(k,None) if not out[k] else None
            else: out[(2,p)]=(out.get((2,p),0)+v)%3
        return out
    def tf(w):
        out={}
        for t,(x,y) in enumerate(OO):
            for (j,p),v in nf(sub(w,x,y)).items(): out[(t,j,p)]=(out.get((t,j,p),0)+v)%3
        return {k:v for k,v in out.items() if v}
    def aqg(r):
        out={}
        for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
            for (tt,j,p),v in r.items():
                if tt==t:
                    k=(bl,j,M(gsh[t],p)); out[k]=(out.get(k,0)+sg*v)%3
                    if not out[k]: out.pop(k)
        return out
    aq,cq = q36; bq = V(M(cq,aq)); gsh = [ev(sub(g,x,y),(aq,cq)) for x,y in OO]
    h1q=wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0])); h2q=wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3])))
    res={(0,j,p):(-v)%3 for (j,p),v in nf(h1q).items()}
    for (j,p),v in nf(h2q).items(): res[(1,j,p)]=(res.get((1,j,p),0)-v)%3
    for i,w,v in lit: res=add(res,aqg(tf(wm(w,rels[i-1],wi(w)))),-v)
    res={k:v for k,v in res.items() if v}; enc=sorted((bl,j,list(p),v) for (bl,j,p),v in res.items())
    projection={}
    for bl,j,p,v in enc:
        k=(bl,j,tuple(p[:9])); projection[k]=(projection.get(k,0)+v)%3
        if not projection[k]: projection.pop(k)
    if projection: raise RuntimeError("q0_projection")
    rd=H(json.dumps(enc,separators=(",",":" )).encode()); dist={str(j):sum(v==j for *_,v in enc) for j in (1,2)}
    if len(enc)!=82965 or rd!=QRES_SHA or dist != {"1":40794,"2":42171}: raise RuntimeError("q0_residual")
    core=old["core"]
    flags={"A0":False,"COMMON":False,"compatible_lift":False,"FAKE":False,"IHARA":False,"verified":False}
    frozen={"search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json":{"bytes":V2_PIN[0],"sha256":V2_PIN[1]},"scratchpad/a0_v2_words.json":{"bytes":WORDS_PIN[0],"sha256":WORDS_PIN[1]},"sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md":{"bytes":T543.stat().st_size,"sha256":H(T543.read_bytes())}}
    out={"schema":"d972-r07-a0-psl504-member-payload-lift/v3","terminal":"PSL504_FLOOR_MEMBER","raw_v2_term_count":len(raw),"raw_v2_term_digest":RAW_DIGEST,"literal_terms":lit_ser,"literal_term_count":len(lit),"literal_term_digest":lit_digest,"literal_max_conjugator_length":max(map(lambda z:len(z[1]),lit)),"literal_normalized_exponent_pair":ne,"psl504_replay":"PASS","pb3_boundary_gate":"PASS","pb3_relation_count":len(D["PB3_original_relations"]),"pb3_equivariance":"every left translate is zero by Fox/Tietze equivariance","q0_identity_counts":{"compact_seeds":seed_ids,"literal_conjugates":literal_q0_ids},"q0_residual":{"status":"MATERIALISED_PROBLEM","support_count":len(enc),"sha256":rd,"coefficient_distribution":dist,"projection_support_count":0,"recipe":"degree-36 replay of canonical literal terms; T_Q0 minus A_g(z0); no Q0 enumeration"},"flags":flags,"downstream_claim_flags":{"A0_NONMEMBER":False,"A0_COMMON":False,"compatible_lift":False,"FAKE":False,"IHARA":False,"verified":False},"core":core,"capture_sha256":CAP_PIN[1],"task543_sha256":TASK543_SHA,"frozen_input_hashes":frozen}
    (R/"search/certs/d972_r07_a0_psl504_member_payload_lift_v3.json").write_text(json.dumps(out,separators=(",",":")),encoding="utf-8")
    print(json.dumps({"terminal":out["terminal"],"raw_terms":len(raw),"canonical_terms":len(lit),"raw_digest":RAW_DIGEST,"canonical_digest":lit_digest,"seed_q0_identity_checks":seed_ids,"literal_q0_identity_checks":len(lit)*6,"normalized_exponent":ne,"psl504_replay":"PASS","pb3_gate":"PASS","q0_residual_support":len(enc),"q0_residual_sha256":rd,"projection_support":0},sort_keys=True))
if __name__ == "__main__": main()
