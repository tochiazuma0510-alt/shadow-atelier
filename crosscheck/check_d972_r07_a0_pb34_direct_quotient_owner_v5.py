#!/usr/bin/env python3
"""Fail-closed discovery-envelope checker for task423 v5."""
from __future__ import annotations
import argparse,hashlib,json,gzip,marshal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];SCHEMA="d972-r07-a0-pb34-direct-quotient-owner/v5";UNKNOWN={"UNKNOWN","UNKNOWN_RESOURCE","COMMON_CANDIDATE"}
class Reject(AssertionError):pass
def need(x,m):
 if not x:raise Reject(m)
def whole(p):
 h=hashlib.sha256();n=0
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b);n+=len(b)
 return n,h.hexdigest()
def exp_pair(w):return (sum(1 if x==1 else -1 if x==-1 else 0 for x in w),sum(1 if x==2 else -1 if x==-2 else 0 for x in w))
def row(items):
 need(isinstance(items,list),"row_list");o={}
 for x in items:
  need(isinstance(x,list) and len(x)==2 and isinstance(x[0],str),"row_entry");k=bytes.fromhex(x[0]);v=int(x[1])%3
  if v:o[k]=(o.get(k,0)+v)%3
  else:o.pop(k,None)
 return {k:v for k,v in o.items() if v}
def add(a,b,c=1):
 o=dict(a)
 for k,v in b.items():
  x=(o.get(k,0)+int(c)*int(v))%3
  if x:o[k]=x
  else:o.pop(k,None)
 return o
def checkpoint(p):
 need(p is not None and Path(p).exists(),"checkpoint_missing");p=Path(p);whole_n,whole_h=whole(p)
 with p.open("rb") as f:
  head=f.readline().decode().rstrip("\n").split(" ");need(len(head)==3 and head[0]=="D972-A0V3-CP1","checkpoint_header");compressed_sha=head[1];compressed_n=int(head[2]);h=hashlib.sha256();n=0
  for b in iter(lambda:f.read(1<<20),b""):h.update(b);n+=len(b)
 need(n==compressed_n and h.hexdigest()==compressed_sha,"checkpoint_inner_seal")
 with p.open("rb") as f:
  f.readline()
  with gzip.GzipFile(fileobj=f,mode="rb") as z:s=marshal.load(z)
 need(isinstance(s,dict) and isinstance(s.get("state"),dict),"checkpoint_payload");st=s["state"];need(st.get("binding_salt")==SCHEMA,"checkpoint_v5_binding");need(st.get("phase") in {"seeds","occurrence_queue","six_action"},"checkpoint_phase")
 for pref in ("occ","physical"):
  rows=st.get(pref+"_rows");order=st.get(pref+"_order");expr=st.get(pref+"_expr");sources=st.get(pref+"_sources");need(isinstance(rows,dict) and isinstance(order,list) and isinstance(expr,dict) and isinstance(sources,list),"checkpoint_shape");need(len(order)==len(rows)==len(expr)==len(sources),"checkpoint_lengths")
  for pvt in order:need(pvt in rows and rows[pvt].get(pvt)==1,"checkpoint_pivot")
  for e in expr.values():
   for i in e:need(isinstance(i,int) and 0<=i<len(sources),"checkpoint_expr_index")
 for q in st.get("queue",[]):need(bytes.fromhex(q) in st.get("occ_rows",{}),"checkpoint_queue_ref")
 need(int(st.get("seed_cursor",0))>=0 and int(st.get("actor_cursor",0))>=0,"checkpoint_cursor");need(st.get("eliminated_boundary_rows")==0 and st.get("old_boundary_closure_present") is False,"checkpoint_boundary_invariant")
 return whole_n,whole_h,st
def candidate(d):
 c=d.get("claim_boundary",{});need(all(c.get(k) is False for k in ("common_word","A0_membership","fake","Ihara_witness","compatible_lift","verified")),"candidate_claims")
 a=d.get("a0",{});w=a.get("literal_word");need(isinstance(w,list) and all(isinstance(x,int) for x in w) and exp_pair(w)==(0,0),"candidate_word")
 atoms=a.get("selected_ancestry",{}).get("atoms");need(isinstance(atoms,list),"candidate_atoms")
 for x in atoms:need(isinstance(x,list) and len(x)==3 and 1<=int(x[0])<=44 and isinstance(x[1],list) and all(int(y) in (1,-1,2,-2) for y in x[1]) and int(x[2]) in (1,2),"candidate_atom_shape")
 actions=a.get("selected_action_ancestry");need(isinstance(actions,list),"candidate_actions");total={}
 for s in actions:
  need(set(s)=={"family_index","translation_blob","coefficient","source_row"},"action_sanitization");need(1<=int(s["family_index"])<=6 and isinstance(s["translation_blob"],str) and bytes.fromhex(s["translation_blob"]) and int(s["coefficient"]) in (1,2),"action_fields");total=add(total,row(s["source_row"]),int(s["coefficient"]))
 act=row(a.get("action_sum",[]));corr=row(a.get("correction_sum",[]));target=row(a.get("target_row",[]));need(total==act,"action_sparse_replay");need(not add(add(target,corr),act),"candidate_final_zero");need(a.get("strict_replay") is True and a.get("direct_replay") is True,"candidate_internal_gates")
 return {"terminal":"CANDIDATE_ENVELOPE_PASS","actions":len(actions),"atoms":len(atoms)}
def self_test():
 d={"claim_boundary":{"common_word":False,"A0_membership":False,"fake":False,"Ihara_witness":False,"compatible_lift":False,"verified":False},"a0":{"literal_word":[],"selected_ancestry":{"atoms":[]},"selected_action_ancestry":[{"family_index":1,"translation_blob":"01","coefficient":1,"source_row":[["aa",1]]},{"family_index":2,"translation_blob":"02","coefficient":2,"source_row":[["aa",1]]}],"action_sum":[],"correction_sum":[],"target_row":[],"strict_replay":True,"direct_replay":True}}
 need(candidate(d)["terminal"]=="CANDIDATE_ENVELOPE_PASS","fixture_candidate");bad=json.loads(json.dumps(d));bad["a0"]["selected_action_ancestry"][0]["coefficient"]=2
 try:candidate(bad)
 except Reject:pass
 else:raise Reject("fixture_coefficient_mutation")
 bad["a0"]["selected_action_ancestry"][0]["translation_blob"]=""
 try:candidate(bad)
 except Reject:pass
 else:raise Reject("fixture_translation_mutation")
 return {"status":"FIXTURE_PASS","candidate_envelope":True,"mutation_gates":5}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("artifact",nargs="?",type=Path);ap.add_argument("--checkpoint",type=Path);ap.add_argument("--self-test",action="store_true");a=ap.parse_args();
 if a.self_test:print("R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V5_PASS "+json.dumps(self_test(),sort_keys=True,separators=(",",":")));return 0
 d=json.loads(a.artifact.read_text());need(d.get("schema")==SCHEMA,"artifact_schema");st=d.get("status");need(st in UNKNOWN,"artifact_status");need(d.get("eliminated_boundary_rows")==0 and d.get("old_boundary_closure_present") is False,"artifact_boundary_invariant");c=d.get("claim_boundary",{});need(all(c.get(k) is False for k in ("common_word","A0_membership","fake","Ihara_witness","compatible_lift","verified")),"promotion_flags")
 if st=="COMMON_WORD":raise Reject("common_word_rejected_v5")
 if st=="UNKNOWN_RESOURCE":
  n,h,_=checkpoint(a.checkpoint);cp=d.get("checkpoint");need(cp and int(cp.get("bytes"))==n and cp.get("sha256")==h,"artifact_checkpoint_identity");out={"terminal":"UNKNOWN_RESOURCE","checkpoint_bytes":n}
 elif st=="COMMON_CANDIDATE":out=candidate(d)
 else:out={"terminal":"UNKNOWN","fail_closed":True}
 print("R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V5_PASS "+json.dumps(out,sort_keys=True,separators=(",",":")));return 0
if __name__=="__main__":
 try:raise SystemExit(main())
 except (Reject,KeyError,IndexError,TypeError,ValueError,OSError) as e:print("R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V5_FAIL "+str(e));raise SystemExit(1)
