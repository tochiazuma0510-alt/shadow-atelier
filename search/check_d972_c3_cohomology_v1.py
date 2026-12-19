#!/usr/bin/env python3
"""Independent checker for the exact compressed D972 k=3 lane.

The checker intentionally does not import the GAP worker or the producer.  It
checks the LHS/Fox classification pins and then applies the frozen worker's
typed/isolated/fibre receipt gates to the nested receipt.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


EXPECTED = {
    "schema": "d972-c3-cohomology/v1",
    "classification_complete": True,
    "qbar_order": 8_817_984,
    "q0_order": 1_469_664,
    "kernel_order": 3,
    "module": "F3",
    "action_count": 2,
    "actions": ["trivial", "parity"],
    "h2_dimensions": {"trivial": 0, "parity": 1},
    "h2_class_counts": {"trivial": 1, "parity": 3},
    "marked_generating_orbit_count": 1,
    "marked_action": "trivial",
    "marked_lift": "exponent_mod3",
    "raw_radix_replaced": True,
    "b3_stable_gate": True,
    "typed_gate": True,
}


def _check(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _check_worker(worker: dict[str, Any]) -> None:
    # These are the frozen worker's exact finite gates.  No terminal A/B label
    # is inferred here; in particular all-pass remains nonterminal.
    _check(worker.get("mode") == "shadow-fiber", "worker mode mismatch")
    _check(worker.get("status") == "PASS", "worker status is not PASS")
    _check(worker.get("classification_terminal") is True,
           "worker classification is not terminal")
    _check(worker.get("relative_extension_rebuilt") is True,
           "relative extension was not rebuilt")
    _check(worker.get("kernel_order") == 3, "worker kernel order mismatch")
    _check(worker.get("full_b3_quotient_order") == 3 * 8_817_984,
           "full quotient order mismatch")
    _check(worker.get("factor_map_exact") is True, "factor map gate failed")
    _check(worker.get("pure_extension_order_exact") is True,
           "pure-order gate failed")
    _check(worker.get("full_hexagon_3_3_literal") is True,
           "literal (3.3) gate missing")
    _check(worker.get("full_hexagon_3_4_literal") is True,
           "literal (3.4) gate missing")
    _check(worker.get("shadow_surjectivity_exact") is True,
           "shadow surjectivity gate missing")
    _check(worker.get("target_count") == 972,
           "target count mismatch")
    _check(worker.get("target_key_count") == 972,
           "target-key count mismatch")
    _check(worker.get("isolated") is True and
           worker.get("all_shadows_settled") is True,
           "isolated/settled gate failed")
    _check(worker.get("exact_972_fibers") is True,
           "exact fibre gate failed")
    _check(worker.get("fiber_uniform_on_image") is True,
           "fibre uniformity gate failed")
    image_size = worker.get("image_size")
    _check(image_size in (324, 972), "image-size gate failed")
    _check(isinstance(worker.get("fiber_counts"), list) and
           len(worker["fiber_counts"]) == 972,
           "lossless 972 fibre vector missing")
    _check(isinstance(worker.get("zero_indices"), list) and
           isinstance(worker.get("zero_keys"), list),
           "zero-fibre fields missing")
    _check(worker.get("c_in_l") is True,
           "compressed exponent cell must have c in L")
    _check(worker.get("theta_tau_shortcut_used") is False,
           "unsafe theta/tau shortcut was used")


def check_receipt(receipt: dict[str, Any], *, require_worker: bool = True) -> None:
    for key, expected in EXPECTED.items():
        _check(receipt.get(key) == expected,
               f"classification pin mismatch: {key}")
    _check(isinstance(receipt.get("worker_receipt"), dict),
           "nested worker receipt missing")
    if require_worker:
        _check_worker(receipt["worker_receipt"])


def selftest() -> None:
    # Static classification fixture: this exercises all theorem-level pins.
    fixture = dict(EXPECTED)
    fixture.update({
        "isolated_gate": "worker_receipt",
        "fiber_gate": "worker_receipt",
        "worker_receipt": {},
    })
    check_receipt(fixture, require_worker=False)

    bad = dict(fixture)
    bad["h2_dimensions"] = {"trivial": 1, "parity": 1}
    try:
        check_receipt(bad, require_worker=False)
    except ValueError:
        pass
    else:
        raise AssertionError("negative H2 fixture was accepted")

    print("D972_C3_COHOMOLOGY_V1_SELFTEST_PASS",
          {"actions": 2, "h2_classes": 4, "marked_orbits": 1,
           "targets": 972})


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt", nargs="?", type=Path)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    if args.receipt is None:
        parser.error("receipt path is required unless --selftest is used")
    receipt = json.loads(args.receipt.read_text(encoding="utf-8"))
    check_receipt(receipt)
    print("D972_C3_COHOMOLOGY_V1_CHECK_PASS", {
        "marked_orbits": receipt["marked_generating_orbit_count"],
        "fiber_zero_count": receipt["worker_receipt"]["zero_count"],
        "image_size": receipt["worker_receipt"]["image_size"],
        "terminal_A_eligible": False,
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
