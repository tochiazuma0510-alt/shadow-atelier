#!/usr/bin/env python3
import ast,hashlib,importlib.util,json,re
from pathlib import Path
from collections import defaultdict
R=Path(__file__).resolve().parents[1]
CAP=Path(r'C:\Users\81905\AppData\Local\Temp\task539_psl504_producer_stdout.json')
W=R/'scratchpad/a0_paper_words_v1.json'; G=R/'scratchpad/fuda1_a0_rmax_data.g'
T=R/'sol/sol_reply_537_audit_r07_a0_psl504_floor_v1.md'
ADD=R/'sol/fable_reply_r07_a0_paper_closure_v2_addendum.md'
CH=(3799820,'0f5dba1c51e5a39c46fa8a4382e6ee084fc8d629666114fb40000c54c5c91bb2')
TH='b331fea766aef5287f52dad25b01b70711b658c54294b5217afe2e1c0d79d002'
I9=tuple(range(9));ID36=tuple(range(36));E=[];OO=[((1,),(2,)),((1,),(-1,-2)),((2,),(-1,-2)),((-2,-1),(1,)),((1,),(2,)),((-2,-1),(2,))]
def H(b):return hashlib.sha256(b).hexdigest()
def M(a,b):return tuple(b[a[i]] for i in range(len(a)))
def V(a):
 z=[0]*len(a)
 for i,j in enumerate(a):z[j]=i
 return tuple(z)
def wi(w):return tuple(-x for x in w[::-1])
def wm(*pp):
 o=[]
 for p in pp:
  for x in p:
   if o and o[-1]==-x:o.pop()
   else:o.append(x)
 return tuple(o)
def sub(w,x,y):return wm(*[x if q==1 else y if q==2 else wi(x) if q==-1 else wi(y) for q in w])
def ev(w,im):
 z=tuple(range(len(im[0])))
 for q in w:z=M(z,im[abs(q)-1] if q>0 else V(im[abs(q)-1]))
 return z
def fx(w,im,ix):
 o={};p=tuple(range(len(im[0])))
 for q in w:
  j=abs(q)-1
  if q>0:k=(j,ix[p]);o[k]=(o.get(k,0)+1)%3;p=M(p,im[j])
  else:p=M(p,V(im[j]));k=(j,ix[p]);o[k]=(o.get(k,0)-1)%3
  if o.get(k)==0:o.pop(k,None)
 return o
def norm(w,a,b,c,ix):
 o={}
 for (j,h),v in fx(w,(a,c),ix).items():
  p=E[h]
  if j==0:
   o[(0,0)]=(o.get((0,0),0)+v)%3;u=M(p,a);o[(1,ix[u])]=(o.get((1,ix[u]),0)-v)%3;u=M(u,b);o[(2,ix[u])]=(o.get((2,ix[u]),0)-v)%3
  else:o[(2,h)]=(o.get((2,h),0)+v)%3
 return {k:v for k,v in o.items() if v}
def tagged(w,a,b,c,ix):
 o={}
 for t,(x,y) in enumerate(OO):
  for k,v in norm(sub(w,x,y),a,b,c,ix).items():
   z=(t,k[0],k[1]);o[z]=(o.get(z,0)+v)%3
   if not o[z]:o.pop(z,None)
 return o
def add(a,b,s=1):
 o=dict(a)
 for k,v in b.items():
  z=(o.get(k,0)+s*v)%3
  if z:o[k]=z
  else:o.pop(k,None)
 return o
def ag(r,sh):
 o={}
 for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
  for (tt,j,h),v in r.items():
   if tt==t:
    k=(bl,j,sh[t][h]);o[k]=(o.get(k,0)+sg*v)%3
    if not o[k]:o.pop(k,None)
 return o
def main():
 global E
 raw=CAP.read_bytes()
 if (len(raw),H(raw))!=CH:raise RuntimeError('capture_pin')
 d=json.loads(raw); core={'terminal':'PSL504_FLOOR_MEMBER','group_size':504,'occurrence_ambient_key_count':6056,'seed_rank':21,'exhausted_correction_rank':505,'action_attempts':2020,'action_rises':484,'physical_image_rank':407,'target_remainder_nnz':0}
 for k,v in core.items():
  if d.get(k)!=v:raise RuntimeError('core_mismatch:'+k)
 fl=d.get('downstream_claim_flags',{})
 if any(fl.get(k) for k in ('A0_NONMEMBER','A0_COMMON','FAKE','IHARA','verified')):raise RuntimeError('positive_flag')
 if H(T.read_bytes())!=TH or 'PSL504_FLOOR_SOUND_AFTER_N_SPLIT_REPAIR' not in T.read_text():raise RuntimeError('task537_gate')
 q36=[];m=re.search(r'FUDA1_Q0PERMS\s*:=\s*\[\s*(\[.*?\])\s*,\s*(\[.*?\])\s*\]\s*;;',G.read_text(),re.S)
 q36=[tuple(x-1 for x in ast.literal_eval(m.group(i))) for i in (1,2)];a,c=q36[0][:9],q36[1][:9];b=V(M(c,a))
 es={I9:0};E=[I9];Q=[I9]
 while Q:
  p=Q.pop()
  for g in (a,c,V(a),V(c)):
   z=M(p,g)
   if z not in es:es[z]=len(E);E.append(z);Q.append(z)
 if len(E)!=504:raise RuntimeError('group_size')
 words=json.loads(W.read_text()); seeds=[]
 for w in words['relators']:
  ex=(sum(1 if x==1 else -1 if x==-1 else 0 for x in w),sum(1 if x==2 else -1 if x==-2 else 0 for x in w))
  if ex[0]%18 or ex[1]%18:raise RuntimeError('exponent')
  r=tagged(w,a,b,c,es)
  if ex[0]//18%3:r['N1']=ex[0]//18%3
  if ex[1]//18%3:r['N2']=ex[1]//18%3
  seeds.append(r)
 imgs={l:tuple(tuple(es[M(E[es[ev((x if l>0 and abs(l)==1 else y if l>0 else wi(x) if abs(l)==1 else wi(y)),(a,c))]],E[h])] for h in range(504)) for x,y in OO) for l in (1,-1,2,-2)}
 dag=d['source_seed_conjugation_product_DAG'];BE=dag['basis_expressions'];IE=dag['image_expressions'];MT={int(p):int(v) for p,v in d['member_coefficients']};tm={}
 def merge(ts):
  z=defaultdict(int)
  for i,w,v in ts:z[(i,tuple(w))]=(z[(i,tuple(w))]+v)%3
  return [(i,w,v) for (i,w),v in z.items() if v]
 def terms(p):
  p=str(p)
  if p in tm:return tm[p]
  out=[]
  for k,v in BE[p]:
   if k[0]=='seed':out.append((int(k[1]),tuple(),int(v)))
   else:
    for i,w,c0 in terms(k[1]):out.append((i,(int(k[2]),)+w,int(v)*c0%3))
  tm[p]=merge(out);return tm[p]
 def act(r,im):
  o={}
  for k,v in r.items():
   if isinstance(k,str):o[k]=v
   else:
    t,j,h=k;o[(t,j,im[t][h])]=v
  return o
 # Determine prepend convention by replaying every seed under all four actors.
 for si,seed in enumerate(seeds):
  for l in (1,-1,2,-2):
   lhs=act(seed,imgs[l]); rhs=tagged(wm((l,),words['relators'][si],wi((l,))),a,b,c,es)
   for nk in ('N1','N2'):
    if nk in seed:rhs[nk]=seed[nk]
   if lhs!=rhs:raise RuntimeError('actor_identity')
 roots=defaultdict(int)
 for p,v in MT.items():
  for k,c0 in IE[str(p)]:roots[int(k[1])]=(roots[int(k[1])]+v*int(c0))%3
 lit=merge([(i,w,c0*v) for p,c0 in roots.items() for i,w,v in terms(p)])
 lj=[[i,list(w),v] for i,w,v in sorted(lit,key=lambda z:(z[0],z[1],z[2]))]
 g=words['g760'];sh=[tuple(es[M(E[es[ev(sub(g,x,y),(a,c))]],E[h])] for h in range(504)) for x,y in OO];ps={}
 for i,w,v in lit:ps=add(ps,ag(tagged(wm(w,words['relators'][i-1],wi(w)),a,b,c,es),sh),v)
 h1=wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0]));h2=wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3])));tar={}
 for j,v in norm(h1,a,b,c,es).items():tar[(0,j[0],j[1])]=(-v)%3
 for j,v in norm(h2,a,b,c,es).items():tar[(1,j[0],j[1])]=(tar.get((1,j[0],j[1]),0)-v)%3
 tar={k:v for k,v in tar.items() if v}
 if ps!=tar:raise RuntimeError('psl_replay')
 aq,cq=q36; bq=V(M(cq,aq))
 for w0 in words['relators']:
  for x,y in OO:
   if ev(sub(w0,x,y),(aq,cq))!=ID36:raise RuntimeError('q0_seed_identity')
 nacc=[0,0]
 for i,w,v in lit:
  rw=words['relators'][i-1]
  ex=(sum(1 if x==1 else -1 if x==-1 else 0 for x in rw),sum(1 if x==2 else -1 if x==-2 else 0 for x in rw))
  nacc[0]=(nacc[0]+v*(ex[0]//18))%3;nacc[1]=(nacc[1]+v*(ex[1]//18))%3
  cw=wm(w,words['relators'][i-1],wi(w))
  for x,y in OO:
   if ev(sub(cw,x,y),(aq,cq))!=ID36:raise RuntimeError('q0_literal_identity')
 if tuple(nacc)!=(0,0):raise RuntimeError('literal_normalized_exponent')
 def fxfull(w):
  o={};p=ID36
  for q in w:
   j=abs(q)-1
   if q>0:k=(j,p);o[k]=(o.get(k,0)+1)%3;p=M(p,(aq,cq)[j])
   else:p=M(p,V((aq,cq)[j]));k=(j,p);o[k]=(o.get(k,0)-1)%3
   if o.get(k)==0:o.pop(k,None)
  return o
 def nf(w):
  o={}
  for (j,p),v in fxfull(w).items():
   if j==0:
    o[(0,0)]=(o.get((0,0),0)+v)%3;u=M(p,aq);o[(1,u)]=(o.get((1,u),0)-v)%3;u=M(u,bq);o[(2,u)]=(o.get((2,u),0)-v)%3
   else:o[(2,p)]=(o.get((2,p),0)+v)%3
  return {k:v for k,v in o.items() if v}
 def tf(w):
  o={}
  for t,(x,y) in enumerate(OO):
   for (j,p),v in nf(sub(w,x,y)).items():o[(t,j,p)]=(o.get((t,j,p),0)+v)%3
  return {k:v for k,v in o.items() if v}
 gsh=[ev(sub(g,x,y),(aq,cq)) for x,y in OO]
 def aggq(r):
  o={}
  for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
   for (tt,j,p),v in r.items():
    if tt==t:
     k=(bl,j,M(gsh[t],p));o[k]=(o.get(k,0)+sg*v)%3
     if not o[k]:o.pop(k,None)
  return o
 h1q=wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0]));h2q=wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3])))
 tres={(0,j,p):(-v)%3 for (j,p),v in nf(h1q).items()}
 for (j,p),v in nf(h2q).items():tres[(1,j,p)]=(tres.get((1,j,p),0)-v)%3
 tres={k:v for k,v in tres.items() if v}
 for i,w,v in lit:tres=add(tres,aggq(tf(wm(w,words['relators'][i-1],wi(w)))),-v)
 # Projecting a full coordinate to the first orbit must cancel exactly.
 pr={}
 for (bl,j,p),v in tres.items():
  k=(bl,j,p[:9]);pr[k]=(pr.get(k,0)+v)%3
  if not pr[k]:pr.pop(k,None)
 if pr:raise RuntimeError('q0_projection_nonzero')
 enc=sorted((bl,j,list(p),v) for (bl,j,p),v in tres.items())
 dist={str(i):sum(1 for *_,v in enc if v==i) for i in (1,2)}
 rd=H(json.dumps(enc,separators=(',',':')).encode())
 cert_hashes={str(p.relative_to(R)):H(p.read_bytes()) for p in (W,G,T,ADD)}
 cert={'schema':'d972-r07-a0-psl504-member-payload-lift/v2','capture_sha256':H(raw),'task537_sha256':H(T.read_bytes()),'addendum_sha256':H(ADD.read_bytes()),'core':core,'literal_terms':lj,'literal_term_count':len(lj),'literal_term_digest':H(json.dumps(lj,separators=(',',':')).encode()),'literal_max_conjugator_length':max((len(w) for _,w,_ in lit),default=0),'literal_normalized_exponent_pair':list(nacc),'psl504_replay':'PASS','q0_residual':{'status':'MATERIALISED_PROBLEM','support_count':len(enc),'sha256':rd,'coefficient_distribution':dist,'projection_support_count':0,'recipe':'degree-36 replay of literal terms; T_Q0 minus A_g(z0); no Q0 enumeration'},'flags':{'A0':False,'COMMON':False,'compatible_lift':False,'FAKE':False,'IHARA':False,'verified':False}}
 cert['frozen_input_hashes']=cert_hashes
 out=R/'search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json';out.write_text(json.dumps(cert,separators=(',',':')),encoding='utf-8');print(json.dumps({'literal_terms':len(lj),'literal_term_digest':cert['literal_term_digest'],'psl504_replay':'PASS','certificate':str(out)},sort_keys=True))
if __name__=='__main__':main()
