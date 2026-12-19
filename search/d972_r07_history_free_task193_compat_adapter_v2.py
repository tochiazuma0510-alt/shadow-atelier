#!/usr/bin/env python3
"""Dedicated A0-v18 -> task193 bridge v2 (production only).

The output is not a task186 receipt and never emits a legacy task193
terminal.  It exposes the lossless A0 word/direct-row boundary; task193
derives beta1/e1/eta_c from this boundary in its own registered owner.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, stat, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-history-free-task193-compat-adapter/v2"
A0_SCHEMA = "d972-r07-history-free-positive-fast-resume/v10"
A0_COMMON = "R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_COMMON_WORD"
A0_VERDICT_SCHEMA = A0_SCHEMA + "/verdict"
ACCEPTED = "R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_A0_REPLAY"
UNKNOWN = "UNKNOWN_INPUT"
A0_PRODUCER_PIN = ("search/d972_r07_history_free_positive_fast_resume_v18.py", 2557,
                   "55505c6b59ebc9cc61c12c0229668509a2fcf7530ca14dbd791a8b18a95c5433")
A0_CHECKER_PIN = ("crosscheck/check_d972_r07_history_free_positive_fast_resume_v18.py", 1317,
                  "83ebfe5088388f5c84bbab9e52ef28cb8888fb944fbe417cf98041bab34bfaa9")
MAX_BYTES = 512 * 1024 * 1024

class Stop(RuntimeError): pass
def need(ok, msg):
    if ok is not True: raise Stop(msg)
def canon(x): return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(x): return hashlib.sha256(canon(x)).hexdigest()
def sha_bytes(x): return hashlib.sha256(x).hexdigest()
def sealed(x):
    y=dict(x); y.pop("self_digest", None); y["self_digest"]=sha(y); return y
def check_seal(x):
    claim=x.get("self_digest"); y=dict(x); y.pop("self_digest",None)
    need(type(claim) is str and claim==sha(y), "A0 seal")

def physical(raw_path):
    p=Path(raw_path); candidate=p if p.is_absolute() else ROOT/p
    need(not candidate.is_symlink(), "physical owner")
    q=candidate.resolve(); need(str(q).startswith(str(ROOT.resolve())+os.sep), "path containment")
    need(q.is_file(), "physical owner")
    flags=os.O_RDONLY|getattr(os,"O_CLOEXEC",0)|getattr(os,"O_NOFOLLOW",0)
    fd=os.open(q,flags)
    try:
        before=os.fstat(fd); need(stat.S_ISREG(before.st_mode) and before.st_nlink==1 and 0<before.st_size<=MAX_BYTES,"physical owner")
        raw=b""
        while len(raw)<before.st_size:
            part=os.read(fd,min(1<<20,before.st_size-len(raw))); need(part,"short read"); raw+=part
        need(not os.read(fd,1),"long read"); after=os.fstat(fd)
        need((before.st_dev,before.st_ino,before.st_size,before.st_nlink,before.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_nlink,after.st_mtime_ns),"TOCTOU")
        value=json.loads(raw.decode("ascii")); need(type(value) is dict and raw==canon(value)+b"\n","canonical JSON")
        return value,raw,{"path":str(q.relative_to(ROOT)).replace("\\","/"),"bytes":len(raw),"sha256":sha_bytes(raw),"device":before.st_dev,"inode":before.st_ino,"links":before.st_nlink,"mtime_ns":before.st_mtime_ns}
    finally: os.close(fd)

def load_a0_checker():
    p=ROOT/A0_CHECKER_PIN[0]; raw=p.read_bytes(); need(len(raw)==A0_CHECKER_PIN[1] and sha_bytes(raw)==A0_CHECKER_PIN[2],"A0 checker pin")
    spec=importlib.util.spec_from_file_location("r07_a0_v18_checker_for_adapter_v2",p); need(spec and spec.loader,"A0 checker loader")
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

def sparse_digest(rows):
    payload=bytearray()
    previous=None
    for item in rows:
        need(type(item) is list and len(item)==2 and type(item[0]) is str and item[1] in (1,2),"sparse row")
        key=bytes.fromhex(item[0]); need(previous is None or previous<key,"sparse order"); previous=key
        payload.extend(len(key).to_bytes(4,"big")); payload.extend(key); payload.append(item[1])
    return sha_bytes(bytes(payload))

def validate(a0, a0raw, verdict, vraw, aid, vid):
    check_seal(a0); check_seal(verdict)
    need(a0.get("schema")==A0_SCHEMA and a0.get("status")=="COMMON_WORD" and a0.get("terminal")==A0_COMMON,"A0 COMMON")
    need(verdict.get("schema")==A0_VERDICT_SCHEMA and verdict.get("status")=="PASS" and verdict.get("terminal")==A0_COMMON,"A0 verdict")
    need(verdict.get("producer_pin")=={"path":A0_PRODUCER_PIN[0],"bytes":A0_PRODUCER_PIN[1],"sha256":A0_PRODUCER_PIN[2]},"A0 producer identity")
    physical_binding=verdict.get("receipt_physical"); need(isinstance(physical_binding,dict) and physical_binding.get("bytes")==aid["bytes"] and physical_binding.get("sha256")==aid["sha256"],"A0 physical verdict binding")
    need(verdict.get("source_snapshots")==a0.get("source_snapshots"),"source roster equality")
    checker=load_a0_checker(); sources=checker.Sources(); sources.authenticate()
    task176=checker.validate_task176_authority(sources)
    owners=checker.decode_task176_owners(sources)
    checker.validate_source_transport(a0, hash_source=True)
    source_value,source_raw=checker.read_bound_source(a0)
    runtime=checker.build_checker_light(sources); runtime["task176_receipt"]=task176; runtime["task176_owners"]=owners
    derived=checker.validate_common(runtime,a0,include_selftest=False,source_raw=source_raw)
    need(derived==verdict.get("derived"),"A0 derived canonical equality")
    c=a0.get("correction_word"); f=a0.get("corrected_word"); g=a0.get("g760")
    need(type(c) is list and type(f) is list and type(g) is list and len(g)==760,"A0 literal words")
    direct,replay=runtime["model"].direct_column([],c)
    row=checker.public_sparse(direct)
    need(replay.get("corrected_word")==f and a0.get("producer_all_seven_replay")==replay,"A0 direct replay")
    need(verdict.get("source_snapshots")==checker.Sources.public(),"known Sources.public roster")
    return c,f,g,row,replay,derived,checker.Sources.public()

def unknown(reason, aid=None, vid=None, a0=None):
    out={"schema":SCHEMA,"status":"UNKNOWN","terminal":UNKNOWN+":"+reason,
         "reason":reason,"a0_receipt":aid,"a0_verdict":vid,
         "task193_boundary":{"schema":SCHEMA+"/task193-boundary/v2",
             "owner":"search/d972_r07_second_frattini_affine_prefix_compiler_v1.py",
             "status":"DOWNSTREAM_DERIVATION_REQUIRED",
             "d1_H1":{"status":UNKNOWN+":task193_owner_not_executed"},
             "d1_H2":{"status":UNKNOWN+":task193_owner_not_executed"},
             "d1_P":{"status":UNKNOWN+":task193_owner_not_executed"},
             "beta1_H1":{"status":UNKNOWN+":task193_owner_not_executed"},
             "beta1_H2":{"status":UNKNOWN+":task193_owner_not_executed"},
             "beta1_P":{"status":UNKNOWN+":task193_owner_not_executed"},
             "e1":{"status":UNKNOWN+":task193_owner_not_executed"},
             "eta_c":{"status":UNKNOWN+":task193_owner_not_executed"}},
         "claims":{"adapter":"NONE","lift":"NONE","fake":"NONE","Ihara":"NONE"}}
    if a0 is not None:
        c,f,g,row,replay,derived,roster=a0
        out["a0_replay"]={"correction_word":c,"corrected_word":f,"g760":g,
            "direct_row":row,"direct_row_sha256":sparse_digest(row),"replay":replay,
            "source_roster":roster,"a0_derived":derived}
        out["task193_boundary"].update({"literal_c_exact":c,"corrected_word":f,
            "g760":g,"direct_row":row,"direct_row_sha256":sparse_digest(row)})
    return sealed(out)

def output(path,value):
    p=Path(path); need(not p.exists(),"stale output"); p.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=p.name+".",dir=str(p.parent))
    try:
        with os.fdopen(fd,"wb") as h: h.write(canon(value)+b"\n"); h.flush(); os.fsync(h.fileno())
        os.replace(tmp,p)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument("--a0-receipt",required=True); ap.add_argument("--a0-verdict",required=True); ap.add_argument("--output",required=True); ap.add_argument("--attestation-output",required=True); a=ap.parse_args(argv)
    try:
        r,rr,ri=physical(a.a0_receipt); v,vr,vi=physical(a.a0_verdict)
        if r.get("terminal")!=A0_COMMON: result=unknown("A0:"+str(r.get("terminal","missing")),ri,vi)
        else:
            a0_payload=validate(r,rr,v,vr,ri,vi)
            result=unknown("TASK193_D1_BUNDLE_UNAVAILABLE",ri,vi,a0_payload)
        output(a.output,result); line="R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_TERMINAL "+result["terminal"]; output(a.attestation_output,{"schema":SCHEMA+"/attestation","terminal":result["terminal"],"line":line})
        print(line); return 0
    except (Stop,OSError,ValueError,TypeError,json.JSONDecodeError) as exc:
        result=unknown(str(exc)); output(a.output,result); line="R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_TERMINAL "+result["terminal"]; output(a.attestation_output,{"schema":SCHEMA+"/attestation","terminal":result["terminal"],"line":line}); print(line); return 0

if __name__=="__main__": raise SystemExit(main())
