#!/usr/bin/env python3
"""Independent, helper-disjoint checker for the frozen Sol-159k P5 handoff.

This checker deliberately reads only the producer receipt and execution manifest.
It neither imports nor opens the producer source, preregistration, or other reports.
The immutable handoff hashes and the semantic fail-closed contract are embedded
below.  A PASS means that the producer's NOT_RUN/blocker diagnosis and the small
abstract Hol(C9) calculation were independently reproduced.  It never means
that literal P5 (u0 = uS4) was proved.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any


RECEIPT_PATH = "search/certs/d972_p5_representative_closure_receipt_v1_20260823.json"
MANIFEST_PATH = "search/certs/d972_p5_representative_closure_execution_manifest_v1_20260823.json"
RECEIPT_BYTES = 5579
MANIFEST_BYTES = 4259
RECEIPT_SHA256 = "9f15d5176d8e10217ebda048100a4049986f262be2f15ecadccb9610f369e444"
MANIFEST_SHA256 = "9330ff8780582ee892cfdc04334b28f9c74da7e69e49ba4fc4e3c9d8f9e06808"
EXPECTED_BLOCKER = "P5-REP-STOP-MISSING-CANONICAL-SINT-IOTA-TANGENT"
TERMINAL = "P5_CHECKER_PASS__LITERAL_P5_NOT_RUN__BLOCKER_CONFIRMED__X2_SMALL_CHECK_PASS"


class CheckFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_pinned(path: Path, expected_bytes: int, expected_sha256: str) -> tuple[dict[str, Any], dict[str, Any]]:
    data = path.read_bytes()
    observed = {"path": path.as_posix(), "bytes": len(data), "sha256": sha256(data)}
    require(len(data) == expected_bytes, f"byte mismatch for {path}")
    require(observed["sha256"] == expected_sha256, f"SHA256 mismatch for {path}")
    try:
        obj = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CheckFailure(f"invalid UTF-8 JSON at {path}: {exc}") from exc
    require(isinstance(obj, dict), f"top-level JSON must be an object: {path}")
    return obj, observed


def get(obj: dict[str, Any], *keys: str) -> Any:
    cur: Any = obj
    for key in keys:
        require(isinstance(cur, dict) and key in cur, "missing field: " + ".".join(keys))
        cur = cur[key]
    return cur


def route_map(receipt: dict[str, Any]) -> dict[str, dict[str, Any]]:
    routes = get(receipt, "route_results")
    require(isinstance(routes, list) and len(routes) == 3, "route_results must contain exactly a,b,c")
    result: dict[str, dict[str, Any]] = {}
    for row in routes:
        require(isinstance(row, dict) and row.get("id") in {"a", "b", "c"}, "invalid route row")
        require(row["id"] not in result, "duplicate route id")
        result[row["id"]] = row
    require(set(result) == {"a", "b", "c"}, "route ids differ from a,b,c")
    return result


def check_semantic_contract(receipt: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    checks: list[str] = []
    require(receipt.get("schema") == "d972-p5-representative-closure-receipt/v1", "receipt schema")
    require(manifest.get("schema") == "d972-p5-representative-closure-execution-manifest/v1", "manifest schema")
    require(receipt.get("campaign") == manifest.get("campaign") == "Sol-159k", "campaign mismatch")
    require(receipt.get("role") == manifest.get("role") == "producer", "role mismatch")
    checks.append("schema/campaign/role pins")

    handoff = manifest.get("checker_handoff_only")
    require(handoff == [RECEIPT_PATH, MANIFEST_PATH], "checker_handoff_only is not the frozen two-file list")
    require(manifest.get("producer_checker_separation") == {
        "checker_must_receive_only_frozen_receipt_and_manifest": True,
        "checker_source_imported": False,
        "checker_source_opened": False,
    }, "producer/checker separation declaration")
    checks.append("two-file firewall declaration")

    artifacts = manifest.get("artifacts")
    require(isinstance(artifacts, list), "manifest artifacts")
    receipt_rows = [x for x in artifacts if isinstance(x, dict) and x.get("path") == RECEIPT_PATH]
    require(receipt_rows == [{"bytes": RECEIPT_BYTES, "path": RECEIPT_PATH, "sha256": RECEIPT_SHA256}],
            "manifest does not pin the handed-off receipt")
    require(not any(isinstance(x, dict) and "checker" in str(x.get("path", "")).lower() for x in artifacts),
            "producer manifest improperly contains a checker artifact")
    checks.append("manifest-to-receipt digest binding")

    for where in (receipt, manifest):
        ops = get(where, "operations")
        require(ops.get("es7ops") is False and ops.get("gha") is False and ops.get("git") is False,
                "forbidden operation declared")
    require(get(receipt, "operations", "checker_source_opened") is False, "producer opened checker source")
    checks.append("operation boundary")

    grade = get(receipt, "claim_grade")
    require(grade.get("cross_checked") is False, "producer may not self-grade cross_checked")
    require(grade.get("verified") is False, "non-Lean artifact may not claim verified")
    require(grade.get("p5_literal") == "NOT_RUN / blocked", "literal P5 grade must be NOT_RUN / blocked")
    require(manifest.get("cross_checked") is False and manifest.get("verified") is False,
            "manifest overclaims grade")
    checks.append("grade discipline")

    terminal = get(receipt, "terminal")
    require(terminal.get("status") == "NOT_RUN", "terminal status must be NOT_RUN")
    require(terminal.get("p5_literal_closed") is False, "literal P5 was improperly closed")
    require(terminal.get("equality_manufactured") is False, "equality was manufactured")
    require(terminal.get("blocker") == EXPECTED_BLOCKER, "unexpected blocker code")
    require(manifest.get("status") == "NOT_RUN", "manifest status differs from receipt")
    require(manifest.get("terminal_blocker") == EXPECTED_BLOCKER, "manifest blocker differs from receipt")
    datum = str(terminal.get("first_missing_external_datum", "")).lower()
    for token in ("intrinsic q-model", "local parameter s_int", "marked q-cover isomorphism", "tangent scalar gamma", "orientation"):
        require(token in datum, f"missing blocker component: {token}")
    checks.append("exact representative blocker")

    diagnosis = get(receipt, "representative_level_diagnosis")
    require(diagnosis.get("transformation_law") ==
            "s_meas=gamma*s_int*(1+O(s_int)); u0=uS4*gamma^-9", "wrong change-of-parameter law")
    require(diagnosis.get("truth_value_of_literal_equality_without_normalization") ==
            "not invariant / not presently well-defined", "raw representative was treated as intrinsic")
    require("Kummer class" in str(diagnosis.get("uS4_status", "")), "uS4 boundary missing")
    boundary = get(receipt, "inventory_ledger", "p5prime_boundary")
    require(boundary.get("representative_equality_claimed") is False, "P5prime was conflated with P5")
    require(boundary.get("generated_cyclic_subgroups_equal") is True, "P5prime subgroup result missing")
    require(boundary.get("numeric_local_class_read") is False, "numeric representative was read from class data")
    require(boundary.get("coefficient_change") == "u0=uS4*gamma^-9, up to unit exponent for orientation",
            "orientation/scaling boundary missing")
    require(get(receipt, "inventory_ledger", "card_P5_u0_eq_uS4", "current") ==
            "unconfirmed at literal representative level", "ledger overclaims P5")
    checks.append("representative/class/subgroup separation")

    routes = route_map(receipt)
    require(routes["a"].get("status") == "BLOCKED_NOT_RUN", "route (a) must remain blocked")
    reason_a = str(routes["a"].get("reason", "")).lower()
    require("canonical local parameter" in reason_a and "numeric us4 representative" in reason_a,
            "route (a) blocker is incomplete")
    require(routes["b"].get("status") == "BLOCKED_NOT_RUN", "route (b) must remain blocked")
    reason_b = str(routes["b"].get("reason", "")).lower()
    require("permutation conjugator cannot recover gamma" in reason_b,
            "route (b) incorrectly promotes finite monodromy")
    require(routes["c"].get("status") == "NOT_RUN_CANDIDATE_ONLY", "route (c) must be candidate-only")
    require(routes["c"].get("promotion_forbidden") is True, "route (c) promotion must be forbidden")
    require(manifest.get("observed_frobenius_rows") == 0 and
            get(receipt, "typed_consequence", "observed_frobenius_rows") == 0,
            "unexecuted Frobenius rows must be zero")
    require(get(receipt, "typed_consequence", "automatic_frobenius_execution") ==
            "not authorized by literal-P5 success condition", "automatic consequence fired without P5")
    checks.append("route a/b/c fail-closed policy")

    require(get(receipt, "inventory_ledger", "card_P4_fullpre_A_S4", "current") ==
            "outside this literal representative audit", "P4 was silently closed")
    checks.append("P4 non-promotion")
    return checks


UNITS9 = (1, 2, 4, 5, 7, 8)


def mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    a, u = x
    b, v = y
    return ((a + u * b) % 9, (u * v) % 9)


def inv(x: tuple[int, int]) -> tuple[int, int]:
    a, u = x
    ui = pow(u, -1, 9)
    return ((-ui * a) % 9, ui)


def order(x: tuple[int, int]) -> int:
    cur = (0, 1)
    for n in range(1, 55):
        cur = mul(cur, x)
        if cur == (0, 1):
            return n
    raise CheckFailure("element order exceeded group order")


def generated_subgroup(generators: set[tuple[int, int]]) -> set[tuple[int, int]]:
    subgroup = {(0, 1)}
    changed = True
    while changed:
        changed = False
        for x in tuple(subgroup):
            for y in generators | set(subgroup):
                z = mul(x, y)
                if z not in subgroup:
                    subgroup.add(z)
                    changed = True
    return subgroup


def independent_x2_check(receipt: dict[str, Any]) -> dict[str, Any]:
    group = {(a, u) for a in range(9) for u in UNITS9}
    require(len(group) == 54, "Hol(C9) enumeration did not have order 54")
    require(all(mul(x, y) in group for x in group for y in group), "Hol(C9) not closed")

    commutators = {
        mul(mul(mul(x, y), inv(x)), inv(y))
        for x in group for y in group
    }
    derived = generated_subgroup(commutators)
    translations = {(a, 1) for a in range(9)}
    require(derived == translations, "derived subgroup is not the translation C9")

    unit_orders: dict[int, int] = {}
    for u in UNITS9:
        n = 1
        cur = u % 9
        while cur != 1:
            cur = (cur * u) % 9
            n += 1
        unit_orders[u] = n
    require(Counter(unit_orders.values()) == Counter({1: 1, 2: 1, 3: 2, 6: 2}),
            "unit quotient does not have the C6 order profile")

    image = {(a % 3, u % 3) for a, u in group}
    kernel = {(a, u) for a, u in group if a % 3 == 0 and u % 3 == 1}
    require(len(image) == 6 and len(kernel) == 9, "mod-3 quotient sizes are wrong")

    def mul3(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
        return ((x[0] + x[1] * y[0]) % 3, (x[1] * y[1]) % 3)

    noncommuting = any(mul3(x, y) != mul3(y, x) for x in image for y in image)
    require(noncommuting, "order-six affine quotient is abelian, hence not S3")

    producer = get(receipt, "optional_X2_measurement")
    expected = {
        "affine_pair_count": 54,
        "generated_group_order": 54,
        "derived_subgroup_order": 9,
        "abelianization_order": 6,
        "abelianization_structure": "C6",
        "abelianization_max_element_order": 6,
        "mod3_reduction_image_order": 6,
        "mod3_reduction_kernel_order": 9,
        "mod3_reduction_image_nonabelian": True,
        "mod3_reduction_quotient_structure": "S3",
        "s3_quotient_exists": True,
    }
    for key, value in expected.items():
        require(producer.get(key) == value, f"producer X2 field mismatch: {key}")
    require(producer.get("grade") == "producer finite observation; checker pending", "producer self-graded X2")

    return {
        "scope": "abstract Hol(C9), conditional on the separately pinned X2=GT(N_S4)=Hol(C9) identification",
        "group_order": len(group),
        "derived_subgroup": "translations C9",
        "derived_subgroup_order": len(derived),
        "abelianization": "C6",
        "abelianization_order_profile": dict(sorted(Counter(unit_orders.values()).items())),
        "abelianization_max_element_order": max(unit_orders.values()),
        "mod3_kernel_order": len(kernel),
        "mod3_image_order": len(image),
        "mod3_image_nonabelian": noncommuting,
        "mod3_quotient": "S3",
        "does_not_close_literal_P5": True,
    }


def check_u0_arithmetic(receipt: dict[str, Any]) -> dict[str, Any]:
    value = Fraction(-1423828125, 256)
    expected = -Fraction(3**6 * 5**9, 2**8)
    require(value == expected, "u0 inverse factorization mismatch")
    exponents = {2: -8, 3: 6, 5: 9}
    mod9 = {str(p): e % 9 for p, e in exponents.items()}
    mod3 = {str(p): e % 3 for p, e in exponents.items()}
    class_order = math.lcm(*(9 // math.gcd(9, e % 9) for e in exponents.values()))
    measured = get(receipt, "inventory_ledger", "u0_measurement")
    require(measured.get("u0_inverse") == str(value), "receipt u0 inverse mismatch")
    require(measured.get("valuations") == {str(p): e for p, e in exponents.items()}, "receipt valuations mismatch")
    require(measured.get("mod3_exponents") == mod3, "receipt mod-3 exponents mismatch")
    require(measured.get("ord_mod9") == class_order == 9, "receipt mod-9 class order mismatch")
    require(measured.get("mod3_class") == "[2]", "receipt mod-3 class label mismatch")
    return {
        "u0_inverse": str(value),
        "factorization": "-3^6*5^9*2^-8",
        "valuation_exponents_mod9": mod9,
        "valuation_exponents_mod3": mod3,
        "class_order_mod_ninth_powers": class_order,
        "cubic_class": "[2]",
        "representative_equality_inferred": False,
    }


def expect_mutant_rejected(name: str, receipt: dict[str, Any], manifest: dict[str, Any], mutate: Any) -> str:
    r = copy.deepcopy(receipt)
    m = copy.deepcopy(manifest)
    mutate(r, m)
    try:
        check_semantic_contract(r, m)
    except CheckFailure:
        return name
    raise CheckFailure(f"mutant was accepted: {name}")


def run_mutants(receipt: dict[str, Any], manifest: dict[str, Any], raw_receipt: bytes) -> list[str]:
    rejected = [
        expect_mutant_rejected("literal_P5_promoted", receipt, manifest,
                               lambda r, m: r["terminal"].update({"p5_literal_closed": True})),
        expect_mutant_rejected("class_subgroup_conflated_with_representative", receipt, manifest,
                               lambda r, m: r["inventory_ledger"]["p5prime_boundary"].update(
                                   {"representative_equality_claimed": True})),
        expect_mutant_rejected("route_b_permutation_conjugator_promoted", receipt, manifest,
                               lambda r, m: next(x for x in r["route_results"] if x["id"] == "b").update(
                                   {"status": "PASS"})),
        expect_mutant_rejected("route_c_prime_rows_promoted", receipt, manifest,
                               lambda r, m: next(x for x in r["route_results"] if x["id"] == "c").update(
                                   {"status": "PASS", "promotion_forbidden": False})),
        expect_mutant_rejected("transported_parameter_manufactures_equality", receipt, manifest,
                               lambda r, m: r["terminal"].update({"equality_manufactured": True})),
        expect_mutant_rejected("automatic_Frobenius_fired_without_P5", receipt, manifest,
                               lambda r, m: r["typed_consequence"].update(
                                   {"automatic_frobenius_execution": "executed"})),
    ]
    require(sha256(raw_receipt + b"\n") != RECEIPT_SHA256, "digest mutant unexpectedly matched")
    rejected.append("immutable_receipt_digest_mutation")
    return rejected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", default=RECEIPT_PATH)
    parser.add_argument("--manifest", default=MANIFEST_PATH)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    require(Path(args.receipt).as_posix() == RECEIPT_PATH, "non-frozen receipt path")
    require(Path(args.manifest).as_posix() == MANIFEST_PATH, "non-frozen manifest path")
    receipt, receipt_pin = load_pinned(Path(args.receipt), RECEIPT_BYTES, RECEIPT_SHA256)
    manifest, manifest_pin = load_pinned(Path(args.manifest), MANIFEST_BYTES, MANIFEST_SHA256)
    semantic_checks = check_semantic_contract(receipt, manifest)
    arithmetic = check_u0_arithmetic(receipt)
    x2 = independent_x2_check(receipt)
    mutants = run_mutants(receipt, manifest, Path(args.receipt).read_bytes())

    verdict = {
        "schema": "d972-p5-representative-closure-independent-check/v1",
        "campaign": "Sol-159k",
        "role": "independent checker",
        "firewall": {
            "files_opened_after_handoff": [RECEIPT_PATH, MANIFEST_PATH],
            "producer_source_opened_or_imported": False,
            "producer_preregistration_opened": False,
            "producer_report_opened": False,
            "shared_helper_imported": False,
        },
        "immutable_handoff": [receipt_pin, manifest_pin],
        "semantic_checks": semantic_checks,
        "u0_independent_arithmetic": arithmetic,
        "x2_independent_small_group_check": x2,
        "negative_selftests": {
            "all_rejected": True,
            "count": len(mutants),
            "mutants": mutants,
        },
        "adjudication": {
            "checker_replay": "PASS",
            "cross_checked_outcome": "literal P5 NOT_RUN; exact normalization blocker confirmed",
            "literal_P5_u0_eq_uS4": "NOT_RUN / NOT_CLOSED",
            "P5prime_subgroup_result": "not regraded; never promoted to representative equality",
            "route_a": "BLOCKED_NOT_RUN: missing independently frozen intrinsic s_int, exact marked Q-isomorphism, and first jet gamma",
            "route_b": "BLOCKED_NOT_RUN: a finite permutation conjugator cannot determine the tangent scalar gamma",
            "route_c": "NOT_RUN_CANDIDATE_ONLY: even complete finite-prime agreement cannot prove raw representative equality",
            "P4_fullpre": "OPEN / outside this audit; no promotion",
            "automatic_Frobenius_rows": "NOT AUTHORIZED",
            "verified": False,
        },
        "exact_external_datum_required": get(receipt, "terminal", "first_missing_external_datum"),
        "terminal": TERMINAL,
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(verdict, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(TERMINAL)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CheckFailure as exc:
        print(f"P5_CHECKER_FAIL: {exc}")
        raise SystemExit(1)
