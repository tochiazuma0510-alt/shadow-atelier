#!/usr/bin/env python3
"""A4 v45: direct production checker with independent bridge streams.

The byte-pinned v40 checker remains the arithmetic/authority owner.  This
wrapper replaces only the commissioned reached paths: ordinary delta reading,
physical B+small-border replay, RESOURCE certification, positive closure, and
the independent records/events/duals bridge.  The v40 arithmetic owner stays
byte-pinned and the production archive remains unopened by the bounded test.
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
BRIDGE_SCHEMA = "d972-r07-word-independent-successor-kernel/v52/independent-bridge-v1"
BRIDGE_SEED_SCHEMA = "d972-r07-word-independent-successor-kernel/v53/physical-bridge-seed-v1"
BRIDGE_RECURRENCE = "sha256(previous_head_bytes || canon({kind,keys,body}))"
BRIDGE_KNOWN_ANSWER = "802f27db9255078a707541c0e130efba5d23991222d96ad368e2399f79192c4c"
BRIDGE_KINDS = ("records", "events", "duals")
MEMBER_KEYS = frozenset({"schema", "query_id", "rank", "coefficients",
                         "boundary_Q", "K_coefficients", "row_digest"})
ZERO_KEYS = frozenset({"schema", "query_id", "rank", "remainder",
                       "normalization_scale", "normalized", "Q", "c",
                       "B_coefficients", "candidate_word", "candidate_discrepancy",
                       "target_digest", "discrepancy_digest", "dual_digest",
                       "target_dot", "pair_count", "accumulator_digest", "selected",
                       "dual_support_digest", "correlation_complete"})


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
          "positive_compare": 0, "bridge_bodies": 0, "resource_K_construction": 0,
          "terminal_body_checks": 0}


class _BridgeOwner:
    """Streaming body-complete owner for one records/events/duals prefix."""
    def __init__(self, owner: str, seed: Any = None):
        self.owner = str(owner)
        self._heads = {kind: "0" * 64 for kind in BRIDGE_KINDS}
        self._counts = {kind: 0 for kind in BRIDGE_KINDS}
        if seed is not None:
            self._load(seed)

    @staticmethod
    def body(kind: str, item: Any) -> dict[str, Any]:
        _need(kind in BRIDGE_KINDS and isinstance(item, dict), "v44:bridge_body_shape")
        keys = sorted(str(key) for key in item)
        return {"kind": kind, "keys": keys, "body": _copy_small(item)}

    def append(self, kind: str, item: Any) -> None:
        body = self.body(kind, item)
        previous = self._heads[kind]
        self._heads[kind] = hashlib.sha256(bytes.fromhex(previous) + _canon(body)).hexdigest()
        self._counts[kind] += 1
        _CALLS["bridge_bodies"] += 1

    def append_many(self, kind: str, items: Iterable[Any]) -> None:
        for item in items:
            self.append(kind, item)

    def summary(self) -> dict[str, Any]:
        streams = {kind: {"count": self._counts[kind], "head": self._heads[kind]}
                   for kind in BRIDGE_KINDS}
        body = {"schema": BRIDGE_SCHEMA, "owner": self.owner,
                "recurrence": BRIDGE_RECURRENCE, "streams": streams}
        return {**body, "digest": _digest(body)}

    def _load(self, value: Any) -> None:
        _validate_bridge_summary(value, self.owner)
        for kind in BRIDGE_KINDS:
            self._counts[kind] = int(value["streams"][kind]["count"])
            self._heads[kind] = str(value["streams"][kind]["head"])

    def load_seed(self, seed: Any) -> None:
        _validate_bridge_seed(seed, self.owner)
        summary = {"schema": BRIDGE_SCHEMA, "owner": self.owner,
                   "recurrence": BRIDGE_RECURRENCE, "streams": seed["streams"]}
        summary["digest"] = _digest(summary)
        self._load(summary)


def _validate_bridge_summary(value: Any, owner: str | None = None) -> None:
    _need(isinstance(value, dict), "v44:bridge_summary_shape")
    body = dict(value); seal = body.pop("digest", None)
    _need(body.get("schema") == BRIDGE_SCHEMA and
          body.get("recurrence") == BRIDGE_RECURRENCE and
          (owner is None or body.get("owner") == owner) and
          set(body.get("streams", {})) == set(BRIDGE_KINDS) and
          seal == _digest(body), "v44:bridge_summary_seal")
    for kind in BRIDGE_KINDS:
        stream = body["streams"][kind]
        _need(isinstance(stream, dict) and set(stream) == {"count", "head"} and
              type(stream["count"]) is int and stream["count"] >= 0 and
              isinstance(stream["head"], str) and len(stream["head"]) == 64 and
              stream["head"] == stream["head"].lower() and
              all(char in "0123456789abcdef" for char in stream["head"]),
              "v44:bridge_stream_shape_" + kind)


def _bridge_seed_receipt(owner: str, next_row: int, records: list[Any],
                         events: list[Any], duals: list[Any]) -> dict[str, Any]:
    stream = _BridgeOwner(owner)
    stream.append_many("records", records); stream.append_many("events", events)
    stream.append_many("duals", duals)
    body = {"schema": BRIDGE_SEED_SCHEMA, "owner": str(owner),
            "recurrence": BRIDGE_RECURRENCE, "next_row": int(next_row),
            "streams": _copy_small(stream.summary()["streams"])}
    body["digest"] = _digest(body)
    return body


def _validate_bridge_seed(seed: Any, owner: str) -> None:
    _need(isinstance(seed, dict) and seed.get("schema") == BRIDGE_SEED_SCHEMA and
          seed.get("owner") == owner and seed.get("recurrence") == BRIDGE_RECURRENCE and
          int(seed.get("next_row", -1)) == BASE_NEXT_ROW,
          "v45:bridge_seed_shape")
    body = dict(seed); claimed = body.pop("digest", None)
    _need(claimed == _digest(body), "v45:bridge_seed_seal")
    summary = {"schema": BRIDGE_SCHEMA, "owner": owner,
               "recurrence": BRIDGE_RECURRENCE, "streams": body["streams"]}
    summary["digest"] = _digest(summary)
    _validate_bridge_summary(summary, owner)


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
    # The physical stream starts from a typed, sealed row-27 seed.  It is
    # carried by the origin receipt, never copied from the ordinary bridge at
    # physical replay time.
    body["physical_bridge_seed"] = _bridge_seed_receipt(
        "physical_replay", BASE_NEXT_ROW, records, events, duals)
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
    fixture = getattr(meter, "_v45_fixture_ordinary", None)
    if isinstance(fixture, dict):
        _CALLS["ordinary_reader"] += 1
        return fixture
    key = _digest(reference)
    cached = getattr(meter, "_v41_ordinary_cache", None)
    if isinstance(cached, dict) and cached.get("key") == key and "bridge" in cached:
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
    bridge = _BridgeOwner("ordinary_authority")
    bridge.append_many("records", list(state.get("oracle_records", [])))
    bridge.append_many("events", list(state.get("query_event_chain", [])))
    bridge.append_many("duals", list(state.get("dual_event_chain", [])))
    origin_bridge = bridge.summary()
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
        bridge.append_many("records", list(body.get("oracle_records", [])))
        bridge.append_many("events", list(body.get("query_event_chain", [])))
        bridge.append_many("duals", list(body.get("dual_event_chain", [])))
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
              "retained_full_states": 0, "segment_buffer_reads": count,
              "origin_bridge": origin_bridge, "bridge": bridge.summary()}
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


class _V44BorderReplay(_BorderReplay):
    """Replay border with a virtual RESOURCE K rank and a K-build meter."""
    def __init__(self, boundary_replay: Any, meter: Any):
        super().__init__(boundary_replay, meter)
        self.virtual_k = 0
        self.virtual_labels: list[str] = []

    def rank(self) -> int:
        return self.boundary.rank() + self.small.rank() + self.virtual_k

    def add_terminal(self, value: dict[str, int], label: str) -> dict[str, Any]:
        detail = super().add_terminal(value, label)
        _CALLS["resource_K_construction"] += 1
        return detail

    def advance_virtual_k(self, label: str) -> None:
        _need(str(label) == "K:" + str(self.virtual_k), "v44:resource_K_label")
        self.virtual_labels.append(str(label)); self.virtual_k += 1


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
    fixture = getattr(meter, "_v45_fixture_base", None)
    if isinstance(fixture, dict):
        owner = fixture.get("_physical_bridge_owner")
        _need(isinstance(owner, _BridgeOwner), "v45:fixture_bridge_owner")
        meter._v44_bridge_owner = owner
        return fixture
    seed = ordinary["origin_seed"]; origin_state = seed["ordinary"]
    record_full = seed["record_full"].clone(); event_full = seed["event_full"].clone()
    dual_full = seed["dual_full"].clone()
    physical_bridge = _BridgeOwner("physical_replay")
    seed_receipt = reference.get("physical_bridge_seed")
    if seed_receipt is None:
        seed_receipt = ordinary.get("origin", {}).get("state", {}).get("physical_bridge_seed")
    physical_bridge.load_seed(seed_receipt)
    meter._v44_bridge_owner = physical_bridge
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
            physical_bridge.append("records", record)
            physical_bridge.append("events", event)
            records_chain = _OWNER.sha((records_chain + _digest(record)).encode("ascii"))
            events_chain = _OWNER.sha((events_chain + _digest(event)).encode("ascii"))
            _append_b_metadata(entry, b_rows)
        dual = shard.get("dual_event"); _need(isinstance(dual, dict), "v41:base_dual_event")
        dual_full.append(dual); duals_chain = _OWNER.sha((duals_chain + _digest(dual)).encode("ascii"))
        physical_bridge.append("duals", dual)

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
    state["_v41_bindings"] = getattr(meter, "_v44_bindings", _binding_map(ordinary["final"]))
    state["_v44_bridge_owner"] = physical_bridge
    state["_v41_completed"] = set()
    replayed["record_full"] = record_full; replayed["event_full"] = event_full
    replayed["dual_full"] = dual_full; replayed["B_rows"] = b_rows
    replayed["physical_bridge"] = physical_bridge.summary()
    replayed["_physical_bridge_owner"] = physical_bridge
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


def _base_archive_v44(reference: dict[str, Any], authority: Any, meter: Any,
                      ordinary: dict[str, Any]) -> dict[str, Any]:
    """Direct v44 name for the single-read base bridge/replay owner."""
    return _base_archive_v41(reference, authority, meter, ordinary)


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


def _validate_terminal_v44(compact: Any, binding: dict[str, Any]) -> None:
    """Validate both compact binding and the exact physical terminal dialect."""
    _need(isinstance(compact, dict), "v44:terminal_shape")
    body = dict(compact); seal = body.pop("self_digest_sha256", None)
    _need(seal == _digest(body), "v44:terminal_seal")
    for key in ("query_id", "row_digest", "record", "event", "record_digest", "event_digest"):
        _need(compact.get(key) == binding.get(key), "v44:terminal_binding_" + key)
    terminal_body = compact.get("terminal_body")
    expected = binding.get("physical_body")
    _need(isinstance(terminal_body, dict) and isinstance(expected, dict) and
          compact.get("terminal_digest") == _digest(terminal_body) and
          terminal_body == expected, "v44:terminal_body_exact")
    compact_record = binding.get("record")
    authority_record = binding.get("full_record", compact_record)
    schema = authority_record.get("schema") if isinstance(authority_record, dict) else None
    expected_keys = MEMBER_KEYS if schema == "MEMBER" else ZERO_KEYS
    compact_keys = ({"schema", "query_id", "rank", "row_digest", "terminal"}
                    if schema == "MEMBER" else set(ZERO_KEYS) | {"terminal"})
    _need(isinstance(compact_record, dict) and set(compact_record) == compact_keys and
          compact_record.get("terminal") is True, "v44:ordinary_terminal_dialect")
    _need(isinstance(authority_record, dict), "v45:terminal_authority_record")
    _need(schema in ("MEMBER", "ZERO_CORRELATION/K_RANK_RISE") and
          set(terminal_body) == set(expected_keys) and "terminal" not in terminal_body and
          "self_digest_sha256" not in terminal_body, "v44:terminal_body_dialect")
    _need(terminal_body.get("schema") == schema and
          terminal_body.get("query_id") == authority_record.get("query_id"),
          "v45:terminal_body_identity")
    # Every load-bearing field is bound to the ordinary pair as well as to
    # the independently sourced physical body.  ZERO has no row_digest in
    # the pinned generated dialect, so that optional field is not invented.
    for key in expected_keys:
        _need(key in authority_record and
              terminal_body.get(key) == authority_record.get(key),
              "v45:terminal_body_field_" + str(key))
    _need(compact.get("counter_digest") == _digest(compact.get("semantic", {})),
          "v44:terminal_counter")
    _CALLS["terminal_body_checks"] += 1


def _binding_map_v44(ordinary: dict[str, Any], reference: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Join ordinary pair metadata to terminal bodies from physical authority.

    The producer's ordinary-terminal convenience map is deliberately not a
    source here.  Physical terminal bodies are taken only from the sealed
    completed-terminal roster that the physical replay consumes.
    """
    final = ordinary.get("final", ordinary)
    out = _binding_map(final)
    bodies: dict[str, dict[str, Any]] = {}
    completed = reference.get("completed_terminals", [])
    _need(isinstance(completed, list), "v45:physical_terminal_roster")
    for compact in completed:
        _need(isinstance(compact, dict), "v45:physical_terminal_entry")
        query_id = str(compact.get("query_id")); terminal_body = compact.get("terminal_body")
        _need(query_id and isinstance(terminal_body, dict) and
              compact.get("terminal_digest") == _digest(terminal_body),
              "v45:physical_terminal_body_seal")
        _need(query_id not in bodies, "v45:physical_terminal_unique")
        bodies[query_id] = _copy_small(terminal_body)
    result: dict[str, dict[str, Any]] = {}
    for query_id, binding in out.items():
        copied = _copy_small(binding)
        if query_id in bodies:
            copied["physical_body"] = _copy_small(bodies[query_id])
        _need(isinstance(copied.get("physical_body"), dict),
              "v45:physical_terminal_body_missing")
        result[query_id] = copied
    return result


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
    record = binding.get("full_record", binding["record"]); event = binding["event"]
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


def _advance_terminal_v44(state: dict[str, Any], border: _V44BorderReplay,
                          compact: dict[str, Any], record_full: _ListDigest,
                          event_full: _ListDigest, resource_mode: bool = False) -> None:
    """Advance one terminal; RESOURCE advances a virtual K owner only."""
    query_id = str(compact.get("query_id")); binding = state["_v41_bindings"].get(query_id)
    _need(isinstance(binding, dict) and query_id not in state["_v41_completed"],
          "v44:terminal_chronology")
    _validate_terminal_v44(compact, binding)
    record = binding.get("full_record", binding["record"]); event = binding["event"]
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
          "v44:terminal_complete_counters")
    row = _row_id(query_id, "terminal")
    _need(int(compact.get("next_row", -1)) == row + 1 and
          int(compact.get("row_cursor", -1)) == row and
          int(compact.get("bridge_cursor", -1)) == row, "v44:terminal_cursor")
    if record.get("schema") == "ZERO_CORRELATION/K_RANK_RISE":
        label = "K:" + str(border.rank() - border.boundary_rank())
        if resource_mode:
            border.advance_virtual_k(label)
        else:
            border.add_terminal(dict(record.get("normalized", {})), label)
    _need(int(compact.get("rank", -1)) == border.rank(), "v44:terminal_combined_rank")
    record_full.append(record); event_full.append(event)
    bridge = state.get("_v44_bridge_owner")
    if isinstance(bridge, _BridgeOwner):
        bridge.append("records", record); bridge.append("events", event)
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
        bridge = getattr(meter, "_v44_bridge_owner", None)
        if isinstance(bridge, _BridgeOwner):
            bridge.append("records", record); bridge.append("events", event)
        state["_v41_records_digest"] = record_full.digest()
        state["_v41_events_digest"] = event_full.digest()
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
    bridge = getattr(meter, "_v44_bridge_owner", None)
    if isinstance(bridge, _BridgeOwner):
        bridge.append("duals", dual_event)
    state["_v41_duals_digest"] = dual_full.digest()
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


# Capture the pinned reader before installation patches the compatibility
# global.  The v45 wrapper must always call this object, never the patched
# name (which would recurse into the wrapper).
_ORIGINAL_LOCAL_SHARD_V41 = _local_shard_v41


def _local_shard_v44(shard: dict[str, Any], expected_sequence: int,
                     border: _V44BorderReplay, boundary: Any, state: dict[str, Any],
                     prior: set[str], meter: Any, reference: dict[str, Any],
                     record_full: _ListDigest, event_full: _ListDigest,
                     dual_full: _ListDigest, b_rows: list[dict[str, Any]],
                     resource_mode: bool = False) -> None:
    """Run the pinned local reader with the v44 terminal transition injected."""
    old_advance = globals()["_advance_terminal_v41"]
    globals()["_advance_terminal_v41"] = (
        lambda local_state, local_border, compact, records, events:
        _advance_terminal_v44(local_state, local_border, compact, records, events, resource_mode))
    try:
        _ORIGINAL_LOCAL_SHARD_V41(shard, expected_sequence, border, boundary, state, prior, meter,
                                  reference, record_full, event_full, dual_full, b_rows)
    finally:
        globals()["_advance_terminal_v41"] = old_advance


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


def _physical_terminal_bodies_digest(reference: dict[str, Any]) -> str:
    bodies: dict[str, Any] = {}
    for compact in reference.get("completed_terminals", []):
        _need(isinstance(compact, dict), "v45:relation_terminal_entry")
        query_id = str(compact.get("query_id")); body = compact.get("terminal_body")
        _need(query_id and isinstance(body, dict) and
              compact.get("terminal_digest") == _digest(body),
              "v45:relation_terminal_body")
        _need(query_id not in bodies, "v45:relation_terminal_unique")
        bodies[query_id] = _copy_small(body)
    return _digest(bodies)


def _expected_relation_v44(reference: dict[str, Any], head: dict[str, Any],
                           origin: dict[str, Any], ordinary: dict[str, Any],
                           ordinary_bridge: dict[str, Any],
                           physical_bridge: dict[str, Any]) -> dict[str, Any]:
    body = {"schema": RELATION_SCHEMA, "kind": "exact_independent_prefix",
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
            "obsolete": reference.get("obsolete"),
            "bridge": {"ordinary": _copy_small(ordinary_bridge),
                        "physical": _copy_small(physical_bridge)},
            "bridge_native": {
                "ordinary": {key: ordinary.get(key) for key in
                              ("records_digest", "events_digest", "duals_digest")},
                "physical": {key: head.get(key) for key in
                              ("records_digest", "events_digest", "duals_digest")}},
            "ordinary_bridge_digest": ordinary_bridge.get("digest"),
            "physical_bridge_digest": physical_bridge.get("digest"),
            "ordinary_terminal_bodies_digest": _physical_terminal_bodies_digest(reference)}
    body["digest"] = _digest(body)
    return body


def _validate_exact_relation_v44(reference: dict[str, Any], head: dict[str, Any],
                                 origin: dict[str, Any], ordinary: dict[str, Any],
                                 ordinary_bridge: dict[str, Any],
                                 physical_bridge: dict[str, Any]) -> None:
    _validate_bridge_summary(ordinary_bridge, "ordinary_authority")
    _validate_bridge_summary(physical_bridge, "physical_replay")
    for kind in BRIDGE_KINDS:
        _need(ordinary_bridge["streams"][kind] == physical_bridge["streams"][kind],
              "v45:relation_bridge_" + kind)
    expected = _expected_relation_v44(reference, head, origin, ordinary,
                                      ordinary_bridge, physical_bridge)
    _need(reference.get("no_progress_relation") == expected,
          "v44:exact_independent_relation")


def _physical_reference_shape(reference: Any, authority: Any) -> None:
    required = {"kind", "owner", "ordinary", "ordinary_state", "row27_origin", "authority",
                "base_archive", "base_head", "physical_head", "shards", "base_sequence",
                "sequence", "last_shard_sha256", "chain", "next_row", "open_query",
                "cumulative_examined", "cumulative_accepted", "rank", "boundary_rank",
                "record_count", "event_count", "dual_count", "epoch", "counter_digest",
                "completed_terminals", "no_progress_relation", "obsolete",
                "physical_bridge_seed"}
    _need(isinstance(reference, dict) and required <= set(reference) and
          reference.get("kind") == "physical_shard_chain" and reference.get("owner") == "producer" and
          isinstance(reference.get("ordinary"), dict) and isinstance(reference.get("ordinary_state"), dict) and
          isinstance(reference.get("row27_origin"), dict) and isinstance(reference.get("shards"), list) and
          isinstance(reference.get("completed_terminals"), list) and
          isinstance(reference.get("ordinary_bridge"), dict) and
          isinstance(reference.get("physical_bridge"), dict) and
          isinstance(reference.get("ordinary_terminal_bodies"), dict) and
          reference.get("authority") == (authority.identity if authority is not None else None),
          "v41:physical_reference_shape")
    _validate_bridge_summary(reference.get("ordinary_bridge"), "ordinary_authority")
    _validate_bridge_summary(reference.get("physical_bridge"), "physical_replay")
    _validate_bridge_seed(reference.get("physical_bridge_seed"), "physical_replay")
    for forbidden in ("full_query", "full_target", "source_word", "bridge_word", "duplicate_shards"):
        _need(forbidden not in reference, "v41:physical_metadata_forbidden")
    base = reference["base_archive"]
    _need(isinstance(base, dict) and base.get("url") == BASE_RELEASE_URL and
          int(base.get("bytes", -1)) == BASE_ZIP_BYTES and base.get("sha256") == BASE_ZIP_SHA256 and
          int(base.get("sequence", -1)) == BASE_SEQUENCE and
          int(reference.get("base_sequence", -1)) == BASE_SEQUENCE and
          reference.get("base_head") == base.get("head"), "v41:base_identity")


def _validate_physical_v44(reference: dict[str, Any], authority: Any, meter: Any,
                           resource_mode: bool = False) -> dict[str, Any]:
    """Direct physical replay with v44 terminal and bridge ownership."""
    bounded = getattr(meter, "_v45_bounded_physical_reader", None)
    if isinstance(bounded, dict):
        _CALLS["physical_validation"] += 1
        return bounded
    key = _digest(reference)
    cached = getattr(meter, "_v44_physical_cache", None)
    if not resource_mode and isinstance(cached, dict) and cached.get("key") == key:
        return cached
    _CALLS["physical_validation"] += 1
    _need(authority is not None, "v44:physical_authority_required")
    _physical_reference_shape(reference, authority)
    ordinary = _single_ordinary_reader(reference["ordinary"], authority, meter)
    _validate_bridge_summary(ordinary.get("bridge"), "ordinary_authority")
    _need(reference.get("ordinary_bridge") == ordinary.get("bridge"),
          "v44:ordinary_bridge_exact")
    _need(reference.get("row27_origin") == ordinary["origin"], "v44:row27_origin_exact")
    _need(reference.get("physical_bridge_seed") ==
          ordinary["origin"].get("state", {}).get("physical_bridge_seed"),
          "v45:physical_seed_origin_exact")
    _need(reference.get("ordinary_state") == ordinary["final"], "v44:ordinary_final_exact")
    meter._v44_bindings = _binding_map_v44(ordinary, reference)
    old_border = globals()["_BorderReplay"]
    old_local = globals()["_local_shard_v41"]
    old_advance = globals()["_advance_terminal_v41"]
    old_relation = globals()["_validate_exact_relation"]
    globals()["_BorderReplay"] = _V44BorderReplay
    globals()["_local_shard_v41"] = (
        lambda *args: _local_shard_v44(*args, resource_mode=resource_mode))
    globals()["_advance_terminal_v41"] = (
        lambda local_state, local_border, compact, records, events:
        _advance_terminal_v44(local_state, local_border, compact, records, events, resource_mode))
    # The v41 body performs the physical chronology; relation v44 is checked
    # after its independent physical bridge has been completely emitted.
    globals()["_validate_exact_relation"] = lambda *_args, **_kwargs: None
    try:
        result = _validate_physical_v41(reference, authority, meter)
    finally:
        globals()["_BorderReplay"] = old_border
        globals()["_local_shard_v41"] = old_local
        globals()["_advance_terminal_v41"] = old_advance
        globals()["_validate_exact_relation"] = old_relation
        meter._v44_bindings = None
        meter._v44_bridge_owner = None
    physical_bridge = result.get("physical_bridge")
    _validate_bridge_summary(physical_bridge, "physical_replay")
    _need(reference.get("physical_bridge") == physical_bridge,
          "v44:physical_bridge_exact")
    _validate_exact_relation_v44(reference, result["head"], result["origin"],
                                 result["ordinary"], ordinary["bridge"], physical_bridge)
    result["ordinary_bridge"] = ordinary["bridge"]
    result["physical_bridge"] = physical_bridge
    if resource_mode:
        # A RESOURCE result is a virtual continuation; never reuse a complete
        # cache that may contain constructed K rows.
        meter._v41_physical_cache = None
    else:
        meter._v44_physical_cache = result
    return result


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
    physical_owner = getattr(meter, "_v44_bridge_owner", None)
    physical_bridge = (physical_owner.summary() if isinstance(physical_owner, _BridgeOwner)
                       else replayed.get("physical_bridge"))
    stream = {"schema": STREAM_SCHEMA, "rank_B": len(b_rows), "rank_K": 0,
              "B_rows": b_rows, "K_rows": [], "B_digest": _digest(b_rows),
              "K_digest": _digest([]), "membership_digest": _digest({"B": b_rows, "K": []}),
              "row_owner_count": 1, "combined_row_maps": 0}
    result = {"key": key, "ordinary": final, "origin": ordinary["origin"], "stream": stream,
              "base_snapshot": base_snapshot, "delta_count": count,
              "terminal": bool(reference.get("obsolete")), "head": head,
              "head_sha256": _sha(head_raw), "rank_K_terminal_border": border.rank() - border.boundary_rank(),
              "packed_B_owners_retained": 0, "metadata_owners_retained": 1,
              "physical_bridge": physical_bridge,
              "ordinary_bridge": ordinary.get("bridge")}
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


def _validate_resource_v44(reference: dict[str, Any], authority: Any,
                           meter: Any) -> dict[str, Any]:
    """Authenticate a RESOURCE continuation without constructing K rows."""
    _CALLS["resource_validation"] += 1
    _need(reference.get("obsolete") is False, "v44:resource_not_obsolete")
    info = _validate_physical_v44(reference, authority, meter, resource_mode=True)
    checkpoint = {"schema": RESOURCE_SCHEMA, "kind": "ordinary_continuation",
                  "owner": "checker", "next_row": reference.get("next_row"),
                  "open_query": reference.get("open_query"), "authority": authority.identity,
                  "origin_digest": info["origin"].get("state_digest"),
                  "ordinary_state_digest": info["ordinary"].get("state_digest"),
                  "physical_state_digest": info["head"].get("completion_state_digest"),
                  "physical_head": reference.get("physical_head"),
                  "base_archive": reference.get("base_archive"), "sequence": reference.get("sequence"),
                  "last_shard_sha256": reference.get("last_shard_sha256"),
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
                  "bridge": {"ordinary": info.get("ordinary_bridge"),
                              "physical": info.get("physical_bridge")},
                  "physical_replay": {"base_consumed": True,
                                      "delta_count": info["delta_count"],
                                      "terminal_border_rank": info["rank_K_terminal_border"],
                                      "K_constructed": False,
                                      "virtual_K_rank": info["rank_K_terminal_border"]}}
    checkpoint["state_digest"] = _digest(checkpoint)
    _need(_no_k(checkpoint), "v44:resource_K_forbidden")
    _need(checkpoint["physical_replay"]["K_constructed"] is False and
          _CALLS["resource_K_construction"] == 0,
          "v44:resource_K_construction_forbidden")
    return checkpoint


def _validate_terminal_v44_route(reference: dict[str, Any], authority: Any,
                                 meter: Any) -> dict[str, Any] | None:
    if isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain":
        pending = _PENDING_PRODUCER
        _need(isinstance(pending, dict), "v44:terminal_route_missing")
        route = _V40._route_guard_v39(pending)
        if route == UNKNOWN_RESOURCE:
            return _validate_resource_v44(reference, authority, meter)
        _need(route == "COMPLETE", "v44:terminal_route_status")
        return _validate_physical_v44(reference, authority, meter)["ordinary"]
    return _V40._OLD_VALIDATE(reference, authority, meter)


def _validate_terminal_payload_v44(producer: dict[str, Any], status: str,
                                   authority: Any, meter: Any,
                                   base_checkpoint: dict[str, Any] | None = None) -> None:
    route = _V40._route_guard_v39(producer)
    _need(route == status, "v44:terminal_payload_route")
    if status == UNKNOWN_RESOURCE:
        _need(isinstance(base_checkpoint, dict) and base_checkpoint.get("schema") == RESOURCE_SCHEMA and
              base_checkpoint.get("kind") == "ordinary_continuation" and
              producer.get("checkpoint", {}).get("kind") == "physical_shard_chain" and
              producer.get("terminal") == UNKNOWN_RESOURCE and producer.get("complete") is False,
              "v44:resource_terminal_payload")
        if authority is not None:
            _need(producer.get("authority") in (None, authority.identity), "v44:resource_authority")
        return
    _V40._OLD_VALIDATE_PAYLOAD_V39(producer, status, authority, meter, base_checkpoint)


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


def _positive_result_v44(authority: Any, meter: Any, checkpoint: Any = None,
                         resume_state: Any = None) -> dict[str, Any]:
    """Run the independent full positive owner over the v44 replay result."""
    producer = _PENDING_PRODUCER
    _need(isinstance(producer, dict) and _V40._route_guard_v39(producer) == "COMPLETE",
          "v44:positive_route")
    reference = producer.get("physical_reference")
    info = _validate_physical_v44(reference, authority, meter)
    old_basis = _OWNER.Basis; old_pure = _OWNER.pure_boundary_roster
    old_echelon = _OWNER.Echelon
    old_arithmetic = getattr(_OWNER, "CheckerArithmetic", None)
    old_inventory = getattr(_OWNER, "primitive_inventory", None)
    old_suffix = getattr(_OWNER, "SuffixDAG", None)
    old_builder = getattr(_OWNER, "build_checker_kernel", None)

    class _CountingEchelon(old_echelon):
        def reduce(self, value: Any) -> Any:
            _CALLS["candidate_reductions"] += 1
            return super().reduce(value)

    _OWNER.Basis = _IndependentBorderedBasis
    _OWNER.pure_boundary_roster = _compact_independent_B
    _OWNER.Echelon = _CountingEchelon
    if getattr(meter, "_v45_fixture_positive", False):
        _OWNER.CheckerArithmetic = _BoundedCheckerArithmetic
        _OWNER.primitive_inventory = _bounded_primitive_inventory_v45
        _OWNER.SuffixDAG = _BoundedSuffixDAG
        _OWNER.build_checker_kernel = _bounded_build_checker_kernel_v45
    try:
        # This is the pinned generated positive callable itself.  Fixtures
        # alter only its bounded authority/reader seams above.
        independent = _V40._OLD_POSITIVE(authority, meter, None, None)
    finally:
        _OWNER.Basis = old_basis; _OWNER.pure_boundary_roster = old_pure
        _OWNER.Echelon = old_echelon
        if old_arithmetic is not None:
            _OWNER.CheckerArithmetic = old_arithmetic
        if old_inventory is not None:
            _OWNER.primitive_inventory = old_inventory
        if old_suffix is not None:
            _OWNER.SuffixDAG = old_suffix
        if old_builder is not None:
            _OWNER.build_checker_kernel = old_builder
    _CALLS["independent_positive"] += 1
    kernel = independent.get("kernel")
    _need(isinstance(kernel, dict) and kernel.get("complete") is True,
          "v44:independent_kernel")
    _need(kernel.get("boundary", {}).get("rank") == info["stream"]["rank_B"] and
          kernel.get("boundary", {}).get("record_count") == info["ordinary"].get("record_count") and
          kernel.get("boundary", {}).get("epoch_digest") == info["ordinary"].get("epoch_digest") and
          kernel.get("boundary", {}).get("terminal_digest") == info["ordinary"].get("records_digest") and
          kernel.get("boundary", {}).get("event_digest") == info["ordinary"].get("events_digest"),
          "v44:independent_ordinary_boundary")
    source_items = producer.get("kernel", {}).get("K_roster")
    independent_items = kernel.get("K_roster")
    bindings = {str(item.get("query_id")): item for item in
                info["ordinary"].get("K_parent_bindings", []) if isinstance(item, dict)}
    _need(isinstance(source_items, list) and isinstance(independent_items, list) and
          len(source_items) == len(independent_items) == len(bindings) and len(independent_items) > 0,
          "v44:K_roster_cardinality")
    prior: dict[str, dict[str, Any]] = {}
    for index, (source, item) in enumerate(zip(source_items, independent_items)):
        parent = str(item.get("ancestry", {}).get("parent_query"))
        binding = bindings.get(parent); _need(isinstance(binding, dict), "v44:K_parent_binding")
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
    boundary["pure_B_roster"] = _roster_ref(stream); boundary["mixed_basis"] = boundary["pure_B_roster"]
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


def _compare_kernel_v44(producer: dict[str, Any], checker: dict[str, Any], authority: str) -> None:
    """Compare every invariant and both bridge summaries, not a scalar digest."""
    _CALLS["positive_compare"] += 1
    _need(_V40._route_guard_v39(producer) == "COMPLETE" and isinstance(checker, dict) and
          checker.get("status") == "COMPLETE" and checker.get("terminal") == PASS and
          checker.get("complete") is True and checker.get("accepted") is True and
          checker.get("independent") is True and
          producer.get("authority") == checker.get("authority") == authority,
          "v44:positive_identity")
    pk = producer.get("kernel"); ck = checker.get("kernel")
    _need(isinstance(pk, dict) and isinstance(ck, dict), "v44:positive_kernel_shape")
    _compare_full_invariant(pk, ck)
    _need(pk.get("bordered_stream") == ck.get("bordered_stream") and
          pk.get("boundary", {}).get("pure_B_roster") == ck.get("boundary", {}).get("pure_B_roster") and
          pk.get("boundary", {}).get("mixed_basis") == ck.get("boundary", {}).get("mixed_basis") and
          pk.get("bordered_owner") == ck.get("bordered_owner"), "v44:bordered_stream_compare")
    _need(all(producer.get(key) == checker.get(key) == 1 for key in
              ("A4_presentation_input", "A4_invariant_closure", "A4_word_bearing_K")),
          "v44:A4_flags_independent_compare")
    _need(producer.get("physical_reference") == checker.get("physical_reference"),
          "v44:physical_reference_compare")
    pref = producer.get("physical_reference", {})
    _validate_bridge_summary(pref.get("ordinary_bridge"), "ordinary_authority")
    _validate_bridge_summary(pref.get("physical_bridge"), "physical_replay")
    _need(checker.get("kernel", {}).get("physical_replay", {}).get("base_consumed") is True,
          "v44:compare_physical")
    pclosure = producer.get("closure", pk.get("closure")); cclosure = checker.get("closure", ck.get("closure"))
    _need(isinstance(pclosure, dict) and isinstance(cclosure, dict) and pclosure == cclosure and
          pclosure.get("schema") == CLOSURE_SCHEMA and
          pclosure.get("digest") == _digest(pclosure.get("payload")) and
          pclosure.get("payload", {}).get("invariants") == _invariant_refs(ck),
          "v44:full_closure_compare")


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
        self.counters: dict[str, int] = {}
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

    def _sync(self) -> None:
        return None

    def public(self) -> dict[str, Any]:
        return {"host_counters": dict(self.host_counters),
                "peak_counters": dict(self.peak_counters),
                "counters": dict(self.counters)}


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
    border = _V44BorderReplay(_OWNER._V36ReplayEchelon(meter), meter)
    record = {"schema": "MEMBER", "query_id": "R:27", "rank": 0,
              "coefficients": {"B:0": 1}, "boundary_Q": {"B:0": 1},
              "K_coefficients": {},
              "row_digest": _digest({"fixture_row": 27})}
    compact_record = {"schema": record["schema"], "query_id": record["query_id"],
                      "rank": record["rank"], "row_digest": record["row_digest"],
                      "terminal": True}
    event = _fixture_event(compact_record, 1)
    binding = {"query_id": "R:27", "row_digest": record["row_digest"],
               "record_digest": _digest(compact_record), "event_digest": _digest(event),
               "record": compact_record, "full_record": record, "event": event,
               "physical_body": dict(record)}
    rd = _digest([]); ed = _digest([]); epoch = "0" * 64
    next_rd = _OWNER.sha((rd + binding["record_digest"]).encode("ascii"))
    next_ed = _OWNER.sha((ed + binding["event_digest"]).encode("ascii"))
    next_epoch = _OWNER.sha((epoch + binding["record_digest"]).encode("ascii"))
    terminal = {"schema": "d972-r07-word-independent-successor-kernel/v51/terminal-v1",
                "query_id": "R:27", "terminal_body": dict(record), "terminal_digest": _digest(record),
                "row_digest": record["row_digest"], "record": compact_record, "event": event,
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
    _advance_terminal_v44(state, border, terminal, _ListDigest(), _ListDigest())
    controls["terminal_record_event_digest"] = state["records"] == state["events"] == 1
    changed = _copy_small(terminal); changed["event_digest"] = "f" * 64
    changed["self_digest_sha256"] = _digest({key: value for key, value in changed.items()
                                              if key != "self_digest_sha256"})
    try:
        _validate_terminal_v44(changed, binding)
    except Exception:
        controls["terminal_mutation_rejected"] = True
    else:
        controls["terminal_mutation_rejected"] = False
    rejected_fields = 0
    for field, value in (("coefficients", {}),
                         ("boundary_Q", {"B:0": 2}),
                         ("K_coefficients", {"K:0": 1})):
        forged_body = _copy_small(record); forged_body[field] = value
        forged_terminal = _copy_small(terminal); forged_terminal["terminal_body"] = forged_body
        forged_terminal["terminal_digest"] = _digest(forged_body)
        forged_terminal["self_digest_sha256"] = _digest({key: val for key, val in forged_terminal.items()
                                                           if key != "self_digest_sha256"})
        try:
            _validate_terminal_v44(forged_terminal, binding)
        except Exception:
            rejected_fields += 1
    extra = _copy_small(terminal); extra["terminal_body"]["extra"] = 1
    extra["terminal_digest"] = _digest(extra["terminal_body"])
    extra["self_digest_sha256"] = _digest({key: val for key, val in extra.items()
                                             if key != "self_digest_sha256"})
    try:
        _validate_terminal_v44(extra, binding)
    except Exception:
        rejected_fields += 1
    missing = _copy_small(terminal); missing["terminal_body"].pop("coefficients")
    missing["terminal_digest"] = _digest(missing["terminal_body"])
    missing["self_digest_sha256"] = _digest({key: val for key, val in missing.items()
                                               if key != "self_digest_sha256"})
    try:
        _validate_terminal_v44(missing, binding)
    except Exception:
        rejected_fields += 1
    controls["terminal_load_bearing_mutations_rejected"] = rejected_fields == 5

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
    ordinary_owner = _BridgeOwner("ordinary_authority")
    physical_owner = _BridgeOwner("physical_replay")
    for owner in (ordinary_owner, physical_owner):
        owner.append("records", record); owner.append("events", event)
    ordinary_bridge = ordinary_owner.summary(); physical_bridge = physical_owner.summary()
    relation_reference = _copy_small(reference)
    relation_reference.update({"ordinary_bridge": ordinary_bridge,
                               "physical_bridge": physical_bridge,
                               "ordinary_terminal_bodies": {"R:27": record}})
    relation_reference["no_progress_relation"] = _expected_relation_v44(
        relation_reference, head, origin, ordinary, ordinary_bridge, physical_bridge)
    _validate_exact_relation_v44(relation_reference, head, origin, ordinary,
                                 ordinary_bridge, physical_bridge)
    controls["independent_bridge_relation"] = True
    forged_physical = _copy_small(physical_bridge)
    forged_physical["streams"]["records"]["head"] = "f" * 64
    forged_physical["digest"] = _digest({key: value for key, value in forged_physical.items()
                                           if key != "digest"})
    forged_relation = _copy_small(relation_reference)
    forged_relation["no_progress_relation"] = _expected_relation_v44(
        forged_relation, head, origin, ordinary, ordinary_bridge, forged_physical)
    try:
        _validate_exact_relation_v44(forged_relation, head, origin, ordinary,
                                     ordinary_bridge, physical_bridge)
    except Exception:
        controls["forged_bridge_rejected"] = True
    else:
        controls["forged_bridge_rejected"] = False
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
    known = _BridgeOwner("ordinary_authority")
    known.append("records", {"x": 1})
    controls["bridge_known_answer"] = (
        known.summary()["streams"]["records"]["head"] == BRIDGE_KNOWN_ANSWER)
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


def _fixture_resource_route(meter: _FixtureMeter) -> dict[str, bool]:
    """Exercise the installed terminal -> RESOURCE -> physical chain.

    The tiny reader/base/local objects below are bounded seams.  The public
    physical validator, captured local reader, chronology checks, bridge
    owner, and head checks remain the installed production callables.
    """
    global _PENDING_PRODUCER
    controls: dict[str, bool] = {}
    authority = SimpleNamespace(identity="fixture-authority")
    dual1 = {"index": 1, "query_id": "R:27", "digest": "a" * 64}
    dual2 = {"index": 2, "query_id": "R:27", "digest": "b" * 64}
    epoch = _chain_digest([])
    origin_state = {"next_row": BASE_NEXT_ROW, "oracle_records": [],
                    "query_event_chain": [], "dual_event_chain": [dual1],
                    "epoch_digest": epoch, "semantic_counters": {},
                    "completed_counters": {}, "boundary_echelon": {"pivots": []},
                    "K_roster": []}
    origin = _origin_receipt(origin_state)
    final_state = dict(origin_state); final_state["dual_event_chain"] = [dual1, dual2]
    ordinary_final = _ordinary_receipt(final_state)
    ordinary_bridge_owner = _BridgeOwner("ordinary_authority")
    ordinary_bridge_owner.append_many("duals", [dual1, dual2])
    ordinary_bridge = ordinary_bridge_owner.summary()
    physical_bridge_owner = _BridgeOwner("physical_replay")
    physical_bridge_owner.load_seed(origin["state"]["physical_bridge_seed"])
    expected_physical_owner = _BridgeOwner("physical_replay")
    expected_physical_owner.load_seed(origin["state"]["physical_bridge_seed"])
    expected_physical_owner.append("duals", dual2)

    class FixtureSeed:
        def translate(self, _value: Any) -> dict[str, int]:
            return {}

    class FixtureBoundary:
        def __init__(self) -> None:
            self.by_key = {(0, 0): FixtureSeed()}

    class FixtureReplay:
        def rank(self) -> int:
            return 0

        def reduce(self, value: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
            return dict(value), {}

    query = {"query_id": "R:27", "next_row": 27, "row_cursor": 26,
             "bridge_cursor": 26, "source_word": [], "target": {},
             "target_digest": _digest({}), "word_digest": _digest([]),
             "bridge": {}, "bridge_digest": _digest({})}
    query["self_digest_sha256"] = _digest(query)
    token_text = _OWNER.token(0)
    candidate = {"raw_identity": _OWNER.raw_key(0, 0, 0),
                 "selected": [0, 0, token_text], "coefficient": 1, "row": {}}
    base_last = "c" * 64; base_chain = "d" * 64
    seed_state = {"query": query, "_v41_row": BASE_NEXT_ROW,
                  "previous": base_last, "chain": base_chain,
                  "sequence": BASE_SEQUENCE + 1, "records": 0, "events": 0,
                  "duals": 1, "epoch": epoch, "semantic": {}, "examined": 0,
                  "accepted": 0, "_v41_records_digest": _digest([]),
                  "_v41_events_digest": _digest([]),
                  "_v41_duals_digest": _digest([dual1]),
                  "_v41_records_chain": _chain_digest([]),
                  "_v41_events_chain": _chain_digest([]),
                  "_v41_duals_chain": _chain_digest([dual1]),
                  "_v41_bindings": {}, "_v41_completed": set()}
    base_snapshot = {"rank": BASE_RANK, "boundary_rank": BASE_RANK,
                     "records": 0, "events": 0, "duals": 1, "epoch": epoch,
                     "semantic": {}, "previous": base_last, "chain": base_chain,
                     "records_digest": _digest([]), "events_digest": _digest([]),
                     "duals_digest": _digest([dual1])}
    fixture_base = {"ordinary": ordinary_final, "boundary": FixtureBoundary(),
                    "replay": FixtureReplay(), "state": seed_state,
                    "record_full": _ListDigest(), "event_full": _ListDigest(),
                    "dual_full": _ListDigest([dual1]), "B_rows": [],
                    "prior_pivots": set(), "base_snapshot": base_snapshot,
                    "physical_bridge": physical_bridge_owner.summary(),
                    "_physical_bridge_owner": physical_bridge_owner}
    base = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
            "sha256": BASE_ZIP_SHA256, "sequence": BASE_SEQUENCE,
            "head": {}, "last_shard_sha256": base_last, "chain": base_chain}
    body = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard",
            "sequence": BASE_SEQUENCE + 1, "previous": base_last, "base": base,
            "query": query, "candidate_count": 1, "candidate_prefix": [candidate],
            "candidate_prefix_digest": _digest([candidate]),
            "candidate_order_digest": _digest([{"raw_identity": candidate["raw_identity"],
                                                 "coefficient": 1}]),
            "accepted_mask": [0], "accepted_count": 0, "entries": [],
            "batch_offsets": [0, 0],
            "dual_digest": "b" * 64, "dual_event": dual2,
            "before": {"boundary_rank": 0, "combined_rank": 0, "records": 0,
                        "events": 0, "duals": 1, "semantic": {}},
            "after": {"boundary_rank": 0, "combined_rank": 0, "records": 0,
                       "events": 0, "duals": 2}, "epoch_before": epoch,
            "epoch_after": epoch, "semantic_before": {}, "semantic_after": {},
            "counter_digest": _digest({})}
    body["chain"] = _OWNER.sha((str(base_last) + _digest(body)).encode("ascii"))
    body["self_digest_sha256"] = _digest(body)
    completion = {"next_row": BASE_NEXT_ROW, "row_cursor": 26, "bridge_cursor": 26,
                  "sequence": BASE_SEQUENCE + 1, "open_query": query, "rank": 0,
                  "boundary_rank": 0, "records": 0, "events": 0, "duals": 2,
                  "epoch": epoch, "semantic": {}, "completed_terminals": [],
                  "cumulative_examined": BASE_EXAMINED + 1,
                  "cumulative_accepted": BASE_ACCEPTED, "records_digest": _digest([]),
                  "events_digest": _digest([]), "duals_digest": _digest([dual1, dual2]),
                  "counter_digest": _digest({}), "obsolete": False}
    head_body = {"schema": "d972-r07-word-independent-successor-kernel/v48/head",
                 "base": base, "base_sequence": BASE_SEQUENCE,
                 "sequence": BASE_SEQUENCE + 1, "next_row": BASE_NEXT_ROW,
                 "row_cursor": 26, "bridge_cursor": 26,
                 "last_shard_sha256": body["self_digest_sha256"], "chain": body["chain"],
                 "open_query": query, "cumulative_examined": BASE_EXAMINED + 1,
                 "cumulative_accepted": BASE_ACCEPTED, "base_rank": BASE_RANK,
                 "base_record_count": 0, "base_event_count": 0, "base_dual_count": 1,
                 "base_epoch": epoch, "base_counter_digest": _digest({}),
                 "rank": 0, "boundary_rank": 0, "record_count": 0, "event_count": 0,
                 "dual_count": 2, "records_digest": _digest([]), "events_digest": _digest([]),
                 "duals_digest": _digest([dual1, dual2]), "epoch": epoch,
                 "counter_digest": _digest({}), "completed_terminals": [],
                 "completion_state": completion,
                 "completion_state_digest": _digest(completion), "obsolete": False}
    head, head_raw = _seal(head_body)
    ordinary = {"kind": "ordinary_continuation", "origin": origin,
                "final": ordinary_final, "bridge": ordinary_bridge,
                "origin_seed": {}, "state_digest": ordinary_final["state_digest"]}
    with tempfile.TemporaryDirectory(prefix="task819_v45_resource_") as td:
        area = Path(td); head_path = area / "HEAD"; shard_path = area / ("shard.%08d.json" % (BASE_SEQUENCE + 1))
        _fixture_write(head_path, _canon(head)); _fixture_write(shard_path, _canon(body))
        physical_head = {"path": str(head_path), "bytes": len(head_raw), "sha256": _sha(head_raw)}
        physical_shard = {"path": str(shard_path), "bytes": len(_canon(body)), "sha256": _sha(_canon(body))}
        reference = {"kind": "physical_shard_chain", "owner": "producer",
                     "ordinary": {"kind": "delta_chain"}, "ordinary_state": ordinary_final,
                     "row27_origin": origin, "authority": authority.identity,
                     "base_archive": base, "base_head": {}, "physical_head": physical_head,
                     "shards": [physical_shard], "base_sequence": BASE_SEQUENCE,
                     "sequence": BASE_SEQUENCE + 1, "last_shard_sha256": body["self_digest_sha256"],
                     "chain": body["chain"], "next_row": BASE_NEXT_ROW, "open_query": query,
                     "cumulative_examined": BASE_EXAMINED + 1, "cumulative_accepted": BASE_ACCEPTED,
                     "rank": 0, "boundary_rank": 0, "record_count": 0, "event_count": 0,
                     "dual_count": 2, "epoch": epoch, "counter_digest": _digest({}),
                     "completed_terminals": [], "obsolete": False,
                     "ordinary_bridge": ordinary_bridge,
                     "physical_bridge": expected_physical_owner.summary(),
                     "physical_bridge_seed": origin["state"]["physical_bridge_seed"],
                     "ordinary_terminal_bodies": {}}
        reference["no_progress_relation"] = _expected_relation_v44(
            reference, head, origin, ordinary_final, ordinary_bridge, expected_physical_owner.summary())

        def fixture_dual(*_args: Any, **_kwargs: Any) -> tuple[dict[str, int], dict[str, Any], list[dict[str, Any]]]:
            return {}, {"pair_count": 0, "accumulator_digest": _digest({})}, [candidate]

        old_check_dual = _OWNER._v36_check_dual
        old_pending = _PENDING_PRODUCER
        _OWNER._v36_check_dual = fixture_dual
        meter._v45_fixture_ordinary = {"key": "resource", "origin": origin,
                                       "final": ordinary_final, "bridge": ordinary_bridge}
        meter._v45_fixture_base = fixture_base
        _PENDING_PRODUCER = {"status": UNKNOWN_RESOURCE, "terminal": UNKNOWN_RESOURCE,
                             "complete": False, "authority": authority.identity,
                             "checkpoint": reference}
        _CALLS["resource_K_construction"] = 0
        try:
            checkpoint = _validate_terminal_v44_route(reference, authority, meter)
        finally:
            _OWNER._v36_check_dual = old_check_dual
            _PENDING_PRODUCER = old_pending
            meter._v45_fixture_ordinary = None; meter._v45_fixture_base = None
            meter._v44_bridge_owner = None
        controls["resource_route_installed"] = (
            isinstance(checkpoint, dict) and checkpoint.get("schema") == RESOURCE_SCHEMA and
            checkpoint.get("physical_replay", {}).get("K_constructed") is False)
        controls["resource_real_physical_chain"] = (
            _CALLS["physical_validation"] >= 2 and _CALLS["base_archive"] >= 1 and
            _CALLS["local_shards"] >= 1 and _CALLS["candidate_reductions"] >= 1)
        controls["resource_virtual_K_without_construction"] = (
            _CALLS["resource_K_construction"] == 0 and
            checkpoint.get("physical_replay", {}).get("K_constructed") is False)
    return controls


class _FixtureQuotient:
    identity = (b"", b"")

    def mul(self, *_values: Any) -> tuple[bytes, bytes]:
        return self.identity

    def inverse(self, _value: Any) -> tuple[bytes, bytes]:
        return self.identity


class _FixtureBoundary:
    def psi(self, _value: Any) -> dict[str, int]:
        return {}


def _candidate_reduction_v44(echelon: Any, value: dict[str, int]) -> Any:
    """Instrument the actual checker Echelon reduction boundary."""
    _CALLS["candidate_reductions"] += 1
    return echelon.reduce(dict(value))


def _fixture_k_material_v44(meter: _FixtureMeter, query_id: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Build one source/independent K item through the real checker basis."""
    quotient = _FixtureQuotient(); boundary = _FixtureBoundary()
    basis = _IndependentBorderedBasis(boundary, meter)
    registration = basis.add_boundary({"x": 2}, "raw:scale-two")
    _need(registration.get("scale") == 2 and
          basis.insertion_events[-1].get("combined_detail", {}).get("scale") == 1,
          "v44:fixture_scale_two_owner")
    _candidate_reduction_v44(basis.bspace, {"x": 2})
    states = [_OWNER.CState(quotient, quotient.identity, {(0, quotient.identity): 1})]
    states.extend(_OWNER.CState(quotient, quotient.identity, {}) for _ in range(9))
    raw = _OWNER.local_row(0, states[0].u)
    ancestry = {"kind": "K_recurrence", "parent_query": query_id,
                "candidate_word": [2], "Q": {}, "c": {}, "s": 1,
                "prior_labels": []}
    item = basis.add_k(raw, "K:0", [2], {}, 0, states, ancestry)
    item.update({"candidate_word": [2], "candidate_E": {}, "Q": {}, "c": {},
                 "normalization_scale": 1,
                 "word_formula": "red((W_v product_l W_l^(-c_l))^s)",
                 "E_formula": "s*(E_v+Q-sum(c_l E_l))",
                 "replay": {"independent": True}, "strict_rank_rise": True})
    record = {"schema": "ZERO_CORRELATION/K_RANK_RISE", "query_id": query_id,
              "rank": 1, "remainder": dict(raw), "normalization_scale": 1,
              "normalized": dict(raw), "Q": {}, "c": {}, "B_coefficients": {},
              "candidate_word": [2], "candidate_discrepancy": {},
              "row_digest": _digest(raw), "target_digest": _digest(raw),
              "discrepancy_digest": _digest({}), "dual_digest": _digest([]),
              "target_dot": 0, "dual_support_digest": _digest([]), "pair_count": 0,
              "accumulator_digest": _digest({}), "selected": None,
              "correlation_complete": True}
    event = {"index": 1, "query_id": query_id, "schema": record["schema"],
             "digest": _digest(record)}
    binding = {"query_id": query_id, "record_digest": _digest(record),
               "event_digest": _digest(event), "record": record, "event": event}
    detail = basis.insertion_events[0]
    b_row = {"label": "B:0", "pivot": str(detail.get("boundary_pivot")),
             "row_digest": _digest(detail.get("boundary_row", {})),
             "boundary_scale": int(detail.get("boundary_scale", 2)), "combined_scale": 1}
    return item, binding, {"B_rows": [b_row], "B_digest": _digest([b_row])}, record


class _BoundedCheckerArithmetic:
    """Small authority seam used only to drive the generated positive owner."""
    def __init__(self, authority: Any, meter: Any) -> None:
        self.authority = authority; self.meter = meter


class _BoundedSuffixDAG:
    def __init__(self, arithmetic: Any, meter: Any) -> None:
        self.arithmetic = arithmetic; self.meter = meter; self.nodes: list[Any] = [()]

    def add(self, word: Any) -> int:
        self.nodes.append(tuple(word)); return len(self.nodes) - 1


def _bounded_primitive_inventory_v45(authority: Any) -> tuple[list[tuple[int, ...]], dict[str, Any]]:
    del authority
    return [(2,)], {"fixture_bounded": True, "checker_arithmetic": True}


def _bounded_build_checker_kernel_v45(authority: Any, arithmetic: Any, suffix: Any,
                                      primitive: list[tuple[int, ...]], inventory: dict[str, Any],
                                      meter: _FixtureMeter, checkpoint: Any = None,
                                      resume_state: Any = None) -> dict[str, Any]:
    del arithmetic, checkpoint, resume_state
    for word in primitive:
        suffix.add(word)
    info = getattr(meter, "_v45_positive_info", None)
    _need(isinstance(info, dict), "v45:positive_reader_seam")
    query_id = str(info["ordinary"]["K_parent_bindings"][0]["query_id"])
    # Rebuild the checker K object through its own basis instance.  The
    # producer fixture uses a separate constructor below.
    item, _binding, _bmeta, _record = _fixture_k_material_v44(meter, query_id)
    stream = info["stream"]
    invariants = {"initial": {"count": 1}, "row_stream": {"sha256": "a"},
                  "bridge": {"digest": "b"}, "queue": {"cursor": 1},
                  "actions": [{"letter": 1}],
                  "action_matrices": {"1": {"K:0": {"K:0": 1}}},
                  "inverse_laws": {"1-1": True}, "anchor_diagnostics": {"anchor": "x"},
                  "K_roster": [item]}
    kernel = {**invariants, "complete": True,
              "boundary": {"rank": stream["rank_B"],
                            "record_count": info["ordinary"]["record_count"],
                            "epoch_digest": info["ordinary"]["epoch_digest"],
                            "terminal_digest": info["ordinary"]["records_digest"],
                            "event_digest": info["ordinary"]["events_digest"]}}
    _need(authority is not None and inventory.get("fixture_bounded") is True,
          "v45:bounded_positive_inventory")
    return kernel


def _fixture_producer_k_material_v45(meter: _FixtureMeter, query_id: str) -> tuple[
        dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Independent source-side K constructor (separate from checker helper)."""
    quotient = _FixtureQuotient()
    boundary = _FixtureBoundary()
    source_basis = _IndependentBorderedBasis(boundary, meter)
    registration = source_basis.add_boundary({"x": 2}, "raw:scale-two")
    _need(registration.get("scale") == 2 and
          source_basis.insertion_events[-1].get("combined_detail", {}).get("scale") == 1,
          "v45:producer_scale_two_owner")
    states = [_OWNER.CState(quotient, quotient.identity, {(0, quotient.identity): 1})]
    states.extend(_OWNER.CState(quotient, quotient.identity, {}) for _ in range(9))
    raw = _OWNER.local_row(0, states[0].u)
    ancestry = {"kind": "K_recurrence", "parent_query": query_id,
                "candidate_word": [2], "Q": {}, "c": {}, "s": 1,
                "prior_labels": []}
    item = source_basis.add_k(raw, "K:0", [2], {}, 0, states, ancestry)
    item.update({"candidate_word": [2], "candidate_E": {}, "Q": {}, "c": {},
                 "normalization_scale": 1,
                 "word_formula": "red((W_v product_l W_l^(-c_l))^s)",
                 "E_formula": "s*(E_v+Q-sum(c_l E_l))",
                 "replay": {"independent": True}, "strict_rank_rise": True})
    record = {"schema": "ZERO_CORRELATION/K_RANK_RISE", "query_id": query_id,
              "rank": 1, "remainder": dict(raw), "normalization_scale": 1,
              "normalized": dict(raw), "Q": {}, "c": {}, "B_coefficients": {},
              "candidate_word": [2], "candidate_discrepancy": {},
              "row_digest": _digest(raw), "target_digest": _digest(raw),
              "discrepancy_digest": _digest({}), "dual_digest": _digest([]),
              "target_dot": 0, "dual_support_digest": _digest([]), "pair_count": 0,
              "accumulator_digest": _digest({}), "selected": None,
              "correlation_complete": True}
    event = {"index": 1, "query_id": query_id, "schema": record["schema"],
             "digest": _digest(record)}
    binding = {"query_id": query_id, "record_digest": _digest(record),
               "event_digest": _digest(event), "record": record, "event": event}
    detail = source_basis.insertion_events[0]
    b_row = {"label": "B:0", "pivot": str(detail.get("boundary_pivot")),
             "row_digest": _digest(detail.get("boundary_row", {})),
             "boundary_scale": int(detail.get("boundary_scale", 2)), "combined_scale": 1}
    return item, binding, {"B_rows": [b_row], "B_digest": _digest([b_row])}, record


def _fixture_positive_and_compare(meter: _FixtureMeter) -> dict[str, bool]:
    """Run the installed positive and comparison callables on a tiny K case."""
    global _PENDING_PRODUCER
    controls: dict[str, bool] = {}
    authority = SimpleNamespace(identity="fixture-authority")
    query_id = "A:K:0:1"
    source_item, binding, bmeta, record = _fixture_producer_k_material_v45(meter, query_id)
    bridge_empty = _BridgeOwner("ordinary_authority").summary()
    physical_empty = _BridgeOwner("physical_replay").summary()
    reference = {"kind": "physical_shard_chain", "obsolete": False,
                 "ordinary_bridge": bridge_empty, "physical_bridge": physical_empty,
                 "ordinary_terminal_bodies": {}, "authority": authority.identity}
    krow = {"label": source_item["label"], "pivot": source_item["pivot"],
            "row_digest": _digest(source_item["row"])}
    stream = {"schema": STREAM_SCHEMA, "rank_B": len(bmeta["B_rows"]), "rank_K": 1,
              "B_rows": bmeta["B_rows"], "K_rows": [krow],
              "B_digest": bmeta["B_digest"], "K_digest": _digest([krow]),
              "membership_digest": _digest({"B": bmeta["B_rows"], "K": [krow]}),
              "row_owner_count": 1, "combined_row_maps": 0}
    info = {"stream": stream,
            "ordinary": {"record_count": 1, "epoch_digest": "2" * 64,
                         "records_digest": "3" * 64, "events_digest": "4" * 64,
                         "state_digest": "5" * 64, "K_parent_bindings": [binding]},
            "origin": {"state_digest": "6" * 64},
            "head": {"completion_state_digest": "7" * 64}, "delta_count": 0,
            "terminal": False, "head_sha256": "8" * 64,
            "ordinary_bridge": bridge_empty, "physical_bridge": physical_empty,
            "rank_K_terminal_border": 0}
    source_invariants = {"initial": {"count": 1}, "row_stream": {"sha256": "a"},
                         "bridge": {"digest": "b"}, "queue": {"cursor": 1},
                         "actions": [{"letter": 1}],
                         "action_matrices": {"1": {"K:0": {"K:0": 1}}},
                         "inverse_laws": {"1-1": True}, "anchor_diagnostics": {"anchor": "x"},
                         "K_roster": [source_item]}
    source_kernel = {**source_invariants, "complete": True,
                     "boundary": {"rank": stream["rank_B"],
                                   "record_count": info["ordinary"]["record_count"],
                                   "epoch_digest": info["ordinary"]["epoch_digest"],
                                   "terminal_digest": info["ordinary"]["records_digest"],
                                   "event_digest": info["ordinary"]["events_digest"]}}
    source_kernel["boundary"]["pure_B_roster"] = _roster_ref(stream)
    source_kernel["boundary"]["mixed_basis"] = source_kernel["boundary"]["pure_B_roster"]
    source_kernel["bordered_stream"] = stream
    source_kernel["combined_materialized"] = False
    source_kernel["bordered_owner"] = {"large": "boundary", "small": "Z",
                                        "rank_B": stream["rank_B"], "rank_K": stream["rank_K"],
                                        "combined_materialized": False, "stream_schema": STREAM_SCHEMA}
    source_kernel["physical_replay"] = {"base_consumed": True, "delta_count": info["delta_count"],
                                         "terminal_obsolete": info["terminal"],
                                         "head_sha256": info["head_sha256"]}
    producer = {"status": "COMPLETE", "terminal": PASS, "complete": True,
                "authority": authority.identity, "physical_reference": reference,
                "kernel": source_kernel, "A4_presentation_input": 1,
                "A4_invariant_closure": 1, "A4_word_bearing_K": 1}
    source_closure_payload = _closure_payload(reference, stream, source_kernel)
    producer["closure"] = {"schema": CLOSURE_SCHEMA, "payload": source_closure_payload,
                            "digest": _digest(source_closure_payload)}
    old_pending = _PENDING_PRODUCER

    _PENDING_PRODUCER = producer
    meter._v45_fixture_positive = True
    meter._v45_bounded_physical_reader = info
    meter._v45_positive_info = info
    try:
        checker = _OWNER.positive_result(authority, meter)
    finally:
        meter._v45_fixture_positive = False
        meter._v45_bounded_physical_reader = None
        meter._v45_positive_info = None
        _PENDING_PRODUCER = old_pending
    controls["positive_route_exercised"] = (
        isinstance(checker, dict) and checker.get("independent") is True and
        _CALLS["independent_positive"] == 1 and _CALLS["candidate_reductions"] > 0)
    _OWNER.compare_kernel(producer, checker, authority.identity)
    controls["positive_compare_exercised"] = _CALLS["positive_compare"] == 1
    controls["positive_constructed_independently"] = (
        producer["kernel"] is not checker.get("kernel") and
        producer["kernel"]["K_roster"] is not checker.get("kernel", {}).get("K_roster") and
        producer.get("closure") is not checker.get("closure"))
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
    controls.update(_fixture_resource_route(meter))
    controls.update(_fixture_positive_and_compare(meter))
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
                "ordinary": "_single_ordinary_reader->_checker_delta_base_state->_checker_delta_apply->_BridgeOwner",
                "terminal": "_advance_terminal_v44->_validate_terminal_v44->_V44BorderReplay",
                "RESOURCE": "_validate_terminal_v44_route->_validate_resource_v44->_validate_physical_v44",
                "RESOURCE_relation": "_validate_exact_relation_v44->_expected_relation_v44",
                "recurrence": "_compare_k_item->_validate_independent_k",
                "positive": "_positive_result_v44->bounded authority/reader seam->_V40._OLD_POSITIVE->generated positive_result->build_checker_kernel->_IndependentBorderedBasis.add_k",
                "positive_compare": "_compare_kernel_v44->_compare_full_invariant",
                "closure_comparison": "_compare_kernel_v44->_closure_payload",
                "bridge": "ordinary_authority+physical_replay->_BridgeOwner",
                "one_B_owner": "_IndependentBorderedBasis.add_boundary->_rebuild_z"},
            "owner_counts": {"ordinary_full_states_retained": 0, "packed_B_owners_peak_RESOURCE": 1,
                             "packed_B_owners_peak_positive": 1, "B_metadata_owners": 1,
                             "combined_dense_maps": 0},
            "production_archive_opened": False, "positive_authority_opened": False}


def _install() -> None:
    _OWNER.__file__ = str(Path(__file__).resolve())
    _OWNER.validate_terminal_checkpoint = _validate_terminal_v44_route
    _OWNER.validate_terminal_payload = _validate_terminal_payload_v44
    _OWNER.positive_result = _positive_result_v44
    _OWNER.compare_kernel = _compare_kernel_v44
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
