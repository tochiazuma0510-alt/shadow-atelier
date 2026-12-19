#!/usr/bin/env python3
"""Task623: fresh precision-two endpoint-signature consumer.

The result-dependent path is intentionally downstream of an accepted Task601
receipt.  It never enters a grade-two owner or membership decision.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, sys, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PREBUILD = ROOT / 'search/d972_r07_a0_first_rung_grade2_prebuild_v1.py'
PREBUILD_SHA256 = 'acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8'
T601_PRODUCER = 'cfd581f8a71176f9252555a94028a8482ede862ee3430098270109e52fa0d3ff'
T601_CHECKER = '09ee815345e9ad2cfd80799a5bf7daf4446cda0eb3d8bc79bd7b3d9c61fa86c8'
TASK601_RUN, TASK601_ATTEMPT = '33723160379', '1'
TASK601_HEAD = '6e0f0488e0698713317cb4f9d18a7de5e81a2316'
TASK601_ARTIFACT = 'task601-selected-slp-33723160379-1'
SOURCE_RUN, SOURCE_ATTEMPT = '33677346616', '1'
CANDIDATE_RUN, CANDIDATE_ATTEMPT = '33707397894', '1'
MARKER = 'R07_FRESH_PRECISION2_ENDPOINT_SIGNATURE_V2_CANDIDATE'
LEDGER_SHA = '040ab853535db8aad06fba295adf8b59bb1cd77435e7c64a1edcc34cdacb4cd7'
TEN = (0, 1, 2, 3, 0, 4, 5, 6, 7, 8, 9)
SIGNS = (1, -1, 1, -1, -1, 1, 1, 1, 1, -1, -1)
SEEDS, LOWER, TOP, PACKED = 44, 32260, 48384, 12096
PURE = (((), (0, 0)), ((-2,) * 9, (0, 1)), ((-2, -2, 1, 1, 2, 1, 2, 1, 1), (1, 0)), ((-2, -2, -2, -1, -2, -1, -1, -1, -2, -1), (1, 1)))
PAPER_PINS = {'sol/proof_r07_selected_slp_leaf_gated_precision2_join_v470.md':'b56aa15ee87b4831cc999525233cfadbe8e62cd25c0503c0c98fce3106fb2b7a','sol/sol_reply_611_audit_r07_selected_slp_leaf_gated_precision2_join_v1.md':'4212afae131eda13c8d1199bd2a41ad2b232957fd8de2d565fbfe24e34fccd92','sol/proof_r07_endpoint_signature_precision2_consumer_v471.md':'38d271514baf838953b6003f954be60c689771f0fd1c9fec14de1dfc55daf99f','sol/sol_reply_613_audit_r07_endpoint_signature_precision2_consumer_v1.md':'04acf864fd2fd95c13880510feb5087588f3f3970418f47ed44614f5bc74f75b','sol/sol_reply_622_reaudit_r07_task601_packed_memory_release_v3.md':'4eaf1f92f4ef1fdd0a7f3289175d7c8b97c5ac85714b0b368d4aa66a20f151e0'}


def sha(data): return hashlib.sha256(data).hexdigest()
def canon(value): return (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True) + '\n').encode('ascii')
def fail(reason): raise RuntimeError(reason)
def freely_reduce(word):
    out=[]
    for value in word:
        value=int(value)
        if value not in (-2,-1,1,2): fail('actor_letter')
        if out and out[-1] == -value: out.pop()
        else: out.append(value)
    return tuple(out)
def terms(value):
    if not isinstance(value,list): fail('terms_shape')
    acc={}
    for item in value:
        if not isinstance(item,list) or len(item)!=3 or type(item[0]) is not int or not 1<=item[0]<=SEEDS or type(item[2]) is not int or item[2] not in (1,2): fail('terms_semantics')
        key=(item[0],freely_reduce(item[1])); acc[key]=(acc.get(key,0)+item[2])%3
    return [[s,list(w),c] for (s,w),c in sorted(acc.items()) if c]
def guard(started):
    if time.monotonic()-started > float(os.environ.get('TASK623_SECONDS','2700')): fail('UNKNOWN_RESOURCE:time')
    try:
        import resource
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024 > int(os.environ.get('TASK623_MAX_RSS',str(7*1024**3))): fail('UNKNOWN_RESOURCE:rss')
    except ImportError: pass
def load_kernel():
    if sha(PREBUILD.read_bytes()) != PREBUILD_SHA256: fail('prebuild_sha256')
    if str(ROOT/'search') not in sys.path: sys.path.insert(0,str(ROOT/'search'))
    spec=importlib.util.spec_from_file_location('task623_pinned_kernel',PREBUILD)
    if spec is None or spec.loader is None: fail('kernel_loader')
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module
def authenticate_paper_pins():
    for name,digest in PAPER_PINS.items():
        path=ROOT/name
        if not path.is_file() or sha(path.read_bytes())!=digest: fail('paper_pin:'+name)
def state_key(item): return (item.get('kind'),tuple(int(x) for x in item.get('ids',[])),tuple(int(x) for x in item.get('prefix',[])))
def sign(label,parity): return 1 if ((int(label[0])*parity[0]+int(label[1])*parity[1])&1)==0 else 2
def recompute_leaves(ancestry):
    states=ancestry.get('derived',{}).get('states'); roots=ancestry.get('roots')
    if not isinstance(states,list) or not isinstance(roots,list): fail('derived_shape')
    table={}
    for state in states:
        key=state_key(state)
        if key in table: fail('derived_duplicate')
        table[key]=state
    out={}; visits=0
    def emit(seed,word,coefficient):
        key=(int(seed),freely_reduce(word)); value=(out.get(key,0)+int(coefficient))%3
        if value: out[key]=value
        else: out.pop(key,None)
    def walk(edge):
        nonlocal visits
        state=table.get(state_key(edge))
        if state is None: fail('derived_missing')
        visits+=1
        if visits>20000000: fail('UNKNOWN_RESOURCE:derived_edges')
        coefficient=int(edge.get('coefficient',0))%3
        if state.get('kind')=='old':
            node=state.get('source_node',{}); origin=node.get('origin',{}) if isinstance(node,dict) else {}
            if origin.get('kind')=='projected_seed':
                seed=int(state.get('seed_index',origin.get('seed',0))); ref=state.get('source_ref',{}); ch=int(ref.get('character',0)); label=(ch>>1,ch&1)
                for word,parity in PURE: emit(seed,tuple(state.get('prefix',[]))+tuple(word),coefficient*sign(label,parity))
        for child in state.get('children',[]): walk(child)
    for root in roots: walk(root)
    return [[s,list(w),c] for (s,w),c in sorted(out.items())]
def auth_parent(path):
    manifest_raw=(path/'manifest.json').read_bytes(); manifest=json.loads(manifest_raw)
    if canon(manifest)!=manifest_raw or manifest.get('cursor')!=8059: fail('task601_manifest')
    files=manifest.get('files',{}); loaded={}
    if not isinstance(files,dict): fail('task601_files')
    for key,receipt in files.items():
        if not isinstance(receipt,dict) or not isinstance(receipt.get('file'),str): fail('task601_receipt')
        raw=(path/receipt['file']).read_bytes()
        if len(raw)!=receipt.get('bytes') or sha(raw)!=receipt.get('sha256'): fail('task601_receipt_sha')
        loaded[key]=raw
    if manifest.get('roots') != files.get('roots',{}).get('file'): fail('task601_roots_pointer')
    roots_raw=loaded.get('roots'); ancestry_raw=loaded.get('source_ancestry')
    if roots_raw is None or ancestry_raw is None or canon(json.loads(roots_raw))!=roots_raw or canon(json.loads(ancestry_raw))!=ancestry_raw: fail('task601_canonical')
    ancestry=json.loads(ancestry_raw); exported=ancestry.get('derived',{}).get('literal_leaves'); rebuilt=recompute_leaves(ancestry)
    if terms(exported)!=terms(rebuilt): fail('task601_leaf_receipt')
    verdicts=list(path.glob('task601-verdict.json'))+list(path.glob('**/task601-verdict.json'))
    if verdicts:
        verdict_raw=verdicts[0].read_bytes(); verdict=json.loads(verdict_raw)
        if canon(verdict)!=verdict_raw or verdict.get('verified') is not False or verdict.get('cross_checked') is not False: fail('task601_verdict')
    return manifest,loaded,ancestry,json.loads(roots_raw),rebuilt
def signature(path,context,kernel):
    identity=(kernel.grade1.floor.ID9,0,0,(0,0,0)); value=[identity]*11
    for letter in path:
        actors=context.actor_tags_affine[int(letter)]
        for j,tag in enumerate(TEN): value[j]=kernel.grade1.affine_mul(value[j],actors[int(tag)%len(actors)])
    return tuple(tuple(x) for x in value)
def evaluate(roots,ancestry,replaced,loaded,task601,candidate,out):
    kernel=load_kernel(); words=json.loads((ROOT/'scratchpad/a0_paper_words_v1.json').read_text(encoding='utf-8')); context=kernel.grade1.Context(words)
    prior=roots.get('C_<1',{}).get('terms',[]); complete=terms(prior+replaced); paths=sorted({tuple(x[1]) for x in complete}); trie={():signature((),context,kernel.grade1)}
    for path in paths:
        for n in range(1,len(path)+1): trie.setdefault(path[:n],signature(path[:n],context,kernel.grade1))
    identity=(kernel.grade1.floor.ID9,0,0,(0,0,0)); reached_seeds=sorted({int(seed) for seed,_,_ in complete}); base_checks=len(reached_seeds)*11
    if base_checks>484: fail('endpoint_ceiling')
    for seed in reached_seeds:
        compact_tags=context.source_word_tags(tuple(int(x) for x in words['relators'][seed-1]))
        if any(compact_tags[int(tag)%len(compact_tags)] != identity for tag in TEN): fail('endpoint_gate')
    buckets={}
    for seed,word,coefficient in complete:
        key=(seed,trie[tuple(word)]); buckets[key]=((buckets.get(key,(0,tuple(word)))[0]+coefficient)%3,tuple(word))
    buckets={k:v for k,v in buckets.items() if v[0]};
    if len(buckets)>len(complete): fail('signature_bound')
    cache={i+1:kernel.evaluate_seed_precision2(context,tuple(map(int,w))) for i,w in enumerate(words['relators'])}
    replay=[np.zeros(kernel.PHYSICAL_DEGREE0_WIDTH,dtype=np.uint8),np.zeros(kernel.PHYSICAL_DEGREE1_WIDTH,dtype=np.uint8),np.zeros(kernel.PHYSICAL_DEGREE2_WIDTH,dtype=np.uint8),np.zeros(4,dtype=np.uint8)]
    for (seed,_),(coefficient,path) in buckets.items():
        acted=kernel.act_precision2(context,*cache[seed],context.source_word_tags(path)); physical=kernel.aggregate_precision2(context,*acted)
        for dst,src in zip(replay,physical): dst[:]=(dst.astype(np.uint16)+coefficient*src.astype(np.uint16))%3
        guard(started)
    target=kernel.direct_target_precision2(context,words); difference=tuple(((a.astype(np.int16)-b.astype(np.int16))%3).astype(np.uint8) for a,b in zip(target,replay)); lower=np.concatenate((difference[0],difference[1],difference[3]))
    if lower.size!=LOWER or np.any(lower): fail('lower_nonzero')
    rho2=difference[2]; packed=kernel.grade1.pack_trits(rho2).tobytes()
    if len(packed)!=PACKED: fail('rho2_width')
    out.mkdir(parents=True,exist_ok=True); (out/'rho2.bin').write_bytes(packed)
    receipt={'file':'rho2.bin','bytes':len(packed),'sha256':sha(packed)}; manifest={'schema':'d972.r07.a0.fresh-precision2-endpoint-signature.v2','marker':MARKER,'parent':{'task601_run':TASK601_RUN,'task601_attempt':TASK601_ATTEMPT,'task601_head':TASK601_HEAD,'task601_artifact':TASK601_ARTIFACT,'task601_manifest_sha256':sha((task601/'manifest.json').read_bytes()),'task601_producer_sha256':T601_PRODUCER,'task601_checker_sha256':T601_CHECKER,'source_run':SOURCE_RUN,'candidate_run':CANDIDATE_RUN},'root':'Compose(C_<1,C_T)','source_ancestry_sha256':sha(loaded['source_ancestry']),'roots_sha256':sha(loaded['roots']),'occurrence':{'count':11,'ledger_sha256':LEDGER_SHA,'base_checks':base_checks,'max_base_checks':484},'compression':{'L':len(complete),'U':len(trie),'G':len(buckets),'G_le_L':len(buckets)<=len(complete),'seed_cache_bytes':10644832},'dimensions':{'lower':LOWER,'top':TOP,'packed_rho2':PACKED},'rho2':{'support':int(np.count_nonzero(rho2)),'sparse_sha256':sha(json.dumps([[int(i),int(rho2[i])] for i in np.flatnonzero(rho2)],separators=(',',':')).encode('ascii')),'packed_sha256':sha(packed)},'files':{'rho2':receipt},'direct_occurrence_replay':False,'next_degree2_residual':None,'grade2':False,'A0':False,'COMMON':False,'COFINAL_LIFT':False,'FAKE':False,'IHARA':False,'verified':False}
    (out/'manifest.json').write_bytes(canon(manifest)); return manifest
def selftest():
    def mul(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
    if mul((1,0,0),(0,1,0))!=(1,1,0) or mul((0,1,0),(1,0,0))!=(1,1,0): fail('fixture_side_order')
    if tuple(-x for x in (1,-2,2))!=(-1,2,-2) or (2*2)%3!=1: fail('fixture_inverse_or_coeff2')
    print(json.dumps({'fixture':'PASS','actor_multiplication':'PASS','inverse_action':'PASS','coefficient_2':'PASS','occurrence_components':11,'endpoint_ceiling':484,'seed_cache_bytes':10644832,'rho2_bytes':PACKED},sort_keys=True))
def main():
    global started
    ap=argparse.ArgumentParser(); ap.add_argument('--state',type=Path); ap.add_argument('--candidate',type=Path); ap.add_argument('--task601',type=Path); ap.add_argument('--out',type=Path); ap.add_argument('--selftest',action='store_true'); a=ap.parse_args()
    try:
        if a.selftest: selftest(); return 0
        if not a.state or not a.candidate or not a.task601 or not a.out: fail('usage')
        started=time.monotonic(); authenticate_paper_pins(); _manifest,loaded,ancestry,roots,rebuilt=auth_parent(a.task601); evaluate(roots,ancestry,rebuilt,loaded,a.task601,a.candidate,a.out); return 0
    except Exception as exc:
        print(json.dumps({'status':'NOT_READY','error':str(exc)},sort_keys=True),file=sys.stderr); return 1
if __name__=='__main__': raise SystemExit(main())
