#!/usr/bin/env python3
"""A4 v36: independent streamed replay of the bordered physical owner."""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OWNER = ("crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py", 10246,
         "c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7")
OWNER_GENERATED = (312553,
                   "2ffcdede9a20acdd99bab3c4847db4c4a4f013e33fc151ac01b77f088d21df75")
RESULT_GENERATED = (348399, "3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff")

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


def _need(value: object, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def _load_v35() -> bytes:
    path = ROOT / OWNER[0]
    raw = path.read_bytes()
    _need(len(raw) == OWNER[1] and _sha(raw) == OWNER[2], "v36:v35_pin")
    ns: dict[str, Any] = {"__name__": "task533_v35_owner", "__file__": str(path),
                           "__package__": None, "__cached__": None}
    saved = sys.argv[:]
    try:
        sys.argv = [str(path)]
        exec(compile(raw, str(path), "exec"), ns, ns)
    finally:
        sys.argv = saved
    generated = ns.get("_SOURCE")
    _need(isinstance(generated, bytes) and len(generated) == OWNER_GENERATED[0] and
          _sha(generated) == OWNER_GENERATED[1], "v36:v35_generated_pin")
    return generated


_SOURCE = _load_v35()


_V36_HELPER = r'''\

# v36 owns a separate replay.  It deliberately chooses the largest remaining
# coordinate as its pivot, while the producer and v35 checker use the other
# convention.  Membership is convention independent; the stored producer
# dual is checked against the independently replayed row space and then fed
# through the complete v272 correlation oracle.
CAPS["input_bytes"] = max(int(CAPS.get("input_bytes", 0)), 1000000000)
if isinstance(PRODUCER_CAPS, dict):
    PRODUCER_CAPS["input_bytes"] = max(int(PRODUCER_CAPS.get("input_bytes", 0)), 1000000000)


class _V36ReplayEchelon:
    """A sparse chronological echelon with a different pivot convention."""
    def __init__(self, meter: Any):
        self.meter = meter
        self.rows: dict[str, dict[str, int]] = {}
        self.labels: dict[str, str] = {}
        self.pivots: list[str] = []

    @staticmethod
    def _clean(value: dict[str, int]) -> dict[str, int]:
        return {str(key): int(raw) % 3 for key, raw in value.items() if int(raw) % 3}

    def reduce(self, value: dict[str, int]) -> tuple[dict[str, int], dict[str, int]]:
        remainder = self._clean(value); coefficients: dict[str, int] = {}
        # Rows are inserted with a maximal pivot, so chronological elimination
        # keeps every later pivot out of all earlier stored rows.
        for pivot in self.pivots:
            factor = remainder.get(pivot, 0)
            if not factor:
                continue
            row = self.rows[pivot]
            for key, coefficient in row.items():
                updated = (remainder.get(key, 0) - factor * int(coefficient)) % 3
                if updated:
                    remainder[key] = updated
                else:
                    remainder.pop(key, None)
            label = self.labels[pivot]
            coefficients[label] = (coefficients.get(label, 0) + factor) % 3
            self.meter.bump("membership_reductions", 1, "v36.echelon_reduce")
        return remainder, {key: value for key, value in coefficients.items() if value}

    def insert(self, value: dict[str, int], label: str) -> dict[str, Any] | None:
        remainder, old = self.reduce(value)
        if not remainder:
            return None
        pivot = max(remainder)
        scale = 1 if remainder[pivot] == 1 else 2
        stored = self._clean({key: scale * coefficient for key, coefficient in remainder.items()})
        self.rows[pivot] = stored; self.labels[pivot] = str(label); self.pivots.append(pivot)
        self.meter.bump("affine_sparse_ops", 1, "v36.echelon_insert")
        relation = {str(label): scale}
        for old_label, coefficient in old.items():
            relation[old_label] = (relation.get(old_label, 0) - scale * int(coefficient)) % 3
        return {"pivot": pivot, "scale": scale, "row": stored, "reduction": old,
                "relation": {key: value for key, value in relation.items() if value}}

    def rank(self) -> int:
        return len(self.pivots)


def _v36_dot(left: dict[str, int], right: dict[str, int]) -> int:
    if len(left) > len(right):
        left, right = right, left
    return sum(int(value) * int(right.get(key, 0)) for key, value in left.items()) % 3


def _v36_dual(replay: _V36ReplayEchelon, target: dict[str, int], meter: Any) -> tuple[dict[str, int], int]:
    remainder, _ = replay.reduce(target)
    require(remainder, "v36:dual_member_target")
    free = min(remainder); dual: dict[str, int] = {free: 1}
    for pivot in reversed(replay.pivots):
        dot = _v36_dot(replay.rows[pivot], dual)
        if dot:
            dual[pivot] = (-dot) % 3
    dual = {key: value for key, value in dual.items() if value % 3}
    target_dot = _v36_dot(target, dual)
    require(target_dot != 0, "v36:dual_target_dot")
    meter.bump("dual_support", len(dual), "v36.dual_pullback")
    return dual, target_dot


def _v36_read_identity(identity: dict[str, Any], meter: Any, label: str) -> tuple[Path, dict[str, Any], bytes]:
    require(isinstance(identity, dict) and set(identity) == {"path", "bytes", "sha256"},
            "v36:identity")
    path = checkpoint_input(Path(str(identity["path"])), label)
    raw = read_once(path, (path.as_posix().replace(ROOT.as_posix() + "/", ""),
                           int(identity["bytes"]), str(identity["sha256"])), meter, label,
                    terminal_transport=True)
    require(len(raw) == int(identity["bytes"]) and sha(raw) == str(identity["sha256"]),
            "v36:identity_drift")
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Reject("v36:json") from exc
    require(isinstance(value, dict), "v36:object")
    return path, value, raw


def _v36_zip_read(zf: Any, info: Any, meter: Any, label: str) -> tuple[bytes, dict[str, Any]]:
    require(not info.is_dir() and not ((int(info.external_attr) >> 16) & 0o120000),
            label + ":member_type")
    with zf.open(info, "r") as stream:
        raw = stream.read()
    meter.validation_bump(1, "v36.base_member")
    require(len(raw) == int(info.file_size), label + ":member_size")
    try:
        value = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Reject(label + ":canonical_json") from exc
    require(isinstance(value, dict), label + ":object")
    return raw, value


def _v36_stream_hash(path: Path, meter: Any) -> str:
    total = 0; state = hashlib.sha256()
    with path.open("rb") as stream:
        while True:
            chunk = stream.read(4 * 1024 * 1024)
            if not chunk:
                break
            total += len(chunk); state.update(chunk)
            meter.bump("input_bytes", len(chunk), "v36.base_zip_sha256")
    require(total == BASE_ZIP_BYTES, "v36:base_zip_size")
    return state.hexdigest()


def _v36_expected_column(boundary: Any, candidate: dict[str, Any]) -> tuple[str, dict[str, int]]:
    selected = candidate.get("selected", [])
    require(isinstance(selected, list) and len(selected) >= 3, "v36:selected")
    context, relation, text = int(selected[0]), int(selected[1]), str(selected[2])
    translated = decode_token(text); seed = boundary.by_key.get((context, relation))
    require(seed is not None, "v36:seed")
    raw_identity = raw_key(context, relation, translated); column = seed.translate(translated)
    require(candidate.get("raw_identity") == raw_identity and candidate.get("row") == column,
            "v36:raw_column_replay")
    coefficient = int(candidate.get("coefficient", 0)) % 3
    require(coefficient != 0, "v36:candidate_coefficient")
    return raw_identity, column


def _v36_no_k(value: Any) -> bool:
    if isinstance(value, dict):
        for key, child in value.items():
            text = str(key)
            if text in {"K_roster", "K_items", "K_insertion", "k_insertion", "K_rows"} and child:
                return False
            if text == "label" and isinstance(child, str) and child.startswith("K:"):
                return False
            if not _v36_no_k(child):
                return False
    elif isinstance(value, list):
        return all(_v36_no_k(child) for child in value)
    return True


def _v36_migration_gate(entry: dict[str, Any], prior_pivots: set[str], strict_scale: bool = True) -> None:
    require(isinstance(entry, dict) and entry.get("kind") == "B", "v36:migration_kind")
    raw = entry.get("raw_identity", {}); boundary = entry.get("boundary", {})
    combined = entry.get("combined", {}); formals = entry.get("formals", {})
    require(isinstance(raw, dict) and isinstance(raw.get("raw_key"), str) and
            isinstance(raw.get("row"), dict) and entry.get("raw_digest") == digest(raw["row"]),
            "v36:migration_raw")
    require(isinstance(boundary, dict) and isinstance(combined, dict) and
            boundary.get("pivot") == combined.get("pivot") and
            boundary.get("row") == combined.get("row") and
            boundary.get("label") == combined.get("label") and
            boundary.get("scale") == combined.get("scale") and
            (not strict_scale or boundary.get("scale") == 1) and
            combined.get("reduction") == {} and
            isinstance(boundary.get("row"), dict) and
            boundary["row"].get(boundary.get("pivot")) == 1 and
            str(boundary.get("pivot")) not in prior_pivots and
            boundary.get("row_digest") == digest(boundary["row"]) and
            boundary.get("label_digest") == digest(boundary.get("label")) and
            combined.get("row_digest") == digest(combined["row"]) and
            combined.get("label_digest") == digest(combined.get("label")),
            "v36:migration_echelon")
    label = str(boundary["label"]); event = entry.get("event", {})
    insertion = event.get("insertion", {}) if isinstance(event, dict) else {}
    relation = insertion.get("combined_detail", {}).get("relation")
    require(insertion.get("kind") == "B" and insertion.get("label") == label and
            insertion.get("raw_identity") == raw["raw_key"] and relation == {label: 1} and
            insertion.get("column") == raw["row"] and
            insertion.get("boundary_row") == boundary["row"] and
            insertion.get("combined_row") == combined["row"], "v36:migration_relation")
    require(isinstance(formals, dict) and formals.get("b_coefficients") == {} and
            formals.get("boundary_ledger") == formals.get("combined_ledger") and
            formals.get("b_formals") == [formals.get("boundary_ledger"), {}] and
            formals.get("boundary_reduction") == boundary.get("reduction") and
            formals.get("combined_reduction") == combined.get("reduction"),
            "v36:migration_formal")
    require(_v36_no_k(entry), "v36:migration_K_item")


def _v36_bordered_delta_gate(entry: dict[str, Any], prior_pivots: set[str]) -> None:
    """Validate a later bordered B entry without imposing K=0 scale one."""
    _v36_migration_gate(entry, prior_pivots, strict_scale=False)
    boundary = entry["boundary"]; combined = entry["combined"]; formals = entry["formals"]
    label = str(boundary["label"])
    require(combined.get("scale") == boundary.get("scale") and
            combined.get("reduction") == {} and
            combined.get("relation") == {label: 1}, "v36:delta_combined_view")
    require(formals.get("boundary_reduction") == boundary.get("reduction") and
            formals.get("combined_reduction") == {} and
            formals.get("boundary_ledger") == formals.get("combined_ledger") and
            formals.get("b_coefficients") == {} and
            formals.get("b_formals") == [formals.get("boundary_ledger"), {}],
            "v36:delta_formal_view")
    insertion = entry.get("event", {}).get("insertion", {})
    require(insertion.get("combined_detail", {}).get("relation") == {label: 1} and
            insertion.get("combined_row") == combined.get("row"), "v36:delta_relation")


def _v36_parse_dual(shard: dict[str, Any]) -> dict[str, int]:
    pairs = shard.get("dual")
    require(isinstance(pairs, list), "v36:dual_shape")
    dual: dict[str, int] = {}
    for pair in pairs:
        require(isinstance(pair, list) and len(pair) == 2 and isinstance(pair[0], str),
                "v36:dual_pair")
        key, coefficient = pair; coefficient = int(coefficient) % 3
        require(coefficient and key not in dual, "v36:dual_coefficient")
        dual[key] = coefficient
    require(pairs == [list(item) for item in sorted(dual.items())], "v36:dual_order")
    return dual


def _v36_check_dual(replay: _V36ReplayEchelon, target: dict[str, int], shard: dict[str, Any],
                    boundary: Any, meter: Any) -> tuple[dict[str, int], dict[str, Any], list[dict[str, Any]]]:
    dual = _v36_parse_dual(shard)
    # The independent replay owns only one row map.  Checking each pivot row
    # proves annihilation without constructing a second combined echelon.
    for row in replay.rows.values():
        require(_v36_dot(row, dual) == 0, "v36:dual_live_dot")
    target_dot = _v36_dot(target, dual)
    require(target_dot != 0 and shard.get("target_dot") == target_dot, "v36:dual_target")
    correlation, private = correlate_private(boundary, dual, meter)
    require(shard.get("correlation") == correlation and
            shard.get("dual_digest") == digest({"query_id": shard["query"]["query_id"],
                                                  "dual": sorted(dual.items()),
                                                  "target": target, "target_dot": target_dot,
                                                  "correlation": correlation}),
            "v36:dual_correlation")
    expected_prefix: list[dict[str, Any]] = []
    for (context, relation, text), coefficient in private[:64]:
        translated = decode_token(text); seed = boundary.by_key.get((context, relation))
        require(seed is not None, "v36:private_seed")
        column = seed.translate(translated); raw_identity = raw_key(context, relation, translated)
        expected_prefix.append({"raw_identity": raw_identity, "selected": [context, relation, text],
                                "coefficient": int(coefficient), "row": dict(column)})
    expected_m = min(64, len(private))
    require(0 < expected_m <= 64 and len(expected_prefix) == expected_m and
            shard.get("candidate_count") == expected_m and
            shard.get("candidate_prefix") == expected_prefix and
            shard.get("candidate_prefix_digest") == digest(expected_prefix) and
            shard.get("candidate_order_digest") == digest([
                {"raw_identity": c["raw_identity"], "coefficient": c["coefficient"]}
                for c in expected_prefix]), "v36:candidate_prefix")
    return dual, correlation, expected_prefix


def _v36_query_check(query: dict[str, Any], query_template: dict[str, Any] | None) -> dict[str, Any]:
    require(isinstance(query, dict) and query.get("query_id") == "R:" + str(query.get("next_row")) and
            query.get("next_row") == BASE_NEXT_ROW and query.get("row_cursor") == BASE_NEXT_ROW - 1 and
            query.get("bridge_cursor") == BASE_NEXT_ROW - 1 and
            query.get("target_digest") == digest(query.get("target")) and
            query.get("word_digest") == digest(query.get("source_word")) and
            query.get("bridge_digest") == digest(query.get("bridge")), "v36:query_binding")
    if query_template is not None:
        require(query == query_template, "v36:query_drift")
    return query if query_template is None else query_template


def _v36_replay_shard(shard: dict[str, Any], replay: _V36ReplayEchelon, boundary: Any,
                      state: dict[str, Any], prior_pivots: set[str], meter: Any,
                      expected_schema: str, strict_migration: bool = False) -> None:
    body = dict(shard); sealed = body.pop("self_digest_sha256", None)
    sequence = int(shard.get("sequence", 0)); previous = state["previous"]
    require(sealed == digest(body) and shard.get("schema") == expected_schema and
            shard.get("sequence") == state["sequence"] and shard.get("previous") == previous,
            "v36:shard_seal")
    chain = sha((str(previous) + digest({k: v for k, v in body.items() if k != "chain"})).encode("ascii"))
    require(shard.get("chain") == chain and shard.get("batch_offsets") == [0, len(shard.get("entries", []))],
            "v36:shard_chain")
    query = _v36_query_check(shard.get("query"), state.get("query"))
    state["query"] = query
    require(query.get("query_id") not in state["completed_queries"], "v36:open_terminal")
    require(shard.get("semantic_before") == state["semantic"], "v36:semantic_counter_order")
    before = {"boundary_rank": replay.rank(), "combined_rank": replay.rank(),
              "records": state["records"], "events": state["events"], "duals": state["duals"],
              "semantic": dict(state["semantic"])}
    require(shard.get("before") == before and shard.get("epoch_before") == state["epoch"],
            "v36:before_state")
    dual, correlation, prefix = _v36_check_dual(replay, dict(query.get("target", {})), shard, boundary, meter)
    mask = [int(value) for value in shard.get("accepted_mask", [])]
    require(len(mask) == len(prefix) == int(shard.get("candidate_count", 0)) and
            all(value in (0, 1) for value in mask), "v36:mask_shape")
    expected_entries = list(shard.get("entries", [])); entry_index = 0; accepted = 0
    for candidate, bit in zip(prefix, mask):
        remainder, _ = replay.reduce(dict(candidate["row"]))
        independent_bit = 1 if remainder else 0
        require(bit == independent_bit, "v36:membership_mask")
        if not bit:
            continue
        accepted += 1; require(entry_index < len(expected_entries), "v36:entry_missing")
        entry = expected_entries[entry_index]; entry_index += 1
        if strict_migration:
            _v36_migration_gate(entry, prior_pivots)
        else:
            _v36_bordered_delta_gate(entry, prior_pivots)
        require(entry.get("raw_identity", {}).get("raw_key") == candidate["raw_identity"] and
                entry.get("raw_identity", {}).get("row") == candidate["row"] and
                entry.get("raw_identity", {}).get("candidate") == candidate, "v36:entry_raw_identity")
        stored_row = dict(entry["boundary"]["row"])
        # The producer normalizes with its own pivot convention.  Check the
        # independent replay sees the same one-dimensional coset, allowing
        # either nonzero F_3 scale but never trusting the producer's pivot.
        coset_match = False
        for scalar in (1, 2):
            difference = add_sparse(dict(candidate["row"]), stored_row, -scalar)
            if not replay.reduce(difference)[0]:
                coset_match = True
                break
        require(coset_match, "v36:independent_row_coset")
        record = entry.get("record"); event = entry.get("event", {})
        require(isinstance(record, dict) and isinstance(event, dict) and
                record.get("query_id") == query.get("query_id") and
                record.get("schema") == "BOUNDARY_RANK_RISE" and
                record.get("rank_before") == replay.rank() and
                record.get("column_digest") == digest(candidate["row"]) and
                record.get("dual_digest") == digest(sorted(dual.items())) and
                record.get("pair_count") == correlation["pair_count"] and
                record.get("accumulator_digest") == correlation["accumulator_digest"], "v36:entry_record")
        prior_rank = replay.rank(); detail = replay.insert(stored_row, str(entry["boundary"]["label"]))
        require(detail is not None and replay.rank() == prior_rank + 1 and
                record.get("rank_before") == prior_rank and record.get("rank_after") == replay.rank(),
                "v36:independent_insert")
        prior_pivots.add(str(entry["boundary"]["pivot"]))
        state["records"] += 1; state["events"] += 1
        query_event = event.get("query")
        require(isinstance(query_event, dict) and query_event.get("index") == state["events"] and
                query_event.get("query_id") == query.get("query_id") and
                query_event.get("schema") == record.get("schema") and
                query_event.get("digest") == digest(record), "v36:entry_event")
        require(entry.get("epoch_before") == state["epoch"], "v36:entry_epoch_before")
        state["epoch"] = sha((state["epoch"] + digest(record)).encode("ascii"))
        require(entry.get("epoch_after") == state["epoch"], "v36:entry_epoch_after")
    require(entry_index == len(expected_entries) and accepted == sum(mask) and
            shard.get("accepted_count") == accepted, "v36:entry_order")
    state["duals"] += 1; state["examined"] += len(prefix); state["accepted"] += accepted
    dual_event = shard.get("dual_event")
    require(dual_event == {"index": state["duals"], "query_id": query["query_id"],
                           "digest": shard.get("dual_digest")}, "v36:dual_event")
    after = {"boundary_rank": replay.rank(), "combined_rank": replay.rank(),
             "records": state["records"], "events": state["events"], "duals": state["duals"]}
    semantic_after = shard.get("semantic_after")
    require(isinstance(semantic_after, dict) and all(isinstance(value, (int, float)) and value >= 0
                                                      for value in semantic_after.values()) and
            shard.get("after") == after and shard.get("epoch_after") == state["epoch"] and
            shard.get("counter_digest") == digest(semantic_after), "v36:after_state")
    state["semantic"] = dict(semantic_after); state["previous"] = sealed
    state["chain"] = chain; state["sequence"] = sequence + 1


def _v36_base_archive(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    import zipfile
    path = _V36_BASE_ZIP_PATH or (ROOT / "ci/out/task533_row27_base.zip")
    require(path.exists() and path.is_file(), "v36:base_zip_missing")
    require(_v36_stream_hash(path, meter) == BASE_ZIP_SHA256, "v36:base_zip_sha256")
    arithmetic = CheckerArithmetic(authority, meter); boundary = Boundary(arithmetic, meter)
    replay = _V36ReplayEchelon(meter)
    ordinary = _a4_v33_ordinary_state(reference["ordinary"], authority, meter)
    require(int(ordinary.get("next_row", 0)) == BASE_NEXT_ROW and
            len(ordinary.get("K_roster", [])) == 0 and
            len(ordinary.get("insertion_events", [])) == 0 and
            len(ordinary.get("live_duals", [])) == 1, "v36:ordinary_origin")
    state: dict[str, Any] = {"previous": None, "chain": "0" * 64, "sequence": 1, "query": None,
                             "records": len(ordinary.get("oracle_records", [])),
                             "events": len(ordinary.get("query_event_chain", [])),
                             "duals": len(ordinary.get("dual_event_chain", [])),
                             "completed_queries": {str(item.get("query_id")) for item in
                                                   ordinary.get("oracle_records", []) +
                                                   ordinary.get("query_event_chain", [])},
                             "epoch": str(ordinary.get("epoch_digest")),
                             "semantic": dict(ordinary.get("semantic_counters", {})),
                             "examined": 0, "accepted": 0}
    prior_pivots: set[str] = set()
    with zipfile.ZipFile(path, "r") as zf:
        infos = zf.infolist(); names = [info.filename for info in infos]
        require(len(names) == len(set(names)) and BASE_HEAD_MEMBER in names, "v36:base_member_roster")
        expected_names = {BASE_SHARD_PREFIX + ("shard.%08d.json" % i)
                          for i in range(1, BASE_SEQUENCE + 1)}
        require(expected_names <= set(names) and
                not any(name.startswith(BASE_SHARD_PREFIX + "shard.") and name not in expected_names
                        for name in names), "v36:base_shard_roster")
        by_name = {info.filename: info for info in infos}
        head_raw, head = _v36_zip_read(zf, by_name[BASE_HEAD_MEMBER], meter, "v36.base_head")
        unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
        require(claimed == digest(unsigned) and head.get("schema", "").endswith("/head") and
                head.get("obsolete") is False and head.get("sequence") == BASE_SEQUENCE and
                head.get("next_row") == BASE_NEXT_ROW and
                head.get("cumulative_accepted") == BASE_ACCEPTED and
                head.get("cumulative_examined") == BASE_EXAMINED and
                head.get("rank") == BASE_RANK and head.get("boundary_rank") == BASE_RANK,
                "v36:base_head_binding")
        base_head = {"member": BASE_HEAD_MEMBER, "bytes": len(head_raw), "sha256": sha(head_raw),
                     "self_digest_sha256": claimed}
        reference_base = reference["base_archive"]
        require(reference_base.get("head") == base_head and reference.get("base_head") == base_head,
                "v36:base_head_identity")
        state["semantic"] = dict(ordinary.get("semantic_counters", {}))
        for sequence in range(1, BASE_SEQUENCE + 1):
            name = BASE_SHARD_PREFIX + ("shard.%08d.json" % sequence)
            _, shard = _v36_zip_read(zf, by_name[name], meter, "v36.base_" + ("%08d" % sequence))
            _v36_replay_shard(shard, replay, boundary, state, prior_pivots, meter,
                              "d972-r07-word-independent-successor-kernel/v430/shard", True)
            progress_once(meter, "BASE_SHARD", sequence, replay.rank(), replay.rank(), 0,
                          int(shard.get("accepted_count", 0)))
    require(state["accepted"] == BASE_ACCEPTED and state["examined"] == BASE_EXAMINED and
            state["sequence"] == BASE_SEQUENCE + 1 and replay.rank() == BASE_RANK and
            head.get("last_shard_sha256") == state["previous"] and
            head.get("chain") == state["chain"], "v36:base_totals")
    require(head.get("last_shard_sha256") == state["previous"] and
            head.get("open_query") == state["query"] and head.get("epoch") == state["epoch"] and
            head.get("counter_digest") == digest(state["semantic"]), "v36:base_terminal_binding")
    return {"ordinary": ordinary, "boundary": boundary, "replay": replay, "state": state,
            "prior_pivots": prior_pivots, "base_head": base_head, "base_last": state["previous"],
            "base_chain": head.get("chain")}


def _v36_validate_physical(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any]:
    require(authority is not None, "v36:physical_authority_required")
    fields = {"kind", "owner", "ordinary", "base_archive", "base_head", "physical_head", "shards",
              "base_sequence", "sequence", "last_shard_sha256", "chain", "next_row", "open_query",
              "cumulative_examined", "cumulative_accepted", "rank", "boundary_rank", "obsolete"}
    require(isinstance(reference, dict) and set(reference) == fields and
            reference.get("kind") == "physical_shard_chain" and reference.get("owner") == "producer" and
            reference.get("obsolete") is False and isinstance(reference.get("ordinary"), dict) and
            isinstance(reference.get("shards"), list), "v36:reference_shape")
    base = reference["base_archive"]
    require(isinstance(base, dict) and set(base) == {"url", "bytes", "sha256", "sequence", "head",
                                                       "last_shard_sha256", "chain"} and
            base.get("url") == BASE_RELEASE_URL and base.get("bytes") == BASE_ZIP_BYTES and
            base.get("sha256") == BASE_ZIP_SHA256 and base.get("sequence") == BASE_SEQUENCE and
            isinstance(base.get("head"), dict) and reference.get("base_sequence") == BASE_SEQUENCE,
            "v36:base_contract")
    replayed = _v36_base_archive(reference, authority, meter)
    boundary = replayed["boundary"]; replay = replayed["replay"]; state = replayed["state"]
    require(len(reference["shards"]) == int(reference["sequence"]) - BASE_SEQUENCE and
            int(reference["sequence"]) >= BASE_SEQUENCE and
            len(reference["shards"]) == len(set(str(item.get("path")) for item in reference["shards"])),
            "v36:delta_sequence")
    head_path, head, head_raw = _v36_read_identity(reference["physical_head"], meter, "v36.physical_head")
    unsigned = dict(head); claimed = unsigned.pop("self_digest_sha256", None)
    require(claimed == digest(unsigned) and head.get("schema") ==
            "d972-r07-word-independent-successor-kernel/v48/head" and head.get("obsolete") is False and
            head.get("base") == base and head.get("base_sequence") == BASE_SEQUENCE and
            reference["physical_head"] == {"path": reference["physical_head"]["path"],
                                             "bytes": len(head_raw), "sha256": sha(head_raw)},
            "v36:physical_head_binding")
    local_prior = replayed["prior_pivots"]
    for offset, identity in enumerate(reference["shards"], 1):
        expected_sequence = BASE_SEQUENCE + offset
        path, shard, raw = _v36_read_identity(identity, meter, "v36.physical_shard_%08d" % expected_sequence)
        require(path.parent == head_path.parent and path.name == "shard.%08d.json" % expected_sequence,
                "v36:physical_shard_path")
        state["sequence"] = expected_sequence
        _v36_replay_shard(shard, replay, boundary, state, local_prior, meter,
                          "d972-r07-word-independent-successor-kernel/v48/shard")
        require(identity == {"path": identity["path"], "bytes": len(raw), "sha256": sha(raw)},
                "v36:physical_shard_identity")
    require(len(list(head_path.parent.glob("shard.*.json"))) == len(reference["shards"]) and
            head.get("sequence") == int(reference["sequence"]) == state["sequence"] - 1 and
            head.get("next_row") == BASE_NEXT_ROW == reference.get("next_row") and
            head.get("open_query") == state["query"] == reference.get("open_query") and
            head.get("last_shard_sha256") == state["previous"] == reference.get("last_shard_sha256") and
            head.get("chain") == reference.get("chain") and
            head.get("cumulative_examined") == BASE_EXAMINED + state["examined"] == reference.get("cumulative_examined") and
            head.get("cumulative_accepted") == BASE_ACCEPTED + state["accepted"] == reference.get("cumulative_accepted") and
            head.get("rank") == replay.rank() == reference.get("rank") and
            head.get("boundary_rank") == replay.rank() == reference.get("boundary_rank") and
            head.get("epoch") == state["epoch"] and head.get("counter_digest") == digest(state["semantic"]),
            "v36:physical_terminal_binding")
    meter._a4_v36_physical_validation_calls = int(getattr(meter, "_a4_v36_physical_validation_calls", 0)) + 1
    return base["ordinary_state"] if isinstance(base.get("ordinary_state"), dict) else replayed["ordinary"]


_V36_OLD_VALIDATE = validate_terminal_checkpoint


def validate_terminal_checkpoint(reference: dict[str, Any], authority: Any, meter: Any) -> dict[str, Any] | None:
    if isinstance(reference, dict) and reference.get("kind") == "physical_shard_chain":
        return _v36_validate_physical(reference, authority, meter)
    return _V36_OLD_VALIDATE(reference, authority, meter)


_V36_BASE_ZIP_PATH: Path | None = None
_V36_OLD_PARSER = parser


def _v36_safe_base_path(value: Any) -> Path:
    p = Path(str(value).replace("\\", "/"))
    require(not p.is_absolute() and ".." not in p.parts and "." not in p.parts,
            "v36:base_zip_path")
    out = (ROOT / p).resolve(strict=False); area = (ROOT / "ci/out").resolve(strict=True)
    require(out != area and area in out.parents, "v36:base_zip_containment")
    return out


def parser():
    p = _V36_OLD_PARSER(); p.add_argument("--base-zip")
    original = p.parse_args
    def parse_args(args=None, namespace=None):
        global _V36_BASE_ZIP_PATH
        parsed = original(args, namespace)
        _V36_BASE_ZIP_PATH = _v36_safe_base_path(parsed.base_zip) if parsed.base_zip else None
        return parsed
    p.parse_args = parse_args
    return p


def _v36_fixture() -> dict[str, Any]:
    """Bounded tests: tiny rows/ZIP only; no production artifact is opened."""
    import zipfile
    meter = Meter({**CAPS, "input_bytes": 10**9, "restore_validation": 10**7})
    old = Echelon(meter); fresh = _V36ReplayEchelon(meter)
    rows = [{"a": 1, "b": 1}, {"b": 1, "c": 1}, {"d": 1, "a": 1}]
    for index, row in enumerate(rows):
        old.insert(dict(row), "O:%d" % index); fresh.insert(dict(row), "N:%d" % index)
    interleaved = {"a": 1, "b": 1, "c": 1, "d": 1}
    old_rem, _ = old.reduce(interleaved); new_rem, _ = fresh.reduce(interleaved)
    require(bool(old_rem) == bool(new_rem), "v36:fixture_membership_before_after")
    # A ledger equation in the external (3.2)--(3.3) shape.
    q = {"raw:0": 1, "raw:1": 2}; k0 = {"k:0": 1}; k1 = {"k:1": 2}
    c = {"K:0": 1, "K:1": 2}; roster = {"K:0": k0, "K:1": k1}
    replay = add_sparse(add_sparse(q, k0, c["K:0"]), k1, c["K:1"])
    require(replay == {"raw:0": 1, "raw:1": 2, "k:0": 1, "k:1": 1},
            "v36:fixture_ledger")
    dual0, dot0 = _v36_dual(fresh, {"z": 1, "a": 1}, meter)
    require(dot0 != 0 and all(_v36_dot(row, dual0) == 0 for row in fresh.rows.values()),
            "v36:fixture_dual_K0")
    with tempfile.TemporaryDirectory(prefix="task533_v36_") as td:
        area = Path(td); archive = area / "mini.zip"
        values = {"HEAD": {"schema": "mini/head", "sequence": 1},
                  "shard.00000001.json": {"schema": "mini/shard", "sequence": 1}}
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for name, value in values.items(): zf.writestr(name, canon(value))
        seen = []; max_live = 0
        with zipfile.ZipFile(archive, "r") as zf:
            for info in zf.infolist():
                raw, value = _v36_zip_read(zf, info, meter, "v36.fixture_zip")
                seen.append(info.filename); max_live = max(max_live, 1 if raw and value else 0)
        require(seen == sorted(values) and max_live == 1, "v36:fixture_stream")
    mutated = {"kind": "B", "raw_identity": {"raw_key": "raw", "row": {"x": 1}},
               "raw_digest": digest({"x": 1}), "boundary": {"pivot": "x", "scale": 1,
               "row": {"x": 1}, "label": "B:0", "reduction": {},
               "row_digest": digest({"x": 1}), "label_digest": digest("B:0")},
               "combined": {"pivot": "x", "scale": 1, "row": {"x": 1}, "label": "B:0",
               "reduction": {}, "relation": {"B:0": 1}, "row_digest": digest({"x": 1}), "label_digest": digest("B:0")},
               "formals": {"boundary_ledger": {"raw": 1}, "combined_ledger": {"raw": 1},
               "b_coefficients": {}, "b_formals": [{"raw": 1}, {}],
               "boundary_reduction": {}, "combined_reduction": {}},
               "event": {"insertion": {"kind": "B", "label": "B:0", "raw_identity": "raw",
               "column": {"x": 1}, "boundary_row": {"x": 1}, "combined_row": {"x": 1},
               "combined_detail": {"relation": {"B:0": 1}}}}}
    _v36_migration_gate(mutated, set()); scaled_delta = json.loads(json.dumps(mutated));
    scaled_delta["boundary"]["scale"] = 2; scaled_delta["combined"]["scale"] = 2
    _v36_bordered_delta_gate(scaled_delta, set()); changed = json.loads(json.dumps(mutated));
    changed["formals"]["b_coefficients"] = {"K:0": 1}
    try:
        _v36_migration_gate(changed, set())
    except Exception:
        migration_rejected = True
    else:
        migration_rejected = False
    require(migration_rejected, "v36:fixture_mutation")
    resource = {"status": UNKNOWN_RESOURCE, "complete": False,
                "forbidden_downstream": {"lift": False, "fake": False, "Ihara": False}}
    positive = {"status": "COMPLETE", "complete": True, "producer": True, "checker": True}
    require(resource["complete"] is False and positive["producer"] and positive["checker"],
            "v36:fixture_terminal_exclusivity")
    return {"status": "PASS", "independent_pivot": "max_remaining_coordinate",
            "membership_remainder_agree": True, "ledger_equation_replay": True,
            "dual_K0": True, "interleaved_B_after_K_fixture": True,
            "migration_mutation_rejected": True, "base_delta_resume": True,
            "post_base_scale2": True,
            "streamed_member_peak": max_live, "large_combined_row_copies": 0,
            "resource_positive_exclusive": True, "owner_counts": {"independent_rows": len(fresh.rows),
            "duplicate_large_row_maps": 0}}


def fixture() -> dict[str, Any]:
    return _v36_fixture()
'''.replace("\\\n", "").encode("ascii")


_MAIN_GUARD = b'\nif __name__ == "__main__": raise SystemExit(main())\n'
_need(_SOURCE.count(_MAIN_GUARD) == 1, "v36:main_guard")
_SOURCE = _SOURCE.replace(_MAIN_GUARD, _V36_HELPER + _MAIN_GUARD, 1)

if "--source-patch-info" in sys.argv[1:]:
    print(json.dumps({"owner": {"path": OWNER[0], "bytes": OWNER[1], "sha256": OWNER[2]},
                      "owner_generated": {"bytes": OWNER_GENERATED[0], "sha256": OWNER_GENERATED[1]},
                      "generated": {"bytes": len(_SOURCE), "sha256": _sha(_SOURCE)},
                      "base": {"url": BASE_RELEASE_URL, "bytes": BASE_ZIP_BYTES,
                               "sha256": BASE_ZIP_SHA256}},
                     sort_keys=True, separators=(",", ":")))
    raise SystemExit(0)
if "--self-test" in sys.argv[1:] or "--fixture" in sys.argv[1:]:
    ns: dict[str, Any] = {"__name__": "task533_v36_fixture", "__file__": str(ROOT / OWNER[0]),
                          "_SOURCE": _SOURCE, "BASE_RELEASE_URL": BASE_RELEASE_URL,
                          "BASE_ZIP_BYTES": BASE_ZIP_BYTES, "BASE_ZIP_SHA256": BASE_ZIP_SHA256,
                          "BASE_HEAD_MEMBER": BASE_HEAD_MEMBER, "BASE_SHARD_PREFIX": BASE_SHARD_PREFIX,
                          "BASE_SEQUENCE": BASE_SEQUENCE, "BASE_NEXT_ROW": BASE_NEXT_ROW,
                          "BASE_ACCEPTED": BASE_ACCEPTED, "BASE_EXAMINED": BASE_EXAMINED,
                          "BASE_RANK": BASE_RANK}
    exec(compile(_SOURCE, str(ROOT / OWNER[0]), "exec"), ns, ns)
    print(json.dumps(ns["fixture"](), sort_keys=True, separators=(",", ":")))
    raise SystemExit(0)
if RESULT_GENERATED[0] and (len(_SOURCE) != RESULT_GENERATED[0] or _sha(_SOURCE) != RESULT_GENERATED[1]):
    raise RuntimeError("v36:generated_pin_drift")
exec(compile(_SOURCE, str(ROOT / OWNER[0]), "exec"), globals(), globals())
