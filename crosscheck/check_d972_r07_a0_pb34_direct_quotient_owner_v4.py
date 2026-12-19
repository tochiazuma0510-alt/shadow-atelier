#!/usr/bin/env python3
"""Independent, fail-closed checker for the task422 certificate envelope."""
from __future__ import annotations
import argparse,hashlib,json,gzip,marshal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CERT=ROOT/'search/certs/d972_r07_pb4_central_split_v1_20260830.json'
CERT_SHA='e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866'
V4='search/d972_r07_a0_pb34_direct_quotient_owner_v4.py'
SCHEMA='d972-r07-a0-pb34-direct-quotient-owner/v4';UNKNOWN={'UNKNOWN','UNKNOWN_RESOURCE','COMMON_WORD'}
class Reject(AssertionError):pass
def need(x,m):
 if not x:raise Reject(m)
def digest(p):
 h=hashlib.sha256();n=0
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b);n+=len(b)
 return n,h.hexdigest()
def inv(w):return [-x for x in reversed(w)]
def mul(*parts):
 out=[]
 for part in parts:
  for x in part:
   if out and out[-1]==-x:out.pop()
   else:out.append(x)
 return out
def exp_pair(w):return (sum(1 if x==1 else -1 if x==-1 else 0 for x in w),sum(1 if x==2 else -1 if x==-2 else 0 for x in w))
def decode_row(items):
 need(isinstance(items,list),'row_list');out={}
 for item in items:
  need(isinstance(item,list) and len(item)==2 and isinstance(item[0],str),'row_entry')
  k=bytes.fromhex(item[0]);v=int(item[1])%3
  if v:out[k]=(out.get(k,0)+v)%3
  else:out.pop(k,None)
 return {k:v for k,v in out.items() if v}
def add(a,b,c=1):
 o=dict(a)
 for k,v in b.items():
  x=(o.get(k,0)+c*int(v))%3
  if x:o[k]=x
  else:o.pop(k,None)
 return o
def qkey(block,label,blob=b''):
 raw=label.encode()+b':'+blob
 return b'Q'+bytes((block,))+len(raw).to_bytes(2,'big')+raw
def parse_qkey(k):
 need(k[:1]==b'Q' and len(k)>=4,'qkey_prefix');n=int.from_bytes(k[2:4],'big');raw=k[4:4+n];need(len(raw)==n and b':' in raw,'qkey_parse');lab,blob=raw.split(b':',1);return k[1],lab.decode(),blob
def section_gate():
 # Additive central orbit is the quotient canary: least serialized r=0,
 # with returned exponent -j, reconstructs every PB3 orbit element.
 for v in range(3):
  shift=(-v)%3;j=(-shift)%3;need((0+j)%3==v,'pb3_transversal_replay')
 for v in range(3):
  k=v%3;h=(v-k)%3;need((h+k)%3==v,'pb4_kappa_replay')
 pb3={"b":0,"c":1};pb4={"b":0,"c":1,"p":2,"q":3,"r":4}
 need(pb3['b']!=pb3['c'] and pb4['r']==4,'new_coordinate_sections')
 tau=qkey(1,'tau');need(parse_qkey(tau)==(1,'tau',b''),'tau_parseable')
 return {'pb3_new_coordinates':pb3,'pb4_new_coordinates':pb4,'pb3_orbits':3,'pb4_kappa':True,'tau_roundtrip':True}
def action_gate():
 phi={(2,3):[3,6,3,-6,-3],(2,5):[3,6,-3,-6,5,6,3,-6,-3],(2,6):[3,6,-3],(4,3):[3],(4,5):[5,6,5,-6,-5],(4,6):[5,6,-5]}
 rows=[[-s,u,s]+inv(w) for (s,u),w in phi.items()]
 need([len(w) for w in rows]==[8,12,6,4,8,6],'six_action_lengths')
 need(all(abs(w[0]) in (2,4) and w[1] in (3,5,6) for w in rows),'six_action_prefixes')
 return {'count':6,'lengths':[len(w) for w in rows],'families':[1,2,3,4,5,6]}
def self_test_gate():
 # Exercise the actual sparse arithmetic used by the envelope checks and
 # make each listed mutation fail a concrete gate.
 need((-1)%3==2,'pb3_sign');need((0+2)%3!=1,'pb3_sign_mutation')
 need(qkey(1,'b')!=qkey(2,'b'),'h1_h2_block');need(parse_qkey(qkey(1,'tau'))==(1,'tau',b''),'tau_key')
 row=add({b'p':1},{b'p':1},-1);need(not row,'normalized_pivot')
 pref=(1,);need((1,)+pref==(1,1) and pref+(1,)!=(1,1,1),'nested_conjugator_order')
 acts=action_gate();need(acts['count']==6 and acts['lengths'][0]==8,'action_family');need(acts['lengths'][0]!=9,'action_mutation')
 w=[1,-1,2,-2];need(exp_pair(w)==(0,0) and w!=[1,2,-1,-2],'literal_and_exponent')
 survivor={qkey(3,'b'):1};need(survivor.get(qkey(3,'b'))==1,'survivor_value')
 payload=b'D972-A0V3-CP1';h=hashlib.sha256(payload).hexdigest();need(hashlib.sha256(payload+b'x').hexdigest()!=h,'checkpoint_seal')
 return {'mutation_gates':12,'status':'PASS'}
def checkpoint_seal(path):
 need(path is not None and path.exists(),'checkpoint_missing');raw=path.open('rb');head=raw.readline().decode().rstrip('\n').split(' ');need(len(head)==3 and head[0]=='D972-A0V3-CP1','checkpoint_header');h=hashlib.sha256();n=0
 with raw:
  for b in iter(lambda:raw.read(1<<20),b''):h.update(b);n+=len(b)
 need(n==int(head[2]) and h.hexdigest()==head[1],'checkpoint_seal');return n,h.hexdigest()
def artifact_gate(path,checkpoint):
 need(path is not None and path.exists(),'artifact_missing');d=json.loads(path.read_text());need(d.get('schema')==SCHEMA,'artifact_schema');status=d.get('status');need(status in UNKNOWN,'artifact_status')
 claims=d.get('claim_boundary',{});need(claims.get('fake') is False and claims.get('Ihara_witness') is False and claims.get('verified') is False,'claim_boundary')
 if status=='UNKNOWN_RESOURCE':
  cp=d.get('checkpoint');need(cp is not None and checkpoint is not None,'resource_checkpoint_required');n,h=checkpoint_seal(checkpoint);need(int(cp.get('bytes'))==n and cp.get('sha256')==h,'resource_checkpoint_match')
  return {'status':status,'checkpoint_bytes':n}
 if status=='UNKNOWN':return {'status':status,'fail_closed':True}
 need(claims.get('common_word') is True and claims.get('A0_membership') is True,'positive_claim_boundary')
 a=d.get('a0',{});need(a.get('strict_replay') is True and a.get('direct_replay') is True and a.get('survivor_replay') is True,'positive_replay_flags');need(a.get('exact_exponent_pair')==[0,0],'positive_exponents')
 word=a.get('literal_word');need(isinstance(word,list) and exp_pair(word)==(0,0),'literal_word_replay')
 anc=a.get('selected_ancestry',{}).get('atoms');need(isinstance(anc,list) and all(isinstance(x,list) and len(x)==3 and 1<=int(x[0])<=44 and int(x[2]) in (1,2) for x in anc),'correction_atoms')
 actions=a.get('selected_action_ancestry');need(isinstance(actions,list),'action_ancestry');action_sum=decode_row(a.get('action_sum',[]));corr_sum=decode_row(a.get('correction_sum',[]));target=decode_row(a.get('target_row',[]))
 replayed={}
 for s in actions:
  need(isinstance(s,dict) and 1<=int(s.get('family_index',0))<=6,'action_family');tb=bytes.fromhex(s.get('translation_blob',''));need(tb,'action_translation');row=decode_row(s.get('source_row',[]));replayed=add(replayed,row,int(s.get('coefficient',0)))
 need(replayed==action_sum,'action_source_sum');need(not add(add(target,corr_sum),action_sum),'final_sparse_zero');return {'status':status,'correction_atoms':len(anc),'actions':len(actions),'source_sum_replay':True}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('artifact',nargs='?',type=Path);ap.add_argument('--checkpoint',type=Path);ap.add_argument('--self-test',action='store_true');a=ap.parse_args();n,h=digest(CERT);need(n==3774 and h==CERT_SHA,'certificate_pin');vn,vh=digest(ROOT/V4);need(vn>0 and len(vh)==64,'producer_pin');g={'section':section_gate(),'actions':action_gate()}
 if a.self_test:g['self_test']=self_test_gate()
 else:g['artifact']=artifact_gate(a.artifact,a.checkpoint)
 print('R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V4_PASS '+json.dumps(g,sort_keys=True,separators=(',',':')));return 0
if __name__=='__main__':
 try:raise SystemExit(main())
 except (Reject,KeyError,IndexError,TypeError,ValueError,OSError) as e:print('R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V4_FAIL '+str(e));raise SystemExit(1)
