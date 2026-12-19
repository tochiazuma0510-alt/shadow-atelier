#!/usr/bin/env python3
"""Exact, bounded Aut(H) preflight for one v3 table.

This helper is intentionally standalone: it does not import the v3 producer
or checker and does not use an unbound user-supplied count.  The workflow runs
it in GHA when planning a shard; the independent checker replays the same
finite table automorphism definition before accepting the plan authority.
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
from typing import Any


CAMPAIGN = "d972-roof-A-semidecision-sharded-v3"
UNIVERSE = "B3-stable-marked-extensions-over-K9-intersection-NS4-k-ge-3/v2"
INPUT_DIGEST = "48d2d91ef56f2cc73a75b559aed378f48d5d28d1e04a964ccfd6fb5502713969"
SCHEMA = "d972-dovetail-aut-preflight/v3"
ZERO = "0" * 64


class Stop(ValueError):
    pass


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise Stop(message)


def integer(value: Any, name: str, minimum: int = 0) -> int:
    require(isinstance(value, int) and not isinstance(value, bool) and value >= minimum,
            f"{name} must be an integer >= {minimum}")
    return value


def load(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(value, dict), "handoff is not an object")
    return value


def validate_table(handoff: dict[str, Any], h_index: int) -> tuple[int, list[list[int]], str]:
    require(handoff.get("schema") == "d972-dovetail-source-handoff/v3" and
            handoff.get("campaign_id") == CAMPAIGN and
            handoff.get("universe_id") == UNIVERSE and
            handoff.get("input_digest") == INPUT_DIGEST,
            "handoff immutable binding drift")
    source_cell = handoff.get("source_cell")
    source = handoff.get("source")
    require(isinstance(source_cell, dict) and isinstance(source, dict),
            "handoff source cell missing")
    k = integer(source_cell.get("k"), "k", 1)
    source_h = integer(source_cell.get("h_index"), "source h", 0)
    require(h_index == source_h and
            isinstance(source.get("agreed_cursor"), dict) and
            source["agreed_cursor"].get("H", {}).get("index") == source_h,
            "Aut preflight must cover the exact source cursor H")
    tables = handoff.get("table_catalog")
    require(isinstance(tables, list) and h_index < len(tables),
            "complete H table catalogue absent")
    table = tables[h_index]
    require(isinstance(table, list) and len(table) == k and
            all(isinstance(row, list) and len(row) == k for row in table),
            "H table shape drift")
    for row in table:
        require(all(isinstance(x, int) and not isinstance(x, bool) and 0 <= x < k
                    for x in row), "H table entry outside label set")
    identity = digest({"k": k, "h_index": h_index, "table": table})
    require(source_cell.get("table_identity") == identity,
            "H table identity drift")
    return k, table, identity


def exact_aut_count(table: list[list[int]]) -> tuple[int, int]:
    """Count table automorphisms fixing label 0 by exhaustive finite replay."""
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


def make_receipt(handoff: dict[str, Any], h_index: int) -> dict[str, Any]:
    k, table, table_identity = validate_table(handoff, h_index)
    count, checked = exact_aut_count(table)
    receipt = {
        "schema": SCHEMA,
        "campaign_id": CAMPAIGN,
        "universe_id": UNIVERSE,
        "input_digest": INPUT_DIGEST,
        "method": "EXACT_TABLE_AUT_ENUMERATION_FIX_0_V3",
        "k": k,
        "h_index": h_index,
        "table_identity": table_identity,
        "enumerated_permutations": checked,
        "expected_permutations": math.factorial(k - 1),
        "automorphism_count": count,
        "finite_exhaustive": True,
    }
    require(checked == receipt["expected_permutations"],
            "Aut preflight did not exhaust the finite permutation universe")
    body = copy.deepcopy(receipt)
    receipt["receipt_sha256"] = digest(body)
    return receipt


def self_test() -> None:
    c2 = [[0, 1], [1, 0]]
    c3 = [[0, 1, 2], [1, 2, 0], [2, 0, 1]]
    assert exact_aut_count(c2) == (1, 1)
    assert exact_aut_count(c3) == (2, 2)
    print("SELFTEST_PASS schema=" + SCHEMA + " exact_aut_enumeration=covered")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--handoff", type=Path)
    parser.add_argument("--h-index", type=int)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    try:
        if args.self_test:
            self_test()
            return 0
        require(args.handoff is not None and args.h_index is not None and
                args.output is not None, "handoff/h-index/output required")
        receipt = make_receipt(load(args.handoff.resolve()), args.h_index)
        args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
        args.output.resolve().write_text(
            json.dumps(receipt, ensure_ascii=True, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        print(json.dumps({"status": "AUT_PREFLIGHT_PASS",
                          "automorphism_count": receipt["automorphism_count"],
                          "receipt_sha256": receipt["receipt_sha256"]}, sort_keys=True))
        return 0
    except (Stop, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"STATE_STOP {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
