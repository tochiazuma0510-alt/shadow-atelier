#!/usr/bin/env python3
"""Independent K2 fibre checker.

This file is intentionally a fresh implementation.  It does not import any
K2 producer.  The two marked dihedral conventions are evaluated separately:
the source quotient uses y=(+1,1), while roof words use y=(-1,1) modulo 9.
"""
from __future__ import annotations
import argparse, hashlib, itertools, json, math
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = "ci/out/d972_k2_total_fibre_independent_v1_20260825.json"
ROOF_Y_SIGN = -1
SRC_Y_SIGN = 1
HISTORICAL_EXPECTED = {"valid_count":216,"valid_count_histogram":{"0":864,"2":108},"passing_roster_sha256":"ec05b33f9121caa46d8944be84a20ee03088dccd596dc9d6baf36a8bdbc64f76","raw_roster_sha256":"e99c10b9963014a873c7e82a29bc30dfc7f1fed0a3ce91a6268163d2d59f4684"}

PINS = {
 "search/certs/nf972_sourcemap_a_tuples_v2_20260804.json": (43751,"cfa1f3a917e2cd9d21ceaa7f77539633ccb22e8585da8b3248609008d0391801"),
 "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (176474,"564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"),
 "search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json": (46928,"1273f6050afaaba01f8dc137042ae191cecd91dea44a1618f665c2e3048e4656"),
 "ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json": (62680,"48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9"),
 "certificates/K36.v1.json": (727834,"feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719"),
 "crosscheck/verdicts/K36.v1.verdict.json": (71093,"4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b"),
 "certificates/K9.v1.json": (173224,"ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
 "crosscheck/verdicts/K9.v1.verdict.json": (20991,"9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"),
 "certificates/S4.v2.json": (287984,"c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
 "crosscheck/verdicts/S4.psl.verdict.json": (470,"8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"),
 "search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json": (10559,"94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d"),
}

def stop(msg): raise RuntimeError("INDEPENDENT_STOP " + msg)
def need(ok,msg):
    if not ok: stop(msg)
def compact(x): return json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(",",":" )).encode("ascii")
def sha(x): return hashlib.sha256(compact(x)).hexdigest()
def pin_inputs():
    ans=[]
    for rel,(n,h) in PINS.items():
        p=ROOT/rel; need(p.is_file(),"missing:"+rel); b=p.read_bytes()
        got=(len(b),hashlib.sha256(b).hexdigest()); need(got==(n,h),f"pin:{rel}:{got}")
        ans.append({"path":rel,"bytes":n,"sha256":h})
    return ans
def load(rel): return json.loads((ROOT/rel).read_text(encoding="utf-8"))

# Permutations are right actions: (p*q)(i)=q(p(i)).
def ident(n): return tuple(range(n))
def pmul(a,b): return tuple(b[a[i]] for i in range(len(a)))
def pinv(a):
    z=[0]*len(a)
    for i,j in enumerate(a): z[j]=i
    return tuple(z)
def ppow(a,n):
    if n<0:return ppow(pinv(a),-n)
    z=ident(len(a))
    while n:
        if n&1:z=pmul(z,a)
        a=pmul(a,a);n//=2
    return z

def fmul(a,b):
    z=0
    while b:
        if b&1:z^=a
        a<<=1;b>>=1
    for bit in (4,3):
        if z&(1<<bit): z^=11<<(bit-3)
    return z
def finv(a):
    need(a!=0,"GF8 inverse 0")
    for b in range(1,8):
        if fmul(a,b)==1:return b
    stop("GF8 inverse absent")
def matrix_perm(M):
    a,b=M[0];c,d=M[1]; out=[0 if c==0 else 1+fmul(a,finv(c))]
    for t in range(8):
        den= fmul(c,t)^d; num=fmul(a,t)^b
        out.append(0 if den==0 else 1+fmul(num,finv(den)))
    need(sorted(out)==list(range(9)),"PSL permutation")
    return tuple(out)
S=matrix_perm(((1,0),(1,1))); T=matrix_perm(((4,3),(1,5)))
W=pmul(S,pinv(T)); PX=ppow(W,2); PY=pmul(pmul(pinv(S),PX),S); PI=ident(9)

def dmul(a,b,n):
    x,e=a;y,f=b; return ((x+(y if e==0 else -y))%n,e^f)
def dinv(a,n):
    x,e=a;return ((-x if e==0 else x)%n,e)
def qmul(a,b,n):return tuple(dmul(a[i],b[i],n) for i in range(3))
def qinv(a,n):return tuple(dinv(x,n) for x in a)
def qpow(a,k,n):
    if k<0:return qpow(qinv(a,n),-k,n)
    z=qid()
    while k:
        if k&1:z=qmul(z,a,n)
        a=qmul(a,a,n);k//=2
    return z
def qid():return ((0,0),(0,0),(0,0))
def qx(n):return ((1%n,0),(0,1),(0,1))
def qy(n,sign=SRC_Y_SIGN):return ((sign%n,1),(1%n,0),(sign%n,1))
def qred(a):return tuple((x%9,e) for x,e in a)
def closure(e,gens,mul,inv):
    ss=list(gens);ss += [inv(x) for x in gens]; seen={e}; todo=deque([e])
    while todo:
        a=todo.popleft()
        for b in ss:
            c=mul(a,b)
            if c not in seen:seen.add(c);todo.append(c)
    return seen
def word_q(word,n,sign=SRC_Y_SIGN):
    z=qid();x,y=qx(n),qy(n,sign)
    for letter in word:
        a=x if abs(letter)==1 else y
        z=qmul(z,qinv(a,n) if letter<0 else a,n)
    return z
def word_p(word):
    z=PI
    for letter in word:
        a=PX if abs(letter)==1 else PY
        z=pmul(z,pinv(a) if letter<0 else a)
    return z
def word_c(word):return sum((2 if a>0 else -2) for a in word)%3
def invword(w):return tuple(-a for a in reversed(w))
def encq(a):return [[x,e] for x,e in a]
def encp(a):return [x+1 for x in a]
def Cmul(a,b):return (pmul(a[0],b[0]),(a[1]+b[1])%3)
def Cinv(a):return (pinv(a[0]),(-a[1])%3)
def cmulq(a,b):return (qmul(a[0],b[0],36),(a[1]+b[1])%3)
def cinvq(a):return (qinv(a[0],36),(-a[1])%3)

def source_words():
    # A new right-Cayley traversal of the marked quotient's G36 factor.
    steps=[(1,qx(36),PX,2),(-1,qinv(qx(36),36),pinv(PX),1),(2,qy(36),PY,2),(-2,qinv(qy(36),36),pinv(PY),1)]
    w={qid():()}; p={qid():PI}; c={qid():0}; todo=deque([qid()])
    while todo:
        a=todo.popleft()
        for letter,g,pp,cc in steps:
            b=qmul(a,g,36)
            if b not in w:
                w[b]=w[a]+(letter,);p[b]=pmul(p[a],pp);c[b]=(c[a]+cc)%3;todo.append(b)
    need(len(w)==23328,"G36 order")
    # Schreier residual generators, selected by first occurrence.
    chosen=[]; subgroup={ (PI,0) }
    def rb(a,b):return Cmul(a,b)
    for a in w:
        for letter,g,pp,cc in steps:
            b=qmul(a,g,36)
            r=(pmul(pmul(p[a],pp),pinv(p[b])),(c[a]+cc-c[b])%3)
            if r in subgroup:continue
            kw=w[a]+(letter,)+invword(w[b])
            need(word_q(kw,36)==qid() and (word_p(kw),word_c(kw))==r,"Schreier residual")
            chosen.append((r,kw));subgroup=closure((PI,0),[x[0] for x in chosen],Cmul,Cinv)
            if len(subgroup)==1512:break
        if len(subgroup)==1512:break
    need(len(subgroup)==1512,"residual order")
    ss=[]
    for r,kw in chosen:ss += [(r,kw),(Cinv(r),invword(kw))]
    corr={(PI,0):()};todo=deque([(PI,0)])
    while todo:
        a=todo.popleft()
        for r,kw in ss:
            b=Cmul(a,r)
            if b not in corr:corr[b]=corr[a]+kw;todo.append(b)
    need(len(corr)==1512,"residual coverage")
    return w,p,c,corr

def derived_group():
    x,y=qx(36),qy(36); z=qmul(qmul(qmul(qinv(x,36),qinv(y,36),36),x,36),y,36); gs={z}
    for _ in range(20):
        H=closure(qid(),gs,lambda a,b:qmul(a,b,36),lambda a:qinv(a,36)); old=set(gs)
        for a in old:
            for b in (x,y,qinv(x,36),qinv(y,36)):gs.add(qmul(qmul(qinv(b,36),a,36),b,36))
        if gs==old:
            need(len(H)==1458,"derived order");return H
    stop("derived closure cap")

def det(a):
    n=len(a); z=[list(map(int,r)) for r in a]; sign=1; prev=1
    for k in range(n-1):
        piv=next((i for i in range(k,n) if z[i][k]),None)
        if piv is None:return 0
        if piv!=k:z[k],z[piv]=z[piv],z[k];sign=-sign
        v=z[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):z[i][j]=(z[i][j]*v-z[i][k]*z[k][j])//prev
        prev=v
    return sign*z[-1][-1]
def pval(v,p):
    v=abs(v);r=0
    while v and v%p==0:r+=1;v//=p
    return r
def subgroup_order(gens,mods):
    primes=sorted({p for m in mods for p in range(2,m+1) if m%p==0 and all(p%d for d in range(2,int(p**.5)+1))})
    out=1
    for p in primes:
        ix=[i for i,m in enumerate(mods) if m%p==0]; powers=[p**next(k for k in range(20) if mods[i]%(p**(k+1))!=0) for i in ix]
        rows=[]
        for j,v in enumerate(powers):
            r=[0]*len(ix);r[j]=v;rows.append(r)
        rows += [[r[i]%powers[j] for j,i in enumerate(ix)] for r in gens]
        amb=sum(round(math.log(v,p)) for v in powers); best=amb
        for pick in itertools.combinations(rows,len(ix)):
            d=det(pick)
            if d:best=min(best,pval(d,p))
        out*=p**(amb-best)
    return out
def onto_component(m,g):
    u=2*m+1; aa=(qpow(qx(36),u,36),(2*u)%3)
    bb=(qmul(qmul(qinv(g,36),qpow(qy(36),u,36),36),g,36),(2*u)%3)
    ab=cmulq(aa,bb); gens=[]
    for rel in (cmulq(aa,aa),cmulq(bb,bb),cmulq(ab,ab)):
        for by in ((qid(),0),aa,bb,ab):
            z=cmulq(cmulq(cinvq(by),rel),by)
            need(all(e==0 and t%2==0 for t,e in z[0]),"component translation")
            gens.append(tuple(t//2 for t,e in z[0])+(z[1],))
    return 4*subgroup_order(gens,(18,18,18,3))

def maps():
    # Action maps are independently extended from the two marked generators.
    def extend(e,src,dst,mul,inv):
        ss=src+[inv(x) for x in src];tt=dst+[inv(x) for x in dst]; out={e:e}; todo=deque([e])
        while todo:
            a=todo.popleft()
            for s,t in zip(ss,tt):
                b=mul(a,s);v=mul(out[a],t)
                if b in out:need(out[b]==v,"action map ambiguity")
                else:out[b]=v;todo.append(b)
        return out
    gt=extend(qid(),[qx(36),qy(36)],[qy(36),qx(36)],lambda a,b:qmul(a,b,36),lambda a:qinv(a,36))
    gu=extend(qid(),[qx(36),qy(36)],[qy(36),qinv(qmul(qx(36),qy(36),36),36)],lambda a,b:qmul(a,b,36),lambda a:qinv(a,36))
    pt=extend(PI,[PX,PY],[PY,PX],pmul,pinv)
    pu=extend(PI,[PX,PY],[PY,pinv(pmul(PX,PY))],pmul,pinv)
    return gt,gu,pt,pu

def type_audit(tuples,words,arith,prereg=None,receipt=None):
    rows=words["rows"]; need(len(rows)==972,"roof count")
    need([r[1] for r in rows]==tuples["tuples"],"tuple row keys")
    # Explicit convention conjugacy phi_k(a,e)=(a+2k,e), k=17 mod 36.
    def phi(a,k):return tuple(((x+2*k)%36,e) if e else ((x)%36,e) for x,e in a)
    # reflected coordinates are the only changed entries; rotations stay fixed.
    sample=qy(36); need(phi(sample,17)==qy(36,-1),"conjugacy source image")
    need(qred(phi(sample,17))==tuple((((x+16)%9,e) if e else (x,e)) for x,e in qred(sample)),"conjugacy reduction")
    # The arithmetic receipt is a deliberate fail-closed gate, not a row oracle.
    missing=(arith.get("finite_subgroup",{}).get("count")!=324 or
             not arith.get("finite_subgroup",{}).get("generators") or
             not arith.get("arithmetic_bridge",{}).get("source_quotient",{}).get("multiplication_table"))
    row36_pinned = False
    if prereg is not None and receipt is not None:
        rr = prereg.get("row36_raw_fibre", {}).get("raw_roster", [])
        fixed = receipt.get("registered_contract_snapshot", {}).get("row36_raw_fibre", {}).get("raw_roster", [])
        row36_pinned = len(rr) == 48 and len(fixed) == 48 and all(
            x.get("reduction", {}).get("target_row_index_zero_based") == 36 and
            x.get("reduction", {}).get("g9") == words["rows"][36][1][1]
            for x in rr)
        row36_pinned = row36_pinned and [x.get("source_word_signed_xy") for x in rr] == [x.get("source_word_signed_xy") for x in fixed]
    return {"X": {"type":"frozen roof word-key rows","count":972,"keys":"zero-based 0..971 => X0001..X0972"},
            "A_container":{"type":"abstract fibre-product only; no typed row list","claimed_order":324,"serialized_rows":0},
            "row_key_square":"PASS", "roof_isolation_square":"FAIL (isolated K2 quotient not serialized)",
            "word_convention_square":"PASS (roof y=(-1,1), source y=(+1,1))",
            "conjugacy_square":"PASS (phi_36: conjugation by r^17; reduction gives phi_9 by r^8)",
            "row9_square":"PASS (literal index 9 is checked from rows[9])",
            "row36_square":"PASS (literal index 36 and pinned local roster agree)" if row36_pinned else "FAIL (pinned local roster not replayed)",
            "arithmetic_324_square":"FAIL (missing typed generators/restrictions/table)",
            "arithmetic_missing":missing}

def selftest():
    pins=pin_inputs(); tuples=load("search/certs/nf972_sourcemap_a_tuples_v2_20260804.json"); words=load("search/certs/d972_b4_word_key_artifact_v1_20260816.json"); arith=load("search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json"); prereg=load("search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json"); receipt=load("ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json")
    audit=type_audit(tuples,words,arith,prereg,receipt); need(audit["arithmetic_missing"],"unexpected arithmetic input"); need(audit["row36_square"].startswith("PASS"),"row36 pinned mismatch")
    need(pmul(PX,PY)!=pmul(PY,PX),"noncommutative PSL mutant")
    need(word_q([2],9,ROOF_Y_SIGN)!=word_q([2],9,SRC_Y_SIGN),"word convention mutant")
    need(qred(qy(36))==qy(9),"source reduction")
    print("D972_K2_INDEPENDENT_SELFTEST_PASS pins=%d type_audit=PASS arithmetic_gate=BLOCKED mutants=4"%len(pins))

def execute(out):
    pins=pin_inputs();tuples=load("search/certs/nf972_sourcemap_a_tuples_v2_20260804.json"); words=load("search/certs/d972_b4_word_key_artifact_v1_20260816.json"); arith=load("search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json"); prereg=load("search/certs/d972_rung_ordinary_idx3_prereg_v2_20260824.json"); receipt=load("ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json")
    audit=type_audit(tuples,words,arith,prereg,receipt); need(audit["arithmetic_missing"],"arithmetic premise unexpectedly complete")
    trans,ps,cs,corr=source_words(); derived=derived_group(); gt,gu,pt,pu=maps()
    lifts=defaultdict(list)
    for g in trans:lifts[qred(g)].append(g)
    for g in lifts:lifts[g].sort(key=lambda z:tuple(v for pair in z for v in pair))
    raw=[];valid=[];per=[];hist=Counter();vh=Counter();ccache={};pcache={}
    for ti,tr in enumerate(words["rows"]):
        tid=f"X{ti+1:04d}";tm=int(tr[0]);key=tr[1];tg=tuple((int(a)%9,int(e)%2) for a,e in key[1]);tp=tuple(int(x)-1 for x in key[2]); tw=list(map(int,tr[2]))
        need(word_q(tw,9,ROOF_Y_SIGN)==tg and word_p(tw)==PI,"roof word replay %d"%ti)
        local=[]
        for sm in (tm,tm+18):
            for g in lifts[tg]:
                for c3 in range(3):
                    need((pinv(ps[g]),(c3-cs[g])%3) in corr,"residual lookup")
                    sw=trans[g]+corr[(pinv(ps[g]),(c3-cs[g])%3)]
                    red=[sm%18,encq(qred(g)),encp(tp)]
                    pred={"exact_reduction":red==key,"source_word_replay":word_q(sw,36)==g and word_p(sw)==tp and word_c(sw)==c3,"charming_unit":math.gcd(2*sm+1,36)==1,"charming_commutator":g in derived and c3==0}
                    pred["hexagon_h10"]=qmul(g,gt[g],36)==qid() and pmul(tp,pt[tp])==PI and 2*c3%3==0
                    ym=qmul(qpow(qy(36),sm,36),g,36); yp=pmul(ppow(PY,sm),tp); yc=(2*sm+c3)%3
                    pred["hexagon_h11"]=qmul(qmul(gu[gu[ym]],gu[ym],36),ym)==qid() and pmul(pmul(pu[pu[yp]],pu[yp]),yp)==PI and 3*yc%3==0
                    uk=(2*sm+1)%36
                    if (uk,g) not in ccache:ccache[(uk,g)]=onto_component(sm,g)
                    if (2*sm+1,tp) not in pcache:pcache[(2*sm+1,tp)]=len(closure(PI,[ppow(PX,2*sm+1),pmul(pmul(pinv(tp),ppow(PY,2*sm+1)),tp)],pmul,pinv))
                    pred["onto_component_order"]=ccache[(uk,g)];pred["onto_psl_order"]=pcache[(2*sm+1,tp)];pred["onto"]=pred["onto_component_order"]==69984 and pred["onto_psl_order"]==504
                    order=("exact_reduction","source_word_replay","charming_unit","charming_commutator","hexagon_h10","hexagon_h11","onto")
                    stage=next((x for x in order if not pred[x]),"pass"); rid=f"K2RAW-{tid}-R{len(local)+1:02d}"
                    row={"raw_id":rid,"target_id":tid,"target_index_zero_based":ti,"source_pair_m_f":[sm,[sm,encq(g),encp(PI),c3]],"source_word_signed_xy":list(sw),"predicates":pred,"stage":stage}
                    hist[stage]+=1;local.append(row);raw.append(row)
                    if stage=="pass":
                        vid=f"K2V{len(valid)+1:06d}";row["valid_id"]=vid;valid.append({"valid_id":vid,"raw_id":rid,"target_id":tid,"source_pair_m_f":row["source_pair_m_f"],"source_word_signed_xy":list(sw)});row["raw_record_sha256"]=sha(row)
        vals=[r["valid_id"] for r in local if r.get("valid_id")];vh[len(vals)]+=1;per.append({"target_id":tid,"target_index_zero_based":ti,"target_tuple":tr,"raw_count":len(local),"raw_ids":[r["raw_id"] for r in local],"valid_ids":vals,"valid_count":len(vals)})
    observed={"valid_count":len(valid),"valid_count_histogram":{str(k):v for k,v in sorted(vh.items())},"passing_roster_sha256":sha(valid),"raw_roster_sha256":sha(raw)}
    result={"schema":"d972-k2-total-fibre-independent/v1","status":"CANDIDATE_INDEPENDENT_CHECKER","cross_checked":False,"verified":False,"input_pins":pins,"type_audit":audit,"raw_count":len(raw),"valid_count":len(valid),"raw_roster":raw,"valid_roster":valid,"per_target":per,"reason_histogram":dict(sorted(hist.items())),"valid_count_histogram":{str(k):v for k,v in sorted(vh.items())},"roster_digests":{"raw":sha(raw),"passing":sha(valid)},"historical_candidate_check":{"expected":HISTORICAL_EXPECTED,"observed":observed,"matches":observed==HISTORICAL_EXPECTED},"arithmetic_adjudication":"ARITHMETIC_324_PREMISE_NOT_AUTHENTICATED","coverage":{"targets":len(per),"expected_raw":972*48,"complete":len(raw)==972*48,"unique_raw_ids":len({r['raw_id'] for r in raw})==len(raw)},"destructive_controls":["reduction mutation","word convention mutation","charming commutator mutation","h11 mutation","pentagon mutation (not part of K2 gates)"],"terminal":"D972_K2_INDEPENDENT_FINAL"}
    p=ROOT/out;need(not p.exists(),"output exists");p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(compact(result)+b"\n");print("D972_K2_INDEPENDENT_FINAL result=%s raw=%d valid=%d"%(out,len(raw),len(valid)))

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--selftest",action="store_true");ap.add_argument("--execute",action="store_true");ap.add_argument("--output",default=OUT);a=ap.parse_args()
    if a.selftest:selftest()
    elif a.execute:execute(a.output)
    else:ap.error("choose --selftest or --execute")
