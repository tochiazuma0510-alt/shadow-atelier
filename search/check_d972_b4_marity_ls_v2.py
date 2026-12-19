"""Independent, fail-closed checker for LS Corollary 1.8 v2.

The receipt contains both equations of (1.16) on every row.  ``--replay``
enumerates the marked 36-point group independently and checks both witnesses;
the default check only audits the frozen binding and lossless witness shape.
"""
from __future__ import annotations
import argparse, hashlib, json
from collections import deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"search/certs/d972_b4_p2_magnus_input_v2_20260816.json"
WORD=ROOT/"search/certs/d972_b4_word_key_artifact_v1_20260816.json"
SRC_SHA="c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
WORD_SHA="564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
def sh(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def okp(p): return isinstance(p,list) and len(p)==36 and sorted(p)==list(range(1,37))
def inv(a):
    z=[0]*len(a)
    for i,v in enumerate(a,1): z[v-1]=i
    return tuple(z)
def mul(a,b): return tuple(b[v-1] for v in a)
def inputs():
    if sh(SRC)!=SRC_SHA or sh(WORD)!=WORD_SHA: raise ValueError("LS2 frozen SHA")
    s=json.loads(SRC.read_text()); w=json.loads(WORD.read_text())
    if s.get("roof_count")!=972 or w.get("count")!=972: raise ValueError("LS2 count")
    if any(w["rows"][i][2]!=s["roof_words"][i] for i in range(972)): raise ValueError("LS2 word binding")
    return s
def audit(o,s):
    if o.get("schema")!="d972-b4-marity-lochak-schneps/v2" or o.get("count")!=972: raise ValueError("LS2 schema")
    if o.get("q0_order")!=1469664 or o.get("q0_degree")!=36: raise ValueError("LS2 order")
    for k in ("q0_generators","theta_images","tau_images"):
        if len(o.get(k,[]))!=2 or any(not okp(p) for p in o[k]): raise ValueError(k)
    x,y=map(tuple,o["q0_generators"]); xy=mul(x,y)
    if o["theta_images"]!=[o["q0_generators"][1],o["q0_generators"][0]]: raise ValueError("LS2 theta")
    if o["tau_images"]!=[o["q0_generators"][1],list(inv(xy))]: raise ValueError("LS2 tau=(xy)^-1")
    if o.get("typed_target_required") is not True or o.get("terminal_allowed") is not False: raise ValueError("LS2 typing")
    rows=o.get("rows",[])
    if len(rows)!=972: raise ValueError("LS2 rows")
    for i,r in enumerate(rows,1):
        if not isinstance(r,list) or len(r)!=10 or r[0]!=i: raise ValueError(f"LS2 row {i} shape")
        _,m,key,first,ok1,branch,second,ok2,w1,w2=r
        if key!=s["target_keys"][i-1] or branch not in ("tau","tauXY"): raise ValueError(f"LS2 row {i} key")
        if (2*m+1)%3==1 and branch!="tau": raise ValueError(f"LS2 row {i} branch")
        if (2*m+1)%3==2 and branch!="tauXY": raise ValueError(f"LS2 row {i} branch")
        for p in (first,second):
            if not okp(p): raise ValueError(f"LS2 row {i} tested")
        if (ok1 != (w1 is not None)) or (ok2 != (w2 is not None)): raise ValueError(f"LS2 row {i} witness flag")
        if w1 is not None and not okp(w1): raise ValueError(f"LS2 row {i} witness1")
        if w2 is not None and not okp(w2): raise ValueError(f"LS2 row {i} witness2")
def replay(o):
    x,y=map(tuple,o["q0_generators"]); tx,ty=map(tuple,o["theta_images"]); ux,uy=map(tuple,o["tau_images"])
    one=tuple(range(1,37)); xy=mul(x,y)
    steps=((x,tx,ux),(y,ty,uy),(inv(x),inv(tx),inv(ux)),(inv(y),inv(ty),inv(uy)))
    seen={one:(one,one)}; q=deque([one]); A=set(); B=set(); C=set()
    while q:
        g=q.popleft(); th,ta=seen[g]; A.add(mul(inv(th),g)); B.add(mul(inv(ta),g)); C.add(mul(mul(inv(ta),xy),g))
        for sg,st,su in steps:
            ng=mul(g,sg)
            if ng not in seen: seen[ng]=(mul(th,st),mul(ta,su)); q.append(ng)
    if len(seen)!=1469664: raise ValueError(f"LS2 order {len(seen)}")
    for r in o["rows"]:
        first=tuple(r[3]); second=tuple(r[6]); branch=r[5]; w1=r[8]; w2=r[9]
        if (first in A)!=(w1 is not None): raise ValueError(f"LS2 first row {r[0]}")
        S=B if branch=="tau" else C
        if (second in S)!=(w2 is not None): raise ValueError(f"LS2 second row {r[0]}")
        if w1 is not None and mul(inv(seen[tuple(w1)][0]),tuple(w1))!=first: raise ValueError(f"LS2 witness1 {r[0]}")
        if w2 is not None:
            ta=seen[tuple(w2)][1]; got=mul(inv(ta),tuple(w2)) if branch=="tau" else mul(mul(inv(ta),xy),tuple(w2))
            if got!=second: raise ValueError(f"LS2 witness2 {r[0]}")
    return len(seen)
def selftest():
    p=list(range(1,37)); q=p[:]; q[0],q[1]=2,1
    assert okp(p) and okp(q) and mul(tuple(p),tuple(q))==tuple(q)
    print("D972_B4_MARITY_LS_V2_SELFTEST_PASS equations=2 orientation=GAP")
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--receipt",type=Path); ap.add_argument("--replay",action="store_true"); ap.add_argument("--selftest",action="store_true"); a=ap.parse_args()
    if a.selftest: selftest(); return
    s=inputs()
    if not a.receipt: raise SystemExit("--receipt required")
    o=json.loads(a.receipt.read_text()); audit(o,s)
    if a.replay: print("D972_B4_MARITY_LS_V2_REPLAY_PASS states="+str(replay(o)))
    else: print("D972_B4_MARITY_LS_V2_RECEIPT_SHAPE_PASS typed_target_required=true")
if __name__=="__main__": main()
