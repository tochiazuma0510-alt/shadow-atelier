#!/usr/bin/env python3
"""Helper-nonshared checker for task194's sharded complete correlations."""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import math
from pathlib import Path
from typing import Any, Sequence


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-u0v0-boundary-preimage-sharded/v3"
SELFTEST_SCHEMA = "d972-r07-u0v0-boundary-preimage-sharded-selftest/v3"
COMMON = "R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3"
UNKNOWN_RESOURCE, UNKNOWN_INPUT = "UNKNOWN_RESOURCE", "UNKNOWN_INPUT"
V2_SOURCE_PINS = {
    "producer": ("search/d972_r07_u0v0_boundary_preimage_batch_v2.py", 93042,
                 "dc258cae05b909df07458e80aa41ae0d7d7dbea44c43bd291980de9e10856830"),
    "checker": ("crosscheck/check_d972_r07_u0v0_boundary_preimage_batch_v2.py", 68826,
                "f0823119e1ab69bc2cb58b88f134eef72b169f82c9ce118bea1507036f76a07d"),
    "driver": ("search/d972_r07_u0v0_boundary_preimage_batch_gha_driver_v2.g", 9041,
               "5b1289ab44cc0d35fb7a998530044b58ae966d3be3d9ade7e94b3182fd92b481"),
    "fixture": ("search/certs/d972_r07_u0v0_boundary_preimage_batch_selftest_v2_20260827.json", 1396,
                "fe5e2adbb35d7594ea3ddebff654772a906236067623ac0d5f34bc5ad3e73b34"),
}
ALLOWED_RESOURCE_CAPS = {
    "task175_reconstruction": {"wall_seconds", "rss_bytes"},
    "fine_deletion": {"wall_seconds", "rss_bytes"},
    "Q0_positive_shortlex_section": {"wall_seconds", "rss_bytes"},
    "Q0_discovery": {"wall_seconds", "rss_bytes"},
    "A_L_membership_scan": {"wall_seconds", "rss_bytes"},
    "L_subgroup_closure": {"wall_seconds", "rss_bytes"},
    "typed_singleton_equality": {"wall_seconds", "rss_bytes"},
    "runtime_reconstruction": {"wall_seconds", "rss_bytes"},
    "complete_boundary_correlation": {"wall_seconds", "rss_bytes", "boundary_pairs", "oracle_rounds"},
    "boundary_echelon": {"wall_seconds", "rss_bytes", "retained_columns"},
    "checkpoint_serialization": {"checkpoint_bytes"},
}
INITIAL_RESOURCE_PHASES = {
    "task175_reconstruction", "fine_deletion", "Q0_positive_shortlex_section",
    "Q0_discovery", "A_L_membership_scan", "L_subgroup_closure",
    "typed_singleton_equality", "runtime_reconstruction",
    "complete_boundary_correlation", "boundary_echelon", "checkpoint_serialization",
}
ALLOWED_INPUT_PREFIXES = ("pin:", "v1 loader", "task179:")


def require(ok: bool, message: str) -> None:
    if not ok:
        raise RuntimeError(message)


def canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def seal(value: dict[str, Any]) -> dict[str, Any]:
    out = dict(value)
    out.pop("self_digest", None)
    out["self_digest"] = digest(out)
    return out


def authenticate(table: dict[str, tuple[str, int, str]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for name, (relative, size, expected) in table.items():
        path = ROOT / relative
        raw = path.read_bytes() if path.is_file() else b""
        require(len(raw) == size and hashlib.sha256(raw).hexdigest() == expected,
                "pin:" + relative)
        result[name] = {"path": relative, "bytes": size, "sha256": expected}
    return result


def load_task191_checker() -> tuple[Any, dict[str, Any]]:
    identity = authenticate(V2_SOURCE_PINS)
    path = ROOT / V2_SOURCE_PINS["checker"][0]
    spec = importlib.util.spec_from_file_location("task191_v2_independent_checker", path)
    require(spec is not None and spec.loader is not None, "task191 checker loader")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    # The v2 checker is used only as the authenticated arithmetic/runtime
    # bridge.  No v2 producer, sharding, ordinal, or sparse-map helper is used.
    module.auth(module.V1_PINS)
    module.auth(module.TASK179_PINS)
    return module, identity


def load_arithmetic(checker: Any) -> Any:
    arithmetic = checker.load_task179_checker()
    return arithmetic


def expected_pins(checker: Any) -> dict[str, Any]:
    return checker.expected_pins()


def add_scaled(target: dict[bytes, int], source: dict[bytes, int], scalar: int) -> None:
    for key, value in source.items():
        residue = (target.get(key, 0) + int(scalar) * int(value)) % 3
        if residue:
            target[key] = residue
        else:
            target.pop(key, None)


class Space:
    """Independent serial echelon and ancestry implementation."""
    def __init__(self) -> None:
        self.pivots: list[bytes] = []
        self.rows: dict[bytes, dict[bytes, int]] = {}
        self.origins: dict[bytes, dict[int, int]] = {}

    @staticmethod
    def combine(left: dict[int, int], right: dict[int, int], scalar: int) -> None:
        for key, value in right.items():
            residue = (left.get(key, 0) + scalar * value) % 3
            if residue:
                left[key] = residue
            else:
                left.pop(key, None)

    def reduce(self, source: dict[bytes, int]) -> tuple[dict[bytes, int], dict[int, int]]:
        row = dict(source); coefficients: dict[int, int] = {}
        for pivot in self.pivots:
            value = row.get(pivot, 0)
            if value:
                add_scaled(row, self.rows[pivot], -value)
                self.combine(coefficients, self.origins[pivot], value)
        return row, coefficients

    def add(self, source: dict[bytes, int], number: int) -> tuple[bytes, dict[int, int]]:
        row = dict(source); origin = {number: 1}
        for pivot in self.pivots:
            value = row.get(pivot, 0)
            if value:
                add_scaled(row, self.rows[pivot], -value)
                self.combine(origin, self.origins[pivot], -value)
        require(row, "dependent row submitted as retained")
        pivot = min(row); scale = 1 if row[pivot] == 1 else 2
        self.rows[pivot] = {key: scale * value % 3 for key, value in row.items()
                            if scale * value % 3}
        self.origins[pivot] = {key: scale * value % 3 for key, value in origin.items()
                               if scale * value % 3}
        require(pivot not in self.pivots, "pivot collision")
        self.pivots.append(pivot)
        return pivot, self.origins[pivot]

    def dual(self, target: dict[bytes, int]) -> dict[bytes, int]:
        remainder, _ = self.reduce(target)
        require(remainder, "dual after target membership")
        functional = {min(remainder): 1}
        for pivot in reversed(self.pivots):
            value = -sum(coefficient * functional.get(key, 0)
                         for key, coefficient in self.rows[pivot].items()
                         if key != pivot) % 3
            if value:
                functional[pivot] = value
            else:
                functional.pop(pivot, None)
        require(all(sum(functional.get(key, 0) * value for key, value in self.rows[pivot].items()) % 3 == 0
                    for pivot in self.pivots), "dual annihilation")
        require(sum(functional.get(key, 0) * value for key, value in target.items()) % 3 != 0,
                "dual target pairing")
        return functional


def public(row: dict[bytes, int]) -> list[list[Any]]:
    return [[key.hex(), int(row[key]) % 3] for key in sorted(row) if int(row[key]) % 3]


def pair(functional: dict[bytes, int], row: dict[bytes, int]) -> int:
    return sum(int(value) * int(row.get(key, 0)) for key, value in functional.items()) % 3


def key_text(key: tuple[int, bytes, int]) -> str:
    return f"{int(key[0])}:{bytes(key[1]).hex()}:{int(key[2])}"


def parse_key_text(value: str) -> tuple[int, bytes, int]:
    parts = value.split(":")
    require(len(parts) == 3, "typed certificate key")
    return int(parts[0]), bytes.fromhex(parts[1]), int(parts[2])


def pair_universe(c: Any, runtime: dict[str, Any], dual: dict[bytes, int]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    support: list[dict[str, Any]] = []
    for row_key, coefficient in dual.items():
        if row_key[:1] != b"R" or int(coefficient) % 3 == 0:
            continue
        block, component, blob = c.decode_row_key(row_key)
        support.append({"block": int(block), "component": int(component),
                        "support_blob": bytes(blob), "coefficient": int(coefficient) % 3,
                        "g": c.parse_element(bytes(blob), int(block))})
    support.sort(key=lambda x: (x["block"], x["component"], x["support_blob"], x["coefficient"]))
    for ordinal, item in enumerate(support):
        item["support_ordinal"] = ordinal
    occurrences: list[dict[str, Any]] = []
    # Preserve each source occurrence's literal ordinal before sorting.  The
    # ordinal is part of the canonical roster identity, so it must never be
    # assigned after h_blob/base_coefficient ordering has already changed the
    # repeated-occurrence sequence.
    occurrence_ordinals: dict[tuple[int, int, int], int] = {}
    for original, item in enumerate(c.occurrences(c, runtime)):
        h = item["h"]; h_blob = bytes(c.element_blob(h))
        group = (int(item["block"]), int(item["component"]), int(item["relator_index"]))
        occurrence_ordinal = occurrence_ordinals.get(group, 0)
        occurrence_ordinals[group] = occurrence_ordinal + 1
        occurrences.append({"block": int(item["block"]), "component": int(item["component"]),
                            "relator_index": int(item["relator_index"]), "h_blob": h_blob,
                            "base_coefficient": int(item["base_coefficient"]) % 3,
                            "h": h, "h_inv": item["h_inv"],
                            "occurrence_ordinal": occurrence_ordinal,
                            "original_ordinal": original})
    occurrences.sort(key=lambda x: (x["block"], x["component"], x["relator_index"],
                                    x["occurrence_ordinal"], x["h_blob"],
                                    x["base_coefficient"]))
    pairs: list[dict[str, Any]] = []
    for support_item in support:
        for occurrence in occurrences:
            if (support_item["block"], support_item["component"]) != (occurrence["block"], occurrence["component"]):
                continue
            pairs.append({"block": support_item["block"], "component": support_item["component"],
                          "support_ordinal": support_item["support_ordinal"],
                          "support_blob": support_item["support_blob"],
                          "lambda_coefficient": support_item["coefficient"],
                          "relator_index": occurrence["relator_index"],
                          "occurrence_ordinal": occurrence["occurrence_ordinal"],
                          "h_blob": occurrence["h_blob"], "base_coefficient": occurrence["base_coefficient"],
                          "g": support_item["g"], "h": occurrence["h"], "h_inv": occurrence["h_inv"]})
    pairs.sort(key=lambda x: (x["block"], x["component"], x["support_ordinal"],
                              x["relator_index"], x["occurrence_ordinal"]))
    for ordinal, item in enumerate(pairs):
        item["ordinal"] = ordinal
    public_pairs = [{"ordinal": item["ordinal"], "block": item["block"], "component": item["component"],
                     "support_ordinal": item["support_ordinal"], "support_blob": item["support_blob"].hex(),
                     "lambda_coefficient": item["lambda_coefficient"], "relator_index": item["relator_index"],
                     "occurrence_ordinal": item["occurrence_ordinal"], "h_blob": item["h_blob"].hex(),
                     "base_coefficient": item["base_coefficient"]} for item in pairs]
    public_support = [{"block": x["block"], "component": x["component"],
                       "support_ordinal": x["support_ordinal"], "support_blob": x["support_blob"].hex(),
                       "coefficient": x["coefficient"]} for x in support]
    public_occurrences = [{"block": x["block"], "component": x["component"],
                           "relator_index": x["relator_index"], "occurrence_ordinal": x["occurrence_ordinal"],
                           "h_blob": x["h_blob"].hex(), "base_coefficient": x["base_coefficient"]}
                          for x in occurrences]
    return pairs, {"support": public_support, "occurrences": public_occurrences,
                   "support_digest": digest(public_support), "occurrence_digest": digest(public_occurrences),
                   "pair_universe_digest": digest(public_pairs), "pair_count": len(pairs)}


def compute_indices(c: Any, runtime: dict[str, Any], pairs: list[dict[str, Any]],
                    indices: Sequence[int]) -> tuple[dict[str, int], set[str], int]:
    partial: dict[str, int] = {}; touched: set[str] = set(); cancellations = 0; groups: dict[int, Any] = {}
    for ordinal in indices:
        item = pairs[int(ordinal)]; block = int(item["block"])
        if block not in groups:
            groups[block] = runtime["e3"] if block in (1, 2) else runtime["e4"]
        group = groups[block]; translation = group.mul(item["g"], item["h_inv"])
        require(group.mul(translation, item["h"]) == item["g"], "translation t*h=g")
        typed = (block, bytes(c.element_blob(translation)), int(item["relator_index"]))
        text_key = key_text(typed); touched.add(text_key)
        old = partial.get(text_key, 0); new = (old + int(item["lambda_coefficient"]) * int(item["base_coefficient"])) % 3
        if old and not new:
            cancellations += 1
        if new:
            partial[text_key] = new
        else:
            partial.pop(text_key, None)
    return partial, touched, cancellations


def parse_partial(entries: Any) -> dict[str, int]:
    require(type(entries) is list, "partial map schema")
    result: dict[str, int] = {}; previous: str | None = None
    for entry in entries:
        require(type(entry) is list and len(entry) == 2 and type(entry[0]) is str and
                type(entry[1]) is int and not isinstance(entry[1], bool) and entry[1] in (1, 2),
                "partial map entry")
        if previous is not None:
            require(previous < entry[0], "partial map order")
        previous = entry[0]; parse_key_text(entry[0]); result[entry[0]] = entry[1]
    return result


def merge_maps(parts: Sequence[dict[str, int]]) -> tuple[dict[str, int], int]:
    merged: dict[str, int] = {}; cancellations = 0
    for part in parts:
        for key in sorted(part):
            old = merged.get(key, 0); new = (old + part[key]) % 3
            if old and not new:
                cancellations += 1
            if new:
                merged[key] = new
            else:
                merged.pop(key, None)
    return merged, cancellations


def verify_correlation(c: Any, runtime: dict[str, Any], dual: dict[bytes, int],
                       correlation: dict[str, Any]) -> dict[str, Any]:
    pairs, metadata = pair_universe(c, runtime, dual); certificate = correlation.get("sharding")
    require(type(certificate) is dict and type(certificate.get("workers")) is int and
            not isinstance(certificate.get("workers"), bool) and
            1 <= certificate.get("workers", 0) <= 4 and
            certificate.get("partition_rule") == "ordinal_mod_workers" and
            certificate.get("pair_count") == len(pairs) and
            certificate.get("source_identity") == authenticate(V2_SOURCE_PINS) and
            certificate.get("dual") == public(dual) and certificate.get("dual_sha256") == digest(public(dual)) and
            certificate.get("support") == metadata["support"] and certificate.get("support_digest") == metadata["support_digest"] and
            certificate.get("occurrences") == metadata["occurrences"] and certificate.get("occurrence_digest") == metadata["occurrence_digest"] and
            certificate.get("pair_universe_digest") == metadata["pair_universe_digest"], "correlation certificate input")
    workers = int(certificate["workers"]); manifests = certificate.get("shards")
    require(type(manifests) is list and len(manifests) == workers, "correlation shard count")
    shard_parts: list[dict[str, int]] = []; touched_union: set[str] = set(); local_cancellations = 0; seen: set[int] = set()
    for manifest in manifests:
        body = dict(manifest); claimed = body.pop("self_digest", None)
        require(type(claimed) is str and claimed == digest(body), "worker manifest seal")
        index = manifest.get("worker_index")
        require(type(index) is int and not isinstance(index, bool) and 0 <= index < workers and index not in seen,
                "worker manifest index")
        seen.add(index); indices = list(range(index, len(pairs), workers))
        elapsed = manifest.get("elapsed_seconds")
        worker_rss = manifest.get("worker_rss_bytes")
        worker_rate = manifest.get("pair_rate_pairs_per_second")
        require(manifest.get("schema") == COMMON + "/worker-manifest" and manifest.get("status") == "OK" and
                manifest.get("source_identity") == authenticate(V2_SOURCE_PINS) and
                manifest.get("dual") == public(dual) and manifest.get("dual_sha256") == digest(public(dual)) and
                manifest.get("support_digest") == metadata["support_digest"] and
                manifest.get("occurrence_digest") == metadata["occurrence_digest"] and
                manifest.get("pair_universe_digest") == metadata["pair_universe_digest"] and
                manifest.get("worker_count") == workers and manifest.get("partition_rule") == "ordinal_mod_workers" and
                manifest.get("pair_count") == len(pairs) and manifest.get("ordinal_first") == (indices[0] if indices else None) and
                manifest.get("ordinal_last") == (indices[-1] if indices else None) and
                manifest.get("ordinal_count") == len(indices) and manifest.get("consumed_pairs") == len(indices) and
                isinstance(elapsed, (int, float)) and not isinstance(elapsed, bool) and
                math.isfinite(float(elapsed)) and elapsed >= 0.0 and
                type(worker_rss) is int and not isinstance(worker_rss, bool) and worker_rss >= 0 and
                isinstance(worker_rate, (int, float)) and not isinstance(worker_rate, bool) and
                math.isfinite(float(worker_rate)) and
                worker_rate == (len(indices) / elapsed if elapsed > 0.0 else 0.0) and
                manifest.get("worker_exit_status") == 0 and
                manifest.get("resource_counters") == {"pairs": len(indices),
                    "partial_entries": len(parse_partial(manifest.get("partial_map"))),
                    "local_cancellations": int(manifest.get("local_cancellations", -1)),
                    "elapsed_seconds": elapsed, "rss_bytes": worker_rss},
                "worker common input")
        partial, touched, local_cancel = compute_indices(c, runtime, pairs, indices)
        require(parse_partial(manifest.get("partial_map")) == partial and
                manifest.get("touched_keys") == sorted(touched) and
                manifest.get("local_cancellations") == local_cancel, "worker arithmetic replay")
        shard_parts.append(partial); touched_union.update(touched); local_cancellations += local_cancel
    require(seen == set(range(workers)), "worker coverage")
    merged, cross_cancellations = merge_maps(shard_parts)
    merged_public = [[key, int(merged[key])] for key in sorted(merged)]
    counts = {"total_pairs": len(pairs), "merged_keys": len(touched_union),
              "local_cancellations": local_cancellations,
              "cross_shard_cancellations": cross_cancellations,
              "global_zero_keys": len(touched_union - set(merged)), "active_keys": len(merged)}
    require(certificate.get("merged_map") == merged_public and
            certificate.get("merged_map_sha256") == digest(merged_public) and
            certificate.get("counts") == counts, "producer merge replay")
    # Independent checker partition: contiguous half-open intervals, never the
    # producer's residue classes.
    interval_parts: list[dict[str, int]] = []
    for index in range(workers):
        start = len(pairs) * index // workers; stop = len(pairs) * (index + 1) // workers
        interval_parts.append(compute_indices(c, runtime, pairs, range(start, stop))[0])
    interval_merged, _ = merge_maps(interval_parts)
    require(interval_merged == merged, "contiguous checker merge")
    expected_active = [[block, blob.hex(), relator] for block, blob, relator in
                       sorted((parse_key_text(key) for key in merged))]
    require(correlation.get("complete") is True and correlation.get("sampled") is False and
            correlation.get("scanned_occurrences") == len(pairs) and correlation.get("contributors") == {} and
            correlation.get("accumulated") == {key: int(merged[key]) for key in sorted(merged)} and
            correlation.get("active") == expected_active, "complete merged correlation")
    return {"pairs": pairs, "metadata": metadata, "merged": merged,
            "counts": counts, "workers": workers}


def checkpoint_identity(value: Any) -> None:
    require(type(value) is dict and set(value) == {"path", "status", "bytes", "sha256"}, "checkpoint identity")
    path, status, size, sha = value["path"], value["status"], value["bytes"], value["sha256"]
    require((path is None or type(path) is str) and status in ("PRESENT", "ABSENT") and
            type(size) is int and not isinstance(size, bool) and size >= 0, "checkpoint identity types")
    if status == "ABSENT":
        require(size == 0 and sha is None and (path is None or not (Path(path) if Path(path).is_absolute() else ROOT / Path(path)).is_file()), "absent checkpoint")
        return
    require(type(path) is str and bool(path) and type(sha) is str and len(sha) == 64,
            "present checkpoint identity")
    candidate = Path(path) if Path(path).is_absolute() else ROOT / Path(path)
    require(candidate.is_file(), "present checkpoint missing")
    raw = candidate.read_bytes(); require(len(raw) == size and hashlib.sha256(raw).hexdigest() == sha, "checkpoint digest")


def validate_checkpoint(receipt: dict[str, Any]) -> None:
    identity = receipt.get("checkpoint_identity"); checkpoint_identity(identity)
    require(identity["status"] == "PRESENT", "PASS checkpoint required")
    candidate = Path(identity["path"]) if Path(identity["path"]).is_absolute() else ROOT / Path(identity["path"])
    raw = candidate.read_bytes(); checkpoint = json.loads(raw.decode("ascii")); body = dict(checkpoint); claimed = body.pop("self_digest", None)
    required_keys = {"schema", "input_identity", "columns", "batch_records", "correlations",
                     "rank_transitions", "unresolved", "active_suffix", "pending_batch",
                     "target_progress", "stats", "target_reconsideration_log", "self_digest"}
    require(type(checkpoint) is dict and set(checkpoint) == required_keys and
            raw == canonical(checkpoint) + b"\n" and type(claimed) is str and claimed == digest(body) and checkpoint.get("schema") == SCHEMA + "/checkpoint" and
            checkpoint.get("input_identity") == receipt.get("pins") and checkpoint.get("columns") == receipt.get("columns") and
            checkpoint.get("batch_records") == receipt.get("batch_records") and checkpoint.get("correlations") == receipt.get("correlations") and
            checkpoint.get("rank_transitions") == receipt.get("rank_transitions") and
            checkpoint.get("target_reconsideration_log") == receipt.get("target_reconsideration_log") and
            checkpoint.get("stats") == receipt.get("batch_stats") and checkpoint.get("unresolved") == [] and
            checkpoint.get("active_suffix") == [] and checkpoint.get("pending_batch") is None and
            checkpoint.get("target_progress") == receipt.get("targets"), "checkpoint receipt binding")


def _target_materialization(c: Any, runtime: dict[str, Any],
                            words: dict[str, Sequence[int]]) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    targets: dict[str, Any] = {}
    for label in ("u0", "v0"):
        word = list(words[label]); raw, replay = c.direct_correction(runtime, [], word)
        raw = {key: value for key, value in raw.items() if not key.startswith(b"E")}
        target: dict[bytes, int] = {}; add_scaled(target, raw, -1)
        integer = exponent(word)
        require(integer[0] % 18 == 0 and integer[1] % 18 == 0,
                label + " checkpoint exponent divisibility")
        targets[label] = {
            "word": word, "integer_exponent": list(integer),
            "normalized_residue": [integer[0] // 18 % 3, integer[1] // 18 % 3],
            "A": public(raw), "A_sha256": digest(public(raw)),
            "target": public(target), "target_sha256": digest(public(target)),
            "direct_replay": replay, "target_row": target, "decision": None,
            "chain": [], "terminal_dual": None,
        }
    return targets, c.occurrences(c, runtime)


def _target_progress(targets: dict[str, Any]) -> dict[str, Any]:
    return {label: {key: value for key, value in item.items() if key != "target_row"}
            for label, item in targets.items()}


def _validate_present_resource_checkpoint(receipt: dict[str, Any], task191: Any,
                                          source_identity: dict[str, Any]) -> None:
    """Independently replay a PRESENT UNKNOWN_RESOURCE checkpoint."""
    identity = receipt["checkpoint_identity"]
    checkpoint_identity(identity)
    require(receipt.get("checkpoint_state") == "RESUMABLE" and identity["status"] == "PRESENT",
            "resource checkpoint must be resumable and present")
    candidate = Path(identity["path"]) if Path(identity["path"]).is_absolute() else ROOT / Path(identity["path"])
    raw = candidate.read_bytes()
    checkpoint = json.loads(raw.decode("ascii"))
    required = {"schema", "input_identity", "columns", "batch_records", "correlations",
                "rank_transitions", "unresolved", "active_suffix", "pending_batch",
                "target_progress", "stats", "target_reconsideration_log", "self_digest"}
    require(type(checkpoint) is dict and set(checkpoint) == required and
            checkpoint.get("schema") == SCHEMA + "/checkpoint" and
            checkpoint.get("input_identity") == receipt.get("pins"),
            "resource checkpoint envelope")
    body = dict(checkpoint); claimed = body.pop("self_digest", None)
    require(raw == canonical(checkpoint) + b"\n" and type(claimed) is str and
            claimed == digest(body), "resource checkpoint seal")
    resource = receipt.get("resource"); require(type(resource) is dict, "resource checkpoint meter")
    limits = resource.get("limits"); counters = resource.get("counters")
    require(type(limits) is dict and type(counters) is dict, "resource checkpoint cap schema")
    stats = checkpoint.get("stats")
    required_stats = {"complete_correlation_rounds", "support_occurrence_pairs_total", "pairs_per_round",
                      "active_total", "retained_total", "dependent_total", "cache_hits", "cache_misses",
                      "rank_gains", "target_reconsiderations"}
    require(type(stats) is dict and set(stats) == required_stats, "resource checkpoint stats schema")
    for name in ("complete_correlation_rounds", "support_occurrence_pairs_total", "active_total",
                 "retained_total", "dependent_total", "cache_hits", "cache_misses",
                 "target_reconsiderations"):
        require(type(stats.get(name)) is int and not isinstance(stats.get(name), bool) and
                stats[name] >= 0, "resource checkpoint statistic type")
    require(type(stats["pairs_per_round"]) is list and
            all(type(value) is int and not isinstance(value, bool) and value >= 0
                for value in stats["pairs_per_round"]) and
            type(stats["rank_gains"]) is list and
            all(type(value) is int and not isinstance(value, bool) and value >= 0
                for value in stats["rank_gains"]),
            "resource checkpoint statistic vectors")
    validate_resource_global_meter(receipt, identity, stats)
    for field in ("complete_correlation_rounds", "support_occurrence_pairs_total", "retained_total"):
        value = stats.get(field); cap = {"complete_correlation_rounds": "oracle_rounds",
            "support_occurrence_pairs_total": "boundary_pairs", "retained_total": "retained_columns"}[field]
        require(type(value) is int and not isinstance(value, bool) and value >= 0 and
                isinstance(limits.get(cap), (int, float)) and not isinstance(limits.get(cap), bool) and
                value <= limits[cap] and isinstance(counters.get(cap), (int, float)) and
                not isinstance(counters.get(cap), bool) and counters[cap] >= value,
                "resource checkpoint cap binding")
    require(counters.get("checkpoint_bytes") == identity["bytes"],
            "resource checkpoint byte binding")

    c = load_arithmetic(task191); runtime = c.independent_runtime(); words = c.words(runtime)
    targets, occurrences = _target_materialization(c, runtime, words)
    correlations = checkpoint.get("correlations"); records = checkpoint.get("batch_records")
    transitions = checkpoint.get("rank_transitions"); logs = checkpoint.get("target_reconsideration_log")
    columns = checkpoint.get("columns")
    require(type(columns) is list and type(correlations) is list and type(records) is list and
            type(transitions) is list and type(logs) is list and
            len(correlations) == stats["complete_correlation_rounds"],
            "resource checkpoint transcript lists")
    require(all(type(batch) is dict and set(batch) == {"target_label", "dual", "correlation"} and
                type(batch.get("target_label")) is str and
                type(batch.get("correlation")) is dict and
                set(batch["correlation"]) == {"complete", "sampled", "active",
                                               "scanned_occurrences", "contributors",
                                               "accumulated", "sharding"}
                for batch in correlations),
            "resource checkpoint batch schema")
    require(all(type(item) is dict and "row_dict" not in item
                for item in columns + records),
            "resource checkpoint private row leakage")
    labels = [batch.get("target_label") for batch in correlations]
    require(all(label in ("u0", "v0") for label in labels) and
            labels == sorted(labels, key=lambda label: (0 if label == "u0" else 1)),
            "resource checkpoint canonical target queue")

    pending = checkpoint.get("pending_batch"); pending_id: int | None = None; pending_position: int | None = None
    if pending is not None:
        require(type(pending) is dict and
                set(pending) == {"batch_id", "target_label", "dual", "correlation", "next_position"} and
                type(pending.get("correlation")) is dict and
                len(correlations) > 0 and pending.get("batch_id") == len(correlations) and
                type(pending.get("batch_id")) is int and not isinstance(pending.get("batch_id"), bool) and
                pending.get("target_label") == labels[-1] and
                pending.get("dual") == correlations[-1].get("dual") and
                pending.get("correlation") == correlations[-1].get("correlation") and
                type(pending.get("next_position")) is int and not isinstance(pending.get("next_position"), bool),
                "resource checkpoint pending schema")
        pending_id = int(pending["batch_id"]); pending_position = int(pending["next_position"])
        active = pending["correlation"].get("active")
        require(type(active) is list and len(active) > 0 and 0 <= pending_position <= len(active) and
                checkpoint.get("active_suffix") == active[pending_position:],
                "resource checkpoint pending suffix")
    else:
        require(checkpoint.get("active_suffix") == [], "resource checkpoint completed suffix")

    by_batch: dict[int, list[dict[str, Any]]] = {}
    for record in records:
        require(type(record) is dict and type(record.get("batch_id")) is int and
                not isinstance(record.get("batch_id"), bool) and record["batch_id"] > 0,
                "resource checkpoint batch id")
        by_batch.setdefault(record["batch_id"], []).append(record)
    require(set(by_batch).issubset(set(range(1, len(correlations) + 1))),
            "resource checkpoint unknown batch id")
    column_payload: dict[int, dict[str, Any]] = {}
    for column in columns:
        require(type(column) is dict and column.get("classification") == "retained" and
                type(column.get("column_id")) is int and not isinstance(column.get("column_id"), bool) and
                column["column_id"] > 0 and column["column_id"] not in column_payload,
                "resource checkpoint column schema")
        column_payload[column["column_id"]] = column
    require(sorted(column_payload) == list(range(1, len(column_payload) + 1)),
            "resource checkpoint column ids")
    transition_map: dict[tuple[int, int], dict[str, Any]] = {}
    for transition in transitions:
        require(type(transition) is dict and type(transition.get("batch_id")) is int and
                not isinstance(transition.get("batch_id"), bool) and
                type(transition.get("batch_position")) is int and
                not isinstance(transition.get("batch_position"), bool) and
                (transition["batch_id"], transition["batch_position"]) not in transition_map,
                "resource checkpoint transition schema")
        transition_map[(transition["batch_id"], transition["batch_position"])] = transition
    log_map: dict[tuple[int, int], dict[str, Any]] = {}
    for point in logs:
        require(type(point) is dict and type(point.get("batch_id")) is int and
                not isinstance(point.get("batch_id"), bool) and
                type(point.get("batch_position")) is int and
                not isinstance(point.get("batch_position"), bool) and
                (point["batch_id"], point["batch_position"]) not in log_map,
                "resource checkpoint log schema")
        log_map[(point["batch_id"], point["batch_position"])] = point

    space = Space(); rows: list[dict[bytes, int]] = []; expected_columns: list[dict[str, Any]] = []
    state = {"u0": "UNRESOLVED", "v0": "UNRESOLVED"}
    expected_stats = {"complete_correlation_rounds": len(correlations),
        "support_occurrence_pairs_total": 0, "pairs_per_round": [], "active_total": 0,
        "retained_total": 0, "dependent_total": 0, "cache_hits": 0, "cache_misses": 0,
        "rank_gains": [], "target_reconsiderations": len(records)}

    def reconsider() -> dict[str, str]:
        decisions: dict[str, str] = {}
        for target_label in ("u0", "v0"):
            remainder, coefficients = space.reduce(targets[target_label]["target_row"])
            if not remainder:
                require(state[target_label] != "NONMEMBER_D", target_label + " member/nonmember conflict")
                if state[target_label] == "UNRESOLVED":
                    chain = [[int(key), int(value) % 3] for key, value in sorted(coefficients.items())]
                    literal: dict[bytes, int] = {}
                    for column_id, coefficient in chain:
                        require(1 <= column_id <= len(rows), target_label + " member ancestry id")
                        add_scaled(literal, rows[column_id - 1], coefficient)
                    require(literal == targets[target_label]["target_row"], target_label + " member replay")
                    targets[target_label].update(decision="MEMBER_D", chain=chain,
                        literal_boundary_sum=public(literal), zero_residual=[],
                        zero_residual_sha256=digest([]), terminal_dual=None)
                    state[target_label] = "MEMBER_D"
            elif state[target_label] == "MEMBER_D":
                raise RuntimeError(target_label + " member target regained remainder")
            elif state[target_label] == "NONMEMBER_D":
                terminal = targets[target_label].get("terminal_dual"); require(type(terminal) is dict,
                    target_label + " terminal target state")
                functional = c.parse_sparse(terminal["row"])
                require(pair(functional, targets[target_label]["target_row"]) != 0 and
                        all(pair(functional, row) == 0 for row in rows),
                        target_label + " terminal preservation")
        for target_label in ("u0", "v0"):
            decisions[target_label] = state[target_label]
        return decisions

    for batch_id, batch in enumerate(correlations, 1):
        label = batch.get("target_label")
        queue = [target_label for target_label in ("u0", "v0") if state[target_label] == "UNRESOLVED"]
        require(queue and label == queue[0], "resource checkpoint batch queue")
        dual = c.parse_sparse(batch.get("dual")); expected_dual = space.dual(targets[label]["target_row"])
        require(dual == expected_dual, "resource checkpoint fresh dual")
        replay = verify_correlation(c, runtime, dual, batch.get("correlation")); correlation = batch["correlation"]
        active_keys = correlation.get("active")
        batch_records = sorted(by_batch.get(batch_id, []), key=lambda item: item.get("batch_position", -1))
        count = pending_position if pending_id == batch_id else len(active_keys)
        require(count is not None and len(batch_records) == count and
                [item.get("batch_position") for item in batch_records] == list(range(count)),
                "resource checkpoint ACTIVE prefix")
        expected_stats["support_occurrence_pairs_total"] += int(correlation["scanned_occurrences"])
        expected_stats["pairs_per_round"].append(int(correlation["scanned_occurrences"]))
        expected_stats["active_total"] += len(active_keys)
        for position, record in enumerate(batch_records):
            active_key = active_keys[position]; provenance = record.get("provenance")
            require(record.get("batch_id") == batch_id and record.get("batch_position") == position and
                    record.get("target_label") == label and record.get("classification") in ("retained", "dependent") and
                    type(provenance) is dict and provenance.get("family") == "boundary" and
                    provenance.get("active_key") == active_key and provenance.get("block") == active_key[0] and
                    provenance.get("base_relator_index") == active_key[2] and
                    provenance.get("translation_hex") == active_key[1] and
                    provenance.get("left_translation") == "t=g*h^-1; t*h=g" and
                    provenance.get("complete_support_occurrence_accumulation") is True and
                    provenance.get("contributing_pairs") == [], "resource checkpoint provenance")
            row = c.boundary_row(runtime, int(active_key[0]), int(active_key[2]), str(active_key[1]))
            row_public = public(row)
            require(record.get("sparse_row") == row_public and
                    record.get("sparse_row_sha256") == digest(row_public) and
                    record.get("active_dual") == batch.get("dual") and
                    record.get("active_dual_sha256") == digest(batch.get("dual")) and
                    record.get("dual_pairing") == pair(dual, row) and
                    provenance.get("pre_batch_dual_pairing") == pair(dual, row),
                    "resource checkpoint literal row")
            before = len(space.pivots)
            if record["classification"] == "retained":
                require(record.get("dual_pairing") != 0,
                        "resource checkpoint active dual pairing")
                column_id = record.get("column_id")
                require(type(column_id) is int and column_id == len(rows) + 1 and column_id in column_payload and
                        column_payload[column_id] == record, "resource checkpoint retained record")
                pivot, ancestry = space.add(row, column_id); rows.append(row); expected_columns.append(record)
                require(record.get("rank_before") == before and record.get("rank_after") == len(space.pivots) and
                        record.get("pivot_hex") == pivot.hex() and
                        record.get("pivot_ancestry") == [[key, value] for key, value in sorted(ancestry.items())],
                        "resource checkpoint retained replay")
                expected_stats["retained_total"] += 1
                expected_stats["rank_gains"].append(len(space.pivots))
            else:
                require("column_id" not in record and record.get("rank_before") == before and
                        record.get("rank_after") == before, "resource checkpoint dependent class")
                remainder, dependency = space.reduce(row); chain = record.get("dependency_chain")
                require(type(chain) is list and all(type(item) is list and len(item) == 2 and
                    type(item[0]) is int and 1 <= item[0] <= len(rows) and type(item[1]) is int and item[1] in (1, 2)
                    for item in chain), "resource checkpoint dependency schema")
                rebuilt: dict[bytes, int] = {}
                for column_id, coefficient in chain:
                    add_scaled(rebuilt, rows[column_id - 1], coefficient)
                require(not remainder and rebuilt == row and
                        chain == [[key, value] for key, value in sorted(dependency.items())],
                        "resource checkpoint dependent replay")
                expected_stats["dependent_total"] += 1
            decisions = reconsider()
            expected_transition = {"batch_id": batch_id, "batch_position": position,
                "classification": record["classification"], "rank_before": record["rank_before"],
                "rank_after": record["rank_after"], "target_reconsidered": decisions}
            require(transition_map.get((batch_id, position)) == expected_transition and
                    log_map.get((batch_id, position)) == {"batch_id": batch_id,
                        "batch_position": position, "decisions": decisions},
                    "resource checkpoint target transcript")
        if pending_id != batch_id:
            require(count == len(active_keys), "resource checkpoint complete batch")
            if not active_keys:
                functional = c.parse_sparse(batch["dual"]); target_row = targets[label]["target_row"]
                require(pair(functional, target_row) != 0 and all(pair(functional, row) == 0 for row in rows),
                        "resource checkpoint terminal dual")
                terminal = {"row": batch["dual"], "row_sha256": digest(batch["dual"]),
                    "pairing_target": pair(functional, target_row), "annihilates_retained": True,
                    "full_correlation": correlation}
                targets[label].update(decision="NONMEMBER_D", terminal_dual=terminal); state[label] = "NONMEMBER_D"

    expected_record_keys = [(batch_id, position) for batch_id, batch in enumerate(correlations, 1)
                            for position in range(pending_position if pending_id == batch_id else len(batch["correlation"]["active"]))]
    require([(int(item["batch_id"]), int(item["batch_position"])) for item in records] == expected_record_keys and
            [(int(item["batch_id"]), int(item["batch_position"])) for item in transitions] == expected_record_keys and
            [(int(item["batch_id"]), int(item["batch_position"])) for item in logs] == expected_record_keys,
            "resource checkpoint canonical transcript order")
    expected_stats["cache_hits"] = 0; expected_stats["cache_misses"] = 0; seen_active: set[tuple[int, str, int]] = set()
    for record in records:
        active_key = record["provenance"]["active_key"]
        cache_key = (int(active_key[0]), str(active_key[1]), int(active_key[2]))
        if cache_key in seen_active:
            expected_stats["cache_hits"] += 1
        else:
            expected_stats["cache_misses"] += 1; seen_active.add(cache_key)
    require(checkpoint.get("columns") == expected_columns and checkpoint.get("stats") == expected_stats and
            checkpoint.get("target_progress") == _target_progress(targets),
            "resource checkpoint final transcript")
    expected_unresolved = [label for label in ("u0", "v0") if state[label] == "UNRESOLVED"]
    require(checkpoint.get("unresolved") == expected_unresolved,
            "resource checkpoint unresolved queue")
    if pending is not None:
        pending_label = pending["target_label"]
        # A checkpoint can be taken after a row resolves the current target,
        # while its ACTIVE suffix still must be consumed.  Otherwise the
        # unresolved target has to be the canonical queue head; v0 can never
        # be pending while u0 remains unresolved.
        if pending_label in expected_unresolved:
            require(expected_unresolved[0] == pending_label,
                    "resource checkpoint pending queue")
        elif pending_label == "v0":
            require("u0" not in expected_unresolved,
                    "resource checkpoint skipped u0")


def validate_performance(receipt: dict[str, Any], effective_workers: int) -> None:
    performance = receipt.get("performance")
    correlations = receipt.get("correlations")
    require(type(performance) is list and type(correlations) is list and
            len(performance) == len(correlations), "performance round count")
    end_to_end = receipt.get("end_to_end_wall_seconds")
    require(isinstance(end_to_end, (int, float)) and not isinstance(end_to_end, bool) and
            math.isfinite(float(end_to_end)) and float(end_to_end) >= 0.0,
            "end-to-end timing")
    for report, batch in zip(performance, correlations):
        certificate = batch.get("correlation", {}).get("sharding", {})
        counts = certificate.get("counts", {})
        require(type(report) is dict and report.get("workers") == effective_workers and
                type(report.get("N")) is int and not isinstance(report.get("N"), bool) and
                report["N"] == certificate.get("pair_count") and
                type(report.get("partial_map_sizes")) is list and
                report["partial_map_sizes"] == [len(shard.get("partial_map", []))
                                                  for shard in certificate.get("shards", [])] and
                report.get("local_cancellations") == counts.get("local_cancellations") and
                report.get("merged_keys") == counts.get("merged_keys") and
                report.get("cross_shard_cancellations") == counts.get("cross_shard_cancellations") and
                report.get("active_count") == counts.get("active_keys") and
                type(report.get("worker_exit_status")) is list and
                report["worker_exit_status"] == [shard.get("worker_exit_status")
                                                   for shard in certificate.get("shards", [])] and
                type(report.get("worker_reports")) is list and
                len(report["worker_reports"]) == effective_workers,
                "performance round binding")
        for timing_key in ("correlation_wall_seconds", "serial_merge_wall_seconds",
                           "serial_echelon_wall_seconds", "aggregate_peak_rss_bytes",
                           "pair_rate_pairs_per_second"):
            value = report.get(timing_key)
            require(isinstance(value, (int, float)) and not isinstance(value, bool) and
                    math.isfinite(float(value)) and float(value) >= 0.0,
                    "performance numeric field")
        require(report["serial_echelon_wall_seconds"] > 0.0,
                "serial echelon timing must be measured")
        worker_indices: list[int] = []
        for worker_report in report["worker_reports"]:
            shard = next((item for item in certificate.get("shards", [])
                          if item.get("worker_index") == worker_report.get("worker_index")), None)
            require(type(worker_report) is dict and
                    type(worker_report.get("worker_index")) is int and
                    0 <= worker_report["worker_index"] < effective_workers and
                    type(worker_report.get("consumed_pairs")) is int and
                    worker_report["consumed_pairs"] >= 0 and
                    isinstance(worker_report.get("pair_rate_pairs_per_second"), (int, float)) and
                    isinstance(worker_report.get("elapsed_seconds"), (int, float)) and
                    math.isfinite(float(worker_report["elapsed_seconds"])) and
                    worker_report["elapsed_seconds"] >= 0.0 and
                    type(worker_report.get("rss_bytes")) is int and worker_report["rss_bytes"] >= 0 and
                    isinstance(worker_report.get("partial_map_size"), int) and
                    worker_report["partial_map_size"] >= 0 and
                    isinstance(worker_report.get("local_cancellations"), int) and
                    isinstance(worker_report.get("exit_status"), int) and
                    worker_report["exit_status"] == 0 and
                    shard is not None and
                    worker_report["consumed_pairs"] == shard["consumed_pairs"] and
                    worker_report["pair_rate_pairs_per_second"] == shard["pair_rate_pairs_per_second"] and
                    worker_report["elapsed_seconds"] == shard["elapsed_seconds"] and
                    worker_report["rss_bytes"] == shard["worker_rss_bytes"],
                    "performance worker report")
            worker_indices.append(worker_report["worker_index"])
        require(sorted(worker_indices) == list(range(effective_workers)),
                "performance worker coverage")


def validate_global_meter(receipt: dict[str, Any]) -> None:
    meter = receipt.get("production_global_meter")
    require(type(meter) is dict and meter.get("global") is True and
            meter.get("phase") == "production_global" and type(meter.get("limits")) is dict and
            type(meter.get("counters")) is dict and
            (meter.get("resume_input") is None or type(meter.get("resume_input")) is str),
            "production global meter envelope")
    for key in ("elapsed_seconds", "rss_bytes", "peak_rss_bytes"):
        value = meter.get(key)
        require(isinstance(value, (int, float)) and not isinstance(value, bool) and
                math.isfinite(float(value)) and value >= 0, "production global meter numeric")
    limits = meter["limits"]; counters = meter["counters"]
    require(set(limits) == {"wall_seconds", "boundary_pairs", "rss_bytes", "oracle_rounds",
                            "retained_columns", "checkpoint_bytes"} and
            set(counters) == {"boundary_pairs", "oracle_rounds", "retained_columns",
                              "checkpoint_bytes"} and
            set(meter.get("rss_evidence", {})) == {"bytes", "process_count", "pool_bound", "live"},
            "production global meter schema")
    rss_evidence = meter["rss_evidence"]
    require(type(rss_evidence["bytes"]) is int and not isinstance(rss_evidence["bytes"], bool) and
            rss_evidence["bytes"] >= 0 and type(rss_evidence["process_count"]) is int and
            not isinstance(rss_evidence["process_count"], bool) and rss_evidence["process_count"] >= 1 and
            type(rss_evidence["pool_bound"]) is bool and type(rss_evidence["live"]) is bool and
            rss_evidence["bytes"] == meter["rss_bytes"], "production global RSS evidence")
    for key in ("wall_seconds", "boundary_pairs", "rss_bytes", "oracle_rounds"):
        value = limits.get(key)
        require(isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0,
                "production global meter limit")
    for key in ("boundary_pairs", "oracle_rounds"):
        value = counters.get(key)
        require(type(value) is int and not isinstance(value, bool) and value >= 0 and value <= limits[key],
                "production global meter counter")
    for key in ("retained_columns", "checkpoint_bytes"):
        value = counters.get(key)
        require(type(value) is int and not isinstance(value, bool) and value >= 0 and
                value <= limits[key],
                "production global meter checkpoint counter")
    require(meter["elapsed_seconds"] <= limits["wall_seconds"] and
            meter["rss_bytes"] <= limits["rss_bytes"] and
            meter["peak_rss_bytes"] <= limits["rss_bytes"] and
            meter["peak_rss_bytes"] >= meter["rss_bytes"], "production global meter cap")
    identity = receipt.get("checkpoint_identity")
    if type(identity) is dict and identity.get("status") == "PRESENT":
        batch_stats = receipt.get("batch_stats")
        require(type(batch_stats) is dict and counters.get("checkpoint_bytes") == identity.get("bytes") and
                counters.get("retained_columns") == batch_stats.get("retained_total"),
                "production global meter checkpoint binding")
    resource = receipt.get("resource")
    require(type(resource) is dict and type(resource.get("counters")) is dict and
            type(resource.get("outer_task191_counters")) is dict and
            resource["outer_task191_counters"] == resource["counters"],
            "production outer task191 counters")
    outer = resource["outer_task191_counters"]
    for name, value in outer.items():
        require(type(name) is str and type(value) is int and not isinstance(value, bool) and
                value >= 0 and name in resource.get("limits", {}) and
                (value <= resource["limits"][name] or
                 (name == resource.get("cap") and value == resource.get("value"))),
                "production outer counter binding")
    for name in ("boundary_pairs", "oracle_rounds", "retained_columns"):
        if name in outer:
            require(outer[name] <= counters[name], "production outer/global counter reconciliation")
    if type(identity) is dict and identity.get("status") == "PRESENT":
        require(outer.get("checkpoint_bytes") == identity.get("bytes"),
                "production outer checkpoint binding")
    correlations = receipt.get("correlations")
    require(type(correlations) is list and
            counters["boundary_pairs"] == sum(int(batch["correlation"]["scanned_occurrences"])
                                               for batch in correlations) and
            counters["oracle_rounds"] == len(correlations), "production global meter transcript")
    preflight = meter.get("resume_preflight")
    if meter.get("resume_input") is None:
        require(preflight is None, "production global absent resume preflight")
    else:
        require(type(preflight) is dict, "production global missing resume preflight")
    if preflight is not None:
        require(type(preflight) is dict and
                set(preflight) == {"path", "bytes", "declared_boundary_pairs", "declared_oracle_rounds",
                                   "declared_retained_columns", "declared_checkpoint_bytes",
                                   "correlation_count", "validated"} and
                type(preflight.get("path")) is str and type(preflight.get("bytes")) is int and
                preflight["bytes"] >= 0 and preflight.get("validated") is True and
                meter.get("resume_input") == preflight.get("path") and
                preflight.get("declared_checkpoint_bytes") == preflight.get("bytes") and
                type(preflight.get("correlation_count")) is int and preflight["correlation_count"] >= 0 and
                all(type(preflight.get(key)) is int and not isinstance(preflight.get(key), bool) and
                    preflight.get(key) >= 0 for key in ("declared_boundary_pairs",
                                                        "declared_oracle_rounds", "declared_retained_columns")) and
                 preflight["declared_boundary_pairs"] <= counters["boundary_pairs"] and
                 preflight["declared_oracle_rounds"] <= counters["oracle_rounds"] and
                 preflight["correlation_count"] == preflight["declared_oracle_rounds"] and
                 preflight["declared_checkpoint_bytes"] <= limits["checkpoint_bytes"],
                 "production global meter resume binding")
        resume_path = Path(meter["resume_input"])
        resume_candidate = resume_path if resume_path.is_absolute() else ROOT / resume_path
        require(resume_candidate.is_file() and resume_candidate.stat().st_size == preflight["bytes"],
                "production global resume input identity")
        try:
            resume_raw = resume_candidate.read_bytes()
            resume_checkpoint = json.loads(resume_raw.decode("ascii"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise RuntimeError("production global resume input encoding") from exc
        resume_body = dict(resume_checkpoint); resume_claimed = resume_body.pop("self_digest", None)
        require(type(resume_checkpoint) is dict and
                set(resume_checkpoint) == {"schema", "input_identity", "columns", "batch_records",
                                           "correlations", "rank_transitions", "unresolved", "active_suffix",
                                           "pending_batch", "target_progress", "stats",
                                           "target_reconsideration_log", "self_digest"} and
                resume_checkpoint.get("schema") == SCHEMA + "/checkpoint" and
                resume_checkpoint.get("input_identity") == receipt.get("pins") and
                resume_raw == canonical(resume_checkpoint) + b"\n" and
                type(resume_claimed) is str and resume_claimed == digest(resume_body),
                "production global resume input seal")


def validate_resource_global_meter(receipt: dict[str, Any], identity: dict[str, Any],
                                   checkpoint_stats: dict[str, Any] | None = None) -> None:
    """Validate the invocation-wide meter carried by an UNKNOWN receipt."""
    resource = receipt.get("resource")
    require(type(resource) is dict and type(resource.get("limits")) is dict and
            type(resource.get("counters")) is dict, "resource global meter envelope")
    limits = resource["limits"]; counters = resource["counters"]
    outer_counters = resource.get("outer_task191_counters")
    require(type(outer_counters) is dict and
            outer_counters == ({} if resource.get("global") is True else counters),
            "resource outer task191 counters")
    terminal_cap = resource.get("terminal_cap")
    terminal_value = resource.get("terminal_value")
    for name, value in limits.items():
        require(type(name) is str and isinstance(value, (int, float)) and
                not isinstance(value, bool) and math.isfinite(float(value)) and value >= 0,
                "resource global limit type")
    require(type(terminal_cap) is str and terminal_cap in limits and
            isinstance(terminal_value, (int, float)) and not isinstance(terminal_value, bool),
            "resource global terminal cap")
    for name, value in counters.items():
        require(type(name) is str and type(value) is int and not isinstance(value, bool) and value >= 0,
                "resource global counter type")
    require(float(limits[terminal_cap]) == float(resource.get("terminal_limit")) and
            terminal_value == resource.get("value") and
            terminal_value > float(limits[terminal_cap]), "resource global terminal binding")

    # Producer v3 always exposes the single meter even when the authenticated
    # v2 Budget raised the terminal first.  Its compact envelope is fixed, so a
    # resource receipt cannot substitute a fresh per-round timer or omit the
    # counters that account for replay work.
    meter = resource.get("global_meter")
    global_terminal = resource.get("global") is True
    if global_terminal:
        require(type(meter) is dict, "resource global meter nested copy")
    require(type(meter) is dict and meter.get("global") is True and
            meter.get("phase") == "production_global" and
            set(meter) == {"phase", "elapsed_seconds", "rss_bytes", "peak_rss_bytes",
                           "rss_evidence", "limits", "counters", "resume_input",
                           "resume_preflight", "global"},
            "resource global meter identity")
    ml = meter["limits"]; mc = meter["counters"]
    require(type(ml) is dict and set(ml) == {"wall_seconds", "boundary_pairs", "rss_bytes",
                                              "oracle_rounds", "retained_columns", "checkpoint_bytes"} and
            type(mc) is dict and set(mc) == {"boundary_pairs", "oracle_rounds",
                                              "retained_columns", "checkpoint_bytes"},
            "resource global meter counters")
    for name, value in ml.items():
        require(type(value) in (int, float) and not isinstance(value, bool) and
                math.isfinite(float(value)) and value >= 0, "resource global meter limit")
    for name, value in mc.items():
        require(type(value) is int and not isinstance(value, bool) and value >= 0,
                "resource global meter counter")
    for name in ("elapsed_seconds", "rss_bytes", "peak_rss_bytes"):
        value = meter.get(name)
        require(isinstance(value, (int, float)) and not isinstance(value, bool) and
                math.isfinite(float(value)) and value >= 0, "resource global meter measurement")
    rss_evidence = meter["rss_evidence"]
    require(type(rss_evidence) is dict and set(rss_evidence) ==
            {"bytes", "process_count", "pool_bound", "live"} and
            type(rss_evidence["bytes"]) is int and not isinstance(rss_evidence["bytes"], bool) and
            rss_evidence["bytes"] >= 0 and type(rss_evidence["process_count"]) is int and
            not isinstance(rss_evidence["process_count"], bool) and rss_evidence["process_count"] >= 1 and
            type(rss_evidence["pool_bound"]) is bool and type(rss_evidence["live"]) is bool and
            rss_evidence["bytes"] == meter["rss_bytes"], "resource global RSS evidence")
    if terminal_cap == "rss_bytes":
        require(rss_evidence["bytes"] == int(terminal_value) and
                (resource.get("phase") != "complete_boundary_correlation" or
                 (rss_evidence["pool_bound"] is True and rss_evidence["process_count"] >= 2)),
                "resource RSS terminal aggregate evidence")
    if terminal_cap != "wall_seconds":
        require(meter["elapsed_seconds"] <= ml["wall_seconds"],
                "resource global wall cap")
    if terminal_cap != "rss_bytes":
        require(meter["rss_bytes"] <= ml["rss_bytes"],
                "resource global rss cap")
        require(meter["peak_rss_bytes"] <= ml["rss_bytes"],
                "resource global peak rss cap")
    require(meter["peak_rss_bytes"] >= meter["rss_bytes"],
            "resource global meter peak")
    preflight = meter.get("resume_preflight")
    if identity.get("status") == "PRESENT":
        require(mc["checkpoint_bytes"] == identity["bytes"],
                "resource global checkpoint identity")
    else:
        if global_terminal and terminal_cap == "checkpoint_bytes":
            require(mc["checkpoint_bytes"] == int(terminal_value),
                    "resource global absent checkpoint cap")
        elif meter.get("resume_input") is None:
            require(mc["checkpoint_bytes"] == 0, "resource global absent checkpoint")
    if checkpoint_stats is not None:
        require(mc["boundary_pairs"] >= checkpoint_stats["support_occurrence_pairs_total"] and
                mc["oracle_rounds"] >= checkpoint_stats["complete_correlation_rounds"] and
                mc["retained_columns"] >= checkpoint_stats["retained_total"],
                "resource global checkpoint counters")
    for name, value in mc.items():
        if name == terminal_cap and terminal_cap in ml and terminal_value > ml[name]:
            require(value == int(terminal_value), "resource global terminal counter")
        elif name not in ml:
            # The authenticated task191 Budget also carries its ordinary
            # fibre/candidate/roster counters.  They are not part of the v3
            # invocation-wide meter, but must still be bound to the sealed
            # task191 resource envelope rather than causing an unchecked
            # dictionary lookup or being silently discarded.
            require(name in limits and value <= limits[name],
                    "resource ordinary counter cap")
        else:
            require(value <= ml[name], "resource global counter cap")
    for name, value in outer_counters.items():
        require(type(name) is str and type(value) is int and not isinstance(value, bool) and
                value >= 0 and name in limits and
                (value <= limits[name] or
                 (name == terminal_cap and value == int(terminal_value))),
                "resource outer counter type")
    for name in ("boundary_pairs", "oracle_rounds", "retained_columns"):
        if name in outer_counters and name in mc:
            require(outer_counters[name] <= mc[name],
                    "resource outer/global counter reconciliation")
    if meter.get("resume_input") is None:
        require(preflight is None, "resource global absent resume preflight")
    else:
        require(type(meter.get("resume_input")) is str and type(preflight) is dict and
                set(preflight) == {"path", "bytes", "declared_boundary_pairs",
                                   "declared_oracle_rounds", "declared_retained_columns",
                                   "declared_checkpoint_bytes", "correlation_count", "validated"} and
                preflight.get("path") == meter["resume_input"] and
                preflight.get("bytes") == preflight.get("declared_checkpoint_bytes") and
                type(preflight.get("bytes")) is int and preflight["bytes"] >= 0 and
                type(preflight.get("validated")) is bool and
                type(preflight.get("correlation_count")) is int and
                preflight["correlation_count"] >= 0 and
                preflight["correlation_count"] == preflight.get("declared_oracle_rounds") and
                all(type(preflight.get(name)) is int and not isinstance(preflight.get(name), bool) and
                    preflight[name] >= 0 for name in ("declared_boundary_pairs",
                                                       "declared_oracle_rounds",
                                                       "declared_retained_columns")),
                "resource global resume preflight")
        resume_path = Path(meter["resume_input"])
        resume_candidate = resume_path if resume_path.is_absolute() else ROOT / resume_path
        require(resume_candidate.is_file() and resume_candidate.stat().st_size == preflight["bytes"],
                "resource global resume input identity")
        if preflight["validated"] is True:
            try:
                resume_raw = resume_candidate.read_bytes()
                resume_checkpoint = json.loads(resume_raw.decode("ascii"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise RuntimeError("resource global resume input encoding") from exc
            resume_body = dict(resume_checkpoint); resume_claimed = resume_body.pop("self_digest", None)
            require(type(resume_checkpoint) is dict and
                    set(resume_checkpoint) == {"schema", "input_identity", "columns", "batch_records",
                                               "correlations", "rank_transitions", "unresolved", "active_suffix",
                                               "pending_batch", "target_progress", "stats",
                                               "target_reconsideration_log", "self_digest"} and
                    resume_checkpoint.get("schema") == SCHEMA + "/checkpoint" and
                    resume_checkpoint.get("input_identity") == receipt.get("pins") and
                    resume_raw == canonical(resume_checkpoint) + b"\n" and
                    type(resume_claimed) is str and resume_claimed == digest(resume_body),
                    "resource global resume input seal")
            require(preflight["declared_boundary_pairs"] <= mc["boundary_pairs"] and
                    preflight["declared_oracle_rounds"] <= mc["oracle_rounds"] and
                    preflight["declared_retained_columns"] <= mc["retained_columns"] and
                    preflight["declared_checkpoint_bytes"] <= ml["checkpoint_bytes"],
                    "resource global resume counters")
            if identity.get("status") == "ABSENT":
                require(mc["checkpoint_bytes"] == preflight["bytes"],
                        "resource global resume checkpoint bytes")
        else:
            # Before the checkpoint is authenticated, a bounded resource stop
            # may occur while reading/parsing the resume input.  It is an
            # initial, fail-closed terminal: no solver state is claimed and
            # no boundary/oracle counters may be declared.
            require(receipt.get("status") == UNKNOWN_RESOURCE and
                    identity.get("status") == "ABSENT" and
                    resource.get("phase") in INITIAL_RESOURCE_PHASES and
                    resource.get("terminal_cap") in {"wall_seconds", "rss_bytes", "checkpoint_bytes"} and
                    preflight["declared_boundary_pairs"] == 0 and
                    preflight["declared_oracle_rounds"] == 0 and
                    preflight["declared_retained_columns"] == 0 and
                    preflight["correlation_count"] == 0,
                    "resource rejected resume preflight")
            if not (global_terminal and terminal_cap == "checkpoint_bytes"):
                require(mc["checkpoint_bytes"] == 0,
                        "resource rejected resume checkpoint bytes")


def exponent(word: Sequence[int]) -> tuple[int, int]:
    return (sum(1 if int(x) == 1 else -1 if int(x) == -1 else 0 for x in word),
            sum(1 if int(x) == 2 else -1 if int(x) == -2 else 0 for x in word))


def validate_production(receipt: dict[str, Any], task191: Any, source_identity: dict[str, Any]) -> None:
    pins = expected_pins(task191)
    require(receipt.get("schema") == SCHEMA and receipt.get("status") == "PASS" and
            receipt.get("terminal") == COMMON and receipt.get("pins") == pins and
            receipt.get("task191_v2_source_identity") == source_identity and
            receipt.get("claims") == {"raw_task179_word": False, "cofinal_lift": False, "fake": False, "ihara": False} and
            receipt.get("mathematical_space") == "span of every left translate of the 2 PB3 and 11 PB4 boundary rows" and
            receipt.get("full_active_batch_transcript") is True and receipt.get("post_membership_suffix_processed") is True,
            "production envelope")
    worker_config = receipt.get("worker_config")
    require(type(worker_config) is dict and
            type(worker_config.get("requested_workers")) is int and
            not isinstance(worker_config.get("requested_workers"), bool) and
            1 <= worker_config["requested_workers"] <= 4 and
            type(worker_config.get("effective_workers")) is int and
            not isinstance(worker_config.get("effective_workers"), bool) and
            type(worker_config.get("cpu_count")) is int and
            not isinstance(worker_config.get("cpu_count"), bool) and
            worker_config["cpu_count"] >= 1 and
            worker_config.get("effective_workers") == min(worker_config["requested_workers"], worker_config["cpu_count"]) and
            worker_config.get("start_method") == "fork", "worker configuration")
    require(type(receipt.get("correlations")) is list and all(
        type(batch.get("correlation")) is dict and
        type(batch["correlation"].get("sharding")) is dict and
        batch["correlation"]["sharding"].get("workers") == worker_config["effective_workers"]
        for batch in receipt["correlations"]), "effective worker binding")
    validate_global_meter(receipt)
    validate_checkpoint(receipt)
    validate_performance(receipt, worker_config["effective_workers"])
    c = load_arithmetic(task191); runtime = c.independent_runtime(); ws = c.words(runtime)
    require(receipt.get("words") == {label: list(ws[label]) for label in ("u0", "v0")}, "target words")
    expected_targets: dict[str, dict[bytes, int]] = {}; occurrences = c.occurrences(c, runtime)
    for label in ("u0", "v0"):
        raw, replay = c.direct_correction(runtime, [], list(ws[label])); raw = {key: value for key, value in raw.items() if not key.startswith(b"E")}
        target: dict[bytes, int] = {}; add_scaled(target, raw, -1); expected_targets[label] = target
        integer = exponent(ws[label]); require(integer[0] % 18 == 0 and integer[1] % 18 == 0, label + " exponent divisibility")
        expected_direct = receipt["targets"][label].get("direct_replay")
        require(type(expected_direct) is dict and expected_direct.get("delta_word") == [] and
                expected_direct.get("relator_word") == list(ws[label]) and
                expected_direct.get("conjugate_word") == list(replay["conjugate_word"]) and
                expected_direct.get("corrected_word") == list(replay["corrected_word"]) and
                expected_direct.get("eleven_occurrence_replay") is True and
                expected_direct.get("direct_all_seven_replay") is True and
                receipt["targets"][label].get("word") == list(ws[label]) and
                receipt["targets"][label].get("integer_exponent") == list(integer) and
                receipt["targets"][label].get("normalized_residue") == [integer[0] // 18 % 3, integer[1] // 18 % 3] and
                receipt["targets"][label].get("A") == public(raw) and
                receipt["targets"][label].get("A_sha256") == digest(public(raw)) and
                receipt["targets"][label].get("target") == public(target) and
                receipt["targets"][label].get("target_sha256") == digest(public(target)), label + " target replay")
    require(receipt.get("boundary_occurrence_roster") == c.public_occurrences(c, occurrences), "occurrence roster")
    space = Space(); rows: list[dict[bytes, int]] = []; expected_columns: list[dict[str, Any]] = []
    batches = receipt.get("correlations", []); records = receipt.get("batch_records", []); by_batch: dict[int, list[dict[str, Any]]] = {}
    transitions = receipt.get("rank_transitions", []); transition_map: dict[tuple[int, int], dict[str, Any]] = {}
    for record in records:
        require(type(record) is dict and type(record.get("batch_id")) is int and record["batch_id"] > 0, "batch record")
        by_batch.setdefault(record["batch_id"], []).append(record)
    for transition in transitions:
        key = (transition.get("batch_id"), transition.get("batch_position")); require(key not in transition_map, "duplicate transition"); transition_map[key] = transition
    state = {"u0": "UNRESOLVED", "v0": "UNRESOLVED"}; terminal_batches: dict[str, dict[str, Any]] = {}
    require(type(batches) is list and type(records) is list and set(by_batch).issubset(set(range(1, len(batches) + 1))), "batch transcript")
    for batch_id, batch in enumerate(batches, 1):
        label = batch.get("target_label"); require(label in expected_targets and state[label] == "UNRESOLVED", "batch target")
        queue = [target_label for target_label in ("u0", "v0") if state[target_label] == "UNRESOLVED"]
        require(queue and label == queue[0], "canonical unresolved target queue")
        dual = c.parse_sparse(batch.get("dual"))
        expected_dual = space.dual(expected_targets[label]); require(dual == expected_dual, "fresh dual")
        replay = verify_correlation(c, runtime, dual, batch.get("correlation")); corr = batch["correlation"]
        batch_rows = sorted(by_batch.get(batch_id, []), key=lambda x: int(x.get("batch_position", -1)))
        require([x.get("batch_position") for x in batch_rows] == list(range(len(batch_rows))) and
                len(batch_rows) == len(corr["active"]), "ACTIVE prefix")
        for position, record in enumerate(batch_rows):
            active = corr["active"][position]; provenance = record.get("provenance")
            require(record.get("batch_id") == batch_id and record.get("batch_position") == position and
                    record.get("target_label") == label and record.get("classification") in ("retained", "dependent") and
                    type(provenance) is dict and provenance.get("family") == "boundary" and
                    provenance.get("active_key") == active and provenance.get("block") == active[0] and
                    provenance.get("base_relator_index") == active[2] and provenance.get("translation_hex") == active[1] and
                    provenance.get("left_translation") == "t=g*h^-1; t*h=g" and
                    provenance.get("complete_support_occurrence_accumulation") is True and
                    provenance.get("contributing_pairs") == [], "ACTIVE provenance")
            row = c.boundary_row(runtime, int(active[0]), int(active[2]), active[1]); row_public = public(row)
            require(record.get("sparse_row") == row_public and record.get("sparse_row_sha256") == digest(row_public) and
                    record.get("active_dual") == batch.get("dual") and record.get("active_dual_sha256") == digest(batch.get("dual")) and
                    record.get("dual_pairing") == pair(dual, row) and provenance.get("pre_batch_dual_pairing") == pair(dual, row),
                    "literal translated row")
            before = len(space.pivots)
            if record["classification"] == "retained":
                column_id = record.get("column_id"); require(type(column_id) is int and column_id == len(rows) + 1, "retained id")
                pivot, ancestry = space.add(row, column_id); rows.append(row); expected_columns.append(record)
                require(record.get("rank_before") == before and record.get("rank_after") == len(space.pivots) == before + 1 and
                        record.get("pivot_hex") == pivot.hex() and record.get("pivot_ancestry") == [[key, value] for key, value in sorted(ancestry.items())] and
                        record.get("dual_pairing") != 0, "retained echelon")
            else:
                require("column_id" not in record and record.get("rank_before") == before and record.get("rank_after") == before, "dependent class")
                remainder, dependency = space.reduce(row); chain = record.get("dependency_chain")
                require(type(chain) is list and all(type(item) is list and len(item) == 2 and type(item[0]) is int and
                                                    1 <= item[0] <= len(rows) and type(item[1]) is int and item[1] in (1, 2)
                                                    for item in chain), "dependent chain schema")
                rebuilt: dict[bytes, int] = {}
                for column_id, coefficient in chain:
                    add_scaled(rebuilt, rows[column_id - 1], coefficient)
                require(not remainder and rebuilt == row and chain == [[key, value] for key, value in sorted(dependency.items())], "dependent ancestry")
            decisions: dict[str, str] = {}
            for target_label in ("u0", "v0"):
                remainder, _ = space.reduce(expected_targets[target_label])
                if not remainder:
                    state[target_label] = "MEMBER_D"
                decisions[target_label] = state[target_label]
            transition = transition_map.get((batch_id, position)); require(transition is not None and
                transition.get("classification") == record["classification"] and transition.get("rank_before") == record["rank_before"] and
                transition.get("rank_after") == record["rank_after"] and transition.get("target_reconsidered") == decisions,
                "target reconsideration")
        if not corr["active"]:
            require(state[label] == "UNRESOLVED", "empty correlation after decision")
            terminal_batches[label] = {"dual": dual, "public_dual": batch["dual"], "correlation": corr}; state[label] = "NONMEMBER_D"
    expected_record_keys = [(batch_id, position) for batch_id, batch in enumerate(batches, 1) for position in range(len(batch["correlation"]["active"]))]
    require([(int(x["batch_id"]), int(x["batch_position"])) for x in records] == expected_record_keys and
            [(int(x["batch_id"]), int(x["batch_position"])) for x in transitions] == expected_record_keys, "canonical transcript order")
    logs = receipt.get("target_reconsideration_log", []); log_map: dict[tuple[int, int], dict[str, Any]] = {}
    for point in logs:
        key = (point.get("batch_id"), point.get("batch_position")); require(key not in log_map, "duplicate reconsideration"); log_map[key] = point
    require([(int(x["batch_id"]), int(x["batch_position"])) for x in logs] == expected_record_keys and
            set(log_map) == set(expected_record_keys), "reconsideration transcript")
    for key, point in log_map.items():
        require(transition_map[key].get("target_reconsidered") == point.get("decisions"), "reconsideration decision")
    stats = receipt.get("batch_stats"); require(type(stats) is dict, "statistics")
    expected_stats = {"complete_correlation_rounds": len(batches), "support_occurrence_pairs_total": 0,
                      "pairs_per_round": [], "active_total": 0, "retained_total": 0, "dependent_total": 0,
                      "cache_hits": 0, "cache_misses": 0, "rank_gains": [], "target_reconsiderations": len(records)}
    for batch in batches:
        expected_stats["support_occurrence_pairs_total"] += int(batch["correlation"]["scanned_occurrences"])
        expected_stats["pairs_per_round"].append(int(batch["correlation"]["scanned_occurrences"]))
        expected_stats["active_total"] += len(batch["correlation"]["active"])
    seen_active: set[tuple[int, str, int]] = set()
    for record in records:
        if record["classification"] == "retained":
            expected_stats["retained_total"] += 1; expected_stats["rank_gains"].append(int(record["rank_after"]))
        else:
            expected_stats["dependent_total"] += 1
        active = record["provenance"]["active_key"]; cache_key = (int(active[0]), str(active[1]), int(active[2]))
        if cache_key in seen_active:
            expected_stats["cache_hits"] += 1
        else:
            expected_stats["cache_misses"] += 1; seen_active.add(cache_key)
    require(stats == expected_stats and receipt.get("columns") == expected_columns and receipt.get("rank") == len(space.pivots), "statistics/rank")
    for label in ("u0", "v0"):
        item = receipt["targets"][label]; remainder, coefficients = space.reduce(expected_targets[label]); decision = item.get("decision")
        require(decision == state[label], label + " decision")
        if decision == "MEMBER_D":
            chain = [[int(key), int(value)] for key, value in item.get("chain", [])]; rebuilt: dict[bytes, int] = {}
            for column_id, coefficient in chain: require(1 <= column_id <= len(rows), "member chain id"); add_scaled(rebuilt, rows[column_id - 1], coefficient)
            require(not remainder and rebuilt == expected_targets[label] and chain == [[int(key), int(value)] for key, value in sorted(coefficients.items())] and
                    item.get("literal_boundary_sum") == public(rebuilt), label + " member chain")
        elif decision == "NONMEMBER_D":
            terminal = item.get("terminal_dual"); require(remainder and label in terminal_batches and type(terminal) is dict, label + " terminal")
            expected_terminal = terminal_batches[label]; functional = c.parse_sparse(terminal["row"])
            require(functional == expected_terminal["dual"] and terminal.get("row") == expected_terminal["public_dual"] and
                    terminal.get("row_sha256") == digest(terminal.get("row")) and
                    terminal.get("pairing_target") == pair(functional, expected_targets[label]) != 0 and
                    terminal.get("annihilates_retained") is True and all(pair(functional, row) == 0 for row in rows) and
                    terminal.get("full_correlation") == expected_terminal["correlation"] and
                    terminal["full_correlation"].get("active") == [] and terminal["full_correlation"].get("complete") is True and
                    terminal["full_correlation"].get("sampled") is False, label + " terminal dual")
        else:
            raise RuntimeError(label + " untyped decision")


def parse_resource_terminal(receipt: dict[str, Any]) -> None:
    terminal = receipt.get("terminal"); require(type(terminal) is str, "resource terminal type")
    parts = terminal.split(":"); require(len(parts) == 4 and parts[0] == UNKNOWN_RESOURCE and
        parts[1] in ALLOWED_RESOURCE_CAPS and parts[2] in ALLOWED_RESOURCE_CAPS[parts[1]] and ">" in parts[3], "resource terminal")
    value_text, limit_text = parts[3].split(">", 1)
    try:
        value, limit = float(value_text), float(limit_text)
    except ValueError as exc:
        raise RuntimeError("resource terminal number") from exc
    require(math.isfinite(value) and math.isfinite(limit) and value > limit and receipt.get("reason") == ":".join(parts[1:]), "resource terminal bound")
    resource = receipt.get("resource"); require(type(resource) is dict and resource.get("phase") == parts[1] and resource.get("cap") == parts[2] and
        resource.get("terminal_cap") == parts[2] and resource.get("value") == value and resource.get("limit") == limit and
        resource.get("terminal_value") == value and resource.get("terminal_limit") == limit and type(resource.get("limits")) is dict, "resource receipt")
    registered = resource["limits"].get(parts[2]); require(isinstance(registered, (int, float)) and not isinstance(registered, bool) and float(registered) == limit and value > float(registered), "registered cap")


def parse_resource_terminal_phase(receipt: dict[str, Any]) -> str:
    terminal = receipt.get("terminal")
    require(type(terminal) is str and terminal.startswith(UNKNOWN_RESOURCE + ":"),
            "resource terminal phase")
    return terminal.split(":", 2)[1]


def validate_unknown(receipt: dict[str, Any], task191: Any, source_identity: dict[str, Any]) -> None:
    pins = expected_pins(task191)
    require(receipt.get("schema") == SCHEMA and receipt.get("status") in (UNKNOWN_RESOURCE, UNKNOWN_INPUT) and
            receipt.get("pins") == pins and receipt.get("task191_v2_source_identity") == source_identity and
            receipt.get("claims") == {"raw_task179_word": False, "cofinal_lift": False, "fake": False, "ihara": False}, "unknown identity")
    checkpoint_identity(receipt.get("checkpoint_identity"))
    require(type(receipt.get("reason")) is str and bool(receipt["reason"]), "unknown reason")
    if receipt["status"] == UNKNOWN_RESOURCE:
        parse_resource_terminal(receipt); state = receipt.get("checkpoint_state"); identity = receipt["checkpoint_identity"]
        require(state in ("RESUMABLE", "INITIAL_ABSENT") and ((state == "RESUMABLE" and identity["status"] == "PRESENT") or (state == "INITIAL_ABSENT" and identity["status"] == "ABSENT")), "resource checkpoint state")
        validate_resource_global_meter(receipt, identity)
        if identity["status"] == "PRESENT":
            require(receipt.get("resource", {}).get("counters", {}).get("checkpoint_bytes") == identity["bytes"], "resource checkpoint bytes")
            _validate_present_resource_checkpoint(receipt, task191, source_identity)
        else:
            require(parse_resource_terminal_phase(receipt) in INITIAL_RESOURCE_PHASES,
                    "resource checkpoint absent outside initial phase")
            resource = receipt.get("resource", {})
            global_meter = resource.get("global_meter", resource if resource.get("global") is True else {})
            require(type(global_meter) is dict and
                    ((global_meter.get("resume_input") is None and
                      global_meter.get("resume_preflight") is None) or
                     (type(global_meter.get("resume_input")) is str and
                      type(global_meter.get("resume_preflight")) is dict and
                      type(global_meter["resume_preflight"].get("validated")) is bool)),
                    "resource checkpoint absent resume binding")
        require("input_failure" not in receipt, "resource input failure")
    else:
        require(any(receipt["reason"] == prefix or receipt["reason"].startswith(prefix) for prefix in ALLOWED_INPUT_PREFIXES) and
                receipt.get("terminal") == UNKNOWN_INPUT + ":" + receipt["reason"] and receipt["checkpoint_identity"]["status"] == "ABSENT" and
                receipt.get("input_failure") == {"class": "InputStop", "reason": receipt["reason"], "expected_pins": pins} and
                "resource" not in receipt, "input failure receipt")


TOY_IDENTITY = (1, 2, 3); TOY_SIGMA = (2, 1, 3); TOY_TAU = (1, 3, 2); TOY_CYCLE = (2, 3, 1)
TOY_TARGET_U = b"R" + bytes((1, 1)) + bytes(TOY_IDENTITY)
TOY_TARGET_V = b"R" + bytes((2, 1)) + bytes(TOY_IDENTITY)


def toy_mul(left: Sequence[int], right: Sequence[int]) -> tuple[int, ...]:
    return tuple(int(left[int(index) - 1]) for index in right)


def toy_inv(value: Sequence[int]) -> tuple[int, ...]:
    result = [0] * len(value)
    for index, image in enumerate(value, 1):
        result[int(image) - 1] = index
    return tuple(result)


def toy_pairs(dual: dict[bytes, int], custom: list[tuple[tuple[int, ...], int]] | None = None) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    support = []
    for key, coefficient in dual.items():
        if key[:1] == b"R" and int(coefficient) % 3:
            support.append({"block": key[1], "component": key[2], "support_blob": key[3:], "coefficient": int(coefficient) % 3, "g": tuple(key[3:])})
    support.sort(key=lambda x: (x["block"], x["component"], x["support_blob"], x["coefficient"]))
    for ordinal, item in enumerate(support): item["support_ordinal"] = ordinal
    values = custom if custom is not None else [(value, 1) for value in (TOY_IDENTITY, TOY_TAU, TOY_SIGMA, TOY_CYCLE)]
    occurrence_ordinals: dict[tuple[int, int, int], int] = {}
    occurrences = []
    for index, (value, base) in enumerate(values):
        group = (1, 1, 1); occurrence_ordinal = occurrence_ordinals.get(group, 0)
        occurrence_ordinals[group] = occurrence_ordinal + 1
        inverse = toy_inv(value)
        occurrences.append({"block": 1, "component": 1, "relator_index": 1,
                            "h": inverse, "h_inv": value, "h_blob": bytes(inverse),
                            "base_coefficient": base, "occurrence_ordinal": occurrence_ordinal,
                            "original_ordinal": index})
    occurrences.sort(key=lambda x: (x["block"], x["component"], x["relator_index"],
                                     x["occurrence_ordinal"], x["h_blob"],
                                     x["base_coefficient"]))
    pairs = []
    for item in support:
        for occurrence in occurrences:
            if (item["block"], item["component"]) == (occurrence["block"], occurrence["component"]):
                pairs.append({"block": item["block"], "component": item["component"], "support_ordinal": item["support_ordinal"], "support_blob": item["support_blob"], "lambda_coefficient": item["coefficient"], "relator_index": occurrence["relator_index"], "occurrence_ordinal": occurrence["occurrence_ordinal"], "h_blob": occurrence["h_blob"], "base_coefficient": occurrence["base_coefficient"], "g": item["g"], "h": occurrence["h"], "h_inv": occurrence["h_inv"]})
    pairs.sort(key=lambda x: (x["block"], x["component"], x["support_ordinal"], x["relator_index"], x["occurrence_ordinal"]))
    for index, item in enumerate(pairs): item["ordinal"] = index
    public_support = [{"block": x["block"], "component": x["component"], "support_ordinal": x["support_ordinal"], "support_blob": x["support_blob"].hex(), "coefficient": x["coefficient"]} for x in support]
    public_occ = [{"block": x["block"], "component": x["component"], "relator_index": x["relator_index"], "occurrence_ordinal": x["occurrence_ordinal"], "h_blob": x["h_blob"].hex(), "base_coefficient": x["base_coefficient"]} for x in occurrences]
    public_pair = [{key: (value.hex() if isinstance(value, bytes) else value) for key, value in item.items() if key not in ("g", "h", "h_inv", "support_blob", "h_blob")} | {"support_blob": item["support_blob"].hex(), "h_blob": item["h_blob"].hex()} for item in pairs]
    return pairs, {"support": public_support, "occurrences": public_occ, "support_digest": digest(public_support), "occurrence_digest": digest(public_occ), "pair_universe_digest": digest(public_pair), "pair_count": len(pairs)}


def toy_compute(pairs: list[dict[str, Any]], indices: Sequence[int]) -> tuple[dict[str, int], set[str], int]:
    partial: dict[str, int] = {}; touched: set[str] = set(); cancellations = 0
    for ordinal in indices:
        item = pairs[int(ordinal)]; translation = toy_mul(item["g"], item["h_inv"]); require(toy_mul(translation, item["h"]) == item["g"], "toy t*h=g")
        text_key = f"{item['block']}:{bytes(translation).hex()}:{item['relator_index']}"; touched.add(text_key)
        old = partial.get(text_key, 0); new = (old + item["lambda_coefficient"] * item["base_coefficient"]) % 3
        cancellations += int(bool(old and not new))
        if new: partial[text_key] = new
        else: partial.pop(text_key, None)
    return partial, touched, cancellations


def verify_toy_certificate(correlation: dict[str, Any], dual: dict[bytes, int], source_identity: dict[str, Any], custom: list[tuple[tuple[int, ...], int]] | None = None) -> None:
    pairs, metadata = toy_pairs(dual, custom); certificate = correlation["sharding"]; workers = int(certificate["workers"])
    require(type(certificate.get("workers")) is int and not isinstance(certificate.get("workers"), bool) and
            certificate.get("source_identity") == source_identity and certificate.get("pair_count") == len(pairs) and certificate.get("workers") in (1, 2, 4) and
            certificate.get("partition_rule") == "ordinal_mod_workers" and certificate.get("support") == metadata["support"] and
            certificate.get("support_digest") == metadata["support_digest"] and certificate.get("occurrences") == metadata["occurrences"] and
            certificate.get("occurrence_digest") == metadata["occurrence_digest"] and certificate.get("pair_universe_digest") == metadata["pair_universe_digest"] and
            certificate.get("dual") == public(dual) and certificate.get("dual_sha256") == digest(public(dual)), "toy certificate input")
    parts = []; touched_union: set[str] = set(); local = 0; seen = set()
    for shard in certificate["shards"]:
        body = dict(shard); claimed = body.pop("self_digest", None); require(claimed == digest(body), "toy worker seal")
        index = shard["worker_index"]; require(index not in seen and 0 <= index < workers, "toy worker index"); seen.add(index)
        indices = list(range(index, len(pairs), workers)); partial, touched, cancellations = toy_compute(pairs, indices)
        elapsed = shard.get("elapsed_seconds"); worker_rss = shard.get("worker_rss_bytes")
        worker_rate = shard.get("pair_rate_pairs_per_second")
        require(shard.get("schema") == COMMON + "/worker-manifest" and shard.get("status") == "OK" and
                shard.get("source_identity") == source_identity and shard.get("dual") == public(dual) and
                shard.get("dual_sha256") == digest(public(dual)) and shard.get("support_digest") == metadata["support_digest"] and
                shard.get("occurrence_digest") == metadata["occurrence_digest"] and shard.get("pair_universe_digest") == metadata["pair_universe_digest"] and
                shard.get("worker_count") == workers and shard.get("partition_rule") == "ordinal_mod_workers" and
                shard.get("pair_count") == len(pairs) and shard.get("consumed_pairs") == len(indices) and
                shard.get("worker_exit_status") == 0 and
                isinstance(elapsed, (int, float)) and not isinstance(elapsed, bool) and
                math.isfinite(float(elapsed)) and elapsed >= 0.0 and
                type(worker_rss) is int and not isinstance(worker_rss, bool) and worker_rss >= 0 and
                isinstance(worker_rate, (int, float)) and not isinstance(worker_rate, bool) and
                math.isfinite(float(worker_rate)) and
                worker_rate == (len(indices) / elapsed if elapsed > 0.0 else 0.0) and
                shard.get("ordinal_first") == (indices[0] if indices else None) and shard.get("ordinal_last") == (indices[-1] if indices else None) and shard.get("ordinal_count") == len(indices) and
                shard.get("resource_counters") == {"pairs": len(indices), "partial_entries": len(parse_partial(shard.get("partial_map"))),
                    "local_cancellations": int(shard.get("local_cancellations", -1)),
                    "elapsed_seconds": elapsed, "rss_bytes": worker_rss} and
                parse_partial(shard["partial_map"]) == partial and shard["touched_keys"] == sorted(touched) and shard["local_cancellations"] == cancellations, "toy worker arithmetic")
        parts.append(partial); touched_union.update(touched); local += cancellations
    require(seen == set(range(workers)), "toy worker coverage"); merged, cross = merge_maps(parts); merged_public = [[key, value] for key, value in sorted(merged.items())]
    counts = {"total_pairs": len(pairs), "merged_keys": len(touched_union), "local_cancellations": local, "cross_shard_cancellations": cross, "global_zero_keys": len(touched_union - set(merged)), "active_keys": len(merged)}
    require(certificate["merged_map"] == merged_public and certificate["merged_map_sha256"] == digest(merged_public) and certificate["counts"] == counts and correlation["accumulated"] == merged and
            correlation["active"] == [[parse_key_text(key)[0], parse_key_text(key)[1].hex(), parse_key_text(key)[2]] for key in sorted(merged)] and correlation["scanned_occurrences"] == len(pairs), "toy merged certificate")
    intervals = [toy_compute(pairs, range(len(pairs) * index // workers, len(pairs) * (index + 1) // workers))[0] for index in range(workers)]
    interval_merged, _ = merge_maps(intervals); require(interval_merged == merged, "toy contiguous merge")


def normalize_v2_toy(receipt: dict[str, Any], v2checker: Any) -> dict[str, Any]:
    result = copy.deepcopy(receipt)
    for batch_id, batch in enumerate(result.get("correlations", []), 1):
        correlation = batch["correlation"]
        correlation.pop("sharding", None)
        dual = v2checker.toy_sparse(batch["dual"])
        serial = v2checker.toy_correlation(dual)
        correlation["contributors"] = serial["contributors"]
        for record in result.get("batch_records", []):
            if record.get("batch_id") != batch_id:
                continue
            active = record["provenance"]["active_key"]
            key = f"{active[0]}:{active[1]}:{active[2]}"
            record["provenance"]["contributing_pairs"] = serial["contributors"].get(key, [])
        for column in result.get("columns", []):
            if column.get("batch_id") != batch_id:
                continue
            active = column["provenance"]["active_key"]
            key = f"{active[0]}:{active[1]}:{active[2]}"
            column["provenance"]["contributing_pairs"] = serial["contributors"].get(key, [])
    # The terminal-dual record is serialized independently from its batch
    # correlation.  Rebuild its full correlation in the serial v2 form before
    # handing the projection to the authenticated independent checker; JSON
    # serialization means Python object aliasing cannot do this for us.
    for target in result.get("targets", {}).values():
        if not isinstance(target, dict):
            continue
        terminal = target.get("terminal_dual")
        if not isinstance(terminal, dict) or not isinstance(terminal.get("full_correlation"), dict):
            continue
        row = terminal.get("row")
        if isinstance(row, list):
            dual = v2checker.toy_sparse(row)
            terminal["full_correlation"] = v2checker.toy_correlation(dual)
        else:
            terminal["full_correlation"].pop("sharding", None)
    result["schema"] = v2checker.SCHEMA; result["terminal"] = v2checker.COMMON
    return seal(result)


def math_projection(receipt: dict[str, Any]) -> dict[str, Any]:
    result = copy.deepcopy(receipt)
    for batch in result.get("correlations", []):
        correlation = batch.get("correlation", {})
        if isinstance(correlation, dict):
            correlation.pop("sharding", None)
    for target in result.get("targets", {}).values():
        if not isinstance(target, dict):
            continue
        terminal = target.get("terminal_dual")
        if isinstance(terminal, dict) and isinstance(terminal.get("full_correlation"), dict):
            terminal["full_correlation"].pop("sharding", None)
    for key in ("checkpoint_identity", "resource", "performance", "worker_config",
                "task191_v2_source_identity", "self_digest"):
        result.pop(key, None)
    return result


def validate_selftest(receipt: dict[str, Any], v2checker: Any, source_identity: dict[str, Any]) -> None:
    body = dict(receipt); claimed = body.pop("self_digest", None)
    require(type(claimed) is str and claimed == digest(body) and receipt.get("schema") == SELFTEST_SCHEMA and
            receipt.get("status") == "PASS" and receipt.get("terminal") == COMMON + "_SELFTEST_PASS" and
            receipt.get("task191_v2_source_identity") == source_identity, "selftest envelope")
    fixture_path = ROOT / "search/certs/d972_r07_u0v0_boundary_preimage_sharded_selftest_v3_20260828.json"
    fixture = json.loads(fixture_path.read_text(encoding="ascii")); expected = fixture["expected"]; toy = receipt.get("toy")
    require(type(toy) is dict and toy.get("workers_tested") == expected["workers_tested"] and
            toy.get("active_count", 0) >= expected["active_count_min"] and toy.get("retained_count", 0) >= expected["retained_count_min"] and
            toy.get("dependent_count", 0) >= expected["dependent_count_min"] and toy.get("complete") is True and toy.get("sampled") is False and
            toy.get("serial_rounds") == expected["serial_rounds"] and toy.get("batch_rounds") < toy.get("serial_rounds") and
            toy.get("same_math_transcript") is True and toy.get("checkpoint_interrupt_resume") is True and
            toy.get("serial_merge_after_shards") is True, "selftest toy summary")
    schedules = receipt.get("schedule_receipts"); require(type(schedules) is list and [x.get("workers") for x in schedules] == expected["workers_tested"], "schedule list")
    schedule_digests = []
    for entry in schedules:
        raw = entry.get("receipt"); require(type(raw) is dict and raw.get("status") == "PASS", "schedule receipt")
        raw_body = dict(raw); raw_claimed = raw_body.pop("self_digest", None); require(raw_claimed == digest(raw_body), "schedule seal")
        normalized = normalize_v2_toy(raw, v2checker); v2checker.validate_toy_production(normalized)
        schedule_digests.append(digest(math_projection(raw)))
        for batch in raw.get("correlations", []):
            dual = {bytes.fromhex(str(key)): int(value) for key, value in batch["dual"]}
            verify_toy_certificate(batch["correlation"], dual, source_identity)
    require(toy.get("schedule_math_digests") == schedule_digests and len(set(schedule_digests)) == 1,
            "schedule equality")
    cross = receipt.get("cross_shard_certificate"); require(type(cross) is dict, "cross-shard certificate")
    verify_toy_certificate(cross, {TOY_TARGET_U: 1}, source_identity, [(TOY_IDENTITY, 1), (TOY_IDENTITY, 2), (TOY_TAU, 1)])
    case = toy.get("cross_shard_case"); counts = cross["sharding"]["counts"]
    require(case == {"pair_count": 3, "active_count": 1, "global_zero_keys": 1, "cross_shard_cancellations": 1, "empty_worker_count": 1, "workers": 4} and
            counts["global_zero_keys"] == 1 and counts["cross_shard_cancellations"] == 1 and
            sum(int(not x["ordinal_count"]) for x in cross["sharding"]["shards"]) == 1, "cross-shard cancellation fixture")
    order_summary = toy.get("occurrence_order_case")
    order_values = [(TOY_TAU, 1), (TOY_IDENTITY, 1), (TOY_IDENTITY, 2)]
    _, order_metadata = toy_pairs({TOY_TARGET_U: 1}, order_values)
    legacy_order = sorted(order_metadata["occurrences"],
                          key=lambda x: (x["block"], x["component"],
                                         x["relator_index"], x["h_blob"],
                                         x["base_coefficient"],
                                         x["occurrence_ordinal"]))
    require(type(order_summary) is dict and
            order_summary.get("old_order_distinct") is True and
            order_summary.get("mutation_rejected") is True and
            legacy_order != order_metadata["occurrences"],
            "occurrence ordinal destructive order fixture")
    controls = receipt.get("mutation_controls"); require(type(controls) is dict and controls.get("attempted") == len(expected["mutation_names"]) and
            controls.get("rejected") == controls.get("attempted") and controls.get("names") == expected["mutation_names"], "mutation controls")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("receipt", type=Path); parser.add_argument("--selftest", action="store_true"); parser.add_argument("--workers", type=int, default=4); args = parser.parse_args(argv)
    try:
        require(type(args.workers) is int and not isinstance(args.workers, bool) and 1 <= args.workers <= 4,
                "workers must be an integer from 1 through 4")
        v2checker, source_identity = load_task191_checker()
        receipt = json.loads(args.receipt.read_text(encoding="ascii")); body = dict(receipt); claimed = body.pop("self_digest", None); require(type(claimed) is str and claimed == digest(body), "receipt self digest")
        if args.selftest:
            validate_selftest(receipt, v2checker, source_identity)
        elif receipt.get("status") in (UNKNOWN_RESOURCE, UNKNOWN_INPUT):
            validate_unknown(receipt, v2checker, source_identity)
        else:
            validate_production(receipt, v2checker, source_identity)
    except (OSError, ValueError, RuntimeError, KeyError, TypeError, IndexError) as exc:
        print(COMMON + "_CHECKER_FAIL " + str(exc)); return 1
    print(COMMON + "_CHECKER_PASS terminal=" + str(receipt.get("terminal"))); return 0


if __name__ == "__main__":
    raise SystemExit(main())
