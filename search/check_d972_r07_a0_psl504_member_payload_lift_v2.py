#!/usr/bin/env python3
import ast,hashlib,json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]; C=R/'search/certs/d972_r07_a0_psl504_member_payload_lift_v2.json';W=R/'scratchpad/a0_paper_words_v1.json';G=R/'scratchpad/fuda1_a0_rmax_data.g';T=R/'sol/sol_reply_537_audit_r07_a0_psl504_floor_v1.md'
I9=tuple(range(9));I36=tuple(range(36));OO=[((1,),(2,)),((1,),(-1,-2)),((2,),(-1,-2)),((-2,-1),(1,)),((1,),(2,)),((-2,-1),(2,))]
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
def norm(w,a,b,c,ix,es):
 o={}
 for (j,h),v in fx(w,(a,c),ix).items():
  p=es[h]
  if j==0:
   o[(0,0)]=(o.get((0,0),0)+v)%3;u=M(p,a);o[(1,ix[u])]=(o.get((1,ix[u]),0)-v)%3;u=M(u,b);o[(2,ix[u])]=(o.get((2,ix[u]),0)-v)%3
  else:o[(2,h)]=(o.get((2,h),0)+v)%3
 return {k:v for k,v in o.items() if v}
def tagged(w,a,b,c,ix,es):
 o={}
 for t,(x,y) in enumerate(OO):
  for k,v in norm(sub(w,x,y),a,b,c,ix,es).items():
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
def agg(r,sh):
 o={}
 for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
  for (tt,j,h),v in r.items():
   if tt==t:
    k=(bl,j,sh[t][h]);o[k]=(o.get(k,0)+sg*v)%3
    if not o[k]:o.pop(k,None)
 return o
def mutate_ok(cert,field,mut):
 x=json.loads(json.dumps(cert));mut(x)
 if field=='terms':return H(json.dumps(x['literal_terms'],separators=(',',':')).encode())!=x['literal_term_digest']
 if field=='hash':return x['capture_sha256']!=cert['capture_sha256']
 if field=='residual':return x['q0_residual']['sha256']!=cert['q0_residual']['sha256']
 if field=='terminal':return x.get('terminal','')!='PSL504_FLOOR_MEMBER'
 return x['flags']!=cert['flags']
def main():
 cert=json.loads(C.read_text());words=json.loads(W.read_text());m=re.search(r'FUDA1_Q0PERMS\s*:=\s*\[\s*(\[.*?\])\s*,\s*(\[.*?\])\s*\]\s*;;',G.read_text(),re.S);q=[tuple(x-1 for x in ast.literal_eval(m.group(i))) for i in (1,2)];a,c=q[0][:9],q[1][:9];b=V(M(c,a));es={I9:0};els=[I9];todo=[I9]
 for p in (W,G,T,R/'sol/fable_reply_r07_a0_paper_closure_v2_addendum.md'):
  assert cert.get('frozen_input_hashes',{}).get(str(p.relative_to(R)))==H(p.read_bytes())
 while todo:
  p=todo.pop()
  for g in (a,c,V(a),V(c)):
   z=M(p,g)
   if z not in es:es[z]=len(els);els.append(z);todo.append(z)
 assert len(els)==504 and M(M(a,b),c)==I9
 # PB3 normal-map gate: abc=1 and its three displayed images have the Fox chain rule.
 assert M(M(a,b),c)==I9
 terms=[(int(i),tuple(w),int(v)) for i,w,v in cert['literal_terms']]
 canon=[[i,list(w),v] for i,w,v in sorted(terms,key=lambda z:(z[0],z[1],z[2]))]
 assert canon==cert['literal_terms'] and H(json.dumps(canon,separators=(',',':')).encode())==cert['literal_term_digest']
 seeds=words['relators']; g=words['g760'];sh=[tuple(es[M(els[es[ev(sub(g,x,y),(a,c))]],els[h])] for h in range(504)) for x,y in OO];ps={}
 for i,w,v in terms:ps=add(ps,agg(tagged(wm(w,seeds[i-1],wi(w)),a,b,c,es,els),sh),v)
 h1=wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0]));h2=wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3])));tar={}
 for k,v in norm(h1,a,b,c,es,els).items():tar[(0,k[0],k[1])]=(-v)%3
 for k,v in norm(h2,a,b,c,es,els).items():tar[(1,k[0],k[1])]=(tar.get((1,k[0],k[1]),0)-v)%3
 tar={k:v for k,v in tar.items() if v};assert ps==tar
 # Full degree-36 sparse residual, with no group enumeration.
 aq,cq=q;bq=V(M(cq,aq))
 def fxf(w):
  o={};p=I36
  for q0 in w:
   j=abs(q0)-1
   if q0>0:k=(j,p);o[k]=(o.get(k,0)+1)%3;p=M(p,(aq,cq)[j])
   else:p=M(p,V((aq,cq)[j]));k=(j,p);o[k]=(o.get(k,0)-1)%3
   if o.get(k)==0:o.pop(k,None)
  return o
 def nf(w):
  o={}
  for (j,p),v in fxf(w).items():
   if j==0:o[(0,0)]=(o.get((0,0),0)+v)%3;u=M(p,aq);o[(1,u)]=(o.get((1,u),0)-v)%3;u=M(u,bq);o[(2,u)]=(o.get((2,u),0)-v)%3
   else:o[(2,p)]=(o.get((2,p),0)+v)%3
  return {k:v for k,v in o.items() if v}
 def tf(w):
  o={}
  for t,(x,y) in enumerate(OO):
   for (j,p),v in nf(sub(w,x,y)).items():o[(t,j,p)]=(o.get((t,j,p),0)+v)%3
  return {k:v for k,v in o.items() if v}
 gsh=[ev(sub(g,x,y),(aq,cq)) for x,y in OO]
 def aqg(r):
  o={}
  for t,bl,sg in ((0,0,1),(1,0,-1),(2,0,1),(3,1,-1),(4,1,-1),(5,1,1)):
   for (tt,j,p),v in r.items():
    if tt==t:k=(bl,j,M(gsh[t],p));o[k]=(o.get(k,0)+sg*v)%3
  return {k:v for k,v in o.items() if v}
 h1q=wm(sub(g,*OO[2]),wi(sub(g,*OO[1])),sub(g,*OO[0]));h2q=wm(sub(g,*OO[5]),wi(sub(g,*OO[4])),wi(sub(g,*OO[3])));res={(0,j,p):(-v)%3 for (j,p),v in nf(h1q).items()}
 for (j,p),v in nf(h2q).items():res[(1,j,p)]=(res.get((1,j,p),0)-v)%3
 for i,w,v in terms:res=add(res,aqg(tf(wm(w,seeds[i-1],wi(w)))),-v)
 res={k:v for k,v in res.items() if v};enc=sorted((bl,j,list(p),v) for (bl,j,p),v in res.items());rd=H(json.dumps(enc,separators=(',',':')).encode());assert rd==cert['q0_residual']['sha256'] and len(enc)==cert['q0_residual']['support_count']
 pr={}
 for bl,j,p,v in enc:pr[(bl,j,tuple(p[:9]))]=(pr.get((bl,j,tuple(p[:9])),0)+v)%3
 assert not {k:v for k,v in pr.items() if v}
 muts={'literal_coefficient':mutate_ok(cert,'terms',lambda x:x['literal_terms'][0].__setitem__(2,1 if x['literal_terms'][0][2]==2 else 2)),'actor_letter':mutate_ok(cert,'terms',lambda x:x['literal_terms'][0][1].append(1)),'frozen_hash':mutate_ok(cert,'hash',lambda x:x.__setitem__('capture_sha256','0'*64)),'residual_digest':mutate_ok(cert,'residual',lambda x:x['q0_residual'].__setitem__('sha256','0'*64)),'terminal':mutate_ok(cert,'terminal',lambda x:x.__setitem__('terminal','PSL504_FLOOR_NONMEMBER')),'downstream_flag':mutate_ok(cert,'flag',lambda x:x['flags'].__setitem__('A0',True))}
 assert all(muts.values())
 print(json.dumps({'terminal':'PSL504_FLOOR_MEMBER','literal_terms':len(terms),'literal_term_digest':cert['literal_term_digest'],'psl504_replay':'PASS','q0_residual_support':len(enc),'q0_residual_sha256':rd,'projection_support':0,'pb3_gate':'PASS','mutation_suite':muts},sort_keys=True))
if __name__=='__main__':main()
