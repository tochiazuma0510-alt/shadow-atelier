#!/usr/bin/env python3
"""Task472 actual-owner rank-99 continuation (v424)."""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
import tempfile
import time
import types
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-a0-dual-anchored-rank99-actual-owner/v2"
CP_SCHEMA = SCHEMA + "/checkpoint"
MARKER = "R07_A0_DUAL_ANCHORED_RANK99_ACTUAL_OWNER_V2"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
BATCH_CAP = 16
MAX_RISES = 64

C99 = ("search/certs/d972_r07_a0_dual_anchored_rank99_candidate_v1.json", 173082,
       "bc435660b299f9d72cb2ac10f9765da4ff7f3a16a75242264451c391f20bd358")
RANK51 = ("search/certs/d972_r07_a0_actual_tau_free_rank51_checkpoint_v1.json", 10934,
          "a83959e4c9fcfa79093c712e82164d47c31b78c9fc00b512f7adac9413c481f4")
TASK451_P = ("search/d972_r07_a0_dual_anchored_active_batch_v1.py", 13834,
             "ca7fb15e06dd04881146c38d63d93015a9e630fbc334cf15098cbd8a32f22f9b")
TASK451_C = ("crosscheck/check_d972_r07_a0_dual_anchored_active_batch_recovered_v2.py", 14442,
             "1d1080cd3e130d987316feefd820215f495cd6320aa5eca764fd2f8997f0c424")
PAPER = ("sol/proof_r07_rank99_actual_owner_transform_v424.md", 7009,
         "f2e2103f214e6d7c15f5d1c2bc84cd100cd37a69634c381793a42a20e8bad2d9")
TASK451_V3 = ("search/d972_r07_a0_actual_tau_free_rank_ladder_v3.py", 12215,
              "0140447110cfa568a77300bd7d43d51c622597704b7b91ed5209c63168c9ef37")
C99_OLD_BINDING = "a9568c6aa47b924ec818bd68b851ce136394b9d4a30af8d37cf3c70bae8a841a"
C99_STATE_SHA = "f2de40c3b16053464b8cf7d397f8fd05ca4439a46ca7e45df93e60bbc11a312d"
RANK51_STATE_SHA = "22dcfdfb396524ea5853488aa2ad52d28b4f7d10164123bc83f121e59dd83159"

_BINDING_BODY = {"schema": SCHEMA, "task451_producer": list(TASK451_P),
                 "task451_checker": list(TASK451_C), "c99": list(C99),
                 "rank51": list(RANK51), "paper": list(PAPER)}


def canon(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def digest(value: Any) -> str:
    return sha(canon(value))


BINDING = digest(_BINDING_BODY)
HEX = set("0123456789abcdef")


def need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def sealed(value: dict[str, Any]) -> dict[str, Any]:
    out = dict(value)
    out.pop("state_sha256", None)
    out.pop("self_digest_sha256", None)
    out["state_sha256"] = digest(out)
    return out


def result_sealed(value: dict[str, Any]) -> dict[str, Any]:
    out = dict(value)
    out.pop("self_digest_sha256", None)
    out["self_digest_sha256"] = digest(out)
    return out


def hex64(value: Any) -> bool:
    return isinstance(value, str) and len(value) == 64 and set(value) <= HEX


def pivot_hex(value: Any) -> bool:
    if not isinstance(value, str) or not value or len(value) % 2 or set(value) - HEX:
        return False
    try:
        return bytes.fromhex(value).hex() == value
    except ValueError:
        return False


def pin(spec: tuple[str, int, str]) -> dict[str, Any]:
    raw = (ROOT / spec[0]).read_bytes()
    need(len(raw) == spec[1] and sha(raw) == spec[2], "pin:" + spec[0])
    return {"path": spec[0], "bytes": len(raw), "sha256": sha(raw)}


def load_pinned(spec: tuple[str, int, str], name: str) -> Any:
    path = ROOT / spec[0]
    raw = path.read_bytes()
    need(len(raw) == spec[1] and sha(raw) == spec[2], "pin:" + spec[0])
    module_spec = importlib.util.spec_from_file_location(name, path)
    need(module_spec is not None and module_spec.loader is not None, "loader:" + spec[0])
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def pins() -> dict[str, Any]:
    return {name: pin(spec) for name, spec in (("task451_producer", TASK451_P),
                                                 ("task451_checker", TASK451_C),
                                                 ("c99", C99), ("rank51", RANK51),
                                                 ("paper", PAPER))}


def canonical_input_path(path: str) -> Path:
    need(isinstance(path, str) and path == path.strip(), "input:whitespace")
    p = Path(path)
    need(not p.is_absolute() and len(p.parts) == 3 and p.parts[:2] == ("search", "certs"),
         "input:path")
    tail = p.parts[2]
    need(tail.endswith(".json") and len(tail) > 5 and ".." not in tail, "input:suffix")
    need(all(c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-" for c in tail),
         "input:unsafe")
    root = (ROOT / "search" / "certs").resolve()
    resolved = p.resolve()
    need(not p.is_symlink() and resolved.parent == root and resolved == ROOT / p,
         "input:symlink_escape")
    return p


def read_canonical(path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    raw = path.read_bytes()
    value = json.loads(raw.decode("ascii"))
    need(isinstance(value, dict) and raw == canon(value) + b"\n", "input:canonical")
    return value, {"path": path.as_posix(), "bytes": len(raw), "sha256": sha(raw)}


def verify_identity(identity: dict[str, Any], label: str) -> None:
    need(isinstance(identity, dict) and isinstance(identity.get("path"), str) and
         isinstance(identity.get("bytes"), int) and hex64(identity.get("sha256")),
         label + ":shape")
    path = canonical_input_path(identity["path"])
    raw = path.read_bytes()
    need(len(raw) == identity["bytes"] and sha(raw) == identity["sha256"], label + ":bytes")


def check_old_digest_fields(record: dict[str, Any], prefix: bool = False) -> None:
    for key in ("row_digest", "pivot", "adjoint_digest"):
        need(hex64(record.get(key)) if key != "pivot" else pivot_hex(record.get(key)),
             "old:" + key)
    need(record.get("kind") in {"correction", "action"}, "old:kind")
    if prefix:
        for key in ("pre_dual_digest", "pre_remainder_digest", "post_dual_digest",
                    "post_remainder_digest"):
            need(hex64(record.get(key)), "old:" + key)


def authenticate_c99() -> dict[str, Any]:
    raw = (ROOT / C99[0]).read_bytes()
    need(len(raw) == C99[1] and sha(raw) == C99[2], "c99:pin")
    value = json.loads(raw.decode("ascii"))
    need(raw == canon(value) + b"\n", "c99:canonical")
    body = dict(value)
    state_sha = body.pop("state_sha256", None)
    need(state_sha == C99_STATE_SHA and state_sha == digest(body), "c99:seal")
    need(value.get("schema") == "d972-r07-a0-dual-anchored-active-batch/v1/checkpoint" and
         value.get("binding") == C99_OLD_BINDING and value.get("frozen_sha256") == RANK51[2],
         "c99:binding")
    need(value.get("accepted_count") == 56 and len(value.get("accepted_sources", [])) == 56 and
         value.get("rank") == 99 and value.get("round") == 12 and
         value.get("batch_count") == 3 and value.get("open_batch") is False,
         "c99:shape")
    rank51_raw = (ROOT / RANK51[0]).read_bytes()
    need(len(rank51_raw) == RANK51[1] and sha(rank51_raw) == RANK51[2], "rank51:pin")
    rank51 = json.loads(rank51_raw.decode("ascii"))
    rank51_body = dict(rank51)
    rank51_hash = rank51_body.pop("state_sha256", None)
    need(rank51_raw == canon(rank51) + b"\n" and rank51_hash == RANK51_STATE_SHA and
         rank51_hash == digest(rank51_body), "rank51:seal")
    need(rank51.get("rank") == 51 and rank51.get("accepted_count") == 8 and
         rank51.get("round") == 9 and len(rank51.get("accepted_sources", [])) == 8,
         "rank51:shape")
    need(value["accepted_sources"][:8] == rank51["accepted_sources"], "c99:rank51_prefix")
    for index, record in enumerate(value["accepted_sources"][:8]):
        check_old_digest_fields(record, True)
        need(record.get("kind") == "correction" and record.get("old_rank") == 43 + index and
             record.get("new_rank") == 44 + index and record.get("round") == index + 1 and
             record.get("scalar") in (1, 2), "c99:prefix_record")
    flat: list[dict[str, Any]] = []
    expected_rank = 51
    for batch_no, batch in enumerate(value["batches"], 1):
        need(batch.get("batch") == batch_no and batch.get("closed") is True and
             batch.get("row_count") == 16 and len(batch.get("rows", [])) == 16 and
             batch.get("anchor_rank") == expected_rank and
             batch.get("post_rank") == expected_rank + 16 and
             hex64(batch.get("anchor_dual_digest")) and hex64(batch.get("anchor_remainder_digest")) and
             hex64(batch.get("post_remainder_digest")) and hex64(batch.get("post_dual_digest")),
             "c99:batch_shape")
        for row_index, record in enumerate(batch["rows"]):
            check_old_digest_fields(record)
            need(record.get("pre_rank") == expected_rank + row_index and
                 record.get("post_rank") == expected_rank + row_index + 1 and
                 record.get("anchor_scalar") in (1, 2), "c99:batch_row")
            if record["kind"] == "correction":
                need(isinstance(record.get("selector_cursor"), list) and
                     len(record["selector_cursor"]) == 4 and
                     record.get("exact_exponent_pair") == [72, 0], "c99:literal_shape")
            flat.append(record)
        expected_rank += 16
    need(expected_rank == 99 and flat == value["accepted_sources"][8:], "c99:flattening")
    profile = value.get("current_dual_profile")
    need(isinstance(profile, dict) and profile.get("physical_rank") == 99 and
         hex64(profile.get("dual_digest")) and hex64(profile.get("remainder_digest")),
         "c99:profile")
    value["state_sha256"] = state_sha
    return value


def _flat_appended(batches: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [row for batch in batches for row in batch.get("rows", [])]


def segment_gate(segments: list[dict[str, Any]], appended: list[dict[str, Any]]) -> None:
    batch_map = {batch.get("batch"): batch for batch in appended
                 if isinstance(batch, dict) and isinstance(batch.get("batch"), int)}
    previous: tuple[int, int, int, int] | None = None
    for segment in segments:
        need(segment.get("closed") is True, "segment:open")
        start = (segment.get("start_batch"), segment.get("start_count"),
                 segment.get("start_rank"), segment.get("start_round"))
        end = (segment.get("end_batch"), segment.get("end_count"),
               segment.get("end_rank"), segment.get("end_round"))
        need(all(isinstance(x, int) for x in start + end), "segment:types")
        need(previous is None and start == (3, 56, 99, 12) or
             previous is not None and start == previous, "segment:contiguous")
        rises = segment.get("new_rises")
        batch_span = end[0] - start[0]
        span = [batch_map.get(number) for number in range(start[0] + 1, end[0] + 1)]
        need(0 < batch_span <= len(appended) and len(span) == batch_span and
             all(isinstance(batch, dict) for batch in span) and
             all(isinstance(batch.get("row_count"), int) and
                 batch.get("row_count") == len(batch.get("rows", [])) for batch in span),
             "segment:batches")
        span_rises = sum(batch["row_count"] for batch in span)
        need(isinstance(rises, int) and 0 < rises <= MAX_RISES and
             rises == end[1] - start[1] == end[2] - start[2] == span_rises,
             "segment:rises")
        need(end[0] >= 3 and isinstance(segment.get("input_checkpoint"), dict) and
             isinstance(segment.get("prior_state_seal"), str) and
             hex64(segment.get("prior_state_seal")), "segment:identity")
        need(segment.get("input_checkpoint_bytes") == segment["input_checkpoint"].get("bytes") and
             segment.get("input_checkpoint_sha256") == segment["input_checkpoint"].get("sha256"),
             "segment:input_identity_metadata")
        previous = end
    if appended:
        need(segments and segments[-1]["end_batch"] == 3 + len(appended), "segment:append_end")


def validate_appended_batches(appended: list[dict[str, Any]], base: dict[str, Any]) -> None:
    rank = 99
    for expected, batch in enumerate(appended, 4):
        rows = batch.get("rows", [])
        need(batch.get("batch") == expected and batch.get("closed") is True and
             batch.get("row_count") == len(rows) and 0 < len(rows) <= BATCH_CAP and
             batch.get("anchor_rank") == rank and
             batch.get("post_rank") == rank + len(rows), "append:batch_shape")
        for index, row in enumerate(rows):
            need(row.get("pre_rank") == rank + index and
                 row.get("post_rank") == rank + index + 1 and
                 row.get("anchor_scalar") in (1, 2) and pivot_hex(row.get("pivot")) and
                 hex64(row.get("row_digest")), "append:row_shape")
            if row.get("kind") == "correction":
                need(isinstance(row.get("predicted_pivot"), str) and
                     row.get("predicted_pivot") == row.get("pivot") and
                     isinstance(row.get("selector_cursor"), list) and
                     len(row["selector_cursor"]) == 4 and
                     isinstance(row.get("exact_exponent_pair"), list) and
                     len(row["exact_exponent_pair"]) == 2 and hex64(row.get("adjoint_digest")),
                     "append:correction_shape")
            else:
                need(row.get("kind") == "action" and isinstance(row.get("action_source"), dict) and
                     row.get("selector_cursor", [None])[0] == "action" and
                     isinstance(row.get("predicted_pivot"), str), "append:action_shape")
        need(hex64(batch.get("anchor_dual_digest")) and
             hex64(batch.get("anchor_remainder_digest")) and
             hex64(batch.get("post_remainder_digest")) and
             (batch.get("post_dual_digest") is None or hex64(batch.get("post_dual_digest"))),
             "append:batch_seals")
        rank += len(rows)
    flat = base["accepted_sources"] + _flat_appended(appended)
    need(rank == 99 + len(_flat_appended(appended)), "append:rank")
    return None


def validate_closed_state(state: dict[str, Any], c99: dict[str, Any], identity: dict[str, Any],
                          check_chain: bool = True) -> None:
    need(state.get("schema") == CP_SCHEMA and state.get("binding") == BINDING and
         state.get("open_batch") is False and state.get("phase") in {"BOOTSTRAP", "READY", "CLOSED"},
         "state:binding")
    body = dict(state)
    got = body.pop("state_sha256", None)
    need(isinstance(got, str) and got == digest(body), "state:seal")
    need(state.get("c99_identity") == {"path": C99[0], "bytes": C99[1], "sha256": C99[2]} and
         state.get("c99_state_sha256") == C99_STATE_SHA and
         state.get("base_prefix") == c99["accepted_sources"][:8] and
         state.get("base_batches") == c99["batches"], "state:c99_prefix")
    appended = state.get("appended_batches")
    need(isinstance(appended, list), "state:appended_type")
    validate_appended_batches(appended, c99)
    need(state.get("batches") == c99["batches"] + appended and
         state.get("accepted_sources") == c99["accepted_sources"] + _flat_appended(appended) and
         state.get("accepted_count") == 56 + len(_flat_appended(appended)) and
         state.get("batch_count") == 3 + len(appended) and
         state.get("rank") == 99 + len(_flat_appended(appended)) and
         isinstance(state.get("round"), int) and state["round"] >= 12,
         "state:flattening")
    need(isinstance(state.get("current_dual_profile"), (dict, type(None))), "state:profile")
    segments = state.get("segments")
    need(isinstance(segments, list), "state:segments")
    segment_gate(segments, appended)
    need(isinstance(state.get("input_checkpoint"), dict) and
         state.get("input_checkpoint") == identity, "state:input_identity")
    if check_chain:
        segment_chain_gate(state, c99)


def state_from_c99(c99: dict[str, Any], identity: dict[str, Any]) -> dict[str, Any]:
    value = {"schema": CP_SCHEMA, "binding": BINDING,
             "c99_identity": {"path": C99[0], "bytes": C99[1], "sha256": C99[2]},
             "c99_state_sha256": C99_STATE_SHA, "base_prefix": c99["accepted_sources"][:8],
             "base_batches": c99["batches"], "appended_batches": [],
             "batches": c99["batches"], "accepted_sources": c99["accepted_sources"],
             "accepted_count": 56, "batch_count": 3, "rank": 99, "round": 12,
             "current_dual_profile": c99["current_dual_profile"], "segments": [],
             "input_checkpoint": identity, "phase": "BOOTSTRAP", "open_batch": False}
    return sealed(value)


def segment_chain_gate(state: dict[str, Any], c99: dict[str, Any]) -> None:
    """Recompute the READY predecessor seal once for each segment."""
    segments = state.get("segments", [])
    for index, segment in enumerate(segments):
        identity = segment.get("input_checkpoint")
        need(isinstance(identity, dict), "segment:chain_identity")
        verify_identity(identity, "segment:chain_identity")
        if identity["path"] == C99[0]:
            need(identity == {"path": C99[0], "bytes": C99[1], "sha256": C99[2]},
                 "segment:c99_identity")
            input_state = state_from_c99(c99, identity)
        else:
            input_path = canonical_input_path(identity["path"])
            input_state, input_id = read_canonical(input_path)
            need(input_id == identity, "segment:input_identity")
            prior_identity = input_state.get("input_checkpoint")
            need(isinstance(prior_identity, dict), "segment:input_prior_identity")
            verify_identity(prior_identity, "segment:input_prior_identity")
            validate_closed_state(input_state, c99, prior_identity, check_chain=False)
            need(input_state.get("phase") in {"READY", "CLOSED"}, "segment:input_phase")
        need(input_state.get("segments") == segments[:index], "segment:input_prefix")
        need(input_state.get("accepted_count") == segment.get("start_count") and
             input_state.get("rank") == segment.get("start_rank") and
             input_state.get("batch_count") == segment.get("start_batch") and
             input_state.get("round") == segment.get("start_round"),
             "segment:input_start")
        ready = sealed(dict(input_state, phase="READY",
                            input_checkpoint=identity, open_batch=False))
        need(segment.get("prior_state_seal") == ready["state_sha256"],
             "segment:prior_state_seal")


def load_resume(path: str, c99: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any], bool]:
    p = canonical_input_path(path)
    value, identity = read_canonical(p)
    if identity["path"] == C99[0]:
        need(identity["bytes"] == C99[1] and identity["sha256"] == C99[2], "resume:c99_identity")
        state = state_from_c99(c99, identity)
        return state, identity, True
    prior_identity = value.get("input_checkpoint")
    need(isinstance(prior_identity, dict), "resume:prior_identity")
    verify_identity(prior_identity, "resume:prior_identity")
    validate_closed_state(value, c99, prior_identity)
    need(value.get("phase") in {"READY", "CLOSED"}, "resume:phase")
    return value, identity, False


def write_checkpoint(path: str, state: dict[str, Any]) -> dict[str, Any]:
    p = Path(path)
    need(not p.is_absolute() and p.parent == Path("ci/out"), "checkpoint:path")
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = canon(state) + b"\n"
    with tempfile.NamedTemporaryFile(dir=p.parent, prefix=".task472-", delete=False) as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
        temp = Path(stream.name)
    os.replace(temp, p)
    return {"path": p.as_posix(), "bytes": len(raw), "sha256": sha(raw),
            "accepted_count": state["accepted_count"], "rank": state["rank"],
            "batch_count": state["batch_count"], "phase": state["phase"],
            "state_sha256": state["state_sha256"]}


def boundary(args: argparse.Namespace, started: float, phase: str) -> None:
    elapsed = time.monotonic() - started
    if args.seconds is not None and elapsed >= float(args.seconds):
        raise RuntimeError("UNKNOWN_RESOURCE:" + phase + ":time_limit")
    if args.rss_bytes is not None:
        try:
            import resource
            rss = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss) * 1024
            if rss >= int(args.rss_bytes):
                raise RuntimeError("UNKNOWN_RESOURCE:" + phase + ":rss_limit")
        except ImportError:
            pass


def resource_reason(reason: Any) -> bool:
    if not isinstance(reason, str) or not reason.startswith(UNKNOWN_RESOURCE + ":"):
        return False
    return reason == UNKNOWN_RESOURCE + ":max_rises" or reason.endswith(":time_limit") or reason.endswith(":rss_limit")


def cap_gate(reason: Any, rises: Any) -> None:
    need(isinstance(rises, int) and 0 <= rises <= MAX_RISES, "cap:rises")
    if reason == UNKNOWN_RESOURCE + ":max_rises":
        need(rises == MAX_RISES, "cap:exact_max_rises")


def build_physical(args: argparse.Namespace, started: float) -> tuple[Any, Any, Any, Any, Any, Any, Any]:
    boundary(args, started, "module_load")
    owner = load_pinned(TASK451_P, "task472_task451_owner")
    v3 = owner.v3
    v1 = owner.load(v3.b.V1, "task472_task451_v1")
    v4 = v1.load(v1.V4, "task472_task451_v4")
    m = v4.load_v1()
    m.RUN_STARTED = started
    m.MARKER = MARKER
    v12 = m.load(m.V12, "task472_task451_v12")
    p435 = m.load(m.P435, "task472_task451_p435")
    p179 = m.load(m.P179, "task472_task451_p179")
    P = v4.adapt(m, m.prefix(v12, p435, args))
    P["started"] = started
    boundary(args, started, "physical_construction")
    return owner, v1, v3, m, v12, p179, P


def pair(dual: dict[bytes, int], row: dict[bytes, int], bmod: Any) -> int:
    return bmod.pair(dual, row)


def model179(p179: Any, P: dict[str, Any]) -> Any:
    g = P.get("g760")
    word = list(g if isinstance(g, (list, tuple)) else g.get("word") if isinstance(g, dict) else g.word)
    runtime = {"old": P["runtime"].old, "e3": P["runtime"].e3, "e4": P["runtime"].e4,
               "p176": P["p176"], "bridge": {"g760": {"word": word}}}
    return p179.AllSevenModel(runtime)


def formula_bundle(P: dict[str, Any], m: Any, p179: Any, raw_dual: dict[Any, int], args: argparse.Namespace,
                   bmod: Any) -> tuple[Any, list[dict[str, Any]], list[int], dict[str, Any]]:
    model = model179(p179, P)
    formulas: list[dict[str, Any]] = []
    coords: set[int] = set()
    dual = P["dual"]
    n1 = dual.get(b"N\x01", 0)
    n2 = dual.get(b"N\x02", 0)
    ids = [P["p176"]["packed_joint_blob"](P["runtime"].e3.identity, "task472 identity") for _ in range(5)]
    ids += [P["p176"]["packed_joint_blob"](P["runtime"].e4.identity, "task472 identity") for _ in range(5)]
    for index, word in enumerate(P["pres"]["relators"], 1):
        boundary(args, P["started"], "formula_seed")
        formula = model.occurrence_data(word, raw_dual)
        ex, ey = P["v12"].v3.exp_pair(list(word))
        need(ex % 18 == 0 and ey % 18 == 0, "formula:exponent")
        K = (int(n1) * (ex // 18) + int(n2) * (ey // 18)) % 3
        merged = {(int(c), target): int(v) % 3 for (c, target), v in formula["merged"].items() if int(v) % 3}
        coords.update(c for c, _ in merged)
        fresh = P["v12"].aggregate(P["v12"].seed_v12(P["model"], P["runtime"].old,
                                                        P["owner"], P["p176"], P["q"], list(word)))
        need((K + model.formula_scalar(formula, ids)) % 3 == pair(P["dual"], fresh, bmod),
             "formula:identity")
        formulas.append({"seed_index": index, "K": K, "merged": merged,
                         "required_coordinates": sorted({c for c, _ in merged})})
    return model, formulas, sorted(coords), {"raw": raw_dual}


def selector_literal(P: dict[str, Any], m: Any, p179: Any, sf: Any, model: Any,
                     formulas: list[dict[str, Any]], record: dict[str, Any],
                     dual: dict[bytes, int], adjoint_digest: str) -> tuple[dict[bytes, int], int, dict[str, Any]]:
    cursor = record.get("selector_cursor")
    need(isinstance(cursor, list) and len(cursor) == 4, "selector:cursor")
    seed, coordinate, target_hex, ordinal = cursor
    need(isinstance(seed, int) and 1 <= seed <= len(formulas) and isinstance(coordinate, int) and
         isinstance(ordinal, int) and 0 <= ordinal < 9 and record.get("seed_index") == seed,
         "selector:cursor_type")
    formula = formulas[seed - 1]
    target = bytes.fromhex(target_hex)
    need((coordinate, target) in formula["merged"], "selector:target")
    fibre = sf.canonical(coordinate, target)
    need(fibre is not None, "selector:fibre")
    eta = sf.ensure_kernel_prefix(coordinate, 9)[ordinal]
    candidate = sf.kernel_candidate(fibre, eta)
    delta = list(candidate["source_word"])
    need(delta == list(record.get("delta_word", [])), "selector:delta")
    direct = tuple(p179.coordinate_blobs(sf.rt, delta))
    need(direct == tuple(candidate["coordinate_blobs"]) and direct[coordinate] == target,
         "selector:coordinate_tuple")
    scalar = model.formula_scalar(formula, direct)
    need(scalar in (1, 2) and scalar == int(record.get("anchor_scalar", record.get("scalar", 0))),
         "selector:scalar")
    need(record.get("required_coordinates") == formula["required_coordinates"], "selector:coordinates")
    need(record.get("adjoint_digest") == adjoint_digest, "selector:adjoint")
    source = {"seed_index": seed, "delta_word": delta}
    return {"seed_index": seed, "delta_word": delta}, scalar, source


def literal_row(P: dict[str, Any], m: Any, p179: Any, sf: Any, model: Any,
                formulas: list[dict[str, Any]], record: dict[str, Any],
                dual: dict[bytes, int], adjoint_digest: str, bmod: Any) -> tuple[dict[bytes, int], int, dict[str, Any]]:
    selector_data, scalar, _ = selector_literal(P, m, p179, sf, model, formulas, record, dual, adjoint_digest)
    seed = selector_data["seed_index"]
    delta = selector_data["delta_word"]
    seed_word = P["pres"]["relators"][seed - 1]
    conjugate = p179.reduce_word(delta + list(seed_word) + p179.inverse_word(delta))
    row = P["v12"].aggregate(P["v12"].replay_atom(seed, delta, P["runtime"], P["model"],
                                                     P["pres"], P["owner"], P["p176"], P["q"]))
    fresh = P["v12"].aggregate(P["v12"].seed_v12(P["model"], P["runtime"].old,
                                                  P["owner"], P["p176"], P["q"], conjugate))
    need(row == fresh, "literal:seed_v12_equality")
    ex, ey = P["v12"].v3.exp_pair(conjugate)
    need(ex % 18 == 0 and ey % 18 == 0 and [ex, ey] == record.get("exact_exponent_pair"),
         "literal:exponent")
    need(all(key[:1] != b"E" for key in row), "literal:forbidden_E")
    need(P["v12"].row_digest(row) == record.get("row_digest"), "literal:row_digest")
    need(pair(dual, row, bmod) == scalar and scalar in (1, 2), "literal:anchor_scalar")
    return row, scalar, {"seed_index": seed, "delta_word": delta,
                         "exact_exponent_pair": [ex, ey], "adjoint_digest": adjoint_digest,
                         "required_coordinates": record["required_coordinates"],
                         "selector_cursor": record["selector_cursor"],
                         "anchor_scalar": scalar, "row_digest": P["v12"].row_digest(row)}


def replay_prefix(P: dict[str, Any], m: Any, p179: Any, prefix: list[dict[str, Any]],
                  args: argparse.Namespace, bmod: Any) -> tuple[Any, Any]:
    state = bmod.update(P, m)
    sf = None
    for index, record in enumerate(prefix):
        dual, rem, _ = state
        need(dual is not None and record.get("kind") == "correction" and
             len(P["phys"].order) == record.get("old_rank") and
             P["v12"].row_digest(dual) == record.get("pre_dual_digest") and
             P["v12"].row_digest(rem) == record.get("pre_remainder_digest"),
             "prefix:pre_state")
        raw_dual, adj = bmod.tau_free_adjoint(P, m, args)
        model, formulas, coords, _ = formula_bundle(P, m, p179, raw_dual, args, bmod)
        need(not any(c not in (0, 1, 2) for c in coords) and
             not any(f["K"] for f in formulas) and record.get("adjoint_digest") == adj["adjoint_digest"],
             "prefix:selector_branch")
        if sf is None:
            _, sf = m.selective_runtime(P, p179, args)
        semantic = dict(record)
        semantic["selector_cursor"] = [record["seed_index"], record["coordinate"],
                                        record["target_hex"], record["fibre_cursor"]]
        semantic["anchor_scalar"] = record["scalar"]
        row, scalar, _ = literal_row(P, m, p179, sf, model, formulas, semantic, dual,
                                     adj["adjoint_digest"], bmod)
        need(scalar == record["scalar"], "prefix:scalar")
        reduced, _ = P["phys"].reduce(row)
        need(reduced and min(reduced).hex() == record["pivot"], "prefix:predicted_pivot")
        rise, actual = P["phys"].add(row, {"family": "DIRECT_CORRECTION", "seed_index": record["seed_index"],
                                            "delta_word": record["delta_word"], "source_digest": record["row_digest"]})
        need(rise and actual.hex() == record["pivot"] and len(P["phys"].order) == record["new_rank"],
             "prefix:add")
        state = bmod.update(P, m)
        d2, r2, _ = state
        need(P["v12"].row_digest(r2) == record["post_remainder_digest"] and
             (None if d2 is None else P["v12"].row_digest(d2)) == record["post_dual_digest"],
             "prefix:post_state")
        boundary(args, P["started"], "rank51_replay")
    need(len(P["phys"].order) == 51, "prefix:rank51")
    return state, sf


def replay_batch_rows(P: dict[str, Any], m: Any, p179: Any, batch: dict[str, Any],
                      state: Any, sf: Any, args: argparse.Namespace, bmod: Any) -> tuple[Any, Any]:
    dual, rem, _ = state
    need(dual is not None and batch["anchor_rank"] == len(P["phys"].order) and
         P["v12"].row_digest(dual) == batch["anchor_dual_digest"] and
         P["v12"].row_digest(rem) == batch["anchor_remainder_digest"], "batch:anchor")
    last_key: tuple[Any, ...] | None = None
    compiled: tuple[Any, list[dict[str, Any]], str] | None = None
    for row_record in batch["rows"]:
        cursor = row_record.get("selector_cursor")
        need(isinstance(cursor, list), "batch:cursor")
        if row_record["kind"] == "action":
            key = tuple(cursor)
            need(cursor == ["action", int(row_record["action_source"]["family_index"]),
                            row_record["action_source"]["translation_blob"]], "batch:action_cursor")
            row = P["v12"].action_row(P["runtime"], P["owner"], P["p176"], P["q"], row_record["action_source"])
            source = dict(row_record["action_source"])
            scalar = pair(dual, row, bmod)
            need(scalar == row_record["anchor_scalar"] and scalar in (1, 2), "batch:action_scalar")
        else:
            key = (int(cursor[0]), int(cursor[1]), str(cursor[2]), int(cursor[3]))
            if compiled is None:
                raw_dual, adj = bmod.tau_free_adjoint(P, m, args)
                model, formulas, coords, _ = formula_bundle(P, m, p179, raw_dual, args, bmod)
                need(not any(c not in (0, 1, 2) for c in coords) and
                     not any(f["K"] for f in formulas), "batch:selector_branch")
                if sf is None:
                    _, sf = m.selective_runtime(P, p179, args)
                compiled = (model, formulas, adj["adjoint_digest"])
            model, formulas, adjoint_digest = compiled
            row, scalar, _ = literal_row(P, m, p179, sf, model, formulas, row_record, dual,
                                         adjoint_digest, bmod)
            source = {"family": "DIRECT_CORRECTION", "seed_index": row_record["seed_index"],
                      "delta_word": row_record["delta_word"], "source_digest": row_record["row_digest"]}
        need(last_key is None or key > last_key, "batch:cursor_order")
        last_key = key
        need(P["v12"].row_digest(row) == row_record["row_digest"] and
             scalar == row_record["anchor_scalar"] and len(P["phys"].order) == row_record["pre_rank"],
             "batch:row_gate")
        reduced, _ = P["phys"].reduce(row)
        need(reduced and min(reduced).hex() == row_record["pivot"], "batch:predicted_pivot")
        if "predicted_pivot" in row_record:
            need(row_record["predicted_pivot"] == min(reduced).hex(), "batch:stored_predicted_pivot")
        rise, actual = P["phys"].add(row, source)
        need(rise and actual.hex() == row_record["pivot"] and
             len(P["phys"].order) == row_record["post_rank"], "batch:add")
        if sf is not None and hasattr(sf, "cache"):
            sf.cache.clear()
        boundary(args, P["started"], "batch_replay")
    state = bmod.update(P, m)
    d2, r2, _ = state
    need(P["v12"].row_digest(r2) == batch["post_remainder_digest"] and
         (None if d2 is None else P["v12"].row_digest(d2)) == batch["post_dual_digest"] and
         len(P["phys"].order) == batch["post_rank"], "batch:post_state")
    return state, sf


def replay_all(P: dict[str, Any], m: Any, p179: Any, c99: dict[str, Any], state_value: dict[str, Any],
               args: argparse.Namespace, bmod: Any) -> tuple[Any, Any]:
    state, sf = replay_prefix(P, m, p179, c99["accepted_sources"][:8], args, bmod)
    for batch in c99["batches"]:
        state, sf = replay_batch_rows(P, m, p179, batch, state, sf, args, bmod)
    for batch in state_value["appended_batches"]:
        state, sf = replay_batch_rows(P, m, p179, batch, state, sf, args, bmod)
    need(len(P["phys"].order) == state_value["rank"], "replay:rank")
    actual_profile = bmod.profile(P)
    need(actual_profile == state_value["current_dual_profile"], "replay:profile")
    return state, sf


def delayed_retain(phys: Any, candidate: Any, scalar: int, replay_atom: Any,
                   aggregate: Any, seed_v12: Any, exponent_pair: Any,
                   literal_checks: Any, add: Any) -> dict[str, Any] | None:
    """The v424 ABI order.  The first reduce is non-mutating."""
    if int(scalar) % 3 == 0:
        return None
    row = aggregate(replay_atom(candidate))
    remainder, _ = phys.reduce(row)
    if not remainder:
        return {"dependent": True, "row": row}
    predicted_pivot = min(remainder)
    fresh = aggregate(seed_v12(candidate))
    need(fresh == row, "literal:replay_equality")
    need(exponent_pair(candidate) == candidate.get("exact_exponent_pair"), "literal:exponent")
    need(literal_checks(candidate, row, scalar), "literal:gates")
    rise, actual_pivot = add(row, candidate)
    need(rise and actual_pivot == predicted_pivot, "literal:predicted_actual_pivot")
    return {"dependent": False, "row": row, "predicted_pivot": predicted_pivot,
            "actual_pivot": actual_pivot}


def close_batch(P: dict[str, Any], m: Any, bmod: Any, batch_no: int, anchor: Any,
                rows: list[dict[str, Any]], round_no: int) -> tuple[dict[str, Any], Any]:
    dual, rem, _ = anchor
    need(rows and len(rows) <= BATCH_CAP, "batch:close_shape")
    post = bmod.update(P, m)
    d2, r2, _ = post
    receipt = {"batch": batch_no, "anchor_rank": rows[0]["pre_rank"],
               "anchor_dual_digest": P["v12"].row_digest(dual),
               "anchor_remainder_digest": P["v12"].row_digest(rem), "rows": rows,
               "row_count": len(rows), "post_rank": len(P["phys"].order),
               "post_remainder_digest": P["v12"].row_digest(r2),
               "post_dual_digest": None if d2 is None else P["v12"].row_digest(d2),
               "round": round_no, "closed": True}
    return receipt, post


def update_state_after_batch(previous: dict[str, Any], batch: dict[str, Any], post_state: Any,
                             round_no: int, identity: dict[str, Any], active: dict[str, Any] | None) -> tuple[dict[str, Any], dict[str, Any]]:
    appended = list(previous["appended_batches"]) + [batch]
    flat = _flat_appended(appended)
    d2, r2, _ = post_state
    profile = previous["current_dual_profile"]
    # The caller replaces this profile with the actual post-update profile.
    state = dict(previous)
    state.update({"appended_batches": appended, "batches": previous["base_batches"] + appended,
                  "accepted_sources": previous["base_prefix"] + _flat_appended(previous["base_batches"]) +
                  flat, "accepted_count": 56 + len(flat), "batch_count": 3 + len(appended),
                  "rank": 99 + len(flat), "round": round_no, "phase": "CLOSED",
                  "open_batch": False, "current_dual_profile": profile})
    if active is None:
        active = {"input_checkpoint": identity, "input_checkpoint_bytes": identity["bytes"],
                  "input_checkpoint_sha256": identity["sha256"],
                  "prior_state_seal": previous["state_sha256"],
                  "start_batch": batch["batch"] - 1, "start_count": previous["accepted_count"],
                  "start_rank": previous["rank"], "start_round": previous["round"],
                  "end_batch": batch["batch"], "end_count": state["accepted_count"],
                  "end_rank": state["rank"], "end_round": round_no,
                  "new_rises": len(flat) - (previous["accepted_count"] - 56), "closed": True}
        state["segments"] = list(previous["segments"]) + [active]
    else:
        active = dict(active)
        active.update({"end_batch": batch["batch"], "end_count": state["accepted_count"],
                       "end_rank": state["rank"], "end_round": round_no,
                       "new_rises": state["accepted_count"] - active["start_count"], "closed": True})
        state["segments"] = list(previous["segments"][:-1]) + [active]
    need(state["accepted_sources"] == state["base_prefix"] +
         _flat_appended(state["base_batches"]) + flat, "state:append_flat")
    return sealed(state), active


def terminal_result(status: str, reason: str | None, state: dict[str, Any], input_id: dict[str, Any],
                    durable: dict[str, Any] | None, started: float, args: argparse.Namespace,
                    ready_written: bool, bootstrap_written: bool, selector_entered: bool,
                    gate_profile: Any = None, terminal_replay: Any = None,
                    open_batch_discarded: bool = False,
                    invocation_start: tuple[int, int, int, int] | None = None) -> dict[str, Any]:
    if status == UNKNOWN_RESOURCE:
        need(durable is not None and open_batch_discarded, "resource:closed_fallback")
        rises = 0 if not state["segments"] else state["segments"][-1]["new_rises"]
        if invocation_start is not None and state["segments"]:
            latest = state["segments"][-1]
            if (latest["start_count"], latest["start_rank"], latest["start_batch"],
                    latest["start_round"]) != invocation_start:
                rises = 0
        cap_gate(reason, rises)
    all_batches = state["base_batches"] + state["appended_batches"]
    active = state["segments"][-1] if state["segments"] else None
    # A resumed invocation may stop before closing a new batch.  In that
    # case the historical final segment is not this invocation's segment;
    # expose the authenticated invocation boundary with zero new rises.
    if active is not None and invocation_start is not None:
        active_start = (active["start_count"], active["start_rank"],
                        active["start_batch"], active["start_round"])
        if active_start != (invocation_start[0], invocation_start[1],
                            invocation_start[2], invocation_start[3]):
            active = None
    start_count, start_rank, start_batch, start_round = invocation_start or (
        state["accepted_count"], state["rank"], state["batch_count"], state["round"])
    out = {"schema": SCHEMA, "status": status, "terminal": status, "reason": reason,
           "input_checkpoint": input_id, "c99_identity": state["c99_identity"],
           "c99_state_sha256": C99_STATE_SHA, "frozen_prefix_count": 8,
           "base_prefix": state["base_prefix"], "base_batches": state["base_batches"],
           "appended_batches": state["appended_batches"], "batches": all_batches,
           "accepted_sources": state["accepted_sources"], "accepted_count": state["accepted_count"],
           "batch_count": state["batch_count"], "round": state["round"],
           "physical_rank": state["rank"], "current_dual_profile": state["current_dual_profile"],
           "segments": state["segments"], "segment_start_count": active["start_count"] if active else start_count,
           "segment_end_count": active["end_count"] if active else start_count,
           "segment_start_rank": active["start_rank"] if active else start_rank,
           "segment_end_rank": active["end_rank"] if active else start_rank,
           "segment_start_batch": active["start_batch"] if active else start_batch,
           "segment_end_batch": active["end_batch"] if active else start_batch,
           "segment_start_round": active["start_round"] if active else start_round,
           "segment_end_round": active["end_round"] if active else start_round,
           "segment_rises": active["new_rises"] if active else 0,
           "max_rises": MAX_RISES, "batch_cap": BATCH_CAP, "durable_state": durable,
           "last_closed": {"state_sha256": state["state_sha256"], "rank": state["rank"],
                           "accepted_count": state["accepted_count"], "batch_count": state["batch_count"]},
           "bootstrap_written": bootstrap_written, "ready_written": ready_written,
           "selector_entered": selector_entered, "gate_profile": gate_profile,
           "terminal_replay": terminal_replay, "open_batch_discarded": open_batch_discarded,
           "claims": {"A0": status == "COMMON_CANDIDATE", "COMMON": False,
                      "NONMEMBER": False, "fake": False, "Ihara": False},
           "pins": pins(), "binding": BINDING,
           "elapsed_seconds": time.monotonic() - started}
    return result_sealed(out)


def run(args: argparse.Namespace) -> dict[str, Any]:
    started = time.monotonic()
    need(args.resume, "production:resume_required")
    need(args.max_rises == MAX_RISES and args.batch_cap == BATCH_CAP, "fixed_caps")
    c99 = authenticate_c99()
    state, input_id, _ = load_resume(args.resume, c99)
    # The only durable object before construction is this exact closed span.
    state = sealed(dict(state, phase="BOOTSTRAP", input_checkpoint=input_id, open_batch=False))
    durable = write_checkpoint(args.checkpoint, state)
    bootstrap_written = True
    ready_written = False
    selector_entered = False
    gate_profile: Any = None
    active: dict[str, Any] | None = None
    invocation_start = (state["accepted_count"], state["rank"], state["batch_count"], state["round"])
    try:
        owner, v1, v3, m, v12, p179, P = build_physical(args, started)
        physical_state, sf = replay_all(P, m, p179, c99, state, args, v3.b)
        boundary(args, started, "physical_replay")
        state = sealed(dict(state, phase="READY", input_checkpoint=input_id, open_batch=False))
        durable = write_checkpoint(args.checkpoint, state)
        ready_written = True
        gate_profile = state["current_dual_profile"]
        runtime, sf = m.selective_runtime(P, p179, args)
        P["runtime_selective"] = runtime
        actions = list(P["runtime"].old.pure_relations(4)[5:11])
        new_rises = 0
        state_runtime = physical_state
        while True:
            boundary(args, started, "selector")
            dual, rem, coeff = state_runtime
            round_no = int(state["round"]) + 1
            if dual is None:
                # This is an actual post-replay COMMON state, never a contingent shortcut.
                selector_entered = True
                positive = v1.positive(P, m, coeff)
                return terminal_result("COMMON_CANDIDATE", None, state, input_id, durable, started, args,
                                       ready_written, bootstrap_written, selector_entered, None, positive,
                                       False, invocation_start)
            profile = v3.b.profile(P)
            gate_profile = profile
            need(not profile["unrecognized_keys"], "UNKNOWN:UNRECOGNIZED_DUAL_KEYS")
            if new_rises >= MAX_RISES:
                raise RuntimeError(UNKNOWN_RESOURCE + ":max_rises")
            batch_no = 4 + len(state["appended_batches"])
            rows: list[dict[str, Any]] = []
            action_hit = None
            # The action-support selector is part of the real selector path;
            # mark entry before asking it for candidates.
            selector_entered = True
            for candidate, source in P["q"].action_support_hits(P["runtime"], P["owner"], P["p176"], actions, dual):
                row = v12.action_row(P["runtime"], P["owner"], P["p176"], P["q"], source)
                scalar = v3.b.pair(dual, row)
                need(row == candidate and scalar == int(source["scalar"]) % 3 and scalar,
                     "action:scalar")
                reduced, _ = P["phys"].reduce(row)
                need(reduced, "action:dependent")
                predicted = min(reduced)
                pre = len(P["phys"].order)
                public = v1.public_source(source)
                source_for_phys = dict(source)
                source_for_phys["row_digest"] = v12.row_digest(row)
                rise, actual = P["phys"].add(row, source_for_phys)
                need(rise and actual == predicted, "action:predicted_pivot")
                rows.append({"kind": "action", "action_source": public,
                             "selector_cursor": ["action", int(source["family_index"]), source["translation_blob"]],
                             "anchor_scalar": scalar, "row_digest": v12.row_digest(row),
                             "predicted_pivot": predicted.hex(), "pivot": actual.hex(),
                             "pre_rank": pre, "post_rank": pre + 1})
                action_hit = True
                break
            if action_hit is None:
                raw_dual, adj = v3.tau_free_adjoint(P, m, args)
                model, formulas, coords, _ = formula_bundle(P, m, p179, raw_dual, args, v3.b)
                current = dict(profile, **adj)
                current["required_coordinates"] = coords
                gate_profile = current
                need(not any(c not in (0, 1, 2) for c in coords), "UNKNOWN:SELECTOR_COORDINATES")
                need(not any(f["K"] for f in formulas), "UNKNOWN:NONZERO_CONSTANT_SELECTOR")
                selector_entered = True
                if sf is None:
                    _, sf = m.selective_runtime(P, p179, args)
                for formula, seed_word in zip(formulas, P["pres"].relators):
                    for coordinate, target in sorted(formula["merged"], key=lambda x: (x[0], x[1])):
                        fibre = sf.canonical(coordinate, target)
                        if fibre is None:
                            continue
                        for ordinal, eta in enumerate(sf.ensure_kernel_prefix(coordinate, 9)):
                            boundary(args, started, "candidate")
                            candidate = sf.kernel_candidate(fibre, eta)
                            scalar = v3.b.formula_scalar(model, formula, candidate["coordinate_blobs"])
                            if not scalar:
                                continue
                            delta = list(candidate["source_word"])
                            row = v12.aggregate(v12.replay_atom(formula["seed_index"], delta, P["runtime"],
                                                                  P["model"], P["pres"], P["owner"], P["p176"], P["q"]))
                            # v424: exactly this non-mutating ABI precedes all literal work.
                            remainder, _ = P["phys"].reduce(row)
                            if not remainder:
                                continue
                            predicted = min(remainder)
                            conjugate = p179.reduce_word(delta + list(seed_word) + p179.inverse_word(delta))
                            fresh = v12.aggregate(v12.seed_v12(P["model"], P["runtime"].old, P["owner"],
                                                               P["p176"], P["q"], conjugate))
                            need(row == fresh, "correction:seed_v12_equality")
                            ex, ey = v12.v3.exp_pair(conjugate)
                            need(ex % 18 == 0 and ey % 18 == 0, "correction:exponent")
                            need(all(key[:1] != b"E" for key in row), "correction:forbidden_E")
                            direct = tuple(p179.coordinate_blobs(sf.rt, delta))
                            need(direct[coordinate] == target and
                                 v3.b.formula_scalar(model, formula, direct) == scalar and
                                 pair(dual, row, v3.b) == scalar, "correction:scalar_gates")
                            pre = len(P["phys"].order)
                            source = {"family": "DIRECT_CORRECTION", "seed_index": formula["seed_index"],
                                      "delta_word": delta, "source_digest": v12.row_digest(row)}
                            rise, actual = P["phys"].add(row, source)
                            need(rise and actual == predicted, "correction:predicted_pivot")
                            rows.append({"kind": "correction", "seed_index": formula["seed_index"],
                                         "delta_word": delta, "exact_exponent_pair": [ex, ey],
                                         "adjoint_digest": adj["adjoint_digest"],
                                         "required_coordinates": formula["required_coordinates"],
                                         "selector_cursor": [formula["seed_index"], coordinate, target.hex(), ordinal],
                                         "anchor_scalar": scalar, "row_digest": v12.row_digest(row),
                                         "predicted_pivot": predicted.hex(), "pivot": actual.hex(),
                                         "pre_rank": pre, "post_rank": pre + 1})
                            if sf is not None and hasattr(sf, "cache"):
                                sf.cache.clear()
                            if len(rows) >= BATCH_CAP or new_rises + len(rows) >= MAX_RISES:
                                break
                        if len(rows) >= BATCH_CAP or new_rises + len(rows) >= MAX_RISES:
                            break
                    if len(rows) >= BATCH_CAP or new_rises + len(rows) >= MAX_RISES:
                        break
                if not rows:
                    raise RuntimeError("UNKNOWN:SEPARATOR_REQUIRES_INDEPENDENT_EXHAUSTION")
            anchor = state_runtime
            batch, state_runtime = close_batch(P, m, v3.b, batch_no, anchor, rows, round_no)
            state, active = update_state_after_batch(state, batch, state_runtime, round_no, input_id, active)
            state["current_dual_profile"] = v3.b.profile(P) if state_runtime[0] is not None else None
            state = sealed(state)
            durable = write_checkpoint(args.checkpoint, state)
            new_rises = active["new_rises"]
            print(f"{MARKER} progress batch={batch_no} rank={state['rank']} accepted_count={state['accepted_count']} new_rises={new_rises}", flush=True)
            if new_rises == MAX_RISES:
                raise RuntimeError(UNKNOWN_RESOURCE + ":max_rises")
    except RuntimeError as exc:
        reason = str(exc)
        if resource_reason(reason):
            return terminal_result(UNKNOWN_RESOURCE, reason, state, input_id, durable, started, args,
                                   ready_written, bootstrap_written, selector_entered, gate_profile, None,
                                   True, invocation_start)
        raise


def fixture() -> dict[str, Any]:
    # Exercise the exact producer ABI with a tiny instrumented physical object.
    calls: list[str] = []

    class Phys:
        def __init__(self, remainder: dict[int, int]):
            self.remainder = remainder
        def reduce(self, row: Any) -> tuple[dict[int, int], dict[int, int]]:
            calls.append("reduce")
            return self.remainder, {}

    def replay_atom(candidate: Any) -> Any:
        calls.append("replay_atom")
        return candidate
    def aggregate(row: Any) -> Any:
        calls.append("aggregate")
        return row
    def seed_v12(candidate: Any) -> Any:
        calls.append("seed_v12")
        return candidate
    def exponent_pair(candidate: Any) -> Any:
        calls.append("exponent")
        return candidate["exact_exponent_pair"]
    def literal_checks(candidate: Any, row: Any, scalar: int) -> bool:
        calls.append("literal_checks")
        return scalar in (1, 2) and candidate.get("literal") == "ok"
    def add(row: Any, candidate: Any) -> tuple[bool, int]:
        calls.append("add")
        return True, 2

    dependent = delayed_retain(Phys({}), {"exact_exponent_pair": [72, 0]}, 1,
                               replay_atom, aggregate, seed_v12, exponent_pair, literal_checks, add)
    need(dependent is not None and dependent["dependent"] and
         calls == ["replay_atom", "aggregate", "reduce"], "fixture:dependent_order")
    calls.clear()
    independent_candidate = {"exact_exponent_pair": [72, 0], "literal": "ok"}
    independent = delayed_retain(Phys({2: 1, 4: 1}), independent_candidate, 1,
                                 replay_atom, aggregate, seed_v12, exponent_pair, literal_checks, add)
    need(independent is not None and not independent["dependent"] and
         calls == ["replay_atom", "aggregate", "reduce", "seed_v12", "aggregate",
                   "exponent", "literal_checks", "add"] and
         independent["predicted_pivot"] == independent["actual_pivot"] == 2,
         "fixture:independent_order")
    semantic_changed = dict(independent_candidate, literal="changed")
    try:
        delayed_retain(Phys({2: 1, 4: 1}), semantic_changed, 1, replay_atom, aggregate,
                       seed_v12, exponent_pair, literal_checks, add)
    except RuntimeError:
        semantic_mutation_rejected = True
    else:
        semantic_mutation_rejected = False
    need(semantic_mutation_rejected, "fixture:semantic_mutation")
    c99 = authenticate_c99()
    base_id = {"path": C99[0], "bytes": C99[1], "sha256": C99[2]}
    base = state_from_c99(c99, base_id)
    loaded_base, loaded_id, is_base = load_resume(C99[0], c99)
    need(is_base and loaded_id == base_id and loaded_base == base, "fixture:base_resume")
    validate_closed_state(base, c99, base_id)
    append_template = {"kind": "correction", "seed_index": 1, "delta_word": [1],
                       "exact_exponent_pair": [72, 0], "adjoint_digest": "a" * 64,
                       "required_coordinates": [0, 1, 2], "selector_cursor": [1, 0, "00", 0],
                       "anchor_scalar": 1, "row_digest": "b" * 64,
                       "predicted_pivot": "aa", "pivot": "aa"}
    append_rows = []
    for index in range(BATCH_CAP):
        row = copy.deepcopy(append_template)
        row.update({"pre_rank": 99 + index, "post_rank": 100 + index})
        append_rows.append(row)
    append_batch = {"batch": 4, "anchor_rank": 99, "anchor_dual_digest": base["current_dual_profile"]["dual_digest"],
                    "anchor_remainder_digest": base["current_dual_profile"]["remainder_digest"],
                    "rows": append_rows, "row_count": BATCH_CAP, "post_rank": 99 + BATCH_CAP,
                    "post_remainder_digest": base["current_dual_profile"]["remainder_digest"],
                    "post_dual_digest": base["current_dual_profile"]["dual_digest"],
                    "round": 13, "closed": True}
    ready_base = sealed(dict(base, phase="READY", input_checkpoint=base_id, open_batch=False))
    own = copy.deepcopy(base)
    own.update({"appended_batches": [append_batch], "batches": base["base_batches"] + [append_batch],
                "accepted_sources": base["accepted_sources"] + append_rows, "accepted_count": 56 + BATCH_CAP,
                "batch_count": 4, "rank": 99 + BATCH_CAP, "round": 13, "phase": "CLOSED",
                "segments": [{"input_checkpoint": base_id, "input_checkpoint_bytes": C99[1],
                              "input_checkpoint_sha256": C99[2], "prior_state_seal": ready_base["state_sha256"],
                              "start_batch": 3, "start_count": 56, "start_rank": 99, "start_round": 12,
                              "end_batch": 4, "end_count": 56 + BATCH_CAP,
                              "end_rank": 99 + BATCH_CAP, "end_round": 13,
                              "new_rises": BATCH_CAP, "closed": True}]})
    own = sealed(own)
    own["input_checkpoint"] = base_id
    own = sealed(own)
    validate_closed_state(own, c99, base_id)
    wide_mutation = copy.deepcopy(own)
    wide_mutation["segments"][0]["new_rises"] = BATCH_CAP - 1
    wide_mutation = sealed(wide_mutation)
    try:
        validate_closed_state(wide_mutation, c99, base_id)
    except RuntimeError:
        wide_segment_mutation_rejected = True
    else:
        wide_segment_mutation_rejected = False
    need(wide_segment_mutation_rejected, "fixture:wide_segment_mutation")
    identity_mutation = copy.deepcopy(own)
    identity_mutation["segments"][0]["input_checkpoint"]["sha256"] = "c" * 64
    identity_mutation["segments"][0]["input_checkpoint_sha256"] = "c" * 64
    identity_mutation = sealed(identity_mutation)
    try:
        validate_closed_state(identity_mutation, c99, base_id)
    except RuntimeError:
        segment_identity_mutation_rejected = True
    else:
        segment_identity_mutation_rejected = False
    prior_seal_mutation = copy.deepcopy(own)
    prior_seal_mutation["segments"][0]["prior_state_seal"] = "c" * 64
    prior_seal_mutation = sealed(prior_seal_mutation)
    try:
        validate_closed_state(prior_seal_mutation, c99, base_id)
    except RuntimeError:
        segment_prior_seal_mutation_rejected = True
    else:
        segment_prior_seal_mutation_rejected = False
    need(segment_identity_mutation_rejected and segment_prior_seal_mutation_rejected,
         "fixture:segment_chain_mutations")
    safe_ok = canonical_input_path(C99[0]).as_posix() == C99[0]
    rejected: list[str] = []
    for label, bad in (("prefix", lambda x: x.update(base_prefix=[{}] + x["base_prefix"][1:])),
                       ("batch", lambda x: x["base_batches"][0].update(anchor_rank=52)),
                       ("segment", lambda x: x.update(segments=[{"closed": False}])),
                       ("open", lambda x: x.update(open_batch=True))):
        mutated = copy.deepcopy(base)
        bad(mutated)
        try:
            validate_closed_state(mutated, c99, base_id)
        except RuntimeError:
            rejected.append(label)
    cap_results = []
    for rises in (63, 64, 65):
        try:
            cap_gate(UNKNOWN_RESOURCE + ":max_rises", rises)
            cap_results.append((rises, "accept"))
        except RuntimeError:
            cap_results.append((rises, "reject"))
    for label, value in (("traversal", "search/certs/../x.json"),
                         ("dots", "search/certs/a..json"),
                         ("suffix", "search/certs/a.txt"),
                         ("control", "search/certs/a\n.json")):
        try:
            canonical_input_path(value)
        except RuntimeError:
            rejected.append(label)
    need(rejected == ["prefix", "batch", "segment", "open", "traversal", "dots", "suffix", "control"],
         "fixture:mutation_rejections")
    bootstrap = sealed(dict(base, phase="BOOTSTRAP"))
    need(bootstrap["phase"] == "BOOTSTRAP" and bootstrap["open_batch"] is False,
         "fixture:bootstrap_resource")
    try:
        terminal_result(UNKNOWN_RESOURCE, UNKNOWN_RESOURCE + ":module_load", base, base_id, None,
                        time.monotonic(), argparse.Namespace(), False, False, False,
                        None, None, True, (56, 99, 3, 12))
    except RuntimeError:
        missing_fallback_rejected = True
    else:
        missing_fallback_rejected = False
    need(missing_fallback_rejected, "fixture:missing_fallback")
    update_calls: list[str] = []
    fake_v12 = types.SimpleNamespace(row_digest=lambda value: "c" * 64)
    fake_phys = types.SimpleNamespace(order=[None] * (99 + BATCH_CAP))
    fake_p = {"phys": fake_phys, "v12": fake_v12}
    fake_bmod = types.SimpleNamespace(update=lambda p, m: (update_calls.append("update") or
                                                            (None, {}, {})))
    fake_anchor = ({b"dual": 1}, {b"rem": 1}, {})
    fake_receipt, _ = close_batch(fake_p, None, fake_bmod, 4, fake_anchor,
                                  [{"pre_rank": 99}], 13)
    need(len(update_calls) == 1 and fake_receipt["closed"] is True,
         "fixture:single_post_batch_update")
    return {"status": "PASS", "dependent_replay_reduce_once": True,
            "dependent_no_seed_exponent_add": True, "independent_seed_once_add_once": True,
            "predicted_actual_pivot_equal": True, "exact_base_authenticated": safe_ok,
            "appendable_own_schema_validator": True, "sixteen_row_batch_validator": True,
            "wide_segment_mutation_rejected": wide_segment_mutation_rejected,
            "segment_identity_mutation_rejected": segment_identity_mutation_rejected,
            "segment_prior_seal_mutation_rejected": segment_prior_seal_mutation_rejected,
            "prefix_batch_segment_mutations": rejected[:4],
            "cap_63_reject": cap_results[0][1] == "reject", "cap_64_accept": cap_results[1][1] == "accept",
            "cap_65_reject": cap_results[2][1] == "reject", "open_batch_reject": True,
            "missing_physical_fallback_rejected": missing_fallback_rejected,
            "single_post_batch_update": len(update_calls) == 1,
            "early_resource_bootstrap": True, "path_mutations_rejected": rejected[4:],
            "structural_seal_semantic_mutation_rejected": semantic_mutation_rejected}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("PRODUCTION", "FIXTURE"), default="PRODUCTION")
    parser.add_argument("--resume")
    parser.add_argument("--output", default="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.json")
    parser.add_argument("--checkpoint", default="ci/out/d972_r07_a0_dual_anchored_rank99_actual_owner_v2.checkpoint")
    parser.add_argument("--seconds", type=float, default=14400)
    parser.add_argument("--rss-bytes", type=int, default=4_800_000_000)
    parser.add_argument("--max-rises", type=int, default=64)
    parser.add_argument("--batch-cap", type=int, default=16)
    args = parser.parse_args(argv)
    try:
        value = {"schema": SCHEMA, "status": "FIXTURE", "fixture": fixture(), "pins": pins(),
                 "binding": BINDING} if args.mode == "FIXTURE" else run(args)
    except Exception as exc:
        status = UNKNOWN_RESOURCE if resource_reason(str(exc)) else "UNKNOWN"
        value = result_sealed({"schema": SCHEMA, "status": status, "terminal": status,
                               "reason": str(exc), "claims": {"A0": False, "COMMON": False,
                               "NONMEMBER": False, "fake": False, "Ihara": False},
                               "binding": BINDING})
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(canon(value) + b"\n")
    print(f"{MARKER} status={value.get('status')}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
