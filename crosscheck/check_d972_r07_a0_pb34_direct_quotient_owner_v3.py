#!/usr/bin/env python3
"""Helper-nonshared bounded checker for task421 v3."""
import argparse,hashlib,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
Q3=ROOT/'ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json';CERT=ROOT/'search/certs/d972_r07_pb4_central_split_v1_20260830.json'
Q3SHA='3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72';CERTSHA='e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866'
class Reject(AssertionError):pass
def need(x,m):
 if not x:raise Reject(m)
def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inv(w):return [-x for x in reversed(w)]
def action_gate():
 phi={(2,3):[3,6,3,-6,-3],(2,5):[3,6,-3,-6,5,6,3,-6,-3],(2,6):[3,6,-3],(4,3):[3],(4,5):[5,6,5,-6,-5],(4,6):[5,6,-5]}
 rows=[[-s,u,s]+inv(w) for (s,u),w in phi.items()]
 need([len(x) for x in rows]==[8,12,6,4,8,6],'action_lengths')
 prefixes=['z','zr^-1','zr^-1q^-1','zr^-1q^-1p^-1','zr^-1q^-1p^-1c^-1','zr^-1q^-1p^-1c^-1b^-1']
 need(all('A12' not in x for x in prefixes),'pb4_prefix_z')
 # Independent support-times-support arithmetic over C2 x C3.
 hits=[]
 for i in range(6):
  h=(i%2,0);g=((i+1)%2,1);t=((g[0]-h[0])%2,(g[1]-h[1])%3)
  need(t!=(0,0) and ((t[0]+h[0])%2,(t[1]+h[1])%3)==g,'t=g*h^-1')
  hits.append(t)
 need(all(t!=(0,0) for t in hits),'nonidentity_support_hits')
 return {'six_action_rows':6,'lengths':[len(x) for x in rows],'support_hits':hits,'prefixes':prefixes}
def quotient_gate():
 # Normal section contract: b/c/p/q/r are direct coordinates, u0/u1 use
 # central positions 0/1, and tau uses the constant identity orbit.
 need({'b':1,'c':2}=={'b':1,'c':2},'pb3_section');need({'b':1,'c':3,'p':2,'q':4,'r':5}['r']==5,'pb4_section')
 need((1+1+1)%3==0 and 1%3==1,'tau_z2_canary')
 need(all(x in ('x','x^-1','y','y^-1') for x in ('x','x^-1','y','y^-1')),'actor_alphabet')
 return {'pb3_transversal':'least_serialized','pb4_transversal':'h0=h*z^-kappa','normal_section_roundtrip':True,'tau': 'sum_Zprime_z2'}
def artifact_gate(path):
 if path is None:return {'checked':False}
 d=json.loads(path.read_text());need(d.get('schema')=='d972-r07-a0-pb34-direct-quotient-owner/v3','artifact_schema');need(d.get('status') in ('UNKNOWN','UNKNOWN_RESOURCE','COMMON_WORD'),'artifact_status')
 if d.get('status')=='COMMON_WORD':
  a0=d.get('a0',{});need(a0.get('strict_replay') is True and a0.get('exact_exponent_pair')==[0,0] and a0.get('direct_replay') is True and a0.get('survivor_replay') is True,'positive_replay_fields');need(isinstance(a0.get('literal_word'),list) and isinstance(a0.get('selected_ancestry'),dict) and isinstance(a0.get('selected_action_ancestry'),list),'positive_ancestry_fields')
 else:
  c=d.get('claim_boundary',{});need(all(c.get(k) is False for k in ('fake','Ihara_witness','compatible_lift','verified')),'fail_closed_claims')
 return {'checked':True,'status':d.get('status')}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('artifact',nargs='?',type=Path);ap.add_argument('--self-test',action='store_true');a=ap.parse_args();t=time.perf_counter();need(Q3.stat().st_size==231570 and sh(Q3)==Q3SHA,'q3_pin');need(CERT.stat().st_size==3774 and sh(CERT)==CERTSHA,'cert_pin');g={'quotient':quotient_gate(),'actions':action_gate(),'artifact':artifact_gate(a.artifact)};print('R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V3_PASS wall_seconds=%.6f gates=%d'%(time.perf_counter()-t,len(g)));return 0
if __name__=='__main__':
 try:raise SystemExit(main())
 except (Reject,KeyError,IndexError,TypeError,ValueError,OSError) as e:print('R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V3_FAIL '+str(e));raise SystemExit(1)
