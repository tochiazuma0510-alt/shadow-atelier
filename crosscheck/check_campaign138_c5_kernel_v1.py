#!/usr/bin/env python3
"""Independent C5 Hom and marked-scalar checker; no producer import."""

from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
import numpy as np

P=3; PAIRS=list(itertools.combinations(range(7),2)); PAIRS21=list(itertools.combinations(range(21),2))
def canon(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def sha(x): return hashlib.sha256(canon(x)).hexdigest()
def rref(a):
 w=np.asarray(a,dtype=np.int64).copy()%P; piv=[]; r=0
 for c in range(w.shape[1]):
  q=np.flatnonzero(w[r:,c])
  if not len(q): continue
  q=r+int(q[0]); w[[r,q]]=w[[q,r]]; w[r]=w[r]*pow(int(w[r,c]),-1,P)%P
  rows=np.flatnonzero(w[:,c]); rows=rows[rows!=r]
  if len(rows): w[rows]=(w[rows]-w[rows,c,None]*w[r])%P
  piv.append(c); r+=1
  if r==w.shape[0]: break
 return w,piv
def rank(a): return len(rref(a)[1])
def nullspace(a):
 red,piv=rref(a); free=[c for c in range(red.shape[1]) if c not in piv]; out=np.zeros((red.shape[1],len(free)),dtype=np.int64)
 for j,c in enumerate(free):
  out[c,j]=1
  for i,p in enumerate(piv): out[p,j]=(-red[i,c])%P
 return out
def wedge(g,pairs):
 out=np.zeros((len(pairs),len(pairs)),dtype=np.int64)
 for c,(i,j) in enumerate(pairs):
  for r,(p,q) in enumerate(pairs): out[r,c]=(g[p,i]*g[q,j]-g[q,i]*g[p,j])%P
 return out
def direct_hom(gens):
 rows=[]
 for g in gens:
  W=wedge(g,PAIRS)
  for k in range(7):
   for c in range(21):
    row=np.zeros(147,dtype=np.int64)
    for q in range(21): row[k*21+q]=(row[k*21+q]+W[q,c])%P
    for l in range(7): row[l*21+c]=(row[l*21+c]-g[k,l])%P
    rows.append(row)
 return np.asarray(rows)%P
def bracket(beta,component):
 out=np.zeros((7,210),dtype=np.int64); lo=7*component
 for q,(i,j) in enumerate(PAIRS): out[:,PAIRS21.index((lo+i,lo+j))]=beta[:,q]
 return out
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--freeze',type=Path,required=True);ap.add_argument('--producer',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 f=json.loads(a.freeze.read_text()); p=json.loads(a.producer.read_text())
 if f.get('status')!='FROZEN_BEFORE_LIFT_OUTCOME' or f['roof']['row_count']!=324: raise RuntimeError('freeze mismatch')
 if p.get('status')!='NO_MARKED_EQUIVARIANT_BETA': raise RuntimeError('producer not closed negative')
 U=[np.asarray(f['modules'][3][k],dtype=np.int64)%P for k in ('rho_x','rho_y')]; H=direct_hom(U)
 if rank(H)!=146: raise RuntimeError('independent Hom rank mismatch')
 beta=nullspace(H)[:,0].reshape(21,7).T
 if sha(beta.tolist())!=p['hom_lambda2U_to_U']['beta_sha256']: raise RuntimeError('beta digest mismatch')
 th=np.asarray(f['marking']['theta_28'],dtype=np.int64)%P; ta=np.asarray(f['marking']['tau_28'],dtype=np.int64)%P
 Bs=[bracket(beta,i) for i in range(3)]; twists=[]
 for lt,ls in itertools.product((1,2),repeat=2):
  rows=[]
  for M,Z,lam in ((th[:21,:21],th[21:28,21:28],lt),(ta[:21,:21],ta[21:28,21:28],ls)):
   W=wedge(M,PAIRS21); rows.append(np.column_stack([(b@W-lam*Z@b).reshape(-1) for b in Bs])%P)
  S=np.vstack(rows)%P; valid=[]
  for c in itertools.product(range(P),repeat=3):
   if any(c) and not np.any(S@np.asarray(c)%P): valid.append(list(c))
  twists.append({'lambda_theta':lt,'lambda_tau':ls,'rank':rank(S),'nonzero_valid':valid})
 if any(t['nonzero_valid'] for t in twists): raise RuntimeError('unexpected marked beta')
 v={'schema':'campaign138-c5-kernel-independent-check/v1','status':'CROSSCHECKED_NO_MARKED_EQUIVARIANT_BETA','freeze_sha256':sha(f),'producer_sha256':sha(p),'hom_rank':rank(H),'hom_dimension':147-rank(H),'central_twists':twists,'b3':'NOT_RUN_NO_MARKED_BETA'}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(v,sort_keys=True)+'\n');print(json.dumps({'schema':v['schema'],'status':v['status'],'output_sha256':sha(v)},sort_keys=True));return 0
if __name__=='__main__': raise SystemExit(main())
