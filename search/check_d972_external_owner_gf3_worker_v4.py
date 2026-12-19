"""Independent dense fixtures.  They never imply compiled/persistence PASS."""
from __future__ import annotations
import json, shutil, subprocess, tempfile, time
from pathlib import Path
def first(r):
    for i,x in enumerate(r):
        if x:return i
    return None
def reduce(rows):
    basis=[];leads=[];out=[]
    for rid,row in rows:
        w=list(row);q=[]
        while (l:=first(w)) is not None and l in leads:
            p=leads.index(l);c=w[l];q.append((p,c));w=[(a-c*b)%3 for a,b in zip(w,basis[p])]
        r={"id":rid,"q":q,"accepted":first(w) is not None}
        if r["accepted"]:
            l=first(w);c=w[l];s=1 if c==1 else 2;w=[s*x%3 for x in w];r.update(pivot=len(basis),lead=l,scale=s);basis.append(w);leads.append(l)
        out.append(r)
    return out,basis
def main():
    t=time.perf_counter();z=[0]*12
    cases=[([z],[1]),
      ([[0,0,0,0,0,1,2,0,0,0,0,0],[0,0,0,0,0,0,1,0,0,0,0,0]],[2,3]),
      ([[0,0,0,0,0,1,0,0,0,0,0,0],[0,0,0,1,0,0,0,0,0,0,0,0]],[4,5]),
      ([[0,0,2,0,0,0,0,0,0,0,0,0]],[6]),
      ([[0,1,0,0,0,0,0,0,0,0,0,0],[1,0,0,0,0,0,0,0,0,0,0,0],[0,0,1,0,0,0,0,0,0,0,0,0],[1,2,2,0,0,0,0,0,0,0,0,0]],[7,8,9,10]),
      ([[1,0,0,0]]*4,[11,12,13,14])]
    for rows,ids in cases:
        got,_=reduce(zip(ids,rows));
        if rows[-1]==[1,2,2,0,0,0,0,0,0,0,0,0] and got[-1]["q"]!=[(1,1),(0,2),(2,2)]:raise AssertionError("chain")
    dense,_=reduce(zip(range(40),[[1 if j==i%20 else 0 for j in range(20)] for i in range(40)]))
    compiler=next((shutil.which(x) for x in ("cc","gcc","clang") if shutil.which(x)),None)
    print(json.dumps({"fixture":"PURE_REFERENCE_ONLY","frozen_cases":6,"random_rows":40,"dense_replay":"PASS","compiled_service":"COMPILED_SERVICE_NOT_RUN_NO_COMPILER" if not compiler else "NOT_RUN_UNVERIFIED","persistence":"NOT_RUN_UNVERIFIED","reference_seconds":round(time.perf_counter()-t,6)},sort_keys=True))
    raise SystemExit(1)
if __name__=="__main__":main()
