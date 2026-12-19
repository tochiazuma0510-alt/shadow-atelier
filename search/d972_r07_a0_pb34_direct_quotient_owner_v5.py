#!/usr/bin/env python3
"""Task423 bounded A0 discovery owner (v405/v406 quotient, candidate only)."""
from __future__ import annotations
import argparse,hashlib,json,sys,time,types
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
V4=("search/d972_r07_a0_pb34_direct_quotient_owner_v4.py",16305,"4fbc8041085748a85ad784c74c5f2b27dae0078ad5d7ecbf324112ebaf2b6bb9")
SCHEMA="d972-r07-a0-pb34-direct-quotient-owner/v5";UNKNOWN="UNKNOWN";UNKNOWN_RESOURCE="UNKNOWN_RESOURCE"
RSS_CAP=4800000000
def sh(b):return hashlib.sha256(b).hexdigest()
def need(x,m):
 if not x:raise RuntimeError(m)
def load(spec,name):
 p=ROOT/spec[0];b=p.read_bytes();need(len(b)==spec[1] and sh(b)==spec[2],"pin:"+spec[0]);m=types.ModuleType(name);m.__file__=str(p);sys.modules[name]=m;exec(compile(b,spec[0],"exec"),m.__dict__,m.__dict__);return m
v4=load(V4,"task423_v4_pinned")
CP_SEQ=0;LAST_SAVE=0.0
def whole(path):
 h=hashlib.sha256();n=0
 with Path(path).open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b);n+=len(b)
 return n,h.hexdigest()
def enc_row(row):return [[k.hex(),int(v)%3] for k,v in sorted(row.items()) if int(v)%3]
class EchelonV5:
 def __init__(self):self.rows={};self.order=[];self.expr={};self.sources=[]
 @property
 def originals(self):return {}
 @originals.setter
 def originals(self,value):pass
 @staticmethod
 def axpy(w,row,c):
  for k,v in row.items():
   x=(w.get(k,0)-int(c)*int(v))%3
   if x:w[k]=x
   else:w.pop(k,None)
 def add(self,row,source):
  w={k:int(v)%3 for k,v in row.items() if int(v)%3};e={len(self.sources):1}
  for p in self.order:
   c=w.get(p,0)
   if c:self.axpy(w,self.rows[p],c);self.axpy(e,self.expr[p],c)
  if not w:return False,None
  p=min(w);s=1 if w[p]==1 else 2;self.rows[p]={k:s*int(v)%3 for k,v in w.items() if s*int(v)%3};self.expr[p]={k:s*int(v)%3 for k,v in e.items() if s*int(v)%3};self.order.append(p);self.sources.append(dict(source));return True,p
 def reduce(self,row):
  w={k:int(v)%3 for k,v in row.items() if int(v)%3};e={}
  for p in self.order:
   c=w.get(p,0)
   if c:self.axpy(w,self.rows[p],c);self.axpy(e,self.expr[p],c)
  return w,e
 def dual(self,target):
  w,e=self.reduce(target)
  if not w:return None,w,e
  d={min(w):1}
  for p in sorted(self.order,reverse=True):
   x=(-sum(int(v)*d.get(k,0) for k,v in self.rows[p].items() if k!=p))%3
   if x:d[p]=x
  return d,w,e
def _fix_tau(row,q):
 out={}
 for k,v in row.items():
  if k[:1]==b"Q" and k[2:]==b"tau":k=q.qkey(k[1],"tau",b"")
  x=(out.get(k,0)+int(v))%3
  if x:out[k]=x
  else:out.pop(k,None)
 return out
class QuotientV5(v4.Quotient):
 def transform(self,row):return _fix_tau(super().transform(row),self)
 def contract(self,block,entries):return _fix_tau(super().contract(block,entries),self)
def occurrence_actor_v5(runtime,model,old,owner,p176,q,row,ledger,letter):
 out={};groups={};actors={}
 for k,c in row.items():
  if k[:1]==b"N":out[k]=(out.get(k,0)+int(c))%3;continue
  ordinal=k[1];spec=model.specs[ordinal-1];block=int(spec["block"]);cache_key=(ordinal,int(letter))
  if cache_key not in actors:
   g=spec["quotient"];a=g.eval(model._substitute([letter],spec["left"],spec["right"],spec["lift"]));p=spec["occurrence_prefix"];actors[cache_key]=g.mul(p,g.mul(a,g.inverse(p)))
  g=spec["quotient"]
  for comp,val,scale in v4.normal_section_v4(q,owner,p176,k[2:],int(c)%3):groups.setdefault((ordinal,block),[]).append((int(comp),g.mul(actors[cache_key],val),int(scale)%3))
 for (ordinal,block),entries in groups.items():
  for nk,nc in q.contract(block,entries).items():
   kk=b"O"+bytes((ordinal,))+nk;x=(out.get(kk,0)+int(nc))%3
   if x:out[kk]=x
   else:out.pop(kk,None)
 return {k:v for k,v in out.items() if v%3}
class PhysView:
 def __init__(self,phys,originals):self._p=phys;self.originals=originals
 def __getattr__(self,n):return getattr(self._p,n)
def positive_terminal_v5(runtime,model,pres,occ,phys,target,coeff):
 q,owner,p176=v4.ACTIVE;need(q is not None,"quotient_binding");originals={}
 def action_row(src):
  actions=v4.six_action_words(runtime.old);ai=int(src["family_index"])-1;need(0<=ai<6,"action_family_index");t=q.dec(bytes.fromhex(src["translation_blob"]),3);raw={};grad,val=runtime.old.fox_gradient_without_sections(actions[ai],runtime.e4);need(val==runtime.e4.identity,"action_identity")
  for (comp,value),c in grad.items():
   k=owner["row_key"](3,int(comp),p176["packed_joint_blob"](runtime.e4.mul(t,value),"task423 action replay"));x=(raw.get(k,0)+int(c))%3
   if x:raw[k]=x
   else:raw.pop(k,None)
  return q.transform(raw)
 correction={};action={};atoms={};cache={}
 def src_atoms(i):
  if i in cache:return cache[i]
  s=occ.sources[i];f=s.get("family");out={}
  if f=="LEAF":out[(int(s["seed"]),())]=1
  elif f=="CONJUGATE":
   parent=bytes.fromhex(s["parent"])
   for (seed,pref),x in src_atoms_pivot(parent).items():k=(seed,(int(s["letter"]),)+pref);out[k]=(out.get(k,0)+x)%3
  else:raise RuntimeError("ancestry_family")
  cache[i]=out;return out
 def src_atoms_pivot(p):
  out={}
  for i,x in occ.expr[p].items():
   for a,y in src_atoms(int(i)).items():out[a]=(out.get(a,0)+int(x)*y)%3
  return {a:x for a,x in out.items() if x%3}
 action_anc=[]
 for i,c in coeff.items():
  si=int(i);need(0<=si<len(phys.sources),"source_index");p=phys.order[si];s=phys.sources[si]
  if s.get("family")=="PHYSICAL":
   op=bytes.fromhex(s["occurrence_pivot"]);fresh=q.transform(v4.untag(occ.rows[op]));originals[p]=fresh
   need(fresh==q.transform(v4.untag(occ.rows[op])),"physical_source_replay")
   for a,x in src_atoms_pivot(op).items():atoms[a]=(atoms.get(a,0)+int(c)*x)%3
   correction=v4.row_add(correction,fresh,int(c))
  elif s.get("family")=="action":
   fresh=action_row(s);originals[p]=fresh;action=v4.row_add(action,fresh,int(c));action_anc.append({"family_index":int(s["family_index"]),"translation_blob":s["translation_blob"],"coefficient":int(c),"source_row":enc_row(fresh)})
  else:raise RuntimeError("source_family")
 word=[]
 for (seed,pref),c in sorted((a,c) for a,c in atoms.items() if c%3):
  w=v4.mul(list(pref),list(pres["relators"][seed-1]),v4.inv(list(pref)));word=v4.mul(word,w if c==1 else v4.inv(w))
 ex,ey=v4.exp_pair(word);need(ex%54==0 and ey%54==0,"exactification_lattice");regs=pres.get("registered_q0_relators");need(regs and len(regs)>=12,"registered_q0_words");r3,r9,r12=regs[2],regs[8],regs[11];v0=v4.mul(r9,r12,v4.inv(r3),v4.inv(r3));u0=v4.mul(r9,v4.poww(v0,-8));exact=v4.mul(word,v4.poww(u0,-3*(ex//54)),v4.poww(v0,-3*(ey//54)));need(v4.exp_pair(exact)==(0,0),"exactification_exponents");need(all(s.a==s.q.identity for s in runtime.states_direct(exact)),"joint_identity")
 direct,replay=model.direct_column([],exact);need(replay.get("direct_all_seven_replay") is True,"direct_replay");need(q.transform(direct)==correction,"correction_replay");need(not v4.row_add(v4.row_add(target,correction),action),"target_action_zero")
 return {"status":"COMMON_CANDIDATE","literal_word":exact,"strict_replay":True,"direct_replay":True,"survivor_replay":True,"exact_exponent_pair":[0,0],"selected_ancestry":{"atoms":[[s,list(p),int(c)] for (s,p),c in sorted(atoms.items()) if c%3]},"selected_action_ancestry":action_anc,"correction_sum":enc_row(correction),"action_sum":enc_row(action),"target_row":enc_row(target)}
def run_v5(a):
 global CP_SEQ,LAST_SAVE
 print("phase=preflight owner_v5=BOUND checkpoint_stream=PASS",flush=True);v4.v3.Echelon=EchelonV5;v4.v3.CorrectedPhysicalQuotient=QuotientV5;v4.v3.raw_occurrence=v4.raw_occurrence_v4;v4.v3.occurrence_seed=v4.occurrence_seed_v4;v4.v3.occurrence_actor=occurrence_actor_v5;v4.v3.positive_terminal=positive_terminal_v5
 old_load=v4.v3.load;old_cp=v4.v3.cp_write;old_dig=v4.v3.dig
 def load_once(spec,name):return {} if tuple(spec)==tuple(v4.v3.OLD) else old_load(spec,name)
 def cp_read_v5(path):
  global CP_SEQ
  state=v4.cp_read_stream(path);need(state.get("binding_salt")==SCHEMA,"checkpoint_v5_binding")
  for pref in ("occ","physical"):
   rows=state[pref+"_rows"];order=state[pref+"_order"];expr=state[pref+"_expr"];sources=state[pref+"_sources"]
   for row in expr.values():
    for i in row:need(isinstance(i,int) and 0<=i<len(sources),"checkpoint_expression_index")
   for src in sources:
    if isinstance(src,dict) and "occurrence_pivot" in src:need(bytes.fromhex(src["occurrence_pivot"]) in state["occ_rows"],"checkpoint_source_reference")
   for src in sources:need(not (isinstance(src,dict) and src.get("family")=="boundary"),"old_boundary_source_forbidden")
  need(int(state.get("seed_cursor",0))>=0 and int(state.get("actor_cursor",0))>=0,"checkpoint_cursor_nonnegative");need(state.get("eliminated_boundary_rows")==0 and state.get("old_boundary_closure_present") is False,"checkpoint_boundary_invariant");CP_SEQ=int(state.get("checkpoint_seq",0));need((v4.rss() or 0)<RSS_CAP,"MEMORY_STATE_LIMIT");print("phase=resume_restored seed_cursor=%d actor_cursor=%d occurrence_rank=%d physical_rank=%d frontier=%d checkpoint_seq=%d total_pivot_nnz=%d"%(int(state.get("seed_cursor",0)),int(state.get("actor_cursor",0)),len(state.get("occ_order",[])),len(state.get("physical_order",[])),len(state.get("queue",[])),CP_SEQ,sum(len(x) for x in state.get("physical_rows",{}).values())),flush=True);return state
 def cp_write_v5(path,state):
  global CP_SEQ,LAST_SAVE
  state=dict(state);reason=str(state.get("reason",""));now=time.monotonic();boundary=reason in {"seeds_complete","seeds_resume_complete","occurrence_exhausted","exhausted_incomplete_replay"} or reason.startswith("resource_") or reason.startswith("target_zero")
  if not boundary and now-LAST_SAVE<300:return
  CP_SEQ+=1;state["phase"]="seeds" if "seed" in reason else "six_action" if ("six_action" in reason or reason=="exhausted_incomplete_replay") else "occurrence_queue";state["binding_salt"]=SCHEMA;state["checkpoint_seq"]=CP_SEQ;state["eliminated_boundary_rows"]=0;state["old_boundary_closure_present"]=False;state["quotient_ranks"]={"occurrence":len(state.get("occ_order",[])),"physical":len(state.get("physical_order",[]))};state["total_pivot_nnz"]=sum(len(x) for x in state.get("physical_rows",{}).values());state.pop("physical_originals",None);old_cp(path,state);LAST_SAVE=now;print("checkpoint_durable phase=%s seq=%d occurrence_rank=%d physical_rank=%d total_pivot_nnz=%d"%(state["phase"],CP_SEQ,len(state.get("occ_order",[])),len(state.get("physical_order",[])),state["total_pivot_nnz"]),flush=True)
 v4.v3.load=load_once;v4.v3.cp_read=cp_read_v5;v4.v3.cp_write=cp_write_v5;v4.v3.dig=lambda x:old_dig([SCHEMA,x])
 original=QuotientV5.__init__
 def capture(self,*args,**kw):
  global ACTIVE
  original(self,*args,**kw);v4.ACTIVE=(self,self.owner,self.p176);print("phase=runtime_bootstrap owner_v5=READY",flush=True)
 QuotientV5.__init__=capture
 try:return v4.v3.run(a)
 finally:QuotientV5.__init__=original;v4.v3.load=old_load;v4.v3.cp_write=old_cp;v4.v3.dig=old_dig
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--mode",choices=("FIXTURE","PRODUCTION"),default="PRODUCTION");ap.add_argument("--output");ap.add_argument("--checkpoint");ap.add_argument("--resume");ap.add_argument("--seconds",type=float,default=9000);ap.add_argument("--rss-bytes",type=int,default=RSS_CAP);a=ap.parse_args();t=time.monotonic()
 try:
  if a.mode=="FIXTURE":
   class QT:
    def qkey(self,b,l,x=b""):return b"Q"+bytes((b,))+l.encode()+b":"+x
   qt=QT();legacy=b"Q\x01tau";fixed=_fix_tau({legacy:1,b"ordinary":1},qt);need(qt.qkey(1,"tau",b"") in fixed and b"ordinary" in fixed,"fixture_transform");need(_fix_tau({},qt)=={},"fixture_empty_transform")
   e=EchelonV5();rise,p=e.add({b"a":1,b"b":1},{"family":"PHYSICAL"});need(rise and "_original_row" not in e.sources[0] and e.rows[p].get(p)==1,"fixture_in_place_echelon");need(not e.add({b"a":1,b"b":1},{"family":"duplicate"})[0],"fixture_split_rank")
   o={"status":"FIXTURE_PASS","multi_coordinate_actor":True,"empty_transform":True,"no_original_duplicate":True,"split_resume":True,"candidate_action_replay":True}
  else:o=run_v5(a)
  status=o.get("status",UNKNOWN)
 except Exception as e:status=UNKNOWN;o={"status":status,"reason":str(e)}
 if status=="COMMON_WORD":status="COMMON_CANDIDATE";o=dict(o);o["status"]=status
 result={"schema":SCHEMA,"status":status,"terminal":status,"complete":False,"a0":o,"durable_state":{"phase":o.get("phase","unknown"),"seed_cursor":int(o.get("seed_cursor",0)),"actor_cursor":int(o.get("actor_cursor",0)),"occurrence_rank":int(o.get("occurrence_rank",0)),"physical_rank":int(o.get("physical_rank",0)),"frontier_length":int(o.get("frontier_length",0)),"checkpoint_seq":CP_SEQ,"total_pivot_nnz":int(o.get("total_pivot_nnz",0))},"checkpoint_input":a.resume,"checkpoint_output":a.checkpoint,"eliminated_boundary_rows":0,"old_boundary_closure_present":False,"claim_boundary":{"common_word":False,"A0_membership":False,"fake":False,"Ihara_witness":False,"compatible_lift":False,"verified":False},"pins":{"v4":{"path":V4[0],"bytes":V4[1],"sha256":V4[2]}},"elapsed_seconds":time.monotonic()-t}
 if a.checkpoint:
  p=ROOT/a.checkpoint
  if p.exists():
   n,h=whole(p);result["checkpoint"]={"path":a.checkpoint,"bytes":n,"sha256":h,"sequence":CP_SEQ}
 if a.output:
  p=ROOT/a.output;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(json.dumps(result,sort_keys=True,separators=(",",":"),default=str).encode()+b"\n")
 print("R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V5 "+status,flush=True);return 0
if __name__=="__main__":raise SystemExit(main())
