#!/usr/bin/env python3
"""Adjudication-corrected p2 row-36 checker for the immutable v5 tuple.

The mathematical replay is the already frozen independent v1 replay.  This
wrapper binds that implementation and all of its inputs before parsing, removes
only the overstrong archived-word equality condition, independently audits the
v5 base-lift bridge, and applies the corrected v2 finite-section certificate
contract.  Producer source/helper/prereg/report/log files remain outside the
input surface.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import sys
import time


ROOT = pathlib.Path(__file__).resolve().parents[1]

RECEIPT_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_receipt_v5_20260824.json"
RECEIPT_BYTES = 218337
RECEIPT_SHA256 = "a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1"
MANIFEST_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_manifest_v5_20260824.json"
MANIFEST_BYTES = 5213
MANIFEST_SHA256 = "e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216"
RUN_ID = 32666403445

LEGACY_P2_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_p2_v1.py"
LEGACY_P2_CHECKER_BYTES = 41912
LEGACY_P2_CHECKER_SHA256 = "90826e8246bf74508fceffe05c0a7bfa6733fcbecf670422aa09560a2395757d"
V1_CONTRACT_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v1.py"
V1_CONTRACT_CHECKER_BYTES = 30290
V1_CONTRACT_CHECKER_SHA256 = "ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b"
V1_BASELINE_PATH = ROOT / "crosscheck" / "d972_row36_bridge_baseline_v1_20260824.json"
V1_BASELINE_BYTES = 14624
V1_BASELINE_SHA256 = "5ba6067d3ea9899c582dc1842636599505fa4aadee966d4d9c4e7b13e21785a1"
V2_CONTRACT_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v2.py"
V2_CONTRACT_CHECKER_BYTES = 14787
V2_CONTRACT_CHECKER_SHA256 = "e23d78a6d359b6608bcaff563408164976d3f8b45296378e17415c049c0be196"
V2_BASELINE_PATH = ROOT / "crosscheck" / "d972_row36_bridge_baseline_v2_20260824.json"
V2_BASELINE_BYTES = 17339
V2_BASELINE_SHA256 = "9d0ad21560b046fd5cd1c9687c8db0904b87683f066c0c15e19ec24d0bfb4051"
V2_BASELINE_SELF_SHA256 = "3c941bd7c7e13114cb95320bc3f6e54b7045f36adbfbd45b35c105b9124d95ba"
ENGINE_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
ENGINE_BYTES = 50135
ENGINE_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"


def canonical_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    payload = path.read_bytes()
    actual_sha = hashlib.sha256(payload).hexdigest()
    if len(payload) != expected_bytes:
        raise RuntimeError(f"BIND_BYTES_MISMATCH:{path}:{len(payload)}!={expected_bytes}")
    if actual_sha != expected_sha256:
        raise RuntimeError(f"BIND_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256}")
    return payload


def load_bound_module(path: pathlib.Path, name: str):
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"MODULE_LOAD_FAILED:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def independently_audit_base_lift_bridge(engine, contract_v1, receipt: dict[str, object]) -> dict[str, object]:
    rows = receipt["predicate_ledger"]["complete_rows"]
    candidate = tuple(rows[0]["canonical_signed_source_word"])
    archived = tuple(contract_v1.ROW36[2])
    alg2 = engine.TruncatedGroupAlgebra(2, 2, ())
    alg4 = engine.TruncatedGroupAlgebra(2, 6, engine.PB4_RELATORS)

    candidate_images = {
        "G36": contract_v1.triple_eval(candidate, 36),
        "G9": contract_v1.triple_eval(candidate, 9),
        "PSL": contract_v1.matrix_eval(candidate),
        "Q2": alg2.eval_word(candidate),
    }
    archived_images = {
        "G36": contract_v1.triple_eval(archived, 36),
        "G9": contract_v1.triple_eval(archived, 9),
        "PSL": contract_v1.matrix_eval(archived),
        "Q2": alg2.eval_word(archived),
    }
    same_images = {key: candidate_images[key] == archived_images[key] for key in candidate_images}

    candidate_literal, _, candidate_factors = legacy_dpap_values(engine, alg4, candidate)
    archived_literal, _, archived_factors = legacy_dpap_values(engine, alg4, archived)
    same_cofaces = [left == right for left, right in zip(candidate_factors, archived_factors)]
    same_literal_dpap = candidate_literal == archived_literal
    reduction_key = receipt["frozen_target"]["target_key"]
    exact_reduction = (
        candidate_images["G9"] == archived_images["G9"]
        and candidate_images["PSL"] == contract_v1.MATRIX_ONE
        and reduction_key == contract_v1.ROW36[1]
    )
    return {
        "candidate_word": list(candidate),
        "candidate_word_length": len(candidate),
        "archived_word_length": len(archived),
        "equality_to_archived_word_required": False,
        "same_marked_images": same_images,
        "quotient_from_archived_lies_in_H2_by_equal_K1_and_D4_2_images": all(same_images.values()),
        "same_five_Q4_2_coface_values": same_cofaces,
        "same_literal_Q4_2_Dpap": same_literal_dpap,
        "exact_row36_reduction": exact_reduction,
        "accepted": all(same_images.values()) and all(same_cofaces) and same_literal_dpap and exact_reduction,
    }


# Assigned after all modules are bound/imported; kept separate so the bridge
# audit cannot accidentally import any producer implementation.
legacy_dpap_values = None


def corrected_verdict(
    legacy,
    contract_v1,
    contract_v2,
    engine,
    receipt: dict[str, object],
    manifest: dict[str, object],
    baseline_v1: dict[str, object],
    baseline_v2: dict[str, object],
    handoff: dict[str, object],
) -> dict[str, object]:
    global legacy_dpap_values
    legacy_dpap_values = legacy.dpap_values

    replay = legacy.semantic_replay(engine, contract_v1, receipt, baseline_v1)
    old = legacy.validate(receipt, manifest, baseline_v1, replay, handoff)
    section_assessment = contract_v2.assess_section_certificate(receipt, manifest)
    bridge = independently_audit_base_lift_bridge(engine, contract_v1, receipt)

    checks: list[dict[str, object]] = []
    for check in old["checks"]:
        check_id = check["id"]
        if check_id == "IDENTITY_KERNEL_CANONICAL_WORD":
            continue
        if check_id == "BASELINE_BOUND":
            checks.append(
                {
                    "id": check_id,
                    "status": "PASS"
                    if baseline_v2.get("schema") == "d972-row36-pent-bridge-independent-contract/v2"
                    and baseline_v2.get("self_digest_sha256") == V2_BASELINE_SELF_SHA256
                    else "FAIL",
                    "detail": {
                        "schema": baseline_v2.get("schema"),
                        "self_digest_sha256": baseline_v2.get("self_digest_sha256"),
                    },
                }
            )
        elif check_id == "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT":
            checks.append(
                {
                    "id": check_id,
                    "status": "PASS" if section_assessment["present_and_manifest_bound"] else "FAIL",
                    "detail": {
                        "legacy_check_id_retained": True,
                        "generalized_meaning": "manifest-bound independently replayable finite-section derivation certificate",
                        "assessment": section_assessment,
                        "contract": baseline_v2["canonicalization"]["canonical_source_word"],
                    },
                }
            )
        else:
            checks.append(check)

    insertion = next(i for i, item in enumerate(checks) if item["id"] == "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT")
    checks.insert(
        insertion,
        {
            "id": "ARBITRARY_DETERMINISTIC_BASE_LIFT_ADJUDICATION",
            "status": "PASS" if bridge["accepted"] else "FAIL",
            "detail": bridge,
        },
    )
    failures = [item["id"] for item in checks if item["status"] != "PASS"]
    first = None
    if failures:
        first_check = next(item for item in checks if item["id"] == failures[0])
        first = {"check_id": first_check["id"], "detail": first_check["detail"]}
    status = "PASS" if not failures else "STOP"

    words = dict(replay["words"])
    first_candidate = words.pop("identity_kernel_receipt_word")
    words.pop("identity_kernel_expected_word", None)
    words.pop("identity_kernel_word_matches_frozen_derivation", None)
    words["first_section_candidate_word"] = first_candidate
    words["archived_word_equality_is_not_a_contract"] = True
    replay = dict(replay)
    replay["words"] = words

    verdict: dict[str, object] = {
        "schema": "d972-row36-pent-bridge-p2-independent-crosscheck/v2",
        "date": "2026-08-24",
        "author_role": "independent Luna row36 checker",
        "crosscheck_status": status,
        "terminal_token": (
            "PENT159O_ROW36_P2_CROSSCHECK_PASS__SCOPED"
            if status == "PASS"
            else "PENT159O_ROW36_P2_CROSSCHECK_STOP__SECTION_DERIVATION_CERTIFICATE_MISSING"
        ),
        "first_mismatch": first,
        "failures": failures,
        "adjudication": {
            "supersedes_verdict": "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v1_20260824.json",
            "withdrawn_check": "IDENTITY_KERNEL_CANONICAL_WORD",
            "withdrawn_reason": "the frozen task requires deterministic canonical words and exact reduction, not equality to the archived representative",
            "v5_30_letter_base_lift_accepted_as_candidate": bridge["accepted"],
            "retained_first_mismatch": "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT",
            "retained_check_generalization": "finite-section derivation certificate under corrected v2 contract",
        },
        "handoff": handoff,
        "bound_lineage": {
            "corrected_contract_checker": {
                "path": str(V2_CONTRACT_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"),
                "bytes": V2_CONTRACT_CHECKER_BYTES,
                "sha256": V2_CONTRACT_CHECKER_SHA256,
            },
            "corrected_baseline": {
                "path": str(V2_BASELINE_PATH.relative_to(ROOT)).replace("\\", "/"),
                "bytes": V2_BASELINE_BYTES,
                "sha256": V2_BASELINE_SHA256,
                "self_digest_sha256": V2_BASELINE_SELF_SHA256,
            },
            "legacy_semantic_replay_checker": {
                "path": str(LEGACY_P2_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"),
                "bytes": LEGACY_P2_CHECKER_BYTES,
                "sha256": LEGACY_P2_CHECKER_SHA256,
            },
            "quotient_engine": {
                "path": str(ENGINE_PATH.relative_to(ROOT)).replace("\\", "/"),
                "bytes": ENGINE_BYTES,
                "sha256": ENGINE_SHA256,
            },
        },
        "firewall": {
            "bound_before_parse": True,
            "producer_source_helper_prereg_effective_source_report_log_worker_result_opened_or_imported": False,
            "other_prime_artifact_opened_or_imported": False,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
            "next_authorized_input": "repaired p2 immutable receipt+manifest path/bytes/SHA256 tuple only",
        },
        "semantic_replay": replay,
        "section_certificate_assessment": section_assessment,
        "checks": checks,
        "scoped_result": {
            "prime": 2,
            "coordinate_roster": "64/64 unique and reducing to row36",
            "available_word_semantics": "64/64 map and predicate replay; 4 actual survivors; 4/4 survivor Dpap identity",
            "v5_base_lift_candidate_accepted": bridge["accepted"],
            "claim_cover_crosschecked": False,
            "reason": "the deterministic finite section is not independently derivable without the manifest-bound section certificate",
        },
        "repair": {
            "new_immutable_receipt_manifest_required": True,
            "embed_certificate_at": "receipt.marked_joint_kernel.section_derivation_certificate",
            "bind_certificate_at": "manifest.section_derivation_certificate_binding",
            "certificate_contract": baseline_v2["canonicalization"]["section_derivation_certificate"],
            "base_lift_may_equal_current_30_letter_W00001": True,
            "base_lift_must_equal_archived_20_letter_word": False,
            "rerun_quotient_canary_required": False,
        },
        "scope": {
            "p2_row_claim_cover_crosschecked": False,
            "p3_row_claim_cover_crosschecked_or_inferred": False,
            "K2_named": False,
            "mode_token_emitted": False,
            "all_prime_inference": False,
            "verified": False,
        },
    }
    verdict["self_digest_sha256"] = digest(verdict)
    return verdict


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=pathlib.Path, default=RECEIPT_PATH)
    parser.add_argument("--manifest", type=pathlib.Path, default=MANIFEST_PATH)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()

    # Author-separation boundary: bind every input before any JSON parse or
    # imported checker execution.
    receipt_bytes = bind_file(args.receipt, RECEIPT_BYTES, RECEIPT_SHA256)
    manifest_bytes = bind_file(args.manifest, MANIFEST_BYTES, MANIFEST_SHA256)
    baseline_v1_bytes = bind_file(V1_BASELINE_PATH, V1_BASELINE_BYTES, V1_BASELINE_SHA256)
    baseline_v2_bytes = bind_file(V2_BASELINE_PATH, V2_BASELINE_BYTES, V2_BASELINE_SHA256)
    bind_file(LEGACY_P2_CHECKER_PATH, LEGACY_P2_CHECKER_BYTES, LEGACY_P2_CHECKER_SHA256)
    bind_file(V1_CONTRACT_CHECKER_PATH, V1_CONTRACT_CHECKER_BYTES, V1_CONTRACT_CHECKER_SHA256)
    bind_file(V2_CONTRACT_CHECKER_PATH, V2_CONTRACT_CHECKER_BYTES, V2_CONTRACT_CHECKER_SHA256)
    bind_file(ENGINE_PATH, ENGINE_BYTES, ENGINE_SHA256)

    legacy = load_bound_module(LEGACY_P2_CHECKER_PATH, "row36_p2_legacy_replay_v1_bound")
    contract_v1 = load_bound_module(V1_CONTRACT_CHECKER_PATH, "row36_contract_v1_bound")
    contract_v2 = load_bound_module(V2_CONTRACT_CHECKER_PATH, "row36_contract_v2_bound")
    engine = load_bound_module(ENGINE_PATH, "pent_quotient_engine_v1_bound")
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    baseline_v1 = json.loads(baseline_v1_bytes)
    baseline_v2 = json.loads(baseline_v2_bytes)

    handoff = {
        "run_id": RUN_ID,
        "receipt_path": str(args.receipt).replace("\\", "/"),
        "receipt_bytes": RECEIPT_BYTES,
        "receipt_sha256": RECEIPT_SHA256,
        "manifest_path": str(args.manifest).replace("\\", "/"),
        "manifest_bytes": MANIFEST_BYTES,
        "manifest_sha256": MANIFEST_SHA256,
    }
    verdict = corrected_verdict(
        legacy,
        contract_v1,
        contract_v2,
        engine,
        receipt,
        manifest,
        baseline_v1,
        baseline_v2,
        handoff,
    )
    runtime = round((time.perf_counter() - started) * 1000)
    payload = canonical_bytes(verdict) + b"\n"
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    args.verdict_out.write_bytes(payload)
    print(
        json.dumps(
            {
                "status": verdict["crosscheck_status"],
                "terminal_token": verdict["terminal_token"],
                "first_mismatch": verdict["first_mismatch"],
                "failures": verdict["failures"],
                "runtime_ms_diagnostic": runtime,
                "verdict_path": str(args.verdict_out),
                "verdict_bytes": len(payload),
                "verdict_sha256": hashlib.sha256(payload).hexdigest(),
                "self_digest_sha256": verdict["self_digest_sha256"],
            },
            sort_keys=True,
        )
    )
    return 0 if verdict["crosscheck_status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
