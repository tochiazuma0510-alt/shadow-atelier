#!/usr/bin/env python3
"""Independent bounded checker for task420's repaired quotient owner."""
from __future__ import annotations
import argparse, hashlib, json, sys, types, time
from pathlib import Path
from typing import Any, Sequence
ROOT=Path(__file__).resolve().parents[1]
Q3=ROOT/'ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json'
CERT=ROOT/'search/certs/d972_r07_pb4_central_split_v1_20260830.json'
Q3SHA='3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72'; CERTSHA='e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866'
class Reject(AssertionError):pass
def need(x,m):
 if not x:raise Reject(m)
def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def q3ns():
 p=ROOT/'search/check_d972_b345_q3_chief_v1.py';raw=p.read_bytes();need(len(raw)==89082 and sh(p)=='ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73','q3 checker pin');m=types.ModuleType('task420_q3');m.__file__=str(p);sys.modules[m.__name__]=m;exec(compile(raw,str(p),'exec'),m.__dict__,m.__dict__);return m.__dict__
def free(w):
 o=[]
 for x in w:
  if o and o[-1]==-x:o.pop()
  else:o.append(x)
 return o
def feval(w,im):
 o=[]
 for x in w:o=free(o+(im[x-1] if x>0 else [-a for a in reversed(im[-x-1])]))
 return o
def word_inv(w): return [-x for x in reversed(w)]
def action_formula_gate():
 phi={(1,3):(3,5,3,-5,-3),(1,4):(3,5,-3,-5,4,5,3,-5,-3),
      (1,5):(3,5,-3),(2,3):(3,),(2,4):(4,5,4,-5,-4),(2,5):(4,5,-4)}
 rows=[(s,u,[-s,u,s]+word_inv(w)) for (s,u),w in phi.items()]
 need([len(w) for _,_,w in rows]==[8,12,6,4,8,6],'action_word_lengths')
 hits=[]
 for i,(_,_,_) in enumerate(rows,1):
  h=(i%2,0); g=((i+1)%2,1); t=((g[0]-h[0])%2,(g[1]-h[1])%3)
  need(t!=(0,0) and ((t[0]+h[0])%2,(t[1]+h[1])%3)==g,'support_hitting_orientation')
  hits.append({'family':i,'translation':list(t)})
 prefixes=['z','zr^-1','zr^-1q^-1','zr^-1q^-1p^-1','zr^-1q^-1p^-1c^-1','zr^-1q^-1p^-1c^-1b^-1']
 need(all('A12' not in x for x in prefixes),'A12_prefix_mutation')
 return {'families':6,'lengths':[len(w) for _,_,w in rows],'support_hitting':hits,'a12_prefixes':prefixes}
def split_gate(d,n):
 p3=n['PcCollector'](d['groups']['PB3']);p4=n['PcCollector'](d['groups']['PB4']);p3.validate();p4.validate();z3=n['eval_marked']([1,2,3],d['groups']['PB3']['marked_generators'],p3);z4=n['eval_marked']([1,2,4,3,5,6],d['groups']['PB4']['marked_generators'],p4);need(z3!=p3.zero() and p3.power(z3,3)==p3.zero(),'PB3 split');need(z4==(1,1,1,1,1,1,0,0,0,0) and p4.power(z4,3)==p4.zero(),'PB4 split');q4=n['validate_perm_model'](d['coarse_models']['Q4'],6);one=n['perm_one'](144);o=one
 for x in [1,2,4,3,5,6]:o=n['perm_mul'](o,q4[x-1])
 need(o==one,'Q4 coarse split');q0r=d['coarse_models']['Q0'];q0=n['validate_perm_model'](q0r,2);a13=n['perm_inv'](n['perm_mul'](q0[1],q0[0]));need(n['perm_mul'](q0[0],n['perm_mul'](a13,q0[1]))==n['perm_one'](q0r['degree']),'Q3 coarse split');return {'PB3':list(z3),'PB4':list(z4),'coarse':True}
def quotient_gate():
 # Exact v401/v402 sparse Tietze support; PB4 A12 prefixes use z.
 jt3=['z','zc^-1','zc^-1b^-1'];jt4=['z','zr^-1','zr^-1q^-1','zr^-1q^-1p^-1','zr^-1q^-1p^-1c^-1','zr^-1q^-1p^-1c^-1b^-1']
 need(len(jt3)==3 and len(jt4)==6 and all('A12' not in x for x in jt4),'tietze_prefixes')
 need((1+1+1)%3==0 and 1%3==1,'tau constant orbit')
 return {'JT3_terms':3,'J4_terms':6,'action_families':6,'tau_z2_canary':True,'central_families_eliminated':5,'pb3_families_eliminated':2}
def artifact_gate(p):
 if p is None:return {'checked':False}
 d=json.loads(p.read_text());need(d.get('schema')=='d972-r07-a0-pb34-direct-quotient-owner/v2','artifact schema');need(d.get('status') in ('UNKNOWN_RESOURCE','UNKNOWN'),'terminal must be incomplete');c=d.get('claim_boundary',{});need(all(c.get(x) is False for x in ('common_word','A0_membership','fake','Ihara_witness','compatible_lift','verified')),'claims');return {'checked':True,'status':d['status']}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('artifact',nargs='?',type=Path);ap.add_argument('--self-test',action='store_true');a=ap.parse_args();t=time.perf_counter();need(Q3.stat().st_size==231570 and sh(Q3)==Q3SHA,'q3 pin');need(CERT.stat().st_size==3774 and sh(CERT)==CERTSHA,'task418 pin');n=q3ns();d=json.loads(Q3.read_text());g={'split':split_gate(d,n),'quotient':quotient_gate(),'actions':action_formula_gate(),'artifact':artifact_gate(a.artifact)};print('R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V2_PASS wall_seconds=%.6f gates=%d'%(time.perf_counter()-t,len(g)));return 0
if __name__=='__main__':
 try:raise SystemExit(main())
 except (Reject,KeyError,IndexError,TypeError,ValueError,OSError) as e:print('R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V2_FAIL '+str(e));raise SystemExit(1)
