#!/usr/bin/env python3
"""Independent checker for the D972 B3 sharded v3 lane.

This file intentionally does not import the v3 producer or the v2 checker.
It rebuilds the source handoff, exact source-H suffix partition,
mixed-radix formulas, Aut(H) preflight authority, task/worker bindings, ledger
chain, and final A/no-zero classifications independently.  A missing,
gapped, duplicated, or tampered receipt fails closed; a partial computation is
UNKNOWN and never B.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "search" / "d972_dovetail_sharded_manifest_v3.json"
V2_MANIFEST = ROOT / "search" / "d972_dovetail_manifest_v2.json"
V2_WORKER = ROOT / "search" / "d972_dovetail_worker_v2.g"
V2_PRODUCER = ROOT / "search" / "d972_dovetail_producer_v2.py"
V2_CHECKER = ROOT / "search" / "check_d972_dovetail_v2.py"
V2_WORKFLOW = ROOT / ".github" / "workflows" / "d972-dovetail-v2.yml"
HANDOFF_SCHEMA = "d972-dovetail-source-handoff/v3"
PLAN_SCHEMA = "d972-dovetail-shard-plan/v3"
STATE_SCHEMA = "d972-dovetail-sharded-state/v3"
RECEIPT_SCHEMA = "d972-dovetail-shard-receipt/v3"
SEAL_SCHEMA = "d972-dovetail-shard-final-seal/v3"
AUT_PREFLIGHT_SCHEMA = "d972-dovetail-aut-preflight/v3"
CAMPAIGN = "d972-roof-A-semidecision-sharded-v3"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT_DIGEST = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
V2_DMTCP_CONTRACT = "7cd157ae562b242cca0bcd72ec9ee26f7512b18c4f2477835c68cc50043875df"
ZERO = "0" * 64


class CheckStop(ValueError):
    pass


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
        raise CheckStop(message)


def integer(value: Any, name: str, minimum: int = 0) -> int:
    require(isinstance(value, int) and not isinstance(value, bool) and value >= minimum,
            f"{name} must be an integer >= {minimum}")
    return value


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_manifest() -> dict[str, Any]:
    value = load_json(MANIFEST)
    require(value.get("schema") == "d972-dovetail-sharded-orchestration/v3",
            "v3 manifest schema drift")
    require(value.get("campaign_id") == CAMPAIGN and
            value.get("universe_id") == UNIVERSE and
            value.get("search_input_set_sha256") == INPUT_DIGEST,
            "v3 manifest immutable binding drift")
    contract = value.get("dmtcp_contract")
    require(isinstance(contract, dict), "v3 DMTCP contract missing")
    claimed = contract.get("contract_sha256")
    body = dict(contract)
    body.pop("contract_sha256", None)
    require(claimed == digest(body), "v3 DMTCP contract digest drift")
    require(value.get("underlying_v2_worker_sha256") == file_digest(V2_WORKER),
            "v2 worker source digest drift")
    require(value.get("underlying_v2_manifest_sha256") == file_digest(V2_MANIFEST),
            "v2 manifest source digest drift")
    return value


def state_hash(state: dict[str, Any]) -> str:
    body = copy.deepcopy(state)
    require(isinstance(body.get("hash_chain"), dict), "source/state hash chain missing")
    body["hash_chain"]["checkpoint_sha256"] = ZERO
    return digest(body)


def task_radices(k: int, relator_count: int, aut_count: int) -> dict[str, int]:
    k = integer(k, "k", 1)
    relator_count = integer(relator_count, "relator_count", 1)
    aut_count = integer(aut_count, "aut_count", 1)
    out = {
        "automorphism_count": aut_count,
        "automorphism_pair_count": aut_count * aut_count,
        "defect_count": k ** relator_count,
        "lift_pair_count": k * k,
        "marked_orbit_count": k * k,
    }
    out["extension_class_count"] = out["automorphism_pair_count"] * out["defect_count"]
    out["cell_count"] = out["extension_class_count"] * out["lift_pair_count"]
    return out


def cursor_from_flat(flat: int, radix: dict[str, int]) -> dict[str, int]:
    require(0 <= flat < radix["cell_count"], "flat cursor outside cell")
    q, l = divmod(flat, radix["lift_pair_count"])
    a, d = divmod(q, radix["defect_count"])
    return {"aut_pair_index": a, "defect_index": d, "lift_pair_index": l}


def flat_from_cursor(cursor: dict[str, Any], radix: dict[str, int]) -> int:
    a = integer(cursor.get("aut_pair_index"), "aut_pair_index")
    d = integer(cursor.get("defect_index"), "defect_index")
    l = integer(cursor.get("lift_pair_index"), "lift_pair_index")
    require(a < radix["automorphism_pair_count"] and d < radix["defect_count"] and
            l < radix["lift_pair_count"], "cursor outside cell")
    return (a * radix["defect_count"] + d) * radix["lift_pair_count"] + l


def plan_digest(plan: dict[str, Any]) -> str:
    body = copy.deepcopy(plan)
    body.pop("plan_sha256", None)
    return digest(body)


def handoff_digest(handoff: dict[str, Any]) -> str:
    return digest(handoff)


def exact_aut_count(table: list[list[int]]) -> tuple[int, int]:
    """Independent finite replay of Aut(table), fixing label zero."""
    k = len(table)
    checked = 0
    count = 0
    for tail in itertools.permutations(range(1, k)):
        permutation = (0,) + tail
        checked += 1
        if all(permutation[table[a][b]] == table[permutation[a]][permutation[b]]
               for a in range(k) for b in range(k)):
            count += 1
    return count, checked


def validate_aut_receipt(receipt: Any, handoff: dict[str, Any],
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
    observed_count, observed_checked = exact_aut_count(table)
    require(receipt.get("expected_permutations") == expected and
            receipt.get("enumerated_permutations") == expected and
            observed_checked == expected and
            receipt.get("automorphism_count") == observed_count and
            integer(receipt.get("automorphism_count"), "Aut(H) count", 1) > 0,
            "exact Aut(H) preflight finite replay drift")
    return {
        "kind": "GHA_EXACT_TABLE_AUT_ENUMERATION_V3",
        "method": receipt["method"],
        "count": receipt["automorphism_count"],
        "receipt_sha256": claimed,
        "table_identity": table_identity,
        "receipt": receipt,
    }


def find_state(root: Path) -> Path:
    candidates = [root / ".d972-runtime" / "state.json", root / "state.json"]
    for path in candidates:
        if path.is_file():
            return path
    raise CheckStop("source artifact has no state.json")


def validate_source_state(state: dict[str, Any], state_path: Path) -> dict[str, Any]:
    require(state.get("schema_version") == "d972-dovetail-state/v1",
            "source mathematical state schema drift")
    require(state.get("status", {}).get("code") in {"UNKNOWN/RESUME", "CONTINUE"} and
            state.get("status", {}).get("terminal") is False and
            state.get("status", {}).get("resumable") is True,
            "source artifact is not a resumable v2 prefix")
    require(state.get("cursors", {}).get("exact_equal") is True and
            state["cursors"].get("producer") == state["cursors"].get("checker") ==
            state["cursors"].get("agreed"),
            "source cursor is not checker-agreed")
    require(state.get("hash_chain", {}).get("checkpoint_sha256") == state_hash(state),
            "source state checkpoint hash mismatch")
    source_run = state.get("run", {})
    run_id = source_run.get("run_id")
    require(isinstance(run_id, str) and run_id.isdigit() and not run_id.startswith("0"),
            "source run id is not a GHA run id")
    cursor = copy.deepcopy(state["cursors"]["agreed"])
    require(isinstance(cursor, dict) and isinstance(cursor.get("H"), dict),
            "source agreed cursor malformed")
    progress = state.get("receipts", {}).get("enumeration_progress")
    require(isinstance(progress, dict), "source enumeration progress absent")
    for key in ("k", "kernel_index", "automorphism_pair_index", "defect_index",
                "lift_pair_index"):
        integer(progress.get(key), f"source progress {key}")
    require(progress["k"] == cursor["k"] and
            progress["kernel_index"] == cursor["H"]["index"] and
            progress["automorphism_pair_index"] == cursor["outer_action"]["index"] and
            progress["defect_index"] == cursor["extension_class"]["index"] and
            progress["lift_pair_index"] == cursor["marked_orbit"]["index"],
            "source cursor/progress mismatch")
    last = state.get("receipts", {}).get("last_worker_receipt")
    require(isinstance(last, dict), "source active-cell receipt absent")
    last_checkpoint = last.get("v2_process_checkpoint_receipt")
    if not isinstance(last_checkpoint, dict):
        last_checkpoint = last if last.get("schema") == "d972_dovetail_worker/v2" else None
    require(isinstance(last_checkpoint, dict) and
            last_checkpoint.get("schema") == "d972_dovetail_worker/v2" and
            last_checkpoint.get("status") == "PASS" and
            last_checkpoint.get("mode") in {"candidate", "shadow-fiber"} and
            last_checkpoint.get("universe_id") == UNIVERSE and
            last_checkpoint.get("input_digest") == INPUT_DIGEST and
            isinstance(last_checkpoint.get("task_digest"), str) and
            len(last_checkpoint["task_digest"]) == 64 and
            all(ch in "0123456789abcdef" for ch in last_checkpoint["task_digest"]) and
            isinstance(last_checkpoint.get("dmtcp"), dict) and
            last_checkpoint.get("dmtcp", {}).get("enabled") is True and
            last_checkpoint.get("dmtcp", {}).get("contract_ready") is True and
            last_checkpoint.get("dmtcp", {}).get("contract_sha256") == V2_DMTCP_CONTRACT and
            last_checkpoint.get("cell_complete") is True and
            isinstance(last_checkpoint.get("cursor_before"), dict) and
            last_checkpoint.get("cursor_before") ==
            last_checkpoint.get("outer_cursor_before"),
            "source active-cell v2 checkpoint receipt absent")
    # A successful v2 run at a different code revision is not a valid prefix
    # for this v3 lane.  Bind the source runtime receipt to the exact checked
    # out v2 producer/checker/worker/manifest/workflow bytes before planning.
    runtime = state.get("receipts", {}).get("v2_runtime_integrity")
    require(isinstance(runtime, dict) and
            runtime.get("schema") == "d972-dovetail-runtime-integrity/v2" and
            runtime.get("dmtcp_contract_sha256") == V2_DMTCP_CONTRACT,
            "source v2 runtime-integrity receipt absent or contract drift")
    bindings = runtime.get("bindings")
    require(isinstance(bindings, dict), "source v2 code bindings absent")
    for name, path in {
        "producer_v2": V2_PRODUCER,
        "checker_v2": V2_CHECKER,
        "worker_v2": V2_WORKER,
        "workflow_v2": V2_WORKFLOW,
        "manifest_v2": V2_MANIFEST,
    }.items():
        binding = bindings.get(name)
        require(isinstance(binding, dict) and
                binding.get("path") == str(path.relative_to(ROOT)).replace("\\", "/") and
                binding.get("sha256") == file_digest(path),
                f"source v2 runtime-integrity drift: {name}")
    catalog = state.get("receipts", {}).get("kernel_catalog")
    require(isinstance(catalog, dict) and catalog.get("smallgroups_complete") is True and
            isinstance(catalog.get("tables"), list) and
            catalog.get("h_count") == len(catalog["tables"]) and
            len(catalog["tables"]) > progress["kernel_index"],
            "source lacks complete immutable H table catalogue")
    preflight = state.get("receipts", {}).get("producer_preflight", {}).get("worker", {})
    q_relators = preflight.get("q_relators")
    require(isinstance(q_relators, list) and q_relators,
            "source q-relator receipt absent")
    target_keys = state.get("receipts", {}).get("target_keys", {}).get("keys")
    require(isinstance(target_keys, list) and len(target_keys) == 972 and
            len(set(target_keys)) == 972 and all(isinstance(x, str) for x in target_keys),
            "source 972 target-key receipt absent")
    k = progress["k"]
    h = progress["kernel_index"]
    table = catalog["tables"][h]
    table_identity = digest({"k": k, "h_index": h, "table": table})
    require(isinstance(table, list) and len(table) == k, "source H table malformed")
    outer = {
        "aut_pair_index": cursor["outer_action"]["index"],
        "defect_index": cursor["extension_class"]["index"],
        "lift_pair_index": cursor["marked_orbit"]["index"],
    }
    outer_zero = all(value == 0 for value in outer.values())
    observed_radices = last_checkpoint.get("radices")
    observed_aut_count = None
    source_flat = 0
    if not outer_zero:
        require(isinstance(observed_radices, dict),
                "source active cursor lacks v2 radix receipt")
        observed_aut_count = integer(
            observed_radices.get("automorphism_count"),
            "source active automorphism count", 1
        )
        source_radix = task_radices(k, len(q_relators), observed_aut_count)
        source_flat = flat_from_cursor(outer, source_radix)
        require(source_flat > 0, "source active cursor did not produce a positive suffix")
    return {
        "run_id": run_id,
        "status_code": state["status"]["code"],
        "state_sha256": file_digest(state_path),
        "state_checkpoint_sha256": state["hash_chain"]["checkpoint_sha256"],
        "cursor_sha256": digest(cursor),
        "agreed_cursor": cursor,
        "source_flat": source_flat,
        "source_flat_authority": (
            "AGREED_CURSOR_AND_ACTIVE_V2_RADIX" if not outer_zero
            else "AGREED_CELL_BOUNDARY_ZERO"
        ),
        "observed_active_aut_count": observed_aut_count,
        "active_cell_receipt_sha256": digest(last_checkpoint),
        "table_catalog_sha256": digest(catalog["tables"]),
        "k": k,
        "h_index": h,
        "table_identity": table_identity,
        "table_catalog": catalog["tables"],
        "q_relators": q_relators,
        "target_keys": target_keys,
    }


def prepare_handoff(artifact_root: Path, output: Path) -> dict[str, Any]:
    load_manifest()
    state_path = find_state(artifact_root)
    state = load_json(state_path)
    source = validate_source_state(state, state_path)
    handoff = {
        "schema": HANDOFF_SCHEMA,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "input_digest": INPUT_DIGEST,
        "source": {
            key: source[key] for key in (
                "run_id", "status_code", "state_sha256", "state_checkpoint_sha256",
                "cursor_sha256", "active_cell_receipt_sha256", "table_catalog_sha256",
                "agreed_cursor", "source_flat", "source_flat_authority",
                "observed_active_aut_count",
            )
        },
        "source_cell": {
            "k": source["k"], "h_index": source["h_index"],
            "table_identity": source["table_identity"],
        },
        "relator_count": len(source["q_relators"]),
        "table_catalog": source["table_catalog"],
        "q_relators": source["q_relators"],
        "target_keys": source["target_keys"],
        "source_artifact_state_path": str(state_path.relative_to(artifact_root)).replace("\\", "/"),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(handoff, ensure_ascii=True, sort_keys=True, indent=2) + "\n",
                      encoding="utf-8")
    return handoff


def load_handoff(path: Path) -> dict[str, Any]:
    handoff = load_json(path)
    require(handoff.get("schema") == HANDOFF_SCHEMA and
            handoff.get("campaign_id") == CAMPAIGN and
            handoff.get("universe_id") == UNIVERSE and
            handoff.get("input_digest") == INPUT_DIGEST,
            "handoff immutable binding drift")
    source = handoff.get("source")
    require(isinstance(source, dict) and
            source.get("status_code") in {"UNKNOWN/RESUME", "CONTINUE"},
            "handoff source status drift")
    for key in ("state_sha256", "state_checkpoint_sha256", "cursor_sha256",
                "active_cell_receipt_sha256", "table_catalog_sha256"):
        value = source.get(key)
        require(isinstance(value, str) and len(value) == 64 and
                all(ch in "0123456789abcdef" for ch in value),
                f"handoff digest malformed: {key}")
    cell = handoff.get("source_cell")
    require(isinstance(cell, dict), "handoff source cell missing")
    k = integer(cell.get("k"), "source k", 1)
    h = integer(cell.get("h_index"), "source h", 0)
    tables = handoff.get("table_catalog")
    require(isinstance(tables, list) and h < len(tables) and
            source.get("table_catalog_sha256") == digest(tables),
            "handoff table catalogue drift")
    require(cell.get("table_identity") == digest({"k": k, "h_index": h,
                                                    "table": tables[h]}),
            "handoff source table identity drift")
    cursor = source.get("agreed_cursor")
    require(isinstance(cursor, dict) and isinstance(cursor.get("H"), dict) and
            cursor["H"].get("index") == h,
            "handoff source H/cursor drift")
    source_flat = integer(source.get("source_flat"), "source flat", 0)
    authority = source.get("source_flat_authority")
    require(authority in {"AGREED_CURSOR_AND_ACTIVE_V2_RADIX",
                          "AGREED_CELL_BOUNDARY_ZERO"},
            "handoff source-flat authority missing")
    require((source_flat > 0) ==
            (authority == "AGREED_CURSOR_AND_ACTIVE_V2_RADIX"),
            "handoff source-flat/authority mismatch")
    q_relators = handoff.get("q_relators")
    require(isinstance(q_relators, list) and q_relators and
            handoff.get("relator_count") == len(q_relators),
            "handoff q-relator drift")
    keys = handoff.get("target_keys")
    require(isinstance(keys, list) and len(keys) == 972 and len(set(keys)) == 972,
            "handoff target keys drift")
    require(source.get("cursor_sha256") == digest(source.get("agreed_cursor")),
            "handoff cursor digest drift")
    return handoff


def load_plan(path: Path, handoff: dict[str, Any]) -> dict[str, Any]:
    plan = load_json(path)
    require(plan.get("schema") == PLAN_SCHEMA and plan.get("campaign_id") == CAMPAIGN and
            plan.get("universe_id") == UNIVERSE and plan.get("input_digest") == INPUT_DIGEST,
            "plan immutable binding drift")
    require(plan.get("source_handoff_sha256") == handoff_digest(handoff),
            "plan handoff digest mismatch")
    require(plan.get("manifest_sha256") == file_digest(MANIFEST), "plan manifest drift")
    require(plan.get("plan_sha256") == plan_digest(plan), "plan digest mismatch")
    source = handoff["source"]
    plan_source = plan.get("source")
    require(isinstance(plan_source, dict) and
            plan_source.get("run_id") == source.get("run_id") and
            plan_source.get("state_sha256") == source.get("state_sha256") and
            plan_source.get("cursor_sha256") == source.get("cursor_sha256") and
            plan_source.get("source_flat") == source.get("source_flat"),
            "plan/source prefix binding drift")
    source_cell = handoff["source_cell"]
    cell = plan.get("cell")
    require(isinstance(cell, dict) and cell.get("k") == source_cell["k"] and
            isinstance(cell.get("h_index"), int) and
            cell["h_index"] == source_cell["h_index"],
            "plan must cover the source cursor's exact H")
    h = cell["h_index"]
    tables = handoff["table_catalog"]
    require(h < len(tables) and cell.get("table_identity") ==
            digest({"k": cell["k"], "h_index": h, "table": tables[h]}),
            "plan table identity drift")
    radix = plan.get("task_radix")
    require(isinstance(radix, dict), "plan radix missing")
    for key, value in task_radices(cell["k"], len(handoff["q_relators"]),
                                    radix.get("automorphism_count")).items():
        require(radix.get(key) == value, f"plan radix formula drift: {key}")
    authority = plan.get("aut_count_authority")
    require(isinstance(authority, dict), "plan Aut(H) authority missing")
    observed_authority = validate_aut_receipt(authority.get("receipt"), handoff, h)
    require(authority == observed_authority and
            authority["count"] == radix["automorphism_count"],
            "plan Aut(H) authority/count drift")
    require(radix.get("order") == "aut_pair_then_defect_then_lift_v1" and
            radix.get("interval_semantics") == "half_open" and
            radix.get("index_origin") == 0 and radix.get("k") == cell["k"] and
            radix.get("h_index") == h and radix.get("relator_count") == len(handoff["q_relators"]),
            "plan radix convention drift")
    shard = plan.get("shard")
    require(isinstance(shard, dict), "plan shard missing")
    total = radix["cell_count"]
    coverage_start = integer(source.get("source_flat"), "source flat", 0)
    require(coverage_start < total, "source H has no unexamined suffix")
    start = integer(shard.get("flat_start"), "flat_start")
    stop = integer(shard.get("flat_stop"), "flat_stop", 1)
    count = integer(shard.get("count"), "shard_count", 1)
    index = integer(shard.get("index"), "shard_index")
    require(index < count and coverage_start <= start < stop <= total and
            shard.get("flat_count") == stop - start and
            shard.get("coverage_start") == coverage_start,
            "plan interval drift")
    require(shard.get("cursor_before") == cursor_from_flat(start, radix),
            "plan cursor-before drift")
    expected_after = cursor_from_flat(stop, radix) if stop < total else None
    require(shard.get("cursor_after_exclusive") == expected_after,
            "plan exclusive cursor drift")
    require(plan.get("nonoverlap") == {
        "source_h": source_cell["h_index"], "source_k": source_cell["k"],
        "source_flat": coverage_start,
        "rule": "same_h_suffix_from_agreed_cursor",
        "status": "DISJOINT_BY_ACTIVE_CURSOR_SUFFIX",
    }, "plan nonoverlap receipt drift")
    return plan


def read_ledger(path: Path) -> list[dict[str, Any]]:
    require(path.is_file(), "shard ledger missing")
    rows: list[dict[str, Any]] = []
    parent: str | None = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        require(isinstance(row, dict) and row.get("schema") == RECEIPT_SCHEMA,
                f"ledger row {number} schema drift")
        require(row.get("record_index") == len(rows) and
                row.get("parent_record_sha256") == parent,
                f"ledger row {number} sequence gap/fork")
        claimed = row.get("record_sha256")
        body = copy.deepcopy(row)
        body["record_sha256"] = ZERO
        require(claimed == digest(body), f"ledger row {number} digest tamper")
        rows.append(row)
        parent = claimed
    return rows


def safe_child(root: Path, relative: Any, label: str) -> Path:
    require(isinstance(relative, str) and relative and
            not Path(relative).is_absolute(), f"{label} path is not relative")
    base = root.resolve()
    path = (base / relative).resolve()
    require(path == base or base in path.parents, f"{label} path escapes shard root")
    return path


def verify_worker(path: Path, expected_mode: str, row: dict[str, Any],
                  plan: dict[str, Any]) -> dict[str, Any]:
    require(path.is_file() and file_digest(path) == row.get(
        "candidate_sha256" if expected_mode == "candidate" else "shadow_sha256"),
            f"worker {expected_mode} file digest mismatch")
    envelope = load_json(path)
    require(envelope.get("schema") == "d972_dovetail_worker/v2" and
            envelope.get("mode") == expected_mode and envelope.get("status") == "PASS",
            f"worker {expected_mode} schema/status drift")
    require(envelope.get("task_digest") == row.get("task_sha256") and
            envelope.get("universe_id") == UNIVERSE and
            envelope.get("input_digest") == INPUT_DIGEST,
            f"worker {expected_mode} task/input drift")
    require(envelope.get("cell_complete") is True and
            envelope.get("cursor_before") == row.get("cursor_before") and
            envelope.get("outer_cursor_before") == row.get("cursor_before"),
            f"worker {expected_mode} cursor/completion drift")
    if expected_mode == "shadow-fiber":
        require(envelope.get("classification_complete") is True and
                envelope.get("outer_advance_authorized") is True,
                "shadow worker classification is incomplete")
    radix = plan["task_radix"]
    observed = envelope.get("radices")
    require(isinstance(observed, dict), "worker radix absent")
    for key in ("automorphism_count", "automorphism_pair_count", "defect_count",
                "extension_class_count", "marked_orbit_count"):
        require(observed.get(key) == radix[key], f"worker radix mismatch: {key}")
    dmtcp = envelope.get("dmtcp", {})
    require(dmtcp.get("enabled") is True and dmtcp.get("contract_ready") is True and
            dmtcp.get("contract_sha256") == V2_DMTCP_CONTRACT,
            f"worker {expected_mode} DMTCP binding drift")
    payload = envelope.get("payload")
    require(isinstance(payload, dict) and payload.get("schema") == "d972_dovetail_worker/v1" and
            payload.get("mode") == expected_mode and payload.get("status") == "PASS",
            f"worker {expected_mode} payload drift")
    return payload


def verify_rows(plan: dict[str, Any], out_dir: Path, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    start = plan["shard"]["flat_start"]
    checked: list[dict[str, Any]] = []
    for index, row in enumerate(rows):
        require(row.get("campaign_id") == CAMPAIGN and row.get("universe_id") == UNIVERSE and
                row.get("input_digest") == INPUT_DIGEST and
                row.get("manifest_sha256") == plan["manifest_sha256"] and
                row.get("plan_sha256") == plan["plan_sha256"] and
                row.get("source_handoff_sha256") == plan["source_handoff_sha256"],
                f"receipt {index} immutable binding drift")
        require(row.get("record_index") == index and row.get("flat_index") == start + index and
                row.get("shard_index") == plan["shard"]["index"] and
                row.get("shard_count") == plan["shard"]["count"] and
                row.get("complete") is True and row.get("cap_hit") is False,
                f"receipt {index} interval/complete drift")
        require(row.get("task_radix_sha256") == digest(plan["task_radix"]),
                f"receipt {index} task-radix digest drift")
        require(row.get("cursor_sha256") == digest(row.get("cursor_before")),
                f"receipt {index} cursor digest drift")
        task_path = safe_child(out_dir, row.get("task_path"), f"receipt {index} task")
        require(task_path.is_file() and file_digest(task_path) == row.get("task_sha256"),
                f"receipt {index} task digest drift")
        candidate = verify_worker(safe_child(out_dir, row.get("candidate_path"),
                                             f"receipt {index} candidate"),
                                  "candidate", row, plan)
        accepted = candidate.get("accepted_count") == 1
        require(candidate.get("accepted_count") in (0, 1), f"receipt {index} accepted count drift")
        if accepted:
            require(row.get("shadow_path") and row.get("shadow_sha256"),
                    f"receipt {index} accepted candidate lacks shadow")
            require(candidate.get("classification_complete") is False and
                    candidate.get("outer_advance_authorized") is False and
                    candidate.get("cursor_after") == row["cursor_before"],
                    f"receipt {index} candidate boundary drift")
            shadow = verify_worker(safe_child(out_dir, row.get("shadow_path"),
                                              f"receipt {index} shadow"),
                                   "shadow-fiber", row, plan)
            require(row.get("zero_fiber") is (shadow.get("campaign_stop_first_empty_fiber") is True) and
                    row.get("isolated") is (shadow.get("isolated") is True) and
                    row.get("exact_972_fibers") is (shadow.get("exact_972_fibers") is True) and
                    row.get("target_key_count") == shadow.get("target_key_count"),
                    f"receipt {index} shadow summary drift")
            require(shadow.get("target_key_count") == 972 or
                    shadow.get("campaign_stop_first_empty_fiber") is False,
                    f"receipt {index} target count drift")
        else:
            require(row.get("shadow_path") is None and row.get("zero_fiber") is False and
                    row.get("isolated") is False and row.get("exact_972_fibers") is False and
                    row.get("target_key_count") is None and
                    candidate.get("classification_complete") is True and
                    candidate.get("outer_advance_authorized") is True,
                    f"receipt {index} rejected candidate summary drift")
        checked.append(row)
    return checked


def seal_digest(seal: dict[str, Any]) -> str:
    body = copy.deepcopy(seal)
    body.pop("seal_sha256", None)
    return digest(body)


def verify_shard(handoff_path: Path, plan_path: Path, state_path: Path,
                 out_dir: Path, seal_path: Path) -> dict[str, Any]:
    load_manifest()
    handoff = load_handoff(handoff_path)
    plan = load_plan(plan_path, handoff)
    state = load_json(state_path)
    require(state.get("schema") == STATE_SCHEMA and
            state.get("plan_sha256") == plan["plan_sha256"] and
            state.get("handoff_sha256") == handoff_digest(handoff) and
            state.get("hash_chain", {}).get("checkpoint_sha256") == state_hash(state),
            "v3 state binding/hash drift")
    rows = read_ledger(out_dir / "shard-ledger.jsonl")
    require(state.get("next_flat") == plan["shard"]["flat_start"] + len(rows),
            "v3 state/ledger cursor drift")
    checked = verify_rows(plan, out_dir, rows)
    stop = plan["shard"]["flat_stop"]
    next_flat = state["next_flat"]
    observed_zero_rows = [row for row in checked if row.get("zero_fiber") is True]
    require(next_flat == stop or observed_zero_rows,
            "partial shard cannot be postchecked as complete")
    zero_rows = [row for row in observed_zero_rows if row.get("isolated") is True and
                 row.get("exact_972_fibers") is True and row.get("target_key_count") == 972]
    if zero_rows:
        status = "A_TERMINAL"
        global_b = "NOT_APPLICABLE_A"
        terminal_a = True
    else:
        require(next_flat == stop, "nonzero partial shard is UNKNOWN/RESUME")
        status = ("UNKNOWN_SHARD_EXHAUSTED_NONISOLATED_ZERO"
                  if observed_zero_rows else "UNKNOWN_SHARD_EXHAUSTED_NO_ZERO")
        global_b = "UNKNOWN_NOT_GLOBAL_B"
        terminal_a = False
    seal = {
        "schema": SEAL_SCHEMA,
        "status": status,
        "terminal_A": terminal_a,
        "zero_fiber_observed": bool(observed_zero_rows),
        "isolated": bool(zero_rows),
        "producer_checker_agree": True,
        "final_postcheck_sealed": True,
        "global_b_status": global_b,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "input_digest": INPUT_DIGEST,
        "manifest_sha256": plan["manifest_sha256"],
        "source_handoff_sha256": handoff_digest(handoff),
        "plan_sha256": plan["plan_sha256"],
        "state_sha256": state["hash_chain"]["checkpoint_sha256"],
        "ledger_sha256": file_digest(out_dir / "shard-ledger.jsonl"),
        "shard_index": plan["shard"]["index"],
        "shard_count": plan["shard"]["count"],
        "flat_start": plan["shard"]["flat_start"],
        "flat_stop": plan["shard"]["flat_stop"],
        "zero_record_sha256": zero_rows[0]["record_sha256"] if zero_rows else None,
    }
    seal["seal_sha256"] = seal_digest(seal)
    seal_path.parent.mkdir(parents=True, exist_ok=True)
    seal_path.write_text(json.dumps(seal, ensure_ascii=True, sort_keys=True, indent=2) + "\n",
                         encoding="utf-8")
    return seal


def reject(fn: Any) -> None:
    try:
        fn()
    except (CheckStop, KeyError, TypeError, ValueError):
        return
    raise AssertionError("negative self-test was accepted")


def self_test() -> None:
    intervals = [(1, 3, 0), (3, 5, 1), (5, 7, 2)]

    def exact(rows: list[tuple[int, int, int]], begin: int = 1, end: int = 7) -> None:
        require(len(rows) == 3, "missing/duplicate interval")
        require(len({x[2] for x in rows}) == 3, "duplicate shard index")
        ordered = sorted(rows)
        cursor = begin
        for start, stop, _index in ordered:
            require(start == cursor and start < stop, "gap/overlap")
            cursor = stop
        require(cursor == end, "interval does not exhaust cell")

    exact(intervals)
    reject(lambda: exact([(1, 2, 0), (3, 5, 1), (5, 7, 2)]))
    reject(lambda: exact([(1, 3, 0), (2, 5, 1), (5, 7, 2)]))
    reject(lambda: exact([(1, 3, 0), (3, 5, 0), (5, 7, 2)]))
    reject(lambda: exact([(1, 3, 0), (3, 5, 1)]))
    reject(lambda: exact([(0, 2, 0), (2, 4, 1), (4, 7, 2)]))
    row = {"schema": RECEIPT_SCHEMA, "record_index": 0,
           "parent_record_sha256": None, "flat_index": 0}
    row["record_sha256"] = ZERO
    row["record_sha256"] = digest(row)
    row["flat_index"] = 1
    reject(lambda: require(row["record_sha256"] == digest(row), "tampered row"))
    print("SELFTEST_PASS schema=" + SEAL_SCHEMA +
          " suffix_gap_overlap_missing_duplicate_tamper=covered")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--prepare-handoff", action="store_true")
    parser.add_argument("--validate-aut-preflight", action="store_true")
    parser.add_argument("--validate-plan", action="store_true")
    parser.add_argument("--verify-shard", action="store_true")
    parser.add_argument("--artifact-root", type=Path)
    parser.add_argument("--handoff", type=Path)
    parser.add_argument("--aut-preflight", type=Path)
    parser.add_argument("--h-index", type=int)
    parser.add_argument("--plan", type=Path)
    parser.add_argument("--state", type=Path)
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--seal-output", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.self_test:
            self_test()
            return 0
        require(sum(bool(x) for x in
                     (args.prepare_handoff, args.validate_aut_preflight,
                      args.validate_plan, args.verify_shard)) == 1,
                "select exactly one checker operation")
        if args.prepare_handoff:
            require(args.artifact_root is not None and args.handoff is not None,
                    "prepare-handoff paths missing")
            prepare_handoff(args.artifact_root.resolve(), args.handoff.resolve())
            print("HANDOFF_READY sha256=" + file_digest(args.handoff.resolve()))
            return 0
        require(args.handoff is not None,
                "handoff/plan paths missing")
        handoff = load_handoff(args.handoff.resolve())
        if args.validate_aut_preflight:
            require(args.aut_preflight is not None and args.h_index is not None,
                    "Aut(H) preflight paths/H missing")
            receipt = load_json(args.aut_preflight.resolve())
            authority = validate_aut_receipt(receipt, handoff, args.h_index)
            print(json.dumps({"status": "AUT_PREFLIGHT_CHECKED",
                              "automorphism_count": authority["count"],
                              "receipt_sha256": authority["receipt_sha256"]},
                             sort_keys=True))
            return 0
        require(args.plan is not None, "handoff/plan paths missing")
        
        plan = load_plan(args.plan.resolve(), handoff)
        if args.validate_plan:
            print("PLAN_VALID sha256=" + plan["plan_sha256"])
            return 0
        require(args.state is not None and args.out_dir is not None and
                args.seal_output is not None, "verify-shard paths missing")
        seal = verify_shard(args.handoff.resolve(), args.plan.resolve(),
                            args.state.resolve(), args.out_dir.resolve(),
                            args.seal_output.resolve())
        print(json.dumps({"status": seal["status"], "seal_sha256": seal["seal_sha256"],
                          "global_b_status": seal["global_b_status"]}, sort_keys=True))
        return 0
    except CheckStop as exc:
        print(f"STATE_STOP {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
