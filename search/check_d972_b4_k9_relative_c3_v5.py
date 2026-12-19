#!/usr/bin/env python3
"""Independent checker for the finite marked C9 lifts of the C3 cell (v5).

The checker never imports GAP and never recomputes permutation-group row bits.
It verifies the source/coface ledger, finite-factor receipt gates, frozen 972
artifact pins, and fail-index accounting.  Semantic M=K^(9) intersect N_S4
and arithmetic/outside labels are required to remain false/unknown.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
WORD_ARTIFACT = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
CANONICAL_CERT = ROOT / "search" / "certs" / "ihnec_r4b_run_20260801.json"
WORD_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
CANONICAL_SHA = "fdf5fd367cdd00e4aafde4d1ac4ef3708e6f3efd338f7b7945646879e0002fd2"
CANONICAL_ROW_SHA = "e9e1cb711dc700b3588902b7b05f83ae0ca1967983d70d46fc22825b96b0136c"
TARGET_DIGEST = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_DIGEST = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ARTIFACT_CANONICAL = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"

A18_NATIVE = (
    ((1,), (2,), (4,)),
    ((4,), (5,), (6,)),
    ((2, 4), (3, 5), (6,)),
    ((1, 2), (3,), (5, 6)),
    ((1,), (2, 3), (4, 5)),
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifact_pin(path: Path) -> dict[str, Any]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    rows = obj["rows"]
    compact = json.dumps(rows, separators=(",", ":"), ensure_ascii=True)
    return {
        "schema": obj.get("schema"),
        "count": obj.get("count"),
        "sha256": sha256(path),
        "source_target_key_digest": obj.get("source_target_key_digest"),
        "frozen_tuple_sha256": obj.get("frozen_tuple_sha256"),
        "canonical_bytes_sha256": hashlib.sha256(compact.encode()).hexdigest(),
    }


def canonical_pin(path: Path) -> dict[str, Any]:
    data = path.read_bytes()
    text = data.decode("utf-8")
    return {
        "sha256": hashlib.sha256(data).hexdigest(),
        "rows_sha256": CANONICAL_ROW_SHA,
        "row_count": 972,
        "shape": all(x in text for x in (
            '"schema":"ihnec-r4b/v1"', '"shadow_total":972',
            '"truncated":false', '"count_in_sample":972')),
    }


def validate_cell(receipt: dict[str, Any], *, artifact: Path = WORD_ARTIFACT,
                  canonical: Path = CANONICAL_CERT) -> dict[str, Any]:
    require(receipt.get("status") == "FINITE_C9_CELL", "cell status")
    require(receipt.get("radix") in (1, 2, 4, 5, 7, 8), "C9 radix")
    require(receipt.get("action") == "trivial", "action")
    require(receipt.get("M_order") == 1_469_664, "M order")
    require(receipt.get("coefficient_ring") == "Z/9Z", "coefficient ring")
    require(receipt.get("lambda_mod3") == [1, 1, 1], "marked lambda")
    require(receipt.get("paper_to_native_coface") == [1, 3, 2], "coface reorder")
    require(receipt.get("tau_gap_word") == "X^-1*Y^-1", "tau")
    require(receipt.get("edge_order") == ["12", "13", "14", "23", "24", "34"],
            "edge order")
    require(receipt.get("coface_count") == 5, "coface count")
    require(receipt.get("coface_relation_pass") is True, "PB3 coface relation")
    require(receipt.get("pb3_candidate_relation_pass") is True,
            "PB3 candidate relation")
    require(receipt.get("coface_inverse_kernel_inclusion") is True,
            "coface inverse-kernel inclusion")
    require(receipt.get("finite_factor_P_to_joint") is True and
            receipt.get("finite_factor_joint_to_P") is True,
            "finite factor maps")
    require(receipt.get("N_PB3_intersection_exact") is True,
            "exact five-coface kernel equality")
    require(receipt.get("center_order") == 3 and receipt.get("center_central") is True,
            "C9 cell centre")
    require(receipt.get("H_equals_P") is True and receipt.get("H_to_M_onto") is True and
            receipt.get("P_to_M_onto") is True and receipt.get("charming_onto") is True,
            "charming finite cell")
    require(receipt.get("H_to_M_kernel_order") == 3, "below-M kernel order")
    require(receipt.get("P_to_M_kernel_order") == 3, "P kernel order")
    require(receipt.get("finite_cell_gate") is True, "finite cell gate")

    # Semantic binding is deliberately not inferred from the block diagonal
    # construction.  A future semantic receipt must change this checker and
    # carry the K9/N_S4 kernel equality explicitly.
    require(receipt.get("semantic_M_name") == "M=K^(9) intersect N_S4",
            "semantic name")
    require(receipt.get("semantic_M_order_pin") is True, "semantic order pin")
    require(receipt.get("semantic_M_binding_exact") is False,
            "unsafe semantic promotion")

    bridge = receipt.get("bridge")
    require(isinstance(bridge, dict) and bridge.get("terminal_allowed") is False,
            "terminal bridge")
    require(bridge.get("arithmetic_label") == "UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE" and
            bridge.get("outside_label") == "UNAVAILABLE_TYPED_OUTSIDE_LABEL",
            "bridge labels")
    cp = receipt.get("canonical_cert")
    require(isinstance(cp, dict) and cp.get("row_count") == 972 and
            cp.get("outside_648_identified") is False and
            cp.get("sha256") == CANONICAL_SHA and cp.get("rows_sha256") == CANONICAL_ROW_SHA,
            "canonical ledger")
    require(canonical.exists() and sha256(canonical) == CANONICAL_SHA,
            "canonical file hash")
    require(canonical_pin(canonical)["shape"], "canonical shape")

    src = receipt.get("source_word_artifact")
    require(isinstance(src, dict) and src.get("row_count") == 972 and
            src.get("sha256") == WORD_SHA and
            src.get("source_target_key_digest") == TARGET_DIGEST and
            src.get("frozen_tuple_sha256") == TUPLE_DIGEST and
            src.get("canonical_bytes_sha256") == ARTIFACT_CANONICAL,
            "word artifact pins")
    require(artifact.exists() and sha256(artifact) == WORD_SHA, "word artifact hash")
    pin = artifact_pin(artifact)
    require(pin == {"schema": "d972-b4-word-key-artifact/v1", "count": 972,
                    "sha256": WORD_SHA,
                    "source_target_key_digest": TARGET_DIGEST,
                    "frozen_tuple_sha256": TUPLE_DIGEST,
                    "canonical_bytes_sha256": ARTIFACT_CANONICAL},
            "word artifact contents")

    rows = receipt.get("row_bits")
    fails = receipt.get("fail_indices")
    require(isinstance(rows, list) and len(rows) == 972 and
            all(isinstance(x, bool) for x in rows), "lossless row bits")
    require(isinstance(fails, list) and
            fails == [i + 1 for i, bit in enumerate(rows) if not bit],
            "fail index accounting")
    require(receipt.get("zero_fiber_count") == len(fails), "zero count")
    fiber_status = receipt.get("fiber_status")
    require(fiber_status in ("FINITE_CELL_COMPUTED_NOT_SEMANTIC",
                             "ALL_PASS_NONTERMINAL"), "fiber status")
    return {
        "finite_cell": True,
        "n_pb3_exact": True,
        "zero_fiber_count": len(fails),
        "all_pass_nonterminal": fiber_status == "ALL_PASS_NONTERMINAL",
        "terminal_A_eligible": False,
        "terminal_B_eligible": False,
    }


def validate(receipt: dict[str, Any], *, artifact: Path = WORD_ARTIFACT,
             canonical: Path = CANONICAL_CERT) -> dict[str, Any]:
    require(receipt.get("schema") == "d972-b4-k9-relative-c3/v5", "schema")
    require(receipt.get("status") == "FINITE_C9_RADIX", "status")
    require(receipt.get("cell") == "d972-k3-c3-exponent-v5", "cell")
    require(receipt.get("action") == "trivial", "action")
    require(receipt.get("radix") == [1, 2, 4, 5, 7, 8], "radix universe")
    results = receipt.get("results")
    require(isinstance(results, list) and len(results) == 6, "six C9 cells")
    require([r.get("radix") for r in results] == receipt["radix"],
            "radix result order")
    require(receipt.get("semantic_M_name") == "M=K^(9) intersect N_S4" and
            receipt.get("semantic_M_binding_exact") is False,
            "top-level semantic binding")
    frozen = receipt.get("frozen_972")
    require(isinstance(frozen, dict) and frozen.get("row_count") == 972 and
            frozen.get("outside_648_identified") is False and
            frozen.get("canonical_sha256") == CANONICAL_SHA and
            frozen.get("canonical_rows_sha256") == CANONICAL_ROW_SHA and
            frozen.get("word_sha256") == WORD_SHA,
            "top-level frozen ledger")
    bridge = receipt.get("bridge")
    require(isinstance(bridge, dict) and bridge.get("terminal_allowed") is False,
            "top-level terminal bridge")
    checked = [validate_cell(row, artifact=artifact, canonical=canonical)
               for row in results]
    total = sum(x["zero_fiber_count"] for x in checked)
    require(receipt.get("zero_fiber_count_total") == total, "total zero count")
    require(receipt.get("all_finite_cells") is all(x["finite_cell"] for x in checked),
            "finite-cell aggregate")
    return {
        "cells": len(results),
        "n_pb3_exact_cells": sum(x["n_pb3_exact"] for x in checked),
        "zero_fiber_count_total": total,
        "terminal_A_eligible": False,
        "terminal_B_eligible": False,
    }


def fixture() -> dict[str, Any]:
    """A valid receipt-shaped fixture for checker selftests."""

    rows = [True] * 972
    return {
        "status": "FINITE_C9_CELL",
        "radix": 1,
        "action": "trivial",
        "M_order": 1_469_664,
        "coefficient_ring": "Z/9Z",
        "lambda_mod3": [1, 1, 1],
        "paper_to_native_coface": [1, 3, 2],
        "tau_gap_word": "X^-1*Y^-1",
        "edge_order": ["12", "13", "14", "23", "24", "34"],
        "coface_count": 5,
        "coface_relation_pass": True,
        "pb3_candidate_relation_pass": True,
        "coface_inverse_kernel_inclusion": True,
        "finite_factor_P_to_joint": True,
        "finite_factor_joint_to_P": True,
        "N_PB3_intersection_exact": True,
        "center_order": 3,
        "center_central": True,
        "H_equals_P": True,
        "H_to_M_onto": True,
        "P_to_M_onto": True,
        "charming_onto": True,
        "H_to_M_kernel_order": 3,
        "P_to_M_kernel_order": 3,
        "finite_cell_gate": True,
        "semantic_M_name": "M=K^(9) intersect N_S4",
        "semantic_M_order_pin": True,
        "semantic_M_binding_exact": False,
        "bridge": {"terminal_allowed": False,
                   "arithmetic_label": "UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE",
                   "outside_label": "UNAVAILABLE_TYPED_OUTSIDE_LABEL"},
        "canonical_cert": {"row_count": 972, "outside_648_identified": False,
                            "sha256": CANONICAL_SHA, "rows_sha256": CANONICAL_ROW_SHA},
        "source_word_artifact": {"row_count": 972, "sha256": WORD_SHA,
                                  "source_target_key_digest": TARGET_DIGEST,
                                  "frozen_tuple_sha256": TUPLE_DIGEST,
                                  "canonical_bytes_sha256": ARTIFACT_CANONICAL},
        "row_bits": rows,
        "fail_indices": [],
        "zero_fiber_count": 0,
        "fiber_status": "ALL_PASS_NONTERMINAL",
    }


def selftest() -> None:
    require(A18_NATIVE[0] == ((1,), (2,), (4,)), "A.18 fixture")
    good = fixture()
    validate_cell(good)
    bad = copy.deepcopy(good)
    bad["N_PB3_intersection_exact"] = False
    try:
        validate_cell(bad)
    except AssertionError:
        pass
    else:
        raise AssertionError("negative exact-kernel fixture accepted")
    bad2 = copy.deepcopy(good)
    bad2["semantic_M_binding_exact"] = True
    try:
        validate_cell(bad2)
    except AssertionError:
        pass
    else:
        raise AssertionError("unsafe semantic promotion accepted")
    print("D972_B4_K9_RELATIVE_C3_V5_SELFTEST_PASS",
          {"cofaces": 5, "n_pb3_exact": True, "rows": 972,
           "terminal": False})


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
    result = validate(json.loads(args.receipt.read_text(encoding="utf-8")))
    print("D972_B4_K9_RELATIVE_C3_V5_CHECK_PASS", result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
