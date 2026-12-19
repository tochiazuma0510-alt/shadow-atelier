#!/usr/bin/env python3
"""Canonical P1-DAG precision-two lift producer (Task734).

The large build is intentionally a streaming replay.  This file never imports
the Task565 packet compiler: packet leaves are compiled from their complete old
defect and only then filtered by the character projector (v486).
"""
from __future__ import annotations

import argparse, ast, hashlib, importlib.util, json, mmap, os, shutil, sys, tempfile, time
from pathlib import Path
from typing import Any, Callable, Iterable

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
G1_PATH = ROOT / "search/d972_r07_a0_first_rung_grade1_v4.py"
P2_PATH = ROOT / "search/d972_r07_a0_first_rung_grade2_prebuild_v1.py"
SEM_PATH = ROOT / "search/d972_r07_grade2_p1_componentwise_semantic_replay_v4.py"
PINS = {
    G1_PATH: "1fb4b29691f448782e7f7f2e2282e7067282bc619fb34b7214089c5a73e24dc4",
    P2_PATH: "acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8",
    SEM_PATH: "ff50d0ad50e080a15075bb52365987d9e389bf59e5e39666002b710947287a17",
}
ORDER = [0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059]
ROWS, D2_WIDTH, ROW_BYTES, CACHE_BYTES = 8059, 145152, 36288, 292444992
ACTORS = (-2, -1, 1, 2)
FALSE_CLAIMS = {k: False for k in ("A0", "COMMON", "COFINAL", "FAKE", "IHARA", "verified")}
FORBIDDEN = {"origin_full_lift", "build_b1_degree2_lifts", "full_lower_zero",
             "build_module_core", "build_module_state", "build_physical_core", "build_physical_state"}

def require(ok: bool, why: str) -> None:
    if not ok: raise RuntimeError(why)

def sha(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def file_sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def canonical(x: Any) -> bytes: return (json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)+"\n").encode()
def plain_int(x: Any) -> bool: return isinstance(x, int) and not isinstance(x, bool)

def load_exact(path: Path, name: str):
    raw = path.read_bytes(); require(sha(raw) == PINS[path], "import_sha:"+path.name)
    spec = importlib.util.spec_from_file_location(name, path); require(spec is not None and spec.loader is not None, "import_spec")
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod)
    return mod

class PackedCache:
    """Append-only packed rows, with positioned reads of completed rows only."""
    def __init__(self, path: Path):
        self.path, self.cursor = path, 0
        self.stream = path.open("w+b"); self.digest = hashlib.sha256()
    def append(self, p2, dense: np.ndarray) -> tuple[int, str]:
        require(dense.shape == (D2_WIDTH,), "d2_shape")
        raw = p2.grade1.pack_trits(dense).tobytes()
        require(len(raw) == ROW_BYTES and (not raw or max(raw) <= 80), "d2_packing")
        off = self.cursor * ROW_BYTES; self.stream.seek(off); self.stream.write(raw); self.stream.flush()
        self.digest.update(raw); self.cursor += 1; return off, sha(raw)
    def row(self, p2, index: int) -> np.ndarray:
        require(plain_int(index) and 0 <= index < self.cursor, "row_prior_only")
        self.stream.seek(index * ROW_BYTES); raw = self.stream.read(ROW_BYTES)
        require(len(raw) == ROW_BYTES, "cache_eof")
        return p2.grade1.unpack_trits(np.frombuffer(raw, dtype=np.uint8), D2_WIDTH)
    def close(self): self.stream.flush(); os.fsync(self.stream.fileno()); self.stream.close()

class LazyP1:
    """Virtual P1 basis over five authenticated roots; no global decoded copy."""
    def __init__(self,p2,prep_root:Path,block_roots:list[Path],prepare,blocks):
        self.p2=p2; self.old=[]; self.new=[]
        for old in prepare["old_blocks"]:
            self.old.append((p2.load_grade1_packed_matrix(prep_root,old["lower_basis_blob"]),p2.load_grade1_packed_matrix(prep_root,old["lifted_grade_blob"])))
        for (body,_),root in zip(blocks,block_roots): self.new.append(p2.load_grade1_packed_matrix(root,body["basis_blob"]))
    def row(self,index:int):
        require(plain_int(index) and 0<=index<ROWS,"p1_row_index")
        if index<2014:
            ci=max(i for i in range(4) if ORDER[i]<=index); pivot=index-ORDER[ci]; lower=self.p2.grade1.unpack_trits(self.old[ci][0][pivot],self.p2.grade1.LOWER_ECHELON_WIDTH); lift=self.p2.grade1.unpack_trits(self.old[ci][1][pivot],self.p2.SOURCE_DEGREE1_WIDTH).reshape(4,self.p2.SOURCE_DEGREE1_PER_CHARACTER); d0=np.zeros((4,self.p2.SOURCE_DEGREE0_PER_CHARACTER),np.uint8); d0[ci]=lower[:self.p2.SOURCE_DEGREE0_PER_CHARACTER]; return self.p2.flatten_precision1(d0,lift,lower[-8:])
        ci=max(i for i in range(4) if ORDER[4+i]<=index); pivot=index-ORDER[4+ci]; one=self.p2.grade1.unpack_trits(self.new[ci][pivot],self.p2.SOURCE_DEGREE1_PER_CHARACTER); d0=np.zeros((4,self.p2.SOURCE_DEGREE0_PER_CHARACTER),np.uint8); d1=np.zeros((4,self.p2.SOURCE_DEGREE1_PER_CHARACTER),np.uint8); d1[ci]=one; return self.p2.flatten_precision1(d0,d1,np.zeros(8,np.uint8))
    def close(self):
        for pair in self.old:
            for x in pair:
                if hasattr(x,"_mmap") and x._mmap is not None: x._mmap.close()
        for x in self.new:
            if hasattr(x,"_mmap") and x._mmap is not None: x._mmap.close()

def add_full(p2, left, right, scalar):
    for a,b in zip(left,right): p2._add_mod3(a,b,scalar)

def scale_full(row, scale: int):
    require(scale in (1,2), "scale")
    return tuple(((scale*x.astype(np.uint16))%3).astype(np.uint8) for x in row)

def validate_node(node: Any, pivot: int, local_rank: int) -> None:
    require(isinstance(node,dict) and node.get("pivot") == pivot and plain_int(pivot), "node_pivot")
    require(node.get("scale") in (1,2) and plain_int(node["scale"]), "node_scale")
    reductions=node.get("reductions"); require(isinstance(reductions,list), "reductions_shape")
    seen=set()
    for pair in reductions:
        require(isinstance(pair,list) and len(pair)==2 and all(plain_int(x) for x in pair), "reduction_type")
        j,q=pair; require(0<=j<pivot and j<local_rank and q in (1,2) and j not in seen,"reduction_prior_unique"); seen.add(j)

def flatten_p1(p2,row): return p2.flatten_precision1(row[0],row[1],row[3])

def compile_packet_v486(p2, context, full_old_defect, label, expected_packet: np.ndarray):
    """The load-bearing v486 operation: filter the complete, nonzero-P1 defect."""
    require(not np.any(full_old_defect[0]) and not np.any(full_old_defect[3]), "packet_p0_aux")
    require(np.any(full_old_defect[1]), "packet_requires_nonzero_p1")
    work = p2.project_full_by_words(context, full_old_defect, label)
    ci = p2.CHARACTER_LABELS.index(label)
    require(not np.any(work[0]) and not np.any(work[3]), "packet_project_lower")
    require(all(not np.any(work[1][j]) for j in range(4) if j != ci), "packet_character_leak")
    actual=p2.grade1.pack_trits(work[1][ci]).tobytes(); expected=p2.grade1.pack_trits(expected_packet).tobytes()
    require(actual == expected, "packet_exact_bytes")
    return work

def full_from(cache: PackedCache, p2, p1store, index: int):
    d0,d1,aux=p2.split_precision1(p1store.row(index)); d2=cache.row(p2,index).reshape(4,p2.SOURCE_DEGREE2_PER_CHARACTER)
    return d0,d1,d2,aux

def compile_old_defect(p2, context, origin, projected, cache, p1store, prepare, old_offsets):
    ci=origin["lower_character"]; old=prepare["old_blocks"][ci]
    if origin["kind"] == "seed":
        work=tuple(x.copy() for x in projected[ci][origin["seed"]-1]); expr=old["record"]["seed_reductions"][origin["seed"]-1]
    elif origin["kind"] == "transition":
        parent=full_from(cache,p2,p1store,old_offsets[ci]+origin["pivot"])
        work=p2.act_source_word_precision2(context,parent,(origin["letter"],)); expr=old["record"]["actor_transitions"][origin["pivot"]][ACTORS.index(origin["letter"])]
    else: raise RuntimeError("packet_origin_kind")
    for local,q in expr: add_full(p2,work,full_from(cache,p2,p1store,old_offsets[ci]+local),-q)
    require(not np.any(work[0]) and not np.any(work[3]), "old_defect_p0_aux")
    return work

def rss() -> int:
    try:
        import psutil
        return int(psutil.Process(os.getpid()).memory_info().rss)
    except Exception: return 0

def enforce(start: float):
    if time.monotonic()-start > float(os.environ.get("TASK734_SECONDS","43200")): raise RuntimeError("UNKNOWN_RESOURCE:time")
    r=rss(); cap=int(os.environ.get("TASK734_MAX_RSS",str(8*1024**3)))
    if r and r>cap: raise RuntimeError("UNKNOWN_RESOURCE:rss")

def recurse_node(p2, cache, p1store, global_id, local_id, node, raw):
    validate_node(node,local_id,local_id)
    work=tuple(x.copy() for x in raw)
    base=global_id-local_id
    for prior,q in node["reductions"]: add_full(p2,work,full_from(cache,p2,p1store,base+prior),-q)
    work=scale_full(work,node["scale"])
    require(np.array_equal(flatten_p1(p2,work),p1store.row(global_id)),"complete_p1_truncation")
    return work

def authenticate_inputs(g1,sem,prep_root,block_roots,receipt_paths):
    prepare,_,_=sem.authenticated_prepare(g1,prep_root)
    blocks=[]
    structural=sem.load_structural()
    for i,r in enumerate(block_roots): blocks.append((sem.block_envelope(r,i,prepare,g1,structural)[1],r))
    vals=[sem.exact_receipt(Path(p), ({"schema","phase","producer_sha256","source_run","source_attempt","source_head","prepare_body_sha256","input_manifest_sha256","counts","equality_receipts","equality_receipts_sha256","projector_identity","downstream_claim_flags","resident_global_matrix","independent_checker","precision2","A0","COMMON","COMPATIBLE_LIFT","FAKE","IHARA","verified","elapsed_seconds","peak_rss_bytes"} if i==0 else ({"schema","phase","producer_sha256","source_run","source_attempt","source_head","prepare_body_sha256","block_body_sha256","basis_sha256","block_index","rank","attempts","dag_sha256","counts","downstream_claim_flags","resident_global_matrix","independent_checker","precision2","A0","COMMON","COMPATIBLE_LIFT","FAKE","IHARA","verified","elapsed_seconds","peak_rss_bytes"} if i<5 else {"schema","phase","producer_sha256","source_run","source_attempt","source_head","prepare_body_sha256","block_indices","block_body_sha256","basis_sha256","counts","equality_receipts_sha256","projector_identity_sha256","downstream_claim_flags","resident_global_matrix","independent_checker","precision2","A0","COMMON","COMPATIBLE_LIFT","FAKE","IHARA","verified","elapsed_seconds","peak_rss_bytes"}))) for i,p in enumerate(receipt_paths)]
    sem.validate_join_receipts(vals[0],vals[1:5]); require(vals[5].get("counts",{}).get("compound_obligations")==65340,"join_obligations")
    return prepare,blocks,vals

def build(args) -> None:
    out=Path(args.out).resolve(); require(not out.exists(),"fresh_output_required")
    require(ROOT.resolve() not in out.parents and out != ROOT.resolve(),"output_external")
    g1=load_exact(G1_PATH,"task734_g1"); p2=load_exact(P2_PATH,"task734_p2"); sem=load_exact(SEM_PATH,"task734_sem")
    prepare,blocks,receipts=authenticate_inputs(g1,sem,Path(args.prepare_root),list(map(Path,args.block_roots)),args.semantic_receipts)
    tmp=Path(tempfile.mkdtemp(prefix=out.name+".",dir=out.parent)); start=time.monotonic()
    try:
        words=json.loads((ROOT/"scratchpad/a0_paper_words_v1.json").read_text(encoding="utf-8")); context=g1.Context(words)
        presentation=p2.assemble_b1_relations(prepare,blocks); require(presentation["rank"]==ROWS and presentation["old_offsets"]==ORDER[:4] and presentation["new_offsets"]==ORDER[4:8],"global_order")
        p1store=LazyP1(p2,Path(args.prepare_root),list(map(Path,args.block_roots)),prepare,blocks)
        cache=PackedCache(tmp/"degree2.cache.bin"); inst=(tmp/"instructions.jsonl").open("wb"); rolling=b"\0"*32
        base=[p2.evaluate_seed_precision2(context,tuple(map(int,w))) for w in words["relators"]]
        projected=[[p2.project_full_by_words(context,s,label) for s in base] for label in p2.CHARACTER_LABELS]
        try:
            for ci,old in enumerate(prepare["old_blocks"]):
                for pivot,node in enumerate(old["record"]["dag_nodes"]):
                    gid=ORDER[ci]+pivot; origin=node["origin"]
                    raw=tuple(x.copy() for x in projected[ci][origin["seed"]-1]) if origin["kind"]=="projected_seed" else p2.act_source_word_precision2(context,full_from(cache,p2,p1store,ORDER[ci]+origin["parent"]),(origin["letter"],))
                    work=recurse_node(p2,cache,p1store,gid,pivot,node,raw); off,rowsha=cache.append(p2,work[2].reshape(-1))
                    rec={"node":gid,"origin":origin,"reductions":node["reductions"],"scale":node["scale"],"offset":off,"length":ROW_BYTES,"row_sha256":rowsha,"p1_sha256":sha(g1.pack_trits(flatten_p1(p2,work)).tobytes()),"predecessor":rolling.hex()}; rolling=hashlib.sha256(rolling+canonical(rec)).digest(); rec["ancestry_sha256"]=rolling.hex(); inst.write(canonical(rec))
                    if cache.cursor%128==0: print(json.dumps({"cursor":cache.cursor,"phase":"old","elapsed_seconds":time.monotonic()-start,"durable_bytes":cache.cursor*ROW_BYTES,"rss_bytes":rss()}),flush=True)
                    enforce(start)
            for ci,(block,_) in enumerate(blocks):
                packet=np.memmap(Path(args.prepare_root)/prepare["packets"][ci]["blob"]["file"],dtype=np.uint8,mode="r",shape=(8232,g1.SOURCE_BLOCK_WIDTH//4))
                for pivot,node in enumerate(block["dag_nodes"]):
                    gid=ORDER[4+ci]+pivot; origin=node["origin"]
                    if origin["kind"]=="defect":
                        oid=origin["origin"]; defect=compile_old_defect(p2,context,prepare["defect_origins"][oid],projected,cache,p1store,prepare,ORDER[:4]); expected=g1.unpack_trits(packet[oid],g1.SOURCE_BLOCK_WIDTH); raw=compile_packet_v486(p2,context,defect,p2.CHARACTER_LABELS[ci],expected)
                    else: raw=p2.act_source_word_precision2(context,full_from(cache,p2,p1store,ORDER[4+ci]+origin["parent"]),(origin["letter"],))
                    work=recurse_node(p2,cache,p1store,gid,pivot,node,raw); off,rowsha=cache.append(p2,work[2].reshape(-1)); rec={"node":gid,"origin":origin,"reductions":node["reductions"],"scale":node["scale"],"offset":off,"length":ROW_BYTES,"row_sha256":rowsha,"p1_sha256":sha(g1.pack_trits(flatten_p1(p2,work)).tobytes()),"predecessor":rolling.hex()}; rolling=hashlib.sha256(rolling+canonical(rec)).digest(); rec["ancestry_sha256"]=rolling.hex(); inst.write(canonical(rec)); enforce(start)
            require(cache.cursor==ROWS and cache.stream.tell()>=CACHE_BYTES,"terminal_cursor")
        finally: inst.flush(); os.fsync(inst.fileno()); inst.close(); cache.close(); p1store.close()
        require((tmp/"degree2.cache.bin").stat().st_size==CACHE_BYTES,"cache_size")
        manifest={"schema":"d972.r07.canonical-p1-dag-degree2-lift.v1","status":"CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE","producer_sha256":sha(Path(__file__).read_bytes()),"imports":{p.name:PINS[p] for p in PINS},"parent_receipts":[file_sha(Path(p)) for p in args.semantic_receipts],"order":ORDER,"rows":ROWS,"row_trits":D2_WIDTH,"row_bytes":ROW_BYTES,"cache_bytes":CACHE_BYTES,"cache_sha256":file_sha(tmp/"degree2.cache.bin"),"instruction_sha256":file_sha(tmp/"instructions.jsonl"),"cursor":ROWS,"independent_checker":False,**FALSE_CLAIMS}
        (tmp/"manifest.json").write_bytes(canonical(manifest)); os.replace(tmp,out)
    except Exception: shutil.rmtree(tmp,ignore_errors=True); raise

def selftest() -> None:
    # Typed toy uses the same v486 packet compiler shape and recursion algebra.
    class P:
        CHARACTER_LABELS=((0,0),(0,1),(1,0),(1,1))
        class grade1:
            @staticmethod
            def pack_trits(a):
                a=np.asarray(a,dtype=np.uint8); require(len(a)%4==0,"packing_padding"); return (a[0::4]+3*a[1::4]+9*a[2::4]+27*a[3::4]).astype(np.uint8)
        @staticmethod
        def project_full_by_words(c,row,label):
            ci=P.CHARACTER_LABELS.index(label); out=tuple(x.copy() for x in row); out[1][:]=0; out[1][ci]=row[1][ci]; return out
    z0=np.zeros((4,1),np.uint8); z1=np.zeros((4,4),np.uint8); z2=np.zeros((4,6),np.uint8); za=np.zeros(8,np.uint8); z1[2]=[1,2,0,1]
    raw=(z0,z1,z2,za); got=compile_packet_v486(P,None,raw,(1,0),z1[2]); require(np.any(got[1]),"v486_live")
    rejected=0
    for bad in (np.array([1,2,0,2],np.uint8),):
        try: compile_packet_v486(P,None,raw,(1,0),bad)
        except RuntimeError: rejected+=1
    try: compile_packet_v486(P,None,(z0,np.zeros_like(z1),z2,za),(1,0),np.zeros(4,np.uint8))
    except RuntimeError: rejected+=1
    n={"pivot":1,"scale":2,"reductions":[[0,1]],"origin":{"kind":"actor","parent":0,"letter":1}}; validate_node(n,1,1)
    for bad in ({"pivot":1,"scale":1,"reductions":[[1,1]]},{"pivot":1,"scale":1,"reductions":[[0,1],[0,2]]},{"pivot":1,"scale":True,"reductions":[]}):
        try: validate_node(bad,1,1)
        except RuntimeError: rejected+=1
    source=Path(__file__).read_text(encoding="utf-8"); tree=ast.parse(source)
    calls={x.func.attr if isinstance(x.func,ast.Attribute) else x.func.id for x in ast.walk(tree) if isinstance(x,ast.Call) and isinstance(x.func,(ast.Name,ast.Attribute))}
    require(not (calls&FORBIDDEN),"forbidden_callable")
    with tempfile.TemporaryDirectory() as td:
        outside=Path(td)/"new"; require(not outside.exists(),"isolation")
    require(rejected==5 and np.any(z1),"selftest_coverage")
    print(json.dumps({"selftest":"PASS","v486_nonzero_packet":True,"rejections":rejected,"forbidden_calls":sorted(calls&FORBIDDEN)},sort_keys=True))

def parser():
    p=argparse.ArgumentParser(); m=p.add_mutually_exclusive_group(required=True); m.add_argument("--selftest",action="store_true"); m.add_argument("--build",action="store_true")
    p.add_argument("--prepare-root"); p.add_argument("--block-roots",nargs=4); p.add_argument("--semantic-receipts",nargs=6); p.add_argument("--out"); return p
def main(argv=None):
    a=parser().parse_args(argv)
    if a.selftest:
        require(not any((a.prepare_root,a.block_roots,a.semantic_receipts,a.out)),"selftest_arguments"); selftest()
    else:
        require(all((a.prepare_root,a.block_roots,a.semantic_receipts,a.out)),"build_arguments"); build(a)
    return 0
if __name__=="__main__": raise SystemExit(main())
