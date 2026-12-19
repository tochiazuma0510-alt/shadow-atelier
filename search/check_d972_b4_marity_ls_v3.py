"""Independent checker for LS v3 with paper/prepend -> GAP reversal.

No producer helper is imported.  ``--replay`` reconstructs Q0 and both LS
equations; the default remains a bounded receipt audit.
"""
from __future__ import annotations
import argparse, hashlib, json
from collections import deque
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"search/certs/d972_b4_p2_magnus_input_v2_20260816.json"; WORD=ROOT/"search/certs/d972_b4_word_key_artifact_v1_20260816.json"
SRC_SHA="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"; WORD_SHA="564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
def sh(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def okp(p): return isinstance(p,list) and len(p)==36 and sorted(p)==list(range(1,37))
def inv(a):
 z=[0]*len(a)
 for i,v in enumerate(a,1): z[v-1]=i
 return tuple(z)
def mul(a,b): return tuple(b[v-1] for v in a) # GAP native
def paper_eval(w,x,y):
 z=tuple(range(1,37))
 for t in w:
  g=x if abs(t)==1 else y
  if t<0:g=inv(g)
  z=mul(g,z) # prepend/paper product -> reverse native order
 return z
def inputs():
 if sh(SRC)!=SRC_SHA or sh(WORD)!=WORD_SHA: raise ValueError("LS3 frozen SHA")
 s=json.loads(SRC.read_text()); w=json.loads(WORD.read_text())
 if s.get("roof_count")!=972 or w.get("count")!=972: raise ValueError("LS3 count")
 if any(w["rows"][i][2]!=s["roof_words"][i] for i in range(972)): raise ValueError("LS3 word binding")
 return s,w
def audit(o,s):
 if o.get("schema")!="d972-b4-marity-lochak-schneps/v3" or o.get("count")!=972: raise ValueError("LS3 schema")
 if o.get("q0_order")!=1469664 or o.get("q0_degree")!=36 or o.get("paper_to_gap")!="reverse": raise ValueError("LS3 order/convention")
 for k in ("q0_generators","theta_images","tau_images"):
  if len(o.get(k,[]))!=2 or any(not okp(p) for p in o[k]): raise ValueError(k)
 x,y=map(tuple,o["q0_generators"]); xy=mul(x,y)
 if o["theta_images"]!=[o["q0_generators"][1],o["q0_generators"][0]]: raise ValueError("LS3 theta")
 if o["tau_images"]!=[o["q0_generators"][1],list(mul(inv(x),inv(y)))]: raise ValueError("LS3 tau paper reversal")
 if o.get("typed_target_required") is not True or o.get("terminal_allowed") is not False: raise ValueError("LS3 typing")
 rows=o.get("rows",[])
 if len(rows)!=972: raise ValueError("LS3 rows")
 for i,r in enumerate(rows,1):
  if not isinstance(r,list) or len(r)!=10 or r[0]!=i: raise ValueError(f"LS3 row {i} shape")
  _,m,key,first,ok1,branch,second,ok2,w1,w2=r
  if key!=s["target_keys"][i-1] or branch not in ("tau","tauXY"): raise ValueError(f"LS3 row {i} key")
  if (2*m+1)%3==1 and branch!="tau": raise ValueError(f"LS3 row {i} branch")
  if (2*m+1)%3==2 and branch!="tauXY": raise ValueError(f"LS3 row {i} branch")
  if not okp(first) or not okp(second): raise ValueError(f"LS3 row {i} tested")
  if ok1!=(w1 is not None) or ok2!=(w2 is not None): raise ValueError(f"LS3 row {i} flags")
  if w1 is not None and not okp(w1): raise ValueError(f"LS3 row {i} witness1")
  if w2 is not None and not okp(w2): raise ValueError(f"LS3 row {i} witness2")
def replay(o,w):
 x,y=map(tuple,o["q0_generators"]); tx,ty=map(tuple,o["theta_images"]); ux,uy=map(tuple,o["tau_images"]); one=tuple(range(1,37)); xy=mul(x,y)
 steps=((x,tx,ux),(y,ty,uy),(inv(x),inv(tx),inv(ux)),(inv(y),inv(ty),inv(uy)))
 seen={one:(one,one)}; q=deque([one]); A=set(); B=set(); C=set()
 while q:
  g=q.popleft(); th,ta=seen[g]; A.add(mul(g,inv(th))); B.add(mul(g,inv(ta))); C.add(mul(mul(mul(g,y),x),inv(ta)))
  for sg,st,su in steps:
   ng=mul(g,sg)
   if ng not in seen: seen[ng]=(mul(th,st),mul(ta,su)); q.append(ng)
 if len(seen)!=1469664: raise ValueError(f"LS3 order {len(seen)}")
 for r,src in zip(o["rows"],w["rows"]):
  i,m,_,first,ok1,branch,second,ok2,w1,w2=r; expected=paper_eval(src[2],x,y)
  if tuple(first)!=expected or tuple(second)!=mul(powp(x,m),expected): raise ValueError(f"LS3 word/lhs row {i}")
  if (expected in A)!=(w1 is not None): raise ValueError(f"LS3 first row {i}")
  S=B if branch=="tau" else C
  if (tuple(second) in S)!=(w2 is not None): raise ValueError(f"LS3 second row {i}")
  if w1 is not None and mul(tuple(w1),inv(seen[tuple(w1)][0]))!=expected: raise ValueError(f"LS3 witness1 {i}")
  if w2 is not None:
   ta=seen[tuple(w2)][1]; got=mul(tuple(w2),inv(ta)) if branch=="tau" else mul(mul(mul(tuple(w2),y),x),inv(ta))
   if got!=tuple(second): raise ValueError(f"LS3 witness2 {i}")
 return len(seen)
def powp(a,n):
 z=tuple(range(1,37))
 for _ in range(n): z=mul(z,a)
 return z
def selftest():
 x=list(range(1,37)); y=x[:]; x[0],x[1],x[2]=2,3,1; y[0],y[1]=2,1
 X,Y=tuple(x),tuple(y)
 if mul(X,Y)==mul(Y,X): raise AssertionError("noncommutative fixture")
 if mul(inv(X),inv(Y))==mul(inv(Y),inv(X)): raise AssertionError("tau reversal fixture")
 if mul(X,Y)==mul(Y,X): raise AssertionError("lhs reversal fixture")
 print("D972_B4_MARITY_LS_V3_SELFTEST_PASS paper_to_gap=reverse noncommutative_canary=true v2_negative_fixture=true")
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--receipt",type=Path); ap.add_argument("--replay",action="store_true"); ap.add_argument("--selftest",action="store_true"); a=ap.parse_args()
 if a.selftest:selftest();return
 s,w=inputs()
 if not a.receipt:raise SystemExit("--receipt required")
 o=json.loads(a.receipt.read_text());audit(o,s)
 if a.replay:print("D972_B4_MARITY_LS_V3_REPLAY_PASS states="+str(replay(o,w)))
 else:print("D972_B4_MARITY_LS_V3_RECEIPT_SHAPE_PASS typed_target_required=true")
if __name__=="__main__":main()
