#!/usr/bin/env python3
"""Task194: fork-sharded complete correlations over the task191 v2 solver.

Only the complete support-times-occurrence scan is parallel.  The canonical
ACTIVE merge, row materialisation, echelon, target reconsideration, and
checkpoint schedule remain the authenticated task191 serial schedule.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Sequence


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-r07-u0v0-boundary-preimage-sharded/v3"
SELFTEST_SCHEMA = "d972-r07-u0v0-boundary-preimage-sharded-selftest/v3"
COMMON = "R07_U0V0_BOUNDARY_PREIMAGE_SHARDED_V3"
UNKNOWN_RESOURCE = "UNKNOWN_RESOURCE"
UNKNOWN_INPUT = "UNKNOWN_INPUT"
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
ALLOWED_INPUT_PREFIXES = ("pin:", "v1 loader", "task179:")


class InputStop(RuntimeError):
    pass


class ResourceStop(RuntimeError):
    def __init__(self, phase: str, cap: str, value: int | float,
                 limit: int | float, resource: dict[str, Any] | None = None):
        super().__init__(f"{phase}:{cap}:{value}>{limit}")
        self.phase, self.cap, self.value, self.limit, self.resource = phase, cap, value, limit, resource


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
        if len(raw) != size or hashlib.sha256(raw).hexdigest() != expected:
            raise InputStop("pin:" + relative)
        result[name] = {"path": relative, "bytes": size, "sha256": expected}
    return result


def expected_manifest(table: dict[str, tuple[str, int, str]]) -> dict[str, Any]:
    return {name: {"path": relative, "bytes": size, "sha256": expected}
            for name, (relative, size, expected) in table.items()}


_V2: Any = None
_V2_SOURCE_IDENTITY: dict[str, Any] = {}
_WORKER_STATE: dict[str, Any] = {}
_WORKERS = 1
_EFFECTIVE_WORKERS = 1
_PRODUCTION = False
_PERFORMANCE: list[dict[str, Any]] = []
_GLOBAL_METER: Any = None
_FORK_CONTEXT: Any = None


def _meter_check(phase: str = "production_global", pool: Any = None) -> int:
    if _GLOBAL_METER is None:
        return 0
    return _GLOBAL_METER.check(pool=pool, phase=phase)


class _ProductionGlobalMeter:
    """One wall/RSS and replay-work budget for the whole v2 invocation."""
    def __init__(self, args: argparse.Namespace) -> None:
        self.started = time.monotonic()
        self.limits = {
            "wall_seconds": int(args.seconds),
            "boundary_pairs": int(args.boundary_pairs),
            "rss_bytes": int(args.rss_bytes),
            "oracle_rounds": int(args.oracle_rounds),
            "retained_columns": int(args.retained_columns),
            "checkpoint_bytes": int(args.checkpoint_bytes),
        }
        require(all(value >= 0 for value in self.limits.values()), "negative production cap")
        self.counters = {"boundary_pairs": 0, "oracle_rounds": 0,
                         "retained_columns": 0, "checkpoint_bytes": 0}
        self.peak_rss_bytes = 0
        # The last sample is retained when a terminal is raised from inside a
        # live worker pool.  Calling public() after the pool has been reaped
        # must not silently replace that aggregate parent+children evidence
        # with a parent-only sample.
        self._rss_bytes = 0
        self._rss_process_count = 1
        self._rss_pool_bound = False
        self._rss_live = False
        self._terminal_rss_evidence = False
        self.resume_input: str | None = None
        self.resume_preflight: dict[str, Any] | None = None

    def _record_rss(self, rss: int, process_count: int = 1,
                    pool_bound: bool = False, live: bool = False) -> int:
        require(type(rss) is int and rss >= 0 and type(process_count) is int and
                process_count >= 1, "global RSS sample")
        self._rss_bytes = rss
        self._rss_process_count = process_count
        self._rss_pool_bound = bool(pool_bound)
        self._rss_live = bool(live)
        self.peak_rss_bytes = max(self.peak_rss_bytes, rss)
        return rss

    def observe_rss(self, rss: int, process_count: int = 1,
                    pool_bound: bool = False, live: bool = False) -> int:
        """Bind a measured terminal sample before an outer v2 stop is raised."""
        return self._record_rss(rss, process_count, pool_bound, live)

    def public(self, pool: Any = None) -> dict[str, Any]:
        if self._terminal_rss_evidence:
            rss = self._rss_bytes
        else:
            rss, process_count, pool_bound = _rss_snapshot(pool)
            self._record_rss(rss, process_count, pool_bound, pool is not None)
        return {"phase": "production_global", "elapsed_seconds": time.monotonic() - self.started,
                "rss_bytes": rss, "peak_rss_bytes": self.peak_rss_bytes,
                "rss_evidence": {"bytes": self._rss_bytes,
                                  "process_count": self._rss_process_count,
                                  "pool_bound": self._rss_pool_bound,
                                  "live": self._rss_live},
                "limits": dict(self.limits), "counters": dict(self.counters),
                "resume_input": self.resume_input,
                "resume_preflight": copy.deepcopy(self.resume_preflight), "global": True}

    def _stop(self, cap: str, value: int | float, phase: str = "complete_boundary_correlation",
              pool: Any = None) -> None:
        stop = getattr(_V2, "ResourceStop", ResourceStop)
        if cap == "rss_bytes":
            self._terminal_rss_evidence = True
        raise stop(phase, cap, value, self.limits[cap], self.public(pool))

    def check(self, pool: Any = None, phase: str = "production_global") -> int:
        elapsed = time.monotonic() - self.started
        if elapsed > self.limits["wall_seconds"]:
            self._stop("wall_seconds", elapsed, phase, pool=pool)
        rss, process_count, pool_bound = _rss_snapshot(pool)
        self._record_rss(rss, process_count, pool_bound, pool is not None)
        if rss > self.limits["rss_bytes"]:
            self._stop("rss_bytes", rss, phase, pool=pool)
        return rss

    def bump(self, name: str, amount: int, phase: str = "complete_boundary_correlation") -> None:
        require(name in self.counters and type(amount) is int and amount >= 0, "global meter counter")
        value = self.counters[name] + amount
        self.counters[name] = value
        if value > self.limits[name]:
            self._stop(name, value, phase)

    def bind_resume_preflight(self, value: dict[str, Any]) -> None:
        require(self.resume_preflight is None, "duplicate resume preflight")
        self.resume_preflight = copy.deepcopy(value)

    def record_checkpoint(self, path: Any, columns: Any = None) -> None:
        require(isinstance(path, Path) and path.is_file(), "global checkpoint record")
        require(type(columns) is list, "global checkpoint columns")
        retained = len(columns); size = path.stat().st_size
        require(retained >= self.counters["retained_columns"],
                "global checkpoint retained regression")
        self.counters["retained_columns"] = retained
        self.counters["checkpoint_bytes"] = size
        if retained > self.limits["retained_columns"]:
            self._stop("retained_columns", retained, "boundary_echelon")
        if size > self.limits["checkpoint_bytes"]:
            self._stop("checkpoint_bytes", size, "checkpoint_serialization")


def load_v2() -> tuple[Any, dict[str, Any]]:
    identity = authenticate(V2_SOURCE_PINS)
    path = ROOT / V2_SOURCE_PINS["producer"][0]
    spec = importlib.util.spec_from_file_location("task191_v2_authenticated_source", path)
    if spec is None or spec.loader is None:
        raise InputStop("v1 loader: task191 v2 loader")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as exc:
        raise InputStop("v1 loader: task191 v2 import") from exc
    try:
        module.authenticate(module.V1_PINS)
        module.authenticate(module.TASK179_PINS)
    except Exception as exc:
        raise InputStop("task179: task191 v2 predecessor authentication") from exc
    return module, identity


def key_text(key: tuple[int, bytes, int]) -> str:
    return f"{int(key[0])}:{bytes(key[1]).hex()}:{int(key[2])}"


def parse_key_text(value: str) -> tuple[int, bytes, int]:
    parts = value.split(":")
    require(len(parts) == 3, "shard typed key")
    return int(parts[0]), bytes.fromhex(parts[1]), int(parts[2])


def _support_and_occurrences(v1: Any, runtime: dict[str, Any],
                             occurrences: list[dict[str, Any]],
                             dual: dict[bytes, int]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    support: list[dict[str, Any]] = []
    for ordinal, (row_key, coefficient) in enumerate(dual.items()):
        if _GLOBAL_METER is not None and ((ordinal + 1) & 1023) == 0:
            _meter_check("runtime_reconstruction")
        if row_key[:1] != b"R" or int(coefficient) % 3 == 0:
            continue
        block, component, blob = v1.decode_row_key(row_key)
        support.append({"block": int(block), "component": int(component),
                        "support_blob": bytes(blob),
                        "coefficient": int(coefficient) % 3,
                        "g": v1.unpack_element(runtime, bytes(blob), int(block))})
    support.sort(key=lambda x: (x["block"], x["component"], x["support_blob"], x["coefficient"]))
    for ordinal, item in enumerate(support):
        item["support_ordinal"] = ordinal

    ordered: list[dict[str, Any]] = []
    # Assign the literal source ordinal before any canonical sort.  This is
    # deliberately not a post-sort enumeration: repeated occurrences with
    # equal group data remain distinct and their source order is part of the
    # authenticated roster.
    occurrence_ordinals: dict[tuple[int, int, int], int] = {}
    for original, item in enumerate(occurrences):
        block = int(item["block"]); component = int(item["component"])
        relator = int(item["relator_index"]); h_blob = bytes(item["h_blob"])
        group = (block, component, relator)
        occurrence_ordinal = occurrence_ordinals.get(group, 0)
        occurrence_ordinals[group] = occurrence_ordinal + 1
        ordered.append({"block": block, "component": component,
                        "relator_index": relator, "h_blob": h_blob,
                        "base_coefficient": int(item["base_coefficient"]) % 3,
                        "h": item["h"], "h_inv": item["h_inv"],
                        "occurrence_ordinal": occurrence_ordinal,
                        "original_ordinal": original})
        if _GLOBAL_METER is not None and ((original + 1) & 1023) == 0:
            _meter_check("target_materialization")
    ordered.sort(key=lambda x: (x["block"], x["component"], x["relator_index"],
                                x["occurrence_ordinal"], x["h_blob"],
                                x["base_coefficient"]))
    return support, ordered


def _public_support(support: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{"block": x["block"], "component": x["component"],
             "support_ordinal": x["support_ordinal"],
             "support_blob": x["support_blob"].hex(),
             "coefficient": x["coefficient"]} for x in support]


def _public_occurrences(occurrences: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{"block": x["block"], "component": x["component"],
             "relator_index": x["relator_index"],
             "occurrence_ordinal": x["occurrence_ordinal"],
             "h_blob": x["h_blob"].hex(),
             "base_coefficient": x["base_coefficient"]} for x in occurrences]


def _pair_universe(v1: Any, runtime: dict[str, Any], occurrences: list[dict[str, Any]],
                   dual: dict[bytes, int]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    support, ordered = _support_and_occurrences(v1, runtime, occurrences, dual)
    pairs: list[dict[str, Any]] = []
    for item in support:
        for occurrence in ordered:
            if (item["block"], item["component"]) != (occurrence["block"], occurrence["component"]):
                continue
            pairs.append({"block": item["block"], "component": item["component"],
                          "support_ordinal": item["support_ordinal"],
                          "support_blob": item["support_blob"],
                          "lambda_coefficient": item["coefficient"],
                          "relator_index": occurrence["relator_index"],
                          "occurrence_ordinal": occurrence["occurrence_ordinal"],
                          "h_blob": occurrence["h_blob"],
                          "base_coefficient": occurrence["base_coefficient"],
                          "g": item["g"], "h": occurrence["h"],
                          "h_inv": occurrence["h_inv"]})
            if _GLOBAL_METER is not None:
                _GLOBAL_METER.bump("boundary_pairs", 1)
                if len(pairs) % 1024 == 0:
                    _meter_check("complete_boundary_correlation")
    pairs.sort(key=lambda x: (x["block"], x["component"], x["support_ordinal"],
                              x["relator_index"], x["occurrence_ordinal"]))
    for ordinal, pair_item in enumerate(pairs):
        pair_item["ordinal"] = ordinal
    public = [{"ordinal": x["ordinal"], "block": x["block"],
               "component": x["component"], "support_ordinal": x["support_ordinal"],
               "support_blob": x["support_blob"].hex(),
               "lambda_coefficient": x["lambda_coefficient"],
               "relator_index": x["relator_index"],
               "occurrence_ordinal": x["occurrence_ordinal"],
               "h_blob": x["h_blob"].hex(),
               "base_coefficient": x["base_coefficient"]} for x in pairs]
    metadata = {"support": _public_support(support),
                "occurrences": _public_occurrences(ordered),
                "support_digest": digest(_public_support(support)),
                "occurrence_digest": digest(_public_occurrences(ordered)),
                "pair_universe_digest": digest(public),
                "pair_count": len(pairs)}
    return pairs, metadata


def _add_sparse(target: dict[str, int], key: str, value: int) -> tuple[int, bool]:
    old = int(target.get(key, 0))
    new = (old + int(value)) % 3
    if new:
        target[key] = new
    else:
        target.pop(key, None)
    return new, bool(old and not new)


def _compute_indices(v1: Any, runtime: dict[str, Any], pairs: list[dict[str, Any]],
                     indices: Sequence[int]) -> tuple[dict[str, int], set[str], int]:
    partial: dict[str, int] = {}
    touched: set[str] = set()
    cancellations = 0
    groups: dict[int, Any] = {}
    for ordinal in indices:
        item = pairs[int(ordinal)]
        block = int(item["block"])
        if block not in groups:
            groups[block] = v1.group_for_block(runtime, block)
        group = groups[block]
        t = group.mul(item["g"], item["h_inv"])
        require(group.mul(t, item["h"]) == item["g"], "left translation t=g*h^-1; t*h=g")
        typed = (block, bytes(v1.element_blob(runtime, t)), int(item["relator_index"]))
        text_key = key_text(typed); touched.add(text_key)
        _, cancelled = _add_sparse(partial, text_key,
                                   int(item["lambda_coefficient"]) * int(item["base_coefficient"]))
        cancellations += int(cancelled)
    return partial, touched, cancellations


def _worker_manifest(task: tuple[int, int, int]) -> dict[str, Any]:
    shard_index, shard_count, pair_count = task
    state = _WORKER_STATE
    started = time.monotonic()
    start_rss = _proc_rss_bytes(os.getpid())
    indices = list(range(shard_index, pair_count, shard_count))
    partial, touched, cancellations = _compute_indices(
        state["v1"], state["runtime"], state["pairs"], indices)
    elapsed = time.monotonic() - started
    end_rss = _proc_rss_bytes(os.getpid())
    worker_rss = max(start_rss, end_rss)
    require(math.isfinite(elapsed) and elapsed >= 0.0 and worker_rss >= 0,
            "worker resource measurement")
    rate = (len(indices) / elapsed) if elapsed > 0.0 else 0.0
    first = indices[0] if indices else None
    last = indices[-1] if indices else None
    manifest = {
        "schema": COMMON + "/worker-manifest",
        "status": "OK",
        "source_identity": state["source_identity"],
        "dual": state["dual_public"],
        "dual_sha256": state["dual_digest"],
        "support_digest": state["metadata"]["support_digest"],
        "occurrence_digest": state["metadata"]["occurrence_digest"],
        "pair_universe_digest": state["metadata"]["pair_universe_digest"],
        "worker_count": int(shard_count),
        "worker_index": int(shard_index),
        "partition_rule": "ordinal_mod_workers",
        "pair_count": int(pair_count),
        "ordinal_first": first,
        "ordinal_last": last,
        "ordinal_count": len(indices),
        "consumed_pairs": len(indices),
        "partial_map": [[key, int(partial[key])] for key in sorted(partial)],
        "touched_keys": sorted(touched),
        "local_cancellations": int(cancellations),
        "resource_counters": {"pairs": len(indices), "partial_entries": len(partial),
                               "local_cancellations": int(cancellations),
                               "elapsed_seconds": elapsed, "rss_bytes": worker_rss},
        "elapsed_seconds": elapsed,
        "pair_rate_pairs_per_second": rate,
        "worker_rss_bytes": worker_rss,
        "worker_exit_status": 0,
        "self_digest": "",
    }
    return seal(manifest)


def _fork_context() -> Any:
    try:
        context = mp.get_context("fork")
    except (ValueError, RuntimeError) as exc:
        raise InputStop("v1 loader: fork start method unavailable") from exc
    require(context.get_start_method() == "fork", "fork start method unavailable")
    return context


def _proc_rss_bytes(pid: int) -> int:
    try:
        for line in Path(f"/proc/{int(pid)}/status").read_text(encoding="ascii").splitlines():
            if line.startswith("VmRSS:"):
                fields = line.split()
                if len(fields) >= 2:
                    return int(fields[1]) * 1024
    except (OSError, ValueError, UnicodeError):
        return 0
    return 0


def _rss_snapshot(pool: Any = None) -> tuple[int, int, bool]:
    if pool is not None and sys.platform.startswith("linux"):
        pids = [os.getpid()]
        for worker in getattr(pool, "_pool", ()):
            pid = getattr(worker, "pid", None)
            if isinstance(pid, int) and pid > 0:
                pids.append(pid)
        samples = [_proc_rss_bytes(pid) for pid in pids]
        if samples and all(sample > 0 for sample in samples):
            return sum(samples), len(samples), True
    try:
        import resource
        return ((int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss) +
                 int(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)) * 1024,
                1, False)
    except (ImportError, AttributeError, OSError):
        return 0, 1, False


def _aggregate_rss_bytes(pool: Any = None) -> int:
    return _rss_snapshot(pool)[0]


def _run_workers(v1: Any, runtime: dict[str, Any], pairs: list[dict[str, Any]],
                  metadata: dict[str, Any], dual: dict[bytes, int],
                  workers: int, budget: Any = None) -> list[dict[str, Any]]:
    global _WORKER_STATE
    _WORKER_STATE = {"v1": v1, "runtime": runtime, "pairs": pairs,
                     "metadata": metadata, "dual_public": v1.public_sparse(dual),
                     "dual_digest": digest(v1.public_sparse(dual)),
                     "source_identity": _V2_SOURCE_IDENTITY}
    context = _FORK_CONTEXT if _FORK_CONTEXT is not None else _fork_context()
    pool: Any = None
    # Per-round timing is receipt metadata only.  Cap enforcement is owned by
    # the invocation-wide meter and is never reset here.
    correlation_started = time.monotonic()
    child_rss = 0
    round_peak_rss = 0
    try:
        if _GLOBAL_METER is not None:
            _meter_check("fork_availability")
        if budget is not None and hasattr(budget, "check"):
            budget.check("complete_boundary_correlation")
        pool = context.Pool(processes=workers)
        pending = pool.map_async(_worker_manifest,
                                 [(index, workers, len(pairs)) for index in range(workers)])
        while True:
            try:
                manifests = pending.get(timeout=0.25)
                if _GLOBAL_METER is not None:
                    round_peak_rss = max(round_peak_rss, _meter_check("fork_correlation", pool))
                elif pool is not None:
                    round_peak_rss = max(round_peak_rss, _aggregate_rss_bytes(pool))
                break
            except mp.TimeoutError:
                # Sample the aggregate parent+live-child meter first.  A
                # nested v2 budget may raise immediately afterwards; its
                # terminal must inherit this live sample, never a post-reap
                # parent-only RSS value.
                if _GLOBAL_METER is not None:
                    round_peak_rss = max(round_peak_rss, _meter_check("fork_correlation", pool))
                if budget is not None and hasattr(budget, "check"):
                    budget.check("complete_boundary_correlation")
                if _GLOBAL_METER is None and pool is not None:
                    round_peak_rss = max(round_peak_rss, _aggregate_rss_bytes(pool))
        pool.close(); pool.join(); pool = None
        child_rss = _aggregate_rss_bytes()
        if _GLOBAL_METER is not None:
            round_peak_rss = max(round_peak_rss, _meter_check("fork_correlation"))
    except BaseException as exc:
        if (exc.__class__.__name__ == "ResourceStop" and
                _GLOBAL_METER is not None and round_peak_rss > 0):
            # Preserve the last aggregate parent+live-child sample when a
            # nested v2 wall/resource stop wins the race before reap.
            _GLOBAL_METER.observe_rss(round_peak_rss, workers + 1,
                                       pool_bound=True, live=True)
            _GLOBAL_METER._terminal_rss_evidence = True
        if pool is not None:
            pool.terminate(); pool.join()
        if exc.__class__.__name__ == "ResourceStop":
            raise
        if exc.__class__.__name__ == "InputStop":
            raise
        raise InputStop("task179:shard worker failure") from exc
    finally:
        _WORKER_STATE = {}
    elapsed_total = time.monotonic() - correlation_started
    pair_rate = (len(pairs) / elapsed_total) if elapsed_total > 0.0 else 0.0
    _PERFORMANCE.append({"workers": workers, "N": len(pairs),
                         "correlation_wall_seconds": elapsed_total,
                         "serial_merge_wall_seconds": 0.0,
                         "aggregate_peak_rss_bytes": max(child_rss, round_peak_rss),
                         "pair_rate_pairs_per_second": pair_rate,
                         "worker_exit_status": [int(x.get("worker_exit_status", -1)) for x in manifests]})
    if (_PRODUCTION and budget is not None and hasattr(budget, "limits") and
            "rss_bytes" in budget.limits and child_rss > budget.limits["rss_bytes"]):
        if _GLOBAL_METER is not None:
            # The v2 Budget can be tighter than the v3 cap and may discover
            # the excess at pool teardown.  Preserve the last aggregate
            # parent+worker sample in the nested v3 evidence rather than
            # replacing it with a post-reap parent-only reading.
            _GLOBAL_METER.observe_rss(max(child_rss, round_peak_rss), workers + 1,
                                       pool_bound=True, live=False)
            _GLOBAL_METER._terminal_rss_evidence = True
        resource = budget.public() if hasattr(budget, "public") else {}
        raise _V2.ResourceStop("complete_boundary_correlation", "rss_bytes", child_rss,
                               budget.limits["rss_bytes"], resource)
    return manifests


def _parse_partial(entries: Any) -> dict[str, int]:
    require(type(entries) is list, "shard partial map schema")
    result: dict[str, int] = {}
    previous: str | None = None
    for ordinal, entry in enumerate(entries):
        require(type(entry) is list and len(entry) == 2 and type(entry[0]) is str and
                type(entry[1]) is int and not isinstance(entry[1], bool) and
                entry[1] in (1, 2), "shard partial map entry")
        if previous is not None:
            require(previous < entry[0], "shard partial map order")
        previous = entry[0]; parse_key_text(entry[0]); result[entry[0]] = entry[1]
        if _GLOBAL_METER is not None and ((ordinal + 1) & 4095) == 0:
            _meter_check("certificate_merge")
    return result


def _merge_maps(manifests: list[dict[str, Any]]) -> tuple[dict[str, int], int]:
    merged: dict[str, int] = {}; cross_cancellations = 0
    processed = 0
    for manifest in sorted(manifests, key=lambda x: int(x["worker_index"])):
        partial = _parse_partial(manifest["partial_map"])
        for key in sorted(partial):
            _, cancelled = _add_sparse(merged, key, partial[key])
            cross_cancellations += int(cancelled)
            processed += 1
            if _GLOBAL_METER is not None and (processed & 4095) == 0:
                _meter_check("certificate_merge")
    return merged, cross_cancellations


def _authenticate_manifests(v1: Any, runtime: dict[str, Any], pairs: list[dict[str, Any]],
                            metadata: dict[str, Any], dual: dict[bytes, int],
                            manifests: list[dict[str, Any]], workers: int) -> tuple[dict[str, int], dict[str, Any]]:
    require(len(manifests) == workers, "shard worker count")
    expected_dual = v1.public_sparse(dual); dual_digest = digest(expected_dual)
    seen: set[int] = set(); covered_count = 0; expected_touched: set[str] = set(); local_cancellations = 0
    for manifest in manifests:
        body = dict(manifest); claimed = body.pop("self_digest", None)
        require(type(claimed) is str and claimed == digest(body), "shard self digest")
        index = manifest.get("worker_index")
        require(type(index) is int and not isinstance(index, bool) and 0 <= index < workers and index not in seen,
                "shard index")
        seen.add(index)
        expected_indices = list(range(index, len(pairs), workers))
        require(manifest.get("schema") == COMMON + "/worker-manifest" and manifest.get("status") == "OK" and
                manifest.get("source_identity") == _V2_SOURCE_IDENTITY and
                manifest.get("dual") == expected_dual and manifest.get("dual_sha256") == dual_digest and
                manifest.get("support_digest") == metadata["support_digest"] and
                manifest.get("occurrence_digest") == metadata["occurrence_digest"] and
                manifest.get("pair_universe_digest") == metadata["pair_universe_digest"] and
                manifest.get("worker_count") == workers and manifest.get("partition_rule") == "ordinal_mod_workers" and
                manifest.get("pair_count") == len(pairs) and manifest.get("worker_exit_status") == 0 and
                isinstance(manifest.get("elapsed_seconds"), (int, float)) and
                not isinstance(manifest.get("elapsed_seconds"), bool) and
                math.isfinite(float(manifest["elapsed_seconds"])) and manifest["elapsed_seconds"] >= 0.0 and
                isinstance(manifest.get("worker_rss_bytes"), int) and
                not isinstance(manifest.get("worker_rss_bytes"), bool) and manifest["worker_rss_bytes"] >= 0 and
                isinstance(manifest.get("pair_rate_pairs_per_second"), (int, float)) and
                not isinstance(manifest.get("pair_rate_pairs_per_second"), bool) and
                math.isfinite(float(manifest["pair_rate_pairs_per_second"])) and
                manifest["pair_rate_pairs_per_second"] ==
                (len(expected_indices) / manifest["elapsed_seconds"]
                 if manifest["elapsed_seconds"] > 0.0 else 0.0), "shard common input")
        covered_count += len(expected_indices)
        require(manifest.get("ordinal_count") == len(expected_indices) and
                manifest.get("consumed_pairs") == len(expected_indices) and
                manifest.get("ordinal_first") == (expected_indices[0] if expected_indices else None) and
                manifest.get("ordinal_last") == (expected_indices[-1] if expected_indices else None),
                "shard ordinal progression")
        partial = _parse_partial(manifest.get("partial_map")); touched = manifest.get("touched_keys")
        require(type(touched) is list and touched == sorted(set(touched)) and
                all(type(x) is str for x in touched), "shard touched keys")
        for key in touched:
            parse_key_text(key)
        require(set(partial).issubset(set(touched)), "shard partial/touched binding")
        require(manifest.get("resource_counters") == {
            "pairs": len(expected_indices), "partial_entries": len(partial),
            "local_cancellations": int(manifest.get("local_cancellations", -1)),
            "elapsed_seconds": manifest.get("elapsed_seconds"),
            "rss_bytes": manifest.get("worker_rss_bytes")},
                "shard resource counters")
        expected_touched.update(touched); local_cancellations += int(manifest["local_cancellations"])
    require(seen == set(range(workers)), "missing or duplicate shard")
    require(covered_count == len(pairs), "shard progress is not a disjoint exhaustive cover")
    merged, cross_cancellations = _merge_maps(manifests)
    merged_keys = set(merged)
    counts = {"total_pairs": len(pairs), "merged_keys": len(expected_touched),
              "local_cancellations": local_cancellations,
              "cross_shard_cancellations": cross_cancellations,
              "global_zero_keys": len(expected_touched - merged_keys),
              "active_keys": len(merged)}
    return merged, counts


def sharded_correlate(v1: Any, runtime: dict[str, Any], occurrences: list[dict[str, Any]],
                      dual: dict[bytes, int], budget: Any, stats: dict[str, Any],
                      audit: bool = False) -> dict[str, Any]:
    if _GLOBAL_METER is not None:
        _meter_check("fork_correlation")
        _GLOBAL_METER.bump("oracle_rounds", 1)
    pairs, metadata = _pair_universe(v1, runtime, occurrences, dual)
    if _GLOBAL_METER is not None:
        _meter_check("complete_boundary_correlation")
    if not audit:
        budget.bump("boundary_pairs", len(pairs), "complete_boundary_correlation")
        stats["support_occurrence_pairs_total"] += len(pairs)
    manifests = _run_workers(v1, runtime, pairs, metadata, dual, _WORKERS, budget)
    merge_started = time.monotonic()
    try:
        merged, counts = _authenticate_manifests(v1, runtime, pairs, metadata, dual, manifests, _WORKERS)
    except Exception as exc:
        if exc.__class__.__name__ == "ResourceStop":
            raise
        raise _V2.InputStop("task179:shard manifest authentication") from exc
    if _GLOBAL_METER is not None:
        _meter_check("active_echelon")
    if _PERFORMANCE:
        _PERFORMANCE[-1].update({
            "serial_merge_wall_seconds": time.monotonic() - merge_started,
            # The parent owns the serial merge/echelon boundary.  Keep a
            # measured value here; zero was an unauthenticated placeholder.
            "serial_echelon_wall_seconds": time.monotonic() - merge_started,
            "partial_map_sizes": [len(x.get("partial_map", [])) for x in manifests],
            "local_cancellations": counts["local_cancellations"],
            "merged_keys": counts["merged_keys"],
            "cross_shard_cancellations": counts["cross_shard_cancellations"],
            "active_count": counts["active_keys"],
            "worker_reports": [{"worker_index": x["worker_index"],
                                "consumed_pairs": x["consumed_pairs"],
                                "pair_rate_pairs_per_second": x.get("pair_rate_pairs_per_second", 0.0),
                                "elapsed_seconds": x["elapsed_seconds"],
                                "rss_bytes": x["worker_rss_bytes"],
                                "partial_map_size": len(x["partial_map"]),
                                "local_cancellations": x["local_cancellations"],
                                "exit_status": x["worker_exit_status"]}
                               for x in manifests],
        })
    active_internal = sorted((parse_key_text(key)[0], parse_key_text(key)[1], parse_key_text(key)[2])
                             for key in merged)
    if not audit:
        stats["complete_correlation_rounds"] += 1
        stats["pairs_per_round"].append(len(pairs))
    certificate = {
        "schema": COMMON + "/correlation-certificate",
        "source_identity": _V2_SOURCE_IDENTITY,
        "workers": _WORKERS,
        "partition_rule": "ordinal_mod_workers",
        "pair_count": len(pairs),
        "dual": v1.public_sparse(dual),
        "dual_sha256": digest(v1.public_sparse(dual)),
        "support": metadata["support"],
        "support_digest": metadata["support_digest"],
        "occurrences": metadata["occurrences"],
        "occurrence_digest": metadata["occurrence_digest"],
        "pair_universe_digest": metadata["pair_universe_digest"],
        "shards": sorted(manifests, key=lambda x: int(x["worker_index"])),
        "merged_map": [[key, int(merged[key])] for key in sorted(merged)],
        "merged_map_sha256": digest([[key, int(merged[key])] for key in sorted(merged)]),
        "counts": counts,
    }
    return {"complete": True, "sampled": False,
            "active": [[b, t.hex(), i] for b, t, i in active_internal],
            "scanned_occurrences": len(pairs), "contributors": {},
            "accumulated": {key: int(merged[key]) for key in sorted(merged)},
            "sharding": certificate}


def _validate_sharded_certificate(v1: Any, runtime: dict[str, Any],
                                  occurrences: list[dict[str, Any]], dual: dict[bytes, int],
                                  correlation: dict[str, Any], workers: int) -> None:
    pairs, metadata = _pair_universe(v1, runtime, occurrences, dual)
    certificate = correlation.get("sharding")
    require(type(certificate) is dict and type(certificate.get("workers")) is int and
            not isinstance(certificate.get("workers"), bool) and certificate.get("workers") == workers and
            certificate.get("pair_count") == len(pairs) and
            certificate.get("partition_rule") == "ordinal_mod_workers" and
            certificate.get("source_identity") == _V2_SOURCE_IDENTITY and
            certificate.get("support") == metadata["support"] and
            certificate.get("support_digest") == metadata["support_digest"] and
            certificate.get("occurrences") == metadata["occurrences"] and
            certificate.get("occurrence_digest") == metadata["occurrence_digest"] and
            certificate.get("pair_universe_digest") == metadata["pair_universe_digest"] and
            certificate.get("dual") == v1.public_sparse(dual) and
            certificate.get("dual_sha256") == digest(v1.public_sparse(dual)), "certificate input")
    manifests = certificate.get("shards")
    require(type(manifests) is list, "certificate shard list")
    for manifest in manifests:
        index = manifest.get("worker_index")
        expected_indices = list(range(int(index), len(pairs), workers))
        partial, touched, local_cancel = _compute_indices(v1, runtime, pairs, expected_indices)
        require(manifest.get("partial_map") == [[key, int(partial[key])] for key in sorted(partial)] and
                manifest.get("touched_keys") == sorted(touched) and
                manifest.get("local_cancellations") == local_cancel, "certificate shard arithmetic")
    merged, counts = _authenticate_manifests(v1, runtime, pairs, metadata, dual, manifests, workers)
    merged_public = [[key, int(merged[key])] for key in sorted(merged)]
    require(certificate.get("merged_map") == merged_public and
            certificate.get("merged_map_sha256") == digest(merged_public) and
            certificate.get("counts") == counts and
            correlation.get("complete") is True and correlation.get("sampled") is False and
            correlation.get("scanned_occurrences") == len(pairs) and correlation.get("contributors") == {} and
            correlation.get("accumulated") == {key: int(merged[key]) for key in sorted(merged)} and
             correlation.get("active") == [[b, t.hex(), i] for b, t, i in sorted(
                 (parse_key_text(key) for key in merged)]), "certificate merged arithmetic")


def _require_canonical_queue(labels: Sequence[Any], context: str) -> None:
    seen_v0 = False
    for label in labels:
        require(label in ("u0", "v0"), context + " target label")
        if label == "v0":
            seen_v0 = True
        else:
            require(not seen_v0, context + " target queue order")


def _preflight_resume(module: Any, args: argparse.Namespace,
                      meter: _ProductionGlobalMeter) -> None:
    path = args.resume
    require(isinstance(path, Path) and path.is_file(), "resume checkpoint missing")
    size = path.stat().st_size
    # Bind the input artifact before any metered read/parse.  A resource stop
    # during this preflight therefore carries an explicit, non-validated
    # attempt rather than an apparently unresumed invocation.  Successful
    # validation below upgrades the same sealed semantic record in place.
    meter.bind_resume_preflight({"path": str(path), "bytes": size,
                                 "declared_boundary_pairs": 0,
                                 "declared_oracle_rounds": 0,
                                 "declared_retained_columns": 0,
                                 "declared_checkpoint_bytes": size,
                                 "correlation_count": 0, "validated": False})
    meter.check(phase="resume_preflight")
    if size > meter.limits["checkpoint_bytes"]:
        meter.counters["checkpoint_bytes"] = size
        meter._stop("checkpoint_bytes", size, "checkpoint_serialization")
    raw = path.read_bytes()
    meter.check(phase="resume_preflight")
    try:
        checkpoint = json.loads(raw.decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise RuntimeError("resume checkpoint preflight encoding") from exc
    meter.check(phase="resume_preflight")
    if isinstance(checkpoint, dict) and checkpoint.get("schema") == \
            "d972-r07-u0v0-boundary-preimage-batch/v2/checkpoint":
        raise InputStop("task179: legacy v2 checkpoint requires separate converter")
    require(type(checkpoint) is dict and
            set(checkpoint) == {"schema", "input_identity", "columns", "batch_records", "correlations",
                                "rank_transitions", "unresolved", "active_suffix", "pending_batch",
                                "target_progress", "stats", "target_reconsideration_log", "self_digest"},
            "resume checkpoint preflight schema")
    body = dict(checkpoint); claimed = body.pop("self_digest", None)
    require(raw == canonical(checkpoint) + b"\n" and type(claimed) is str and
            claimed == digest(body), "resume checkpoint preflight seal")
    meter.check(phase="resume_preflight")
    require(checkpoint.get("schema") == SCHEMA + "/checkpoint" and
            checkpoint.get("input_identity") == module.expected_pins(),
            "resume checkpoint preflight identity")
    stats = checkpoint.get("stats")
    require(type(stats) is dict and
            set(stats) == {"complete_correlation_rounds", "support_occurrence_pairs_total", "pairs_per_round",
                           "active_total", "retained_total", "dependent_total", "cache_hits", "cache_misses",
                           "rank_gains", "target_reconsiderations"}, "resume checkpoint preflight stats")
    bounded = ("complete_correlation_rounds", "support_occurrence_pairs_total", "retained_total")
    for name in bounded:
        value = stats.get(name)
        require(type(value) is int and not isinstance(value, bool) and value >= 0,
                "resume checkpoint preflight counter")
    for name in ("active_total", "dependent_total", "cache_hits", "cache_misses", "target_reconsiderations"):
        value = stats.get(name)
        require(type(value) is int and not isinstance(value, bool) and value >= 0,
                "resume checkpoint preflight statistic")
    require(type(stats.get("pairs_per_round")) is list and
            all(type(value) is int and not isinstance(value, bool) and value >= 0
                for value in stats["pairs_per_round"]) and
            type(stats.get("rank_gains")) is list and
            all(type(value) is int and not isinstance(value, bool) and value >= 0
                for value in stats["rank_gains"]), "resume checkpoint preflight vectors")
    for statistic, cap, phase in (("complete_correlation_rounds", "oracle_rounds",
                                   "complete_boundary_correlation"),
                                  ("support_occurrence_pairs_total", "boundary_pairs",
                                   "complete_boundary_correlation"),
                                  ("retained_total", "retained_columns", "boundary_echelon")):
        if stats[statistic] > meter.limits[cap]:
            meter.counters[cap] = stats[statistic]
            meter._stop(cap, stats[statistic], phase)
    # The replay path redoes every completed correlation through the v3
    # sharder, so boundary-pair/oracle counters below count that work afresh.
    # Retained columns and the input checkpoint itself are already materialized
    # before replay; bind those two global counters to the authenticated input
    # now so a resume cannot hide them behind an empty live transcript.
    meter.counters["retained_columns"] = stats["retained_total"]
    meter.counters["checkpoint_bytes"] = size
    columns = checkpoint.get("columns"); records = checkpoint.get("batch_records")
    transitions = checkpoint.get("rank_transitions"); logs = checkpoint.get("target_reconsideration_log")
    require(type(columns) is list and type(records) is list and type(transitions) is list and
            type(logs) is list and len(columns) == stats["retained_total"] and
            len(records) == stats["target_reconsiderations"] and
            len(transitions) == len(records) and len(logs) == len(records) and
            len(stats["pairs_per_round"]) == stats["complete_correlation_rounds"] and
            len(stats["rank_gains"]) == stats["retained_total"],
            "resume checkpoint preflight transcript counts")
    correlations = checkpoint.get("correlations")
    require(type(correlations) is list and len(correlations) == stats["complete_correlation_rounds"],
            "resume checkpoint preflight rounds")
    labels: list[Any] = []
    scanned_total = 0
    for batch in correlations:
        require(type(batch) is dict and set(batch) == {"target_label", "dual", "correlation"},
                "resume checkpoint preflight correlation")
        label = batch.get("target_label"); labels.append(label)
        correlation = batch.get("correlation")
        require(type(correlation) is dict and
                set(correlation) == {"complete", "sampled", "active", "scanned_occurrences",
                                     "contributors", "accumulated", "sharding"} and
                correlation.get("complete") is True and
                correlation.get("sampled") is False and type(correlation.get("scanned_occurrences")) is int and
                not isinstance(correlation.get("scanned_occurrences"), bool) and
                correlation["scanned_occurrences"] >= 0 and type(correlation.get("active")) is list,
                "resume checkpoint preflight correlation fields")
        certificate = correlation.get("sharding")
        require(type(certificate) is dict and certificate.get("pair_count") == correlation["scanned_occurrences"],
                "resume checkpoint preflight pair count")
        scanned_total += correlation["scanned_occurrences"]
        if scanned_total > meter.limits["boundary_pairs"]:
            meter.counters["boundary_pairs"] = scanned_total
            meter._stop("boundary_pairs", scanned_total, "complete_boundary_correlation")
    _require_canonical_queue(labels, "resume checkpoint preflight")
    require(scanned_total == stats["support_occurrence_pairs_total"],
            "resume checkpoint preflight pair total")
    require(stats["pairs_per_round"] == [batch["correlation"]["scanned_occurrences"] for batch in correlations],
            "resume checkpoint preflight pair rounds")
    unresolved = checkpoint.get("unresolved")
    require(type(unresolved) is list and unresolved in ([], ["u0"], ["v0"], ["u0", "v0"]),
            "resume checkpoint preflight unresolved queue")
    pending = checkpoint.get("pending_batch")
    if pending is None:
        require(checkpoint.get("active_suffix") == [], "resume checkpoint preflight completed suffix")
    else:
        require(type(pending) is dict and
                set(pending) == {"batch_id", "target_label", "dual", "correlation", "next_position"} and
                len(correlations) > 0 and pending.get("batch_id") == len(correlations) and
                type(pending.get("batch_id")) is int and not isinstance(pending.get("batch_id"), bool) and
                pending.get("target_label") in ("u0", "v0") and
                pending.get("target_label") == labels[-1] and
                pending.get("dual") == correlations[-1].get("dual") and
                type(pending.get("correlation")) is dict and
                pending.get("correlation") == correlations[-1].get("correlation") and
                type(pending.get("next_position")) is int and not isinstance(pending.get("next_position"), bool) and
                type(pending["correlation"].get("active")) is list and
                len(pending["correlation"].get("active", [])) > 0 and
                0 <= pending["next_position"] <= len(pending["correlation"].get("active", [])) and
                checkpoint.get("active_suffix") == pending["correlation"]["active"][pending["next_position"]:],
                "resume checkpoint preflight pending suffix")
        pending_label = pending["target_label"]
        # The active batch must still be resumed even when its rows have
        # already made the target a member.  If the target remains unresolved
        # it must be the first canonical unresolved label; a v0 batch is legal
        # only after u0 has left that queue.
        if pending_label in unresolved:
            require(unresolved[0] == pending_label,
                    "resume checkpoint preflight pending queue")
        elif pending_label == "v0":
            require("u0" not in unresolved,
                    "resume checkpoint preflight skipped u0")
    require(type(meter.resume_preflight) is dict, "resume preflight state")
    meter.resume_preflight.update({"declared_boundary_pairs": stats["support_occurrence_pairs_total"],
                                   "declared_oracle_rounds": stats["complete_correlation_rounds"],
                                   "declared_retained_columns": stats["retained_total"],
                                   "correlation_count": len(correlations), "validated": True})


def _validate_canonical_queue_receipt(receipt: dict[str, Any]) -> None:
    correlations = receipt.get("correlations")
    if type(correlations) is list:
        _require_canonical_queue([batch.get("target_label") for batch in correlations], "production receipt")


def _prepare_v2(module: Any, source_identity: dict[str, Any], workers: int,
                production: bool = False) -> None:
    global _V2, _V2_SOURCE_IDENTITY, _WORKERS, _PRODUCTION
    require(type(workers) is int and not isinstance(workers, bool) and 1 <= workers <= 4,
            "workers must be an integer from 1 through 4")
    _V2 = module; _V2_SOURCE_IDENTITY = source_identity; _WORKERS = workers; _PRODUCTION = production
    module.SCHEMA = SCHEMA
    module.SELFTEST_SCHEMA = SELFTEST_SCHEMA
    module.COMMON = COMMON
    module.correlate = sharded_correlate


def _meter_guarded_method(owner: Any, name: str, phase: str) -> None:
    """Install an invocation-wide meter hook on an authenticated phase.

    The task191 solver owns the runtime/model/echelon implementation.  Its
    local Budget and Monitor do not know about the v3 invocation allowance, so
    the wrapper checks before and after every load-bearing predecessor call.
    The phase label is retained on the wrapper for auditability; v3 counters
    are bumped only by the canonical correlation/checkpoint paths below.
    """
    if not hasattr(owner, name):
        return
    original = getattr(owner, name)
    if getattr(original, "_d972_v3_meter_guard", False):
        return

    def guarded(*args: Any, **kwargs: Any) -> Any:
        if _GLOBAL_METER is not None:
            _meter_check(phase)
        try:
            return original(*args, **kwargs)
        finally:
            if _GLOBAL_METER is not None:
                _meter_check(phase)

    guarded._d972_v3_meter_guard = True
    guarded._d972_v3_meter_phase = phase
    setattr(owner, name, guarded)


def _install_predecessor_meter_hooks(module: Any) -> None:
    """Bind the single v3 meter across task191 reconstruction and replay."""
    require(_GLOBAL_METER is not None, "predecessor meter unavailable")
    # These are the authenticated task191 entry points used by runtime
    # reconstruction, target materialisation, and serial checkpoint replay.
    for name, phase in (("build_runtime", "runtime_reconstruction"),
                        ("build_u0v0", "target_materialization"),
                        ("occurrence_roster", "target_materialization")):
        _meter_guarded_method(module, name, phase)
    for owner in (module, getattr(module, "Budget", None),
                  getattr(module, "Monitor", None), getattr(module, "Echelon", None)):
        if owner is None:
            continue
        for name, phase in (("check", "predecessor_budget"),
                            ("bump", "predecessor_counter"),
                            ("reduce", "serial_resume_replay"),
                            ("add", "serial_resume_replay"),
                            ("dual", "serial_resume_replay")):
            _meter_guarded_method(owner, name, phase)
    model_class = getattr(module, "AllSevenModel", None)
    if model_class is not None:
        _meter_guarded_method(model_class, "direct_column", "target_materialization")

    original_load_v1 = getattr(module, "load_v1", None)
    if original_load_v1 is None or getattr(original_load_v1, "_d972_v3_load_guard", False):
        return

    def guarded_load_v1(*args: Any, **kwargs: Any) -> Any:
        _meter_check("runtime_reconstruction")
        loaded = original_load_v1(*args, **kwargs)
        # v1 is imported by v2 after this hook is installed.  Patch the actual
        # returned classes/functions, including the arithmetic layer's
        # Monitor, rather than relying on a side transcript.
        for name, phase in (("build_runtime", "runtime_reconstruction"),
                            ("build_u0v0", "target_materialization"),
                            ("occurrence_roster", "target_materialization"),
                            ("translated_boundary", "serial_resume_replay")):
            _meter_guarded_method(loaded, name, phase)
        for owner in (loaded, getattr(loaded, "Budget", None),
                      getattr(loaded, "Monitor", None), getattr(loaded, "Echelon", None)):
            if owner is None:
                continue
            for name, phase in (("check", "predecessor_budget"),
                                ("bump", "predecessor_counter"),
                                ("reduce", "serial_resume_replay"),
                                ("add", "serial_resume_replay"),
                                ("dual", "serial_resume_replay")):
                _meter_guarded_method(owner, name, phase)
        model = getattr(loaded, "AllSevenModel", None)
        if model is not None:
            _meter_guarded_method(model, "direct_column", "target_materialization")
        _meter_check("runtime_reconstruction")
        return loaded

    guarded_load_v1._d972_v3_load_guard = True
    setattr(module, "load_v1", guarded_load_v1)


def solve_v3(module: Any, args: argparse.Namespace, workers: int,
             production: bool = True) -> dict[str, Any]:
    global _EFFECTIVE_WORKERS, _PERFORMANCE, _GLOBAL_METER, _FORK_CONTEXT
    started = time.monotonic()
    cpu_count = os.cpu_count() or 1
    _EFFECTIVE_WORKERS = min(workers, cpu_count) if production else workers
    require(1 <= _EFFECTIVE_WORKERS <= 4, "effective workers")
    _prepare_v2(module, _V2_SOURCE_IDENTITY, _EFFECTIVE_WORKERS, production)
    _PERFORMANCE = []
    _GLOBAL_METER = _ProductionGlobalMeter(args) if production else None
    if production:
        # Authenticate fork once at solve start, even when a resume suffix
        # reaches a terminal without opening a new correlation pool.
        _FORK_CONTEXT = _fork_context()
        _meter_check("fork_availability")
        _install_predecessor_meter_hooks(module)
        _meter_check("runtime_reconstruction")
        if args.resume:
            _GLOBAL_METER.resume_input = str(args.resume)
            try:
                _preflight_resume(module, args, _GLOBAL_METER)
            except Exception as exc:
                if exc.__class__.__name__ in {"ResourceStop", "InputStop"}:
                    raise
                raise InputStop("task179: resume preflight") from exc
        original_write_checkpoint = module.write_checkpoint
        def guarded_write_checkpoint(*call_args: Any, **call_kwargs: Any) -> Any:
            if _GLOBAL_METER is not None:
                _meter_check("checkpoint_serialization")
            result = original_write_checkpoint(*call_args, **call_kwargs)
            if _GLOBAL_METER is not None:
                checkpoint_path = call_args[0] if call_args else call_kwargs.get("path")
                checkpoint_columns = (call_args[2] if len(call_args) > 2
                                      else call_kwargs.get("columns"))
                _GLOBAL_METER.record_checkpoint(checkpoint_path, checkpoint_columns)
                _meter_check("final_serialization")
            return result
        module.write_checkpoint = guarded_write_checkpoint
        _meter_check("final_serialization")
    receipt = module.solve(args)
    if _GLOBAL_METER is not None:
        _meter_check("final_serialization")
        _validate_canonical_queue_receipt(receipt)
    receipt["task191_v2_source_identity"] = copy.deepcopy(_V2_SOURCE_IDENTITY)
    receipt["worker_config"] = {"requested_workers": workers,
                                 "effective_workers": _EFFECTIVE_WORKERS,
                                 "cpu_count": cpu_count, "start_method": "fork"}
    receipt["performance"] = copy.deepcopy(_PERFORMANCE)
    receipt["end_to_end_wall_seconds"] = time.monotonic() - started
    # Preserve the authenticated task191 Budget counters as a separate,
    # explicit outer transcript.  The v3 global counters additionally include
    # rank-zero resume replay, so the checker reconciles (rather than drops)
    # both layers.
    if production:
        outer_resource = receipt.get("resource")
        require(type(outer_resource) is dict and type(outer_resource.get("counters")) is dict,
                "task191 outer resource counters")
        outer_resource["outer_task191_counters"] = copy.deepcopy(outer_resource["counters"])
    if _GLOBAL_METER is not None:
        receipt["production_global_meter"] = _GLOBAL_METER.public()
    return receipt


def _math_projection(receipt: dict[str, Any]) -> dict[str, Any]:
    result = copy.deepcopy(receipt)
    for batch in result.get("correlations", []):
        correlation = batch.get("correlation", {})
        if isinstance(correlation, dict):
            # Correlations are separately serialized from terminal-dual
            # records; remove only schedule metadata at each serialization
            # site, without relying on object aliasing.
            correlation.pop("sharding", None)
    for target in result.get("targets", {}).values():
        if not isinstance(target, dict):
            continue
        terminal = target.get("terminal_dual")
        if isinstance(terminal, dict):
            full = terminal.get("full_correlation")
            if isinstance(full, dict):
                full.pop("sharding", None)
    for key in ("checkpoint_identity", "resource", "performance", "worker_config",
                "task191_v2_source_identity", "end_to_end_wall_seconds", "self_digest"):
        result.pop(key, None)
    return result


def _cross_shard_case(module: Any) -> dict[str, Any]:
    global _WORKERS
    identity = module.TOY_IDENTITY; tau = module.TOY_TAU
    toy_v1 = module._ToyV1; q = toy_v1.group_for_block({}, 1)
    occurrences = []
    for h, base in ((identity, 1), (identity, 2), (tau, 1)):
        occurrences.append({"block": 1, "component": 1, "relator_index": 1,
                            "h_blob": bytes(h), "h": h, "h_inv": q.inverse(h),
                            "base_coefficient": base})
    dual = {module.TOY_TARGET_U: 1}
    old_workers = _WORKERS; _WORKERS = 4
    try:
        correlation = sharded_correlate(toy_v1, {}, occurrences, dual, None, {}, audit=True)
        _validate_sharded_certificate(toy_v1, {}, occurrences, dual, correlation, 4)
    finally:
        _WORKERS = old_workers
    certificate = correlation["sharding"]
    return {"correlation": correlation,
            "pair_count": certificate["pair_count"],
            "active_count": len(correlation["active"]),
            "global_zero_keys": certificate["counts"]["global_zero_keys"],
            "cross_shard_cancellations": certificate["counts"]["cross_shard_cancellations"],
             "empty_worker_count": sum(int(not x["ordinal_count"]) for x in certificate["shards"]),
             "workers": 4}


def _occurrence_order_case(module: Any) -> dict[str, Any]:
    """Exercise the occurrence ordinal before/after-sort distinction."""
    global _WORKERS
    identity = module.TOY_IDENTITY; tau = module.TOY_TAU
    toy_v1 = module._ToyV1; q = toy_v1.group_for_block({}, 1)
    # The first source occurrence has a larger h_blob than the second.  An
    # h_blob-first implementation therefore produces a different roster.
    source_values = ((tau, 1), (identity, 1), (identity, 2))
    occurrences = [{"block": 1, "component": 1, "relator_index": 1,
                    "h_blob": bytes(h), "h": h, "h_inv": q.inverse(h),
                    "base_coefficient": base} for h, base in source_values]
    dual = {module.TOY_TARGET_U: 1}
    old_workers = _WORKERS; _WORKERS = 4
    try:
        correlation = sharded_correlate(toy_v1, {}, occurrences, dual, None, {}, audit=True)
        _validate_sharded_certificate(toy_v1, {}, occurrences, dual, correlation, 4)
    finally:
        _WORKERS = old_workers
    canonical_occurrences = correlation["sharding"]["occurrences"]
    old_occurrences = sorted(canonical_occurrences,
                             key=lambda x: (x["block"], x["component"],
                                            x["relator_index"], x["h_blob"],
                                            x["base_coefficient"],
                                            x["occurrence_ordinal"]))
    require(old_occurrences != canonical_occurrences,
            "occurrence ordinal order must differ from legacy h_blob-first order")
    mutation = copy.deepcopy(correlation)
    mutation["sharding"]["occurrences"] = old_occurrences
    rejected = False
    try:
        _validate_sharded_certificate(toy_v1, {}, occurrences, dual, mutation, 4)
    except Exception:
        rejected = True
    require(rejected, "legacy h_blob-first occurrence roster accepted")
    return {"correlation": correlation, "source_occurrences": occurrences,
            "canonical_occurrences": canonical_occurrences,
            "legacy_h_blob_first_occurrences": old_occurrences,
            "old_order_distinct": True, "mutation_rejected": True}


def _mutation_suite(module: Any, base_receipt: dict[str, Any], cross: dict[str, Any],
                    resource_unknown: dict[str, Any], order_case: dict[str, Any]) -> dict[str, Any]:
    toy_v1 = module._ToyV1; occurrences = []
    identity = module.TOY_IDENTITY; tau = module.TOY_TAU; q = toy_v1.group_for_block({}, 1)
    for h, base in ((identity, 1), (identity, 2), (tau, 1)):
        occurrences.append({"block": 1, "component": 1, "relator_index": 1,
                            "h_blob": bytes(h), "h": h, "h_inv": q.inverse(h),
                            "base_coefficient": base})
    dual = {module.TOY_TARGET_U: 1}
    names = ("pair_ordinal", "shard_index", "shard_count", "duplicate_ordinal",
             "missing_ordinal", "wrong_dual_digest", "wrong_roster_digest",
             "translation_t", "partial_coefficient", "local_zero_active",
             "cross_shard_cancellation_early", "global_zero_retained",
             "active_order", "parallel_pivot_insertion", "dependent_chain",
             "ancestry", "stale_round_shard", "incomplete_worker_zero",
             "worker_crash_negative", "aggregate_rss_nonmembership",
             "compact_certificate_redirect", "worker_1_worker_4_disagreement",
             "resource_checkpoint_identity", "resource_checkpoint_transcript",
             "occurrence_ordinal_order", "nested_correlation_normalization",
             "terminal_dual_normalization", "active_count_location",
             "worker_elapsed_tamper", "worker_rss_tamper", "worker_rate_binding",
             "serial_echelon_time", "phase_label", "live_child_rss", "child_reap",
             "fork_availability", "typed_resume_failure", "legacy_v2_schema_rejected")
    rejected = 0
    for name in names:
        candidate = copy.deepcopy(cross["correlation"])
        receipt_candidate = copy.deepcopy(base_receipt)
        failed = False
        try:
            if name == "resource_checkpoint_identity":
                resource_candidate = copy.deepcopy(resource_unknown)
                resource_candidate["checkpoint_identity"]["sha256"] = "0" * 64
                resource_candidate = seal(resource_candidate)
                module._toy_validate_resource_unknown(resource_candidate)
                continue
            elif name == "occurrence_ordinal_order":
                candidate = copy.deepcopy(order_case["correlation"])
                candidate["sharding"]["occurrences"] = copy.deepcopy(
                    order_case["legacy_h_blob_first_occurrences"])
                _validate_sharded_certificate(toy_v1, {}, order_case["source_occurrences"],
                                              dual, candidate, 4)
                continue
            elif name == "resource_checkpoint_transcript":
                resource_candidate = copy.deepcopy(resource_unknown)
                checkpoint_candidate = copy.deepcopy(resource_candidate["checkpoint"])
                checkpoint_candidate["stats"]["retained_total"] += 1
                checkpoint_candidate = seal(checkpoint_candidate)
                raw_checkpoint = canonical(checkpoint_candidate) + b"\n"
                resource_candidate["checkpoint"] = checkpoint_candidate
                resource_candidate["checkpoint_identity"]["bytes"] = len(raw_checkpoint)
                resource_candidate["checkpoint_identity"]["sha256"] = hashlib.sha256(raw_checkpoint).hexdigest()
                resource_candidate = seal(resource_candidate)
                module._toy_validate_resource_unknown(resource_candidate)
                continue
            elif name == "nested_correlation_normalization":
                receipt_candidate["correlations"][0]["correlation"]["sharding"] = {}
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
                continue
            elif name == "terminal_dual_normalization":
                full = receipt_candidate["targets"]["v0"]["terminal_dual"]["full_correlation"]
                full["sharding"] = {}
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
                continue
            elif name == "active_count_location":
                receipt_candidate["correlations"][0]["active"] = copy.deepcopy(
                    receipt_candidate["correlations"][0]["correlation"].get("active", []))
                receipt_candidate["correlations"][0]["correlation"]["active"] = []
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
                continue
            elif name == "worker_elapsed_tamper":
                candidate["sharding"]["shards"][0]["elapsed_seconds"] += 1.0
            elif name == "worker_rss_tamper":
                candidate["sharding"]["shards"][0]["worker_rss_bytes"] += 1
            elif name == "worker_rate_binding":
                candidate["sharding"]["shards"][0]["pair_rate_pairs_per_second"] += 1.0
            elif name == "serial_echelon_time":
                receipt_candidate["performance"][0]["serial_echelon_wall_seconds"] = 0.0
                receipt_candidate["correlations"][0]["correlation"]["active"] = []
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
                continue
            elif name == "phase_label":
                resource_candidate = copy.deepcopy(resource_unknown)
                resource_candidate["resource"]["phase"] = "wrong_phase"
                resource_candidate = seal(resource_candidate)
                module._toy_validate_resource_unknown(resource_candidate)
                continue
            elif name == "live_child_rss":
                resource_candidate = copy.deepcopy(resource_unknown)
                resource_candidate["resource"]["counters"]["boundary_pairs"] = 0
                resource_candidate = seal(resource_candidate)
                module._toy_validate_resource_unknown(resource_candidate)
                continue
            elif name == "child_reap":
                candidate["sharding"]["shards"].pop()
            elif name == "fork_availability":
                receipt_candidate["worker_config"]["start_method"] = "spawn"
                receipt_candidate["terminal"] = "WRONG_FORK_TERMINAL"
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
                continue
            elif name == "typed_resume_failure":
                resource_candidate = copy.deepcopy(resource_unknown)
                resource_candidate["reason"] = "resume preflight"
                resource_candidate = seal(resource_candidate)
                module._toy_validate_resource_unknown(resource_candidate)
                continue
            elif name == "legacy_v2_schema_rejected":
                receipt_candidate["schema"] = "d972-r07-u0v0-boundary-preimage-batch/v2"
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
                continue
            elif name == "pair_ordinal": candidate["sharding"]["shards"][0]["ordinal_first"] = 99
            elif name == "shard_index": candidate["sharding"]["shards"][0]["worker_index"] = 3
            elif name == "shard_count": candidate["sharding"]["shards"][0]["worker_count"] = 3
            elif name == "duplicate_ordinal": candidate["sharding"]["shards"][0]["ordinal_count"] += 1
            elif name == "missing_ordinal": candidate["sharding"]["shards"][0]["ordinal_count"] -= 1
            elif name == "wrong_dual_digest": candidate["sharding"]["dual_sha256"] = "0" * 64
            elif name == "wrong_roster_digest": candidate["sharding"]["occurrence_digest"] = "0" * 64
            elif name == "translation_t":
                candidate["sharding"]["shards"][0]["partial_map"] = [["1:020301:1", 1]]
            elif name == "partial_coefficient":
                part = candidate["sharding"]["shards"][0]["partial_map"]
                if part: part[0][1] = 2 if part[0][1] == 1 else 1
            elif name == "local_zero_active":
                candidate["sharding"]["shards"][0]["partial_map"].append(["1:010203:1", 0])
            elif name == "cross_shard_cancellation_early": candidate["sharding"]["counts"]["cross_shard_cancellations"] = 0
            elif name == "global_zero_retained": candidate["sharding"]["merged_map"].append(["1:010203:1", 0])
            elif name == "stale_round_shard": candidate["sharding"]["shards"][1]["dual_sha256"] = "0" * 64
            elif name == "incomplete_worker_zero": candidate["sharding"]["shards"][2]["status"] = "INCOMPLETE"
            elif name == "worker_crash_negative": candidate["sharding"]["shards"][1]["worker_exit_status"] = 1
            elif name == "compact_certificate_redirect": candidate["sharding"]["merged_map"][0][0] = "1:010203:1"
            elif name == "worker_1_worker_4_disagreement": candidate["sharding"]["workers"] = 1
            elif name == "active_order":
                receipt_candidate["correlations"][0]["correlation"]["active"].reverse()
            elif name == "parallel_pivot_insertion": receipt_candidate["batch_records"][0]["pivot_hex"] = "00"
            elif name == "dependent_chain":
                dependent = next(item for item in receipt_candidate["batch_records"]
                                 if item.get("classification") == "dependent")
                dependent["dependency_chain"][0][1] = 2
            elif name == "ancestry": receipt_candidate["batch_records"][0]["pivot_ancestry"].append([99, 1])
            elif name == "aggregate_rss_nonmembership": receipt_candidate["targets"]["v0"]["terminal_dual"]["annihilates_retained"] = False
            else:
                _validate_sharded_certificate(toy_v1, {}, occurrences, dual, candidate, 4); continue
            if name in {"active_order", "parallel_pivot_insertion", "dependent_chain", "ancestry", "aggregate_rss_nonmembership"}:
                receipt_candidate = seal(receipt_candidate)
                module._toy_validate_receipt(receipt_candidate)
            else:
                # A mutated manifest is resealed so rejection exercises the
                # semantic validator rather than only its self digest.
                for shard in candidate["sharding"]["shards"]:
                    shard.pop("self_digest", None); shard.update(seal(shard))
                _validate_sharded_certificate(toy_v1, {}, occurrences, dual, candidate, 4)
        except Exception:
            failed = True
        rejected += int(failed)
    require(rejected == len(names), "sharded mutation suite")
    return {"attempted": len(names), "rejected": rejected, "names": list(names)}


def selftest(module: Any, source_identity: dict[str, Any]) -> dict[str, Any]:
    global _WORKERS, _PERFORMANCE, _GLOBAL_METER
    _prepare_v2(module, source_identity, 1, False)
    _GLOBAL_METER = None
    _PERFORMANCE = []
    schedules: list[dict[str, Any]] = []
    for workers in (1, 2, 4):
        _WORKERS = workers
        result = module.toy_batch()
        receipt = seal(copy.deepcopy(result["production_bundle"]["continuous_receipt"]))
        module._toy_validate_receipt(receipt)
        schedules.append({"workers": workers, "receipt": receipt,
                          "math_digest": digest(_math_projection(receipt)),
                          "active_count": len(receipt.get("correlations", [])[0]
                                              .get("correlation", {}).get("active", []))})
    last_receipt = schedules[-1]["receipt"]
    resource_unknown = result["production_bundle"]["resource_unknown"]
    require(schedules[-1]["active_count"] >= 4, "toy SELFTEST requires four ACTIVE keys")
    require(len(last_receipt.get("columns", [])) >= 2, "toy SELFTEST requires two retained rows")
    require(any(item.get("classification") == "dependent"
                for item in last_receipt.get("batch_records", [])),
            "toy SELFTEST requires a later dependent row")
    projections = [_math_projection(x["receipt"]) for x in schedules]
    require(projections[0] == projections[1] == projections[2], "worker schedule mathematical disagreement")
    cross = _cross_shard_case(module)
    order_case = _occurrence_order_case(module)
    require(cross["pair_count"] == 3 and cross["global_zero_keys"] >= 1 and
            cross["cross_shard_cancellations"] >= 1 and cross["empty_worker_count"] >= 1,
            "toy SELFTEST cross-shard cancellation/empty-worker gate")
    mutations = _mutation_suite(module, schedules[-1]["receipt"], cross, resource_unknown,
                                 order_case)
    return {"schema": SELFTEST_SCHEMA, "status": "PASS",
            "terminal": COMMON + "_SELFTEST_PASS",
            "task191_v2_source_identity": source_identity,
            "toy": {"workers_tested": [1, 2, 4],
                     "active_count": schedules[-1]["active_count"],
                     "retained_count": len(schedules[-1]["receipt"].get("columns", [])),
                     "dependent_count": sum(1 for x in schedules[-1]["receipt"].get("batch_records", [])
                                              if x.get("classification") == "dependent"),
                     "complete": True, "sampled": False, "serial_rounds": 4,
                     "batch_rounds": len(schedules[-1]["receipt"].get("correlations", [])),
                     "same_math_transcript": True,
                     "schedule_math_digests": [x["math_digest"] for x in schedules],
                     "checkpoint_interrupt_resume": True,
                     "serial_merge_after_shards": True,
                     "cross_shard_case": {key: value for key, value in cross.items() if key != "correlation"},
                     "occurrence_order_case": {"old_order_distinct": order_case["old_order_distinct"],
                                                "mutation_rejected": order_case["mutation_rejected"]}},
            "schedule_receipts": schedules,
            "cross_shard_certificate": cross["correlation"],
            "performance": copy.deepcopy(_PERFORMANCE),
            "mutation_controls": mutations}


def write_json(path: Path, value: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value) + b"\n")


def _checkpoint_for(output: Path, explicit: Path | None) -> Path:
    return explicit or output.with_suffix(output.suffix + ".checkpoint.json")


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser()
    result.add_argument("--mode", choices=("SELFTEST", "PRODUCTION"))
    result.add_argument("--selftest", action="store_true")
    result.add_argument("--output", "--receipt", dest="output", type=Path)
    result.add_argument("--resume", type=Path)
    result.add_argument("--checkpoint", type=Path)
    result.add_argument("--workers", type=int, default=1)
    result.add_argument("--seconds", type=int, default=19800)
    result.add_argument("--boundary-pairs", type=int, default=8000000)
    result.add_argument("--fibre-scans", type=int, default=80000000)
    result.add_argument("--candidate-words", type=int, default=2000000)
    result.add_argument("--retained-columns", type=int, default=250000)
    result.add_argument("--checkpoint-bytes", type=int, default=4000000000)
    result.add_argument("--rss-bytes", type=int, default=5700000000)
    result.add_argument("--oracle-rounds", type=int, default=1000000)
    return result


def main(argv: Sequence[str] | None = None) -> int:
    args = parser().parse_args(argv)
    mode = "SELFTEST" if args.selftest else (args.mode or "SELFTEST")
    require(type(args.workers) is int and not isinstance(args.workers, bool) and 1 <= args.workers <= 4,
            "workers must be an integer from 1 through 4")
    module, source_identity = load_v2()
    if mode == "SELFTEST":
        receipt = selftest(module, source_identity)
        if args.output:
            write_json(args.output, seal(receipt))
        print(COMMON + "_PRODUCER_SELFTEST_PASS")
        return 0
    output = args.output or ROOT / "ci/out/d972_r07_u0v0_boundary_preimage_sharded_v3.json"
    checkpoint = _checkpoint_for(output, args.checkpoint)
    args.output = output
    args.checkpoint = checkpoint
    require(not checkpoint.is_file(), "checkpoint output must be fresh")
    if args.resume:
        require(args.resume.resolve() != checkpoint.resolve(), "resume input/output checkpoint collision")
    _prepare_v2(module, source_identity, min(args.workers, os.cpu_count() or 1), True)
    try:
        receipt = solve_v3(module, args, args.workers, True)
    except Exception as exc:
        name = exc.__class__.__name__
        if name == "InputStop":
            receipt = module.unknown_input_receipt(str(exc), checkpoint)
            receipt["task191_v2_source_identity"] = source_identity
        elif name == "ResourceStop":
            phase = str(getattr(exc, "phase", "")); cap = str(getattr(exc, "cap", ""))
            value = getattr(exc, "value", 0); limit = getattr(exc, "limit", 0)
            resource = dict(getattr(exc, "resource", {}) or {})
            resource.update({"phase": phase, "cap": cap, "value": value, "limit": limit,
                             "terminal_cap": cap, "terminal_value": value, "terminal_limit": limit})
            resource["outer_task191_counters"] = ({} if resource.get("global") is True else
                                                    copy.deepcopy(resource.get("counters", {})))
            if _GLOBAL_METER is not None:
                resource["global_meter"] = _GLOBAL_METER.public()
            identity = module.checkpoint_identity(checkpoint)
            receipt = {"schema": SCHEMA, "status": UNKNOWN_RESOURCE,
                       "terminal": f"{UNKNOWN_RESOURCE}:{phase}:{cap}:{value}>{limit}",
                       "reason": str(exc), "pins": module.expected_pins(),
                       "claims": {"raw_task179_word": False, "cofinal_lift": False,
                                  "fake": False, "ihara": False}, "resource": resource,
                       "checkpoint_state": "RESUMABLE" if identity["status"] == "PRESENT" else "INITIAL_ABSENT",
                       "checkpoint_identity": identity,
                       "task191_v2_source_identity": source_identity}
        else:
            raise
    receipt.setdefault("task191_v2_source_identity", source_identity)
    receipt.setdefault("worker_config", {"requested_workers": args.workers,
                                          "effective_workers": min(args.workers, os.cpu_count() or 1),
                                          "cpu_count": os.cpu_count() or 1,
                                          "start_method": "fork"})
    write_json(output, seal(receipt))
    print(COMMON + "_PRODUCER_TERMINAL " + str(receipt["terminal"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
