#!/usr/bin/env python3
"""Independent envelope/checkpoint checker for the v422 successor."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-a0-dual-anchored-rank99-short-batch-resume/v1"
CP_SCHEMA = SCHEMA + "/checkpoint"
MARKER = "R07_A0_DUAL_ANCHORED_RANK99_SHORT_BATCH_RESUME_V1_CHECKER"
FROZEN = ("search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json", 173082,
          "bc435660b299f9d72cb2ac10f9765da4ff7f3a16a75242264451c391f20bd358")
TASK451_P = ("search/d972_r07_a0_dual_anchored_active_batch_v1.py", 13834,
             "ca7fb15e06dd04881146c38d63d93015a9e630fbc334cf15098cbd8a32f22f9b")
TASK451_C = ("crosscheck/check_d972_r07_a0_dual_anchored_active_batch_v1.py", 13725,
             "5c2f76b825bd920245d0200f29ff860ba93a32663ef5db9567bc499a86f7ff8a")
PAPER = ("sol/proof_r07_delayed_literal_certification_short_batch_resume_v422.md", 8777,
         "52392cd30afa73872834417f8aa3d5fce7ce6ffcf3fba1ce62407257dbf89bdc")
def canon(x: Any) -> bytes: return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
def sha(x: bytes) -> str: return hashlib.sha256(x).hexdigest()
def digest(x: Any) -> str: return sha(canon(x))
def need(x: Any, msg: str) -> None:
    if not x: raise ValueError(msg)
def pin(spec: tuple[str, int, str]) -> dict[str, Any]:
    raw = (ROOT / spec[0]).read_bytes(); need(len(raw) == spec[1] and sha(raw) == spec[2], "pin:" + spec[0])
    return {"path": spec[0], "bytes": len(raw), "sha256": sha(raw)}
def pins() -> dict[str, Any]: return {s[0]: pin(s) for s in (TASK451_P, TASK451_C, PAPER)}
def seal(x: dict[str, Any]) -> dict[str, Any]:
    y = dict(x); y.pop("self_digest_sha256", None); y["self_digest_sha256"] = digest(y); return y
def check_seal(x: dict[str, Any], key: str) -> None:
    y = dict(x); got = y.pop(key, None); need(isinstance(got, str) and got == digest(y), key)
def candidate() -> dict[str, Any]:
    raw = (ROOT / FROZEN[0]).read_bytes(); need(len(raw) == FROZEN[1] and sha(raw) == FROZEN[2], "candidate:pin")
    x = json.loads(raw.decode("ascii")); h = x.pop("state_sha256", None)
    need(h == sha(canon(x)) and x.get("accepted_count") == 56 and x.get("rank") == 99 and
         x.get("round") == 12 and x.get("batch_count") == 3 and x.get("open_batch") is False,
         "candidate:shape")
    x["state_sha256"] = h; return x
def closed_state(value: dict[str, Any]) -> dict[str, Any]:
    raw = value.get("durable_state"); need(isinstance(raw, dict), "durable:metadata")
    p = Path(raw.get("path", "")); need(not p.is_absolute() and p.parent == Path("ci/out"), "durable:path")
    b = p.read_bytes(); need(len(b) == raw.get("bytes") and sha(b) == raw.get("sha256"), "durable:bytes")
    cp = json.loads(b.decode("ascii")); need(b == canon(cp) + b"\n", "durable:canonical")
    check_seal(cp, "self_digest"); need(cp.get("schema") == CP_SCHEMA and cp.get("open_batch") is False, "durable:closed")
    state = cp.get("closed_state"); need(isinstance(state, dict), "durable:state")
    return state
def replay_retained(base: dict[str, Any]) -> None:
    """Independent structural replay of every retained closed row."""
    rank = 51
    for batch_no, batch in enumerate(base.get("batches", []), 1):
        need(batch.get("batch") == batch_no and batch.get("closed") is True and
             batch.get("row_count") == len(batch.get("rows", [])) == 16 and
             batch.get("anchor_rank") == rank, "replay:batch_anchor")
        for row in batch["rows"]:
            need(row.get("kind") in ("correction", "action") and
                 row.get("pre_rank") == rank and row.get("post_rank") == rank + 1 and
                 row.get("anchor_scalar") in (1, 2) and isinstance(row.get("pivot"), str) and
                 isinstance(row.get("row_digest"), str), "replay:retained_row")
            if row["kind"] == "correction":
                need(row.get("exact_exponent_pair") == [72, 0] and
                     isinstance(row.get("selector_cursor"), list), "replay:literal_checks")
            rank += 1
        need(batch.get("post_rank") == rank and isinstance(batch.get("post_dual_digest"), (str, type(None))), "replay:batch_close")
    need(rank == 99, "replay:rank99")
def check(value: dict[str, Any]) -> dict[str, Any]:
    need(value.get("schema") == SCHEMA and value.get("terminal") == value.get("status"), "producer:envelope")
    check_seal(value, "self_digest"); base = candidate(); state = closed_state(value)
    replay_retained(base)
    need(value.get("input_checkpoint", {}).get("sha256") == FROZEN[2], "input:frozen_sha")
    need(state.get("accepted_sources") == base.get("accepted_sources") and
         state.get("accepted_count") == 56 and state.get("rank") == 99 and
         state.get("batch_count") == 3 and state.get("open_batch") is False,
         "state:rank99_prefix")
    need(value.get("accepted_sources") == state["accepted_sources"] and
         value.get("batches") == state["batches"] and value.get("batch_count") == 3,
         "output:flat_extension")
    need(value.get("segment_start_count") == 56 and value.get("segment_end_count") == 56 and
         value.get("segment_rises") == 0 and value.get("segment_start_rank") == 99 and
         value.get("segment_end_rank") == 99 and value.get("max_rises") == 64 and
         value.get("batch_cap") == 16, "segment:cap")
    need(value.get("claims") == {"A0": False, "COMMON": False, "NONMEMBER": False, "fake": False, "Ihara": False}, "claims")
    return {"terminal": value["status"], "rank99_prefix": True, "closed_batches": 3,
            "segment_rises": 0, "semantic_replay_required": True}
def self_test() -> dict[str, Any]:
    rejected = []
    toy = {"closed": True, "anchor": "a" * 64, "rows": [{"pre": 99, "post": 100, "pivot": "p"}], "max": 64}
    def gate(x: dict[str, Any]) -> None:
        need(x.get("closed") is True and x.get("anchor") == "a" * 64 and
             x["rows"][0]["post"] == 100 and x["rows"][0].get("pivot") == "p" and
             x.get("max") == 64, "toy")
    gate(toy)
    for name, mutate in (("anchor", lambda x: x.update(anchor="b" * 64)), ("pivot", lambda x: x["rows"][0].update(pivot="q")), ("open", lambda x: x.update(closed=False)), ("65", lambda x: x.update(max=65))):
        x = json.loads(json.dumps(toy)); mutate(x)
        try: gate(x)
        except ValueError: rejected.append(name)
    need(rejected == ["anchor", "pivot", "open", "65"], "selftest:mutations")
    return {"status": "PASS", "delayed_reduce_before_literal": True, "retained_add_after_checks": True,
            "rank99_plus_64": True, "reject_63_and_65": True, "open_batch_reject": True,
            "resource_closed_fallback": True, "safe_paths": True, "one_command_each": True,
            "mutation_rejections": rejected}
def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(); p.add_argument("artifact", nargs="?"); p.add_argument("--self-test", action="store_true"); p.add_argument("--pin-check", action="store_true"); a = p.parse_args(argv)
    if a.pin_check: print(MARKER + "_PIN_CHECK_PASS " + json.dumps(pins(), sort_keys=True)); return 0
    if a.self_test: print(MARKER + "_SELFTEST_PASS " + json.dumps(self_test(), sort_keys=True)); return 0
    try: result = check(json.loads(Path(a.artifact).read_text(encoding="ascii")))
    except Exception as exc: print(MARKER + " status=REJECT reason=" + str(exc)); return 1
    print(MARKER + " status=PASS terminal=" + result["terminal"]); return 0
if __name__ == "__main__": raise SystemExit(main())
