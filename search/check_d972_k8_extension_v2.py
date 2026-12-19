#!/usr/bin/env python3
"""Independent static checker for the compressed D972 k=8 route.

This file does not run GAP.  It checks the byte binding of the frozen 158
relators/972 targets, reconstructs the five order-eight multiplication
tables, and validates the fail-closed preflight/fibre contracts emitted by
``d972_k8_extension_v2.g``.  The extension classifier is intentionally
separate: a finite outer-action census is not silently promoted to a full
non-abelian extension classification.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
SCHEMA = "d972-k8-extension/v2"
PRE_SCHEMA = "d972-k8-extension-preflight/v2"
PLAN_SCHEMA = "d972-k8-extension-plan/v2"
FIBRE_SCHEMA = "d972-k8-extension-fibre/v2"
GROUPS = ("C8", "C4xC2", "C2^3", "D8", "Q8")
SMALLGROUP_ID = {"C8": 1, "C4xC2": 2, "C2^3": 5, "D8": 3, "Q8": 4}
AUT = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 8, "Q8": 24}
OUT = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 2, "Q8": 6}
TABLE_SHA = {
    "C8": "004b96203a652f6f1c232af0a48e43cdcb63f8f1e3333bdbda5b3feeb86635f1",
    "C4xC2": "2a8646b71db7184e8d7fd51f253b575d1f3277e2ff71906f7ae65b3fbf9230e2",
    "C2^3": "5f06920a637e6ce9d2724848f499b72dc80d4b862d0dcd03841382aa487e8031",
    "D8": "1f105821c2196f71db6a6a5061d21f0569e9fd3eac4613ea57833efb90e97b95",
    "Q8": "6d99ad3b47ef7c2198fa93496c5243f5d3f9ae32a7c3556c161041eb7bb0cbc1",
}
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"


def require(ok: bool, msg: str) -> None:
    if not ok:
        raise ValueError(msg)


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def table_from(elements: list[Any], multiply: Callable[[Any, Any], Any]) -> list[list[int]]:
    pos = {x: i for i, x in enumerate(elements)}
    return [[pos[multiply(a, b)] for b in elements] for a in elements]


def group_tables() -> dict[str, list[list[int]]]:
    c8 = list(range(8))
    c42 = [(a, b) for a in range(4) for b in range(2)]
    d8 = [(a, b) for a in range(4) for b in range(2)]
    q8 = [(s, u) for s in (1, -1) for u in range(4)]

    def dmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return ((a[0] + (-1 if a[1] else 1) * b[0]) % 4, a[1] ^ b[1])

    def qmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        s, u = a
        t, v = b
        if u == 0:
            return (s * t, v)
        if v == 0:
            return (s * t, u)
        if u == v:
            return (-s * t, 0)
        cyclic = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
                  (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
        sign, w = cyclic[(u, v)]
        return (s * t * sign, w)

    return {
        "C8": table_from(c8, lambda a, b: (a + b) % 8),
        "C4xC2": table_from(c42, lambda a, b: ((a[0] + b[0]) % 4, a[1] ^ b[1])),
        "C2^3": table_from(c8, lambda a, b: a ^ b),
        "D8": table_from(d8, dmul),
        "Q8": table_from(q8, qmul),
    }


def table_automorphisms(table: list[list[int]]) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = []
    for tail in itertools.permutations(range(1, len(table))):
        p = (0,) + tail
        if all(p[table[a][b]] == table[p[a]][p[b]]
               for a in range(len(table)) for b in range(len(table))):
            out.append(p)
    return out


def source_binding(path: Path = INPUT) -> dict[str, Any]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    rels = obj.get("all_relators")
    targets = obj.get("target_keys")
    require(obj.get("schema") == "d972-b4-p2-magnus-input/v2", "source schema drift")
    require(isinstance(rels, list) and len(rels) == 158, "158-relator count drift")
    require(isinstance(targets, list) and len(targets) == 972 and
            len(set(targets)) == 972, "972-target count drift")
    require(obj.get("all_relators_sha256") == digest(rels), "relator digest drift")
    target_material = "\n".join(sorted(targets)) + "\n"
    require(obj.get("target_key_digest") == hashlib.sha256(
        target_material.encode("utf-8")).hexdigest(), "target digest drift")
    return {
        "path": path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "relators_sha256": obj["all_relators_sha256"],
        "targets_sha256": obj["target_key_digest"],
        "relator_count": len(rels), "target_count": len(targets),
    }


def universe() -> list[dict[str, Any]]:
    tables = group_tables()
    rows = []
    for index, label in enumerate(GROUPS):
        aut = table_automorphisms(tables[label])
        require(len(aut) == AUT[label], f"Aut({label}) drift")
        rows.append({
            "h_index": index, "label": label, "smallgroup_id": SMALLGROUP_ID[label], "order": 8,
            "table_sha256": digest(tables[label]),
            "automorphism_count": len(aut), "outer_order_expected": OUT[label],
        })
    return rows


def reduction_table() -> list[dict[str, Any]]:
    # These are characteristic/invariant subgroup contracts, not GAP guesses.
    # C2^3 uses a G9-invariant line; the preflight must prove that every
    # enumerated G9 action has one.  The other four J's are characteristic.
    return [
        {"label": "C8", "J": "C4", "J_order": 4, "quotient": "C2",
         "J_status": "characteristic"},
        {"label": "C4xC2", "J": "2H", "J_order": 2, "quotient": "C2^2",
         "J_status": "characteristic"},
        {"label": "C2^3", "J": "invariant_line", "J_order": 2, "quotient": "C2^2",
         "J_status": "G9_invariant_to_be_checked"},
        {"label": "D8", "J": "Z(H)", "J_order": 2, "quotient": "C2^2",
         "J_status": "characteristic"},
        {"label": "Q8", "J": "Z(H)", "J_order": 2, "quotient": "C2^2",
         "J_status": "characteristic"},
    ]


def check_preflight(obj: dict[str, Any]) -> None:
    require(obj.get("schema") == PRE_SCHEMA, "preflight schema drift")
    require(obj.get("k") == 8 and obj.get("avoids_k_le_7") is True,
            "k=8-only gate missing")
    require(obj.get("p_order") == 504 and obj.get("p_simple") is True and
            obj.get("p_perfect") is True, "PSL(2,8) gate missing")
    require(obj.get("p_multiplier") == [] and obj.get("p_2_primary_multiplier") == [],
            "P multiplier gate is not trivial")
    require(obj.get("p_schur_cover_order") == 504 and
            obj.get("p_schur_cover_kernel_order") == 1,
            "Schur-cover receipt is not the split cover")
    require(obj.get("p_outer_hom_count") == 1,
            "P -> Out(H) direct smoke found a nontrivial map")
    rows = obj.get("groups")
    require(isinstance(rows, list) and len(rows) == 5, "five H rows required")
    by_label = {r.get("label"): r for r in rows}
    require(set(by_label) == set(GROUPS), "H universe is incomplete")
    for row in universe():
        got = by_label[row["label"]]
        require(got.get("table_sha256") == row["table_sha256"],
                f"table binding drift for {row['label']}")
        require(got.get("smallgroup_id") == SMALLGROUP_ID[row["label"]],
                f"SmallGroup id drift for {row['label']}")
        require(got.get("automorphism_count") == AUT[row["label"]],
                f"Aut count drift for {row['label']}")
        require(got.get("outer_order") == OUT[row["label"]],
                f"Out order drift for {row['label']}")
        require(isinstance(got.get("hom_count"), int) and got["hom_count"] >= 1,
                f"Hom census missing for {row['label']}")
        require(isinstance(got.get("hom_pairs"), list) and
                len(got["hom_pairs"]) == got["hom_count"],
                f"raw Hom pairs missing for {row['label']}")
        require(isinstance(got.get("orbit_representatives"), list) and
                len(got["orbit_representatives"]) >= 1,
                f"Hom orbit census missing for {row['label']}")
    c23 = by_label["C2^3"]
    require(c23.get("all_hom_actions_have_invariant_line") is True,
            "C2^3 invariant-line reduction was not proved")
    require(obj.get("reduction_table") == reduction_table(), "reduction table drift")
    h2 = obj.get("h2_c2", {})
    if h2.get("status") == "ENUMERATED":
        dim = h2.get("dimension")
        classes = h2.get("classes")
        require(isinstance(dim, int) and dim >= 0, "H2 dimension malformed")
        require(isinstance(classes, list) and len(classes) == 2 ** dim,
                "H2 class list is not complete")
        allowed = [list(v) for v in itertools.product((0, 1), repeat=dim)]
        vectors = []
        for c in classes:
            require(isinstance(c, dict) and c.get("vector") in allowed,
                    "H2 vector is outside its basis")
            vectors.append(c["vector"])
        require(sorted(vectors) == sorted(allowed),
                "H2 class vectors are duplicated or incomplete")
    else:
        require(h2.get("status") == "UNAVAILABLE", "H2 status must fail closed")


def check_fibre(obj: dict[str, Any]) -> str:
    require(obj.get("schema") == FIBRE_SCHEMA, "fibre schema drift")
    require(obj.get("target_count") == 972 and obj.get("target_key_count") == 972,
            "fibre is not exact 972")
    require(obj.get("target_key_order_sha256") == TARGET_SHA, "target binding drift")
    require(obj.get("exact_972_fibers") is True and obj.get("isolated") is True and
            obj.get("all_shadows_settled") is True, "settlement/isolation gate missing")
    outside = obj.get("outside_binding")
    require(isinstance(outside, dict) and isinstance(outside.get("outside_label"), str) and
            outside.get("non_arithmetic") is True and outside.get("source") == "external-ledger",
            "outside label is not independently bound")
    if "worker_artifact" in obj:
        require(isinstance(obj["worker_artifact"], str) and
                obj["worker_artifact"].startswith("ci/out/"),
                "worker artifact is not a bounded output path")
    if obj.get("zero_count", 0) > 0:
        require(obj.get("producer_checker_agree") is True and
                obj.get("final_postcheck_sealed") is True,
                "zero fibre lacks independent seal")
        return "A_TERMINAL_ELIGIBLE"
    return "UNKNOWN_NO_ZERO_FIBRE"


def make_plan(preflight: dict[str, Any], shard_count: int, shard_index: int) -> dict[str, Any]:
    check_preflight(preflight)
    require(shard_count > 0 and 0 <= shard_index < shard_count, "invalid shard")
    cells = []
    for row in preflight["groups"]:
        for oi, rep in enumerate(row["orbit_representatives"]):
            cells.append({"h_index": row["h_index"], "label": row["label"],
                          "outer_orbit_index": oi, "outer_representative": rep})
    q, r = divmod(len(cells), shard_count)
    start = shard_index * q + min(shard_index, r)
    stop = start + q + (1 if shard_index < r else 0)
    shard = cells[start:stop]
    plan = {
        "schema": PLAN_SCHEMA, "status": "GHA_ONLY_NOT_DISPATCHED",
        "k": 8, "avoids_k_le_7": True, "source": preflight.get("source"),
        "preflight_sha256": digest(preflight),
        "shard": {"count": shard_count, "index": shard_index,
                  "start": start, "stop": stop, "cell_count": len(shard)},
        "cells": shard,
        "worker_contract": {
            "compressed_cursor": "one concrete extension class, not raw H^158",
            "bridge_input": "K8E_CELL_G containing D972_TASK raw coordinates",
            "target_count": 972, "isolation": True, "settlement": True,
            "outside_binding": True,
        },
        "terminal_policy": {"zero_fibre_only_A": True,
                             "partial_or_timeout": "UNKNOWN",
                             "all_pass_not_B": True},
    }
    plan["plan_sha256"] = digest(plan)
    return plan


def self_test() -> None:
    source = source_binding()
    rows = universe()
    require([r["label"] for r in rows] == list(GROUPS), "universe order drift")
    require([r["table_sha256"] for r in rows] == [TABLE_SHA[g] for g in GROUPS],
            "table digest drift")
    require(source["relator_count"] == 158 and source["target_count"] == 972,
            "source cardinality drift")
    require([r["J_order"] for r in reduction_table()] == [4, 2, 2, 2, 2],
            "reduction table drift")
    synthetic = {
        "schema": PRE_SCHEMA, "k": 8, "avoids_k_le_7": True,
        "p_order": 504, "p_simple": True, "p_perfect": True,
        "p_multiplier": [], "p_2_primary_multiplier": [],
        "p_schur_cover_order": 504, "p_schur_cover_kernel_order": 1,
        "p_outer_hom_count": 1,
        "source": source, "reduction_table": reduction_table(),
        "groups": [{"label": g, "h_index": i, "smallgroup_id": SMALLGROUP_ID[g], "table_sha256": TABLE_SHA[g],
                     "automorphism_count": AUT[g], "outer_order": OUT[g],
                     "hom_count": 1, "hom_pairs": [[1, 1]],
                     "orbit_representatives": [[1, 1]],
                     "all_hom_actions_have_invariant_line": g == "C2^3"}
                    for i, g in enumerate(GROUPS)],
        "h2_c2": {"status": "ENUMERATED", "dimension": 0,
                   "classes": [{"vector": [], "extension_order": 5832}]},
    }
    check_preflight(synthetic)
    plan = make_plan(synthetic, 1, 0)
    require(plan["shard"]["cell_count"] == 5, "plan cell count drift")
    fibre = {"schema": FIBRE_SCHEMA, "target_count": 972,
             "target_key_count": 972, "target_key_order_sha256": TARGET_SHA,
             "exact_972_fibers": True, "isolated": True,
             "all_shadows_settled": True, "zero_count": 0,
             "outside_binding": {"outside_label": "fixture",
                                 "non_arithmetic": True, "source": "external-ledger"}}
    require(check_fibre(fibre) == "UNKNOWN_NO_ZERO_FIBRE", "fibre fail-closed drift")
    print("K8_EXTENSION_V2_STATIC_SELFTEST_PASS groups=5 k=8 relators=158 targets=972")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--plan-from", type=Path)
    parser.add_argument("--shard-count", type=int, default=1)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--check-fibre", type=Path)
    args = parser.parse_args()
    if args.self_test:
        self_test()
    elif args.plan_from:
        obj = json.loads(args.plan_from.read_text(encoding="utf-8"))
        print(json.dumps(make_plan(obj, args.shard_count, args.shard_index),
                         ensure_ascii=True, sort_keys=True, indent=2))
    elif args.check_fibre:
        obj = json.loads(args.check_fibre.read_text(encoding="utf-8"))
        print(check_fibre(obj))
    else:
        parser.error("choose --self-test, --plan-from, or --check-fibre")


if __name__ == "__main__":
    main()
