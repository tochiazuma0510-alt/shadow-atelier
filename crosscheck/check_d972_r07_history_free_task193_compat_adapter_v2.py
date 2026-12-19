#!/usr/bin/env python3
"""Independent checker for the dedicated A0-v18/task193 bridge v2.

This file deliberately does not import the adapter producer.  It replays the
authenticated A0 light model and checks the lossless, non-legacy bridge ABI.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, stat, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-history-free-task193-compat-adapter/v2"
CHECKER_SCHEMA = SCHEMA + "/checker-verdict/v2"
ATTEST_SCHEMA = SCHEMA + "/attestation"
ACCEPTED = "R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_A0_REPLAY"
UNKNOWN = "UNKNOWN_INPUT"
A0_SCHEMA = "d972-r07-history-free-positive-fast-resume/v10"
A0_COMMON = "R07_HISTORY_FREE_POSITIVE_FAST_RESUME_V10_COMMON_WORD"
A0_VERDICT_SCHEMA = A0_SCHEMA + "/verdict"
A0_PRODUCER_PIN = ("search/d972_r07_history_free_positive_fast_resume_v18.py", 2557,
                   "55505c6b59ebc9cc61c12c0229668509a2fcf7530ca14dbd791a8b18a95c5433")
A0_CHECKER_PIN = ("crosscheck/check_d972_r07_history_free_positive_fast_resume_v18.py", 1317,
                  "83ebfe5088388f5c84bbab9e52ef28cb8888fb944fbe417cf98041bab34bfaa9")
MAX_BYTES = 512 * 1024 * 1024

class Stop(RuntimeError): pass
def need(ok, msg):
    if ok is not True: raise Stop(msg)
def canon(x): return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def digest(x): return hashlib.sha256(canon(x)).hexdigest()
def digest_bytes(x): return hashlib.sha256(x).hexdigest()
def sealed(x):
    y=dict(x); y.pop("self_digest", None); y["self_digest"] = digest(y); return y
def check_seal(x):
    claimed=x.get("self_digest"); y=dict(x); y.pop("self_digest", None)
    need(type(claimed) is str and claimed == digest(y), "seal")

def physical(raw_path, limit=MAX_BYTES):
    p=Path(raw_path); candidate=p if p.is_absolute() else ROOT/p
    need(not candidate.is_symlink(), "path symlink")
    q=candidate.resolve(); need(str(q).startswith(str(ROOT.resolve())+os.sep), "path containment")
    flags=os.O_RDONLY|getattr(os,"O_CLOEXEC",0)|getattr(os,"O_NOFOLLOW",0)
    fd=os.open(q, flags)
    try:
        before=os.fstat(fd); need(stat.S_ISREG(before.st_mode) and before.st_nlink==1 and 0<before.st_size<=limit,"physical owner")
        raw=b""
        while len(raw)<before.st_size:
            part=os.read(fd,min(1<<20,before.st_size-len(raw))); need(part,"short read"); raw+=part
        need(not os.read(fd,1),"long read"); after=os.fstat(fd)
        need((before.st_dev,before.st_ino,before.st_size,before.st_nlink,before.st_mtime_ns)==(after.st_dev,after.st_ino,after.st_size,after.st_nlink,after.st_mtime_ns),"TOCTOU")
        value=json.loads(raw.decode("ascii")); need(type(value) is dict and raw==canon(value)+b"\n","canonical JSON")
        return value,raw,{"path":str(q.relative_to(ROOT)).replace("\\","/"),"bytes":len(raw),"sha256":digest_bytes(raw)}
    finally: os.close(fd)

def load_a0_checker():
    p=ROOT/A0_CHECKER_PIN[0]; raw=p.read_bytes()
    need(len(raw)==A0_CHECKER_PIN[1] and digest_bytes(raw)==A0_CHECKER_PIN[2],"A0 checker pin")
    spec=importlib.util.spec_from_file_location("r07_a0_v18_independent_for_adapter_v2",p)
    need(spec is not None and spec.loader is not None,"A0 checker loader")
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

def sparse_digest(rows):
    payload=bytearray(); previous=None
    for item in rows:
        need(type(item) is list and len(item)==2 and type(item[0]) is str and item[1] in (1,2),"sparse row")
        key=bytes.fromhex(item[0]); need(previous is None or previous<key,"sparse order"); previous=key
        payload.extend(len(key).to_bytes(4,"big")); payload.extend(key); payload.append(item[1])
    return digest_bytes(bytes(payload))

def replay_a0(receipt, verdict, receipt_id, verdict_id):
    check_seal(receipt); check_seal(verdict)
    need(receipt.get("schema")==A0_SCHEMA and receipt.get("status")=="COMMON_WORD" and receipt.get("terminal")==A0_COMMON,"A0 COMMON")
    need(receipt.get("claims")=={"common_word":True,"finite_common_word":True,"separator":False,"negative":False,"cofinal_lift":False,"fake":False,"ihara_witness":False},"A0 claims")
    need(receipt.get("selftest") is None and "checkpoint" not in receipt and receipt.get("claim_boundary")=="finite A0 candidate; checker required; no lift/fake/Ihara","A0 boundary")
    need(verdict.get("schema")==A0_VERDICT_SCHEMA and verdict.get("status")=="PASS" and verdict.get("terminal")==A0_COMMON,"A0 verdict")
    need(verdict.get("producer_pin")=={"path":A0_PRODUCER_PIN[0],"bytes":A0_PRODUCER_PIN[1],"sha256":A0_PRODUCER_PIN[2]},"A0 producer pin")
    need(verdict.get("receipt_physical",{}).get("bytes")==receipt_id["bytes"] and verdict.get("receipt_physical",{}).get("sha256")==receipt_id["sha256"],"A0 physical binding")
    need(verdict.get("source_snapshots")==receipt.get("source_snapshots"),"A0 roster receipt equality")
    checker=load_a0_checker(); sources=checker.Sources(); sources.authenticate()
    need(receipt.get("source_snapshots")==checker.Sources.public(),"known Sources.public roster")
    task176=checker.validate_task176_authority(sources)
    owners=checker.decode_task176_owners(sources)
    checker.validate_source_transport(receipt, hash_source=True)
    source_value,source_raw=checker.read_bound_source(receipt)
    runtime=checker.build_checker_light(sources); runtime["task176_receipt"]=task176; runtime["task176_owners"]=owners
    derived=checker.validate_common(runtime,receipt,include_selftest=False,source_raw=source_raw)
    need(derived==verdict.get("derived"),"A0 derived canonical equality")
    c=receipt.get("correction_word"); f=receipt.get("corrected_word"); g=receipt.get("g760")
    need(type(c) is list and type(f) is list and type(g) is list and len(g)==760,"A0 literal shape")
    direct,replay=runtime["model"].direct_column([],c)
    row=checker.public_sparse(direct)
    need(replay.get("corrected_word")==f and receipt.get("producer_all_seven_replay")==replay,"A0 direct replay")
    need(replay.get("eleven_occurrence_replay") is True and replay.get("direct_all_seven_replay") is True,"A0 replay gates")
    return c,f,g,row,replay,derived,checker.Sources.public()

def adapter_common(adapter, aid, vid, c, f, g, row, replay, derived, roster):
    check_seal(adapter)
    need(adapter.get("schema")==SCHEMA and adapter.get("status")=="ACCEPTED" and adapter.get("terminal")==ACCEPTED,"adapter terminal")
    need(adapter.get("claims")=={"adapter":"A0_REPLAY_ONLY","lift":"NONE","fake":"NONE","Ihara":"NONE"},"adapter claims")
    need(not str(adapter.get("schema","")).startswith("d972-r07-normalized-exact-common-word-colgen") and "task186" not in str(adapter.get("terminal","")),"legacy ABI forbidden")
    need(adapter.get("source_roster")==roster and adapter.get("a0_derived")==derived,"A0 canonical fields")
    need(adapter.get("a0_receipt")=={k:aid[k] for k in ("path","bytes","sha256")} and adapter.get("a0_verdict")=={k:vid[k] for k in ("path","bytes","sha256")},"A0 identities")
    need(adapter.get("a0")=={"correction_word":c,"corrected_word":f,"g760":g},"A0 literals")
    dr=adapter.get("direct_replay"); need(type(dr) is dict and dr.get("row")==row and dr.get("star_row")==row and dr.get("replay")==replay,"direct replay binding")
    need(dr.get("row_sha256")==sparse_digest(row) and dr.get("star_row_sha256")==sparse_digest(row),"binary sparse digest")
    b=adapter.get("task193_boundary"); need(type(b) is dict and b.get("schema")==SCHEMA+"/task193-boundary/v2" and b.get("owner")=="search/d972_r07_second_frattini_affine_prefix_compiler_v1.py" and b.get("status")=="DOWNSTREAM_DERIVATION_REQUIRED","task193 boundary")
    need(b.get("literal_c_exact")==c and b.get("corrected_word")==f and b.get("g760")==g and b.get("direct_row")==row and b.get("direct_row_sha256")==sparse_digest(row),"boundary literals")
    need(b.get("status")=="DERIVED" and all(k in b for k in ("d1_H1","d1_H2","d1_P","beta1_H1","beta1_H2","beta1_P","e1","eta_c")),"complete task193 bundle")
    return {"row_sha256":sparse_digest(row),"corrected_word":f,"g760":g,"replay":replay}

def unknown_check(adapter, attestation):
    check_seal(adapter); need(adapter.get("schema")==SCHEMA and adapter.get("status")=="UNKNOWN","unknown adapter")
    terminal=str(adapter.get("terminal","")); need(terminal.startswith(UNKNOWN+":"),"typed UNKNOWN_INPUT")
    need(adapter.get("claims")=={"adapter":"NONE","lift":"NONE","fake":"NONE","Ihara":"NONE"},"unknown claims")
    b=adapter.get("task193_boundary"); need(type(b) is dict and b.get("status")=="DOWNSTREAM_DERIVATION_REQUIRED","unknown boundary")
    for key in ("d1_H1","d1_H2","d1_P","beta1_H1","beta1_H2","beta1_P","e1","eta_c"):
        item=b.get(key); need(type(item) is dict and str(item.get("status","")).startswith(UNKNOWN+":"),"typed task193 boundary:"+key)
    if "a0_replay" in adapter:
        replay=adapter["a0_replay"]; need(type(replay) is dict and type(replay.get("direct_row")) is list,"lossless A0 replay")
        need(replay.get("direct_row_sha256")==sparse_digest(replay["direct_row"]),"unknown A0 row digest")
    need(type(attestation) is dict and attestation.get("schema")==ATTEST_SCHEMA and attestation.get("terminal")==terminal and attestation.get("line")=="R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_TERMINAL "+terminal,"attestation")

def write_new(path, value):
    p=Path(path); need(not p.exists(),"stale checker output"); p.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=p.name+".",dir=str(p.parent))
    try:
        with os.fdopen(fd,"wb") as h: h.write(canon(value)+b"\n"); h.flush(); os.fsync(h.fileno())
        os.replace(tmp,p)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def main(argv=None):
    ap=argparse.ArgumentParser(); ap.add_argument("--a0-receipt",required=True); ap.add_argument("--a0-verdict",required=True); ap.add_argument("--adapter-receipt",required=True); ap.add_argument("--attestation",required=True); ap.add_argument("--output",required=True); a=ap.parse_args(argv)
    try:
        adapter,ar,adapter_id=physical(a.adapter_receipt); attestation,_,_=physical(a.attestation,4096)
        if adapter.get("status")=="UNKNOWN":
            unknown_check(adapter,attestation)
            result=sealed({"schema":CHECKER_SCHEMA,"status":"UNKNOWN","terminal":adapter["terminal"],"adapter_receipt":adapter_id,"claims":{"independent_a0_replay":False,"task193_values":False}})
        else:
            receipt,_,rid=physical(a.a0_receipt); verdict,_,vid=physical(a.a0_verdict)
            c,f,g,row,replay,derived,roster=replay_a0(receipt,verdict,rid,vid)
            replay_ledger=adapter_common(adapter,adapter_id,vid,c,f,g,row,replay,derived,roster)
            line="R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_TERMINAL "+ACCEPTED
            need(attestation.get("schema")==ATTEST_SCHEMA and attestation.get("terminal")==ACCEPTED and attestation.get("line")==line,"attestation")
            result=sealed({"schema":CHECKER_SCHEMA,"status":"ACCEPTED","terminal":ACCEPTED,"adapter_receipt":adapter_id,"a0_receipt":{"path":rid["path"],"bytes":rid["bytes"],"sha256":rid["sha256"]},"a0_verdict":{"path":vid["path"],"bytes":vid["bytes"],"sha256":vid["sha256"]},"replay":replay_ledger,"claims":{"independent_a0_replay":True,"task193_values":False}})
        write_new(a.output,result); print("R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_CHECKER terminal="+result["terminal"],flush=True); return 0
    except (Stop,OSError,ValueError,TypeError,json.JSONDecodeError) as exc:
        print("R07_HISTORY_FREE_TASK193_COMPAT_ADAPTER_V2_CHECKER_ERROR "+str(exc),flush=True); return 1
if __name__=="__main__": raise SystemExit(main())
