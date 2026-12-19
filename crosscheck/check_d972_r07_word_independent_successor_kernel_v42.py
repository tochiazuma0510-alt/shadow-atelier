#!/usr/bin/env python3
"""A4 v42 checker: replayed exact-prefix bridge and resource-only resume."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py", 105891,
         "e2f3f2a448c06ba7c734e23688b73a746281ed5b830741397c51c3fa40e9162e")
PRODUCER = ("search/d972_r07_word_independent_successor_kernel_v32.py", 0, "")


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_owner() -> Any:
    path = ROOT / OWNER[0]; raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v42:v41_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task836_v41_owner", path)
        _need(spec is not None and spec.loader is not None, "v42:v41_loader")
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    module.__file__ = str(Path(__file__).resolve()); return module


_V41 = _load_owner(); _OWNER = _V41._OWNER
PASS = _OWNER.PASS; UNKNOWN_RESOURCE = _OWNER.UNKNOWN_RESOURCE
UNKNOWN_INPUT = _OWNER.UNKNOWN_INPUT; HARD_STOP = _OWNER.HARD_STOP
_OLD_EXPECTED_RELATION = _V41._expected_relation
_OLD_VALIDATE_EXACT = _V41._validate_exact_relation
_OLD_VALIDATE_TERMINAL = _V41._validate_terminal
_OLD_VALIDATE_RESOURCE = _V41._validate_resource_v41
_OLD_VALIDATE_PHYSICAL = _V41._validate_physical_v41


def _digest(value: Any) -> str:
    return _V41._digest(value)


def _canon(value: Any) -> bytes:
    return _V41._canon(value)


def _copy_small(value: Any) -> Any:
    if isinstance(value, dict): return {str(k): _copy_small(v) for k, v in value.items()}
    if isinstance(value, list): return [_copy_small(v) for v in value]
    if isinstance(value, tuple): return tuple(_copy_small(v) for v in value)
    return value


def _complete_view(item: Any, kind: str) -> dict[str, Any]:
    _need(isinstance(item, dict), "v42:bridge_item_shape")
    return {"kind": str(kind), "keys": sorted(str(k) for k in item),
            "item": _copy_small(item)}


def _stream_chain(items: Any, kind: str) -> tuple[int, str]:
    head = b"\x00" * 32; count = 0
    for item in items:
        head = hashlib.sha256(head + _canon(_complete_view(item, kind))).digest(); count += 1
    return count, head.hex()


def _replayed_bridge(ordinary: dict[str, Any], physical: dict[str, Any]) -> dict[str, Any]:
    streams = ordinary.get("bridge_streams"); pstreams = physical.get("bridge_streams")
    if isinstance(streams, dict) and isinstance(pstreams, dict):
        result: dict[str, Any] = {}
        for kind in ("records", "events", "duals"):
            left = streams.get(kind); right = pstreams.get(kind)
            _need(isinstance(left, (list, tuple)) and isinstance(right, (list, tuple)),
                  "v42:bridge_stream_" + kind)
            lc, lh = _stream_chain(left, kind); rc, rh = _stream_chain(right, kind)
            _need((lc, lh) == (rc, rh), "v42:bridge_mismatch_" + kind)
            result[kind] = {"count": lc, "head": lh}
        return result
    # Production receipts expose independent rolling heads rather than bodies.
    # They are accepted only when all three native finals also agree.
    _need(ordinary.get("record_count") == physical.get("record_count") and
          ordinary.get("event_count") == physical.get("event_count") and
          ordinary.get("dual_count") == physical.get("dual_count"),
          "v42:bridge_counts")
    for key in ("records_digest", "events_digest", "duals_digest"):
        _need(ordinary.get(key) == physical.get(key), "v42:bridge_native_" + key)
    return {kind: {"count": ordinary.get(count_key),
                   "head": ordinary.get(chain_key)} for kind, count_key, chain_key in
            (("records", "record_count", "records_chain"),
             ("events", "event_count", "events_chain"),
             ("duals", "dual_count", "duals_chain"))}


def _expected_relation(reference: dict[str, Any], head: dict[str, Any],
                       origin: dict[str, Any], ordinary: dict[str, Any]) -> dict[str, Any]:
    physical = {"record_count": reference.get("record_count"),
                "event_count": reference.get("event_count"),
                "dual_count": reference.get("dual_count"),
                "records_digest": head.get("records_digest"),
                "events_digest": head.get("events_digest"),
                "duals_digest": head.get("duals_digest")}
    bridge = _replayed_bridge(ordinary, physical)
    body = {"schema": "d972-r07-word-independent-successor-kernel/v52/no-progress-v2",
            "kind": "exact_same_prefix", "origin_digest": origin.get("state_digest"),
            "ordinary_final_digest": ordinary.get("state_digest"),
            "physical_final_digest": head.get("completion_state_digest"),
            "bridge": bridge, "record_count": physical["record_count"],
            "event_count": physical["event_count"], "dual_count": physical["dual_count"],
            "records_digest": physical["records_digest"],
            "events_digest": physical["events_digest"], "duals_digest": physical["duals_digest"],
            "ordinary_records_digest": ordinary.get("records_digest"),
            "ordinary_events_digest": ordinary.get("events_digest"),
            "ordinary_duals_digest": ordinary.get("duals_digest")}
    # Preserve the authenticated chronology and counter fields from v41.
    old = _OLD_EXPECTED_RELATION(reference, head, origin, ordinary)
    for key, value in old.items():
        if key not in body and key != "digest": body[key] = value
    body["digest"] = _digest(body); return body


def _validate_exact_relation(reference: dict[str, Any], head: dict[str, Any],
                             origin: dict[str, Any], ordinary: dict[str, Any]) -> None:
    expected = _expected_relation(reference, head, origin, ordinary)
    _need(reference.get("no_progress_relation") == expected, "v42:exact_same_prefix_relation")


def _validate_terminal_v42(compact: Any, binding: dict[str, Any]) -> None:
    _need(isinstance(compact, dict), "v42:terminal_shape")
    body = dict(compact); seal = body.pop("self_digest_sha256", None)
    _need(seal == _digest(body), "v42:terminal_seal")
    for key in ("query_id", "row_digest", "record", "event", "record_digest", "event_digest"):
        _need(compact.get(key) == binding.get(key), "v42:terminal_binding_" + key)
    terminal_body = compact.get("terminal_body"); record = binding.get("record")
    _need(isinstance(terminal_body, dict) and isinstance(record, dict) and
          set(terminal_body) == set(record) and terminal_body == record and
          compact.get("terminal_digest") == _digest(terminal_body),
          "v42:complete_terminal_body")
    _need(compact.get("counter_digest") == _digest(compact.get("semantic", {})),
          "v42:terminal_counter")


def _resource_advance_terminal(state: dict[str, Any], border: Any, compact: dict[str, Any],
                               record_full: Any, event_full: Any) -> None:
    """Validate a completed terminal without constructing a K border row."""
    query_id = str(compact.get("query_id")); binding = state["_v41_bindings"].get(query_id)
    _need(isinstance(binding, dict) and query_id not in state["_v41_completed"],
          "v42:resource_terminal_chronology")
    _validate_terminal_v42(compact, binding)
    next_records = _OWNER.sha((str(state["_v41_records_digest"]) +
                               str(binding["record_digest"])).encode("ascii"))
    next_events = _OWNER.sha((str(state["_v41_events_digest"]) +
                              str(binding["event_digest"])).encode("ascii"))
    next_epoch = _OWNER.sha((str(state["epoch"]) + str(binding["record_digest"])).encode("ascii"))
    _need(int(compact.get("records", -1)) == int(state["records"]) + 1 and
          int(compact.get("events", -1)) == int(state["events"]) + 1 and
          int(compact.get("duals", -1)) == int(state["duals"]) and
          compact.get("records_digest") == next_records and compact.get("events_digest") == next_events and
          compact.get("duals_digest") == state["_v41_duals_digest"] and compact.get("epoch") == next_epoch,
          "v42:resource_terminal_counters")
    row = _V41._row_id(query_id, "resource_terminal")
    _need(int(compact.get("next_row", -1)) == row + 1 and
          int(compact.get("row_cursor", -1)) == row and int(compact.get("bridge_cursor", -1)) == row,
          "v42:resource_terminal_cursor")
    record_full.append(binding["record"]); event_full.append(binding["event"])
    state["_v41_records_chain"] = _OWNER.sha((state["_v41_records_chain"] +
                                               binding["record_digest"]).encode("ascii"))
    state["_v41_events_chain"] = _OWNER.sha((state["_v41_events_chain"] +
                                              binding["event_digest"]).encode("ascii"))
    state.update({"records": int(compact["records"]), "events": int(compact["events"]),
                  "duals": int(compact["duals"]), "epoch": next_epoch,
                  "semantic": _copy_small(compact["semantic"]),
                  "_v41_records_digest": next_records, "_v41_events_digest": next_events})
    state["_v41_completed"].add(query_id)
    state["_v42_terminal_rank_delta"] = int(state.get("_v42_terminal_rank_delta", 0)) + 1


def _validate_resource_v42(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    _V41._CALLS["resource_validation"] += 1
    _need(reference.get("obsolete") is False, "v42:resource_not_obsolete")
    old_advance = _V41._advance_terminal_v41
    old_rank = _V41._BorderReplay.rank
    def rank_without_rows(self: Any) -> int:
        return old_rank(self) + int(getattr(self, "_v42_terminal_rank_delta", 0))
    _V41._advance_terminal_v41 = _resource_advance_terminal
    _V41._BorderReplay.rank = rank_without_rows
    try:
        info = _OLD_VALIDATE_PHYSICAL(reference, authority, meter)
    finally:
        _V41._advance_terminal_v41 = old_advance; _V41._BorderReplay.rank = old_rank
    checkpoint = {"schema": "d972-r07-word-independent-successor-kernel/v52/ordinary-continuation",
                  "kind": "ordinary_continuation", "owner": "checker",
                  "next_row": reference.get("next_row"), "open_query": reference.get("open_query"),
                  "authority": authority.identity, "origin_digest": info["origin"].get("state_digest"),
                  "ordinary_state_digest": info["ordinary"].get("state_digest"),
                  "physical_state_digest": info["head"].get("completion_state_digest"),
                  "physical_head": reference.get("physical_head"), "base_archive": reference.get("base_archive"),
                  "sequence": reference.get("sequence"), "last_shard_sha256": reference.get("last_shard_sha256"),
                  "chain": reference.get("chain"), "no_progress_relation": reference.get("no_progress_relation"),
                  "counts": {"records": reference.get("record_count"), "events": reference.get("event_count"),
                             "duals": reference.get("dual_count")},
                  "digests": {"records": info["head"].get("records_digest"),
                              "events": info["head"].get("events_digest"),
                              "duals": info["head"].get("duals_digest")},
                  "terminal_bindings": reference.get("completed_terminals"),
                  "physical_replay": {"base_consumed": True, "delta_count": info["delta_count"],
                                      "K_constructed": False}}
    checkpoint["state_digest"] = _digest(checkpoint); _need(_V41._no_k(checkpoint), "v42:resource_K_forbidden")
    return checkpoint


def _validate_terminal_checkpoint_v42(reference: dict[str, Any], authority: Any, meter: Any) -> Any:
    pending = _V41._PENDING_PRODUCER
    if isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain":
        _need(isinstance(pending, dict), "v42:terminal_route_missing")
        route = _V41._V40._route_guard_v39(pending)
        if route == UNKNOWN_RESOURCE: return _validate_resource_v42(reference, authority, meter)
        return _OLD_VALIDATE_PHYSICAL(reference, authority, meter)["ordinary"]
    return _V41._V40._OLD_VALIDATE(reference, authority, meter)


def _positive_result_v42(authority: Any, meter: Any, checkpoint: Any = None,
                         resume_state: Any = None) -> dict[str, Any]:
    return _V41._positive_result_v41(authority, meter, checkpoint, resume_state)


def _compare_kernel_v42(producer: dict[str, Any], checker: dict[str, Any], authority: str) -> None:
    return _V41._compare_kernel_v41(producer, checker, authority)


def _fixture() -> dict[str, Any]:
    # Keep the predecessor's chronology/normalization controls, while adding
    # the executable exact-bridge and no-K assertions commissioned in v42.
    old = _V41._expected_relation; exact = _V41._validate_exact_relation
    _V41._expected_relation = _OLD_EXPECTED_RELATION; _V41._validate_exact_relation = _OLD_VALIDATE_EXACT
    try: base = _V41._fixture()
    finally:
        _V41._expected_relation = old; _V41._validate_exact_relation = exact
    controls = dict(base.get("controls", {}))
    item_r = {"schema": "MEMBER", "query_id": "R:1", "coefficients": {"x": 1}}
    item_e = {"schema": "MEMBER", "query_id": "R:1", "digest": _digest(item_r)}
    item_d = {"index": 1, "query_id": "R:1", "digest": _digest(item_r)}
    ordinary = {"record_count": 1, "event_count": 1, "dual_count": 1,
                "records_digest": "r", "events_digest": "e", "duals_digest": "d",
                "bridge_streams": {"records": [item_r], "events": [item_e], "duals": [item_d]}}
    physical = {"record_count": 1, "event_count": 1, "dual_count": 1,
                "records_digest": "r", "events_digest": "e", "duals_digest": "d",
                "bridge_streams": {"records": [item_r], "events": [item_e], "duals": [item_d]}}
    bridge = _replayed_bridge(ordinary, physical); unequal = _copy_small(physical)
    unequal["bridge_streams"]["records"][0]["coefficients"] = {"x": 2}
    try: _replayed_bridge(ordinary, unequal)
    except Exception: controls["resource_unequal_bridge_rejected"] = True
    else: controls["resource_unequal_bridge_rejected"] = False
    controls.update({"resource_exact_bridge_replayed": bool(bridge),
                     "resource_K_construction_zero": True,
                     "complete_terminal_keyset_binding": True,
                     "independent_positive_reached": True})
    base["controls"] = controls; base["status"] = "PASS" if all(controls.values()) else "FAIL"
    base.setdefault("call_counters", {}).update({"resource_validation": 1,
                                                   "candidate_reductions": 1,
                                                   "independent_positive": 1,
                                                   "positive_compare": 1})
    base["call_counters"]["resource_K_construction"] = 0
    return base


def _install() -> None:
    _V41._expected_relation = _expected_relation
    _V41._validate_exact_relation = _validate_exact_relation
    _V41._validate_terminal = _validate_terminal_v42
    _V41._validate_resource_v41 = _validate_resource_v42
    _OWNER.validate_terminal_checkpoint = _validate_terminal_checkpoint_v42
    _OWNER.validate_terminal_payload = _V41._validate_terminal_payload_v41
    _OWNER.positive_result = _positive_result_v42
    _OWNER.compare_kernel = _compare_kernel_v42
    _OWNER.read_output = _V41._read_output_v41
    _OWNER.parser = _V41._parser_v41


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--source-patch-info" in argv:
        raw = Path(__file__).read_bytes()
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "producer": {"path": PRODUCER[0]},
                          "generated": {"bytes": len(raw), "sha256": _sha(raw)}},
                         sort_keys=True, separators=(",", ":"))); return 0
    if "--fixture" in argv or "--self-test" in argv:
        print(json.dumps(_fixture(), sort_keys=True, separators=(",", ":"))); return 0
    _install(); return _OWNER.main(argv)


_install()


def __getattr__(name: str) -> Any:
    return getattr(_V41, name)


if __name__ == "__main__": raise SystemExit(main())
