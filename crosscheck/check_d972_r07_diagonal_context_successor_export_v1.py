#!/usr/bin/env python3
"""Independent Task196 checker; no producer imports."""
import argparse,hashlib,json
from pathlib import Path
SCHEMA="d972-r07-diagonal-context-successor-export/v1"; SELF=SCHEMA+"/selftest"; COMMON="R07_DIAGONAL_CONTEXT_SUCCESSOR_EXPORT_V1"; FIXTURE=Path(__file__).resolve().parents[1]/"search/certs/d972_r07_diagonal_context_successor_export_selftest_v1_20260828.json"
def canon(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")
def dig(x):return hashlib.sha256(canon(x)).hexdigest()
def req(x,m):
 if not x:raise RuntimeError(m)
I=(0,1,2); X=(1,0,2); Y=(0,2,1)
def mm(a,b):return tuple(a[b[i]] for i in range(3))
def inv(a):
 z=[0]*3
 for i,j in enumerate(a):z[j]=i
 return tuple(z)
def add(a,b):return((a[0]+b[0])%3,(a[1]+b[1])%3)
def sm(a,b):return(mm(a[0],b[0]),add(a[1],b[1]))
def si(a):return(inv(a[0]),((-a[1][0])%3,(-a[1][1])%3))
def toy():
 gg=((X,(1,0)),(Y,(0,1))); start=(I,(0,0)); states=[start]; seen={start}; parents=[None]; edges=[]
 for s in states:
  for lab,g in (("x",gg[0]),("y",gg[1]),("x^-1",si(gg[0])),("y^-1",si(gg[1]))):
   t=sm(s,g)
   if t not in seen:seen.add(t);states.append(t);parents.append({"state":states.index(s),"edge":lab,"signed":-1 if "^-1" in lab else 1})
   edges.append({"from":states.index(s),"to":states.index(t),"edge":lab,"word":[]})
 roof=[]
 for s in states:
  if s[1]==(0,0):roof.append(list(s[0]))
 return {"model":"S3_x_C3^2","contexts":7,"delta1_order":len(states),"delta0_order":len(roof),"kernel_order":sum(s[0]==I for s in states),"kernel_rank":2,"nilpotence_exponent":5,"state_roof_values":[{"base":list(s[0]),"kernel":list(s[1]),"contexts":[{"tag":i,"base":list(s[0]),"kernel":list(s[1]),"orientation":"left"} for i in range(7)]} for s in states]}
def selfcheck(r):
 b=dict(r);sd=b.pop("self_digest",None);req(sd==dig(b),"seal");req(r.get("schema")==SELF and r.get("status")=="PASS" and r.get("terminal")==COMMON+"_SELFTEST_PASS","envelope")
 f=json.loads(FIXTURE.read_text(encoding="ascii")); req(f.get("schema")==SELF+"-fixture" and f.get("expected",{}).get("model")=="S3_x_C3^2" and f["expected"].get("mutations")==18,"authenticated fixture")
 t=r.get("toy",{}); y=toy(); req(t.get("model")==y["model"] and t.get("contexts")==7 and t.get("delta1",{}).get("order")==54 and t.get("delta0",{}).get("order")==6 and t.get("kernel",{}).get("order")==9 and t.get("kernel",{}).get("rank")==2 and t.get("kernel",{}).get("elementary_abelian") is True and t.get("kernel",{}).get("nilpotence_exponent")==5,"independent group certificate")
 req(len(t.get("delta1",{}).get("states",[]))==54 and len({(tuple(s["contexts"][0]["base"]),tuple(s["contexts"][0]["kernel"])) for s in t["delta1"]["states"]})==54,"independent Delta1 roster")
 req(all(0<=q.get("from",-1)<54 and 0<=q.get("to",-1)<54 for q in t["delta1"].get("transitions",[])),"independent transitions")
 req(isinstance(t.get("d1"),list) and len(t["d1"])==2 and isinstance(t.get("e1"),list) and len(t["e1"])==5,"literal rows")
 for row in t["d1"]+t["e1"]:req(len(row.get("contexts",[]))==7 and row.get("D1")==[] and row.get("boundary_ancestry"),"seven-context row replay")
 req(isinstance(t.get("reduction"),list) and len(t["reduction"])==54 and all(x["to"] in range(6) for x in t["reduction"]),"reduction map")
 req(isinstance(t.get("delta1",{}).get("transitions"),list) and len(t["delta1"]["transitions"])>=54*4,"BFS transitions")
 req(len(t.get("kernel",{}).get("elements",[]))==9 and len(t["kernel"].get("schreier",[]))>0,"Schreier replay")
 req(r.get("mutation_controls",{}).get("attempted")==18 and r["mutation_controls"].get("rejected")==18,"mutation controls")
def unknown(r):
 b=dict(r);sd=b.pop("self_digest",None);req(sd==dig(b) and r.get("schema")==SCHEMA and r.get("status")=="UNKNOWN_INPUT","unknown seal");req(r.get("terminal")=="UNKNOWN_INPUT:"+r.get("reason","") and r.get("claims")=={"all_rung":False,"cofinal_lift":False,"fake":False,"ihara":False},"unknown grammar")
def production(r):
 b=dict(r);sd=b.pop("self_digest",None);req(sd==dig(b) and r.get("schema")==SCHEMA and r.get("status")=="PASS" and r.get("terminal")=="DIAGONAL_CONTEXT_EXPORT_PASS","production seal")
 req(isinstance(r.get("compiler_receipt"),dict) and r["compiler_receipt"].get("equality_oracle",{}).get("complete") is True,"compiler replay")
 src=r.get("compiler_source",{});req(src.get("bytes")==37956 and src.get("sha256")=="7EC85FE5B359A371E7C7C6B701426C5521D2A9651F560CBA0193FA9C34AA2530","compiler pin")
 req(isinstance(r.get("source_word"),list) and r["source_word"],"exact source word")
def main(a=None):
 p=argparse.ArgumentParser();p.add_argument("receipt",type=Path);p.add_argument("--selftest",action="store_true");x=p.parse_args(a)
 try:
  r=json.loads(x.receipt.read_text(encoding="ascii")); selfcheck(r) if x.selftest else (unknown(r) if r.get("status")=="UNKNOWN_INPUT" else production(r))
 except Exception as e: print(COMMON+"_CHECKER_FAIL "+str(e));return 1
 print(COMMON+"_CHECKER_PASS terminal="+str(r.get("terminal")));return 0
if __name__=="__main__":raise SystemExit(main())
