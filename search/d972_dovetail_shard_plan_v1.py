#!/usr/bin/env python3
"""Plan and fail-closed-check deterministic shards for D972 A search.

This is an independent planning/checking aid, not a replacement for the
whole-process DMTCP workflow.  The existing v2 workflow accepts only
``resume_run_id`` and ``slice_minutes``; it has no shard input and its
``D972_TASK_G`` files are generated inside the producer.  Consequently a plan
made here is explicitly ``PLAN_ONLY_NOT_DISPATCHABLE_WITH_CURRENT_WORKFLOW_V2``
until a versioned worker/producer and workflow bind these fields.

For one fixed ``(k, H)`` cell the producer's mixed-radix order is

    flat = ((aut_pair_index * defect_count) + defect_index) * lift_pair_count
           + lift_pair_index,

with ``lift_pair_index`` changing fastest.  A shard is a balanced half-open
interval ``[start, stop)`` in that flat space.  The intervals are disjoint and
cover the complete cell; cursor conversion is independently checked here.

The receipt classifier has deliberately narrow authority.  A complete exact
shard with a sealed, independently agreed isolated zero fiber may be marked
``A_TERMINAL_ELIGIBLE``.  A cap, partial shard, missing shard, non-isolated
zero, or missing postcheck is ``UNKNOWN``.  Only a complete all-shard cover
with no zero fiber yields ``B_SIDE_EVIDENCE_LOCAL_SHARDS_EXHAUSTED``; this is
not a global B theorem and does not claim survival in all refinements.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "search" / "d972_dovetail_manifest_v2.json"
SCHEMA = "d972-dovetail-shard-plan/v1"
RECEIPT_SCHEMA = "d972-dovetail-shard-receipt/v1"
CAMPAIGN = "d972-roof-A-semidecision-v2"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT_DIGEST = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def sha(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def plan_digest(plan: dict[str, Any]) -> str:
    body = dict(plan)
    body.pop("plan_sha256", None)
    return sha(body)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def integer(value: Any, name: str, *, minimum: int = 0) -> int:
    require(isinstance(value, int) and not isinstance(value, bool) and value >= minimum,
            f"{name} must be an integer >= {minimum}")
    return value


def load_manifest(path: Path = DEFAULT_MANIFEST) -> dict[str, Any]:
    raw = path.read_bytes()
    obj = json.loads(raw.decode("utf-8"))
    require(obj.get("schema") == "d972-dovetail-orchestration/v2",
            "manifest schema drift")
    require(obj.get("campaign_id") == CAMPAIGN and obj.get("universe_id") == UNIVERSE,
            "manifest campaign/universe drift")
    require(obj.get("search_input_set_sha256") == INPUT_DIGEST,
            "manifest input digest drift")
    policy = obj.get("terminal_policy")
    require(isinstance(policy, dict), "manifest terminal policy missing")
    require(policy.get("B") == "not emitted by this unbounded semidecision workflow" and
            policy.get("partial_checkpoint") == "UNKNOWN/RESUME only" and
            policy.get("finite_cap") == "never terminal",
            "manifest terminal policy drift")
    return {
        "manifest_path": str(path.relative_to(ROOT).as_posix())
        if path.is_relative_to(ROOT) else str(path),
        "manifest_sha256": sha_bytes(raw),
        "campaign_id": obj["campaign_id"],
        "universe_id": obj["universe_id"],
        "input_digest": obj["search_input_set_sha256"],
        "terminal_policy": policy,
    }


def radices(k: int, relator_count: int, aut_count: int) -> dict[str, int]:
    k = integer(k, "k", minimum=1)
    relator_count = integer(relator_count, "relator_count", minimum=1)
    aut_count = integer(aut_count, "aut_count", minimum=1)
    # These are the exact producer loops: automorphism pairs, all defect
    # tuples over k, then marked lift pairs over k.
    result = {
        "automorphism_count": aut_count,
        "automorphism_pair_count": aut_count * aut_count,
        "defect_count": k ** relator_count,
        "lift_pair_count": k * k,
    }
    result["cell_count"] = (
        result["automorphism_pair_count"] * result["defect_count"] *
        result["lift_pair_count"]
    )
    require(result["cell_count"] > 0, "empty task cell")
    return result


def flat_to_cursor(flat: int, R: dict[str, int]) -> dict[str, int]:
    total = R["cell_count"]
    flat = integer(flat, "flat", minimum=0)
    require(flat < total, "flat cursor outside cell")
    lift = R["lift_pair_count"]
    defect = R["defect_count"]
    q, lift_index = divmod(flat, lift)
    aut_index, defect_index = divmod(q, defect)
    return {
        "aut_pair_index": aut_index,
        "defect_index": defect_index,
        "lift_pair_index": lift_index,
    }


def cursor_to_flat(cursor: Any, R: dict[str, int]) -> int:
    require(isinstance(cursor, dict), "cursor must be an object")
    a = integer(cursor.get("aut_pair_index"), "aut_pair_index")
    d = integer(cursor.get("defect_index"), "defect_index")
    l = integer(cursor.get("lift_pair_index"), "lift_pair_index")
    require(a < R["automorphism_pair_count"], "aut cursor outside cell")
    require(d < R["defect_count"], "defect cursor outside cell")
    require(l < R["lift_pair_count"], "lift cursor outside cell")
    return (a * R["defect_count"] + d) * R["lift_pair_count"] + l


def balanced_interval(total: int, shard_count: int, shard_index: int) -> tuple[int, int]:
    total = integer(total, "total", minimum=1)
    shard_count = integer(shard_count, "shard_count", minimum=1)
    shard_index = integer(shard_index, "shard_index")
    require(shard_count <= total, "shard_count would create an empty shard")
    require(shard_index < shard_count, "shard_index outside shard set")
    q, r = divmod(total, shard_count)
    start = shard_index * q + min(shard_index, r)
    stop = start + q + (1 if shard_index < r else 0)
    require(0 <= start < stop <= total, "invalid balanced interval")
    return start, stop


def overlap(left: tuple[int, int], right: tuple[int, int]) -> bool:
    return max(left[0], right[0]) < min(left[1], right[1])


def make_plan(*, k: int, h_index: int, aut_count: int, relator_count: int,
              shard_count: int, shard_index: int, manifest: dict[str, Any],
              occupied: tuple[int, int] | None = None) -> dict[str, Any]:
    k = integer(k, "k", minimum=1)
    h_index = integer(h_index, "h_index")
    require(manifest.get("campaign_id") == CAMPAIGN,
            "manifest campaign binding drift")
    require(manifest.get("universe_id") == UNIVERSE,
            "manifest universe binding drift")
    require(manifest.get("input_digest") == INPUT_DIGEST,
            "manifest input binding drift")
    require(isinstance(manifest.get("manifest_sha256"), str) and
            len(manifest["manifest_sha256"]) == 64 and
            all(ch in "0123456789abcdef" for ch in manifest["manifest_sha256"]),
            "manifest digest missing or malformed")
    R = radices(k, relator_count, aut_count)
    start, stop = balanced_interval(R["cell_count"], shard_count, shard_index)
    if occupied is None:
        overlap_status = "UNKNOWN_NO_ACTIVE_RUN_INTERVAL"
    else:
        occupied_start = integer(occupied[0], "occupied_start")
        occupied_stop = integer(occupied[1], "occupied_stop", minimum=1)
        require(occupied_start < occupied_stop <= R["cell_count"],
                "occupied interval outside cell")
        require(not overlap((start, stop), (occupied_start, occupied_stop)),
                "planned shard overlaps active run interval")
        overlap_status = "DISJOINT_FROM_SUPPLIED_ACTIVE_INTERVAL"
    task_radix = {
        "order": "aut_pair_then_defect_then_lift_v1",
        "index_origin": 0,
        "interval_semantics": "half_open",
        "k": k,
        "h_index": h_index,
        "relator_count": integer(relator_count, "relator_count", minimum=1),
        **R,
    }
    plan = {
        "schema": SCHEMA,
        "status": "PLAN_ONLY_NOT_DISPATCHABLE_WITH_CURRENT_WORKFLOW_V2",
        "dispatchability": {
            "workflow": ".github/workflows/d972-dovetail-v2.yml",
            "dispatch_inputs": ["resume_run_id", "slice_minutes"],
            "task_input_supported": False,
            "reason": (
                "v2 producer creates D972_TASK_G internally and the workflow has "
                "no shard/range input; this plan cannot be injected by dispatch"
            ),
        },
        "campaign_id": manifest["campaign_id"],
        "universe_id": manifest["universe_id"],
        "input_digest": manifest["input_digest"],
        "manifest_sha256": manifest["manifest_sha256"],
        "cell": {"k": k, "h_index": h_index},
        "task_radix": task_radix,
        "task_radix_sha256": sha(task_radix),
        "shard": {
            "count": shard_count,
            "index": shard_index,
            "flat_start": start,
            "flat_stop": stop,
            "flat_count": stop - start,
            "cursor_before": flat_to_cursor(start, R),
            # A half-open endpoint at cell_count has no in-cell cursor.  The
            # flat_stop field remains the authoritative exclusive boundary.
            "cursor_after_exclusive": (flat_to_cursor(stop, R)
                                        if stop < R["cell_count"] else None),
        },
        "active_run_overlap": {
            "supplied_interval": (list(occupied) if occupied is not None else None),
            "status": overlap_status,
            "authority": "planner_only; active GHA state artifact remains authoritative",
        },
        "terminal_policy": {
            "zero_fiber_only_A": True,
            "partial_or_cap": "UNKNOWN",
            "all_shards_no_zero": "B_SIDE_EVIDENCE_LOCAL_SHARDS_EXHAUSTED",
            "global_B_claim": False,
        },
    }
    plan["plan_sha256"] = plan_digest(plan)
    return plan


def validate_cover(plans: Iterable[dict[str, Any]]) -> dict[str, Any]:
    rows = list(plans)
    require(rows, "empty shard plan")
    first = rows[0]
    require(first.get("schema") == SCHEMA, "plan schema drift")
    basis_fields = ("campaign_id", "universe_id", "input_digest",
                    "manifest_sha256", "cell")
    for field in basis_fields:
        require(field in first, f"plan basis field missing: {field}")
    require(first["campaign_id"] == CAMPAIGN and
            first["universe_id"] == UNIVERSE and
            first["input_digest"] == INPUT_DIGEST,
            "plan campaign/universe/input drift")
    task = first.get("task_radix")
    require(isinstance(task, dict), "task radix missing")
    cell = first.get("cell")
    require(isinstance(cell, dict), "plan cell missing")
    require(integer(cell.get("k"), "cell k", minimum=1) ==
            integer(task.get("k"), "task k", minimum=1) and
            integer(cell.get("h_index"), "cell h_index") ==
            integer(task.get("h_index"), "task h_index"),
            "plan cell/task binding drift")
    expected_radices = radices(task.get("k"), task.get("relator_count"),
                               task.get("automorphism_count"))
    for field, value in expected_radices.items():
        require(task.get(field) == value, f"task radix formula drift: {field}")
    require(task.get("order") == "aut_pair_then_defect_then_lift_v1" and
            task.get("index_origin") == 0 and
            task.get("interval_semantics") == "half_open",
            "task radix convention drift")
    total = task.get("cell_count")
    count = first.get("shard", {}).get("count")
    require(isinstance(total, int) and total > 0 and isinstance(count, int) and
            not isinstance(count, bool) and count > 0,
            "plan cell/shard count missing")
    intervals: list[tuple[int, int, int]] = []
    seen: set[int] = set()
    for plan in rows:
        require(plan.get("schema") == SCHEMA and plan.get("task_radix") == task,
                "plan basis mismatch")
        require(all(plan.get(field) == first[field] for field in basis_fields),
                "plan campaign/cell/digest basis mismatch")
        require(plan.get("plan_sha256") == plan_digest(plan),
                "plan digest mismatch")
        require(plan.get("task_radix_sha256") == sha(task), "task radix digest drift")
        shard = plan.get("shard")
        require(isinstance(shard, dict), "shard object missing")
        index = integer(shard.get("index"), "shard index")
        require(shard.get("count") == count and index < count, "shard index/count drift")
        start = integer(shard.get("flat_start"), "flat_start")
        stop = integer(shard.get("flat_stop"), "flat_stop", minimum=1)
        require(start < stop <= total and shard.get("flat_count") == stop - start,
                "invalid shard interval")
        require(shard.get("cursor_before") == flat_to_cursor(start, task),
                "cursor-before mismatch")
        expected_after = flat_to_cursor(stop, task) if stop < total else None
        require(shard.get("cursor_after_exclusive") == expected_after,
                "exclusive cursor mismatch")
        require(index not in seen, "duplicate shard index")
        seen.add(index)
        intervals.append((start, stop, index))
    require(len(intervals) == count, "partial shard plan")
    intervals.sort()
    cursor = 0
    for start, stop, _index in intervals:
        require(start == cursor, "shard gap or overlap")
        cursor = stop
    require(cursor == total, "shard cover does not exhaust task cell")
    return {"shard_count": count, "cell_count": total, "exact_cover": True}


def classify_receipts(plans: Iterable[dict[str, Any]],
                      receipts: Iterable[dict[str, Any]]) -> dict[str, Any]:
    """Classify only sealed shard receipts; never infer a global B result."""
    plan_rows = list(plans)
    cover = validate_cover(plan_rows)
    by_index = {row["shard"]["index"]: row for row in plan_rows}
    receipt_rows = list(receipts)
    if len(receipt_rows) != cover["shard_count"]:
        return {
            "status": "UNKNOWN",
            "reason": "partial_receipt_set",
            "global_b_status": "UNKNOWN",
            "cover": cover,
        }
    seen: set[int] = set()
    zero_indices: list[int] = []
    for receipt in receipt_rows:
        require(isinstance(receipt, dict) and receipt.get("schema") == RECEIPT_SCHEMA,
                "receipt schema drift")
        index = integer(receipt.get("shard_index"), "receipt shard index")
        require(index in by_index and index not in seen, "receipt shard set drift")
        seen.add(index)
        plan = by_index[index]
        require(receipt.get("campaign_id") == plan["campaign_id"] and
                receipt.get("universe_id") == plan["universe_id"] and
                receipt.get("input_digest") == plan["input_digest"] and
                receipt.get("manifest_sha256") == plan["manifest_sha256"] and
                receipt.get("shard_count") == plan["shard"]["count"],
                "receipt campaign/cell binding mismatch")
        require(receipt.get("task_radix_sha256") == plan["task_radix_sha256"],
                "receipt task radix mismatch")
        complete = receipt.get("complete") is True
        cap_hit = receipt.get("cap_hit") is True
        if not complete or cap_hit:
            return {
                "status": "UNKNOWN",
                "reason": "partial_or_cap_shard",
                "global_b_status": "UNKNOWN",
                "cover": cover,
            }
        zero = receipt.get("zero_fiber") is True
        if zero and not (
            receipt.get("isolated") is True and
            receipt.get("producer_checker_agree") is True and
            receipt.get("final_postcheck_sealed") is True
        ):
            return {
                "status": "UNKNOWN",
                "reason": "zero_fiber_without_isolated_agreed_postcheck",
                "global_b_status": "UNKNOWN",
                "cover": cover,
            }
        if zero:
            zero_indices.append(index)
    if zero_indices:
        return {
            "status": "A_TERMINAL_ELIGIBLE",
            "reason": "sealed isolated zero fiber",
            "zero_shards": sorted(zero_indices),
            "global_b_status": "NOT_APPLICABLE_A",
            "cover": cover,
        }
    return {
        "status": "B_SIDE_EVIDENCE_LOCAL_SHARDS_EXHAUSTED",
        "reason": "all planned shards complete with no zero fiber",
        "zero_shards": [],
        "global_b_status": "UNKNOWN_NOT_GLOBAL_B",
        "cover": cover,
    }


def self_test() -> None:
    manifest = load_manifest()
    kwargs = {"k": 3, "h_index": 4, "aut_count": 3, "relator_count": 2,
              "shard_count": 7, "manifest": manifest}
    plans = [make_plan(shard_index=index, **kwargs) for index in range(7)]
    require(validate_cover(plans)["exact_cover"] is True, "cover self-test failed")
    R = plans[0]["task_radix"]
    for flat in (0, 1, R["cell_count"] - 1):
        require(cursor_to_flat(flat_to_cursor(flat, R), R) == flat,
                "cursor round-trip failed")
    occupied = (plans[0]["shard"]["flat_start"], plans[0]["shard"]["flat_stop"])
    try:
        make_plan(shard_index=0, occupied=occupied, **kwargs)
    except ValueError:
        pass
    else:
        raise AssertionError("overlapping active interval accepted")
    complete_receipts = [{
        "schema": RECEIPT_SCHEMA, "shard_index": index,
        "campaign_id": plans[index]["campaign_id"],
        "universe_id": plans[index]["universe_id"],
        "input_digest": plans[index]["input_digest"],
        "manifest_sha256": plans[index]["manifest_sha256"],
        "shard_count": plans[index]["shard"]["count"],
        "task_radix_sha256": plans[index]["task_radix_sha256"],
        "complete": True, "cap_hit": False, "zero_fiber": False,
    } for index in range(7)]
    classified = classify_receipts(plans, complete_receipts)
    require(classified["status"] == "B_SIDE_EVIDENCE_LOCAL_SHARDS_EXHAUSTED" and
            classified["global_b_status"] == "UNKNOWN_NOT_GLOBAL_B",
            "all-shard B-side classification drift")
    partial = list(complete_receipts)
    partial[0] = dict(partial[0], complete=False)
    require(classify_receipts(plans, partial)["status"] == "UNKNOWN",
            "partial shard was promoted")
    require(classify_receipts(plans, complete_receipts[:-1])["status"] == "UNKNOWN",
            "missing shard was promoted")
    zero = list(complete_receipts)
    zero[0] = dict(zero[0], zero_fiber=True, isolated=True,
                   producer_checker_agree=True, final_postcheck_sealed=True)
    require(classify_receipts(plans, zero)["status"] == "A_TERMINAL_ELIGIBLE",
            "sealed zero fiber was not classified A")
    print("SELFTEST_PASS schema=" + SCHEMA)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--k", type=int)
    parser.add_argument("--h-index", type=int)
    parser.add_argument("--aut-count", type=int)
    parser.add_argument("--relator-count", type=int)
    parser.add_argument("--shard-count", type=int)
    parser.add_argument("--shard-index", type=int)
    parser.add_argument("--occupied-start", type=int)
    parser.add_argument("--occupied-stop", type=int)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    required = (args.k, args.h_index, args.aut_count, args.relator_count,
                args.shard_count, args.shard_index)
    require(all(value is not None for value in required),
            "all cell/shard parameters are required without --self-test")
    occupied = None
    if (args.occupied_start is None) != (args.occupied_stop is None):
        raise ValueError("occupied start/stop must be supplied together")
    if args.occupied_start is not None:
        occupied = (args.occupied_start, args.occupied_stop)
    manifest = load_manifest(args.manifest.resolve())
    plan = make_plan(k=args.k, h_index=args.h_index, aut_count=args.aut_count,
                     relator_count=args.relator_count,
                     shard_count=args.shard_count, shard_index=args.shard_index,
                     manifest=manifest, occupied=occupied)
    output = json.dumps(plan, ensure_ascii=True, sort_keys=True, indent=2) + "\n"
    if args.output is None:
        print(output, end="")
    else:
        args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
        args.output.resolve().write_text(output, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
