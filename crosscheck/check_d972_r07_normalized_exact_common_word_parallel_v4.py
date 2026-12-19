#!/usr/bin/env python3
"""Independent checker for the task192 frozen-dual parallel boundary."""
from __future__ import annotations
import copy, hashlib, json, subprocess, sys
from pathlib import Path
from typing import Any

ROOT=Path(__file__).resolve().parents[1]; SCHEMA="d972-r07-normalized-exact-common-word-parallel/v4"; SELF=SCHEMA+"/selftest"; PASS="R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_PASS"; TERM="R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_CHECKER_TERMINAL"
V3_CHECKER=ROOT/"crosscheck/d972_r07_normalized_exact_common_word_cached_v3.py"; V3_CHECKER_SHA="dfc8cbbd96a1da45f15e01607ed343b66a78a7201f4a80952fba33aaeb361e10"; V3_CHECKER_BYTES=154009
MUTATIONS=("omitted_shard","duplicated_shard","overlapping_interval","gap","permuted_pair_order","wrong_dual_digest","wrong_descriptor_digest","changed_coefficient","changed_translation_key","changed_contributor","wrong_mod3_merge","zero_kept_active","wrong_lex_winner","wrong_direct_scalar","wrong_pair_count","stale_epoch","worker_failure_accepted","incomplete_batch_checkpointed","single_process_true","worker_count_outside_range")
class CheckError(RuntimeError):pass
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def sha(x):return hashlib.sha256(canon(x)).hexdigest()
def add(a,b):
 z=dict(a)
 for k,v in b.items():
  n=(z.get(k,0)+v)%3
  if n:z[k]=n
  else:z.pop(k,None)
 return {k:z[k] for k in sorted(z)}
def key(x):return json.dumps(list(x),separators=(",",":"))
def serial(descriptors,dual):
 if isinstance(dual,list): dual={json.dumps(x[0],separators=(",",":")):x[1] for x in dual}
 a={};c={}
 for p in descriptors:
  k=(p["block"],p["relator_index"],p["translation_blob"]);v=(p["coefficient"]*dual.get(json.dumps(p["dual_key"],separators=(",",":")),0))%3
  if v:a[key(k)]=(a.get(key(k),0)+v)%3;c.setdefault(key(k),[]).append({"pair_index":p["pair_index"],"dual_key":p["dual_key"],"coefficient":v})
 return {"accumulator":{k:v for k,v in a.items() if v},"contributors":c,"selected_key":(lambda active:min(active,key=lambda z:(z[0],z[2],z[1])) if active else None)([json.loads(k) for k,v in a.items() if v]),"translated_row":(lambda active:min(active,key=lambda z:(z[0],z[2],z[1])) if active else [])([json.loads(k) for k,v in a.items() if v]),"scalar":(lambda active:next((v for k,v in a.items() if json.loads(k)==active),0))((lambda active:min(active,key=lambda z:(z[0],z[2],z[1])) if active else None)([json.loads(k) for k,v in a.items() if v])),"pair_count":len(descriptors)}
def shard_intervals(total,w):return [[i*total//w,(i+1)*total//w] for i in range(w)]
def fixture(path):
 p=Path(path)
 if p.is_absolute() or not (p.as_posix().startswith("search/certs/") or p.as_posix().startswith("ci/in/")):raise CheckError("fixture path")
 x=json.loads((ROOT/p).read_text(encoding="ascii"));e=x.get("expected",{})
 if x.get("schema")!=SCHEMA+"/fixture/v2" or e.get("cases")!=6 or e.get("mutations")!=20:raise CheckError("fixture contract")
def validate(r):
 if r.get("schema")!=SELF or r.get("status")!="PASS":raise CheckError("self envelope")
 b=dict(r)
 if b.pop("self_digest_sha256",None)!=sha(b):raise CheckError("self seal")
 if not r.get("parallel_boundary") or r.get("worker_counts")!=[2,3,4] or len(r.get("cases",[]))!=4 or r.get("monitor",{}).get("boundary_pairs")!=24 or r.get("monitor",{}).get("completed_shard_count")!=9:raise CheckError("boundary envelope")
 for c in r["cases"]:
  d=c.get("descriptors",[]);du=c.get("dual",[]);s=c.get("serial")
  if c.get("pair_count")!=len(d) or not isinstance(s,dict) or s!=serial(d,du):raise CheckError("serial case")
  for w in (2,3,4):
   p=c.get("parallel",{}).get(str(w))
   if p is None or p.get("accumulator")!=s.get("accumulator") or p.get("contributors")!=s.get("contributors") or p.get("selected_key")!=s.get("selected_key") or p.get("translated_row")!=s.get("selected_key") or p.get("scalar")!=s.get("scalar") or p.get("pair_count")!=len(d) or p.get("cover")!=shard_intervals(len(d),w) or len(p.get("shards",[]))!=w:raise CheckError("parallel merge")
  for shard in p["shards"]:
    if shard.get("dual_digest")!=sha(sorted(du)) or shard.get("descriptor_digest")!=sha(d):raise CheckError("shard binding")
  if c.get("name")=="active_two_shards" and not c["serial"].get("selected_key"):raise CheckError("active case")
  if c.get("name")=="active_two_shards":
   records=c["serial"].get("contributors",{}).get(json.dumps(c["serial"]["selected_key"],separators=(",",":")),[])
   if not any(x["pair_index"]<3 for x in records) or not any(x["pair_index"]>=3 for x in records):raise CheckError("cross-shard winner")
  if c.get("name")=="cancel_boundary" and "[1,1,\"a\"]" in c["serial"].get("contributors",{}) and "[1,1,\"a\"]" in c["serial"].get("accumulator",{}):raise CheckError("cross-shard cancellation")
  if c.get("name")=="no_active" and c["serial"].get("selected_key") is not None:raise CheckError("no-active case")
 if not r.get("epochs",{}).get("leak_free"):raise CheckError("epoch leak")
 if r.get("resource_terminal")!="SELFTEST_COMPLETE" or r.get("input_digest")!=sha({k:r[k] for k in ("cases","epochs","parallel_boundary","worker_counts","monitor","aggregate_rss_policy","descriptor_digest")}):raise CheckError("receipt binding")
 m=r.get("mutation_controls",{})
 if m.get("names")!=list(MUTATIONS) or m.get("attempted")!=20 or m.get("rejected")!=20:raise CheckError("mutation contract")
def mutate(r):
 attempted=0;n=0
 for x in MUTATIONS:
  attempted+=1
  m=copy.deepcopy(r);p=m["cases"][0]["parallel"]["2"]
  if x=="omitted_shard":p["cover"]=p["cover"][:-1]
  elif x=="duplicated_shard":p["cover"]+=p["cover"][:1]
  elif x=="overlapping_interval":p["cover"][0]=[0,2]
  elif x=="gap":p["cover"][0]=[1,2]
  elif x=="permuted_pair_order":m["cases"][0]["descriptors"].reverse()
  elif x=="wrong_dual_digest":p["shards"][0]["dual_digest"]="bad"
  elif x=="wrong_descriptor_digest":p["shards"][0]["descriptor_digest"]="bad"
  elif x=="changed_coefficient":m["cases"][0]["descriptors"][0]["coefficient"]=2
  elif x=="changed_translation_key":m["cases"][0]["descriptors"][0]["translation_blob"]="z"
  elif x=="changed_contributor":p["contributors"]={}
  elif x=="wrong_mod3_merge":p["scalar"]=2
  elif x=="zero_kept_active":p["selected_key"]=None
  elif x=="wrong_lex_winner":p["selected_key"]=[9,9,"z"]
  elif x=="wrong_direct_scalar":p["scalar"]=1
  elif x=="wrong_pair_count":p["pair_count"]=0
  elif x=="stale_epoch":m["epochs"]["leak_free"]=False
  elif x=="worker_failure_accepted":p["shards"][0]["worker_failed"]=True
  elif x=="incomplete_batch_checkpointed":p["cover"]=[]
  elif x=="single_process_true":m["parallel_boundary"]=False
  elif x=="worker_count_outside_range":m["worker_counts"]=[1]
  m.pop("self_digest_sha256",None);m["self_digest_sha256"]=sha(m)
  try:validate(m)
  except (CheckError,KeyError,TypeError,ValueError):n+=1
 return attempted,n
def main(argv):
 mode="PRODUCTION";fixture_path="search/certs/d972_r07_normalized_exact_common_word_parallel_selftest_v4_20260828.json";receipt="ci/out/d972_r07_normalized_exact_common_word_parallel_v4.selftest.json";output=None
 for i,a in enumerate(argv):
  if a=="--mode":mode=argv[i+1]
  elif a=="--fixture":fixture_path=argv[i+1]
  elif a=="--receipt":receipt=argv[i+1]
  elif a=="--output":output=argv[i+1]
 try:
  p=Path(receipt)
  if p.is_absolute() or not p.as_posix().startswith("ci/out/"):raise CheckError("receipt path")
  r=json.loads((ROOT/p).read_text(encoding="ascii"))
  if mode=="SELFTEST":
   fixture(fixture_path);validate(r)
   attempted,rejected=mutate(r)
   if attempted!=r.get("mutation_controls",{}).get("attempted") or rejected!=r.get("mutation_controls",{}).get("rejected"):raise CheckError("mutation replay")
   out={"schema":SCHEMA+"/checker-selftest","status":"PASS","terminal":PASS,"mutation_attempted":attempted,"mutation_rejected":rejected,"producer_digest":sha(r)}
   if output:
    op=Path(output)
    if op.is_absolute() or not op.as_posix().startswith("ci/out/") or op.exists():raise CheckError("stale output")
    (ROOT/op).parent.mkdir(parents=True,exist_ok=True);(ROOT/op).write_bytes(canon(out))
   print(PASS);print(PASS,"mutation_attempted="+str(attempted),"mutation_rejected="+str(rejected));print(TERM,"PASS");return 0
  if r.get("schema")!=SCHEMA:raise CheckError("production schema")
  b=dict(r)
  if b.pop("self_digest_sha256",None)!=sha(b):raise CheckError("production seal")
  if r.get("terminal") not in ("UNKNOWN_INPUT","UNKNOWN_RESOURCE","FAIL","PASS_REGISTERED_FAMILY"):raise CheckError("production terminal")
  if r.get("terminal")=="PASS_REGISTERED_FAMILY":
   if not V3_CHECKER.is_file() or V3_CHECKER.stat().st_size!=V3_CHECKER_BYTES or hashlib.sha256(V3_CHECKER.read_bytes()).hexdigest()!=V3_CHECKER_SHA:raise CheckError("v3 checker pin")
   subprocess.run([sys.executable,str(V3_CHECKER),str(ROOT/p)],check=True,capture_output=True,text=True)
  print(TERM,r["terminal"]);return 0
 except (OSError,UnicodeError,json.JSONDecodeError,CheckError,IndexError,ValueError) as e:print(TERM,"UNKNOWN_INPUT",str(e));return 2
if __name__=="__main__":raise SystemExit(main(sys.argv[1:]))
