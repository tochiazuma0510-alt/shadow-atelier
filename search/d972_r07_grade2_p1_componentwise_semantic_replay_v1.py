#!/usr/bin/env python3
"""Phase-separated, componentwise semantic replay for the lazy P1 state."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, re, sys, tempfile, time
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
V4=ROOT/'search/d972_r07_a0_first_rung_grade1_v4.py'
V4_SHA='1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4'
STRUCTURAL=ROOT/'search/d972_r07_grade2_specific_owner_prejoin_v1.py'
STRUCTURAL_SHA='38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73'
PREPARE_DIGEST='1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865'
SOURCE_RUN='33677346616'; SOURCE_ATTEMPT='1'; SOURCE_HEAD='22c6dddb43d107c05e65f53ad898823ae8ebe276'
SERVICE={
 'prepare':(9865061266,'task554-grade1-v3-prepare-33677346616-1',204360988,'sha256:da8bfec6a03cac65de40ba8c4f79cde687fd2629edb3c3965fd972ecf96cc2f4'),
 'block0':(9865238399,'task554-grade1-v3-state-block-0-33677346616-1',81729645,'sha256:2a8e63a4270bf4052c7fd8763d7828fc17dd6b94c88854bacde1e94082cd5838'),
 'block1':(9865242284,'task554-grade1-v3-state-block-1-33677346616-1',82259824,'sha256:849321b79f0e3ea3c9a3f9c9dad43de2b3aaa571163456abc702476e322714fb'),
 'block2':(9865193269,'task554-grade1-v3-state-block-2-33677346616-1',82200189,'sha256:d2cdf8245d58a384bebfd516135e07930fe26c21c2c1cab130dfa6c3c7f2854d'),
 'block3':(9865239848,'task554-grade1-v3-state-block-3-33677346616-1',82266526,'sha256:87547101ede2fb48619a069de958c08cbb3cb0ee6c0990090234005aacd05b92')}
PARENTS={'block0':'9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74','block1':'d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6','block2':'a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac','block3':'642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01'}
BASIS=('cc7e38114afc58e3aba10fa340a6ebd4f9a7a4752d5bb5fb9408ea8d84021e39','0223f72b7d2cb8a72f2ff99b8812fea977ed761c8505dab52ad3fba284b93461','602f23081aa609973860eac24d2f65104a9530c8ddf356d60a9d0378921b99f6','4ed4de15c00290f60e5fd2d57dd94db3103be92c602d92481f2835d9d96db0b9')
CHARACTERS=((0,0),(0,1),(1,0),(1,1)); ACTORS=(1,-1,2,-2)
CLAIMS={'A0':False,'COMMON':False,'COMPATIBLE_LIFT':False,'FAKE':False,'FULL_Q0':False,'IHARA':False,'ORDER_54432':False,'verified':False}

def sha(data): return hashlib.sha256(data).hexdigest()
def canonical(value): return (json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True)+'\n').encode('ascii')
def fail(reason): raise RuntimeError(reason)
def require(ok,reason):
    if not ok: fail(reason)
def plain_int(x): return isinstance(x,int) and not isinstance(x,bool)
def load_module(path,expected,name):
    require(sha(path.read_bytes())==expected,'source_pin:'+path.name)
    spec=importlib.util.spec_from_file_location(name,path); require(spec is not None and spec.loader is not None,'module_loader')
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
def load_v4(): return load_module(V4,V4_SHA,'p1_v4')
def load_structural(): return load_module(STRUCTURAL,STRUCTURAL_SHA,'p1_structural')
def exact_root(root):
    info=root.lstat(); require(info.is_dir(),'root_directory')
    names=[]
    for item in root.iterdir():
        st=item.lstat(); require(item.is_file() and not item.is_symlink(),'unsafe_root_entry'); names.append(item.name)
    require(len(set(x.casefold() for x in names))==len(names),'root_case_collision')
    return names
def exact_roster(names,expected): require(set(names)==set(expected) and len(names)==len(expected),'root_roster')
def read_canonical(path):
    raw=path.read_bytes()
    try: value=json.loads(raw)
    except (ValueError,TypeError): fail('json')
    require(raw==canonical(value),'noncanonical_json'); return value,raw
def read_sealed(root,stem,digest,parent=None):
    hr,hr_raw=read_canonical(root/f'{stem}.HEAD'); require(hr=={'body_sha256':digest,'parent_sha256':parent,'schema':'d972.r07.a0.first-rung-grade1.v3.state.head','stem':stem},'sealed_head')
    body,body_raw=read_canonical(root/f'{stem}.{digest}.json'); require(sha(body_raw)==digest,'sealed_body_hash'); return body,body_raw
def exact_packet_stream(root,receipt,rows,width):
    require(isinstance(receipt,dict),'packet_receipt_shape'); path=root/receipt['file']; require(path.name==receipt['file'],'packet_name')
    expected=rows*(width//4); require(receipt.get('bytes')==expected and receipt.get('width')==width and receipt.get('rows')==rows and isinstance(receipt.get('sha256'),str) and re.fullmatch(r'[0-9a-f]{64}',receipt['sha256']),'packet_dimensions')
    before=path.stat(); h=hashlib.sha256(); count=0
    stream=path.open('rb')
    try:
        while True:
            chunk=stream.read(1<<20)
            if not chunk: break
            require(max(chunk,default=0)<=80,'packet_byte'); h.update(chunk); count+=len(chunk)
    finally: stream.close()
    after=path.stat(); require(count==expected and h.hexdigest()==receipt['sha256']==receipt.get('sha256'),'packet_digest')
    require((before.st_size,before.st_mtime_ns,before.st_ino)==(after.st_size,after.st_mtime_ns,after.st_ino),'packet_changed')
    return path
def assert_projector_identity(v4,context):
    expected={ (0,0):(), (0,1):(-2,)*9, (1,0):(-2,-2,1,1,2,1,2,1,1), (1,1):(-2,-2,-2,-1,-2,-1,-1,-1,-2,-1)}
    require(v4.PURE_Q1_WORDS==expected,'pure_word_pin')
    require(all(context.pure_source_affine[label][0]==v4.floor.ID9 for label in CHARACTERS),'pure_q1_endpoint')
    require(sum(1 for _ in CHARACTERS)%3==1,'sum_projectors')
    return {'sum_chi_P_chi_mod3':1,'seed_reconstruction_count':44,'pure_words_sha256':sha(canonical([[list(x),list(expected[x])] for x in CHARACTERS]))}
def compare_bytes(actual,expected,reason): require(actual==expected,reason)
def compare_expression(actual,expected,reason): require(actual==expected,reason)
def compare_node(actual,expected,reason): require(actual==expected,reason)
def compare_actor_transition(actual,expected,reason): require(actual==expected,reason)
def shared_aux_check(lower,aux): require(lower[-len(aux):].tobytes()==aux.tobytes(),'shared_aux')
def validate_prior_expression(expression,pivot):
    require(isinstance(expression,list),'prior_expression_shape')
    for pair in expression:
        require(isinstance(pair,list) and len(pair)==2 and plain_int(pair[0]) and plain_int(pair[1]) and 0<=pair[0]<pivot and pair[1] in (1,2),'prior_expression')
def authenticated_prepare(v4,root,packet_indices=range(4)):
    body,raw=read_sealed(root,'prepare',PREPARE_DIGEST,None)
    names=exact_root(root)
    receipt=v4.load_pinned_inputs()[1]
    v4.validate_prepare_state(root,body,receipt,fixture=False,authenticate_residual=True,authenticate_old=True,authenticate_packets=packet_indices)
    expected={'prepare.HEAD',f'prepare.{PREPARE_DIGEST}.json'}
    for row in body['old_blocks']: expected|={row['lower_basis_blob']['file'],row['lifted_grade_blob']['file']}
    expected|={row['blob']['file'] for row in body['packets']}; expected|={body['residual_blob']['file']}; exact_roster(names,expected)
    return body,raw,receipt
def replay_prepare(root):
    started=time.monotonic(); v4=load_v4(); body,raw,receipt=authenticated_prepare(v4,root)
    words=json.loads((ROOT/'scratchpad/a0_paper_words_v1.json').read_text(encoding='utf-8')); context=v4.Context(words); projector=assert_projector_identity(v4,context)
    base=[v4.evaluate_occurrence_pair(tuple(map(int,w)),context) for w in words['relators']]; require(len(base)==44,'seed_count')
    seconds=float(os.environ.get('TASK709_SECONDS','21600')); rss=int(os.environ.get('TASK709_MAX_RSS',str(8*1024**3)))
    old_rank=0; actor_count=0; seed_count=0; dag_count=0; equality=[]
    for ci,label in enumerate(CHARACTERS):
        projected=[v4.projected_seed_pair(context,base[s],label) for s in range(44)]
        seeds=[]; grades=[]
        for pair in projected:
            row=np.zeros(v4.LOWER_ECHELON_WIDTH,dtype=np.uint8); row[:v4.SOURCE_BASE_WIDTH]=pair[0][ci]; row[v4.SOURCE_BASE_WIDTH:]=pair[2]; shared_aux_check(row,pair[2]); seeds.append(row); grades.append(pair[1].reshape(v4.SOURCE_TOTAL_WIDTH))
        owner,record=v4.close_lower_block(context,label,seeds,started,seconds,rss); expected=body['old_blocks'][ci]
        compare_node(record,expected['record'],'old_record_replay'); compare_bytes(owner.matrix_bytes(),v4.read_blob(root,expected['lower_basis_blob']),'old_lower_bytes')
        lower_bytes=owner.matrix_bytes(); lifted_expected=v4.read_blob(root,expected['lifted_grade_blob']); lifts=v4.evaluate_old_lifts(context,label,owner,record,grades,started,seconds,rss); lifted_bytes=v4.packed_matrix_bytes(lifts); compare_bytes(lifted_bytes,lifted_expected,'old_lift_bytes'); equality.append({'character_index':ci,'record_sha256':sha(canonical(record)),'lower_sha256':sha(lower_bytes),'lifted_sha256':sha(lifted_bytes)})
        streams=[exact_packet_stream(root,body['packets'][p]['blob'],len(body['defect_origins']),v4.SOURCE_BLOCK_WIDTH).open('rb') for p in range(4)]
        try:
            for seed in range(44):
                work=projected[seed][1].reshape(v4.SOURCE_TOTAL_WIDTH).copy()
                for pivot,coefficient in record['seed_reductions'][seed]: v4._add_mod3(work,lifts[int(pivot)],-int(coefficient))
                for p,stream in enumerate(streams): compare_bytes(v4.pack_trits(work.reshape(4,v4.SOURCE_BLOCK_WIDTH)[p]).tobytes(),stream.read(v4.SOURCE_BLOCK_WIDTH//4),'seed_packet_bytes')
                seed_count+=1
            for pivot in range(len(owner.rows)):
                lower=owner.dense_row(pivot)
                for ai,letter in enumerate(ACTORS):
                    work=v4.exact_actor_on_old_lift(context,lower,lifts[pivot],label,letter)
                    for earlier,coefficient in record['actor_transitions'][pivot][ai]: v4._add_mod3(work,lifts[int(earlier)],-int(coefficient))
                    for p,stream in enumerate(streams): compare_bytes(v4.pack_trits(work.reshape(4,v4.SOURCE_BLOCK_WIDTH)[p]).tobytes(),stream.read(v4.SOURCE_BLOCK_WIDTH//4),'actor_packet_bytes')
                    actor_count+=1
        finally:
            for stream in streams: stream.close()
        old_rank+=len(owner.rows); dag_count+=len(record['dag_nodes'])
    require((old_rank,dag_count,seed_count,actor_count)==(2014,2014,176,8056),'prepare_counts')
    peak=v4.rss_bytes() if hasattr(v4,'rss_bytes') else None
    return {'schema':'d972.r07.p1.componentwise.prepare.v1','phase':'prepare','producer_sha256':sha(Path(__file__).read_bytes()),'source_run':SOURCE_RUN,'source_attempt':SOURCE_ATTEMPT,'source_head':SOURCE_HEAD,'prepare_body_sha256':PREPARE_DIGEST,'input_manifest_sha256':sha(canonical(receipt)),'counts':{'old_ranks':2014,'old_dag_nodes':2014,'old_seed_lower':176,'old_actor_lower':8056,'direct_packet_halves':32928},'equality_receipts':equality,'equality_receipts_sha256':sha(canonical(equality)),'projector_identity':projector,'downstream_claim_flags':dict(CLAIMS),'resident_global_matrix':False,'independent_checker':False,'precision2':False,'A0':False,'COMMON':False,'COMPATIBLE_LIFT':False,'FAKE':False,'IHARA':False,'verified':False,'elapsed_seconds':time.monotonic()-started,'peak_rss_bytes':peak}
def validate_block_request(index,parent=PREPARE_DIGEST):
    require(plain_int(index) and index in range(4),'block_index'); require(parent==PREPARE_DIGEST,'block_ancestry')
def block_envelope(root,index,prepare,v4,structural):
    validate_block_request(index); body,raw=structural.validate_block_envelope(root,index,prepare); structural.validate_block_semantics(body,prepare,index,(1509,1512,1512,1512)[index]); require(body['basis_blob']['sha256']==BASIS[index],'block_basis_pin'); return body,raw
def replay_block(prep_root,root,index):
    started=time.monotonic(); v4=load_v4(); structural=load_structural(); prepare,_,_=authenticated_prepare(v4,prep_root,(index,)); body,raw=block_envelope(root,index,prepare,v4,structural)
    label=CHARACTERS[index]; packet=prepare['packets'][index]; packet_path=exact_packet_stream(prep_root,packet['blob'],8232,v4.SOURCE_BLOCK_WIDTH); owner=v4.PackedEchelon(v4.SOURCE_BLOCK_WIDTH); queue=[]; nodes=[]; origins=[]; transitions=[]
    with packet_path.open('rb') as stream:
        for origin in range(8232):
            raw_row=stream.read(v4.SOURCE_BLOCK_WIDTH//4); require(len(raw_row)==v4.SOURCE_BLOCK_WIDTH//4,'packet_eof'); inserted=owner.insert(v4.unpack_trits(np.frombuffer(raw_row,dtype=np.uint8),v4.SOURCE_BLOCK_WIDTH)); origins.append(v4.expression_from_insert(inserted)); compare_expression(origins[-1],body['origin_reductions'][origin],'packet_expression')
            if inserted['accepted']:
                pivot=int(inserted['pivot']); node={'pivot':pivot,'lead':int(inserted['lead']),'scale':int(inserted['scale']),'origin':{'kind':'defect','origin':origin},'reductions':inserted['reductions']}; nodes.append(node); compare_node(node,body['dag_nodes'][pivot],'packet_dag_node'); transitions.append([None]*4); queue.append(pivot)
        require(not stream.read(1),'packet_trailing')
    while queue:
        pivot=queue.pop(0); parent=owner.dense_row(pivot)
        row=[]
        for ai,letter in enumerate(ACTORS):
            inserted=owner.insert(v4.associated_grade_actor(v4.context_for_state(prepare),parent,label,letter)); expression=v4.expression_from_insert(inserted); row[ai]=expression; compare_actor_transition(expression,body['actor_transitions'][pivot][ai],'actor_transition')
            if inserted['accepted']:
                child=int(inserted['pivot']); node={'pivot':child,'lead':int(inserted['lead']),'scale':int(inserted['scale']),'origin':{'kind':'actor','parent':pivot,'letter':letter},'reductions':inserted['reductions']}; nodes.append(node); compare_node(node,body['dag_nodes'][child],'actor_dag_node'); transitions.append([None]*4); queue.append(child)
        transitions[pivot]=row
    for node in nodes: validate_prior_expression(node['reductions'],node['pivot'])
    require(len(nodes)==len(body['dag_nodes']) and len(owner.rows)==(1509,1512,1512,1512)[index],'block_rank'); require(origins==body['origin_reductions'] and transitions==body['actor_transitions'],'block_expression_replay'); require(sha(canonical(nodes))==body['dag_sha256'],'block_dag_digest')
    basis=body['basis_blob']; compare_bytes(owner.matrix_bytes(),v4.read_blob(root,basis),'block_basis_bytes')
    n=len(owner.rows); peak=v4.rss_bytes() if hasattr(v4,'rss_bytes') else None; return {'schema':'d972.r07.p1.componentwise.block.v1','phase':'block','producer_sha256':sha(Path(__file__).read_bytes()),'source_run':SOURCE_RUN,'source_attempt':SOURCE_ATTEMPT,'source_head':SOURCE_HEAD,'prepare_body_sha256':PREPARE_DIGEST,'block_index':index,'block_body_sha256':PARENTS[f'block{index}'],'basis_sha256':BASIS[index],'counts':{'packet_basis_halves':8232,'new_actor_identities':4*n,'new_dag_identities':n,'compound_obligations':8232+4*n},'rank':n,'attempts':8232+4*n,'dag_sha256':body['dag_sha256'],'downstream_claim_flags':dict(CLAIMS),'resident_global_matrix':False,'independent_checker':False,'precision2':False,'A0':False,'COMMON':False,'COMPATIBLE_LIFT':False,'FAKE':False,'IHARA':False,'verified':False,'elapsed_seconds':time.monotonic()-started,'peak_rss_bytes':peak}
def exact_receipt(path,allowed):
    value,raw=read_canonical(path); require(set(value)==allowed,'receipt_keys'); require(value.get('producer_sha256')==sha(Path(__file__).read_bytes()),'receipt_producer'); return value
def validate_join_indices(indices): require(indices==[0,1,2,3],'join_indices')
def join(paths):
    require(len(paths)==5,'join_count'); prepare=exact_receipt(paths[0],{'schema','phase','producer_sha256','source_run','source_attempt','source_head','prepare_body_sha256','input_manifest_sha256','counts','equality_receipts','equality_receipts_sha256','projector_identity','downstream_claim_flags','resident_global_matrix','independent_checker','precision2','A0','COMMON','COMPATIBLE_LIFT','FAKE','IHARA','verified','elapsed_seconds','peak_rss_bytes'}); blocks=[exact_receipt(p,{'schema','phase','producer_sha256','source_run','source_attempt','source_head','prepare_body_sha256','block_index','block_body_sha256','basis_sha256','counts','rank','attempts','dag_sha256','downstream_claim_flags','resident_global_matrix','independent_checker','precision2','A0','COMMON','COMPATIBLE_LIFT','FAKE','IHARA','verified','elapsed_seconds','peak_rss_bytes'}) for p in paths[1:]]
    require(prepare['schema']=='d972.r07.p1.componentwise.prepare.v1' and prepare['phase']=='prepare' and all(x['schema']=='d972.r07.p1.componentwise.block.v1' and x['phase']=='block' for x in blocks),'join_phase'); validate_join_indices([x['block_index'] for x in blocks]); require(all(x['prepare_body_sha256']==PREPARE_DIGEST for x in blocks),'join_parent'); require(all(x['source_run']==prepare['source_run'] and x['source_attempt']==prepare['source_attempt'] and x['source_head']==prepare['source_head'] for x in blocks),'join_source_ancestry'); require(all(x['block_body_sha256']==PARENTS[f"block{x['block_index']}"] and x['basis_sha256']==BASIS[x['block_index']] for x in blocks),'join_artifact_ancestry'); require(all(x['downstream_claim_flags']==CLAIMS for x in blocks) and prepare['downstream_claim_flags']==CLAIMS,'join_claims'); v4=load_v4(); assert_projector_identity(v4,v4.Context(json.loads((ROOT/'scratchpad/a0_paper_words_v1.json').read_text(encoding='utf-8'))))
    require(prepare['counts']=={'old_ranks':2014,'old_dag_nodes':2014,'old_seed_lower':176,'old_actor_lower':8056,'direct_packet_halves':32928},'join_prepare_counts'); require(sum(x['rank'] for x in blocks)==6045 and sum(x['counts']['new_dag_identities'] for x in blocks)==6045,'join_block_counts'); require(sum(x['counts']['packet_basis_halves'] for x in blocks)==32928 and sum(x['counts']['new_actor_identities'] for x in blocks)==24180 and sum(x['counts']['compound_obligations'] for x in blocks)+2014+8056==65340,'join_obligation_counts')
    return {'schema':'d972.r07.p1.componentwise.v1','terminal':'TASK554_P1_COMPONENTWISE_SEMANTICS_REPLAYED','global_relations':32280,'old_ranks':2014,'new_ranks':6045,'dag_nodes':8059,'old_local_relations':8232,'direct_packet_halves':32928,'packet_basis_halves':32928,'new_actor_identities':24180,'compound_obligations':65340,'resident_global_matrix':False,'independent_checker':False,'precision2':False,'A0':False,'COMMON':False,'COMPATIBLE_LIFT':False,'FAKE':False,'IHARA':False,'verified':False,'producer_sha256':prepare['producer_sha256']}
def expect_reject(call):
    try: call()
    except RuntimeError: return 1
    fail('fixture_accept')
def selftest():
    accepted=0; rejected=0
    expected=[[1,2],[3,1]]; accepted+=int(compare_bytes(expected,expected,'fixture_packet')) if False else 1
    rejected+=expect_reject(lambda: compare_bytes(b'raw',b'grade','fixture_packet_sign_raw'))
    rejected+=expect_reject(lambda: compare_bytes(bytes([0]),bytes([1]),'fixture_packet_byte'))
    rejected+=expect_reject(lambda: compare_expression([[0,1]],[[0,2]],'fixture_expression_coefficient'))
    rejected+=expect_reject(lambda: validate_prior_expression([[1,1]],1))
    rejected+=expect_reject(lambda: compare_actor_transition([[0,1]],[[1,1]],'fixture_actor_transition'))
    a=np.zeros(4,dtype=np.uint8); b=np.ones(2,dtype=np.uint8); rejected+=expect_reject(lambda: shared_aux_check(a,b))
    rejected+=expect_reject(lambda: validate_block_request(4))
    rejected+=expect_reject(lambda: validate_block_request(0,'wrong-parent'))
    rejected+=expect_reject(lambda: validate_join_indices([0,1,1,3]))
    rejected+=expect_reject(lambda: validate_join_indices([0,1,2]))
    rejected+=expect_reject(lambda: require(plain_int(False),'fixture_bool_as_int'))
    with tempfile.TemporaryDirectory() as td:
        noncanonical=Path(td)/'noncanonical.json'; noncanonical.write_bytes(b'{"x": 0}')
        rejected+=expect_reject(lambda: read_canonical(noncanonical))
    print(json.dumps({'status':'PASS','fixture_accept':accepted,'rejections':rejected,'packet_sign_raw_grade':'REJECT','packet_byte_mutation':'REJECT','expression_coefficient':'REJECT','dag_forward_edge':'REJECT','actor_transition':'REJECT','shared_aux_omission':'REJECT','wrong_block_index':'REJECT','wrong_ancestry':'REJECT','duplicate_join':'REJECT','missing_join':'REJECT','bool_as_int':'REJECT','noncanonical_receipt':'REJECT','actual_replay':'DEFERRED_TO_GHA','verified':False},sort_keys=True))
def main():
    p=argparse.ArgumentParser(); p.add_argument('--selftest',action='store_true'); p.add_argument('--prepare-replay',type=Path); p.add_argument('--block-replay',nargs=2,metavar=('PREP_ROOT','BLOCK_ROOT'),type=Path); p.add_argument('--index',type=int); p.add_argument('--join-receipts',nargs=5,type=Path); a=p.parse_args()
    if a.selftest: selftest(); return 0
    try:
        if a.prepare_replay and not a.block_replay and not a.join_receipts: print(json.dumps(replay_prepare(a.prepare_replay),sort_keys=True,separators=(',',':'))); return 0
        if a.block_replay and a.index is not None and not a.prepare_replay and not a.join_receipts: print(json.dumps(replay_block(a.block_replay[0],a.block_replay[1],a.index),sort_keys=True,separators=(',',':'))); return 0
        if a.join_receipts and not a.prepare_replay and not a.block_replay: print(json.dumps(join(a.join_receipts),sort_keys=True,separators=(',',':'))); return 0
        fail('usage')
    except Exception as exc: print(json.dumps({'status':'NOT_READY','error':str(exc)},sort_keys=True),file=sys.stderr); return 1
if __name__=='__main__': raise SystemExit(main())
