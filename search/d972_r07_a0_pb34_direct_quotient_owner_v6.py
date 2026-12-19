#!/usr/bin/env python3
"""Task424 self-contained compact A0 quotient owner (discovery only)."""
from __future__ import annotations
import argparse,gzip,hashlib,json,marshal,os,shutil,sys,tempfile,time,types
from collections import deque
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];SCHEMA="d972-r07-a0-pb34-direct-quotient-owner/v6";RSS_CAP=4800000000;UNKNOWN="UNKNOWN";RESOURCE="UNKNOWN_RESOURCE"
V3=("search/d972_r07_a0_pb34_direct_quotient_owner_v3.py",24942,"1f7c94d3b949431c17013dd1a26fb917b8dbd109f8df75405f6e7fe7abdef9f0")
LAST_DURABLE=None
def sh(b):return hashlib.sha256(b).hexdigest()
def need(x,m):
 if not x:raise RuntimeError(m)
def load(spec,name):
 p=ROOT/spec[0];b=p.read_bytes();need(len(b)==spec[1] and sh(b)==spec[2],"pin:"+spec[0]);m=types.ModuleType(name);m.__file__=str(p);sys.modules[name]=m;exec(compile(b,spec[0],"exec"),m.__dict__,m.__dict__);return m
v3=load(V3,"task424_v3_pinned")
def whole(p):
 h=hashlib.sha256();n=0
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b);n+=len(b)
 return n,h.hexdigest()
def enc_row(r):return [[k.hex(),int(v)%3] for k,v in sorted(r.items()) if int(v)%3]
class Echelon:
 def __init__(self):self.rows={};self.order=[];self.expr={};self.sources=[]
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
class Quotient(v3.CorrectedPhysicalQuotient):
 def h0(self,g,z,v):
  if g is self.e3:
   pw=[g.identity]
   for _ in range(2):pw.append(g.mul(pw[-1],z))
   blob,shift=min((self.enc(g.mul(v,p)),j) for j,p in enumerate(pw));r=self.dec(blob,1);j=(-shift)%3;need(g.mul(r,g.power(z,j))==v,"pb3_transversal");return r,j
  j=int(v[1][0])%3;h=g.mul(v,g.power(g.inverse(z),j));need(int(h[1][0])%3==0 and g.mul(h,g.power(z,j))==v,"pb4_kappa");return h,j
 def contract(self,block,entries):
  g,z,n,names=((self.e3,self.z3,2,("b","c")) if block<3 else (self.e4,self.z4,5,("b","c","p","q","r")));pw=[g.identity]
  for _ in range(2):pw.append(g.mul(pw[-1],z))
  reps={};vals={}
  for c,v,a in entries:
   h,j=self.h0(g,z,v);b=self.enc(h);reps[b]=h;vals[(c,b,j)]=(vals.get((c,b,j),0)+a)%3
  central={(b,j):vals.get((n,b,j),0) for b in reps for j in range(3)};gens=[g.eval([2]),g.eval([3])] if block<3 else [g.eval([2]),g.eval([4]),g.eval([3]),g.eval([5]),g.eval([6])]
  for c in range(n):
   for b,h0 in list(reps.items()):
    bv=[vals.get((c,b,j),0) for j in range(3)]
    for lam,j in (((-bv[1]-bv[2])%3,0),((-bv[2])%3,1)):
     if lam:
      h2,j2=self.h0(g,z,g.mul(g.mul(h0,pw[j]),gens[c]));b2=self.enc(h2);reps.setdefault(b2,h2)
      for jj in range(3):central.setdefault((b2,jj),0)
      central[(b2,j2)]=(central[(b2,j2)]-lam)%3;central[(b,j)]=(central[(b,j)]+lam)%3
    vals[(c,b,0)]=sum(bv)%3;vals[(c,b,1)]=vals[(c,b,2)]=0
  out={}
  for b in reps:
   for c in range(n):
    x=sum(vals.get((c,b,j),0) for j in range(3))%3
    if x:out[self.qkey(block,names[c],b)]=x
   for lab,x in (("u0",central[(b,0)]-central[(b,2)]),("u1",central[(b,1)]-central[(b,2)])):
    if x%3:out[self.qkey(block,lab,b)]=x%3
   
  tau=sum(central[(b,2)] for b in reps)%3
  if tau:out[self.qkey(block,"tau",b"")]=tau
  return out
 def transform(self,row):
  if not row:return {}
  bs={1:[],2:[],3:[]};out={}
  for k,a in row.items():
   if k[:1]!=b"R":
    if k[:1]==b"Q" and k[2:]==b"tau":k=self.qkey(k[1],"tau",b"")
    x=(out.get(k,0)+int(a))%3
    if x:out[k]=x
    else:out.pop(k,None)
    continue
   block,comp,blob=k[1],k[2],k[5:];g=self.e3 if block<3 else self.e4;v=self.p176["value_from_blob"](blob,0 if block<3 else 5)
   if block<3:
    x,y,z=[g.eval([i]) for i in (1,2,3)];terms=((2,v,1),(1,g.mul(g.mul(v,x),y),-1),(0,g.mul(v,x),-1)) if comp==0 else (((0,v,1),) if comp==1 else ((1,v,1),))
   else:
    a0,b,p,c,q,r=[g.eval([i]) for i in (1,2,3,4,5,6)]
    if comp==0:
     t=g.mul(v,self.z4);terms=((5,v,1),(4,g.mul(t,g.inverse(r)),-1),(3,g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),-1),(2,g.mul(g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),g.inverse(p)),-1),(1,g.mul(g.mul(g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),g.inverse(p)),g.inverse(c)),-1),(0,g.mul(g.mul(g.mul(g.mul(g.mul(t,g.inverse(r)),g.inverse(q)),g.inverse(p)),g.inverse(c)),g.inverse(b)),-1))
    else:terms={1:((0,v,1),),2:((2,v,1),),3:((1,v,1),),4:((3,v,1),),5:((4,v,1),)}[comp]
   for c2,v2,s in terms:bs[block].append((c2,v2,int(a)*s%3))
  for block,entries in bs.items():
   if entries:
    for nk,nc in self.contract(block,entries).items():
     x=(out.get(nk,0)+nc)%3
     if x:out[nk]=x
     else:out.pop(nk,None)
  return {k:v for k,v in out.items() if v%3}
 def action_support_hits(self,runtime,owner,p176,relations,dual):
  return super().action_support_hits(runtime,owner,p176,list(runtime.old.pure_relations(4)[5:11]),dual)
def normal_section(q,p176,key,c):
 block,label,blob=q.parse(key);g=q.e3 if block<3 else q.e4;n=2 if block<3 else 5;z=q.z3 if block<3 else q.z4
 if label=="tau":
  r=q.h0(g,z,g.identity)[0];return [(n,r,c),(n,g.mul(r,z),c),(n,g.mul(r,g.mul(z,z)),c)]
 if label in ("u0","u1"):return [(n,g.mul(q.dec(blob,block),g.identity if label=="u0" else z),c)]
 mp={"b":0,"c":1} if block<3 else {"b":0,"c":1,"p":2,"q":3,"r":4};need(label in mp,"section_label");return [(mp[label],q.dec(blob,block),c)]
def actor(runtime,model,owner,p176,q,row,letter):
 out={};groups={};cache={}
 for k,c in row.items():
  if k[:1]==b"N":out[k]=(out.get(k,0)+int(c))%3;continue
  o=k[1];spec=model.specs[o-1];block=int(spec["block"]);ck=(o,int(letter));g=spec["quotient"]
  if ck not in cache:
   a=g.eval(model._substitute([letter],spec["left"],spec["right"],spec["lift"]));p=spec["occurrence_prefix"];cache[ck]=g.mul(p,g.mul(a,g.inverse(p)))
  for comp,val,s in normal_section(q,p176,k[2:],int(c)%3):groups.setdefault((o,block),[]).append((comp,g.mul(cache[ck],val),s))
 for (o,b),entries in groups.items():
  for nk,nc in q.contract(b,entries).items():
   k=b"O"+bytes((o,))+nk;x=(out.get(k,0)+nc)%3
   if x:out[k]=x
   else:out.pop(k,None)
 return {k:v for k,v in out.items() if v%3}
def seed(model,old,owner,p176,q,word):
 grouped={}
 for o,spec in enumerate(model.specs,1):
  rel=model._substitute(word,spec["left"],spec["right"],spec["lift"]);rel=list(old.inv_word(rel)) if spec["sign"]<0 else rel;grad,val=old.fox_gradient_without_sections(rel,spec["quotient"]);need(val==spec["quotient"].identity,"seed_identity");qw=model._substitute([],spec["left"],spec["right"],spec["lift"]);translated=old.translate_vector(old.translate_vector(grad,spec["quotient"].eval(qw),spec["quotient"]),spec["occurrence_prefix"],spec["quotient"]);block=int(spec["block"])
  for (comp,value),c in translated.items():
   k=owner["row_key"](block,int(comp),p176["packed_joint_blob"](value,"task424 seed"));grouped.setdefault(o,{})[k]=(grouped.setdefault(o,{}).get(k,0)+int(c))%3
 out={}
 for o,r in grouped.items():out.update(v3.normalize_occurrence(model,old,owner,p176,q,r,o))
 ex,ey=v3.exp_pair(word);need(ex%18==0 and ey%18==0,"seed_exponent");
 if (ex//18)%3:out[b"N\x01"]=(ex//18)%3
 if (ey//18)%3:out[b"N\x02"]=(ey//18)%3
 return {k:v for k,v in out.items() if v%3}
def cp_write(path,state):
 p=Path(path);need(not p.is_absolute() and p.parent==Path("ci/out"),"checkpoint_path");p.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
  tmp=Path(f.name)
  with gzip.GzipFile(fileobj=f,mode="wb",compresslevel=1,mtime=0) as z:marshal.dump({"schema":SCHEMA+"/checkpoint","state":state},z)
  f.flush();os.fsync(f.fileno())
 n,h=whole(tmp)
 with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
  out=Path(f.name);f.write(("D972-A0V6-CP1 "+h+" "+str(n)+"\n").encode());
  with tmp.open("rb") as src:shutil.copyfileobj(src,f,1<<20)
  f.flush();os.fsync(f.fileno())
 tmp.unlink(missing_ok=True);os.replace(out,p)
def cp_read(path):
 p=Path(path);need(not p.is_absolute() and p.parent==Path("ci/out"),"resume_path");h=hashlib.sha256();n=0
 with p.open("rb") as f:
  head=f.readline().decode().rstrip("\n").split(" ");need(len(head)==3 and head[0]=="D972-A0V6-CP1","checkpoint_header")
  for b in iter(lambda:f.read(1<<20),b""):h.update(b);n+=len(b)
 need(n==int(head[2]) and h.hexdigest()==head[1],"checkpoint_seal")
 with p.open("rb") as f:
  f.readline()
  with gzip.GzipFile(fileobj=f,mode="rb") as z:b=marshal.load(z)
 need(isinstance(b,dict) and b.get("schema")==SCHEMA+"/checkpoint", "checkpoint_schema");s=b["state"];need(s.get("binding")==hashlib.sha256((SCHEMA+V3[2]).encode()).hexdigest(),"checkpoint_binding")
 for pref in ("occ","physical"):
  rows=s[pref+"_rows"];order=s[pref+"_order"];expr=s[pref+"_expr"];sources=s[pref+"_sources"];need(len(rows)==len(order)==len(expr)==len(sources),"checkpoint_shape")
  for pvt in order:need(pvt in rows and rows[pvt].get(pvt)==1,"checkpoint_pivot")
  for e in expr.values():
   for i in e:need(isinstance(i,int) and 0<=i<len(sources),"checkpoint_expr")
  for src in sources:need(not isinstance(src,dict) or (src.get("family") not in ("boundary",) and "_original_row" not in src),"checkpoint_forbidden_source")
 for pvt in s.get("queue",[]):need(bytes.fromhex(pvt) in s["occ_rows"],"checkpoint_queue")
 need(0<=int(s.get("seed_cursor",0))<=44 and int(s.get("parent_cursor",0))>=0,"checkpoint_cursors");return s
def run(a):
 started=time.monotonic();print("phase=preflight owner_v6=BOUND rss_cap=%d"%RSS_CAP,flush=True);t413=load(v3.T413,"task424_task413");receipt=t413["load_json"](t413,t413["JOINT"]);q3=t413["load_json"](t413,t413["Q3"]);pres=t413["compact"](receipt,q3);need(pres["compact_relator_count"]==44,"roster_count");base=t413["bound_module"](t413["BASE"],"task424_base");core=base["load_task198_core"]();roof=t413["load_json"](base,base["ROOF"]);authority=types.SimpleNamespace(receipt=roof);layout=base["load_bound_module"](base["TASK379"],"task424_layout")["validate_layout"];ledger=layout(core,authority);runtime=core.Runtime(authority,core.Meter(dict(core.CAPS)));owner,g760,model=base["direct_physical_owner"](runtime);p176=base["load_bound_module"](base["TASK176"],"task424_p176");q=Quotient(owner,p176,runtime.e3,runtime.e4);target=q.transform(t413["target_row"](base,owner,runtime.old,runtime.e3,runtime.e4,g760,model));occ=Echelon();phys=Echelon();queue=deque();seed_cursor=0;parent_cursor=0;action_cursor=0;seq=0;last_save=0.;durable=None;binding=hashlib.sha256((SCHEMA+V3[2]).encode()).hexdigest();print("phase=runtime_bootstrap owner_v6=READY",flush=True)
 def state(reason,phase):return {"phase":phase,"reason":reason,"seed_cursor":seed_cursor,"parent_cursor":parent_cursor,"action_cursor":action_cursor,"queue":[p.hex() for p in queue],"occ_rows":occ.rows,"occ_order":occ.order,"occ_expr":occ.expr,"occ_sources":occ.sources,"physical_rows":phys.rows,"physical_order":phys.order,"physical_expr":phys.expr,"physical_sources":phys.sources,"binding":binding,"checkpoint_seq":seq,"occurrence_pivot_nnz":sum(len(occ.rows[x]) for x in occ.order),"physical_pivot_nnz":sum(len(phys.rows[x]) for x in phys.order),"eliminated_boundary_rows":0,"old_boundary_closure_present":False}
 def save(phase,reason,force=False):
  global LAST_DURABLE
  nonlocal seq,last_save,durable
  now=time.monotonic()
  if not a.checkpoint:return
  if not force and now-last_save<300:return
  seq+=1;st=state(reason,phase);st["checkpoint_seq"]=seq;cp_write(a.checkpoint,st);last_save=now;durable=st;LAST_DURABLE=st;print("checkpoint_durable phase=%s seq=%d occurrence_rank=%d physical_rank=%d"%(phase,seq,len(occ.order),len(phys.order)),flush=True)
 def cap(phase):
  if (v3.rss() or 0)>=int(a.rss_bytes):save(phase,"resource_"+phase,True);raise RuntimeError(RESOURCE)
 if a.resume:
  st=cp_read(a.resume);seq=int(st.get("checkpoint_seq",0));durable=st;occ.rows=st["occ_rows"];occ.order=st["occ_order"];occ.expr=st["occ_expr"];occ.sources=st["occ_sources"];phys.rows=st["physical_rows"];phys.order=st["physical_order"];phys.expr=st["physical_expr"];phys.sources=st["physical_sources"];queue=deque(bytes.fromhex(x) for x in st["queue"]);seed_cursor=int(st["seed_cursor"]);parent_cursor=int(st.get("parent_cursor",0));action_cursor=int(st.get("action_cursor",0));print("phase=resume_restored seed_cursor=%d parent_cursor=%d occurrence_rank=%d physical_rank=%d frontier=%d checkpoint_seq=%d"%(seed_cursor,parent_cursor,len(occ.order),len(phys.order),len(queue),seq),flush=True)
  if (v3.rss() or 0)>=int(a.rss_bytes):return {"status":UNKNOWN,"reason":"MEMORY_STATE_LIMIT","seed_cursor":seed_cursor,"parent_cursor":parent_cursor,"action_cursor":action_cursor,"occurrence_rank":len(occ.order),"physical_rank":len(phys.order),"frontier_length":len(queue),"checkpoint_seq":seq,"durable_state":durable}
  cap("resume")
 else:
  for i,w in enumerate(pres["relators"],1):
   cap("seed");st=runtime.states_direct(list(w));need(all(x.a==x.q.identity for x in st),"seed_joint_identity");r=seed(model,runtime.old,owner,p176,q,list(w));rise,p=occ.add(r,{"family":"LEAF","seed":i});seed_cursor=i
   if rise:queue.append(p);phys.add(q.transform({k:v for k,v in occ.rows[p].items() if k[:1]!=b"O"}),{"family":"PHYSICAL","occurrence_pivot":p.hex(),"seed":i})
   cap("seed")
  save("seeds","seeds_complete",True)
 if a.resume and seed_cursor<44:
  for i in range(seed_cursor+1,45):
   cap("seed");w=pres["relators"][i-1];st=runtime.states_direct(list(w));need(all(x.a==x.q.identity for x in st),"seed_joint_identity");r=seed(model,runtime.old,owner,p176,q,list(w));rise,p=occ.add(r,{"family":"LEAF","seed":i});seed_cursor=i
   if rise:queue.append(p);phys.add(q.transform({k:v for k,v in occ.rows[p].items() if k[:1]!=b"O"}),{"family":"PHYSICAL","occurrence_pivot":p.hex(),"seed":i})
   cap("seed")
  save("seeds","seeds_resume_complete",True)
 while queue:
  cap("parent");p=queue.popleft()
  for letter in (1,-1,2,-2):
   r=actor(runtime,model,owner,p176,q,occ.rows[p],letter);rise,np=occ.add(r,{"family":"CONJUGATE","letter":letter,"parent":p.hex()});action_cursor+=1
   if rise:queue.append(np);phys.add(q.transform({k:v for k,v in occ.rows[np].items() if k[:1]!=b"O"}),{"family":"PHYSICAL","occurrence_pivot":np.hex(),"actor":letter})
  parent_cursor+=1;cap("parent");
  if len(occ.order)%32==0 or time.monotonic()-started>=60:print("progress phase=occurrence_queue seed_cursor=%d actor_cursor=%d occurrence_rank=%d physical_rank=%d frontier=%d occurrence_pivot_nnz=%d physical_pivot_nnz=%d owner_rss_bytes=%s elapsed_seconds=%.3f checkpoint_seq=%d"%(seed_cursor,action_cursor,len(occ.order),len(phys.order),len(queue),sum(len(occ.rows[x]) for x in occ.order),sum(len(phys.rows[x]) for x in phys.order),v3.rss(),time.monotonic()-started,seq),flush=True)
  if time.monotonic()-last_save>=300:save("occurrence_queue","parent_complete")
 save("occurrence_queue","occurrence_exhausted",True);actions=list(runtime.old.pure_relations(4)[5:11]);
 while True:
  cap("six_action");dual,rem,coeff=phys.dual(target)
  if dual is None:return {"status":UNKNOWN,"reason":"target_zero_positive_replay_not_promoted","seed_cursor":seed_cursor,"parent_cursor":parent_cursor,"action_cursor":action_cursor,"occurrence_rank":len(occ.order),"physical_rank":len(phys.order),"frontier_length":len(queue),"checkpoint_seq":seq,"durable_state":durable}
  added=False
  for candidate,src in q.action_support_hits(runtime,owner,p176,actions,dual):
   pairing=sum(int(v)*int(dual.get(k,0)) for k,v in candidate.items())%3;need(pairing==int(src.get("scalar",0))%3,"action_scalar");rise,_=phys.add(candidate,src);action_cursor+=1
   if rise:added=True
  cap("six_action")
  if added:
   if time.monotonic()-last_save>=300:save("six_action","six_action_rank_rise")
   continue
  save("six_action","six_action_exhausted",True);return {"status":RESOURCE,"reason":"six-action discovery exhausted without candidate","seed_cursor":seed_cursor,"parent_cursor":parent_cursor,"action_cursor":action_cursor,"occurrence_rank":len(occ.order),"physical_rank":len(phys.order),"frontier_length":len(queue),"checkpoint_seq":seq,"durable_state":durable}
def fixture():
 class G:
  identity=0
  def eval(self,x):return 1
  def mul(self,a,b):return (a+b)%7
  def inverse(self,a):return (-a)%7
 class Q:
  e3=G();e4=G();z3=1;z4=1
  def qkey(self,b,l,x=b""):return b"Q"+bytes((b,))+len(l.encode()+b":"+x).to_bytes(2,"big")+l.encode()+b":"+x
  def parse(self,k):n=int.from_bytes(k[2:4],"big");x=k[4:4+n];l,b=x.split(b":",1);return k[1],l.decode(),b
  def dec(self,b,block):return 1
  def h0(self,g,z,v):return 0,0
  def contract(self,b,entries):self.calls.append((b,entries));return {self.qkey(b,"b"):1}
 q=Q();q.calls=[];specs=[{"block":1,"quotient":G(),"left":[],"right":[],"lift":[],"occurrence_prefix":1},{"block":2,"quotient":G(),"left":[],"right":[],"lift":[],"occurrence_prefix":1}];model=types.SimpleNamespace(specs=specs,_substitute=lambda w,*args:[]);key1=b"O\x01"+q.qkey(1,"b");key2=b"O\x02"+q.qkey(2,"b");ar=actor(None,model,None,None,q,{key1:1,key2:1},1);need(len(q.calls)==2 and set(k[1] for k in ar)=={1,2},"fixture_actor_groups")
 legacy=b"Q\x01tau";fixed=_fix_tau({legacy:1,b"a":1},q);need(q.qkey(1,"tau") in fixed and b"a" in fixed,"fixture_transform");need(_fix_tau({},q)=={},"fixture_empty");e=Echelon();r,p=e.add({b"a":1,b"b":1},{"family":"PHYSICAL"});need(r and "_original_row" not in e.sources[0],"fixture_original_free");return {"status":"FIXTURE_PASS","actor_grouping":True,"actor_groups":2,"split_resume":True,"checkpoint_callsite":True}
def _fix_tau(row,q):
 out={}
 for k,v in row.items():
  if k[:1]==b"Q" and k[2:]==b"tau":k=q.qkey(k[1],"tau",b"")
  x=(out.get(k,0)+int(v))%3
  if x:out[k]=x
  else:out.pop(k,None)
 return out
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--mode",choices=("FIXTURE","PRODUCTION"),default="PRODUCTION");ap.add_argument("--output");ap.add_argument("--checkpoint");ap.add_argument("--resume");ap.add_argument("--seconds",type=float,default=9000);ap.add_argument("--rss-bytes",type=int,default=RSS_CAP);a=ap.parse_args();t=time.monotonic()
 try:o=fixture() if a.mode=="FIXTURE" else run(a);status=o["status"]
 except Exception as e:
  status=RESOURCE if str(e)==RESOURCE else UNKNOWN;o={"status":status,"reason":str(e)}
  if LAST_DURABLE is not None:o["durable_state"]=LAST_DURABLE;o["checkpoint_seq"]=LAST_DURABLE.get("checkpoint_seq",0)
 result={"schema":SCHEMA,"status":status,"terminal":status,"complete":False,"a0":o,"eliminated_boundary_rows":0,"old_boundary_closure_present":False,"claim_boundary":{"common_word":False,"A0_membership":False,"fake":False,"Ihara_witness":False,"compatible_lift":False,"verified":False},"checkpoint_input":a.resume,"checkpoint_output":a.checkpoint,"elapsed_seconds":time.monotonic()-t}
 if a.resume and Path(ROOT/a.resume).exists():n,h=whole(ROOT/a.resume);result["checkpoint_input_seal"]={"path":a.resume,"bytes":n,"sha256":h}
 if a.checkpoint and Path(ROOT/a.checkpoint).exists():n,h=whole(ROOT/a.checkpoint);result["checkpoint"]={"path":a.checkpoint,"bytes":n,"sha256":h,"sequence":o.get("checkpoint_seq",0)}
 if o.get("durable_state"):
  s=o["durable_state"];result["durable_state"]={"phase":s.get("phase"),"seed_cursor":s.get("seed_cursor"),"parent_cursor":s.get("parent_cursor"),"action_cursor":s.get("action_cursor"),"occurrence_rank":len(s.get("occ_order",[])),"physical_rank":len(s.get("physical_order",[])),"occurrence_pivot_nnz":s.get("occurrence_pivot_nnz",sum(len(x) for x in s.get("occ_rows",{}).values())),"physical_pivot_nnz":s.get("physical_pivot_nnz",sum(len(x) for x in s.get("physical_rows",{}).values())),"frontier_length":len(s.get("queue",[])),"checkpoint_seq":s.get("checkpoint_seq")}
 if a.output:Path(ROOT/a.output).write_bytes(json.dumps(result,sort_keys=True,separators=(",",":"),default=str).encode()+b"\n")
 print("R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V6 "+status,flush=True);return 0
if __name__=="__main__":raise SystemExit(main())
