#!/usr/bin/env python3
"""Independent checker for the v2 physical connection stream."""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, mmap, os, sys
from pathlib import Path
from typing import Any
import numpy as np

ROWS, ELL_WIDTH, TOP_WIDTH = 8059, 32260, 48384
COEFF_BYTES, ELL_BYTES, TOP_BYTES = (ROWS + 3) // 4, ELL_WIDTH // 4, TOP_WIDTH // 4
SCHEMA = "d972.r07.canonical-p1-physical-connection.v2"
STATUS = "CANONICAL_P1_PHYSICAL_CONNECTION_CANDIDATE"
P1_SCHEMA = "d972.r07.canonical-p1-dag-degree2-lift.v8"
TASK712 = {"id": 9915928157, "name": "d972-r07-grade2-maps-v4-33814194630-1", "archive_bytes": 22404961, "digest": "sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858"}
SOURCE_HASHES = {"p1_v9": "c05149e41e62b4aa78b483c61fb03570228ba7697d95d3cd10848758b8735ed9", "grade1_v4": "1fb4b29691f448782e7f7e2e2282e7067282bc619fb34b7214089c5a73e24dc4", "prebuild_v1": "acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8", "semantic_v5": "dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf", "words": "90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893"}
TASK554 = (9865061266, 9865238399, 9865242284, 9865193269, 9865239848)

def canon(v: Any) -> bytes: return (json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode("ascii")
def sha(v: bytes) -> str: return hashlib.sha256(v).hexdigest()
def need(ok: bool, msg: str) -> None:
    if not ok: raise ValueError(msg)
def digits(x: int) -> tuple[int, int, int, int]:
    need(0 <= x <= 80, "packed_byte_out_of_range"); return x % 3, (x // 3) % 3, (x // 9) % 3, (x // 27) % 3
D = np.asarray([digits(i) for i in range(81)], dtype=np.uint8)
A = np.empty((2, 81, 81), dtype=np.uint8)
for s in (1, 2):
    for u in range(81):
        for v in range(81): A[s - 1, u, v] = sum(((int(D[u, j]) - s * int(D[v, j])) % 3) * 3 ** j for j in range(4))
F = np.full(81, -1, dtype=np.int8); V = np.zeros(81, dtype=np.uint8)
for x in range(1, 81):
    for j, d in enumerate(D[x]):
        if d: F[x], V[x] = j, d; break

def unpack(raw: bytes, width: int) -> np.ndarray:
    need(len(raw) == (width + 3) // 4, "packed_length"); a = np.frombuffer(raw, dtype=np.uint8); need(not np.any(a > 80), "packed_byte")
    out = np.empty(width, dtype=np.uint8)
    for j in range(4): out[j::4] = D[a, j][:out[j::4].size]
    if width % 4: need(digits(int(a[-1]))[width % 4] == 0, "padding")
    return out
def pack(a: np.ndarray, width: int) -> bytes:
    a = np.asarray(a, dtype=np.uint8).reshape(-1); need(a.size == width and not np.any(a > 2), "pack_shape"); out = np.zeros((width + 3) // 4, dtype=np.uint8)
    for j in range(4): out[:(width + 3 - j) // 4] += (a[j::4] * 3 ** j).astype(np.uint8)
    if width % 4: need(digits(int(out[-1]))[width % 4] == 0, "padding")
    return out.tobytes()
def axpy(dst: bytearray, src: bytes, scalar: int, width: int) -> None:
    need(scalar in (1, 2) and len(src) == len(dst) == (width + 3) // 4, "axpy_shape"); u = np.frombuffer(dst, dtype=np.uint8); v = np.frombuffer(src, dtype=np.uint8); need(not np.any(u > 80) and not np.any(v > 80), "axpy_byte"); u[:] = A[scalar - 1, u, v]; unpack(bytes(u), width)
def unit(index: int) -> bytearray:
    out = bytearray(COEFF_BYTES); out[index // 4] = 3 ** (index % 4); return out
def first(raw: bytes | bytearray, width: int) -> tuple[int, int] | None:
    a = np.frombuffer(raw, dtype=np.uint8); need(len(a) == (width + 3) // 4 and not np.any(a > 80), "first_shape"); nz = np.flatnonzero(a)
    if not nz.size: return None
    i = int(nz[0]); j = int(F[int(a[i])]); return (4 * i + j, int(V[int(a[i])])) if 4 * i + j < width else None

def launch(path: Path) -> dict[str, Any]:
    raw = path.read_bytes(); v = json.loads(raw.decode("ascii")); need(raw == canon(v) and v.get("schema") == "d972.r07.canonical-p1-physical-connection.launch.v2", "launch"); need(v.get("task712_artifact") == TASK712 and isinstance(v.get("task554_artifacts"), list) and [x.get("id") for x in v["task554_artifacts"]] == list(TASK554), "launch_ancestry"); need(not any(x in v for x in ("ell", "g", "physical")), "caller_override"); return v
def exact(path: Path, digest: str, name: str) -> Any:
    raw = path.read_bytes(); need(sha(raw) == digest, "source_pin:" + name); sys.path.insert(0, str(path.parent)); spec = importlib.util.spec_from_file_location(name, path); need(spec and spec.loader, "loader"); mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod); return mod
def source_adapter(a: argparse.Namespace, p1_root: Path) -> tuple[Any, Any]:
    receipt_hashes = ("9caf8cbf04742b1400c5c63d765508308af72ef773050af5562221a082fd159a", "e9271d20739aee299620ef6e8d53dd940ea10ed1ab688bd61b69c7fb0ff4afc8", "7f34bb964665078727c7ed2b5e5165c50b1763003d573789d7406a6b06445eca", "6d8ebdf7b9495608c89779ecfd7ca8f3c1a84790fc8e2b6b6fc5dd292c530e6a", "a558c466862bf050bf8c850aaf47be633ae1f0bce9785f18b410cb0eff9f6d9d", "a3479e7ebc010fbfde4d42c95eebd8cf81cc5eeab9ef37ab77ba2284fb8b27c8")
    need(a.semantic_receipts and len(a.semantic_receipts) == 6, "semantic_receipt_bundle")
    for p, h in zip(a.semantic_receipts, receipt_hashes): need(sha(p.read_bytes()) == h, "semantic_receipt_pin")
    need(sha(a.semantic_checker_result.read_bytes()) == "405e1b26f971f67cb73129071a77346b126d0228c84219c2c3b0d879c63c99d5", "semantic_checker_pin")
    need(sha(a.semantic_checker_workflow_receipt.read_bytes()) == "323ca2603b9ff7c42449fc0e2421c190eedcd7cd62471b695dee991fb1b728eb", "semantic_workflow_pin")
    p1v9 = exact(a.p1_v9, SOURCE_HASHES["p1_v9"], "p1v9_checker"); g1 = exact(a.grade1, SOURCE_HASHES["grade1_v4"], "grade1_checker"); p2 = exact(a.prebuild, SOURCE_HASHES["prebuild_v1"], "prebuild_checker"); sem = exact(a.semantic, SOURCE_HASHES["semantic_v5"], "semantic_checker")
    prepare, _, _ = sem.authenticated_prepare(g1, a.prepare_root); deps = p1v9.load_dependencies(); blocks, roots = [], []
    for i, b in enumerate(a.block_roots):
        safe, body, _ = sem.block_envelope(b, i, prepare, g1, deps["structural"]); blocks.append(body); roots.append(safe)
    p1v9.validate_authenticated_dag(prepare, blocks); lazy = p1v9.LazyP1(p2, prepare, blocks, a.prepare_root, roots); context = g1.Context(json.loads(a.words.read_text("ascii"))); cache_file = (p1_root / "degree2.cache.bin").open("rb"); cache = mmap.mmap(cache_file.fileno(), 0, access=mmap.ACCESS_READ)
    def pair(i: int) -> tuple[bytes, bytes, str]:
        row = lazy.row(i); d0, d1, aux = p2.split_precision1(row); raw = cache[i * 36288:(i + 1) * 36288]; d2 = p2.grade1.unpack_trits(np.frombuffer(raw, dtype=np.uint8), 145152).reshape(4, 36288); p0, p1, p2row, paux = p2.aggregate_precision2(context, d0, d1, d2, aux); return pack(np.concatenate((p0.reshape(-1), p1.reshape(-1), paux)), ELL_WIDTH), pack(p2row.reshape(-1), TOP_WIDTH), sha(row.tobytes())
    return pair, (lazy, cache, cache_file)

def check_candidate(root: Path, pair: Any | None = None) -> dict[str, Any]:
    mraw = (root / "manifest.json").read_bytes(); m = json.loads(mraw.decode("ascii")); need(mraw == canon(m) and m.get("schema") == SCHEMA and m.get("status") == STATUS, "candidate_manifest"); need(m.get("offers") == ROWS and m.get("rank", 0) + m.get("dependent", 0) == ROWS and all(m.get(x) is False for x in ("A0", "COMMON", "COFINAL", "FAKE", "IHARA", "verified")), "candidate_counts")
    ancestry = m.get("source_ancestry", {}); need(ancestry.get("source_run") == "33677346616" and ancestry.get("source_attempt") == "1" and ancestry.get("source_head") == "22c6dddb43d107c05e65f53ad898823ae8ebe276", "candidate_source_ancestry")
    coeff = (root / "coefficient.bin").open("rb"); low = (root / "lower.bin").open("rb"); top = (root / "top.bin").open("rb"); cm = mmap.mmap(coeff.fileno(), 0, access=mmap.ACCESS_READ); lm = mmap.mmap(low.fileno(), 0, access=mmap.ACCESS_READ); tm = mmap.mmap(top.fileno(), 0, access=mmap.ACCESS_READ); need(len(cm) == ROWS * COEFF_BYTES and len(tm) == ROWS * TOP_BYTES and len(lm) == m["rank"] * ELL_BYTES, "store_sizes")
    pivots: dict[int, tuple[int, bytes, bytes, bytes]] = {}; leads: dict[int, int] = {}; rank = dep = 0; previous = "00" * 32; seen = set(); records = []
    try:
        with (root / "instructions.jsonl").open("rb") as stream:
            for i, line in enumerate(stream):
                r = json.loads(line.decode("ascii")); need(line == canon(r) and r.get("offer") == i, "instruction_order"); need(r.get("rolling_sha256") == sha(bytes.fromhex(previous) + canon({k: v for k, v in r.items() if k != "rolling_sha256"})), "rolling"); previous = r["rolling_sha256"]; need(r.get("kind") in ("pivot", "connection"), "kind")
                expected = pair(i) if pair is not None else None
                if expected is not None: need(r["ell_sha256"] == sha(expected[0]) and r["g_sha256"] == sha(expected[1]) and r["lift_row_sha256"] == expected[2], "source_mismatch")
                c = bytearray(cm[i * COEFF_BYTES:(i + 1) * COEFF_BYTES]); t = bytearray(tm[i * TOP_BYTES:(i + 1) * TOP_BYTES]); e = unit(i); ell = bytearray(expected[0]) if expected else bytearray(ELL_BYTES); g = bytearray(expected[1]) if expected else bytearray(TOP_BYTES)
                for pid, scalar in r["reductions"]:
                    need(pid in pivots and scalar in (1, 2), "reduction_parent"); _, pc, pl, pg = pivots[pid]; axpy(e, pc, scalar, ROWS); axpy(ell, pl, scalar, ELL_WIDTH); axpy(g, pg, scalar, TOP_WIDTH)
                rem = first(ell, ELL_WIDTH); need((r["kind"] == "pivot") == (rem is not None), "remainder_kind"); sigma = 2 if rem and rem[1] == 2 else (1 if rem else None); need(r.get("sigma") == sigma and r.get("lead") == (rem[0] if rem else None), "normalization_record")
                if sigma == 2: e = bytearray(pack((2 * unpack(bytes(e), ROWS)) % 3, ROWS)); ell = bytearray(pack((2 * unpack(bytes(ell), ELL_WIDTH)) % 3, ELL_WIDTH)); g = bytearray(pack((2 * unpack(bytes(g), TOP_WIDTH)) % 3, TOP_WIDTH))
                cbytes = bytes(cm[i * COEFF_BYTES:(i + 1) * COEFF_BYTES]); tbytes = bytes(tm[i * TOP_BYTES:(i + 1) * TOP_BYTES]); need(bytes(e) == cbytes and bytes(g) == tbytes, "replay_store"); need(sha(cbytes) == r["coefficient"]["sha256"] and sha(tbytes) == r["top"]["sha256"], "store_hash")
                if rem:
                    loff = rank * ELL_BYTES; lbytes = bytes(lm[loff:loff + ELL_BYTES]); need(bytes(ell) == lbytes and sha(lbytes) == r["lower"]["sha256"] and r["lower"]["offset"] == loff, "lower_store"); pivots[rank] = (rem[0], cbytes, lbytes, tbytes); leads[rem[0]] = rank; rank += 1
                else: dep += 1; need(r["lower"]["offset"] is None, "dependent_lower")
                need(r["rank"] == rank and r["dependent"] == dep, "counts"); records.append(r)
        need(len(records) == ROWS and rank == m["rank"] and dep == m["dependent"] and dep == ROWS - rank, "eof")
        return {"status": "PASS", "offers": len(records), "rank": rank, "dependent": dep, "rolling": previous, "verified": False}
    finally:
        for x in (cm, lm, tm): x.close()
        for x in (coeff, low, top): x.close()

def selftest() -> None:
    need(unpack(pack(np.asarray([0, 1, 2, 0], dtype=np.uint8), 4), 4).tolist() == [0, 1, 2, 0], "codec"); need(first(bytes([0]), 4) is None, "first"); print(json.dumps({"selftest": "PASS", "independent_source_replay": "READY", "actual_replay": "DEFERRED_TO_GHA", "verified": False}, separators=(",", ":")))
def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(); m = p.add_mutually_exclusive_group(required=True); m.add_argument("--selftest", action="store_true"); m.add_argument("--check", action="store_true"); p.add_argument("--candidate", type=Path); p.add_argument("--launch-manifest", type=Path); p.add_argument("--p1-root", type=Path); p.add_argument("--prepare-root", type=Path); p.add_argument("--block-roots", nargs=4, type=Path); p.add_argument("--p1-v9", type=Path); p.add_argument("--grade1", type=Path); p.add_argument("--prebuild", type=Path); p.add_argument("--semantic", type=Path); p.add_argument("--words", type=Path); p.add_argument("--semantic-receipts", nargs=6, type=Path); p.add_argument("--semantic-checker-result", type=Path); p.add_argument("--semantic-checker-workflow-receipt", type=Path); a = p.parse_args(argv)
    try:
        if a.selftest: selftest(); return 0
        need(all(getattr(a, x) is not None for x in ("candidate", "launch_manifest", "p1_root", "prepare_root", "block_roots", "p1_v9", "grade1", "prebuild", "semantic", "words", "semantic_receipts", "semantic_checker_result", "semantic_checker_workflow_receipt")), "check_arguments"); launch(a.launch_manifest); pair, resources = source_adapter(a, a.p1_root); result = check_candidate(a.candidate, pair); resources[0].close(); resources[1].close(); resources[2].close(); print(json.dumps(result, separators=(",", ":"))); return 0
    except RuntimeError as e: print(json.dumps({"status": "UNKNOWN_RESOURCE", "error": str(e), "verified": False}, separators=(",", ":")), file=sys.stderr); return 2
    except Exception as e: print(json.dumps({"status": "REJECTED", "error": str(e), "verified": False}, separators=(",", ":")), file=sys.stderr); return 1
if __name__ == "__main__": raise SystemExit(main())
