#!/usr/bin/env python3
"""Corrected independent row-36 bridge contract.

This is an adjudication-only refinement of the frozen v1 structural baseline.
It preserves every reconstructed group, quotient, fibre, and predicate contract,
but withdraws the v1 requirement that the identity-kernel representative equal
the archived row-36 word.  A producer may choose any deterministic base lift.
What remains mandatory is an embedded, manifest-bound section derivation
certificate that lets an independent checker reproduce every chosen word.

No row-36 producer output is opened by this pre-receipt contract generator.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
V1_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v1.py"
V1_CHECKER_BYTES = 30290
V1_CHECKER_SHA256 = "ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b"

CERTIFICATE_SCHEMA = "d972-row36-section-derivation-certificate/v1"
CERTIFICATE_MODES = (
    "explicit_finite_section",
    "collector_normal_form",
    "deterministic_algorithm",
)
COMMON_CERTIFICATE_FIELDS = (
    "schema",
    "mode",
    "deterministic_base_lift_signed_word",
    "base_lift_declared_joint_image",
    "section_domain_roster_sha256",
    "canonical_word_roster_sha256",
    "canonical_word_derivation_rule",
)
MODE_CERTIFICATE_FIELDS = {
    "explicit_finite_section": (
        "section_table_in_canonical_domain_order",
        "section_table_order_rule",
        "section_table_sha256",
    ),
    "collector_normal_form": (
        "section_basis_order",
        "section_generators_with_signed_F2_preimage_words",
        "row_section_coordinates",
    ),
    "deterministic_algorithm": (
        "algorithm_id",
        "algorithm_parameters",
        "generator_alphabet_order",
        "tie_break_rule",
    ),
}
MANIFEST_BINDING_FIELDS = (
    "schema",
    "receipt_canonical_json_bytes",
    "receipt_canonical_json_sha256",
)


def canonical_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    payload = path.read_bytes()
    actual_sha = hashlib.sha256(payload).hexdigest()
    if len(payload) != expected_bytes or actual_sha != expected_sha256:
        raise RuntimeError(
            f"BIND_MISMATCH:{path}:expected={expected_bytes}/{expected_sha256}:"
            f"actual={len(payload)}/{actual_sha}"
        )
    return payload


def load_v1_contract_checker():
    bind_file(V1_CHECKER_PATH, V1_CHECKER_BYTES, V1_CHECKER_SHA256)
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("row36_contract_v1_adjudicated_input", V1_CHECKER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("V1_CONTRACT_CHECKER_IMPORT_FAILED")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def valid_signed_word(value: object) -> bool:
    if not isinstance(value, list) or any(not isinstance(x, int) or abs(x) not in (1, 2) for x in value):
        return False
    reduced: list[int] = []
    for letter in value:
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    return reduced == value


def assess_section_certificate(receipt: dict[str, object], manifest: dict[str, object]) -> dict[str, object]:
    """Check the frozen envelope; semantic section replay belongs to the receipt checker."""

    kernel = receipt.get("marked_joint_kernel", {})
    certificate = kernel.get("section_derivation_certificate") if isinstance(kernel, dict) else None
    binding = manifest.get("section_derivation_certificate_binding")
    observed_certificate_fields = sorted(certificate.keys()) if isinstance(certificate, dict) else []
    observed_binding_fields = sorted(binding.keys()) if isinstance(binding, dict) else []
    mode = certificate.get("mode") if isinstance(certificate, dict) else None
    required_mode_fields = MODE_CERTIFICATE_FIELDS.get(mode, ())
    missing_common = sorted(set(COMMON_CERTIFICATE_FIELDS) - set(observed_certificate_fields))
    missing_mode = sorted(set(required_mode_fields) - set(observed_certificate_fields))
    missing_binding = sorted(set(MANIFEST_BINDING_FIELDS) - set(observed_binding_fields))

    certificate_payload = canonical_bytes(certificate) if isinstance(certificate, dict) else b""
    binding_ok = (
        isinstance(binding, dict)
        and binding.get("schema") == CERTIFICATE_SCHEMA
        and binding.get("receipt_canonical_json_bytes") == len(certificate_payload)
        and binding.get("receipt_canonical_json_sha256") == hashlib.sha256(certificate_payload).hexdigest()
    )
    schema_ok = isinstance(certificate, dict) and certificate.get("schema") == CERTIFICATE_SCHEMA
    mode_ok = mode in CERTIFICATE_MODES
    base_lift_ok = isinstance(certificate, dict) and valid_signed_word(
        certificate.get("deterministic_base_lift_signed_word")
    )
    envelope_ok = (
        schema_ok
        and mode_ok
        and not missing_common
        and not missing_mode
        and not missing_binding
        and base_lift_ok
        and binding_ok
    )
    return {
        "present_and_manifest_bound": envelope_ok,
        "certificate_schema": CERTIFICATE_SCHEMA,
        "accepted_modes": list(CERTIFICATE_MODES),
        "mode": mode,
        "required_common_fields": list(COMMON_CERTIFICATE_FIELDS),
        "required_mode_fields": list(required_mode_fields),
        "required_manifest_binding_fields": list(MANIFEST_BINDING_FIELDS),
        "observed_certificate_fields": observed_certificate_fields,
        "observed_manifest_binding_fields": observed_binding_fields,
        "missing_common_fields": missing_common,
        "missing_mode_fields": missing_mode,
        "missing_manifest_binding_fields": missing_binding,
        "schema_ok": schema_ok,
        "mode_ok": mode_ok,
        "base_lift_is_freely_reduced_signed_F2_word": base_lift_ok,
        "binding_ok": binding_ok,
        "semantic_replay_required_after_envelope": [
            "independently reproduce every canonical word from the declared section certificate",
            "independently evaluate the declared base lift and every derived word in G36, PSL(2,8), and Q2",
            "require the exact frozen row-36 reduction and declared joint coordinates",
            "require one unchanged word for all predicates, five cofaces, and Dpap",
            "require the base-lift bridge to the archived representative to lie in H2, or replay the equivalent quotient/coface identities directly",
        ],
        "non_requirement": "the deterministic base lift need not equal the archived 20-letter row-36 word",
    }


def certificate_selftests() -> list[dict[str, object]]:
    base = {
        "schema": CERTIFICATE_SCHEMA,
        "mode": "explicit_finite_section",
        "deterministic_base_lift_signed_word": [1, 2],
        "base_lift_declared_joint_image": {"diagnostic": "selftest"},
        "section_domain_roster_sha256": "0" * 64,
        "canonical_word_roster_sha256": "1" * 64,
        "canonical_word_derivation_rule": "explicit finite lookup in canonical domain order",
        "section_table_in_canonical_domain_order": [],
        "section_table_order_rule": "selftest order",
        "section_table_sha256": hashlib.sha256(b"[]").hexdigest(),
    }
    payload = canonical_bytes(base)
    manifest = {
        "section_derivation_certificate_binding": {
            "schema": CERTIFICATE_SCHEMA,
            "receipt_canonical_json_bytes": len(payload),
            "receipt_canonical_json_sha256": hashlib.sha256(payload).hexdigest(),
        }
    }
    receipt = {"marked_joint_kernel": {"section_derivation_certificate": base}}
    accepted = assess_section_certificate(receipt, manifest)["present_and_manifest_bound"]
    missing = assess_section_certificate({"marked_joint_kernel": {}}, {})["present_and_manifest_bound"]
    mutated_manifest = json.loads(json.dumps(manifest))
    mutated_manifest["section_derivation_certificate_binding"]["receipt_canonical_json_sha256"] = "f" * 64
    digest_mutant = assess_section_certificate(receipt, mutated_manifest)["present_and_manifest_bound"]
    archived_word_equality_not_tested = base["deterministic_base_lift_signed_word"] != [-2, -2, -1, -1]
    if not accepted or missing or digest_mutant or not archived_word_equality_not_tested:
        raise RuntimeError("SECTION_CERTIFICATE_SELFTEST_FAILED")
    return [
        {"id": "VALID_EXPLICIT_FINITE_SECTION_ENVELOPE", "status": "PASS_ACCEPTED"},
        {"id": "MISSING_SECTION_CERTIFICATE", "status": "PASS_REJECTED"},
        {"id": "MUTATED_SECTION_CERTIFICATE_BINDING", "status": "PASS_REJECTED"},
        {"id": "ARBITRARY_DECLARED_BASE_LIFT", "status": "PASS_ACCEPTED"},
    ]


def build_contract() -> dict[str, object]:
    v1 = load_v1_contract_checker()
    contract = v1.build_contract()
    if contract.get("schema") != "d972-row36-pent-bridge-independent-contract/v1":
        raise RuntimeError("V1_BASELINE_SCHEMA_DRIFT")
    if contract["prime_contracts"]["2"]["raw_row_count"] != 64:
        raise RuntimeError("P2_BASELINE_DRIFT")
    if contract["prime_contracts"]["3"]["raw_row_count"] != 34992:
        raise RuntimeError("P3_BASELINE_DRIFT")

    contract.pop("self_digest_sha256", None)
    contract["schema"] = "d972-row36-pent-bridge-independent-contract/v2"
    contract["status"] = "CORRECTED_BASELINE_FROZEN_AT_REPAIRED_P2_RECEIPT_FIREWALL"
    contract["terminal_token"] = "ROW36_BRIDGE_CHECKER_BASELINE_V2_FROZEN__P2_SECTION_CERT_RECEIPT_MANIFEST_TUPLE_REQUIRED"
    contract["lineage"] = {
        "supersedes_canonicality_clause_only": "d972-row36-pent-bridge-independent-contract/v1",
        "v1_checker_path": str(V1_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"),
        "v1_checker_bytes": V1_CHECKER_BYTES,
        "v1_checker_sha256": V1_CHECKER_SHA256,
        "unchanged_math": "all group, quotient, row-fibre, predicate, A18, Dpap, isolation, and scope contracts",
    }
    contract["adjudication"] = {
        "withdrawn_requirement": "identity-kernel canonical word equals the archived 20-letter row-36 word",
        "reason": "section 5.2 requires a deterministic canonical signed word and exact reduction, not that specific section",
        "accepted_base_lift": "any explicitly declared deterministic signed F2 base lift satisfying independent image/reduction/bridge replay",
        "retained_fail_closed_boundary": "a manifest-bound derivation certificate must independently reproduce the complete finite section before CLAIM-COVER closes",
    }
    contract["canonicalization"]["canonical_source_word"] = (
        "an independently reproducible deterministic section from each frozen joint coordinate to one freely reduced signed F2 word; "
        "the declared base lift is arbitrary and need not equal the archived row-36 word"
    )
    contract["canonicalization"]["base_lift_freedom"] = (
        "accept any explicitly declared deterministic base lift after independent joint-image, exact-reduction, and H2/coface bridge replay"
    )
    contract["canonicalization"]["section_derivation_certificate"] = {
        "schema": CERTIFICATE_SCHEMA,
        "common_fields": list(COMMON_CERTIFICATE_FIELDS),
        "accepted_modes_and_fields": {key: list(value) for key, value in MODE_CERTIFICATE_FIELDS.items()},
        "manifest_binding_fields": list(MANIFEST_BINDING_FIELDS),
        "embedded_location": "receipt.marked_joint_kernel.section_derivation_certificate",
        "binding_location": "manifest.section_derivation_certificate_binding",
    }

    materialize = contract["required_receipt_manifest_contract"]["receipt_must_materialize"]
    materialize[:] = [
        (
            "manifest-bound deterministic finite-section derivation certificate with an arbitrary explicit base lift, "
            "plus all mode-specific data needed to reproduce every canonical word"
            if item == "joint kernel pc basis/order with signed F2 preimage word for every pc generator"
            else item
        )
        for item in materialize
    ]
    manifest_bind = contract["required_receipt_manifest_contract"]["manifest_must_bind"]
    manifest_bind[:] = [
        (
            "the embedded section derivation certificate by canonical JSON byte count and SHA-256"
            if item == "collector/presentation and canonical word derivation"
            else item
        )
        for item in manifest_bind
    ]
    contract["destructive_suite"]["section_certificate_selftests"] = certificate_selftests()
    contract["checks"].append(
        {
            "id": "BASE_LIFT_SECTION_ADJUDICATION",
            "status": "PASS",
            "detail": {
                "archived_word_equality_required": False,
                "section_derivation_certificate_required": True,
                "accepted_modes": list(CERTIFICATE_MODES),
            },
        }
    )
    contract["first_missing_datum"] = (
        "P2_IMMUTABLE_ROW36_SECTION_DERIVATION_CERTIFICATE_RECEIPT_AND_EXECUTION_MANIFEST_TUPLE"
    )
    contract["firewall"]["next_authorized_handoff"] = (
        "repaired p2 immutable receipt path/bytes/SHA256 plus manifest path/bytes/SHA256 only"
    )
    contract["self_digest_sha256"] = digest(contract)
    return contract


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    contract = build_contract()
    payload = canonical_bytes(contract) + b"\n"
    args.baseline_out.parent.mkdir(parents=True, exist_ok=True)
    args.baseline_out.write_bytes(payload)
    print(
        json.dumps(
            {
                "status": contract["status"],
                "terminal_token": contract["terminal_token"],
                "first_missing_datum": contract["first_missing_datum"],
                "p2_rows": contract["prime_contracts"]["2"]["raw_row_count"],
                "p3_rows": contract["prime_contracts"]["3"]["raw_row_count"],
                "baseline_path": str(args.baseline_out),
                "baseline_bytes": len(payload),
                "baseline_sha256": hashlib.sha256(payload).hexdigest(),
                "self_digest_sha256": contract["self_digest_sha256"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
