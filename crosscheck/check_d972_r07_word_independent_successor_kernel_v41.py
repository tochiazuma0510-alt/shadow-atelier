#!/usr/bin/env python3
"""A4 v41: single-read ordinary chronology and independent bordered closure.

The byte-pinned v40 checker remains the arithmetic/authority owner.  This
wrapper replaces only the commissioned reached paths: ordinary delta reading,
physical B+small-border replay, RESOURCE certification, and positive closure.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
OWNER = ("crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py", 123232,
         "32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f")
OWNER_V36 = ("crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py", 39762,
             "7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb")
OWNER_GENERATED = (348399,
                   "3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff")

BASE_RELEASE_URL = ("https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/"
                    "archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip")
BASE_ZIP_BYTES = 841367330
BASE_ZIP_SHA256 = "2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7"
BASE_SEQUENCE = 1877
BASE_NEXT_ROW = 27
BASE_ACCEPTED = 112355
BASE_EXAMINED = 112376
BASE_RANK = 112355

ORIGIN_SCHEMA = "d972-r07-word-independent-successor-kernel/v31/row27-origin"
STREAM_SCHEMA = "d972-r07-word-independent-successor-kernel/v51/bordered-stream-v1"
CLOSURE_SCHEMA = "d972-r07-word-independent-successor-kernel/v51/full-closure-v1"
RELATION_SCHEMA = "d972-r07-word-independent-successor-kernel/v51/no-progress-v1"
RESOURCE_SCHEMA = "d972-r07-word-independent-successor-kernel/v41/ordinary-continuation"


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_owner() -> Any:
    path = ROOT / OWNER[0]; raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v41:v40_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task819_v40_owner", path)
        _need(spec is not None and spec.loader is not None, "v41:v40_loader")
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    v36_path = ROOT / OWNER_V36[0]; v36_raw = v36_path.read_bytes()
    _need(len(v36_raw) == OWNER_V36[1] and _sha(v36_raw) == OWNER_V36[2], "v41:v36_pin")
    generated = getattr(module._OWNER, "_SOURCE", b"")
    _need(isinstance(generated, bytes) and len(generated) == OWNER_GENERATED[0] and
          _sha(generated) == OWNER_GENERATED[1], "v41:generated_pin")
    module.__file__ = str(Path(__file__).resolve())
    return module


_V40 = _load_owner()
_OWNER = _V40._OWNER
PASS = _OWNER.PASS
UNKNOWN_RESOURCE = _OWNER.UNKNOWN_RESOURCE
UNKNOWN_INPUT = _OWNER.UNKNOWN_INPUT
HARD_STOP = _OWNER.HARD_STOP
_PENDING_PRODUCER: dict[str, Any] | None = None
_CALLS = {"ordinary_reader": 0, "ordinary_head_reads": 0, "ordinary_base_reads": 0,
          "ordinary_segment_reads": 0, "base_archive": 0, "physical_validation": 0,
          "resource_validation": 0, "terminal_transitions": 0, "local_shards": 0,
          "candidate_reductions": 0, "independent_positive": 0,
          "positive_compare": 0}


def _digest(value: Any) -> str:
    return _OWNER.digest(value)


def _canon(value: Any) -> bytes:
    return _OWNER.canon(value)


def _copy_small(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(key): _copy_small(child) for key, child in value.items()}
    if isinstance(value, list):
        return [_copy_small(child) for child in value]
    if isinstance(value, tuple):
        return tuple(_copy_small(child) for child in value)
    return value


def _chain_digest(items: Iterable[Any]) -> str:
    out = "0" * 64
    for item in items:
        out = _OWNER.sha((out + _digest(item)).encode("ascii"))
    return out


def _row_id(value: Any, label: str = "row") -> int:
    text = str(value)
    _need(text.startswith("R:") and text[2:].isdigit(), "v41:" + label + "_id")
    out = int(text[2:]); _need(out >= 1, "v41:" + label + "_number")
    return out


def _terminal_pairs(records: list[Any], events: list[Any]) -> list[dict[str, Any]]:
    _need(len(records) == len(events), "v41:ordinary_pair_lengths")
    out: list[dict[str, Any]] = []
    for record, event in zip(records, events):
        if not (isinstance(record, dict) and isinstance(event, dict)):
            continue
        if record.get("schema") not in ("MEMBER", "ZERO_CORRELATION/K_RANK_RISE") or \
                not str(record.get("query_id", "")).startswith("R:"):
            continue
        _need(event.get("query_id") == record.get("query_id") and
              event.get("digest") == _digest(record), "v41:terminal_pair")
        out.append({"query_id": str(record.get("query_id")),
                    "row_digest": record.get("row_digest"),
                    "record_digest": _digest(record), "event_digest": _digest(event),
                    "record": _copy_small(record), "event": _copy_small(event)})
    return out


def _k_parent_pairs(records: list[Any], events: list[Any]) -> list[dict[str, Any]]:
    _need(len(records) == len(events), "v41:K_pair_lengths")
    out: list[dict[str, Any]] = []
    for record, event in zip(records, events):
        if not (isinstance(record, dict) and isinstance(event, dict)) or \
                record.get("schema") != "ZERO_CORRELATION/K_RANK_RISE":
            continue
        _need(event.get("query_id") == record.get("query_id") and
              event.get("digest") == _digest(record), "v41:K_pair")
        out.append({"query_id": str(record.get("query_id")),
                    "record_digest": _digest(record), "event_digest": _digest(event),
                    "record": _copy_small(record), "event": _copy_small(event)})
    return out


def _origin_receipt(state: dict[str, Any]) -> dict[str, Any]:
    records = list(state.get("oracle_records", [])); events = list(state.get("query_event_chain", []))
    duals = list(state.get("dual_event_chain", [])); boundary = state.get("boundary_echelon", {})
    pivots = list(boundary.get("pivots", [])) if isinstance(boundary, dict) else []
    k_items = list(state.get("K_roster", []))
    body = {"next_row": int(state.get("next_row", -1)),
            "record_count": len(records), "event_count": len(events), "dual_count": len(duals),
            "record_query_ids": [str(item.get("query_id")) for item in records],
            "event_query_ids": [str(item.get("query_id")) for item in events],
            "record_body_digests": [_digest(item) for item in records],
            "event_body_digests": [_digest(item) for item in events],
            "dual_body_digests": [_digest(item) for item in duals],
            "records_digest": _digest(records), "events_digest": _digest(events),
            "duals_digest": _digest(duals), "records_chain": _chain_digest(records),
            "events_chain": _chain_digest(events), "duals_chain": _chain_digest(duals),
            "terminal_bindings": _terminal_pairs(records, events),
            "epoch_digest": str(state.get("epoch_digest", "")),
            "semantic_counters": _copy_small(state.get("semantic_counters", {})),
            "completed_counters": _copy_small(state.get("completed_counters",
                                                          state.get("semantic_counters", {}))),
            "B_rank": len(pivots), "K_rank": len(k_items),
            "archive_previous": None, "archive_chain": "0" * 64,
            "archive_sequence": 1, "archive_examined": 0, "archive_accepted": 0}
    body["self_digest_sha256"] = _digest(body)
    return {"schema": ORIGIN_SCHEMA, "kind": "row27_origin", "row": BASE_NEXT_ROW,
            "next_row": BASE_NEXT_ROW, "state": body,
            "state_digest": body["self_digest_sha256"]}


def _ordinary_receipt(state: dict[str, Any]) -> dict[str, Any]:
    records = list(state.get("oracle_records", [])); events = list(state.get("query_event_chain", []))
    duals = list(state.get("dual_event_chain", []))
    out = {"kind": "ordinary_continuation", "next_row": int(state.get("next_row", -1)),
           "record_count": len(records), "event_count": len(events), "dual_count": len(duals),
           "records_digest": _digest(records), "events_digest": _digest(events),
           "duals_digest": _digest(duals), "records_chain": _chain_digest(records),
           "events_chain": _chain_digest(events), "duals_chain": _chain_digest(duals),
           "terminal_bindings": _terminal_pairs(records, events),
           "K_parent_bindings": _k_parent_pairs(records, events),
           "epoch_digest": str(state.get("epoch_digest", "")),
           "semantic_counters": _copy_small(state.get("semantic_counters", {})),
           "completed_counters": _copy_small(state.get("completed_counters",
                                                         state.get("semantic_counters", {})))}
    out["state_digest"] = _digest(out)
    return out


def _origin_replay_seed(state: dict[str, Any]) -> dict[str, Any]:
    """Freeze constant-size list-hash states plus counted query-id views.

    The frozen v36 base routine only needs the three origin cardinalities and
    the finite set of already completed query IDs.  It never needs the old
    record/event/dual bodies.  Hash states let v41 extend the exact canonical
    list digests without keeping those bodies reachable in the reader cache.
    """
    records = list(state.get("oracle_records", []))
    events = list(state.get("query_event_chain", []))
    duals = list(state.get("dual_event_chain", []))
    ordinary = {"kind": "ordinary_continuation", "next_row": BASE_NEXT_ROW,
                "oracle_records": _CountedQueryIds(len(records),
                    {str(item.get("query_id")) for item in records if isinstance(item, dict)}),
                "query_event_chain": _CountedQueryIds(len(events),
                    {str(item.get("query_id")) for item in events if isinstance(item, dict)}),
                "dual_event_chain": _CountedQueryIds(len(duals), ()),
                "epoch_digest": str(state.get("epoch_digest", "")),
                "semantic_counters": _copy_small(state.get("semantic_counters", {})),
                "completed_counters": _copy_small(state.get("completed_counters",
                                                              state.get("semantic_counters", {}))),
                "K_roster": [], "insertion_events": [], "live_duals": [{}]}
    return {"ordinary": ordinary, "record_full": _ListDigest(records),
            "event_full": _ListDigest(events), "dual_full": _ListDigest(duals),
            "records_chain": _chain_digest(records), "events_chain": _chain_digest(events),
            "duals_chain": _chain_digest(duals)}


def _fixture_read(path: Path, size: int, sha256: str, meter: Any, label: str) -> bytes:
    raw = path.read_bytes()
    _need(len(raw) == int(size) and (not sha256 or _sha(raw) == str(sha256)),
          "v41:" + label + "_fixture_identity")
    counts = getattr(meter, "_v41_path_reads", None)
    if not isinstance(counts, dict):
        counts = {}; meter._v41_path_reads = counts
    key = str(path.resolve()); counts[key] = int(counts.get(key, 0)) + 1
    return raw


def _read_buffer(path: Path, size: int, sha256: str, meter: Any, label: str) -> bytes:
    if getattr(meter, "_v41_fixture_mode", False):
        return _fixture_read(path, size, sha256, meter, label)
    checked = _OWNER.checkpoint_input(path, label)
    relative = checked.relative_to(ROOT).as_posix()
    return bytes(_OWNER.read_once(checked, (relative, int(size), str(sha256)), meter,
                                  label, terminal_transport=True))


def _head_path(reference: dict[str, Any], meter: Any) -> Path:
    path = Path(str(reference.get("path", "")))
    if getattr(meter, "_v41_fixture_mode", False):
        _need(path.is_absolute() and path.exists() and path.is_file(), "v41:fixture_head_path")
        return path.resolve()
    return _OWNER.checkpoint_input(path, "CHECKER_V41_DELTA_HEAD")


def _single_ordinary_reader(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    """Read HEAD/base/segments once and emit only two compact receipts.

    The mutable full state exists only during this call.  Hashes are computed
    from each already-read buffer; there is no preliminary chain walk and no
    canon/JSON state clone.
    """
    key = _digest(reference)
    cached = getattr(meter, "_v41_ordinary_cache", None)
    if isinstance(cached, dict) and cached.get("key") == key:
        return cached
    required = {"kind", "path", "bytes", "sha256", "owner", "base", "last_sequence",
                "last_segment", "last_segment_sha256", "last_row", "next_row", "chain",
                "checkpoint_self_digest_sha256", "replayable", "sealed"}
    _need(isinstance(reference, dict) and set(reference) == required and
          reference.get("kind") == "delta_chain" and reference.get("owner") == "producer" and
          reference.get("replayable") is True and reference.get("sealed") is True,
          "v41:ordinary_reference_shape")
    _CALLS["ordinary_reader"] += 1
    head_path = _head_path(reference, meter)
    head_raw = _read_buffer(head_path, int(reference["bytes"]), str(reference["sha256"]),
                            meter, "checker.v41.ordinary_head")
    _CALLS["ordinary_head_reads"] += 1
    try:
        head = json.loads(head_raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("v41:ordinary_head_json") from exc
    unsigned_head = dict(head); head_seal = unsigned_head.pop("self_digest_sha256", None)
    _need(head_seal == _digest(unsigned_head) == reference.get("checkpoint_self_digest_sha256") and
          head.get("schema") == _OWNER.PRODUCER_DELTA_HEAD_SCHEMA and
          head.get("owner") == "producer", "v41:ordinary_head_seal")
    base = head.get("base"); _need(isinstance(base, dict) and set(base) == {"path", "bytes", "sha256"},
                                   "v41:ordinary_base_identity")
    base_path = head_path.with_name(str(base["path"]))
    _need(base_path.parent == head_path.parent and base_path.name == str(base["path"]),
          "v41:ordinary_base_sibling")
    if not getattr(meter, "_v41_fixture_mode", False):
        _need(int(base["bytes"]) == int(_OWNER.PRODUCER_LEGACY_BASE_BYTES) and
              str(base["sha256"]) == str(_OWNER.PRODUCER_LEGACY_BASE_SHA256),
              "v41:ordinary_base_pin")
    base_raw = _read_buffer(base_path, int(base["bytes"]), str(base["sha256"]), meter,
                            "checker.v41.ordinary_base")
    _CALLS["ordinary_base_reads"] += 1
    state = _OWNER._checker_delta_base_state(base_raw)
    expected = int(state.get("next_row", -1)); previous: str | None = None; chain = "0" * 64
    origin: dict[str, Any] | None = None; origin_seed: dict[str, Any] | None = None
    if expected == BASE_NEXT_ROW:
        origin = _origin_receipt(state); origin_seed = _origin_replay_seed(state)
    count = int(head.get("segment_count", -1))
    _need(count >= 0 and int(reference.get("last_sequence", -1)) == count,
          "v41:ordinary_segment_count")
    for sequence in range(1, count + 1):
        segment_path = head_path.with_name(head_path.name + ".delta.%08d.json" % sequence)
        _need(segment_path.exists() and segment_path.is_file(), "v41:ordinary_segment_missing")
        raw = _read_buffer(segment_path, int(segment_path.stat().st_size),
                           "", meter, "checker.v41.ordinary_segment_%08d" % sequence)
        # Hash the buffer already returned by the one read above.
        raw_sha = _sha(raw); _CALLS["ordinary_segment_reads"] += 1
        try:
            segment = json.loads(raw.decode("ascii"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise RuntimeError("v41:ordinary_segment_json") from exc
        body = dict(segment); seal = body.pop("self_digest_sha256", None)
        _need(seal == _digest(body) and segment.get("schema") == _OWNER.PRODUCER_DELTA_SCHEMA and
              segment.get("owner") == "producer" and int(segment.get("sequence", -1)) == sequence and
              segment.get("base") == base and segment.get("previous") == previous,
              "v41:ordinary_segment_seal")
        chain = _OWNER._producer_delta_chain(body, chain)
        _need(segment.get("chain") == chain, "v41:ordinary_segment_chain")
        expected = _OWNER._checker_delta_apply(state, body, expected)
        state["completed_counters"] = _copy_small(state.get("semantic_counters", {}))
        previous = raw_sha
        if expected == BASE_NEXT_ROW and origin is None:
            origin = _origin_receipt(state); origin_seed = _origin_replay_seed(state)
    _need(origin is not None and origin_seed is not None, "v41:row27_origin_unreached")
    _need(head.get("last_sequence") == count and head.get("last_segment_sha256") == previous and
          head.get("chain") == chain and head.get("next_row") == expected == state.get("next_row") and
          reference.get("base") == base and reference.get("last_segment") == head.get("last_segment") and
          reference.get("last_segment_sha256") == previous and reference.get("last_row") == head.get("last_row") and
          reference.get("next_row") == expected and reference.get("chain") == chain,
          "v41:ordinary_terminal_binding")
    if count:
        _need(head.get("next_row") == body.get("next_row") and
              head.get("last_row") == (body.get("ordinal") if body.get("kind") == "row" else _OWNER.ROWS),
              "v41:ordinary_last_segment")
    _need(len(list(head_path.parent.glob(head_path.name + ".delta.*.json"))) == count,
          "v41:ordinary_orphan_segment")
    final = _ordinary_receipt(state)
    supplied_origin = getattr(meter, "_v41_expected_origin", None)
    supplied_final = getattr(meter, "_v41_expected_final", None)
    if supplied_origin is not None:
        _need(origin == supplied_origin, "v41:fixture_origin_exact")
    if supplied_final is not None:
        _need(final == supplied_final, "v41:fixture_final_exact")
    result = {"key": key, "origin": origin, "origin_seed": origin_seed,
              "final": final, "head_sha256": _sha(head_raw), "segment_count": count,
              "retained_full_states": 0, "segment_buffer_reads": count}
    # Do not leave the arbitrary final full state reachable after this point.
    state.clear(); del state
    meter._v41_ordinary_cache = result
    return result


class _ListDigest:
    """Incremental canonical-list SHA-256 without retaining item bodies."""
    def __init__(self, items: Iterable[Any] = ()):
        self._hash = hashlib.sha256(); self._hash.update(b"["); self.count = 0
        for item in items:
            self.append(item)

    def append(self, item: Any) -> None:
        if self.count:
            self._hash.update(b",")
        self._hash.update(_canon(item)); self.count += 1

    def digest(self) -> str:
        copy = self._hash.copy(); copy.update(b"]")
        return copy.hexdigest()

    def clone(self) -> "_ListDigest":
        out = object.__new__(_ListDigest)
        out._hash = self._hash.copy(); out.count = self.count
        return out


class _CountedQueryIds:
    """Bounded v36 adapter: exact cardinality and unique completed IDs only."""
    def __init__(self, count: int, query_ids: Iterable[str]):
        self.count = int(count); self.query_ids = tuple(sorted(set(query_ids)))

    def __len__(self) -> int:
        return self.count

    def __iter__(self):
        for query_id in self.query_ids:
            yield {"query_id": query_id}

    def __add__(self, other: Any) -> list[dict[str, str]]:
        return list(self) + list(other)


class _RowsView:
    def __init__(self, border: "_BorderReplay"):
        self.border = border

    def values(self) -> Iterable[dict[str, int]]:
        yield from self.border.boundary.rows.values()
        yield from self.border.small.rows.values()


class _BorderReplay:
    """One large B echelon plus a rebuilt transient small terminal border."""
    def __init__(self, boundary_replay: Any, meter: Any):
        self.boundary = boundary_replay; self.meter = meter
        self.small = _OWNER._V36ReplayEchelon(meter)
        self._k_raw: list[tuple[str, dict[str, int]]] = []
        self.rows = _RowsView(self)

    def boundary_rank(self) -> int:
        return self.boundary.rank()

    def rank(self) -> int:
        return self.boundary.rank() + self.small.rank()

    def reduce(self, value: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        remainder, left = self.boundary.reduce(dict(value))
        remainder, right = self.small.reduce(remainder)
        return remainder, {**left, **right}

    def _rebuild_small(self) -> None:
        fresh = _OWNER._V36ReplayEchelon(self.meter)
        for label, raw in self._k_raw:
            quotient, _ = self.boundary.reduce(dict(raw))
            detail = fresh.insert(quotient, label)
            _need(detail is not None, "v41:small_border_rank")
        self.small = fresh

    def insert_boundary(self, value: dict[str, int], label: str) -> dict[str, Any] | None:
        detail = self.boundary.insert(dict(value), str(label))
        if detail is not None:
            self._rebuild_small()
        return detail

    def add_terminal(self, value: dict[str, int], label: str) -> dict[str, Any]:
        quotient, _ = self.boundary.reduce(dict(value))
        detail = self.small.insert(quotient, str(label))
        _need(detail is not None, "v41:terminal_border_rank")
        self._k_raw.append((str(label), dict(value)))
        return detail


def _append_b_metadata(entry: dict[str, Any], rows: list[dict[str, Any]]) -> None:
    detail = entry.get("boundary", {})
    _need(isinstance(detail, dict), "v41:B_metadata_detail")
    rows.append({"label": str(detail.get("label")), "pivot": str(detail.get("pivot")),
                 "row_digest": detail.get("row_digest"),
                 "boundary_scale": int(detail.get("scale", 0)),
                 "combined_scale": int(entry.get("combined", {}).get("scale", 0))})


def _binding_map(final: dict[str, Any]) -> dict[str, dict[str, Any]]:
    items = final.get("terminal_bindings", [])
    _need(isinstance(items, list), "v41:terminal_binding_list")
    out = {str(item.get("query_id")): item for item in items if isinstance(item, dict)}
    _need(len(out) == len(items), "v41:terminal_binding_unique")
    return out


def _base_archive_v41(reference: dict[str, Any], authority: Any, meter: Any,
                      ordinary: dict[str, Any]) -> dict[str, Any]:
    """Replay the real base while streaming exact ordinary-list digests."""
    _CALLS["base_archive"] += 1
    seed = ordinary["origin_seed"]; origin_state = seed["ordinary"]
    record_full = seed["record_full"].clone(); event_full = seed["event_full"].clone()
    dual_full = seed["dual_full"].clone()
    records_chain = str(seed["records_chain"]); events_chain = str(seed["events_chain"])
    duals_chain = str(seed["duals_chain"]); b_rows: list[dict[str, Any]] = []
    old_replay = _OWNER._v36_replay_shard
    old_origin = _OWNER._a4_v33_ordinary_state

    def capture(shard: dict[str, Any], replay: Any, boundary: Any,
                state: dict[str, Any], prior: set[str], live_meter: Any,
                expected_schema: str, strict_migration: bool = False) -> None:
        nonlocal records_chain, events_chain, duals_chain
        _V40._v39_replay_shard(shard, replay, boundary, state, prior, live_meter,
                               expected_schema, strict_migration)
        for entry in shard.get("entries", []):
            record = entry.get("record"); event = entry.get("event", {}).get("query")
            _need(isinstance(record, dict) and isinstance(event, dict), "v41:base_record_event")
            record_full.append(record); event_full.append(event)
            records_chain = _OWNER.sha((records_chain + _digest(record)).encode("ascii"))
            events_chain = _OWNER.sha((events_chain + _digest(event)).encode("ascii"))
            _append_b_metadata(entry, b_rows)
        dual = shard.get("dual_event"); _need(isinstance(dual, dict), "v41:base_dual_event")
        dual_full.append(dual); duals_chain = _OWNER.sha((duals_chain + _digest(dual)).encode("ascii"))

    _OWNER._v36_replay_shard = capture
    _OWNER._a4_v33_ordinary_state = lambda _reference, _authority, _meter: origin_state
    try:
        # Call the pinned v36 archive streamer directly.  The v39 wrapper
        # attempts to digest its ordinary arrays again; the counted adapter
        # intentionally has no full arrays to digest.
        replayed = _V40._OLD_BASE_ARCHIVE_V38(reference, authority, meter)
    finally:
        _OWNER._v36_replay_shard = old_replay
        _OWNER._a4_v33_ordinary_state = old_origin
    state = replayed["state"]; replay = replayed["replay"]
    _need(len(b_rows) == replay.rank(), "v41:base_B_metadata_rank")
    state["_v41_records_digest"] = record_full.digest()
    state["_v41_events_digest"] = event_full.digest()
    state["_v41_duals_digest"] = dual_full.digest()
    state["_v41_records_chain"] = records_chain
    state["_v41_events_chain"] = events_chain
    state["_v41_duals_chain"] = duals_chain
    state["_v41_row"] = BASE_NEXT_ROW
    state["_v41_bindings"] = _binding_map(ordinary["final"])
    state["_v41_completed"] = set()
    replayed["record_full"] = record_full; replayed["event_full"] = event_full
    replayed["dual_full"] = dual_full; replayed["B_rows"] = b_rows
    replayed["base_snapshot"] = {"rank": replay.rank(), "boundary_rank": replay.rank(),
        "records": int(state["records"]), "events": int(state["events"]),
        "duals": int(state["duals"]), "epoch": str(state["epoch"]),
        "semantic": _copy_small(state["semantic"]), "previous": state["previous"],
        "chain": state["chain"], "records_digest": state["_v41_records_digest"],
        "events_digest": state["_v41_events_digest"], "duals_digest": state["_v41_duals_digest"]}
    _need(state["epoch"] == records_chain, "v41:base_record_epoch_chain")
    # From here these counters are local-to-the-physical-continuation; the
    # immutable snapshot above retains the actual base totals.
    state["examined"] = 0; state["accepted"] = 0
    return replayed


def _validate_terminal(compact: Any, binding: dict[str, Any]) -> None:
    _need(isinstance(compact, dict), "v41:terminal_shape")
    body = dict(compact); seal = body.pop("self_digest_sha256", None)
    _need(seal == _digest(body), "v41:terminal_seal")
    for key in ("query_id", "row_digest", "record", "event", "record_digest", "event_digest"):
        _need(compact.get(key) == binding.get(key), "v41:terminal_binding_" + key)
    terminal_body = compact.get("terminal_body")
    _need(isinstance(terminal_body, dict) and compact.get("terminal_digest") == _digest(terminal_body),
          "v41:terminal_body_digest")
    record = binding["record"]
    for key in ("schema", "query_id", "rank", "row_digest"):
        if key in record:
            _need(terminal_body.get(key) == record.get(key), "v41:terminal_body_" + key)
    if record.get("schema") == "ZERO_CORRELATION/K_RANK_RISE":
        for key, value in record.items():
            if key != "terminal":
                _need(terminal_body.get(key) == value, "v41:zero_terminal_body_" + str(key))
    _need(compact.get("counter_digest") == _digest(compact.get("semantic", {})),
          "v41:terminal_counter")


def _physical_terminal(reference: dict[str, Any], query_id: str) -> dict[str, Any]:
    matches = [item for item in reference.get("completed_terminals", [])
               if isinstance(item, dict) and item.get("query_id") == query_id]
    _need(len(matches) == 1, "v41:physical_terminal_cardinality")
    return matches[0]


def _advance_terminal_v41(state: dict[str, Any], border: _BorderReplay,
                          compact: dict[str, Any], record_full: _ListDigest,
                          event_full: _ListDigest) -> None:
    query_id = str(compact.get("query_id")); binding = state["_v41_bindings"].get(query_id)
    _need(isinstance(binding, dict) and query_id not in state["_v41_completed"],
          "v41:terminal_chronology")
    _validate_terminal(compact, binding)
    record = binding["record"]; event = binding["event"]
    next_records = _OWNER.sha((str(state["_v41_records_digest"]) +
                               str(binding["record_digest"])).encode("ascii"))
    next_events = _OWNER.sha((str(state["_v41_events_digest"]) +
                              str(binding["event_digest"])).encode("ascii"))
    next_epoch = _OWNER.sha((str(state["epoch"]) + str(binding["record_digest"])).encode("ascii"))
    _need(int(compact.get("records", -1)) == int(state["records"]) + 1 and
          int(compact.get("events", -1)) == int(state["events"]) + 1 and
          int(compact.get("duals", -1)) == int(state["duals"]) and
          compact.get("records_digest") == next_records and compact.get("events_digest") == next_events and
          compact.get("duals_digest") == state["_v41_duals_digest"] and
          compact.get("epoch") == next_epoch and int(compact.get("boundary_rank", -1)) == border.boundary_rank(),
          "v41:terminal_complete_counters")
    row = _row_id(query_id, "terminal")
    _need(int(compact.get("next_row", -1)) == row + 1 and
          int(compact.get("row_cursor", -1)) == row and
          int(compact.get("bridge_cursor", -1)) == row,
          "v41:terminal_cursor")
    if record.get("schema") == "ZERO_CORRELATION/K_RANK_RISE":
        label = "K:" + str(border.rank() - border.boundary_rank())
        border.add_terminal(dict(record.get("normalized", {})), label)
    _need(int(compact.get("rank", -1)) == border.rank(), "v41:terminal_combined_rank")
    record_full.append(record); event_full.append(event)
    state["_v41_records_chain"] = _OWNER.sha((state["_v41_records_chain"] +
                                               binding["record_digest"]).encode("ascii"))
    state["_v41_events_chain"] = _OWNER.sha((state["_v41_events_chain"] +
                                              binding["event_digest"]).encode("ascii"))
    state.update({"records": int(compact["records"]), "events": int(compact["events"]),
                  "duals": int(compact["duals"]), "epoch": next_epoch,
                  "semantic": _copy_small(compact["semantic"]),
                  "_v41_records_digest": next_records, "_v41_events_digest": next_events})
    state["_v41_completed"].add(query_id); _CALLS["terminal_transitions"] += 1


def _local_shard_v41(shard: dict[str, Any], expected_sequence: int,
                     border: _BorderReplay, boundary: Any, state: dict[str, Any],
                     prior: set[str], meter: Any, reference: dict[str, Any],
                     record_full: _ListDigest, event_full: _ListDigest,
                     dual_full: _ListDigest, b_rows: list[dict[str, Any]]) -> None:
    body = dict(shard); seal = body.pop("self_digest_sha256", None)
    previous = state["previous"]
    _need(seal == _digest(body) and shard.get("schema") ==
          "d972-r07-word-independent-successor-kernel/v48/shard" and
          int(shard.get("sequence", -1)) == expected_sequence and
          shard.get("previous") == previous and shard.get("base") == reference.get("base_archive"),
          "v41:local_shard_seal")
    chain = _OWNER.sha((str(previous) +
                        _digest({key: value for key, value in body.items() if key != "chain"})).encode("ascii"))
    _need(shard.get("chain") == chain and shard.get("batch_offsets") ==
          [0, len(shard.get("entries", []))], "v41:local_shard_chain")
    query = shard.get("query"); _need(isinstance(query, dict), "v41:local_query")
    qrow = _row_id(query.get("query_id"), "local_query"); current = int(state["_v41_row"])
    if qrow == current + 1:
        _advance_terminal_v41(state, border,
                              _physical_terminal(reference, "R:" + str(current)),
                              record_full, event_full)
        state["_v41_row"] = qrow; state["query"] = None
    else:
        _need(qrow == current, "v41:local_row_jump")
    query = _V40._v39_query_check(query, state.get("query"), qrow); state["query"] = query
    candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
    entries = list(shard.get("entries", [])); count = int(shard.get("candidate_count", 0))
    _need(1 <= count <= 64 and len(candidates) == len(mask) == count and
          all(value in (0, 1) for value in mask) and len(entries) == sum(mask),
          "v41:local_batch")
    before = {"boundary_rank": border.boundary_rank(), "combined_rank": border.rank(),
              "records": state["records"], "events": state["events"], "duals": state["duals"],
              "semantic": _copy_small(state["semantic"])}
    _need(shard.get("before") == before and shard.get("semantic_before") == state["semantic"] and
          shard.get("epoch_before") == state["epoch"], "v41:local_before")
    dual, correlation, prefix = _OWNER._v36_check_dual(border, dict(query.get("target", {})),
                                                        shard, boundary, meter)
    _need(len(prefix) == len(mask), "v41:local_prefix")
    entry_index = 0; accepted = 0
    for candidate, bit in zip(prefix, mask):
        raw_id, column = _OWNER._v36_expected_column(boundary, candidate)
        remainder, _ = border.reduce(dict(column)); _CALLS["candidate_reductions"] += 1
        _need(bit == (1 if remainder else 0), "v41:current_bordered_membership")
        if not bit:
            continue
        accepted += 1; _need(entry_index < len(entries), "v41:local_entry_missing")
        entry = entries[entry_index]; entry_index += 1
        _V40._v39_entry_gate(entry, prior, False)
        _need(entry.get("raw_identity", {}).get("raw_key") == raw_id and
              entry.get("raw_identity", {}).get("row") == column and
              entry.get("raw_identity", {}).get("candidate") == candidate,
              "v41:local_candidate_identity")
        stored = _V40._v39_clean_row(entry["boundary"]["row"])
        coset_scale = 0
        for scalar in (1, 2):
            if not border.reduce(_OWNER.add_sparse(dict(column), stored, -scalar))[0]:
                coset_scale = scalar; break
        _need(coset_scale in (1, 2) and int(entry["boundary"].get("scale", 0)) == coset_scale and
              int(entry["combined"].get("scale", 0)) == 1 and
              stored.get(str(entry["boundary"].get("pivot"))) == 1,
              "v41:independent_v434_scale")
        record = entry.get("record"); event = entry.get("event", {}).get("query")
        _need(isinstance(record, dict) and isinstance(event, dict) and
              record.get("query_id") == query["query_id"] and record.get("schema") == "BOUNDARY_RANK_RISE" and
              record.get("rank_before") == border.rank() and record.get("column_digest") == _digest(column) and
              record.get("dual_digest") == _digest(sorted(dual.items())) and
              record.get("pair_count") == correlation["pair_count"] and
              record.get("accumulator_digest") == correlation["accumulator_digest"] and
              event.get("index") == int(state["events"]) + 1 and event.get("query_id") == query["query_id"] and
              event.get("schema") == record.get("schema") and event.get("digest") == _digest(record) and
              entry.get("epoch_before") == state["epoch"], "v41:local_record_event")
        prior_rank = border.rank(); detail = border.insert_boundary(stored, str(entry["boundary"]["label"]))
        _need(detail is not None and border.rank() == prior_rank + 1 and
              record.get("rank_after") == border.rank(), "v41:local_immediate_insert")
        next_epoch = _OWNER.sha((str(state["epoch"]) + _digest(record)).encode("ascii"))
        _need(entry.get("epoch_after") == next_epoch, "v41:local_epoch")
        record_full.append(record); event_full.append(event)
        state["_v41_records_digest"] = _OWNER.sha((state["_v41_records_digest"] +
                                                   _digest(record)).encode("ascii"))
        state["_v41_events_digest"] = _OWNER.sha((state["_v41_events_digest"] +
                                                  _digest(event)).encode("ascii"))
        state["_v41_records_chain"] = _OWNER.sha((state["_v41_records_chain"] +
                                                  _digest(record)).encode("ascii"))
        state["_v41_events_chain"] = _OWNER.sha((state["_v41_events_chain"] +
                                                 _digest(event)).encode("ascii"))
        state["records"] += 1; state["events"] += 1; state["epoch"] = next_epoch
        prior.add(str(entry["boundary"]["pivot"])); _append_b_metadata(entry, b_rows)
    _need(entry_index == len(entries) and accepted == sum(mask) == int(shard.get("accepted_count", -1)),
          "v41:local_entry_order")
    dual_event = shard.get("dual_event")
    _need(dual_event == {"index": int(state["duals"]) + 1, "query_id": query["query_id"],
                         "digest": shard.get("dual_digest")}, "v41:local_dual")
    dual_full.append(dual_event)
    state["_v41_duals_digest"] = _OWNER.sha((state["_v41_duals_digest"] +
                                             _digest(dual_event)).encode("ascii"))
    state["_v41_duals_chain"] = _OWNER.sha((state["_v41_duals_chain"] +
                                            _digest(dual_event)).encode("ascii"))
    state["duals"] += 1; state["examined"] += count; state["accepted"] += accepted
    semantic = shard.get("semantic_after")
    after = {"boundary_rank": border.boundary_rank(), "combined_rank": border.rank(),
             "records": state["records"], "events": state["events"], "duals": state["duals"]}
    _need(isinstance(semantic, dict) and shard.get("after") == after and
          shard.get("epoch_after") == state["epoch"] and shard.get("counter_digest") == _digest(semantic),
          "v41:local_after")
    state["semantic"] = _copy_small(semantic); state["previous"] = seal
    state["chain"] = chain; state["sequence"] = expected_sequence + 1
    _CALLS["local_shards"] += 1


def _eof_binding(head: dict[str, Any], latest: dict[str, Any]) -> dict[str, Any]:
    out = {"query_id": latest.get("query_id"), "terminal_digest": latest.get("terminal_digest"),
           "row_digest": latest.get("row_digest"), "record_digest": latest.get("record_digest"),
           "event_digest": latest.get("event_digest"), "record": latest.get("record"),
           "event": latest.get("event"), "records": head.get("record_count"),
           "events": head.get("event_count"), "duals": head.get("dual_count"),
           "records_digest": head.get("records_digest"), "events_digest": head.get("events_digest"),
           "duals_digest": head.get("duals_digest"), "epoch": head.get("epoch"),
           "counter_digest": head.get("counter_digest"),
           "completion_state_digest": head.get("completion_state_digest")}
    out["digest"] = _digest(out)
    return out


def _completion_state(head: dict[str, Any], state: dict[str, Any]) -> None:
    completion = head.get("completion_state")
    _need(isinstance(completion, dict) and head.get("completion_state_digest") == _digest(completion),
          "v41:completion_state_seal")
    expected = {"next_row": head.get("next_row"), "row_cursor": head.get("row_cursor"),
                "bridge_cursor": head.get("bridge_cursor"), "sequence": head.get("sequence"),
                "open_query": head.get("open_query"), "rank": head.get("rank"),
                "boundary_rank": head.get("boundary_rank"), "records": head.get("record_count"),
                "events": head.get("event_count"), "duals": head.get("dual_count"),
                "epoch": head.get("epoch"), "semantic": state.get("semantic"),
                "completed_terminals": head.get("completed_terminals"),
                "cumulative_examined": head.get("cumulative_examined"),
                "cumulative_accepted": head.get("cumulative_accepted"),
                "records_digest": head.get("records_digest"),
                "events_digest": head.get("events_digest"),
                "duals_digest": head.get("duals_digest"),
                "counter_digest": head.get("counter_digest"), "obsolete": head.get("obsolete")}
    _need(set(completion) == set(expected) and completion == expected,
          "v41:completion_state_complete")


def _expected_relation(reference: dict[str, Any], head: dict[str, Any],
                       origin: dict[str, Any], ordinary: dict[str, Any]) -> dict[str, Any]:
    body = {"schema": RELATION_SCHEMA, "kind": "exact_no_progress",
            "origin_digest": origin.get("state_digest"),
            "ordinary_final_digest": ordinary.get("state_digest"),
            "physical_final_digest": head.get("completion_state_digest"),
            "head_sha256": reference.get("physical_head", {}).get("sha256"),
            "archive_sha256": reference.get("base_archive", {}).get("sha256"),
            "archive_head": reference.get("base_head"), "sequence": reference.get("sequence"),
            "last_shard_sha256": reference.get("last_shard_sha256"), "chain": reference.get("chain"),
            "next_row": reference.get("next_row"), "open_query": reference.get("open_query"),
            "rank": reference.get("rank"), "boundary_rank": reference.get("boundary_rank"),
            "cumulative_examined": reference.get("cumulative_examined"),
            "cumulative_accepted": reference.get("cumulative_accepted"),
            "record_count": reference.get("record_count"), "event_count": reference.get("event_count"),
            "dual_count": reference.get("dual_count"), "records_digest": head.get("records_digest"),
            "events_digest": head.get("events_digest"), "duals_digest": head.get("duals_digest"),
            "ordinary_records_digest": ordinary.get("records_digest"),
            "ordinary_events_digest": ordinary.get("events_digest"),
            "ordinary_duals_digest": ordinary.get("duals_digest"),
            "epoch": reference.get("epoch"), "counter_digest": reference.get("counter_digest"),
            "semantic_counters": ordinary.get("semantic_counters"),
            "completed_counters": ordinary.get("completed_counters"),
            "terminal_bindings": reference.get("completed_terminals"),
            "ordinary_terminal_bindings": ordinary.get("terminal_bindings"),
            "ordinary_K_parent_bindings": ordinary.get("K_parent_bindings"),
            "obsolete": reference.get("obsolete")}
    body["digest"] = _digest(body)
    return body


def _validate_exact_relation(reference: dict[str, Any], head: dict[str, Any],
                             origin: dict[str, Any], ordinary: dict[str, Any]) -> None:
    expected = _expected_relation(reference, head, origin, ordinary)
    _need(reference.get("no_progress_relation") == expected, "v41:exact_no_progress_relation")


def _physical_reference_shape(reference: Any, authority: Any) -> None:
    required = {"kind", "owner", "ordinary", "ordinary_state", "row27_origin", "authority",
                "base_archive", "base_head", "physical_head", "shards", "base_sequence",
                "sequence", "last_shard_sha256", "chain", "next_row", "open_query",
                "cumulative_examined", "cumulative_accepted", "rank", "boundary_rank",
                "record_count", "event_count", "dual_count", "epoch", "counter_digest",
                "completed_terminals", "no_progress_relation", "obsolete"}
    _need(isinstance(reference, dict) and required <= set(reference) and
          reference.get("kind") == "physical_shard_chain" and reference.get("owner") == "producer" and
          isinstance(reference.get("ordinary"), dict) and isinstance(reference.get("ordinary_state"), dict) and
          isinstance(reference.get("row27_origin"), dict) and isinstance(reference.get("shards"), list) and
          isinstance(reference.get("completed_terminals"), list) and
          reference.get("authority") == (authority.identity if authority is not None else None),
          "v41:physical_reference_shape")
    for forbidden in ("full_query", "full_target", "source_word", "bridge_word", "duplicate_shards"):
        _need(forbidden not in reference, "v41:physical_metadata_forbidden")
    base = reference["base_archive"]
    _need(isinstance(base, dict) and base.get("url") == BASE_RELEASE_URL and
          int(base.get("bytes", -1)) == BASE_ZIP_BYTES and base.get("sha256") == BASE_ZIP_SHA256 and
          int(base.get("sequence", -1)) == BASE_SEQUENCE and
          int(reference.get("base_sequence", -1)) == BASE_SEQUENCE and
          reference.get("base_head") == base.get("head"), "v41:base_identity")


def _validate_physical_v41(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    """Authenticate origin -> base -> local -> terminal with no live alias."""
    key = _digest(reference)
    cached = getattr(meter, "_v41_physical_cache", None)
    if isinstance(cached, dict) and cached.get("key") == key:
        return cached
    _CALLS["physical_validation"] += 1
    _need(authority is not None, "v41:physical_authority_required")
    _physical_reference_shape(reference, authority)
    ordinary = _single_ordinary_reader(reference["ordinary"], authority, meter)
    _need(reference.get("row27_origin") == ordinary["origin"], "v41:row27_origin_exact")
    _need(reference.get("ordinary_state") == ordinary["final"], "v41:ordinary_final_exact")
    replayed = _base_archive_v41(reference, authority, meter, ordinary)
    replay = replayed["replay"]; boundary = replayed["boundary"]; state = replayed["state"]
    base_snapshot = replayed["base_snapshot"]
    border = _BorderReplay(replay, meter); prior = set(replayed.get("prior_pivots", set()))
    record_full = replayed["record_full"]; event_full = replayed["event_full"]
    dual_full = replayed["dual_full"]; b_rows = replayed["B_rows"]
    head_path, head, head_raw = _V40._v39_identity(reference["physical_head"], meter,
                                                   "v41.physical_head")
    _V40._v39_head_check(head, reference["base_archive"], bool(reference.get("obsolete")))
    _need(reference["physical_head"] == {"path": reference["physical_head"]["path"],
                                          "bytes": len(head_raw), "sha256": _sha(head_raw)},
          "v41:physical_head_identity")
    count = len(reference["shards"])
    _need(int(reference.get("sequence", -1)) == BASE_SEQUENCE + count and
          len({str(item.get("path")) for item in reference["shards"]}) == count and
          len(list(head_path.parent.glob("shard.*.json"))) == count,
          "v41:physical_shard_roster")
    for offset, identity in enumerate(reference["shards"], 1):
        expected = BASE_SEQUENCE + offset
        path, shard, raw = _V40._v39_identity(identity, meter,
                                              "v41.physical_shard_%08d" % expected)
        _need(path.parent == head_path.parent and path.name == "shard.%08d.json" % expected and
              identity == {"path": identity["path"], "bytes": len(raw), "sha256": _sha(raw)},
              "v41:physical_shard_identity")
        state["sequence"] = expected
        _local_shard_v41(shard, expected, border, boundary, state, prior, meter, reference,
                         record_full, event_full, dual_full, b_rows)
    current = int(state["_v41_row"])
    if bool(reference.get("obsolete")):
        if "R:" + str(current) not in state["_v41_completed"]:
            _advance_terminal_v41(state, border,
                                  _physical_terminal(reference, "R:" + str(current)),
                                  record_full, event_full)
        state["query"] = None
    else:
        open_query = head.get("open_query")
        _need(isinstance(open_query, dict), "v41:open_query")
        open_row = _row_id(open_query.get("query_id"), "open_query")
        if open_row == current + 1:
            _advance_terminal_v41(state, border,
                                  _physical_terminal(reference, "R:" + str(current)),
                                  record_full, event_full)
            state["_v41_row"] = open_row; state["query"] = _copy_small(open_query)
        else:
            _need(open_row == current and state.get("query") == open_query,
                  "v41:open_query_chronology")
    _need(head.get("sequence") == reference.get("sequence") == int(state["sequence"]) - 1 and
          head.get("last_shard_sha256") == state.get("previous") == reference.get("last_shard_sha256") and
          head.get("chain") == state.get("chain") == reference.get("chain") and
          head.get("next_row") == reference.get("next_row") == ordinary["final"].get("next_row") and
          head.get("open_query") == reference.get("open_query") == state.get("query") and
          head.get("rank") == reference.get("rank") == border.rank() and
          head.get("boundary_rank") == reference.get("boundary_rank") == border.boundary_rank() and
          head.get("cumulative_examined") == reference.get("cumulative_examined") ==
          BASE_EXAMINED + int(state.get("examined", 0)) and
          head.get("cumulative_accepted") == reference.get("cumulative_accepted") ==
          BASE_ACCEPTED + int(state.get("accepted", 0)) and
          head.get("record_count") == reference.get("record_count") == state.get("records") and
          head.get("event_count") == reference.get("event_count") == state.get("events") and
          head.get("dual_count") == reference.get("dual_count") == state.get("duals") and
          head.get("records_digest") == state.get("_v41_records_digest") and
          head.get("events_digest") == state.get("_v41_events_digest") and
          head.get("duals_digest") == state.get("_v41_duals_digest") and
          head.get("epoch") == reference.get("epoch") == state.get("epoch") and
          head.get("counter_digest") == reference.get("counter_digest") == _digest(state.get("semantic", {})),
          "v41:complete_head_binding")
    _need(head.get("base_rank") == base_snapshot["rank"] == BASE_RANK and
          head.get("base_record_count") == base_snapshot["records"] and
          head.get("base_event_count") == base_snapshot["events"] and
          head.get("base_dual_count") == base_snapshot["duals"] and
          head.get("base_epoch") == base_snapshot["epoch"] and
          head.get("base_counter_digest") == _digest(base_snapshot["semantic"]),
          "v41:immutable_base_snapshot")
    _need(head.get("completed_terminals") == reference.get("completed_terminals"),
          "v41:completed_terminal_roster")
    _completion_state(head, state)
    final = ordinary["final"]
    _need(record_full.count == final.get("record_count") and event_full.count == final.get("event_count") and
          dual_full.count == final.get("dual_count") and record_full.digest() == final.get("records_digest") and
          event_full.digest() == final.get("events_digest") and dual_full.digest() == final.get("duals_digest") and
          state.get("_v41_records_chain") == final.get("records_chain") == final.get("epoch_digest") and
          state.get("_v41_events_chain") == final.get("events_chain") and
          state.get("_v41_duals_chain") == final.get("duals_chain") and
          state.get("semantic") == final.get("semantic_counters"),
          "v41:ordinary_physical_full_stream")
    if bool(reference.get("obsolete")):
        latest = reference["completed_terminals"][-1]
        _need(head.get("open_query") is None and head.get("obsolete") is True and
              head.get("completion_state", {}).get("obsolete") is True and
              head.get("eof_binding") == _eof_binding(head, latest) and
              _row_id(latest.get("query_id"), "eof") + 1 == int(head.get("next_row")),
              "v41:genuine_eof_binding")
    _validate_exact_relation(reference, head, ordinary["origin"], final)
    stream = {"schema": STREAM_SCHEMA, "rank_B": len(b_rows), "rank_K": 0,
              "B_rows": b_rows, "K_rows": [], "B_digest": _digest(b_rows),
              "K_digest": _digest([]), "membership_digest": _digest({"B": b_rows, "K": []}),
              "row_owner_count": 1, "combined_row_maps": 0}
    result = {"key": key, "ordinary": final, "origin": ordinary["origin"], "stream": stream,
              "base_snapshot": base_snapshot, "delta_count": count,
              "terminal": bool(reference.get("obsolete")), "head": head,
              "head_sha256": _sha(head_raw), "rank_K_terminal_border": border.rank() - border.boundary_rank(),
              "packed_B_owners_retained": 0, "metadata_owners_retained": 1}
    # The physical packed B owner is released before independent positive
    # reconstruction starts; only its one immutable metadata roster remains.
    replayed.clear(); del border, replay, boundary, state
    meter._v41_physical_cache = result
    return result


def _no_k(value: Any) -> bool:
    if isinstance(value, dict):
        for key, child in value.items():
            if str(key) in {"K_roster", "K_items", "K_rows", "k_insertion"} and child:
                return False
            if not _no_k(child):
                return False
    elif isinstance(value, list):
        return all(_no_k(child) for child in value)
    return True


def _validate_resource_v41(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    _CALLS["resource_validation"] += 1
    _need(reference.get("obsolete") is False, "v41:resource_not_obsolete")
    info = _validate_physical_v41(reference, authority, meter)
    checkpoint = {"schema": RESOURCE_SCHEMA, "kind": "ordinary_continuation",
                  "owner": "checker", "next_row": reference.get("next_row"),
                  "open_query": reference.get("open_query"), "authority": authority.identity,
                  "origin_digest": info["origin"].get("state_digest"),
                  "ordinary_state_digest": info["ordinary"].get("state_digest"),
                  "physical_state_digest": info["head"].get("completion_state_digest"),
                  "physical_head": reference.get("physical_head"),
                  "base_archive": reference.get("base_archive"),
                  "sequence": reference.get("sequence"), "last_shard_sha256": reference.get("last_shard_sha256"),
                  "chain": reference.get("chain"), "no_progress_relation": reference.get("no_progress_relation"),
                  "counts": {"records": reference.get("record_count"), "events": reference.get("event_count"),
                             "duals": reference.get("dual_count"),
                             "cumulative_examined": reference.get("cumulative_examined"),
                             "cumulative_accepted": reference.get("cumulative_accepted")},
                  "digests": {"records": info["head"].get("records_digest"),
                              "events": info["head"].get("events_digest"),
                              "duals": info["head"].get("duals_digest"),
                              "epoch": reference.get("epoch"),
                              "counter": reference.get("counter_digest")},
                  "completed_counters": info["ordinary"].get("completed_counters"),
                  "terminal_bindings": reference.get("completed_terminals"),
                  "physical_replay": {"base_consumed": True, "delta_count": info["delta_count"],
                                      "terminal_border_rank": info["rank_K_terminal_border"]}}
    checkpoint["state_digest"] = _digest(checkpoint)
    _need(_no_k(checkpoint), "v41:resource_K_forbidden")
    return checkpoint


def _add_ledger(left: dict[str, int], right: dict[str, int], scale: int = 1) -> dict[str, int]:
    out = {str(key): int(value) % 3 for key, value in left.items() if int(value) % 3}
    for key, value in right.items():
        updated = (out.get(str(key), 0) + int(scale) * int(value)) % 3
        if updated:
            out[str(key)] = updated
        else:
            out.pop(str(key), None)
    return out


def _scale_ledger(value: dict[str, int], scale: int) -> dict[str, int]:
    return {str(key): (int(raw) * int(scale)) % 3 for key, raw in value.items()
            if (int(raw) * int(scale)) % 3}


def _validate_independent_k(item: dict[str, Any], binding: dict[str, Any],
                            prior: dict[str, dict[str, Any]], index: int) -> None:
    """Re-derive the public recurrence from independent ordinary authority."""
    label = "K:" + str(index); record = binding.get("record"); event = binding.get("event")
    _need(isinstance(record, dict) and isinstance(event, dict) and
          binding.get("record_digest") == _digest(record) and
          binding.get("event_digest") == _digest(event) and
          event.get("query_id") == record.get("query_id") and event.get("digest") == _digest(record) and
          record.get("schema") == "ZERO_CORRELATION/K_RANK_RISE",
          "v41:K_parent_record_event")
    ancestry = item.get("ancestry")
    _need(item.get("label") == label and isinstance(ancestry, dict) and
          ancestry.get("kind") == "K_recurrence" and
          ancestry.get("parent_query") == record.get("query_id"), "v41:K_parent_query")
    candidate_word = [int(letter) for letter in record.get("candidate_word", [])]
    candidate_E = {str(key): int(value) % 3 for key, value in
                   record.get("candidate_discrepancy", {}).items() if int(value) % 3}
    q_value = {str(key): int(value) % 3 for key, value in record.get("Q", {}).items()
               if int(value) % 3}
    coefficients = {str(key): int(value) % 3 for key, value in record.get("c", {}).items()
                    if int(value) % 3}
    scale = int(record.get("normalization_scale", 0))
    _need(candidate_word and all(letter in (-2, -1, 1, 2) for letter in candidate_word) and
          list(_OWNER.word_reduce(candidate_word)) == candidate_word and scale in (1, 2) and
          all(key in prior and value in (1, 2) for key, value in coefficients.items()),
          "v41:K_independent_inputs")
    parts: list[tuple[int, ...]] = [tuple(candidate_word)]
    for old_label in sorted(coefficients):
        parts.extend([_OWNER.word_inv(tuple(prior[old_label]["word"]))] * coefficients[old_label])
    inner = _OWNER.word_mul(*parts)
    expected_word = _OWNER.word_reduce(_OWNER.word_mul(*([inner] * scale)))
    prior_sum: dict[str, int] = {}
    for old_label, coefficient in coefficients.items():
        prior_sum = _add_ledger(prior_sum, prior[old_label]["discrepancy"], coefficient)
    expected_E = _scale_ledger(_add_ledger(_add_ledger(candidate_E, q_value), prior_sum, -1), scale)
    _need(item.get("candidate_word") == candidate_word and item.get("candidate_E") == candidate_E and
          item.get("Q") == q_value and item.get("c") == coefficients and
          int(item.get("normalization_scale", 0)) == scale and
          list(item.get("word", [])) == list(expected_word) and
          item.get("discrepancy") == expected_E and item.get("raw_coefficients") == {label: 1} and
          ancestry.get("candidate_word") == candidate_word and ancestry.get("Q") == q_value and
          ancestry.get("c") == coefficients and int(ancestry.get("s", 0)) == scale and
          ancestry.get("prior_labels") == sorted(coefficients) and
          item.get("word_formula") == "red((W_v product_l W_l^(-c_l))^s)" and
          item.get("E_formula") == "s*(E_v+Q-sum(c_l E_l))" and
          item.get("strict_rank_rise") is True,
          "v41:K_independent_recurrence")


def _compare_k_item(producer: dict[str, Any], independent: dict[str, Any],
                    binding: dict[str, Any], prior: dict[str, dict[str, Any]], index: int) -> None:
    _validate_independent_k(independent, binding, prior, index)
    # Individual equality is intentional: an E+d,Q-d compensation cannot be
    # hidden behind an unchanged summed discrepancy.
    fields = {"label", "row", "word", "discrepancy", "pivot", "rank", "raw_coefficients",
              "rho0", "rho1", "rho1_flattened", "rho1_actual_flattened", "q", "ancestry",
              "candidate_word", "candidate_E", "Q", "c", "normalization_scale",
              "word_formula", "E_formula", "replay", "strict_rank_rise"}
    _need(isinstance(producer, dict) and fields <= set(producer) and fields <= set(independent) and
          all(producer.get(key) == independent.get(key) for key in fields),
          "v41:producer_K_full_compare")


def _roster_ref(stream: dict[str, Any]) -> dict[str, Any]:
    return {"kind": "authenticated_roster_ref", "schema": stream["schema"],
            "count": stream["rank_B"], "digest": stream["B_digest"],
            "owner": "kernel.bordered_stream.B_rows"}


def _invariant_refs(kernel: dict[str, Any]) -> dict[str, Any]:
    return {"initial": _digest(kernel.get("initial")),
            "anchor": _digest(kernel.get("anchor_diagnostics")),
            "bridge": _digest(kernel.get("bridge")), "queue": _digest(kernel.get("queue")),
            "actions": _digest(kernel.get("actions")),
            "action_matrices": _digest(kernel.get("action_matrices")),
            "inverse_laws": _digest(kernel.get("inverse_laws")),
            "authority_row_stream": _digest(kernel.get("row_stream")),
            "K": _digest(kernel.get("K_roster"))}


def _closure_payload(reference: dict[str, Any], stream: dict[str, Any],
                     kernel: dict[str, Any]) -> dict[str, Any]:
    return {"schema": CLOSURE_SCHEMA,
            "bordered_stream": {"schema": stream["schema"], "rank_B": stream["rank_B"],
                                "rank_K": stream["rank_K"], "B_digest": stream["B_digest"],
                                "K_digest": stream["K_digest"],
                                "membership_digest": stream["membership_digest"]},
            "invariants": _invariant_refs(kernel),
            "physical_reference_digest": _digest(reference),
            "physical_head_sha256": reference.get("physical_head", {}).get("sha256"),
            "ordinary_reference_digest": _digest(reference.get("ordinary")),
            "ordinary_state_digest": reference.get("ordinary_state", {}).get("state_digest"),
            "row27_origin_digest": reference.get("row27_origin", {}).get("state_digest"),
            "authority": reference.get("authority")}


def _compare_full_invariant(left: dict[str, Any], right: dict[str, Any]) -> None:
    for key in ("initial", "row_stream", "bridge", "queue", "actions", "action_matrices",
                "inverse_laws", "anchor_diagnostics", "K_roster"):
        _need(left.get(key) == right.get(key), "v41:full_invariant_" + key)


class _SequenceView:
    def __init__(self, owner: "_IndependentBorderedBasis"):
        self.owner = owner

    def __len__(self) -> int:
        return len(self.owner.bspace.pivots) + len(self.owner.z.pivots)

    def __iter__(self):
        yield from self.owner.bspace.pivots; yield from self.owner.z.pivots

    def __getitem__(self, index: int) -> str:
        return list(self)[index]


class _CombinedRowsView:
    def __init__(self, owner: "_IndependentBorderedBasis"):
        self.owner = owner

    def __getitem__(self, pivot: str) -> dict[str, int]:
        if pivot in self.owner.bspace.rows:
            return self.owner.bspace.rows[pivot]
        return self.owner.z.rows[pivot]

    def values(self):
        yield from self.owner.bspace.rows.values(); yield from self.owner.z.rows.values()

    def items(self):
        yield from self.owner.bspace.rows.items(); yield from self.owner.z.rows.items()


class _BRowsView:
    def __init__(self, owner: "_IndependentBorderedBasis"):
        self.owner = owner

    def __len__(self) -> int: return len(self.owner._b_order)
    def __iter__(self): return iter(self.owner._b_order)
    def __contains__(self, key: object) -> bool: return str(key) in self.owner._b_pivot
    def __getitem__(self, label: str) -> dict[str, int]:
        return self.owner.bspace.rows[self.owner._b_pivot[str(label)]]
    def get(self, label: str, default: Any = None) -> Any:
        return self[label] if label in self else default
    def items(self):
        for label in self.owner._b_order: yield label, self[label]
    def values(self):
        for label in self.owner._b_order: yield self[label]


class _RosterView:
    def __init__(self, owner: "_IndependentBorderedBasis"):
        self.owner = owner

    def __contains__(self, key: object) -> bool:
        return str(key) in self.owner.b_rows or str(key) in self.owner.k_rows
    def __getitem__(self, label: str) -> dict[str, int]:
        return self.owner.b_rows[label] if str(label).startswith("B:") else self.owner.k_rows[str(label)]
    def get(self, label: str, default: Any = None) -> Any:
        return self[label] if label in self else default
    def items(self):
        yield from self.owner.b_rows.items(); yield from self.owner.k_rows.items()


class _IndependentCombinedView:
    def __init__(self, owner: "_IndependentBorderedBasis"):
        self.owner = owner; self.rows = _CombinedRowsView(owner); self.pivots = _SequenceView(owner)

    def reduce(self, value: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        remainder, b = self.owner.bspace.reduce(dict(value)); remainder, z = self.owner.z.reduce(remainder)
        out = dict(b)
        for label, coefficient in z.items():
            out[label] = int(coefficient) % 3
        return remainder, {key: value for key, value in out.items() if value}

    def replay(self, relation: dict[str, int], _roster: Any = None) -> dict[str, int]:
        out: dict[str, int] = {}
        for label, coefficient in relation.items():
            if str(label).startswith("B:"):
                row = self.owner.b_rows[str(label)]
            elif str(label).startswith("Z:"):
                row = self.owner.z.rows[self.owner._z_pivot[str(label)]]
            else:
                row = self.owner.k_rows[str(label)]
            out = _OWNER.add_sparse(out, row, int(coefficient))
        return out


class _IndependentBorderedBasis:
    """Checker-native v434 owner: one B echelon plus rank-K quotient Z."""
    def __init__(self, boundary: Any, meter: Any):
        self.boundary = boundary; self.meter = meter; self.bspace = _OWNER.Echelon(meter)
        self.z = _OWNER.Echelon(meter); self.combined = _IndependentCombinedView(self)
        self._b_order: list[str] = []; self._b_pivot: dict[str, str] = {}
        self._raw_k: dict[str, dict[str, int]] = {}; self._k_order: list[str] = []
        self._z_formals: dict[str, tuple[dict[str, int], dict[str, int]]] = {}
        self.boundary_ledgers: dict[str, dict[str, int]] = {}
        self.combined_ledgers: dict[str, dict[str, int]] = {}
        self.b_ledgers = self.boundary_ledgers; self.b_coefficients: dict[str, dict[str, int]] = {}
        self.b_formals: dict[str, tuple[dict[str, int], dict[str, int]]] = {}
        self.b_rows = _BRowsView(self); self.k_rows = self._raw_k
        self.k_items: list[dict[str, Any]] = []; self.active_registry: set[str] = set()
        self.insertion_events: list[dict[str, Any]] = []

    def _z_pivot(self, label: str) -> str:
        return self.z.pivots[int(str(label).split(":", 1)[1])]

    def _rebuild_z(self) -> None:
        self.z = _OWNER.Echelon(self.meter); self._z_formals = {}
        for index, label in enumerate(self._k_order):
            normal, reduction = self.bspace.reduce(dict(self._raw_k[label]))
            q: dict[str, int] = {}
            for old, coefficient in reduction.items():
                q = _add_ledger(q, self.boundary_ledgers[old], coefficient)
            detail = self.z.insert(normal, "Z:" + str(index))
            _need(detail is not None, "v41:independent_Z_rank")
            q_formal = _scale_ledger(q, -int(detail["scale"])); c_formal = {label: int(detail["scale"]) % 3}
            for old, coefficient in detail["reduction"].items():
                old_q, old_c = self._z_formals[old]
                q_formal = _add_ledger(q_formal, old_q, -int(detail["scale"]) * int(coefficient))
                c_formal = _add_ledger(c_formal, old_c, -int(detail["scale"]) * int(coefficient))
            formal = self.boundary.psi(q_formal)
            for k_label, coefficient in c_formal.items():
                formal = _OWNER.add_sparse(formal, self._raw_k[k_label], coefficient)
            _need(formal == detail["row"], "v41:independent_Z_formal")
            self._z_formals["Z:" + str(index)] = (q_formal, c_formal)
        _need(len(self.z.pivots) == len(self._k_order), "v41:independent_Z_complete")

    def add_boundary(self, column: dict[str, int], raw_identity: str) -> dict[str, Any]:
        remainder, old = self.bspace.reduce(dict(column)); _need(remainder, "v41:independent_B_new")
        pivot = min(remainder); scale = 1 if int(remainder[pivot]) == 1 else 2
        stored = _OWNER.scale_sparse(remainder, scale); label = "B:" + str(len(self._b_order))
        ledger = {str(raw_identity): 1}
        for old_label, coefficient in old.items():
            ledger = _add_ledger(ledger, self.boundary_ledgers[old_label], -int(coefficient))
        ledger = _scale_ledger(ledger, scale)
        detail = self.bspace.insert(dict(column), label)
        _need(detail is not None and detail["row"] == stored, "v41:independent_B_insert")
        self._b_order.append(label); self._b_pivot[label] = str(detail["pivot"])
        self.boundary_ledgers[label] = ledger; self.combined_ledgers[label] = ledger
        self.b_coefficients[label] = {}; self.b_formals[label] = (ledger, {})
        self.active_registry.update(stored)
        self.insertion_events.append({"kind": "B", "label": label, "column": dict(column),
            "raw_identity": str(raw_identity), "boundary_row": stored, "combined_row": stored,
            "boundary_pivot": str(detail["pivot"]), "boundary_scale": int(detail["scale"]),
            "boundary_reduction": dict(detail["reduction"]),
            "combined_detail": {"pivot": str(detail["pivot"]), "scale": 1, "row": stored,
                                "reduction": {}, "relation": {label: 1}}})
        self._rebuild_z(); self.meter.bump("boundary_rank_rises", 1, "v41.boundary_rank_rise")
        return {"label": label, "row": stored, "ledger": ledger,
                "pivot": str(detail["pivot"]), "scale": scale, "raw_identity": str(raw_identity)}

    def add_k(self, row: dict[str, int], label: str, word: Any, ledger: dict[str, int], node: int,
              states: Any, ancestry: dict[str, Any]) -> dict[str, Any]:
        self.meter.reserve("active_keys", len(row), "v41.kernel_rank_rise")
        raw = {str(key): int(value) % 3 for key, value in row.items() if int(value) % 3}
        _need(label == "K:" + str(len(self._k_order)) and raw, "v41:independent_K_owner")
        self._raw_k[label] = raw; self._k_order.append(label); self._rebuild_z()
        zrow = self.z.rows[self._z_pivot("Z:" + str(len(self._k_order) - 1))]
        _need(zrow == raw, "v41:independent_K_strict")
        flattened: dict[str, int] = {}
        for index, state in enumerate(states):
            flattened = _OWNER.add_sparse(flattened, _OWNER.local_row(index, state.u))
        normalized = _OWNER.add_sparse(flattened, self.boundary.psi(ledger), -1)
        _need(normalized == raw, "v41:independent_K_affine")
        item = {"label": label, "row": raw, "word": list(word), "discrepancy": ledger,
                "pivot": min(raw), "rank": self.rank(), "raw_coefficients": {label: 1},
                "word_node": node, "rho0": [_OWNER.element_blob(state.a).hex() for state in states],
                "rho1": [{"roof": _OWNER.element_blob(state.a).hex(),
                          "fox": _OWNER.local_row(index, state.u)} for index, state in enumerate(states)],
                "rho1_flattened": normalized, "rho1_actual_flattened": flattened,
                "q": list(_OWNER.h2_word(word)), "ancestry": ancestry}
        self.k_items = self.k_items + [item]; self.combined_ledgers[label] = {}
        self.b_formals[label] = ({}, {label: 1}); self.active_registry.update(raw)
        self.insertion_events.append({"kind": "K", "label": label, "row": raw,
                                      "combined_detail": {"row": raw, "relation": {label: 1}}})
        self.meter.bump("active_keys", len(raw), "v41.kernel_rank_rise")
        return item

    def rank(self) -> int:
        return len(self.bspace.pivots) + len(self._k_order)

    def roster(self) -> _RosterView:
        return _RosterView(self)

    def expand_correction(self, correction: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        q: dict[str, int] = {}; c: dict[str, int] = {}
        for label, coefficient in correction.items():
            coefficient = int(coefficient) % 3
            if not coefficient:
                continue
            if str(label).startswith("B:"):
                q = _add_ledger(q, self.boundary_ledgers[str(label)], coefficient)
            elif str(label).startswith("Z:"):
                zq, zc = self._z_formals[str(label)]
                q = _add_ledger(q, zq, coefficient); c = _add_ledger(c, zc, coefficient)
            else:
                c[str(label)] = (c.get(str(label), 0) + coefficient) % 3
        return q, {key: value for key, value in c.items() if value}


def _compact_independent_B(basis: Any) -> dict[str, Any]:
    digest = hashlib.sha256(); digest.update(b"[")
    events = {str(item.get("label")): item for item in basis.insertion_events
              if isinstance(item, dict) and item.get("kind") == "B"}
    for index, label in enumerate(basis._b_order):
        if index:
            digest.update(b",")
        event = events.get(label); _need(isinstance(event, dict), "v41:independent_B_event")
        digest.update(_canon({"label": label, "raw_identity": event.get("raw_identity"),
                              "column_digest": _digest(event.get("column", {}))}))
    digest.update(b"]")
    return {"kind": "independent_B_authority_ref", "count": len(basis._b_order),
            "digest": digest.hexdigest(), "row_owner": "LIVE_STATE.basis.bspace"}


def _positive_result_v41(authority: Any, meter: Any, checkpoint: Any = None,
                         resume_state: Any = None) -> dict[str, Any]:
    producer = _PENDING_PRODUCER
    _need(isinstance(producer, dict) and _V40._route_guard_v39(producer) == "COMPLETE",
          "v41:positive_route")
    reference = producer.get("physical_reference")
    info = _validate_physical_v41(reference, authority, meter)
    # This pinned owner rebuilds all 6,441 authority rows, B/K recurrence,
    # queue actions, matrices, inverses and anchor without producer objects.
    old_basis = _OWNER.Basis; old_pure = _OWNER.pure_boundary_roster
    _OWNER.Basis = _IndependentBorderedBasis
    _OWNER.pure_boundary_roster = _compact_independent_B
    try:
        independent = _V40._OLD_POSITIVE(authority, meter, None, None)
    finally:
        _OWNER.Basis = old_basis; _OWNER.pure_boundary_roster = old_pure
    _CALLS["independent_positive"] += 1
    kernel = independent.get("kernel")
    _need(isinstance(kernel, dict) and kernel.get("complete") is True,
          "v41:independent_kernel")
    _need(kernel.get("boundary", {}).get("rank") == info["stream"]["rank_B"] and
          kernel.get("boundary", {}).get("record_count") == info["ordinary"].get("record_count") and
          kernel.get("boundary", {}).get("epoch_digest") == info["ordinary"].get("epoch_digest") and
          kernel.get("boundary", {}).get("terminal_digest") == info["ordinary"].get("records_digest") and
          kernel.get("boundary", {}).get("event_digest") == info["ordinary"].get("events_digest"),
          "v41:independent_ordinary_boundary")
    source_items = producer.get("kernel", {}).get("K_roster")
    independent_items = kernel.get("K_roster")
    bindings = {str(item.get("query_id")): item for item in
                info["ordinary"].get("K_parent_bindings", []) if isinstance(item, dict)}
    _need(isinstance(source_items, list) and isinstance(independent_items, list) and
          len(source_items) == len(independent_items) == len(bindings) and len(independent_items) > 0,
          "v41:K_roster_cardinality")
    prior: dict[str, dict[str, Any]] = {}
    for index, (source, item) in enumerate(zip(source_items, independent_items)):
        parent = str(item.get("ancestry", {}).get("parent_query"))
        binding = bindings.get(parent); _need(isinstance(binding, dict), "v41:K_parent_binding")
        _compare_k_item(source, item, binding, prior, index); prior[str(item["label"])] = item
    k_rows = [{"label": item.get("label"), "pivot": item.get("pivot"),
               "row_digest": _digest(item.get("row", {}))} for item in independent_items]
    b_rows = info["stream"]["B_rows"]
    stream = {"schema": STREAM_SCHEMA, "rank_B": len(b_rows), "rank_K": len(k_rows),
              "B_rows": b_rows, "K_rows": k_rows, "B_digest": info["stream"]["B_digest"],
              "K_digest": _digest(k_rows),
              "membership_digest": _digest({"B": b_rows, "K": k_rows}),
              "row_owner_count": 1, "combined_row_maps": 0}
    boundary = kernel.setdefault("boundary", {})
    boundary.pop("canonicalized_rows", None); boundary.pop("combined_rows", None)
    boundary["pure_B_roster"] = _roster_ref(stream)
    boundary["mixed_basis"] = boundary["pure_B_roster"]
    kernel["bordered_stream"] = stream; kernel["combined_materialized"] = False
    kernel["bordered_owner"] = {"large": "boundary", "small": "Z", "rank_B": len(b_rows),
                                  "rank_K": len(k_rows), "combined_materialized": False,
                                  "stream_schema": STREAM_SCHEMA}
    kernel["physical_replay"] = {"base_consumed": True, "delta_count": info["delta_count"],
                                  "terminal_obsolete": info["terminal"],
                                  "head_sha256": info["head_sha256"]}
    payload = _closure_payload(reference, stream, kernel)
    closure = {"schema": CLOSURE_SCHEMA, "payload": payload, "digest": _digest(payload)}
    kernel["closure"] = closure
    result = {"schema": _OWNER.SCHEMA, "status": "COMPLETE", "terminal": PASS,
              "accepted": True, "independent": True, "complete": True,
              "A4_presentation_input": independent.get("A4_presentation_input"),
              "A4_invariant_closure": independent.get("A4_invariant_closure"),
              "A4_word_bearing_K": independent.get("A4_word_bearing_K"),
              "authority": independent.get("authority"), "runtime": dict(independent.get("runtime", {})),
              "primitive_inventory": dict(independent.get("primitive_inventory", {})),
              "reverse_suffix_dag": dict(independent.get("reverse_suffix_dag", {})),
              "kernel": kernel, "closure": closure, "physical_reference": reference,
              "performance": independent.get("performance"), "resource": independent.get("resource"),
              "driver_contract": independent.get("driver_contract"),
              "forbidden_downstream": independent.get("forbidden_downstream"),
              "resume": {"restored": True, "next_row": reference.get("next_row"),
                         "rebuild_compared": True, "physical_chain": True}}
    result["runtime"]["single_read_ordinary"] = True
    result["runtime"]["independent_full_invariant"] = True
    result["primitive_inventory"]["one_packed_B_owner"] = True
    result["primitive_inventory"]["combined_row_maps"] = 0
    return result


def _compare_kernel_v41(producer: dict[str, Any], checker: dict[str, Any], authority: str) -> None:
    _CALLS["positive_compare"] += 1
    _need(_V40._route_guard_v39(producer) == "COMPLETE" and checker.get("status") == "COMPLETE" and
          checker.get("terminal") == PASS and checker.get("complete") is True and
          checker.get("accepted") is True and checker.get("independent") is True and
          producer.get("authority") == checker.get("authority") == authority,
          "v41:positive_identity")
    pk = producer.get("kernel"); ck = checker.get("kernel")
    _need(isinstance(pk, dict) and isinstance(ck, dict), "v41:positive_kernel_shape")
    _compare_full_invariant(pk, ck)
    _need(pk.get("bordered_stream") == ck.get("bordered_stream") and
          pk.get("boundary", {}).get("pure_B_roster") == ck.get("boundary", {}).get("pure_B_roster") and
          pk.get("boundary", {}).get("mixed_basis") == ck.get("boundary", {}).get("mixed_basis") and
          pk.get("bordered_owner") == ck.get("bordered_owner"), "v41:bordered_stream_compare")
    _need(all(producer.get(key) == checker.get(key) == 1 for key in
              ("A4_presentation_input", "A4_invariant_closure", "A4_word_bearing_K")),
          "v41:A4_flags_independent_compare")
    _need(producer.get("physical_reference") == checker.get("physical_reference"),
          "v41:physical_reference_compare")
    pclosure = producer.get("closure", pk.get("closure")); cclosure = checker.get("closure", ck.get("closure"))
    _need(isinstance(pclosure, dict) and pclosure == cclosure and
          pclosure.get("schema") == CLOSURE_SCHEMA and
          pclosure.get("digest") == _digest(pclosure.get("payload")) and
          pclosure.get("payload", {}).get("invariants") == _invariant_refs(ck),
          "v41:full_closure_compare")


def _read_output_v41(path_text: str, meter: Any) -> tuple[bytes, dict[str, Any]]:
    global _PENDING_PRODUCER
    raw, value = _V40._OLD_READ_OUTPUT(path_text, meter)
    _PENDING_PRODUCER = value
    return raw, value


def _validate_terminal_v41(reference: dict[str, Any], authority: Any,
                           meter: Any) -> dict[str, Any] | None:
    if isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain":
        pending = _PENDING_PRODUCER
        _need(isinstance(pending, dict), "v41:terminal_route_missing")
        route = _V40._route_guard_v39(pending)
        if route == UNKNOWN_RESOURCE:
            return _validate_resource_v41(reference, authority, meter)
        return _validate_physical_v41(reference, authority, meter)["ordinary"]
    return _V40._OLD_VALIDATE(reference, authority, meter)


def _validate_terminal_payload_v41(producer: dict[str, Any], status: str,
                                   authority: Any, meter: Any,
                                   base_checkpoint: dict[str, Any] | None = None) -> None:
    route = _V40._route_guard_v39(producer)
    _need(route == status, "v41:terminal_payload_route")
    if status == UNKNOWN_RESOURCE:
        _need(isinstance(base_checkpoint, dict) and base_checkpoint.get("schema") == RESOURCE_SCHEMA and
              base_checkpoint.get("kind") == "ordinary_continuation" and
              producer.get("checkpoint", {}).get("kind") == "physical_shard_chain" and
              producer.get("terminal") == UNKNOWN_RESOURCE and producer.get("complete") is False,
              "v41:resource_terminal_payload")
        if authority is not None:
            _need(producer.get("authority") in (None, authority.identity), "v41:resource_authority")
        return
    return _V40._OLD_VALIDATE_PAYLOAD_V39(producer, status, authority, meter, base_checkpoint)


def _parser_v41() -> Any:
    return _V40._parser_v39()


def _seal(value: dict[str, Any]) -> tuple[dict[str, Any], bytes]:
    out = dict(value); out["self_digest_sha256"] = _digest(out)
    return out, _canon(out)


class _FixtureMeter:
    def __init__(self) -> None:
        self._v41_fixture_mode = True; self._v39_fixture_mode = True
        self._v41_path_reads: dict[str, int] = {}
        self.semantic_counters: dict[str, int] = {}
        self.completed_counters: dict[str, int] = {}
        self.restore_validation_counters: dict[str, int] = {}
        self.host_counters = {"wall_seconds": 0.0, "input_bytes": 0}
        self.peak_counters = {"rss_bytes": 0, "checkpoint_peak_bytes": 0}

    def bump(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def reserve(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def validation_bump(self, *_args: Any, **_kwargs: Any) -> None:
        return None

    def terminal_bump(self, *_args: Any, **_kwargs: Any) -> None:
        return None


def _fixture_record(row: int) -> dict[str, Any]:
    return {"schema": "MEMBER", "query_id": "R:" + str(row), "rank": 0,
            "row_digest": _digest({"fixture_row": row}), "terminal": True}


def _fixture_event(record: dict[str, Any], index: int) -> dict[str, Any]:
    return {"index": index, "query_id": record["query_id"], "schema": record["schema"],
            "digest": _digest(record), "terminal": True}


def _fixture_base_raw() -> bytes:
    records = [_fixture_record(row) for row in range(1, 25)]
    events = [_fixture_event(record, index) for index, record in enumerate(records, 1)]
    epoch = _chain_digest(records)
    value = {"schema": _OWNER.LEGACY_PRODUCER_CHECKPOINT_SCHEMA, "owner": "producer",
             "next_row": 25, "row_cursor": 24, "bridge_cursor": 24,
             "row_digests": [_digest({"row": row}) for row in range(1, 25)],
             "bridge_digests": [_digest({"bridge": row}) for row in range(1, 25)],
             "row_chunks": [], "samples": [], "sample_rows": {},
             "oracle_records": records, "query_event_chain": events,
             "live_duals": [{}], "dual_event_chain": [], "word_ledger_dag": [],
             "K_roster": [], "insertion_events": [],
             "initial_terminal_records": records, "initial_terminal_chain": events,
             "epoch_digest": epoch, "queue": [], "queue_head": 0,
             "queue_phase": {"actions": [], "action_event_chain": [], "matrix": {},
                             "inverse_laws": {}, "queue_head": 0, "queue_length": 0,
                             "action_count": 0, "matrix_digest": _digest({})},
             "counters": {}, "semantic_counters": {"membership_queries": 24},
             "completed_counters": {"membership_queries": 24}, "host_counters": {},
             "peak_counters": {}, "restore_validation_counters": {}, "host_history": []}
    return _seal(value)[1]


def _fixture_segment(state: dict[str, Any], row: int, sequence: int,
                     base: dict[str, Any], previous: str | None, chain: str) -> tuple[dict[str, Any], bytes, str]:
    record = _fixture_record(row); event = _fixture_event(record, len(state["query_event_chain"]) + 1)
    epoch = _OWNER.sha((str(state["epoch_digest"]) + _digest(record)).encode("ascii"))
    semantic = {"membership_queries": row}
    value = {"schema": _OWNER.PRODUCER_DELTA_SCHEMA, "owner": "producer", "sequence": sequence,
             "base": base, "previous": previous, "kind": "row", "ordinal": row,
             "next_row": row + 1, "row_digests": [_digest({"row": row})],
             "bridge_digests": [_digest({"bridge": row})], "row_chunks": [], "samples": [],
             "oracle_records": [record], "query_event_chain": [event], "live_duals": [],
             "dual_event_chain": [], "word_ledger_dag": [], "K_roster": [],
             "insertion_events": [], "initial_terminal_records": [record],
             "initial_terminal_chain": [event], "queue_append": [], "sample_rows": {},
             "queue_head": 0, "queue_phase": {"actions": [], "action_event_chain": [],
                                                "matrix_updates": [], "inverse_laws": {}},
             "epoch_digest": epoch, "counters": {}, "semantic_counters": semantic,
             "completed_counters": semantic, "host_counters": {}, "peak_counters": {},
             "restore_validation_counters": {}, "host_history_append": []}
    value["chain"] = _OWNER._producer_delta_chain(value, chain)
    sealed, raw = _seal(value)
    return sealed, raw, value["chain"]


def _fixture_write(path: Path, raw: bytes) -> None:
    """Write only repository-external TemporaryDirectory fixture members."""
    _need(path.is_absolute() and str(path).startswith(tempfile.gettempdir()),
          "v41:fixture_write_scope")
    with path.open("wb") as stream:
        stream.write(raw)


def _fixture_delta_reader(meter: _FixtureMeter) -> dict[str, Any]:
    base_raw = _fixture_base_raw()
    with tempfile.TemporaryDirectory(prefix="task819_v41_reader_") as td:
        area = Path(td); base_path = area / "ordinary.base.json"; head_path = area / "ordinary.head.json"
        _fixture_write(base_path, base_raw)
        base = {"path": base_path.name, "bytes": len(base_raw), "sha256": _sha(base_raw)}
        state = _OWNER._checker_delta_base_state(base_raw)
        previous: str | None = None; chain = "0" * 64; raws: list[bytes] = []
        expected_origin = None
        for sequence, row in enumerate((25, 26, 27), 1):
            segment, raw, chain = _fixture_segment(state, row, sequence, base, previous, chain)
            _OWNER._checker_delta_apply(state, {key: value for key, value in segment.items()
                                                 if key != "self_digest_sha256"}, int(state["next_row"]))
            state["completed_counters"] = _copy_small(state["semantic_counters"])
            previous = _sha(raw); raws.append(raw)
            if int(state["next_row"]) == BASE_NEXT_ROW:
                expected_origin = _origin_receipt(state)
        expected_final = _ordinary_receipt(state)
        for sequence, raw in enumerate(raws, 1):
            _fixture_write(head_path.with_name(head_path.name + ".delta.%08d.json" % sequence), raw)
        head_body = {"schema": _OWNER.PRODUCER_DELTA_HEAD_SCHEMA, "owner": "producer", "base": base,
                     "segment_count": 3, "last_sequence": 3,
                     "last_segment": head_path.name + ".delta.00000003.json",
                     "last_segment_sha256": previous, "last_row": 27,
                     "next_row": 28, "chain": chain}
        head, head_raw = _seal(head_body); _fixture_write(head_path, head_raw)
        reference = {"kind": "delta_chain", "path": str(head_path), "bytes": len(head_raw),
                     "sha256": _sha(head_raw), "owner": "producer", "base": base,
                     "last_sequence": 3, "last_segment": head["last_segment"],
                     "last_segment_sha256": previous, "last_row": 27, "next_row": 28,
                     "chain": chain, "checkpoint_self_digest_sha256": head["self_digest_sha256"],
                     "replayable": True, "sealed": True}
        meter._v41_expected_origin = expected_origin; meter._v41_expected_final = expected_final
        result = _single_ordinary_reader(reference, None, meter)
        read_counts = list(meter._v41_path_reads.values())
        return {"origin_next_row": result["origin"]["next_row"],
                "final_next_row": result["final"]["next_row"],
                "origin_digest": result["origin"]["state_digest"],
                "final_digest": result["final"]["state_digest"],
                "segment_reads": result["segment_buffer_reads"],
                "read_counts": read_counts, "retained_full_states": result["retained_full_states"],
                "distinct": result["origin"]["state_digest"] != result["final"]["state_digest"]}


def _fixture_terminal_and_relation(meter: _FixtureMeter) -> dict[str, bool]:
    controls: dict[str, bool] = {}
    border = _BorderReplay(_OWNER._V36ReplayEchelon(meter), meter)
    record = _fixture_record(27); event = _fixture_event(record, 1)
    binding = {"query_id": "R:27", "row_digest": record["row_digest"],
               "record_digest": _digest(record), "event_digest": _digest(event),
               "record": record, "event": event}
    rd = _digest([]); ed = _digest([]); epoch = "0" * 64
    next_rd = _OWNER.sha((rd + binding["record_digest"]).encode("ascii"))
    next_ed = _OWNER.sha((ed + binding["event_digest"]).encode("ascii"))
    next_epoch = _OWNER.sha((epoch + binding["record_digest"]).encode("ascii"))
    terminal = {"schema": "d972-r07-word-independent-successor-kernel/v51/terminal-v1",
                "query_id": "R:27", "terminal_body": dict(record), "terminal_digest": _digest(record),
                "row_digest": record["row_digest"], "record": record, "event": event,
                "record_digest": binding["record_digest"], "event_digest": binding["event_digest"],
                "rank": 0, "boundary_rank": 0, "records": 1, "events": 1, "duals": 0,
                "records_digest": next_rd, "events_digest": next_ed, "duals_digest": _digest([]),
                "epoch": next_epoch, "semantic": {"membership_queries": 1},
                "counter_digest": _digest({"membership_queries": 1}),
                "next_row": 28, "row_cursor": 27, "bridge_cursor": 27}
    terminal, _ = _seal(terminal)
    state = {"records": 0, "events": 0, "duals": 0, "epoch": epoch, "semantic": {},
             "_v41_records_digest": rd, "_v41_events_digest": ed, "_v41_duals_digest": _digest([]),
             "_v41_records_chain": epoch, "_v41_events_chain": epoch, "_v41_duals_chain": epoch,
             "_v41_bindings": {"R:27": binding}, "_v41_completed": set()}
    _advance_terminal_v41(state, border, terminal, _ListDigest(), _ListDigest())
    controls["terminal_record_event_digest"] = state["records"] == state["events"] == 1
    changed = _copy_small(terminal); changed["event_digest"] = "f" * 64
    changed["self_digest_sha256"] = _digest({key: value for key, value in changed.items()
                                              if key != "self_digest_sha256"})
    try:
        _validate_terminal(changed, binding)
    except Exception:
        controls["terminal_mutation_rejected"] = True
    else:
        controls["terminal_mutation_rejected"] = False

    origin = {"state_digest": "1" * 64}; ordinary = {"state_digest": "2" * 64,
        "records_digest": "3" * 64, "events_digest": "4" * 64, "duals_digest": "5" * 64,
        "semantic_counters": {"s": 2}, "completed_counters": {"s": 2},
        "terminal_bindings": [binding], "K_parent_bindings": []}
    completion = {"obsolete": False}; head = {"completion_state_digest": _digest(completion),
        "records_digest": "6" * 64, "events_digest": "7" * 64, "duals_digest": "8" * 64}
    reference = {"physical_head": {"sha256": "9" * 64},
        "base_archive": {"sha256": "a" * 64}, "base_head": {"sha256": "b" * 64},
        "sequence": BASE_SEQUENCE, "last_shard_sha256": "c" * 64, "chain": "d" * 64,
        "next_row": 28, "open_query": {"query_id": "R:28"}, "rank": 11,
        "boundary_rank": 10, "cumulative_examined": 12, "cumulative_accepted": 10,
        "record_count": 3, "event_count": 3, "dual_count": 1, "epoch": "e" * 64,
        "counter_digest": "0" * 64, "completed_terminals": [terminal], "obsolete": False}
    reference["no_progress_relation"] = _expected_relation(reference, head, origin, ordinary)
    _validate_exact_relation(reference, head, origin, ordinary)
    controls["resource_zero_local_relation"] = True
    nonzero = _copy_small(reference); nonzero["sequence"] = BASE_SEQUENCE + 1
    nonzero["cumulative_examined"] = 13; nonzero["cumulative_accepted"] = 11
    nonzero["record_count"] = 4; nonzero["event_count"] = 4; nonzero["dual_count"] = 2
    nonzero["no_progress_relation"] = _expected_relation(nonzero, head, origin, ordinary)
    _validate_exact_relation(nonzero, head, origin, ordinary)
    controls["resource_nonzero_local_relation"] = True
    mutation_fields = ("record_count", "event_count", "dual_count", "records_digest",
                       "events_digest", "duals_digest", "epoch", "physical_final_digest",
                       "head_sha256", "archive_sha256", "terminal_bindings", "completed_counters")
    rejected = 0
    for field in mutation_fields:
        forged = _copy_small(reference); relation = forged["no_progress_relation"]
        relation[field] = "mutated" if not isinstance(relation.get(field), int) else int(relation[field]) + 1
        relation["digest"] = _digest({key: value for key, value in relation.items() if key != "digest"})
        try:
            _validate_exact_relation(forged, head, origin, ordinary)
        except Exception:
            rejected += 1
    controls["resource_relation_mutations"] = rejected == len(mutation_fields)
    completion_full = {"next_row": 28, "row_cursor": 27, "bridge_cursor": 27,
        "sequence": BASE_SEQUENCE, "open_query": None, "rank": 0, "boundary_rank": 0,
        "records": 1, "events": 1, "duals": 0, "epoch": next_epoch,
        "semantic": {"membership_queries": 1}, "completed_terminals": [terminal],
        "cumulative_examined": BASE_EXAMINED, "cumulative_accepted": BASE_ACCEPTED,
        "records_digest": next_rd, "events_digest": next_ed, "duals_digest": _digest([]),
        "counter_digest": _digest({"membership_queries": 1}), "obsolete": True}
    eof_head = {"next_row": 28, "row_cursor": 27, "bridge_cursor": 27,
        "sequence": BASE_SEQUENCE, "open_query": None, "rank": 0, "boundary_rank": 0,
        "record_count": 1, "event_count": 1, "dual_count": 0, "epoch": next_epoch,
        "completed_terminals": [terminal], "cumulative_examined": BASE_EXAMINED,
        "cumulative_accepted": BASE_ACCEPTED, "records_digest": next_rd,
        "events_digest": next_ed, "duals_digest": _digest([]),
        "counter_digest": _digest({"membership_queries": 1}), "obsolete": True,
        "completion_state": completion_full, "completion_state_digest": _digest(completion_full)}
    eof_head["eof_binding"] = _eof_binding(eof_head, terminal)
    _completion_state(eof_head, {"semantic": {"membership_queries": 1}})
    controls["genuinely_sealed_eof"] = (eof_head["completion_state"]["obsolete"] is True and
                                           eof_head["eof_binding"] == _eof_binding(eof_head, terminal))
    return controls


def _fixture_recurrence_and_invariant() -> dict[str, bool]:
    controls: dict[str, bool] = {}
    prior_item = {"label": "K:0", "word": [1], "discrepancy": {"p": 1}}
    prior = {"K:0": prior_item}; candidate_word = [2]
    candidate_E = {"x": 1}; q_value = {"x": 1}; coefficients = {"K:0": 2}; scale = 2
    parts = [tuple(candidate_word), _OWNER.word_inv(tuple(prior_item["word"])),
             _OWNER.word_inv(tuple(prior_item["word"]))]
    inner = _OWNER.word_mul(*parts); word = list(_OWNER.word_reduce(_OWNER.word_mul(inner, inner)))
    prior_sum = _add_ledger({}, prior_item["discrepancy"], 2)
    discrepancy = _scale_ledger(_add_ledger(_add_ledger(candidate_E, q_value), prior_sum, -1), scale)
    record = {"schema": "ZERO_CORRELATION/K_RANK_RISE", "query_id": "A:K:0:1",
              "candidate_word": candidate_word, "candidate_discrepancy": candidate_E,
              "Q": q_value, "c": coefficients, "normalization_scale": scale,
              "normalized": {"z": 1}}
    event = {"index": 1, "query_id": record["query_id"], "schema": record["schema"],
             "digest": _digest(record)}
    binding = {"query_id": record["query_id"], "record_digest": _digest(record),
               "event_digest": _digest(event), "record": record, "event": event}
    item = {"label": "K:1", "row": {"z": 1}, "word": word, "discrepancy": discrepancy,
            "pivot": "z", "rank": 2, "raw_coefficients": {"K:1": 1},
            "rho0": ["r"], "rho1": [{"roof": "r", "fox": {}}],
            "rho1_flattened": {"z": 1}, "rho1_actual_flattened": {"z": 1}, "q": [0],
            "ancestry": {"kind": "K_recurrence", "parent_query": record["query_id"],
                         "candidate_word": candidate_word, "Q": q_value, "c": coefficients,
                         "s": scale, "prior_labels": ["K:0"]},
            "candidate_word": candidate_word, "candidate_E": candidate_E, "Q": q_value,
            "c": coefficients, "normalization_scale": scale,
            "word_formula": "red((W_v product_l W_l^(-c_l))^s)",
            "E_formula": "s*(E_v+Q-sum(c_l E_l))", "replay": {"independent": True},
            "strict_rank_rise": True}
    _compare_k_item(_copy_small(item), item, binding, prior, 1)
    controls["nontrivial_E_Q_coefficients"] = bool(candidate_E and q_value and coefficients and discrepancy)
    forged = _copy_small(item); forged["candidate_E"] = {"x": 2}; forged["Q"] = {}
    try:
        _compare_k_item(forged, item, binding, prior, 1)
    except Exception:
        controls["compensating_E_Q_rejected"] = True
    else:
        controls["compensating_E_Q_rejected"] = False
    parent_changed = _copy_small(binding); parent_changed["event"]["query_id"] = "A:K:0:-1"
    parent_changed["event_digest"] = _digest(parent_changed["event"])
    try:
        _validate_independent_k(item, parent_changed, prior, 1)
    except Exception:
        controls["parent_record_event_rejected"] = True
    else:
        controls["parent_record_event_rejected"] = False
    invariant = {"initial": {"count": 1}, "row_stream": {"sha256": "a"},
                 "bridge": {"digest": "b"}, "queue": {"cursor": 1},
                 "actions": [{"letter": 1}], "action_matrices": {"1": {"K:0": {"K:0": 1}}},
                 "inverse_laws": {"1-1": True}, "anchor_diagnostics": {"anchor": "x"},
                 "K_roster": [item]}
    mutation_keys = ("bridge", "actions", "action_matrices", "inverse_laws", "anchor_diagnostics")
    rejected = 0
    for key in mutation_keys:
        changed = _copy_small(invariant); changed[key] = {"mutated": key}
        try:
            _compare_full_invariant(invariant, changed)
        except Exception:
            rejected += 1
    controls["bridge_action_inverse_anchor_rejected"] = rejected == len(mutation_keys)
    return controls


def _fixture() -> dict[str, Any]:
    for key in _CALLS:
        _CALLS[key] = 0
    meter = _FixtureMeter(); reader = _fixture_delta_reader(meter)
    controls = {"row28_ordinary_continuation": reader["origin_next_row"] == 27 and
                reader["final_next_row"] == 28,
                "ordinary_each_buffer_once": bool(reader["read_counts"]) and
                all(value == 1 for value in reader["read_counts"]) and reader["segment_reads"] == 3,
                "origin_final_distinct": reader["distinct"] and reader["retained_full_states"] == 0}
    controls.update(_fixture_terminal_and_relation(meter))
    controls.update(_fixture_recurrence_and_invariant())
    fake_boundary = SimpleNamespace(psi=lambda _value: {})
    one_owner = _IndependentBorderedBasis(fake_boundary, meter)
    registration = one_owner.add_boundary({"x": 2}, "raw:scale-two")
    controls["independent_one_owner_scale_two"] = (
        registration["scale"] == 2 and
        one_owner.insertion_events[-1]["combined_detail"]["scale"] == 1 and
        len(one_owner.bspace.rows) == 1 and not hasattr(one_owner, "boundary_rows_copy"))
    return {"status": "PASS" if all(controls.values()) else "FAIL", "controls": controls,
            "call_counters": dict(_CALLS),
            "reached_call_paths": {
                "ordinary": "_single_ordinary_reader->_checker_delta_base_state->_checker_delta_apply",
                "terminal": "_advance_terminal_v41->_validate_terminal->_BorderReplay",
                "RESOURCE_relation": "_validate_exact_relation->_expected_relation",
                "recurrence": "_compare_k_item->_validate_independent_k",
                "closure_comparison": "_compare_full_invariant",
                "one_B_owner": "_IndependentBorderedBasis.add_boundary->_rebuild_z"},
            "owner_counts": {"ordinary_full_states_retained": 0, "packed_B_owners_peak_RESOURCE": 1,
                             "packed_B_owners_peak_positive": 1, "B_metadata_owners": 1,
                             "combined_dense_maps": 0},
            "production_archive_opened": False, "positive_authority_opened": False}


def _install() -> None:
    _OWNER.__file__ = str(Path(__file__).resolve())
    _OWNER.validate_terminal_checkpoint = _validate_terminal_v41
    _OWNER.validate_terminal_payload = _validate_terminal_payload_v41
    _OWNER.positive_result = _positive_result_v41
    _OWNER.compare_kernel = _compare_kernel_v41
    _OWNER.read_output = _read_output_v41
    _OWNER.parser = _parser_v41


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--source-patch-info" in argv:
        raw = Path(__file__).read_bytes()
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "owner_v36": {"path": OWNER_V36[0], "bytes": OWNER_V36[1],
                                        "sha256": OWNER_V36[2]},
                          "owner_generated": {"bytes": OWNER_GENERATED[0], "sha256": OWNER_GENERATED[1]},
                          "generated": {"bytes": len(raw), "sha256": _sha(raw)},
                          "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                                   "sha256": BASE_ZIP_SHA256}},
                         sort_keys=True, separators=(",", ":")))
        return 0
    if "--fixture" in argv or "--self-test" in argv:
        print(json.dumps(_fixture(), sort_keys=True, separators=(",", ":")))
        return 0
    _install()
    return _OWNER.main(argv)


_install()


def __getattr__(name: str) -> Any:
    return getattr(_OWNER, name)


if __name__ == "__main__":
    raise SystemExit(main())
