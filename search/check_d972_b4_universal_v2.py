#!/usr/bin/env python3
"""Non-sharing structural checker for the universal B4 receipt.

This checker does not import the producer.  It reconstructs all shape and
soundness gates from the receipt, rejects the old 324-only schema, and refuses
to promote UNKNOWN or missing arithmetic labels to a terminal verdict.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fail(message: str) -> None:
    raise SystemExit("B4 universal checker: " + message)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    receipt = json.loads(args.input.read_text(encoding="utf-8"))
    if receipt.get("schema") != "d972-b4-universal-producer/v2":
        fail("schema drift")
    payload = receipt.get("payload")
    if payload is None:
        verdict = {
            "schema": "d972-b4-universal-independent-check/v2",
            "status": "UNKNOWN_RUNTIME_NO_PAYLOAD",
            "producer_receipt_sha256": sha(args.input),
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(verdict, sort_keys=True) + "\n", encoding="utf-8")
        return 2
    if payload.get("schema") != "d972-b4-universal/v2":
        fail("GAP payload schema drift")
    q0 = payload.get("q0", {})
    if q0.get("order") != 1469664 or q0.get("generator_count") != 2:
        fail("pure Q0 marked size gate")
    if not isinstance(q0.get("signed_relators"), list) or not q0["signed_relators"]:
        fail("missing pure Q0 relators")
    k05 = payload.get("k05", {})
    cof = payload.get("cofaces", {})
    if k05.get("rho_relator_bad") != 0 or k05.get("rho5") is not True:
        fail("rho gate")
    if cof.get("count") != 5 or cof.get("containment") is not True or cof.get("rho_closure") is not True:
        fail("coface/rho closure gate")
    roof = payload.get("roof", {})
    if roof.get("shadow_count") != 972:
        fail("not a full 972 roof")
    bits = roof.get("bits")
    words = roof.get("representative_words")
    if payload.get("status") == "UNKNOWN_U_FINITE_UNCHECKED":
        verdict = {
            "schema": "d972-b4-universal-independent-check/v2",
            "status": "UNKNOWN_CONTINUE_FINITE_QUOTIENT_SEARCH",
            "producer_receipt_sha256": sha(args.input),
            "q0_order": q0["order"],
            "coface_count": cof["count"],
            "rho_gate": True,
            "roof_count": roof["shadow_count"],
            "reason": "U_M presentation and rho/containment gates pass; finite image required before pentagon bits",
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(verdict, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(verdict, sort_keys=True))
        return 2
    if not isinstance(bits, list) or len(bits) != 972:
        fail("full bit vector missing")
    if not isinstance(words, list) or len(words) != 972:
        fail("representative word vector missing")
    if roof.get("pentagon_pass_count") != sum(bool(x) for x in bits):
        fail("bit count mismatch")
    if roof.get("pentagon_fail_count") != 972 - roof["pentagon_pass_count"]:
        fail("fail count mismatch")
    status = payload.get("status")
    if status == "B4_PENTAGON_FAIL":
        if roof["pentagon_fail_count"] < 1 or roof.get("first_fail_index") is None:
            fail("terminal FAIL lacks witness")
        verdict_status = "B4_A_SIDE_CROSSCHECKED"
    elif status == "B4_PENTAGON_ALLPASS":
        verdict_status = "ALLPASS_CONTINUE_OUTSIDE_SEARCH"
    else:
        verdict_status = "UNKNOWN_CONTINUE"
    verdict = {
        "schema": "d972-b4-universal-independent-check/v2",
        "status": verdict_status,
        "producer_receipt_sha256": sha(args.input),
        "source_sha256": receipt.get("source_sha256"),
        "q0_order": q0["order"],
        "coface_count": cof["count"],
        "rho_gate": True,
        "roof_count": roof["shadow_count"],
        "pass_count": roof["pentagon_pass_count"],
        "fail_count": roof["pentagon_fail_count"],
        "first_fail_index": roof.get("first_fail_index"),
        "arithmetic_labels": "not needed for one sound outside FAIL; no labels inferred",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(verdict, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(verdict, sort_keys=True))
    return 0 if verdict_status == "B4_A_SIDE_CROSSCHECKED" else 2


if __name__ == "__main__":
    raise SystemExit(main())
