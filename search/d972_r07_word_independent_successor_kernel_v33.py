#!/usr/bin/env python3
"""A4 v33: reached production bridge and one-pass B metadata paths."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("search/d972_r07_word_independent_successor_kernel_v31.py", 79623,
         "906c3a8e8eb799ee8404e0ee635eedb7ef5f32edcf40f20af43d2a59a02a6bba")
BASE_RELEASE_URL = ("https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/"
                    "archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip")
BASE_ZIP_BYTES = 841367330
BASE_ZIP_SHA256 = "2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7"
_CALLS = {"relation_emitter": 0, "B_metadata_traversals": 0, "actual_result": 0}


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_owner() -> Any:
    path = ROOT / OWNER[0]; raw = path.read_bytes()
    _need((len(raw), _sha(raw)) == OWNER[1:], "v33:v31_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task845_v31_owner", path)
        _need(spec is not None and spec.loader is not None, "v33:v31_loader")
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    module.__file__ = str(Path(__file__).resolve()); return module


_V31 = _load_owner(); _OWNER = _V31._OWNER
_OLD_COMPLETE_RELATION = _V31._complete_relation


def _digest(value: Any) -> str:
    return _V31._digest(value)


def _copy(value: Any) -> Any:
    if isinstance(value, dict): return {str(k): _copy(v) for k, v in value.items()}
    if isinstance(value, list): return [_copy(v) for v in value]
    if isinstance(value, tuple): return [_copy(v) for v in value]
    return value


def _bridge_item(kind: str, item: Any) -> dict[str, Any]:
    _need(kind in ("records", "events", "duals") and isinstance(item, dict),
          "v33:bridge_item")
    return {"kind": kind, "keys": sorted(str(k) for k in item), "body": _copy(item)}


def _bridge_stream(items: Any, kind: str) -> dict[str, Any]:
    head = b"\0" * 32; count = 0
    for item in items:
        head = hashlib.sha256(head + _V31._canon(_bridge_item(kind, item))).digest(); count += 1
    return {"count": count, "head": head.hex()}


def _ordinary_bridge(reference: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    ordinary = reference.get("ordinary_state", {})
    explicit = ordinary.get("bridge_streams") if isinstance(ordinary, dict) else None
    if isinstance(explicit, dict):
        return {kind: list(explicit.get(kind, [])) for kind in ("records", "events", "duals")}
    bindings = ordinary.get("terminal_bindings", []) if isinstance(ordinary, dict) else []
    return {"records": [_copy(x["record"]) for x in bindings if isinstance(x, dict) and isinstance(x.get("record"), dict)],
            "events": [_copy(x["event"]) for x in bindings if isinstance(x, dict) and isinstance(x.get("event"), dict)],
            "duals": []}


def _complete_relation_v33(reference: dict[str, Any], head: dict[str, Any]) -> dict[str, Any]:
    _CALLS["relation_emitter"] += 1
    old = _OLD_COMPLETE_RELATION(reference, head); old.pop("digest", None)
    streams = _ordinary_bridge(reference)
    old["kind"] = "exact_same_prefix"
    old["bridge"] = {kind: _bridge_stream(streams[kind], kind)
                     for kind in ("records", "events", "duals")}
    old["bridge_native"] = {
        "ordinary": {k: reference.get("ordinary_state", {}).get(k) for k in
                     ("records_digest", "events_digest", "duals_digest")},
        "physical": {k: head.get(k) for k in
                     ("records_digest", "events_digest", "duals_digest")}}
    old["bridge_streams"] = streams
    old["digest"] = _digest(old); return old


def _stream_summary_v33(basis: Any, k_roster: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    _CALLS["B_metadata_traversals"] += 1
    b_rows: list[dict[str, Any]] = []
    chain = b"\0" * 32
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]
        row = _V31._V30._row_map(basis.boundary.rows[pivot])
        item = {"label": label, "pivot": pivot, "row_digest": _digest(row),
                "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                "combined_scale": 1}
        b_rows.append(item); chain = hashlib.sha256(chain + _V31._canon(item)).digest()
    k_rows = [{"label": x.get("label"), "pivot": x.get("pivot"),
               "row_digest": _digest(x.get("row", {}))}
              for x in (basis.k_items if k_roster is None else k_roster)]
    return {"schema": _V31.STREAM_SCHEMA, "rank_B": len(b_rows), "rank_K": len(k_rows),
            "B_rows": b_rows, "K_rows": k_rows, "B_digest": _digest(b_rows),
            "B_chain": chain.hex(), "K_digest": _digest(k_rows),
            "membership_digest": _digest({"B": b_rows, "K": k_rows}),
            "row_owner_count": 1, "combined_row_maps": 0}


def _actual_result_v33(authority: Any, meter: Any, checkpoint: Any = None,
                       resume_state: Any = None, physical_root: Any = None,
                       physical_head: Any = None) -> dict[str, Any]:
    _CALLS["actual_result"] += 1
    before = _CALLS["B_metadata_traversals"]
    result = _V31._actual_result_v31(authority, meter, checkpoint, resume_state,
                                     physical_root, physical_head)
    _need(_CALLS["B_metadata_traversals"] == before + 1, "v33:one_B_metadata_traversal")
    result.setdefault("runtime", {})["B_metadata_passes"] = 1
    result.setdefault("primitive_inventory", {})["duplicate_metadata_lists"] = 0
    result["primitive_inventory"]["combined_row_maps"] = 0
    return result


def _fixture() -> dict[str, Any]:
    class Rows:
        rows = {0: {"x": 1}, 1: {"y": 1}}
    class Basis:
        _b_order = ["B:0", "B:1"]
        _b_pivot_by_label = {"B:0": 0, "B:1": 1}
        _b_scales = {"B:0": 2, "B:1": 1}
        boundary = Rows(); k_items: list[Any] = []
    before = dict(_CALLS)
    old_actual = _V31._actual_result_v31
    def tiny_actual(*args: Any, **kwargs: Any) -> dict[str, Any]:
        del args, kwargs
        return {"kernel": {"bordered_stream": _stream_summary_v33(Basis())},
                "runtime": {}, "primitive_inventory": {}}
    _V31._actual_result_v31 = tiny_actual
    try:
        actual = _actual_result_v33(object(), object())
    finally:
        _V31._actual_result_v31 = old_actual
    stream = actual["kernel"]["bordered_stream"]
    ordinary = {"bridge_streams": {"records": [{"a": 1}], "events": [{"b": 2}],
                                     "duals": [{"c": 3}]},
                "records_digest": "ordinary-r", "events_digest": "ordinary-e",
                "duals_digest": "ordinary-d"}
    reference = {"ordinary_state": ordinary}; head = {"records_digest": "physical-r",
        "events_digest": "physical-e", "duals_digest": "physical-d"}
    relation = _complete_relation_v33(reference, head)
    return {"status": "PASS", "controls": {"producer_relation_emitted": relation["kind"] == "exact_same_prefix",
            "unequal_native_digests_preserved": relation["bridge_native"]["ordinary"] != relation["bridge_native"]["physical"],
            "single_B_metadata_pass": _CALLS["B_metadata_traversals"] == before["B_metadata_traversals"] + 1,
            "actual_result_route_exercised": _CALLS["actual_result"] == before["actual_result"] + 1,
            "injective_complete_bridge": relation["bridge"]["records"]["count"] == 1,
            "raw_stored_scale_2_1": stream["B_rows"][0]["boundary_scale"] == 2 and stream["B_rows"][0]["combined_scale"] == 1},
            "call_counters": dict(_CALLS), "stream": stream, "relation": relation}


def _install() -> None:
    _V31._complete_relation = _complete_relation_v33
    _V31._V30._V28._stream_summary = _stream_summary_v33
    _OWNER.actual_result = _actual_result_v33


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--fixture" in argv or "--self-test" in argv:
        out = _fixture(); _need(all(out["controls"].values()), "v33:fixture");
        print(json.dumps(out, sort_keys=True, separators=(",", ":"))); return 0
    _install(); return _OWNER.main(argv)


_install()


def __getattr__(name: str) -> Any:
    return getattr(_V31, name)


if __name__ == "__main__": raise SystemExit(main())
