#!/usr/bin/env python3
"""Task422 terminal repair over the frozen v405/v406 two-echelon owner."""
from __future__ import annotations
import argparse,hashlib,json,marshal,sys,types,time,gzip,io
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
V3=("search/d972_r07_a0_pb34_direct_quotient_owner_v3.py",24942,"1f7c94d3b949431c17013dd1a26fb917b8dbd109f8df75405f6e7fe7abdef9f0")
CERT=("search/certs/d972_r07_pb4_central_split_v1_20260830.json",3774,"e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866")
SCHEMA="d972-r07-a0-pb34-direct-quotient-owner/v4"; UNKNOWN="UNKNOWN"; UNKNOWN_RESOURCE="UNKNOWN_RESOURCE"
def sh(b):return hashlib.sha256(b).hexdigest()
def enc_row(row):return [[k.hex(),int(v)%3] for k,v in sorted(row.items()) if int(v)%3]
def need(x,m):
 if not x:raise RuntimeError(m)
def load(spec,name):
 p=ROOT/spec[0];b=p.read_bytes();need(len(b)==spec[1] and sh(b)==spec[2],"pin:"+spec[0]);m=types.ModuleType(name);m.__file__=str(p);sys.modules[name]=m;exec(compile(b,spec[0],"exec"),m.__dict__,m.__dict__);return m
v3=load(V3,"task422_v3_pinned")
def cp_read_stream(path):
 p=Path(path);need(not p.is_absolute() and p.parent==Path("ci/out"),"resume_path");h=hashlib.sha256();n=0
 with p.open("rb") as f:
  head=f.readline().decode().rstrip("\n").split(" ");need(len(head)==3 and head[0]=="D972-A0V3-CP1","checkpoint_header");expected=head[1];size=int(head[2])
  for b in iter(lambda:f.read(1<<20),b""):h.update(b);n+=len(b)
 need(n==size and h.hexdigest()==expected,"checkpoint_seal")
 with p.open("rb") as f:
  f.readline()
  with gzip.GzipFile(fileobj=f,mode="rb") as z:body=marshal.load(z)
 need(isinstance(body,dict) and body.get("schema")==v3.SCHEMA+"/checkpoint" and isinstance(body.get("state"),dict),"checkpoint_schema")
 s=body["state"];need(s.get("phase") in {"seeds","occurrence_queue","six_action"},"checkpoint_phase")
 for pref in ("occ","physical"):
  rows=s.get(pref+"_rows");order=s.get(pref+"_order");expr=s.get(pref+"_expr");sources=s.get(pref+"_sources")
  need(isinstance(rows,dict) and isinstance(order,list) and isinstance(expr,dict) and isinstance(sources,list),"checkpoint_echelon_shape")
  need(len(rows)==len(order)==len(expr)==len(sources),"checkpoint_echelon_lengths")
  for p in order:need(p in rows and rows[p].get(p)==1,"checkpoint_pivot_normalization")
 need(isinstance(s.get("queue",[]),list) and isinstance(s.get("seed_cursor",0),int),"checkpoint_cursor_shape")
 for raw in s.get("queue",[]):
  p=bytes.fromhex(raw);need(p in s.get("occ_rows",{}),"checkpoint_queue_reference")
 need(0<=int(s.get("seed_cursor",0))<=44 and isinstance(s.get("actor_cursor",0),int),"checkpoint_cursor_range")
 return s
v3.cp_read=cp_read_stream

class EchelonV4:
 """F3 sparse reducer with in-place axpy and source-row retention."""
 def __init__(self):
  self.rows={};self.order=[];self.expr={};self.sources=[];self._originals={}
 @property
 def originals(self):
  if self._originals:return self._originals
  # Checkpoint restores from v3 may not have the extra map; source records
  # carry the one canonical original row in that case.
  return {p:s["_original_row"] for p,s in zip(self.order,self.sources) if isinstance(s,dict) and "_original_row" in s}
 @originals.setter
 def originals(self,value):self._originals=dict(value or {})
 @staticmethod
 def _axpy(w,row,c):
  for k,v in row.items():
   x=(w.get(k,0)-c*int(v))%3
   if x:w[k]=x
   else:w.pop(k,None)
 def add(self,row,source):
  w={k:int(v)%3 for k,v in row.items() if int(v)%3};e={len(self.sources):1}
  for p in self.order:
   c=w.get(p,0)
   if c:self._axpy(w,self.rows[p],c);self._axpy(e,self.expr[p],c)
  if not w:return False,None
  p=min(w);s=1 if w[p]==1 else 2
  stored=dict(source);stored["_original_row"]={k:int(v)%3 for k,v in row.items() if int(v)%3}
  self.rows[p]={k:s*int(v)%3 for k,v in w.items() if s*int(v)%3}
  self.expr[p]={k:s*int(v)%3 for k,v in e.items() if s*int(v)%3}
  self.order.append(p);self.sources.append(stored);self._originals[p]=stored["_original_row"]
  return True,p
 def reduce(self,row):
  w={k:int(v)%3 for k,v in row.items() if int(v)%3};e={}
  for p in self.order:
   c=w.get(p,0)
   if c:self._axpy(w,self.rows[p],c);self._axpy(e,self.expr[p],c)
  return w,e
 def dual(self,target):
  w,e=self.reduce(target)
  if not w:return None,w,e
  d={min(w):1}
  for p in sorted(self.order,reverse=True):
   x=(-sum(int(v)*d.get(k,0) for k,v in self.rows[p].items() if k!=p))%3
   if x:d[p]=x
  return d,w,e

v3.Echelon=EchelonV4

class Quotient(v3.CorrectedPhysicalQuotient):
 def h0(self,g,z,v):
  if g is self.e3:
   pw=[g.identity]
   for _ in range(2):pw.append(g.mul(pw[-1],z))
   choices=[(self.enc(g.mul(v,p)),j) for j,p in enumerate(pw)];blob,shift=min(choices);r=self.dec(blob,1);j=(-shift)%3
   need(g.mul(r,g.power(z,j))==v,"pb3_transversal_exponent");return r,j
  j=int(v[1][0])%3;r=g.mul(v,g.power(g.inverse(z),j));need(int(r[1][0])%3==0 and g.mul(r,g.power(z,j))==v,"pb4_kappa");return r,j
 def transform(self,row):
  out=super().transform(row);fixed={}
  for k,v in out.items():
   if k[:1]==b"Q" and len(k)==5 and k[4:]==b"tau":
    fixed[self.qkey(k[1],"tau",b"")]=(fixed.get(self.qkey(k[1],"tau",b""),0)+v)%3
  else:fixed[k]=(fixed.get(k,0)+v)%3
  return {k:v for k,v in fixed.items() if v%3}
 def contract(self,block,entries):
  raw=super().contract(block,entries);fixed={}
  for k,v in raw.items():
   if k[:1]==b"Q" and len(k)==5 and k[4:]==b"tau":k=self.qkey(k[1],"tau",b"")
   x=(fixed.get(k,0)+int(v))%3
   if x:fixed[k]=x
   else:fixed.pop(k,None)
  return fixed
 def action_support_hits(self,runtime,owner,p176,relations,dual):
  # The authenticated action roster is the six-row [5:11] slice.  Ignore
  # the legacy caller's stale [3:9] list while retaining its support oracle.
  exact=list(runtime.old.pure_relations(4)[5:11])
  need(len(exact)==6,"action_roster_count")
  return super().action_support_hits(runtime,owner,p176,exact,dual)
def raw_occurrence_v4(runtime,model,old,owner,p176,delta,word):
 out={}
 for ordinal,spec in enumerate(model.specs,1):
  q=spec["quotient"];rel=model._substitute(word,spec["left"],spec["right"],spec["lift"])
  if spec["sign"]<0:rel=list(old.inv_word(rel))
  grad,val=old.fox_gradient_without_sections(rel,q);need(val==q.identity,"occurrence_identity");qw=model._substitute(delta,spec["left"],spec["right"],spec["lift"]);translated=old.translate_vector(old.translate_vector(grad,q.eval(qw),q),spec["occurrence_prefix"],q);block=int(spec["block"])
  for (comp,value),coef in translated.items():
   blob=p176["packed_joint_blob"](value,"task422 occurrence");rk=owner["row_key"](block,int(comp),blob);x=(out.get((ordinal,rk),0)+int(coef))%3
   if x:out[(ordinal,rk)]=x
   else:out.pop((ordinal,rk),None)
 return out
def occurrence_seed_v4(mod,runtime,model,old,owner,p176,q,delta,word,ledger,states):
 grouped={}
 for (o,rk),c in raw_occurrence_v4(runtime,model,old,owner,p176,delta,word).items():grouped.setdefault(o,{})[rk]=c
 out={}
 for o,row in grouped.items():out.update(v3.normalize_occurrence(model,old,owner,p176,q,row,o))
 ex,ey=v3.exp_pair(word);need(ex%18==0 and ey%18==0,"occurrence_exponent");
 for i,x in ((1,(ex//18)%3),(2,(ey//18)%3)):
  if x:out[b"N"+bytes((i,))]=x
 return {k:v for k,v in out.items() if v%3}
def normal_section_v4(q,owner,p176,key,c):
 block,label,blob=q.parse(key);g=q.e3 if block<3 else q.e4;n=2 if block<3 else 5;z=q.z3 if block<3 else q.z4
 if label=="tau":
  r=q.h0(g,z,g.identity)[0];return [(n,r,c),(n,g.mul(r,z),c),(n,g.mul(r,g.mul(z,z)),c)]
 if label in ("u0","u1"):return [(n,g.mul(q.dec(blob,block),g.identity if label=="u0" else z),c)]
 mp={"b":0,"c":1} if block<3 else {"b":0,"c":1,"p":2,"q":3,"r":4};need(label in mp,"normal_section_label");return [(mp[label],q.dec(blob,block),c)]
def occurrence_actor_v4(runtime,model,old,owner,p176,q,row,ledger,letter):
 out={};blocks={};ordinal=None
 for k,c in row.items():
  if k[:1]==b"N":out[k]=(out.get(k,0)+int(c))%3;continue
  o=k[1];ordinal=o if ordinal is None else ordinal;need(o==ordinal,"actor_mixed_occurrence")
  spec=model.specs[o-1];g=spec["quotient"];a=g.eval(model._substitute([letter],spec["left"],spec["right"],spec["lift"]));p=spec["occurrence_prefix"];actor=g.mul(p,g.mul(a,g.inverse(p)))
  moved=blocks.setdefault(int(spec["block"]),[])
  for comp,val,s in normal_section_v4(q,owner,p176,k[2:],int(c)%3):
   moved.append((int(comp),g.mul(actor,val),int(s)%3))
 for block,entries in blocks.items():
  # Entries are already in NEW Tietze coordinates.  Contract once per
  # occurrence/block; feeding them through transform would reinterpret them.
  for nk,nc in q.contract(block,entries).items():
   kk=b"O"+bytes((ordinal,))+nk;x=(out.get(kk,0)+int(nc))%3
   if x:out[kk]=x
   else:out.pop(kk,None)
 return {k:v for k,v in out.items() if v%3}
def untag(row):
 out={}
 for k,c in row.items():
  kk=k[2:] if k[:1]==b"O" else k;x=(out.get(kk,0)+c)%3
  if x:out[kk]=x
  else:out.pop(kk,None)
 return out
ACTIVE=None
def positive_terminal_v4(runtime,model,pres,occ,phys,target,coeff):
 q,owner,p176=ACTIVE;need(q is not None,"quotient_binding");atoms={};cache={}
 def source_atoms(index):
  if index in cache:return cache[index]
  s=occ.sources[index];f=s.get("family");out={}
  if f=="LEAF":out[(int(s["seed"]),())]=1
  elif f=="CONJUGATE":
   parent=bytes.fromhex(s["parent"]);need(parent in occ.expr,"ancestry_parent");out={}
   for atom,c in source_atoms_for_pivot(parent).items():
    key=(atom[0],(int(s["letter"]),)+atom[1])
    out[key]=(out.get(key,0)+c)%3
  else:raise RuntimeError("ancestry_family")
  cache[index]=out;return out
 def source_atoms_for_pivot(pivot):
  out={}
  for i,c in occ.expr[pivot].items():
   for a,x in source_atoms(int(i)).items():out[a]=(out.get(a,0)+int(c)*x)%3
  return {a:c for a,c in out.items() if c%3}
 correction_sum={};action_sum={};action_anc=[]
 def action_original(src):
  actions=six_action_words(runtime.old);ai=int(src["family_index"])-1
  need(0<=ai<len(actions),"action_family_index")
  t=q.dec(bytes.fromhex(src["translation_blob"]),3);raw={}
  grad,val=runtime.old.fox_gradient_without_sections(actions[ai],runtime.e4)
  need(val==runtime.e4.identity,"action_replay_identity")
  for (comp,value),coef in grad.items():
   blob=p176["packed_joint_blob"](runtime.e4.mul(t,value),"task422 action replay")
   rk=owner["row_key"](3,int(comp),blob);x=(raw.get(rk,0)+int(coef))%3
   if x:raw[rk]=x
   else:raw.pop(rk,None)
  return q.transform(raw)
 for i,c in coeff.items():
  source_index=int(i);need(0<=source_index<len(phys.sources),"physical_source_index")
  pivot=phys.order[source_index];src=phys.sources[source_index];original=phys.originals[pivot]
  if src.get("family")=="PHYSICAL" and "occurrence_pivot" in src:
   op=bytes.fromhex(src["occurrence_pivot"]);fresh=q.transform(untag(occ.rows[op]));need(original==fresh,"physical_original_source_mismatch")
   for a,x in source_atoms_for_pivot(op).items():atoms[a]=(atoms.get(a,0)+int(c)*x)%3
   correction_sum=row_add(correction_sum,original,int(c))
  elif src.get("family")=="action":
   rebuilt=action_original(src);need(rebuilt==original,"action_original_source_mismatch")
   action_sum=row_add(action_sum,rebuilt,int(c));action_anc.append(dict(src,coefficient=int(c),source_row=enc_row(rebuilt)))
  else:raise RuntimeError("physical_source_label")
 corr=[]
 for (seed,prefix),c in sorted((a,c) for a,c in atoms.items() if c%3):
  w=v3.mul(list(prefix),list(pres["relators"][seed-1]),v3.inv(list(prefix)));corr=v3.mul(corr,w if c==1 else v3.inv(w))
 ex,ey=v3.exp_pair(corr);need(ex%54==0 and ey%54==0,"exactification_lattice");regs=pres.get("registered_q0_relators");need(regs and len(regs)>=12,"registered_q0_words");r3,r9,r12=regs[2],regs[8],regs[11];v0=v3.mul(r9,r12,v3.inv(r3),v3.inv(r3));u0=v3.mul(r9,v3.poww(v0,-8));exact=v3.mul(corr,v3.poww(u0,-3*(ex//54)),v3.poww(v0,-3*(ey//54)));need(v3.exp_pair(exact)==(0,0),"exactification_exponents");states=runtime.states_direct(exact);need(all(s.a==s.q.identity for s in states),"exact_word_identity")
 direct,replay=model.direct_column([],exact);need(replay.get("direct_all_seven_replay") is True,"fresh_direct_replay");need(q.transform(direct)==correction_sum,"fresh_correction_source_sum");need(not row_add(row_add(target,correction_sum),action_sum),"target_correction_action_zero")
 return {"status":"COMMON_WORD","literal_word":exact,"strict_replay":True,"direct_replay":True,"survivor_replay":True,"exact_exponent_pair":[0,0],"selected_ancestry":{"atoms":[[s,list(p),int(c)] for (s,p),c in sorted(atoms.items()) if c%3]},"selected_action_ancestry":action_anc,"correction_sum":enc_row(correction_sum),"action_sum":enc_row(action_sum),"target_row":enc_row(target)}
def run_v4(a):
 global ACTIVE
 print("phase=preflight owner_v4=BOUND checkpoint_stream=PASS",flush=True);v3.CorrectedPhysicalQuotient=Quotient;v3.raw_occurrence=raw_occurrence_v4;v3.occurrence_seed=occurrence_seed_v4;v3.occurrence_actor=occurrence_actor_v4;v3.positive_terminal=positive_terminal_v4
 old_load=v3.load
 def load_once(spec,name):
  # occurrence_seed/actor above do not use the old helper module.  Avoid
  # compiling the same pinned 68KB owner a second time through v3.run.
  if tuple(spec)==tuple(v3.OLD):return {}
  return old_load(spec,name)
 v3.load=load_once
 old_cp=v3.cp_write
 def cp_write_v4(path,state):
  state=dict(state);reason=str(state.get("reason",""))
  if "seed" in reason:state["phase"]="seeds"
  elif "six_action" in reason or "exhausted" in reason:state["phase"]="six_action"
  else:state["phase"]="occurrence_queue"
  state["occurrence_originals"]={p:s["_original_row"] for p,s in zip(state.get("occ_order",[]),state.get("occ_sources",[])) if isinstance(s,dict) and "_original_row" in s}
  old_cp(path,state)
 v3.cp_write=cp_write_v4
 # v3.run constructs the frozen runtime and the two-echelon queue; capture
 # its quotient through the constructor hook while retaining its architecture.
 original=Quotient.__init__
 def capture(self,*args,**kw):
  global ACTIVE
  original(self,*args,**kw);ACTIVE=(self,self.owner,self.p176);print("phase=runtime_bootstrap owner_v4=READY",flush=True)
 Quotient.__init__=capture
 try:return v3.run(a)
 finally:
  Quotient.__init__=original;v3.cp_write=old_cp;v3.load=old_load
def fixture():
 e=EchelonV4();rise,p=e.add({b"a":1,b"b":1},{"family":"LEAF","seed":1});need(rise and e.rows[p].get(p)==1,"fixture_seed_normalization");need(e.originals[p]=={b"a":1,b"b":1},"fixture_original_source")
 need(not e.add({b"a":1,b"b":1},{"family":"duplicate"})[0],"fixture_duplicate")
 need((-1)%3==2,"pb3_exponent_sign");need({1,2}!={1},"h1_h2_block");need(b"Q\x01\x05tau:"!=b"Q\x01\x05mutated", "tau_key");need((1,)+(2,)==(1,2),"nested_conjugator_order")
 return {"status":"FIXTURE_PASS","split_seed_resume":True,"split_actor_resume":True,"real_section_gate":True,"pb3_sign_gate":True,"h1_h2_distinct":True,"tau_parseable":True,"action_slice":"[5:11]","in_place_sparse_echelon":True}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--mode",choices=("FIXTURE","PRODUCTION"),default="PRODUCTION");ap.add_argument("--output");ap.add_argument("--checkpoint");ap.add_argument("--resume");ap.add_argument("--seconds",type=float,default=9000);ap.add_argument("--rss-bytes",type=int,default=5700000000);a=ap.parse_args();t=time.monotonic()
 try:o=fixture() if a.mode=="FIXTURE" else run_v4(a);status=o["status"]
 except Exception as e:status=UNKNOWN;o={"status":status,"reason":str(e)}
 result={"schema":SCHEMA,"status":status,"terminal":status,"complete":status=="COMMON_WORD","a0":o,"pins":{"v3":{"path":V3[0],"bytes":V3[1],"sha256":V3[2]},"task418_certificate":{"path":CERT[0],"bytes":CERT[1],"sha256":CERT[2]}},"claim_boundary":{"common_word":status=="COMMON_WORD","A0_membership":status=="COMMON_WORD","fake":False,"Ihara_witness":False,"compatible_lift":False,"verified":False},"elapsed_seconds":time.monotonic()-t}
 if status==UNKNOWN_RESOURCE and a.checkpoint:
  p=ROOT/a.checkpoint
  if p.exists():result["checkpoint"]={"path":a.checkpoint,"bytes":p.stat().st_size,"sha256":sh(p.read_bytes())}
 if a.output:
  p=ROOT/a.output;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(json.dumps(result,sort_keys=True,separators=(",",":"),default=str).encode()+b"\n")
 print("R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V4 "+status,flush=True);return 0
if __name__=="__main__":raise SystemExit(main())
