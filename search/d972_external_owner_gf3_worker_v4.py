"""External-owner v4 client and Python-owned durable transcript.

The C process is intentionally ephemeral: only this module writes state.
Reference arithmetic is not selected by production APIs.
"""
from __future__ import annotations
import hashlib, json, os, struct, subprocess
from pathlib import Path
from typing import Iterable

MAGIC=b"EOW4"; VERSION=4; MAX_RANK=4095; RESP=struct.Struct("<4sBBHQQQQQQQ")
class NotReady(RuntimeError):pass
class ProtocolError(ValueError):pass
def packed(value,n):
    try:v=memoryview(value).cast("B")
    except (TypeError,ValueError) as e:raise ProtocolError("packed_type") from e
    if v.ndim!=1 or v.nbytes!=n or any(x>80 for x in v):raise ProtocolError("packed_row")
    return v
def pair_code(pivot,coeff,rank_cap):
    if not 0<=pivot<rank_cap or coeff not in (1,2):raise ProtocolError("pair")
    return struct.pack("<H",2*pivot+coeff-1)
def decode_pairs(data,rank_cap):
    if len(data)%2:raise ProtocolError("pair_bytes")
    out=[]
    for i in range(0,len(data),2):
        x=struct.unpack_from("<H",data,i)[0];p,c=divmod(x,2);c+=1
        if p>=rank_cap or c not in (1,2):raise ProtocolError("pair")
        out.append((p,c))
    return out
class OwnerService:
    def __init__(self,exe,*,width,rank_cap,offer_cap,byte_cap,companion_width=0,session=0):
        if not Path(exe).is_file():raise NotReady("compiled_worker_missing")
        if not 0<rank_cap<MAX_RANK+1:raise ProtocolError("rank_cap")
        self.p=width//4;self.cp=companion_width//4 if companion_width else 0
        self.proc=subprocess.Popen([str(exe),"--serve","--width",str(width),"--rank-cap",str(rank_cap),"--offer-cap",str(offer_cap),"--byte-cap",str(byte_cap),"--session",str(session)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=None)
    def offer(self,row_id,row,companion=None):
        a=packed(row,self.p);g=packed(companion,self.cp) if self.cp else memoryview(b"")
        if type(row_id) is not int or not 0<=row_id<1<<64:raise ProtocolError("id")
        self.proc.stdin.write(b"\x01"+struct.pack("<Q",row_id)+a.tobytes()+g.tobytes());self.proc.stdin.flush()
        h=self.proc.stdout.read(RESP.size)
        if len(h)!=RESP.size:raise ProtocolError("response_eof")
        magic,status,flags,pad,rid,pivot,lead,lc,scale,n,clen=RESP.unpack(h)
        if magic!=b"EWR4" or pad or flags or rid!=row_id or status not in range(5):raise ProtocolError("response_header")
        raw=self.proc.stdout.read(2*n+clen)
        if len(raw)!=2*n+clen:raise ProtocolError("response_length")
        q=decode_pairs(raw[:2*n],MAX_RANK);out={"status":("DEPENDENT","ACCEPTED","UNKNOWN_RESOURCE","MALFORMED","FATAL")[status],"row_id":rid,"reductions":q}
        if status==1:out.update(pivot=pivot,lead=lead,leading_coefficient=lc,scale=scale,normalized=raw[2*n:])
        elif status==0 and clen:out["companion_remainder"]=raw[2*n:]
        return out
    def stats(self):
        self.proc.stdin.write(b"\x02");self.proc.stdin.flush();h=self.proc.stdout.read(RESP.size)
        if len(h)!=RESP.size or h[:4]!=b"EWR4" or h[4]!=5:raise ProtocolError("stats")
        return {"generation":struct.unpack_from("<Q",h,16)[0],"offers":struct.unpack_from("<Q",h,24)[0],"accepted":struct.unpack_from("<Q",h,32)[0]}
    def close(self):
        self.proc.stdin.write(b"\x03");self.proc.stdin.flush();h=self.proc.stdout.read(RESP.size);rc=self.proc.wait()
        if len(h)!=RESP.size or h[4]!=5 or rc!=0:raise ProtocolError("close")
class DurableOwner:
    """Python durable owner; every append is provisional until checkpoint."""
    def __init__(self,directory,*,width,rank_cap,offer_cap,byte_cap,companion_width=0,session=0):
        if not 0<rank_cap<=3027 or rank_cap>=4096:raise ProtocolError("rank_cap")
        self.d=Path(directory);self.d.mkdir(parents=True,exist_ok=True);self.p=width//4;self.cp=companion_width//4 if companion_width else 0;self.session=session;self.width=width;self.rank_cap=rank_cap;self.offer_cap=offer_cap;self.byte_cap=byte_cap;self.generation=0
        for n in ("basis.bin","leads.bin","transcript.bin","offsets.bin")+(("companion.bin",) if self.cp else ()): (self.d/n).touch(exist_ok=True)
        if not (self.d/"offsets.bin").stat().st_size:(self.d/"offsets.bin").write_bytes(struct.pack("<Q",0))
    def append(self,result,raw_id,*,companion_row=None):
        if result.get("row_id")!=raw_id or result.get("status") not in ("DEPENDENT","ACCEPTED"):raise ProtocolError("result_binding")
        q=result["reductions"];payload=struct.pack("<QBH",raw_id,result["status"]=="ACCEPTED",len(q))+b"".join(pair_code(p,c,self.rank_cap) for p,c in q)
        if result["status"]=="ACCEPTED":payload+=struct.pack("<4Q",result["pivot"],result["lead"],result["leading_coefficient"],result["scale"])+result["normalized"]
        t=self.d/"transcript.bin";off=self.d/"offsets.bin";end=t.stat().st_size
        if end+len(payload)+8>self.byte_cap:raise ProtocolError("UNKNOWN_RESOURCE")
        with t.open("ab") as f:f.write(payload)
        with off.open("ab") as f:f.write(struct.pack("<Q",end+len(payload)))
        if result["status"]=="ACCEPTED":
            with (self.d/"basis.bin").open("ab") as f:f.write(result["normalized"][:self.p])
            with (self.d/"leads.bin").open("ab") as f:f.write(struct.pack("<QQ",result["lead"],raw_id))
        if self.cp and companion_row is not None and result["status"]=="ACCEPTED":
            with (self.d/"companion.bin").open("ab") as f:f.write(result["normalized"][self.p:self.p+self.cp])
    def checkpoint(self):
        self.generation+=1;files=["basis.bin","leads.bin","transcript.bin","offsets.bin"]+(["companion.bin"] if self.cp else []);lengths=[];digests=[]
        for n in files:
            x=(self.d/n).read_bytes();lengths.append(len(x));digests.append(hashlib.sha256(x).hexdigest())
        m={"version":VERSION,"schema":"external-owner-v4","session":self.session,"width":self.width,"companion_width":self.cp*4,"rank_cap":self.rank_cap,"offer_cap":self.offer_cap,"byte_cap":self.byte_cap,"generation":self.generation,"lengths":lengths,"sha256":digests}
        tmp=self.d/"manifest.tmp";tmp.write_text(json.dumps(m,separators=(",",":")));os.replace(tmp,self.d/"manifest.json");return m
