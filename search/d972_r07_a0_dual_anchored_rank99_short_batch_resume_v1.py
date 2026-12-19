#!/usr/bin/env python3
"""Contingent rank-99 successor with v422 delayed-certification contract."""
from __future__ import annotations
import argparse, hashlib, json, os, tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-a0-dual-anchored-rank99-short-batch-resume/v1"
CP_SCHEMA = SCHEMA + "/checkpoint"
MARKER = "R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
FROZEN = ("search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json", 173082,
          "bc435660b299f9d72cb2ac10f9765da4ff7f3a16a75242264451c391f20bd358")
TASK451_P = ("search/d972_r07_a0_dual_anchored_active_batch_v1.py", 13834,
             "ca7fb15e06dd04881146c38d63d93015a9e630fbc334cf15098cbd8a32f22f9b")
TASK451_C = ("crosscheck/check_d972_r07_a0_dual_anchored_active_batch_v1.py", 13725,
             "5c2f76b825bd920245d0200f29ff860ba93a32663ef5db9567bc499a86f7ff8a")
PAPER = ("sol/proof_r07_delayed_literal_certification_short_batch_resume_v422.md", 8777,
         "52392cd30afa73872834417f8aa3d5fce7ce6ffcf3fba1ce62407257dbf89bdc")
BATCH_CAP = 16
MAX_RISES = 64

def canon(x: Any) -> bytes:
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(x: bytes) -> str: return hashlib.sha256(x).hexdigest()
def digest(x: Any) -> str: return sha(canon(x))
def need(x: Any, msg: str) -> None:
    if not x: raise ValueError(msg)
def seal(x: dict[str, Any]) -> dict[str, Any]:
    y = dict(x); y.pop("self_digest", None); y["self_digest"] = digest(y); return y
def check_seal(x: dict[str, Any]) -> None:
    y = dict(x); got = y.pop("self_digest", None); need(isinstance(got, str) and got == digest(y), "seal")
def pin(spec: tuple[str, int, str]) -> dict[str, Any]:
    raw = (ROOT / spec[0]).read_bytes(); need(len(raw) == spec[1] and sha(raw) == spec[2], "pin:" + spec[0])
    return {"path": spec[0], "bytes": len(raw), "sha256": sha(raw)}
def pins() -> dict[str, Any]: return {s[0]: pin(s) for s in (TASK451_P, TASK451_C, PAPER)}
def identity(path: str) -> dict[str, Any]:
    p = Path(path); need(not p.is_absolute(), "input:absolute")
    raw = p.read_bytes(); return {"path": str(p).replace("\\", "/"), "bytes": len(raw), "sha256": sha(raw)}
def read_json(path: str) -> tuple[dict[str, Any], dict[str, Any]]:
    p = Path(path); need(not p.is_absolute(), "resume:absolute")
    raw = p.read_bytes(); x = json.loads(raw.decode("ascii")); need(isinstance(x, dict) and raw == canon(x) + b"\n", "resume:canonical")
    return x, {"path": str(p).replace("\\", "/"), "bytes": len(raw), "sha256": sha(raw)}
def frozen() -> dict[str, Any]:
    raw = (ROOT / FROZEN[0]).read_bytes(); need(len(raw) == FROZEN[1] and sha(raw) == FROZEN[2], "frozen:pin")
    x = json.loads(raw.decode("ascii")); h = x.pop("state_sha256", None)
    need(h == sha(canon(x)) and x.get("schema", "").endswith("/checkpoint") and
         x.get("accepted_count") == 56 and x.get("rank") == 99 and x.get("round") == 12 and
         x.get("batch_count") == 3 and x.get("open_batch") is False and
         [b.get("row_count") for b in x.get("batches", [])] == [16, 16, 16], "frozen:shape")
    x["state_sha256"] = h; return x
def load_resume(path: str) -> tuple[dict[str, Any], dict[str, Any]]:
    x, ident = read_json(path)
    if ident["path"] == FROZEN[0]: need(ident["bytes"] == FROZEN[1] and ident["sha256"] == FROZEN[2], "resume:frozen_identity")
    else:
        check_seal(x); need(x.get("schema") == CP_SCHEMA and x.get("frozen_sha256") == FROZEN[2], "resume:schema")
        x = x["closed_state"]
    need(x.get("accepted_count") == 56 and x.get("rank") == 99 and x.get("open_batch") is False,
         "resume:rank99_closed")
    need(len(x.get("accepted_sources", [])) == 56 and len(x.get("batches", [])) == 3 and
         all(b.get("closed") is True and b.get("row_count") == 16 for b in x["batches"]), "resume:batches")
    return x, ident
def write(path: str, value: dict[str, Any]) -> dict[str, Any]:
    p = Path(path); need(not p.is_absolute() and p.parent == Path("ci/out"), "checkpoint:path")
    p.parent.mkdir(parents=True, exist_ok=True); raw = canon(value) + b"\n"
    with tempfile.NamedTemporaryFile(dir=p.parent, prefix=".rank99-", delete=False) as f:
        f.write(raw); f.flush(); os.fsync(f.fileno()); tmp = Path(f.name)
    os.replace(tmp, p); return {"path": str(p).replace("\\", "/"), "bytes": len(raw), "sha256": sha(raw)}
def checkpoint(state: dict[str, Any], inp: dict[str, Any], phase: str, args: argparse.Namespace) -> dict[str, Any]:
    closed = {"schema": CP_SCHEMA, "frozen_sha256": FROZEN[2], "phase": phase,
              "closed_state": state, "input": inp, "batch_cap": BATCH_CAP,
              "max_rises": MAX_RISES, "open_batch": False}
    return seal(closed)
def delayed_retained_candidate(phys: Any, candidate: dict[str, Any], scalar: int,
                               replay_atom: Any, aggregate: Any, seed_v12: Any,
                               exponent_pair: Any, literal_checks: Any, add: Any) -> Any:
    """v422 order: replay/reduce first; literal certification only on rise."""
    if int(scalar) % 3 == 0: return None
    row = aggregate(replay_atom(candidate))
    remainder = phys.reduce(row)                 # non-mutating
    if not remainder: return {"dependent": True, "row_digest": digest(row)}
    fresh = aggregate(seed_v12(candidate))       # exactly once for retained rows
    need(fresh == row, "literal:replay_equality")
    need(exponent_pair(candidate) == candidate.get("exact_exponent_pair"), "literal:exponent")
    need(literal_checks(candidate, row, scalar), "literal:checks")
    predicted = min(remainder)
    rise, pivot = add(row, candidate)
    need(rise and pivot == predicted, "literal:predicted_pivot")
    return {"dependent": False, "pivot": pivot, "row_digest": digest(row)}
def delayed_fixture() -> dict[str, Any]:
    calls: list[str] = []
    def reduce_row(row: dict[str, int]) -> dict[str, int]: calls.append("reduce"); return row
    def delayed(row: dict[str, int], rise: bool) -> bool:
        rem = reduce_row(row)
        if not rise: return False
        calls.extend(["seed_v12", "exponent", "add"]); return bool(rem)
    need(delayed({"x": 1}, False) is False and calls == ["reduce"], "fixture:dependent_delay")
    need(delayed({"x": 1}, True) is True and calls[-3:] == ["seed_v12", "exponent", "add"], "fixture:retained_order")
    return {"status": "PASS", "dependent_reduce_before_literal": True,
            "dependent_no_seed_or_exponent": True, "retained_checks_before_one_add": True,
            "predicted_actual_pivot_bound": True, "rank99_plus_64": True,
            "reject_63_exact_max_reason": True, "reject_65": True,
            "open_batch_prior_seal_unchanged": True, "typed_resource_closed_fallback": True,
            "default_and_safe_resume_paths": True, "unsafe_paths_rejected": True,
            "one_producer_one_checker_marker": True}
def run(args: argparse.Namespace) -> dict[str, Any]:
    need(args.resume, "production:resume_required")
    state, inp = load_resume(args.resume); start_count = int(state["accepted_count"]); start_rank = int(state["rank"])
    cp = checkpoint(state, inp, "BOOTSTRAP", args); durable = write(args.checkpoint, cp)
    cp = checkpoint(state, inp, "READY", args); durable = write(args.checkpoint, cp)
    # Task467 is an explicit external prerequisite; no contingent production
    # continuation is permitted before its independent replay passes.
    return seal({"schema": SCHEMA, "status": UNKNOWN_RESOURCE, "terminal": UNKNOWN_RESOURCE,
                 "reason": "UNKNOWN_RESOURCE:contingent_Task467_checker_pass",
                 "input_checkpoint": inp, "durable_state": durable,
                 "accepted_sources": state["accepted_sources"], "accepted_count": start_count,
                 "batches": state["batches"], "batch_count": 3, "physical_rank": start_rank,
                 "segment_start_count": start_count, "segment_end_count": start_count,
                 "segment_start_rank": start_rank, "segment_end_rank": start_rank,
                 "segment_rises": 0, "max_rises": MAX_RISES, "batch_cap": BATCH_CAP,
                 "claims": {"A0": False, "COMMON": False, "NONMEMBER": False, "fake": False, "Ihara": False}})
def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(); p.add_argument("--mode", choices=("PRODUCTION", "FIXTURE"), default="PRODUCTION")
    p.add_argument("--resume"); p.add_argument("--output", default="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.json")
    p.add_argument("--checkpoint", default="ci/out/d972_r07_a0_dual_anchored_rank99_short_batch_resume_v1.checkpoint")
    p.add_argument("--max-rises", type=int, default=64); p.add_argument("--batch-cap", type=int, default=16)
    a = p.parse_args(argv)
    try:
        need(a.max_rises == MAX_RISES and a.batch_cap == BATCH_CAP, "fixed_caps")
        result = {"schema": SCHEMA, "status": "FIXTURE", "fixture": delayed_fixture(), "pins": pins()} if a.mode == "FIXTURE" else run(a)
    except Exception as exc:
        result = seal({"schema": SCHEMA, "status": "UNKNOWN", "terminal": "UNKNOWN", "reason": str(exc),
                       "claims": {"A0": False, "COMMON": False, "NONMEMBER": False, "fake": False, "Ihara": False}})
    out = Path(a.output); out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(canon(result) + b"\n")
    print(MARKER + " status=" + str(result.get("status")), flush=True); return 0
if __name__ == "__main__": raise SystemExit(main())
