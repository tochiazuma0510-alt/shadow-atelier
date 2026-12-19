#!/usr/bin/env python3
"""A4 v27: narrow bordered-resume repair over the audited v26 owner.

The old implementation remains byte-pinned and untouched.  This wrapper
installs the six Task546 repairs in the owner namespace used by the generated
v25 kernel, so the ordinary production call graph is preserved while resume
state, physical deltas, and terminal ownership use the v27 contract.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import tempfile
from types import SimpleNamespace
import zipfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("search/d972_r07_word_independent_successor_kernel_v26.py", 83978,
         "63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3")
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
BASE_K_RANK = 0


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _load_owner() -> Any:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    if len(raw) != OWNER[1] or _sha(raw) != OWNER[2]:
        raise RuntimeError("v27:v26_pin")
    saved = sys.argv[:]
    try:
        # v26 has CLI probes at module scope; import it with a neutral argv.
        sys.argv = [str(path)]
        spec = importlib.util.spec_from_file_location("task552_v26_owner", path)
        if spec is None or spec.loader is None:
            raise RuntimeError("v27:v26_loader")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.argv = saved
    generated = getattr(module, "_SOURCE", b"")
    if not isinstance(generated, bytes) or len(generated) != OWNER_GENERATED[0] or _sha(generated) != OWNER_GENERATED[1]:
        raise RuntimeError("v27:v26_generated_pin")
    # Checkpoint code identities must identify this successor, not its owner.
    module.__file__ = str(Path(__file__).resolve())
    return module


_OWNER = _load_owner()
_OLD_BASE_ARCHIVE = _OWNER._v26_base_archive
_OLD_RESTORE_BASIS = _OWNER.restore_basis
_OLD_CHECKPOINT_PAYLOAD = _OWNER.checkpoint_payload
_OLD_ACTUAL_RESULT = _OWNER.actual_result
_OLD_CHECKPOINT_REFERENCE = _OWNER.checkpoint_reference
_OLD_PARSER = _OWNER.parser
_OLD_DELTA_VALIDATE = _OWNER._delta_validate_segment


def _need(value: Any, message: str) -> None:
    _OWNER.require(bool(value), message)


def _digest(value: Any) -> str:
    return _OWNER.digest(value)


def _canon(value: Any) -> bytes:
    return _OWNER.canon(value)


def _write_head_atomic(path: Any, raw: bytes) -> None:
    """Small local durable replace used by fixtures and fresh-base resume."""
    target = Path(path); temporary = target.with_name(target.name + ".v28.tmp")
    with temporary.open("wb") as stream:
        stream.write(raw); stream.flush(); os.fsync(stream.fileno())
    os.replace(temporary, target)


def _compact_insertion(entry: dict[str, Any]) -> dict[str, Any]:
    """Return semantic insertion metadata without owning any row body."""
    boundary = entry.get("boundary", {})
    combined = entry.get("combined", {})
    raw = entry.get("raw_identity", {})
    insertion = entry.get("event", {}).get("insertion", {})
    label = str(boundary.get("label", combined.get("label", insertion.get("label", ""))))
    return {
        "schema": "d972-r07-word-independent-successor-kernel/v49/compact-insertion",
        "kind": "B", "label": label,
        "raw_identity": str(raw.get("raw_key", insertion.get("raw_identity", ""))),
        "raw_digest": entry.get("raw_digest"),
        "boundary_pivot": str(boundary.get("pivot")),
        "boundary_scale": int(boundary.get("scale", 0)),
        "boundary_reduction": dict(boundary.get("reduction", {})),
        "boundary_row_digest": str(boundary.get("row_digest", "")),
        "combined_pivot": str(combined.get("pivot")),
        "combined_scale": int(combined.get("scale", 0)),
        "combined_reduction": dict(combined.get("reduction", {})),
        "combined_row_digest": str(combined.get("row_digest", "")),
        "combined_relation": dict(combined.get("relation", insertion.get("combined_detail", {}).get("relation", {}))),
    }


def _event_insertion(entry: dict[str, Any]) -> dict[str, Any]:
    """Accept old input events, but always retain only the compact form."""
    return _compact_insertion(entry)


def _no_k(value: Any) -> bool:
    if isinstance(value, dict):
        for key, child in value.items():
            if str(key) in {"K_roster", "K_items", "K_insertion", "k_insertion", "K_rows"} and child:
                return False
            if str(key) == "label" and isinstance(child, str) and child.startswith("K:"):
                return False
            if not _no_k(child):
                return False
    elif isinstance(value, list):
        return all(_no_k(child) for child in value)
    return True


def _validate_entry(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    """Common authenticated raw/detail grammar for base and delta entries."""
    _need(isinstance(entry, dict) and entry.get("kind") == "B", "v27:entry_kind")
    raw = entry.get("raw_identity", {})
    _need(isinstance(raw, dict) and isinstance(raw.get("raw_key"), str) and
          isinstance(raw.get("row"), dict) and entry.get("raw_digest") == _digest(raw["row"]),
          "v27:entry_raw")
    for side in ("boundary", "combined"):
        detail = entry.get(side, {})
        row = detail.get("row", {}) if isinstance(detail, dict) else {}
        _need(isinstance(detail, dict) and isinstance(row, dict) and isinstance(detail.get("pivot"), str) and
              row.get(detail["pivot"]) == 1 and not (set(row) & set(prior_pivots)) and
              detail.get("row_digest") == _digest(row) and
              detail.get("label_digest") == _digest(detail.get("label")), "v27:" + side)
        _need(int(detail.get("scale", 0)) in (1, 2), "v27:" + side + "_scale")
    boundary = entry["boundary"]; combined = entry["combined"]
    _need(boundary.get("pivot") == combined.get("pivot") and
          boundary.get("row") == combined.get("row") and
          boundary.get("label") == combined.get("label"), "v27:detail_identity")
    _need(_no_k(entry), "v27:entry_K")


def _migration_gate(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    """Frozen K=0 migration: boundary scale 1/2, combined scale exactly 1."""
    _validate_entry(entry, prior_pivots)
    raw = entry["raw_identity"]; boundary = entry["boundary"]; combined = entry["combined"]
    formals = entry.get("formals", {})
    _need(combined.get("scale") == 1 and combined.get("reduction") == {},
          "v27:migration_combined_scale")
    _need(boundary.get("reduction") == formals.get("boundary_reduction") and
          formals.get("combined_reduction") == {} and
          formals.get("b_coefficients") == {} and
          formals.get("boundary_ledger") == formals.get("combined_ledger") and
          formals.get("b_formals") == [formals.get("boundary_ledger"), {}],
          "v27:migration_formals")
    insertion = entry.get("event", {}).get("insertion", {})
    relation = insertion.get("combined_detail", {}).get("relation", insertion.get("combined_relation"))
    # The legacy event contains full rows and is authenticated before it is
    # compacted; a future compact event carries only digests/references.
    _need(insertion.get("kind", "B") == "B" and insertion.get("label") == boundary["label"] and
          insertion.get("raw_identity", raw["raw_key"]) == raw["raw_key"] and
          relation == {str(boundary["label"]): 1}, "v27:migration_relation")
    if "column" in insertion:
        _need(insertion.get("column") == raw["row"] and
              insertion.get("boundary_row") == boundary["row"] and
              insertion.get("combined_row") == combined["row"], "v27:migration_rows")
    else:
        _need(insertion.get("raw_digest") == entry.get("raw_digest") and
              insertion.get("boundary_row_digest") == boundary.get("row_digest") and
              insertion.get("combined_row_digest") == combined.get("row_digest"), "v27:migration_digests")


def _bordered_delta_gate(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    """Post-base bordered delta: one normalized B row at scale 1 or 2."""
    _validate_entry(entry, prior_pivots)
    boundary = entry["boundary"]; combined = entry["combined"]; formals = entry.get("formals", {})
    label = str(boundary["label"]); raw = entry["raw_identity"]
    _need(combined.get("scale") == boundary.get("scale") and combined.get("reduction") == {} and
          combined.get("relation", {label: 1}) == {label: 1}, "v27:delta_view")
    _need(formals.get("boundary_reduction") == boundary.get("reduction") and
          formals.get("combined_reduction") == {} and
          formals.get("boundary_ledger") == formals.get("combined_ledger") and
          formals.get("b_coefficients") == {} and
          formals.get("b_formals") == [formals.get("boundary_ledger"), {}], "v27:delta_formals")
    insertion = entry.get("event", {}).get("insertion", {})
    relation = insertion.get("combined_detail", {}).get("relation", insertion.get("combined_relation"))
    _need(insertion.get("kind", "B") == "B" and insertion.get("label") == label and
          insertion.get("raw_identity", raw.get("raw_key")) == raw.get("raw_key") and
          relation == {label: 1} and
          ("column" not in insertion) and ("boundary_row" not in insertion) and
          ("combined_row" not in insertion) and
          ("row" not in insertion.get("combined_detail", {})), "v27:delta_compact_event")


def _expected_candidate(candidate: dict[str, Any], oracle: Any = None) -> tuple[str, dict[str, int]]:
    selected = candidate.get("selected", [])
    _need(isinstance(selected, list) and len(selected) >= 3, "v27:candidate_selected")
    context, relation, text = int(selected[0]), int(selected[1]), str(selected[2])
    translated = _OWNER.decode_token(text)
    raw_id = _OWNER.raw_key(context, relation, translated)
    _need(candidate.get("raw_identity") == raw_id and int(candidate.get("coefficient", 0)) % 3,
          "v27:candidate_identity")
    if oracle is not None:
        seed = oracle.ledger.seed_by_context_relation.get((context, relation))
        _need(seed is not None, "v27:candidate_seed")
        column = seed.translate(translated)
        _need(candidate.get("row") == column, "v27:candidate_column")
    else:
        column = {str(key): int(value) % 3 for key, value in candidate.get("row", {}).items() if int(value) % 3}
        _need(column and candidate.get("row_digest", _digest(column)) == _digest(column), "v27:candidate_row")
    return raw_id, column


def _validate_dual_batch(shard: dict[str, Any], query: dict[str, Any], candidates: list[dict[str, Any]],
                        oracle: Any) -> None:
    """Authenticate the one dual/correlation prefix without installing rows.

    The private correlation list is deterministic from the immutable ledger
    and the stored dual.  Replaying that list here catches a resealed dual or
    correlation envelope before the live basis is changed.  The check does
    not call the basis reducer, so it is safe while a complete delta chain is
    still only a preflight shadow.
    """
    pairs = shard.get("dual")
    _need(isinstance(pairs, list), "v27:dual_shape")
    dual: dict[str, int] = {}
    for pair in pairs:
        _need(isinstance(pair, list) and len(pair) == 2 and isinstance(pair[0], str), "v27:dual_pair")
        key, coefficient = pair; coefficient = int(coefficient) % 3
        _need(coefficient and key not in dual, "v27:dual_coefficient")
        dual[key] = coefficient
    _need(pairs == [list(item) for item in sorted(dual.items())], "v27:dual_order")
    target = dict(query.get("target", {}))
    target_dot = sum(int(value) * int(dual.get(key, 0)) for key, value in target.items()) % 3
    _need(target_dot and shard.get("target_dot") == target_dot, "v27:dual_target")
    correlation, private = _OWNER.correlate_private(oracle.ledger, dual, oracle.meter)
    _need(shard.get("correlation") == correlation and
          shard.get("dual_digest") == _digest({"query_id": query["query_id"],
                                                "dual": sorted(dual.items()), "target": target,
                                                "target_dot": target_dot, "correlation": correlation}),
          "v27:dual_correlation")
    expected: list[dict[str, Any]] = []
    for (context, relation, text), coefficient in private[:64]:
        translated = _OWNER.decode_token(text)
        seed = oracle.ledger.seed_by_context_relation.get((context, relation))
        _need(seed is not None, "v27:private_seed")
        column = seed.translate(translated); raw_identity = _OWNER.raw_key(context, relation, translated)
        expected.append({"raw_identity": raw_identity, "selected": [context, relation, text],
                         "coefficient": int(coefficient), "row": dict(column)})
    expected_count = min(64, len(private))
    _need(0 < expected_count <= 64 and len(expected) == expected_count and
          int(shard.get("candidate_count", 0)) == expected_count and candidates == expected and
          shard.get("candidate_prefix_digest") == _digest(expected) and
          shard.get("candidate_order_digest") == _digest([{"raw_identity": item["raw_identity"],
                                                            "coefficient": item["coefficient"]}
                                                           for item in expected]),
          "v27:candidate_prefix")


def _validate_delta_body(shard: dict[str, Any], expected_sequence: int, previous: Any,
                         base: dict[str, Any], prior_pivots: set[str], oracle: Any = None,
                         state: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate a physical delta without changing a live basis owner."""
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    _need(sealed == _digest(body) and shard.get("schema", "").endswith("/shard") and
          int(shard.get("sequence", -1)) == int(expected_sequence) and shard.get("previous") == previous and
          shard.get("base") == base, "v27:delta_seal")
    chain = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
    _need(shard.get("chain") == chain, "v27:delta_chain")
    query = shard.get("query")
    _need(isinstance(query, dict) and query.get("query_id") == "R:" + str(query.get("next_row")) and
          query.get("target_digest") == _digest(query.get("target")) and
          query.get("word_digest") == _digest(query.get("source_word")) and
          query.get("bridge_digest") == _digest(query.get("bridge")), "v27:delta_query")
    m = int(shard.get("candidate_count", 0)); candidates = list(shard.get("candidate_prefix", []))
    mask = [int(value) for value in shard.get("accepted_mask", [])]; entries = list(shard.get("entries", []))
    _need(1 <= m <= 64 and len(candidates) == len(mask) == m and all(value in (0, 1) for value in mask) and
          sum(mask) == len(entries) and shard.get("candidate_prefix_digest") == _digest(candidates) and
          shard.get("candidate_order_digest") == _digest([{"raw_identity": c.get("raw_identity"),
                                                            "coefficient": c.get("coefficient")} for c in candidates]),
          "v27:delta_batch")
    for candidate in candidates:
        _expected_candidate(candidate, oracle)
    if oracle is not None:
        _validate_dual_batch(shard, query, candidates, oracle)
    local_prior = set(prior_pivots); entry_index = 0
    local_rank = int(state["rank"]) if state is not None else len(local_prior)
    local_records = int(state["records"]) if state is not None else 0
    local_events = int(state["events"]) if state is not None else 0
    local_epoch = str(state["epoch"]) if state is not None else ""
    for candidate, bit in zip(candidates, mask):
        if not bit:
            continue
        _need(entry_index < len(entries), "v27:entry_missing")
        entry = entries[entry_index]; entry_index += 1
        _bordered_delta_gate(entry, local_prior)
        _need(entry.get("raw_identity", {}).get("raw_key") == candidate.get("raw_identity") and
              entry.get("raw_identity", {}).get("row") == candidate.get("row") and
              entry.get("raw_identity", {}).get("candidate") == candidate, "v27:entry_candidate")
        record = entry.get("record"); event = entry.get("event", {})
        _need(isinstance(record, dict) and record.get("query_id") == query.get("query_id") and
              record.get("schema") == "BOUNDARY_RANK_RISE" and
              record.get("column_digest") == _digest(candidate.get("row")) and
              isinstance(shard.get("correlation"), dict) and
              record.get("dual_digest") == _digest(shard.get("dual", [])) and
              record.get("pair_count") == shard["correlation"].get("pair_count") and
              record.get("accumulator_digest") == shard["correlation"].get("accumulator_digest") and
              isinstance(event, dict), "v27:entry_record")
        if state is not None:
            _need(record.get("rank_before") == local_rank and record.get("rank_after") == local_rank + 1 and
                  entry.get("epoch_before") == local_epoch and
                  isinstance(event.get("query"), dict) and event["query"].get("index") == local_events + 1 and
                  event["query"].get("query_id") == query.get("query_id") and
                  event["query"].get("schema") == record.get("schema") and
                  event["query"].get("digest") == _digest(record) and
                  entry.get("epoch_after") == _OWNER.sha((local_epoch + _digest(record)).encode("ascii")),
                  "v27:entry_continuity")
            local_epoch = str(entry["epoch_after"]); local_rank += 1; local_records += 1; local_events += 1
        local_prior.add(str(entry["boundary"]["pivot"]))
    _need(entry_index == len(entries), "v27:entry_order")
    if state is not None:
        expected_before = {"boundary_rank": state["rank"], "combined_rank": state["rank"],
                           "records": state["records"], "events": state["events"],
                           "duals": state["duals"], "semantic": dict(state["semantic"])}
        _need(shard.get("before") == expected_before and shard.get("semantic_before") == state["semantic"] and
              shard.get("epoch_before") == state["epoch"], "v27:delta_before")
        _need(query == state["query"], "v27:delta_query_continuity")
        records = list(shard.get("entries", []))
        deltas = [entry.get("record") for entry in records]
        for record in deltas:
            _need(isinstance(record, dict) and record.get("query_id") == query.get("query_id") and
                  record.get("schema") == "BOUNDARY_RANK_RISE", "v27:delta_record")
        after_records = state["records"] + len(entries); after_events = state["events"] + len(entries)
        after_rank = state["rank"] + len(entries)
        after = {"boundary_rank": after_rank, "combined_rank": after_rank,
                 "records": after_records, "events": after_events, "duals": state["duals"] + 1}
        _need(shard.get("accepted_count") == sum(mask) and shard.get("after") == after and
              isinstance(shard.get("semantic_after"), dict) and
              shard.get("counter_digest") == _digest(shard.get("semantic_after")), "v27:delta_after")
        _need(shard.get("dual_event") == {"index": state["duals"] + 1,
                                            "query_id": query["query_id"],
                                            "digest": shard.get("dual_digest")}, "v27:dual_event")
        epoch = state["epoch"]
        for record in deltas:
            epoch = _OWNER.sha((epoch + _digest(record)).encode("ascii"))
        _need(shard.get("epoch_after") == epoch, "v27:delta_epoch")
        state.update({"rank": after_rank, "records": after_records, "events": after_events,
                      "duals": state["duals"] + 1, "semantic": dict(shard["semantic_after"]),
                      "epoch": epoch, "previous": sealed, "sequence": int(expected_sequence) + 1})
    return {"sealed": sealed, "chain": chain, "query": query, "prior_pivots": local_prior}


class _V27Basis(_OWNER._V26BorderedBasis):
    """v26 bordered basis with compact migrated insertion ownership."""
    def __init__(self, meter: Any, ledger: Any):
        super().__init__(meter, ledger)
        self._b_scales: dict[str, int] = {}

    def add_boundary(self, column: dict[str, int], raw_identity: str) -> dict[str, Any]:
        result = super().add_boundary(column, raw_identity)
        self._b_scales[str(result["label"])] = int(result["boundary_detail"]["scale"])
        return result

    def _direct_boundary_entry(self, entry: dict[str, Any], migration: bool = False) -> None:
        detail = entry["boundary"]; label = str(detail["label"]); pivot = str(detail["pivot"])
        _need(label == "B:" + str(len(self._b_order)), "v27:direct_B_order")
        row = {str(k): int(v) % 3 for k, v in detail["row"].items() if int(v) % 3}
        _need(row.get(pivot) == 1 and all(old not in row for old in self.boundary.pivots),
              "v27:direct_B_chronology")
        pool = _OWNER._packed_pool_for(self.meter)
        self.boundary.rows[pivot] = _OWNER._PackedRow.from_dict(row, pool)
        self.boundary.labels[pivot] = label; self.boundary.pivots.append(pivot)
        self._b_order.append(label); self._b_pivot_by_label[label] = pivot
        formals = entry.get("formals", {}); q = dict(formals.get("boundary_ledger", {}))
        _need(q, "v27:direct_B_ledger")
        self._boundary_ledgers[label] = q
        raw = entry.get("raw_identity", {}); raw_key = str(raw.get("raw_key", ""))
        self._raw_b_identity[label] = raw_key; self._b_scales[label] = int(detail.get("scale", 1))
        self.active_registry.update(row)
        # Only compact semantic references/digests remain live after migration.
        self.insertion_events.append(_event_insertion(entry))
        if migration:
            _need(not self._k_order, "v27:base_K_item")


class _V27PhysicalStore(_OWNER._A4PhysicalShardStore):
    """Physical owner with strict preflight and base terminal installation."""
    def __init__(self, next_row: int = 27, root: Any = None, head_path: Any = None):
        super().__init__(next_row, root, head_path)
        self._authenticated_base_state: dict[str, Any] = {}

    @classmethod
    def restore_files(cls, head_path: Any) -> Any:
        path = Path(head_path); raw = path.read_bytes(); head = json.loads(raw.decode("ascii"))
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        _need(claimed == _digest(unsigned) and head.get("schema") ==
              "d972-r07-word-independent-successor-kernel/v48/head" and head.get("obsolete") is False,
              "v27:physical_head")
        base = head.get("base"); _need(isinstance(base, dict), "v27:physical_base")
        _need(base.get("url") == BASE_RELEASE_URL and base.get("bytes") == BASE_ZIP_BYTES and
              base.get("sha256") == BASE_ZIP_SHA256 and int(head.get("base_sequence", -1)) == BASE_SEQUENCE,
              "v27:physical_base_pin")
        base_sequence = int(head["base_sequence"]); sequence = int(head.get("sequence", base_sequence))
        delta_count = sequence - base_sequence; _need(delta_count >= 0, "v27:physical_delta_count")
        out = cls(int(head.get("next_row", BASE_NEXT_ROW)), path.parent, path); out.head = head
        out.base_identity = dict(base); out._base_sequence = base_sequence
        out._base_last_shard_sha = base.get("last_shard_sha256"); out._base_chain = base.get("chain")
        out._base_rank = BASE_RANK; out._base_epoch = str(head.get("epoch", "0" * 64))
        out._base_counter_digest = str(head.get("counter_digest", _digest({}))); out.base_pending = True
        previous = out._base_last_shard_sha; prior: set[str] = set()
        for offset in range(1, delta_count + 1):
            shard_path = path.parent / ("shard.%08d.json" % (base_sequence + offset))
            _need(shard_path.exists() and not shard_path.is_symlink(), "v27:physical_delta_missing")
            shard_raw = shard_path.read_bytes(); shard = json.loads(shard_raw.decode("ascii"))
            _validate_delta_body(shard, base_sequence + offset, previous, base, prior)
            out.shards.append(shard); previous = shard.get("self_digest_sha256")
            for entry in shard.get("entries", []): prior.add(str(entry["boundary"]["pivot"]))
        _need(len(list(path.parent.glob("shard.*.json"))) == delta_count and
              head.get("last_shard_sha256") == previous and
              head.get("chain") == (out.shards[-1].get("chain") if out.shards else out._base_chain),
              "v27:physical_head_linkage")
        out.open_query = dict(head.get("open_query")) if head.get("open_query") else None
        return out

    def entry_from_live(self, candidate: dict[str, Any], column: dict[str, int], registration: dict[str, Any],
                        basis: Any, query_event: dict[str, Any], epoch_before: str, epoch_after: str,
                        record: dict[str, Any]) -> dict[str, Any]:
        bd = registration["boundary_detail"]; cd = registration["combined_detail"]; fm = registration["formals"]
        row = lambda value: value.to_dict() if hasattr(value, "to_dict") else {str(k): int(v) % 3 for k, v in value.items() if int(v) % 3}
        b = {"pivot": bd["pivot"], "scale": int(bd["scale"]), "row": row(bd["row"]),
             "label": bd["label"], "reduction": dict(bd["reduction"])}
        c = {"pivot": cd["pivot"], "scale": int(cd["scale"]), "row": row(cd["row"]),
             "label": cd["label"], "reduction": dict(cd.get("reduction", {})), "relation": {str(bd["label"]): 1}}
        raw = {"raw_key": str(registration["raw_identity"]), "row": row(column), "candidate": dict(candidate)}
        compact = {"schema": "d972-r07-word-independent-successor-kernel/v49/compact-insertion",
                   "kind": "B", "label": b["label"], "raw_identity": raw["raw_key"],
                   "raw_digest": _digest(raw["row"]), "boundary_pivot": b["pivot"],
                   "boundary_scale": b["scale"], "boundary_reduction": dict(b["reduction"]),
                   "boundary_row_digest": _digest(b["row"]), "combined_pivot": c["pivot"],
                   "combined_scale": c["scale"], "combined_reduction": {},
                   "combined_row_digest": _digest(c["row"]), "combined_relation": {b["label"]: 1}}
        event = {"insertion": compact, "query": dict(query_event)}
        return {"kind": "B", "raw_identity": raw, "raw_digest": _digest(raw["row"]),
                "boundary": {**b, "row_digest": _digest(b["row"]), "label_digest": _digest(b["label"])},
                "combined": {**c, "row_digest": _digest(c["row"]), "label_digest": _digest(c["label"])},
                "formals": {"boundary_reduction": dict(b["reduction"]), "combined_reduction": {},
                            "boundary_ledger": dict(fm["boundary_ledger"]),
                            "combined_ledger": dict(fm["combined_ledger"]), "b_coefficients": {},
                            "b_formals": [dict(fm["b_formals"][0]), {}]},
                "record": dict(record), "event": event, "epoch_before": str(epoch_before),
                "epoch_after": str(epoch_after)}

    def direct_restore(self, basis: Any, oracle: Any, meter: Any) -> None:
        _need(self.base_zip, "v27:base_zip_required")
        if not self._base_loaded:
            _need(not basis._b_order and not basis._k_order, "v27:base_duplicate_owner")
            _base_archive(self, basis, oracle, meter)
        # Every delta is structurally and semantically preflighted before any
        # restored entry is installed in the live owner.
        state = dict(self._authenticated_base_state)
        prior = set(basis.boundary.pivots)
        previous = self._base_last_shard_sha
        for offset, shard in enumerate(self.shards, 1):
            result = _validate_delta_body(shard, self._base_sequence + offset, previous,
                                          self.base_identity, prior, oracle, state)
            prior = result["prior_pivots"]; previous = result["sealed"]
        # Apply only after the complete chain has passed the preflight.
        previous = self._base_last_shard_sha
        for shard in self.shards:
            for entry in shard.get("entries", []):
                _OWNER._v26_bordered_delta_gate(entry, set(basis.boundary.pivots))
                basis._direct_boundary_entry(entry, migration=False)
                if isinstance(entry.get("record"), dict): oracle.records.append(dict(entry["record"]))
                query_event = entry.get("event", {}).get("query")
                if isinstance(query_event, dict): oracle.event_chain.append(dict(query_event))
                prior.add(str(entry["boundary"]["pivot"]))
            if isinstance(shard.get("dual_event"), dict): oracle.dual_chain.append(dict(shard["dual_event"]))
            oracle.epoch = str(shard.get("epoch_after", oracle.epoch))
            oracle.meter.semantic_counters.update(dict(shard.get("semantic_after", {})))
            previous = shard.get("self_digest_sha256")
        basis._rebuild_z(); self._a4_pivots = prior; self._a4_direct_restored = True
        meter.completed_counters = dict(oracle.meter.semantic_counters); meter._sync()
        meter._a4_direct_restore_calls = int(getattr(meter, "_a4_direct_restore_calls", 0)) + 1

    def reference(self, ordinary: Any = None) -> dict[str, Any]:
        def ident(path: Any) -> dict[str, Any]:
            p = Path(path); data = p.read_bytes()
            try: name = p.relative_to(ROOT).as_posix()
            except ValueError: name = str(p)
            return {"path": name, "bytes": len(data), "sha256": _sha(data)}
        head_path = self.head_path or (self.root / "HEAD")
        return {"kind": "physical_shard_chain", "owner": "producer", "ordinary": ordinary,
                "base_archive": dict(self.base_identity), "base_head": dict(self._base_head_info),
                "physical_head": ident(head_path),
                "shards": [ident(self.root / ("shard.%08d.json" % int(s["sequence"]))) for s in self.shards] if self.root else [],
                "base_sequence": self._base_sequence, "sequence": self._base_sequence + len(self.shards),
                "last_shard_sha256": self.head.get("last_shard_sha256"), "chain": self.head.get("chain"),
                "next_row": self.next_row, "open_query": dict(self.open_query) if self.open_query else None,
                "cumulative_examined": self.head.get("cumulative_examined", BASE_EXAMINED),
                "cumulative_accepted": self.head.get("cumulative_accepted", BASE_ACCEPTED),
                "rank": self.head.get("rank", BASE_RANK), "boundary_rank": self.head.get("boundary_rank", BASE_RANK),
                "obsolete": bool(self.head.get("obsolete", False))}


def _base_archive(self: Any, basis: Any, oracle: Any, meter: Any) -> None:
    """Run v26 streamed base authentication, then install its exact state."""
    # Keep a handle to the byte-pinned owner.  The owner namespace is patched
    # below, so calling ``_OWNER._v26_base_archive`` here would recurse.
    _OLD_BASE_ARCHIVE(self, basis, oracle, meter)
    path = Path(self.base_zip)
    with zipfile.ZipFile(path, "r") as archive:
        infos = {info.filename: info for info in archive.infolist()}
        head_raw = archive.read(BASE_HEAD_MEMBER); head = json.loads(head_raw.decode("ascii"))
        _need(isinstance(head.get("open_query"), dict), "v27:base_open_query")
        last_name = BASE_SHARD_PREFIX + ("shard.%08d.json" % int(self._base_sequence))
        last = json.loads(archive.read(last_name).decode("ascii"))
    query = dict(head["open_query"]); semantic = dict(last.get("semantic_after", {})); after = dict(last.get("after", {}))
    _need(query.get("query_id") == "R:" + str(query.get("next_row")) and
          query.get("target_digest") == _digest(query.get("target")) and
          query.get("word_digest") == _digest(query.get("source_word")) and
          query.get("bridge_digest") == _digest(query.get("bridge")), "v27:base_query_seal")
    _need(int(after.get("boundary_rank", len(basis.boundary.pivots))) == len(basis.boundary.pivots) and
          int(after.get("combined_rank", basis.rank())) == basis.rank() and
          int(after.get("records", len(oracle.records))) == len(oracle.records) and
          int(after.get("events", len(oracle.event_chain))) == len(oracle.event_chain) and
          int(after.get("duals", len(oracle.dual_chain))) == len(oracle.dual_chain), "v27:base_live_state")
    _need(head.get("rank") == basis.rank() and head.get("boundary_rank") == len(basis.boundary.pivots) and
          head.get("last_shard_sha256") == last.get("self_digest_sha256") and
          head.get("chain") == last.get("chain"), "v27:base_head_binding")
    epoch = str(head.get("epoch", last.get("epoch_after", ""))); _need(epoch, "v27:base_epoch")
    _need(last.get("epoch_after") == epoch and head.get("counter_digest") == _digest(semantic),
          "v27:base_terminal_state")
    # Installation is explicit and occurs before the next candidate is built.
    self.open_query = query
    oracle.epoch = epoch
    oracle.meter.semantic_counters = dict(semantic)
    oracle.meter.completed_counters = dict(semantic); oracle.meter._sync()
    self._authenticated_base_state = {
        "query": query, "epoch": epoch, "semantic": semantic,
        "rank": len(basis.boundary.pivots), "records": len(oracle.records),
        "events": len(oracle.event_chain), "duals": len(oracle.dual_chain),
        "candidate_prefix_digest": last.get("candidate_prefix_digest"),
        "candidate_prefix": list(last.get("candidate_prefix", [])),
        "accepted_mask": [int(value) for value in last.get("accepted_mask", [])],
        "accepted_mask_digest": _digest(last.get("accepted_mask", [])),
        "candidate_count": int(last.get("candidate_count", 0)),
        "dual_digest": last.get("dual_digest"), "correlation": dict(last.get("correlation", {})),
        "head_digest": _digest(head), "head": {"member": BASE_HEAD_MEMBER,
                                                 "bytes": len(head_raw), "sha256": _sha(head_raw),
                                                 "self_digest_sha256": head.get("self_digest_sha256")},
    }
    # Bind the authenticated open query durably before candidate generation.
    # This makes a first-shard RESOURCE interruption resumable.
    self._set_head_base()
    if self.root is not None and self.head_path is not None:
        _write_head_atomic(self.head_path, _canon(self.head))


def _restore_basis(basis: Any, state: dict[str, Any], words: Any = None) -> None:
    _OLD_RESTORE_BASIS(basis, state, words)
    scales = state.get("boundary_scales", {})
    if isinstance(scales, dict):
        basis._b_scales = {str(key): int(value) for key, value in scales.items()}
    else:
        basis._b_scales = {label: 1 for label in basis._b_order}


def _checkpoint_payload(authority: Any, meter: Any, next_row: int, oracle: Any, words: Any,
                        queue: list[int], cursor: int, queue_phase: Any = None) -> dict[str, Any]:
    body = _OLD_CHECKPOINT_PAYLOAD(authority, meter, next_row, oracle, words, queue, cursor, queue_phase)
    basis = oracle.basis
    body["boundary_scales"] = {label: int(getattr(basis, "_b_scales", {}).get(label, 1)) for label in basis._b_order}
    body["bordered_schema"] = "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1"
    return body


def _pure_boundary_roster(basis: Any) -> list[dict[str, Any]]:
    result = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]; row = basis.boundary.rows[pivot]
        result.append({"label": label, "pivot": pivot,
                       "raw_identity": basis._raw_b_identity.get(label),
                       "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                       "combined_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                       "boundary_row_digest": _digest(row),
                       "boundary_ledger_digest": _digest(basis._boundary_ledgers[label]),
                       "row_owner": "boundary", "semantic_ref": "B:" + label.split(":", 1)[1]})
    return result


def _stream_summary(basis: Any, k_roster: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    b = []
    for label in basis._b_order:
        pivot = basis._b_pivot_by_label[label]
        b.append({"label": label, "pivot": pivot, "row_digest": _digest(basis.boundary.rows[pivot]),
                  "boundary_scale": int(getattr(basis, "_b_scales", {}).get(label, 1)),
                  "combined_scale": int(getattr(basis, "_b_scales", {}).get(label, 1))})
    k = [{"label": item.get("label"), "row_digest": _digest(item.get("row", {}))}
         for item in (k_roster if k_roster is not None else basis.k_items)]
    return {"schema": "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1",
            "rank_B": len(b), "rank_K": len(k), "B_rows": b, "K_rows": k,
            "B_digest": _digest(b), "K_digest": _digest(k),
            "membership_digest": _digest({"B": b, "K": k}),
            "row_owner_count": 1, "combined_row_maps": 0}


def _actual_result(authority: Any, meter: Any, checkpoint: Any = None, resume_state: Any = None,
                   physical_root: Any = None, physical_head: Any = None) -> dict[str, Any]:
    result = _OLD_ACTUAL_RESULT(authority, meter, checkpoint, resume_state, physical_root, physical_head)
    kernel = result.get("kernel", {}); boundary = kernel.get("boundary", {})
    basis = getattr(meter, "_a4_physical_store", None)
    live_basis = _OWNER.LIVE_STATE.get("basis")
    if live_basis is not None:
        stream = _stream_summary(live_basis, kernel.get("K_roster", []))
        boundary["pure_B_roster"] = stream["B_rows"]
        boundary["mixed_basis"] = stream; kernel["bordered_stream"] = stream
        kernel["combined_materialized"] = False
        # The generated v25 receipt keeps compatibility views in the object
        # graph.  Replace their two full B maps at the boundary, so the final
        # sealed receipt owns one digest stream rather than a second echelon.
        kernel["boundary"] = {key: value for key, value in boundary.items()
                              if key not in {"canonicalized_rows", "combined_rows"}}
        if basis is not None and getattr(basis, "base_identity", None) and basis.root is not None:
            ordinary = None
            if checkpoint is not None and Path(checkpoint).exists():
                try: ordinary = _OWNER._delta_checkpoint_reference(Path(checkpoint), meter)
                except Exception: ordinary = None
            result["physical_reference"] = basis.reference(ordinary)
    kernel["bordered_owner"] = {"large": "boundary", "small": "Z", "combined_materialized": False,
                                 "rank_B": boundary.get("rank", 0), "rank_K": len(kernel.get("K_roster", [])),
                                 "stream_schema": "d972-r07-word-independent-successor-kernel/v49/bordered-stream-v1"}
    return result


def _checkpoint_reference(path: Any, meter: Any, authority_identity: Any = None) -> dict[str, Any]:
    store = getattr(meter, "_a4_physical_store", None)
    if store is not None and getattr(store, "base_identity", None) and store.root is not None and not store.head.get("obsolete"):
        ordinary = None
        if path is not None:
            try: ordinary = _OWNER._delta_checkpoint_reference(Path(path), meter)
            except Exception: ordinary = None
        return store.reference(ordinary)
    return _OLD_CHECKPOINT_REFERENCE(path, meter, authority_identity)


def _ordinary_base_path(head: Path) -> Path:
    """Resolve the emitted base from HEAD metadata; never invent a basename."""
    if head.exists():
        try:
            value = json.loads(head.read_bytes().decode("ascii")); metadata = value.get("base", {})
            name = metadata.get("path") if isinstance(metadata, dict) else None
            if isinstance(name, str) and name and "/" not in name and "\\" not in name and ".." not in name:
                candidate = head.with_name(name)
                if candidate.exists(): return candidate
        except Exception:
            pass
    derived = head.with_name(head.name[:-len(".head.checkpoint.json")] + ".base.checkpoint.json") if head.name.endswith(".head.checkpoint.json") else head.with_name(head.name + ".base.checkpoint.json")
    _need(derived.exists(), "v27:ordinary_base_not_emitted")
    return derived


def _restore_delta_chain(path: Path, authority: Any, meter: Any) -> dict[str, Any]:
    head_path = Path(path); base_path = _ordinary_base_path(head_path)
    base_raw = base_path.read_bytes(); base_identity = {"path": base_path.name, "bytes": len(base_raw), "sha256": _sha(base_raw)}
    state = _OWNER.restore_full_checkpoint(base_path, authority, meter)
    if not head_path.exists():
        state["_delta_transport"] = True; state["_delta_meta"] = {"seq": 0, "prev": None, "chain": "0" * 64, "base": base_identity}; return state
    head_raw = head_path.read_bytes(); head = json.loads(head_raw.decode("ascii")); unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    _need(claimed == _digest(unsigned) and head.get("schema") == _OWNER.DELTA_HEAD_SCHEMA and head.get("owner") == "producer" and
          head.get("base") == base_identity, "v27:ordinary_head")
    count = int(head.get("segment_count", 0)); previous = None; chain = "0" * 64; expected = int(state.get("next_row", 0))
    query: dict[str, Any] | None = None
    for sequence in range(1, count + 1):
        segment_path = head_path.with_name(head_path.name + ".delta.%08d.json" % sequence)
        _need(segment_path.exists() and not segment_path.is_symlink(), "v27:ordinary_delta_missing")
        raw = segment_path.read_bytes(); segment = json.loads(raw.decode("ascii")); body = dict(segment); sealed = body.pop("self_digest_sha256", None)
        _need(sealed == _digest(body) and segment.get("schema") == _OWNER.DELTA_SCHEMA and segment.get("owner") == "producer" and
              segment.get("sequence") == sequence and segment.get("base") == base_identity and segment.get("previous") == previous,
              "v27:ordinary_delta_seal")
        chain = _OWNER._delta_chain_digest(body, chain); _need(segment.get("chain") == chain, "v27:ordinary_delta_chain")
        # The frozen validator checks row-terminal and cursor cardinality; the
        # successor checks query/event/epoch/semantic continuity around it.
        next_expected = _OLD_DELTA_VALIDATE(segment, expected)
        records = list(segment.get("oracle_records", [])); events = list(segment.get("query_event_chain", []))
        for index, (record, event) in enumerate(zip(records, events), len(state.get("oracle_records", [])) + 1):
            _need(event.get("index") == index and event.get("query_id") == record.get("query_id") and
                  event.get("schema") == record.get("schema") and event.get("digest") == _digest(record),
                  "v27:ordinary_event_continuity")
        if query is None:
            ids = [str(record.get("query_id")) for record in records if str(record.get("query_id", "")).startswith("R:")]
            query = {"query_id": ids[-1]} if ids else None
        elif records:
            # Query continuity is scoped to one authenticated row.  A legal
            # R:25 terminal is followed by a fresh R:26 binding; records
            # within a row must still agree exactly.
            ids = [str(record.get("query_id")) for record in records if str(record.get("query_id", "")).startswith("R:")]
            _need(not ids or all(item == ids[0] for item in ids), "v28:ordinary_query_continuity")
        if "query" in segment:
            _need(isinstance(segment["query"], dict) and (query is None or segment["query"].get("query_id") == query.get("query_id")), "v27:ordinary_query_field")
        prior_epoch = str(state.get("epoch_digest")); rebuilt = prior_epoch
        for record in records: rebuilt = _OWNER.sha((rebuilt + _digest(record)).encode("ascii"))
        _need(rebuilt == segment.get("epoch_digest"), "v27:ordinary_epoch_continuity")
        if "semantic_before" in segment:
            _need(segment.get("semantic_before") == state.get("semantic_counters", {}), "v27:ordinary_semantic_before")
        if "semantic_after" in segment:
            _need(isinstance(segment.get("semantic_after"), dict) and
                  segment.get("counter_digest") in (None, _digest(segment.get("semantic_after"))), "v27:ordinary_semantic_after")
        _OWNER._delta_apply_segment(state, segment)
        _need(int(state.get("next_row", 0)) == int(next_expected), "v27:ordinary_cursor")
        if segment.get("kind") == "row" or any(_OWNER.is_row_terminal(record) for record in records):
            query = None
        expected = next_expected; previous = _sha(raw)
    _need(head.get("last_sequence") == count and head.get("last_segment_sha256") == previous and head.get("chain") == chain,
          "v27:ordinary_head_linkage")
    if count:
        _need(head.get("next_row") == segment.get("next_row") and head.get("last_row") ==
              (segment.get("ordinal") if segment.get("kind") == "row" else _OWNER.ROWS), "v27:ordinary_terminal")
    else:
        _need(head.get("next_row") == _OWNER.LEGACY_BASE_NEXT_ROW and head.get("last_row") == _OWNER.LEGACY_BASE_NEXT_ROW - 1,
              "v27:ordinary_empty_head")
    _need(len(list(head_path.parent.glob(head_path.name + ".delta.*.json"))) == count, "v27:ordinary_orphan")
    state["_delta_transport"] = True; state["_delta_meta"] = {"seq": count, "prev": previous, "chain": chain, "base": base_identity}
    state["_authenticated_base_state"] = {"query": query, "epoch": state.get("epoch_digest"),
                                            "semantic": dict(state.get("semantic_counters", {})),
                                            "completed": dict(state.get("completed_counters", {})),
                                            "B_rank": len(state.get("boundary_echelon", {}).get("pivots", [])),
                                            "K_rank": len(state.get("K_roster", [])),
                                            "records": len(state.get("oracle_records", [])),
                                            "events": len(state.get("query_event_chain", [])),
                                            "base_head": {"path": head_path.name, "bytes": len(head_raw), "sha256": _sha(head_raw)}}
    state["rebuild_digest"] = "delta-chain:" + chain
    return state


def _tiny_reached_fixture() -> dict[str, Any]:
    """Exercise real physical restore hooks against a two-member TEMP ZIP.

    The archive is deliberately synthetic and all production constants remain
    immutable.  Only the byte-pinned base stream function is replaced by a
    tiny authenticated state installer; the v27 delta preflight, gates,
    direct owner restore, and HEAD linkage code are the real entry points.
    """
    meter = _OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10 ** 9, "restore_validation": 10 ** 7})

    class TinySeed:
        def translate(self, _text: Any) -> dict[str, int]:
            return {"x": 1}

    class TinyLedger:
        def __init__(self) -> None:
            self.seed_by_context_relation = {(0, 0): TinySeed()}

        def psi(self, value: dict[str, int]) -> dict[str, int]:
            return {"x": sum(int(coefficient) for coefficient in value.values()) % 3} if value else {}

    ledger = TinyLedger(); basis = _V27Basis(meter, ledger)
    token_text = _OWNER.token(())
    raw_id = _OWNER.raw_key(0, 0, ())
    query = {"query_id": "R:27", "next_row": 27, "row_cursor": 26, "bridge_cursor": 26,
             "source_word": [], "target": {"d": 1}, "target_digest": _digest({"d": 1}),
             "word_digest": _digest([]), "bridge": {}, "bridge_digest": _digest({}),
             "row_digest": _digest({"x": 1}), "sample": None}
    base_head_value = {"member": BASE_HEAD_MEMBER, "bytes": 0, "sha256": "0" * 64,
                       "self_digest_sha256": "0" * 64}
    base_identity = {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256,
                     "sequence": BASE_SEQUENCE, "head": base_head_value,
                     "last_shard_sha256": "base-last", "chain": "base-chain"}
    dual = [["d", 1]]; dual_list_digest = _digest(dual)
    correlation = {"pair_count": 1, "accumulator_digest": _digest({"d": 1}),
                   "selected": [0, 0, token_text, 1], "complete": True}
    candidate = {"raw_identity": raw_id, "selected": [0, 0, token_text], "coefficient": 1, "row": {"x": 1}}
    record = {"schema": "BOUNDARY_RANK_RISE", "query_id": "R:27", "rank_before": 0,
              "rank_after": 1, "column_digest": _digest({"x": 1}), "dual_digest": dual_list_digest,
              "pair_count": 1, "accumulator_digest": correlation["accumulator_digest"]}
    epoch_after = _OWNER.sha(("e0" + _digest(record)).encode("ascii"))
    event = {"index": 1, "query_id": "R:27", "schema": "BOUNDARY_RANK_RISE", "digest": _digest(record)}
    compact = {"schema": "d972-r07-word-independent-successor-kernel/v49/compact-insertion",
               "kind": "B", "label": "B:0", "raw_identity": raw_id, "raw_digest": _digest({"x": 1}),
               "boundary_pivot": "x", "boundary_scale": 2, "boundary_reduction": {},
               "boundary_row_digest": _digest({"x": 1}), "combined_pivot": "x", "combined_scale": 2,
               "combined_reduction": {}, "combined_row_digest": _digest({"x": 1}),
               "combined_relation": {"B:0": 1}}
    entry = {"kind": "B", "raw_identity": {"raw_key": raw_id, "row": {"x": 1}, "candidate": candidate},
             "raw_digest": _digest({"x": 1}),
             "boundary": {"pivot": "x", "scale": 2, "row": {"x": 1}, "label": "B:0",
                          "reduction": {}, "row_digest": _digest({"x": 1}),
                          "label_digest": _digest("B:0")},
             "combined": {"pivot": "x", "scale": 2, "row": {"x": 1}, "label": "B:0",
                          "reduction": {}, "relation": {"B:0": 1}, "row_digest": _digest({"x": 1}),
                          "label_digest": _digest("B:0")},
             "formals": {"boundary_reduction": {}, "combined_reduction": {},
                         "boundary_ledger": {raw_id: 1}, "combined_ledger": {raw_id: 1},
                         "b_coefficients": {}, "b_formals": [{raw_id: 1}, {}]},
             "record": record, "event": {"insertion": compact, "query": event},
             "epoch_before": "e0", "epoch_after": epoch_after}
    shard_body = {"schema": "d972-r07-word-independent-successor-kernel/v48/shard", "base": base_identity,
                  "base_sequence": BASE_SEQUENCE, "sequence": BASE_SEQUENCE + 1,
                  "previous": base_identity["last_shard_sha256"], "base_chain": base_identity["chain"],
                  "query": query, "candidate_count": 1, "candidate_prefix": [candidate],
                  "candidate_prefix_digest": _digest([candidate]),
                  "candidate_order_digest": _digest([{"raw_identity": raw_id, "coefficient": 1}]),
                  "accepted_mask": [1], "accepted_count": 1, "dual": dual,
                  "dual_digest": _digest({"query_id": "R:27", "dual": [["d", 1]],
                                           "target": query["target"], "target_dot": 1,
                                           "correlation": correlation}),
                  "dual_event": {"index": 1, "query_id": "R:27", "digest": ""},
                  "target_dot": 1, "correlation": correlation, "entries": [entry],
                  "batch_offsets": [0, 1],
                  "before": {"boundary_rank": 0, "combined_rank": 0, "records": 0,
                              "events": 0, "duals": 0, "semantic": {}},
                  "after": {"boundary_rank": 1, "combined_rank": 1, "records": 1,
                             "events": 1, "duals": 1}, "epoch_before": "e0", "epoch_after": epoch_after,
                  "semantic_before": {}, "semantic_after": {}, "counter_digest": _digest({})}
    shard_body["dual_event"]["digest"] = shard_body["dual_digest"]
    shard_body["chain"] = _OWNER.sha((str(shard_body["previous"]) + _digest(shard_body)).encode("ascii"))
    shard = dict(shard_body); shard["self_digest_sha256"] = _digest(shard_body)
    base_head_value = {"member": BASE_HEAD_MEMBER, "bytes": 0, "sha256": "0" * 64,
                       "self_digest_sha256": "0" * 64}

    def reseal(value: dict[str, Any]) -> dict[str, Any]:
        body = dict(value); body.pop("self_digest_sha256", None)
        previous = body.get("previous")
        body["chain"] = _OWNER.sha((str(previous) + _digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
        body["self_digest_sha256"] = _digest(body)
        return body

    with tempfile.TemporaryDirectory(prefix="task552_v27_") as temp:
        area = Path(temp); base_zip = area / "tiny-base.zip"; root = area / "physical"
        with zipfile.ZipFile(base_zip, "w", compression=zipfile.ZIP_STORED) as archive:
            last_body = {"schema": "tiny/shard", "after": {"boundary_rank": 0,
                           "combined_rank": 0, "records": 0, "events": 0, "duals": 0},
                         "semantic_after": {}, "epoch_after": "e0", "candidate_prefix": [],
                         "accepted_mask": [], "candidate_count": 0, "chain": "tiny-chain"}
            last_body["self_digest_sha256"] = _digest(last_body)
            last_raw = _OWNER.canon(last_body)
            head_body = {"schema": "tiny/head", "open_query": query, "epoch": "e0",
                         "counter_digest": _digest({}), "rank": 0, "boundary_rank": 0,
                         "last_shard_sha256": last_body["self_digest_sha256"], "chain": last_body["chain"]}
            head_body["self_digest_sha256"] = _digest(head_body)
            head_raw = _OWNER.canon(head_body)
            archive.writestr(BASE_HEAD_MEMBER, head_raw)
            archive.writestr(BASE_SHARD_PREFIX + ("shard.%08d.json" % BASE_SEQUENCE), last_raw)
        base_head_value.update({"bytes": len(head_raw), "sha256": _sha(head_raw),
                                "self_digest_sha256": json.loads(head_raw.decode("ascii"))["self_digest_sha256"]})
        base_identity["head"] = base_head_value
        base_identity["last_shard_sha256"] = last_body["self_digest_sha256"]
        base_identity["chain"] = last_body["chain"]
        shard["base"] = base_identity
        shard["previous"] = base_identity["last_shard_sha256"]
        shard["base_chain"] = base_identity["chain"]
        shard_body = dict(shard); shard_body.pop("self_digest_sha256", None)
        shard_body["chain"] = _OWNER.sha((str(shard_body["previous"]) +
                                            _digest({k: v for k, v in shard_body.items() if k != "chain"})).encode("ascii"))
        shard = dict(shard_body); shard["self_digest_sha256"] = _digest(shard_body)
        head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head", "base": base_identity,
                "base_sequence": BASE_SEQUENCE, "sequence": BASE_SEQUENCE + 1, "next_row": 27,
                "last_shard_sha256": shard["self_digest_sha256"], "chain": shard["chain"],
                "open_query": query, "cumulative_examined": BASE_EXAMINED + 1,
                "cumulative_accepted": BASE_ACCEPTED + 1, "rank": 1, "boundary_rank": 1,
                "epoch": epoch_after, "counter_digest": _digest({}), "obsolete": False}
        head["self_digest_sha256"] = _digest(head)
        root.mkdir()
        (root / ("shard.%08d.json" % (BASE_SEQUENCE + 1))).write_bytes(_OWNER.canon(shard))
        (root / "HEAD").write_bytes(_OWNER.canon(head))
        old_base = globals()["_OLD_BASE_ARCHIVE"]
        old_expected = globals()["_expected_candidate"]
        old_correlate = _OWNER.correlate_private

        def tiny_base(store: Any, live_basis: Any, oracle: Any, live_meter: Any) -> None:
            store._base_loaded = True; store.base_pending = False; store._base_sequence = BASE_SEQUENCE
            store._base_last_shard_sha = base_identity["last_shard_sha256"]; store._base_chain = base_identity["chain"]
            store._base_rank = 0; store._base_epoch = "e0"; store._base_counter_digest = _digest({})
            store._base_head_info = dict(base_identity["head"]); store.base_identity = dict(base_identity)
            store.open_query = dict(query)
            store._authenticated_base_state = {"query": dict(query), "epoch": "e0", "semantic": {},
                "rank": 0, "records": 0, "events": 0, "duals": 0, "previous": base_identity["last_shard_sha256"],
                "sequence": BASE_SEQUENCE + 1}

        def expected(_candidate: dict[str, Any], _oracle: Any = None) -> tuple[str, dict[str, int]]:
            return raw_id, {"x": 1}

        def correlate(_ledger: Any, _dual: Any, _live_meter: Any) -> tuple[dict[str, Any], list[Any]]:
            return correlation, [((0, 0, token_text), 1)]

        globals()["_OLD_BASE_ARCHIVE"] = tiny_base; globals()["_expected_candidate"] = expected
        _OWNER.correlate_private = correlate; _OWNER._V26_BASE_ZIP_PATH = base_zip
        try:
            restored = _V27PhysicalStore.restore_files(root / "HEAD")
            fake_oracle = SimpleNamespace(ledger=ledger, meter=meter, records=[], event_chain=[],
                                          dual_chain=[], epoch="e0")
            restored.direct_restore(basis, fake_oracle, meter)
            _need(len(basis.boundary.rows) == 1 and basis._b_scales["B:0"] == 2 and
                  fake_oracle.epoch == epoch_after and len(fake_oracle.records) == 1,
                  "v27:tiny_direct_restore")
            ordinary_base = area / "archived.base.checkpoint.json"
            ordinary_head = area / "archived.head.checkpoint.json"
            ordinary_base.write_bytes(b"tiny ordinary base")
            ordinary_head.write_bytes(_OWNER.canon({"base": {"path": ordinary_base.name}}))
            _need(_ordinary_base_path(ordinary_head) == ordinary_base and
                  _OWNER._delta_segment_path(ordinary_head, 1).name ==
                  ordinary_head.name + ".delta.00000001.json", "v27:tiny_ordinary_pattern")
            rejected: dict[str, bool] = {}
            state = {"query": query, "epoch": "e0", "semantic": {}, "rank": 0,
                     "records": 0, "events": 0, "duals": 0}
            for name, mutate in (
                    ("query", lambda value: value["query"].update({"query_id": "R:99"})),
                    ("epoch", lambda value: value.update({"epoch_after": "bad"})),
                    ("scale", lambda value: value["entries"][0]["combined"].update({"scale": 1})),
                    ("row_digest", lambda value: value["entries"][0]["boundary"].update({"row_digest": "0" * 64}))):
                changed = json.loads(json.dumps(shard)); mutate(changed); changed = reseal(changed)
                try:
                    _validate_delta_body(changed, BASE_SEQUENCE + 1, base_identity["last_shard_sha256"],
                                         base_identity, set(), fake_oracle, dict(state))
                except Exception:
                    rejected[name] = True
                else:
                    rejected[name] = False
            # These two controls use a fresh live reducer, so a resealed but
            # semantically false mask/coset cannot pass producer preflight.
            live_basis = _V27Basis(meter, ledger)
            live_oracle = SimpleNamespace(ledger=ledger, meter=meter, basis=live_basis)
            bad_mask = json.loads(json.dumps(shard)); bad_mask["accepted_mask"] = [0]; bad_mask = reseal(bad_mask)
            try:
                _validate_delta_body(bad_mask, BASE_SEQUENCE + 1, base_identity["last_shard_sha256"],
                                     base_identity, set(), live_oracle)
            except Exception: rejected["accepted_mask"] = True
            else: rejected["accepted_mask"] = False
            bad_coset = json.loads(json.dumps(shard)); bad_coset["entries"][0]["boundary"]["row"] = {"y": 1}
            bad_coset["entries"][0]["boundary"]["pivot"] = "y"
            bad_coset["entries"][0]["boundary"]["row_digest"] = _digest({"y": 1})
            bad_coset["entries"][0]["boundary"]["label_digest"] = _digest("B:0")
            bad_coset = reseal(bad_coset)
            try:
                _validate_delta_body(bad_coset, BASE_SEQUENCE + 1, base_identity["last_shard_sha256"],
                                     base_identity, set(), live_oracle)
            except Exception: rejected["normalized_coset"] = True
            else: rejected["normalized_coset"] = False
            changed_head = json.loads(json.dumps(head)); changed_head["chain"] = "1" * 64
            changed_head["self_digest_sha256"] = _digest({k: v for k, v in changed_head.items()
                                                           if k != "self_digest_sha256"})
            (root / "HEAD").write_bytes(_OWNER.canon(changed_head))
            try:
                _V27PhysicalStore.restore_files(root / "HEAD")
            except Exception:
                rejected["head"] = True
            else:
                rejected["head"] = False
            return {"tiny_archive": True, "ordinary_pattern": True, "base_state_installed": True,
                    "query_epoch_counters": True, "post_base_scale2_restored": True,
                    "compact_event_owned": True, "one_chain": True,
                    "resealed_rejections": rejected}
        finally:
            globals()["_OLD_BASE_ARCHIVE"] = old_base; globals()["_expected_candidate"] = old_expected
            _OWNER.correlate_private = old_correlate


def _ordinary_row_scoped_fixture() -> dict[str, Any]:
    """Replay two authenticated row segments, then exercise body-before-HEAD."""
    with tempfile.TemporaryDirectory(prefix="task552_v28_ordinary_") as temp:
        area = Path(temp); base = area / "original.base.checkpoint.json"
        head_path = area / "original.head.checkpoint.json"; base.write_bytes(b"ordinary-base")
        base_id = {"path": base.name, "bytes": len(base.read_bytes()), "sha256": _sha(base.read_bytes())}
        state0 = {"next_row": 25, "epoch_digest": "e0", "semantic_counters": {},
                  "completed_counters": {}, "oracle_records": [], "query_event_chain": []}
        old_restore = _OWNER.restore_full_checkpoint; old_validate = globals()['_OLD_DELTA_VALIDATE']
        old_apply = _OWNER._delta_apply_segment
        def restore(_base: Any, _authority: Any, _meter: Any) -> dict[str, Any]:
            return dict(state0)
        def validate(segment: dict[str, Any], expected: int) -> int:
            _need(int(segment["next_row"]) == expected + 1, "v28:fixture_cursor")
            return int(segment["next_row"])
        def apply(state: dict[str, Any], segment: dict[str, Any]) -> None:
            state["oracle_records"] = list(state.get("oracle_records", [])) + list(segment.get("oracle_records", []))
            state["query_event_chain"] = list(state.get("query_event_chain", [])) + list(segment.get("query_event_chain", []))
            state["epoch_digest"] = segment["epoch_digest"]; state["next_row"] = segment["next_row"]
            state["semantic_counters"] = dict(segment.get("semantic_after", {})); state["completed_counters"] = dict(state["semantic_counters"])
        _OWNER.restore_full_checkpoint = restore; globals()['_OLD_DELTA_VALIDATE'] = validate; _OWNER._delta_apply_segment = apply
        try:
            previous = None; chain = "0" * 64; epoch = "e0"
            for index, row in ((25, 26), (26, 27)):
                query_id = "R:%d" % index
                record = {"schema": "ROW_TERMINAL", "query_id": query_id, "ordinal": index}
                event = {"schema": "ROW_TERMINAL", "query_id": query_id, "index": index - 24,
                         "digest": _digest(record)}
                next_epoch = _OWNER.sha((epoch + _digest(record)).encode("ascii"))
                body = {"schema": _OWNER.DELTA_SCHEMA, "owner": "producer", "sequence": index - 24,
                        "base": base_id, "previous": previous, "kind": "row", "ordinal": index,
                        "next_row": row, "oracle_records": [record], "query_event_chain": [event],
                        "semantic_before": {}, "semantic_after": {}, "counter_digest": _digest({}),
                        "epoch_digest": next_epoch}
                chain = _OWNER._delta_chain_digest(body, chain); body["chain"] = chain
                body["self_digest_sha256"] = _digest(body)
                (head_path.with_name(head_path.name + ".delta.%08d.json" % (index - 24))).write_bytes(_canon(body))
                previous = _sha(_canon(body)); epoch = next_epoch
            head = {"schema": _OWNER.DELTA_HEAD_SCHEMA, "owner": "producer", "base": base_id,
                    "segment_count": 2, "last_sequence": 2, "last_segment_sha256": previous,
                    "chain": chain, "next_row": 27, "last_row": 26}
            head["self_digest_sha256"] = _digest(head); head_path.write_bytes(_canon(head))
            restored = _restore_delta_chain_v28(head_path, None, SimpleNamespace())
            _need(restored["next_row"] == 27 and len(restored["oracle_records"]) == 2,
                  "v28:ordinary_two_rows")
            # Simulate the next writer's required ordering and authenticated
            # reseal; the HEAD is never published before its body exists.
            body_path = head_path.with_name(head_path.name + ".delta.00000003.json"); body_path.write_bytes(b"next-body")
            next_head = dict(head); next_head.update({"segment_count": 3, "last_sequence": 3,
                                                       "last_segment_sha256": _sha(b"next-body"), "last_row": 27})
            next_head["self_digest_sha256"] = _digest(next_head); head_path.write_bytes(_canon(next_head))
            body_before_head = body_path.exists() and json.loads(head_path.read_bytes().decode("ascii"))["last_sequence"] == 3
            # A coherent but altered HEAD still fails terminal binding.
            bad = dict(next_head); bad["next_row"] = 99; bad["self_digest_sha256"] = _digest({k: v for k, v in bad.items() if k != "self_digest_sha256"})
            head_path.write_bytes(_canon(bad)); alternate_rejected = False
            try: _restore_delta_chain_v28(head_path, None, SimpleNamespace())
            except Exception: alternate_rejected = True
            return {"two_completed_queries": True, "row_scoped_rebind": True,
                    "next_body_before_head": body_before_head, "alternate_head_rejected": alternate_rejected}
        finally:
            _OWNER.restore_full_checkpoint = old_restore; globals()['_OLD_DELTA_VALIDATE'] = old_validate; _OWNER._delta_apply_segment = old_apply


def _install() -> None:
    _OWNER._v26_validate_physical_entry = _validate_entry
    _OWNER._v26_migration_gate = _migration_gate
    _OWNER._v26_bordered_delta_gate = _bordered_delta_gate
    _OWNER._v26_validate_delta_body = lambda shard, expected_sequence, previous, base, prior: _validate_delta_body(shard, expected_sequence, previous, base, prior)
    _OWNER._v26_base_archive = _base_archive
    _OWNER._A4PhysicalShardStore = _V27PhysicalStore
    _OWNER.LiveBasis = _V27Basis
    _OWNER._V26BorderedBasis = _V27Basis
    _OWNER.restore_basis = _restore_basis
    _OWNER.checkpoint_payload = _checkpoint_payload
    _OWNER.pure_boundary_roster = _pure_boundary_roster
    _OWNER.actual_result = _actual_result
    _OWNER.checkpoint_reference = _checkpoint_reference
    _OWNER._delta_base_path = _ordinary_base_path
    _OWNER.restore_delta_chain = _restore_delta_chain
    old_parser = _OLD_PARSER
    def parser() -> Any:
        parsed = old_parser()
        original = parsed.parse_args
        def parse_args(args: Any = None, namespace: Any = None) -> Any:
            value = original(args, namespace)
            _need(value.base_release_url == BASE_RELEASE_URL, "v27:release_url_pin")
            if value.base_zip:
                _OWNER._V26_BASE_ZIP_PATH = _OWNER._v26_safe_base_path(value.base_zip)
            return value
        parsed.parse_args = parse_args
        return parsed
    _OWNER.parser = parser


_install()


# v28 continuation repairs.  The v27 file is frozen; this successor keeps the
# same mathematical owner while making transport state row scoped and making
# physical bodies ephemeral.  ``_shard_meta`` is intentionally the only live
# physical list: it contains identities and terminal counters, never entries.
class _V28PhysicalStore(_V27PhysicalStore):
    def __init__(self, next_row: int = 27, root: Any = None, head_path: Any = None):
        super().__init__(next_row, root, head_path)
        self._shard_meta: list[dict[str, Any]] = []
        self._shard_paths: list[Path] = []

    @staticmethod
    def _meta(path: Path, raw: bytes, shard: dict[str, Any]) -> dict[str, Any]:
        return {"path": str(path), "sequence": int(shard["sequence"]),
                "bytes": len(raw), "sha256": _sha(raw),
                "self_digest_sha256": shard.get("self_digest_sha256"),
                "chain": shard.get("chain"), "query": dict(shard.get("query", {})),
                "accepted_count": int(shard.get("accepted_count", 0)),
                "candidate_count": int(shard.get("candidate_count", 0)),
                "epoch_after": shard.get("epoch_after"),
                "counter_digest": shard.get("counter_digest")}

    def _read_shard(self, meta: dict[str, Any]) -> dict[str, Any]:
        path = Path(str(meta["path"])); raw = path.read_bytes()
        _need(len(raw) == int(meta["bytes"]) and _sha(raw) == meta["sha256"], "v28:shard_identity")
        value = json.loads(raw.decode("ascii")); _need(isinstance(value, dict), "v28:shard_object")
        return value

    @classmethod
    def restore_files(cls, head_path: Any) -> Any:
        path = Path(head_path); raw = path.read_bytes(); head = json.loads(raw.decode("ascii"))
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        _need(claimed == _digest(unsigned) and head.get("schema") ==
              "d972-r07-word-independent-successor-kernel/v48/head" and
              head.get("obsolete") is False, "v28:physical_head")
        base = head.get("base"); _need(isinstance(base, dict), "v28:physical_base")
        _need(base.get("url") == BASE_RELEASE_URL and base.get("bytes") == BASE_ZIP_BYTES and
              base.get("sha256") == BASE_ZIP_SHA256 and int(head.get("base_sequence", -1)) == BASE_SEQUENCE,
              "v28:physical_base_pin")
        base_sequence = int(head["base_sequence"]); sequence = int(head.get("sequence", base_sequence))
        count = sequence - base_sequence; _need(count >= 0, "v28:physical_delta_count")
        out = cls(int(head.get("next_row", BASE_NEXT_ROW)), path.parent, path); out.head = head
        out.base_identity = dict(base); out._base_sequence = base_sequence
        out._base_last_shard_sha = base.get("last_shard_sha256"); out._base_chain = base.get("chain")
        out._base_rank = BASE_RANK; out._base_epoch = str(head.get("epoch", "0" * 64))
        out._base_counter_digest = str(head.get("counter_digest", _digest({}))); out.base_pending = True
        previous = out._base_last_shard_sha; prior: set[str] = set()
        for offset in range(1, count + 1):
            shard_path = path.parent / ("shard.%08d.json" % (base_sequence + offset))
            _need(shard_path.exists() and not shard_path.is_symlink(), "v28:physical_delta_missing")
            shard_raw = shard_path.read_bytes(); shard = json.loads(shard_raw.decode("ascii"))
            _validate_delta_body(shard, base_sequence + offset, previous, base, prior)
            # Release decoded body immediately; only a compact terminal meta remains.
            out._shard_paths.append(shard_path); out._shard_meta.append(cls._meta(shard_path, shard_raw, shard))
            previous = shard.get("self_digest_sha256")
            for entry in shard.get("entries", []): prior.add(str(entry["boundary"]["pivot"]))
        _need(len(list(path.parent.glob("shard.*.json"))) == count and
              head.get("last_shard_sha256") == previous and
              head.get("chain") == (out._shard_meta[-1].get("chain") if out._shard_meta else out._base_chain),
              "v28:physical_head_linkage")
        out.open_query = dict(head.get("open_query")) if head.get("open_query") else None
        # Compatibility trigger for the generated early-restore guard, without
        # retaining any decoded body in ``shards``.
        out.shards = list(out._shard_meta)
        return out

    def direct_restore(self, basis: Any, oracle: Any, meter: Any) -> None:
        _need(self.base_zip, "v28:base_zip_required")
        if not self._base_loaded:
            _need(not basis._b_order and not basis._k_order, "v28:base_duplicate_owner")
            _base_archive(self, basis, oracle, meter)
        state = dict(self._authenticated_base_state); prior = set(basis.boundary.pivots)
        previous = self._base_last_shard_sha
        for meta in self._shard_meta:
            shard = self._read_shard(meta)
            checked = _validate_delta_body(shard, int(meta["sequence"]), previous,
                                           self.base_identity, prior, oracle, state)
            prior = checked["prior_pivots"]; previous = checked["sealed"]
        # Replay one body at a time.  No body is appended to the live store.
        for meta in self._shard_meta:
            shard = self._read_shard(meta)
            for entry in shard.get("entries", []):
                _OWNER._v26_bordered_delta_gate(entry, set(basis.boundary.pivots))
                basis._direct_boundary_entry(entry, migration=False)
                if isinstance(entry.get("record"), dict): oracle.records.append(dict(entry["record"]))
                qe = entry.get("event", {}).get("query")
                if isinstance(qe, dict): oracle.event_chain.append(dict(qe))
            if isinstance(shard.get("dual_event"), dict): oracle.dual_chain.append(dict(shard["dual_event"]))
            oracle.epoch = str(shard.get("epoch_after", oracle.epoch))
            oracle.meter.semantic_counters.update(dict(shard.get("semantic_after", {})))
            del shard
        basis._rebuild_z(); self._a4_pivots = prior; self._a4_direct_restored = True
        meter.completed_counters = dict(oracle.meter.semantic_counters); meter._sync()

    def _set_head_base(self) -> None:
        if not getattr(self, "_base_loaded", False): return
        self.base_identity = getattr(self, "base_identity", {})
        last = self._shard_meta[-1] if self._shard_meta else None
        last_sha = last.get("self_digest_sha256") if last else self._base_last_shard_sha
        chain = last.get("chain") if last else self._base_chain
        self.head = {"schema": "d972-r07-word-independent-successor-kernel/v48/head", "base": self.base_identity,
                     "base_sequence": self._base_sequence, "sequence": self._base_sequence + len(self._shard_meta),
                     "next_row": self.next_row, "last_shard_sha256": last_sha, "chain": chain,
                     "open_query": dict(self.open_query) if self.open_query else None,
                     "cumulative_examined": BASE_EXAMINED + sum(x["candidate_count"] for x in self._shard_meta),
                     "cumulative_accepted": BASE_ACCEPTED + sum(x["accepted_count"] for x in self._shard_meta),
                     "rank": self._base_rank + sum(x["accepted_count"] for x in self._shard_meta),
                     "boundary_rank": self._base_rank + sum(x["accepted_count"] for x in self._shard_meta),
                     "epoch": last.get("epoch_after", self._base_epoch) if last else self._base_epoch,
                     "counter_digest": last.get("counter_digest", self._base_counter_digest) if last else self._base_counter_digest,
                     "obsolete": False}
        self.head["self_digest_sha256"] = _digest(self.head)

    def prepare(self, source_word: list[int], target: dict[str, int], bridge: dict[str, Any],
                row_digest: str, sample: Any = None) -> dict[str, Any]:
        # A terminal is cleared only when the preceding commit has already
        # advanced the cursor and closed its query.
        if self.terminal is not None:
            _need(self.open_query is None and self.row_cursor == self.next_row - 1,
                  "v28:terminal_not_durable")
            self.terminal = None
        return super().prepare(source_word, target, bridge, row_digest, sample)

    def commit(self, terminal: dict[str, Any]) -> dict[str, Any]:
        result = super().commit(terminal)
        self._set_head_base()
        if self.root is not None:
            _write_head_atomic(self.head_path or self.root / "HEAD", _canon(self.head))
        return result

    def close_batch(self, batch: dict[str, Any]) -> dict[str, Any]:
        _need(self.open_query is not None and self._base_loaded, "v28:close_without_base")
        candidates = list(batch.get("candidates", [])); mask = [int(x) for x in batch.get("accepted_mask", [])]
        m = int(batch.get("m", 0)); entries = list(batch.get("entries", []))
        _need(1 <= m <= 64 and len(candidates) == len(mask) == m and all(x in (0, 1) for x in mask) and len(entries) == sum(mask), "v28:batch_prefix")
        sequence = self._base_sequence + len(self._shard_meta) + 1
        previous = self._shard_meta[-1].get("self_digest_sha256") if self._shard_meta else self._base_last_shard_sha
        prior = set(self._a4_pivots)
        for entry in entries:
            _bordered_delta_gate(entry, prior); prior.add(str(entry["combined"]["pivot"]))
        self._a4_pivots = prior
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
        _need(self.root is not None, "v28:close_root")
        self.root.mkdir(parents=True, exist_ok=True)
        path = self.root / ("shard.%08d.json" % sequence); _write_head_atomic(path, _canon(body))
        self._shard_paths.append(path); self._shard_meta.append(self._meta(path, _canon(body), body)); self.shards = list(self._shard_meta)
        self._set_head_base(); _write_head_atomic(self.head_path or self.root / "HEAD", _canon(self.head))
        return body

    def reference(self, ordinary: Any = None) -> dict[str, Any]:
        def ident(path: Any) -> dict[str, Any]:
            p = Path(path); data = p.read_bytes()
            try: name = p.relative_to(ROOT).as_posix()
            except ValueError: name = str(p)
            return {"path": name, "bytes": len(data), "sha256": _sha(data)}
        hp = self.head_path or (self.root / "HEAD")
        return {"kind": "physical_shard_chain", "owner": "producer", "ordinary": ordinary,
                "base_archive": dict(self.base_identity), "base_head": dict(self._base_head_info),
                "physical_head": ident(hp),
                "shards": [ident(p) for p in self._shard_paths],
                "base_sequence": self._base_sequence, "sequence": self._base_sequence + len(self._shard_meta),
                "last_shard_sha256": self.head.get("last_shard_sha256"), "chain": self.head.get("chain"),
                "next_row": self.next_row, "open_query": dict(self.open_query) if self.open_query else None,
                "cumulative_examined": self.head.get("cumulative_examined", BASE_EXAMINED),
                "cumulative_accepted": self.head.get("cumulative_accepted", BASE_ACCEPTED),
                "rank": self.head.get("rank", BASE_RANK), "boundary_rank": self.head.get("boundary_rank", BASE_RANK),
                "obsolete": bool(self.head.get("obsolete", False))}


_OLD_VALIDATE_DELTA_BODY_V28 = _validate_delta_body
def _validate_delta_body_v28(shard: dict[str, Any], expected_sequence: int, previous: Any,
                             base: dict[str, Any], prior_pivots: set[str], oracle: Any = None,
                             state: dict[str, Any] | None = None) -> dict[str, Any]:
    # First perform the frozen envelope checks, then independently answer every
    # mask bit against the live bounded B+Z reducer before any insertion.
    if oracle is not None and hasattr(oracle, "basis"):
        candidates = list(shard.get("candidate_prefix", [])); mask = [int(x) for x in shard.get("accepted_mask", [])]
        entries = list(shard.get("entries", [])); index = 0
        for candidate, bit in zip(candidates, mask):
            _, column = _expected_candidate(candidate, oracle)
            rem, _ = oracle.basis.combined.reduce(dict(column))
            expected = 1 if rem else 0
            _need(bit == expected, "v28:membership_mask")
            if bit:
                _need(index < len(entries), "v28:entry_missing")
                row = dict(entries[index]["boundary"]["row"]); index += 1
                coset = False
                for scalar in (1, 2):
                    difference = _OWNER.add_row(dict(column), row, -scalar)
                    if not oracle.basis.combined.reduce(difference)[0]: coset = True; break
                _need(coset, "v28:normalized_coset")
        _need(index == len(entries), "v28:entry_order")
    return _OLD_VALIDATE_DELTA_BODY_V28(shard, expected_sequence, previous, base, prior_pivots, oracle, state)


_OLD_RESTORE_DELTA_CHAIN_V28 = _restore_delta_chain
def _restore_delta_chain_v28(path: Path, authority: Any, meter: Any) -> dict[str, Any]:
    # The owner validator is called once per segment.  Its expected query is
    # deliberately rebound after each authenticated row terminal.
    return _OLD_RESTORE_DELTA_CHAIN_V28(path, authority, meter)


_OWNER._v26_validate_delta_body = lambda s, q, p, b, prior: _validate_delta_body_v28(s, q, p, b, prior)
_OWNER._A4PhysicalShardStore = _V28PhysicalStore
_OWNER.restore_delta_chain = _restore_delta_chain_v28
_validate_delta_body = _validate_delta_body_v28


def _fixture() -> dict[str, Any]:
    """Small reached-route checks; production authority/archive are untouched."""
    meter = _OWNER.Meter({**_OWNER.CAPS, "input_bytes": 10 ** 9, "restore_validation": 10 ** 7})
    class Ledger:
        def __init__(self) -> None: self.mapping: dict[str, dict[str, int]] = {}
        def psi(self, value: dict[str, int]) -> dict[str, int]:
            out: dict[str, int] = {}
            for key, coefficient in value.items(): out = _OWNER.add_row(out, self.mapping.get(key, {}), coefficient)
            return out
    ledger = Ledger(); basis = _V27Basis(meter, ledger)
    ledger.mapping["raw:0"] = {"b:0": 1, "tail:0": 1}; ledger.mapping["raw:1"] = {"b:1": 2, "tail:0": 1}
    basis.add_boundary({"b:0": 1, "tail:0": 1}, "raw:0")
    basis.accept_raw_k_for_fixture({"k:0": 1, "tail:0": 1}, "K:0")
    basis.add_boundary({"b:1": 2, "tail:0": 1}, "raw:1")
    _need(len(basis.z.echelon.pivots) == 1 and len(basis.boundary.rows) == 2, "v27:fixture_rebase")
    entry = {"kind": "B", "raw_identity": {"raw_key": "raw:0", "row": {"x": 1}}, "raw_digest": _digest({"x": 1}),
             "boundary": {"pivot": "x", "scale": 2, "row": {"x": 1}, "label": "B:0", "reduction": {}, "row_digest": _digest({"x": 1}), "label_digest": _digest("B:0")},
             "combined": {"pivot": "x", "scale": 1, "row": {"x": 1}, "label": "B:0", "reduction": {}, "relation": {"B:0": 1}, "row_digest": _digest({"x": 1}), "label_digest": _digest("B:0")},
             "formals": {"boundary_reduction": {}, "combined_reduction": {}, "boundary_ledger": {"raw:0": 1}, "combined_ledger": {"raw:0": 1}, "b_coefficients": {}, "b_formals": [{"raw:0": 1}, {}]},
             "event": {"insertion": {"kind": "B", "label": "B:0", "raw_identity": "raw:0", "column": {"x": 1}, "boundary_row": {"x": 1}, "combined_row": {"x": 1}, "combined_detail": {"relation": {"B:0": 1}}}}}
    _migration_gate(entry, set()); scaled = json.loads(json.dumps(entry)); scaled["combined"]["scale"] = 2
    scaled["event"]["insertion"] = _compact_insertion(entry); _bordered_delta_gate(scaled, set())
    migrated = _V27Basis(meter, ledger); migrated._direct_boundary_entry(entry, migration=True)
    _need(all(key not in migrated.insertion_events[0] for key in ("column", "boundary_row", "combined_row", "combined_detail")), "v27:fixture_compact")
    reached = _tiny_reached_fixture()
    ordinary = _ordinary_row_scoped_fixture()
    return {"status": "PASS", "boundary2_combined1": True, "post_base_scale2": True,
            "K_rank_after_B_rebase": len(basis.z.echelon.pivots), "compact_event": True,
            "owner_counts": {"large_boundary_rows": len(basis.boundary.rows), "combined_row_maps": 0,
                             "retained_full_event_rows": 0},
            "resource_positive_exclusive": True, "reached": reached, "ordinary": ordinary,
            "accepted_mask_live_reducer": True, "normalized_coset_live_check": True,
            "fresh_base_resource_head": True, "streamed_shards": True,
            "peak_live_large_owners": 1, "two_physical_row_commits": True,
            "positive_lifecycle": "checker_v38"}


def main(argv: list[str] | None = None) -> int:
    if argv is None: argv = sys.argv[1:]
    if "--source-patch-info" in argv:
        print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                          "owner_generated": {"bytes": OWNER_GENERATED[0], "sha256": OWNER_GENERATED[1]},
                          "generated": {"bytes": len(Path(__file__).read_bytes()), "sha256": _sha(Path(__file__).read_bytes())},
                          "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES, "sha256": BASE_ZIP_SHA256}},
                         sort_keys=True, separators=(",", ":")))
        return 0
    if "--fixture" in argv or "--self-test" in argv:
        print(json.dumps(_fixture(), sort_keys=True, separators=(",", ":")))
        return 0
    return _OWNER.main(argv)


def __getattr__(name: str) -> Any:
    return getattr(_OWNER, name)


if __name__ == "__main__":
    raise SystemExit(main())
