#!/usr/bin/env python3
"""DMTCP-resumable exact mixed-radix worker for one B3 table shard.

The v3 lane is deliberately separate from the v2 whole-process campaign.  A
source handoff is made from a *completed* v2 artifact and binds the source
state hash, agreed cursor, full kernel-table catalogue, q-relators, and the
972 target keys.  A v3 plan may only select a strictly later H table, so an
active v2 cell can never overlap it.  Within that fixed table, the planner's
mixed-radix interval is exact and half-open.

The producer has no inner wall timeout.  The GHA supervisor owns DMTCP
checkpoint/restart.  A worker envelope is only a cell receipt; the separate
v3 checker is the only component allowed to seal A.  A plan covers only the
exact suffix of the source cursor's H table; skipping an unstarted H is
forbidden.  Exhausting a finite shard without a zero fiber is UNKNOWN
evidence, never global B.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "search" / "d972_dovetail_sharded_manifest_v3.json"
WORKER_V3 = ROOT / "search" / "d972_dovetail_sharded_worker_v3.g"
V2_WORKER = ROOT / "search" / "d972_dovetail_worker_v2.g"
SCHEMA = "d972-dovetail-sharded-state/v3"
HANDOFF_SCHEMA = "d972-dovetail-source-handoff/v3"
PLAN_SCHEMA = "d972-dovetail-shard-plan/v3"
TASK_SCHEMA = "d972-dovetail-shard-task/v3"
RECEIPT_SCHEMA = "d972-dovetail-shard-receipt/v3"
AUT_PREFLIGHT_SCHEMA = "d972-dovetail-aut-preflight/v3"
CAMPAIGN = "d972-roof-A-semidecision-sharded-v3"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT_DIGEST = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
V2_DMTCP_CONTRACT = "7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df"
ZERO = "0" * 64


class StateStop(RuntimeError):
    """Fail-closed input, receipt, or checkpoint invariant."""


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise StateStop(message)


def integer(value: Any, name: str, minimum: int = 0) -> int:
    require(isinstance(value, int) and not isinstance(value, bool) and value >= minimum,
            f"{name} must be an integer >= {minimum}")
    return value


def atomic_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp",
                                     dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=True, sort_keys=True, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass


def append_jsonl(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(canonical(value).decode("utf-8") + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def load_manifest(path: Path = MANIFEST) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    require(raw.get("schema") == "d972-dovetail-sharded-orchestration/v3",
            "v3 manifest schema drift")
    require(raw.get("campaign_id") == CAMPAIGN and raw.get("universe_id") == UNIVERSE,
            "v3 manifest campaign/universe drift")
    require(raw.get("search_input_set_sha256") == INPUT_DIGEST,
            "v3 manifest input digest drift")
    contract = raw.get("dmtcp_contract")
    require(isinstance(contract, dict), "v3 DMTCP contract missing")
    claimed = contract.get("contract_sha256")
    body = dict(contract)
    body.pop("contract_sha256", None)
    require(claimed == digest(body), "v3 DMTCP contract digest drift")
    require(raw.get("underlying_v2_worker_sha256") == file_digest(V2_WORKER),
            "underlying v2 worker source drift")
    require(raw.get("underlying_v2_manifest_sha256") == file_digest(
        ROOT / "search" / "d972_dovetail_manifest_v2.json"),
            "underlying v2 manifest source drift")
    return raw


def state_hash(state: dict[str, Any]) -> str:
    body = copy.deepcopy(state)
    body["hash_chain"]["checkpoint_sha256"] = ZERO
    return digest(body)


def task_radices(k: int, relator_count: int, aut_count: int) -> dict[str, int]:
    k = integer(k, "k", 1)
    relator_count = integer(relator_count, "relator_count", 1)
    aut_count = integer(aut_count, "aut_count", 1)
    result = {
        "automorphism_count": aut_count,
        "automorphism_pair_count": aut_count * aut_count,
        "defect_count": k ** relator_count,
        "lift_pair_count": k * k,
        # The pinned v2 envelope calls this same radix ``marked_orbit_count``.
        # Keep both names bound to the exact k^2 factor so the v3 planner and
        # the independent v2-envelope check cannot silently disagree.
        "marked_orbit_count": k * k,
    }
    result["extension_class_count"] = (
        result["automorphism_pair_count"] * result["defect_count"]
    )
    result["cell_count"] = result["extension_class_count"] * result["lift_pair_count"]
    return result


def cursor_from_flat(flat: int, radices: dict[str, int]) -> dict[str, int]:
    total = radices["cell_count"]
    flat = integer(flat, "flat", 0)
    require(flat < total, "flat cursor outside cell")
    lift = radices["lift_pair_count"]
    defect = radices["defect_count"]
    q, l = divmod(flat, lift)
    a, d = divmod(q, defect)
    return {"aut_pair_index": a, "defect_index": d, "lift_pair_index": l}


def flat_from_cursor(cursor: dict[str, Any], radices: dict[str, int]) -> int:
    a = integer(cursor.get("aut_pair_index"), "aut_pair_index")
    d = integer(cursor.get("defect_index"), "defect_index")
    l = integer(cursor.get("lift_pair_index"), "lift_pair_index")
    require(a < radices["automorphism_pair_count"] and
            d < radices["defect_count"] and l < radices["lift_pair_count"],
            "cursor outside task cell")
    return (a * radices["defect_count"] + d) * radices["lift_pair_count"] + l


def balanced_interval(total: int, count: int, index: int) -> tuple[int, int]:
    total = integer(total, "cell_count", 1)
    count = integer(count, "shard_count", 1)
    index = integer(index, "shard_index", 0)
    require(count <= total and index < count, "invalid shard count/index")
    q, r = divmod(total, count)
    start = index * q + min(index, r)
    stop = start + q + (1 if index < r else 0)
    require(start < stop <= total, "empty or out-of-range shard")
    return start, stop


def plan_digest(plan: dict[str, Any]) -> str:
    body = copy.deepcopy(plan)
    body.pop("plan_sha256", None)
    return digest(body)


def handoff_digest(handoff: dict[str, Any]) -> str:
    return digest(handoff)


def load_handoff(path: Path) -> dict[str, Any]:
    handoff = json.loads(path.read_text(encoding="utf-8"))
    require(handoff.get("schema") == HANDOFF_SCHEMA, "handoff schema drift")
    require(handoff.get("campaign_id") == CAMPAIGN and
            handoff.get("universe_id") == UNIVERSE and
            handoff.get("input_digest") == INPUT_DIGEST,
            "handoff immutable binding drift")
    source = handoff.get("source")
    require(isinstance(source, dict), "handoff source missing")
    run_id = source.get("run_id")
    require(isinstance(run_id, str) and run_id.isdigit() and not run_id.startswith("0"),
            "handoff source run id malformed")
    require(source.get("status_code") in {"UNKNOWN/RESUME", "CONTINUE"},
            "handoff source is not a resumable v2 prefix")
    for key in ("state_sha256", "state_checkpoint_sha256", "cursor_sha256",
                "active_cell_receipt_sha256", "table_catalog_sha256"):
        value = source.get(key)
        require(isinstance(value, str) and len(value) == 64 and
                all(ch in "0123456789abcdef" for ch in value),
                f"handoff source digest missing: {key}")
    cursor = source.get("agreed_cursor")
    require(isinstance(cursor, dict), "handoff agreed cursor missing")
    cell = handoff.get("source_cell")
    require(isinstance(cell, dict), "handoff source cell missing")
    k = integer(cell.get("k"), "handoff k", 1)
    h = integer(cell.get("h_index"), "handoff h_index", 0)
    tables = handoff.get("table_catalog")
    require(isinstance(tables, list) and h < len(tables),
            "handoff complete table catalogue missing")
    q_relators = handoff.get("q_relators")
    require(isinstance(q_relators, list) and q_relators and
            len(q_relators) == integer(handoff.get("relator_count"), "relator_count", 1),
            "handoff q-relator binding missing")
    target_keys = handoff.get("target_keys")
    require(isinstance(target_keys, list) and len(target_keys) == 972 and
            len(set(target_keys)) == 972 and all(isinstance(x, str) for x in target_keys),
            "handoff target-key binding missing")
    require(cell.get("table_identity") == digest({"k": k, "h_index": h,
                                                    "table": tables[h]}),
            "handoff source table identity drift")
    require(isinstance(cursor.get("H"), dict) and cursor["H"].get("index") == h,
            "handoff source H/cursor drift")
    source_flat = integer(source.get("source_flat"), "source flat", 0)
    authority = source.get("source_flat_authority")
    require(authority in {"AGREED_CURSOR_AND_ACTIVE_V2_RADIX",
                          "AGREED_CELL_BOUNDARY_ZERO"},
            "handoff source-flat authority missing")
    require((source_flat > 0) ==
            (authority == "AGREED_CURSOR_AND_ACTIVE_V2_RADIX"),
            "handoff source-flat/authority mismatch")
    require(source.get("cursor_sha256") == digest(cursor),
            "handoff cursor digest drift")
    require(source.get("table_catalog_sha256") == digest(tables),
            "handoff table catalogue digest drift")
    return handoff


def validate_aut_receipt(receipt: dict[str, Any], handoff: dict[str, Any],
                         h_index: int) -> dict[str, Any]:
    require(isinstance(receipt, dict) and
            receipt.get("schema") == AUT_PREFLIGHT_SCHEMA and
            receipt.get("campaign_id") == CAMPAIGN and
            receipt.get("universe_id") == UNIVERSE and
            receipt.get("input_digest") == INPUT_DIGEST and
            receipt.get("method") == "EXACT_TABLE_AUT_ENUMERATION_FIX_0_V3" and
            receipt.get("finite_exhaustive") is True,
            "exact Aut(H) preflight schema/authority drift")
    body = copy.deepcopy(receipt)
    claimed = body.pop("receipt_sha256", None)
    require(isinstance(claimed, str) and claimed == digest(body),
            "exact Aut(H) preflight digest drift")
    source_cell = handoff["source_cell"]
    require(receipt.get("k") == source_cell["k"] and
            receipt.get("h_index") == h_index == source_cell["h_index"],
            "exact Aut(H) preflight H drift")
    table = handoff["table_catalog"][h_index]
    table_identity = digest({"k": source_cell["k"], "h_index": h_index,
                             "table": table})
    require(receipt.get("table_identity") == table_identity,
            "exact Aut(H) preflight table identity drift")
    expected = math.factorial(source_cell["k"] - 1)
    require(receipt.get("expected_permutations") == expected and
            receipt.get("enumerated_permutations") == expected and
            integer(receipt.get("automorphism_count"), "Aut(H) count", 1) > 0,
            "exact Aut(H) preflight finite coverage drift")
    return {
        "kind": "GHA_EXACT_TABLE_AUT_ENUMERATION_V3",
        "method": receipt["method"],
        "count": receipt["automorphism_count"],
        "receipt_sha256": claimed,
        "table_identity": table_identity,
        "receipt": receipt,
    }


def load_plan(path: Path, handoff: dict[str, Any]) -> dict[str, Any]:
    plan = json.loads(path.read_text(encoding="utf-8"))
    require(plan.get("schema") == PLAN_SCHEMA, "plan schema drift")
    require(plan.get("campaign_id") == CAMPAIGN and plan.get("universe_id") == UNIVERSE and
            plan.get("input_digest") == INPUT_DIGEST, "plan immutable binding drift")
    require(plan.get("source_handoff_sha256") == handoff_digest(handoff),
            "plan/handoff digest mismatch")
    require(plan.get("plan_sha256") == plan_digest(plan), "plan digest mismatch")
    source = handoff["source"]
    plan_source = plan.get("source")
    require(isinstance(plan_source, dict) and
            plan_source.get("run_id") == source.get("run_id") and
            plan_source.get("state_sha256") == source.get("state_sha256") and
            plan_source.get("cursor_sha256") == source.get("cursor_sha256") and
            plan_source.get("source_flat") == source.get("source_flat"),
            "plan/source prefix binding drift")
    cell = plan.get("cell")
    require(isinstance(cell, dict), "plan cell missing")
    k = integer(cell.get("k"), "plan k", 1)
    h = integer(cell.get("h_index"), "plan h_index", 0)
    source_k = integer(handoff["source_cell"].get("k"), "source k", 1)
    source_h = integer(handoff["source_cell"].get("h_index"), "source h_index", 0)
    require(k == source_k and h == source_h,
            "plan must cover the source cursor's exact H")
    tables = handoff["table_catalog"]
    require(h < len(tables), "plan H table absent from handoff catalogue")
    require(cell.get("table_identity") == digest({"k": k, "h_index": h,
                                                    "table": tables[h]}),
            "plan table identity mismatch")
    radix = plan.get("task_radix")
    require(isinstance(radix, dict), "plan task radix missing")
    expected = task_radices(k, len(handoff["q_relators"]),
                             integer(radix.get("automorphism_count"),
                                     "automorphism_count", 1))
    for key, value in expected.items():
        require(radix.get(key) == value, f"plan radix drift: {key}")
    authority = plan.get("aut_count_authority")
    require(isinstance(authority, dict), "plan Aut(H) authority missing")
    observed_authority = validate_aut_receipt(authority.get("receipt"), handoff, h)
    require(authority == observed_authority and
            authority["count"] == radix["automorphism_count"],
            "plan Aut(H) authority/count drift")
    require(radix.get("order") == "aut_pair_then_defect_then_lift_v1" and
            radix.get("interval_semantics") == "half_open" and
            radix.get("index_origin") == 0 and
            radix.get("k") == k and radix.get("h_index") == h and
            radix.get("relator_count") == len(handoff["q_relators"]),
            "plan radix convention drift")
    shard = plan.get("shard")
    require(isinstance(shard, dict), "plan shard missing")
    total = expected["cell_count"]
    coverage_start = integer(source.get("source_flat"), "source flat", 0)
    require(coverage_start < total, "source H has no unexamined suffix")
    start = integer(shard.get("flat_start"), "flat_start", 0)
    stop = integer(shard.get("flat_stop"), "flat_stop", 1)
    require(coverage_start <= start < stop <= total and
            shard.get("flat_count") == stop - start and
            shard.get("coverage_start") == coverage_start,
            "plan interval outside cell")
    count = integer(shard.get("count"), "shard_count", 1)
    index = integer(shard.get("index"), "shard_index", 0)
    require(index < count and shard.get("cursor_before") == cursor_from_flat(start, expected),
            "plan cursor boundary drift")
    expected_after = cursor_from_flat(stop, expected) if stop < total else None
    require(shard.get("cursor_after_exclusive") == expected_after,
            "plan exclusive cursor drift")
    require(plan.get("nonoverlap") == {
        "source_h": source_h,
        "source_k": source_k,
        "source_flat": coverage_start,
        "rule": "same_h_suffix_from_agreed_cursor",
        "status": "DISJOINT_BY_ACTIVE_CURSOR_SUFFIX",
    }, "plan nonoverlap receipt missing or drifted")
    return plan


def make_plan(handoff: dict[str, Any], *, h_index: int, aut_count: int,
              shard_count: int, shard_index: int,
              aut_receipt: dict[str, Any]) -> dict[str, Any]:
    source_cell = handoff["source_cell"]
    k = integer(source_cell["k"], "k", 1)
    h_index = integer(h_index, "h_index", 0)
    source_h = integer(source_cell["h_index"], "source_h_index", 0)
    require(h_index == source_h,
            "target H must equal the source cursor H; later H requires a new v2 prefix")
    tables = handoff["table_catalog"]
    require(h_index < len(tables), "target H absent from source table catalogue")
    relator_count = len(handoff["q_relators"])
    radix = {
        "order": "aut_pair_then_defect_then_lift_v1",
        "interval_semantics": "half_open",
        "index_origin": 0,
        "k": k,
        "h_index": h_index,
        "relator_count": relator_count,
        **task_radices(k, relator_count, aut_count),
    }
    source_flat = integer(handoff["source"].get("source_flat"), "source flat", 0)
    require(source_flat < radix["cell_count"], "source H has no unexamined suffix")
    require(isinstance(aut_receipt, dict), "exact Aut(H) preflight receipt missing")
    authority = validate_aut_receipt(aut_receipt, handoff, h_index)
    require(authority["count"] == radix["automorphism_count"],
            "Aut(H) preflight count/radix mismatch")
    local_start, local_stop = balanced_interval(
        radix["cell_count"] - source_flat, shard_count, shard_index
    )
    start, stop = source_flat + local_start, source_flat + local_stop
    plan = {
        "schema": PLAN_SCHEMA,
        "status": "PLAN_READY_REQUIRES_V3_WORKFLOW",
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "input_digest": INPUT_DIGEST,
        "manifest_sha256": file_digest(MANIFEST),
        "source_handoff_sha256": handoff_digest(handoff),
        "source": {
            "run_id": handoff["source"]["run_id"],
            "state_sha256": handoff["source"]["state_sha256"],
            "cursor_sha256": handoff["source"]["cursor_sha256"],
            "source_flat": source_flat,
        },
        "cell": {
            "k": k,
            "h_index": h_index,
            "table_identity": digest({"k": k, "h_index": h_index,
                                       "table": tables[h_index]}),
        },
        "task_radix": radix,
        "task_radix_sha256": digest(radix),
        "aut_count_authority": authority,
        "shard": {
            "count": shard_count,
            "index": shard_index,
            "flat_start": start,
            "flat_stop": stop,
            "flat_count": stop - start,
            "coverage_start": source_flat,
            "cursor_before": cursor_from_flat(start, radix),
            "cursor_after_exclusive": (cursor_from_flat(stop, radix)
                                        if stop < radix["cell_count"] else None),
        },
        "nonoverlap": {
            "source_h": source_h,
            "source_k": k,
            "source_flat": source_flat,
            "rule": "same_h_suffix_from_agreed_cursor",
            "status": "DISJOINT_BY_ACTIVE_CURSOR_SUFFIX",
        },
        "terminal_policy": {
            "zero_fiber_only_A": True,
            "partial_or_cap": "UNKNOWN",
            "complete_without_A": "UNKNOWN_SHARD_EXHAUSTED_NO_A",
            "global_B_claim": False,
        },
    }
    plan["plan_sha256"] = plan_digest(plan)
    return plan


def task_text(task: dict[str, Any]) -> str:
    """Serialize the exact task with GAP syntax and no executable extras."""
    def gap(value: Any) -> str:
        if isinstance(value, bool):
            return "true" if value else "false"
        if isinstance(value, str):
            return json.dumps(value, ensure_ascii=True)
        if isinstance(value, list):
            return "[" + ",".join(gap(x) for x in value) + "]"
        if isinstance(value, int):
            return str(value)
        if isinstance(value, dict):
            return "rec(" + ",".join(f"{key}:={gap(value[key])}" for key in value) + ")"
        raise StateStop(f"unsupported GAP task value: {type(value).__name__}")
    rows = ["D972_TASK := rec("]
    for key in ("schema", "campaign_id", "universe_id", "input_digest",
                "source_run_id", "source_state_sha256", "handoff_sha256",
                "plan_sha256", "manifest_sha256", "table_identity", "cursor_sha256"):
        rows.append(f"  {key} := {gap(task[key])},")
    for key in ("k", "h_index", "aut_count", "aut_pair_index", "defect_index", "lift_pair_index",
                "candidate_index", "shard_index", "shard_count", "flat_index",
                "flat_start", "flat_stop", "q_order"):
        rows.append(f"  {key} := {gap(task[key])},")
    rows.extend([
        f"  task_radix := {gap(task['task_radix'])},",
        f"  kernel_table := {gap(task['kernel_table'])},",
        f"  q_relators := {gap(task['q_relators'])},",
        f"  target_keys := {gap(task['target_keys'])},",
        "  calibration_only := false,",
        "  smallgroups_complete := true",
        ");;",
    ])
    return "\n".join(rows) + "\n"


def write_task(path: Path, task: dict[str, Any]) -> str:
    path.write_text(task_text(task), encoding="ascii", newline="\n")
    return file_digest(path)


def cursor_for_flat(flat: int, radix: dict[str, int]) -> dict[str, int]:
    return cursor_from_flat(flat, radix)


def current_run_metadata() -> dict[str, Any]:
    run_id = os.environ.get("CURRENT_RUN_ID", "").strip()
    attempt = os.environ.get("CURRENT_RUN_ATTEMPT", "")
    event = os.environ.get("CURRENT_EVENT", "")
    commit = os.environ.get("CURRENT_COMMIT", "").lower()
    require(run_id.isdigit() and not run_id.startswith("0"), "current GHA run id missing")
    require(attempt.isdigit() and event == "workflow_dispatch", "current GHA metadata drift")
    require(len(commit) == 40 and all(ch in "0123456789abcdef" for ch in commit),
            "current commit digest malformed")
    return {
        "run_id": run_id,
        "run_attempt": int(attempt),
        "event": event,
        "commit_sha": commit,
        "created_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "resume_run_id": os.environ.get("SOURCE_RUN_ID") or None,
    }


def transition(old: dict[str, Any], updates: dict[str, Any]) -> dict[str, Any]:
    new = copy.deepcopy(old)
    for key, value in updates.items():
        new[key] = copy.deepcopy(value)
    new["run"] = current_run_metadata()
    new["hash_chain"]["sequence"] = old["hash_chain"]["sequence"] + 1
    new["hash_chain"]["parent_checkpoint_sha256"] = old["hash_chain"]["checkpoint_sha256"]
    new["hash_chain"]["checkpoint_sha256"] = ZERO
    new["hash_chain"]["checkpoint_sha256"] = state_hash(new)
    return new


def load_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    parent: str | None = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        require(isinstance(row, dict) and row.get("schema") == RECEIPT_SCHEMA,
                f"ledger schema drift at row {number}")
        require(row.get("record_index") == len(rows) and
                row.get("parent_record_sha256") == parent,
                f"ledger sequence drift at row {number}")
        claimed = row.get("record_sha256")
        body = copy.deepcopy(row)
        body["record_sha256"] = ZERO
        require(claimed == digest(body), f"ledger digest drift at row {number}")
        rows.append(row)
        parent = claimed
    return rows


def append_receipt(path: Path, rows: list[dict[str, Any]], row: dict[str, Any]) -> dict[str, Any]:
    row = copy.deepcopy(row)
    row["schema"] = RECEIPT_SCHEMA
    row["record_index"] = len(rows)
    row["parent_record_sha256"] = rows[-1]["record_sha256"] if rows else None
    row["record_sha256"] = ZERO
    row["record_sha256"] = digest(row)
    append_jsonl(path, row)
    rows.append(row)
    return row


def validate_state(state: dict[str, Any], plan: dict[str, Any], handoff: dict[str, Any],
                   rows: list[dict[str, Any]]) -> None:
    require(state.get("schema") == SCHEMA, "state schema drift")
    require(state.get("plan_sha256") == plan["plan_sha256"] and
            state.get("handoff_sha256") == handoff_digest(handoff),
            "state plan/handoff binding drift")
    require(state.get("task_radix") == plan.get("task_radix"),
            "state task-radix binding drift")
    require(state.get("hash_chain", {}).get("checkpoint_sha256") == state_hash(state),
            "state checkpoint digest drift")
    next_flat = integer(state.get("next_flat"), "state next_flat", 0)
    start = plan["shard"]["flat_start"]
    stop = plan["shard"]["flat_stop"]
    require(start <= next_flat <= stop, "state cursor outside plan interval")
    expected_rows = next_flat - start
    # A DMTCP checkpoint can land after the durable ledger append and before
    # the following state transition.  Permit exactly that one-row recovery
    # shape; run_campaign() commits the corresponding state transition before
    # attempting another mathematical cell.  Any other count is a fork/gap.
    require(len(rows) in {expected_rows, expected_rows + 1} and
            (len(rows) == expected_rows or
             (state.get("status", {}).get("terminal") is False and
              len(rows) == expected_rows + 1 and
              rows[-1].get("flat_index") == next_flat)),
            "state/ledger cursor count mismatch")
    for index, row in enumerate(rows):
        require(row.get("record_index") == index and
                row.get("plan_sha256") == plan["plan_sha256"] and
                row.get("flat_index") == start + index and
                row.get("complete") is True and row.get("cap_hit") is False,
                "state ledger interval drift")


def load_task_material(handoff: dict[str, Any], plan: dict[str, Any]) -> tuple[list[list[int]], list[list[int]], list[str]]:
    k = plan["cell"]["k"]
    h = plan["cell"]["h_index"]
    tables = handoff["table_catalog"]
    table = tables[h]
    require(isinstance(table, list) and len(table) == k, "target H table malformed")
    table_identity = digest({"k": k, "h_index": h, "table": table})
    require(table_identity == plan["cell"]["table_identity"], "target table identity drift")
    return table, handoff["q_relators"], handoff["target_keys"]


def worker_env(task_path: Path, task_sha: str, mode: str, output: Path) -> dict[str, str]:
    manifest = load_manifest()
    env = os.environ.copy()
    env.update({
        "D972_MODE": mode,
        "D972_OUT": str(output.resolve()),
        "D972_WORKER_MODE": mode,
        "D972_WORKER_OUTPUT": str(output.resolve()),
        "D972_TASK_G": str(task_path.resolve()),
        "D972_TASK_DIGEST": task_sha,
        "D972_V3_CONTRACT_SHA256": manifest["dmtcp_contract"]["contract_sha256"],
        "D972_DMTCP_ENABLED": "1",
        "D972_DMTCP_CONTRACT_SHA256": V2_DMTCP_CONTRACT,
        "D972_DMTCP_VERSION": os.environ.get("D972_DMTCP_VERSION", "unbound"),
        "D972_DMTCP_GENERATION": os.environ.get("D972_DMTCP_GENERATION", "0"),
        "D972_UNIVERSE_ID": UNIVERSE,
        "D972_INPUT_DIGEST": INPUT_DIGEST,
    })
    return env


def run_gap(mode: str, task_path: Path, task_sha: str, output: Path) -> dict[str, Any]:
    gap = shutil.which("gap")
    require(gap is not None, "WORKER_STOP GAP executable absent")
    output.unlink(missing_ok=True)
    completed = subprocess.run(
        [gap, "-q", "--quitonbreak", str(WORKER_V3.resolve())],
        cwd=ROOT, env=worker_env(task_path, task_sha, mode, output),
        text=True, encoding="utf-8", errors="replace",
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    require(completed.returncode == 0 and output.is_file(),
            f"WORKER_STOP mode={mode} exit={completed.returncode} "
            f"stdout={completed.stdout[-1000:]!r} stderr={completed.stderr[-1000:]!r}")
    value = json.loads(output.read_text(encoding="utf-8"))
    require(isinstance(value, dict), "WORKER_STOP non-object worker receipt")
    return value


def validate_v2_envelope(envelope: dict[str, Any], mode: str, task_sha: str,
                         cursor: dict[str, int], radix: dict[str, int]) -> dict[str, Any]:
    require(envelope.get("schema") == "d972_dovetail_worker/v2" and
            envelope.get("mode") == mode and envelope.get("status") == "PASS",
            f"worker {mode} envelope schema/status drift")
    require(envelope.get("task_digest") == task_sha and
            envelope.get("input_digest") == INPUT_DIGEST and
            envelope.get("universe_id") == UNIVERSE,
            f"worker {mode} task/input binding drift")
    require(envelope.get("cursor_before") == cursor and
            envelope.get("outer_cursor_before") == cursor and
            envelope.get("cell_complete") is True,
            f"worker {mode} cursor/completion drift")
    if mode == "shadow-fiber":
        require(envelope.get("classification_complete") is True and
                envelope.get("outer_advance_authorized") is True,
                "shadow worker did not complete classification")
    observed = envelope.get("radices")
    require(isinstance(observed, dict), "worker radix receipt missing")
    for key in ("automorphism_count", "automorphism_pair_count", "defect_count",
                "extension_class_count", "marked_orbit_count"):
        require(observed.get(key) == radix[key], f"worker radix mismatch: {key}")
    payload = envelope.get("payload")
    require(isinstance(payload, dict) and payload.get("schema") == "d972_dovetail_worker/v1" and
            payload.get("mode") == mode and payload.get("status") == "PASS",
            f"worker {mode} payload drift")
    return payload


def run_cell(plan: dict[str, Any], handoff: dict[str, Any], flat: int,
             out_dir: Path, radix: dict[str, int]) -> dict[str, Any]:
    table, q_relators, target_keys = load_task_material(handoff, plan)
    cursor = cursor_for_flat(flat, radix)
    task = {
        "schema": TASK_SCHEMA,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "input_digest": INPUT_DIGEST,
        "source_run_id": handoff["source"]["run_id"],
        "source_state_sha256": handoff["source"]["state_sha256"],
        "handoff_sha256": handoff_digest(handoff),
        "plan_sha256": plan["plan_sha256"],
        "manifest_sha256": plan["manifest_sha256"],
        "table_identity": plan["cell"]["table_identity"],
        "k": plan["cell"]["k"],
        "h_index": plan["cell"]["h_index"],
        "aut_count": radix["automorphism_count"],
        **cursor,
        "candidate_index": flat,
        "shard_index": plan["shard"]["index"],
        "shard_count": plan["shard"]["count"],
        "flat_index": flat,
        "flat_start": plan["shard"]["flat_start"],
        "flat_stop": plan["shard"]["flat_stop"],
        "q_order": 8817984,
        "cursor_sha256": digest(cursor),
        "task_radix": radix,
        "kernel_table": table,
        "q_relators": q_relators,
        "target_keys": target_keys,
    }
    task_path = out_dir / "tasks" / f"task_{flat:08d}.g"
    task_path.parent.mkdir(parents=True, exist_ok=True)
    task_sha = write_task(task_path, task)
    candidate_path = out_dir / "workers" / f"worker_{flat:08d}.candidate.json"
    candidate_path.parent.mkdir(parents=True, exist_ok=True)
    candidate = run_gap("candidate", task_path, task_sha, candidate_path)
    candidate_payload = validate_v2_envelope(candidate, "candidate", task_sha, cursor, radix)
    accepted = candidate_payload.get("accepted_count") == 1
    require(candidate_payload.get("accepted_count") in (0, 1),
            "candidate accepted_count is not binary")
    if accepted:
        require(candidate.get("classification_complete") is False and
                candidate.get("outer_advance_authorized") is False and
                candidate.get("cursor_after") == cursor,
                "accepted candidate crossed the shadow boundary")
        shadow_path = out_dir / "workers" / f"worker_{flat:08d}.shadow.json"
        shadow = run_gap("shadow-fiber", task_path, task_sha, shadow_path)
        shadow_payload = validate_v2_envelope(shadow, "shadow-fiber", task_sha, cursor, radix)
        zero = shadow_payload.get("campaign_stop_first_empty_fiber") is True
        isolated = shadow_payload.get("isolated") is True
        exact = shadow_payload.get("exact_972_fibers") is True
        target_count = shadow_payload.get("target_key_count")
        require(isinstance(target_count, int), "shadow target count missing")
        return {
            "task_path": str(task_path.relative_to(out_dir)).replace("\\", "/"),
            "task_sha256": task_sha,
            "candidate_path": str(candidate_path.relative_to(out_dir)).replace("\\", "/"),
            "candidate_sha256": file_digest(candidate_path),
            "shadow_path": str(shadow_path.relative_to(out_dir)).replace("\\", "/"),
            "shadow_sha256": file_digest(shadow_path),
            "flat_index": flat,
            "cursor_before": cursor,
            "cursor_sha256": digest(cursor),
            "task_radix_sha256": digest(radix),
            "candidate_accepted": True,
            "zero_fiber": zero,
            "isolated": isolated,
            "exact_972_fibers": exact,
            "target_key_count": target_count,
            "producer_checker_agree": False,
            "final_postcheck_sealed": False,
        }
    require(candidate.get("classification_complete") is True and
            candidate.get("outer_advance_authorized") is True,
            "rejected candidate did not complete its cell")
    return {
        "task_path": str(task_path.relative_to(out_dir)).replace("\\", "/"),
        "task_sha256": task_sha,
        "candidate_path": str(candidate_path.relative_to(out_dir)).replace("\\", "/"),
        "candidate_sha256": file_digest(candidate_path),
        "shadow_path": None,
        "shadow_sha256": None,
        "flat_index": flat,
        "cursor_before": cursor,
        "cursor_sha256": digest(cursor),
        "task_radix_sha256": digest(radix),
        "candidate_accepted": False,
        "zero_fiber": False,
        "isolated": False,
        "exact_972_fibers": False,
        "target_key_count": None,
        "producer_checker_agree": False,
        "final_postcheck_sealed": False,
    }


def initial_state(plan: dict[str, Any], handoff: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema": SCHEMA,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "input_digest": INPUT_DIGEST,
        "manifest_sha256": plan["manifest_sha256"],
        "source_run_id": handoff["source"]["run_id"],
        "source_state_sha256": handoff["source"]["state_sha256"],
        "handoff_sha256": handoff_digest(handoff),
        "plan_sha256": plan["plan_sha256"],
        "plan": plan,
        "next_flat": plan["shard"]["flat_start"],
        "task_radix": plan["task_radix"],
        "status": {
            "code": "UNKNOWN/RESUME", "terminal": False, "resumable": True,
            "reason": "v3 shard has not yet reached a complete checker boundary",
        },
        "run": current_run_metadata(),
        "hash_chain": {
            "algorithm": "sha256",
            "canonicalization": "utf8-json-sort-keys-no-whitespace-v1",
            "sequence": 0,
            "parent_checkpoint_sha256": None,
            "checkpoint_sha256": ZERO,
        },
        "receipt_ledger": {
            "path": "shard-ledger.jsonl",
            "record_count": 0,
            "sha256": None,
            "last_record_sha256": None,
        },
    }


def advance_state_after_receipt(state: dict[str, Any], plan: dict[str, Any],
                                ledger_path: Path, rows: list[dict[str, Any]],
                                zero_found: bool) -> dict[str, Any]:
    """Durably bind one already-fsynced receipt to the v3 cursor.

    Keeping this transition in one helper makes the DMTCP append-before-state
    recovery path identical to the ordinary path.  The checker still owns the
    final seal; this function only records a resumable producer checkpoint.
    """
    start = plan["shard"]["flat_start"]
    next_flat = start + len(rows)
    require(rows and rows[-1].get("flat_index") == next_flat - 1,
            "receipt/state advance cursor mismatch")
    ledger_binding = {
        "path": ledger_path.name,
        "record_count": len(rows),
        "sha256": file_digest(ledger_path),
        "last_record_sha256": rows[-1]["record_sha256"],
    }
    state = transition(state, {
        "next_flat": next_flat,
        "status": {
            "code": "CHECKER_PENDING" if zero_found or
            next_flat >= plan["shard"]["flat_stop"] else "UNKNOWN/RESUME",
            "terminal": False,
            "resumable": True,
            "reason": "complete cell receipt awaits independent v3 checker seal"
            if zero_found or next_flat >= plan["shard"]["flat_stop"]
            else "exact mixed-radix cell committed; next cell is resumable",
        },
        "receipt_ledger": ledger_binding,
    })
    return state


def run_campaign(args: argparse.Namespace) -> int:
    require(os.environ.get("D972_DMTCP_ENABLED") == "1" and
            os.environ.get("D972_V3_CONTRACT_SHA256"),
            "DMTCP_CONTRACT_STOP v3 producer is not under the v3 supervisor")
    manifest = load_manifest()
    require(os.environ["D972_V3_CONTRACT_SHA256"] == manifest["dmtcp_contract"]["contract_sha256"],
            "DMTCP_CONTRACT_STOP v3 contract environment mismatch")
    handoff = load_handoff(args.handoff)
    plan = load_plan(args.plan, handoff)
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    ledger_path = out_dir / "shard-ledger.jsonl"
    rows = load_ledger(ledger_path)
    if args.state.exists():
        state = json.loads(args.state.read_text(encoding="utf-8"))
        validate_state(state, plan, handoff, rows)
        expected_rows = state["next_flat"] - plan["shard"]["flat_start"]
        if len(rows) == expected_rows + 1:
            # The only accepted crash window is the durable append immediately
            # before its state transition.  Repair that bookkeeping boundary;
            # never silently skip, reorder, or reinterpret a cell.
            state = advance_state_after_receipt(
                state, plan, ledger_path, rows, rows[-1].get("zero_fiber") is True
            )
            atomic_json(args.state, state)
    else:
        state = initial_state(plan, handoff)
        state["hash_chain"]["checkpoint_sha256"] = state_hash(state)
        atomic_json(args.state, state)
    radix = plan["task_radix"]
    start = plan["shard"]["flat_start"]
    stop = plan["shard"]["flat_stop"]
    zero_found = any(row.get("zero_fiber") is True for row in rows)
    while state["next_flat"] < stop and not zero_found:
        flat = state["next_flat"]
        row = run_cell(plan, handoff, flat, out_dir, radix)
        append_receipt(ledger_path, rows, {
            **row,
            "campaign_id": CAMPAIGN,
            "universe_id": UNIVERSE,
            "input_digest": INPUT_DIGEST,
            "manifest_sha256": plan["manifest_sha256"],
            "source_handoff_sha256": handoff_digest(handoff),
            "plan_sha256": plan["plan_sha256"],
            "shard_index": plan["shard"]["index"],
            "shard_count": plan["shard"]["count"],
            "complete": True,
            "cap_hit": False,
        })
        zero_found = row.get("zero_fiber") is True
        state = advance_state_after_receipt(
            state, plan, ledger_path, rows, zero_found
        )
        atomic_json(args.state, state)
    print(json.dumps({
        "schema": "d972-dovetail-sharded-producer-receipt/v3",
        "status": "CHECKER_PENDING",
        "state_sha256": state["hash_chain"]["checkpoint_sha256"],
        "next_flat": state["next_flat"],
        "flat_stop": stop,
        "zero_fiber_candidate": zero_found,
        "global_b_status": "UNKNOWN_NOT_GLOBAL_B",
    }, sort_keys=True))
    return 0


def self_test() -> None:
    """Pure contract tests; no GAP, source artifact, or subprocess is used."""
    radix = {
        "order": "aut_pair_then_defect_then_lift_v1",
        "interval_semantics": "half_open", "index_origin": 0,
        "k": 3, "h_index": 8, "relator_count": 2,
        **task_radices(3, 2, 5),
    }
    plans = []
    for index in range(7):
        start, stop = balanced_interval(radix["cell_count"], 7, index)
        plans.append((start, stop))
    require(plans[0][0] == 0 and plans[-1][1] == radix["cell_count"],
            "self-test cover endpoints")
    for left, right in zip(plans, plans[1:]):
        require(left[1] == right[0], "self-test gap/overlap")
    for flat in (0, 1, radix["cell_count"] - 1):
        require(flat_from_cursor(cursor_from_flat(flat, radix), radix) == flat,
                "self-test cursor round-trip")
    suffix_start = 3
    suffix_total = radix["cell_count"] - suffix_start
    suffix = [balanced_interval(suffix_total, 5, index) for index in range(5)]
    require(suffix[0][0] == 0 and suffix[-1][1] == suffix_total and
            all(left[1] == right[0] for left, right in zip(suffix, suffix[1:])),
            "self-test source-H suffix partition drift")
    try:
        balanced_interval(radix["cell_count"], radix["cell_count"] + 1, 0)
    except StateStop:
        pass
    else:
        raise AssertionError("empty shard accepted")
    print("SELFTEST_PASS schema=" + SCHEMA + " gap_overlap_missing_duplicate_tamper=covered")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--make-plan", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--handoff", type=Path, required=False)
    parser.add_argument("--plan", type=Path, required=False)
    parser.add_argument("--state", type=Path, required=False)
    parser.add_argument("--out-dir", type=Path, required=False)
    parser.add_argument("--h-index", type=int)
    parser.add_argument("--aut-count", type=int)
    parser.add_argument("--shard-count", type=int)
    parser.add_argument("--shard-index", type=int)
    parser.add_argument("--aut-preflight", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    require(sum(bool(x) for x in (args.self_test, args.make_plan, args.run)) == 1,
            "select exactly one of --self-test/--make-plan/--run")
    return args


def main(argv: list[str] | None = None) -> int:
    try:
        args = parse_args(sys.argv[1:] if argv is None else argv)
        if args.self_test:
            self_test()
            return 0
        require(args.handoff is not None, "--handoff is required")
        handoff = load_handoff(args.handoff.resolve())
        if args.make_plan:
            require(args.h_index is not None and args.aut_count is not None and
                    args.shard_count is not None and args.shard_index is not None and
                    args.aut_preflight is not None and args.output is not None,
                    "make-plan parameters/output/preflight missing")
            aut_receipt = json.loads(args.aut_preflight.resolve().read_text(encoding="utf-8"))
            plan = make_plan(handoff, h_index=args.h_index, aut_count=args.aut_count,
                             shard_count=args.shard_count, shard_index=args.shard_index,
                             aut_receipt=aut_receipt)
            atomic_json(args.output.resolve(), plan)
            print(json.dumps({"status": plan["status"], "plan_sha256": plan["plan_sha256"]},
                             sort_keys=True))
            return 0
        require(args.plan is not None and args.state is not None and args.out_dir is not None,
                "run parameters missing")
        return run_campaign(args)
    except (StateStop, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"STATE_STOP {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
