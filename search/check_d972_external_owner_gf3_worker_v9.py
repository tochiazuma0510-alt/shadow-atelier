"""Bounded v9 checker; the campaign JSON is written once by this owner."""
from __future__ import annotations
import hashlib, json, shutil, struct, subprocess, sys, tempfile, time, select
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]; C_SOURCE=ROOT/"search/d972_external_owner_gf3_worker_v9.c"; WRAPPER=ROOT/"search/d972_external_owner_gf3_worker_v9.py"
WIRE=struct.Struct("<4sBBBB10Q"); RECORD=struct.Struct("<4sBBH6Q")
DEP,ACC,UNK,MAL,FATAL,STATS,CLOSED=range(7); MAX_WIDTH=36288; MAX_COMPANION_WIDTH=48384; MAX_RANK=4095

def pack_trits(v):
    if any(type(x) is not int or x not in (0,1,2) for x in v): raise AssertionError("noncanonical_trit")
    out=bytearray((len(v)+3)//4)
    for i,x in enumerate(v): out[i//4]+=x*3**(i%4)
    if any(x>80 for x in out): raise AssertionError("packed_byte")
    return bytes(out)
def campaign_rows():
    z=lambda *x:list(x)+[0]* (8-len(x))
    rows=[z(1),z(0,1),z(2),z(0,2),z(1,1),z(),z(2,1),z(1,2),z(),z(0,0,1),z(0,0,2),z(1,0,1),z(0,1,1),z(1,1,1),z(2,2,2),z()]
    comps=[z(2),z(0,2),z(1),z(0,1),z(1,1),z(0,0,1),z(2,2),z(1,2),z(2,1),z(2,1,0),z(1,1,0),z(2,2,0),z(1,2,1),z(2,1,2),z(1,1,1),z(0,0,2)]
    assert all(len(x)==8 and all(t in (0,1,2) for t in x) for x in rows+comps)
    return rows,comps
def write_campaign(path):
    rows,comps=campaign_rows(); offers=[{"id":i,"primary":pack_trits(r).hex(),"companion":pack_trits(c).hex()} for i,(r,c) in enumerate(zip(rows,comps),1)]
    m={"width":8,"companion_width":8,"origin_count":4,"offers":offers}; Path(path).write_text(json.dumps(m,sort_keys=True,separators=(",",":")),encoding="utf-8"); return m
def dense(rows,comps):
    basis=[]; cbasis=[]; leads=[]; out=[]
    for oid,(source,comp) in enumerate(zip(rows,comps),1):
        w=list(source); g=list(comp); q=[]
        while True:
            lead=next((i for i,x in enumerate(w) if x),None)
            if lead is None or lead not in leads: break
            pos=leads.index(lead); c=w[lead]; q.append((pos,c)); w=[(a-c*b)%3 for a,b in zip(w,basis[pos])]; g=[(a-c*b)%3 for a,b in zip(g,cbasis[pos])]
        lead=next((i for i,x in enumerate(w) if x),None)
        if lead is None: out.append((oid,DEP,q,0,0,0,0,b"",pack_trits(g))); continue
        lc=w[lead]; scale=1 if lc==1 else 2; w=[scale*x%3 for x in w]; g=[scale*x%3 for x in g]; basis.append(w); cbasis.append(g); leads.append(lead)
        out.append((oid,ACC,q,len(basis)-1,lead,lc,scale,pack_trits(w),pack_trits(g)))
    assert [x[0] for x in out if x[1]==ACC]==[1,2,10]
    return out
def exact(p,n,deadline=5):
    end=time.monotonic()+deadline; b=bytearray()
    while len(b)<n:
        left=end-time.monotonic()
        if left<=0 or not select.select([p.stdout],[],[],left)[0]: p.kill(); p.wait(); raise AssertionError("response_deadline")
        x=p.stdout.read(n-len(b))
        if not x: raise AssertionError("service_eof")
        b.extend(x)
    return bytes(b)
def launch(exe,d,width=8,companion=8,rank=8,offer=64,byte=1<<20):
    d=Path(d); d.mkdir(parents=True,exist_ok=True)
    for n in ("basis.bin","companion.bin","transcript.bin","offsets.bin","leads.bin"): (d/n).write_bytes(b"")
    a=[str(exe),"--serve","--width",str(width),"--companion-width",str(companion),"--rank-cap",str(rank),"--offer-cap",str(offer),"--byte-cap",str(byte),"--session","17","--committed-offers","0","--committed-accepted","0","--logical-bytes","0","--basis",str(d/"basis.bin"),"--leads",str(d/"leads.bin")]
    if companion:a += ["--companion",str(d/"companion.bin")]
    return subprocess.Popen(a,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
def wire_offer(p,oid,offers,accepted,primary,comp,width=8,cwidth=8):
    pn,cn=width//4,cwidth//4; assert len(primary)==pn and len(comp)==cn
    data=WIRE.pack(b"EOR9",9,1,0,0,oid,offers,accepted,0,0,0,0,0,pn,cn)+primary+comp; assert len(data)==88; p.stdin.write(data); p.stdin.flush()
    h=WIRE.unpack(exact(p,88)); assert h[0]==b"EOW9" and h[1]==9 and h[3]==0 and h[4]==0
    rid,of,ac,pivot,lead,lc,scale,nq,pn2,cn2=h[5:]; assert pn2<=width//4 and cn2<=cwidth//4
    raw=exact(p,2*nq+pn2+cn2); assert all(x<=80 for x in raw[2*nq:]); q=[(x[0]//2,x[0]%2+1) for x in struct.iter_unpack("<H",raw[:2*nq])]
    return h,q,raw[2*nq:2*nq+pn2],raw[2*nq+pn2:]
def direct_campaign(exe,campaign):
    rows,comps=campaign_rows(); expected=dense(rows,comps); p=launch(exe,Path(tempfile.mkdtemp(prefix="d972-v8-direct-"))); offers=accepted=0
    try:
        for want,row,comp in zip(expected,rows,comps):
            h,q,primary,crem=wire_offer(p,want[0],offers,accepted,pack_trits(row),pack_trits(comp)); status=h[2]; assert h[5]==want[0] and status==want[1] and q==want[2] and h[6]==offers+1 and h[7]==accepted+(status==ACC)
            if status==ACC: assert (h[8],h[9],h[10],h[11],primary,crem)==want[3:9]; accepted+=1
            else: assert (h[8],h[9],h[10],h[11],primary,crem)==(0,0,0,0,b"",want[8])
            offers+=1
        for op in (2,3):
            data=WIRE.pack(b"EOR9",9,op,0,0,0,offers,accepted,0,0,0,0,0,0,0); assert len(data)==88; p.stdin.write(data); p.stdin.flush(); h=WIRE.unpack(exact(p,88)); assert h[0]==b"EOW9" and h[1]==9 and h[3]==0 and h[4]==0 and h[5:]==(0,offers,accepted,0,0,0,0,0,0,0)
        assert p.wait(timeout=5)==0
    finally:
        if p.poll() is None:p.kill();p.wait()
    return {"offers":16,"accepted":3,"stats_close":"PASS"}
def parse_state(d,expected=None):
    d=Path(d); m=json.loads((d/"manifest.json").read_text()); assert (m["version"],m["schema"])==(9,"external-owner-v9")
    names=["basis.bin","companion.bin","transcript.bin","offsets.bin","leads.bin"]; raw={n:(d/n).read_bytes() for n in names}
    for n in names: assert len(raw[n])==m["lengths"][n] and hashlib.sha256(raw[n]).hexdigest()==m["sha256"][n]
    offs=[x[0] for x in struct.iter_unpack("<Q",raw["offsets.bin"])]
    assert offs[0]==0 and len(offs)==m["offers"]+1 and offs[-1]==len(raw["transcript.bin"])
    pos=ai=0; last=0; got=[]
    while pos<len(raw["transcript.bin"]):
        start=pos; h=RECORD.unpack_from(raw["transcript.bin"],pos); magic,ver,status,res,oid,pivot,lead,lc,scale,nq=h; assert (magic,ver,res)==(b"EOT9",9,0) and oid>last
        pos+=RECORD.size; qraw=raw["transcript.bin"][pos:pos+2*nq]; assert len(qraw)==2*nq; q=[(x[0]//2,x[0]%2+1) for x in struct.iter_unpack("<H",qraw)]; pos+=2*nq; assert start==offs[len(got)] and pos==offs[len(got)+1] and all(p<ai for p,c in q)
        if status==ACC:
            assert pivot==ai and lc in (1,2) and scale==lc and raw["basis.bin"][ai*2:(ai+1)*2]==expected[len(got)][7] and raw["companion.bin"][ai*2:(ai+1)*2]==expected[len(got)][8] and struct.unpack_from("<QQ",raw["leads.bin"],ai*16)==(lead,oid); ai+=1
        else: assert status==DEP and (pivot,lead,lc,scale)==(0,0,0,0)
        got.append((oid,status,q,pivot,lead,lc,scale)); last=oid
    assert (len(got),ai)==(m["offers"],m["accepted"])
    if expected:
        for a,b in zip(got,expected): assert a[:3]==b[:3]
    return m
def run_wrapper(exe,d,campaign,kill=-1):
    return subprocess.run([sys.executable,str(WRAPPER),"--fixture","--campaign",str(campaign),"--exe",str(exe),"--directory",str(d)]+([] if kill<0 else ["--kill-after",str(kill)]),cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=30)
def compile_worker(out):
    cc=next((shutil.which(x) for x in ("cc","gcc","clang","cl") if shutil.which(x)),None)
    if not cc:return None
    cmd=[cc,"/nologo","/std:c11",str(C_SOURCE),"/Fe:"+str(out)] if Path(cc).name.lower()=="cl.exe" else [cc,"-std=c11","-O2","-Wall","-Wextra","-Werror",str(C_SOURCE),"-o",str(out)]
    r=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True); assert r.returncode==0,r.stderr; return out
def cap_gate(exe):
    def run(rows,rank=8,offer=64,byte=1<<20):
        d=Path(tempfile.mkdtemp(prefix="d972-v8-cap-")); p=launch(exe,d,width=12,companion=0,rank=rank,offer=offer,byte=byte); got=[]; of=ac=0
        try:
            for i,row in enumerate(rows,1):
                h,_,_,_=wire_offer(p,i,of,ac,pack_trits(row),b"",width=12,cwidth=0); got.append(h[2])
                if h[2] in (DEP,ACC): of,ac=h[6],h[7]
        finally:
            if p.poll() is None:p.kill();p.wait()
        return got
    pad=lambda *x:list(x)+[0]*(12-len(x))
    assert run([pad(1),pad(0,1),pad(1,1),pad(0,0,1)],rank=2)[:4]==[ACC,ACC,DEP,UNK]
    assert run([pad(1),pad(0,1),pad(1,1)],offer=2)[:3]==[ACC,ACC,UNK]
    assert run([pad(1)],byte=81)==[UNK]
    return 3
def rehash(d,names):
    p=Path(d); m=json.loads((p/"manifest.json").read_text())
    for n in names: b=(p/n).read_bytes(); m["lengths"][n]=len(b); m["sha256"][n]=hashlib.sha256(b).hexdigest()
    (p/"manifest.json").write_text(json.dumps(m,sort_keys=True,separators=(",",":")))
def mutation_gate(exe,campaign):
    rows,comps=campaign_rows(); expected=dense(rows,comps); base=Path(tempfile.mkdtemp(prefix="d972-v8-mutbase-")); r=run_wrapper(exe,base,campaign); assert r.returncode==0; parse_state(base,expected); rejected=0
    for kind in ("future","lead_id","offset","basis"):
        d=Path(tempfile.mkdtemp(prefix="d972-v8-mut-")); shutil.copytree(base,d,dirs_exist_ok=True)
        if kind=="future":
            b=bytearray((d/"transcript.bin").read_bytes()); pos=0
            while pos<len(b):
                h=RECORD.unpack_from(b,pos); nq=h[-1]
                if nq:
                    b[pos+RECORD.size:pos+RECORD.size+2]=struct.pack("<H",14); break
                pos+=RECORD.size+2*nq
            else: raise AssertionError("no_reduction_record")
            (d/"transcript.bin").write_bytes(b); rehash(d,["transcript.bin"])
        elif kind=="lead_id":
            b=bytearray((d/"leads.bin").read_bytes()); b[8]^=1; (d/"leads.bin").write_bytes(b); rehash(d,["leads.bin"])
        elif kind=="offset":
            b=bytearray((d/"offsets.bin").read_bytes()); b[8:16]=struct.pack("<Q",1); (d/"offsets.bin").write_bytes(b); rehash(d,["offsets.bin"])
        else:
            b=bytearray((d/"basis.bin").read_bytes()); b[0]=0 if b[0] else 1; (d/"basis.bin").write_bytes(b); rehash(d,["basis.bin"])
        if run_wrapper(exe,d,campaign).returncode!=0: rejected+=1
    assert rejected==4; return rejected
def durable_cursor_gate(exe,campaign):
    rows,comps=campaign_rows(); expected=dense(rows,comps); base=Path(tempfile.mkdtemp(prefix="d972-v8-base-")); r=run_wrapper(exe,base,campaign); assert r.returncode==0; parse_state(base,expected); out=json.loads(r.stdout); assert set(out)=={"cursor","finalize"}; assert out["cursor"]==out["finalize"]
    expected_cursor={"accepted_ids":[1,2,10],"origins_complete":True,"next_pivot":3,"next_source_id":None,"next_actor_index":0,"next_id":17,"fifo_exhausted":True}; assert out["cursor"]==expected_cursor
    resumed=Path(tempfile.mkdtemp(prefix="d972-v8-resume-")); assert run_wrapper(exe,resumed,campaign,6).returncode!=0; manifest=json.loads((resumed/"manifest.json").read_text()); assert manifest["generation"]==1 and manifest["offers"]==4 and (resumed/"transcript.bin").stat().st_size>struct.unpack_from("<Q",(resumed/"offsets.bin").read_bytes(),32)[0]; assert run_wrapper(exe,resumed,campaign).returncode==0; parse_state(resumed,expected)
    for n in ("basis.bin","companion.bin","leads.bin","transcript.bin","offsets.bin","manifest.json"): assert (base/n).read_bytes()==(resumed/n).read_bytes()
    return {"durable_state":"PASS","hard_kill_resume":"PASS","cursor_finalize":"PASS","mutations":mutation_gate(exe,campaign),"caps":cap_gate(exe)}
def main():
    started=time.perf_counter(); rows,comps=campaign_rows(); expected=dense(rows,comps)
    report={"pure_fixture":"DENSE_REFERENCE_ONLY","dense_replay":"PASS","offers":16,"accepted_reference":3,"wire_header_bytes":WIRE.size,"record_header_bytes":RECORD.size}
    with tempfile.TemporaryDirectory(prefix="d972-v8-campaign-") as td:
        campaign=Path(td)/"campaign.json"; write_campaign(campaign); exe=Path(td)/("worker.exe" if sys.platform=="win32" else "worker"); built=compile_worker(exe)
        if not built:
            report.update({"compiler":"NONE","compiled_service":"NOT_RUN_NO_COMPILER","compiled_campaign":"NOT_RUN_NO_COMPILER","interoperability":"NOT_RUN_NO_COMPILER","durable_state":"NOT_RUN_NO_COMPILER","caps":"NOT_RUN_NO_COMPILER","semantic_mutations":"NOT_RUN_NO_COMPILER","mutation_gate":"NOT_RUN_NO_COMPILER","close_cursor":"NOT_RUN_NO_COMPILER","cursor":"NOT_RUN_NO_COMPILER"})
        else:
            report["compiler"]="available"; report["compiled_service"]="EXECUTED"; report["compiled_campaign"]=direct_campaign(built,campaign); report["interoperability"]="PASS"; report.update(durable_cursor_gate(built,campaign)); report["semantic_mutations"]=report["mutations"]; report["mutation_gate"]=report["mutations"]; report["close_cursor"]=report["cursor_finalize"]; report["cursor"]=report["cursor_finalize"]
    report["seconds"]=round(time.perf_counter()-started,6); print(json.dumps(report,sort_keys=True)); return 0
if __name__=="__main__": raise SystemExit(main())
