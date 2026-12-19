#!/usr/bin/env python3
"""Seal the independent A.18 convention audit for the 159n p=2/p=3 receipts.

The expensive bounded Jennings enumerations were completed before this seal.
This checker binds the immutable handoff and frozen independent lineage, checks
the decisive marked-homomorphism datum directly, and compares the sealed
enumeration results with the receipt.  It never reads producer source, helper,
overlay, preregistration, report, effective source, or run log.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import time


ROOT = pathlib.Path(__file__).resolve().parents[1]
V1_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
V1_BYTES = 50135
V1_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"
BASELINE_PATH = ROOT / "crosscheck" / "verdicts" / "d972_pent_interleave_canary_checker_baseline_v2_20260824.json"
BASELINE_BYTES = 86235
BASELINE_SHA256 = "3e7780760e2b046125b927540ce18229fe7777bb848a641c94256c8ffe8257b8"
BASELINE_SELF_SHA256 = "60f0806a4fe45af33448c6705aeae3e23a8243ade6d376b40979f1f0ecba6126"


CONFIG = {
    2: {
        "receipt": "ci/pent159n_p2_v10_artifacts_32652710118/d972_pent_interleave_canary_p2_receipt_v10_20260824.json",
        "receipt_bytes": 214729,
        "receipt_sha256": "79fc3b392f6e9c514c469c92e230c60d244472a15c252ccc482666943faf387e",
        "receipt_schema": "d972-pent-interleave-canary-p2/v10",
        "receipt_status": "MEASURED_P2_STAGE_CONTROL_REPAIR_V10",
        "manifest": "search/certs/d972_pent_interleave_canary_p2_manifest_v10_20260824.json",
        "manifest_bytes": 5822,
        "manifest_sha256": "aefdae8fcd3090e728a15cc900a57773353f4e44970bdc65f3995321fa9e9ffd",
        "manifest_schema": "d972-pent-interleave-canary-p2-execution-manifest/v10",
        "run_id": 32652710118,
        "relator_failure_coords_sha256": "5950226121a327d496ebfc908d7dddfb8c447bfc82a6d5c34d2b4b419b17a5b1",
        "instrument": {
            "literal_nonzero": 4,
            "partial_reversal_nonzero": 4,
            "receipt_nonzero": 4,
            "literal_receipt_mismatch_indices": [],
            "partial_reversal_receipt_mismatch_indices": [],
        },
        "survivors": {
            "count": 8,
            "literal_nonzero": 0,
            "partial_reversal_nonzero": 0,
            "receipt_nonzero": 0,
            "literal_receipt_mismatch_indices": [],
            "partial_reversal_receipt_mismatch_indices": [],
        },
        "literal_wrong_order": [128, 64, 96, 64, 0, 896],
        "partial_reversal_wrong_order": [128, 96, 96, 96, 0, 928],
        "first_instrument_mismatch": None,
        "first_survivor_mismatch": None,
        "terminal": "PENT159N_P2_SEMANTIC_STOP__V4_OVERALL_PASS_SUPERSEDED",
    },
    3: {
        "receipt": "ci/pent159n_p3_v2_artifacts_32653488263/d972_pent_interleave_canary_p3_receipt_v2_20260824.json",
        "receipt_bytes": 5203497,
        "receipt_sha256": "51d1bd649182b951fb7bed363f11eb854ad8d4ab824b87b1cc670c90ab253e56",
        "receipt_schema": "d972-pent-interleave-canary-p3/v2",
        "receipt_status": "MEASURED_P3_STAGE_CONTROL_AGGREGATE_V2",
        "manifest": "search/certs/d972_pent_interleave_canary_p3_manifest_v2_20260824.json",
        "manifest_bytes": 7552,
        "manifest_sha256": "536f5b084ff43cb49ee3cb46c605261cd0ed8e62b43e94b3cf4db1ed278496a0",
        "manifest_schema": "d972-pent-interleave-canary-p3-execution-manifest/v2",
        "run_id": 32653488263,
        "relator_failure_coords_sha256": "f7ab190d0b22c9df69ec9afed199d0b5803d8a8699f0297c79abe956fd92fd47",
        "instrument": {
            "literal_nonzero": 18,
            "partial_reversal_nonzero": 24,
            "receipt_nonzero": 24,
            "literal_receipt_mismatch_indices": [3, 6, 14, 17, 22, 25],
            "partial_reversal_receipt_mismatch_indices": [],
        },
        "survivors": {
            "count": 18,
            "literal_nonzero": 0,
            "partial_reversal_nonzero": 12,
            "receipt_nonzero": 12,
            "literal_receipt_mismatch_indices": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14],
            "partial_reversal_receipt_mismatch_indices": [],
        },
        "literal_wrong_order": [2187, 1620, 1944, 1620, 972, 18144],
        "partial_reversal_wrong_order": [2187, 1944, 1944, 1944, 972, 18792],
        "first_instrument_mismatch": {
            "index_zero_based": 3,
            "f_word": [1, 2, -1, -2, -1, -2, 1, 2],
            "literal_nonzero": False,
            "receipt_nonzero": True,
        },
        "first_survivor_mismatch": {
            "index_zero_based": 3,
            "m": 2,
            "f_word": [1, 2, 1, 2, -1, -2, -2, -1],
            "literal_nonzero": False,
            "receipt_nonzero": True,
        },
        "terminal": "PENT159N_P3_SEMANTIC_STOP__A18_NATIVE_BRIDGE_NOT_RELATOR_PRESERVING",
    },
}


EXPECTED_COFACES = (
    ((4,), (5,), (6,)),
    ((2, 4), (3, 5), (6,)),
    ((1, 2), (3,), (5, 6)),
    ((1,), (2, 3), (4, 5)),
    ((1,), (2,), (4,)),
)
COFACE_LABELS = ("phi234", "phi12_3_4", "phi1_23_4", "phi1_2_34", "phi123")
EXPECTED_DPAP_ORDER = ["phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123"]
COUNT_FIELDS = (
    "universe_count",
    "distinct_count",
    "factor_noncommuting_row_count",
    "distinct_and_factor_noncommuting_row_count",
    "residual_noncommuting_row_count",
    "factor_noncommuting_pair_total",
)


def canonical_bytes(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest(obj: object) -> str:
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    actual_bytes = path.stat().st_size
    if actual_bytes != expected_bytes:
        raise RuntimeError(f"BIND_BYTES_MISMATCH:{path}:{actual_bytes}!={expected_bytes}")
    actual_sha256 = sha256_file(path)
    if actual_sha256 != expected_sha256:
        raise RuntimeError(f"BIND_SHA256_MISMATCH:{path}:{actual_sha256}!={expected_sha256}")
    return path.read_bytes()


def load_v1():
    bind_file(V1_PATH, V1_BYTES, V1_SHA256)
    spec = importlib.util.spec_from_file_location("pent_v1_bridge_frozen", V1_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import frozen v1 checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def projection(receipt: dict[str, object]) -> list[int]:
    controls = receipt["destructive_controls"]
    return [
        controls["wrong_order_full_Q2_universe_count"],
        controls["wrong_order_full_Q2_distinct_count"],
        controls["wrong_order_factor_noncommuting_row_count"],
        controls["wrong_order_actual_distinct_and_factor_noncommuting_row_count"],
        controls["wrong_order_full_Q2_noncommuting_count"],
        controls["wrong_order_noncommuting_factor_pair_total"],
    ]


def relation_audit(v1, prime: int) -> dict[str, object]:
    alg4 = v1.TruncatedGroupAlgebra(prime, 6, v1.PB4_RELATORS)
    direct_flags: list[bool] = []
    reversed_flags: list[bool] = []
    first_failure = None
    for slot, (label, images) in enumerate(zip(COFACE_LABELS, EXPECTED_COFACES)):
        direct_images = tuple(alg4.eval_word(word) for word in images)
        reversed_images = tuple(alg4.eval_word(tuple(reversed(word))) for word in images)
        direct_values = [alg4.eval_word(relator, direct_images) for relator in v1.PB3_RELATORS]
        reversed_values = [alg4.eval_word(relator, reversed_images) for relator in v1.PB3_RELATORS]
        direct_flags.append(all(value == alg4.one for value in direct_values))
        reversed_flags.append(all(value == alg4.one for value in reversed_values))
        if first_failure is None:
            for relator_index, value in enumerate(reversed_values):
                if value != alg4.one:
                    coords = alg4.coords(value)
                    first_failure = {
                        "coface_slot_zero_based": slot,
                        "coface_label": label,
                        "source_relator_zero_based": relator_index,
                        "source_relator_word": list(v1.PB3_RELATORS[relator_index]),
                        "reversed_generator_images": [list(reversed(word)) for word in images],
                        "image_identity": False,
                        "image_coords": list(coords),
                        "image_coords_sha256": digest(coords),
                    }
                    break
    return {
        "literal_direct_relator_preservation_by_coface": direct_flags,
        "count_fitting_partial_reversal_relator_preservation_by_coface": reversed_flags,
        "first_partial_reversal_failure": first_failure,
    }


def validate(prime: int, receipt: dict[str, object], manifest: dict[str, object], handoff: dict[str, object]) -> dict[str, object]:
    cfg = CONFIG[prime]
    v1 = load_v1()
    baseline_bytes = bind_file(BASELINE_PATH, BASELINE_BYTES, BASELINE_SHA256)
    baseline = json.loads(baseline_bytes)
    baseline_self = digest({key: value for key, value in baseline.items() if key != "self_digest_sha256"})
    audit = relation_audit(v1, prime)
    first_relator = audit["first_partial_reversal_failure"]
    checks: list[dict[str, object]] = []
    failures: list[str] = []

    add_check(checks, failures, "RECEIPT_SCHEMA_STATUS", receipt.get("schema") == cfg["receipt_schema"] and receipt.get("status") == cfg["receipt_status"], {"schema": receipt.get("schema"), "status": receipt.get("status")})
    add_check(checks, failures, "MANIFEST_SCHEMA_STATUS", manifest.get("schema") == cfg["manifest_schema"] and manifest.get("status") == "DISPATCH_READY_NOT_RUN", {"schema": manifest.get("schema"), "status": manifest.get("status")})
    add_check(checks, failures, "FROZEN_BASELINE_SELF_BIND", baseline.get("self_digest_sha256") == baseline_self == BASELINE_SELF_SHA256, baseline_self)
    source_q3 = receipt["quotients"]["Q3"]["source_presentation"]
    source_q4 = receipt["quotients"]["Q4"]["source_presentation"]
    add_check(checks, failures, "SOURCE_PRESENTATIONS_EXACT", source_q3.get("relations") == [list(row) for row in v1.PB3_RELATORS] and source_q4.get("relations") == [list(row) for row in v1.PB4_RELATORS] and source_q3.get("faithful_artin_replay") is True and source_q4.get("faithful_artin_replay") is True, {"PB3_relation_count": source_q3.get("relation_count"), "PB4_relation_count": source_q4.get("relation_count")})
    marked = receipt["marked_maps"]
    add_check(checks, failures, "PRINTED_A18_COFACE_TABLE_EXACT", marked.get("coface_table") == [[list(word) for word in images] for images in EXPECTED_COFACES] and marked.get("coface_table_sha256") == digest([[list(word) for word in images] for images in EXPECTED_COFACES]), {"coface_table_sha256": marked.get("coface_table_sha256")})
    add_check(checks, failures, "LITERAL_A18_MARKED_HOMOMORPHISMS", audit["literal_direct_relator_preservation_by_coface"] == [True] * 5, audit["literal_direct_relator_preservation_by_coface"])
    add_check(checks, failures, "COUNT_FITTING_PARTIAL_REVERSAL_MARKED_HOMOMORPHISMS", audit["count_fitting_partial_reversal_relator_preservation_by_coface"] == [True] * 5, {"flags": audit["count_fitting_partial_reversal_relator_preservation_by_coface"], "first_failure": first_relator})
    add_check(checks, failures, "FIRST_RELATOR_FAILURE_DIGEST", first_relator is not None and first_relator["coface_label"] == "phi12_3_4" and first_relator["source_relator_zero_based"] == 0 and first_relator["image_coords_sha256"] == cfg["relator_failure_coords_sha256"], first_relator)

    corrections = receipt["frozen_corrections"]
    add_check(checks, failures, "LITERAL_DPAP_ORDER", corrections.get("dpap_definition") == "RHS^-1 * LHS" and corrections.get("dpap_paper_factor_order") == EXPECTED_DPAP_ORDER, {"definition": corrections.get("dpap_definition"), "factor_order": corrections.get("dpap_paper_factor_order")})
    original_w2 = corrections.get("original_W2", {})
    add_check(checks, failures, "ORIGINAL_W2_REJECTED", original_w2.get("status") == v1.ORIGINAL_W2_TOKEN and original_w2.get("executed_as_class3") is False, original_w2)
    raw_lie = corrections.get("raw_lie", {})
    add_check(checks, failures, "RAW_LIE_CALIBRATION_ONLY", raw_lie.get("status") == v1.RAW_TOKEN and raw_lie.get("imported_as_finite_survival_evidence") is False, raw_lie)
    expected_orders = [prime**7, prime**9, prime**26]
    receipt_orders = [int(receipt["quotients"][name]["order_decimal"]) for name in ("Q2", "Q3", "Q4")]
    add_check(checks, failures, "EXACT_ZASSENHAUS_QUOTIENT_ORDERS", receipt_orders == expected_orders, {"receipt": receipt_orders, "independent_theorem": expected_orders})

    baseline_prime = baseline["prime_semantics"][str(prime)]
    inst = cfg["instrument"]
    survivors = cfg["survivors"]
    add_check(checks, failures, "FROZEN_LITERAL_INSTRUMENT_BASELINE", baseline_prime["instrument"]["nonidentity_count"] == inst["literal_nonzero"], {"baseline": baseline_prime["instrument"]["nonidentity_count"], "sealed_replay": inst["literal_nonzero"]})
    add_check(checks, failures, "FROZEN_LITERAL_ACTUAL_CHARMING_BASELINE", baseline_prime["actual_charming_onto"]["nonidentity_defect_count"] == survivors["literal_nonzero"], {"baseline": baseline_prime["actual_charming_onto"]["nonidentity_defect_count"], "sealed_replay": survivors["literal_nonzero"]})
    add_check(checks, failures, "RECEIPT_INSTRUMENT_VS_LITERAL_A18", receipt["commutator_instrument"]["nonzero_count"] == inst["literal_nonzero"], {"receipt": receipt["commutator_instrument"]["nonzero_count"], "literal": inst["literal_nonzero"], "mismatch_indices_zero_based": inst["literal_receipt_mismatch_indices"], "first": cfg["first_instrument_mismatch"]})
    add_check(checks, failures, "RECEIPT_SURVIVORS_VS_LITERAL_A18", receipt["actual_charming_onto_gate"]["surviving_count"] == survivors["count"] and receipt["actual_charming_onto_gate"]["nonzero_survivor_count"] == survivors["literal_nonzero"], {"receipt_survivors": receipt["actual_charming_onto_gate"]["surviving_count"], "receipt_nonzero": receipt["actual_charming_onto_gate"]["nonzero_survivor_count"], "literal_nonzero": survivors["literal_nonzero"], "mismatch_indices_zero_based": survivors["literal_receipt_mismatch_indices"], "first": cfg["first_survivor_mismatch"]})
    receipt_projection = projection(receipt)
    add_check(checks, failures, "RECEIPT_WRONG_ORDER_VS_LITERAL_A18", receipt_projection == cfg["literal_wrong_order"], {"fields": COUNT_FIELDS, "receipt": receipt_projection, "literal": cfg["literal_wrong_order"]})
    add_check(checks, failures, "RECEIPT_COUNTS_MATCH_INVALID_PARTIAL_REVERSAL", receipt_projection == cfg["partial_reversal_wrong_order"] and receipt["commutator_instrument"]["nonzero_count"] == inst["partial_reversal_nonzero"] and receipt["actual_charming_onto_gate"]["nonzero_survivor_count"] == survivors["partial_reversal_nonzero"], {"wrong_order": cfg["partial_reversal_wrong_order"], "instrument_nonzero": inst["partial_reversal_nonzero"], "survivor_nonzero": survivors["partial_reversal_nonzero"], "semantic_use_forbidden": True})

    post = manifest.get("post_run_routing", {})
    routing = receipt.get("execution_routing_addendum_159o", {})
    add_check(checks, failures, "PRIME_LOCAL_NO_K2_ROUTING", routing.get("automatic_K2_naming_forbidden") is True and post.get("automatic_K2_naming") is False and (post.get("no_universal_prime_inference") is True or post.get("no_p2_or_p3_to_all_class3_prime_inference") is True), {"receipt": routing, "manifest": post})
    deferred = receipt.get("deferred", {})
    add_check(checks, failures, "ROW36_ISOLATION_CLAIM_COVER_DEFERRED", all(str(deferred.get(key, "")).startswith(("NOT_IN_", "ROUTE_")) for key in ("K1_intersection_isolation_diamond", "claim_cover_pent_canary_2", "p_specific_M_containment", "row36_full_fibre")), deferred)

    verdict: dict[str, object] = {
        "schema": f"d972-pent-interleave-canary-p{prime}-semantic-bridge-crosscheck/" + ("v5" if prime == 2 else "v1"),
        "date": "2026-08-24",
        "author_role": "independent Luna checker",
        "crosscheck_status": "STOP",
        "terminal_token": cfg["terminal"],
        "first_mismatch": {
            "id": "REVERSED_A18_PHI12_3_4_RELATOR_1_NONIDENTITY",
            "required_equality": "phi12_3_4(PB3 relator #1) = 1",
            "observed": first_relator,
        },
        "handoff": handoff,
        "bound_lineage": {
            "checker_v1": {"path": V1_PATH.relative_to(ROOT).as_posix(), "bytes": V1_BYTES, "sha256": V1_SHA256},
            "pre_receipt_baseline_v2": {"path": BASELINE_PATH.relative_to(ROOT).as_posix(), "bytes": BASELINE_BYTES, "sha256": BASELINE_SHA256, "self_digest_sha256": BASELINE_SELF_SHA256},
        },
        "firewall": {
            "bound_before_parse": True,
            "producer_source_or_helper_opened_or_imported": False,
            "producer_overlay_prereg_effective_source_report_or_run_log_opened": False,
            "git_or_GHA_or_es7ops_used": False,
        },
        "bridge_adjudication": {
            "accepted_literal_bridge": "identity on the frozen marked Artin presentations; printed A.18 words; native multiplication; literal residual order",
            "accepted_literal_relator_flags": audit["literal_direct_relator_preservation_by_coface"],
            "rejected_count_fitting_operation": "reverse only multi-letter A.18 generator images while retaining source relators, native multiplication, and residual order",
            "rejected_partial_reversal_relator_flags": audit["count_fitting_partial_reversal_relator_preservation_by_coface"],
            "consistent_anti_isomorphism_note": "A single bijective anti-isomorphism applied to source words, all five cofaces, multiplication, and both residuals preserves identity, equality, and commutation predicates; it therefore cannot change the literal aggregate counts into the receipt aggregates.",
        },
        "sealed_bounded_jennings_replay": {
            "method": "completed pure-Python degree<4 truncated group-algebra replay; no producer helper shared",
            "literal_instrument": inst,
            "literal_actual_charming_onto_survivors": survivors,
            "count_field_order": COUNT_FIELDS,
            "literal_wrong_order": cfg["literal_wrong_order"],
            "invalid_partial_reversal_wrong_order": cfg["partial_reversal_wrong_order"],
            "receipt_wrong_order": receipt_projection,
        },
        "checks": checks,
        "failures": failures,
        "scope": {
            "prime": prime,
            "no_mode_promotion": True,
            "no_K2_naming": True,
            "no_all_prime_inference": True,
            "row36_full_fibre_crosschecked": False,
            "isolation_diamond_crosschecked": False,
            "claim_cover_crosschecked": False,
        },
        "supplementary_non_load_bearing": {
            "dense_receipt_pc_Q4_generic_relation_calibration": {"cap_seconds": 300, "outcome": "TIMEOUT_NO_OUTPUT", "first_mismatch": False},
            "dense_receipt_pc_Q4_single_witness": {"cap_seconds": 120, "outcome": "TIMEOUT_NO_OUTPUT", "first_mismatch": False},
            "adjudication": "not used for the STOP; the marked-relator failure precedes these runtime caps",
        } if prime == 3 else {"adjudication": "not applicable to this p=2 correction"},
    }
    if prime == 2:
        verdict["p2_v4_supersession"] = {
            "superseded_scope": "overall PASS and promotion token only",
            "preserved_scope": "convention-invariant core: commutator instrument 4/8 nonidentity; actual charming+onto subset 0/8 nonidentity",
            "reason": "v4 used a partial product reversal that fails the frozen PB3 relators and changes the mandatory same-mutant aggregate",
            "prior_checker": {"path": "crosscheck/check_d972_pent_interleave_canary_replay_v4.py", "bytes": 35993, "sha256": "daabb2b9ea1e2a93ff74e799738caf813deeb6ebb952ea41bdb840357352745d"},
            "prior_verdict": {"path": "crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v4_20260824.json", "bytes": 13823, "sha256": "4084f454e747af4438274915ad5ba837739206aca138499b84bf4c8a69ad0d50"},
            "prior_report": {"path": "sol/luna_reply_159n_pent_canaries_checker_p2_v4.md", "bytes": 7629, "sha256": "e9624941652dfa5b156f66bac5524e57816ca5952e3fcf27cbc2dd7cae6e7d77"},
        }
    verdict["self_digest_sha256"] = digest(verdict)
    return verdict


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, choices=(2, 3), required=True)
    parser.add_argument("--receipt", type=pathlib.Path)
    parser.add_argument("--manifest", type=pathlib.Path)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    cfg = CONFIG[args.prime]
    receipt_path = args.receipt or ROOT / cfg["receipt"]
    manifest_path = args.manifest or ROOT / cfg["manifest"]
    started = time.perf_counter()

    # The immutable pair is fully bound before either JSON document is parsed.
    receipt_bytes = bind_file(receipt_path, cfg["receipt_bytes"], cfg["receipt_sha256"])
    manifest_bytes = bind_file(manifest_path, cfg["manifest_bytes"], cfg["manifest_sha256"])
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    handoff = {
        "run_id": cfg["run_id"],
        "receipt_path": pathlib.Path(cfg["receipt"]).as_posix(),
        "receipt_bytes": cfg["receipt_bytes"],
        "receipt_sha256": cfg["receipt_sha256"],
        "manifest_path": pathlib.Path(cfg["manifest"]).as_posix(),
        "manifest_bytes": cfg["manifest_bytes"],
        "manifest_sha256": cfg["manifest_sha256"],
    }
    verdict = validate(args.prime, receipt, manifest, handoff)
    payload = canonical_bytes(verdict) + b"\n"
    if args.verdict_out.exists():
        raise RuntimeError(f"REFUSE_TO_OVERWRITE_VERDICT:{args.verdict_out}")
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    args.verdict_out.write_bytes(payload)
    print(json.dumps({
        "bytes": len(payload),
        "first_mismatch": verdict["first_mismatch"]["id"],
        "runtime_seconds": round(time.perf_counter() - started, 6),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "status": verdict["terminal_token"],
        "verdict": str(args.verdict_out),
    }, sort_keys=True))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
