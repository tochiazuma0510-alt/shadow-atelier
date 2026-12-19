#!/usr/bin/env python3
"""Independent plan and receipt checker for the k=8 split relative lane.

The v4 number 8208 is a G9-side action census.  This module fixes the next
radix: every surviving marked action, followed by all 64 marked H-lifts.  It
does not pretend that a finite all-pass is B.  A receipt is terminal-A
eligible only when the GAP producer has separately closed the full-Q,
derived-membership, generation, settlement, 972-fibre, and outside-648 gates.

The checker intentionally does not invoke GAP.  It is the independent side
of the producer/checker contract and is also useful for making one-cell GHA
tasks without materialising the extension group of order 8*|Q|.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "d972-k8-split-shard/v5"
PLAN_SCHEMA = "d972-k8-split-plan/v5"
MERGE_SCHEMA = "d972-k8-split-merge/v5"
CAMPAIGN = "d972-roof-A-semidecision-k8-split-v5"
UNIVERSE = "all-five-order-8-kernels/full-Q/split-marked-lifts/v5"
GROUPS = ("C8", "C4xC2", "C2^3", "D8", "Q8")
SMALLGROUP_ID = {"C8": 1, "C4xC2": 2, "C2^3": 5, "D8": 3, "Q8": 4}
AUT_EXPECTED = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 8, "Q8": 24}
SPLIT_ACTION_EXPECTED = {"C8": 4, "C4xC2": 8, "C2^3": 568,
                         "D8": 8, "Q8": 64}
TARGET_COUNT = 972
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
Q_ORDER = 8_817_984
PURE_ORDER = 1_469_664
CELL_COUNT = sum(SPLIT_ACTION_EXPECTED[g] * 64 for g in GROUPS)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def load_v4() -> Any:
    path = ROOT / "search" / "check_d972_k8_extension_v4.py"
    spec = importlib.util.spec_from_file_location("d972_k8_v4_for_v5", path)
    require(spec is not None and spec.loader is not None, "v4 classifier missing")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _action_rows() -> dict[str, list[dict[str, Any]]]:
    mod = load_v4()
    result: dict[str, list[dict[str, Any]]] = {}
    for label in GROUPS:
        rows = mod.split_action_pairs(label)
        require(len(rows) == SPLIT_ACTION_EXPECTED[label],
                f"split action count drift for {label}")
        ids = [int(row["aut_pair_index"]) for row in rows]
        require(ids == sorted(ids) and len(set(ids)) == len(ids),
                f"action ordering/uniqueness drift for {label}")
        result[label] = rows
    return result


def group_receipt() -> list[dict[str, Any]]:
    mod = load_v4()
    rows = []
    for h_index, label in enumerate(GROUPS):
        table = mod.group_tables()[label]
        auts = mod.table_auts(table)
        require(len(auts) == AUT_EXPECTED[label], f"Aut({label}) count drift")
        rows.append({
            "h_index": h_index,
            "label": label,
            "smallgroup_id": SMALLGROUP_ID[label],
            "order": 8,
            "table_sha256": digest(table),
            "automorphism_count": len(auts),
            "action_count": SPLIT_ACTION_EXPECTED[label],
            "lift_pair_count": 64,
            "cell_count": SPLIT_ACTION_EXPECTED[label] * 64,
        })
    return rows


def universe() -> list[dict[str, Any]]:
    """Return the exact mixed-radix universe in producer order."""
    actions = _action_rows()
    cells: list[dict[str, Any]] = []
    flat = 0
    for h_index, label in enumerate(GROUPS):
        for action in actions[label]:
            for lift in range(64):
                cells.append({
                    "flat_index": flat,
                    "h_index": h_index,
                    "label": label,
                    "smallgroup_id": SMALLGROUP_ID[label],
                    "aut_pair_index": int(action["aut_pair_index"]),
                    "s1_index": int(action["s1_index"]),
                    "s2_index": int(action["s2_index"]),
                    "lift_pair_index": lift,
                    "h1_index": lift // 8,
                    "h2_index": lift % 8,
                    "action_digest": digest({
                        "g9_x": action["g9_x"], "g9_y": action["g9_y"],
                        "s1_index": action["s1_index"],
                        "s2_index": action["s2_index"],
                    }),
                })
                flat += 1
    require(len(cells) == CELL_COUNT == 41728, "k=8 cell radix drift")
    return cells


def cell_id(cell: dict[str, Any]) -> str:
    return digest({k: cell[k] for k in (
        "h_index", "label", "aut_pair_index", "lift_pair_index")})


def expected_cell(flat_index: int) -> dict[str, Any]:
    require(0 <= flat_index < CELL_COUNT, "cell index outside 41728-cell universe")
    cell = universe()[flat_index]
    cell = dict(cell)
    cell["cell_id"] = cell_id(cell)
    return cell


def interval(total: int, count: int, index: int) -> tuple[int, int]:
    require(count > 0 and 0 <= index < count, "invalid shard coordinate")
    q, r = divmod(total, count)
    start = index * q + min(index, r)
    stop = start + q + (1 if index < r else 0)
    return start, stop


def make_plan(shard_count: int = CELL_COUNT, shard_index: int = 0) -> dict[str, Any]:
    start, stop = interval(CELL_COUNT, shard_count, shard_index)
    cells = universe()[start:stop]
    listed = []
    for raw in cells:
        c = dict(raw)
        c["cell_id"] = cell_id(c)
        listed.append(c)
    plan = {
        "schema": PLAN_SCHEMA,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "status": "GHA_ONLY_NOT_DISPATCHED",
        "universe": {
            "cell_count": CELL_COUNT,
            "group_order": list(GROUPS),
            "action_counts": dict(SPLIT_ACTION_EXPECTED),
            "lift_pair_count": 64,
            "ordering": "h_index,aut_pair_index,lift_pair_index",
            "avoids_k_le_7": True,
            "raw_H_158_removed": True,
        },
        "base": {
            "q_order": Q_ORDER,
            "pure_order": PURE_ORDER,
            "target_count": TARGET_COUNT,
            "target_key_sha256": TARGET_SHA,
            "target_key_source": "D972ScanCalibrationBase explicit BQ receipt",
            "projection": "explicit BQ permutation; PSL(2,8) killed in Aut(H)",
        },
        "shard": {
            "count": shard_count,
            "index": shard_index,
            "flat_start": start,
            "flat_stop": stop,
            "flat_count": stop - start,
        },
        "cells": listed,
        "gates": {
            "projection_equations_3_3_3_4": "required",
            "fine_m_congruence_lifts": "required",
            "all_H_lifts_of_f": 8,
            "derived_membership": "required_exact",
            "source_and_image_generation": "required_via_kernel_H",
            "settlement": "required_bijective_induced_H_map",
            "isolation": "required_all_accepted_shadows_settled",
            "outside_648_zero_fibre": "required_for_terminal_A",
        },
        "terminal_policy": {
            "zero_fibre_only_A": True,
            "finite_allpass_not_B": True,
            "partial_or_missing": "UNKNOWN",
            "terminal_A_requires": [
                "full_Q_projection", "exact_972_fibres", "derived_membership",
                "generation", "settlement", "isolation", "outside_648_lossless",
                "independent_checker_agreement",
            ],
        },
    }
    plan["plan_sha256"] = digest(plan)
    return plan


def _bool(value: Any) -> bool:
    return value is True


def validate_receipt(obj: dict[str, Any], expected: dict[str, Any] | None = None) -> dict[str, Any]:
    require(obj.get("schema") == SCHEMA, "wrong split receipt schema")
    require(obj.get("campaign_id") == CAMPAIGN and obj.get("universe_id") == UNIVERSE,
            "campaign/universe binding drift")
    c = obj.get("cell")
    require(isinstance(c, dict), "missing cell binding")
    if expected is not None:
        for key in ("flat_index", "cell_id", "h_index", "label",
                    "aut_pair_index", "lift_pair_index", "h1_index", "h2_index"):
            require(c.get(key) == expected.get(key), f"cell binding drift: {key}")
    else:
        require(0 <= int(c.get("flat_index", -1)) < CELL_COUNT,
                "cell flat index outside universe")
        require(c.get("cell_id") == cell_id(c), "cell id digest drift")
    require(c.get("label") in GROUPS and c.get("smallgroup_id") == SMALLGROUP_ID[c["label"]],
            "kernel label/SmallGroup ID drift")
    require(obj.get("q_order") == Q_ORDER and obj.get("pure_order") == PURE_ORDER,
            "full-Q order binding drift")
    target = obj.get("target_972", {})
    require(target.get("count") == TARGET_COUNT and target.get("sha256") == TARGET_SHA,
            "972 target binding drift")
    require(target.get("projection") == "explicit_BQ", "projection is not explicit BQ")
    fine = obj.get("fine_scan", {})
    require(fine.get("all_H_lifts") == 8 and fine.get("m_congruence") == "mod_18",
            "fine lift contract drift")
    for key in ("projection_exact", "equations_3_3_exact", "equations_3_4_exact",
                "charming_exact", "onto_exact", "derived_membership_exact",
                "generation_exact", "settlement_exact", "isolation",
                "exact_972_fibers", "all_fine_shadows_settled"):
        require(key in obj and isinstance(obj[key], bool), f"missing boolean gate {key}")
    fibers = obj.get("fiber_counts")
    require(isinstance(fibers, list) and len(fibers) == TARGET_COUNT and
            all(isinstance(x, int) and x >= 0 for x in fibers),
            "fiber vector is not exact length 972")
    require(obj.get("fiber_vector_sha256") == digest(fibers),
            "fiber vector digest drift")
    zero = obj.get("zero_indices")
    require(isinstance(zero, list) and zero == [i for i, x in enumerate(fibers) if x == 0],
            "zero fibre list is not lossless")
    require(obj.get("zero_count") == len(zero), "zero count drift")
    outside = obj.get("outside_648", {})
    require(isinstance(outside, dict), "outside648 receipt missing")
    expected_outside = (len(zero) == 648 and obj.get("image_size") == 324 and
                        outside.get("zero_complement_exact") is True)
    # A producer may only claim the label when it has supplied the full sorted
    # complement, not merely the two integers.
    require(outside.get("status") in {
        "LOSSLESS_ZERO_COMPLEMENT_648", "NOT_648", "UNKNOWN"},
            "outside648 status not quote-safe")
    if outside.get("status") == "LOSSLESS_ZERO_COMPLEMENT_648":
        require(expected_outside and outside.get("zero_indices") == zero,
                "lossless outside648 label does not match fibres")
    terminal = obj.get("terminal_A", {})
    require(isinstance(terminal, dict), "terminal A envelope missing")
    eligible = (_bool(obj.get("projection_exact")) and
                _bool(obj.get("equations_3_3_exact")) and
                _bool(obj.get("equations_3_4_exact")) and
                _bool(obj.get("charming_exact")) and _bool(obj.get("onto_exact")) and
                _bool(obj.get("derived_membership_exact")) and
                _bool(obj.get("generation_exact")) and _bool(obj.get("settlement_exact")) and
                _bool(obj.get("isolation")) and _bool(obj.get("exact_972_fibers")) and
                _bool(obj.get("all_fine_shadows_settled")) and len(zero) == 648 and
                obj.get("image_size") == 324 and
                outside.get("status") == "LOSSLESS_ZERO_COMPLEMENT_648")
    require(terminal.get("eligible") is eligible,
            "terminal eligibility is not the fail-closed conjunction")
    return {"cell_id": c["cell_id"], "flat_index": c["flat_index"],
            "terminal_A": eligible, "zero_count": len(zero),
            "image_size": obj.get("image_size"), "status": obj.get("status")}


def merge_receipts(receipts: list[dict[str, Any]]) -> dict[str, Any]:
    seen: dict[str, dict[str, Any]] = {}
    for receipt in receipts:
        summary = validate_receipt(receipt)
        require(summary["cell_id"] not in seen, "duplicate split cell receipt")
        seen[summary["cell_id"]] = summary
    complete = len(seen) == CELL_COUNT
    missing = [cell_id(c) for c in universe() if cell_id(c) not in seen]
    terminal = [s for s in seen.values() if s["terminal_A"]]
    return {
        "schema": MERGE_SCHEMA,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "expected_cell_count": CELL_COUNT,
        "received_cell_count": len(seen),
        "complete": complete,
        "missing_cell_ids": missing,
        "terminal_A_candidates": terminal,
        "global_B": False,
        "status": ("COMPLETE_WITH_TERMINAL_A_CANDIDATE" if complete and terminal
                    else "COMPLETE_NO_TERMINAL_A" if complete else "UNKNOWN_INCOMPLETE"),
    }


def self_test() -> None:
    require(CELL_COUNT == 41728, "cell constant drift")
    rows = group_receipt()
    require([r["label"] for r in rows] == list(GROUPS), "group order drift")
    require(sum(r["cell_count"] for r in rows) == CELL_COUNT, "group radix drift")
    cells = universe()
    require(cells[0]["label"] == "C8" and cells[-1]["label"] == "Q8",
            "universe endpoint drift")
    require(len({cell_id(c) for c in cells}) == CELL_COUNT, "cell ID collision")
    require(expected_cell(0)["lift_pair_index"] == 0 and
            expected_cell(63)["lift_pair_index"] == 63 and
            expected_cell(64)["aut_pair_index"] == cells[64]["aut_pair_index"],
            "mixed-radix lift ordering drift")
    p1 = make_plan(41728, 7)
    p2 = make_plan(41728, 7)
    require(p1 == p2, "plan is not deterministic")
    require(p1["shard"]["flat_count"] == len(p1["cells"]), "plan interval drift")
    require(p1["terminal_policy"]["finite_allpass_not_B"], "B policy drift")
    print("D972_K8_SPLIT_SHARD_V5_STATIC_SELFTEST_PASS cells=41728 targets=972 groups=5")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--plan", type=Path)
    parser.add_argument("--shard-count", type=int, default=CELL_COUNT)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--cell-index", type=int)
    parser.add_argument("--check", type=Path)
    parser.add_argument("--merge", type=Path, nargs="*")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.cell_index is not None:
        print(json.dumps(expected_cell(args.cell_index), sort_keys=True))
    if args.plan is not None:
        result = make_plan(args.shard_count, args.shard_index)
        args.plan.write_text(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2) + "\n",
                             encoding="utf-8")
    if args.check is not None:
        obj = json.loads(args.check.read_text(encoding="utf-8"))
        expected = expected_cell(int(obj.get("cell", {}).get("flat_index", -1)))
        print(json.dumps(validate_receipt(obj, expected), sort_keys=True))
    if args.merge is not None and len(args.merge) > 0:
        objs = [json.loads(p.read_text(encoding="utf-8")) for p in args.merge]
        print(json.dumps(merge_receipts(objs), ensure_ascii=True, sort_keys=True))
    if not any((args.self_test, args.plan is not None, args.cell_index is not None,
                args.check is not None, args.merge is not None)):
        self_test()


if __name__ == "__main__":
    main()
