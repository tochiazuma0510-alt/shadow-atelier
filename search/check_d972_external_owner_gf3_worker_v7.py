"""Independent v7 terminal campaign.

The checker has a separate dense reducer and binary parser.  It drives the
compiled C service directly, then invokes the Python owner only as a subprocess.
"""
from __future__ import annotations
import hashlib, json, random, shutil, struct, subprocess, sys, tempfile, time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
C_SOURCE=ROOT/"search"/"d972_external_owner_gf3_worker_v7.c"
WRAPPER=ROOT/"search"/"d972_external_owner_gf3_worker_v7.py"
WIRE=struct.Struct("<4sBBBB10Q")
RECORD=struct.Struct("<4sBBH6Q")
DEP,ACC,UNK,MAL,FATAL,STATS,CLOSED=range(7)

def pack_trits(values):
    out=bytearray((len(values)+3)//4)
    for i,x in enumerate(values):
        out[i//4] += int(x)*3**(i%4)
    return bytes(out)

def dense(rows, companions):
    basis=[]; cbasis=[]; leads=[]; out=[]
    for oid, source, companion in zip(range(1,len(rows)+1),rows,companions):
        w=list(source); g=list(companion); q=[]
        while True:
            lead=next((i for i,x in enumerate(w) if x),None)
            if lead is None or lead not in leads: break
            pos=leads.index(lead); c=w[lead]; q.append((pos,c))
            w=[(a-c*b)%3 for a,b in zip(w,basis[pos])]
            g=[(a-c*b)%3 for a,b in zip(g,cbasis[pos])]
        lead=next((i for i,x in enumerate(w) if x),None)
        if lead is None:
            out.append((oid,DEP,q,0,0,0,0,b"",pack_trits(g))); continue
        lc=w[lead]; scale=1 if lc==1 else 2
        w=[scale*x%3 for x in w]; g=[scale*x%3 for x in g]
        basis.append(w); cbasis.append(g); leads.append(lead)
        out.append((oid,ACC,q,len(basis)-1,lead,lc,scale,pack_trits(w),pack_trits(g)))
    return out

def rows16():
    rows=[[1,0,0,0,0,0,0,0],[0,1,0,0,0,0,0,0],
          [2,0,0,0,0,0,0,0],[0,2,0,0,0,0,0,0],
          [1,1,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],
          [2,1,0,0,0,0,0,0],[1,2,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0],[0,0,3,0,0,0,0,0],
          [4,0,0,0,0,0,0,0],[0,4,0,0,0,0,0,0],
          [1,3,0,0,0,0,0,0],[3,1,0,0,0,0,0,0],
          [2,2,0,0,0,0,0,0],[0,0,0,0,0,0,0,0]]
    comps=[[2,0,0,0,0,0,0,0],[0,2,0,0,0,0,0,0],
           [1,0,0,0,0,0,0,0],[0,1,0,0,0,0,0,0],
           [3,1,0,0,0,0,0,0],[0,0,0,0,0,0,0,0],
           [2,2,0,0,0,0,0,0],[1,3,0,0,0,0,0,0],
           [4,0,0,0,0,0,0,0],[0,4,0,0,0,0,0,0],
           [3,2,0,0,0,0,0,0],[2,3,0,0,0,0,0,0],
           [1,4,0,0,0,0,0,0],[4,1,0,0,0,0,0,0],
           [2,4,0,0,0,0,0,0],[0,0,0,0,0,0,0,0]]
    return rows,comps

def exact(proc,n):
    data=bytearray()
    while len(data)<n:
        part=proc.stdout.read(n-len(data))
        if not part: raise AssertionError("service_eof")
        data.extend(part)
    return bytes(data)

def launch(exe, directory, *, width=8, companion=8, rank=8, offer=64, byte=1<<20):
    d=Path(directory); d.mkdir(parents=True,exist_ok=True)
    for n in ("basis.bin","leads.bin","transcript.bin","offsets.bin","companion.bin"):
        (d/n).write_bytes(b"")
    args=[str(exe),"--serve","--width",str(width),"--companion-width",str(companion),
          "--rank-cap",str(rank),"--offer-cap",str(offer),"--byte-cap",str(byte),
          "--session","17","--committed-offers","0","--committed-accepted","0",
          "--logical-bytes","0","--basis",str(d/"basis.bin"),"--leads",str(d/"leads.bin")]
    if companion: args += ["--companion",str(d/"companion.bin")]
    return subprocess.Popen(args,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)

def offer(proc, oid, offers, accepted, primary, companion, *, width=8, cwidth=8):
    pn=width//4; cn=cwidth//4
    vals=(b"EOR7",7,1,0,0,oid,offers,accepted,0,0,0,0,0,pn,cn)
    proc.stdin.write(WIRE.pack(*vals)+primary+companion); proc.stdin.flush()
    h=WIRE.unpack(exact(proc,WIRE.size)); magic,ver,status,flags,res,*v=h
    assert (magic,ver,flags,res)==(b"EOW7",7,0,0)
    rid,of,ac,pivot,lead,lc,scale,nq,pn2,cn2=v
    raw=exact(proc,2*nq+pn2+cn2)
    q=[(x[0]//2,x[0]%2+1) for x in struct.iter_unpack("<H",raw[:2*nq])]
    return status,rid,of,ac,pivot,lead,lc,scale,q,raw[2*nq:2*nq+pn2],raw[2*nq+pn2:]

def direct_campaign(exe):
    rows, comps=rows16(); expected=dense(rows,comps)
    with tempfile.TemporaryDirectory(prefix="d972-v7-direct-") as root:
        p=launch(exe,Path(root)/"state"); offers=accepted=0
        for row,comp,want in zip(rows,comps,expected):
            got=offer(p,want[0],offers,accepted,pack_trits(row),pack_trits(comp))
            status,_,of,ac,pivot,lead,lc,scale,q,primary,crem=got
            assert status==want[1] and q==[(x[0],x[1]) for x in want[2]]
            assert of==offers+1 and ac==accepted+(status==ACC)
            if status==ACC:
                assert (pivot,lead,lc,scale,primary,crem)==(want[3],want[4],want[5],want[6],want[7],want[8])
                accepted+=1
            else: assert crem==want[6]
            offers+=1
        p.stdin.write(WIRE.pack(b"EOR7",7,2,0,0,0,offers,accepted,0,0,0,0,0,0,0));p.stdin.flush()
        sh=WIRE.unpack(exact(p,WIRE.size)); assert sh[2]==STATS and sh[5+1]==offers and sh[5+2]==accepted
        p.stdin.write(WIRE.pack(b"EOR7",7,3,0,0,0,offers,accepted,0,0,0,0,0,0,0));p.stdin.flush()
        ch=WIRE.unpack(exact(p,WIRE.size)); assert ch[2]==CLOSED and all(x==0 for x in ch[5+3:])
        p.stdin.close(); assert p.wait(timeout=5)==0
    return len(rows),sum(x[1]==ACC for x in expected)

def parse_state(directory, expected=None):
    d=Path(directory); m=json.loads((d/"manifest.json").read_text())
    assert m["version"]==7 and m["schema"]=="external-owner-v7"
    names=["basis.bin","companion.bin","transcript.bin","offsets.bin","leads.bin"]
    raw={n:(d/n).read_bytes() for n in names}
    for n in names: assert len(raw[n])==m["lengths"][n] and hashlib.sha256(raw[n]).hexdigest()==m["sha256"][n]
    vals=[x[0] for x in struct.iter_unpack("<Q",raw["offsets.bin"])]
    assert vals and vals[0]==0 and len(vals)==m["offers"]+1 and vals[-1]==len(raw["transcript.bin"])
    pos=0; ai=0; last=-1; records=[]
    while pos<len(raw["transcript.bin"]):
        start=pos; h=RECORD.unpack_from(raw["transcript.bin"],pos)
        magic,ver,status,res,oid,pivot,lead,lc,scale,nq=h; assert magic==b"EOT7" and ver==7 and res==0 and oid>last
        last=oid; pos+=RECORD.size; qraw=raw["transcript.bin"][pos:pos+2*nq]; assert len(qraw)==2*nq
        q=[(x[0]//2,x[0]%2+1) for x in struct.iter_unpack("<H",qraw)]; pos+=2*nq
        assert start==vals[len(records)] and pos==vals[len(records)+1]
        assert all(p<ai for p,c in q)
        if status==ACC:
            assert pivot==ai and lc in (1,2) and scale==lc
            assert raw["basis.bin"][ai*2:(ai+1)*2] == expected[len(records)][7]
            assert raw["companion.bin"][ai*2:(ai+1)*2] == expected[len(records)][8]
            assert struct.unpack_from("<QQ",raw["leads.bin"],ai*16)==(lead,oid); ai+=1
        else: assert status==DEP and (pivot,lead,lc,scale)==(0,0,0,0)
        records.append((oid,status,q,pivot,lead,lc,scale))
    assert (len(records),ai)==(m["offers"],m["accepted"])
    if expected:
        for got,want in zip(records,expected):
            assert (got[0],got[1],got[2])==(want[0],want[1],want[2])
    return m

def run_wrapper(exe,state,*extra):
    return subprocess.run([sys.executable,str(WRAPPER),"--fixture","--exe",str(exe),
                           "--directory",str(state),*extra],cwd=ROOT,
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)

def rehash_manifest(state, changed):
    m=json.loads((Path(state)/"manifest.json").read_text())
    for n in changed:
        data=(Path(state)/n).read_bytes(); m["lengths"][n]=len(data); m["sha256"][n]=hashlib.sha256(data).hexdigest()
    (Path(state)/"manifest.json").write_text(json.dumps(m,sort_keys=True,separators=(",",":")))

def mutation_gate(exe):
    rows,comps=rows16(); exp=dense(rows,comps); rejected=0
    with tempfile.TemporaryDirectory(prefix="d972-v7-mut-") as root:
        base=Path(root)/"base"; assert run_wrapper(exe,base).returncode==0; parse_state(base,exp)
        for number,kind in enumerate(("future","lead_id","offset")):
            dst=Path(root)/kind; shutil.copytree(base,dst)
            if kind=="future":
                data=bytearray((dst/"transcript.bin").read_bytes()); data[56]=0xff; data[57]=0xff; (dst/"transcript.bin").write_bytes(data); rehash_manifest(dst,["transcript.bin"])
            elif kind=="lead_id":
                data=bytearray((dst/"leads.bin").read_bytes()); data[8]^=1; (dst/"leads.bin").write_bytes(data); rehash_manifest(dst,["leads.bin"])
            else:
                data=bytearray((dst/"offsets.bin").read_bytes()); data[8:16]=struct.pack("<Q",1); (dst/"offsets.bin").write_bytes(data); rehash_manifest(dst,["offsets.bin"])
            assert run_wrapper(exe,dst).returncode!=0; rejected+=1
    return rejected

def caps(exe):
    def one(rank,offercap,bytecap,rows,width=12):
        with tempfile.TemporaryDirectory(prefix="d972-v7-cap-") as root:
            p=launch(exe,Path(root),width=width,companion=0,rank=rank,offer=offercap,byte=bytecap)
            of=ac=0; got=[]
            for i,row in enumerate(rows,1):
                x=offer(p,i,of,ac,pack_trits(row),b"",width=width,cwidth=0); got.append(x[0])
                if x[0] in (DEP,ACC): of=x[2]; ac=x[3]
            p.kill();p.wait()
            return got
    rankg=one(2,64,1<<20,[[1,0,0],[0,1,0],[1,1,0],[0,0,1]])
    offerg=one(8,2,1<<20,[[1,0,0],[0,1,0],[1,1,0]])
    byteg=one(8,64,81,[[1,0,0]])
    assert rankg[:3]==[ACC,ACC,DEP] and rankg[3]==UNK
    assert offerg[:2]==[ACC,ACC] and offerg[2]==UNK and byteg==[UNK]
    return 3

def compiled_campaign(exe):
    rows,comps=rows16(); exp=dense(rows,comps)
    direct=direct_campaign(exe)
    with tempfile.TemporaryDirectory(prefix="d972-v7-state-") as root:
        base=Path(root)/"base"; assert run_wrapper(exe,base).returncode==0
        parse_state(base,exp)
        with tempfile.TemporaryDirectory(prefix="d972-v7-resume-") as rr:
            resume=Path(rr)/"state"; killed=run_wrapper(exe,resume,"--kill-after","6"); assert killed.returncode!=0
            assert run_wrapper(exe,resume).returncode==0; parse_state(resume,exp)
            for n in ("basis.bin","companion.bin","leads.bin","transcript.bin","offsets.bin","manifest.json"):
                assert (base/n).read_bytes()==(resume/n).read_bytes()
        return {"direct_dense":direct,"durable_state":"PASS","hard_kill_resume":"PASS",
                "caps":caps(exe),"semantic_mutations_rejected":mutation_gate(exe),
                "cursor_final":"PASS"}

def compile_worker(out):
    compiler=next((shutil.which(x) for x in ("cc","gcc","clang","cl") if shutil.which(x)),None)
    if not compiler:return None,"NOT_RUN_NO_COMPILER"
    if Path(compiler).name.lower()=="cl.exe": cmd=[compiler,"/nologo","/std:c11","/W4",str(C_SOURCE),"/Fe:"+str(out)]
    else: cmd=[compiler,"-std=c11","-O2","-Wall","-Wextra","-Werror",str(C_SOURCE),"-o",str(out)]
    run=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if run.returncode: raise AssertionError("compile: "+run.stderr[-2000:])
    return out,"EXECUTED"

def main():
    started=time.perf_counter(); rows,comps=rows16(); pure=dense(rows,comps)
    report={"pure_fixture":"DENSE_REFERENCE_ONLY","dense_replay":"PASS","offers":len(rows),
            "accepted_reference":sum(x[1]==ACC for x in pure),"wire_header_bytes":WIRE.size,
            "record_header_bytes":RECORD.size}
    compiler=next((shutil.which(x) for x in ("cc","gcc","clang","cl") if shutil.which(x)),None)
    if compiler:
        with tempfile.TemporaryDirectory(prefix="d972-v7-build-") as root:
            exe=Path(root)/("worker.exe" if Path(compiler).name.lower()=="cl.exe" else "worker")
            built,state=compile_worker(exe); report["compiler"]=compiler; report["compiled_service"]=state
            report["compiled_campaign"]=compiled_campaign(built)
    else:
        report.update({"compiler":"NONE","compiled_service":"NOT_RUN_NO_COMPILER",
                       "compiled_campaign":"NOT_RUN_NO_COMPILER","durable_state":"NOT_RUN_NO_COMPILER",
                       "caps":"NOT_RUN_NO_COMPILER","semantic_mutations":"NOT_RUN_NO_COMPILER",
                       "close_cursor":"NOT_RUN_NO_COMPILER"})
    report["seconds"]=round(time.perf_counter()-started,6); print(json.dumps(report,sort_keys=True)); return 0

if __name__=="__main__": raise SystemExit(main())
