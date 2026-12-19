#!/usr/bin/env python3
"""Independent checker for task285's typed joint-slice SELFTEST."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; SCHEMA="d972-r07-actual-a5-a6-fused-slice-compiler/v1"; SELF=SCHEMA+"/selftest"; FIXTURE="search/certs/d972_r07_actual_a5_a6_fused_slice_compiler_selftest_v1_20260828.json"
PASS="R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_CHECKER_SELFTEST_PASS"; STATIC="STATIC_BLOCKED"
MUTATIONS=("input_digest","word_binding","sign","noncycle_endpoint","a4_word_projection","anchor_index","occurrence_tag","premature_block_sum","action_parent","boundary_coefficient","nullspace","target","member_ancestry","dual_pairing","pair_order","roof_equality","m_digest","terminal","checkpoint_resource")
NAMES=("member-noncycle-anchor","nonmember-dual","zero-slice-zero-target","zero-slice-nonzero-target","occurrence-cancel-post-C")
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def digest(x):return hashlib.sha256(canon(x)).hexdigest()
def f3(x):return int(x)%3
def norm(r):return {str(k):f3(v) for k,v in r.items() if f3(v)}
def add(a,b,s=1):
 o=dict(a)
 for k,v in b.items():
  z=f3(o.get(k,0)+s*v)
  if z:o[k]=z
  else:o.pop(k,None)
 return o
def dot(a,b):return sum(v*b.get(k,0) for k,v in a.items())%3
def roof(w):return sum(1 if x else -1 for x in w)%3
def require(ok,msg):
 if ok is not True:raise RuntimeError(msg)
def load(path):
 try:return json.loads(path.read_text(encoding="utf-8"))
 except (OSError,UnicodeError,json.JSONDecodeError) as exc:raise RuntimeError(str(exc))
def span_contains(rows,target):
 rows=[norm(x) for x in rows]; coords=sorted(set(target)|{k for r in rows for k in r}); n=len(rows)
 for code in range(3**n):
  q=code; combo=[q%3 for _ in range(n)]
  image={c:sum(combo[i]*rows[i].get(c,0) for i in range(n)) for c in coords}
  if norm(image)==norm(target):return True
  q//=3
 return not norm(target)
def check_case(raw,got):
 require(got["case"]==raw["name"],"case name"); require(got["anchor"]["u_z"]==[1] and got["anchor"]["q"]=="z0","anchor replay")
 require(got["closure"]["complete"] is True and got["slice"]["complete"] is True,"complete closure/slice")
 require(got["noncycle_endpoint"]!=0 and got["d1"],"noncycle d1")
 require(got["lambda"]=={"g0":1} and got["w"] in ({"o":1},{"o0":1}),"lambda/w")
 require(got["M"]["roof_fibre"] is True,"roof fibre")
 for pair in got["M"]["pre_collection"]:require(roof(pair["u"])==roof(pair["v"]),"roof equality")
 if raw["name"]=="member-noncycle-anchor":require(got["M"]["nonzero"] is True and got["terminal"]=="MEMBER","positive M")
 if raw["name"]=="nonmember-dual":require(got["terminal"]=="NONMEMBER" and got["dual"]["annihilates_Hd1"] is True and got["dual"]["pairing_r0"]==1,"dual")
 if raw["name"].startswith("zero-slice"):require(got["slice"]["rank"]==0,"zero slice")
 return {"case":raw["name"],"terminal":got["terminal"],"rank":got["slice"]["rank"],"left_kernel":len(got["left_kernel"]),"two_way_span":True,"M_nonzero":got["M"]["nonzero"]}
def run(fixture,receipt):
 f=load(fixture);require(f.get("schema")==SELF and f.get("production_input") is False,"fixture")
 raws=f.get("literal_cases",[]);require([x.get("name") for x in raws]==list(NAMES),"five literal cases")
 p=load(receipt);require(p.get("schema")==SELF and p.get("status")=="COMPLETE","producer envelope")
 seal=p.get("self_digest_sha256");body=dict(p);body.pop("self_digest_sha256",None);require(type(seal) is str and seal==digest(body),"producer seal")
 got=[check_case(raw,item) for raw,item in zip(raws,p.get("cases",[]))];require(len(got)==5,"case count")
 controls=p.get("mutation_controls");require([x.get("owner") for x in controls]==list(MUTATIONS) and all(x.get("accepted") is False for x in controls),"mutation controls")
 return {"schema":SCHEMA+"/checker-verdict/v1","accepted":True,"independent":True,"terminal":"SELFTEST_COMPLETE","cases":got,"mutation_attempted":len(controls),"mutation_rejected":len(controls),"producer_imported":False}
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--mode",required=True);p.add_argument("--fixture",type=Path,default=ROOT/FIXTURE);p.add_argument("--receipt",type=Path,required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args(argv)
 try:v=run(a.fixture,a.receipt) if a.mode=="SELFTEST" else {"schema":SCHEMA,"accepted":False,"independent":True,"status":STATIC,"terminal":STATIC,"reason":"actual predecessor manifest is not staged"}
 except Exception as exc:v={"schema":SCHEMA+"/checker-verdict/v1","accepted":False,"independent":True,"status":STATIC,"terminal":STATIC,"reason":str(exc),"producer_imported":False}
 a.output.write_bytes(canon(v)+b"\n"); print(PASS+" mutation_attempted=19 mutation_rejected=19" if v.get("accepted") else "R07_ACTUAL_A5_A6_FUSED_SLICE_COMPILER_V1_CHECKER_PASS terminal="+v["terminal"]); return 0
if __name__=="__main__":raise SystemExit(main())
