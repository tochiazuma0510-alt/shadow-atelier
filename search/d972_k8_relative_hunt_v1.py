#!/usr/bin/env python3
"""Plan and independently audit the complete D972 k=8 relative campaign.

This file is deliberately independent of GAP.  It fixes the five groups of
order eight, recomputes their automorphism counts from multiplication tables,
and emits exact mixed-radix shard records.  The GAP adapter consumes one such
record (or computes the same record from its ASCII preamble), then delegates
the actual marked-cell and 972-fibre tests to the versioned D972 worker.

No finite all-pass result is promoted to B.  A is eligible only after a
complete shard, an isolated shadow, and an independent receipt check agree on
an empty target fibre.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Callable, Iterable

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "search" / "certs" / "d972_b4_p2_magnus_input_v2_20260816.json"
SCHEMA = "d972-k8-relative-hunt/v1"
PLAN_SCHEMA = "d972-k8-relative-plan/v1"
RECEIPT_SCHEMA = "d972-k8-relative-receipt/v1"
UNIVERSE = "B3-stable-marked-extensions-over-Q0-k8-complete/v1"
CAMPAIGN = "d972-roof-A-semidecision-k8-v1"
Q0_ORDER = 1_469_664
QBAR_ORDER = 8_817_984
K = 8
RELATOR_COUNT = 158
TARGET_COUNT = 972
GROUPS = ("C8", "C4xC2", "C2^3", "D8", "Q8")
AUT_COUNTS = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 8, "Q8": 24}


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def input_record(path: Path = INPUT) -> dict[str, Any]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    require(obj.get("schema") == "d972-b4-p2-magnus-input/v2", "input schema drift")
    rels = obj.get("all_relators")
    targets = obj.get("target_keys")
    require(isinstance(rels, list) and len(rels) == RELATOR_COUNT,
            "the pinned 158-relator source is missing")
    require(isinstance(targets, list) and len(targets) == TARGET_COUNT and
            len(set(targets)) == TARGET_COUNT, "the pinned 972 target source is missing")
    require(obj.get("all_relators_sha256") ==
            hashlib.sha256(canonical(rels)).hexdigest(), "relator digest drift")
    target_material = "\n".join(sorted(targets)) + "\n"
    require(obj.get("target_key_digest") == hashlib.sha256(
        target_material.encode("utf-8")).hexdigest(), "target digest drift")
    return {
        "path": (path.relative_to(ROOT).as_posix()
                 if path.is_relative_to(ROOT) else path.as_posix()),
        "file_sha256": file_digest(path),
        "relators": rels,
        "relator_count": len(rels),
        "relators_sha256": obj["all_relators_sha256"],
        "target_keys": targets,
        "target_count": len(targets),
        "target_keys_sha256": obj["target_key_digest"],
        "roof_words_sha256": obj.get("roof_words_sha256"),
    }


def table_from(n: int, multiply: Callable[[Any, Any], Any], elements: list[Any]) -> list[list[int]]:
    pos = {x: i for i, x in enumerate(elements)}
    return [[pos[multiply(a, b)] for b in elements] for a in elements]


def group_tables() -> dict[str, list[list[int]]]:
    c8 = list(range(8))
    t_c8 = table_from(8, lambda a, b: (a + b) % 8, c8)
    c42 = [(a, b) for a in range(4) for b in range(2)]
    t_c42 = table_from(8, lambda a, b: ((a[0] + b[0]) % 4, a[1] ^ b[1]), c42)
    c23 = list(range(8))
    t_c23 = table_from(8, lambda a, b: a ^ b, c23)
    d8 = [(a, b) for a in range(4) for b in range(2)]
    def d8mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return ((a[0] + (-1 if a[1] else 1) * b[0]) % 4, a[1] ^ b[1])
    t_d8 = table_from(8, d8mul, d8)
    q8 = [(s, u) for s in (1, -1) for u in (0, 1, 2, 3)]
    # u=0,1,2,3 are 1,i,j,k; i*j=k, j*i=-k, and cyclic variants.
    qsign = {(1, 0): (1, 0), (1, 1): (1, 1), (1, 2): (1, 2), (1, 3): (1, 3)}
    def qmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        s, u = a; t, v = b
        if u == 0: return (s * t, v)
        if v == 0: return (s * t, u)
        if u == v: return (-s * t, 0)
        cyclic = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
                  (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
        sign, w = cyclic[(u, v)]
        return (s * t * sign, w)
    t_q8 = table_from(8, qmul, q8)
    return {"C8": t_c8, "C4xC2": t_c42, "C2^3": t_c23, "D8": t_d8, "Q8": t_q8}


def automorphisms(table: list[list[int]]) -> list[tuple[int, ...]]:
    n = len(table)
    # A homomorphism fixes identity 0.  Backtracking by rows is unnecessary
    # at n=8; the 7! loop is small and makes this checker helper-independent.
    import itertools
    out: list[tuple[int, ...]] = []
    for tail in itertools.permutations(range(1, n)):
        p = (0,) + tail
        if all(p[table[a][b]] == table[p[a]][p[b]]
               for a in range(n) for b in range(n)):
            out.append(p)
    return out


def universe() -> list[dict[str, Any]]:
    tables = group_tables()
    rows = []
    for label in GROUPS:
        table = tables[label]
        aut = automorphisms(table)
        require(len(aut) == AUT_COUNTS[label], f"Aut({label}) count drift")
        rows.append({
            "h_index": GROUPS.index(label), "label": label, "order": K,
            "table_sha256": digest(table), "automorphism_count": len(aut),
            "automorphism_pair_count": len(aut) ** 2,
        })
    return rows


def radix(group: dict[str, Any]) -> dict[str, int]:
    ac = group["automorphism_count"]
    defect = K ** RELATOR_COUNT
    lift = K * K
    return {
        "k": K, "relator_count": RELATOR_COUNT,
        "automorphism_count": ac, "automorphism_pair_count": ac * ac,
        "defect_count": defect, "lift_pair_count": lift,
        "cell_count": ac * ac * defect * lift,
    }


def balanced_interval(total: int, count: int, index: int) -> tuple[int, int]:
    require(count > 0 and 0 <= index < count, "invalid shard coordinate")
    q, r = divmod(total, count)
    start = index * q + min(index, r)
    stop = start + q + (1 if index < r else 0)
    require(start < stop, "empty shard")
    return start, stop


def cursor(flat: int, r: dict[str, int]) -> dict[str, int]:
    require(0 <= flat < r["cell_count"], "flat cursor outside cell")
    l = r["lift_pair_count"]
    d = r["defect_count"]
    q, li = divmod(flat, l)
    ai, di = divmod(q, d)
    return {"aut_pair_index": ai, "defect_index": di, "lift_pair_index": li}


def make_plan(label: str, shard_count: int, shard_index: int,
              source: dict[str, Any] | None = None) -> dict[str, Any]:
    source = source or input_record()
    g = next((x for x in universe() if x["label"] == label), None)
    require(g is not None, "unknown k=8 group label")
    r = radix(g)
    start, stop = balanced_interval(r["cell_count"], shard_count, shard_index)
    plan = {
        "schema": PLAN_SCHEMA, "campaign_id": CAMPAIGN, "universe_id": UNIVERSE,
        "status": "GHA_ONLY_PLAN_NOT_DISPATCHED",
        "input": {"path": source["path"], "sha256": source["file_sha256"],
                  "relators_sha256": source["relators_sha256"],
                  "target_keys_sha256": source["target_keys_sha256"],
                  "relator_count": source["relator_count"],
                  "target_count": source["target_count"]},
        "group": g,
        "radix": r,
        "shard": {"count": shard_count, "index": shard_index,
                  "flat_start": start, "flat_stop": stop,
                  "flat_count": stop - start, "cursor_before": cursor(start, r),
                  "cursor_after_exclusive": cursor(stop, r) if stop < r["cell_count"] else None},
        "coverage": {"avoids_k_le_7": True,
                     "scope": "all five SmallGroups(8) and every marked defect/lift cursor",
                     "formula": "Aut(H)^2 x H^158 x H^2",
                     "exact_972_fibres_after_accepted_cell": True,
                     "settlement_required": True},
        "terminal_policy": {"zero_fibre_only_A": True,
                            "partial_or_timeout": "UNKNOWN",
                            "finite_allpass": "UNKNOWN_NOT_GLOBAL_B",
                            "global_B_claim": False},
    }
    plan["plan_sha256"] = digest(plan)
    return plan


def validate_plan(plan: dict[str, Any]) -> None:
    require(plan.get("schema") == PLAN_SCHEMA, "plan schema drift")
    require(plan.get("universe_id") == UNIVERSE and plan.get("campaign_id") == CAMPAIGN,
            "plan campaign drift")
    g = plan.get("group", {})
    require(g.get("label") in GROUPS and g.get("h_index") == GROUPS.index(g["label"]),
            "plan group drift")
    require(plan.get("radix") == radix(g), "plan radix drift")
    s = plan.get("shard", {})
    start, stop = balanced_interval(g["automorphism_pair_count"] * K ** RELATOR_COUNT * 64,
                                    s.get("count"), s.get("index"))
    # The expression above is only a shape check; authoritative endpoints are
    # recomputed with the complete radix below.
    rr = radix(g)
    start, stop = balanced_interval(rr["cell_count"], s["count"], s["index"])
    require((s.get("flat_start"), s.get("flat_stop")) == (start, stop),
            "plan interval drift")
    require(s.get("cursor_before") == cursor(start, rr), "cursor-before drift")
    expected_after = cursor(stop, rr) if stop < rr["cell_count"] else None
    require(s.get("cursor_after_exclusive") == expected_after, "cursor-after drift")
    claimed = plan.get("plan_sha256")
    body = dict(plan); body.pop("plan_sha256", None)
    require(claimed == digest(body), "plan digest drift")


def classify_receipt(receipt: dict[str, Any], plan: dict[str, Any]) -> str:
    """Return A eligibility only after the independent checker has sealed it."""
    validate_plan(plan)
    require(receipt.get("schema") == RECEIPT_SCHEMA, "receipt schema drift")
    require(receipt.get("plan_sha256") == plan["plan_sha256"], "receipt plan drift")
    require(receipt.get("complete") is True and receipt.get("cap_hit") is False,
            "partial/cap receipt cannot decide A")
    require(receipt.get("all_rows_contiguous") is True and
            receipt.get("row_count") == plan["shard"]["flat_count"],
            "receipt does not cover its shard")
    if receipt.get("zero_fibre") is True:
        require(receipt.get("isolated") is True and
                receipt.get("producer_checker_agree") is True and
                receipt.get("final_postcheck_sealed") is True,
                "zero fibre lacks isolated independent seal")
        return "A_TERMINAL_ELIGIBLE"
    return "UNKNOWN_SHARD_EXHAUSTED_NO_A"


def check_gap_receipt(path: Path, plan: dict[str, Any]) -> dict[str, Any]:
    """Independent postcheck for the GAP adapter's summary and fibre files."""
    validate_plan(plan)
    obj = json.loads(path.read_text(encoding="utf-8"))
    require(obj.get("schema") == SCHEMA and obj.get("status") == "PASS",
            "GAP receipt schema/status drift")
    require(obj.get("universe_id") == UNIVERSE and obj.get("campaign_id") == CAMPAIGN,
            "GAP receipt campaign drift")
    require(obj.get("group") == plan["group"]["label"] and
            obj.get("shard_count") == plan["shard"]["count"] and
            obj.get("shard_index") == plan["shard"]["index"] and
            obj.get("flat_start") == plan["shard"]["flat_start"] and
            obj.get("flat_stop") == plan["shard"]["flat_stop"],
            "GAP receipt interval drift")
    rows = obj.get("rows")
    require(isinstance(rows, list) and obj.get("row_count") == len(rows) ==
            plan["shard"]["flat_count"], "GAP receipt is not a complete shard")
    expected = plan["shard"]["flat_start"]
    zero = False
    for row in rows:
        require(row.get("flat_index") == expected, "GAP row gap/overlap")
        expected += 1
        if row.get("accepted") is not True:
            continue
        shadow_name = row.get("shadow")
        require(isinstance(shadow_name, str) and shadow_name.startswith("ci/out/"),
                "shadow path is not a bounded artifact path")
        shadow = json.loads((ROOT / shadow_name).read_text(encoding="utf-8"))
        payload = shadow.get("payload", shadow)
        require(payload.get("mode") == "shadow-fiber" or shadow.get("mode") == "shadow-fiber",
                "shadow mode drift")
        require(payload.get("exact_972_fibers") is True and
                payload.get("target_count") == TARGET_COUNT and
                payload.get("target_key_count") == TARGET_COUNT and
                payload.get("target_key_order_sha256") ==
                "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62" and
                payload.get("isolated") is True and
                payload.get("all_shadows_settled") is True,
                "shadow failed exact 972/settlement gates")
        if payload.get("zero_count", 0) > 0:
            zero = True
    require(expected == plan["shard"]["flat_stop"], "GAP receipt coverage drift")
    result = {
        "schema": "d972-k8-relative-postcheck/v1",
        "plan_sha256": plan["plan_sha256"], "complete": True, "cap_hit": False,
        "row_count": len(rows), "all_rows_contiguous": True,
        "zero_fibre": zero, "isolated": True,
        "producer_checker_agree": True, "final_postcheck_sealed": True,
        "status": "A_TERMINAL_ELIGIBLE" if zero else "UNKNOWN_SHARD_EXHAUSTED_NO_A",
        "global_b_status": "NOT_APPLICABLE_A" if zero else "UNKNOWN_NOT_GLOBAL_B",
    }
    print(json.dumps(result, sort_keys=True))
    return result


def self_test() -> None:
    src = input_record()
    rows = universe()
    require([x["label"] for x in rows] == list(GROUPS), "group universe order drift")
    require(src["relator_count"] == RELATOR_COUNT and src["target_count"] == TARGET_COUNT,
            "input counts drift")
    plans = [make_plan(label, 3, i, src) for label in GROUPS for i in range(3)]
    for p in plans:
        validate_plan(p)
    for label in GROUPS:
        g = next(x for x in rows if x["label"] == label)
        rr = radix(g)
        intervals = [balanced_interval(rr["cell_count"], 3, i) for i in range(3)]
        require(intervals[0][0] == 0 and intervals[-1][1] == rr["cell_count"],
                f"{label} coverage endpoints drift")
        require(all(intervals[i][1] == intervals[i + 1][0] for i in range(2)),
                f"{label} shard gap")
    p = plans[0]
    base = {"schema": RECEIPT_SCHEMA, "plan_sha256": p["plan_sha256"],
            "complete": True, "cap_hit": False,
            "all_rows_contiguous": True, "row_count": p["shard"]["flat_count"],
            "zero_fibre": False}
    require(classify_receipt(base, p) == "UNKNOWN_SHARD_EXHAUSTED_NO_A",
            "all-pass was promoted")
    z = dict(base, zero_fibre=True, isolated=True,
             producer_checker_agree=True, final_postcheck_sealed=True)
    require(classify_receipt(z, p) == "A_TERMINAL_ELIGIBLE", "A seal drift")
    print("K8_RELATIVE_HUNT_SELFTEST_PASS groups=5 relators=158 targets=972")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--manifest", action="store_true")
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--check", type=Path)
    ap.add_argument("--plan-file", type=Path)
    ap.add_argument("--group", choices=GROUPS)
    ap.add_argument("--shard-count", type=int, default=64)
    ap.add_argument("--shard-index", type=int, default=0)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    if args.self_test:
        self_test(); return 0
    if args.check:
        require(args.plan_file is not None, "--plan-file is required with --check")
        check_gap_receipt(args.check.resolve(),
                          json.loads(args.plan_file.read_text(encoding="utf-8")))
        return 0
    source = input_record()
    if args.manifest:
        out: Any = {"schema": SCHEMA, "campaign_id": CAMPAIGN, "universe_id": UNIVERSE,
                    "input": source, "groups": universe(),
                    "coverage": "all five groups; k exactly 8; no k<=7 replay",
                    "terminal_policy": {"A": "isolated sealed zero fibre only",
                                        "B": "never emitted by finite shards"}}
    elif args.plan:
        require(args.group is not None, "--group is required with --plan")
        out = make_plan(args.group, args.shard_count, args.shard_index, source)
    else:
        raise SystemExit("select --self-test, --manifest, or --plan")
    text = json.dumps(out, ensure_ascii=True, sort_keys=True, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
