"""External-owner GF(3) v9 client and durable owner."""
from __future__ import annotations
import argparse, hashlib, json, os, queue, struct, subprocess, threading, time
from pathlib import Path

HEADER = struct.Struct("<4sBBBB10Q")
REC_HEADER = struct.Struct("<4sBBH6Q")
MAGIC_REQ, MAGIC_RESP, REC_MAGIC = b"EOR9", b"EOW9", b"EOT9"
VERSION, SCHEMA = 9, "external-owner-v9"
MAX_WIDTH, MAX_COMPANION_WIDTH, MAX_RANK = 36288, 48384, 4095
DEPENDENT, ACCEPTED, UNKNOWN_RESOURCE, MALFORMED, FATAL, STATS, CLOSED = range(7)

class ProtocolError(ValueError): pass
class NotReady(RuntimeError): pass
def _write_file_exact(path,data):
    with Path(path).open("wb") as f:
        done=0
        while done<len(data):
            n=f.write(data[done:])
            if not n: raise ProtocolError("short_file_write")
            done+=n
        f.flush(); os.fsync(f.fileno())

def packed(value, size):
    try: view = memoryview(value).cast("B")
    except (TypeError, ValueError) as exc: raise ProtocolError("packed_type") from exc
    if view.ndim != 1 or view.nbytes != size or any(x > 80 for x in view): raise ProtocolError("packed_row")
    return view
def pair_code(pivot, coefficient, rank_cap):
    if type(pivot) is not int or not 0 <= pivot < rank_cap or coefficient not in (1,2): raise ProtocolError("pair")
    return struct.pack("<H",2*pivot+coefficient-1)
def decode_pairs(data, rank_cap):
    if len(data)&1: raise ProtocolError("pair_bytes")
    out=[]
    for off in range(0,len(data),2):
        code=struct.unpack_from("<H",data,off)[0]; pivot,rem=divmod(code,2)
        if pivot>=rank_cap or rem not in (0,1): raise ProtocolError("pair")
        out.append((pivot,rem+1))
    return out
def first_lead(row,width):
    for t in range(width):
        if (row[t//4]//(3**(t%4)))%3: return t
    return width
def lead_coefficient(row,lead):
    if type(lead) is not int or lead<0: raise ProtocolError("lead")
    return (row[lead//4]//(3**(lead%4)))%3
def _u64(value,name):
    if type(value) is not int or not 0<=value<1<<64: raise ProtocolError(name)
    return value
def _product(a,b,name):
    if type(a) is not int or type(b) is not int or a<0 or b<0 or a*b>=1<<64: raise ProtocolError(name)
    return a*b

class OwnerSession:
    def __init__(self,exe,directory,*,width,rank_cap,offer_cap,byte_cap,companion_width=0,session=0,parent_id=0,input_id=0):
        if type(width) is not int or not 0<width<=MAX_WIDTH or width%4 or type(companion_width) is not int or not 0<=companion_width<=MAX_COMPANION_WIDTH or companion_width%4: raise ProtocolError("width")
        if type(rank_cap) is not int or not 0<rank_cap<=MAX_RANK or type(offer_cap) is not int or not 0<offer_cap<1<<64 or type(byte_cap) is not int or not 0<byte_cap<1<<64: raise ProtocolError("caps")
        self.exe,self.d=Path(exe),Path(directory)
        if not self.exe.is_file(): raise NotReady("compiled_worker_missing")
        self.width,self.companion_width=width,companion_width; self.p,self.cp=width//4,companion_width//4
        self.rank_cap,self.offer_cap,self.byte_cap=rank_cap,offer_cap,byte_cap
        self.session,self.parent_id,self.input_id=(_u64(session,"session"),_u64(parent_id,"parent_id"),_u64(input_id,"input_id"))
        self.d.mkdir(parents=True,exist_ok=True); self.manifest_path=self.d/"manifest.json"
        self.names=["basis.bin"]+(["companion.bin"] if self.cp else [])+["transcript.bin","offsets.bin","leads.bin"]
        self._paths={n:self.d/n for n in self.names}; self._digest={}; self._lengths={}
        self.generation=self.offers=self.accepted=self.logical_bytes=self.last_id=0; self._accepted_ids=[]
        if self.manifest_path.exists(): self._resume_manifest()
        else: self._fresh_state()
        self._open_streams(); self._launch(); self._stats_check()
    def _fresh_state(self):
        for p in self._paths.values():
            if p.exists() and p.stat().st_size: raise ProtocolError("unmanifested_state")
            p.touch()
        _write_file_exact(self._paths["offsets.bin"],struct.pack("<Q",0))
        for p in self._paths.values():
            with p.open("ab") as f: f.flush(); os.fsync(f.fileno())
        self._lengths={n:self._paths[n].stat().st_size for n in self.names}; self._digest={n:self._digest_prefix(self._paths[n],self._lengths[n]) for n in self.names}; self.logical_bytes=sum(self._lengths.values())
        if self.logical_bytes>self.byte_cap: raise ProtocolError("byte_cap")
        self._publish_manifest()
    def _digest_prefix(self,p,length):
        h=hashlib.sha256(); left=length
        with p.open("rb") as f:
            while left:
                b=f.read(min(1<<20,left))
                if not b: raise ProtocolError("short_committed_file")
                h.update(b); left-=len(b)
        return h
    def _resume_manifest(self):
        try: m=json.loads(self.manifest_path.read_text(encoding="utf-8"))
        except (OSError,ValueError) as exc: raise ProtocolError("invalid_manifest") from exc
        required={"version","schema","session","parent_id","input_id","width","companion_width","rank_cap","offer_cap","byte_cap","generation","offers","accepted","logical_bytes","last_id","lengths","sha256"}
        if set(m)!=required or m["version"]!=VERSION or m["schema"]!=SCHEMA: raise ProtocolError("manifest_schema")
        for k in ("session","parent_id","input_id","width","companion_width","rank_cap","offer_cap","byte_cap","generation","offers","accepted","logical_bytes","last_id"): _u64(m[k],"manifest_scalar")
        if not 0<m["width"]<=MAX_WIDTH or m["width"]%4 or m["companion_width"]>MAX_COMPANION_WIDTH or m["companion_width"]%4 or not 0<m["rank_cap"]<=MAX_RANK: raise ProtocolError("manifest_config")
        mine=(self.session,self.parent_id,self.input_id,self.width,self.companion_width,self.rank_cap,self.offer_cap,self.byte_cap); got=(m["session"],m["parent_id"],m["input_id"],m["width"],m["companion_width"],m["rank_cap"],m["offer_cap"],m["byte_cap"])
        if got!=mine or m["offers"]>self.offer_cap or m["accepted"]>self.rank_cap or m["accepted"]>m["offers"] or m["logical_bytes"]>self.byte_cap: raise ProtocolError("manifest_binding")
        if type(m["lengths"]) is not dict or type(m["sha256"]) is not dict or set(m["lengths"])!=set(self._paths) or set(m["sha256"])!=set(self._paths): raise ProtocolError("manifest_files")
        for n in self.names:
            if type(m["lengths"][n]) is not int or not 0<=m["lengths"][n]<1<<64: raise ProtocolError("manifest_length_scalar")
        if m["lengths"]["offsets.bin"] != _product(m["offers"]+1,8,"offset_count") or m["lengths"]["basis.bin"] != _product(m["accepted"],self.p,"basis_length") or m["lengths"]["leads.bin"] != _product(m["accepted"],16,"leads_length") or (self.cp and m["lengths"]["companion.bin"] != _product(m["accepted"],self.cp,"companion_length")): raise ProtocolError("state_length")
        if sum(m["lengths"].values()) != m["logical_bytes"]: raise ProtocolError("logical_bytes")
        if not all(self._paths[n].exists() and self._paths[n].stat().st_size >= m["lengths"][n] for n in self.names): raise ProtocolError("manifest_file_missing")
        with self._paths["offsets.bin"].open("rb") as f:
            raw=f.read(8)
            if len(raw)!=8 or struct.unpack("<Q",raw)[0]!=0: raise ProtocolError("offset_origin")
            previous=0
            for _ in range(m["offers"]):
                raw=f.read(8)
                if len(raw)!=8: raise ProtocolError("offset_short")
                current=struct.unpack("<Q",raw)[0]
                if current<previous or current>m["lengths"]["transcript.bin"]: raise ProtocolError("offset_order")
                previous=current
            if previous!=m["lengths"]["transcript.bin"] or f.read(1): raise ProtocolError("offset_eof")
        for n in self.names:
            ln=m["lengths"][n]
            if type(ln) is not int or not 0<=ln<1<<64 or not self._paths[n].exists() or self._paths[n].stat().st_size<ln: raise ProtocolError("manifest_length")
            h=self._digest_prefix(self._paths[n],ln)
            if h.hexdigest()!=m["sha256"][n]: raise ProtocolError("committed_corruption")
            self._digest[n],self._lengths[n]=h,ln
        self._parse_prefix(m)
        for n in self.names:
            with self._paths[n].open("r+b") as f: f.truncate(self._lengths[n])
        self.generation=m["generation"]
    def _parse_prefix(self,m):
        tlen,olen=self._lengths["transcript.bin"],self._lengths["offsets.bin"]
        if olen!=_product(m["offers"]+1,8,"offset_count"): raise ProtocolError("offset_count")
        if self._lengths["basis.bin"]!=_product(m["accepted"],self.p,"basis_length") or self._lengths["leads.bin"]!=_product(m["accepted"],16,"leads_length") or (self.cp and self._lengths["companion.bin"]!=_product(m["accepted"],self.cp,"companion_length")): raise ProtocolError("state_length")
        self.offers=self.accepted=0; self.last_id=0; self._accepted_ids=[]
        with self._paths["transcript.bin"].open("rb") as f, self._paths["offsets.bin"].open("rb") as of:
            first=of.read(8)
            if len(first)!=8 or struct.unpack("<Q",first)[0]!=0: raise ProtocolError("offset_origin")
            previous=0
            while f.tell()<tlen:
                start=f.tell(); h=f.read(REC_HEADER.size)
                if len(h)!=REC_HEADER.size: raise ProtocolError("record_header")
                magic,ver,status,res,oid,pivot,lead,lc,scale,nq=REC_HEADER.unpack(h)
                if magic!=REC_MAGIC or ver!=VERSION or res or oid==0 or (self.offers and oid<=self.last_id): raise ProtocolError("record_binding")
                if nq>self.rank_cap: raise ProtocolError("record_count")
                raw=f.read(_product(nq,2,"record_pairs"))
                if len(raw)!=2*nq: raise ProtocolError("record_count")
                pairs=decode_pairs(raw,self.rank_cap)
                if any(p>=self.accepted for p,_ in pairs): raise ProtocolError("future_pivot")
                end_raw=of.read(8)
                if len(end_raw)!=8: raise ProtocolError("offset_short")
                current=struct.unpack("<Q",end_raw)[0]
                if start!=previous or current<previous or current!=f.tell() or current>tlen: raise ProtocolError("record_offset_binding")
                previous=current
                if status==DEPENDENT:
                    if any((pivot,lead,lc,scale)): raise ProtocolError("dependent_meta")
                elif status==ACCEPTED:
                    if pivot!=self.accepted or not 0<=lead<self.width or lc not in (1,2) or scale!=lc: raise ProtocolError("accepted_meta")
                    with self._paths["basis.bin"].open("rb") as bf:
                        bf.seek(_product(pivot,self.p,"basis_seek")); row=bf.read(self.p)
                    if len(row)!=self.p or first_lead(row,self.width)!=lead or lead_coefficient(row,lead)!=1: raise ProtocolError("basis_binding")
                    if self.cp:
                        with self._paths["companion.bin"].open("rb") as cf: cf.seek(_product(pivot,self.cp,"companion_seek")); companion=cf.read(self.cp)
                        if len(companion)!=self.cp or any(x>80 for x in companion): raise ProtocolError("companion_binding")
                    with self._paths["leads.bin"].open("rb") as lf:
                        lf.seek(_product(pivot,16,"lead_seek")); pair=lf.read(16)
                    if len(pair)!=16 or struct.unpack("<QQ",pair)!=(lead,oid): raise ProtocolError("lead_binding")
                    self._accepted_ids.append(oid); self.accepted+=1
                else: raise ProtocolError("record_status")
                self.offers+=1; self.last_id=oid
            tail=of.read(8)
            if len(tail)!=0 or previous!=tlen: raise ProtocolError("offset_eof")
        if (self.offers,self.accepted,self.last_id)!=(m["offers"],m["accepted"],m["last_id"]): raise ProtocolError("record_counts")
        self.logical_bytes=sum(self._lengths.values())
        if self.logical_bytes!=m["logical_bytes"]: raise ProtocolError("logical_bytes")
    def _open_streams(self): self._streams={n:self._paths[n].open("ab") for n in self.names}
    def _launch(self):
        a=[str(self.exe),"--serve","--width",str(self.width),"--companion-width",str(self.companion_width),"--rank-cap",str(self.rank_cap),"--offer-cap",str(self.offer_cap),"--byte-cap",str(self.byte_cap),"--session",str(self.session),"--committed-offers",str(self.offers),"--committed-accepted",str(self.accepted),"--logical-bytes",str(self.logical_bytes),"--basis",str(self._paths["basis.bin"]),"--leads",str(self._paths["leads.bin"])]
        if self.cp: a += ["--companion",str(self._paths["companion.bin"])]
        self.proc=subprocess.Popen(a,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=None); self._pump_queue=queue.Queue(); self._pump_buffer=bytearray(); self._poisoned=False
        def pump():
            try:
                while True:
                    chunk=self.proc.stdout.read(65536)
                    if not chunk: self._pump_queue.put(None); return
                    self._pump_queue.put(chunk)
            except BaseException as exc: self._pump_queue.put(exc)
        self._pump_thread=threading.Thread(target=pump,daemon=True); self._pump_thread.start()
    def _read_exact(self,n,deadline=None):
        end=None if deadline is None else time.monotonic()+deadline
        while len(self._pump_buffer)<n:
            try: item=self._pump_queue.get(timeout=None if end is None else max(0,end-time.monotonic()))
            except queue.Empty as exc: self._poison(); raise ProtocolError("response_deadline") from exc
            if item is None or isinstance(item,BaseException): self._poison(); raise ProtocolError("service_eof")
            self._pump_buffer.extend(item)
        data=bytes(self._pump_buffer[:n]); del self._pump_buffer[:n]; return data
    def _poison(self):
        if self._poisoned:return
        self._poisoned=True
        if self.proc.poll() is None:self.proc.kill()
        try:self.proc.stdin.close()
        except Exception:pass
        self._pump_thread.join(timeout=2)
    def _request(self,op,oid=0,row=None,companion=None):
        pn,cn=(self.p,self.cp) if op==1 else (0,0); payload=(row.tobytes() if row is not None else b"")+(companion.tobytes() if companion is not None else b"")
        if len(payload)!=pn+cn: raise ProtocolError("request_length")
        wire=HEADER.pack(MAGIC_REQ,VERSION,op,0,0,oid,self.offers,self.accepted,0,0,0,0,0,pn,cn); assert len(wire)==88
        data=wire+payload; done=0
        while done<len(data):
            n=self.proc.stdin.write(data[done:])
            if not n:self._poison(); raise ProtocolError("short_request_write")
            done+=n
        self.proc.stdin.flush(); magic,ver,status,flags,res,*v=HEADER.unpack(self._read_exact(88))
        if (magic,ver,flags,res)!=(MAGIC_RESP,VERSION,0,0): raise ProtocolError("response_header")
        rid,offers,accepted,pivot,lead,lc,scale,nq,pn,cn=v
        if rid!=oid or offers<self.offers or accepted<self.accepted or status not in range(7): raise ProtocolError("response_counts")
        if status in (UNKNOWN_RESOURCE,MALFORMED,FATAL) and (offers!=self.offers or accepted!=self.accepted or any((pivot,lead,lc,scale,nq,pn,cn))): raise ProtocolError("terminal_fields")
        if status in (STATS,CLOSED) and (rid!=0 or any((pivot,lead,lc,scale,nq,pn,cn))): raise ProtocolError("control_fields")
        if nq>self.rank_cap or pn>self.p or cn>self.cp: raise ProtocolError("response_length_bound")
        if status==DEPENDENT and (pn!=0 or cn!=self.cp): raise ProtocolError("dependent_lengths")
        if status==ACCEPTED and (pn!=self.p or cn!=self.cp): raise ProtocolError("accepted_lengths")
        raw=self._read_exact(2*nq+pn+cn)
        if any(x>80 for x in raw[2*nq:]): raise ProtocolError("packed_response")
        return status,rid,offers,accepted,pivot,lead,lc,scale,decode_pairs(raw[:2*nq],self.rank_cap),raw[2*nq:2*nq+pn],raw[2*nq+pn:]
    def offer(self,row_id,row,companion=None):
        if self.proc.poll() is not None: raise NotReady("service_stopped")
        row=packed(row,self.p); companion=packed(companion,self.cp) if self.cp else (None if companion is None else (_ for _ in ()).throw(ProtocolError("unexpected_companion"))); row_id=_u64(row_id,"row_id")
        if row_id==0 or (self.offers and row_id<=self.last_id): raise ProtocolError("id_chronology")
        old_o,old_a=self.offers,self.accepted; status,rid,offers,accepted,pivot,lead,lc,scale,pairs,primary,comp=self._request(1,row_id,row,companion)
        if status==UNKNOWN_RESOURCE: return {"status":"UNKNOWN_RESOURCE","row_id":rid,"reductions":pairs}
        if status in (MALFORMED,FATAL) or status not in (DEPENDENT,ACCEPTED) or offers!=old_o+1 or accepted not in (old_a,old_a+1): raise ProtocolError("offer_result")
        if any(p>=old_a for p,_ in pairs): raise ProtocolError("future_pivot")
        if status==DEPENDENT:
            if any((pivot,lead,lc,scale)) or accepted!=old_a or primary or len(comp)!=self.cp: raise ProtocolError("dependent_payload")
        elif accepted!=old_a+1 or pivot!=old_a or not 0<=lead<self.width or len(primary)!=self.p or len(comp)!=self.cp or lc not in (1,2) or scale!=lc or first_lead(primary,self.width)!=lead or lead_coefficient(primary,lead)!=1: raise ProtocolError("accepted_payload")
        charge=56+2*len(pairs)+8+(self.p+self.cp+16 if status==ACCEPTED else 0)
        if old_o>=self.offer_cap or self.logical_bytes+charge>self.byte_cap: raise ProtocolError("local_cap_mismatch")
        self._append_record(status,rid,pivot,lead,lc,scale,pairs,primary,comp,charge); out={"status":status,"row_id":rid,"reductions":pairs,"pivot":pivot,"lead":lead,"leading_coefficient":lc,"scale":scale,"normalized":primary,"companion":comp}; return out
    def _write(self,name,data):
        if data:
            done=0
            while done<len(data):
                n=self._streams[name].write(data[done:])
                if not n: raise ProtocolError("short_durable_write")
                done+=n
            self._streams[name].flush(); self._digest[name].update(data); self._lengths[name]+=len(data)
    def _append_record(self,status,oid,pivot,lead,lc,scale,pairs,primary,comp,charge):
        before=sum(self._lengths.values()); rec=REC_HEADER.pack(REC_MAGIC,VERSION,status,0,oid,pivot if status==ACCEPTED else 0,lead if status==ACCEPTED else 0,lc if status==ACCEPTED else 0,scale if status==ACCEPTED else 0,len(pairs))+b"".join(pair_code(p,c,self.rank_cap) for p,c in pairs)
        self._write("transcript.bin",rec); self._write("offsets.bin",struct.pack("<Q",self._lengths["transcript.bin"]))
        if status==ACCEPTED: self._write("basis.bin",primary); self._write("companion.bin",comp) if self.cp else None; self._write("leads.bin",struct.pack("<QQ",lead,oid)); self._accepted_ids.append(oid)
        self.offers+=1; self.last_id=oid; self.accepted+=status==ACCEPTED; self.logical_bytes=sum(self._lengths.values())
        if self.logical_bytes!=before+charge: raise ProtocolError("byte_charge")
    def _stats_check(self):
        x=self._request(2)
        if x[0]!=STATS or x[1]!=0 or x[2]!=self.offers or x[3]!=self.accepted: raise ProtocolError("stats_binding")
    def checkpoint(self):
        self._stats_check()
        for f in self._streams.values(): f.flush(); os.fsync(f.fileno())
        self.generation+=1; self._publish_manifest(); return self.generation
    def _manifest(self): return {"version":VERSION,"schema":SCHEMA,"session":self.session,"parent_id":self.parent_id,"input_id":self.input_id,"width":self.width,"companion_width":self.companion_width,"rank_cap":self.rank_cap,"offer_cap":self.offer_cap,"byte_cap":self.byte_cap,"generation":self.generation,"offers":self.offers,"accepted":self.accepted,"logical_bytes":self.logical_bytes,"last_id":self.last_id,"lengths":self._lengths.copy(),"sha256":{n:self._digest[n].copy().hexdigest() for n in self.names}}
    def _publish_manifest(self):
        data=json.dumps(self._manifest(),sort_keys=True,separators=(",",":")).encode(); tmp=self.d/"manifest.tmp"
        _write_file_exact(tmp,data)
        os.replace(tmp,self.manifest_path)
        if os.name!="nt":
            fd=os.open(self.d,os.O_RDONLY)
            try: os.fsync(fd)
            finally: os.close(fd)
    def cursor(self,origin_count,actor_order=(0,1,2,3)):
        if type(origin_count) is not int or origin_count<0 or tuple(actor_order)!=(0,1,2,3): raise ProtocolError("cursor_args")
        complete=self.offers>=origin_count
        if not complete: index=actor=next_pivot=next_source_id=None; exhausted=False
        else:
            index,actor=divmod(self.offers-origin_count,4); next_pivot=index if index<len(self._accepted_ids) else None; next_source_id=self._accepted_ids[index] if index<len(self._accepted_ids) else None; exhausted=index>=len(self._accepted_ids)
        next_id=None if self.last_id==(1<<64)-1 else self.last_id+1
        if exhausted: next_pivot=next_source_id=actor=next_id=None
        return {"accepted_ids":tuple(self._accepted_ids),"origins_complete":complete,"next_pivot":next_pivot,"next_source_id":next_source_id,"next_actor_index":actor,"next_id":next_id,"fifo_exhausted":exhausted}
    def finalize(self,origin_count):
        result=self.cursor(origin_count)
        if not result["origins_complete"] or self.offers!=origin_count+4*self.accepted or not result["fifo_exhausted"]: raise ProtocolError("finalize_incomplete")
        self._stats_check(); closed=self._request(3)
        if closed[0]!=CLOSED or closed[1:8]!=(0,self.offers,self.accepted,0,0,0,0) or closed[8] or closed[9] or closed[10]: raise ProtocolError("closed_binding")
        try: self._read_exact(1,deadline=2)
        except ProtocolError as exc:
            if str(exc)!="service_eof": raise
        for f in self._streams.values(): f.flush(); f.close()
        self.proc.stdin.close(); code=self.proc.wait(timeout=5)
        if code!=0: raise ProtocolError("service_exit")
        self._pump_thread.join(timeout=2); return result

def load_campaign(path):
    try: m=json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError,ValueError) as exc: raise ProtocolError("campaign") from exc
    if (m.get("width"),m.get("companion_width"),m.get("origin_count"))!=(8,8,4): raise ProtocolError("campaign_header")
    out=[]
    for item in m.get("offers",[]):
        p,c=bytes.fromhex(item["primary"]),bytes.fromhex(item["companion"])
        if len(p)!=2 or len(c)!=2: raise ProtocolError("campaign_length")
        out.append((item["id"],p,c))
    if [x[0] for x in out]!=list(range(1,17)): raise ProtocolError("campaign_ids")
    return m,out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--fixture",action="store_true"); ap.add_argument("--campaign",required=True); ap.add_argument("--exe",required=True); ap.add_argument("--directory",required=True); ap.add_argument("--kill-after",type=int,default=-1); ap.add_argument("--rank-cap",type=int,default=8); ap.add_argument("--offer-cap",type=int,default=64); ap.add_argument("--byte-cap",type=int,default=1<<20); a=ap.parse_args(); campaign,offers=load_campaign(a.campaign)
    s=OwnerSession(a.exe,a.directory,width=campaign["width"],companion_width=campaign["companion_width"],rank_cap=a.rank_cap,offer_cap=a.offer_cap,byte_cap=a.byte_cap,session=17)
    for i,(oid,row,comp) in enumerate(offers[s.offers:],s.offers+1):
        s.offer(oid,row,comp)
        if a.kill_after==i: os.kill(s.proc.pid,9); return 137
        if i%4==0: s.checkpoint()
    print(json.dumps({"cursor":s.cursor(campaign["origin_count"]),"finalize":s.finalize(campaign["origin_count"])},sort_keys=True,default=list)); return 0
if __name__=="__main__": raise SystemExit(main())
