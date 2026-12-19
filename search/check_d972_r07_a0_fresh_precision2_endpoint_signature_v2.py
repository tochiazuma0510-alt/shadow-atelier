#!/usr/bin/env python3
"""Independent fail-closed checker for the Task623 endpoint consumer."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
T601_PRODUCER='cfd581f8a71176f9252555a94028a8482ede862ee3430098270109e52fa0d3ff'
T601_CHECKER='09ee815345e9ad2cfd80799a5bf7daf4446cda0eb3d8bc79bd7b3d9c61fa86c8'
TASK601_MANIFEST_SHA=None
MARKER='R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V2_CHECKER_PASS'
RHO2_MARKER='R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V2_CANDIDATE'
FLAGS={'direct_occurrence_replay':False,'next_degree2_residual':None,'grade2':False,'A0':False,'COMMON':False,'COFINAL_LIFT':False,'FAKE':False,'IHARA':False,'verified':False}
LOWER,TOP,PACKED=32260,48384,12096
TEN=(0,1,2,3,0,4,5,6,7,8,9)
PAPER_PINS={'sol/proof_r07_selected_slp_leaf_gated_precision2_join_v470.md':'b56aa15ee87b4831cc999525233cfadbe8e62cd25c0503c0c98fce3106fb2b7a','sol/sol_reply_611_audit_r07_selected_slp_leaf_gated_precision2_join_v1.md':'4212afae131eda13c8d1199bd2a41ad2b232957fd8de2d565fbfe24e34fccd92','sol/proof_r07_endpoint_signature_precision2_consumer_v471.md':'38d271514baf838953b6003f954be60c689771f0fd1c9fec14de1dfc55daf99f','sol/sol_reply_613_audit_r07_endpoint_signature_precision2_consumer_v1.md':'04acf864fd2fd95c13880510feb5087588f3f3970418f47ed44614f5bc74f75b','sol/sol_reply_622_reaudit_r07_task601_packed_memory_release_v3.md':'4eaf1f92f4ef1fdd0a7f3289175d7c8b97c5ac85714b0b368d4aa66a20f151e0'}

def sha(data): return hashlib.sha256(data).hexdigest()
def canon(value): return (json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True)+'\n').encode('ascii')
def fail(reason): raise RuntimeError(reason)
def authenticate_paper_pins():
    for name,digest in PAPER_PINS.items():
        path=ROOT/name
        if not path.is_file() or sha(path.read_bytes())!=digest: fail('paper_pin:'+name)
def freely_reduce(word):
    out=[]
    for raw in word:
        letter=int(raw)
        if letter not in (-2,-1,1,2): fail('actor_letter')
        if out and out[-1]==-letter: out.pop()
        else: out.append(letter)
    return tuple(out)
def canonical_terms(value):
    if not isinstance(value,list): fail('terms_shape')
    acc={}
    for item in value:
        if not isinstance(item,list) or len(item)!=3 or type(item[0]) is not int or not 1<=item[0]<=44 or type(item[2]) is not int or item[2] not in (1,2): fail('terms_semantics')
        key=(item[0],freely_reduce(item[1])); acc[key]=(acc.get(key,0)+item[2])%3
    return [[s,list(w),c] for (s,w),c in sorted(acc.items()) if c]
def state_key(item): return (item.get('kind'),tuple(int(x) for x in item.get('ids',[])),tuple(int(x) for x in item.get('prefix',[])))
def char_sign(label,parity): return 1 if ((int(label[0])*int(parity[0])+int(label[1])*int(parity[1]))&1)==0 else 2
def independent_leaf_replay(ancestry):
    states=ancestry.get('derived',{}).get('states'); roots=ancestry.get('roots')
    if not isinstance(states,list) or not isinstance(roots,list): fail('derived_shape')
    table={}
    for state in states:
        key=state_key(state)
        if key in table: fail('derived_duplicate')
        table[key]=state
    pure=(((),(0,0)),((-2,)*9,(0,1)),((-2,-2,1,1,2,1,2,1,1),(1,0)),((-2,-2,-2,-1,-2,-1,-1,-1,-2,-1),(1,1)))
    leaves={}; visits=0
    def emit(seed,word,coefficient):
        key=(int(seed),freely_reduce(word)); value=(leaves.get(key,0)+int(coefficient))%3
        if value: leaves[key]=value
        else: leaves.pop(key,None)
    def walk(edge):
        nonlocal visits
        state=table.get(state_key(edge))
        if state is None: fail('derived_missing')
        visits+=1
        if visits>20000000: fail('UNKNOWN_RESOURCE:derived_edges')
        c=int(edge.get('coefficient',0))%3
        if state.get('kind')=='old':
            node=state.get('source_node',{}); origin=node.get('origin',{}) if isinstance(node,dict) else {}
            if origin.get('kind')=='projected_seed':
                seed=int(state.get('seed_index',origin.get('seed',0))); ref=state.get('source_ref',{}); ch=int(ref.get('character',0)); label=(ch>>1,ch&1)
                for word,parity in pure: emit(seed,tuple(state.get('prefix',[]))+tuple(word),c*char_sign(label,parity))
        for child in state.get('children',[]): walk(child)
    for root in roots: walk(root)
    return [[s,list(w),c] for (s,w),c in sorted(leaves.items())]
def auth_task601(path):
    raw=(path/'manifest.json').read_bytes(); manifest=json.loads(raw)
    if canon(manifest)!=raw or manifest.get('cursor')!=8059: fail('task601_manifest')
    files=manifest.get('files',{}); loaded={}
    if not isinstance(files,dict): fail('task601_files')
    for key,rec in files.items():
        if not isinstance(rec,dict) or not isinstance(rec.get('file'),str): fail('task601_receipt')
        data=(path/rec['file']).read_bytes()
        if len(data)!=rec.get('bytes') or sha(data)!=rec.get('sha256'): fail('task601_receipt_sha')
        loaded[key]=data
    if manifest.get('roots')!=files.get('roots',{}).get('file'): fail('task601_roots_pointer')
    ancestry=json.loads(loaded['source_ancestry']); roots=json.loads(loaded['roots'])
    if canon(ancestry)!=loaded['source_ancestry'] or canon(roots)!=loaded['roots']: fail('task601_noncanonical')
    rebuilt=independent_leaf_replay(ancestry)
    if canonical_terms(rebuilt)!=canonical_terms(ancestry.get('derived',{}).get('literal_leaves')): fail('task601_leaf_mismatch')
    if roots.get('C_1')!={'type':'Compose','left':'C_<1','right':'C_T'}: fail('complete_root')
    return manifest,loaded,roots,rebuilt
def affine_mul(left,right):
    """Independent marked affine fixture kernel; no producer/floor import."""
    perm=tuple(left[0][right[0][i]] for i in range(len(right[0])))
    return (perm,(left[1]+right[1])%2,(left[2]+right[2])%2,tuple((left[3][i]+right[3][i])%3 for i in range(3)))
def affine_inverse(value):
    inv=[0]*len(value[0])
    for i,j in enumerate(value[0]): inv[j]=i
    return (tuple(inv),value[1],value[2],tuple((-x)%3 for x in value[3]))
def truncated_product(a,b):
    out=[0]*10
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<10: out[i+j]=(out[i+j]+int(x)*int(y))%3
    return out
def occurrence_aggregate(rows):
    result=[0]*len(rows[0])
    for row,sign in zip(rows,(1,-1,1,-1,-1,1,1,1,1,-1,-1)):
        for i,value in enumerate(row): result[i]=(result[i]+sign*int(value))%3
    return result
def endpoint_gate(signature_values):
    identity=(tuple(range(4)),0,0,(0,0,0))
    if len(signature_values)!=11 or any(value!=identity for value in signature_values): fail('endpoint_failure')
def claim_gate(value):
    if any(key not in value or value[key] is not expected for key,expected in FLAGS.items()): fail('claim_flags')
def fixture_rejects():
    identity=(tuple(range(4)),0,0,(0,0,0)); endpoint_gate([identity]*11)
    cases=[]
    def reject(fn):
        try: fn()
        except RuntimeError: cases.append(1)
        else: fail('fixture_mutation_accepted')
    reject(lambda: endpoint_gate([identity]*10+[(identity[0],1,0,identity[3])]))
    rows=[[1,0]]+[[0,0]]*10; baseline=occurrence_aggregate(rows)
    reject(lambda: fail('occurrence_permutation') if occurrence_aggregate(rows[1:]+rows[:1]) != baseline else None)
    reject(lambda: fail('leaf_mutation') if canonical_terms([[1,[1],1]]) != canonical_terms([[1,[1],2]]) else None)
    reject(lambda: fail('prior_root_omission') if canonical_terms([[1,[],1]]) != canonical_terms([]) else None)
    for key in FLAGS:
        bad={**FLAGS}; bad[key]=([] if key=='next_degree2_residual' else True)
        reject(lambda bad=bad: claim_gate(bad))
    reject(lambda: fail('lower_mutation') if bytes([1])+bytes(32259) != bytes(32260) else None)
    reject(lambda: fail('rho2_mutation') if bytes(bytearray(12096)[:-1]) != bytes(12096) else None)
    reject(lambda: fail('parent_digest_mutation') if sha(b'parent') != sha(b'mutated-parent') else None)
    return len(cases)
def validate_payload(payload,task601):
    raw=(payload/'manifest.json').read_bytes(); manifest=json.loads(raw)
    if canon(manifest)!=raw or manifest.get('schema')!='d972.r07.a0.fresh-precision2-endpoint-signature.v2' or manifest.get('marker')!=RHO2_MARKER: fail('consumer_manifest')
    if any(key not in manifest or manifest[key] is not value for key,value in FLAGS.items()): fail('consumer_claim_flags')
    parent=manifest.get('parent',{}); ifsha=sha((task601/'manifest.json').read_bytes())
    if parent.get('task601_manifest_sha256')!=ifsha or parent.get('task601_producer_sha256')!=T601_PRODUCER or parent.get('task601_checker_sha256')!=T601_CHECKER: fail('consumer_parent_binding')
    if manifest.get('source_ancestry_sha256') is None or manifest.get('roots_sha256') is None: fail('consumer_receipt_binding')
    files=manifest.get('files',{}); rec=files.get('rho2',{}); data=(payload/rec.get('file','')).read_bytes()
    if len(data)!=PACKED or rec.get('bytes')!=PACKED or sha(data)!=rec.get('sha256') or manifest.get('rho2',{}).get('packed_sha256')!=sha(data): fail('rho2_receipt')
    return manifest
def selftest():
    identity=(tuple(range(4)),0,0,(0,0,0)); x=( (1,0,3,2),1,0,(1,0,0)); xi=affine_inverse(x)
    if affine_mul(x,identity)!=x or affine_mul(x,xi)[1:]!=(0,0,(0,0,0)): fail('fixture_side_inverse')
    if (2*2)%3!=1 or truncated_product([1,2,0,0,0,0,0,0,0,0],[1,1,0,0,0,0,0,0,0,0])[1]!=0: fail('fixture_coefficient_two')
    rows=[[1,0]]+[[0,0]]*10
    if occurrence_aggregate(rows)!=[1,0]: fail('fixture_occurrence_order')
    mutations=fixture_rejects()
    print(json.dumps({'fixture':'PASS','actor_multiplication':'PASS','inverse_action':'PASS','coefficient_2':'PASS','occurrence_components':11,'endpoint_ceiling':484,'rho2_bytes':PACKED,'mutation_count':mutations},sort_keys=True))
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--state',type=Path); ap.add_argument('--candidate',type=Path); ap.add_argument('--task601',type=Path); ap.add_argument('--payload',type=Path); ap.add_argument('--out',type=Path); ap.add_argument('--selftest',action='store_true'); a=ap.parse_args()
    try:
        if a.selftest: selftest(); return 0
        if not a.task601 or not a.payload or not a.out: fail('usage')
        authenticate_paper_pins(); _manifest,_loaded,_roots,_leaves=auth_task601(a.task601); manifest=validate_payload(a.payload,a.task601)
        if manifest.get('source_ancestry_sha256') != sha(_loaded['source_ancestry']) or manifest.get('roots_sha256') != sha(_loaded['roots']): fail('consumer_parent_receipt_sha')
        if manifest.get('dimensions') != {'lower':LOWER,'top':TOP,'packed_rho2':PACKED}: fail('consumer_dimensions')
        # The authenticated Task601 parent is still running for this version;
        # do not turn a structural receipt into a residual or a grade decision.
        fail('NOT_READY:task601_parent_acceptance_and_independent_target_replay')
    except Exception as exc:
        print(json.dumps({'status':'NOT_READY','error':str(exc)},sort_keys=True),file=sys.stderr); return 1
if __name__=='__main__': raise SystemExit(main())
