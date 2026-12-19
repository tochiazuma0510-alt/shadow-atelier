#!/usr/bin/env python3
"""Independent Task542 certificate checker (no producer import)."""
import ast,hashlib,json,re,time
from collections import deque,defaultdict
from pathlib import Path
R=Path(__file__).resolve().parents[1]; C=R/'search/certs/d972_r07_a0_c2fourier_joint_floor_v1.json'; W=R/'scratchpad/a0_paper_words_v1.json';G=R/'scratchpad/fuda1_a0_rmax_data.g'
P=R/'search/d972_r07_a0_c2fourier_joint_floor_v1.py';T540=R/'sol/sol_reply_540_audit_r07_a0_c2fourier_next_rung_v1.md';V439=R/'sol/proof_r07_a0_c2fourier_joint_lift_v439.md';V397=R/'sol/proof_r07_compact_extension_presentation_a0_seed_reduction_v397.md';R411=R/'sol/luna_reply_411_r07_a0_compact_pc_invariant_owner_v1.md';C541=R/'search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json'
I9=tuple(range(9));I36=tuple(range(36));OO=[([1],[2]),([1],[-1,-2]),([2],[-1,-2]),([-2,-1],[1]),([1],[2]),([-2,-1],[2])]
def H(b):return hashlib.sha256(b).hexdigest()
def M(a,b):return tuple(b[a[i]] for i in range(len(a)))
def V(a):
 z=[0]*len(a)
 for i,j in enumerate(a):z[j]=i
 return tuple(z)
def wi(w):return [-x for x in w[::-1]]
def wm(*pp):
 o=[]
 for p in pp:
  for x in p:
   if o and o[-1]==-x:o.pop()
   else:o.append(x)
 return o
def sub(w,x,y):return wm(*[(x if q==1 else y if q==2 else wi(x) if q==-1 else wi(y)) for q in w])
def qmul(a,b):return (M(a[0],b[0]),a[1]^b[1],a[2]^b[2])
def qi(a):return (V(a[0]),a[1],a[2])
def qev(w,im):
 z=(I9,0,0)
 for q in w:z=qmul(z,im[abs(q)-1] if q>0 else qi(im[abs(q)-1]))
 return z
def fx(w,im):
 o={};p=(I36,0,0)
 for q in w:
  j=abs(q)-1
  if q>0:k=(j,p);o[k]=(o.get(k,0)+1)%3;p=qmul(p,im[j])
  else:p=qmul(p,qi(im[j]));k=(j,p);o[k]=(o.get(k,0)-1)%3
  if o.get(k)==0:o.pop(k,None)
 return o
def nrm(w,im,aq,bq):
 o={}
 for (j,h),v in fx(w,im).items():
  if j==0:
   u=qmul(h,im[0]);u2=qmul(u,bq)
   for c,z in ((0,u),(1,u2)):o[(c,z)]=(o.get((c,z),0)-v)%3
  else:o[(1,h)]=(o.get((1,h),0)+v)%3
 return {k:v for k,v in o.items() if v}
def add(a,b,s=1):
 o=dict(a)
 for k,v in b.items():
  q=(o.get(k,0)+s*v)%3
  if q:o[k]=q
  else:o.pop(k,None)
 return o
def main():
 t=time.time();c=json.loads(C.read_text());d=json.loads(W.read_text());m=re.search(r'FUDA1_Q0PERMS\s*:=\s*\[\s*(\[.*?\])\s*,\s*(\[.*?\])\s*\]\s*;;',G.read_text(),re.S);q36=[tuple(x-1 for x in ast.literal_eval(m.group(i))) for i in (1,2)];a,qc=q36[0][:9],q36[1][:9];im=((a,1,0),(qc,0,1));b=V(M(qc,a));
 expected={W:'90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893',G:'625b4d11ca882c9419d9e0d78510bf323a117673722b8dd9ec7d7e85554267ba',P:'6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba',T540:'3114977ca62727296bf4c3980e405e920169a9c10b4bfdfa80f15990aac3a31d',V439:'b18e27ac79f870a6bb5c104a12e85a95daf8644e080153305ce8447e3736f122',V397:'806c0e7015866edc917a9c07c8a3c340a6a5a29c75b751f25b91b534155936b2',R411:'e87e5e6725309b3c59e96a47cac6d28040a058c688ca5d0375150c8c6adc6f4f',C541:'29efa11882ba76798ab0e9ca39c86476429d7066c4b203200e40d182af0c15f2'}
 for p,h in expected.items():
  if H(p.read_bytes())!=h:raise RuntimeError('frozen_hash:'+str(p))
 # independent stack enumeration and marked quotient checks
 es=[I9];ix={I9:0};st=[V(qc),V(a),qc,a]
 while es:
  p=es.pop()
  for g in st:
   z=M(p,g)
   if z not in ix:ix[z]=len(es)+len(ix);es.append(z)
 if len(ix)!=504:raise RuntimeError('independent_psl_order')
 pure=c['q1_pure_A_words'];seen=set()
 for sk,w in pure.items():
  z=qev(w,im);seen.add((z[1],z[2]))
  if z[0]!=I9 or str((z[1],z[2]))!=sk:raise RuntimeError('pure_A_replay')
 if seen!={(0,0),(0,1),(1,0),(1,1)}:raise RuntimeError('pure_A_complete')
 if c['q1_order']!=2016 or c['physical_ambient']!=6048 or c['exhausted_correction_rank']!=1509 or c['action_attempts']!=6036 or c['row_insertion_attempts']!=6168:raise RuntimeError('core_fields')
 if c['target_remainder_nnz']!=0 or c['terminal']!='ORDER_2016_JOINT_MEMBER':raise RuntimeError('terminal_fields')
 # Rebuild every literal Q1 identity and normalized exponent independently.
 lit=c['source_ancestry']['full_literal_terms'];ne=[0,0]
 for si,cw,cv0 in lit:
  rr=d['relators'][si-1]
  if any(qev(sub(wm(cw,rr,wi(cw)),x,y),im)!=(I9,0,0) for x,y in OO):raise RuntimeError('literal_q1_identity')
  e=(sum(1 if z==1 else -1 if z==-1 else 0 for z in rr),sum(1 if z==2 else -1 if z==-2 else 0 for z in rr));ne[0]=(ne[0]+cv0*(e[0]//18))%3;ne[1]=(ne[1]+cv0*(e[1]//18))%3
 if ne!=[0,0] or c['source_ancestry']['full_literal_normalized_exponent_pair']!=[0,0]:raise RuntimeError('literal_exponent')
 aq,cq=q36; bq=V(M(cq,aq));g=d['g760'];gsh=[qev(sub(g,x,y),im) for x,y in OO]
 def ev0(w):
  p=I36
  for q in w:p=M(p,(aq,cq)[abs(q)-1] if q>0 else V((aq,cq)[abs(q)-1]))
  return p
 gsh=[ev0(sub(g,x,y)) for x,y in OO]
 def fx0(w):
  o={};p=I36
  for q in w:
   j=abs(q)-1
   if q>0:k=(j,p);o[k]=(o.get(k,0)+1)%3;p=M(p,(aq,cq)[j])
   else:p=M(p,V((aq,cq)[j]));k=(j,p);o[k]=(o.get(k,0)-1)%3
   if o.get(k)==0:o.pop(k,None)
  return o
 def n36(w):
  o={}
  for (j,p),v in fx0(w).items():
   if j==0:
    u=M(p,aq);u2=M(u,bq)
    for cc,z in ((0,u),(1,u2)):o[(cc,z)]=(o.get((cc,z),0)-v)%3
   else:o[(1,p)]=(o.get((1,p),0)+v)%3
  return {k:v for k,v in o.items() if v}
 def tag(w):
  o={}
  for t,(x,y) in enumerate(OO):
   for k,v in n36(sub(w,x,y)).items():o[(t,k[0],k[1])]=(o.get((t,k[0],k[1]),0)+v)%3
  return {k:v for k,v in o.items() if v}
 def ag(r):
  o={};sh=[I36,gsh[2],gsh[2],M(gsh[5],V(gsh[4])),gsh[5],gsh[5]]
  for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
   for (tt,cc,p),v in r.items():
    if tt==t:k=(bl,cc,M(sh[t],p));o[k]=(o.get(k,0)+sg*v)%3
  return {k:v for k,v in o.items() if v}
 h1=wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0]));h2=wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3])))
 tres={(0,cc,p):(-v)%3 for (cc,p),v in n36(h1).items()}
 for (cc,p),v in n36(h2).items():tres[(1,cc,p)]=(tres.get((1,cc,p),0)-v)%3
 for si,cw,cv0 in lit:tres=add(tres,ag(tag(wm(cw,d['relators'][si-1],wi(cw)))),-cv0)
 tres={k:v for k,v in tres.items() if v};enc=sorted((bl,cc,list(p),v) for (bl,cc,p),v in tres.items())
 if len(enc)!=c['q0_residual']['support_count']:raise RuntimeError('q0_support')
 if H(json.dumps(enc,separators=(',',':')).encode())!=c['q0_residual']['sha256']:raise RuntimeError('q0_digest')
 def aa(p):
  ee=[]
  for z in range(3):
   bb=tuple(p[9+9*z+j]-9-9*z for j in range(9));ee.append(int(bb!=I9 and tuple(bb[bb[j]] for j in range(9))==I9))
  if ee[2]!=(ee[0]^ee[1]):raise RuntimeError('q0_parity')
  return (ee[1],ee[0])
 pr={}
 for bl,cc,p,v in enc:k=(bl,cc,tuple(p[:9]),*aa(tuple(p)));pr[k]=(pr.get(k,0)+v)%3
 if any(pr.values()) or c['q0_residual']['projection_support_count']!=0 or any(cc not in (0,1) for _,cc,_,_ in enc):raise RuntimeError('q1_projection_or_zaug')
 if c['source_ancestry']['full_literal_term_count']!=len(lit):raise RuntimeError('literal_count_field')
 if H(json.dumps(lit,separators=(',',':')).encode())!=c['source_ancestry']['full_literal_term_digest']:raise RuntimeError('literal_digest_field')
 if c['q0_residual'].get('projection_zero') is not True or c.get('target_extra_coords_zero') is not True:raise RuntimeError('certificate_gate_fields')
 # Actual validator and three adversarial payload mutations.
 def valid(z):
  return (z.get('schema')==c['schema'] and z.get('terminal')=='ORDER_2016_JOINT_MEMBER' and z.get('exhausted_correction_rank')==1509 and z.get('q0_residual',{}).get('sha256')==c['q0_residual']['sha256'] and not z.get('downstream_claim_flags',{}).get('A0_COMMON',False) and z.get('source_ancestry',{}).get('full_literal_term_digest')==H(json.dumps(z.get('source_ancestry',{}).get('full_literal_terms',[]),separators=(',',':')).encode()))
 muts=0
 for key,mut in (('literal',lambda z:z['source_ancestry']['full_literal_terms'][0].__setitem__(2,1 if z['source_ancestry']['full_literal_terms'][0][2]==2 else 2)),('terminal',lambda z:z.__setitem__('terminal','ORDER_2016_JOINT_NONMEMBER')),('downstream',lambda z:z['downstream_claim_flags'].__setitem__('A0_COMMON',True))):
  z=json.loads(json.dumps(c));mut(z)
  if valid(z):raise RuntimeError('mutation_accepted:'+key)
  muts+=1
 out={'terminal':'ORDER_2016_JOINT_MEMBER','q1_order':len(ix)*4,'q1_group_size':len(ix),'literal_terms':len(lit),'q0_support':len(enc),'q0_digest':H(json.dumps(enc,separators=(',',':')).encode()),'projection_support':sum(1 for v in pr.values() if v),'mutations':str(muts)+'/3 PASS','runtime_seconds':time.time()-t}
 print(json.dumps(out,sort_keys=True))
if __name__=='__main__':
 try:main()
 except Exception as e:
  print(json.dumps({'terminal':'UNKNOWN_SEMANTIC','error':str(e)}));raise
