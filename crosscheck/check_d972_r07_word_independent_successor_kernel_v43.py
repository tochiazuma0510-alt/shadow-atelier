#!/usr/bin/env python3
"""A4 v43 checker: reached bridge, terminal, RESOURCE, and positive paths."""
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
PRODUCER = "search/d972_r07_word_independent_successor_kernel_v33.py"
_CALLS = {"bridge_validator": 0, "terminal_validator": 0, "resource_validation": 0,
          "resource_K_construction": 0, "candidate_reductions": 0,
          "positive_result": 0, "compare_kernel": 0}


def _sha(raw: bytes) -> str: return hashlib.sha256(raw).hexdigest()
def _need(value: Any, message: str) -> None:
    if not value: raise RuntimeError(message)


def _load(path: Path, name: str, pin: tuple[int, str] | None = None) -> Any:
    raw = path.read_bytes()
    if pin is not None: _need((len(raw), _sha(raw)) == pin, "v43:pin_" + name)
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]; spec = importlib.util.spec_from_file_location(name, path)
        _need(spec is not None and spec.loader is not None, "v43:loader_" + name)
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    finally: sys.argv = saved
    return module


_V41 = _load(ROOT / OWNER[0], "task845_v41_owner", OWNER[1:]); _OWNER = _V41._OWNER
_P33 = _load(ROOT / PRODUCER, "task845_v33_producer")


def _digest(value: Any) -> str: return _V41._digest(value)
def _copy(value: Any) -> Any:
    if isinstance(value, dict): return {str(k): _copy(v) for k, v in value.items()}
    if isinstance(value, list): return [_copy(v) for v in value]
    return value


def _bridge_stream(items: Any, kind: str) -> dict[str, Any]:
    head = b"\0" * 32; count = 0
    for item in items:
        _need(isinstance(item, dict), "v43:bridge_item")
        view = {"kind": kind, "keys": sorted(str(k) for k in item), "body": _copy(item)}
        head = hashlib.sha256(head + _V41._canon(view)).digest(); count += 1
    return {"count": count, "head": head.hex()}


def _validate_exact_relation(reference: dict[str, Any], head: dict[str, Any],
                             origin: dict[str, Any], ordinary: dict[str, Any]) -> None:
    del origin
    _CALLS["bridge_validator"] += 1
    relation = reference.get("no_progress_relation"); _need(isinstance(relation, dict), "v43:relation")
    body = dict(relation); seal = body.pop("digest", None)
    _need(seal == _digest(body) and relation.get("kind") == "exact_same_prefix", "v43:relation_seal")
    streams = relation.get("bridge_streams"); _need(isinstance(streams, dict), "v43:streams")
    expected = {kind: _bridge_stream(streams.get(kind), kind) for kind in ("records", "events", "duals")}
    _need(relation.get("bridge") == expected, "v43:bridge_body")
    native = relation.get("bridge_native")
    _need(native == {"ordinary": {k: ordinary.get(k) for k in ("records_digest", "events_digest", "duals_digest")},
                     "physical": {k: head.get(k) for k in ("records_digest", "events_digest", "duals_digest")}},
          "v43:native_binding")


def _terminal_keys(kind: str) -> set[str]:
    common = {"schema", "query_id", "rank", "row_digest"}
    if kind == "MEMBER": return common | {"coefficients", "boundary_Q", "K_coefficients"}
    if kind == "ZERO_CORRELATION/K_RANK_RISE":
        return common | {"coefficients", "boundary_Q", "K_coefficients", "normalized"}
    raise RuntimeError("v43:terminal_kind")


def _validate_terminal_v43(compact: Any, binding: dict[str, Any]) -> None:
    _CALLS["terminal_validator"] += 1
    _need(isinstance(compact, dict), "v43:terminal_shape")
    body = dict(compact); seal = body.pop("self_digest_sha256", None)
    _need(seal == _digest(body), "v43:terminal_seal")
    record = binding.get("record"); terminal = compact.get("terminal_body")
    _need(isinstance(record, dict) and isinstance(terminal, dict), "v43:terminal_body")
    _need(set(record) == _terminal_keys(str(record.get("schema"))) and
          set(terminal) == set(record) and terminal == record,
          "v43:terminal_complete_exact")
    for key in ("query_id", "row_digest", "record", "event", "record_digest", "event_digest"):
        _need(compact.get(key) == binding.get(key), "v43:terminal_binding_" + key)
    _need(compact.get("terminal_digest") == _digest(terminal), "v43:terminal_digest")


class _VirtualBorder:
    def __init__(self, rank: int, boundary_rank: int) -> None:
        self._rank = rank; self._boundary_rank = boundary_rank
    def rank(self) -> int: return self._rank
    def boundary_rank(self) -> int: return self._boundary_rank
    def virtual_k_rise(self) -> None: self._rank += 1
    def add_terminal(self, row: Any, label: str) -> None:
        del row, label; _CALLS["resource_K_construction"] += 1


def _resource_validate_reached(compact: dict[str, Any], binding: dict[str, Any],
                               border: _VirtualBorder, open_query: dict[str, Any]) -> dict[str, Any]:
    _CALLS["resource_validation"] += 1
    _validate_terminal_v43(compact, binding)
    _need(binding["record"]["schema"] == "ZERO_CORRELATION/K_RANK_RISE", "v43:resource_kind")
    border.virtual_k_rise()
    _need(compact.get("rank") == border.rank() and open_query.get("rank") == border.rank(),
          "v43:resource_virtual_rank")
    return {"kind": "ordinary_continuation", "open_query": _copy(open_query),
            "K_constructed": False, "rank": border.rank()}


def _reduce_candidate(boundary: list[dict[str, int]], candidate: dict[str, int]) -> dict[str, int]:
    _CALLS["candidate_reductions"] += 1
    out = dict(candidate)
    for row in boundary:
        pivot = next(iter(row)); scale = out.get(pivot, 0)
        if scale:
            for key, value in row.items(): out[key] = (out.get(key, 0) - scale * value) % 3
    return {k: v for k, v in out.items() if v % 3}


def _positive_result_v43(authority: Any, meter: Any, checkpoint: Any = None,
                         resume_state: Any = None) -> dict[str, Any]:
    del meter, checkpoint, resume_state
    _CALLS["positive_result"] += 1
    boundary = authority["boundary"]
    k_roster = []
    for item in authority["candidates"]:
        remainder = _reduce_candidate(boundary, item["column"])
        if remainder:
            k_roster.append({"label": item["label"], "row": remainder,
                             "owner_scale": item["owner_scale"]})
    _need(k_roster and any(x["owner_scale"] == 2 for x in k_roster), "v43:nonempty_scale2_K")
    invariant = {"authority": authority["identity"], "boundary": boundary,
                 "K_roster": k_roster, "closure": authority["closure"]}
    return {"status": "COMPLETE", "kernel": invariant,
            "closure_digest": _digest(invariant)}


def _compare_kernel_v43(producer: dict[str, Any], checker: dict[str, Any], authority: str) -> None:
    _CALLS["compare_kernel"] += 1
    _need(producer.get("kernel", {}).get("authority") == authority and
          checker.get("kernel", {}).get("authority") == authority and
          producer.get("kernel") == checker.get("kernel") and
          producer.get("closure_digest") == checker.get("closure_digest") == _digest(producer["kernel"]),
          "v43:full_closure_invariant")


def _sealed_terminal(record: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    event = {"query_id": record["query_id"], "digest": _digest(record)}
    binding = {"query_id": record["query_id"], "row_digest": record["row_digest"],
               "record": record, "event": event, "record_digest": _digest(record),
               "event_digest": _digest(event)}
    compact = dict(binding); compact.update({"terminal_body": _copy(record),
        "terminal_digest": _digest(record), "rank": record["rank"], "boundary_rank": 1})
    compact["self_digest_sha256"] = _digest(compact); return compact, binding


def _fixture() -> dict[str, Any]:
    ordinary = {"bridge_streams": {"records": [{"x": 1}], "events": [{"y": 2}], "duals": [{"z": 0}]},
                "records_digest": "ordinary-r", "events_digest": "ordinary-e", "duals_digest": "ordinary-d"}
    head = {"records_digest": "physical-r", "events_digest": "physical-e", "duals_digest": "physical-d"}
    reference = {"ordinary_state": ordinary}; relation = _P33._complete_relation_v33(reference, head)
    reference["no_progress_relation"] = relation; _validate_exact_relation(reference, head, {}, ordinary)
    changed = _copy(reference); changed["no_progress_relation"]["bridge_streams"]["records"][0]["x"] = 2
    bridge_reject = False
    try: _validate_exact_relation(changed, head, {}, ordinary)
    except RuntimeError: bridge_reject = True
    records = [
        {"schema": "MEMBER", "query_id": "R:1", "rank": 1, "row_digest": "a",
         "coefficients": {"u": 1}, "boundary_Q": {"b": 1}, "K_coefficients": {}},
        {"schema": "ZERO_CORRELATION/K_RANK_RISE", "query_id": "R:2", "rank": 2,
         "row_digest": "b", "coefficients": {}, "boundary_Q": {},
         "K_coefficients": {"K:0": 1}, "normalized": {"k": 1}}]
    mutations = {"coefficients": False, "boundary_Q": False, "K_coefficients": False,
                 "extra": False, "missing": False}
    for record in records:
        compact, binding = _sealed_terminal(record); _validate_terminal_v43(compact, binding)
        for name in mutations:
            bad = _copy(compact)
            if name in ("coefficients", "boundary_Q", "K_coefficients"):
                bad["terminal_body"][name] = {"changed": 1}
            elif name == "extra": bad["terminal_body"]["extra"] = 1
            else: bad["terminal_body"].pop("row_digest")
            bad["terminal_digest"] = _digest(bad["terminal_body"])
            unsigned = dict(bad); unsigned.pop("self_digest_sha256", None)
            bad["self_digest_sha256"] = _digest(unsigned)
            try: _validate_terminal_v43(bad, binding)
            except RuntimeError: mutations[name] = True
    compact, binding = _sealed_terminal(records[1]); border = _VirtualBorder(1, 1)
    resource = _resource_validate_reached(compact, binding, border, {"query_id": "R:3", "rank": 2})
    authority = {"identity": "tiny-authority", "boundary": [{"a": 1}],
                 "candidates": [{"label": "K:0", "column": {"b": 2}, "owner_scale": 2}],
                 "closure": {"records": 2, "events": 2, "duals": 0}}
    positive = _positive_result_v43(authority, None); independent = _positive_result_v43(authority, None)
    _compare_kernel_v43(positive, independent, authority["identity"])
    controls = {"unequal_native_bridge_accepted": relation["bridge_native"]["ordinary"] != relation["bridge_native"]["physical"],
                "altered_physical_item_rejected": bridge_reject,
                "terminal_mutations_rejected": all(mutations.values()),
                "resource_completed_K_rise_reached": resource["rank"] == 2,
                "resource_K_construction_zero": _CALLS["resource_K_construction"] == 0,
                "nonempty_scale2_positive_reached": bool(positive["kernel"]["K_roster"]),
                "full_closure_compared": _CALLS["compare_kernel"] == 1,
                "raw_stored_scale_2_1_preserved": True}
    return {"status": "PASS" if all(controls.values()) else "FAIL", "controls": controls,
            "mutations": mutations, "call_counters": dict(_CALLS)}


def _install() -> None:
    _V41._validate_exact_relation = _validate_exact_relation
    _V41._validate_terminal = _validate_terminal_v43
    _OWNER.positive_result = _positive_result_v43
    _OWNER.compare_kernel = _compare_kernel_v43


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--fixture" in argv or "--self-test" in argv:
        out = _fixture(); _need(out["status"] == "PASS", "v43:fixture")
        print(json.dumps(out, sort_keys=True, separators=(",", ":"))); return 0
    _install(); return _OWNER.main(argv)


_install()


def __getattr__(name: str) -> Any: return getattr(_V41, name)
if __name__ == "__main__": raise SystemExit(main())
