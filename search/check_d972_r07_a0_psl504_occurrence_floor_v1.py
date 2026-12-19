#!/usr/bin/env python3
"""Independent Task 538 checker; no producer import or shared helper."""
import ast, hashlib, json, re
from collections import deque
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parents[1]; J=R/'scratchpad/a0_paper_words_v1.json'; G=R/'scratchpad/fuda1_a0_rmax_data.g'
CO=R/'scratchpad/a0_paper_coarse_v2.py'; F=R/'sol/fable_reply_r07_a0_paper_closure_v1.md'; V=R/'sol/proof_r07_a0_seed12_coarse_obstruction_live_bridge_v436.md'; W=R/'sol/proof_r07_a0_psl504_occurrence_floor_v437.md'; T=R/'sol/sol_reply_537_audit_r07_a0_psl504_floor_v1.md'
ID=tuple(range(9)); A=None; ELS=None
def mul(a,b): return tuple(b[a[i]] for i in range(9))
def inv(a):
 z=[0]*9
 for i,j in enumerate(a): z[j]=i
 return tuple(z)
def group():
 t=G.read_text(); m=re.search(r'FUDA1_Q0PERMS\s*:=\s*\[\s*(\[.*?\])\s*,\s*(\[.*?\])\s*\]\s*;;',t,re.S)
 q=[tuple(x-1 for x in ast.literal_eval(m.group(i))[:9]) for i in (1,2)]
 # Different enumeration and pivot policy from producer.
 st=(inv(q[1]),inv(q[0]),q[1],q[0]); out=[ID]; ix={ID:0}; todo=[ID]
 while todo:
  x=todo.pop()
  for y in st:
   z=mul(y,x)
   if z not in ix: ix[z]=len(out);out.append(z);todo.append(z)
 return q,out,ix
def wi(w): return [-x for x in w[::-1]]
def wm(*pp):
 o=[]
 for p in pp:
  for x in p:
   if o and o[-1]==-x:o.pop()
   else:o.append(x)
 return o
def sub(w,x,y):
 o=[]
 for q in w:o=wm(o, x if q==1 else y if q==2 else wi(x) if q==-1 else wi(y))
 return o
def ev(w,im,ix):
 z=ID
 for q in w:z=mul(z,im[abs(q)-1] if q>0 else inv(im[abs(q)-1]))
 return ix[z]
def fox(w,im,ix):
 o={}; p=ID
 for q in w:
  k=abs(q)-1
  if q>0:
   z=(k,ix[p]);o[z]=(o.get(z,0)+1)%3;p=mul(p,im[k])
  else:
   p=mul(p,inv(im[k]));z=(k,ix[p]);o[z]=(o.get(z,0)-1)%3
  if o.get(z)==0:o.pop(z,None)
 return o
def occ():
 u=[-2,-1];z=[-1,-2]
 return [([1],[2]),([1],z),([2],z),(u,[1]),([1],[2]),(u,[2])]
def norm(w,a,b,c,ix):
 o={};p=ID
 for q in fox(w,(a,c),ix): pass
 for (k,h),v in fox(w,(a,c),ix).items():
  p=ELS[h]
  if k==0:
   o[(0,0)]=(o.get((0,0),0)+v)%3;o[(1,ix[mul(p,a)])]=(o.get((1,ix[mul(p,a)]),0)-v)%3;o[(2,ix[mul(mul(p,a),b)])]=(o.get((2,ix[mul(mul(p,a),b)]) ,0)-v)%3
  else:o[(2,h)]=(o.get((2,h),0)+v)%3
 return {k:v for k,v in o.items() if v}
def tagged(w,a,b,c,ix):
 o={}
 for t,(x,y) in enumerate(occ()):
  for (k,h),v in norm(sub(w,x,y),a,b,c,ix).items():
   z=(t,k,h);o[z]=(o.get(z,0)+v)%3
   if not o[z]:o.pop(z,None)
 return o
def kp(k):
 if isinstance(k,str):return 6054+(k=='N2')
 t,c,h=k;return t*1009+(0 if c==0 else 1+h if c==1 else 505+h)
def ks(i):
 if i>=6054:return 'N1' if i==6054 else 'N2'
 t,q=divmod(i,1009)
 return (t,0,0) if q==0 else (t,1,q-1) if q<=504 else (t,2,q-505)
class Span:
 def __init__(s,w,rev):s.w=w;s.rev=rev;s.p=[];s.r={}
 def dense(s,x):
  z=np.zeros(s.w,dtype=np.uint8)
  for k,v in x.items():z[kp(k)]=v
  return z
 def add(s,x):
  z=s.dense(x) if isinstance(x,dict) else x.copy()
  for p in s.p:
   c=int(z[p])
   if c:z[:]=(z.astype(np.int16)-c*s.r[p])%3
  q=np.flatnonzero(z)
  if not len(q):return False
  p=int(q[-1] if s.rev else q[0]);c=int(z[p]);s.r[p]=((c if c==1 else 2)*z%3).astype(np.uint8);s.p.append(p);return True
 def reduce(s,x):
  z=s.dense(x) if isinstance(x,dict) else x.copy()
  for p in s.p:
   c=int(z[p])
   if c:z[:]=(z.astype(np.int16)-c*s.r[p])%3
  return {ks(i):int(v) for i,v in enumerate(z) if v}
def act(z,im,ix):
 o=np.zeros_like(z)
 for t,g in enumerate(im):
  b=t*1009;o[b]=z[b]
  for c in (1,2):
   d=b+(1 if c==1 else 505)
   for h in range(504):o[d+ix[mul(g,ELS[h])]]=z[d+h]
 o[6054:]=z[6054:];return o
def agg(z,gy,gu,gx,ix):
 o=np.zeros(2020,dtype=np.uint8)
 for t,b,sg,g in ((0,0,1,ID),(1,0,-1,gy),(2,0,1,gy),(3,1,-1,mul(gu,inv(gx))),(4,1,-1,gu),(5,1,1,gu)):
  sb=t*1009;db=b*1009;o[db]=(int(o[db])+sg*int(z[sb]))%3
  for c in (1,2):
   ss=sb+(1 if c==1 else 505);dd=db+(1 if c==1 else 505)
   for h in range(504):o[dd+ix[mul(g,ELS[h])]]=(int(o[dd+ix[mul(g,ELS[h])]])+sg*int(z[ss+h]))%3
 o[2018:]=z[6054:];return o
def main():
 global ELS,A
 d=json.loads(J.read_text());q,ELS,ix=group();A=q[0];C=q[1];B=inv(mul(C,A)); assert len(ELS)==504 and mul(mul(A,B),C)==ID
 oo=occ(); w=d['g760']; imgs=[(x,y) for x,y in oo]; gi=[ELS[ev(sub(w,x,y),(A,C),ix)] for x,y in oo]
 for r0 in d['relators']:
  for x,y in oo: assert ev(sub(r0,x,y),(A,C),ix)==0
 h1=wm(sub(w,*oo[2]),wi(sub(w,*oo[1])),sub(w,*oo[0]));h2=wm(sub(w,*oo[5]),wi(sub(w,*oo[4])),wi(sub(w,*oo[3])))
 assert ev(h1,(A,C),ix)==0 and ev(h2,(A,C),ix)==0
 def base(h):return norm(h,A,B,C,ix)
 target={};
 for (c,h),v in base(h1).items():target[(0,c,h)]=(-v)%3
 for (c,h),v in base(h2).items():target[(1,c,h)]=(target.get((1,c,h),0)-v)%3
 target={k:v for k,v in target.items() if v}
 S=Span(6056,True);Q=deque();seedrank=0; seed_dense=[]
 for w0 in d['relators']:
  ex=(sum(1 if x==1 else -1 if x==-1 else 0 for x in w0),sum(1 if x==2 else -1 if x==-2 else 0 for x in w0));assert ex[0]%18==ex[1]%18==0
  r=tagged(w0,A,B,C,ix);r['N1']=(ex[0]//18)%3;r['N2']=(ex[1]//18)%3
  r={k:v for k,v in r.items() if v}
  seed_dense.append(S.dense(r))
  if S.add(r):Q.append(S.r[S.p[-1]].copy())
 seedrank=len(S.p); attempts=0
 while Q:
  z=Q.popleft()
  for l in (-2,2,-1,1):
   attempts+=1; im=[]
   for x,y in oo:im.append(ELS[ev(x if l>0 and abs(l)==1 else y if l>0 else wi(x) if abs(l)==1 else wi(y),(A,C),ix)])
   if S.add(act(z,im,ix)):Q.append(S.r[S.p[-1]])
   assert len(S.p)<=507
 P=Span(2020,True)
 for p in S.p:P.add(agg(S.r[p],gi[2],gi[5],gi[4],ix))
 rem=P.reduce(target); member=not rem
 # Independently replay all 44 direct g*r-g differences and the fixed aggregate.
 def phys(word):
  z1=wm(sub(word,*oo[2]),wi(sub(word,*oo[1])),sub(word,*oo[0]));z2=wm(sub(word,*oo[5]),wi(sub(word,*oo[4])),wi(sub(word,*oo[3])))
  return {(0,c,h):v for (c,h),v in norm(z1,A,B,C,ix).items()} | {(1,c,h):v for (c,h),v in norm(z2,A,B,C,ix).items()}
 bg=phys(w)
 for r0,zd in zip(d['relators'],seed_dense):
  ex=(sum(1 if x==1 else -1 if x==-1 else 0 for x in r0),sum(1 if x==2 else -1 if x==-2 else 0 for x in r0))
  lhs=agg(zd,gi[2],gi[5],gi[4],ix); rhs=np.zeros(2020,dtype=np.uint8)
  for k,v in phys(wm(w,r0)).items(): rhs[kp(k)]=(rhs[kp(k)]+v)%3
  for k,v in bg.items(): rhs[kp(k)]=(int(rhs[kp(k)])-v)%3
  rhs[2018]=(ex[0]//18)%3;rhs[2019]=(ex[1]//18)%3
  assert np.array_equal(lhs,rhs)
 hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (J,G,CO,F,V,W,T)}
 out={'schema':'d972-r07-a0-psl504-occurrence-floor/v1','frozen_hashes':hashes,'group_size':len(ELS),'occurrence_ambient_key_count':6056,'seed_rank':seedrank,'exhausted_correction_rank':len(S.p),'action_attempts':attempts,'action_rises':len(S.p)-seedrank,'physical_image_rank':len(P.p),'target_pair':[0,0],'target_remainder_nnz':len(rem),'target_remainder_digest':hashlib.sha256(json.dumps(sorted((str(k),v) for k,v in rem.items()),separators=(',',':')).encode()).hexdigest(),'terminal':'PSL504_FLOOR_MEMBER' if member else 'PSL504_FLOOR_NONMEMBER','descent_audit':'PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR','direct_seed_formula_check':True,'downstream_claim_flags':{'A0_NONMEMBER':False,'A0_COMMON':False,'FAKE':False,'IHARA':False,'verified':False,'descent_precondition':True,'quotient_member':member}}
 print(json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
