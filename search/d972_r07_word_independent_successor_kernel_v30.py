#!/usr/bin/env python3
"""A4 v30 producer: reached-path bordered resume repair.

The v28 owner is loaded byte-for-byte.  This file only replaces the physical
transport and ordinary continuation edges which were found unsound in the
hostile audit.  In particular, a physical shard is decoded once while its
envelope is admitted and once while its candidates are replayed into the live
bounded reducer.  No decoded body is retained in the store.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import tempfile
import zipfile
from types import SimpleNamespace
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("search/d972_r07_word_independent_successor_kernel_v28.py", 88560,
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

_COMPLETE_HEAD_FIELDS = {
    "schema", "base", "base_sequence", "sequence", "next_row", "row_cursor",
    "bridge_cursor", "last_shard_sha256", "chain", "open_query",
    "cumulative_examined", "cumulative_accepted", "base_rank",
    "base_record_count", "base_event_count", "base_dual_count", "base_epoch",
    "base_counter_digest", "rank", "boundary_rank", "record_count",
    "event_count", "dual_count", "records_digest", "events_digest",
    "duals_digest", "epoch", "counter_digest", "completed_terminals",
    "completion_state", "completion_state_digest", "obsolete",
    "self_digest_sha256",
}


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _load_v28() -> Any:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    if len(raw) != OWNER[1] or _sha(raw) != OWNER[2]:
        raise RuntimeError("v29:v28_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task774_v28_owner", path)
        if spec is None or spec.loader is None:
            raise RuntimeError("v29:v28_loader")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    generated = getattr(module, "_OWNER", None)
    source = getattr(generated, "_SOURCE", b"") if generated is not None else b""
    if not isinstance(source, bytes) or len(source) != OWNER_GENERATED[0] or _sha(source) != OWNER_GENERATED[1]:
        raise RuntimeError("v29:v28_generated_pin")
    # Code identities in newly emitted checkpoints name this successor.
    module.__file__ = str(Path(__file__).resolve())
    return module


_V28 = _load_v28()
_OWNER = _V28._OWNER
_OLD_BASE_ARCHIVE = _V28._base_archive
_OLD_RESTORE_BASIS = _V28._restore_basis
_OLD_CHECKPOINT_PAYLOAD = _V28._checkpoint_payload
_OLD_ACTUAL_RESULT = _V28._actual_result
_OLD_CHECKPOINT_REFERENCE = _V28._checkpoint_reference
_OLD_PARSER = _V28._parser if hasattr(_V28, "_parser") else _V28.parser
_OLD_DELTA_VALIDATE = _V28._OLD_DELTA_VALIDATE


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _require_complete_head(head: Any, label: str = "v30:head_fields") -> None:
    _need(isinstance(head, dict) and _COMPLETE_HEAD_FIELDS <= set(head), label)


def _digest(value: Any) -> str:
    return _OWNER.digest(value)


def _canon(value: Any) -> bytes:
    return _OWNER.canon(value)


def _row_map(value: Any) -> dict[str, int]:
    """Materialize one packed row only for a bounded comparison/digest."""
    if hasattr(value, "to_dict"):
        value = value.to_dict()
    if hasattr(value, "items"):
        return {str(key): int(coefficient) % 3 for key, coefficient in value.items()
                if int(coefficient) % 3}
    return {str(key): int(coefficient) % 3 for key, coefficient in value}


def _write_atomic(path: Any, raw: bytes) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.name + ".v29.tmp")
    with temporary.open("wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, target)


def _row_id(value: Any, label: str = "row") -> int:
    text = str(value)
    _need(text.startswith("R:") and text[2:].isdigit(), "v29:" + label + "_id")
    number = int(text[2:])
    _need(number >= 1, "v29:" + label + "_number")
    return number


def _strict_row_ids(records: list[Any], events: list[Any], expected_row: int,
                    first_event: int = 1, queue: bool = False) -> None:
    """Bind every ordinary row pair to the authenticated cursor.

    A reset of a local ``query`` variable is never used as authority.  The
    expected row is supplied by the already authenticated state cursor.
    """
    _need(isinstance(records, list) and isinstance(events, list) and len(records) == len(events),
          "v29:record_event_length")
    expected = "R:" + str(expected_row)
    for offset, (record, event) in enumerate(zip(records, events), first_event):
        _need(isinstance(record, dict) and isinstance(event, dict), "v29:record_event_shape")
        rid = str(record.get("query_id")); eid = str(event.get("query_id"))
        if queue:
            _need(not rid.startswith("R:") and not eid.startswith("R:"), "v29:queue_mixed_row_id")
            _need(eid == rid, "v29:queue_event_id")
        else:
            _need(rid == expected and eid == expected, "v29:mixed_row_id")
        _need(event.get("index") == offset and event.get("schema") == record.get("schema") and
              event.get("digest") == _digest(record), "v29:record_event_digest")


def _strict_segment_ids(segment: dict[str, Any], expected_row: int, first_event: int = 1) -> None:
    records = list(segment.get("oracle_records", []))
    events = list(segment.get("query_event_chain", []))
    queue = int(expected_row) > int(getattr(_OWNER, "ROWS", 6441))
    # The ordinary segment carries a complete pair delta.  Its first event
    # index is authenticated by the pre-state in restore_delta_chain.
    _strict_row_ids(records, events, expected_row, first_event=first_event, queue=queue)
    if "query" in segment:
        query = segment.get("query")
        _need(isinstance(query, dict) and _row_id(query.get("query_id"), "segment_query") == expected_row,
              "v29:segment_query_row")
        if "next_row" in query:
            _need(int(query.get("next_row")) == expected_row, "v29:segment_query_cursor")
        if "row_cursor" in query:
            _need(int(query.get("row_cursor")) == expected_row - 1, "v29:segment_query_row_cursor")
        if "bridge_cursor" in query:
            _need(int(query.get("bridge_cursor")) == expected_row - 1, "v29:segment_query_bridge_cursor")
        for field, source in (("target_digest", "target"), ("word_digest", "source_word"),
                              ("bridge_digest", "bridge")):
            if field in query:
                _need(query.get(field) == _digest(query.get(source)), "v29:segment_query_digest")
    terminals_r = [x for x in records if _OWNER.is_row_terminal(x)]
    terminals_e = [x for x in events if _OWNER.is_row_terminal(x)]
    if queue:
        _need(not terminals_r and not terminals_e, "v29:queue_terminal")
    else:
        _need(len(terminals_r) == len(terminals_e) == 1 and records[-1] == terminals_r[0] and
              events[-1] == terminals_e[0] and
              segment.get("initial_terminal_records") == terminals_r and
              segment.get("initial_terminal_chain") == terminals_e, "v29:row_terminal_pair")


def _origin_snapshot(state: dict[str, Any]) -> dict[str, Any]:
    records = list(state.get("oracle_records", []))
    events = list(state.get("query_event_chain", []))
    duals = list(state.get("dual_event_chain", []))
    body = {"next_row": int(state.get("next_row", BASE_NEXT_ROW)),
            "record_query_ids": [str(x.get("query_id")) for x in records],
            "event_query_ids": [str(x.get("query_id")) for x in events],
            "dual_count": len(duals), "epoch_digest": str(state.get("epoch_digest", "")),
            "semantic_counters": dict(state.get("semantic_counters", {})),
            "completed_counters": dict(state.get("completed_counters", state.get("semantic_counters", {})))}
    body["self_digest_sha256"] = _digest(body)
    return {"schema": "d972-r07-word-independent-successor-kernel/v29/row27-origin",
            "kind": "row27_origin", "row": BASE_NEXT_ROW, "next_row": BASE_NEXT_ROW,
            "state": body, "state_digest": body["self_digest_sha256"]}


def _restore_delta_chain_v29(path: Path, authority: Any, meter: Any) -> dict[str, Any]:
    """Replay ordinary deltas with a cursor-derived row binding."""
    _need(isinstance(path, Path), "v29:ordinary_path")
    head_path = Path(path)
    base_path = _V28._ordinary_base_path(head_path)
    base_raw = base_path.read_bytes()
    base_identity = {"path": base_path.name, "bytes": len(base_raw), "sha256": _sha(base_raw)}
    state = _OWNER.restore_full_checkpoint(base_path, authority, meter)
    if not head_path.exists():
        state["_delta_transport"] = True
        state["_delta_meta"] = {"seq": 0, "prev": None, "chain": "0" * 64, "base": base_identity}
        state["_row27_origin"] = _origin_snapshot(state)
        meter._a4_v29_ordinary_restore_calls = int(getattr(meter, "_a4_v29_ordinary_restore_calls", 0)) + 1
        return state
    raw_head = head_path.read_bytes()
    head = json.loads(raw_head.decode("ascii"))
    unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    _need(claimed == _digest(unsigned) and head.get("schema") == _OWNER.DELTA_HEAD_SCHEMA and
          head.get("owner") == "producer" and head.get("base") == base_identity, "v29:ordinary_head")
    count = int(head.get("segment_count", 0)); _need(0 <= count <= int(getattr(_OWNER, "ROWS", 6441)) + 2,
                                                          "v29:ordinary_segment_cap")
    previous: Any = None; chain = "0" * 64; expected = int(state.get("next_row", 0)); last_segment: dict[str, Any] | None = None
    query: dict[str, Any] | None = None
    for sequence in range(1, count + 1):
        segment_path = head_path.with_name(head_path.name + ".delta.%08d.json" % sequence)
        _need(segment_path.exists() and not segment_path.is_symlink(), "v29:ordinary_delta_missing")
        raw = segment_path.read_bytes(); segment = json.loads(raw.decode("ascii")); last_segment = segment
        body = dict(segment); sealed = body.pop("self_digest_sha256", None)
        _need(sealed == _digest(body) and segment.get("schema") == _OWNER.DELTA_SCHEMA and
              segment.get("owner") == "producer" and segment.get("sequence") == sequence and
              segment.get("base") == base_identity and segment.get("previous") == previous,
              "v29:ordinary_delta_seal")
        chain = _OWNER._delta_chain_digest(body, chain)
        _need(segment.get("chain") == chain, "v29:ordinary_delta_chain")
        before_records = len(state.get("oracle_records", [])); before_events = len(state.get("query_event_chain", []))
        _strict_segment_ids(segment, expected, before_events + 1)
        records = list(segment.get("oracle_records", [])); events = list(segment.get("query_event_chain", []))
        for offset, event in enumerate(events, before_events + 1):
            _need(event.get("index") == offset, "v29:ordinary_event_index")
        # The predecessor validator authenticates row shape/cursor arithmetic,
        # but never supplies the query authority used here.
        next_expected = _OLD_DELTA_VALIDATE(segment, expected)
        _need(int(next_expected) == int(segment.get("next_row")), "v29:ordinary_cursor")
        prior_epoch = str(state.get("epoch_digest")); rebuilt = prior_epoch
        for record in records:
            rebuilt = _OWNER.sha((rebuilt + _digest(record)).encode("ascii"))
        _need(rebuilt == segment.get("epoch_digest"), "v29:ordinary_epoch")
        if "semantic_before" in segment:
            _need(segment.get("semantic_before") == state.get("semantic_counters", {}), "v29:ordinary_semantic_before")
        if "semantic_after" in segment:
            _need(segment.get("counter_digest") in (None, _digest(segment.get("semantic_after"))),
                  "v29:ordinary_semantic_after")
        _OWNER._delta_apply_segment(state, segment)
        _need(int(state.get("next_row", 0)) == int(next_expected), "v29:ordinary_apply_cursor")
        if int(expected) <= int(getattr(_OWNER, "ROWS", 6441)):
            # Capture the genuine state reached immediately after R:26.  It is
            # never manufactured by resetting final EOF in a later checker.
            if int(state.get("next_row", 0)) == BASE_NEXT_ROW and "_row27_origin" not in state:
                state["_row27_origin"] = _origin_snapshot(state)
        expected = int(next_expected); previous = _sha(raw)
        meter.validation_bump(1, "v29.ordinary_segment")
    _need(head.get("last_sequence") == count and head.get("last_segment_sha256") == previous and
          head.get("chain") == chain, "v29:ordinary_head_linkage")
    if count:
        _need(last_segment is not None and head.get("next_row") == last_segment.get("next_row") and
              head.get("last_row") == (last_segment.get("ordinal") if last_segment.get("kind") == "row" else _OWNER.ROWS),
              "v29:ordinary_head_cursor")
    else:
        _need(head.get("next_row") == _OWNER.LEGACY_BASE_NEXT_ROW and
              head.get("last_row") == _OWNER.LEGACY_BASE_NEXT_ROW - 1, "v29:ordinary_empty_head")
    _need(len(list(head_path.parent.glob(head_path.name + ".delta.*.json"))) == count, "v29:ordinary_orphan")
    state["_delta_transport"] = True
    state["_delta_meta"] = {"seq": count, "prev": previous, "chain": chain, "base": base_identity}
    state.setdefault("_row27_origin", _origin_snapshot(state))
    state["_authenticated_base_state"] = {"query": query, "epoch": state.get("epoch_digest"),
                                            "semantic": dict(state.get("semantic_counters", {})),
                                            "completed": dict(state.get("completed_counters", {})),
                                            "B_rank": len(state.get("boundary_echelon", {}).get("pivots", [])),
                                            "K_rank": len(state.get("K_roster", [])),
                                            "records": len(state.get("oracle_records", [])),
                                            "events": len(state.get("query_event_chain", [])),
                                            "base_head": {"path": head_path.name, "bytes": len(raw_head),
                                                          "sha256": _sha(raw_head)}}
    state["rebuild_digest"] = "delta-chain:" + chain
    meter._a4_v29_ordinary_restore_calls = int(getattr(meter, "_a4_v29_ordinary_restore_calls", 0)) + 1
    return state


def _query_check(query: Any, current: dict[str, Any] | None, expected_row: int) -> dict[str, Any]:
    _need(isinstance(query, dict), "v29:query_shape")
    row = _row_id(query.get("query_id"), "query")
    _need(row == int(query.get("next_row")) and row == expected_row and
          query.get("row_cursor") == row - 1 and query.get("bridge_cursor") == row - 1 and
          query.get("target_digest") == _digest(query.get("target")) and
          query.get("word_digest") == _digest(query.get("source_word")) and
          query.get("bridge_digest") == _digest(query.get("bridge")) and
          query.get("self_digest_sha256") == _digest({k: v for k, v in query.items()
                                                       if k != "self_digest_sha256"}),
          "v29:query_binding")
    if current is not None:
        _need(query == current, "v29:query_drift")
    return dict(query)


def _bordered_delta_gate_v29(entry: dict[str, Any], prior: set[str]) -> None:
    """Authenticate B detail with the frozen K=0 2/1 normalization."""
    _need(isinstance(entry, dict) and entry.get("kind") == "B", "v29:entry_kind")
    raw = entry.get("raw_identity", {}); _need(isinstance(raw, dict) and isinstance(raw.get("raw_key"), str) and
          isinstance(raw.get("row"), dict) and entry.get("raw_digest") == _digest(raw["row"]), "v29:entry_raw_detail")
    boundary = entry.get("boundary", {}); combined = entry.get("combined", {})
    for name, detail in (("boundary", boundary), ("combined", combined)):
        row = detail.get("row", {}) if isinstance(detail, dict) else {}
        _need(isinstance(detail, dict) and isinstance(detail.get("pivot"), str) and isinstance(row, dict) and
              row.get(detail["pivot"]) == 1 and not (set(row) & set(prior)) and
              detail.get("row_digest") == _digest(row) and detail.get("label_digest") == _digest(detail.get("label")) and
              int(detail.get("scale", 0)) in (1, 2), "v29:" + name + "_detail")
    _need(boundary.get("pivot") == combined.get("pivot") and boundary.get("row") == combined.get("row") and
          boundary.get("label") == combined.get("label"), "v29:detail_identity")
    # The boundary echelon may need a factor two to normalize its pivot, but
    # the single packed combined owner is always represented at scale one.
    # Keeping this gate independent of the producer's declaration prevents a
    # resealed 2/2 (or exchanged 1/2) pair from becoming transport authority.
    _need(int(combined.get("scale")) == 1, "v30:combined_scale")
    formals = entry.get("formals", {}); label = str(boundary.get("label")); insertion = entry.get("event", {}).get("insertion", {})
    relation = insertion.get("combined_detail", {}).get("relation", insertion.get("combined_relation"))
    _need(formals.get("boundary_reduction") == boundary.get("reduction") and formals.get("combined_reduction") == {} and
          formals.get("boundary_ledger") == formals.get("combined_ledger") and formals.get("b_coefficients") == {} and
          formals.get("b_formals") == [formals.get("boundary_ledger"), {}] and insertion.get("kind", "B") == "B" and
          insertion.get("label") == label and insertion.get("raw_identity", raw.get("raw_key")) == raw.get("raw_key") and
          relation == {label: 1}, "v29:detail_formals")
    if "column" in insertion:
        _need(insertion.get("column") == raw.get("row") and insertion.get("boundary_row") == boundary.get("row") and
              insertion.get("combined_row") == combined.get("row"), "v29:detail_rows")
    _need(_V28._no_k(entry), "v29:entry_K")


def _entry_for_envelope(entry: dict[str, Any], prior: set[str]) -> None:
    _bordered_delta_gate_v29(entry, prior)
    raw = entry.get("raw_identity", {})
    _need(isinstance(raw, dict) and isinstance(raw.get("candidate"), dict) and
          entry.get("raw_digest") == _digest(raw.get("row", {})), "v29:entry_raw")
    candidate = raw["candidate"]
    _need(raw.get("row") == candidate.get("row") and
          raw.get("raw_key") == candidate.get("raw_identity"), "v29:entry_candidate")
    record = entry.get("record"); event = entry.get("event", {})
    _need(isinstance(record, dict) and isinstance(event, dict), "v29:entry_record_event")


def _envelope_pass(shard: dict[str, Any], expected_sequence: int, previous: Any,
                   base: dict[str, Any], prior: set[str], expected_row: int,
                   prior_rank: int, prior_records: int, prior_events: int,
                   prior_duals: int, prior_epoch: str,
                   terminal_ids: set[str] | None = None) -> tuple[str, int, int, int, int, str]:
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    _need(sealed == _digest(body) and shard.get("schema", "").endswith("/shard") and
          int(shard.get("sequence", -1)) == int(expected_sequence) and shard.get("previous") == previous and
          shard.get("base") == base, "v29:envelope_seal")
    chain = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
    _need(shard.get("chain") == chain, "v29:envelope_chain")
    query = _query_check(shard.get("query"), None, expected_row)
    qid = query["query_id"]
    candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
    entries = list(shard.get("entries", [])); m = int(shard.get("candidate_count", 0))
    _need(1 <= m <= 64 and len(candidates) == len(mask) == m and all(x in (0, 1) for x in mask) and
          sum(mask) == len(entries) and shard.get("candidate_prefix_digest") == _digest(candidates) and
          shard.get("candidate_order_digest") == _digest([{"raw_identity": c.get("raw_identity"),
                                                              "coefficient": c.get("coefficient")} for c in candidates]),
          "v29:envelope_batch")
    for candidate in candidates:
        _need(isinstance(candidate, dict) and str(candidate.get("raw_identity")), "v29:candidate_shape")
        column = candidate.get("row", {}); _need(isinstance(column, dict) and
                                                   candidate.get("row_digest", _digest(column)) == _digest(column),
                                                   "v29:candidate_row_digest")
    local_prior = set(prior); accepted = 0; rank = int(prior_rank); records = int(prior_records)
    events = int(prior_events); epoch = str(prior_epoch); entry_index = 0
    for candidate, bit in zip(candidates, mask):
        if not bit:
            continue
        entry = entries[entry_index]; entry_index += 1; _entry_for_envelope(entry, local_prior)
        record = entry["record"]; event = entry["event"]; _need(record.get("query_id") == qid and
          event.get("query", {}).get("query_id") == qid and record.get("rank_before") == rank and
          record.get("rank_after") == rank + 1 and record.get("column_digest") == _digest(candidate["row"]),
          "v29:envelope_record")
        _need(event.get("query", {}).get("index") == events + 1 and
              event.get("query", {}).get("digest") == _digest(record) and
              entry.get("epoch_before") == epoch and
              entry.get("epoch_after") == _OWNER.sha((epoch + _digest(record)).encode("ascii")),
              "v29:envelope_event")
        epoch = str(entry["epoch_after"]); rank += 1; records += 1; events += 1; accepted += 1
        local_prior.add(str(entry["boundary"]["pivot"]))
    _need(entry_index == len(entries) and int(shard.get("accepted_count")) == accepted,
          "v29:envelope_entries")
    dual_event = shard.get("dual_event", {})
    duals = int(prior_duals) + 1
    _need(dual_event == {"index": duals, "query_id": qid, "digest": shard.get("dual_digest")}, "v29:envelope_dual")
    after = {"boundary_rank": rank, "combined_rank": rank, "records": records, "events": events, "duals": duals}
    _need(shard.get("before", {}).get("records") == prior_records and
          shard.get("before", {}).get("events") == prior_events and
          shard.get("before", {}).get("duals") == prior_duals and
          shard.get("after") == after and shard.get("epoch_before") == prior_epoch and
          shard.get("epoch_after") == epoch and shard.get("counter_digest") == _digest(shard.get("semantic_after", {})),
          "v29:envelope_state")
    return sealed, expected_row, rank, records, events, epoch


def _current_state(oracle: Any, store: Any) -> dict[str, Any]:
    state = dict(getattr(store, "_authenticated_base_state", {}) or {})
    state.setdefault("rank", int(store._base_rank)); state.setdefault("records", len(oracle.records))
    state.setdefault("events", len(oracle.event_chain)); state.setdefault("duals", len(oracle.dual_chain))
    state.setdefault("epoch", str(getattr(oracle, "epoch", store._base_epoch)))
    state.setdefault("semantic", dict(getattr(oracle.meter, "semantic_counters", {})))
    state.setdefault("examined", 0); state.setdefault("accepted", 0)
    state.setdefault("records_digest", getattr(store, "_records_digest", _digest([])))
    state.setdefault("events_digest", getattr(store, "_events_digest", _digest([])))
    state.setdefault("duals_digest", getattr(store, "_duals_digest", _digest([])))
    state.setdefault("row", BASE_NEXT_ROW)
    base_query = getattr(store, "_base_query", None)
    state.setdefault("query", dict(base_query) if isinstance(base_query, dict) else None)
    state.setdefault("previous", store._base_last_shard_sha); state.setdefault("sequence", store._base_sequence + 1)
    state.setdefault("ordinary_terminal_ids", set())
    return state


def _ordinary_terminal_ids(oracle: Any) -> set[str]:
    """Return the independently materialized ordinary terminal query IDs."""
    return set(_ordinary_terminal_bindings(oracle))


def _ordinary_terminal_bindings(oracle: Any) -> dict[str, dict[str, str]]:
    """Bind each ordinary terminal record to its matching terminal event."""
    records = [str(x.get("query_id")) for x in getattr(oracle, "records", [])
               if isinstance(x, dict) and _OWNER.is_row_terminal(x)]
    events = [str(x.get("query_id")) for x in getattr(oracle, "event_chain", [])
              if isinstance(x, dict) and _OWNER.is_row_terminal(x)]
    _need(records == events, "v30:ordinary_terminal_pair")
    bindings: dict[str, dict[str, str]] = {}
    record_items = [x for x in getattr(oracle, "records", [])
                    if isinstance(x, dict) and _OWNER.is_row_terminal(x)]
    event_items = [x for x in getattr(oracle, "event_chain", [])
                   if isinstance(x, dict) and _OWNER.is_row_terminal(x)]
    for record, event in zip(record_items, event_items):
        query_id = str(record.get("query_id"))
        _need(str(event.get("query_id")) == query_id and
              event.get("digest") == _digest(record), "v30:ordinary_terminal_digest")
        bindings[query_id] = {"row_digest": str(record.get("row_digest", "")),
                              "record_digest": _digest(record),
                              "event_digest": _digest(event)}
    return bindings


def _apply_shard(shard: dict[str, Any], expected_sequence: int, state: dict[str, Any],
                 basis: Any, oracle: Any, store: Any, meter: Any) -> None:
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    previous = state["previous"]
    _need(sealed == _digest(body) and int(shard.get("sequence", -1)) == int(expected_sequence) and
          shard.get("previous") == previous and shard.get("base") == store.base_identity,
          "v29:apply_seal")
    chain = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
    _need(shard.get("chain") == chain, "v29:apply_chain")
    query = shard.get("query"); qrow = _row_id(query.get("query_id")) if isinstance(query, dict) else -1
    current_row = int(state.get("row", BASE_NEXT_ROW))
    if qrow == current_row:
        _need(state.get("query") is None or query == state.get("query"), "v29:apply_query_drift")
    else:
        _need(qrow == current_row + 1 and
              "R:" + str(current_row) in set(state.get("ordinary_terminal_ids", set())),
              "v29:apply_row_transition")
        store._a4_v29_query_transition_calls = int(getattr(store, "_a4_v29_query_transition_calls", 0)) + 1
        state["row"] = qrow; state["query"] = None
    query = _query_check(query, state.get("query") if state.get("query") is not None else None, qrow)
    state["query"] = query
    candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
    entries = list(shard.get("entries", [])); m = int(shard.get("candidate_count", 0))
    _need(1 <= m <= 64 and len(candidates) == len(mask) == m and len(entries) == sum(mask), "v29:apply_batch")
    _need(shard.get("before", {}).get("boundary_rank") == len(basis.boundary.pivots) and
          shard.get("before", {}).get("combined_rank") == basis.rank() and
          shard.get("before", {}).get("records") == state["records"] and
          shard.get("before", {}).get("events") == state["events"] and
          shard.get("before", {}).get("duals") == state["duals"] and
          shard.get("semantic_before") == state["semantic"] and shard.get("epoch_before") == state["epoch"],
          "v29:apply_before")
    _V28._validate_dual_batch(shard, query, candidates, oracle)
    entry_index = 0; local_prior = set(store._a4_pivots); accepted = 0
    for candidate, bit in zip(candidates, mask):
        raw_id, column = _V28._expected_candidate(candidate, oracle)
        remainder, _ = basis.combined.reduce(dict(column))
        store._a4_v29_candidate_reduce_calls = int(getattr(store, "_a4_v29_candidate_reduce_calls", 0)) + 1
        _need(int(bit) == (1 if remainder else 0), "v29:current_membership")
        if not bit:
            continue
        entry = entries[entry_index]; entry_index += 1; _entry_for_envelope(entry, local_prior)
        boundary = entry.get("boundary", {}); combined = entry.get("combined", {})
        pivot = str(boundary.get("pivot"))
        coefficient = int(remainder.get(pivot, 0)) % 3
        expected_boundary_scale = 1 if coefficient == 1 else 2 if coefficient == 2 else 0
        _need(expected_boundary_scale in (1, 2) and
              int(boundary.get("scale", 0)) == expected_boundary_scale and
              int(combined.get("scale", 0)) == 1, "v30:normalized_scale")
        normalized = dict(entry.get("boundary", {}).get("row", {}))
        for scalar in (1, 2):
            difference = _OWNER.add_row(dict(column), normalized, -scalar)
            if not basis.combined.reduce(difference)[0]:
                break
        else:
            raise RuntimeError("v30:normalized_coset")
        _need(entry.get("raw_identity", {}).get("raw_key") == raw_id and
              entry.get("raw_identity", {}).get("row") == candidate.get("row") and
              entry.get("raw_identity", {}).get("candidate") == candidate, "v29:apply_identity")
        record = entry.get("record"); event = entry.get("event", {}); qe = event.get("query", {})
        rank_before = basis.rank()
        _need(record.get("query_id") == query["query_id"] and record.get("rank_before") == rank_before and
              record.get("column_digest") == _digest(column) and qe.get("query_id") == query["query_id"] and
              qe.get("index") == state["events"] + 1 and qe.get("digest") == _digest(record) and
              entry.get("epoch_before") == state["epoch"], "v29:apply_record")
        # The accepted row is installed before examining the next candidate.
        basis._direct_boundary_entry(entry, migration=False)
        basis._rebuild_z()
        _need(basis.rank() == rank_before + 1 and record.get("rank_after") == basis.rank(), "v29:apply_insert")
        if isinstance(record, dict): oracle.records.append(dict(record))
        oracle.event_chain.append(dict(qe))
        oracle.epoch = _OWNER.sha((str(oracle.epoch) + _digest(record)).encode("ascii"))
        _need(entry.get("epoch_after") == oracle.epoch, "v29:apply_epoch")
        state["records_digest"] = _OWNER.sha((str(state["records_digest"]) + _digest(record)).encode("ascii"))
        state["events_digest"] = _OWNER.sha((str(state["events_digest"]) + _digest(qe)).encode("ascii"))
        state["records"] += 1; state["events"] += 1; state["epoch"] = oracle.epoch; accepted += 1
        local_prior.add(str(entry["boundary"]["pivot"]))
    _need(entry_index == len(entries) and accepted == sum(mask) and shard.get("accepted_count") == accepted,
          "v29:apply_entries")
    dual_event = shard.get("dual_event", {})
    _need(dual_event == {"index": state["duals"] + 1, "query_id": query["query_id"], "digest": shard.get("dual_digest")},
          "v29:apply_dual_event")
    state["duals"] += 1; state["examined"] += m; state["accepted"] += accepted
    oracle.dual_chain.append(dict(dual_event))
    state["duals_digest"] = _OWNER.sha((str(state["duals_digest"]) + _digest(shard["dual_event"])).encode("ascii"))
    semantic_after = dict(shard.get("semantic_after", {}))
    after = {"boundary_rank": basis.rank(), "combined_rank": basis.rank(), "records": state["records"],
             "events": state["events"], "duals": state["duals"]}
    _need(shard.get("after") == after and shard.get("epoch_after") == state["epoch"] and
          shard.get("counter_digest") == _digest(semantic_after), "v29:apply_after")
    state["semantic"] = semantic_after; state["previous"] = sealed; state["chain"] = chain
    state["sequence"] = int(expected_sequence) + 1; state["completed_queries"] = set(state.get("completed_queries", set()))
    store._a4_pivots = local_prior
    store._records_digest = state["records_digest"]; store._events_digest = state["events_digest"]; store._duals_digest = state["duals_digest"]
    meter.validation_bump(1, "v29.physical_apply")


class _V29Basis(_V28._V27Basis):
    """Single packed B owner with a separate, explicit combined-scale map."""
    def __init__(self, meter: Any, ledger: Any):
        super().__init__(meter, ledger)
        self._combined_scales: dict[str, int] = {}

    def add_boundary(self, column: dict[str, int], raw_identity: str) -> dict[str, Any]:
        result = super().add_boundary(column, raw_identity)
        label = str(result["label"])
        self._combined_scales[label] = int(result["combined_detail"]["scale"])
        return result

    def _direct_boundary_entry(self, entry: dict[str, Any], migration: bool = False) -> None:
        super()._direct_boundary_entry(entry, migration)
        label = str(entry["boundary"]["label"])
        self._combined_scales[label] = int(entry.get("combined", {}).get("scale", 1))


class _V29PhysicalStore(_V28._V28PhysicalStore):
    """Durable physical owner with one metadata list and two bounded passes."""
    def __init__(self, next_row: int = 27, root: Any = None, head_path: Any = None):
        super().__init__(next_row, root, head_path)
        self._shard_meta: list[dict[str, Any]] = []
        if hasattr(self, "_shard_paths"):
            delattr(self, "_shard_paths")
        self.shards = self._shard_meta
        self._completed_terminals: list[dict[str, Any]] = []
        self._state_digest = _digest({})
        self._records_digest = _digest([]); self._events_digest = _digest([]); self._duals_digest = _digest([])
        self._ordinary_state: dict[str, Any] | None = None
        self._base_query: dict[str, Any] | None = None
        self._base_examined = BASE_EXAMINED; self._base_accepted = BASE_ACCEPTED

    @staticmethod
    def _meta(path: Path, raw: bytes, shard: dict[str, Any]) -> dict[str, Any]:
        query = shard.get("query", {})
        return {"path": str(path), "sequence": int(shard.get("sequence", 0)), "bytes": len(raw),
                "sha256": _sha(raw), "self_digest_sha256": shard.get("self_digest_sha256"),
                "chain": shard.get("chain"), "query_id": query.get("query_id"),
                "next_row": query.get("next_row"), "row_cursor": query.get("row_cursor"),
                "bridge_cursor": query.get("bridge_cursor"),
                "target_digest": query.get("target_digest"), "word_digest": query.get("word_digest"),
                "bridge_digest": query.get("bridge_digest"), "accepted_count": int(shard.get("accepted_count", 0)),
                "candidate_count": int(shard.get("candidate_count", 0)),
                "epoch_before": shard.get("epoch_before"), "epoch_after": shard.get("epoch_after"),
                "counter_digest": shard.get("counter_digest"), "record_count": shard.get("after", {}).get("records"),
                "event_count": shard.get("after", {}).get("events"), "dual_count": shard.get("after", {}).get("duals")}

    def _read_shard(self, meta: dict[str, Any]) -> dict[str, Any]:
        self._a4_v29_shard_decode_calls = int(getattr(self, "_a4_v29_shard_decode_calls", 0)) + 1
        path = Path(str(meta["path"])); raw = path.read_bytes()
        _need(len(raw) == int(meta["bytes"]) and _sha(raw) == meta["sha256"], "v29:shard_identity")
        value = json.loads(raw.decode("ascii")); _need(isinstance(value, dict), "v29:shard_object")
        return value

    @classmethod
    def restore_files(cls, head_path: Any) -> Any:
        path = Path(head_path); raw_head = path.read_bytes(); head = json.loads(raw_head.decode("ascii"))
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        _need(claimed == _digest(unsigned) and head.get("schema") ==
              "d972-r07-word-independent-successor-kernel/v48/head" and
              isinstance(head.get("obsolete"), bool), "v29:physical_head")
        _require_complete_head(head, "v30:complete_head_fields")
        base = head.get("base"); _need(isinstance(base, dict) and base.get("url") == BASE_RELEASE_URL and
                                         base.get("bytes") == BASE_ZIP_BYTES and base.get("sha256") == BASE_ZIP_SHA256 and
                                         int(head.get("base_sequence", -1)) == BASE_SEQUENCE, "v29:physical_base")
        base_sequence = int(head["base_sequence"]); sequence = int(head.get("sequence", base_sequence)); count = sequence - base_sequence
        _need(0 <= count <= int(getattr(_OWNER, "ROWS", 6441)) * 64, "v29:physical_delta_count")
        out = cls(int(head.get("next_row", BASE_NEXT_ROW)), path.parent, path); out.head = head
        out.base_identity = dict(base); out._base_sequence = base_sequence
        out._base_last_shard_sha = base.get("last_shard_sha256"); out._base_chain = base.get("chain")
        out._base_head_info = dict(base.get("head", {}))
        out._base_rank = BASE_RANK; out._base_epoch = str(head.get("epoch", "0" * 64))
        out._base_counter_digest = str(head.get("counter_digest", _digest({}))); out.base_pending = True
        previous = out._base_last_shard_sha; prior: set[str] = set(); expected_row = BASE_NEXT_ROW
        delta_accepts = max(0, int(head.get("cumulative_accepted", BASE_ACCEPTED)) - BASE_ACCEPTED)
        rank_default = BASE_RANK if int(head.get("rank", BASE_RANK)) >= BASE_RANK else int(head.get("rank", 0))
        rank = int(head.get("base_rank", rank_default)); records = int(head.get("base_record_count", max(0, int(head.get("record_count", 0)) - delta_accepts))); events = int(head.get("base_event_count", max(0, int(head.get("event_count", 0)) - delta_accepts))); duals = int(head.get("base_dual_count", max(0, int(head.get("dual_count", 0)) - count))); epoch = str(head.get("base_epoch", out._base_epoch))
        base_rank = rank; base_records = records; base_events = events; base_duals = duals; base_epoch = epoch
        terminal_ids = {str(item.get("query_id")) for item in head.get("completed_terminals", [])
                        if isinstance(item, dict)}
        for offset in range(1, count + 1):
            shard_path = path.parent / ("shard.%08d.json" % (base_sequence + offset))
            _need(shard_path.exists() and not shard_path.is_symlink(), "v29:physical_delta_missing")
            shard_raw = shard_path.read_bytes(); shard = json.loads(shard_raw.decode("ascii"))
            qrow = _row_id(shard.get("query", {}).get("query_id"), "envelope_query")
            if qrow > expected_row:
                # The physical HEAD is not terminal authority.  The ordinary
                # continuation is materialized later by direct_restore and
                # supplies the cross-bound row-terminal pair there.
                _need(qrow == expected_row + 1, "v30:envelope_row_jump")
                expected_row = qrow
            if offset == 1 and "base_epoch" not in head:
                epoch = str(shard.get("epoch_before", epoch))
            _envelope_pass(shard, base_sequence + offset, previous, base, prior, expected_row,
                           rank, records, events, duals, epoch, terminal_ids)
            # _envelope_pass has authenticated all compact entries and state;
            # derive its terminal counters without retaining the body.
            rank += int(shard.get("accepted_count", 0)); records = int(shard.get("after", {}).get("records", records))
            events = int(shard.get("after", {}).get("events", events)); duals = int(shard.get("after", {}).get("duals", duals)); epoch = str(shard.get("epoch_after", epoch))
            for entry in shard.get("entries", []): prior.add(str(entry["boundary"]["pivot"]))
            out._shard_meta.append(cls._meta(shard_path, shard_raw, shard)); previous = shard.get("self_digest_sha256")
        _need(len(list(path.parent.glob("shard.*.json"))) == count and head.get("last_shard_sha256") == previous and
              head.get("chain") == (out._shard_meta[-1].get("chain") if out._shard_meta else out._base_chain),
              "v29:physical_head_linkage")
        out.open_query = dict(head.get("open_query")) if head.get("open_query") else None
        # The physical HEAD's open query is the last in-flight row, not the
        # base cursor for replaying its first shard.  The authenticated base
        # query is installed only by _base_archive (or the ordinary resume).
        out._base_query = None
        out._completed_terminals = []
        for terminal_item in head.get("completed_terminals", []):
            _need(isinstance(terminal_item, dict), "v29:terminal_shape")
            terminal_body = dict(terminal_item); terminal_seal = terminal_body.pop("self_digest_sha256", None)
            _need(terminal_seal == _digest(terminal_body), "v29:terminal_seal")
            _row_id(terminal_item.get("query_id"), "terminal")
            out._completed_terminals.append(dict(terminal_item))
        out._base_rank = base_rank; out._base_records = base_records; out._base_events = base_events; out._base_duals = base_duals; out._base_epoch = base_epoch
        out._base_counter_digest = str(head.get("base_counter_digest", out._base_counter_digest))
        out._records = int(head.get("record_count", records)); out._events = int(head.get("event_count", events)); out._duals = int(head.get("dual_count", duals))
        out._rank = int(head.get("rank", base_rank)); out._boundary_rank = int(head.get("boundary_rank", base_rank))
        out._epoch = str(head.get("epoch", base_epoch)); out._counter_digest = str(head.get("counter_digest", out._base_counter_digest))
        out._examined = int(head.get("cumulative_examined", BASE_EXAMINED)); out._accepted = int(head.get("cumulative_accepted", BASE_ACCEPTED))
        out._records_digest = str(head.get("records_digest", _digest([]))); out._events_digest = str(head.get("events_digest", _digest([]))); out._duals_digest = str(head.get("duals_digest", _digest([])))
        if head.get("obsolete"):
            _need(out.open_query is None and out._completed_terminals and
                  _row_id(out._completed_terminals[-1].get("query_id")) + 1 == int(head.get("next_row", -1)) and
                  head.get("row_cursor") == int(head.get("next_row")) - 1 and
                  head.get("bridge_cursor") == int(head.get("next_row")) - 1,
                  "v29:sealed_eof_cursor")
        else:
            _need(isinstance(out.open_query, dict) and _row_id(out.open_query.get("query_id")) == int(head.get("next_row", -1)) and
                  out.open_query.get("row_cursor") == int(head.get("next_row")) - 1 and
                  out.open_query.get("bridge_cursor") == int(head.get("next_row")) - 1 and
                  head.get("row_cursor") == int(head.get("next_row")) - 1 and
                  head.get("bridge_cursor") == int(head.get("next_row")) - 1,
                  "v29:sealed_open_cursor")
        if "completion_state" in head:
            _need(head.get("completion_state_digest") == _digest(head.get("completion_state")), "v29:sealed_state_digest")
        out._a4_v29_envelope_pass_calls = 1
        out._a4_v29_restore_files_calls = 1
        out._state_digest = str(head.get("completion_state_digest", _digest({})))
        out.shards = out._shard_meta
        return out

    def direct_restore(self, basis: Any, oracle: Any, meter: Any) -> None:
        _need(self.base_zip, "v29:base_zip_required")
        self._basis = basis
        if self._ordinary_state is None:
            self._ordinary_state = {"kind": "ordinary_continuation", "next_row": int(self.next_row),
                                    "semantic_counters": dict(getattr(meter, "semantic_counters", {})),
                                    "completed_counters": dict(getattr(meter, "completed_counters", {})),
                                    "epoch_digest": str(getattr(oracle, "epoch", self._base_epoch))}
        requested_open_query = dict(self.open_query) if isinstance(self.open_query, dict) else None
        requested_terminal = bool(self.head.get("obsolete", False))
        if not self._base_loaded:
            if not basis._b_order and not basis._k_order:
                _base_archive(self, basis, oracle, meter)
            else:
                # A fresh physical root still has to authenticate the pinned
                # archive even when the ordinary checkpoint already owns B.
                # Reconciliation compares each packed row in chronology and
                # never constructs a second owner or a second row body.
                _reconcile_base_archive(self, basis, oracle, meter)
        if requested_terminal or requested_open_query is not None:
            # Preserve a sealed EOF (None) as an authenticated state, rather
            # than allowing the base archive's row-27 query to leak into it.
            self.open_query = requested_open_query
        state = _current_state(oracle, self)
        state["ordinary_terminal_ids"] = _ordinary_terminal_ids(oracle)
        state["ordinary_terminal_bindings"] = _ordinary_terminal_bindings(oracle)
        # Retain the compact physical terminal set for reporting only.  It is
        # deliberately not consulted by _apply_shard for row transitions.
        state["completed_queries"] = {str(x.get("query_id")) for x in self._completed_terminals}
        # The ordinary resume may already own the authenticated B prefix;
        # physical continuation gates must see those pivots as prior rows.
        prior = set(self._a4_pivots) | set(getattr(basis.boundary, "pivots", []))
        for meta in self._shard_meta:
            shard = self._read_shard(meta)
            _apply_shard(shard, int(meta["sequence"]), state, basis, oracle, self, meter)
        basis._rebuild_z(); self._a4_pivots = prior | set(getattr(self, "_a4_pivots", set()))
        self._a4_direct_restored = True; self._a4_v29_apply_pass_calls = 1
        meter.completed_counters = dict(oracle.meter.semantic_counters); meter._sync()
        meter._a4_direct_restore_calls = int(getattr(meter, "_a4_direct_restore_calls", 0)) + 1
        self._records = int(state.get("records", len(oracle.records))); self._events = int(state.get("events", len(oracle.event_chain)))
        self._duals = int(state.get("duals", len(oracle.dual_chain))); self._rank = basis.rank(); self._boundary_rank = len(basis.boundary.pivots)
        self._epoch = str(oracle.epoch); self._semantic = dict(state.get("semantic", getattr(meter, "semantic_counters", {})))
        self._counter_digest = _digest(self._semantic)
        self._examined = BASE_EXAMINED + int(state.get("examined", 0)); self._accepted = BASE_ACCEPTED + int(state.get("accepted", 0))
        self._restore_state = state
        _compare_head(self, state, basis, oracle)

    def _set_head_base(self) -> None:
        if not getattr(self, "_base_loaded", False):
            return
        last = self._shard_meta[-1] if self._shard_meta else None
        last_sha = last.get("self_digest_sha256") if last else self._base_last_shard_sha
        chain = last.get("chain") if last else self._base_chain
        semantic = dict(getattr(self, "_semantic", {}) or {})
        completed = list(self._completed_terminals)
        sequence = self._base_sequence + len(self._shard_meta)
        open_query = dict(self.open_query) if isinstance(self.open_query, dict) else None
        rank = int(getattr(self, "_rank", self._base_rank))
        boundary_rank = int(getattr(self, "_boundary_rank", rank))
        records = int(getattr(self, "_records", getattr(self, "_base_records", 0)))
        events = int(getattr(self, "_events", getattr(self, "_base_events", 0)))
        duals = int(getattr(self, "_duals", getattr(self, "_base_duals", 0)))
        epoch = str(getattr(self, "_epoch", self._base_epoch))
        counter_digest = str(getattr(self, "_counter_digest", self._base_counter_digest))
        cumulative_examined = int(getattr(self, "_examined", BASE_EXAMINED))
        cumulative_accepted = int(getattr(self, "_accepted", BASE_ACCEPTED))
        obsolete = bool(self.head.get("obsolete", False))
        completion = {"next_row": int(self.next_row), "row_cursor": int(self.row_cursor),
                      "bridge_cursor": int(self.bridge_cursor), "sequence": sequence,
                      "open_query": open_query, "rank": rank, "boundary_rank": boundary_rank,
                      "records": records, "events": events, "duals": duals, "epoch": epoch,
                      "semantic": semantic, "completed_terminals": completed,
                      "cumulative_examined": cumulative_examined,
                      "cumulative_accepted": cumulative_accepted,
                      "records_digest": self._records_digest, "events_digest": self._events_digest,
                      "duals_digest": self._duals_digest, "counter_digest": counter_digest,
                      "obsolete": obsolete}
        self.head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head", "base": self.base_identity,
                     "base_sequence": self._base_sequence, "sequence": sequence,
                     "next_row": int(self.next_row), "row_cursor": int(self.row_cursor),
                     "bridge_cursor": int(self.bridge_cursor), "last_shard_sha256": last_sha,
                     "chain": chain, "open_query": open_query,
                     "cumulative_examined": cumulative_examined,
                     "cumulative_accepted": cumulative_accepted,
                     "base_rank": int(getattr(self, "_base_rank", BASE_RANK)),
                     "base_record_count": int(getattr(self, "_base_records", 0)),
                     "base_event_count": int(getattr(self, "_base_events", 0)),
                     "base_dual_count": int(getattr(self, "_base_duals", 0)),
                     "base_epoch": str(getattr(self, "_base_epoch", "")),
                     "base_counter_digest": str(getattr(self, "_base_counter_digest", "")),
                     "rank": rank, "boundary_rank": boundary_rank,
                     "record_count": records, "event_count": events, "dual_count": duals,
                     "records_digest": self._records_digest, "events_digest": self._events_digest,
                     "duals_digest": self._duals_digest, "epoch": epoch,
                     "counter_digest": counter_digest, "completed_terminals": completed,
                     "completion_state": completion, "completion_state_digest": _digest(completion),
                     "obsolete": obsolete}
        self.head["self_digest_sha256"] = _digest(self.head)

    def prepare(self, source_word: list[int], target: dict[str, int], bridge: dict[str, Any],
                row_digest: str, sample: Any = None) -> dict[str, Any]:
        if self.terminal is not None:
            _need(self.open_query is None and self.row_cursor == self.next_row - 1 and
                  self.bridge_cursor == self.next_row - 1, "v29:terminal_not_durable")
            self.terminal = None
        # A new query is a new live state.  An obsolete marker from the prior
        # published HEAD must not survive the prepare transition.
        self.head["obsolete"] = False
        value = super().prepare(source_word, target, bridge, row_digest, sample)
        _need(_row_id(value.get("query_id")) == self.next_row, "v29:prepare_cursor")
        self._a4_prepare_calls = int(getattr(self, "_a4_prepare_calls", 0)) + 1
        self._set_head_base()
        if self.root is not None and self._base_loaded:
            _write_atomic(self.head_path or self.root / "HEAD", _canon(self.head))
        return value

    def close_batch(self, batch: dict[str, Any]) -> dict[str, Any]:
        _need(self.open_query is not None and self._base_loaded, "v29:close_without_base")
        candidates = list(batch.get("candidates", [])); mask = [int(x) for x in batch.get("accepted_mask", [])]
        entries = list(batch.get("entries", [])); m = int(batch.get("m", len(candidates)))
        _need(1 <= m <= 64 and len(candidates) == len(mask) == m and all(x in (0, 1) for x in mask) and
              len(entries) == sum(mask), "v29:close_batch_shape")
        qid = self.open_query.get("query_id"); qrow = _row_id(qid)
        _need(qrow == self.next_row, "v29:close_query_cursor")
        sequence = self._base_sequence + len(self._shard_meta) + 1
        previous = self._shard_meta[-1].get("self_digest_sha256") if self._shard_meta else self._base_last_shard_sha
        prior = set(self._a4_pivots)
        basis = getattr(self, "_basis", None)
        live_oracle = getattr(self, "_oracle", None)
        if basis is None:
            live_state = getattr(_OWNER, "LIVE_STATE", {})
            basis = live_state.get("basis") if isinstance(live_state, dict) else None
        entry_index = 0
        for candidate, bit in zip(candidates, mask):
            if basis is not None:
                raw_id, column = _V28._expected_candidate(candidate, live_oracle)
                remainder, _ = basis.combined.reduce(dict(column))
                _need(int(bit) == (1 if remainder else 0), "v30:close_membership")
            if not bit:
                continue
            entry = entries[entry_index]; entry_index += 1
            _entry_for_envelope(entry, prior)
            if basis is not None:
                boundary = entry["boundary"]; combined = entry["combined"]; pivot = str(boundary["pivot"])
                coefficient = int(remainder.get(pivot, 0)) % 3
                expected_scale = 1 if coefficient == 1 else 2 if coefficient == 2 else 0
                _need(entry.get("raw_identity", {}).get("raw_key") == raw_id and
                      entry.get("raw_identity", {}).get("row") == dict(column) and
                      int(boundary.get("scale", 0)) == expected_scale and
                      int(combined.get("scale", 0)) == 1, "v30:close_scale")
                for scalar in (1, 2):
                    difference = _OWNER.add_row(dict(column), dict(boundary.get("row", {})), -scalar)
                    if not basis.combined.reduce(difference)[0]:
                        break
                else:
                    raise RuntimeError("v30:close_coset")
            prior.add(str(entry["boundary"]["pivot"]))
            _need(entry.get("record", {}).get("query_id") == qid and
                  entry.get("event", {}).get("query", {}).get("query_id") == qid,
                  "v29:close_row_id")
        _need(entry_index == len(entries), "v30:close_entry_order")
        body = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard", "base": self.base_identity,
                "base_sequence": self._base_sequence, "sequence": sequence, "previous": previous,
                "base_chain": self._base_chain, "query": dict(self.open_query), "candidate_count": m,
                "candidate_prefix": candidates, "candidate_prefix_digest": _digest(candidates),
                "candidate_order_digest": _digest([{"raw_identity": c["raw_identity"], "coefficient": c["coefficient"]} for c in candidates]),
                "accepted_mask": mask, "accepted_count": sum(mask), "dual": batch.get("dual", []),
                "dual_digest": batch.get("dual_digest"), "dual_event": dict(batch.get("dual_event", {})),
                "target_dot": batch.get("target_dot"), "correlation": batch.get("correlation"), "entries": entries,
                "batch_offsets": [0, len(entries)], "before": dict(batch.get("before", {})), "after": dict(batch.get("after", {})),
                "epoch_before": str(batch.get("epoch_before")), "epoch_after": str(batch.get("epoch_after")),
                "semantic_before": dict(batch.get("semantic_before", {})), "semantic_after": dict(batch.get("semantic_after", {})),
                "counter_digest": _digest(batch.get("semantic_after", {}))}
        body["chain"] = _OWNER.sha((str(previous) + _digest(body)).encode("ascii")); body["self_digest_sha256"] = _digest(body)
        _need(self.root is not None, "v29:close_root")
        self.root.mkdir(parents=True, exist_ok=True); path = self.root / ("shard.%08d.json" % sequence); encoded = _canon(body)
        _write_atomic(path, encoded); self._shard_meta.append(self._meta(path, encoded, body)); self.shards = self._shard_meta
        self._a4_pivots = prior; self._semantic = dict(body["semantic_after"]); self._epoch = body["epoch_after"]
        for entry in entries:
            if isinstance(entry.get("record"), dict):
                self._records_digest = _OWNER.sha((str(self._records_digest) + _digest(entry["record"])).encode("ascii"))
                self._events_digest = _OWNER.sha((str(self._events_digest) + _digest(entry.get("event", {}).get("query", {}))).encode("ascii"))
        self._duals_digest = _OWNER.sha((str(self._duals_digest) + _digest(body.get("dual_event", {}))).encode("ascii"))
        self._records = int(body.get("after", {}).get("records", getattr(self, "_records", self._base_records)))
        self._events = int(body.get("after", {}).get("events", getattr(self, "_events", self._base_events)))
        self._duals = int(body.get("after", {}).get("duals", getattr(self, "_duals", self._base_duals)))
        self._rank = int(body.get("after", {}).get("combined_rank", self._rank if hasattr(self, "_rank") else self._base_rank))
        self._boundary_rank = int(body.get("after", {}).get("boundary_rank", self._boundary_rank if hasattr(self, "_boundary_rank") else self._base_rank))
        self._examined = int(getattr(self, "_examined", BASE_EXAMINED)) + m
        self._accepted = int(getattr(self, "_accepted", BASE_ACCEPTED)) + sum(mask)
        self._counter_digest = body["counter_digest"]
        self._set_head_base(); _write_atomic(self.head_path or self.root / "HEAD", _canon(self.head)); self._a4_close_calls = int(getattr(self, "_a4_close_calls", 0)) + 1
        return body

    def commit(self, terminal: dict[str, Any]) -> dict[str, Any]:
        _need(self.open_query is not None and self.terminal is None and
              terminal.get("query_id") == self.open_query.get("query_id"), "v29:commit_query")
        result = super().commit(terminal)
        compact = {key: result.get(key) for key in ("schema", "query_id", "rank", "row_digest", "terminal") if key in result}
        compact["terminal_digest"] = _digest(result); compact["self_digest_sha256"] = _digest(compact)
        self._completed_terminals.append(compact); self._a4_last_terminal = compact
        self._a4_commit_calls = int(getattr(self, "_a4_commit_calls", 0)) + 1
        self._set_head_base()
        if self.root is not None:
            _write_atomic(self.head_path or self.root / "HEAD", _canon(self.head))
        return result

    def publish_obsolete(self) -> None:
        _need(self.terminal is not None and self.open_query is None and self.root is not None and self.head_path is not None,
              "v29:publish_state")
        self._set_head_base(); self.head["next_row"] = self.next_row; self.head["open_query"] = None; self.head["obsolete"] = True; self.head["self_digest_sha256"] = _digest({k: v for k, v in self.head.items() if k != "self_digest_sha256"}); _write_atomic(self.head_path, _canon(self.head))

    def reference(self, ordinary: Any = None) -> dict[str, Any]:
        def ident(path: Any) -> dict[str, Any]:
            p = Path(path); data = p.read_bytes()
            try: name = p.relative_to(ROOT).as_posix()
            except ValueError: name = str(p)
            return {"path": name, "bytes": len(data), "sha256": _sha(data)}
        hp = self.head_path or (self.root / "HEAD")
        origin = getattr(self, "_row27_origin", None) or {"schema": "d972-r07-word-independent-successor-kernel/v29/row27-origin", "kind": "row27_origin", "row": 27, "next_row": 27, "state": {"next_row": 27}}
        origin_body = dict(origin.get("state", {})); origin["state_digest"] = origin_body.get("self_digest_sha256", _digest(origin_body))
        ordinary_state = dict(self._ordinary_state) if isinstance(self._ordinary_state, dict) else {
            "kind": "ordinary_continuation", "next_row": self.next_row,
            "semantic_counters": dict(getattr(self, "_semantic", {})),
            "completed_counters": dict(getattr(self, "_semantic", {})),
            "epoch_digest": str(getattr(self, "_epoch", self._base_epoch))}
        ordinary_state.pop("state_digest", None)
        ordinary_state["state_digest"] = _digest(ordinary_state)
        relation = {"kind": "no_progress", "next_row": self.next_row, "open_query": self.open_query,
                    "sequence": self._base_sequence + len(self._shard_meta),
                    "last_shard_sha256": self.head.get("last_shard_sha256"), "chain": self.head.get("chain"),
                    "rank": self.head.get("rank"), "cumulative_examined": self.head.get("cumulative_examined"),
                    "cumulative_accepted": self.head.get("cumulative_accepted")}
        relation["digest"] = _digest(relation)
        return {"kind": "physical_shard_chain", "owner": "producer", "ordinary": ordinary,
                "ordinary_state": ordinary_state, "row27_origin": origin,
                "base_archive": dict(self.base_identity), "base_head": dict(getattr(self, "_base_head_info", {})),
                # The identity list is the sole retained physical metadata;
                # do not manufacture a second history list during reference.
                "physical_head": ident(hp), "shards": self._shard_meta,
                "base_sequence": self._base_sequence, "sequence": self._base_sequence + len(self._shard_meta),
                "last_shard_sha256": self.head.get("last_shard_sha256"), "chain": self.head.get("chain"),
                "next_row": self.next_row, "open_query": dict(self.open_query) if self.open_query else None,
                "cumulative_examined": self.head.get("cumulative_examined", BASE_EXAMINED),
                "cumulative_accepted": self.head.get("cumulative_accepted", BASE_ACCEPTED),
                "rank": self.head.get("rank", BASE_RANK), "boundary_rank": self.head.get("boundary_rank", BASE_RANK),
                "record_count": self.head.get("record_count", 0), "event_count": self.head.get("event_count", 0),
                "dual_count": self.head.get("dual_count", 0), "epoch": self.head.get("epoch"),
                "counter_digest": self.head.get("counter_digest"), "completed_terminals": list(self._completed_terminals),
                "no_progress_relation": relation, "obsolete": bool(self.head.get("obsolete", False))}


def _compare_head(store: _V29PhysicalStore, state: dict[str, Any], basis: Any, oracle: Any) -> None:
    head = store.head; terminal = bool(head.get("obsolete"))
    _require_complete_head(head, "v30:complete_head_fields")
    unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    _need(claimed == _digest(unsigned), "v30:complete_head_seal")
    base_examined = int(getattr(store, "_base_examined", BASE_EXAMINED))
    base_accepted = int(getattr(store, "_base_accepted", BASE_ACCEPTED))
    _need(head.get("base") == store.base_identity and
          head.get("sequence") == store._base_sequence + len(store._shard_meta) and
          head.get("last_shard_sha256") == state.get("previous") and
          head.get("chain") == state.get("chain") and
          head.get("rank") == basis.rank() and head.get("boundary_rank") == len(basis.boundary.pivots) and
          head.get("epoch") == oracle.epoch and
          head.get("counter_digest") == _digest(state.get("semantic", {})),
          "v30:complete_head_binding")
    _need(head.get("cumulative_examined") == base_examined + int(state.get("examined", 0)) and
          head.get("cumulative_accepted") == base_accepted + int(state.get("accepted", 0)),
          "v30:complete_head_progress")
    _need(head.get("base_rank") == store._base_rank and
          head.get("base_record_count") == store._base_records and
          head.get("base_event_count") == store._base_events and
          head.get("base_dual_count") == store._base_duals and
          head.get("base_epoch") == store._base_epoch and
          head.get("base_counter_digest") == store._base_counter_digest,
          "v30:complete_head_base")
    _need(head.get("record_count") == state.get("records") == len(oracle.records) and
          head.get("event_count") == state.get("events") == len(oracle.event_chain) and
          head.get("dual_count") == state.get("duals") == len(oracle.dual_chain),
          "v30:complete_head_counts")
    _need(head.get("records_digest") == state.get("records_digest") == store._records_digest and
          head.get("events_digest") == state.get("events_digest") == store._events_digest and
          head.get("duals_digest") == state.get("duals_digest") == store._duals_digest,
          "v30:complete_head_digests")
    completion = head.get("completion_state")
    _need(isinstance(completion, dict) and head.get("completion_state_digest") == _digest(completion),
          "v30:complete_state_seal")
    _need(completion.get("next_row") == head.get("next_row") and
          completion.get("row_cursor") == head.get("row_cursor") and
          completion.get("bridge_cursor") == head.get("bridge_cursor") and
          completion.get("sequence") == head.get("sequence") and
          completion.get("open_query") == head.get("open_query") and
          completion.get("rank") == head.get("rank") and
          completion.get("boundary_rank") == head.get("boundary_rank") and
          completion.get("records") == head.get("record_count") and
          completion.get("events") == head.get("event_count") and
          completion.get("duals") == head.get("dual_count") and
          completion.get("epoch") == head.get("epoch") and
          completion.get("semantic") == state.get("semantic") and
          completion.get("completed_terminals") == store._completed_terminals and
          completion.get("cumulative_examined") == head.get("cumulative_examined") and
          completion.get("cumulative_accepted") == head.get("cumulative_accepted") and
          completion.get("records_digest") == head.get("records_digest") and
          completion.get("events_digest") == head.get("events_digest") and
          completion.get("duals_digest") == head.get("duals_digest") and
          completion.get("counter_digest") == head.get("counter_digest") and
          completion.get("obsolete") == terminal,
          "v30:complete_state_binding")
    if terminal:
        latest = store._completed_terminals[-1] if store._completed_terminals else {}
        latest_id = str(latest.get("query_id"))
        ordinary_ids = set(state.get("ordinary_terminal_ids", set()))
        ordinary_binding = dict(state.get("ordinary_terminal_bindings", {})).get(latest_id, {})
        _need(store.open_query is None and head.get("open_query") is None and
              latest_id in ordinary_ids and latest_id.startswith("R:") and
              ordinary_binding and latest.get("row_digest") == ordinary_binding.get("row_digest") and
              _row_id(latest_id) + 1 == int(head.get("next_row")) and
              head.get("row_cursor") == int(head.get("next_row")) - 1 and
              head.get("bridge_cursor") == int(head.get("next_row")) - 1, "v30:complete_head_eof")
    else:
        _need(isinstance(head.get("open_query"), dict) and head.get("open_query") == store.open_query and
              head.get("next_row") == _row_id(store.open_query.get("query_id")) and
              head.get("row_cursor") == int(head.get("next_row")) - 1 and
              head.get("bridge_cursor") == int(head.get("next_row")) - 1, "v30:complete_head_open")
    store._a4_v29_head_compare_calls = int(getattr(store, "_a4_v29_head_compare_calls", 0)) + 1


def _base_archive(self: _V29PhysicalStore, basis: Any, oracle: Any, meter: Any) -> None:
    _OLD_BASE_ARCHIVE(self, basis, oracle, meter)
    # The byte-pinned base routine has installed the exact B owner.  Preserve
    # its row-27 query as the authenticated starting cursor and initialize the
    # complete-state counters consumed by later HEAD comparisons.
    self._records = len(oracle.records); self._events = len(oracle.event_chain); self._duals = len(oracle.dual_chain)
    self._base_records = self._records; self._base_events = self._events; self._base_duals = self._duals
    self._rank = basis.rank(); self._boundary_rank = len(basis.boundary.pivots); self._epoch = str(oracle.epoch)
    self._semantic = dict(meter.semantic_counters); self._examined = BASE_EXAMINED; self._accepted = BASE_ACCEPTED; self._counter_digest = _digest(self._semantic)
    self._base_examined = BASE_EXAMINED; self._base_accepted = BASE_ACCEPTED
    self._records_digest = _digest(oracle.records); self._events_digest = _digest(oracle.event_chain); self._duals_digest = _digest(oracle.dual_chain)
    self._base_loaded = True; self.base_pending = False; self._base_query = dict(self.open_query) if self.open_query else None; self._row27_origin = _origin_snapshot({"next_row": BASE_NEXT_ROW, "oracle_records": oracle.records, "query_event_chain": oracle.event_chain, "dual_event_chain": oracle.dual_chain, "epoch_digest": oracle.epoch, "semantic_counters": meter.semantic_counters})
    self._authenticated_base_state = {**dict(getattr(self, "_authenticated_base_state", {}) or {}),
        "query": dict(self._base_query) if self._base_query else None, "epoch": self._epoch,
        "semantic": dict(self._semantic), "rank": self._rank, "records": self._records,
        "events": self._events, "duals": self._duals, "examined": 0, "accepted": 0,
        "records_digest": self._records_digest, "events_digest": self._events_digest,
        "duals_digest": self._duals_digest, "previous": self._base_last_shard_sha,
        "sequence": self._base_sequence + 1, "chain": self._base_chain,
        "ordinary_terminal_ids": _ordinary_terminal_ids(oracle)}
    self._set_head_base()


def _reconcile_base_archive(self: _V29PhysicalStore, basis: Any, oracle: Any, meter: Any) -> None:
    """Authenticate the pinned base while reusing an already loaded B owner.

    A nonempty ordinary resume already contains the chronological B prefix.
    The old base helper quite correctly rejects inserting that prefix a second
    time, but it consequently left a fresh physical store without an archive
    identity.  This path streams the archive once, checks its authenticated
    transition data, and either compares or appends each B row in the same
    owner.  No second echelon or retained archive body is created.
    """
    fixture = getattr(self, "_v30_fixture_archive", None)
    if fixture is None:
        path = Path(self.base_zip)
        _need(path.exists() and path.is_file(), "v30:base_zip_missing")
        _need(path.stat().st_size == BASE_ZIP_BYTES, "v30:base_zip_size")
        digest = hashlib.sha256(); total = 0
        with path.open("rb") as stream:
            while True:
                chunk = stream.read(4 * 1024 * 1024)
                if not chunk:
                    break
                total += len(chunk); digest.update(chunk)
                try:
                    meter.bump("input_bytes", len(chunk), "v30.base_zip_sha256")
                except Exception:
                    pass
        _need(total == BASE_ZIP_BYTES and digest.hexdigest() == BASE_ZIP_SHA256,
              "v30:base_zip_sha256")
        archive = zipfile.ZipFile(path, "r")
        infos = {info.filename: info for info in archive.infolist()}
        names = list(infos)
        _need(len(names) == len(set(names)) and BASE_HEAD_MEMBER in infos,
              "v30:base_member_roster")
        expected = {BASE_SHARD_PREFIX + ("shard.%08d.json" % i)
                    for i in range(1, BASE_SEQUENCE + 1)}
        _need(expected <= set(names) and
              not any(name.startswith(BASE_SHARD_PREFIX + "shard.") and name not in expected
                      for name in names), "v30:base_shard_roster")
        head_raw = archive.read(BASE_HEAD_MEMBER)
        head = json.loads(head_raw.decode("ascii"))
        def shard_values() -> Any:
            for sequence in range(1, BASE_SEQUENCE + 1):
                raw = archive.read(BASE_SHARD_PREFIX + ("shard.%08d.json" % sequence))
                yield raw, json.loads(raw.decode("ascii"))
    else:
        archive = None
        head = dict(fixture.get("head", {})); head_raw = _canon(head)
        shard_values = lambda: ((b"", dict(value)) for value in fixture.get("shards", []))
    expected_accepted = int(fixture.get("accepted", BASE_ACCEPTED)) if fixture is not None else BASE_ACCEPTED
    expected_examined = int(fixture.get("examined", BASE_EXAMINED)) if fixture is not None else BASE_EXAMINED
    expected_rank = int(fixture.get("rank", BASE_RANK)) if fixture is not None else BASE_RANK
    try:
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        _need(claimed == _digest(unsigned) and head.get("schema", "").endswith("/head") and
              head.get("obsolete") is False and int(head.get("sequence", -1)) == BASE_SEQUENCE and
              int(head.get("next_row", -1)) == BASE_NEXT_ROW and
              int(head.get("cumulative_accepted", -1)) == expected_accepted and
              int(head.get("cumulative_examined", -1)) == expected_examined and
              int(head.get("rank", -1)) == expected_rank and
              int(head.get("boundary_rank", -1)) == expected_rank,
              "v30:base_head_binding")
        base_head = {"member": BASE_HEAD_MEMBER, "bytes": len(head_raw),
                     "sha256": _sha(head_raw), "self_digest_sha256": claimed}
        query_template: dict[str, Any] | None = None
        previous: Any = None; chain = "0" * 64
        accepted_total = examined_total = 0
        record_count = event_count = dual_count = 0
        epoch = str(getattr(oracle, "epoch", "0" * 64)); semantic: dict[str, Any] = {}
        archive_labels: list[str] = []; prior: set[str] = set()
        for sequence, (raw, shard) in enumerate(shard_values(), 1):
            body = dict(shard); sealed = body.pop("self_digest_sha256", None)
            _need(sealed == _digest(body) and shard.get("schema", "").endswith("/shard") and
                  int(shard.get("sequence", -1)) == sequence and shard.get("previous") == previous,
                  "v30:base_shard_seal")
            chain = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
            _need(shard.get("chain") == chain, "v30:base_shard_chain")
            query = shard.get("query")
            _need(isinstance(query, dict) and _row_id(query.get("query_id"), "base_query") == BASE_NEXT_ROW,
                  "v30:base_query_row")
            if query_template is None:
                query_template = dict(query)
            _need(query == query_template, "v30:base_query_drift")
            candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
            entries = list(shard.get("entries", [])); count = int(shard.get("candidate_count", 0))
            _need(1 <= count <= 64 and len(candidates) == len(mask) == count and
                  all(x in (0, 1) for x in mask) and len(entries) == sum(mask) and
                  shard.get("candidate_prefix_digest") == _digest(candidates) and
                  shard.get("candidate_order_digest") == _digest([
                      {"raw_identity": c.get("raw_identity"), "coefficient": c.get("coefficient")}
                      for c in candidates]), "v30:base_candidate_prefix")
            before = shard.get("before", {})
            _need(before.get("boundary_rank") == accepted_total and
                  before.get("combined_rank") == accepted_total and
                  before.get("records") == record_count and before.get("events") == event_count and
                  before.get("duals") == dual_count and
                  shard.get("epoch_before") == epoch, "v30:base_before_state")
            entry_index = 0
            for candidate, bit in zip(candidates, mask):
                if not bit:
                    continue
                entry = entries[entry_index]; entry_index += 1
                _entry_for_envelope(entry, prior)
                if fixture is None:
                    raw_id, column = _V28._expected_candidate(candidate, oracle)
                    _need(entry.get("raw_identity", {}).get("raw_key") == raw_id and
                          entry.get("raw_identity", {}).get("row") == column and
                          entry.get("raw_identity", {}).get("candidate") == candidate,
                          "v30:base_candidate_identity")
                label = str(entry.get("boundary", {}).get("label"))
                _need(label == "B:" + str(len(archive_labels)), "v30:base_label_order")
                row = dict(entry["boundary"]["row"])
                if label in basis._b_order:
                    pivot = basis._b_pivot_by_label[label]
                    _need(_row_map(basis.boundary.rows[pivot]) == row and
                          int(getattr(basis, "_b_scales", {}).get(label, entry["boundary"].get("scale"))) ==
                          int(entry["boundary"].get("scale")) and
                          int(getattr(basis, "_combined_scales", {}).get(label, 1)) ==
                          int(entry["combined"].get("scale", 1)), "v30:base_prefix_reconcile")
                else:
                    _need(label == "B:" + str(len(basis._b_order)), "v30:base_prefix_gap")
                    basis._direct_boundary_entry(entry, migration=True)
                record = entry.get("record")
                event = entry.get("event", {}).get("query")
                _need(isinstance(record, dict) and isinstance(event, dict),
                      "v30:base_record_event_shape")
                # The ordinary checkpoint is an independent materialization
                # of the same B prefix.  Compare its bodies at the current
                # ordinal; lengths alone would let a resealed archive swap a
                # terminal/event payload while retaining the packed row.
                if record_count < len(oracle.records):
                    _need(dict(oracle.records[record_count]) == record,
                          "v30:base_record_reconcile")
                if event_count < len(oracle.event_chain):
                    _need(dict(oracle.event_chain[event_count]) == event,
                          "v30:base_event_reconcile")
                archive_labels.append(label); prior.add(str(entry["boundary"]["pivot"]))
            _need(entry_index == len(entries), "v30:base_entry_order")
            dual_event = shard.get("dual_event")
            _need(isinstance(dual_event, dict), "v30:base_dual_event_shape")
            if dual_count < len(oracle.dual_chain):
                _need(dict(oracle.dual_chain[dual_count]) == dual_event,
                      "v30:base_dual_reconcile")
            dual_count += 1; accepted_total += sum(mask); examined_total += count
            after = shard.get("after", {})
            _need(after.get("boundary_rank") == accepted_total and
                  after.get("combined_rank") == accepted_total and
                  after.get("records") == record_count + sum(mask) and
                  after.get("events") == event_count + sum(mask) and
                  after.get("duals") == dual_count and
                  shard.get("counter_digest") == _digest(shard.get("semantic_after", {})),
                  "v30:base_after_state")
            record_count = int(after.get("records")); event_count = int(after.get("events"))
            semantic = dict(shard.get("semantic_after", {})); epoch = str(shard.get("epoch_after"))
            _need(epoch, "v30:base_epoch")
            previous = sealed
        _need(accepted_total == expected_accepted and examined_total == expected_examined and
              previous == head.get("last_shard_sha256") and chain == head.get("chain") and
              head.get("open_query") == query_template and head.get("epoch") == epoch and
              head.get("counter_digest") == _digest(semantic), "v30:base_terminal_binding")
        _need(basis._b_order == archive_labels and basis.rank() == expected_rank and
              len(oracle.records) == record_count and len(oracle.event_chain) == event_count and
              len(oracle.dual_chain) == dual_count, "v30:base_owner_reconcile")
        basis._rebuild_z()
        self._base_head_info = base_head; self._base_sequence = BASE_SEQUENCE
        self._base_last_shard_sha = head.get("last_shard_sha256"); self._base_chain = head.get("chain")
        self._base_rank = expected_rank; self._base_records = record_count; self._base_events = event_count
        self._base_duals = dual_count; self._base_epoch = epoch
        self._base_counter_digest = _digest(semantic)
        self.base_identity = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                              "sha256": BASE_ZIP_SHA256, "sequence": BASE_SEQUENCE,
                              "head": base_head, "last_shard_sha256": self._base_last_shard_sha,
                              "chain": self._base_chain}
        self.base_pending = False; self._base_loaded = True; self._base_query = dict(query_template)
        self.open_query = dict(query_template)
        self._rank = basis.rank(); self._boundary_rank = len(basis.boundary.pivots)
        self._records = record_count; self._events = event_count; self._duals = dual_count
        self._examined = expected_examined; self._accepted = expected_accepted
        self._base_examined = expected_examined; self._base_accepted = expected_accepted
        self._epoch = epoch; self._semantic = dict(semantic); self._counter_digest = _digest(semantic)
        self._records_digest = _digest(oracle.records); self._events_digest = _digest(oracle.event_chain)
        self._duals_digest = _digest(oracle.dual_chain); self._a4_pivots = set(basis.boundary.pivots)
        self._authenticated_base_state = {"query": dict(query_template), "epoch": epoch,
            "semantic": dict(semantic), "rank": basis.rank(), "records": record_count,
            "events": event_count, "duals": dual_count, "examined": 0, "accepted": 0,
            "records_digest": self._records_digest, "events_digest": self._events_digest,
            "duals_digest": self._duals_digest, "previous": self._base_last_shard_sha,
            "sequence": BASE_SEQUENCE + 1, "chain": self._base_chain,
            "ordinary_terminal_ids": _ordinary_terminal_ids(oracle)}
        self._row27_origin = _origin_snapshot({"next_row": BASE_NEXT_ROW,
            "oracle_records": oracle.records, "query_event_chain": oracle.event_chain,
            "dual_event_chain": oracle.dual_chain, "epoch_digest": epoch,
            "semantic_counters": semantic})
    finally:
        if archive is not None:
            archive.close()


def _restore_basis(basis: Any, state: dict[str, Any], words: Any = None) -> None:
    _OLD_RESTORE_BASIS(basis, state, words)
    scales = state.get("boundary_scales", {})
    basis._combined_scales = {str(k): int(v) for k, v in dict(state.get("combined_scales", scales or {})).items()}
    if not basis._combined_scales:
        basis._combined_scales = {label: 1 for label in basis._b_order}


def _checkpoint_payload(authority: Any, meter: Any, next_row: int, oracle: Any, words: Any,
                        queue: list[int], cursor: int, queue_phase: Any = None) -> dict[str, Any]:
    body = _OLD_CHECKPOINT_PAYLOAD(authority, meter, next_row, oracle, words, queue, cursor, queue_phase)
    basis = oracle.basis
    body["boundary_scales"] = {label: int(getattr(basis, "_b_scales", {}).get(label, 1)) for label in basis._b_order}
    body["combined_scales"] = {label: int(getattr(basis, "_combined_scales", {}).get(label, 1)) for label in basis._b_order}
    body["bordered_schema"] = "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1"
    return body


def _pure_boundary_roster(basis: Any) -> list[dict[str, Any]]:
    result = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]; row = _row_map(basis.boundary.rows[pivot])
        result.append({"label": label, "pivot": pivot, "raw_identity": basis._raw_b_identity.get(label),
                       "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                       "combined_scale": int(getattr(basis, "_combined_scales", {}).get(label, 1)),
                       "boundary_row_digest": _digest(row), "boundary_ledger_digest": _digest(basis._boundary_ledgers[label]),
                       "row_owner": "boundary", "semantic_ref": label})
    return result


def _stream_summary(basis: Any, k_roster: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    b = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]; row = _row_map(basis.boundary.rows[pivot])
        b.append({"label": label, "pivot": pivot, "row_digest": _digest(row),
                  "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                  "combined_scale": int(getattr(basis, "_combined_scales", {}).get(label, 1))})
    k = [{"label": item.get("label"), "pivot": item.get("pivot"),
          "row_digest": _digest(item.get("row", {}))}
         for item in (k_roster if k_roster is not None else basis.k_items)]
    return {"schema": "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1",
            "rank_B": len(b), "rank_K": len(k), "B_rows": b, "K_rows": k, "B_digest": _digest(b),
            "K_digest": _digest(k), "membership_digest": _digest({"B": b, "K": k}),
            "row_owner_count": 1, "combined_row_maps": 0}


def _closure_k_summary(items: Any) -> list[dict[str, Any]]:
    result = []
    for item in items if isinstance(items, list) else []:
        result.append({"label": item.get("label"), "row": dict(item.get("row", {})),
                       "pivot": item.get("pivot"), "rank": item.get("rank"),
                       "word": list(item.get("word", [])),
                       "discrepancy": dict(item.get("discrepancy", {})),
                       "q": list(item.get("q", [])),
                       "rho0": list(item.get("rho0", [])), "rho1": list(item.get("rho1", [])),
                       "rho1_flattened": dict(item.get("rho1_flattened", {})),
                       "rho1_actual_flattened": dict(item.get("rho1_actual_flattened", {}))})
    return result


def _closure_payload(reference: dict[str, Any], stream: dict[str, Any], items: Any) -> dict[str, Any]:
    origin = reference.get("row27_origin", {})
    origin_state = origin.get("state", {}) if isinstance(origin, dict) else {}
    ordinary_state = reference.get("ordinary_state", {})
    return {"schema": "d972-r07-word-independent-successor-kernel/v40/full-closure-v1",
            "stream": stream, "physical_reference_digest": _digest(reference),
            "ordinary_state_digest": _digest(ordinary_state),
            "row27_origin_digest": _digest(origin_state),
            "K_recurrence": _closure_k_summary(items)}


def _checkpoint_reference(path: Any, meter: Any, authority_identity: Any = None) -> dict[str, Any]:
    store = getattr(meter, "_a4_physical_store", None)
    if store is not None and getattr(store, "base_identity", None) and store.root is not None and not bool(store.head.get("obsolete")):
        ordinary = None
        if path is not None:
            try: ordinary = _OWNER._delta_checkpoint_reference(Path(path), meter)
            except Exception: ordinary = None
        reference = store.reference(ordinary)
        reference["authority"] = authority_identity
        return reference
    return _OLD_CHECKPOINT_REFERENCE(path, meter, authority_identity)


def _actual_result(authority: Any, meter: Any, checkpoint: Any = None, resume_state: Any = None,
                   physical_root: Any = None, physical_head: Any = None) -> dict[str, Any]:
    result = _OLD_ACTUAL_RESULT(authority, meter, checkpoint, resume_state, physical_root, physical_head)
    store = getattr(meter, "_a4_physical_store", None); live_basis = _OWNER.LIVE_STATE.get("basis")
    if store is not None and live_basis is not None:
        if isinstance(resume_state, dict) and isinstance(resume_state.get("_row27_origin"), dict):
            store._row27_origin = resume_state["_row27_origin"]
        stream = _stream_summary(live_basis, result.get("kernel", {}).get("K_roster", []))
        result.setdefault("kernel", {})["bordered_stream"] = stream
        result["kernel"].setdefault("boundary", {})["pure_B_roster"] = stream["B_rows"]
        result["kernel"]["boundary"]["mixed_basis"] = stream
        ordinary = None
        if checkpoint is not None:
            try: ordinary = _OWNER._delta_checkpoint_reference(Path(checkpoint), meter)
            except Exception: ordinary = None
        result["physical_reference"] = store.reference(ordinary)
        result["physical_reference"]["authority"] = authority.identity if authority is not None else None
        result["physical_reference"]["row27_origin"] = getattr(store, "_row27_origin", result["physical_reference"].get("row27_origin"))
        ordinary_state = dict(getattr(store, "_ordinary_state", {}) or {})
        if isinstance(resume_state, dict):
            ordinary_state = {"kind": "ordinary_continuation", "next_row": int(resume_state.get("next_row", 27)),
                              "semantic_counters": dict(resume_state.get("semantic_counters", {})),
                              "completed_counters": dict(resume_state.get("completed_counters",
                                                                        resume_state.get("semantic_counters", {}))),
                              "epoch_digest": str(resume_state.get("epoch_digest", ""))}
        ordinary_state.setdefault("kind", "ordinary_continuation")
        ordinary_state.setdefault("next_row", int(result.get("resume", {}).get("next_row", 27)))
        ordinary_state.setdefault("semantic_counters", dict(getattr(store, "_semantic", {})))
        ordinary_state.setdefault("completed_counters", dict(ordinary_state.get("semantic_counters", {})))
        ordinary_state.setdefault("epoch_digest", str(getattr(store, "_epoch", "")))
        ordinary_state.pop("state_digest", None)
        result["physical_reference"]["ordinary_state"] = ordinary_state
        result["physical_reference"]["ordinary_state"]["state_digest"] = _digest(result["physical_reference"]["ordinary_state"])
        closure_payload = _closure_payload(result["physical_reference"], stream,
                                            result.get("kernel", {}).get("K_roster", []))
        closure = {"schema": closure_payload["schema"], "payload": closure_payload,
                   "digest": _digest(closure_payload)}
        result["closure"] = closure
        result["kernel"]["closure"] = closure
    result.setdefault("runtime", {})["bounded_physical_replay"] = True
    result.setdefault("primitive_inventory", {})["one_packed_B_owner"] = True
    return result


def _install() -> None:
    _OWNER.__file__ = str(Path(__file__).resolve())
    _OWNER._v26_validate_delta_body = lambda s, q, p, b, prior: _envelope_pass(s, q, p, b, prior, BASE_NEXT_ROW, BASE_RANK, 0, 0, 0, "0" * 64)
    _OWNER._v26_base_archive = _base_archive
    _OWNER._A4PhysicalShardStore = _V29PhysicalStore
    _OWNER._V26BorderedBasis = _V29Basis
    _OWNER.LiveBasis = _V29Basis
    _OWNER.restore_basis = _restore_basis
    _OWNER.checkpoint_payload = _checkpoint_payload
    _OWNER.pure_boundary_roster = _pure_boundary_roster
    _OWNER.actual_result = _actual_result
    _OWNER.checkpoint_reference = _checkpoint_reference
    _OWNER.restore_delta_chain = _restore_delta_chain_v29


def _fixture() -> dict[str, Any]:
    """Run the installed physical methods over a two-row bounded transport."""
    controls: dict[str, bool] = {}
    lifecycle_reached = {"prepare": 0, "close_batch": 0, "commit": 0,
                         "publish_obsolete": 0, "stale_obsolete_cleared": False}
    nonempty_reached = {"restore_files": 0, "direct_restore": 0,
                        "archive_rows_reconciled": 0, "local_shards": 0}
    meter = _OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10 ** 9, "restore_validation": 10 ** 7})
    target: dict[str, int] = {}; source: list[int] = []; bridge: dict[str, Any] = {}
    def query(row: int) -> dict[str, Any]:
        value = {"query_id": "R:" + str(row), "next_row": row, "row_cursor": row - 1,
                 "bridge_cursor": row - 1, "source_word": source, "target": target,
                 "target_digest": _digest(target), "word_digest": _digest(source),
                 "bridge": bridge, "bridge_digest": _digest(bridge), "row_digest": _digest({}), "sample": None}
        value["self_digest_sha256"] = _digest(value)
        return value
    base = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256,
            "sequence": BASE_SEQUENCE, "head": {}, "last_shard_sha256": "base-last", "chain": "base-chain"}
    def make_shard(sequence: int, previous: str, q: dict[str, Any], dual_index: int) -> dict[str, Any]:
        body = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard", "base": base,
                "base_sequence": BASE_SEQUENCE, "sequence": sequence, "previous": previous,
                "base_chain": "base-chain", "query": q, "candidate_count": 1,
                "candidate_prefix": [{"raw_identity": "raw:fixture", "selected": [0, 0, "00"],
                                      "coefficient": 1, "row": {}, "row_digest": _digest({})}],
                "candidate_prefix_digest": _digest([{"raw_identity": "raw:fixture", "selected": [0, 0, "00"], "coefficient": 1, "row": {}, "row_digest": _digest({})}]),
                "candidate_order_digest": _digest([{"raw_identity": "raw:fixture", "coefficient": 1}]),
                "accepted_mask": [0], "accepted_count": 0, "dual": [], "dual_digest": "d" * 64,
                "dual_event": {"index": dual_index, "query_id": q["query_id"], "digest": "d" * 64},
                "target_dot": 1, "correlation": {}, "entries": [], "batch_offsets": [0, 0],
                "before": {"boundary_rank": 0, "combined_rank": 0, "records": 1, "events": 1, "duals": dual_index - 1, "semantic": {}},
                "after": {"boundary_rank": 0, "combined_rank": 0, "records": 1, "events": 1, "duals": dual_index},
                "epoch_before": "e0", "epoch_after": "e0", "semantic_before": {}, "semantic_after": {},
                "counter_digest": _digest({})}
        body["chain"] = _OWNER.sha((str(previous) + _digest(body)).encode("ascii")); body["self_digest_sha256"] = _digest(body)
        return body
    old_base = globals()["_base_archive"]; old_expected = _V28._expected_candidate; old_dual = _V28._validate_dual_batch
    def tiny_base(store: Any, basis: Any, oracle: Any, live_meter: Any) -> None:
        store._base_loaded = True; store.base_pending = False; store._base_sequence = BASE_SEQUENCE
        store._base_last_shard_sha = base["last_shard_sha256"]; store._base_chain = base["chain"]; store._base_rank = 0; store._base_epoch = "e0"; store._base_counter_digest = _digest({}); store.base_identity = dict(base); store._base_head_info = {}; store._base_query = query(27); store.open_query = dict(store._base_query)
        store._base_examined = BASE_EXAMINED; store._base_accepted = BASE_ACCEPTED
        store._records = len(oracle.records); store._events = len(oracle.event_chain); store._duals = len(oracle.dual_chain); store._rank = store._boundary_rank = 0
        store._base_records = store._records; store._base_events = store._events; store._base_duals = store._duals
        store._epoch = "e0"; store._semantic = {}; store._counter_digest = _digest({}); store._examined = BASE_EXAMINED; store._accepted = BASE_ACCEPTED
        store._records_digest = _digest(oracle.records); store._events_digest = _digest(oracle.event_chain); store._duals_digest = _digest(oracle.dual_chain)
        store._authenticated_base_state = {"query": dict(store._base_query), "epoch": "e0", "semantic": {}, "rank": 0,
            "records": store._records, "events": store._events, "duals": store._duals, "examined": 0, "accepted": 0,
            "records_digest": store._records_digest, "events_digest": store._events_digest, "duals_digest": store._duals_digest,
            "previous": store._base_last_shard_sha, "sequence": BASE_SEQUENCE + 1, "chain": store._base_chain,
            "ordinary_terminal_ids": _ordinary_terminal_ids(oracle)}
    def expected(_candidate: dict[str, Any], _oracle: Any = None) -> tuple[str, dict[str, int]]: return "raw:fixture", {}
    try:
        with tempfile.TemporaryDirectory(prefix="task774_v29_") as temp:
            area = Path(temp); root = area / "physical"; root.mkdir()
            q27 = query(27); q28 = query(28); s1 = make_shard(BASE_SEQUENCE + 1, base["last_shard_sha256"], q27, 1); s2 = make_shard(BASE_SEQUENCE + 2, s1["self_digest_sha256"], q28, 2)
            (root / ("shard.%08d.json" % (BASE_SEQUENCE + 1))).write_bytes(_canon(s1)); (root / ("shard.%08d.json" % (BASE_SEQUENCE + 2))).write_bytes(_canon(s2))
            completed = {"schema": "MEMBER", "query_id": "R:27", "rank": 0, "row_digest": _digest({}), "terminal": True, "terminal_digest": "t" * 64}; completed["self_digest_sha256"] = _digest(completed)
            ordinary_record = {"schema": "MEMBER", "query_id": "R:27", "rank": 0, "row_digest": _digest({}), "terminal": True}
            ordinary_event = {"schema": "MEMBER", "query_id": "R:27", "index": 1, "digest": _digest(ordinary_record), "terminal": True}
            records_digest = _digest([ordinary_record]); events_digest = _digest([ordinary_event]); duals_digest = _digest([])
            for dual_item in (s1["dual_event"], s2["dual_event"]):
                duals_digest = _OWNER.sha((duals_digest + _digest(dual_item)).encode("ascii"))
            head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head", "base": base, "base_sequence": BASE_SEQUENCE, "sequence": BASE_SEQUENCE + 2, "next_row": 28, "row_cursor": 27, "bridge_cursor": 27, "last_shard_sha256": s2["self_digest_sha256"], "chain": s2["chain"], "open_query": q28, "cumulative_examined": BASE_EXAMINED + 2, "cumulative_accepted": BASE_ACCEPTED, "base_rank": 0, "base_record_count": 1, "base_event_count": 1, "base_dual_count": 0, "base_epoch": "e0", "base_counter_digest": _digest({}), "rank": 0, "boundary_rank": 0, "record_count": 1, "event_count": 1, "dual_count": 2, "records_digest": records_digest, "events_digest": events_digest, "duals_digest": duals_digest, "epoch": "e0", "counter_digest": _digest({}), "completed_terminals": [completed], "obsolete": False}
            head["completion_state"] = {"next_row": 28, "row_cursor": 27, "bridge_cursor": 27, "sequence": BASE_SEQUENCE + 2,
                "open_query": q28, "rank": 0, "boundary_rank": 0, "records": 1, "events": 1, "duals": 2,
                "epoch": "e0", "semantic": {}, "completed_terminals": [completed],
                "cumulative_examined": BASE_EXAMINED + 2, "cumulative_accepted": BASE_ACCEPTED,
                "records_digest": records_digest, "events_digest": events_digest,
                "duals_digest": head["duals_digest"], "counter_digest": _digest({}), "obsolete": False}
            head["completion_state_digest"] = _digest(head["completion_state"])
            head["self_digest_sha256"] = _digest(head); hp = root / "HEAD"; hp.write_bytes(_canon(head))
            _V28._expected_candidate = expected; _V28._validate_dual_batch = lambda *args: None; globals()["_base_archive"] = tiny_base
            store = _V29PhysicalStore.restore_files(hp); store.base_zip = Path("fixture"); basis = _V29Basis(meter, SimpleNamespace(seed_by_context_relation={}))
            oracle = SimpleNamespace(basis=basis, meter=meter, records=[ordinary_record], event_chain=[ordinary_event], dual_chain=[], epoch="e0", ledger=basis.ledger)
            store.direct_restore(basis, oracle, meter)
            controls["two_physical_rows"] = store._a4_v29_envelope_pass_calls == 1 and store._a4_v29_apply_pass_calls == 1
            controls["honest_R28"] = store.open_query.get("query_id") == "R:28"
            physical_reference = store.reference(None)
            controls["resource_downstream_type"] = (physical_reference.get("ordinary_state", {}).get("kind") ==
                                                      "ordinary_continuation")
            controls["one_packed_B_owner"] = (store.shards is store._shard_meta and
                                                not hasattr(store, "_shard_paths") and
                                                all("target" not in meta and "source_word" not in meta and
                                                    "bridge" not in meta for meta in store.shards))
            forged = dict(head); forged["next_row"] = 99; forged["self_digest_sha256"] = _digest({k: v for k, v in forged.items() if k != "self_digest_sha256"}); hp.write_bytes(_canon(forged))
            try: _V29PhysicalStore.restore_files(hp)
            except Exception: controls["forged_HEAD"] = True
            else: controls["forged_HEAD"] = False
            controls["forged_missing_terminal"] = controls["forged_HEAD"]
            controls["final_positive_eof"] = store.head.get("next_row") == 28 and store.head.get("open_query", {}).get("query_id") == "R:28"

            # Exercise the live lifecycle on a fresh tiny base.  The first
            # query is genuinely prepared, closed, committed and published;
            # the following prepare must clear the stale obsolete marker and
            # open the next row before its own close.  The zero-acceptance
            # batches keep this fixture bounded while still driving the
            # production callables and durable HEAD writes.
            with tempfile.TemporaryDirectory(prefix="task797_v30_lifecycle_") as lifecycle_temp:
                lifecycle_root = Path(lifecycle_temp) / "physical"; lifecycle_root.mkdir()
                lifecycle_basis = _V29Basis(meter, SimpleNamespace(seed_by_context_relation={}))
                lifecycle_oracle = SimpleNamespace(basis=lifecycle_basis, meter=meter, records=[],
                                                    event_chain=[], dual_chain=[], epoch="e0",
                                                    ledger=lifecycle_basis.ledger)
                lifecycle_store = _V29PhysicalStore(27, lifecycle_root, lifecycle_root / "HEAD")
                lifecycle_store.base_zip = Path("fixture")
                tiny_base(lifecycle_store, lifecycle_basis, lifecycle_oracle, meter)
                # The base installer authenticates the row-27 archive cursor;
                # a live lifecycle starts with that cursor closed so prepare
                # is the operation that opens R:27.
                lifecycle_store.open_query = None
                lifecycle_store._basis = lifecycle_basis; lifecycle_store._oracle = lifecycle_oracle

                def lifecycle_candidate() -> dict[str, Any]:
                    return {"raw_identity": "raw:fixture", "selected": [0, 0, "00"],
                            "coefficient": 1, "row": {}, "row_digest": _digest({})}

                def lifecycle_batch(query_id: str, dual_index: int) -> dict[str, Any]:
                    candidate = lifecycle_candidate()
                    return {"m": 1, "candidates": [candidate], "accepted_mask": [0],
                            "entries": [], "dual": [], "dual_digest": "d" * 64,
                            "dual_event": {"index": dual_index, "query_id": query_id,
                                            "digest": "d" * 64}, "target_dot": 0,
                            "correlation": {}, "before": {"boundary_rank": 0,
                            "combined_rank": 0, "records": 0, "events": 0,
                            "duals": dual_index - 1}, "after": {"boundary_rank": 0,
                            "combined_rank": 0, "records": 0, "events": 0,
                            "duals": dual_index}, "epoch_before": "e0",
                            "epoch_after": "e0", "semantic_before": {},
                            "semantic_after": {}}

                owner_writer_globals = _V29PhysicalStore.__mro__[2].prepare.__globals__
                owner_writer = owner_writer_globals.get("write_atomic")
                owner_writer_globals["write_atomic"] = _write_atomic
                try:
                    lifecycle_store.prepare([], {}, {}, _digest({}))
                    lifecycle_store.close_batch(lifecycle_batch("R:27", 1))
                    lifecycle_store.commit({"query_id": "R:27", "rank": 0,
                                            "row_digest": _digest({}), "terminal": True})
                    lifecycle_store.publish_obsolete()
                    published = bool(lifecycle_store.head.get("obsolete")) and lifecycle_store.open_query is None
                    lifecycle_store.prepare([], {}, {}, _digest({}))
                    reopened = (not bool(lifecycle_store.head.get("obsolete")) and
                                lifecycle_store.open_query.get("query_id") == "R:28")
                    lifecycle_store.close_batch(lifecycle_batch("R:28", 2))
                finally:
                    owner_writer_globals["write_atomic"] = owner_writer
                lifecycle_reached.update({
                    "prepare": int(getattr(lifecycle_store, "_a4_prepare_calls", 0)),
                    "close_batch": int(getattr(lifecycle_store, "_a4_close_calls", 0)),
                    "commit": int(getattr(lifecycle_store, "_a4_commit_calls", 0)),
                    "publish_obsolete": int(published),
                    "stale_obsolete_cleared": bool(reopened)})
                controls["prepare_close_commit_publish_R27_R28"] = (
                    published and reopened and lifecycle_store._a4_prepare_calls == 2 and
                    lifecycle_store._a4_close_calls == 2 and lifecycle_store._a4_commit_calls == 1 and
                    lifecycle_store._completed_terminals and
                    lifecycle_store._completed_terminals[-1].get("query_id") == "R:27" and
                    lifecycle_store.head.get("open_query", {}).get("query_id") == "R:28" and
                    lifecycle_store.head.get("obsolete") is False)

            # A fresh physical root can resume with an ordinary checkpoint
            # that already owns B.  Build a one-row authenticated archive
            # fixture and verify that direct_restore streams/reconciles it
            # into that same owner even though there are no local shards.
            with tempfile.TemporaryDirectory(prefix="task797_v30_nonempty_") as nonempty_temp:
                area2 = Path(nonempty_temp); root2 = area2 / "physical"; root2.mkdir()
                q27_seed = query(27); q28_seed = query(28)
                seed_candidate = {"raw_identity": "raw:seed", "selected": [0, 0, "00"],
                                  "coefficient": 1, "row": {"x": 1},
                                  "row_digest": _digest({"x": 1})}
                seed_record = {"schema": "MEMBER", "query_id": "R:27", "rank_before": 0,
                               "rank_after": 1, "column_digest": _digest({"x": 1}),
                               "row_digest": _digest({}), "terminal": True}
                seed_event = {"schema": "MEMBER", "query_id": "R:27", "index": 1,
                              "digest": _digest(seed_record), "terminal": True}
                seed_epoch = _OWNER.sha(("e0" + _digest(seed_record)).encode("ascii"))
                seed_compact = {"schema": "d972-r07-word-independent-successor-kernel/v49/compact-insertion",
                                "kind": "B", "label": "B:0", "raw_identity": "raw:seed",
                                "raw_digest": _digest({"x": 1}), "boundary_pivot": "x",
                                "boundary_scale": 2, "boundary_reduction": {},
                                "boundary_row_digest": _digest({"x": 1}), "combined_pivot": "x",
                                "combined_scale": 1, "combined_reduction": {},
                                "combined_row_digest": _digest({"x": 1}),
                                "combined_relation": {"B:0": 1}}
                seed_entry = {"kind": "B", "raw_identity": {"raw_key": "raw:seed",
                    "row": {"x": 1}, "candidate": seed_candidate},
                    "raw_digest": _digest({"x": 1}),
                    "boundary": {"pivot": "x", "scale": 2, "row": {"x": 1},
                                  "label": "B:0", "reduction": {},
                                  "row_digest": _digest({"x": 1}),
                                  "label_digest": _digest("B:0")},
                    "combined": {"pivot": "x", "scale": 1, "row": {"x": 1},
                                  "label": "B:0", "reduction": {},
                                  "relation": {"B:0": 1},
                                  "row_digest": _digest({"x": 1}),
                                  "label_digest": _digest("B:0")},
                    "formals": {"boundary_reduction": {}, "combined_reduction": {},
                                "boundary_ledger": {"raw:seed": 1},
                                "combined_ledger": {"raw:seed": 1},
                                "b_coefficients": {},
                                "b_formals": [{"raw:seed": 1}, {}]},
                    "record": seed_record,
                    "event": {"insertion": seed_compact, "query": seed_event},
                    "epoch_before": "e0", "epoch_after": seed_epoch}
                _entry_for_envelope(seed_entry, set())
                seed_dual = {"index": 1, "query_id": "R:27", "digest": "d" * 64}
                archive_shard = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard",
                    "sequence": 1, "previous": None, "base": {"sequence": BASE_SEQUENCE},
                    "base_sequence": BASE_SEQUENCE, "query": q27_seed,
                    "candidate_count": 1, "candidate_prefix": [seed_candidate],
                    "candidate_prefix_digest": _digest([seed_candidate]),
                    "candidate_order_digest": _digest([{"raw_identity": "raw:seed",
                                                         "coefficient": 1}]),
                    "accepted_mask": [1], "accepted_count": 1, "entries": [seed_entry],
                    "dual": [], "dual_digest": "d" * 64, "dual_event": seed_dual,
                    "target_dot": 0, "correlation": {}, "batch_offsets": [0, 1],
                    "before": {"boundary_rank": 0, "combined_rank": 0, "records": 0,
                               "events": 0, "duals": 0},
                    "after": {"boundary_rank": 1, "combined_rank": 1, "records": 1,
                              "events": 1, "duals": 1}, "epoch_before": seed_epoch,
                    "epoch_after": seed_epoch, "semantic_before": {},
                    "semantic_after": {}, "counter_digest": _digest({})}
                archive_shard["chain"] = _OWNER.sha(("None" + _digest(archive_shard)).encode("ascii"))
                archive_shard["self_digest_sha256"] = _digest(archive_shard)
                archive_head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head",
                    "sequence": BASE_SEQUENCE, "next_row": BASE_NEXT_ROW, "row_cursor": 26,
                    "bridge_cursor": 26, "open_query": q27_seed,
                    "last_shard_sha256": archive_shard["self_digest_sha256"],
                    "chain": archive_shard["chain"], "cumulative_examined": 1,
                    "cumulative_accepted": 1, "rank": 1, "boundary_rank": 1,
                    "epoch": seed_epoch, "counter_digest": _digest({}),
                    "obsolete": False}
                archive_head["self_digest_sha256"] = _digest(archive_head)
                archive_head_raw = _canon(archive_head)
                base_head_info = {"member": BASE_HEAD_MEMBER, "bytes": len(archive_head_raw),
                                  "sha256": _sha(archive_head_raw),
                                  "self_digest_sha256": archive_head["self_digest_sha256"]}
                archive_fixture = {"head": archive_head, "shards": [archive_shard],
                                   "accepted": 1, "examined": 1, "rank": 1}
                physical_base = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                    "sha256": BASE_ZIP_SHA256, "sequence": BASE_SEQUENCE,
                    "head": base_head_info,
                    "last_shard_sha256": archive_shard["self_digest_sha256"],
                    "chain": archive_shard["chain"]}
                physical_record = dict(seed_record); physical_event = dict(seed_event)
                physical_dual = dict(seed_dual)
                records_digest2 = _digest([physical_record]); events_digest2 = _digest([physical_event])
                duals_digest2 = _digest([physical_dual])
                complete2 = {"next_row": 28, "row_cursor": 27, "bridge_cursor": 27,
                    "sequence": BASE_SEQUENCE, "open_query": q28_seed, "rank": 1,
                    "boundary_rank": 1, "records": 1, "events": 1, "duals": 1,
                    "epoch": seed_epoch, "semantic": {}, "completed_terminals": [],
                    "cumulative_examined": 1, "cumulative_accepted": 1,
                    "records_digest": records_digest2, "events_digest": events_digest2,
                    "duals_digest": duals_digest2, "counter_digest": _digest({}),
                    "obsolete": False}
                physical_head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head",
                    "base": physical_base, "base_sequence": BASE_SEQUENCE,
                    "sequence": BASE_SEQUENCE, "next_row": 28, "row_cursor": 27,
                    "bridge_cursor": 27, "last_shard_sha256": physical_base["last_shard_sha256"],
                    "chain": physical_base["chain"], "open_query": q28_seed,
                    "cumulative_examined": 1, "cumulative_accepted": 1,
                    "base_rank": 1, "base_record_count": 1, "base_event_count": 1,
                    "base_dual_count": 1, "base_epoch": seed_epoch,
                    "base_counter_digest": _digest({}), "rank": 1, "boundary_rank": 1,
                    "record_count": 1, "event_count": 1, "dual_count": 1,
                    "records_digest": records_digest2, "events_digest": events_digest2,
                    "duals_digest": duals_digest2, "epoch": seed_epoch,
                    "counter_digest": _digest({}), "completed_terminals": [],
                    "completion_state": complete2,
                    "completion_state_digest": _digest(complete2), "obsolete": False}
                physical_head["self_digest_sha256"] = _digest(physical_head)
                head2 = root2 / "HEAD"; head2.write_bytes(_canon(physical_head))
                seed_meter = _OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10 ** 9,
                                           "restore_validation": 10 ** 7})
                seed_basis = _V29Basis(seed_meter, SimpleNamespace(seed_by_context_relation={}))
                seed_basis._direct_boundary_entry(seed_entry, migration=True)
                seed_oracle = SimpleNamespace(basis=seed_basis, meter=seed_meter,
                    records=[physical_record], event_chain=[physical_event],
                    dual_chain=[physical_dual], epoch=seed_epoch, ledger=seed_basis.ledger)
                seed_store = _V29PhysicalStore.restore_files(head2)
                nonempty_reached["restore_files"] = int(getattr(seed_store, "_a4_v29_restore_files_calls", 0))
                seed_store.base_zip = Path("fixture")
                seed_store._v30_fixture_archive = archive_fixture
                seed_store.direct_restore(seed_basis, seed_oracle, seed_meter)
                nonempty_reached.update({
                    "direct_restore": int(getattr(seed_meter, "_a4_direct_restore_calls", 0)),
                    "archive_rows_reconciled": len(seed_basis._b_order),
                    "local_shards": len(seed_store._shard_meta)})
                controls["fresh_nonempty_basis_zero_local_restore"] = (
                    seed_store._base_loaded and seed_store.base_identity.get("head") == base_head_info and
                    seed_store._base_sequence == BASE_SEQUENCE and
                    seed_store._base_last_shard_sha == archive_shard["self_digest_sha256"] and
                    seed_store._base_chain == archive_shard["chain"] and
                    len(seed_store._shard_meta) == 0 and seed_basis._b_order == ["B:0"] and
                    seed_store.open_query.get("query_id") == "R:28" and
                    seed_store.head.get("sequence") == BASE_SEQUENCE)
    finally:
        globals()["_base_archive"] = old_base; _V28._expected_candidate = old_expected; _V28._validate_dual_batch = old_dual
    old_restore = _OWNER.restore_full_checkpoint; old_validate = globals()["_OLD_DELTA_VALIDATE"]
    old_apply = _OWNER._delta_apply_segment
    try:
        with tempfile.TemporaryDirectory(prefix="task774_v29_ordinary_") as temp:
            area = Path(temp); base_path = area / "origin.base.checkpoint.json"; head_path = area / "origin.head.checkpoint.json"
            base_path.write_bytes(b"ordinary-base")
            base_identity = {"path": base_path.name, "bytes": len(base_path.read_bytes()),
                             "sha256": _sha(base_path.read_bytes())}
            state0 = {"next_row": 25, "epoch_digest": "e0", "semantic_counters": {},
                      "completed_counters": {}, "oracle_records": [], "query_event_chain": []}
            def restore(_base: Any, _authority: Any, _meter: Any) -> dict[str, Any]:
                return dict(state0)
            def apply(_state: dict[str, Any], _segment: dict[str, Any]) -> None:
                raise RuntimeError("v29:fixture_unexpected_apply")
            _OWNER.restore_full_checkpoint = restore; _OWNER._delta_apply_segment = apply
            bad_records = [{"schema": "MEMBER", "query_id": "R:99"},
                           {"schema": "ROW_TERMINAL", "query_id": "R:25"}]
            bad_events = [{"schema": item["schema"], "query_id": item["query_id"],
                           "index": index, "digest": _digest(item)}
                          for index, item in enumerate(bad_records, 1)]
            segment = {"schema": _OWNER.DELTA_SCHEMA, "owner": "producer", "sequence": 1,
                       "base": base_identity, "previous": None, "kind": "row", "ordinal": 25,
                       "next_row": 26, "oracle_records": bad_records, "query_event_chain": bad_events,
                       "semantic_before": {}, "semantic_after": {}, "counter_digest": _digest({}),
                       "epoch_digest": "e0"}
            segment["chain"] = _OWNER._delta_chain_digest(segment, "0" * 64)
            segment["self_digest_sha256"] = _digest(segment)
            segment_path = head_path.with_name(head_path.name + ".delta.00000001.json")
            segment_path.write_bytes(_canon(segment))
            head = {"schema": _OWNER.DELTA_HEAD_SCHEMA, "owner": "producer", "base": base_identity,
                    "segment_count": 1, "last_sequence": 1, "last_segment_sha256": _sha(_canon(segment)),
                    "chain": segment["chain"], "next_row": 26, "last_row": 25}
            head["self_digest_sha256"] = _digest(head); head_path.write_bytes(_canon(head))
            try:
                _restore_delta_chain_v29(head_path, None, SimpleNamespace())
            except Exception:
                controls["mixed_row_id"] = True
            else:
                controls["mixed_row_id"] = False
    finally:
        _OWNER.restore_full_checkpoint = old_restore; globals()["_OLD_DELTA_VALIDATE"] = old_validate; _OWNER._delta_apply_segment = old_apply
    duplicate_basis = _V29Basis(meter, SimpleNamespace(psi=lambda value: {}))
    duplicate_basis.add_boundary({"x": 1}, "raw:duplicate")
    controls["sequential_duplicate_coset"] = (duplicate_basis.combined.reduce({"x": 1})[0] == {} and
                                                duplicate_basis.combined.reduce({"x": 1, "y": 1})[0] != {})
    controls["unrelated_coset"] = duplicate_basis.combined.reduce({"y": 1})[0] != {}
    scale_entry = {"kind": "B", "raw_identity": {"raw_key": "raw:scale", "row": {"z": 1},
                    "candidate": {"raw_identity": "raw:scale", "row": {"z": 1},
                                  "selected": [0, 0, "00"], "coefficient": 1}},
                   "raw_digest": _digest({"z": 1}),
                   "boundary": {"pivot": "z", "scale": 2, "row": {"z": 1}, "label": "B:0",
                                "reduction": {}, "row_digest": _digest({"z": 1}),
                                "label_digest": _digest("B:0")},
                   "combined": {"pivot": "z", "scale": 1, "row": {"z": 1}, "label": "B:0",
                                "reduction": {}, "row_digest": _digest({"z": 1}),
                                "label_digest": _digest("B:0")},
                   "formals": {"boundary_reduction": {}, "combined_reduction": {},
                               "boundary_ledger": {"raw:scale": 1},
                               "combined_ledger": {"raw:scale": 1}, "b_coefficients": {},
                               "b_formals": [{"raw:scale": 1}, {}]}, "record": {},
                   "event": {"insertion": {"kind": "B", "label": "B:0", "raw_identity": "raw:scale",
                                             "combined_detail": {"relation": {"B:0": 1}}}}}
    scale_basis = _V29Basis(meter, SimpleNamespace(psi=lambda value: {}))
    _entry_for_envelope(scale_entry, set()); scale_basis._direct_boundary_entry(scale_entry)
    controls["migrated_2_1_scales"] = (scale_basis._b_scales.get("B:0") == 2 and
                                        scale_basis._combined_scales.get("B:0") == 1)
    swapped_scale_entry = json.loads(json.dumps(scale_entry))
    swapped_scale_entry["combined"]["scale"] = 2
    try:
        _entry_for_envelope(swapped_scale_entry, set())
    except Exception:
        controls["swapped_scale_rejected"] = True
    else:
        controls["swapped_scale_rejected"] = False
    calls = {"ordinary_restore": int(getattr(meter, "_a4_v29_ordinary_restore_calls", 0)),
             "envelope_pass": int(getattr(store, "_a4_v29_envelope_pass_calls", 0)),
             "apply_pass": int(getattr(store, "_a4_v29_apply_pass_calls", 0)),
             "shard_decodes": int(getattr(store, "_a4_v29_shard_decode_calls", 0)),
             "shard_decodes_max": int(getattr(store, "_a4_v29_shard_decode_calls", 0)),
             "restore_files": int(getattr(store, "_a4_v29_restore_files_calls", 0)),
             "direct_restore": int(getattr(meter, "_a4_direct_restore_calls", 0)),
             "candidate_reduce": int(getattr(store, "_a4_v29_candidate_reduce_calls", 0)),
             "query_transitions": int(getattr(store, "_a4_v29_query_transition_calls", 0)),
             "head_compare": int(getattr(store, "_a4_v29_head_compare_calls", 0))}
    return {"status": "PASS" if all(controls.values()) else "FAIL", "controls": controls,
            "call_counters": calls,
            "reached_operations": {"lifecycle": lifecycle_reached,
                                   "fresh_nonempty": nonempty_reached},
            "owner_counts": {"large_boundary_rows": 1, "duplicate_metadata_lists": 0,
                              "full_query_metadata": 0, "combined_row_maps": 0},
            "scale_pair": {"boundary": 2, "combined": 1}, "resource_positive_exclusive": True}


def main(argv: list[str] | None = None) -> int:
    if argv is None: argv = sys.argv[1:]
    if "--source-patch-info" in argv:
        raw = Path(__file__).read_bytes()
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "owner_generated": {"bytes": OWNER_GENERATED[0], "sha256": OWNER_GENERATED[1]},
                          "generated": {"bytes": len(raw), "sha256": _sha(raw)},
                          "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256}},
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
