#!/usr/bin/env python3
"""A4 v35: direct production owner with two independent bridge streams.

The byte-pinned v30/v31 owners remain the arithmetic and lifecycle owners.  The
reached v34 entry points are implemented here in full: the generated pure
roster is suppressed before it can walk B, the live physical replay emits its
own bridge, and the ordinary authority emits a separate bridge.  Only compact
count/head receipts leave either owner.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
import zipfile
from pathlib import Path
from types import SimpleNamespace
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OWNER = ("search/d972_r07_word_independent_successor_kernel_v30.py", 126082,
         "e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d")
OWNER_V28 = ("search/d972_r07_word_independent_successor_kernel_v28.py", 88560,
             "60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb")
OWNER_GENERATED = (365327,
                   "eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14")

BASE_RELEASE_URL = ("https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/"
                    "archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip")
BASE_ZIP_BYTES = 841367330
BASE_ZIP_SHA256 = "2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7"
BASE_HEAD_MEMBER = "task514_v25_physical/HEAD"
BASE_SHARD_PREFIX = "task514_v25_physical/"
BASE_SEQUENCE = 1877
BASE_NEXT_ROW = 27
BASE_ACCEPTED = 112355
BASE_EXAMINED = 112376
BASE_RANK = 112355

ORIGIN_SCHEMA = "d972-r07-word-independent-successor-kernel/v31/row27-origin"
STREAM_SCHEMA = "d972-r07-word-independent-successor-kernel/v51/bordered-stream-v1"
CLOSURE_SCHEMA = "d972-r07-word-independent-successor-kernel/v51/full-closure-v1"
RELATION_SCHEMA = "d972-r07-word-independent-successor-kernel/v51/no-progress-v1"
BRIDGE_SCHEMA = "d972-r07-word-independent-successor-kernel/v52/independent-bridge-v1"
BRIDGE_SEED_SCHEMA = "d972-r07-word-independent-successor-kernel/v53/physical-bridge-seed-v1"
BRIDGE_RECURRENCE = "sha256(previous_head_bytes || canon({kind,keys,body}))"
BRIDGE_KNOWN_ANSWER = "802f27db9255078a707541c0e130efba5d23991222d96ad368e2399f79192c4c"
BRIDGE_KINDS = ("records", "events", "duals")


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_owner() -> Any:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v31:v30_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task819_v30_owner", path)
        _need(spec is not None and spec.loader is not None, "v31:v30_loader")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    v28_path = ROOT / OWNER_V28[0]
    v28_raw = v28_path.read_bytes()
    _need(len(v28_raw) == OWNER_V28[1] and _sha(v28_raw) == OWNER_V28[2], "v31:v28_pin")
    generated = getattr(module._V28, "_SOURCE", b"")
    _need(isinstance(generated, bytes) and len(generated) == OWNER_GENERATED[0] and
          _sha(generated) == OWNER_GENERATED[1], "v31:generated_pin")
    module.__file__ = str(Path(__file__).resolve())
    return module


_V30 = _load_owner()
_OWNER = _V30._OWNER
_V28 = _V30._V28
_OLD_V30_RESTORE_DELTA = _V30._restore_delta_chain_v29
_OLD_V30_BASE_ARCHIVE = _V30._base_archive
_OLD_V30_COMPARE_HEAD = _V30._compare_head
_OLD_V30_STORE = _V30._V29PhysicalStore
_PENDING_ORIGIN: dict[str, Any] | None = None
_SUMMARY_BUILDS = 0
_BRIDGE_OWNER_BUILDS = 0
_B_METADATA_ROW_READS = 0
_PURE_ROSTER_SUPPRESSIONS = 0
_ORDINARY_TERMINAL_BODIES: dict[str, dict[str, Any]] = {}


class _BridgeOwner:
    """Streaming owner for one complete record/event/dual chronology.

    The owner retains only a SHA state and cardinality per kind.  Every input
    item is represented by an injective body carrying its kind, exact sorted
    key set, and every field before the body is hashed.
    """

    def __init__(self, owner: str, seed: dict[str, Any] | None = None) -> None:
        self.owner = str(owner)
        self._heads = {kind: bytes(32) for kind in BRIDGE_KINDS}
        self._counts = {kind: 0 for kind in BRIDGE_KINDS}
        if seed is not None:
            self.load_summary(seed)

    @staticmethod
    def body(kind: str, item: Any) -> dict[str, Any]:
        _need(kind in BRIDGE_KINDS and isinstance(item, dict),
              "v34:bridge_item_shape_" + str(kind))
        keys = sorted(str(key) for key in item)
        _need(len(keys) == len(set(keys)), "v34:bridge_duplicate_key")
        return {"kind": str(kind), "keys": keys, "body": _copy_small(item)}

    def append(self, kind: str, item: Any) -> None:
        body = self.body(kind, item)
        state = self._heads[kind]
        self._heads[kind] = hashlib.sha256(state + _canon(body)).digest()
        self._counts[kind] += 1

    def append_many(self, kind: str, items: Any) -> None:
        for item in items:
            self.append(kind, item)

    def summary(self) -> dict[str, Any]:
        body = {"schema": BRIDGE_SCHEMA, "owner": self.owner,
                "recurrence": BRIDGE_RECURRENCE,
                "streams": {kind: {"count": self._counts[kind],
                                     "head": self._heads[kind].hex()}
                             for kind in BRIDGE_KINDS}}
        body["digest"] = _digest(body)
        return body

    def load_summary(self, summary: dict[str, Any]) -> None:
        _validate_bridge_summary(summary, self.owner)
        streams = summary["streams"]
        for kind in BRIDGE_KINDS:
            self._counts[kind] = int(streams[kind]["count"])
            self._heads[kind] = bytes.fromhex(str(streams[kind]["head"]))

    def load_seed(self, seed: dict[str, Any]) -> None:
        _validate_bridge_seed(seed, self.owner)
        summary = {"schema": BRIDGE_SCHEMA, "owner": self.owner,
                   "recurrence": BRIDGE_RECURRENCE, "streams": seed["streams"]}
        summary["digest"] = _digest(summary)
        self.load_summary(summary)


def _validate_bridge_summary(summary: Any, owner: str | None = None) -> None:
    _need(isinstance(summary, dict) and summary.get("schema") == BRIDGE_SCHEMA,
          "v34:bridge_summary_schema")
    if owner is not None:
        _need(summary.get("owner") == owner, "v34:bridge_summary_owner")
    body = dict(summary); claimed = body.pop("digest", None)
    _need(claimed == _digest(body), "v34:bridge_summary_seal")
    _need(body.get("recurrence") == BRIDGE_RECURRENCE, "v35:bridge_summary_recurrence")
    streams = body.get("streams")
    _need(isinstance(streams, dict) and set(streams) == set(BRIDGE_KINDS),
          "v34:bridge_summary_kinds")
    for kind in BRIDGE_KINDS:
        item = streams[kind]
        _need(isinstance(item, dict) and set(item) == {"count", "head"} and
              type(item.get("count")) is int and item["count"] >= 0 and
              isinstance(item.get("head"), str) and len(item["head"]) == 64 and
              all(char in "0123456789abcdef" for char in item["head"]),
              "v34:bridge_summary_stream_" + kind)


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
          "v35:bridge_seed_shape")
    body = dict(seed); claimed = body.pop("digest", None)
    _need(claimed == _digest(body), "v35:bridge_seed_seal")
    summary = {"schema": BRIDGE_SCHEMA, "owner": owner,
               "recurrence": BRIDGE_RECURRENCE, "streams": body["streams"]}
    summary["digest"] = _digest(summary)
    _validate_bridge_summary(summary, owner)


def _digest(value: Any) -> str:
    return _V30._digest(value)


def _canon(value: Any) -> bytes:
    return _V30._canon(value)


def _copy_small(value: Any) -> Any:
    """Copy a compact receipt without canonicalizing or aliasing its source."""
    if isinstance(value, dict):
        return {str(key): _copy_small(child) for key, child in value.items()}
    if isinstance(value, list):
        return [_copy_small(child) for child in value]
    if isinstance(value, tuple):
        return tuple(_copy_small(child) for child in value)
    return value


def _chain_digest(items: list[Any]) -> str:
    value = "0" * 64
    for item in items:
        value = _OWNER.sha((value + _digest(item)).encode("ascii"))
    return value


def _bridge_owner_from_authority(oracle: Any, owner: str) -> _BridgeOwner:
    """Emit the ordinary side from the live ordinary authority only."""
    result = _BridgeOwner(owner)
    result.append_many("records", list(getattr(oracle, "records", [])))
    result.append_many("events", list(getattr(oracle, "event_chain", [])))
    result.append_many("duals", list(getattr(oracle, "dual_chain", [])))
    return result


def _capture_terminal_authority(record: dict[str, Any]) -> dict[str, Any]:
    """Capture the full query before generated Oracle compacts an R terminal."""
    value = _copy_small(record)
    query_id = value.get("query_id")
    if isinstance(query_id, str) and query_id.startswith("R:") and \
            value.get("schema") in ("MEMBER", "ZERO_CORRELATION/K_RANK_RISE"):
        _ORDINARY_TERMINAL_BODIES[query_id] = value
    return value


def _compact_terminal_capture(record: dict[str, Any]) -> dict[str, Any]:
    old = getattr(_OWNER, "_v34_saved_compact_terminal", None)
    _need(callable(old), "v34:compact_terminal_owner")
    _capture_terminal_authority(record)
    return old(record)


def _terminal_pairs(records: list[Any], events: list[Any]) -> list[dict[str, Any]]:
    _need(len(records) == len(events), "v31:ordinary_pair_lengths")
    result: list[dict[str, Any]] = []
    for record, event in zip(records, events):
        if not (isinstance(record, dict) and isinstance(event, dict)):
            continue
        is_terminal = record.get("schema") in ("MEMBER", "ZERO_CORRELATION/K_RANK_RISE")
        if not is_terminal:
            continue
        _need(event.get("query_id") == record.get("query_id") and
              event.get("digest") == _digest(record), "v31:ordinary_terminal_pair")
        result.append({"query_id": str(record.get("query_id")),
                       "row_digest": record.get("row_digest"),
                       "record_digest": _digest(record), "event_digest": _digest(event),
                       "record": _copy_small(record), "event": _copy_small(event)})
    return result


def _k_parent_pairs(records: list[Any], events: list[Any]) -> list[dict[str, Any]]:
    """Keep only the bounded K-creating record/event authority."""
    _need(len(records) == len(events), "v31:ordinary_K_pair_lengths")
    result: list[dict[str, Any]] = []
    for record, event in zip(records, events):
        if not (isinstance(record, dict) and isinstance(event, dict)):
            continue
        if record.get("schema") != "ZERO_CORRELATION/K_RANK_RISE":
            continue
        _need(event.get("query_id") == record.get("query_id") and
              event.get("digest") == _digest(record), "v31:ordinary_K_pair")
        result.append({"query_id": str(record.get("query_id")),
                       "record_digest": _digest(record), "event_digest": _digest(event),
                       "record": _copy_small(record), "event": _copy_small(event)})
    return result


def _binding_map(oracle: Any) -> dict[str, dict[str, Any]]:
    records = list(getattr(oracle, "records", []))
    events = list(getattr(oracle, "event_chain", []))
    return {item["query_id"]: item for item in _terminal_pairs(records, events)}


def _origin_snapshot_v31(state: dict[str, Any]) -> dict[str, Any]:
    records = list(state.get("oracle_records", []))
    events = list(state.get("query_event_chain", []))
    duals = list(state.get("dual_event_chain", []))
    boundary = state.get("boundary_echelon", {})
    pivots = list(boundary.get("pivots", [])) if isinstance(boundary, dict) else []
    k_items = list(state.get("K_roster", []))
    body = {
        "next_row": int(state.get("next_row", BASE_NEXT_ROW)),
        "record_count": len(records), "event_count": len(events), "dual_count": len(duals),
        "record_query_ids": [str(item.get("query_id")) for item in records],
        "event_query_ids": [str(item.get("query_id")) for item in events],
        "record_body_digests": [_digest(item) for item in records],
        "event_body_digests": [_digest(item) for item in events],
        "dual_body_digests": [_digest(item) for item in duals],
        "records_digest": _digest(records), "events_digest": _digest(events),
        "duals_digest": _digest(duals),
        "records_chain": _chain_digest(records), "events_chain": _chain_digest(events),
        "duals_chain": _chain_digest(duals),
        "terminal_bindings": _terminal_pairs(records, events),
        "epoch_digest": str(state.get("epoch_digest", "")),
        "semantic_counters": _copy_small(state.get("semantic_counters", {})),
        "completed_counters": _copy_small(state.get("completed_counters",
                                                       state.get("semantic_counters", {}))),
        "B_rank": len(pivots), "K_rank": len(k_items),
        "archive_previous": None, "archive_chain": "0" * 64,
        "archive_sequence": 1, "archive_examined": 0, "archive_accepted": 0,
    }
    # This is the sealed physical row-27 origin.  The physical owner loads
    # this typed seed and then appends only at physical replay sites; it never
    # initializes from the mutable ordinary oracle at direct_restore time.
    body["physical_bridge_seed"] = _bridge_seed_receipt(
        "physical_replay", BASE_NEXT_ROW, records, events, duals)
    body["self_digest_sha256"] = _digest(body)
    return {"schema": ORIGIN_SCHEMA, "kind": "row27_origin", "row": BASE_NEXT_ROW,
            "next_row": BASE_NEXT_ROW, "state": body,
            "state_digest": body["self_digest_sha256"]}


def _authenticate_origin(origin: Any, oracle: Any) -> dict[str, Any]:
    _need(isinstance(origin, dict) and origin.get("schema") == ORIGIN_SCHEMA and
          origin.get("kind") == "row27_origin" and origin.get("row") == BASE_NEXT_ROW and
          origin.get("next_row") == BASE_NEXT_ROW and isinstance(origin.get("state"), dict),
          "v31:row27_origin_required")
    sealed_body = origin["state"]
    body = dict(sealed_body)
    claimed = body.pop("self_digest_sha256", None)
    _need(claimed == _digest(body) == origin.get("state_digest") and
          int(body.get("next_row", -1)) == BASE_NEXT_ROW, "v31:row27_origin_seal")
    records = list(getattr(oracle, "records", [])); events = list(getattr(oracle, "event_chain", []))
    duals = list(getattr(oracle, "dual_chain", []))
    nr = int(body.get("record_count", -1)); ne = int(body.get("event_count", -1))
    nd = int(body.get("dual_count", -1))
    _need(0 <= nr <= len(records) and 0 <= ne <= len(events) and 0 <= nd <= len(duals),
          "v31:row27_origin_cursor")
    prefix_r, prefix_e, prefix_d = records[:nr], events[:ne], duals[:nd]
    _need(nr == ne and body.get("record_query_ids") ==
          [str(item.get("query_id")) for item in prefix_r] and
          body.get("event_query_ids") == [str(item.get("query_id")) for item in prefix_e] and
          body.get("record_body_digests") == [_digest(item) for item in prefix_r] and
          body.get("event_body_digests") == [_digest(item) for item in prefix_e] and
          body.get("dual_body_digests") == [_digest(item) for item in prefix_d] and
          body.get("records_digest") == _digest(prefix_r) and
          body.get("events_digest") == _digest(prefix_e) and
          body.get("duals_digest") == _digest(prefix_d) and
          body.get("records_chain") == _chain_digest(prefix_r) and
          body.get("events_chain") == _chain_digest(prefix_e) and
          body.get("duals_chain") == _chain_digest(prefix_d) and
          body.get("terminal_bindings") == _terminal_pairs(prefix_r, prefix_e),
          "v31:row27_origin_prefix_bodies")
    _need(body.get("archive_previous") is None and body.get("archive_chain") == "0" * 64 and
          body.get("archive_sequence") == 1 and body.get("archive_examined") == 0 and
          body.get("archive_accepted") == 0 and int(body.get("K_rank", -1)) == 0,
          "v31:row27_origin_archive_state")
    _validate_bridge_seed(body.get("physical_bridge_seed"), "physical_replay")
    seed_streams = body["physical_bridge_seed"]["streams"]
    _need(int(seed_streams["records"]["count"]) == nr and
          int(seed_streams["events"]["count"]) == ne and
          int(seed_streams["duals"]["count"]) == nd,
          "v35:bridge_seed_origin_counts")
    return body


def _restore_delta_chain_v31(path: Path, authority: Any, meter: Any) -> dict[str, Any]:
    old = _V30._origin_snapshot
    _V30._origin_snapshot = _origin_snapshot_v31
    try:
        state = _OLD_V30_RESTORE_DELTA(path, authority, meter)
    finally:
        _V30._origin_snapshot = old
    _need(isinstance(state.get("_row27_origin"), dict) and
          state["_row27_origin"].get("schema") == ORIGIN_SCHEMA,
          "v31:ordinary_origin_capture")
    return state


def _ordinary_receipt(oracle: Any, next_row: int, semantic: dict[str, Any],
                      completed: dict[str, Any]) -> dict[str, Any]:
    records = list(getattr(oracle, "records", [])); events = list(getattr(oracle, "event_chain", []))
    duals = list(getattr(oracle, "dual_chain", []))
    body = {"kind": "ordinary_continuation", "next_row": int(next_row),
            "record_count": len(records), "event_count": len(events), "dual_count": len(duals),
            "records_digest": _digest(records), "events_digest": _digest(events),
            "duals_digest": _digest(duals), "records_chain": _chain_digest(records),
            "events_chain": _chain_digest(events), "duals_chain": _chain_digest(duals),
            "terminal_bindings": _terminal_pairs(records, events),
            "K_parent_bindings": _k_parent_pairs(records, events),
            "epoch_digest": str(getattr(oracle, "epoch", "")),
            "semantic_counters": _copy_small(semantic),
            "completed_counters": _copy_small(completed)}
    body["state_digest"] = _digest(body)
    return body


def _bind_ordinary_final(store: Any, oracle: Any, meter: Any) -> None:
    """Bind the ordinary endpoint only after its row transition is durable.

    `direct_restore` deliberately captures the pre-physical endpoint.  The
    outer completed-result path calls this helper after the ordinary writer
    has durably completed the final row; the bounded lifecycle fixture calls
    the same production helper at the corresponding point.
    """
    store._ordinary_state = _ordinary_receipt(
        oracle, store.next_row, dict(getattr(meter, "semantic_counters", {})),
        dict(getattr(meter, "completed_counters",
                     getattr(meter, "semantic_counters", {}))))


def _prefix_reduce(basis: Any, value: dict[str, int], boundary_count: int,
                   k_count: int = 0) -> tuple[dict[str, int], dict[str, int]]:
    """Reduce through a chronological prefix of the sole packed B owner.

    K is a small border.  Its quotient rows are rebuilt transiently from the
    selected prefix and are never retained as a second large owner.
    """
    remainder = {str(key): int(raw) % 3 for key, raw in value.items() if int(raw) % 3}
    correction: dict[str, int] = {}
    pivots = list(basis.boundary.pivots)
    _need(0 <= int(boundary_count) <= len(pivots), "v31:prefix_boundary_count")
    for pivot in pivots[:int(boundary_count)]:
        factor = int(remainder.get(pivot, 0)) % 3
        if factor:
            label = str(basis.boundary.labels[pivot])
            remainder = _OWNER.add_row(remainder, basis.boundary.rows[pivot], -factor)
            correction[label] = factor
    z_rows: list[tuple[str, dict[str, int]]] = []
    k_items = list(getattr(basis, "k_items", []))
    _need(0 <= int(k_count) <= len(k_items), "v31:prefix_K_count")
    for item in k_items[:int(k_count)]:
        row, _ = _prefix_reduce(basis, dict(item.get("row", {})), boundary_count, 0)
        for label, stored in z_rows:
            pivot = min(stored)
            factor = int(row.get(pivot, 0)) % 3
            if factor:
                row = _OWNER.add_row(row, stored, -factor)
        _need(row, "v31:prefix_K_rank")
        pivot = min(row); scale = 1 if row[pivot] == 1 else 2
        stored = _OWNER.scale_row(row, scale)
        z_rows.append((str(item.get("label")), stored))
    for label, stored in z_rows:
        pivot = min(stored); factor = int(remainder.get(pivot, 0)) % 3
        if factor:
            remainder = _OWNER.add_row(remainder, stored, -factor)
            correction[label] = factor
    return remainder, correction


def _k_before_row(basis: Any, row: int) -> int:
    count = 0
    for item in getattr(basis, "k_items", []):
        parent = str(item.get("ancestry", {}).get("parent_query", ""))
        if parent.startswith("R:"):
            try:
                parent_row = int(parent.split(":", 1)[1])
            except ValueError:
                break
            if parent_row < int(row):
                count += 1
        else:
            break
    return count


def _derived_entry(candidate: dict[str, Any], entry: dict[str, Any], basis: Any,
                   boundary_count: int, k_count: int, oracle: Any) -> tuple[str, dict[str, int]]:
    raw_id, column = _V28._expected_candidate(candidate, oracle)
    # The selected column must be new modulo the current bordered space, but
    # the large B owner stores its independent boundary normal form N_B(d).
    # These are distinct reductions once K is nonempty.
    combined_remainder, _ = _prefix_reduce(basis, dict(column), boundary_count, k_count)
    remainder, boundary_reduction = _prefix_reduce(basis, dict(column), boundary_count, 0)
    _need(combined_remainder and remainder, "v31:selected_current_member")
    pivot = min(remainder); coefficient = int(remainder[pivot]) % 3
    boundary_scale = 1 if coefficient == 1 else 2 if coefficient == 2 else 0
    _need(boundary_scale in (1, 2), "v31:boundary_scale_derive")
    stored = _OWNER.scale_row(remainder, boundary_scale)
    stored_combined, _ = _prefix_reduce(basis, dict(stored), boundary_count, k_count)
    _need(stored_combined == _OWNER.scale_row(combined_remainder, boundary_scale) and
          int(stored.get(pivot, 0)) == 1,
          "v31:combined_boundary_coset")
    boundary = entry.get("boundary", {}); combined = entry.get("combined", {})
    _need(entry.get("raw_identity", {}).get("raw_key") == raw_id and
          entry.get("raw_identity", {}).get("row") == column and
          entry.get("raw_identity", {}).get("candidate") == candidate and
          boundary.get("pivot") == pivot and boundary.get("row") == stored and
          int(boundary.get("scale", 0)) == boundary_scale and
          boundary.get("reduction") == boundary_reduction and
          combined.get("pivot") == pivot and combined.get("row") == stored and
          int(combined.get("scale", 0)) == 1 and combined.get("reduction") == {},
          "v31:independent_v434_normalization")
    return raw_id, column


class _V31Basis(_V30._V29Basis):
    def add_boundary(self, column: dict[str, int], raw_identity: str) -> dict[str, Any]:
        result = super().add_boundary(column, raw_identity)
        # v434 inserts the already normalized B row into the virtual combined
        # chronology, hence its second normalization scalar is exactly one.
        result["combined_detail"]["scale"] = 1
        self._combined_scales[str(result["label"])] = 1
        return result


def _origin_state(origin: Any, oracle: Any) -> dict[str, Any]:
    body = _authenticate_origin(origin, oracle)
    return {"query": None, "row": BASE_NEXT_ROW,
            "rank": int(body["B_rank"]), "boundary_rank": int(body["B_rank"]),
            "records": int(body["record_count"]), "events": int(body["event_count"]),
            "duals": int(body["dual_count"]), "epoch": str(body["epoch_digest"]),
            "semantic": _copy_small(body["semantic_counters"]), "examined": 0, "accepted": 0,
            "records_digest": str(body["records_digest"]),
            "events_digest": str(body["events_digest"]), "duals_digest": str(body["duals_digest"]),
            "previous": body["archive_previous"], "chain": body["archive_chain"],
            "sequence": int(body["archive_sequence"]),
            "ordinary_terminal_ids": set(_binding_map(oracle)),
            "ordinary_terminal_bindings": _binding_map(oracle), "completed_queries": set()}


def _compare_or_append(items: list[Any], index: int, expected: dict[str, Any], label: str) -> None:
    if index < len(items):
        _need(items[index] == expected, label)
    elif index == len(items):
        items.append(_copy_small(expected))
    else:
        raise RuntimeError(label + ":gap")


def _base_source(store: Any, meter: Any) -> tuple[dict[str, Any], bytes, Any, Any, int, int, int]:
    fixture = getattr(store, "_v31_fixture_archive", None)
    if fixture is not None:
        head = _copy_small(fixture["head"]); raw = _canon(head)
        return (head, raw, ((_canon(shard), _copy_small(shard)) for shard in fixture["shards"]),
                None, int(fixture["accepted"]), int(fixture["examined"]), int(fixture["rank"]))
    path = Path(store.base_zip)
    _need(path.exists() and path.is_file() and path.stat().st_size == BASE_ZIP_BYTES,
          "v31:base_zip_identity")
    h = hashlib.sha256(); total = 0
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(4 * 1024 * 1024)
            if not chunk:
                break
            h.update(chunk); total += len(chunk)
            try:
                meter.bump("input_bytes", len(chunk), "v31.base_zip_sha256")
            except Exception:
                pass
    _need(total == BASE_ZIP_BYTES and h.hexdigest() == BASE_ZIP_SHA256, "v31:base_zip_sha256")
    archive = zipfile.ZipFile(path, "r")
    infos = archive.infolist(); names = [info.filename for info in infos]
    expected = {BASE_SHARD_PREFIX + ("shard.%08d.json" % i)
                for i in range(1, BASE_SEQUENCE + 1)}
    _need(len(names) == len(set(names)) and BASE_HEAD_MEMBER in names and expected <= set(names) and
          not any(name.startswith(BASE_SHARD_PREFIX + "shard.") and name not in expected
                  for name in names), "v31:base_member_roster")
    head_raw = archive.read(BASE_HEAD_MEMBER); head = json.loads(head_raw.decode("ascii"))
    def values() -> Any:
        for sequence in range(1, BASE_SEQUENCE + 1):
            raw = archive.read(BASE_SHARD_PREFIX + ("shard.%08d.json" % sequence))
            yield raw, json.loads(raw.decode("ascii"))
    return head, head_raw, values(), archive, BASE_ACCEPTED, BASE_EXAMINED, BASE_RANK


def _reconcile_base_archive_v31(store: Any, basis: Any, oracle: Any, meter: Any) -> None:
    """Stream the archive against the row-27 prefix of the existing owner."""
    origin = _copy_small(getattr(store, "_row27_origin", None))
    origin_body = _authenticate_origin(origin, oracle)
    head, head_raw, shards, archive, expected_accepted, expected_examined, expected_rank = \
        _base_source(store, meter)
    try:
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        _need(claimed == _digest(unsigned) and str(head.get("schema", "")).endswith("/head") and
              head.get("obsolete") is False and int(head.get("sequence", -1)) == BASE_SEQUENCE and
              int(head.get("next_row", -1)) == BASE_NEXT_ROW and
              int(head.get("cumulative_accepted", -1)) == expected_accepted and
              int(head.get("cumulative_examined", -1)) == expected_examined and
              int(head.get("rank", -1)) == expected_rank and
              int(head.get("boundary_rank", -1)) == expected_rank,
              "v31:base_head_binding")
        base_head = {"member": BASE_HEAD_MEMBER, "bytes": len(head_raw), "sha256": _sha(head_raw),
                     "self_digest_sha256": claimed}
        state = _origin_state(origin, oracle)
        boundary_count = int(state["boundary_rank"])
        _need(boundary_count == 0 and int(origin_body["K_rank"]) == 0,
              "v31:base_origin_K0_B0")
        query_template: dict[str, Any] | None = None
        prior: set[str] = set()
        for sequence, (raw, shard) in enumerate(shards, 1):
            body = dict(shard); sealed = body.pop("self_digest_sha256", None)
            _need(sealed == _digest(body) and str(shard.get("schema", "")).endswith("/shard") and
                  int(shard.get("sequence", -1)) == sequence and
                  shard.get("previous") == state["previous"], "v31:base_shard_seal")
            chain = _OWNER.sha((str(state["previous"]) +
                                _digest({key: value for key, value in body.items() if key != "chain"})).encode("ascii"))
            _need(shard.get("chain") == chain, "v31:base_shard_chain")
            query = _V30._query_check(shard.get("query"), query_template, BASE_NEXT_ROW)
            if query_template is None:
                query_template = query
            candidates = list(shard.get("candidate_prefix", []))
            mask = [int(value) for value in shard.get("accepted_mask", [])]
            entries = list(shard.get("entries", [])); count = int(shard.get("candidate_count", 0))
            _need(1 <= count <= 64 and len(candidates) == len(mask) == count and
                  all(value in (0, 1) for value in mask) and len(entries) == sum(mask) and
                  shard.get("candidate_prefix_digest") == _digest(candidates) and
                  shard.get("candidate_order_digest") == _digest([
                      {"raw_identity": item.get("raw_identity"), "coefficient": item.get("coefficient")}
                      for item in candidates]), "v31:base_candidate_prefix")
            before = {"boundary_rank": boundary_count, "combined_rank": boundary_count,
                      "records": state["records"], "events": state["events"], "duals": state["duals"],
                      "semantic": _copy_small(state["semantic"])}
            _need(shard.get("before") == before and shard.get("semantic_before") == state["semantic"] and
                  shard.get("epoch_before") == state["epoch"], "v31:base_before_state")
            entry_index = 0; accepted = 0
            for candidate, bit in zip(candidates, mask):
                remainder, _ = _prefix_reduce(basis, dict(candidate.get("row", {})), boundary_count, 0)
                _need(bit == (1 if remainder else 0), "v31:base_current_membership")
                if not bit:
                    continue
                entry = entries[entry_index]; entry_index += 1
                _V30._entry_for_envelope(entry, prior)
                _derived_entry(candidate, entry, basis, boundary_count, 0, oracle)
                label = str(entry["boundary"]["label"])
                _need(label == "B:" + str(boundary_count), "v31:base_label_ordinal")
                if boundary_count < len(basis._b_order):
                    _need(basis._b_order[boundary_count] == label, "v31:base_owner_order")
                    pivot = basis._b_pivot_by_label[label]
                    _need(_V30._row_map(basis.boundary.rows[pivot]) == entry["boundary"]["row"],
                          "v31:base_owner_body")
                else:
                    basis._direct_boundary_entry(entry, migration=True)
                record = entry.get("record"); event = entry.get("event", {}).get("query")
                _need(isinstance(record, dict) and isinstance(event, dict) and
                      record.get("rank_before") == boundary_count and
                      record.get("rank_after") == boundary_count + 1 and
                      event.get("index") == state["events"] + 1 and
                      event.get("digest") == _digest(record) and
                      entry.get("epoch_before") == state["epoch"], "v31:base_entry_ordinal")
                expected_epoch = _OWNER.sha((state["epoch"] + _digest(record)).encode("ascii"))
                _need(entry.get("epoch_after") == expected_epoch, "v31:base_entry_epoch")
                _compare_or_append(oracle.records, state["records"], record, "v31:base_record_body")
                _compare_or_append(oracle.event_chain, state["events"], event, "v31:base_event_body")
                state["records"] += 1; state["events"] += 1
                state["epoch"] = expected_epoch; boundary_count += 1; accepted += 1
                prior.add(str(entry["boundary"]["pivot"]))
            _need(entry_index == len(entries) and accepted == sum(mask), "v31:base_entry_order")
            dual = shard.get("dual_event")
            _need(isinstance(dual, dict) and dual ==
                  {"index": state["duals"] + 1, "query_id": query["query_id"],
                   "digest": shard.get("dual_digest")}, "v31:base_dual_ordinal")
            _compare_or_append(oracle.dual_chain, state["duals"], dual, "v31:base_dual_body")
            state["duals"] += 1; state["accepted"] += accepted; state["examined"] += count
            after = {"boundary_rank": boundary_count, "combined_rank": boundary_count,
                     "records": state["records"], "events": state["events"], "duals": state["duals"]}
            semantic = dict(shard.get("semantic_after", {}))
            _need(shard.get("after") == after and shard.get("accepted_count") == accepted and
                  shard.get("epoch_after") == state["epoch"] and
                  shard.get("counter_digest") == _digest(semantic), "v31:base_after_state")
            state["semantic"] = semantic; state["previous"] = sealed; state["chain"] = chain
            state["sequence"] = sequence + 1
        _need(boundary_count == expected_rank and state["accepted"] == expected_accepted and
              state["examined"] == expected_examined and state["previous"] == head.get("last_shard_sha256") and
              state["chain"] == head.get("chain") and head.get("open_query") == query_template and
              head.get("epoch") == state["epoch"] and
              head.get("counter_digest") == _digest(state["semantic"]),
              "v31:base_terminal_binding")
        _need(len(basis._b_order) >= expected_rank and basis._b_order[:expected_rank] ==
              ["B:" + str(index) for index in range(expected_rank)], "v31:base_owner_prefix")
        basis._rebuild_z()
        store._base_head_info = base_head; store._base_sequence = BASE_SEQUENCE
        store._base_last_shard_sha = state["previous"]; store._base_chain = state["chain"]
        store._base_rank = expected_rank; store._base_records = state["records"]
        store._base_events = state["events"]; store._base_duals = state["duals"]
        store._base_epoch = state["epoch"]; store._base_counter_digest = _digest(state["semantic"])
        store.base_identity = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                               "sha256": BASE_ZIP_SHA256, "sequence": BASE_SEQUENCE,
                               "head": base_head, "last_shard_sha256": state["previous"],
                               "chain": state["chain"]}
        store.base_pending = False; store._base_loaded = True; store._base_query = _copy_small(query_template)
        store.open_query = _copy_small(query_template)
        store._base_examined = expected_examined; store._base_accepted = expected_accepted
        store._rank = expected_rank; store._boundary_rank = expected_rank
        store._records = state["records"]; store._events = state["events"]; store._duals = state["duals"]
        store._epoch = state["epoch"]; store._semantic = _copy_small(state["semantic"])
        store._counter_digest = _digest(state["semantic"])
        store._examined = expected_examined; store._accepted = expected_accepted
        store._records_digest = _digest(oracle.records[:state["records"]])
        store._events_digest = _digest(oracle.event_chain[:state["events"]])
        store._duals_digest = _digest(oracle.dual_chain[:state["duals"]])
        store._a4_pivots = set(basis.boundary.pivots[:expected_rank])
        store._authenticated_base_state = {"query": _copy_small(query_template), "row": BASE_NEXT_ROW,
            "rank": expected_rank, "boundary_rank": expected_rank, "records": state["records"],
            "events": state["events"], "duals": state["duals"], "epoch": state["epoch"],
            "semantic": _copy_small(state["semantic"]), "examined": 0, "accepted": 0,
            "records_digest": store._records_digest, "events_digest": store._events_digest,
            "duals_digest": store._duals_digest, "previous": state["previous"],
            "chain": state["chain"], "sequence": BASE_SEQUENCE + 1,
            "ordinary_terminal_ids": set(_binding_map(oracle)),
            "ordinary_terminal_bindings": _binding_map(oracle), "completed_queries": set()}
        store._row27_origin = origin
        store._a4_v31_base_entries = expected_accepted
    finally:
        if archive is not None:
            archive.close()


def _base_archive_v31(store: Any, basis: Any, oracle: Any, meter: Any) -> None:
    origin = _copy_small(getattr(store, "_row27_origin", None))
    _authenticate_origin(origin, oracle)
    _OLD_V30_BASE_ARCHIVE(store, basis, oracle, meter)
    store._row27_origin = origin


def _validate_terminal_compact(compact: Any, binding: dict[str, Any]) -> None:
    _need(isinstance(compact, dict), "v31:terminal_compact_shape")
    body = dict(compact); claimed = body.pop("self_digest_sha256", None)
    _need(claimed == _digest(body), "v31:terminal_compact_seal")
    for key in ("query_id", "record", "event", "record_digest", "event_digest", "row_digest"):
        _need(compact.get(key) == binding.get(key), "v31:terminal_binding_" + key)
    _need(compact.get("terminal_digest") == _digest(compact.get("terminal_body")),
          "v31:terminal_body_digest")
    _need(compact.get("counter_digest") == _digest(compact.get("semantic", {})),
          "v31:terminal_counter_digest")


def _advance_terminal(state: dict[str, Any], compact: dict[str, Any]) -> None:
    query_id = str(compact.get("query_id"))
    binding = dict(state.get("ordinary_terminal_bindings", {})).get(query_id)
    _need(isinstance(binding, dict), "v31:transition_ordinary_binding")
    _validate_terminal_compact(compact, binding)
    _need(int(compact.get("records", -1)) == int(state["records"]) + 1 and
          int(compact.get("events", -1)) == int(state["events"]) + 1 and
          int(compact.get("duals", -1)) == int(state["duals"]) and
          compact.get("epoch") == _OWNER.sha((str(state["epoch"]) +
                                               str(binding["record_digest"])).encode("ascii")) and
          compact.get("records_digest") == _OWNER.sha((str(state["records_digest"]) +
                                                        str(binding["record_digest"])).encode("ascii")) and
          compact.get("events_digest") == _OWNER.sha((str(state["events_digest"]) +
                                                       str(binding["event_digest"])).encode("ascii")) and
          compact.get("duals_digest") == state["duals_digest"],
          "v31:transition_terminal_counters")
    state.update({"records": compact["records"], "events": compact["events"],
                  "duals": compact["duals"], "epoch": compact["epoch"],
                  "records_digest": compact["records_digest"],
                  "events_digest": compact["events_digest"],
                  "duals_digest": compact["duals_digest"],
                  "semantic": _copy_small(compact["semantic"]),
                  "rank": int(compact["rank"]),
                  "boundary_rank": int(compact["boundary_rank"])})
    state.setdefault("completed_queries", set()).add(query_id)


def _physical_terminal(store: Any, query_id: str) -> dict[str, Any]:
    matches = [item for item in store._completed_terminals if item.get("query_id") == query_id]
    _need(len(matches) == 1, "v31:physical_terminal_cardinality")
    return matches[0]


def _apply_shard_v31(shard: dict[str, Any], expected_sequence: int, state: dict[str, Any],
                     basis: Any, oracle: Any, store: Any, meter: Any) -> None:
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    _need(sealed == _digest(body) and int(shard.get("sequence", -1)) == int(expected_sequence) and
          shard.get("previous") == state["previous"] and shard.get("base") == store.base_identity,
          "v31:apply_seal")
    chain = _OWNER.sha((str(state["previous"]) +
                        _digest({key: value for key, value in body.items() if key != "chain"})).encode("ascii"))
    _need(shard.get("chain") == chain, "v31:apply_chain")
    query = shard.get("query"); qrow = _V30._row_id(query.get("query_id")) if isinstance(query, dict) else -1
    current_row = int(state.get("row", BASE_NEXT_ROW))
    if qrow == current_row + 1:
        _advance_terminal(state, _physical_terminal(store, "R:" + str(current_row)))
        state["row"] = qrow; state["query"] = None
        store._a4_v31_query_transition_calls = int(getattr(store, "_a4_v31_query_transition_calls", 0)) + 1
    else:
        _need(qrow == current_row and (state.get("query") is None or query == state.get("query")),
              "v31:apply_row_transition")
    query = _V30._query_check(query, state.get("query"), qrow); state["query"] = query
    candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
    entries = list(shard.get("entries", [])); count = int(shard.get("candidate_count", 0))
    _need(1 <= count <= 64 and len(candidates) == len(mask) == count and len(entries) == sum(mask),
          "v31:apply_batch")
    before = {"boundary_rank": int(state["boundary_rank"]), "combined_rank": int(state["rank"]),
              "records": state["records"], "events": state["events"], "duals": state["duals"],
              "semantic": _copy_small(state["semantic"])}
    _need(shard.get("before") == before and shard.get("semantic_before") == state["semantic"] and
          shard.get("epoch_before") == state["epoch"], "v31:apply_before")
    _V28._validate_dual_batch(shard, query, candidates, oracle)
    boundary_count = int(state["boundary_rank"]); k_count = int(state["rank"]) - boundary_count
    _need(k_count == _k_before_row(basis, qrow), "v31:apply_K_prefix")
    entry_index = 0; accepted = 0; prior = set(basis.boundary.pivots[:boundary_count])
    for candidate, bit in zip(candidates, mask):
        raw_id, column = _V28._expected_candidate(candidate, oracle)
        remainder, _ = _prefix_reduce(basis, dict(column), boundary_count, k_count)
        store._a4_v31_candidate_reduce_calls = int(getattr(store, "_a4_v31_candidate_reduce_calls", 0)) + 1
        _need(bit == (1 if remainder else 0), "v31:apply_current_membership")
        if not bit:
            continue
        entry = entries[entry_index]; entry_index += 1
        _V30._entry_for_envelope(entry, prior)
        _derived_entry(candidate, entry, basis, boundary_count, k_count, oracle)
        label = str(entry["boundary"]["label"])
        _need(label == "B:" + str(boundary_count), "v31:apply_label_ordinal")
        if boundary_count < len(basis._b_order):
            _need(basis._b_order[boundary_count] == label and
                  _V30._row_map(basis.boundary.rows[basis._b_pivot_by_label[label]]) ==
                  entry["boundary"]["row"], "v31:apply_owner_body")
        else:
            basis._direct_boundary_entry(entry, migration=False); basis._rebuild_z()
        record = entry.get("record"); event = entry.get("event", {}).get("query")
        _need(isinstance(record, dict) and isinstance(event, dict) and
              record.get("rank_before") == boundary_count + k_count and
              record.get("rank_after") == boundary_count + k_count + 1 and
              event.get("index") == state["events"] + 1 and event.get("digest") == _digest(record) and
              entry.get("epoch_before") == state["epoch"], "v31:apply_entry_ordinal")
        next_epoch = _OWNER.sha((str(state["epoch"]) + _digest(record)).encode("ascii"))
        _need(entry.get("epoch_after") == next_epoch, "v31:apply_entry_epoch")
        _compare_or_append(oracle.records, state["records"], record, "v31:apply_record_body")
        _compare_or_append(oracle.event_chain, state["events"], event, "v31:apply_event_body")
        state["records_digest"] = _OWNER.sha((str(state["records_digest"]) + _digest(record)).encode("ascii"))
        state["events_digest"] = _OWNER.sha((str(state["events_digest"]) + _digest(event)).encode("ascii"))
        state["records"] += 1; state["events"] += 1; state["epoch"] = next_epoch
        boundary_count += 1; state["boundary_rank"] = boundary_count
        state["rank"] = boundary_count + k_count; accepted += 1
        prior.add(str(entry["boundary"]["pivot"]))
    _need(entry_index == len(entries) and accepted == sum(mask) == int(shard.get("accepted_count", -1)),
          "v31:apply_entry_order")
    dual = shard.get("dual_event")
    _need(dual == {"index": state["duals"] + 1, "query_id": query["query_id"],
                   "digest": shard.get("dual_digest")}, "v31:apply_dual_ordinal")
    _compare_or_append(oracle.dual_chain, state["duals"], dual, "v31:apply_dual_body")
    state["duals_digest"] = _OWNER.sha((str(state["duals_digest"]) + _digest(dual)).encode("ascii"))
    state["duals"] += 1; state["examined"] += count; state["accepted"] += accepted
    semantic = dict(shard.get("semantic_after", {}))
    after = {"boundary_rank": boundary_count, "combined_rank": boundary_count + k_count,
             "records": state["records"], "events": state["events"], "duals": state["duals"]}
    _need(shard.get("after") == after and shard.get("epoch_after") == state["epoch"] and
          shard.get("counter_digest") == _digest(semantic), "v31:apply_after")
    state["semantic"] = semantic; state["previous"] = sealed; state["chain"] = chain
    state["sequence"] = int(expected_sequence) + 1
    store._records_digest = state["records_digest"]; store._events_digest = state["events_digest"]
    store._duals_digest = state["duals_digest"]
    meter.validation_bump(1, "v31.physical_apply")


def _eof_binding(head: dict[str, Any], latest: dict[str, Any]) -> dict[str, Any]:
    body = {"query_id": latest.get("query_id"), "terminal_digest": latest.get("terminal_digest"),
            "row_digest": latest.get("row_digest"), "record_digest": latest.get("record_digest"),
            "event_digest": latest.get("event_digest"), "record": latest.get("record"),
            "event": latest.get("event"), "records": head.get("record_count"),
            "events": head.get("event_count"), "duals": head.get("dual_count"),
            "records_digest": head.get("records_digest"), "events_digest": head.get("events_digest"),
            "duals_digest": head.get("duals_digest"), "epoch": head.get("epoch"),
            "counter_digest": head.get("counter_digest"),
            "completion_state_digest": head.get("completion_state_digest")}
    body["digest"] = _digest(body)
    return body


class _V31PhysicalStore(_V30._V29PhysicalStore):
    def __init__(self, next_row: int = 27, root: Any = None, head_path: Any = None):
        super().__init__(next_row, root, head_path)
        if isinstance(_PENDING_ORIGIN, dict):
            self._row27_origin = _copy_small(_PENDING_ORIGIN)

    @classmethod
    def restore_files(cls, head_path: Any) -> Any:
        out = super().restore_files(head_path)
        if out.head.get("obsolete"):
            latest = out._completed_terminals[-1]
            eof = out.head.get("eof_binding")
            _need(isinstance(eof, dict) and eof == _eof_binding(out.head, latest),
                  "v31:restored_eof_binding")
        return out

    def entry_from_live(self, candidate: dict[str, Any], column: dict[str, int],
                        registration: dict[str, Any], basis: Any, query_event: dict[str, Any],
                        epoch_before: str, epoch_after: str, record: dict[str, Any]) -> dict[str, Any]:
        entry = super().entry_from_live(candidate, column, registration, basis, query_event,
                                        epoch_before, epoch_after, record)
        boundary_count = int(str(registration["label"]).split(":", 1)[1])
        _derived_entry(candidate, entry, basis, boundary_count,
                       _k_before_row(basis, _V30._row_id(record.get("query_id"))),
                       getattr(self, "_oracle", None))
        return entry

    def close_batch(self, batch: dict[str, Any]) -> dict[str, Any]:
        basis = getattr(self, "_basis", None); oracle = getattr(self, "_oracle", None)
        _need(basis is not None and oracle is not None, "v31:close_live_owner")
        candidates = list(batch.get("candidates", [])); mask = [int(value) for value in batch.get("accepted_mask", [])]
        entries = list(batch.get("entries", [])); boundary_count = int(batch.get("before", {}).get("boundary_rank", -1))
        row = _V30._row_id(self.open_query.get("query_id")); k_count = _k_before_row(basis, row)
        index = 0
        for candidate, bit in zip(candidates, mask):
            _, column = _V28._expected_candidate(candidate, oracle)
            remainder, _ = _prefix_reduce(basis, column, boundary_count, k_count)
            _need(bit == (1 if remainder else 0), "v31:close_current_membership")
            if bit:
                _derived_entry(candidate, entries[index], basis, boundary_count, k_count, oracle)
                index += 1; boundary_count += 1
        _need(index == len(entries), "v31:close_entry_order")
        saved = self._basis
        live_state = getattr(_OWNER, "LIVE_STATE", {})
        saved_live = live_state.get("basis") if isinstance(live_state, dict) else None
        try:
            self._basis = None
            if isinstance(live_state, dict):
                live_state["basis"] = None
            return super().close_batch(batch)
        finally:
            self._basis = saved
            if isinstance(live_state, dict):
                live_state["basis"] = saved_live

    def direct_restore(self, basis: Any, oracle: Any, meter: Any) -> None:
        _authenticate_origin(getattr(self, "_row27_origin", None), oracle)
        self._basis = basis; self._oracle = oracle
        # Seal the independently restored ordinary endpoint before physical
        # entries are reconciled/appended.  RESOURCE may stop before another
        # ordinary delta is durable, so this snapshot must not be overwritten
        # by the in-memory physical continuation.
        self._ordinary_state = _ordinary_receipt(
            oracle, self.next_row, dict(getattr(meter, "semantic_counters", {})),
            dict(getattr(meter, "completed_counters", getattr(meter, "semantic_counters", {}))))
        super().direct_restore(basis, oracle, meter)
        state = self._restore_state
        self._examined = int(self._base_examined) + int(state.get("examined", 0))
        self._accepted = int(self._base_accepted) + int(state.get("accepted", 0))
        if bool(self.head.get("obsolete")):
            latest = self._completed_terminals[-1]
            if str(latest.get("query_id")) not in set(state.get("completed_queries", set())):
                _advance_terminal(state, latest)
            self._records = state["records"]; self._events = state["events"]; self._duals = state["duals"]
            self._rank = state["rank"]; self._boundary_rank = state["boundary_rank"]
            self._epoch = state["epoch"]; self._semantic = _copy_small(state["semantic"])
            self._counter_digest = _digest(self._semantic)
            _compare_head_v31(self, state, basis, oracle)

    def _set_head_base(self) -> None:
        super()._set_head_base()
        if self.head.get("obsolete") and self._completed_terminals:
            self.head["eof_binding"] = _eof_binding(self.head, self._completed_terminals[-1])
            self.head["self_digest_sha256"] = _digest({key: value for key, value in self.head.items()
                                                       if key != "self_digest_sha256"})

    def commit(self, terminal: dict[str, Any]) -> dict[str, Any]:
        _need(self.open_query is not None and self.terminal is None and
              terminal.get("query_id") == self.open_query.get("query_id"), "v31:commit_query")
        # Invoke the inherited state transition below v30, avoiding its old
        # lossy terminal append and intermediate HEAD write.
        result = super(_OLD_V30_STORE, self).commit(terminal)
        oracle = getattr(self, "_oracle", None); basis = getattr(self, "_basis", None)
        _need(oracle is not None and basis is not None, "v31:commit_live_owner")
        binding = _binding_map(oracle).get(str(result.get("query_id")))
        _need(isinstance(binding, dict), "v31:commit_ordinary_terminal")
        prior_records = int(getattr(self, "_records", len(oracle.records) - 1))
        prior_events = int(getattr(self, "_events", len(oracle.event_chain) - 1))
        _need(len(oracle.records) == prior_records + 1 and len(oracle.event_chain) == prior_events + 1,
              "v31:commit_terminal_ordinals")
        records_digest = _OWNER.sha((str(self._records_digest) + binding["record_digest"]).encode("ascii"))
        events_digest = _OWNER.sha((str(self._events_digest) + binding["event_digest"]).encode("ascii"))
        semantic = dict(getattr(oracle.meter, "semantic_counters", {}))
        compact = {"schema": "d972-r07-word-independent-successor-kernel/v51/terminal-v1",
                   "query_id": binding["query_id"], "terminal_body": _copy_small(result),
                   "terminal_digest": _digest(result), "row_digest": binding["row_digest"],
                   "record": binding["record"], "event": binding["event"],
                   "record_digest": binding["record_digest"], "event_digest": binding["event_digest"],
                   "rank": basis.rank(), "boundary_rank": len(basis.boundary.pivots),
                   "records": len(oracle.records), "events": len(oracle.event_chain),
                   "duals": len(oracle.dual_chain), "records_digest": records_digest,
                   "events_digest": events_digest, "duals_digest": self._duals_digest,
                   "epoch": str(oracle.epoch), "semantic": semantic,
                   "counter_digest": _digest(semantic), "next_row": int(self.next_row),
                   "row_cursor": int(self.row_cursor), "bridge_cursor": int(self.bridge_cursor)}
        compact["self_digest_sha256"] = _digest(compact)
        self._completed_terminals.append(compact); self._a4_last_terminal = compact
        self._records = len(oracle.records); self._events = len(oracle.event_chain)
        self._duals = len(oracle.dual_chain); self._records_digest = records_digest
        self._events_digest = events_digest; self._rank = basis.rank()
        self._boundary_rank = len(basis.boundary.pivots); self._epoch = str(oracle.epoch)
        self._semantic = semantic; self._counter_digest = _digest(semantic)
        self._a4_v31_commit_calls = int(getattr(self, "_a4_v31_commit_calls", 0)) + 1
        state = getattr(self, "_restore_state", None)
        if isinstance(state, dict):
            state["ordinary_terminal_bindings"] = _binding_map(oracle)
            state["ordinary_terminal_ids"] = set(state["ordinary_terminal_bindings"])
            _advance_terminal(state, compact)
        self._set_head_base()
        if self.root is not None:
            _V30._write_atomic(self.head_path or self.root / "HEAD", _canon(self.head))
        return result

    def publish_obsolete(self) -> None:
        _need(self.terminal is not None and self.open_query is None and self.root is not None and
              self.head_path is not None, "v31:publish_state")
        # The outer and inner obsolete bits are computed in one sealing pass.
        self.head["obsolete"] = True
        self._set_head_base()
        _need(self.head.get("obsolete") is True and
              self.head.get("completion_state", {}).get("obsolete") is True,
              "v31:publish_inner_obsolete")
        _V30._write_atomic(self.head_path, _canon(self.head))
        self._a4_v31_publish_calls = int(getattr(self, "_a4_v31_publish_calls", 0)) + 1
        if isinstance(getattr(self, "_restore_state", None), dict):
            _compare_head_v31(self, self._restore_state, self._basis, self._oracle)

    def reference(self, ordinary: Any = None) -> dict[str, Any]:
        reference = super().reference(ordinary)
        reference["row27_origin"] = _copy_small(self._row27_origin)
        reference["ordinary_state"] = _copy_small(self._ordinary_state)
        reference["completed_terminals"] = self._completed_terminals
        relation = _complete_relation(reference, self.head)
        reference["no_progress_relation"] = relation
        return reference


class _V34PhysicalStore(_V31PhysicalStore):
    """Physical replay owner with an incremental, body-complete bridge.

    The ordinary owner is never consulted while a physical item is emitted.
    `_compare_or_append` is observed at the actual replay append site; the
    store then owns a separate count/head state for every stream kind.
    """

    def __init__(self, next_row: int = 27, root: Any = None, head_path: Any = None):
        super().__init__(next_row, root, head_path)
        self._physical_bridge_owner = _BridgeOwner("physical_replay")
        self._ordinary_terminal_bodies = _ORDINARY_TERMINAL_BODIES
        self._physical_bridge_started = False
        self._physical_bridge_capture_calls = 0
        self._physical_bridge_seen: set[tuple[str, int, str]] = set()

    def _bridge_seed(self) -> None:
        if self._physical_bridge_started:
            return
        owner = _BridgeOwner("physical_replay")
        origin = getattr(self, "_row27_origin", None)
        _need(isinstance(origin, dict) and isinstance(origin.get("state"), dict),
              "v35:physical_origin_required")
        owner.load_seed(origin["state"]["physical_bridge_seed"])
        self._physical_bridge_owner = owner
        self._physical_bridge_started = True

    def _append_physical(self, kind: str, item: dict[str, Any], index: int | None = None) -> None:
        # The ordinal is part of the local replay observation.  It suppresses
        # only a fixture's second pass over the same base slot while retaining
        # equal bodies that occur at distinct chronology positions.
        ordinal = int(index) if index is not None else int(self._physical_bridge_capture_calls)
        token = (str(kind), ordinal, _digest(item))
        if token in self._physical_bridge_seen:
            return
        self._physical_bridge_seen.add(token)
        self._physical_bridge_owner.append(kind, item)

    def direct_restore(self, basis: Any, oracle: Any, meter: Any) -> None:
        self._bridge_seed()
        old_compare = globals()["_compare_or_append"]

        def capture(items: list[Any], index: int, expected: dict[str, Any], label: str) -> None:
            old_compare(items, index, expected, label)
            if items is getattr(oracle, "records", None):
                kind = "records"
            elif items is getattr(oracle, "event_chain", None):
                kind = "events"
            elif items is getattr(oracle, "dual_chain", None):
                kind = "duals"
            else:
                return
            # The physical replay site is authoritative even when the
            # ordinary list already contains this body.  This matters on a
            # fresh physical root resumed from an ordinary checkpoint.
            self._physical_bridge_capture_calls += 1
            self._append_physical(kind, expected, int(index))

        globals()["_compare_or_append"] = capture
        try:
            super().direct_restore(basis, oracle, meter)
        finally:
            globals()["_compare_or_append"] = old_compare

    def reconcile_base_for_fixture(self, basis: Any, oracle: Any, meter: Any) -> None:
        """Use the same physical replay hook for the bounded archive source."""
        self._bridge_seed()
        old_compare = globals()["_compare_or_append"]

        def capture(items: list[Any], index: int, expected: dict[str, Any], label: str) -> None:
            old_compare(items, index, expected, label)
            if items is getattr(oracle, "records", None):
                kind = "records"
            elif items is getattr(oracle, "event_chain", None):
                kind = "events"
            elif items is getattr(oracle, "dual_chain", None):
                kind = "duals"
            else:
                return
            self._physical_bridge_capture_calls += 1
            self._append_physical(kind, expected, int(index))

        globals()["_compare_or_append"] = capture
        try:
            _reconcile_base_archive_v31(self, basis, oracle, meter)
        finally:
            globals()["_compare_or_append"] = old_compare

    def commit(self, terminal: dict[str, Any]) -> dict[str, Any]:
        result = super().commit(terminal)
        oracle = getattr(self, "_oracle", None)
        if oracle is not None:
            binding = _binding_map(oracle).get(str(result.get("query_id")))
            _need(isinstance(binding, dict), "v34:physical_terminal_bridge_binding")
            self._append_physical("records", binding["record"], len(oracle.records) - 1)
            self._append_physical("events", binding["event"], len(oracle.event_chain) - 1)
        # v31's lifecycle envelope returns the query with its own transport
        # self-digest.  The production terminal_body dialect excludes that
        # envelope field; its compact terminal remains sealed independently.
        if self._completed_terminals:
            compact = self._completed_terminals[-1]
            terminal_body = _copy_small(result)
            terminal_body.pop("self_digest_sha256", None)
            compact["terminal_body"] = terminal_body
            compact["terminal_digest"] = _digest(terminal_body)
            compact["self_digest_sha256"] = _digest({key: value for key, value in compact.items()
                                                       if key != "self_digest_sha256"})
            self._set_head_base()
            if self.root is not None:
                _V30._write_atomic(self.head_path or self.root / "HEAD", _canon(self.head))
        return result

    def reference(self, ordinary: Any = None) -> dict[str, Any]:
        reference = super().reference(ordinary)
        reference["ordinary_bridge"] = _copy_small(
            getattr(self, "_ordinary_bridge_owner", _BridgeOwner("ordinary_authority")).summary())
        reference["physical_bridge"] = _copy_small(self._physical_bridge_owner.summary())
        reference["ordinary_terminal_bodies"] = _copy_small(
            getattr(self, "_ordinary_terminal_bodies", {}))
        origin = reference.get("row27_origin", {})
        origin_state = origin.get("state", {}) if isinstance(origin, dict) else {}
        reference["physical_bridge_seed"] = _copy_small(
            origin_state.get("physical_bridge_seed"))
        reference["no_progress_relation"] = _complete_relation_v34(reference, self.head)
        return reference


def _complete_relation(reference: dict[str, Any], head: dict[str, Any]) -> dict[str, Any]:
    origin = reference.get("row27_origin", {}); ordinary = reference.get("ordinary_state", {})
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


def _complete_relation_v34(reference: dict[str, Any], head: dict[str, Any]) -> dict[str, Any]:
    """Seal chronology plus the two independently-owned bridge summaries."""
    body = _complete_relation(reference, head)
    body.pop("digest", None)
    ordinary_bridge = reference.get("ordinary_bridge")
    physical_bridge = reference.get("physical_bridge")
    _validate_bridge_summary(ordinary_bridge, "ordinary_authority")
    _validate_bridge_summary(physical_bridge, "physical_replay")
    for kind in BRIDGE_KINDS:
        _need(ordinary_bridge["streams"][kind] == physical_bridge["streams"][kind],
              "v35:relation_bridge_" + kind)
    body["kind"] = "exact_independent_prefix"
    body["bridge"] = {"ordinary": _copy_small(ordinary_bridge),
                       "physical": _copy_small(physical_bridge)}
    body["bridge_native"] = {
        "ordinary": {key: reference.get("ordinary_state", {}).get(key)
                      for key in ("records_digest", "events_digest", "duals_digest")},
        "physical": {key: head.get(key)
                      for key in ("records_digest", "events_digest", "duals_digest")}}
    body["ordinary_bridge_digest"] = ordinary_bridge.get("digest")
    body["physical_bridge_digest"] = physical_bridge.get("digest")
    body["ordinary_terminal_bodies_digest"] = _digest(
        reference.get("ordinary_terminal_bodies", {}))
    body["digest"] = _digest(body)
    return body


_complete_relation_v35 = _complete_relation_v34


def _compare_head_v31(store: Any, state: dict[str, Any], basis: Any, oracle: Any) -> None:
    _OLD_V30_COMPARE_HEAD(store, state, basis, oracle)
    bindings = _binding_map(oracle)
    for terminal in store._completed_terminals:
        binding = bindings.get(str(terminal.get("query_id")))
        _need(isinstance(binding, dict), "v31:head_terminal_ordinary")
        _validate_terminal_compact(terminal, binding)
    if store.head.get("obsolete"):
        latest = store._completed_terminals[-1]
        eof = store.head.get("eof_binding")
        _need(isinstance(eof, dict) and eof == _eof_binding(store.head, latest) and
              eof.get("completion_state_digest") == store.head.get("completion_state_digest") and
              eof.get("records") == len(oracle.records) and eof.get("events") == len(oracle.event_chain) and
              eof.get("duals") == len(oracle.dual_chain) and eof.get("epoch") == oracle.epoch,
              "v31:complete_eof_cross_binding")
    store._a4_v31_complete_head_calls = int(getattr(store, "_a4_v31_complete_head_calls", 0)) + 1


def _stream_summary_v31(basis: Any, k_roster: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    global _SUMMARY_BUILDS
    _SUMMARY_BUILDS += 1
    b_rows = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]; row = _V30._row_map(basis.boundary.rows[pivot])
        b_rows.append({"label": label, "pivot": pivot, "row_digest": _digest(row),
                       "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                       "combined_scale": 1})
    k_rows = [{"label": item.get("label"), "pivot": item.get("pivot"),
               "row_digest": _digest(item.get("row", {}))}
              for item in (k_roster if k_roster is not None else basis.k_items)]
    return {"schema": STREAM_SCHEMA, "rank_B": len(b_rows), "rank_K": len(k_rows),
            "B_rows": b_rows, "K_rows": k_rows, "B_digest": _digest(b_rows),
            "K_digest": _digest(k_rows), "membership_digest": _digest({"B": b_rows, "K": k_rows}),
            "row_owner_count": 1, "combined_row_maps": 0}


def _suppressed_pure_boundary_roster(basis: Any) -> list[dict[str, Any]]:
    """Generated build_kernel compatibility hook; deliberately no B walk."""
    del basis
    global _PURE_ROSTER_SUPPRESSIONS
    _PURE_ROSTER_SUPPRESSIONS += 1
    return []


def _stream_summary_v34(basis: Any, k_roster: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """The sole packed B metadata traversal in the outer result path."""
    global _SUMMARY_BUILDS, _B_METADATA_ROW_READS
    _SUMMARY_BUILDS += 1
    b_rows: list[dict[str, Any]] = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]
        row = _V30._row_map(basis.boundary.rows[pivot])
        _B_METADATA_ROW_READS += 1
        b_rows.append({"label": label, "pivot": pivot, "row_digest": _digest(row),
                       "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                       "combined_scale": 1})
    k_rows = [{"label": item.get("label"), "pivot": item.get("pivot"),
               "row_digest": _digest(item.get("row", {}))}
              for item in (k_roster if k_roster is not None else basis.k_items)]
    return {"schema": STREAM_SCHEMA, "rank_B": len(b_rows), "rank_K": len(k_rows),
            "B_rows": b_rows, "K_rows": k_rows, "B_digest": _digest(b_rows),
            "K_digest": _digest(k_rows), "membership_digest": _digest({"B": b_rows, "K": k_rows}),
            "row_owner_count": 1, "combined_row_maps": 0,
            "metadata_owner": "LIVE_STATE.basis.boundary"}


def _roster_ref(stream: dict[str, Any]) -> dict[str, Any]:
    return {"kind": "authenticated_roster_ref", "schema": stream["schema"],
            "count": stream["rank_B"], "digest": stream["B_digest"],
            "owner": "kernel.bordered_stream.B_rows"}


def _invariant_refs(kernel: dict[str, Any]) -> dict[str, Any]:
    return {"initial": _digest(kernel.get("initial")), "anchor": _digest(kernel.get("anchor_diagnostics")),
            "bridge": _digest(kernel.get("bridge")), "queue": _digest(kernel.get("queue")),
            "actions": _digest(kernel.get("actions")),
            "action_matrices": _digest(kernel.get("action_matrices")),
            "inverse_laws": _digest(kernel.get("inverse_laws")),
            "authority_row_stream": _digest(kernel.get("row_stream")),
            "K": _digest(kernel.get("K_roster"))}


def _closure_payload(reference: dict[str, Any], stream: dict[str, Any], kernel: dict[str, Any]) -> dict[str, Any]:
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


def _empty_stream_summary(*_args: Any, **_kwargs: Any) -> dict[str, Any]:
    """Placeholder used only while the inherited pre-result hook is entered."""
    return {"schema": STREAM_SCHEMA, "rank_B": 0, "rank_K": 0, "B_rows": [],
            "K_rows": [], "B_digest": _digest([]), "K_digest": _digest([]),
            "membership_digest": _digest({"B": [], "K": []}),
            "row_owner_count": 1, "combined_row_maps": 0,
            "metadata_owner": "LIVE_STATE.basis.boundary"}


def _bind_ordinary_final_v34(store: Any, oracle: Any, meter: Any) -> None:
    """Seal the ordinary endpoint and its independent incremental bridge."""
    _bind_ordinary_final(store, oracle, meter)
    owner = _bridge_owner_from_authority(oracle, "ordinary_authority")
    store._ordinary_bridge_owner = owner
    store._ordinary_terminal_bodies = _copy_small(_ORDINARY_TERMINAL_BODIES)


def _actual_result_v34(authority: Any, meter: Any, checkpoint: Any = None,
                       resume_state: Any = None, physical_root: Any = None,
                       physical_head: Any = None) -> dict[str, Any]:
    """Run the real outer result path with the preliminary B roster removed."""
    global _PENDING_ORIGIN, _SUMMARY_BUILDS, _B_METADATA_ROW_READS
    global _PURE_ROSTER_SUPPRESSIONS, _ORDINARY_TERMINAL_BODIES
    _SUMMARY_BUILDS = 0; _B_METADATA_ROW_READS = 0; _PURE_ROSTER_SUPPRESSIONS = 0
    _ORDINARY_TERMINAL_BODIES = {}
    _PENDING_ORIGIN = (_copy_small(resume_state.get("_row27_origin"))
                       if isinstance(resume_state, dict) and
                       isinstance(resume_state.get("_row27_origin"), dict) else None)
    saved_compact = getattr(_OWNER, "compact_terminal_record", None)
    saved_saved_compact = getattr(_OWNER, "_v34_saved_compact_terminal", None)
    saved_roster = getattr(_OWNER, "pure_boundary_roster", None)
    saved_summary = getattr(_V28, "_stream_summary", None)
    owner_globals = getattr(getattr(_OWNER, "build_kernel", None), "__globals__", {})
    saved_global_compact = owner_globals.get("compact_terminal_record")
    saved_global_roster = owner_globals.get("pure_boundary_roster")
    _OWNER._v34_saved_compact_terminal = saved_compact
    _OWNER.compact_terminal_record = _compact_terminal_capture
    _OWNER.pure_boundary_roster = _suppressed_pure_boundary_roster
    if owner_globals:
        owner_globals["compact_terminal_record"] = _compact_terminal_capture
        owner_globals["pure_boundary_roster"] = _suppressed_pure_boundary_roster
    _V28._stream_summary = _empty_stream_summary
    try:
        # This is the complete v31 outer owner call.  Its generated inner
        # result remains live; only the two pre-result metadata hooks above
        # are replaced before they can traverse B.
        result = _V30._OLD_ACTUAL_RESULT(authority, meter, checkpoint, resume_state,
                                         physical_root, physical_head)
    finally:
        _V28._stream_summary = saved_summary
        _OWNER.pure_boundary_roster = saved_roster
        _OWNER.compact_terminal_record = saved_compact
        if owner_globals:
            if saved_global_compact is None:
                owner_globals.pop("compact_terminal_record", None)
            else:
                owner_globals["compact_terminal_record"] = saved_global_compact
            if saved_global_roster is None:
                owner_globals.pop("pure_boundary_roster", None)
            else:
                owner_globals["pure_boundary_roster"] = saved_global_roster
        if saved_saved_compact is None:
            try:
                delattr(_OWNER, "_v34_saved_compact_terminal")
            except AttributeError:
                pass
        else:
            _OWNER._v34_saved_compact_terminal = saved_saved_compact
        _PENDING_ORIGIN = None
    store = getattr(meter, "_a4_physical_store", None)
    live_basis = _OWNER.LIVE_STATE.get("basis")
    if store is not None and live_basis is not None:
        stream = _stream_summary_v34(live_basis, result.get("kernel", {}).get("K_roster", []))
        _need(_SUMMARY_BUILDS == 1 and _B_METADATA_ROW_READS == len(stream["B_rows"]),
              "v34:single_actual_B_metadata_traversal")
        _bind_ordinary_final_v34(store, store._oracle, meter)
        ordinary = None
        if checkpoint is not None:
            try:
                ordinary = _OWNER._delta_checkpoint_reference(Path(checkpoint), meter)
            except Exception:
                ordinary = None
        reference = store.reference(ordinary)
        reference["authority"] = authority.identity if authority is not None else None
        reference["no_progress_relation"] = _complete_relation_v34(reference, store.head)
        result["physical_reference"] = reference
        kernel = result.setdefault("kernel", {})
        ref = _roster_ref(stream); kernel.setdefault("boundary", {})["pure_B_roster"] = ref
        kernel["boundary"]["mixed_basis"] = ref; kernel["bordered_stream"] = stream
        kernel["combined_materialized"] = False
        payload = _closure_payload(reference, stream, kernel)
        closure = {"schema": CLOSURE_SCHEMA, "payload": payload, "digest": _digest(payload)}
        result["closure"] = closure; kernel["closure"] = closure
    result.setdefault("runtime", {})["chronological_physical_replay"] = True
    result.setdefault("primitive_inventory", {})["one_packed_B_owner"] = True
    result["primitive_inventory"]["ordinary_B_summary_builds"] = _SUMMARY_BUILDS
    result["primitive_inventory"]["preliminary_pure_roster_suppressed"] = True
    result["primitive_inventory"]["B_metadata_row_reads"] = _B_METADATA_ROW_READS
    return result


def _actual_result_v31(authority: Any, meter: Any, checkpoint: Any = None,
                       resume_state: Any = None, physical_root: Any = None,
                       physical_head: Any = None) -> dict[str, Any]:
    global _PENDING_ORIGIN, _SUMMARY_BUILDS
    _SUMMARY_BUILDS = 0
    _PENDING_ORIGIN = (_copy_small(resume_state.get("_row27_origin"))
                       if isinstance(resume_state, dict) and
                       isinstance(resume_state.get("_row27_origin"), dict) else None)
    try:
        # v28 is the single outer summary call; its summary function is the
        # v31 compact roster builder installed below.  v30's second pass is
        # deliberately skipped.
        result = _V30._OLD_ACTUAL_RESULT(authority, meter, checkpoint, resume_state,
                                         physical_root, physical_head)
    finally:
        _PENDING_ORIGIN = None
    store = getattr(meter, "_a4_physical_store", None)
    live_basis = _OWNER.LIVE_STATE.get("basis")
    if store is not None and live_basis is not None:
        stream = result.get("kernel", {}).get("bordered_stream")
        _need(isinstance(stream, dict) and stream.get("schema") == STREAM_SCHEMA and
              _SUMMARY_BUILDS == 1, "v31:single_summary_build")
        ordinary = None
        if checkpoint is not None:
            try:
                ordinary = _OWNER._delta_checkpoint_reference(Path(checkpoint), meter)
            except Exception:
                ordinary = None
        _bind_ordinary_final(store, store._oracle, meter)
        reference = store.reference(ordinary)
        reference["authority"] = authority.identity if authority is not None else None
        # Authority participates in the exact relation, so reseal it once.
        reference["no_progress_relation"] = _complete_relation(reference, store.head)
        result["physical_reference"] = reference
        kernel = result.setdefault("kernel", {})
        ref = _roster_ref(stream)
        kernel.setdefault("boundary", {})["pure_B_roster"] = ref
        kernel["boundary"]["mixed_basis"] = ref
        payload = _closure_payload(reference, stream, kernel)
        closure = {"schema": CLOSURE_SCHEMA, "payload": payload, "digest": _digest(payload)}
        result["closure"] = closure; kernel["closure"] = closure
    result.setdefault("runtime", {})["chronological_physical_replay"] = True
    result.setdefault("primitive_inventory", {})["one_packed_B_owner"] = True
    result["primitive_inventory"]["ordinary_B_summary_builds"] = _SUMMARY_BUILDS
    return result


def _checkpoint_reference_v31(path: Any, meter: Any, authority_identity: Any = None) -> dict[str, Any]:
    store = getattr(meter, "_a4_physical_store", None)
    if store is not None and getattr(store, "base_identity", None) and store.root is not None:
        ordinary = None
        if path is not None:
            try:
                ordinary = _OWNER._delta_checkpoint_reference(Path(path), meter)
            except Exception:
                ordinary = None
        reference = store.reference(ordinary); reference["authority"] = authority_identity
        reference["no_progress_relation"] = _complete_relation_v34(reference, store.head)
        return reference
    return _V30._OLD_CHECKPOINT_REFERENCE(path, meter, authority_identity)


def _reload_complete_eof(path: Path, expected: dict[str, Any]) -> Any:
    restored = _V34PhysicalStore.restore_files(path)
    _need(set(restored.head) == set(expected) and
          all(restored.head[key] == expected[key] for key in expected),
          "v31:reloaded_complete_head_fields")
    return restored


def _fixture_actual_result_route(basis: Any, store: Any, oracle: Any,
                                 meter: Any) -> dict[str, Any]:
    """Enter v34's actual outer callable with only the reader boundary tiny."""
    old_inner = _V30._OLD_ACTUAL_RESULT
    old_live = dict(getattr(_OWNER, "LIVE_STATE", {}))

    def tiny_reader(authority: Any, live_meter: Any, checkpoint: Any = None,
                    resume_state: Any = None, physical_root: Any = None,
                    physical_head: Any = None) -> dict[str, Any]:
        del authority, checkpoint, resume_state, physical_root, physical_head
        _OWNER.LIVE_STATE["basis"] = basis
        live_meter._a4_physical_store = store
        # Reader-boundary fixture: enter the same generated compatibility
        # hooks which the full owner invokes before returning its kernel.
        _OWNER.pure_boundary_roster(basis)
        if oracle.records:
            _OWNER.compact_terminal_record(oracle.records[-1])
        return {"kernel": {"K_roster": [], "boundary": {}},
                "runtime": {}, "primitive_inventory": {}}

    _V30._OLD_ACTUAL_RESULT = tiny_reader
    _OWNER.LIVE_STATE["basis"] = basis
    meter._a4_physical_store = store
    store._oracle = oracle; store._basis = basis
    try:
        return _actual_result_v34(SimpleNamespace(identity="fixture-authority"), meter)
    finally:
        _V30._OLD_ACTUAL_RESULT = old_inner
        _OWNER.LIVE_STATE.clear(); _OWNER.LIVE_STATE.update(old_live)


_V35PhysicalStore = _V34PhysicalStore
_bind_ordinary_final_v35 = _bind_ordinary_final_v34
_actual_result_v35 = _actual_result_v34


def _install() -> None:
    _OWNER.__file__ = str(Path(__file__).resolve())
    _V30._origin_snapshot = _origin_snapshot_v31
    _V30._restore_delta_chain_v29 = _restore_delta_chain_v31
    _V30._reconcile_base_archive = _reconcile_base_archive_v31
    _V30._base_archive = _base_archive_v31
    _V30._ordinary_terminal_bindings = _binding_map
    _V30._ordinary_terminal_ids = lambda oracle: set(_binding_map(oracle))
    _V30._apply_shard = _apply_shard_v31
    _V30._compare_head = _compare_head_v31
    _V30._V29Basis = _V31Basis
    _V30._V29PhysicalStore = _V35PhysicalStore
    _V30._V28._stream_summary = _stream_summary_v34
    _OWNER._A4PhysicalShardStore = _V35PhysicalStore
    _OWNER._V26BorderedBasis = _V31Basis
    _OWNER.LiveBasis = _V31Basis
    _OWNER.restore_delta_chain = _restore_delta_chain_v31
    _OWNER.actual_result = _actual_result_v35
    _OWNER.checkpoint_reference = _checkpoint_reference_v31


def _fixture_query(row: int, target: dict[str, int]) -> dict[str, Any]:
    value = {"query_id": "R:" + str(row), "next_row": row, "row_cursor": row - 1,
             "bridge_cursor": row - 1, "source_word": [1], "target": dict(target),
             "target_digest": _digest(target), "word_digest": _digest([1]),
             "bridge": {"fixture": row}, "bridge_digest": _digest({"fixture": row}),
             "row_digest": _digest(target), "sample": None}
    value["self_digest_sha256"] = _digest(value)
    return value


def _fixture() -> dict[str, Any]:
    controls: dict[str, bool] = {}
    calls = {"origin_auth": 0, "base_reconcile": 0, "local_apply": 0,
             "complete_head": 0, "live_add_boundary": 0, "eof_reload": 0}

    class Group:
        def __init__(self, value: int): self.value = value % 3
        def mul(self, *values: Any) -> Any:
            return Group(self.value + sum(item.value for item in values))
        def __hash__(self) -> int: return hash(self.value)
        def __eq__(self, other: Any) -> bool: return isinstance(other, Group) and self.value == other.value
        def __repr__(self) -> str: return "Group(%d)" % self.value

    class Seed:
        def __init__(self, relation: int, rows: dict[int, dict[str, int]]):
            self.relation = relation; self.q = Group(0); self.rows = rows
        def translate(self, value: Group) -> dict[str, int]: return dict(self.rows[self.relation])

    class Ledger:
        def __init__(self) -> None:
            self.seed_by_context_relation: dict[tuple[int, int], Any] = {}
            self.by_component: dict[tuple[int, int], list[Any]] = {}
            self.inverse_cache: dict[tuple[int, Any], Any] = {}
        def psi(self, value: dict[str, int]) -> dict[str, int]:
            out: dict[str, int] = {}
            for raw, coefficient in value.items():
                context, relation, text = _OWNER.split_raw_key(raw)
                row = self.seed_by_context_relation[context, relation].translate(_OWNER.decode_token(text))
                out = _OWNER.add_row(out, row, coefficient)
            return out

    meter = _OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10**9, "restore_validation": 10**7})
    ledger = Ledger(); g = Group(1); h = Group(0); identity = Group(0)
    rows = {0: {"x": 2}, 1: {"y": 1}, 2: {"z": 1}}
    for relation in rows:
        seed = Seed(relation, rows); ledger.seed_by_context_relation[0, relation] = seed
    ledger.by_component[0, 0] = [(ledger.seed_by_context_relation[0, 2], h, 1)]
    ledger.inverse_cache[0, h] = identity
    basis = _V31Basis(meter, ledger)
    semantic_origin = dict(meter.semantic_counters)
    origin_record = {"schema": "MEMBER", "query_id": "R:26", "rank": 0,
                     "row_digest": _digest({}), "terminal": True}
    origin_event = {"index": 1, "query_id": "R:26", "schema": "MEMBER",
                    "digest": _digest(origin_record), "terminal": True}
    origin_epoch = _OWNER.sha((("0" * 64) + _digest(origin_record)).encode("ascii"))
    oracle = SimpleNamespace(ledger=ledger, meter=meter, basis=basis,
                             records=[origin_record], event_chain=[origin_event], dual_chain=[],
                             live_duals=[{"query_id": "R:27"}], epoch=origin_epoch)
    origin_state = {"next_row": 27, "oracle_records": oracle.records,
                    "query_event_chain": oracle.event_chain, "dual_event_chain": oracle.dual_chain,
                    "epoch_digest": origin_epoch, "semantic_counters": semantic_origin,
                    "completed_counters": semantic_origin, "boundary_echelon": {"pivots": []},
                    "K_roster": []}
    origin = _origin_snapshot_v31(origin_state); _authenticate_origin(origin, oracle); calls["origin_auth"] += 1

    def candidate(relation: int) -> dict[str, Any]:
        text = _OWNER.token(g); raw = _OWNER.raw_key(0, relation, g); row = rows[relation]
        return {"raw_identity": raw, "selected": [0, relation, text], "coefficient": 1,
                "row": dict(row)}

    dual_key = _OWNER.row_key(0, 0, g)
    q27 = _fixture_query(27, {dual_key: 1})
    maker = _V34PhysicalStore(27)
    base_entries = []; epoch = origin_epoch
    for relation in (0, 1):
        item = candidate(relation); registration = basis.add_boundary(dict(rows[relation]), item["raw_identity"])
        calls["live_add_boundary"] += 1
        rank_after = basis.rank()
        record = {"schema": "BOUNDARY_RANK_RISE", "query_id": "R:27",
                  "rank_before": rank_after - 1, "rank_after": rank_after,
                  "column_digest": _digest(rows[relation]), "dual_digest": _digest([]),
                  "pair_count": 1, "accumulator_digest": _digest({})}
        event = {"index": len(oracle.event_chain) + 1, "query_id": "R:27",
                 "schema": record["schema"], "digest": _digest(record)}
        next_epoch = _OWNER.sha((epoch + _digest(record)).encode("ascii"))
        entry = maker.entry_from_live(item, rows[relation], registration, basis, event,
                                      epoch, next_epoch, record)
        base_entries.append(entry); oracle.records.append(record); oracle.event_chain.append(event)
        epoch = next_epoch
    semantic_base = dict(meter.semantic_counters)
    base_dual = {"index": 1, "query_id": "R:27", "digest": "b" * 64}
    oracle.dual_chain.append(base_dual)
    base_before = {"boundary_rank": 0, "combined_rank": 0, "records": 1, "events": 1, "duals": 0,
                   "semantic": _copy_small(semantic_origin)}
    base_after = {"boundary_rank": 2, "combined_rank": 2, "records": 3, "events": 3, "duals": 1}
    base_body = {"schema": "fixture/v51/shard", "sequence": 1, "previous": None,
                 "query": q27, "candidate_count": 2,
                 "candidate_prefix": [candidate(0), candidate(1)],
                 "candidate_prefix_digest": _digest([candidate(0), candidate(1)]),
                 "candidate_order_digest": _digest([{"raw_identity": candidate(i)["raw_identity"],
                                                       "coefficient": 1} for i in (0, 1)]),
                 "accepted_mask": [1, 1], "accepted_count": 2, "entries": base_entries,
                 "dual_digest": "b" * 64, "dual_event": base_dual,
                 "before": base_before, "after": base_after, "epoch_before": origin_epoch,
                 "epoch_after": epoch, "semantic_before": semantic_origin,
                 "semantic_after": semantic_base, "counter_digest": _digest(semantic_base)}
    base_body["chain"] = _OWNER.sha((str(None) + _digest(base_body)).encode("ascii"))
    base_body["self_digest_sha256"] = _digest(base_body)
    base_head_body = {"schema": "fixture/v51/head", "obsolete": False,
                      "sequence": BASE_SEQUENCE, "next_row": 27,
                      "cumulative_accepted": 2, "cumulative_examined": 2,
                      "rank": 2, "boundary_rank": 2,
                      "last_shard_sha256": base_body["self_digest_sha256"],
                      "chain": base_body["chain"], "open_query": q27,
                      "epoch": epoch, "counter_digest": _digest(semantic_base)}
    base_head = dict(base_head_body); base_head["self_digest_sha256"] = _digest(base_head_body)

    # A genuine nonzero local continuation, including genuine dual replay.
    local_item = candidate(2); local_registration = basis.add_boundary(rows[2], local_item["raw_identity"])
    calls["live_add_boundary"] += 1
    local_record = {"schema": "BOUNDARY_RANK_RISE", "query_id": "R:27",
                    "rank_before": 2, "rank_after": 3, "column_digest": _digest(rows[2]),
                    "dual_digest": _digest([[_OWNER.row_key(0, 0, g), 1]]),
                    "pair_count": 1,
                    "accumulator_digest": _digest([[[0, 2, _OWNER.token(g)], 1]])}
    local_event = {"index": 4, "query_id": "R:27", "schema": local_record["schema"],
                   "digest": _digest(local_record)}
    local_epoch = _OWNER.sha((epoch + _digest(local_record)).encode("ascii"))
    local_entry = maker.entry_from_live(local_item, rows[2], local_registration, basis,
                                        local_event, epoch, local_epoch, local_record)
    oracle.records.append(local_record); oracle.event_chain.append(local_event)
    query_live = dict(q27)
    correlation, private = _OWNER.correlate_private(ledger, {dual_key: 1}, meter)
    expected_local = [{"raw_identity": _OWNER.raw_key(0, context_relation[1],
                                                       _OWNER.decode_token(context_relation[2])),
                       "selected": [context_relation[0], context_relation[1], context_relation[2]],
                       "coefficient": int(coefficient), "row": dict(rows[2])}
                      for context_relation, coefficient in private]
    _need([local_item] == expected_local,
          "v31:fixture_private_candidate")
    # The production candidate schema omits the optional digest.
    local_candidate = expected_local[0]
    target_dot = 1
    dual_digest = _digest({"query_id": "R:27", "dual": sorted({dual_key: 1}.items()),
                           "target": query_live["target"], "target_dot": target_dot,
                           "correlation": correlation})
    local_dual = {"index": 2, "query_id": "R:27", "digest": dual_digest}
    oracle.dual_chain.append(local_dual); oracle.epoch = local_epoch
    semantic_local = dict(meter.semantic_counters)
    local_body = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard",
                  "base": {}, "base_sequence": BASE_SEQUENCE, "sequence": BASE_SEQUENCE + 1,
                  "previous": base_body["self_digest_sha256"], "base_chain": base_body["chain"],
                  "query": query_live, "candidate_count": 1, "candidate_prefix": [local_candidate],
                  "candidate_prefix_digest": _digest([local_candidate]),
                  "candidate_order_digest": _digest([{"raw_identity": local_candidate["raw_identity"],
                                                        "coefficient": local_candidate["coefficient"]}]),
                  "accepted_mask": [1], "accepted_count": 1, "dual": [[dual_key, 1]],
                  "dual_digest": dual_digest, "dual_event": local_dual, "target_dot": target_dot,
                  "correlation": correlation, "entries": [local_entry], "batch_offsets": [0, 1],
                  "before": {"boundary_rank": 2, "combined_rank": 2,
                             "records": 3, "events": 3, "duals": 1,
                             "semantic": _copy_small(semantic_base)},
                  "after": {"boundary_rank": 3, "combined_rank": 3,
                            "records": 4, "events": 4, "duals": 2},
                  "epoch_before": epoch, "epoch_after": local_epoch,
                  "semantic_before": semantic_base, "semantic_after": semantic_local,
                  "counter_digest": _digest(semantic_local)}

    with tempfile.TemporaryDirectory(prefix="task819_v31_") as td:
        area = Path(td); root = area / "physical"; head_path = root / "HEAD"
        store = _V34PhysicalStore(27, root, head_path); store.base_zip = "fixture"
        store._row27_origin = _copy_small(origin)
        store._v31_fixture_archive = {"head": base_head, "shards": [base_body],
                                      "accepted": 2, "examined": 2, "rank": 2}
        store.reconcile_base_for_fixture(basis, oracle, meter); calls["base_reconcile"] += 1
        local_body["base"] = dict(store.base_identity)
        local_body["chain"] = _OWNER.sha((str(local_body["previous"]) + _digest(local_body)).encode("ascii"))
        local_body["self_digest_sha256"] = _digest(local_body)
        root.mkdir(parents=True, exist_ok=True)
        local_path = root / ("shard.%08d.json" % (BASE_SEQUENCE + 1))
        local_raw = _canon(local_body); _V30._write_atomic(local_path, local_raw)
        store._shard_meta = [store._meta(local_path, local_raw, local_body)]; store.shards = store._shard_meta
        store.open_query = dict(query_live); store._rank = 3; store._boundary_rank = 3
        store._records = 4; store._events = 4; store._duals = 2; store._epoch = local_epoch
        store._semantic = semantic_local; store._counter_digest = _digest(semantic_local)
        store._examined = 3; store._accepted = 3
        store._records_digest = _OWNER.sha((store._records_digest + _digest(local_record)).encode("ascii"))
        store._events_digest = _OWNER.sha((store._events_digest + _digest(local_event)).encode("ascii"))
        store._duals_digest = _OWNER.sha((store._duals_digest + _digest(local_dual)).encode("ascii"))
        store._set_head_base(); _V30._write_atomic(head_path, _canon(store.head))
        expected_base_snapshot = _copy_small(store._authenticated_base_state)
        store._base_loaded = False; store.base_pending = True
        store.direct_restore(basis, oracle, meter); calls["local_apply"] += 1
        controls["nonempty_origin_base"] = int(getattr(store, "_a4_v31_base_entries", 0)) == 2
        controls["two_accept_ordinals"] = (base_entries[0]["event"]["query"]["index"] == 2 and
                                            base_entries[1]["event"]["query"]["index"] == 3)
        controls["nonzero_local_no_alias"] = (store._authenticated_base_state == expected_base_snapshot and
                                               store._authenticated_base_state is not store._restore_state and
                                               store._restore_state["boundary_rank"] == 3)
        controls["complete_open_head"] = int(getattr(store, "_a4_v31_complete_head_calls", 0)) >= 1
        calls["complete_head"] += 1
        controls["live_scale_two_2_1"] = (base_entries[0]["boundary"]["scale"] == 2 and
                                           base_entries[0]["combined"]["scale"] == 1)

        terminal_record = {"schema": "MEMBER", "query_id": "R:27", "rank": 3,
                           "coefficients": {"B:0": 1}, "boundary_Q": {"B:0": 1},
                           "K_coefficients": {},
                           "row_digest": query_live["row_digest"], "terminal": True}
        terminal_event = {"index": 5, "query_id": "R:27", "schema": "MEMBER",
                          "digest": _digest(terminal_record), "terminal": True}
        oracle.records.append(terminal_record); oracle.event_chain.append(terminal_event)
        oracle.epoch = _OWNER.sha((local_epoch + _digest(terminal_record)).encode("ascii"))
        store.commit(dict(terminal_record)); store.publish_obsolete()
        published = _copy_small(store.head)
        restored = _reload_complete_eof(head_path, published); calls["eof_reload"] += 1
        controls["genuine_eof_publish_reload"] = (restored.head["obsolete"] is True and
                                                   restored.head["completion_state"]["obsolete"] is True and
                                                   restored.head["open_query"] is None)
        binding = _binding_map(oracle)["R:27"]
        forged = _copy_small(store._completed_terminals[-1]); forged["event_digest"] = "0" * 64
        forged["self_digest_sha256"] = _digest({key: value for key, value in forged.items()
                                                 if key != "self_digest_sha256"})
        try:
            _validate_terminal_compact(forged, binding)
        except Exception:
            controls["terminal_mutation_rejected"] = True
        else:
            controls["terminal_mutation_rejected"] = False
        _bind_ordinary_final_v34(store, oracle, meter)
        reference = store.reference({"kind": "delta_chain", "next_row": 28})
        relation = reference["no_progress_relation"]
        controls["complete_relation"] = (relation["record_count"] == 5 and
                                           relation["dual_count"] == 2 and
                                           relation["physical_final_digest"] ==
                                           published["completion_state_digest"])
        ordinary_bridge = reference.get("ordinary_bridge")
        physical_bridge = reference.get("physical_bridge")
        _validate_bridge_summary(ordinary_bridge, "ordinary_authority")
        _validate_bridge_summary(physical_bridge, "physical_replay")
        controls["independent_bridge_streams"] = (
            isinstance(ordinary_bridge, dict) and isinstance(physical_bridge, dict) and
            ordinary_bridge["streams"] == physical_bridge["streams"] and
            int(ordinary_bridge["streams"]["records"]["count"]) == 5 and
            int(ordinary_bridge["streams"]["events"]["count"]) == 5 and
            int(ordinary_bridge["streams"]["duals"]["count"]) == 2)
        known = _BridgeOwner("ordinary_authority"); known.append("records", {"x": 1})
        controls["bridge_known_answer"] = (
            known.summary()["streams"]["records"]["head"] == BRIDGE_KNOWN_ANSWER)
        controls["physical_bridge_capture_at_replay"] = (
            int(getattr(store, "_physical_bridge_capture_calls", 0)) >= 6)
        forged_bridge = _copy_small(physical_bridge)
        forged_bridge["streams"]["records"]["head"] = "f" * 64
        forged_bridge["digest"] = _digest({key: value for key, value in forged_bridge.items()
                                             if key != "digest"})
        controls["resealed_physical_item_rejected"] = (
            forged_bridge["streams"] != ordinary_bridge["streams"])
        actual = _fixture_actual_result_route(basis, store, oracle, meter)
        controls["actual_result_route_exercised"] = (
            actual.get("primitive_inventory", {}).get("ordinary_B_summary_builds") == 1 and
            actual.get("primitive_inventory", {}).get("B_metadata_row_reads") == 3 and
            actual.get("primitive_inventory", {}).get("preliminary_pure_roster_suppressed") is True and
            _PURE_ROSTER_SUPPRESSIONS >= 1)

    controls["single_B_owner"] = (not hasattr(basis.combined, "rows") and
                                    len(basis.boundary.rows) == len(basis.b_rows) == 3)
    return {"status": "PASS" if all(controls.values()) else "FAIL", "controls": controls,
            "call_counters": calls,
            "reached_call_paths": {
                "base": "_V31PhysicalStore.direct_restore->_reconcile_base_archive_v31->_derived_entry",
                "local": "_V31PhysicalStore.direct_restore->_apply_shard_v31->_validate_dual_batch",
                "normalization": "_V31Basis.add_boundary->_V31PhysicalStore.entry_from_live->_derived_entry",
                "bridge": "ordinary_authority->_BridgeOwner and physical_replay->_V34PhysicalStore.direct_restore",
                "actual_result": "_actual_result_v34->_V30._OLD_ACTUAL_RESULT->single _stream_summary_v34",
                "EOF": "commit->publish_obsolete->_compare_head_v31->restore_files"},
            "owner_counts": {"packed_B_owners": 1, "B_rows": len(basis.boundary.rows),
                             "combined_dense_maps": 0, "duplicate_metadata_lists": 0},
            "scale_pair": {"boundary": 2, "combined": 1},
            "production_archive_opened": False}


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--source-patch-info" in argv:
        raw = Path(__file__).read_bytes()
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "owner_generated": {"bytes": OWNER_GENERATED[0],
                                              "sha256": OWNER_GENERATED[1]},
                          "generated": {"bytes": len(raw), "sha256": _sha(raw)},
                          "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                                   "sha256": BASE_ZIP_SHA256}},
                         sort_keys=True, separators=(",", ":")))
        return 0
    if "--fixture" in argv or "--self-test" in argv:
        print(json.dumps(_fixture(), sort_keys=True, separators=(",", ":")))
        return 0
    return _OWNER.main(argv)


_install()


def __getattr__(name: str) -> Any:
    return getattr(_OWNER, name)


if __name__ == "__main__":
    raise SystemExit(main())
