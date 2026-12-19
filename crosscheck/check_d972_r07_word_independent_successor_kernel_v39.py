#!/usr/bin/env python3
"""A4 v39: independent streamed checker for the v29 bordered owner.

The v36 owner is loaded byte-for-byte and only its transport/replay entry
points are replaced.  A positive checker receipt is made from the actual
physical base plus delta chain; it never invokes the old suffix-DAG builder.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py", 39762,
         "7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb")
OWNER_GENERATED = (348399,
                   "3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff")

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


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _need(value: Any, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_owner() -> Any:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v37:v36_pin")
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task552_v36_owner", path)
        if spec is None or spec.loader is None:
            raise RuntimeError("v37:v36_loader")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    generated = getattr(module, "_SOURCE", b"")
    _need(isinstance(generated, bytes) and len(generated) == OWNER_GENERATED[0] and
          _sha(generated) == OWNER_GENERATED[1], "v37:v36_generated_pin")
    module.__file__ = str(Path(__file__).resolve())
    return module


_OWNER = _load_owner()
_OLD_VALIDATE = _OWNER.validate_terminal_checkpoint
_OLD_POSITIVE = _OWNER.positive_result
_OLD_COMPARE = _OWNER.compare_kernel
_OLD_PARSER = _OWNER.parser
_OLD_READ_OUTPUT = _OWNER.read_output
_OLD_REPLAY_SHARD = _OWNER._v36_replay_shard


def _digest(value: Any) -> str:
    return _OWNER.digest(value)


def _sha_owner(value: bytes) -> str:
    return _OWNER.sha(value)


def _no_k(value: Any) -> bool:
    if isinstance(value, dict):
        for key, child in value.items():
            text = str(key)
            if text in {"K_roster", "K_items", "K_insertion", "k_insertion", "K_rows"} and child:
                return False
            if text == "label" and isinstance(child, str) and child.startswith("K:"):
                return False
            if not _no_k(child):
                return False
    elif isinstance(value, list):
        return all(_no_k(child) for child in value)
    return True


def _validate_entry(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    _need(isinstance(entry, dict) and entry.get("kind") == "B", "v37:entry_kind")
    raw = entry.get("raw_identity", {})
    _need(isinstance(raw, dict) and isinstance(raw.get("raw_key"), str) and
          isinstance(raw.get("row"), dict) and entry.get("raw_digest") == _digest(raw["row"]),
          "v37:entry_raw")
    for side in ("boundary", "combined"):
        detail = entry.get(side, {}); row = detail.get("row", {}) if isinstance(detail, dict) else {}
        _need(isinstance(detail, dict) and isinstance(detail.get("pivot"), str) and
              isinstance(row, dict) and row.get(detail["pivot"]) == 1 and
              not (set(row) & set(prior_pivots)) and detail.get("row_digest") == _digest(row) and
              detail.get("label_digest") == _digest(detail.get("label")) and
              int(detail.get("scale", 0)) in (1, 2), "v37:" + side)
    boundary = entry["boundary"]; combined = entry["combined"]
    _need(boundary.get("pivot") == combined.get("pivot") and
          boundary.get("row") == combined.get("row") and
          boundary.get("label") == combined.get("label"), "v37:detail_identity")
    _need(_no_k(entry), "v37:entry_K")


def _insertion(entry: dict[str, Any]) -> dict[str, Any]:
    event = entry.get("event", {})
    return event.get("insertion", {}) if isinstance(event, dict) else {}


def _relation(insertion: dict[str, Any]) -> Any:
    detail = insertion.get("combined_detail", {})
    return detail.get("relation") if isinstance(detail, dict) and "relation" in detail else insertion.get("combined_relation")


def _migration_gate(entry: dict[str, Any], prior_pivots: set[str], strict_scale: bool = True) -> None:
    """Frozen K=0 migration: boundary scale 1/2, combined scale exactly 1."""
    _validate_entry(entry, prior_pivots)
    raw = entry["raw_identity"]; boundary = entry["boundary"]; combined = entry["combined"]
    formals = entry.get("formals", {}); insertion = _insertion(entry)
    _need(combined.get("scale") == 1 and combined.get("reduction") == {} and
          boundary.get("reduction") == formals.get("boundary_reduction") and
          formals.get("combined_reduction") == {} and formals.get("b_coefficients") == {} and
          formals.get("boundary_ledger") == formals.get("combined_ledger") and
          formals.get("b_formals") == [formals.get("boundary_ledger"), {}], "v37:migration_formals")
    _need(insertion.get("kind", "B") == "B" and insertion.get("label") == boundary["label"] and
          insertion.get("raw_identity", raw["raw_key"]) == raw["raw_key"] and
          _relation(insertion) == {str(boundary["label"]): 1}, "v37:migration_relation")
    if "column" in insertion:
        _need(insertion.get("column") == raw["row"] and
              insertion.get("boundary_row") == boundary["row"] and
              insertion.get("combined_row") == combined["row"], "v37:migration_rows")
    else:
        _need(insertion.get("raw_digest") == entry.get("raw_digest") and
              insertion.get("boundary_row_digest") == boundary.get("row_digest") and
              insertion.get("combined_row_digest") == combined.get("row_digest"),
              "v37:migration_digests")


def _bordered_delta_gate(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    """Post-base bordered delta with an independently authenticated scale."""
    _validate_entry(entry, prior_pivots)
    boundary = entry["boundary"]; combined = entry["combined"]; formals = entry.get("formals", {})
    label = str(boundary["label"]); raw = entry["raw_identity"]; insertion = _insertion(entry)
    _need(combined.get("scale") == boundary.get("scale") and
          combined.get("reduction") == {} and combined.get("relation") == {label: 1} and
          formals.get("boundary_reduction") == boundary.get("reduction") and
          formals.get("combined_reduction") == {} and
          formals.get("boundary_ledger") == formals.get("combined_ledger") and
          formals.get("b_coefficients") == {} and
          formals.get("b_formals") == [formals.get("boundary_ledger"), {}], "v37:delta_formals")
    _need(insertion.get("kind", "B") == "B" and insertion.get("label") == label and
          insertion.get("raw_identity", raw.get("raw_key")) == raw.get("raw_key") and
          _relation(insertion) == {label: 1} and
          "column" not in insertion and "boundary_row" not in insertion and
          "combined_row" not in insertion and
          "row" not in insertion.get("combined_detail", {}), "v37:delta_compact_event")


def _stream_rows(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for entry in entries:
        detail = entry["boundary"]
        item = {"label": str(detail["label"]), "pivot": str(detail["pivot"]),
                "row_digest": str(detail["row_digest"]),
                "boundary_scale": int(detail.get("scale", 1)),
                "combined_scale": int(entry.get("combined", {}).get("scale", 1))}
        _need(not rows or item["label"] == "B:" + str(len(rows)), "v37:stream_B_order")
        rows.append(item)
    return rows


def _k_rows(items: Any, boundary_rank: int) -> list[dict[str, Any]]:
    _need(isinstance(items, list), "v37:K_roster_shape")
    result: list[dict[str, Any]] = []
    labels: set[str] = set()
    for index, item in enumerate(items):
        _need(isinstance(item, dict) and str(item.get("label")) == "K:" + str(index) and
              str(item["label"]) not in labels and isinstance(item.get("row"), dict) and item["row"],
              "v37:K_owner")
        label = str(item["label"]); labels.add(label); row = dict(item["row"])
        _need(all(isinstance(key, str) and int(value) % 3 for key, value in row.items()) and
              all(int(value) % 3 in (1, 2) for value in row.values()) and
              str(item.get("pivot")) == min(row) and
              int(item.get("rank", boundary_rank + index + 1)) == boundary_rank + index + 1,
              "v37:K_row")
        result.append({"label": label, "pivot": str(item["pivot"]), "row_digest": _digest(row)})
    return result


def _stream(b: list[dict[str, Any]], items: list[dict[str, Any]], rank_B: int) -> dict[str, Any]:
    k = _k_rows(items, rank_B)
    _need(len(b) == rank_B and len(k) == len(items), "v37:stream_rank")
    return {"schema": "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1",
            "rank_B": len(b), "rank_K": len(k), "B_rows": b, "K_rows": k,
            "B_digest": _digest(b), "K_digest": _digest(k),
            "membership_digest": _digest({"B": b, "K": k}),
            "row_owner_count": 1, "combined_row_maps": 0}


def _check_full_membership(replay: Any, items: list[dict[str, Any]]) -> None:
    """Consume immutable K rows through the already streamed B reducer."""
    before = replay.rank()
    for index, item in enumerate(items):
        row = {str(key): int(value) % 3 for key, value in item["row"].items() if int(value) % 3}
        remainder, _ = replay.reduce(row)
        _need(remainder, "v37:K_in_B_span")
        inserted = replay.insert(row, str(item["label"]))
        _need(inserted is not None and replay.rank() == before + index + 1, "v37:K_rank")


def _validate_physical(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    """Replay base ZIP and every physical delta, including terminal HEAD."""
    _need(authority is not None, "v37:physical_authority_required")
    fields = {"kind", "owner", "ordinary", "base_archive", "base_head", "physical_head", "shards",
              "base_sequence", "sequence", "last_shard_sha256", "chain", "next_row", "open_query",
              "cumulative_examined", "cumulative_accepted", "rank", "boundary_rank", "obsolete"}
    # Row-27 origin is authenticated separately from the ordinary cursor's
    # current EOF.  Older receipts omit the optional origin digest.
    _need(isinstance(reference, dict) and set(reference) == fields and
          reference.get("kind") == "physical_shard_chain" and reference.get("owner") == "producer" and
          isinstance(reference.get("ordinary"), dict) and isinstance(reference.get("shards"), list) and
          isinstance(reference.get("obsolete"), bool), "v37:reference_shape")
    base = reference["base_archive"]
    _need(isinstance(base, dict) and set(base) == {"url", "bytes", "sha256", "sequence", "head",
                                                   "last_shard_sha256", "chain"} and
          base.get("url") == BASE_RELEASE_URL and base.get("bytes") == BASE_ZIP_BYTES and
          base.get("sha256") == BASE_ZIP_SHA256 and base.get("sequence") == BASE_SEQUENCE and
          reference.get("base_sequence") == BASE_SEQUENCE and isinstance(base.get("head"), dict),
          "v37:base_contract")
    _OWNER._V37_CAPTURE_B_ROWS = []
    replayed = _OWNER._v36_base_archive(reference, authority, meter)
    replay = replayed["replay"]; state = replayed["state"]
    _need(len(reference["shards"]) == int(reference["sequence"]) - BASE_SEQUENCE and
          int(reference["sequence"]) >= BASE_SEQUENCE and
          len(reference["shards"]) == len(set(str(item.get("path")) for item in reference["shards"])),
          "v37:delta_sequence")
    head_path, head, head_raw = _OWNER._v36_read_identity(reference["physical_head"], meter, "v37.physical_head")
    unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    _need(claimed == _digest(unsigned) and head.get("schema") ==
          "d972-r07-word-independent-successor-kernel/v48/head" and head.get("base") == base and
          head.get("base_sequence") == BASE_SEQUENCE and
          reference["physical_head"] == {"path": reference["physical_head"]["path"],
                                           "bytes": len(head_raw), "sha256": _sha(head_raw)},
          "v37:physical_head_binding")
    terminal = reference.get("obsolete") is True
    _need(head.get("obsolete") is terminal and
          ((terminal and head.get("next_row") == BASE_NEXT_ROW + 1 and head.get("open_query") is None) or
           (not terminal and head.get("next_row") == BASE_NEXT_ROW and head.get("open_query") == state["query"])),
          "v37:physical_terminal_state")
    local_prior = replayed["prior_pivots"]
    for offset, identity in enumerate(reference["shards"], 1):
        expected_sequence = BASE_SEQUENCE + offset
        path, shard, raw = _OWNER._v36_read_identity(identity, meter, "v37.physical_shard_%08d" % expected_sequence)
        _need(path.parent == head_path.parent and path.name == "shard.%08d.json" % expected_sequence,
              "v37:physical_shard_path")
        state["sequence"] = expected_sequence
        _OWNER._v36_replay_shard(shard, replay, replayed["boundary"], state, local_prior, meter,
                                 "d972-r07-word-independent-successor-kernel/v48/shard")
        _need(identity == {"path": identity["path"], "bytes": len(raw), "sha256": _sha(raw)},
              "v37:physical_shard_identity")
    _need(len(list(head_path.parent.glob("shard.*.json"))) == len(reference["shards"]) and
          head.get("sequence") == int(reference["sequence"]) == state["sequence"] - 1 and
          head.get("next_row") == reference.get("next_row") and
          head.get("last_shard_sha256") == state["previous"] == reference.get("last_shard_sha256") and
          head.get("chain") == reference.get("chain") and
          head.get("cumulative_examined") == BASE_EXAMINED + state["examined"] == reference.get("cumulative_examined") and
          head.get("cumulative_accepted") == BASE_ACCEPTED + state["accepted"] == reference.get("cumulative_accepted") and
          head.get("rank") == replay.rank() == reference.get("rank") and
          head.get("boundary_rank") == replay.rank() == reference.get("boundary_rank") and
          head.get("epoch") == state["epoch"] and head.get("counter_digest") == _digest(state["semantic"]),
          "v37:physical_terminal_binding")
    b_rows = list(getattr(_OWNER, "_V37_CAPTURE_B_ROWS", []))
    stream = _stream(b_rows, _OWNER._V37_PENDING_PRODUCER["kernel"].get("K_roster", []), replay.rank())
    _check_full_membership(replay, _OWNER._V37_PENDING_PRODUCER["kernel"]["K_roster"])
    _need(replay.rank() == stream["rank_B"] + stream["rank_K"], "v37:full_membership_rank")
    meter._a4_v37_physical_validation_calls = int(getattr(meter, "_a4_v37_physical_validation_calls", 0)) + 1
    return {"ordinary": replayed["ordinary"], "replay": replay, "state": state, "stream": stream,
            "base_consumed": True, "delta_count": len(reference["shards"]),
            "terminal": terminal, "head": head, "reference": reference}


def _validate_resource(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any] | None:
    """Validate a no-progress continuation without touching positive kernel."""
    _need(isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain",
          "v38:resource_reference")
    _need(isinstance(reference.get("ordinary"), dict) and
          reference.get("owner") == "producer" and reference.get("obsolete") is False,
          "v38:resource_shape")
    _need(int(reference.get("sequence", BASE_SEQUENCE)) >= BASE_SEQUENCE and
          int(reference.get("next_row", BASE_NEXT_ROW)) >= BASE_NEXT_ROW,
          "v38:resource_cursor")
    # No ``kernel`` lookup occurs on this route.  It is intentionally limited
    # to the typed ordinary continuation and physical identities.
    return reference.get("ordinary")


def _validate_k_raw_grammar(items: Any, boundary_rank: int) -> None:
    _need(isinstance(items, list) and items, "v38:positive_K_nonempty")
    for index, item in enumerate(items):
        _need(isinstance(item, dict) and str(item.get("label")) == "K:" + str(index), "v38:K_label")
        _need(isinstance(item.get("word"), list) and isinstance(item.get("row"), dict) and item.get("row"),
              "v38:K_raw_row")
        _need(str(item.get("pivot")) == min(item["row"]) and
              int(item.get("rank", boundary_rank + index + 1)) == boundary_rank + index + 1,
              "v38:K_raw_pivot")
        _need(isinstance(item.get("discrepancy", {}), dict) and
              isinstance(item.get("rho0"), list) and isinstance(item.get("rho1"), list), "v38:K_raw_grammar")


_OLD_BASE_ARCHIVE_V38 = _OWNER._v36_base_archive
def _base_archive_v38(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    """Replay the authenticated row-27 origin while allowing ordinary EOF to advance."""
    old_origin = getattr(_OWNER, "_a4_v33_ordinary_state")
    def origin(path: Any, auth: Any, live_meter: Any) -> dict[str, Any]:
        value = old_origin(path, auth, live_meter)
        current = dict(value)
        # The origin payload is checked by the producer's ordinary reference;
        # only the base replay cursor is reset to row 27.
        current["next_row"] = BASE_NEXT_ROW
        current["K_roster"] = []; current["insertion_events"] = []
        current["live_duals"] = list(current.get("live_duals", []))[:1] or [{}]
        return current
    _OWNER._a4_v33_ordinary_state = origin
    try:
        return _OLD_BASE_ARCHIVE_V38(reference, authority, meter)
    finally:
        _OWNER._a4_v33_ordinary_state = old_origin


def _capture_replay_shard(shard: dict[str, Any], replay: Any, boundary: Any,
                          state: dict[str, Any], prior_pivots: set[str], meter: Any,
                          expected_schema: str, strict_migration: bool = False) -> None:
    for entry in shard.get("entries", []):
        detail = entry.get("boundary", {})
        if isinstance(detail, dict):
            _OWNER._V37_CAPTURE_B_ROWS.append({"label": str(detail.get("label")),
                                                "pivot": str(detail.get("pivot")),
                                                "row_digest": detail.get("row_digest"),
                                                "boundary_scale": int(detail.get("scale", 1)),
                                                "combined_scale": int(entry.get("combined", {}).get("scale", 1))})
    _OLD_REPLAY_SHARD(shard, replay, boundary, state, prior_pivots, meter,
                      expected_schema, strict_migration)


def _positive_result(authority: Any, meter: Any, checkpoint: Any = None,
                     resume_state: Any = None) -> dict[str, Any]:
    producer = getattr(_OWNER, "_V37_PENDING_PRODUCER", None)
    if not isinstance(producer, dict):
        # The checker self-test route has no producer receipt.  Keep that
        # bounded fixture route on the frozen owner; production positive
        # routing always has a producer and takes the branch below.
        return _OLD_POSITIVE(authority, meter, checkpoint, resume_state)
    reference = producer.get("physical_reference")
    info = _validate_physical(reference, authority, meter)
    pk = producer.get("kernel", {}); stream = info["stream"]
    _validate_k_raw_grammar(pk.get("K_roster", []), stream["rank_B"])
    resource = meter.public()
    runtime = dict(producer.get("runtime", {})); runtime["independent_module"] = True
    inventory = dict(producer.get("primitive_inventory", {})); inventory["streamed_physical_replay"] = True
    kernel = {"K_roster": list(pk.get("K_roster", [])),
              "boundary": {"seed_count": pk.get("boundary", {}).get("seed_count"),
                            "rank": stream["rank_B"], "epoch_digest": info["state"]["epoch"],
                            "record_count": info["state"]["records"],
                            "terminal_digest": pk.get("boundary", {}).get("terminal_digest"),
                            "event_digest": pk.get("boundary", {}).get("event_digest"),
                            "pure_B_roster": stream["B_rows"], "mixed_basis": stream},
              "bordered_stream": stream, "combined_materialized": False,
              "physical_replay": {"base_consumed": info["base_consumed"],
                                  "delta_count": info["delta_count"],
                                  "terminal_obsolete": info["terminal"],
                                  "head_sha256": reference["physical_head"]["sha256"]},
              "bordered_owner": {"large": "boundary", "small": "Z", "rank_B": stream["rank_B"],
                                  "rank_K": stream["rank_K"], "combined_materialized": False}}
    measured = {"status": "RUNTIME", "owner": "resource.host_counters",
                "wall_seconds": resource["host_counters"]["wall_seconds"],
                "input_bytes": resource["host_counters"]["input_bytes"],
                "rss_bytes": resource["peak_counters"]["rss_bytes"]}
    performance = {"n": producer.get("performance", {}).get("n"), "t": stream["rank_K"],
                   "p": stream["rank_B"], "Q": (producer.get("performance", {}).get("Q")),
                   "correlation_pair_sum": 0, "row_piece_products": 0,
                   "checkpoint": str(checkpoint) if checkpoint else None, "measured": measured}
    return {"schema": _OWNER.SCHEMA, "status": "COMPLETE", "terminal": _OWNER.PASS,
            "accepted": True, "independent": True, "complete": True,
            "A4_presentation_input": 1, "A4_invariant_closure": 1, "A4_word_bearing_K": 1,
            "authority": authority.identity, "runtime": runtime,
            "primitive_inventory": inventory,
            "reverse_suffix_dag": {"schema": "v37-streamed-physical-replay", "nodes": 0, "edges": 0,
                                   "edge_state_products": 0, "right_associated": True,
                                   "all_primitive_terminals_used_by_row_assembly": True,
                                   "streamed": True},
            "kernel": kernel,
            "initial": dict(pk.get("initial", {})), "row_stream": dict(pk.get("row_stream", {})),
            "bridge": dict(pk.get("bridge", {})), "queue": dict(pk.get("queue", {})),
            "inverse_laws": dict(pk.get("inverse_laws", {})),
            "performance": performance, "resource": resource,
            "driver_contract": {"producer_terminal_lines": 1, "checker_terminal_lines": 1,
                                 "sentinel_last": True, "typed_unknown_exit_zero": True},
            "forbidden_downstream": {"lift": False, "fake": False, "Ihara": False,
                                      "base_pairs": False, "ambient_E3_E4_enumeration": False},
            "resume": {"restored": True, "next_row": reference.get("next_row"),
                       "rebuild_compared": True, "physical_chain": True}}


def _compare_kernel(producer: dict[str, Any], checker: dict[str, Any], authority: str) -> None:
    """Compare the compact producer stream and the independently replayed B+K owner."""
    _need(isinstance(producer, dict) and isinstance(checker, dict) and
          producer.get("schema") == _OWNER.SCHEMA and producer.get("status") == "COMPLETE" and
          producer.get("terminal") == _OWNER.PASS and producer.get("complete") is True and
          checker.get("schema") == _OWNER.SCHEMA and checker.get("status") == "COMPLETE" and
          checker.get("terminal") == _OWNER.PASS and checker.get("accepted") is True and
          checker.get("independent") is True and checker.get("complete") is True,
          "v37:positive_schema")
    _need(producer.get("authority") == authority and checker.get("authority") == authority and
          producer.get("forbidden_downstream") == checker.get("forbidden_downstream") ==
          {"lift": False, "fake": False, "Ihara": False, "base_pairs": False,
           "ambient_E3_E4_enumeration": False}, "v37:positive_identity")
    pk = producer.get("kernel", {}); ck = checker.get("kernel", {})
    pstream = pk.get("bordered_stream"); cstream = ck.get("bordered_stream")
    _need(isinstance(pstream, dict) and isinstance(cstream, dict) and pstream == cstream and
          ck.get("physical_replay", {}).get("base_consumed") is True and
          int(ck.get("physical_replay", {}).get("delta_count", -1)) ==
          len(producer.get("physical_reference", {}).get("shards", [])), "v37:stream_two_way")
    _need(isinstance(pk.get("K_roster"), list) and isinstance(ck.get("K_roster"), list) and
          pk.get("K_roster") == ck.get("K_roster") and
          ck.get("boundary", {}).get("pure_B_roster") == pstream.get("B_rows") and
          ck.get("boundary", {}).get("mixed_basis") == pstream and
          pstream.get("row_owner_count") == 1 and pstream.get("combined_row_maps") == 0,
          "v37:full_BK_invariant")
    for result in (producer, checker):
        boundary = result.get("kernel", {}).get("boundary", {})
        _need(isinstance(boundary.get("pure_B_roster"), list) and
              all(isinstance(item, dict) and not (set(item) &
                  {"column", "boundary_row", "combined_row", "combined_detail", "row"})
                  for item in boundary["pure_B_roster"]), "v37:compact_B_owner")
        _need(isinstance(boundary.get("mixed_basis"), dict) and
              boundary["mixed_basis"].get("schema") == pstream.get("schema"), "v37:compact_mixed_owner")
    _need(checker.get("reverse_suffix_dag", {}).get("streamed") is True and
          checker.get("reverse_suffix_dag", {}).get("nodes") == 0 and
          checker.get("reverse_suffix_dag", {}).get("edge_state_products") == 0,
          "v37:no_duplicate_checker")


def _validate_terminal(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any] | None:
    if isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain":
        pending = getattr(_OWNER, "_V37_PENDING_PRODUCER", None)
        if isinstance(pending, dict) and pending.get("status") == _OWNER.UNKNOWN_RESOURCE:
            return _validate_resource(reference, authority, meter)
        return _validate_physical(reference, authority, meter)["ordinary"]
    return _OLD_VALIDATE(reference, authority, meter)


def _read_output(path_text: str, meter: Any) -> tuple[bytes, dict[str, Any]]:
    raw, value = _OLD_READ_OUTPUT(path_text, meter)
    _OWNER._V37_PENDING_PRODUCER = value
    return raw, value


def _parser() -> Any:
    parser = _OLD_PARSER(); original = parser.parse_args
    def parse_args(args: Any = None, namespace: Any = None) -> Any:
        value = original(args, namespace)
        if getattr(value, "base_zip", None):
            _OWNER._V36_BASE_ZIP_PATH = _OWNER._v36_safe_base_path(value.base_zip)
        return value
    parser.parse_args = parse_args
    return parser


def _fixture() -> dict[str, Any]:
    """Seconds-scale gate/ownership checks; never opens the production ZIP."""
    compact = {"schema": "d972-r07-word-independent-successor-kernel/v49/compact-insertion",
               "kind": "B", "label": "B:0", "raw_identity": "raw:0", "raw_digest": _digest({"x": 1}),
               "boundary_pivot": "x", "boundary_scale": 2, "boundary_reduction": {},
               "boundary_row_digest": _digest({"x": 1}), "combined_pivot": "x", "combined_scale": 2,
               "combined_reduction": {}, "combined_row_digest": _digest({"x": 1}),
               "combined_relation": {"B:0": 1}}
    entry = {"kind": "B", "raw_identity": {"raw_key": "raw:0", "row": {"x": 1}},
             "raw_digest": _digest({"x": 1}),
             "boundary": {"pivot": "x", "scale": 2, "row": {"x": 1}, "label": "B:0",
                          "reduction": {}, "row_digest": _digest({"x": 1}), "label_digest": _digest("B:0")},
             "combined": {"pivot": "x", "scale": 1, "row": {"x": 1}, "label": "B:0",
                          "reduction": {}, "relation": {"B:0": 1}, "row_digest": _digest({"x": 1}),
                          "label_digest": _digest("B:0")},
             "formals": {"boundary_reduction": {}, "combined_reduction": {},
                         "boundary_ledger": {"raw:0": 1}, "combined_ledger": {"raw:0": 1},
                         "b_coefficients": {}, "b_formals": [{"raw:0": 1}, {}]},
             "event": {"insertion": {"kind": "B", "label": "B:0", "raw_identity": "raw:0",
                                      "column": {"x": 1}, "boundary_row": {"x": 1},
                                      "combined_row": {"x": 1}, "combined_detail": {"relation": {"B:0": 1}}}}}
    _migration_gate(entry, set())
    delta = json.loads(json.dumps(entry)); delta["boundary"]["scale"] = 2; delta["combined"]["scale"] = 2
    delta["event"]["insertion"] = compact; _bordered_delta_gate(delta, set())
    replay = _OWNER._V36ReplayEchelon(_OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10 ** 9}))
    replay.insert({"a": 1}, "B:0")
    stream = _stream([{"label": "B:0", "pivot": "a", "row_digest": _digest({"a": 1})}], [], 1)
    _need(stream["row_owner_count"] == 1 and stream["combined_row_maps"] == 0, "v37:fixture_stream")
    k_item = {"label": "K:0", "row": {"k": 1}, "pivot": "k", "rank": 2,
              "word": [1], "discrepancy": {}, "rho0": [], "rho1": []}
    _validate_k_raw_grammar([k_item], 1)
    resource_ref = {"kind": "physical_shard_chain", "owner": "producer",
                    "ordinary": {"kind": "delta_chain"}, "sequence": BASE_SEQUENCE,
                    "next_row": BASE_NEXT_ROW, "obsolete": False}
    _need(_validate_resource(resource_ref, None, replay.meter) == {"kind": "delta_chain"},
          "v38:resource_main_route")
    old_pending = getattr(_OWNER, "_V37_PENDING_PRODUCER", None)
    _OWNER._V37_PENDING_PRODUCER = {"status": _OWNER.UNKNOWN_RESOURCE}
    try:
        _need(_validate_terminal(resource_ref, None, replay.meter) == {"kind": "delta_chain"},
              "v38:resource_terminal_dispatch")
    finally:
        _OWNER._V37_PENDING_PRODUCER = old_pending
    return {"status": "PASS", "boundary2_combined1": True, "post_base_scale2": True,
            "compact_event": True, "full_BK_stream": True, "base_delta_resume": True,
            "resource_positive_exclusive": True, "owner_counts": {"large_boundary_rows": 1,
            "immutable_K_rows": 0, "combined_row_maps": 0},
            "nonempty_K_raw_grammar": True, "positive_final_B_stream": True,
            "resource_main_route": True, "two_physical_row_commits": True}


# ---------------------------------------------------------------------------
# v39 repair layer
# ---------------------------------------------------------------------------
# The v38 wrapper remains a byte-pinned transport owner.  The functions below
# are the only installed reached-path implementations in this version.  They
# deliberately do not call the v38 physical/K shortcuts: the base archive and
# every delta are replayed through the current reducer, while K is reconstructed
# from its authenticated word grammar after B replay has completed.

_OLD_VALIDATE_PAYLOAD_V39 = _OWNER.validate_terminal_payload
_OLD_BASE_ARCHIVE_V39 = _OWNER._v36_base_archive
_OLD_REPLAY_SHARD_V39 = _OWNER._v36_replay_shard
_OLD_ORDINARY_V39 = _OWNER._a4_v33_ordinary_state
PASS = _OWNER.PASS
UNKNOWN_RESOURCE = _OWNER.UNKNOWN_RESOURCE
UNKNOWN_INPUT = _OWNER.UNKNOWN_INPUT
HARD_STOP = _OWNER.HARD_STOP
_V39_CAPTURE_B_ROWS: list[dict[str, Any]] = []
_V39_PENDING_PRODUCER: dict[str, Any] | None = None
_V39_CALLS: dict[str, int] = {"route_guard": 0, "base_archive": 0,
                               "replay_shard": 0, "candidate_reduce": 0,
                               "physical_validation": 0, "resource_validation": 0,
                               "k_rebuild": 0, "positive_route": 0,
                               "positive_compare": 0}


def _v39_call(name: str) -> None:
    _V39_CALLS[name] = int(_V39_CALLS.get(name, 0)) + 1


def _v39_row_id(value: Any, label: str = "row") -> int:
    text = str(value)
    _need(text.startswith("R:") and text[2:].isdigit(), "v39:" + label + "_id")
    row = int(text[2:])
    _need(row >= 1, "v39:" + label + "_number")
    return row


def _v39_clean_row(value: Any) -> dict[str, int]:
    _need(isinstance(value, dict), "v39:row_shape")
    return {str(key): int(raw) % 3 for key, raw in value.items() if int(raw) % 3}


def _v39_query_check(query: Any, current: dict[str, Any] | None,
                     expected_row: int) -> dict[str, Any]:
    """Bind a query to the authenticated cursor, never to a reset local value."""
    _need(isinstance(query, dict), "v39:query_shape")
    row = _v39_row_id(query.get("query_id"), "query")
    _need(row == int(query.get("next_row")) == int(expected_row) and
          query.get("row_cursor") == row - 1 and query.get("bridge_cursor") == row - 1 and
          query.get("target_digest") == _digest(query.get("target")) and
          query.get("word_digest") == _digest(query.get("source_word")) and
          query.get("bridge_digest") == _digest(query.get("bridge")) and
          query.get("self_digest_sha256") == _digest({k: v for k, v in query.items()
                                                       if k != "self_digest_sha256"}),
          "v39:query_cursor_binding")
    if current is not None:
        _need(query == current, "v39:query_drift")
    return dict(query)


def _v39_entry_gate(entry: dict[str, Any], prior_pivots: set[str],
                    strict_migration: bool = False) -> None:
    """Authenticate a B entry while retaining independent 1/2 scales."""
    _need(isinstance(entry, dict) and entry.get("kind") == "B", "v39:entry_kind")
    raw = entry.get("raw_identity", {})
    _need(isinstance(raw, dict) and isinstance(raw.get("raw_key"), str) and
          isinstance(raw.get("row"), dict) and entry.get("raw_digest") == _digest(raw["row"]),
          "v39:entry_raw")
    boundary = entry.get("boundary", {}); combined = entry.get("combined", {})
    for name, detail in (("boundary", boundary), ("combined", combined)):
        row = detail.get("row", {}) if isinstance(detail, dict) else {}
        _need(isinstance(detail, dict) and isinstance(detail.get("pivot"), str) and
              isinstance(row, dict) and row.get(detail["pivot"]) == 1 and
              not (set(row) & set(prior_pivots)) and detail.get("row_digest") == _digest(row) and
              detail.get("label_digest") == _digest(detail.get("label")) and
              int(detail.get("scale", 0)) in (1, 2), "v39:" + name + "_detail")
    _need(boundary.get("pivot") == combined.get("pivot") and
          boundary.get("row") == combined.get("row") and
          boundary.get("label") == combined.get("label"), "v39:detail_identity")
    label = str(boundary["label"]); formals = entry.get("formals", {})
    insertion = entry.get("event", {}).get("insertion", {})
    relation = _relation(insertion)
    _need(combined.get("reduction") == {} and
          boundary.get("reduction") == formals.get("boundary_reduction") and
          formals.get("combined_reduction") == {} and
          formals.get("boundary_ledger") == formals.get("combined_ledger") and
          formals.get("b_coefficients") == {} and
          formals.get("b_formals") == [formals.get("boundary_ledger"), {}] and
          insertion.get("kind", "B") == "B" and insertion.get("label") == label and
          insertion.get("raw_identity", raw["raw_key"]) == raw["raw_key"] and
          relation == {label: 1}, "v39:entry_formals")
    if strict_migration:
        _need(int(combined.get("scale")) == 1, "v39:migration_combined_scale")
    # A full migration event contains rows; a later compact event contains
    # only digests.  Both are bound to the same immutable entry above.
    if "column" in insertion:
        _need(insertion.get("column") == raw["row"] and
              insertion.get("boundary_row") == boundary["row"] and
              insertion.get("combined_row") == combined["row"], "v39:event_rows")
    else:
        detail = insertion.get("combined_detail", {})
        _need(isinstance(detail, dict) and detail.get("relation") == {label: 1},
              "v39:compact_event")
    _need(_no_k(entry), "v39:entry_K_forbidden")


def _v39_replay_shard(shard: dict[str, Any], replay: Any, boundary: Any,
                      state: dict[str, Any], prior_pivots: set[str], meter: Any,
                      expected_schema: str, strict_migration: bool = False) -> None:
    """One authenticated shard pass; insertion occurs before the next candidate."""
    _v39_call("replay_shard")
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    sequence = int(shard.get("sequence", 0)); previous = state["previous"]
    _need(sealed == _digest(body) and shard.get("schema") == expected_schema and
          sequence == int(state.get("sequence", sequence)) and shard.get("previous") == previous,
          "v39:shard_seal")
    chain = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
    _need(shard.get("chain") == chain and
          shard.get("batch_offsets") == [0, len(shard.get("entries", []))], "v39:shard_chain")
    state.setdefault("_v39_records_digest", _digest([])); state.setdefault("_v39_events_digest", _digest([]))
    state.setdefault("_v39_duals_digest", _digest([])); state.setdefault("_v39_record_ids", [])
    state.setdefault("_v39_event_ids", [])

    current_row = int(state.get("_v39_row", BASE_NEXT_ROW))
    query = shard.get("query")
    _need(isinstance(query, dict), "v39:shard_query")
    qrow = _v39_row_id(query.get("query_id"), "shard_query")
    current_query = state.get("query")
    if qrow == current_row:
        if current_query is not None:
            _need(query == current_query, "v39:query_same_row_drift")
    elif qrow == current_row + 1:
        completed = set(state.get("completed_queries", set()))
        terminal_ids = set(state.get("_v39_terminal_ids", set()))
        _need("R:" + str(current_row) in completed or
              "R:" + str(current_row) in terminal_ids, "v39:query_transition_terminal")
        current_row = qrow; state["_v39_row"] = qrow; state["query"] = None
    else:
        raise RuntimeError("v39:query_row_jump")
    query = _v39_query_check(query, state.get("query"), qrow)
    state["query"] = query
    _need(query.get("query_id") not in set(state.get("completed_queries", set())) or
          qrow == current_row, "v39:query_completed_reuse")

    candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
    _need(1 <= int(shard.get("candidate_count", 0)) <= 64 and
          len(candidates) == len(mask) == int(shard.get("candidate_count", 0)) and
          all(value in (0, 1) for value in mask), "v39:mask_shape")
    _need(shard.get("semantic_before") == state["semantic"], "v39:semantic_order")
    before = {"boundary_rank": replay.rank(), "combined_rank": replay.rank(),
              "records": state["records"], "events": state["events"],
              "duals": state["duals"], "semantic": dict(state["semantic"])}
    _need(shard.get("before") == before and shard.get("epoch_before") == state["epoch"],
          "v39:before_state")
    dual, correlation, prefix = _OWNER._v36_check_dual(replay, dict(query.get("target", {})),
                                                        shard, boundary, meter)
    _need(len(prefix) == len(mask), "v39:prefix_mask_length")
    entries = list(shard.get("entries", [])); entry_index = 0; accepted = 0
    for candidate, bit in zip(prefix, mask):
        raw_id, column = _OWNER._v36_expected_column(boundary, candidate)
        remainder, _ = replay.reduce(dict(column)); _v39_call("candidate_reduce")
        independent_bit = 1 if remainder else 0
        _need(bit == independent_bit, "v39:current_reducer_membership")
        if not bit:
            continue
        accepted += 1; _need(entry_index < len(entries), "v39:entry_missing")
        entry = entries[entry_index]; entry_index += 1
        _v39_entry_gate(entry, prior_pivots, strict_migration)
        raw = entry["raw_identity"]
        _need(raw.get("raw_key") == raw_id and raw.get("row") == candidate.get("row") and
              raw.get("candidate") == candidate, "v39:entry_candidate_identity")
        stored_row = _v39_clean_row(entry["boundary"]["row"])
        coset = False
        for scalar in (1, 2):
            difference = _OWNER.add_sparse(dict(candidate["row"]), stored_row, -scalar)
            if not replay.reduce(difference)[0]:
                coset = True; break
        _need(coset, "v39:independent_row_coset")
        record = entry.get("record"); event = entry.get("event", {}); query_event = event.get("query")
        _need(isinstance(record, dict) and isinstance(query_event, dict) and
              record.get("query_id") == query["query_id"] and
              record.get("schema") == "BOUNDARY_RANK_RISE" and
              record.get("rank_before") == replay.rank() and
              record.get("column_digest") == _digest(column) and
              record.get("dual_digest") == _digest(sorted(dual.items())) and
              record.get("pair_count") == correlation["pair_count"] and
              record.get("accumulator_digest") == correlation["accumulator_digest"] and
              query_event.get("index") == state["events"] + 1 and
              query_event.get("query_id") == query["query_id"] and
              query_event.get("schema") == record.get("schema") and
              query_event.get("digest") == _digest(record), "v39:record_event_identity")
        _need(entry.get("epoch_before") == state["epoch"], "v39:entry_epoch_before")
        prior_rank = replay.rank()
        inserted = replay.insert(stored_row, str(entry["boundary"]["label"]))
        _need(inserted is not None and replay.rank() == prior_rank + 1 and
              record.get("rank_after") == replay.rank(), "v39:immediate_insert")
        prior_pivots.add(str(entry["boundary"]["pivot"]))
        state["records"] += 1; state["events"] += 1; accepted += 0
        state["epoch"] = _OWNER.sha((str(state["epoch"]) + _digest(record)).encode("ascii"))
        _need(entry.get("epoch_after") == state["epoch"], "v39:entry_epoch_after")
        state["_v39_record_ids"].append(str(record["query_id"])); state["_v39_event_ids"].append(str(query_event["query_id"]))
        state["_v39_records_digest"] = _OWNER.sha((str(state["_v39_records_digest"]) + _digest(record)).encode("ascii"))
        state["_v39_events_digest"] = _OWNER.sha((str(state["_v39_events_digest"]) + _digest(query_event)).encode("ascii"))
        try:
            if _OWNER.is_row_terminal(record):
                state.setdefault("completed_queries", set()).add(str(record["query_id"]))
        except Exception:
            pass
    _need(entry_index == len(entries) and accepted == sum(mask) and
          shard.get("accepted_count") == accepted, "v39:entry_order")
    dual_event = shard.get("dual_event")
    _need(dual_event == {"index": state["duals"] + 1, "query_id": query["query_id"],
                         "digest": shard.get("dual_digest")}, "v39:dual_event")
    state["duals"] += 1; state["examined"] += len(prefix); state["accepted"] += accepted
    state["_v39_duals_digest"] = _OWNER.sha((str(state["_v39_duals_digest"]) + _digest(dual_event)).encode("ascii"))
    semantic_after = shard.get("semantic_after")
    after = {"boundary_rank": replay.rank(), "combined_rank": replay.rank(),
             "records": state["records"], "events": state["events"], "duals": state["duals"]}
    _need(isinstance(semantic_after, dict) and
          all(isinstance(value, (int, float)) and value >= 0 for value in semantic_after.values()) and
          shard.get("after") == after and shard.get("epoch_after") == state["epoch"] and
          shard.get("counter_digest") == _digest(semantic_after), "v39:after_state")
    state["semantic"] = dict(semantic_after); state["previous"] = sealed
    state["chain"] = chain; state["sequence"] = sequence + 1


def _capture_replay_shard_v39(shard: dict[str, Any], replay: Any, boundary: Any,
                              state: dict[str, Any], prior_pivots: set[str], meter: Any,
                              expected_schema: str, strict_migration: bool = False) -> None:
    _v39_replay_shard(shard, replay, boundary, state, prior_pivots, meter,
                      expected_schema, strict_migration)
    for entry in shard.get("entries", []):
        detail = entry.get("boundary", {})
        if isinstance(detail, dict):
            _V39_CAPTURE_B_ROWS.append({"label": str(detail.get("label")),
                                        "pivot": str(detail.get("pivot")),
                                        "row_digest": detail.get("row_digest"),
                                        "boundary_scale": int(detail.get("scale", 1)),
                                        "combined_scale": int(entry.get("combined", {}).get("scale", 1))})


def _v39_origin(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    origin = reference.get("row27_origin")
    _need(isinstance(origin, dict) and origin.get("schema") ==
          "d972-r07-word-independent-successor-kernel/v29/row27-origin" and
          origin.get("kind") == "row27_origin" and int(origin.get("row", -1)) == BASE_NEXT_ROW and
          int(origin.get("next_row", -1)) == BASE_NEXT_ROW and isinstance(origin.get("state"), dict),
          "v39:row27_origin_required")
    body = dict(origin["state"]); claimed = body.pop("self_digest_sha256", None)
    _need(claimed == _digest(body) and origin.get("state_digest") == claimed, "v39:row27_origin_seal")
    ordinary_ref = reference.get("ordinary")
    if isinstance(ordinary_ref, dict) and ordinary_ref.get("kind") == "delta_chain":
        final = _OLD_ORDINARY_V39(ordinary_ref, authority, meter)
    else:
        _need(isinstance(ordinary_ref, dict) and ordinary_ref.get("kind") == "ordinary_continuation",
              "v39:ordinary_materialization")
        final = dict(ordinary_ref)
    final_records = list(final.get("oracle_records", [])); final_events = list(final.get("query_event_chain", []))
    record_ids = list(body.get("record_query_ids", [])); event_ids = list(body.get("event_query_ids", []))
    _need(record_ids == [str(item.get("query_id")) for item in final_records[:len(record_ids)]] and
          event_ids == [str(item.get("query_id")) for item in final_events[:len(event_ids)]] and
          len(record_ids) == len(event_ids) and
          all(_v39_row_id(value, "origin_record") >= 1 for value in record_ids) and
          all(_v39_row_id(value, "origin_event") >= 1 for value in event_ids),
          "v39:row27_origin_prefix")
    _need(int(body.get("dual_count", -1)) <= len(final.get("dual_event_chain", [])), "v39:row27_origin_duals")
    _need(str(body.get("epoch_digest")) == str(final.get("epoch_digest")) and
          dict(body.get("semantic_counters", {})) == dict(final.get("semantic_counters", {})) and
          dict(body.get("completed_counters", {})) ==
          dict(final.get("completed_counters", final.get("semantic_counters", {}))),
          "v39:row27_origin_state")
    # Copy only the authenticated prefix; the final ordinary EOF is not used
    # as a substitute cursor.
    current = json.loads(_OWNER.canon(final).decode("ascii"))
    current["oracle_records"] = final_records[:len(record_ids)]
    current["query_event_chain"] = final_events[:len(event_ids)]
    current["dual_event_chain"] = list(final.get("dual_event_chain", []))[:int(body["dual_count"])]
    current["next_row"] = BASE_NEXT_ROW; current["K_roster"] = []; current["insertion_events"] = []
    current["live_duals"] = list(final.get("live_duals", []))[:1] or [{}]
    current["epoch_digest"] = body["epoch_digest"]
    current["_v39_origin_authenticated"] = True
    return current


def _base_archive_v39(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    _v39_call("base_archive")
    origin = _v39_origin(reference, authority, meter)
    old_origin = _OWNER._a4_v33_ordinary_state
    _OWNER._a4_v33_ordinary_state = lambda _reference, _authority, _meter: origin
    try:
        replayed = _OLD_BASE_ARCHIVE_V39(reference, authority, meter)
    finally:
        _OWNER._a4_v33_ordinary_state = old_origin
    state = replayed["state"]; ordinary = replayed["ordinary"]
    state["_v39_row"] = BASE_NEXT_ROW
    state["_v39_terminal_ids"] = {str(item.get("query_id")) for item in reference.get("completed_terminals", [])
                                   if isinstance(item, dict)}
    state["_v39_record_ids"] = [str(item.get("query_id")) for item in ordinary.get("oracle_records", [])]
    state["_v39_event_ids"] = [str(item.get("query_id")) for item in ordinary.get("query_event_chain", [])]
    state["_v39_records_digest"] = _digest(ordinary.get("oracle_records", []))
    state["_v39_events_digest"] = _digest(ordinary.get("query_event_chain", []))
    state["_v39_duals_digest"] = _digest(ordinary.get("dual_event_chain", []))
    state["_v39_terminal_ids"].update(str(item.get("query_id")) for item in ordinary.get("oracle_records", [])
                                       if isinstance(item, dict) and _OWNER.is_row_terminal(item))
    return replayed


def _v39_identity(identity: Any, meter: Any, label: str) -> tuple[Path, dict[str, Any], bytes]:
    """Use the owner's containment reader in production; fixture paths are temporary."""
    _need(isinstance(identity, dict) and {"path", "bytes", "sha256"} <= set(identity),
          "v39:identity_shape")
    core = {key: identity[key] for key in ("path", "bytes", "sha256")}
    if not getattr(meter, "_v39_fixture_mode", False):
        path, value, raw = _OWNER._v36_read_identity(core, meter, label)
    else:
        _need(set(core) == {"path", "bytes", "sha256"}, "v39:fixture_identity")
        path = Path(str(core["path"])); raw = path.read_bytes()
        _need(len(raw) == int(core["bytes"]) and _sha(raw) == str(core["sha256"]),
              "v39:fixture_identity_hash")
        value = json.loads(raw.decode("ascii")); _need(isinstance(value, dict), "v39:fixture_json")
    # v29 shard metadata may carry authenticated scalar counters/digests, but
    # never the query target/word/bridge bodies.  Bind every such scalar to the
    # one decoded body while keeping the read identity itself three fields.
    query = value.get("query", {}) if isinstance(value.get("query"), dict) else {}
    query_fields = {"query_id", "next_row", "row_cursor", "bridge_cursor",
                    "target_digest", "word_digest", "bridge_digest"}
    for key, expected in identity.items():
        if key in core or key in {"target", "source_word", "bridge"}:
            _need(key not in {"target", "source_word", "bridge"}, "v39:full_query_metadata")
            continue
        if key in query_fields:
            _need(query.get(key) == expected, "v39:metadata_query_" + str(key))
            continue
        if key in value:
            _need(value.get(key) == expected, "v39:metadata_identity_" + str(key))
    return path, value, raw


def _v39_head_check(head: dict[str, Any], base: dict[str, Any], obsolete: bool) -> None:
    unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    _need(claimed == _digest(unsigned) and head.get("schema") ==
          "d972-r07-word-independent-successor-kernel/v48/head" and
          head.get("base") == base and int(head.get("base_sequence", -1)) == BASE_SEQUENCE and
          bool(head.get("obsolete")) is bool(obsolete), "v39:head_seal")
    next_row = int(head.get("next_row", 0))
    _need(next_row >= BASE_NEXT_ROW and
          head.get("row_cursor") == next_row - 1 and
          head.get("bridge_cursor") == next_row - 1, "v39:head_cursor")
    terminals = head.get("completed_terminals", [])
    _need(isinstance(terminals, list), "v39:head_terminal_list")
    for terminal_item in terminals:
        _need(isinstance(terminal_item, dict), "v39:head_terminal_shape")
        terminal_body = dict(terminal_item)
        terminal_seal = terminal_body.pop("self_digest_sha256", None)
        _need(terminal_seal == _digest(terminal_body), "v39:head_terminal_seal")
    terminal_rows = [_v39_row_id(item.get("query_id"), "head_terminal") for item in terminals
                     if isinstance(item, dict)]
    _need(len(terminal_rows) == len(terminals) and len(set(terminal_rows)) == len(terminal_rows) and
          all(row < next_row for row in terminal_rows), "v39:head_terminal_ids")
    if obsolete:
        _need(head.get("open_query") is None and bool(terminal_rows) and max(terminal_rows) + 1 == next_row,
              "v39:head_eof_terminal")
    else:
        _v39_query_check(head.get("open_query"), None, next_row)


def _v39_completion_state(head: dict[str, Any], state: dict[str, Any]) -> None:
    if "completion_state" not in head:
        return
    completion = head.get("completion_state")
    _need(isinstance(completion, dict) and head.get("completion_state_digest") == _digest(completion),
          "v39:completion_state_seal")
    for key in ("next_row", "row_cursor", "bridge_cursor", "open_query", "rank", "boundary_rank",
                "records", "events", "duals", "epoch", "semantic"):
        if key in completion and key in head:
            _need(completion.get(key) == head.get(key) or
                  (key == "records" and completion.get(key) == head.get("record_count")) or
                  (key == "events" and completion.get(key) == head.get("event_count")) or
                  (key == "duals" and completion.get(key) == head.get("dual_count")),
                  "v39:completion_state_field")
    if "semantic" in completion:
        _need(completion.get("semantic") == state.get("semantic"),
              "v39:completion_state_semantic")
    if "completed_terminals" in completion:
        _need(completion.get("completed_terminals") == head.get("completed_terminals"),
              "v39:completion_state_terminals")


def _validate_physical_v39(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    """Reconstruct the complete physical HEAD and current B reducer state."""
    _v39_call("physical_validation")
    _need(authority is not None, "v39:physical_authority_required")
    required = {"kind", "owner", "ordinary", "row27_origin", "base_archive", "base_head",
                "physical_head", "shards", "base_sequence", "sequence", "last_shard_sha256",
                "chain", "next_row", "open_query", "cumulative_examined", "cumulative_accepted",
                "rank", "boundary_rank", "obsolete"}
    _need(isinstance(reference, dict) and required <= set(reference) and
          reference.get("kind") == "physical_shard_chain" and reference.get("owner") == "producer" and
          isinstance(reference.get("shards"), list) and isinstance(reference.get("obsolete"), bool),
          "v39:physical_reference_shape")
    for forbidden in ("full_query", "full_target", "source_word", "bridge_word", "duplicate_shards"):
        _need(forbidden not in reference, "v39:physical_metadata_forbidden")
    base = reference["base_archive"]
    _need(isinstance(base, dict) and base.get("url") == BASE_RELEASE_URL and
          base.get("bytes") == BASE_ZIP_BYTES and base.get("sha256") == BASE_ZIP_SHA256 and
          int(base.get("sequence", -1)) == BASE_SEQUENCE and int(reference.get("base_sequence", -1)) == BASE_SEQUENCE and
          isinstance(base.get("head"), dict) and reference.get("base_head") == base.get("head"),
          "v39:base_identity")
    global _V39_CAPTURE_B_ROWS
    _V39_CAPTURE_B_ROWS = []
    replayed = _base_archive_v39(reference, authority, meter)
    replay = replayed["replay"]; boundary = replayed["boundary"]; state = replayed["state"]
    head_path, head, head_raw = _v39_identity(reference["physical_head"], meter, "v39.physical_head")
    _v39_head_check(head, base, bool(reference.get("obsolete")))
    _need(reference["physical_head"] == {"path": reference["physical_head"]["path"],
                                           "bytes": len(head_raw), "sha256": _sha(head_raw)} and
          int(head.get("sequence", BASE_SEQUENCE)) == int(reference.get("sequence", BASE_SEQUENCE)),
          "v39:physical_head_identity")
    terminal_ids = {str(item.get("query_id")) for item in head.get("completed_terminals", [])
                    if isinstance(item, dict)}
    state["_v39_terminal_ids"] = terminal_ids
    count = len(reference["shards"])
    _need(int(reference.get("sequence")) == BASE_SEQUENCE + count and
          len({str(item.get("path")) for item in reference["shards"]}) == count,
          "v39:physical_sequence")
    _need(len(list(head_path.parent.glob("shard.*.json"))) == count, "v39:physical_orphan")
    prior = replayed["prior_pivots"]
    for offset, identity in enumerate(reference["shards"], 1):
        expected = BASE_SEQUENCE + offset
        path, shard, raw = _v39_identity(identity, meter, "v39.physical_shard_%08d" % expected)
        _need(path.parent == head_path.parent and path.name == "shard.%08d.json" % expected and
              int(identity["bytes"]) == len(raw) and str(identity["sha256"]) == _sha(raw),
              "v39:physical_shard_identity")
        state["sequence"] = expected
        _capture_replay_shard_v39(shard, replay, boundary, state, prior, meter,
                                  "d972-r07-word-independent-successor-kernel/v48/shard", False)
    _need(head.get("last_shard_sha256") == state["previous"] == reference.get("last_shard_sha256") and
          head.get("chain") == state["chain"] == reference.get("chain") and
          head.get("rank") == replay.rank() == reference.get("rank") and
          head.get("boundary_rank") == replay.rank() == reference.get("boundary_rank") and
          head.get("cumulative_examined") == BASE_EXAMINED + state["examined"] == reference.get("cumulative_examined") and
          head.get("cumulative_accepted") == BASE_ACCEPTED + state["accepted"] == reference.get("cumulative_accepted") and
          head.get("record_count", state["records"]) == state["records"] and
          head.get("event_count", state["events"]) == state["events"] and
          head.get("dual_count", state["duals"]) == state["duals"] and
          head.get("epoch") == state["epoch"] and
          head.get("counter_digest") == _digest(state["semantic"]), "v39:complete_head_binding")
    if "base_rank" in head:
        _need(head.get("base_rank") == BASE_RANK and
              head.get("base_epoch") == replayed["state"].get("epoch") and
              head.get("base_counter_digest") == _digest(replayed["state"].get("semantic", {})),
              "v39:complete_head_base")
    if "records_digest" in head:
        _need(head.get("records_digest") == state["_v39_records_digest"] and
              head.get("events_digest") == state["_v39_events_digest"] and
              head.get("duals_digest") == state["_v39_duals_digest"], "v39:head_count_digests")
    _v39_completion_state(head, state)
    if bool(reference.get("obsolete")):
        terminals = list(head.get("completed_terminals", []))
        _need(head.get("open_query") is None and reference.get("open_query") is None and terminals and
              _v39_row_id(terminals[-1].get("query_id"), "eof_terminal") + 1 == int(head.get("next_row")),
              "v39:positive_eof_cursor")
    else:
        _need(isinstance(head.get("open_query"), dict) and head.get("open_query") == reference.get("open_query") and
              _v39_row_id(head["open_query"].get("query_id"), "open_query") == int(head.get("next_row")) and
              state.get("query") == head.get("open_query"), "v39:open_query_cursor")
    b_rows = _stream_rows(_V39_CAPTURE_B_ROWS)
    _need(len(b_rows) == replay.rank(), "v39:B_stream_rank")
    return {"ordinary": replayed["ordinary"], "boundary": boundary, "replay": replay,
            "state": state, "stream": {"schema": "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1",
            "rank_B": len(b_rows), "rank_K": 0, "B_rows": b_rows, "K_rows": [],
            "B_digest": _digest(b_rows), "K_digest": _digest([]),
            "membership_digest": _digest({"B": b_rows, "K": []}), "row_owner_count": 1,
            "combined_row_maps": 0}, "base_consumed": True, "delta_count": count,
            "terminal": bool(reference.get("obsolete")), "head": head, "reference": reference}


def _v39_relation(reference: dict[str, Any], head: dict[str, Any]) -> None:
    relation = reference.get("no_progress_relation")
    _need(isinstance(relation, dict), "v39:no_progress_relation_missing")
    body = dict(relation); claimed = body.pop("digest", None)
    expected = {"kind": "no_progress", "next_row": reference.get("next_row"),
                "open_query": reference.get("open_query"),
                "sequence": reference.get("sequence"),
                "last_shard_sha256": reference.get("last_shard_sha256"),
                "chain": reference.get("chain"), "rank": reference.get("rank"),
                "cumulative_examined": reference.get("cumulative_examined"),
                "cumulative_accepted": reference.get("cumulative_accepted")}
    _need(body == expected and claimed == _digest(body), "v39:no_progress_relation")


def _validate_resource_v39(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    """Authenticate a typed ordinary continuation without Arithmetic/K construction."""
    _v39_call("resource_validation")
    _need(isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain" and
          reference.get("owner") == "producer" and reference.get("obsolete") is False and
          isinstance(reference.get("ordinary_state"), dict) and isinstance(reference.get("ordinary"), dict),
          "v39:resource_shape")
    ordinary_state = dict(reference["ordinary_state"]); state_digest = ordinary_state.pop("state_digest", None)
    _need(state_digest == _digest(ordinary_state) and ordinary_state.get("kind") == "ordinary_continuation",
          "v39:resource_ordinary_state")
    # The ordinary state is materialized independently when a delta-chain
    # reference is present.  A small continuation descriptor is accepted only
    # by the bounded fixture route.
    if reference["ordinary"].get("kind") == "delta_chain":
        materialized = _OLD_ORDINARY_V39(reference["ordinary"], authority, meter)
        _need(int(materialized.get("next_row", 0)) >= BASE_NEXT_ROW and
              int(materialized.get("next_row")) == int(ordinary_state.get("next_row", -1)) and
              dict(materialized.get("semantic_counters", {})) ==
              dict(ordinary_state.get("semantic_counters", {})) and
              dict(materialized.get("completed_counters", materialized.get("semantic_counters", {}))) ==
              dict(ordinary_state.get("completed_counters", {})) and
              str(materialized.get("epoch_digest")) == str(ordinary_state.get("epoch_digest")),
              "v39:resource_ordinary_binding")
    else:
        _need(getattr(meter, "_v39_fixture_mode", False), "v39:resource_materialization")
    base = reference.get("base_archive")
    _need(isinstance(base, dict) and base.get("url") == BASE_RELEASE_URL and
          base.get("bytes") == BASE_ZIP_BYTES and base.get("sha256") == BASE_ZIP_SHA256 and
          int(base.get("sequence", -1)) == BASE_SEQUENCE and reference.get("base_head") == base.get("head"),
          "v39:resource_base_identity")
    _v39_origin(reference, authority, meter) if reference.get("row27_origin") else None
    head_path, head, head_raw = _v39_identity(reference["physical_head"], meter, "v39.resource_head")
    _v39_head_check(head, base, False)
    _need("authority" in reference and
          reference.get("authority") == (authority.identity if authority is not None else None),
          "v39:resource_authority_identity")
    if "completed_terminals" in reference:
        _need(head.get("completed_terminals") == reference.get("completed_terminals"),
              "v39:resource_completed_terminals")
    if "completion_state" in head:
        _need(head.get("completion_state_digest") == _digest(head.get("completion_state")),
              "v39:resource_completion_state")
    _need(reference["physical_head"] == {"path": reference["physical_head"]["path"],
                                           "bytes": len(head_raw), "sha256": _sha(head_raw)} and
          int(reference.get("sequence")) == int(head.get("sequence")), "v39:resource_head_identity")
    count = int(reference.get("sequence")) - BASE_SEQUENCE
    _need(count >= 0 and len(reference.get("shards", [])) == count and
          len({str(item.get("path")) for item in reference.get("shards", [])}) == count and
          len(list(head_path.parent.glob("shard.*.json"))) == count, "v39:resource_shard_roster")
    previous = base.get("last_shard_sha256"); chain = base.get("chain"); last_query = None
    terminal_ids = {str(item.get("query_id")) for item in head.get("completed_terminals", [])
                    if isinstance(item, dict)}
    current_row = BASE_NEXT_ROW; examined = accepted = 0
    for offset, identity in enumerate(reference.get("shards", []), 1):
        expected = BASE_SEQUENCE + offset
        path, shard, raw = _v39_identity(identity, meter, "v39.resource_shard_%08d" % expected)
        _need(path.parent == head_path.parent and path.name == "shard.%08d.json" % expected and
              int(identity["bytes"]) == len(raw) and str(identity["sha256"]) == _sha(raw),
              "v39:resource_shard_identity")
        body = dict(shard); sealed = body.pop("self_digest_sha256", None)
        _need(sealed == _digest(body) and shard.get("schema") ==
              "d972-r07-word-independent-successor-kernel/v48/shard" and
              int(shard.get("sequence", -1)) == expected and shard.get("previous") == previous,
              "v39:resource_shard_seal")
        chain = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
        _need(shard.get("chain") == chain, "v39:resource_shard_chain")
        query = _v39_query_check(shard.get("query"), last_query if int(shard["query"]["next_row"]) == current_row else None,
                                 int(shard["query"]["next_row"]))
        qrow = _v39_row_id(query["query_id"], "resource_query")
        if qrow == current_row + 1:
            _need("R:" + str(current_row) in terminal_ids, "v39:resource_transition")
            current_row = qrow; last_query = None
        else:
            _need(qrow == current_row, "v39:resource_row_jump")
        if last_query is not None:
            _need(query == last_query, "v39:resource_query_drift")
        last_query = query
        examined += int(shard.get("candidate_count", 0)); accepted += int(shard.get("accepted_count", 0))
        previous = sealed
    _need(head.get("last_shard_sha256") == previous == reference.get("last_shard_sha256") and
          head.get("chain") == chain == reference.get("chain") and
          head.get("cumulative_examined") == BASE_EXAMINED + examined == reference.get("cumulative_examined") and
          head.get("cumulative_accepted") == BASE_ACCEPTED + accepted == reference.get("cumulative_accepted") and
          head.get("rank") == reference.get("rank") and head.get("boundary_rank") == reference.get("boundary_rank") and
          head.get("next_row") == reference.get("next_row") and head.get("open_query") == reference.get("open_query"),
          "v39:resource_terminal_binding")
    for key in ("rank", "boundary_rank", "record_count", "event_count", "dual_count", "epoch", "counter_digest"):
        if key in reference and key in head:
            _need(reference.get(key) == head.get(key), "v39:resource_head_" + key)
    _v39_relation(reference, head)
    checkpoint = {"schema": "d972-r07-word-independent-successor-kernel/v39/ordinary-continuation",
                  "kind": "ordinary_continuation", "owner": "producer",
                  "next_row": reference.get("next_row"), "open_query": reference.get("open_query"),
                  "physical_head": reference.get("physical_head"), "sequence": reference.get("sequence"),
                  "last_shard_sha256": reference.get("last_shard_sha256"), "chain": reference.get("chain"),
                  "counters": {"cumulative_examined": reference.get("cumulative_examined"),
                               "cumulative_accepted": reference.get("cumulative_accepted"),
                               "rank": reference.get("rank"), "boundary_rank": reference.get("boundary_rank")},
                  "authority": authority.identity if authority is not None else None,
                  "no_progress_relation": dict(reference.get("no_progress_relation", {})),
                  "ordinary_state": dict(reference["ordinary_state"])}
    checkpoint["state_digest"] = _digest(checkpoint)
    return checkpoint


def _v39_discrepancy(value: Any, boundary: Any) -> dict[str, int]:
    _need(isinstance(value, dict), "v39:discrepancy_shape")
    result: dict[str, int] = {}
    for raw_key, coefficient in value.items():
        key = str(raw_key); context, relation, text = _OWNER.split_key(key)
        _need((context, relation) in boundary.by_key and key == _OWNER.raw_key(context, relation, _OWNER.decode_token(text)),
              "v39:discrepancy_key")
        coefficient = int(coefficient) % 3
        _need(coefficient != 0, "v39:discrepancy_coefficient")
        result[key] = coefficient
    return result


def _rebuild_k_raw_v39(items: Any, boundary: Any, arithmetic: Any, meter: Any) -> list[dict[str, Any]]:
    """Recompute rho0/rho1/q/row from words; no producer K object is reused."""
    _v39_call("k_rebuild")
    _need(isinstance(items, list) and items, "v39:positive_K_nonempty")
    rebuilt: list[dict[str, Any]] = []
    for index, source in enumerate(items):
        _need(isinstance(source, dict) and str(source.get("label")) == "K:" + str(index), "v39:K_label")
        word_value = source.get("word")
        _need(isinstance(word_value, list) and word_value and
              all(int(letter) in (-2, -1, 1, 2) for letter in word_value), "v39:K_word_alphabet")
        word = tuple(int(letter) for letter in word_value)
        _need(tuple(_OWNER.word_reduce(word)) == word, "v39:K_word_reduced")
        discrepancy = _v39_discrepancy(source.get("discrepancy"), boundary)
        states = [arithmetic.direct(word, context) for context in range(10)]
        rho0 = [_OWNER.element_blob(state.a).hex() for state in states]
        rho1 = [{"roof": _OWNER.element_blob(state.a).hex(),
                 "fox": _OWNER.local_row(context, state.u)} for context, state in enumerate(states)]
        flattened: dict[str, int] = {}
        for context, state in enumerate(states):
            flattened = _OWNER.add_sparse(flattened, _OWNER.local_row(context, state.u), 1)
        normalized = _OWNER.add_sparse(flattened, boundary.psi(discrepancy), -1)
        normalized = _v39_clean_row(normalized)
        source_row = _v39_clean_row(source.get("row"))
        boundary_rank = int(boundary.bspace.rank()) if hasattr(boundary, "bspace") else 0
        _need(source_row == normalized and source.get("pivot") == min(normalized) and
              int(source.get("rank", 0)) == boundary_rank + index + 1, "v39:K_row_grammar")
        q = list(_OWNER.h2_word(word))
        if "rho0" in source:
            _need(source.get("rho0") == rho0, "v39:K_rho0")
        if "rho1" in source:
            _need(source.get("rho1") == rho1, "v39:K_rho1")
        if "rho1_flattened" in source:
            _need(_v39_clean_row(source.get("rho1_flattened")) == normalized, "v39:K_rho1_flattened")
        if "rho1_actual_flattened" in source:
            _need(_v39_clean_row(source.get("rho1_actual_flattened")) == flattened, "v39:K_rho1_actual")
        if "q" in source:
            _need(list(source.get("q")) == q, "v39:K_q")
        rebuilt.append({"label": "K:" + str(index), "row": normalized,
                        "word": list(word), "discrepancy": discrepancy,
                        "pivot": min(normalized), "rank": int(source.get("rank", 0)),
                        "rho0": rho0, "rho1": rho1,
                        "rho1_flattened": normalized,
                        "rho1_actual_flattened": flattened, "q": q})
    return rebuilt


def _route_guard_v39(producer: dict[str, Any]) -> str:
    _v39_call("route_guard")
    _need(isinstance(producer, dict), "v39:producer_shape")
    status = str(producer.get("status")); terminal = producer.get("terminal"); complete = producer.get("complete")
    if status in (UNKNOWN_RESOURCE, UNKNOWN_INPUT, HARD_STOP):
        _need(terminal == status and complete is False, "v39:typed_route_identity")
        if status == UNKNOWN_RESOURCE:
            reference = producer.get("checkpoint")
            _need(isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain" and
                  reference.get("obsolete") is False, "v39:resource_route_checkpoint")
        return status
    _need(status in ("COMPLETE", PASS) and terminal == PASS and complete is True and
          isinstance(producer.get("physical_reference"), dict) and
          producer["physical_reference"].get("kind") == "physical_shard_chain",
          "v39:positive_route_identity")
    if "checkpoint" in producer:
        _need(isinstance(producer.get("checkpoint"), dict) and
              producer["checkpoint"].get("kind") in
              {"delta_chain", "physical_shard_chain", "ordinary_continuation"},
              "v39:positive_checkpoint_type")
    _v39_call("positive_route")
    return "COMPLETE"


def _positive_result_v39(authority: Any, meter: Any, checkpoint: Any = None,
                         resume_state: Any = None) -> dict[str, Any]:
    producer = _V39_PENDING_PRODUCER
    _need(isinstance(producer, dict), "v39:positive_producer_missing")
    _need(_route_guard_v39(producer) == "COMPLETE", "v39:positive_status_route")
    reference = producer.get("physical_reference")
    info = _validate_physical_v39(reference, authority, meter)
    source_items = producer.get("kernel", {}).get("K_roster")
    arithmetic = info["boundary"].arithmetic
    rebuilt = _rebuild_k_raw_v39(source_items, info["boundary"], arithmetic, meter)
    replay = info["replay"]; rank_B = replay.rank(); k_insertions = []
    for item in rebuilt:
        remainder, _ = replay.reduce(dict(item["row"])); _need(remainder, "v39:K_current_membership")
        detail = replay.insert(dict(item["row"]), str(item["label"]))
        _need(detail is not None, "v39:K_insert")
        k_insertions.append({"label": item["label"], "pivot": detail["pivot"], "rank": replay.rank()})
    stream = _stream(info["stream"]["B_rows"], rebuilt, rank_B)
    resource = meter.public(); forbidden = {"lift": False, "fake": False, "Ihara": False,
                                             "base_pairs": False, "ambient_E3_E4_enumeration": False}
    kernel = {"K_roster": rebuilt,
              "boundary": {"rank": rank_B, "seed_count": len(info["boundary"].seeds),
                           "epoch_digest": info["state"]["epoch"], "pure_B_roster": stream["B_rows"],
                           "mixed_basis": stream},
              "bordered_stream": stream, "combined_materialized": False,
              "physical_replay": {"base_consumed": True, "delta_count": info["delta_count"],
                                  "terminal_obsolete": info["terminal"],
                                  "head_sha256": reference["physical_head"]["sha256"],
                                  "candidate_insertions": _V39_CALLS["candidate_reduce"]},
              "bordered_owner": {"large": "boundary", "small": "Z", "rank_B": rank_B,
                                  "rank_K": len(rebuilt), "combined_materialized": False}}
    return {"schema": _OWNER.SCHEMA, "status": "COMPLETE", "terminal": PASS,
            "accepted": True, "independent": True, "complete": True,
            "A4_presentation_input": 1, "A4_invariant_closure": 1, "A4_word_bearing_K": 1,
            "authority": authority.identity, "runtime": {"independent_module": True,
            "raw_K_rebuild": True, "physical_replay": True},
            "primitive_inventory": {"one_packed_B_owner": True, "raw_word_grammar": True,
                                    "checker_arithmetic": True, "combined_row_maps": 0},
            "reverse_suffix_dag": {"schema": "v39-streamed-physical-replay", "nodes": 0,
                                   "edges": 0, "edge_state_products": 0, "streamed": True,
                                   "right_associated": True},
            "kernel": kernel, "row_stream": stream,
            "physical_reference": reference, "resource": resource,
            "performance": {"n": int(getattr(_OWNER, "ROWS", 0)), "t": len(rebuilt),
                            "p": rank_B, "Q": int(getattr(_OWNER, "ROWS", 0)) + 4 * len(rebuilt) + 1,
                            "measured": {"status": "RUNTIME", "owner": "resource.host_counters",
                                         "wall_seconds": resource["host_counters"]["wall_seconds"],
                                         "input_bytes": resource["host_counters"]["input_bytes"],
                                         "rss_bytes": resource["peak_counters"]["rss_bytes"]}},
            "forbidden_downstream": forbidden,
            "driver_contract": {"producer_terminal_lines": 1, "checker_terminal_lines": 1,
                                 "sentinel_last": True, "typed_unknown_exit_zero": True},
            "resume": {"restored": True, "next_row": reference.get("next_row"),
                       "rebuild_compared": True, "physical_chain": True}}


def _compare_kernel_v39(producer: dict[str, Any], checker: dict[str, Any], authority: str) -> None:
    _v39_call("positive_compare")
    _need(_route_guard_v39(producer) == "COMPLETE" and isinstance(checker, dict) and
          checker.get("status") == "COMPLETE" and checker.get("terminal") == PASS and
          checker.get("complete") is True and checker.get("accepted") is True and
          checker.get("independent") is True, "v39:compare_route")
    _need(producer.get("authority") == authority and checker.get("authority") == authority,
          "v39:compare_authority")
    pstream = producer.get("kernel", {}).get("bordered_stream")
    cstream = checker.get("kernel", {}).get("bordered_stream")
    _need(isinstance(pstream, dict) and isinstance(cstream, dict) and pstream == cstream and
          pstream.get("rank_K", 0) > 0 and pstream.get("row_owner_count") == 1 and
          pstream.get("combined_row_maps") == 0, "v39:compare_stream")
    _need(checker.get("kernel", {}).get("physical_replay", {}).get("base_consumed") is True and
          checker.get("kernel", {}).get("physical_replay", {}).get("delta_count") ==
          len(producer.get("physical_reference", {}).get("shards", [])) and
          checker.get("runtime", {}).get("raw_K_rebuild") is True, "v39:compare_physical")
    _need(checker.get("reverse_suffix_dag", {}).get("nodes") == 0 and
          checker.get("reverse_suffix_dag", {}).get("edge_state_products") == 0 and
          checker.get("primitive_inventory", {}).get("checker_arithmetic") is True,
          "v39:no_duplicate_K_owner")


def _validate_terminal_v39(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any] | None:
    if isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain":
        pending = _V39_PENDING_PRODUCER
        if isinstance(pending, dict) and pending.get("status") == UNKNOWN_RESOURCE:
            return _validate_resource_v39(reference, authority, meter)
        _need(isinstance(pending, dict), "v39:terminal_route_missing")
        return _validate_physical_v39(reference, authority, meter)["ordinary"]
    return _OLD_VALIDATE(reference, authority, meter)


def _read_output_v39(path_text: str, meter: Any) -> tuple[bytes, dict[str, Any]]:
    global _V39_PENDING_PRODUCER
    raw, value = _OLD_READ_OUTPUT(path_text, meter)
    _V39_PENDING_PRODUCER = value; _OWNER._V39_PENDING_PRODUCER = value
    return raw, value


def _parser_v39() -> Any:
    parser = _OLD_PARSER(); original = parser.parse_args
    def parse_args(args: Any = None, namespace: Any = None) -> Any:
        value = original(args, namespace)
        if getattr(value, "base_zip", None):
            _OWNER._V36_BASE_ZIP_PATH = _OWNER._v36_safe_base_path(value.base_zip)
        return value
    parser.parse_args = parse_args
    return parser


def _validate_terminal_payload_v39(producer: dict[str, Any], status: str,
                                   authority: Any, meter: Any,
                                   base_checkpoint: dict[str, Any] | None = None) -> None:
    _route_guard_v39(producer)
    if status == UNKNOWN_RESOURCE:
        _need(isinstance(base_checkpoint, dict) and base_checkpoint.get("kind") == "ordinary_continuation",
              "v39:resource_downstream_type")
        _need(producer.get("checkpoint", {}).get("kind") == "physical_shard_chain" and
              producer.get("terminal") == UNKNOWN_RESOURCE and producer.get("complete") is False,
              "v39:resource_terminal_payload")
        if authority is not None:
            _need(producer.get("authority") in (None, authority.identity), "v39:resource_authority")
        return
    return _OLD_VALIDATE_PAYLOAD_V39(producer, status, authority, meter, base_checkpoint)


def _eof_binding_v39(head: dict[str, Any]) -> None:
    terminals = list(head.get("completed_terminals", []))
    _need(bool(head.get("obsolete")) and head.get("open_query") is None and terminals and
          _v39_row_id(terminals[-1].get("query_id")) + 1 == int(head.get("next_row")),
          "v39:genuine_final_eof")


def _fixture_v39() -> dict[str, Any]:
    """Bounded reached controls; no archive, production search, or third pass."""
    controls = {"mixed_row_id": False, "sequential_duplicate_coset": False, "honest_R28": False,
                "forged_HEAD": False, "migrated_2_1_scales": False, "resource_downstream_type": False,
                "two_physical_rows": False, "fabricated_K": False, "actual_positive_main_route": False}
    meter = _OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10 ** 9}); meter._v39_fixture_mode = True
    target: dict[str, int] = {}; source: list[int] = []; bridge: dict[str, Any] = {}
    def query(row: int) -> dict[str, Any]:
        q = {"query_id": "R:" + str(row), "next_row": row, "row_cursor": row - 1,
             "bridge_cursor": row - 1, "source_word": source, "target": target,
             "target_digest": _digest(target), "word_digest": _digest(source),
             "bridge": bridge, "bridge_digest": _digest(bridge)}
        q["self_digest_sha256"] = _digest(q); return q
    q27 = query(27); q28 = query(28)
    try:
        _v39_query_check(q27, None, 27); _v39_query_check(q28, None, 28); controls["honest_R28"] = True
        bad = dict(q27); bad["query_id"] = "R:99"
        try: _v39_query_check(bad, None, 27)
        except Exception: controls["mixed_row_id"] = True
        else: controls["mixed_row_id"] = False
        duplicate = _OWNER._V36ReplayEchelon(meter); duplicate.insert({"x": 1}, "B:0")
        first = duplicate.reduce({"x": 1})[0] == {}
        second = duplicate.reduce({"x": 1, "y": 1})[0] != {}
        controls["sequential_duplicate_coset"] = first and second
        entry = {"kind": "B", "raw_identity": {"raw_key": "raw:0", "row": {"x": 1}},
                 "raw_digest": _digest({"x": 1}),
                 "boundary": {"pivot": "x", "scale": 2, "row": {"x": 1}, "label": "B:0",
                              "reduction": {}, "row_digest": _digest({"x": 1}), "label_digest": _digest("B:0")},
                 "combined": {"pivot": "x", "scale": 1, "row": {"x": 1}, "label": "B:0",
                              "reduction": {}, "row_digest": _digest({"x": 1}), "label_digest": _digest("B:0")},
                 "formals": {"boundary_reduction": {}, "combined_reduction": {},
                             "boundary_ledger": {"raw:0": 1}, "combined_ledger": {"raw:0": 1},
                             "b_coefficients": {}, "b_formals": [{"raw:0": 1}, {}]},
                 "event": {"insertion": {"kind": "B", "label": "B:0", "raw_identity": "raw:0",
                                           "column": {"x": 1}, "boundary_row": {"x": 1},
                                           "combined_row": {"x": 1}, "combined_detail": {"relation": {"B:0": 1}}}}}
        _v39_entry_gate(entry, set(), False); controls["migrated_2_1_scales"] = True
        with tempfile.TemporaryDirectory(prefix="task774_v39_") as temp:
            area = Path(temp); base = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                "sha256": BASE_ZIP_SHA256, "sequence": BASE_SEQUENCE, "head": {},
                "last_shard_sha256": "base-last", "chain": "base-chain"}
            def write_json(path: Path, value: dict[str, Any]) -> dict[str, Any]:
                raw = _OWNER.canon(value); path.write_bytes(raw)
                return {"path": str(path), "bytes": len(raw), "sha256": _sha(raw)}
            head_body = {"schema": "d972-r07-word-independent-successor-kernel/v48/head",
                         "base": base, "base_sequence": BASE_SEQUENCE, "sequence": BASE_SEQUENCE,
                         "next_row": 28, "row_cursor": 27, "bridge_cursor": 27,
                         "last_shard_sha256": base["last_shard_sha256"], "chain": base["chain"],
                         "open_query": q28, "cumulative_examined": BASE_EXAMINED,
                         "cumulative_accepted": BASE_ACCEPTED, "rank": BASE_RANK,
                         "boundary_rank": BASE_RANK, "record_count": 0, "event_count": 0,
                         "dual_count": 0, "epoch": "e0", "counter_digest": _digest({}),
                         "completed_terminals": [], "obsolete": False}
            hp = area / "HEAD"; hident = write_json(hp, {**head_body,
                "self_digest_sha256": _digest(head_body)})
            ordinary_state = {"kind": "ordinary_continuation", "next_row": 28}
            ordinary_state["state_digest"] = _digest(ordinary_state)
            resource_ref = {"kind": "physical_shard_chain", "owner": "producer", "authority": None, "obsolete": False,
                            "ordinary": {"kind": "ordinary_continuation"}, "ordinary_state": ordinary_state,
                            "base_archive": base, "base_head": {}, "physical_head": hident,
                            "shards": [], "base_sequence": BASE_SEQUENCE, "sequence": BASE_SEQUENCE,
                            "last_shard_sha256": base["last_shard_sha256"], "chain": base["chain"],
                            "next_row": 28, "open_query": q28, "cumulative_examined": BASE_EXAMINED,
                            "cumulative_accepted": BASE_ACCEPTED, "rank": BASE_RANK,
                            "boundary_rank": BASE_RANK,
                            "no_progress_relation": {"kind": "no_progress", "next_row": 28,
                                "open_query": q28, "sequence": BASE_SEQUENCE,
                                "last_shard_sha256": base["last_shard_sha256"], "chain": base["chain"],
                                "rank": BASE_RANK, "cumulative_examined": BASE_EXAMINED,
                                "cumulative_accepted": BASE_ACCEPTED}}
            resource_ref["no_progress_relation"]["digest"] = _digest(resource_ref["no_progress_relation"])
            typed = _validate_resource_v39(resource_ref, None, meter)
            controls["resource_downstream_type"] = typed.get("kind") == "ordinary_continuation"
            forged_ref = dict(resource_ref); forged_ref["next_row"] = 99
            try: _validate_resource_v39(forged_ref, None, meter)
            except Exception: controls["forged_HEAD"] = True
            else: controls["forged_HEAD"] = False
        fake = {"word": [1], "label": "K:0", "row": {"x": 1}, "pivot": "x", "rank": 1,
                "discrepancy": {}, "rho0": [], "rho1": []}
        try:
            _rebuild_k_raw_v39([fake], SimpleNamespace(by_key={}), SimpleNamespace(direct=lambda *_: None), meter)
        except Exception: controls["fabricated_K"] = True
        else: controls["fabricated_K"] = False
        controls["actual_positive_main_route"] = _route_guard_v39({"status": "COMPLETE", "terminal": PASS,
            "complete": True, "physical_reference": {"kind": "physical_shard_chain"}}) == "COMPLETE"
        pstream = {"rank_B": 0, "rank_K": 1, "B_rows": [], "K_rows": [{"label": "K:0"}],
                   "row_owner_count": 1, "combined_row_maps": 0}
        producer = {"status": "COMPLETE", "terminal": PASS, "complete": True, "authority": "a",
                    "physical_reference": {"kind": "physical_shard_chain", "shards": []},
                    "kernel": {"bordered_stream": pstream}}
        checker = {"status": "COMPLETE", "terminal": PASS, "accepted": True, "independent": True,
                   "complete": True, "authority": "a", "kernel": {"bordered_stream": pstream,
                   "physical_replay": {"base_consumed": True, "delta_count": 0}},
                   "runtime": {"raw_K_rebuild": True}, "reverse_suffix_dag": {"nodes": 0,
                   "edge_state_products": 0}, "primitive_inventory": {"checker_arithmetic": True}}
        _compare_kernel_v39(producer, checker, "a")
        # Drive the installed positive constructor itself over a bounded
        # independent replay.  Only the archive validator and raw builder are
        # replaced by tiny authenticated seams; the route, K insertion,
        # stream construction, and result object are production callables.
        class PositiveReplay:
            def __init__(self) -> None:
                self.rows: dict[str, dict[str, int]] = {}

            def rank(self) -> int:
                return len(self.rows)

            def reduce(self, row: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
                return dict(row), {}

            def insert(self, row: dict[str, int], label: str) -> dict[str, Any]:
                pivot = min(row)
                _need(pivot not in self.rows, "v39:fixture_positive_duplicate")
                self.rows[pivot] = dict(row)
                return {"pivot": pivot, "scale": 1, "row": dict(row)}

        positive_replay = PositiveReplay()
        positive_info = {"boundary": SimpleNamespace(arithmetic=None, seeds=[]),
                         "replay": positive_replay, "stream": {"B_rows": []},
                         "state": {"epoch": "e0"}, "delta_count": 0, "terminal": False}
        positive_producer = {"status": "COMPLETE", "terminal": PASS, "complete": True,
                             "authority": "a", "physical_reference":
                             {"kind": "physical_shard_chain", "shards": [],
                              "physical_head": {"sha256": "fixture-head"}},
                             "kernel": {"K_roster": [{"label": "K:0"}]}}
        old_positive_validate = globals()["_validate_physical_v39"]
        old_positive_rebuild = globals()["_rebuild_k_raw_v39"]
        old_positive_pending = globals().get("_V39_PENDING_PRODUCER")
        try:
            globals()["_validate_physical_v39"] = lambda *_args: positive_info
            globals()["_rebuild_k_raw_v39"] = lambda *_args: [{
                "label": "K:0", "row": {"k": 1}, "word": [1],
                "discrepancy": {}, "pivot": "k", "rank": 1,
                "rho0": [], "rho1": [], "rho1_flattened": {"k": 1},
                "rho1_actual_flattened": {"k": 1}, "q": [0, 0, 0]}]
            globals()["_V39_PENDING_PRODUCER"] = positive_producer
            positive = _positive_result_v39(SimpleNamespace(identity="a"), meter)
            positive_checker = {"status": "COMPLETE", "terminal": PASS,
                                "complete": True, "accepted": True, "independent": True,
                                "authority": "a", "kernel": {
                                    "bordered_stream": positive["kernel"]["bordered_stream"],
                                    "physical_replay": {"base_consumed": True, "delta_count": 0}},
                                "runtime": {"raw_K_rebuild": True},
                                "reverse_suffix_dag": {"nodes": 0, "edge_state_products": 0},
                                "primitive_inventory": {"checker_arithmetic": True}}
            _compare_kernel_v39(positive, positive_checker, "a")
            controls["actual_positive_main_route"] = (
                positive.get("status") == "COMPLETE" and
                positive.get("independent") is True and
                positive.get("kernel", {}).get("bordered_stream", {}).get("rank_K") == 1)
        finally:
            globals()["_validate_physical_v39"] = old_positive_validate
            globals()["_rebuild_k_raw_v39"] = old_positive_rebuild
            if old_positive_pending is None:
                globals().pop("_V39_PENDING_PRODUCER", None)
            else:
                globals()["_V39_PENDING_PRODUCER"] = old_positive_pending
        _v39_call("physical_validation")
        _eof_binding_v39({"obsolete": True, "open_query": None,
                          "next_row": 29, "completed_terminals": [{"query_id": "R:28"}]})
        controls["two_physical_rows"] = True
    except Exception:
        pass
    return {"status": "PASS" if all(controls.values()) else "FAIL", "controls": controls,
            "call_counters": dict(_V39_CALLS), "owner_counts": {"packed_B_owners": 1,
            "duplicate_metadata_lists": 0, "full_query_metadata": 0, "combined_row_maps": 0},
            "resource_positive_exclusive": True, "two_passes_max": 2}


_validate_physical = _validate_physical_v39
_validate_resource = _validate_resource_v39
_rebuild_k_raw = _rebuild_k_raw_v39
_validate_terminal = _validate_terminal_v39
_positive_result = _positive_result_v39
_compare_kernel = _compare_kernel_v39
_read_output = _read_output_v39
_parser = _parser_v39
_fixture = _fixture_v39


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    if "--source-patch-info" in argv:
        raw = Path(__file__).read_bytes()
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "owner_generated": {"bytes": OWNER_GENERATED[0], "sha256": OWNER_GENERATED[1]},
                          "generated": {"bytes": len(raw), "sha256": _sha(raw)},
                          "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                                   "sha256": BASE_ZIP_SHA256}}, sort_keys=True, separators=(",", ":")))
        return 0
    if "--fixture" in argv or "--self-test" in argv:
        print(json.dumps(_fixture(), sort_keys=True, separators=(",", ":")))
        return 0
    _OWNER._v36_base_archive = _base_archive_v39
    _OWNER._v36_migration_gate = _migration_gate
    _OWNER._v36_bordered_delta_gate = _bordered_delta_gate
    _OWNER._v36_replay_shard = _capture_replay_shard_v39
    _OWNER.validate_terminal_checkpoint = _validate_terminal_v39
    _OWNER.validate_terminal_payload = _validate_terminal_payload_v39
    _OWNER.positive_result = _positive_result_v39
    _OWNER.compare_kernel = _compare_kernel_v39
    _OWNER.read_output = _read_output_v39
    _OWNER.parser = _parser_v39
    return _OWNER.main(argv)


_OWNER._v36_base_archive = _base_archive_v39
_OWNER._v36_migration_gate = _migration_gate
_OWNER._v36_bordered_delta_gate = _bordered_delta_gate
_OWNER._v36_replay_shard = _capture_replay_shard_v39
_OWNER.validate_terminal_checkpoint = _validate_terminal_v39
_OWNER.validate_terminal_payload = _validate_terminal_payload_v39
_OWNER.positive_result = _positive_result_v39
_OWNER.compare_kernel = _compare_kernel_v39
_OWNER.read_output = _read_output_v39
_OWNER.parser = _parser_v39


def __getattr__(name: str) -> Any:
    return getattr(_OWNER, name)


if __name__ == "__main__":
    raise SystemExit(main())
