#!/usr/bin/env python3
"""R07 P1 physical connection v2: authenticated source and resumable kernel."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import mmap
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable, Sequence

import numpy as np

ROWS = 8059
ELL_WIDTH = 32260
TOP_WIDTH = 48384
COEFF_BYTES = (ROWS + 3) // 4
ELL_BYTES = ELL_WIDTH // 4
TOP_BYTES = TOP_WIDTH // 4
CHECKPOINT_INTERVAL = 128
P1_SCHEMA = "d972.r07.canonical-p1-dag-degree2-lift.v8"
P1_STATUS = "CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE"
CONNECTION_SCHEMA = "d972.r07.canonical-p1-physical-connection.v2"
CONNECTION_STATUS = "CANONICAL_P1_PHYSICAL_CONNECTION_CANDIDATE"
CHECKPOINT_SCHEMA = "d972.r07.canonical-p1-physical-connection.checkpoint.v2"
CHECKPOINT_STATUS = "UNCHECKED_CONNECTION_PREFIX"
TASK712_ARTIFACT = {"id": 9915928157, "name": "d972-r07-grade2-maps-v4-33814194630-1",
                    "archive_bytes": 22404961,
                    "digest": "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"}
TASK554 = (
    {"role": "prepare", "run": "33677346616", "attempt": "1", "head": "22c6dddb43d107c05e65f53ad898823ae8ebe276", "id": 9865061266, "name": "task554-grade1-v3-prepare-33677346616-1", "archive_bytes": 204360988, "digest": "sha256:da8bfec6a03cac65de40ba8c4f79cde687fd2629edb3c3965fd972ecf96cc2f4"},
    {"role": "block-0", "run": "33677346616", "attempt": "1", "head": "22c6dddb43d107c05e65f53ad898823ae8ebe276", "id": 9865238399, "name": "task554-grade1-v3-state-block-0-33677346616-1", "archive_bytes": 81729645, "digest": "sha256:2a8e63a4270bf4052c7fd8763d7828fc17dd6b94c88854bacde1e94082cd5838"},
    {"role": "block-1", "run": "33677346616", "attempt": "1", "head": "22c6dddb43d107c05e65f53ad898823ae8ebe276", "id": 9865242284, "name": "task554-grade1-v3-state-block-1-33677346616-1", "archive_bytes": 82259824, "digest": "sha256:849321b79f0e3ea3c9a3f9c9dad43de2b3aaa571163456abc702476e322714fb"},
    {"role": "block-2", "run": "33677346616", "attempt": "1", "head": "22c6dddb43d107c05e65f53ad898823ae8ebe276", "id": 9865193269, "name": "task554-grade1-v3-state-block-2-33677346616-1", "archive_bytes": 82200189, "digest": "sha256:d2cdf8245d58a384bebfd516135e07930fe26c21c2c1cab130dfa6c3c7f2854d"},
    {"role": "block-3", "run": "33677346616", "attempt": "1", "head": "22c6dddb43d107c05e65f53ad898823ae8ebe276", "id": 9865239848, "name": "task554-grade1-v3-state-block-3-33677346616-1", "archive_bytes": 82266526, "digest": "sha256:87547101ede2fb48619a069de958c08cbb3cb0ee6c0990090234005aacd05b92"},
)
SOURCE_HASHES = {"p1_v9": "c05149e41e62b4aa78b483c61fb03570228ba7697d95d3cd10848758b8735ed9", "grade1_v4": "1fb4b29691f448782e7f7e2e2282e7067282bc619fb34b7214089c5a73e24dc4", "prebuild_v1": "acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8", "semantic_v5": "dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf", "structural_v1": "38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73", "floor_v1": "6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba", "words": "90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893"}
ORDER = [0, 505, 1008, 1511, 2014, 3523, 5035, 6547, 8059]

def canon(v: Any) -> bytes:
    return (json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")
def sha(v: bytes) -> str: return hashlib.sha256(v).hexdigest()
def require(ok: bool, msg: str) -> None:
    if not ok: raise ValueError(msg)
def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def _digits(x: int) -> tuple[int, int, int, int]:
    require(0 <= x <= 80, "packed_byte_out_of_range")
    return x % 3, (x // 3) % 3, (x // 9) % 3, (x // 27) % 3
DIGITS = np.asarray([_digits(i) for i in range(81)], dtype=np.uint8)
PACKED_AXPY = np.empty((2, 81, 81), dtype=np.uint8)
for _s in (1, 2):
    for _u in range(81):
        for _v in range(81):
            PACKED_AXPY[_s - 1, _u, _v] = sum(((int(DIGITS[_u, j]) - _s * int(DIGITS[_v, j])) % 3) * (3 ** j) for j in range(4))
FIRST_TRIT = np.full(81, -1, dtype=np.int8)
FIRST_VALUE = np.zeros(81, dtype=np.uint8)
for _x in range(1, 81):
    for _j, _d in enumerate(DIGITS[_x]):
        if _d:
            FIRST_TRIT[_x], FIRST_VALUE[_x] = _j, _d
            break

def pack(values: Sequence[int] | Iterable[int], width: int) -> bytes:
    a = np.asarray(list(values), dtype=np.uint8)
    require(a.size == width and not np.any(a > 2), "packed_width_or_trit")
    out = np.zeros((width + 3) // 4, dtype=np.uint8)
    for j in range(4): out[: (width + 3 - j) // 4] += (a[j::4] * (3 ** j)).astype(np.uint8)
    if width % 4: require(_digits(int(out[-1]))[width % 4] == 0, "coefficient_padding")
    return out.tobytes()

def unpack(raw: bytes, width: int) -> np.ndarray:
    require(len(raw) == (width + 3) // 4, "packed_length")
    a = np.frombuffer(raw, dtype=np.uint8)
    require(not np.any(a > 80), "packed_byte_out_of_range")
    out = np.empty(width, dtype=np.uint8)
    for j in range(4): out[j::4] = DIGITS[a, j][:out[j::4].size]
    if width % 4: require(_digits(int(a[-1]))[width % 4] == 0, "coefficient_padding")
    return out

def axpy(dst: bytearray, src: bytes | bytearray | memoryview, scalar: int, width: int) -> None:
    require(scalar in (1, 2) and len(dst) == (width + 3) // 4 and len(src) == len(dst), "axpy_shape")
    left = np.frombuffer(dst, dtype=np.uint8); right = np.frombuffer(src, dtype=np.uint8)
    require(not np.any(left > 80) and not np.any(right > 80), "axpy_byte_range")
    left[:] = PACKED_AXPY[scalar - 1, left, right]
    if width % 4: require(_digits(int(left[-1]))[width % 4] == 0, "coefficient_padding")

def first_nonzero(raw: bytes | bytearray | memoryview, width: int) -> tuple[int, int] | None:
    require(len(raw) == (width + 3) // 4, "first_length")
    a = np.frombuffer(raw, dtype=np.uint8)
    require(not np.any(a > 80), "packed_byte_out_of_range")
    nz = np.flatnonzero(a)
    if not nz.size: return None
    i = int(nz[0]); trit = int(FIRST_TRIT[int(a[i])]); value = int(FIRST_VALUE[int(a[i])])
    if 4 * i + trit >= width: return None
    return 4 * i + trit, value

class Store:
    def __init__(self, path: Path, row_bytes: int, mode: str = "w+b"):
        require(mode in ("w+b", "r+b"), "store_mode")
        self.path, self.row_bytes, self.f = path, row_bytes, path.open(mode)
    def append(self, raw: bytes) -> int:
        require(len(raw) == self.row_bytes, "store_row_length")
        unpack(raw, self.row_bytes * 4 if self.row_bytes != COEFF_BYTES else ROWS)
        self.f.seek(0, os.SEEK_END); off = self.f.tell(); self.f.write(raw); return off
    def read(self, off: int) -> bytes:
        require(off >= 0 and off % self.row_bytes == 0, "store_offset")
        self.f.seek(off); raw = self.f.read(self.row_bytes); require(len(raw) == self.row_bytes, "store_eof"); unpack(raw, self.row_bytes * 4 if self.row_bytes != COEFF_BYTES else ROWS); return raw
    def sync(self) -> None: self.f.flush(); os.fsync(self.f.fileno())
    def close(self) -> None: self.f.close()

def validate_p1(root: Path) -> dict[str, Any]:
    mraw = (root / "manifest.json").read_bytes(); m = json.loads(mraw.decode("ascii")); require(mraw == canon(m), "p1_manifest_noncanonical")
    require(m.get("schema") == P1_SCHEMA and m.get("status") == P1_STATUS, "p1_schema_or_checkpoint")
    require(m.get("rows") == ROWS and m.get("row_trits") == 145152 and m.get("row_bytes") == 36288, "p1_dimensions")
    require(m.get("independent_checker") is False and all(m.get(x) is False for x in ("A0", "COMMON", "COFINAL", "FAKE", "IHARA", "verified")), "p1_claim_boundary")
    c = root / "degree2.cache.bin"; ins = root / "instructions.jsonl"; require(c.is_file() and ins.is_file() and c.stat().st_size == ROWS * 36288, "p1_files")
    require(m.get("cache", {}).get("sha256") == file_sha(c), "p1_cache_receipt")
    prev = "00" * 32; rows = 0; cf = c.open("rb"); cm = mmap.mmap(cf.fileno(), 0, access=mmap.ACCESS_READ)
    try:
        with ins.open("rb") as f:
            for line in f:
                require(line.endswith(b"\n"), "p1_instruction_lf"); r = json.loads(line.decode("ascii")); require(line == canon(r) and r.get("node") == rows, "p1_instruction_canonical")
                receipt = r.get("row_receipt", {}); off = rows * 36288
                require(receipt.get("offset") == off and receipt.get("length") == 36288 and receipt.get("sha256") == sha(cm[off:off + 36288]), "p1_row_auth")
                if "predecessor" in r: require(r["predecessor"] == prev, "p1_predecessor")
                if "ancestry_sha256" in r:
                    body = dict(r); head = body.pop("ancestry_sha256"); require(head == sha(bytes.fromhex(prev) + canon(body)), "p1_ancestry"); prev = head
                rows += 1
    finally:
        cm.close(); cf.close()
    require(rows == ROWS, "p1_instruction_eof")
    return m

def validate_launch(path: Path) -> dict[str, Any]:
    raw = path.read_bytes(); v = json.loads(raw.decode("ascii")); require(raw == canon(v), "launch_noncanonical")
    require(v.get("schema") == "d972.r07.canonical-p1-physical-connection.launch.v2", "launch_schema")
    require(v.get("task554_artifacts") == [dict(x) for x in TASK554] and v.get("task712_artifact") == TASK712_ARTIFACT, "launch_roots")
    require(isinstance(v.get("p1_artifact"), dict) and not any(k in v for k in ("ell", "g", "physical")), "caller_row_override")
    return v

def load_exact(path: Path, expected: str, name: str) -> Any:
    raw = path.read_bytes(); require(sha(raw) == expected, "source_pin:" + path.name)
    sys.path.insert(0, str(path.parent)); spec = importlib.util.spec_from_file_location(name, path); require(spec and spec.loader, "source_loader")
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod); return mod

class PhysicalSource:
    """Owner-side forward adapter: LazyP1 precision one + authenticated cache row."""
    def __init__(self, p1_root: Path, bundle: dict[str, Any]):
        self.p1_root = p1_root; self.bundle = bundle; self.p1 = bundle["p1v9"].LazyP1(bundle["p2"], bundle["prepare"], bundle["blocks"], bundle["prepare_root"], bundle["block_roots"])
        self.context = bundle["g1"].Context(bundle["words"]); self.cache_path = p1_root / "degree2.cache.bin"; self._cache_file = self.cache_path.open("rb"); self.cache = mmap.mmap(self._cache_file.fileno(), 0, access=mmap.ACCESS_READ)
    def pair(self, index: int) -> tuple[bytes, bytes, str]:
        p2 = self.bundle["p2"]; row = self.p1.row(index); d0, d1, aux = p2.split_precision1(row)
        raw = self.cache[index * 36288:(index + 1) * 36288]
        d2 = p2.grade1.unpack_trits(np.frombuffer(raw, dtype=np.uint8), 145152).reshape(4, 36288)
        p0, p1, p2row, paux = p2.aggregate_precision2(self.context, d0, d1, d2, aux)
        ell = pack(np.concatenate((p0.reshape(-1), p1.reshape(-1), paux)), ELL_WIDTH); top = pack(p2row.reshape(-1), TOP_WIDTH)
        return ell, top, sha(row.tobytes())
    def close(self) -> None:
        self.p1.close(); self.cache.close(); self._cache_file.close()

    @classmethod
    def dependency_injected(cls, rows: list[tuple[bytes, bytes, str]]) -> "PhysicalSource":
        """Tiny source-bundle seam used by bounded tests, never a row override."""
        obj = cls.__new__(cls); obj._fixture_rows = rows; obj.p1 = None; return obj

    def fixture_pair(self, index: int) -> tuple[bytes, bytes, str]:
        require(hasattr(self, "_fixture_rows"), "fixture_source_only"); return self._fixture_rows[index]

def authenticate_bundle(args: argparse.Namespace) -> dict[str, Any]:
    launch = validate_launch(Path(args.launch_manifest).resolve()); root = Path(args.p1_root).resolve(); p1_manifest = validate_p1(root)
    ancestry = p1_manifest.get("source_ancestry", {}); require(ancestry.get("source_run") == "33677346616" and ancestry.get("source_attempt") == "1" and ancestry.get("source_head") == "22c6dddb43d107c05e65f53ad898823ae8ebe276" and ancestry.get("prepare_body_sha256") == "1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865" and ancestry.get("parents") == ["9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74", "d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6", "a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac", "642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01"], "p1_source_ancestry")
    # The five Task554 roots and accepted semantic checker receipt bundle are
    # authenticated before any source row is requested.
    receipt_hashes = ("9caf8cbf04742b1400c5c63d765508308af72ef773050af5562221a082fd159a", "e9271d20739aee299620ef6e8d53dd940ea10ed1ab688bd61b69c7fb0ff4afc8", "7f34bb964665078727c7ed2b5e5165c50b1763003d573789d7406a6b06445eca", "6d8ebdf7b9495608c89779ecfd7ca8f3c1a84790fc8e2b6b6fc5dd292c530e6a", "a558c466862bf050bf8c850aaf47be633ae1f0bce9785f18b410cb0eff9f6d9d", "a3479e7ebc010fbfde4d42c95eebd8cf81cc5eeab9ef37ab77ba2284fb8b27c8")
    require(args.semantic_receipts is not None and len(args.semantic_receipts) == 6, "semantic_receipt_bundle")
    for path, expected in zip(args.semantic_receipts, receipt_hashes):
        raw = path.read_bytes(); require(sha(raw) == expected, "semantic_receipt_pin"); value = json.loads(raw.decode("ascii")); require(raw == canon(value), "semantic_receipt_canonical")
    for path, expected in ((args.semantic_checker_result, "405e1b26f971f67cb73129071a77346b126d0228c84219c2c3b0d879c63c99d5"), (args.semantic_checker_workflow_receipt, "323ca2603b9ff7c42449fc0e2421c190eedcd7cd62471b695dee991fb1b728eb")):
        raw = path.read_bytes(); require(sha(raw) == expected, "semantic_checker_pin"); require(raw == canon(json.loads(raw.decode("ascii"))), "semantic_checker_canonical")
    p1v9 = load_exact(Path(args.p1_v9).resolve(), SOURCE_HASHES["p1_v9"], "p1v9_v2")
    g1 = load_exact(Path(args.grade1).resolve(), SOURCE_HASHES["grade1_v4"], "grade1_v2")
    p2 = load_exact(Path(args.prebuild).resolve(), SOURCE_HASHES["prebuild_v1"], "prebuild_v2")
    sem = load_exact(Path(args.semantic).resolve(), SOURCE_HASHES["semantic_v5"], "semantic_v2")
    prepare, _, _ = sem.authenticated_prepare(g1, Path(args.prepare_root).resolve())
    blocks, block_roots = [], []
    for i, b in enumerate(args.block_roots):
        safe, body, _ = sem.block_envelope(Path(b).resolve(), i, prepare, g1, p1v9.load_dependencies()["structural"])
        block_roots.append(safe); blocks.append(body)
    p1v9.validate_authenticated_dag(prepare, blocks)
    words = json.loads((Path(args.words).resolve()).read_text("ascii")); require(sha(Path(args.words).read_bytes()) == SOURCE_HASHES["words"], "word_pin")
    return {"p1v9": p1v9, "g1": g1, "p2": p2, "sem": sem, "prepare": prepare, "blocks": blocks, "prepare_root": Path(args.prepare_root).resolve(), "block_roots": block_roots, "words": words, "launch": launch}

def prefix_digest(path: Path) -> str: return file_sha(path) if path.exists() else sha(b"")
def rss_bytes() -> int:
    try:
        import resource
        value = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        return value if os.name == "nt" else value * 1024
    except (ImportError, AttributeError, OSError): return 0
def checkpoint(stage: Path, cursor: int, rank: int, dep: int, rolling: str, pins: dict[str, Any], generation: int, digests: dict[str, str] | None = None, started: float | None = None) -> None:
    files = {name: {"bytes": (stage / name).stat().st_size, "sha256": (digests[name] if digests is not None else prefix_digest(stage / name))} for name in ("coefficient.bin", "lower.bin", "top.bin", "instructions.jsonl")}
    payload = {"schema": CHECKPOINT_SCHEMA, "status": CHECKPOINT_STATUS, "cursor": cursor, "rank": rank, "dependent": dep, "rolling_head": rolling, "generation": generation, "files": files, "pins": pins, "wall_seconds": max(0.0, time.monotonic() - started) if started is not None else 0.0, "rss_bytes": rss_bytes(), "verified": False, "A0": False, "COMMON": False, "COFINAL": False, "FAKE": False, "IHARA": False}
    tmp = stage / ".checkpoint.json.tmp"; tmp.write_bytes(canon(payload));
    with tmp.open("r+b") as f: f.flush(); os.fsync(f.fileno())
    os.replace(tmp, stage / "checkpoint.json")

def read_resume(stage: Path, path: Path, pins: dict[str, Any]) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes(); cp = json.loads(raw.decode("ascii")); require(raw == canon(cp) and cp.get("schema") == CHECKPOINT_SCHEMA and cp.get("status") == CHECKPOINT_STATUS, "checkpoint_schema")
    require(cp.get("pins") == pins, "checkpoint_input_identity")
    files = cp.get("files", {}); require(set(files) == {"coefficient.bin", "lower.bin", "top.bin", "instructions.jsonl"}, "checkpoint_files")
    for name, rec in files.items():
        p = stage / name; require(p.is_file(), "resume_missing_store"); committed = int(rec["bytes"]); require(prefix_digest(p) == rec["sha256"] or p.stat().st_size >= committed, "resume_digest")
        with p.open("r+b") as f: f.truncate(committed); f.flush(); os.fsync(f.fileno())
        require(prefix_digest(p) == rec["sha256"], "resume_prefix_digest")
    return cp, cp["rolling_head"]

def scan_prefix(stage: Path, cp: dict[str, Any]) -> tuple[dict[int, tuple[int, int, int, int]], dict[int, int]]:
    pivots: dict[int, tuple[int, int, int, int]] = {}; leads: dict[int, int] = {}; prev = "00" * 32; rank = dep = 0; rows = 0
    with (stage / "instructions.jsonl").open("rb") as f:
        for line in f:
            r = json.loads(line.decode("ascii")); require(line == canon(r) and r["offer"] == rows, "resume_instruction_scan")
            body = dict(r); head = body.pop("rolling_sha256"); require(head == sha(bytes.fromhex(prev) + canon(body)), "resume_rolling"); prev = head
            if r["kind"] == "pivot": pivots[rank] = (int(r["lead"]), int(r["coefficient"]["offset"]), int(r["lower"]["offset"]), int(r["top"]["offset"])); leads[int(r["lead"])] = rank; rank += 1
            else: dep += 1
            rows += 1
    require(rows == cp["cursor"] and rank == cp["rank"] and dep == cp["dependent"] and prev == cp["rolling_head"], "resume_prefix_state")
    return pivots, leads

def transduce(pairs: Iterable[tuple[bytes, bytes, str]], stage: Path, total_rows: int, pins: dict[str, Any], stop_after: int | None = None, resume: bool = False, skip_prefix: bool = True) -> dict[str, Any]:
    started = time.monotonic()
    if resume:
        cp, rolling = read_resume(stage, stage / "checkpoint.json", pins); pivots, lead_to_id = scan_prefix(stage, cp); cursor, rank, dep, generation = cp["cursor"], cp["rank"], cp["dependent"], cp["generation"]
        store_digests = {name: cp["files"][name]["sha256"] for name in ("coefficient.bin", "lower.bin", "top.bin", "instructions.jsonl")}
        # The committed prefix was authenticated once by read_resume; the
        # incremental hashes below avoid rehashing it at later checkpoints.
        digesters = {name: hashlib.sha256() for name in store_digests}
        for name in store_digests:
            with (stage / name).open("rb") as f:
                for block in iter(lambda: f.read(1 << 20), b""): digesters[name].update(block)
        coeff, lower, top = (Store(stage / n, b, "r+b") for n, b in (("coefficient.bin", COEFF_BYTES), ("lower.bin", ELL_BYTES), ("top.bin", TOP_BYTES)))
        ins = (stage / "instructions.jsonl").open("ab")
    else:
        stage.mkdir(parents=True, exist_ok=False); coeff, lower, top = Store(stage / "coefficient.bin", COEFF_BYTES), Store(stage / "lower.bin", ELL_BYTES), Store(stage / "top.bin", TOP_BYTES); ins = (stage / "instructions.jsonl").open("wb"); cursor = rank = dep = generation = 0; rolling = "00" * 32; pivots = {}; lead_to_id = {}; digesters = {name: hashlib.sha256() for name in ("coefficient.bin", "lower.bin", "top.bin", "instructions.jsonl")}
        checkpoint(stage, 0, 0, 0, rolling, pins, generation, {name: digesters[name].hexdigest() for name in digesters}, started)
    it = iter(pairs)
    if skip_prefix:
        for _ in range(cursor): next(it)
    try:
        for i in range(cursor, total_rows):
            ell, g, lift_sha = next(it); coefficient = bytearray(COEFF_BYTES); coefficient[i // 4] = 3 ** (i % 4); lower_acc, top_acc = bytearray(ell), bytearray(g); reductions = []
            while True:
                lead = first_nonzero(lower_acc, ELL_WIDTH)
                if lead is None or lead[0] not in lead_to_id: break
                pivot_id = lead_to_id[lead[0]]; _, co, lo, go = pivots[pivot_id]
                pc, pl, pg = coeff.read(co), lower.read(lo), top.read(go); axpy(coefficient, pc, lead[1], ROWS); axpy(lower_acc, pl, lead[1], ELL_WIDTH); axpy(top_acc, pg, lead[1], TOP_WIDTH); reductions.append([pivot_id, lead[1]])
            rem = first_nonzero(lower_acc, ELL_WIDTH); kind = "pivot" if rem else "connection"; sigma = 2 if rem and rem[1] == 2 else (1 if rem else None)
            if sigma == 2:
                coefficient = bytearray(pack(((2 * int(x)) % 3 for x in unpack(coefficient, ROWS)), ROWS))
                lower_acc = bytearray(pack(((2 * int(x)) % 3 for x in unpack(lower_acc, ELL_WIDTH)), ELL_WIDTH))
                top_acc = bytearray(pack(((2 * int(x)) % 3 for x in unpack(top_acc, TOP_WIDTH)), TOP_WIDTH))
            cbytes, lbytes, gbytes = bytes(coefficient), bytes(lower_acc), bytes(top_acc)
            co = coeff.append(cbytes); go = top.append(gbytes); lo = lower.append(lbytes) if kind == "pivot" else None
            digesters["coefficient.bin"].update(cbytes); digesters["top.bin"].update(gbytes)
            if lo is not None: digesters["lower.bin"].update(lbytes)
            if kind == "pivot": pivots[rank] = (rem[0], co, lo, go); lead_to_id[rem[0]] = rank; rank += 1
            else: dep += 1
            rec = {"offer": i, "kind": kind, "lift_row_sha256": lift_sha, "ell_sha256": sha(ell), "g_sha256": sha(g), "reductions": reductions, "lead": rem[0] if rem else None, "sigma": sigma, "lower_zero": rem is None, "coefficient": {"offset": co, "length": COEFF_BYTES, "sha256": sha(bytes(coefficient))}, "lower": {"offset": lo, "length": ELL_BYTES, "sha256": sha(bytes(lower_acc)) if lo is not None else None}, "top": {"offset": go, "length": TOP_BYTES, "sha256": sha(bytes(top_acc))}, "rank": rank, "dependent": dep}
            rec["rolling_sha256"] = sha(bytes.fromhex(rolling) + canon(rec)); rolling = rec["rolling_sha256"]; line = canon(rec); ins.write(line); digesters["instructions.jsonl"].update(line); cursor = i + 1
            if cursor % CHECKPOINT_INTERVAL == 0 or (stop_after is not None and cursor >= stop_after):
                for s in (coeff, lower, top): s.sync()
                ins.flush(); os.fsync(ins.fileno()); generation += 1; checkpoint(stage, cursor, rank, dep, rolling, pins, generation, {name: digesters[name].hexdigest() for name in digesters}, started)
            if stop_after is not None and cursor >= stop_after: raise RuntimeError("UNKNOWN_RESOURCE:bounded_fixture_stop")
        for s in (coeff, lower, top): s.sync()
        ins.flush(); os.fsync(ins.fileno()); manifest = {"schema": CONNECTION_SCHEMA, "status": CONNECTION_STATUS, "offers": total_rows, "rank": rank, "dependent": dep, "rolling_sha256": rolling, "source_ancestry": pins.get("p1_source_ancestry"), "A0": False, "COMMON": False, "COFINAL": False, "FAKE": False, "IHARA": False, "verified": False}
        (stage / "manifest.json").write_bytes(canon(manifest)); return manifest
    finally:
        ins.close(); coeff.close(); lower.close(); top.close()

def synthetic_pairs(n: int) -> list[tuple[bytes, bytes, str]]:
    out = []
    for i in range(n):
        e = bytearray(ELL_BYTES); g = bytearray(TOP_BYTES); e[(i * 7) // 4] = 1 + (i % 2); g[(i * 11) // 4] = (i + 1) % 3; out.append((bytes(e), bytes(g), sha(b"lift" + bytes([i]))))
    if n > 2: out[2] = (bytes(ELL_BYTES), bytes([2]) + bytes(TOP_BYTES - 1), sha(b"dependent"))
    return out

def selftest() -> None:
    require(unpack(pack([0, 1, 2, 0], 4), 4).tolist() == [0, 1, 2, 0], "codec")
    d = bytearray(pack([1, 0, 0, 0], 4)); axpy(d, pack([1, 0, 0, 0], 4), 1, 4); require(first_nonzero(d, 4) is None, "axpy")
    with tempfile.TemporaryDirectory(prefix="p1-connection-v2-") as td:
        root = Path(td); pins = {"fixture": True}; injected = PhysicalSource.dependency_injected(synthetic_pairs(8)); require(injected.fixture_pair(1)[0] == synthetic_pairs(8)[1][0], "source_adapter_fixture"); full = root / "full"; transduce((injected.fixture_pair(i) for i in range(8)), full, 8, pins)
        stop = root / "stop";
        try: transduce(synthetic_pairs(8), stop, 8, pins, stop_after=4)
        except RuntimeError as e: require(str(e).startswith("UNKNOWN_RESOURCE"), "stop")
        # orphan bytes are removed by genuine resume and must equal uninterrupted output.
        with (stop / "top.bin").open("ab") as f: f.write(b"\x00")
        transduce(synthetic_pairs(8), stop, 8, pins, resume=True)
        for name in ("coefficient.bin", "lower.bin", "top.bin", "instructions.jsonl", "manifest.json"): require((full / name).read_bytes() == (stop / name).read_bytes(), "resume_identity")
    print(json.dumps({"selftest": "PASS", "packed_kernel": "lookup_uint8", "resume": "byte_equal", "actual_replay": "DEFERRED_TO_GHA", "verified": False}, separators=(",", ":")))

def build(a: argparse.Namespace) -> None:
    bundle = authenticate_bundle(a); source = PhysicalSource(Path(a.p1_root).resolve(), bundle); pins = {"launch": bundle["launch"], "source_hashes": SOURCE_HASHES, "task554": [dict(x) for x in TASK554], "task712": TASK712_ARTIFACT, "p1_source_ancestry": {"source_run": "33677346616", "source_attempt": "1", "source_head": "22c6dddb43d107c05e65f53ad898823ae8ebe276", "prepare_body_sha256": "1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865", "parents": ["9ebcc7ad1141c20aeaff82eb4a83a9489dc492b30220547f23526b4fcdd8dc74", "d783bbe6c92c15a241eb78d0b25bca5e7c00f60799ce82f6df8b1d3ee7a202f6", "a6dcc904fc3e9daae008f72de7e83ffadcd39055d557621b9cdf06baea0e83ac", "642a4ec0ad6ad4ea659e84330e34006c767ca029203446cb64a17c151fefdb01"]}}
    try:
        stage = Path(a.staging).resolve(); resume = a.resume_checkpoint is not None
        if resume:
            # downloaded prefix is copied in place by the workflow; no truncating open occurs.
            require(stage.is_dir(), "resume_staging_required")
        if resume:
            cp = json.loads((stage / "checkpoint.json").read_text("ascii")); start = int(cp["cursor"])
            pairs = (source.pair(i) for i in range(start, ROWS))
        else:
            pairs = (source.pair(i) for i in range(ROWS))
        transduce(pairs, stage, ROWS, pins, resume=resume, skip_prefix=not resume)
        out = Path(a.out).resolve(); require(not out.exists(), "output_exists"); os.replace(stage, out)
    finally: source.close()

def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(); m = p.add_mutually_exclusive_group(required=True); m.add_argument("--selftest", action="store_true"); m.add_argument("--build", action="store_true")
    for n in ("p1-root", "prepare-root", "launch-manifest", "staging", "out", "resume-checkpoint", "p1-v9", "grade1", "prebuild", "semantic", "words"): p.add_argument("--" + n, type=Path)
    p.add_argument("--block-roots", nargs=4, type=Path); p.add_argument("--semantic-receipts", nargs=6, type=Path); p.add_argument("--semantic-checker-result", type=Path); p.add_argument("--semantic-checker-workflow-receipt", type=Path)
    return p
def main(argv: list[str] | None = None) -> int:
    a = parser().parse_args(argv)
    try:
        if a.selftest: selftest()
        else: require(all(getattr(a, x) is not None for x in ("p1_root", "prepare_root", "block_roots", "launch_manifest", "staging", "out", "p1_v9", "grade1", "prebuild", "semantic", "words", "semantic_receipts", "semantic_checker_result", "semantic_checker_workflow_receipt")), "build_arguments"); build(a)
        return 0
    except RuntimeError as e:
        print(json.dumps({"status": "UNKNOWN_RESOURCE", "error": str(e), "verified": False}, separators=(",", ":")), file=sys.stderr); return 2
    except Exception as e:
        print(json.dumps({"status": "REJECTED", "error": str(e), "verified": False}, separators=(",", ":")), file=sys.stderr); return 1
if __name__ == "__main__": raise SystemExit(main())
