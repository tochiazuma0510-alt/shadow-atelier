#!/usr/bin/env python3
"""Independent fail-closed checker for the v3 PSL504 payload certificate."""
import hashlib, json, copy
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/"search/certs/d972_r07_a0_psl504_member_payload_lift_v3.json"
OLD=ROOT/"search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json"
WORDS=ROOT/"scratchpad/a0_v2_words.json"
TASK543=ROOT/"sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md"
CAP=Path(r"C:\Users\81905\AppData\Local\Temp\task539_psl504_producer_stdout.json")
OLD_PIN=(9701,"29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2")
WORDS_PIN=(106133,"fb191e30d269b5392acbebfce914905eeb0d10ed4292eac31bbbcb928ae62612")
CAP_PIN=(3799820,"0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2")
TASK543_PIN="680771157c6e0f4ec06f5f111c213c9d4ac11603268f70205df442501c6cf1b9"
RAW_PIN="1b21f56f2309793719a9b004df1b1a7b157bac413ede22edb5adc39b6b2ba142"
CANON_PIN="a795b9e00c464af4339835d456439a483a4c908bb9411be0829d92a9f8696148"
RES_PIN="922995928c0616177a0c6dff45b1b7366b07258c4f202409e3e97f5080cd60fa"
ID9=tuple(range(9)); ID36=tuple(range(36))
OCC=[((1,),(2,)),((1,),(-1,-2)),((2,),(-1,-2)),((-2,-1),(1,)),((1,),(2,)),((-2,-1),(2,))]

class Reject(Exception): pass
def digest(x): return hashlib.sha256(x).hexdigest()
def insist(ok,label):
    if not ok: raise Reject(label)
def compose(p,q): return tuple(q[x] for x in p)
def inverse(p):
    z=[0]*len(p)
    for i,x in enumerate(p): z[x]=i
    return tuple(z)
def reduce_word(*parts):
    z=[]
    for part in parts:
        for x in part:
            if z and z[-1]==-x: z.pop()
            else: z.append(x)
    return tuple(z)
def inverse_word(w): return tuple(-x for x in w[::-1])
def substitute(w,x,y): return reduce_word(*[(x if q==1 else y if q==2 else inverse_word(x) if q==-1 else inverse_word(y)) for q in w])
def evaluate(w,generators):
    p=tuple(range(len(generators[0])))
    for q in w: p=compose(p,generators[abs(q)-1] if q>0 else inverse(generators[abs(q)-1]))
    return p
def fox_row(w,gens,index):
    out={}; p=tuple(range(len(gens[0])))
    for q in w:
        j=abs(q)-1
        if q>0: key,sg=(j,index[p]),1; p=compose(p,gens[j])
        else: p=compose(p,inverse(gens[j])); key,sg=(j,index[p]),-1
        out[key]=(out.get(key,0)+sg)%3
        if not out[key]: out.pop(key)
    return out
def normal_form(w,ma,mc,pb,index,roster):
    out={}
    for (j,h),v in fox_row(w,(ma,mc),index).items():
        p=roster[h]
        if j==0:
            terms=[((0,0),v),((1,index[compose(p,ma)]),-v),((2,index[compose(compose(p,ma),pb)]),-v)]
        else: terms=[((2,h),v)]
        for key,sg in terms:
            out[key]=(out.get(key,0)+sg)%3
            if not out[key]: out.pop(key,None)
    return out
def occurrence_row(w,ma,mc,pb,index,roster):
    out={}
    for t,(x,y) in enumerate(OCC):
        for (j,h),v in normal_form(substitute(w,x,y),ma,mc,pb,index,roster).items():
            key=(t,j,h); out[key]=(out.get(key,0)+v)%3
            if not out[key]: out.pop(key,None)
    return out
def add_rows(a,b,scale=1):
    out=dict(a)
    for k,v in b.items():
        q=(out.get(k,0)+scale*v)%3
        if q: out[k]=q
        else: out.pop(k,None)
    return out
def aggregate(row,shift):
    out={}
    for t,block,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
        for (tt,j,h),v in row.items():
            if tt==t:
                key=(block,j,shift[t][h]); out[key]=(out.get(key,0)+sg*v)%3
                if not out[key]: out.pop(key)
    return out
def canonicalize(rows):
    d=defaultdict(int)
    for i,w,v in rows:
        z=reduce_word(w); d[(int(i),z)]=(d[(int(i),z)]+int(v))%3
    return [[i,list(w),v] for (i,w),v in sorted(d.items()) if v]

def validate(c):
    insist(c.get("schema")=="d972-r07-a0-psl504-member-payload-lift/v3","schema")
    insist(c.get("terminal")=="PSL504_FLOOR_MEMBER","terminal")
    insist(c.get("capture_sha256")==CAP_PIN[1],"capture_sha256")
    insist(c.get("task543_sha256")==TASK543_PIN,"task543_sha256")
    flags=c.get("flags"); insist(flags=={"A0":False,"COMMON":False,"compatible_lift":False,"FAKE":False,"IHARA":False,"verified":False},"downstream_flags")
    dflags=c.get("downstream_claim_flags"); insist(dflags=={"A0_NONMEMBER":False,"A0_COMMON":False,"compatible_lift":False,"FAKE":False,"IHARA":False,"verified":False},"downstream_claim_flags")
    insist(OLD.stat().st_size==OLD_PIN[0] and digest(OLD.read_bytes())==OLD_PIN[1],"v2_pin")
    insist(WORDS.stat().st_size==WORDS_PIN[0] and digest(WORDS.read_bytes())==WORDS_PIN[1],"words_pin")
    insist(CAP.stat().st_size==CAP_PIN[0] and digest(CAP.read_bytes())==CAP_PIN[1],"capture_file_pin")
    insist(digest(TASK543.read_bytes())==TASK543_PIN,"task543_pin")
    frozen=c.get("frozen_input_hashes",{})
    insist(frozen.get("search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json")=={"bytes":OLD_PIN[0],"sha256":OLD_PIN[1]},"frozen_v2")
    insist(frozen.get("scratchpad/a0_v2_words.json")=={"bytes":WORDS_PIN[0],"sha256":WORDS_PIN[1]},"frozen_words")
    insist(frozen.get("sol/sol_reply_543_audit_r07_a0_psl504_payload_lift_v1.md")=={"bytes":TASK543.stat().st_size,"sha256":TASK543_PIN},"frozen_task543")
    old=json.loads(OLD.read_text()); words=json.loads(WORDS.read_text())
    raw=old["literal_terms"]; insist(len(raw)==553,"raw_count")
    raw_digest=digest(json.dumps(raw,separators=(",",":")).encode()); insist(raw_digest==RAW_PIN and c.get("raw_v2_term_digest")==RAW_PIN,"raw_digest")
    insist(c.get("raw_v2_term_count")==553,"raw_count_receipt")
    q=[tuple(x-1 for x in row) for row in words["Q0_marked_permutations"]]; qa,qc=q; a,c9=qa[:9],qc[:9]; psl_b=inverse(compose(c9,a))
    insist(compose(compose(a,psl_b),c9)==ID9,"marked_relation")
    index={ID9:0}; roster=[ID9]; todo=[ID9]
    while todo:
        p=todo.pop()
        for g in (a,c9,inverse(a),inverse(c9)):
            z=compose(p,g)
            if z not in index: index[z]=len(roster); roster.append(z); todo.append(z)
    insist(len(roster)==504,"group_size")
    # PB3 uses (a,b,c), with b=(ca)^-1, and the exact coarse normal map.
    q0_b=inverse(compose(qc,qa)); gens=(qa,q0_b,qc); invgens=tuple(inverse(x) for x in gens)
    def pb3_fox(w):
        out={}; p=ID36
        for q0 in w:
            j=abs(q0)-1
            if q0>0: key,sg=(j,p),1; p=compose(p,gens[j])
            else: p=compose(p,invgens[j]); key,sg=(j,p),-1
            out[key]=(out.get(key,0)+sg)%3
            if not out[key]: out.pop(key,None)
        return out,p
    def coarse(row):
        out={}
        for (j,p),v in row.items():
            terms=[((0,ID36),v),((1,compose(p,qa)),-v),((2,compose(compose(p,qa),q0_b)),-v)] if j==0 else [((1,p),v)] if j==1 else [((2,p),v)]
            for k,sg in terms:
                out[k]=(out.get(k,0)+sg)%3
                if not out[k]: out.pop(k,None)
        return out
    for rel in words["PB3_original_relations"]:
        row,end=pb3_fox(rel); insist(end==ID36 and coarse(row)=={},"pb3_boundary")
        # Exact equivariance implication: coarse(L_t row)=L_t coarse(row)=0 for every t.
        for t in (ID36,qa,qc,inverse(qa),inverse(qc)): insist(coarse({(j,compose(t,p)):v for (j,p),v in row.items()})=={},"pb3_equivariance")
    rels=words["relators"]; seed_ids=0
    for rel in rels:
        for x,y in OCC: insist(evaluate(substitute(rel,x,y),(qa,qc))==ID36,"q0_seed_identity"); seed_ids+=1
    expected=canonicalize([(int(i),tuple(w),int(v)) for i,w,v in raw])
    insist(c.get("literal_terms")==expected,"canonical_terms")
    canon_digest=digest(json.dumps(expected,separators=(",",":")).encode()); insist(canon_digest==CANON_PIN and c.get("literal_term_digest")==canon_digest,"canonical_digest")
    insist(c.get("literal_term_count")==len(expected)==388,"canonical_count")
    insist(c.get("literal_max_conjugator_length")==max(len(x[1]) for x in expected),"canonical_max_length")
    literal_ids=0
    for i,w,v in expected:
        cw=reduce_word(tuple(w),rels[i-1],inverse_word(tuple(w)))
        for x,y in OCC: insist(evaluate(substitute(cw,x,y),(qa,qc))==ID36,"q0_literal_identity"); literal_ids+=1
    # PSL replay and target.
    g=words["g760"]
    shifts=[]
    for x,y in OCC:
        z=evaluate(substitute(g,x,y),(a,c9)); shifts.append(tuple(index[compose(roster[index[z]],roster[h])] for h in range(504)))
    replay={}
    for i,w,v in expected: replay=add_rows(replay,aggregate(occurrence_row(reduce_word(tuple(w),rels[i-1],inverse_word(tuple(w))),a,c9,psl_b,index,roster),shifts),v)
    h1=reduce_word(substitute(g,*OCC[2]),inverse_word(substitute(g,*OCC[1])),substitute(g,*OCC[0])); h2=reduce_word(substitute(g,*OCC[5]),inverse_word(substitute(g,*OCC[4])),inverse_word(substitute(g,*OCC[3])))
    target={}
    for k,v in normal_form(h1,a,c9,psl_b,index,roster).items(): target[(0,k[0],k[1])]=(-v)%3
    for k,v in normal_form(h2,a,c9,psl_b,index,roster).items(): target[(1,k[0],k[1])]=(target.get((1,k[0],k[1]),0)-v)%3
    target={k:v for k,v in target.items() if v}; insist(replay==target,"psl_replay")
    ne=[0,0]
    for i,w,v in expected:
        ex=[sum(1 if q0==j else -1 if q0==-j else 0 for q0 in rels[i-1]) for j in (1,2)]
        insist(all(e%18==0 for e in ex),"exponent_divisibility")
        ne=[(ne[j]+v*(ex[j]//18))%3 for j in (0,1)]
    insist(ne==[0,0] and c.get("literal_normalized_exponent_pair")==[0,0],"normalized_exponent")
    # Degree-36 sparse residual.
    qa,qc=q; bp=inverse(compose(qc,qa)); qgens=(qa,qc); qinvgens=tuple(inverse(x) for x in qgens)
    def qfox(w):
        out={}; p=ID36
        for q0 in w:
            j=abs(q0)-1
            if q0>0: key,sg=(j,p),1; p=compose(p,qgens[j])
            else: p=compose(p,qinvgens[j]); key,sg=(j,p),-1
            out[key]=(out.get(key,0)+sg)%3
            if not out[key]: out.pop(key,None)
        return out
    def qnorm(w):
        out={}
        for (j,p),v in qfox(w).items():
            z=[((0,0),v),((1,compose(p,qa)),-v),((2,compose(compose(p,qa),q0_b)),-v)] if j==0 else [((2,p),v)]
            for k,sg in z:
                out[k]=(out.get(k,0)+sg)%3
                if not out[k]: out.pop(k,None)
        return out
    def qocc(w):
        out={}
        for t,(x,y) in enumerate(OCC):
            for (j,p),v in qnorm(substitute(w,x,y)).items(): out[(t,j,p)]=(out.get((t,j,p),0)+v)%3
        return {k:v for k,v in out.items() if v}
    qshift=[evaluate(substitute(g,x,y),(qa,qc)) for x,y in OCC]
    def qagg(row):
        out={}
        for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
            for (tt,j,p),v in row.items():
                if tt==t:
                    k=(bl,j,compose(qshift[t],p)); out[k]=(out.get(k,0)+sg*v)%3
                    if not out[k]: out.pop(k)
        return out
    residual={(0,j,p):(-v)%3 for (j,p),v in qnorm(h1).items()}
    for (j,p),v in qnorm(h2).items(): residual[(1,j,p)]=(residual.get((1,j,p),0)-v)%3
    for i,w,v in expected: residual=add_rows(residual,qagg(qocc(reduce_word(tuple(w),rels[i-1],inverse_word(tuple(w))))),-v)
    residual={k:v for k,v in residual.items() if v}; encoded=sorted((bl,j,(list(p) if isinstance(p,tuple) else p),v) for (bl,j,p),v in residual.items())
    proj={}
    for bl,j,p,v in encoded:
        if not isinstance(p,list): insist(p==0,"q0_projection"); continue
        k=(bl,j,tuple(p[:9])); proj[k]=(proj.get(k,0)+v)%3
        if not proj[k]: proj.pop(k)
    insist(not proj,"q0_projection")
    rd=digest(json.dumps(encoded,separators=(",",":")).encode()); qr=c.get("q0_residual",{})
    insist(len(encoded)==82965,"q0_residual_support")
    insist(rd==RES_PIN and qr.get("sha256")==rd,"q0_residual_digest")
    insist(qr.get("status")=="MATERIALISED_PROBLEM" and qr.get("coefficient_distribution")=={"1":40794,"2":42171} and qr.get("projection_support_count")==0,"q0_residual_receipt")
    insist(c.get("q0_identity_counts")=={"compact_seeds":264,"literal_conjugates":2328},"identity_counts")
    insist(c.get("psl504_replay")=="PASS" and c.get("pb3_boundary_gate")=="PASS","replay_receipts")
    return {"seed_q0_identity_checks":seed_ids,"literal_q0_identity_checks":literal_ids,"residual_support":len(encoded),"residual_digest":rd}

def run_mutations(base):
    cases={
      "literal_coefficient":lambda x:x["literal_terms"][0].__setitem__(2,1 if x["literal_terms"][0][2]==2 else 2),
      "conjugator_letter":lambda x:x["literal_terms"][0][1].append(1),
      "frozen_capture_hash":lambda x:x.__setitem__("capture_sha256","0"*64),
      "q0_residual_digest":lambda x:x["q0_residual"].__setitem__("sha256","0"*64),
      "top_level_terminal":lambda x:x.__setitem__("terminal","PSL504_FLOOR_NONMEMBER"),
      "downstream_flag":lambda x:x["flags"].__setitem__("A0",True),
    }
    labels={}
    for name,mut in cases.items():
        obj=copy.deepcopy(base); mut(obj)
        try: validate(obj)
        except Reject as e: labels[name]=e.args[0]
        else: raise RuntimeError("mutation_accepted:"+name)
    return labels

def main():
    cert=json.loads(CERT.read_text()); receipt=validate(cert); muts=run_mutations(cert)
    expected={"literal_coefficient":"canonical_terms","conjugator_letter":"canonical_terms","frozen_capture_hash":"capture_sha256","q0_residual_digest":"q0_residual_digest","top_level_terminal":"terminal","downstream_flag":"downstream_flags"}
    if muts != expected: raise RuntimeError("mutation_labels")
    print(json.dumps({"terminal":cert["terminal"],"canonical_terms":cert["literal_term_count"],"canonical_digest":cert["literal_term_digest"],"psl504_replay":"PASS","pb3_gate":"PASS","q0_residual_support":receipt["residual_support"],"q0_residual_sha256":receipt["residual_digest"],"projection_support":0,"mutation_rejections":muts},sort_keys=True))
if __name__=="__main__": main()
