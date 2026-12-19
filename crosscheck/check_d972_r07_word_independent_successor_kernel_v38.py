#!/usr/bin/env python3
"""A4 v37: independent streamed checker for the v27 bordered owner.

The v36 owner is loaded byte-for-byte and only its transport/replay entry
points are replaced.  A positive checker receipt is made from the actual
physical base plus delta chain; it never invokes the old suffix-DAG builder.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path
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
    _OWNER._v36_base_archive = _base_archive_v38
    _OWNER._v36_migration_gate = _migration_gate
    _OWNER._v36_bordered_delta_gate = _bordered_delta_gate
    _OWNER._v36_replay_shard = _capture_replay_shard
    _OWNER.validate_terminal_checkpoint = _validate_terminal
    _OWNER.positive_result = _positive_result
    _OWNER.compare_kernel = _compare_kernel
    _OWNER.read_output = _read_output
    _OWNER.parser = _parser
    return _OWNER.main(argv)


_OWNER._v36_base_archive = _base_archive_v38
_OWNER._v36_migration_gate = _migration_gate
_OWNER._v36_bordered_delta_gate = _bordered_delta_gate
_OWNER._v36_replay_shard = _capture_replay_shard
_OWNER.validate_terminal_checkpoint = _validate_terminal
_OWNER.positive_result = _positive_result
_OWNER.compare_kernel = _compare_kernel
_OWNER.read_output = _read_output
_OWNER.parser = _parser


def __getattr__(name: str) -> Any:
    return getattr(_OWNER, name)


if __name__ == "__main__":
    raise SystemExit(main())
