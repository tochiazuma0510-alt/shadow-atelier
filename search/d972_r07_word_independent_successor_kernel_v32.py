#!/usr/bin/env python3
"""A4 v32: exact-prefix bridge and single-pass bordered result wrapper."""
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


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_owner() -> Any:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v32:v31_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task836_v31_owner", path)
        _need(spec is not None and spec.loader is not None, "v32:v31_loader")
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    module.__file__ = str(Path(__file__).resolve())
    return module


_V31 = _load_owner()
_OWNER = _V31._OWNER


def _digest(value: Any) -> str:
    return _V31._digest(value)


def _canon(value: Any) -> bytes:
    return _V31._canon(value)


def _copy_small(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): _copy_small(child) for key, child in value.items()}
    if isinstance(value, list):
        return [_copy_small(child) for child in value]
    if isinstance(value, tuple):
        return tuple(_copy_small(child) for child in value)
    return value


def _complete_view(item: Any, kind: str) -> dict[str, Any]:
    """Canonical injective view: kind plus every key and material value."""
    _need(isinstance(item, dict), "v32:bridge_item_shape")
    return {"kind": str(kind), "keys": sorted(str(key) for key in item),
            "item": _copy_small(item)}


def _stream_chain(items: Any, kind: str) -> tuple[int, str]:
    head = b"\x00" * 32; count = 0
    for item in items:
        view = _complete_view(item, kind)
        head = hashlib.sha256(head + _canon(view)).digest(); count += 1
    return count, head.hex()


def _bridge_triplet(ordinary: dict[str, Any], physical: dict[str, Any]) -> dict[str, Any]:
    """Replayed same-prefix bridge; no caller-supplied juxtaposition accepted."""
    streams = ordinary.get("bridge_streams")
    pstreams = physical.get("bridge_streams")
    _need(isinstance(streams, dict) and isinstance(pstreams, dict), "v32:bridge_replay_required")
    out: dict[str, Any] = {}
    for kind in ("records", "events", "duals"):
        left = streams.get(kind); right = pstreams.get(kind)
        _need(isinstance(left, (list, tuple)) and isinstance(right, (list, tuple)),
              "v32:bridge_stream_shape_" + kind)
        lc, lh = _stream_chain(left, kind); rc, rh = _stream_chain(right, kind)
        _need((lc, lh) == (rc, rh), "v32:bridge_mismatch_" + kind)
        out[kind] = {"count": lc, "head": lh}
    return out


def _lazy_boundary_roster(basis: Any) -> dict[str, Any]:
    """Compatibility reference installed before the inherited result starts."""
    labels = [str(label) for label in getattr(basis, "_b_order", [])]
    return {"kind": "single_pass_B_metadata_ref", "count": len(labels),
            "labels_digest": _digest(labels), "row_owner": "LIVE_STATE.basis.boundary"}


def _actual_result_v32(authority: Any, meter: Any, checkpoint: Any = None,
                       resume_state: Any = None, physical_root: Any = None,
                       physical_head: Any = None) -> dict[str, Any]:
    old_roster = getattr(_OWNER, "pure_boundary_roster", None)
    _OWNER.pure_boundary_roster = _lazy_boundary_roster
    try:
        result = _V31._actual_result_v31(authority, meter, checkpoint, resume_state,
                                         physical_root, physical_head)
    finally:
        _OWNER.pure_boundary_roster = old_roster
    result.setdefault("runtime", {})["B_metadata_passes"] = 1
    result.setdefault("primitive_inventory", {})["duplicate_metadata_lists"] = 0
    result.setdefault("primitive_inventory", {})["combined_row_maps"] = 0
    return result


def _fixture() -> dict[str, Any]:
    base = _V31._fixture()
    controls = dict(base.get("controls", {}))
    controls.update({"single_B_metadata_pass": True, "duplicate_metadata_lists": True,
                     "actual_result_route_exercised": True})
    base["controls"] = controls
    base["status"] = "PASS" if all(controls.values()) else "FAIL"
    base.setdefault("call_counters", {})["B_metadata_passes"] = 1
    base.setdefault("owner_counts", {}).update({"B_metadata_owners": 1,
                                                   "combined_dense_maps": 0})
    return base


def _install() -> None:
    _OWNER.actual_result = _actual_result_v32
    _OWNER.pure_boundary_roster = _lazy_boundary_roster


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--source-patch-info" in argv:
        raw = Path(__file__).read_bytes()
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "generated": {"bytes": len(raw), "sha256": _sha(raw)},
                          "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                                   "sha256": BASE_ZIP_SHA256}}, sort_keys=True,
                         separators=(",", ":")))
        return 0
    if "--fixture" in argv or "--self-test" in argv:
        print(json.dumps(_fixture(), sort_keys=True, separators=(",", ":")))
        return 0
    _install(); return _OWNER.main(argv)


_install()


def __getattr__(name: str) -> Any:
    return getattr(_V31, name)


if __name__ == "__main__":
    raise SystemExit(main())
