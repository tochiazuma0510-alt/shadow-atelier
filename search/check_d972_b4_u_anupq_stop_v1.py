#!/usr/bin/env python3
"""Independent checker for the raw161 ANUPQ p-quotient stop receipt.

The receipt is not a proof that ANUPQ is correct.  This checker independently
replays its public contract: exact canonical input digests, consecutive
class bounds 2/3/4, equal finite orders, and the recorded PCGS shape.  Under
the ANUPQ contract that each PQuotient is the maximal lower-exponent-3
quotient of the requested class, equality at consecutive bounds certifies
stability of the pro-3 quotient.  The result is deliberately labelled
conditional and is never promoted to a B4 terminal by this checker.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


SOURCE_SHA = "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"
RAW_RS_SHA = "29c65a6cf9d0308e25ca462c752d7b540a6856e7d99d5d1d016919240b575c0e"
NORM_RS_SHA = "f7134e15e92c80a5ceeede38e94314539815a665ba7d279443208de1696041f8"
CLASSES = (2, 3, 4)
ORDER = 3**20


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def fail(message: str) -> None:
    raise ValueError(message)


def verify(receipt_path: Path) -> dict[str, Any]:
    raw = receipt_path.read_bytes()
    receipt = json.loads(raw.decode("utf-8"))
    if receipt.get("schema") != "d972-b4-u-anupq-stop/v1":
        fail("stop receipt schema drift")
    if receipt.get("source_sha256") != SOURCE_SHA:
        fail("canonical source SHA drift")
    if receipt.get("raw_rs_relators_sha256") != RAW_RS_SHA:
        fail("raw RS digest drift")
    if receipt.get("norm_rs_sha256") != NORM_RS_SHA:
        fail("norm RS digest drift")
    if receipt.get("quotient_prime") != 3:
        fail("quotient prime drift")
    if receipt.get("class_bounds") != list(CLASSES):
        fail("class-bound contract drift")

    rows = receipt.get("quotient_rows")
    if not isinstance(rows, list) or [row.get("class") for row in rows] != list(CLASSES):
        fail("quotient row class sequence drift")
    for row in rows:
        if row.get("status") != "DONE":
            fail("class row is not completed")
        if row.get("quotient_order") != ORDER:
            fail("quotient order drift")
        if row.get("quotient_is_abelian") is not True:
            fail("abelian quotient contract drift")
        orders = row.get("quotient_relative_orders")
        if orders != [3] * 20:
            fail("PCGS relative-order shape drift")

    orders = [row["quotient_order"] for row in rows]
    stable = orders[0] == orders[1] == orders[2]
    if not stable:
        fail("consecutive PQuotient orders are not stable")
    status = "P3_STOP_CONDITIONAL_REPLAYED"
    if receipt.get("status") != "P3_STOP_CONDITIONAL_ANUPQ_PQUOTIENT_STABLE":
        fail("producer status is not the expected conditional stop")
    return {
        "schema": "d972-b4-u-anupq-stop-check/v1",
        "status": status,
        "receipt_sha256": hashlib.sha256(raw).hexdigest(),
        "source_sha256": SOURCE_SHA,
        "quotient_prime": 3,
        "class_bounds": list(CLASSES),
        "quotient_orders": orders,
        "pcgs_generators": 20,
        "pcgs_relative_orders": [3] * 20,
        "all_quotients_abelian": True,
        "pro3_stop_conditional": True,
        "maximality_assumption": (
            "ANUPQ PQuotient returns the maximal lower-exponent-3 quotient "
            "for each requested class bound"
        ),
        "note": (
            "This is a cross-checked conditional pro-3 stability receipt, "
            "not a terminal B4 proof and not a claim about mixed-prime "
            "finite solvable quotients."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = verify(args.receipt.resolve())
    args.output.resolve().write_bytes(canonical_bytes(result) + b"\n")
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
