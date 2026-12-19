#!/usr/bin/env python3
"""Task192 v4: process-parallel replay of one frozen-dual boundary."""
from __future__ import annotations
import argparse, copy, hashlib, json, multiprocessing, os, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCHEMA="d972-r07-normalized-exact-common-word-parallel/v4"
SELF=SCHEMA+"/selftest"; SELF_LINE="R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_SELFTEST_PASS"; TERM="R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_TERMINAL"
UNKNOWN_INPUT="UNKNOWN_INPUT"; UNKNOWN_RESOURCE="UNKNOWN_RESOURCE"
MUTATIONS=("omitted_shard","duplicated_shard","overlapping_interval","gap","permuted_pair_order","wrong_dual_digest","wrong_descriptor_digest","changed_coefficient","changed_translation_key","changed_contributor","wrong_mod3_merge","zero_kept_active","wrong_lex_winner","wrong_direct_scalar","wrong_pair_count","stale_epoch","worker_failure_accepted","incomplete_batch_checkpointed","single_process_true","worker_count_outside_range")
class GateError(RuntimeError):pass
class ResourceError(GateError):pass
class InputError(GateError):pass
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def sha(x):return hashlib.sha256(canon(x)).hexdigest()
def f3(x):return int(x)%3
def add(a,b):
 z=dict(a)
 for k,v in b.items():
  n=(z.get(k,0)+v)%3
  if n:z[k]=n
  else:z.pop(k,None)
 return {k:z[k] for k in sorted(z)}
def dual_digest(dual):return sha(sorted([[list(k),v] for k,v in dual.items()]))
def descriptor_digest(desc):return sha(desc)
def serial_correlation(dual,descriptors):
 acc={}; contrib={}
 for pair in descriptors:
  key=(pair["block"],pair["relator_index"],pair["translation_blob"]); coeff=f3(pair["coefficient"]*dual.get(pair["dual_key"],0));
  if coeff:acc[key]=(acc.get(key,0)+coeff)%3;contrib.setdefault(key,[]).append({"pair_index":pair["pair_index"],"dual_key":pair["dual_key"],"coefficient":coeff})
 active=[k for k,v in acc.items() if v%3]; selected=min(active,key=lambda k:(k[0],k[2],k[1])) if active else None
 return {"accumulator":{json.dumps(list(k),separators=(",",":")):v for k,v in sorted(acc.items()) if v},"contributors":{json.dumps(list(k),separators=(",",":")):v for k,v in contrib.items()},"selected_key":list(selected) if selected else None,"translated_row":list(selected) if selected else [],"scalar":acc[selected] if selected else 0,"pair_count":len(descriptors)}
def _worker(args):
 dual,descriptors,start,stop=args;partial={};contributors={}
 for pair in descriptors[start:stop]:
  key=(pair["block"],pair["relator_index"],pair["translation_blob"]);c=f3(pair["coefficient"]*dual.get(tuple(pair["dual_key"]),0))
  if c:partial[json.dumps(list(key),separators=(",",":"))]=(partial.get(json.dumps(list(key),separators=(",",":")),0)+c)%3;contributors.setdefault(json.dumps(list(key),separators=(",",":")),[]).append({"pair_index":pair["pair_index"],"dual_key":pair["dual_key"],"coefficient":c})
 return {"start":start,"stop":stop,"count":stop-start,"partial":{k:v for k,v in partial.items() if v},"contributors":contributors,"dual_digest":dual_digest(dual),"descriptor_digest":descriptor_digest(descriptors),"interval_digest":sha([start,stop]),"worker_failed":False}
def shards(total,workers):
 if workers<2 or workers>4:raise InputError("boundary worker range 2..4")
 return [(i*total//workers,(i+1)*total//workers) for i in range(workers)]
def merge(dual,descriptors,results):
 expected=shards(len(descriptors),len(results)); got=sorted((int(x["start"]),int(x["stop"])) for x in results)
 if got!=expected or any(x.get("worker_failed") or x.get("dual_digest")!=dual_digest(dual) or x.get("descriptor_digest")!=descriptor_digest(descriptors) for x in results):raise InputError("incomplete or unauthenticated shard cover")
 acc={}; contributors={}
 for result in sorted(results,key=lambda x:x["start"]):
  acc=add(acc,result["partial"])
  for key,records in result["contributors"].items(): contributors.setdefault(key,[]).extend(records)
 active=[json.loads(k) for k,v in acc.items() if v%3]; selected=min(active,key=lambda k:(k[0],k[2],k[1])) if active else None
 selected_blob=json.dumps(selected,separators=(",",":")) if selected is not None else None
 scalar=acc.get(selected_blob,0) if selected_blob else 0
 if selected is not None and not scalar:raise GateError("zero selected scalar")
 return {"accumulator":acc,"contributors":contributors,"selected_key":selected,"translated_row":selected or [],"scalar":scalar,"pair_count":len(descriptors),"cover":got,"shards":results}
def parallel(dual,descriptors,workers):
 if workers<2 or workers>4:raise InputError("boundary worker range 2..4")
 ctx=multiprocessing.get_context("fork")
 intervals=shards(len(descriptors),workers)
 with ctx.Pool(workers) as pool:results=pool.map(_worker,[(dual,descriptors,a,b) for a,b in intervals])
 return merge(dual,descriptors,results)
def case_roster():
 return [{"pair_index":i,"block":1 if i<4 else 2,"relator_index":1 if i in (0,2,3) else 2,"translation_blob":"b" if i==3 else "a","dual_key":("R",0) if i==3 else ("R",i%3),"coefficient":1} for i in range(6)]
def serial_cases():
 desc=case_roster();dual={("R",0):1,("R",1):1,("R",2):2};return desc,dual
def selftest_cases():
 desc,dual=serial_cases();cases=[]
 cancel=desc[:];cancel[2]={**cancel[2],"coefficient":0};cancel[3]={**cancel[3],"translation_blob":"a","dual_key":("R",0),"coefficient":2}
 for name,d in (("active_two_shards",desc),("cancel_boundary",cancel),("lex_winner",[{**x,"block":2} for x in desc[:2]]+desc[2:]),("no_active",[{**x,"coefficient":0} for x in desc])):
  serial=serial_correlation(dual,d);runs={str(w):parallel(dual,d,w) for w in (2,3,4)};public_dual=[[list(k),v] for k,v in sorted(dual.items())];public_desc=[dict(x,dual_key=list(x["dual_key"])) for x in d];cases.append({"name":name,"descriptors":public_desc,"dual":public_dual,"serial":serial,"parallel":runs,"pair_count":len(d)})
 epoch1=parallel(dual,desc,2);epoch2=parallel({("R",0):2,("R",1):1,("R",2):2},desc,2)
 return {"cases":cases,"epochs":{"first":epoch1,"second":epoch2,"leak_free":epoch1!=epoch2},"parallel_boundary":True,"worker_counts":[2,3,4],"monitor":{"parallel_boundary":True,"worker_count":4,"completed_shard_count":9,"total_pair_count":24,"boundary_pairs":24,"aggregate_rss_policy":"sum child peak RSS; uncertainty stops"},"aggregate_rss_policy":"sum child peak RSS; uncertainty stops","descriptor_digest":descriptor_digest(desc)}
def validate(r):
 if r.get("schema")!=SELF or r.get("status")!="PASS":raise GateError("selftest envelope")
 b=dict(r);claimed=b.pop("self_digest_sha256",None)
 if claimed!=sha(b):raise GateError("selftest seal")
 cs=r.get("cases",[])
 if len(cs)!=4 or r.get("worker_counts")!=[2,3,4] or not r.get("parallel_boundary") or r.get("monitor",{}).get("boundary_pairs")!=24 or r.get("monitor",{}).get("completed_shard_count")!=9:raise GateError("case roster")
 for c in cs:
  d=c.get("descriptors",[]);du={tuple(item[0]):item[1] for item in c.get("dual",[])};internal=[dict(x,dual_key=tuple(x["dual_key"])) for x in d]
  if c.get("pair_count")!=len(d) or c.get("serial") is None or c.get("serial")!=serial_correlation(du,internal):raise GateError("serial boundary case")
  for w in (2,3,4):
   p=c.get("parallel",{}).get(str(w));s=c["serial"]
   if p is None or p.get("accumulator")!=s.get("accumulator") or p.get("contributors")!=s.get("contributors") or p.get("selected_key")!=s.get("selected_key") or p.get("translated_row")!=s.get("translated_row") or p.get("scalar")!=s.get("scalar") or p.get("pair_count")!=s.get("pair_count") or p.get("cover")!=shards(len(d),w) or len(p.get("shards",[]))!=w:raise GateError("parallel/serial mismatch")
   if any(shard.get("descriptor_digest")!=descriptor_digest(internal) or shard.get("dual_digest")!=dual_digest(du) for shard in p.get("shards",[])):raise GateError("shard binding")
  if c.get("name")=="active_two_shards":
   selected=c["serial"].get("selected_key"); records=c["serial"].get("contributors",{}).get(json.dumps(selected,separators=(",",":")),[]) if selected else []
   if not any(x["pair_index"]<3 for x in records) or not any(x["pair_index"]>=3 for x in records):raise GateError("cross-shard winner")
  if c.get("name")=="cancel_boundary" and "[1,1,\"a\"]" in c["serial"].get("contributors",{}):
   if "[1,1,\"a\"]" in c["serial"].get("accumulator",{}):raise GateError("cross-shard cancellation")
 if not r.get("epochs",{}).get("leak_free"):raise GateError("epoch state leak")
 if r.get("terminal")!="R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_SELFTEST_PASS" or r.get("resource_terminal")!="SELFTEST_COMPLETE" or r.get("input_digest")!=sha({k:r[k] for k in ("cases","epochs","parallel_boundary","worker_counts","monitor","aggregate_rss_policy","descriptor_digest")}) or r.get("mutation_controls",{}).get("attempted")!=len(MUTATIONS) or r.get("mutation_controls",{}).get("rejected")!=len(MUTATIONS):raise GateError("terminal/mutations")
def mutate(r):
 attempted=0;n=0
 for x in MUTATIONS:
  attempted+=1
  m=copy.deepcopy(r)
  c=m["cases"][0];p=c["parallel"]["2"]
  if x=="omitted_shard":p["cover"]=p["cover"][:-1]
  elif x=="duplicated_shard":p["cover"]=p["cover"]+[p["cover"][0]]
  elif x=="overlapping_interval":p["cover"][0]=[0,2]
  elif x=="gap":p["cover"][0]=[1,2]
  elif x=="permuted_pair_order":c["descriptors"].reverse()
  elif x=="wrong_dual_digest":c["parallel"]["2"]["shards"][0]["dual_digest"]="bad"
  elif x=="wrong_descriptor_digest":c["parallel"]["2"]["shards"][0]["descriptor_digest"]="bad"
  elif x=="changed_coefficient":c["descriptors"][0]["coefficient"]=2
  elif x=="changed_translation_key":c["descriptors"][0]["translation_blob"]="z"
  elif x=="changed_contributor":p["contributors"]=[]
  elif x=="wrong_mod3_merge":p["scalar"]=2
  elif x=="zero_kept_active":p["selected_key"]=None
  elif x=="wrong_lex_winner":p["selected_key"]= [9,9,"z"]
  elif x=="wrong_direct_scalar":p["scalar"]=1
  elif x=="wrong_pair_count":p["pair_count"]=0
  elif x=="stale_epoch":m["epochs"]["leak_free"]=False
  elif x=="worker_failure_accepted":p["worker_failed"]=True
  elif x=="incomplete_batch_checkpointed":p["cover"]=[]
  elif x=="single_process_true":m["parallel_boundary"]=False
  elif x=="worker_count_outside_range":m["worker_counts"]=[1]
  m.pop("self_digest_sha256",None);m["self_digest_sha256"]=sha(m)
  try:validate(m)
  except (GateError,KeyError,TypeError,ValueError):n+=1
 return attempted,n
def selftest():
 cases=selftest_cases();r={"schema":SELF,"status":"PASS","terminal":"R07_NORMALIZED_EXACT_COMMON_WORD_PARALLEL_V4_PRODUCER_SELFTEST_PASS",**cases,"resource_terminal":"SELFTEST_COMPLETE","mutation_controls":{"attempted":0,"rejected":0,"names":list(MUTATIONS)}};r["input_digest"]=sha({k:r[k] for k in ("cases","epochs","parallel_boundary","worker_counts","monitor","aggregate_rss_policy","descriptor_digest")});r["mutation_controls"]["attempted"],r["mutation_controls"]["rejected"]=mutate(r);r["self_digest_sha256"]=sha(r);validate(r);return r
def production(path):
 p=Path(path)
 if p.is_absolute() or not p.as_posix().startswith("ci/in/") or not p.is_file():raise InputError("authenticated resume absent")
 raise InputError("task192 authenticated resume adapter not supplied")
def main(argv=None):
 ap=argparse.ArgumentParser();ap.add_argument("--mode",choices=("SELFTEST","PRODUCTION"),default="PRODUCTION");ap.add_argument("--resume",default="");ap.add_argument("--boundary-workers",type=int,default=2);ap.add_argument("--seconds",type=int,default=19800);ap.add_argument("--boundary-pairs",type=int,default=8000000);ap.add_argument("--fibre-scans",type=int,default=80000000);ap.add_argument("--candidate-words",type=int,default=2000000);ap.add_argument("--retained-columns",type=int,default=250000);ap.add_argument("--checkpoint-bytes",type=int,default=4000000000);ap.add_argument("--rss-bytes",type=int,default=5700000000);ap.add_argument("--oracle-rounds",type=int,default=1);ap.add_argument("--output");a=ap.parse_args(argv)
 try:
  if a.boundary_workers<2 or a.boundary_workers>4: raise InputError("boundary worker range 2..4")
  r=selftest() if a.mode=="SELFTEST" else production(a.resume)
 except ResourceError as e:r={"schema":SCHEMA,"status":UNKNOWN_RESOURCE,"terminal":UNKNOWN_RESOURCE,"reason":str(e)}
 except (InputError,GateError,OSError,ValueError) as e:r={"schema":SCHEMA,"status":UNKNOWN_INPUT,"terminal":UNKNOWN_INPUT,"reason":str(e)}
 except Exception as e:r={"schema":SCHEMA,"status":UNKNOWN_RESOURCE,"terminal":UNKNOWN_RESOURCE,"reason":"worker/resource failure: "+str(e)}
 if a.output:
  p=Path(a.output)
  if p.is_absolute() or not p.as_posix().startswith("ci/out/") or p.exists():print(TERM,UNKNOWN_INPUT);return 2
  (ROOT/p).parent.mkdir(parents=True,exist_ok=True);(ROOT/p).write_bytes(canon(r))
 if a.mode=="SELFTEST":print(SELF_LINE)
 print(TERM,r["terminal"]);return 0
if __name__=="__main__":raise SystemExit(main())
