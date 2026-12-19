#!/usr/bin/env python3
"""GAP-independent receipt checker for the k=9 C3 cohomology lane.

The checker validates the exact action-universe schema and the finite
coefficient bookkeeping.  It intentionally does not recompute cohomology
dimensions or claim that dimension data enumerate cocycle representatives.
"""
from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def hom_count(abelian_invariants: list[int]) -> int:
    out = 1
    for n in abelian_invariants:
        out *= gcd(int(n), 2)
    return out


def validate(obj: dict) -> None:
    assert obj.get("schema") == "d972-b4-k9-relative-c3-cohomology/v1"
    assert obj.get("Q_order") == 8_817_984
    assert obj.get("Q0_order") == 1_469_664
    assert obj.get("Q0_model") == "G9_x_PSL2_8"
    assert obj.get("LHS_quotient") == "S3"
    ab = obj.get("Q_abelian_invariants")
    assert isinstance(ab, list) and all(isinstance(n, int) and n >= 1 for n in ab)
    assert hom_count(ab) == 2
    assert obj.get("Hom_Q_AutC3_count") == 2
    assert obj.get("module_actions") == ["trivial", "parity"]
    assert obj.get("raw_C3_power_enumeration") is not True
    assert obj.get("terminal") is False
    status = obj.get("status")
    assert status in {
        "BLOCKED_COHOMOLO_UNAVAILABLE",
        "LHS_REDUCTION_PASS_DIMENSIONS_ONLY",
        "STOP_LHS_FACTOR_H1_H2_NOT_ZERO",
    }
    assert obj.get("extension_class_representatives") in {
        "STOP", "STOP_NOT_ENUMERATED"
    }
    assert obj.get("marked_lift_orbits") in {"STOP", "STOP_NOT_ENUMERATED"}
    if status == "BLOCKED_COHOMOLO_UNAVAILABLE":
        assert obj.get("h1_h2") is None
    else:
        factors = obj.get("factor_h1_h2")
        assert isinstance(factors, dict)
        for key in ("G9", "PSL2_8"):
            assert isinstance(factors.get(key), list) and len(factors[key]) == 2
            assert all(isinstance(x, int) and x >= 0 for x in factors[key])
        s3 = obj.get("S3_h1_h2")
        assert isinstance(s3, dict)
        for key in ("trivial", "parity"):
            assert isinstance(s3.get(key), list) and len(s3[key]) == 2
            assert all(isinstance(x, int) and x >= 0 for x in s3[key])
        assert obj.get("lhs_factor_vanishing") is (
            status == "LHS_REDUCTION_PASS_DIMENSIONS_ONLY"
        )
        if status == "LHS_REDUCTION_PASS_DIMENSIONS_ONLY":
            assert isinstance(obj.get("h1_h2"), dict)
        else:
            assert obj.get("h1_h2") is None


def selftest() -> None:
    assert hom_count([2]) == 2
    assert hom_count([2, 2]) == 4
    assert hom_count([3, 7]) == 1
    print("D972_B4_K9_RELATIVE_C3_COHOMOLOGY_V1_SELFTEST_PASS")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--receipt", type=Path,
                    default=ROOT / "ci" / "out" /
                    "d972_b4_k9_relative_c3_cohomology_v1.json")
    args = ap.parse_args()
    if args.selftest:
        selftest()
    else:
        validate(json.loads(args.receipt.read_text(encoding="utf-8")))
        print("D972_B4_K9_RELATIVE_C3_COHOMOLOGY_V1_CHECK_PASS terminal=false")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
