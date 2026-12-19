#!/usr/bin/env python3
"""Fail-closed planner/checker for the *full* D972 k=8 universe.

The v3 classifier is deliberately a G9-side pre-classifier.  It is not a
full B3/M classifier: the two marked braid generators still have to act on
the kernel and satisfy the 158 relators of the frozen, two-generator
presentation.  This file is the v4 boundary between that pre-classifier and
the GHA GAP worker.

The important design choice is that a six-generator Magnus relation list is
never silently accepted as ``q_relators``.  The split action lane does not
need that list: its factorization through the explicit G9 factor follows from
the square/braid test and the PSL simplicity argument.  A fresh GHA receipt
from ``d972_k8_extension_v4.g`` is still needed only for the frozen worker's
two-generator presentation bridge.  Until it exists, this module emits
explicit-BQ-ready split cells, but no worker task text.

No GAP is called here.  The optional full-Q census is a finite permutation
calculation over the five order-eight tables and the worker's signed words.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
GHA_RECEIPT = ROOT / "ci" / "out" / "d972_k8_full_q_relators_v4.json"
SCHEMA = "d972-k8-full-q-planner/v4"
UNIVERSE = "B3-stable-marked-extensions-over-full-Q-k8/v4"
CAMPAIGN = "d972-roof-A-semidecision-k8-v4"
INPUT_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RELATOR_SHA = "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
RELATOR_COUNT = 158
TARGET_COUNT = 972
Q_ORDER = 8_817_984
PURE_ORDER = 1_469_664
GROUPS = ("C8", "C4xC2", "C2^3", "D8", "Q8")
SMALLGROUP_ID = {"C8": 1, "C4xC2": 2, "C2^3": 5, "D8": 3, "Q8": 4}
AUT_EXPECTED = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 8, "Q8": 24}
OUT_EXPECTED = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 2, "Q8": 6}


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("ascii")


def sha(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def load_v3() -> Any:
    path = ROOT / "search" / "check_d972_k8_extension_v3.py"
    spec = importlib.util.spec_from_file_location("d972_k8_v3_for_v4", path)
    require(spec is not None and spec.loader is not None, "v3 classifier missing")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def frozen_input() -> dict[str, Any]:
    raw = INPUT.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == INPUT_SHA,
            "frozen input byte digest drift")
    obj = json.loads(raw.decode("utf-8"))
    rels = obj.get("all_relators")
    targets = obj.get("target_keys")
    require(isinstance(rels, list) and len(rels) == RELATOR_COUNT,
            "frozen Magnus relator count drift")
    require(isinstance(targets, list) and len(targets) == TARGET_COUNT and
            len(set(targets)) == TARGET_COUNT, "frozen target set drift")
    require(obj.get("all_relators_sha256") == RELATOR_SHA,
            "frozen relator digest field drift")
    require(obj.get("target_key_digest") == TARGET_SHA,
            "frozen target digest field drift")
    alphabet = sorted({abs(int(x)) for word in rels for x in word})
    require(alphabet == [1, 2, 3, 4, 5, 6],
            "the frozen six-generator alphabet unexpectedly changed")
    return {"object": obj, "alphabet": alphabet,
            "source_sha256": INPUT_SHA, "relator_sha256": RELATOR_SHA,
            "target_sha256": TARGET_SHA}


def strict_q_relators(value: Any) -> list[list[int]]:
    require(isinstance(value, list) and len(value) == RELATOR_COUNT,
            "worker q_relators must contain exactly 158 words")
    out: list[list[int]] = []
    for i, word in enumerate(value):
        require(isinstance(word, list) and word,
                f"worker q_relators[{i}] is empty/malformed")
        for letter in word:
            require(isinstance(letter, int) and
                    (-2 <= letter <= -1 or 1 <= letter <= 2),
                    f"worker q_relators[{i}] is not a signed 2-generator word")
        out.append(list(word))
    return out


def load_worker_receipt(path: Path = GHA_RECEIPT) -> dict[str, Any] | None:
    if not path.exists():
        return None
    raw = path.read_bytes()
    obj = json.loads(raw.decode("utf-8"))
    require(obj.get("schema") == "d972-k8-full-q-relators/v4",
            "wrong full-Q relator receipt schema")
    require(obj.get("input_digest") == INPUT_SHA and
            obj.get("q_order") == Q_ORDER and
            obj.get("q_relator_count") == RELATOR_COUNT,
            "full-Q receipt base binding drift")
    rels = strict_q_relators(obj.get("q_relators"))
    require(obj.get("q_relators_sha256") == sha(rels),
            "full-Q receipt q_relators digest drift")
    require(obj.get("fp_relators") == rels,
            "full-Q receipt fp/q relator mismatch")
    require(obj.get("marked_generators") == [1, 2],
            "full-Q receipt marked-generator binding drift")
    return obj


def perm_compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    # GAP's right action convention, matching v3's table/action model.
    return tuple(q[p[i]] for i in range(len(p)))


def perm_inv(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def eval_word(word: list[int], a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    out = tuple(range(len(a)))
    for letter in word:
        p = a if abs(letter) == 1 else b
        if letter < 0:
            p = perm_inv(p)
        out = perm_compose(out, p)
    return out


def pair_satisfies(relators: list[list[int]], a: tuple[int, ...],
                   b: tuple[int, ...]) -> bool:
    ident = tuple(range(len(a)))
    return all(eval_word(word, a, b) == ident for word in relators)


def regular_pair_satisfies(relators: list[list[int]],
                           mul: list[list[int]], inv: list[int],
                           a: int, b: int) -> bool:
    """Evaluate a pair in a finite group by indices, not 168-point perms."""
    one = 0
    for word in relators:
        value = one
        for letter in word:
            gen = a if abs(letter) == 1 else b
            if letter < 0:
                gen = inv[gen]
            value = mul[value][gen]
        if value != one:
            return False
    return True


def quotient_action_key(mod: Any, auts: list[tuple[int, ...]],
                        inn: list[tuple[int, ...]], p: tuple[int, ...]) -> tuple[int, ...]:
    return min(mod.perm_compose(p, i) for i in inn)


def action_census(label: str, relators: list[list[int]]) -> dict[str, Any]:
    """Enumerate full-Q outer pairs and actual marked Aut lifts.

    This closes the S3/ braid relation at the pair level.  It intentionally
    does not claim the non-split H^2 cells: those require a cocycle-to-158
    defect construction and are marked pending in the returned row.
    """
    mod = load_v3()
    table = mod.group_tables()[label]
    auts = mod.table_auts(table)
    inn = mod.inner_auts(table)
    require(len(auts) == AUT_EXPECTED[label], f"Aut({label}) drift")
    require(len(auts) // len(inn) == OUT_EXPECTED[label], f"Out({label}) drift")
    actual = [(a, b) for a in auts for b in auts if pair_satisfies(relators, a, b)]
    out_group, qmap = mod.quotient_group(auts, inn)
    out_index = {p: i for i, p in enumerate(out_group.elements)}
    out_mul = [[out_index[perm_compose(a, b)] for b in out_group.elements]
               for a in out_group.elements]
    out_inv = [next(j for j in range(len(out_group.elements))
                    if out_mul[i][j] == 0 and out_mul[j][i] == 0)
               for i in range(len(out_group.elements))]
    outer_pairs = [(a, b) for a in range(len(out_group.elements))
                   for b in range(len(out_group.elements))
                   if regular_pair_satisfies(relators, out_mul, out_inv, a, b)]
    actual_outer = {(out_group.elements[qmap[a]], out_group.elements[qmap[b]])
                    for a, b in actual}
    obstruction = [
        {"outer_pair_indices": [a, b],
         "abstract_kernel_obstruction": True}
        for a, b in outer_pairs
        if (out_group.elements[a], out_group.elements[b]) not in actual_outer
    ]
    actual.sort(key=lambda pair: (pair[0], pair[1]))
    return {
        "label": label, "smallgroup_id": SMALLGROUP_ID[label],
        "automorphism_count": len(auts), "inner_count": len(inn),
        "outer_count": len(out_group.elements),
        "full_q_outer_pair_count": len(outer_pairs),
        "full_q_aut_lift_pair_count": len(actual),
        "abstract_kernel_obstruction_count": len(obstruction),
        "outer_obstructions": obstruction,
        "split_zero_defect_cells": len(actual),
        "nonzero_h2_status": "PENDING_S4_COCYCLE_TO_158_DEFECT",
        "task_ready": False,
    }


def split_action_pairs(label: str) -> list[dict[str, Any]]:
    """Pre-enumerate the split lane using the G9 squares plus braid gate.

    This is a useful cheap filter, not a substitute for the worker's exact
    full-Q presentation gate.  ``x=s1^2`` and ``y=s2^2`` are matched against
    every already-enumerated G9 action pair; the braid equation is then tested
    in Aut(H).  The later GHA receipt still checks all 158 full-Q relators.
    """
    mod = load_v3()
    table = mod.group_tables()[label]
    auts = mod.table_auts(table)
    aut_index = {a: i for i, a in enumerate(auts)}
    actual = mod.hom_tuples(mod.FiniteGroup(tuple(auts), tuple(range(8))))
    rows = []
    for rec in actual:
        ax, ay = rec["ax"], rec["ay"]
        for i, s1 in enumerate(auts):
            if mod.compose(s1, s1) != ax:
                continue
            for j, s2 in enumerate(auts):
                if mod.compose(s2, s2) != ay:
                    continue
                if mod.compose(mod.compose(s1, s2), s1) != \
                        mod.compose(mod.compose(s2, s1), s2):
                    continue
                rows.append({"aut_pair_index": i * len(auts) + j,
                             "s1_index": i, "s2_index": j,
                             "g9_x": list(ax), "g9_y": list(ay)})
    rows.sort(key=lambda r: (r["aut_pair_index"], r["g9_x"], r["g9_y"]))
    require(len({r["aut_pair_index"] for r in rows}) == len(rows),
            f"split lane duplicate Aut pair {label}")
    return rows


def split_lane_receipt() -> dict[str, Any]:
    rows = []
    expected = {"C8": 4, "C4xC2": 8, "C2^3": 568, "D8": 8, "Q8": 64}
    for h_index, label in enumerate(GROUPS):
        actions = split_action_pairs(label)
        require(len(actions) == expected[label], f"split lane count {label}")
        rows.append({"label": label, "h_index": h_index,
                     "action_count": len(actions), "actions": actions,
                     "lift_pair_count": 64,
                     "candidate_count": len(actions) * 64,
                     "precheck": "G9-square-match-and-Aut-braid",
                     "full_q_158_relator_gate": "PENDING"})
    total = sum(row["candidate_count"] for row in rows)
    shard_count = 8
    spans = []
    for index in range(shard_count):
        spans.append({"index": index, "start": (index * total) // shard_count,
                      "stop": ((index + 1) * total) // shard_count})
    return {"schema": "d972-k8-split-lane/v4", "rows": rows,
            "ordering": "h_index,aut_pair_index,lift_pair_index",
            "zero_defect_first": True, "candidate_count": total,
            "shard_count": shard_count, "shards": spans}


def split_candidate_cells(relators: list[list[int]], worker_sha: str) -> dict[str, Any]:
    """Build the split/zero-defect task suffix after the GHA q receipt."""
    mod = load_v3()
    rows = []
    rejected = []
    for h_index, label in enumerate(GROUPS):
        table = mod.group_tables()[label]
        auts = mod.table_auts(table)
        actions = split_action_pairs(label)
        for action in actions:
            s1, s2 = auts[action["s1_index"]], auts[action["s2_index"]]
            if not pair_satisfies(relators, s1, s2):
                rejected.append({"label": label,
                                 "aut_pair_index": action["aut_pair_index"],
                                 "reason": "full-Q-158-relator-failure"})
                continue
            for lift in range(64):
                rows.append({"label": label, "h_index": h_index,
                             "aut_pair_index": action["aut_pair_index"],
                             "defect_index": 0, "lift_pair_index": lift,
                             "defect_vector": "all-zero",
                             "kernel_table": table,
                             "q_relators_sha256": sha(relators),
                             "q_relator_count": len(relators),
                             "target_count": TARGET_COUNT,
                             "target_sha256": TARGET_SHA,
                             "semantic_M": "MISSING",
                             "outside_648_lossless_label": "MISSING",
                             "worker_sha256": worker_sha})
    rows.sort(key=lambda r: (r["h_index"], r["aut_pair_index"],
                             r["lift_pair_index"]))
    refs = [{key: row[key] for key in
             ("label", "h_index", "aut_pair_index", "defect_index",
              "lift_pair_index")} for row in rows]
    return {"cells": rows, "rejected_actions": rejected,
            "cell_count": len(rows), "zero_defect": True,
            "deterministic_plan": deterministic_plan(refs, 8),
            "terminal_A_eligible": False,
            "terminal_A_blockers": ["semantic_M", "outside_648_lossless_label",
                                     "exact_972_isolation_settlement_checker"]}


def table_receipt() -> dict[str, Any]:
    mod = load_v3()
    rows = []
    for label in GROUPS:
        table = mod.group_tables()[label]
        auts = mod.table_auts(table)
        inn = mod.inner_auts(table)
        rows.append({"label": label, "smallgroup_id": SMALLGROUP_ID[label],
                     "kernel_table": table, "table_sha256": sha(table),
                     "aut_count": len(auts),
                     "inner_count": len(inn), "out_count": len(auts) // len(inn),
                     "expected_aut": AUT_EXPECTED[label],
                     "expected_out": OUT_EXPECTED[label]})
    return {"groups": rows, "table_contract": "v3-independent-python-model"}


def deterministic_plan(cells: list[dict[str, Any]], shard_count: int = 1) -> dict[str, Any]:
    require(shard_count > 0, "shard_count must be positive")
    keyed = []
    for cell in cells:
        key = canonical(cell)
        keyed.append((key.hex(), sha(cell), cell))
    keyed.sort(key=lambda row: (row[0], row[1]))
    n = len(keyed)
    shards = []
    for index in range(shard_count):
        start = (index * n) // shard_count
        stop = ((index + 1) * n) // shard_count
        shards.append({"index": index, "start": start, "stop": stop,
                       "cell_ids": [x[1] for x in keyed[start:stop]]})
    return {"ordering": "canonical-cell-json-then-sha256", "cell_count": n,
            "shard_count": shard_count, "zero_fibre_first": True,
            "cells": [{"cell_id": x[1], "cell": x[2]} for x in keyed],
            "shards": shards}


def build_receipt() -> dict[str, Any]:
    frozen = frozen_input()
    worker = load_worker_receipt()
    receipt: dict[str, Any] = {
        "schema": SCHEMA, "campaign_id": CAMPAIGN, "universe_id": UNIVERSE,
        "k": 8, "q_order": Q_ORDER, "pure_kernel_order": PURE_ORDER,
        "smallgroups": table_receipt(),
        "972_key": {"target_count": TARGET_COUNT, "target_sha256": TARGET_SHA,
                     "source_input_sha256": INPUT_SHA,
                     "frozen_magnus_relator_sha256": RELATOR_SHA},
        "outside_648_lossless_label": {"status": "MISSING", "value": None},
        "semantic_M": {"status": "MISSING", "kernel_equality_digest": None,
                        "named_source": None},
        "frozen_input_diagnosis": {
            "all_relator_count": RELATOR_COUNT,
            "all_relator_alphabet": frozen["alphabet"],
            "is_worker_q_relator_receipt": False,
            "reason": "six-generator Magnus input is not the worker two-generator presentation",
        },
        "full_q_split_factorization": {
            "status": "CLOSED_FOR_SPLIT_ACTION_LANE",
            "psl_factor": "trivial: PSL(2,8) is simple perfect of order 504 and |Aut(H)|<=168",
            "pure_factor": "G9 action pair is an exact homomorphism from the enumerated G9 model",
            "marked_factor": "s1^2=x, s2^2=y and braid imply the B3 map; K9 is normal, hence killed",
            "direct_BQ_validation": "REQUIRED_BEFORE_TERMINAL_A",
        },
        "terminal_policy": {
            "zero_fibre_only_A": True, "finite_allpass_not_B": True,
            "terminal_A_requires": ["exact_972", "isolation", "settlement",
                                    "semantic_M", "outside_648_lossless_label",
                                    "producer_checker_agreement"]},
        "split_lane": split_lane_receipt(),
    }
    if worker is None:
        receipt["status"] = "SPLIT_LANE_READY_EXPLICIT_BQ_WORKER_BRIDGE_PENDING"
        receipt["first_unclosed_radix"] = "R0_WORKER_TWO_GENERATOR_RELATOR_BRIDGE"
        receipt["worker_q_relators"] = None
        receipt["cells"] = []
        receipt["explicit_split_lane_ready"] = True
        receipt["worker_task_ready"] = False
        return receipt
    relators = strict_q_relators(worker["q_relators"])
    receipt["worker_q_relators"] = {"count": len(relators),
                                     "sha256": sha(relators),
                                     "marked_generators": [1, 2]}
    split = split_candidate_cells(relators, worker.get("worker_sha256", ""))
    receipt["split_candidate_plan"] = split
    receipt["groups"] = [action_census(label, relators) for label in GROUPS]
    receipt["worker_task_ready"] = split["cell_count"] > 0 and not split["rejected_actions"]
    receipt["status"] = "BLOCKED_FULL_Q_H2_AND_SEMANTIC_GATES"
    receipt["first_unclosed_radix"] = "R1_S4_H2_COBOUNDARY_TO_158_DEFECT"
    receipt["unclosed_radices"] = [
        "R1_S4_H2_COBOUNDARY_TO_158_DEFECT",
        "R2_MARKED_INNER_GAUGE_ORBIT_QUOTIENT_D8_Q8",
        "R3_SEMANTIC_M_NAMED_KERNEL_EQUALITY",
        "R4_OUTSIDE_648_LOSSLESS_LABEL",
    ]
    receipt["task_ready"] = False
    return receipt


def self_test() -> None:
    frozen = frozen_input()
    require(frozen["alphabet"] == [1, 2, 3, 4, 5, 6], "input diagnostic drift")
    mod = load_v3()
    tables = mod.group_tables()
    tr = table_receipt()
    for row in tr["groups"]:
        label = row["label"]
        require(row["table_sha256"] == sha(tables[label]), f"table receipt {label}")
        require(row["aut_count"] == AUT_EXPECTED[label], f"Aut receipt {label}")
        require(row["out_count"] == OUT_EXPECTED[label], f"Out receipt {label}")
    synthetic = [[1, -1], [2, -2]]
    ident = tuple(range(8))
    require(pair_satisfies(synthetic, ident, ident), "synthetic word evaluator")
    cells = [{"h": 0, "outer": [0, 0], "lift": [0, 0], "cocycle": [0]},
             {"h": 1, "outer": [0, 0], "lift": [0, 0], "cocycle": [1]}]
    p1 = deterministic_plan(cells, 2)
    p2 = deterministic_plan(list(reversed(cells)), 2)
    require(p1 == p2, "deterministic planner depends on input order")
    r = build_receipt()
    require(r["worker_task_ready"] is False, "preflight must not emit worker tasks")
    require(r["status"] == "SPLIT_LANE_READY_EXPLICIT_BQ_WORKER_BRIDGE_PENDING",
            "split lane did not remain available without worker receipt")
    require(r["explicit_split_lane_ready"], "split lane readiness drift")
    require(r["terminal_policy"]["finite_allpass_not_B"], "B terminal policy drift")
    print("D972_K8_EXTENSION_V4_STATIC_SELFTEST_PASS full_q=split_lane_ready tables=5 input_alphabet=6")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    if args.self_test or args.receipt is None:
        self_test()
    if args.receipt is not None:
        result = build_receipt()
        args.receipt.write_text(json.dumps(result, ensure_ascii=True,
                                           sort_keys=True, indent=2) + "\n",
                                encoding="utf-8")


if __name__ == "__main__":
    main()
