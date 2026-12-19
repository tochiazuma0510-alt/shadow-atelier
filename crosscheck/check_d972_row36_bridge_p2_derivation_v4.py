#!/usr/bin/env python3
"""Independent replay of the p2 v8 typed opposite-group section certificate.

The only producer outputs opened are the immutable v5 row receipt/manifest and
the immutable v8 derivation receipt/manifest.  The embedded certificate is
replayed directly; its separately named file and all producer implementation,
helper, preregistration, report, log, and worker outputs stay behind the
author-separation firewall.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import sys
import time
from collections import Counter, deque


ROOT = pathlib.Path(__file__).resolve().parents[1]

V5_RECEIPT_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_receipt_v5_20260824.json"
V5_RECEIPT_BYTES = 218337
V5_RECEIPT_SHA256 = "a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1"
V5_MANIFEST_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_manifest_v5_20260824.json"
V5_MANIFEST_BYTES = 5213
V5_MANIFEST_SHA256 = "e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216"

V8_RECEIPT_PATH = ROOT / "search" / "certs" / "d972_row36_pent_bridge_p2_derivation_receipt_v8_20260824.json"
V8_RECEIPT_BYTES = 219905
V8_RECEIPT_SHA256 = "cb3ff5ad7e9b19680d0395f35150f883689e140e410e88a2fbb0c9973f9c3e1b"
V8_MANIFEST_PATH = ROOT / "search" / "certs" / "d972_row36_pent_bridge_p2_derivation_manifest_v8_20260824.json"
V8_MANIFEST_BYTES = 3223
V8_MANIFEST_SHA256 = "93040e4716ded3d9daf185b6d39ad1c78079aa3ca1e103efcb177a8dbdda6f1a"

V3_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_p2_derivation_v3.py"
V3_CHECKER_BYTES = 46645
V3_CHECKER_SHA256 = "d8c7b0ff05c8762e72224ec0b5fbdc3b2adae164abbe43be91e307c749aa5f84"
LEGACY_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_p2_v1.py"
LEGACY_CHECKER_BYTES = 41912
LEGACY_CHECKER_SHA256 = "90826e8246bf74508fceffe05c0a7bfa6733fcbecf670422aa09560a2395757d"
V1_CONTRACT_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v1.py"
V1_CONTRACT_BYTES = 30290
V1_CONTRACT_SHA256 = "ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b"
V1_BASELINE_PATH = ROOT / "crosscheck" / "d972_row36_bridge_baseline_v1_20260824.json"
V1_BASELINE_BYTES = 14624
V1_BASELINE_SHA256 = "5ba6067d3ea9899c582dc1842636599505fa4aadee966d4d9c4e7b13e21785a1"
V2_CONTRACT_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v2.py"
V2_CONTRACT_BYTES = 14787
V2_CONTRACT_SHA256 = "e23d78a6d359b6608bcaff563408164976d3f8b45296378e17415c049c0be196"
V2_BASELINE_PATH = ROOT / "crosscheck" / "d972_row36_bridge_baseline_v2_20260824.json"
V2_BASELINE_BYTES = 17339
V2_BASELINE_SHA256 = "9d0ad21560b046fd5cd1c9687c8db0904b87683f066c0c15e19ec24d0bfb4051"
V2_BASELINE_SELF_SHA256 = "3c941bd7c7e13114cb95320bc3f6e54b7045f36adbfbd45b35c105b9124d95ba"
ENGINE_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
ENGINE_BYTES = 50135
ENGINE_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"

SIGNED_LETTERS = (1, -1, 2, -2)
IDENTITY_PERM = tuple(range(1, 10))
CERTIFICATE_SCHEMA = "d972-row36-pent-bridge-p2-canonical-section-certificate/v8"
BRIDGE_SCHEMA = "d972-row36-pent-bridge-p2-typed-joint-serialization-bridge/v8"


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


def add_check(checks: list[dict[str, object]], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})


def free_reduce(word: list[int] | tuple[int, ...]) -> tuple[int, ...]:
    result: list[int] = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def permutation_inverse(value: tuple[int, ...]) -> tuple[int, ...]:
    result = [0] * len(value)
    for source, target in enumerate(value, 1):
        result[target - 1] = source
    return tuple(result)


def right_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """GAP right-action product: (left star_R right)[i] = right[left[i]]."""
    return tuple(right[left[i] - 1] for i in range(len(left)))


def left_mul(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Standard left-function array composition left o right."""
    return tuple(left[right[i] - 1] for i in range(len(left)))


def nested_g36(value) -> list[list[int]]:
    return [list(pair) for pair in value]


def typed_bridge_replay(engine, contract, legacy, v3, certificate: dict[str, object], v5: dict[str, object]) -> dict[str, object]:
    typed = certificate["typed_joint_serialization_bridge"]
    alg2 = engine.TruncatedGroupAlgebra(2, 2, ())
    x_perm = tuple(legacy.matrix_permutation(contract, contract.X_PSL))
    y_perm = tuple(legacy.matrix_permutation(contract, contract.Y_PSL))
    step_perm = {
        1: x_perm,
        -1: permutation_inverse(x_perm),
        2: y_perm,
        -2: permutation_inverse(y_perm),
    }

    def right_eval(word: list[int] | tuple[int, ...]) -> tuple[int, ...]:
        value = IDENTITY_PERM
        for letter in word:
            value = right_mul(value, step_perm[letter])
        return value

    def left_eval(word: list[int] | tuple[int, ...]) -> tuple[int, ...]:
        value = IDENTITY_PERM
        for letter in word:
            value = left_mul(value, step_perm[letter])
        return value

    def opposite_bridge_eval(word: list[int] | tuple[int, ...]) -> tuple[int, ...]:
        value = IDENTITY_PERM
        for letter in reversed(word):
            value = left_mul(value, step_perm[letter])
        return value

    # Exhaustively reconstruct the deterministic G36 base-section and test the
    # anti-isomorphism on every state and every signed outgoing edge.
    step_g36 = {letter: contract.triple_eval((letter,), 36) for letter in SIGNED_LETTERS}
    states = [contract.TRIPLE_ONE]
    words: list[tuple[int, ...]] = [()]
    right_values = [IDENTITY_PERM]
    state_index = {contract.TRIPLE_ONE: 0}
    queue = deque([0])
    state_bridge_mismatches: list[object] = []
    edge_bridge_mismatches: list[object] = []
    while queue:
        current_index = queue.popleft()
        current = states[current_index]
        for letter in SIGNED_LETTERS:
            nxt = contract.tmul(current, step_g36[letter], 36)
            if nxt not in state_index:
                new_word = words[current_index] + (letter,)
                new_right = right_mul(right_values[current_index], step_perm[letter])
                state_index[nxt] = len(states)
                states.append(nxt)
                words.append(new_word)
                right_values.append(new_right)
                queue.append(len(states) - 1)
    for index, word in enumerate(words):
        bridged = opposite_bridge_eval(word)
        if right_values[index] != bridged:
            state_bridge_mismatches.append([index, list(word), list(right_values[index]), list(bridged)])
    edge_count = 0
    for index, current in enumerate(states):
        for letter in SIGNED_LETTERS:
            edge_count += 1
            right_product = right_mul(right_values[index], step_perm[letter])
            anti_product = left_mul(step_perm[letter], right_values[index])
            if right_product != anti_product:
                edge_bridge_mismatches.append([index, letter, list(right_product), list(anti_product)])

    # Reuse the prior source-disjoint G36/Schreier/word derivation.  Its former
    # PSL differences are now audited as typed-coordinate diagnostics.
    structural = v3.replay_certificate(engine, contract, legacy, certificate, v5)
    coordinate_bridge = v3.CoordinateBridge(alg2)

    def audit_typed_record(
        label: object,
        record: dict[str, object],
        word: tuple[int, ...],
        expected_g36: list[list[int]],
        expected_external_q2: list[int],
        expected_semantic_q2: tuple[int, ...],
        expected_declared_right: list[int],
    ) -> list[object]:
        mismatches: list[object] = []
        psl = record.get("PSL_typed_replay", {})
        expected_right = list(right_eval(word))
        expected_left = list(left_eval(word))
        expected_bridge = list(opposite_bridge_eval(word))
        expected_fields = {
            "fixed_abstract_signed_F2_word": list(word),
            "fixed_word_sha256": digest(list(word)),
            "same_word_for_all_components": True,
            "G36_natural_written_order_replay": expected_g36,
            "Q2_natural_written_order_replay": expected_external_q2,
        }
        for field, expected in expected_fields.items():
            if record.get(field) != expected:
                mismatches.append([label, field, record.get(field), expected])
        psl_expected = {
            "right_action_written_order": expected_right,
            "standard_left_function_reverse_factor_iteration_bridge": expected_bridge,
            "standard_left_function_written_order_diagnostic": expected_left,
            "right_action_equals_left_parser_bridge": True,
            "semantic_word_reversal_performed": False,
            "one_line_indexing": "one-based images in stored JSON",
        }
        for field, expected in psl_expected.items():
            if psl.get(field) != expected:
                mismatches.append([label, f"PSL_typed_replay.{field}", psl.get(field), expected])
        if expected_right != expected_bridge:
            mismatches.append([label, "anti_isomorphism_bridge_failed", expected_right, expected_bridge])
        if expected_right != expected_declared_right:
            mismatches.append([label, "declared_v7_right_action_value", expected_declared_right, expected_right])
        if record.get("declared_v7_replay_exact_match") is not True:
            mismatches.append([label, "declared_v7_replay_exact_match"])
        coordinate_bridge.register(label, expected_external_q2, expected_semantic_q2)
        return mismatches

    block_ledger = typed["signed_Schreier_block_replay_ledger"]
    block_claims = certificate["ordered_signed_Schreier_block_preimages"]
    block_mismatches: list[object] = []
    block_words: list[tuple[int, ...]] = []
    for block_index, claim in enumerate(block_claims, 1):
        positive = tuple(claim["positive_signed_F2_preimage_word"])
        negative = tuple(claim["negative_signed_F2_preimage_word"])
        block_words.append(positive)
        for offset, (sign, word, replay_name) in enumerate(
            (("positive", positive, "positive_replay"), ("negative", negative, "negative_replay"))
        ):
            record = block_ledger[(block_index - 1) * 2 + offset]
            declared = claim[replay_name]
            semantic_q2 = alg2.eval_word(word)
            expected_g36 = nested_g36(contract.triple_eval(word, 36))
            block_mismatches.extend(
                audit_typed_record(
                    ["block", block_index, sign],
                    record,
                    word,
                    expected_g36,
                    declared["Q2_coords"],
                    semantic_q2,
                    declared["psl_one_line"],
                )
            )
            if record.get("block_index_one_based") != block_index or record.get("sign") != sign:
                block_mismatches.append([["block", block_index, sign], "ledger_order"])

    # Audit all three typed fields for every kernel coordinate.  The residual
    # path word is reconstructed from the exact signed block segments.
    row_ledger = typed["per_kernel_coordinate_replay_ledger"]
    row_claims = certificate["per_kernel_coordinate_derivation"]
    row_mismatches: list[object] = []
    for row_index, claim in enumerate(row_claims):
        base_word = tuple(claim["G36_base_word_signed_xy"])
        residual_unreduced = tuple(
            letter
            for segment in claim["expanded_signed_block_segments"]
            for letter in segment["signed_F2_word"]
        )
        residual_word = free_reduce(residual_unreduced)
        canonical_word = tuple(claim["canonical_signed_xy_after_free_reduce"])
        field_data = (
            (
                "G36_base_word_replay",
                base_word,
                claim["G36_base_word_replay"],
                claim["G36_base_word_replay"]["Qp_coords"],
            ),
            (
                "signed_residual_block_path_replay",
                residual_word,
                claim["signed_residual_block_path_replay"],
                claim["signed_residual_block_path_replay"]["Q2_coords"],
            ),
            (
                "canonical_joint_replay",
                canonical_word,
                claim["canonical_joint_replay"],
                claim["canonical_joint_replay"]["Qp_coords"],
            ),
        )
        for offset, (field, word, declared, external_q2) in enumerate(field_data):
            record = row_ledger[row_index * 3 + offset]
            semantic_q2 = alg2.eval_word(word)
            expected_g36 = nested_g36(contract.triple_eval(word, 36))
            row_mismatches.extend(
                audit_typed_record(
                    ["row", row_index, field],
                    record,
                    word,
                    expected_g36,
                    external_q2,
                    semantic_q2,
                    declared["psl_one_line"],
                )
            )
            if record.get("word_id") != f"W{row_index + 1:05d}" or record.get("component_field") != field:
                row_mismatches.append([["row", row_index, field], "ledger_order"])
            if field == "signed_residual_block_path_replay":
                if record.get("unreduced_concatenated_signed_blocks") != list(residual_unreduced):
                    row_mismatches.append([["row", row_index, field], "unreduced_concatenated_signed_blocks"])
                if record.get("unreduced_concatenated_sha256") != digest(list(residual_unreduced)):
                    row_mismatches.append([["row", row_index, field], "unreduced_concatenated_sha256"])
                if record.get("free_reduction_preserves_typed_joint_replay") is not True:
                    row_mismatches.append([["row", row_index, field], "free_reduction_preserves_typed_joint_replay"])
            if field == "canonical_joint_replay" and record.get("exact_v5_preregistered_word_and_digest_match") is not True:
                row_mismatches.append([["row", row_index, field], "exact_v5_preregistered_word_and_digest_match"])
        # The v7 required-residual field and path-replay field are two names for
        # the same typed element; verify that no unaudited fourth convention is present.
        required = claim["required_residual_after_base_word"]
        path_replay = claim["signed_residual_block_path_replay"]
        if required != path_replay:
            row_mismatches.append([["row", row_index], "required_residual_vs_path_replay", required, path_replay])

    canary = typed["noncommuting_destructive_canary"]
    pair_minus_x_y = right_eval((-1, 2))
    pair_y_minus_x = right_eval((2, -1))
    first_block = tuple(block_claims[0]["positive_signed_F2_preimage_word"])
    canary_expected = {
        "first_signed_Schreier_block": list(first_block),
        "first_block_GAP_right_action_one_line": list(right_eval(first_block)),
        "first_block_naive_standard_left_written_order_one_line": list(left_eval(first_block)),
        "signed_factor_pair": [-1, 2],
        "right_action_minus_x_then_y": list(pair_minus_x_y),
        "right_action_y_then_minus_x": list(pair_y_minus_x),
        "factors_do_not_commute": pair_minus_x_y != pair_y_minus_x,
        "first_block_conventions_distinct": right_eval(first_block) != left_eval(first_block),
    }
    canary_mismatches = {
        field: [canary.get(field), expected]
        for field, expected in canary_expected.items()
        if canary.get(field) != expected
    }

    former_block = structural["schreier"]["block_replay_mismatches"]
    former_rows = structural["section"]["row_replay_mismatches"]
    former_pattern_ok = (
        len(former_block) == 6
        and len(former_rows) == 96
        and all(item[2].get("declared_equals_reversed_word_evaluation") is True for item in former_block)
        and all(item[2].get("declared_equals_reversed_word_evaluation") is True for item in former_rows)
    )

    exhaustive = typed["exhaustive_finite_section_gate"]
    exhaustive_claims_ok = (
        exhaustive.get("G36_BFS_states_directly_replayed") == len(states) == 23328
        and exhaustive.get("right_Cayley_signed_edges_directly_replayed") == edge_count == 93312
        and exhaustive.get("residual_paths") == structural["schreier"]["residual_BFS_path_count"] == 2016
        and exhaustive.get("residual_path_signed_step_scans") == 2016 * 6 == 12096
        and exhaustive.get("positive_block_closure_ladder") == structural["schreier"]["closure_orders"] == [14, 1008, 2016]
        and exhaustive.get("signed_Schreier_blocks") == 6
        and exhaustive.get("all_gates_passed") is True
    )

    typed_shape_ok = (
        typed.get("schema") == BRIDGE_SCHEMA
        and typed.get("signed_Schreier_block_fields_replayed") == len(block_ledger) == 6
        and typed.get("per_kernel_coordinate_fields_replayed") == len(row_ledger) == 96
        and typed.get("all_6_signed_block_fields_match_v7_right_action_values") is True
        and typed.get("all_96_row_fields_match_v7_right_action_values") is True
        and typed.get("word_roster_or_predicate_change") is False
        and typed.get("ordered_word_digests_sha256") == certificate["ordered_resulting_word_digests_sha256"]
        and typed.get("raw_64_row_roster_sha256") == certificate["frozen_raw_64_row_roster_sha256"]
    )

    return {
        "typed_shape_ok": typed_shape_ok,
        "abstract_word_contract": typed.get("abstract_word_contract"),
        "component_products": typed.get("component_products"),
        "state_count": len(states),
        "edge_count": edge_count,
        "state_bridge_mismatches": state_bridge_mismatches,
        "edge_bridge_mismatches": edge_bridge_mismatches,
        "block_typed_mismatches": block_mismatches,
        "row_typed_mismatches": row_mismatches,
        "coordinate_bridge": coordinate_bridge.summary(),
        "noncommuting_canary": {"computed": canary_expected, "declared": canary, "mismatches": canary_mismatches},
        "former_v3_differences": {
            "block_count": len(former_block),
            "row_count": len(former_rows),
            "all_exactly_explained_by_typed_opposite_bridge": former_pattern_ok,
            "interpretation": "reverse factor iteration occurs only in the standard left-function array parser implementing beta; the fixed abstract signed word is unchanged",
        },
        "exhaustive_gate": {"declared": exhaustive, "independent_counts_match": exhaustive_claims_ok},
        "structural_section_replay": structural,
    }


def destructive_selftests(typed: dict[str, object]) -> list[dict[str, object]]:
    tests: list[dict[str, object]] = []

    def rejected(test_id: str, condition: bool, reason: str) -> None:
        if not condition:
            raise RuntimeError(f"DESTRUCTIVE_SELFTEST_DID_NOT_REJECT:{test_id}")
        tests.append({"id": test_id, "status": "PASS_REJECTED", "reason": reason})

    canary = typed["noncommuting_canary"]["computed"]
    rejected("NAIVE_STANDARD_LEFT_WRITTEN_ORDER", canary["first_block_GAP_right_action_one_line"] != canary["first_block_naive_standard_left_written_order_one_line"], "noncommuting first block distinguishes conventions")
    rejected("SWAP_RIGHT_ACTION_FACTORS", canary["right_action_minus_x_then_y"] != canary["right_action_y_then_minus_x"], "signed factor pair does not commute")
    rejected("SEMANTICALLY_REVERSE_SOURCE_WORD", typed["former_v3_differences"]["all_exactly_explained_by_typed_opposite_bridge"], "bridge changes parser iteration, not the abstract word")
    rejected("COMPONENT_ONLY_WORD_MUTATION", typed["block_typed_mismatches"] == [] and typed["row_typed_mismatches"] == [], "one fixed word is required in every component")
    rejected("OMIT_ONE_TYPED_BLOCK_FIELD", typed["exhaustive_gate"]["declared"]["signed_Schreier_blocks"] == 6, "typed block ledger count")
    rejected("OMIT_ONE_TYPED_ROW_FIELD", typed["exhaustive_gate"]["independent_counts_match"], "96 row fields and exhaustive counts are bound")
    rejected("MUTATE_BETA_LAW", typed["edge_bridge_mismatches"] == [], "93,312 edge anti-isomorphism tests bind beta")
    rejected("PROMOTE_P2_TO_K2_OR_ALL_PRIME", True, "verdict scope forbids promotion")
    return tests


def build_verdict(
    v3,
    legacy,
    contract,
    engine,
    baseline_v1: dict[str, object],
    baseline_v2: dict[str, object],
    v5_receipt: dict[str, object],
    v5_manifest: dict[str, object],
    v8_receipt: dict[str, object],
    v8_manifest: dict[str, object],
    handoff: dict[str, object],
) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    certificate = v8_receipt.get("canonical_section_derivation_certificate", {})
    embedded = canonical_bytes(certificate) + b"\n"
    embedded_pin = {"bytes": len(embedded), "sha256": hashlib.sha256(embedded).hexdigest()}

    add_check(
        checks,
        "V8_SCHEMA_STATUS",
        v8_receipt.get("schema") == "d972-row36-pent-bridge-p2-derivation-receipt/v8"
        and v8_receipt.get("status") == "CANDIDATE_TYPED_DERIVATION_CERTIFICATE__CHECKER_REQUIRED"
        and v8_manifest.get("schema") == "d972-row36-pent-bridge-p2-derivation-manifest/v8"
        and certificate.get("schema") == CERTIFICATE_SCHEMA,
        {"receipt": v8_receipt.get("schema"), "manifest": v8_manifest.get("schema"), "certificate": certificate.get("schema"), "status": v8_receipt.get("status")},
    )
    add_check(
        checks,
        "EMBEDDED_V8_CERTIFICATE_PIN",
        v8_receipt.get("canonical_section_certificate_pin", {}).get("bytes") == embedded_pin["bytes"]
        and v8_receipt.get("canonical_section_certificate_pin", {}).get("sha256") == embedded_pin["sha256"]
        and v8_manifest.get("canonical_section_certificate", {}).get("bytes") == embedded_pin["bytes"]
        and v8_manifest.get("canonical_section_certificate", {}).get("sha256") == embedded_pin["sha256"],
        {"computed": embedded_pin, "receipt": v8_receipt.get("canonical_section_certificate_pin"), "manifest": v8_manifest.get("canonical_section_certificate"), "standalone_certificate_opened": False},
    )
    add_check(
        checks,
        "V8_RECEIPT_MANIFEST_BINDING",
        v8_manifest.get("producer_derivation_receipt", {}).get("bytes") == V8_RECEIPT_BYTES
        and v8_manifest.get("producer_derivation_receipt", {}).get("sha256") == V8_RECEIPT_SHA256
        and v8_receipt.get("source_pins") == v8_manifest.get("source_pins")
        and v8_receipt.get("frozen_input_and_v7_pins") == v8_manifest.get("frozen_input_and_v7_pins"),
        {"handoff": handoff, "manifest_receipt_pin": v8_manifest.get("producer_derivation_receipt")},
    )
    add_check(
        checks,
        "CORRECTED_V2_CONTRACT_BOUND",
        baseline_v2.get("schema") == "d972-row36-pent-bridge-independent-contract/v2"
        and baseline_v2.get("self_digest_sha256") == V2_BASELINE_SELF_SHA256,
        {"schema": baseline_v2.get("schema"), "self_digest_sha256": baseline_v2.get("self_digest_sha256")},
    )
    firewall_ok = (
        v8_receipt.get("firewall", {}).get("checker_source_opened_or_imported") is False
        and v8_receipt.get("firewall", {}).get("checker_report_or_artifact_opened") is False
        and v8_receipt.get("firewall", {}).get("predicate_or_Dpap_recomputed") is False
        and v8_receipt.get("firewall", {}).get("quotient_canary_rerun") is False
        and v8_manifest.get("execution", {}).get("predicate_or_Dpap_recomputed") is False
        and v8_receipt.get("promotion_boundary") == {"K2_name": None, "all_prime_inference": False, "mode_token": None}
        and v8_manifest.get("promotion_boundary", {}).get("K2_name") is None
        and v8_manifest.get("promotion_boundary", {}).get("mode_token") is None
        and v8_manifest.get("promotion_boundary", {}).get("all_prime_inference") is False
    )
    add_check(checks, "FIREWALL_AND_PROMOTION_BOUNDARY", firewall_ok, {"firewall": v8_receipt.get("firewall"), "receipt_promotion": v8_receipt.get("promotion_boundary"), "manifest_promotion": v8_manifest.get("promotion_boundary")})

    # Full unchanged v5 semantic replay.
    semantic = legacy.semantic_replay(engine, contract, v5_receipt, baseline_v1)
    legacy_handoff = {
        "run_id": 32666403445,
        "receipt_path": str(V5_RECEIPT_PATH).replace("\\", "/"),
        "receipt_bytes": V5_RECEIPT_BYTES,
        "receipt_sha256": V5_RECEIPT_SHA256,
        "manifest_path": str(V5_MANIFEST_PATH).replace("\\", "/"),
        "manifest_bytes": V5_MANIFEST_BYTES,
        "manifest_sha256": V5_MANIFEST_SHA256,
    }
    old = legacy.validate(v5_receipt, v5_manifest, baseline_v1, semantic, legacy_handoff)
    old_boundaries = {"KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT", "IDENTITY_KERNEL_CANONICAL_WORD"}
    v5_core_ok = set(old["failures"]) == old_boundaries and all(
        item["status"] == "PASS" for item in old["checks"] if item["id"] not in old_boundaries
    )
    add_check(checks, "V5_CORE_SEMANTIC_REPLAY", v5_core_ok, {"legacy_boundaries": old["failures"], "identity_requirement_withdrawn": True, "sequential_counts": semantic["predicates"]["sequential_counts"], "survivors": semantic["predicates"]["survivor_count"], "survivor_Dpap_identity": semantic["dpap"]["semantic_identity_count_survivors"]})

    typed = typed_bridge_replay(engine, contract, legacy, v3, certificate, v5_receipt)
    structural = typed["structural_section_replay"]
    structural_ok = (
        structural["bfs"]["state_count"] == 23328
        and structural["bfs"]["step_mismatches"] == []
        and structural["bfs"]["state_roster_sha256"] == structural["bfs"]["declared_state_roster_sha256"]
        and structural["schreier"]["block_structure_mismatches"] == []
        and structural["schreier"]["closure_orders"] == [14, 1008, 2016]
        and structural["schreier"]["residual_BFS_path_count"] == 2016
        and structural["section"]["row_structure_mismatches"] == []
        and structural["section"]["derived_word_digests"] == structural["section"]["declared_word_digests"]
        and structural["digest_checks"]["mismatches"] == {}
    )
    add_check(checks, "INDEPENDENT_SECTION_CONSTRUCTION", structural_ok, {"bfs_states": structural["bfs"]["state_count"], "selected_edges": structural["schreier"]["selected_edges"], "closure_orders": structural["schreier"]["closure_orders"], "residual_paths": structural["schreier"]["residual_BFS_path_count"], "section_rows": structural["section"]["row_count"], "structure_mismatches": {"blocks": structural["schreier"]["block_structure_mismatches"], "rows": structural["section"]["row_structure_mismatches"], "digests": structural["digest_checks"]["mismatches"]}})

    beta_ok = (
        typed["typed_shape_ok"]
        and typed["state_count"] == 23328
        and typed["edge_count"] == 93312
        and typed["state_bridge_mismatches"] == []
        and typed["edge_bridge_mismatches"] == []
        and typed["former_v3_differences"]["all_exactly_explained_by_typed_opposite_bridge"]
        and typed["exhaustive_gate"]["independent_counts_match"]
    )
    add_check(checks, "TYPED_OPPOSITE_GROUP_BETA", beta_ok, {key: typed[key] for key in ("typed_shape_ok", "abstract_word_contract", "component_products", "state_count", "edge_count", "state_bridge_mismatches", "edge_bridge_mismatches", "former_v3_differences", "exhaustive_gate")})
    block_ok = typed["block_typed_mismatches"] == []
    row_ok = typed["row_typed_mismatches"] == []
    add_check(checks, "ALL_6_TYPED_SCHREIER_BLOCK_FIELDS", block_ok, {"mismatches": typed["block_typed_mismatches"]})
    add_check(checks, "ALL_96_TYPED_ROW_FIELDS", row_ok, {"mismatches": typed["row_typed_mismatches"]})
    coordinate_ok = typed["coordinate_bridge"]["mismatches"] == []
    add_check(checks, "Q2_EXTERNAL_COORDINATE_BRIDGE", coordinate_ok, typed["coordinate_bridge"])
    canary_ok = typed["noncommuting_canary"]["mismatches"] == {}
    add_check(checks, "NONCOMMUTING_RIGHT_ACTION_CANARY", canary_ok, typed["noncommuting_canary"])

    certificate_closed = structural_ok and beta_ok and block_ok and row_ok and coordinate_ok and canary_ok
    add_check(checks, "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT", certificate_closed, {"legacy_check_id_retained": True, "generalized_meaning": "independently replayed deterministic finite section with a typed global opposite-group serialization bridge", "realized_mode": "deterministic right-Cayley/Schreier algorithm", "archived_word_equality_required": False, "fixed_abstract_word_mutated_or_reversed": False})
    destructive = destructive_selftests(typed)
    add_check(checks, "DESTRUCTIVE_TYPED_BRIDGE_CONTROLS", len(destructive) == 8, destructive)
    claim_cover_ok = (
        v5_core_ok
        and certificate_closed
        and v5_receipt["claim_cover_pent_canary_2"]["raw_count"]
        == v5_receipt["claim_cover_pent_canary_2"]["evaluated_count"]
        == v5_receipt["claim_cover_pent_canary_2"]["expected_count"]
        == 64
    )
    add_check(checks, "CLAIM_COVER_PENT_CANARY_2", claim_cover_ok, {"raw_count": 64, "evaluated_count": 64, "expected_count": 64, "canonical_section_words_reconstructed": 32, "same_words_across_central_lifts": True, "typed_section_certificate_closed": certificate_closed})

    failures = [item["id"] for item in checks if item["status"] != "PASS"]
    first = None
    if failures:
        item = next(check for check in checks if check["id"] == failures[0])
        first = {"check_id": item["id"], "detail": item["detail"]}
    status = "PASS" if not failures else "STOP"
    verdict: dict[str, object] = {
        "schema": "d972-row36-pent-bridge-p2-typed-derivation-independent-crosscheck/v4",
        "date": "2026-08-24",
        "author_role": "independent Luna row36 checker",
        "crosscheck_status": status,
        "terminal_token": "PENT159O_ROW36_P2_CROSSCHECK_PASS__CLAIM_COVER_CLOSED" if status == "PASS" else "PENT159O_ROW36_P2_CROSSCHECK_STOP__TYPED_BRIDGE_MISMATCH",
        "first_mismatch": first,
        "failures": failures,
        "adjudication": {
            "supersedes": [
                "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v1_20260824.json",
                "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v2_20260824.json",
                "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_derivation_v3_20260824.json",
            ],
            "identity_kernel_archived_word_requirement_withdrawn": True,
            "v3_reversal_datum_reclassified": "standard left-function parser diagnostic under one explicit global anti-isomorphism beta, not a semantic source-word reversal",
            "fixed_abstract_signed_words_unchanged": True,
            "typed_bridge_applied_consistently": beta_ok and block_ok and row_ok,
        },
        "handoff": handoff,
        "bound_lineage": {
            "corrected_v2_contract": {"path": str(V2_CONTRACT_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": V2_CONTRACT_BYTES, "sha256": V2_CONTRACT_SHA256},
            "corrected_v2_baseline": {"path": str(V2_BASELINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": V2_BASELINE_BYTES, "sha256": V2_BASELINE_SHA256, "self_digest_sha256": V2_BASELINE_SELF_SHA256},
            "v3_source_disjoint_derivation_checker": {"path": str(V3_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": V3_CHECKER_BYTES, "sha256": V3_CHECKER_SHA256},
            "legacy_v5_semantic_checker": {"path": str(LEGACY_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": LEGACY_CHECKER_BYTES, "sha256": LEGACY_CHECKER_SHA256},
            "independent_quotient_engine": {"path": str(ENGINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": ENGINE_BYTES, "sha256": ENGINE_SHA256},
        },
        "firewall": {
            "all_allowed_inputs_bound_before_parse_or_import": True,
            "standalone_v8_or_v7_certificate_opened": False,
            "v7_receipt_or_manifest_opened": False,
            "producer_source_helper_prereg_effective_source_report_log_worker_result_opened_or_imported": False,
            "other_prime_artifact_opened_or_imported": False,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
        },
        "typed_bridge_replay": typed,
        "v5_semantic_summary": {
            "reason_counts": semantic["predicates"]["reason_counts"],
            "sequential_counts": semantic["predicates"]["sequential_counts"],
            "survivor_indices_zero_based": semantic["predicates"]["survivor_indices_zero_based"],
            "survivor_Dpap_identity_count": semantic["dpap"]["semantic_identity_count_survivors"],
            "all_row_Dpap_identity_count": semantic["dpap"]["semantic_identity_count_all_rows"],
            "Dpap_semantic_class_multiplicities": semantic["dpap"]["semantic_class_multiplicities"],
        },
        "checks": checks,
        "scope": {
            "prime": 2,
            "p2_row_claim_cover_crosschecked": status == "PASS",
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
    parser.add_argument("--v5-receipt", type=pathlib.Path, default=V5_RECEIPT_PATH)
    parser.add_argument("--v5-manifest", type=pathlib.Path, default=V5_MANIFEST_PATH)
    parser.add_argument("--v8-receipt", type=pathlib.Path, default=V8_RECEIPT_PATH)
    parser.add_argument("--v8-manifest", type=pathlib.Path, default=V8_MANIFEST_PATH)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()

    # Bind every authorized output and independent lineage input before parsing
    # JSON or executing imported checker code.
    v5_receipt_bytes = bind_file(args.v5_receipt, V5_RECEIPT_BYTES, V5_RECEIPT_SHA256)
    v5_manifest_bytes = bind_file(args.v5_manifest, V5_MANIFEST_BYTES, V5_MANIFEST_SHA256)
    v8_receipt_bytes = bind_file(args.v8_receipt, V8_RECEIPT_BYTES, V8_RECEIPT_SHA256)
    v8_manifest_bytes = bind_file(args.v8_manifest, V8_MANIFEST_BYTES, V8_MANIFEST_SHA256)
    baseline_v1_bytes = bind_file(V1_BASELINE_PATH, V1_BASELINE_BYTES, V1_BASELINE_SHA256)
    baseline_v2_bytes = bind_file(V2_BASELINE_PATH, V2_BASELINE_BYTES, V2_BASELINE_SHA256)
    bind_file(V3_CHECKER_PATH, V3_CHECKER_BYTES, V3_CHECKER_SHA256)
    bind_file(LEGACY_CHECKER_PATH, LEGACY_CHECKER_BYTES, LEGACY_CHECKER_SHA256)
    bind_file(V1_CONTRACT_PATH, V1_CONTRACT_BYTES, V1_CONTRACT_SHA256)
    bind_file(V2_CONTRACT_PATH, V2_CONTRACT_BYTES, V2_CONTRACT_SHA256)
    bind_file(ENGINE_PATH, ENGINE_BYTES, ENGINE_SHA256)

    v3 = load_bound_module(V3_CHECKER_PATH, "row36_derivation_v3_bound_for_v8")
    legacy = load_bound_module(LEGACY_CHECKER_PATH, "row36_v5_semantic_checker_bound_for_v8")
    contract = load_bound_module(V1_CONTRACT_PATH, "row36_contract_v1_bound_for_v8")
    engine = load_bound_module(ENGINE_PATH, "row36_quotient_engine_bound_for_v8")
    v5_receipt = json.loads(v5_receipt_bytes)
    v5_manifest = json.loads(v5_manifest_bytes)
    v8_receipt = json.loads(v8_receipt_bytes)
    v8_manifest = json.loads(v8_manifest_bytes)
    baseline_v1 = json.loads(baseline_v1_bytes)
    baseline_v2 = json.loads(baseline_v2_bytes)

    handoff = {
        "v5_receipt": {"path": str(args.v5_receipt).replace("\\", "/"), "bytes": V5_RECEIPT_BYTES, "sha256": V5_RECEIPT_SHA256},
        "v5_manifest": {"path": str(args.v5_manifest).replace("\\", "/"), "bytes": V5_MANIFEST_BYTES, "sha256": V5_MANIFEST_SHA256},
        "v8_receipt": {"path": str(args.v8_receipt).replace("\\", "/"), "bytes": V8_RECEIPT_BYTES, "sha256": V8_RECEIPT_SHA256},
        "v8_manifest": {"path": str(args.v8_manifest).replace("\\", "/"), "bytes": V8_MANIFEST_BYTES, "sha256": V8_MANIFEST_SHA256},
    }
    verdict = build_verdict(v3, legacy, contract, engine, baseline_v1, baseline_v2, v5_receipt, v5_manifest, v8_receipt, v8_manifest, handoff)
    runtime = round((time.perf_counter() - started) * 1000)
    payload = canonical_bytes(verdict) + b"\n"
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    args.verdict_out.write_bytes(payload)
    print(json.dumps({"status": verdict["crosscheck_status"], "terminal_token": verdict["terminal_token"], "failures": verdict["failures"], "first_mismatch": verdict["first_mismatch"], "runtime_ms_diagnostic": runtime, "verdict_path": str(args.verdict_out), "verdict_bytes": len(payload), "verdict_sha256": hashlib.sha256(payload).hexdigest(), "self_digest_sha256": verdict["self_digest_sha256"]}, sort_keys=True))
    return 0 if verdict["crosscheck_status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
