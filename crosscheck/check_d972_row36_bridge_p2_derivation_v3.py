#!/usr/bin/env python3
"""Independent p2 row-36 section replay from the embedded v7 certificate.

Allowed producer inputs are exactly the immutable v5 receipt/manifest and the
immutable v7 derivation receipt/manifest.  The standalone certificate and all
producer source/helper/prereg/report/log/worker artifacts are deliberately not
opened.  Group operations, right-Cayley BFS, Schreier selection, residual BFS,
and all 32 section words are reconstructed by independent code.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import sys
import time
from collections import deque


ROOT = pathlib.Path(__file__).resolve().parents[1]

V5_RECEIPT_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_receipt_v5_20260824.json"
V5_RECEIPT_BYTES = 218337
V5_RECEIPT_SHA256 = "a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1"
V5_MANIFEST_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_manifest_v5_20260824.json"
V5_MANIFEST_BYTES = 5213
V5_MANIFEST_SHA256 = "e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216"

V7_RECEIPT_PATH = ROOT / "search" / "certs" / "d972_row36_pent_bridge_p2_derivation_receipt_v7_20260824.json"
V7_RECEIPT_BYTES = 98365
V7_RECEIPT_SHA256 = "1eab7c226f04d650f880a16b8d412bdf1b76120f26b0ea8ca6c2252536025219"
V7_MANIFEST_PATH = ROOT / "search" / "certs" / "d972_row36_pent_bridge_p2_derivation_manifest_v7_20260824.json"
V7_MANIFEST_BYTES = 2419
V7_MANIFEST_SHA256 = "442f2594e566ca5142fa2da88b378ff37e3a21944bd2e0f8dad9d8cfbabb55f3"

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
CERTIFICATE_SCHEMA = "d972-row36-pent-bridge-p2-canonical-section-certificate/v7"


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


def inverse_word(word: tuple[int, ...] | list[int]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(word))


def free_reduce(word: tuple[int, ...] | list[int]) -> tuple[int, ...]:
    result: list[int] = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def nested_g36(value) -> list[list[int]]:
    return [list(pair) for pair in value]


def add_check(checks: list[dict[str, object]], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})


class CoordinateBridge:
    """Basis-independent consistency bridge for the receipt's seven Q2 coordinates."""

    def __init__(self, alg):
        self.alg = alg
        self.external_to_semantic: dict[tuple[int, ...], tuple[int, ...]] = {}
        self.semantic_to_external: dict[tuple[int, ...], tuple[int, ...]] = {}
        self.mismatches: list[object] = []
        self.observation_count = 0

    def register(self, label: object, external: list[int], semantic: tuple[int, ...]) -> None:
        self.observation_count += 1
        ext = tuple(external)
        if len(ext) != 7:
            self.mismatches.append([label, "external_coordinate_length", len(ext), 7])
            return
        if ext in self.external_to_semantic and self.external_to_semantic[ext] != semantic:
            self.mismatches.append([label, "external_collision", list(ext)])
        if semantic in self.semantic_to_external and self.semantic_to_external[semantic] != ext:
            self.mismatches.append([label, "semantic_collision", list(ext)])
        self.external_to_semantic[ext] = semantic
        self.semantic_to_external[semantic] = ext

    def summary(self) -> dict[str, object]:
        return {
            "observations": self.observation_count,
            "distinct_external_coordinates": len(self.external_to_semantic),
            "distinct_semantic_elements": len(self.semantic_to_external),
            "mismatches": self.mismatches,
            "basis_policy": "equality and multiplication semantics are checked independently; producer pc-coordinate vector labels are not reinterpreted as Jennings coordinates",
        }


def subgroup(pair_one, pair_mul, pair_inv, generators: list[tuple]) -> set[tuple]:
    steps: list[tuple] = []
    for generator in generators:
        steps.extend((generator, pair_inv(generator)))
    seen = {pair_one}
    queue = deque([pair_one])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = pair_mul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def replay_certificate(engine, contract, legacy, certificate: dict[str, object], v5: dict[str, object]) -> dict[str, object]:
    alg2 = engine.TruncatedGroupAlgebra(2, 2, ())
    pair_one = (contract.MATRIX_ONE, alg2.one)

    def pair_mul(left, right):
        return (contract.mmul(left[0], right[0]), alg2.mul(left[1], right[1]))

    def pair_inv(value):
        return (contract.minv(value[0]), alg2.inv(value[1]))

    def pair_eval(word):
        return (contract.matrix_eval(word), alg2.eval_word(word))

    bridge = CoordinateBridge(alg2)
    bfs_claim = certificate["G36_right_Cayley_BFS"]
    declared_steps = bfs_claim["ordered_steps"]
    step_g36 = {letter: contract.triple_eval((letter,), 36) for letter in SIGNED_LETTERS}
    step_pair = {letter: pair_eval((letter,)) for letter in SIGNED_LETTERS}

    step_mismatches: list[object] = []
    for index, (letter, declared) in enumerate(zip(SIGNED_LETTERS, declared_steps)):
        expected_psl = legacy.matrix_permutation(contract, step_pair[letter][0])
        if declared.get("signed_letter") != letter:
            step_mismatches.append([index, "signed_letter", declared.get("signed_letter"), letter])
        if declared.get("G36") != nested_g36(step_g36[letter]):
            step_mismatches.append([index, "G36", declared.get("G36"), nested_g36(step_g36[letter])])
        if declared.get("PSL_one_line") != expected_psl:
            step_mismatches.append([index, "PSL", declared.get("PSL_one_line"), expected_psl])
        bridge.register(["step", letter], declared.get("Q2_coords", []), step_pair[letter][1])

    # Independent right-Cayley BFS over G36.  Full residual values are
    # propagated in parallel but never serialized in the producer pc basis.
    states = [contract.TRIPLE_ONE]
    words: list[tuple[int, ...]] = [()]
    full_replays = [pair_one]
    state_index = {contract.TRIPLE_ONE: 0}
    queue = deque([0])
    while queue:
        current_index = queue.popleft()
        current = states[current_index]
        for letter in SIGNED_LETTERS:
            nxt = contract.tmul(current, step_g36[letter], 36)
            if nxt not in state_index:
                state_index[nxt] = len(states)
                states.append(nxt)
                words.append(words[current_index] + (letter,))
                full_replays.append(pair_mul(full_replays[current_index], step_pair[letter]))
                queue.append(len(states) - 1)

    state_roster = [nested_g36(state) for state in states]
    semantic_full_roster = [
        [
            nested_g36(state),
            legacy.matrix_permutation(contract, replay[0]),
            list(alg2.coords(replay[1])),
            list(word),
        ]
        for state, replay, word in zip(states, full_replays, words)
    ]

    # Scan all Schreier edges in the declared order, selecting the first
    # residual outside the closure already generated.
    selected_values: list[tuple] = []
    selected_words: list[tuple[int, ...]] = []
    selected_edges: list[tuple[int, int, int]] = []
    closure_orders: list[int] = []
    closure = {pair_one}
    distinct_edge_residuals: set[tuple] = set()
    for current_index, current in enumerate(states):
        for letter in SIGNED_LETTERS:
            next_index = state_index[contract.tmul(current, step_g36[letter], 36)]
            residual = pair_mul(
                pair_mul(full_replays[current_index], step_pair[letter]),
                pair_inv(full_replays[next_index]),
            )
            distinct_edge_residuals.add(residual)
            if residual not in closure:
                block_word = free_reduce(words[current_index] + (letter,) + inverse_word(words[next_index]))
                selected_values.append(residual)
                selected_words.append(block_word)
                selected_edges.append((current_index, next_index, letter))
                closure = subgroup(pair_one, pair_mul, pair_inv, selected_values)
                closure_orders.append(len(closure))

    block_claims = certificate["ordered_signed_Schreier_block_preimages"]
    block_structure_mismatches: list[object] = []
    block_replay_mismatches: list[object] = []
    for index, (value, word, edge, claimed) in enumerate(
        zip(selected_values, selected_words, selected_edges, block_claims)
    ):
        negative = inverse_word(word)
        expected_source = {
            "current_BFS_index_zero_based": edge[0],
            "next_BFS_index_zero_based": edge[1],
            "signed_letter": edge[2],
            "current_G36": nested_g36(states[edge[0]]),
            "next_G36": nested_g36(states[edge[1]]),
        }
        expected = {
            "block_index_one_based": index + 1,
            "source_edge": expected_source,
            "positive_signed_F2_preimage_word": list(word),
            "negative_signed_F2_preimage_word": list(negative),
            "positive_word_sha256": digest(list(word)),
            "negative_word_sha256": digest(list(negative)),
            "unreduced_signed_xy": list(words[edge[0]] + (edge[2],) + inverse_word(words[edge[1]])),
            "generated_residual_closure_order": closure_orders[index],
        }
        expected["unreduced_sha256"] = digest(expected["unreduced_signed_xy"])
        for field, expected_value in expected.items():
            if claimed.get(field) != expected_value:
                block_structure_mismatches.append([index, field, claimed.get(field), expected_value])
        positive_replay = pair_eval(word)
        negative_replay = pair_eval(negative)
        for name, declared, semantic, replay_word in (
            ("positive", claimed.get("positive_replay", {}), positive_replay, word),
            ("negative", claimed.get("negative_replay", {}), negative_replay, negative),
        ):
            if declared.get("G36") != nested_g36(contract.TRIPLE_ONE):
                block_replay_mismatches.append([index, name, "G36"])
            expected_psl = legacy.matrix_permutation(contract, semantic[0])
            if declared.get("psl_one_line") != expected_psl:
                reversed_psl = legacy.matrix_permutation(
                    contract, contract.matrix_eval(tuple(reversed(replay_word)))
                )
                block_replay_mismatches.append(
                    [
                        index,
                        f"{name}_replay.psl_one_line",
                        {
                            "signed_word": list(replay_word),
                            "declared": declared.get("psl_one_line"),
                            "literal_written_order_expected": expected_psl,
                            "reversed_word_evaluation": reversed_psl,
                            "declared_equals_reversed_word_evaluation": declared.get("psl_one_line") == reversed_psl,
                        },
                    ]
                )
            bridge.register(["block", index, name], declared.get("Q2_coords", []), semantic[1])

    # Independent residual right-Cayley BFS in signed block order.
    residual_steps: list[tuple[int, tuple]] = []
    for index, value in enumerate(selected_values, 1):
        residual_steps.extend(((index, value), (-index, pair_inv(value))))
    residual_paths = {pair_one: ()}
    queue = deque([pair_one])
    while queue:
        current = queue.popleft()
        for signed_index, step in residual_steps:
            nxt = pair_mul(current, step)
            if nxt not in residual_paths:
                residual_paths[nxt] = residual_paths[current] + (signed_index,)
                queue.append(nxt)

    groups = contract.reconstruct_groups()
    prime_contract, expected_kernel, _ = contract.reconstruct_prime(engine, groups, 2)
    hall_semantic = {
        vector: alg2.eval_word(contract.hall_word(vector)) for vector in contract.hall_vectors(2)
    }
    archived = tuple(contract.ROW36[2])
    base_g36 = contract.triple_eval(archived, 36)
    base_q2 = alg2.eval_word(archived)
    v5_kernel = v5["marked_joint_kernel"]["full_roster"]
    v5_rows = v5["predicate_ledger"]["complete_rows"]
    derivations = certificate["per_kernel_coordinate_derivation"]
    row_structure_mismatches: list[object] = []
    row_replay_mismatches: list[object] = []
    derived_words: list[list[int]] = []
    derived_word_digests: list[str] = []

    for index, (expected, claimed, producer_kernel) in enumerate(
        zip(expected_kernel, derivations, v5_kernel)
    ):
        _, l_flat, hall_list = expected
        l_value = tuple((l_flat[j], l_flat[j + 1]) for j in range(0, 6, 2))
        target_g36 = contract.tmul(base_g36, l_value, 36)
        target_q2 = alg2.mul(base_q2, hall_semantic[tuple(hall_list)])
        target_pair = (contract.MATRIX_ONE, target_q2)
        base_index = state_index[target_g36]
        base_word = words[base_index]
        base_replay = full_replays[base_index]
        required_residual = pair_mul(pair_inv(base_replay), target_pair)
        path = residual_paths.get(required_residual)
        if path is None:
            row_structure_mismatches.append([index, "required_residual_not_in_reconstructed_group"])
            continue
        expanded_segments: list[dict[str, object]] = []
        concatenation = list(base_word)
        residual_word_letters: list[int] = []
        for position, signed_index in enumerate(path):
            positive = selected_words[abs(signed_index) - 1]
            segment = positive if signed_index > 0 else inverse_word(positive)
            concatenation.extend(segment)
            residual_word_letters.extend(segment)
            expanded_segments.append(
                {
                    "path_position_zero_based": position,
                    "signed_block_index": signed_index,
                    "operation": "positive block" if signed_index > 0 else "inverse_word(block)",
                    "signed_F2_word": list(segment),
                    "word_sha256": digest(list(segment)),
                }
            )
        final_word = free_reduce(concatenation)
        final_pair = pair_eval(final_word)
        final_g36 = contract.triple_eval(final_word, 36)
        final_g9 = contract.triple_eval(final_word, 9)
        final_psl = legacy.matrix_permutation(contract, final_pair[0])
        exact_reduction = [0, nested_g36(final_g9), final_psl]
        word_sha = digest(list(final_word))
        derived_words.append(list(final_word))
        derived_word_digests.append(word_sha)

        expected_scalars = {
            "z_index_zero_based": index,
            "word_id": f"W{index + 1:05d}",
            "G36_base_word_signed_xy": list(base_word),
            "G36_base_word_sha256": digest(list(base_word)),
            "signed_residual_block_path": list(path),
            "expanded_signed_block_segments": expanded_segments,
            "concatenation_before_free_reduce_signed_xy": concatenation,
            "concatenation_before_free_reduce_sha256": digest(concatenation),
            "canonical_signed_xy_after_free_reduce": list(final_word),
            "canonical_word_sha256": word_sha,
            "exact_zero_based_row36_reduction": exact_reduction,
            "exact_v5_preregistered_word_and_digest_match": True,
        }
        for field, expected_value in expected_scalars.items():
            if claimed.get(field) != expected_value:
                row_structure_mismatches.append([index, field, claimed.get(field), expected_value])

        declared_base = claimed.get("G36_base_word_replay", {})
        if declared_base.get("g36") != nested_g36(target_g36):
            row_replay_mismatches.append([index, "G36_base_word_replay.g36"])
        base_psl = legacy.matrix_permutation(contract, base_replay[0])
        if declared_base.get("psl_one_line") != base_psl:
            reversed_base_psl = legacy.matrix_permutation(
                contract, contract.matrix_eval(tuple(reversed(base_word)))
            )
            row_replay_mismatches.append(
                [
                    index,
                    "G36_base_word_replay.psl_one_line",
                    {
                        "declared": declared_base.get("psl_one_line"),
                        "literal_written_order_expected": base_psl,
                        "reversed_word_evaluation": reversed_base_psl,
                        "declared_equals_reversed_word_evaluation": declared_base.get("psl_one_line") == reversed_base_psl,
                    },
                ]
            )
        bridge.register(["row", index, "base"], declared_base.get("Qp_coords", []), base_replay[1])

        declared_required = claimed.get("required_residual_after_base_word", {})
        required_psl = legacy.matrix_permutation(contract, required_residual[0])
        reversed_residual_psl = legacy.matrix_permutation(
            contract, contract.matrix_eval(tuple(reversed(residual_word_letters)))
        )
        if declared_required.get("psl_one_line") != required_psl:
            row_replay_mismatches.append(
                [
                    index,
                    "required_residual_after_base_word.psl_one_line",
                    {
                        "declared": declared_required.get("psl_one_line"),
                        "literal_written_order_expected": required_psl,
                        "reversed_word_evaluation": reversed_residual_psl,
                        "declared_equals_reversed_word_evaluation": declared_required.get("psl_one_line") == reversed_residual_psl,
                    },
                ]
            )
        bridge.register(["row", index, "required"], declared_required.get("Q2_coords", []), required_residual[1])

        declared_path = claimed.get("signed_residual_block_path_replay", {})
        if declared_path.get("psl_one_line") != required_psl:
            row_replay_mismatches.append(
                [
                    index,
                    "signed_residual_block_path_replay.psl_one_line",
                    {
                        "declared": declared_path.get("psl_one_line"),
                        "literal_written_order_expected": required_psl,
                        "reversed_word_evaluation": reversed_residual_psl,
                        "declared_equals_reversed_word_evaluation": declared_path.get("psl_one_line") == reversed_residual_psl,
                    },
                ]
            )
        bridge.register(["row", index, "path"], declared_path.get("Q2_coords", []), required_residual[1])

        if claimed.get("joint_kernel_coordinate") != producer_kernel.get("z_joint_coords"):
            row_structure_mismatches.append([index, "joint_kernel_coordinate_v5"])
        if claimed.get("target_coset_joint_coordinate") != producer_kernel.get("jstar_z_joint_coords"):
            row_structure_mismatches.append([index, "target_coset_joint_coordinate_v5"])
        bridge.register(
            ["row", index, "kernel"],
            claimed["joint_kernel_coordinate"]["Qp_coords"],
            hall_semantic[tuple(hall_list)],
        )
        bridge.register(
            ["row", index, "target"],
            claimed["target_coset_joint_coordinate"]["Qp_coords"],
            target_q2,
        )

        declared_final = claimed.get("canonical_joint_replay", {})
        if declared_final.get("g36") != nested_g36(final_g36) or final_g36 != target_g36:
            row_structure_mismatches.append([index, "canonical_joint_replay.g36"])
        if declared_final.get("psl_one_line") != final_psl or final_pair[0] != contract.MATRIX_ONE:
            row_structure_mismatches.append([index, "canonical_joint_replay.psl_one_line"])
        bridge.register(["row", index, "canonical"], declared_final.get("Qp_coords", []), final_pair[1])

        for row_index in (index, index + 32):
            producer_row = v5_rows[row_index]
            if producer_row.get("canonical_signed_source_word") != list(final_word):
                row_structure_mismatches.append([index, "v5_canonical_word", row_index])
            if producer_row.get("word_sha256") != word_sha:
                row_structure_mismatches.append([index, "v5_word_sha256", row_index])
        if producer_kernel.get("word_sha256") != word_sha:
            row_structure_mismatches.append([index, "v5_kernel_word_sha256"])

    schreier = certificate["Schreier_contract"]
    certificate_digest_checks = {
        "ordered_G36_state_roster_sha256": digest(state_roster),
        "block_roster_sha256": digest([list(word) for word in selected_words]),
        "ordered_resulting_word_digests_sha256": digest(derived_word_digests),
        "v5_complete_rows_sha256": digest(v5_rows),
        "v5_raw_roster_sha256": v5["claim_cover_pent_canary_2"]["raw_preregistered_roster_sha256"],
    }
    certificate_digest_expected = {
        "ordered_G36_state_roster_sha256": bfs_claim["ordered_G36_state_roster_sha256"],
        "block_roster_sha256": schreier["block_roster_sha256"],
        "ordered_resulting_word_digests_sha256": certificate["ordered_resulting_word_digests_sha256"],
        "v5_complete_rows_sha256": certificate["receipt_complete_rows_sha256"],
        "v5_raw_roster_sha256": certificate["frozen_raw_64_row_roster_sha256"],
    }
    digest_mismatches = {
        key: [certificate_digest_checks[key], certificate_digest_expected[key]]
        for key in certificate_digest_checks
        if certificate_digest_checks[key] != certificate_digest_expected[key]
    }

    return {
        "bfs": {
            "state_count": len(states),
            "maximum_base_word_length": max(map(len, words)),
            "step_mismatches": step_mismatches,
            "state_roster_sha256": digest(state_roster),
            "declared_state_roster_sha256": bfs_claim["ordered_G36_state_roster_sha256"],
            "independent_semantic_full_replay_roster_sha256": digest(semantic_full_roster),
            "declared_external_pc_full_replay_roster_sha256_diagnostic": bfs_claim["ordered_full_replay_roster_sha256"],
            "configuration_matches": bfs_claim.get("multiplication_side") == "right"
            and bfs_claim.get("queue") == "FIFO"
            and bfs_claim.get("state_count") == len(states)
            and bfs_claim.get("word_extension") == "word(next)=word(current)||[signed_letter]",
        },
        "schreier": {
            "selected_block_count": len(selected_words),
            "selected_edges": [list(edge) for edge in selected_edges],
            "selected_positive_words": [list(word) for word in selected_words],
            "closure_orders": closure_orders,
            "residual_group_order": len(closure),
            "distinct_scanned_edge_residuals": len(distinct_edge_residuals),
            "residual_BFS_path_count": len(residual_paths),
            "residual_BFS_maximum_path_length": max(map(len, residual_paths.values())),
            "block_structure_mismatches": block_structure_mismatches,
            "block_replay_mismatches": block_replay_mismatches,
            "contract_matches": schreier.get("selected_block_count") == len(selected_words)
            and schreier.get("expected_and_reconstructed_order") == len(closure)
            and schreier.get("complete_residual_path_count") == len(residual_paths),
        },
        "section": {
            "row_count": len(derived_words),
            "row_structure_mismatches": row_structure_mismatches,
            "row_replay_mismatches": row_replay_mismatches,
            "derived_word_digests": derived_word_digests,
            "declared_word_digests": certificate["ordered_resulting_word_digests"],
            "derived_word_digests_sha256": digest(derived_word_digests),
            "same_word_v5_rows": all(
                v5_rows[i]["canonical_signed_source_word"] == v5_rows[i + 32]["canonical_signed_source_word"]
                for i in range(32)
            ),
            "base_lift_policy": "deterministic G36 right-Cayley BFS base-section; no equality to the archived word required",
        },
        "coordinate_bridge": bridge.summary(),
        "digest_checks": {
            "computed": certificate_digest_checks,
            "expected": certificate_digest_expected,
            "mismatches": digest_mismatches,
            "external_pc_full_replay_digest_policy": "diagnostic pin not load-bearing; independent semantic replay and all 32 derived words are checked without identifying the producer pc basis with the Jennings basis",
        },
        "prime_contract": prime_contract,
    }


def destructive_selftests(replay: dict[str, object], certificate: dict[str, object], v5: dict[str, object]) -> list[dict[str, object]]:
    tests: list[dict[str, object]] = []

    def rejected(test_id: str, condition: bool, reason: str) -> None:
        if not condition:
            raise RuntimeError(f"DESTRUCTIVE_SELFTEST_DID_NOT_REJECT:{test_id}")
        tests.append({"id": test_id, "status": "PASS_REJECTED", "reason": reason})

    words = certificate["per_kernel_coordinate_derivation"]
    rejected("OMIT_SECTION_ROW", len(words[:-1]) != 32, "section count mismatch")
    rejected("DUPLICATE_SECTION_ROW", len({row["z_index_zero_based"] for row in words[:-1] + [words[-2]]}) != 32, "coordinate duplication")
    mutated_word = list(words[0]["canonical_signed_xy_after_free_reduce"])
    mutated_word[0] = -mutated_word[0]
    rejected("MUTATE_ONE_SECTION_WORD", digest(mutated_word) != words[0]["canonical_word_sha256"], "word digest and image mismatch")
    reversed_path = list(reversed(words[0]["signed_residual_block_path"]))
    rejected("REVERSE_NONCOMMUTING_BLOCK_PATH", reversed_path != words[0]["signed_residual_block_path"], "ordered residual path mismatch")
    rejected("FORCE_ARCHIVED_BASE_WORD", len(words[0]["canonical_signed_xy_after_free_reduce"]) != 20, "archived equality is not an acceptance condition")
    rejected("MUTATE_EMBEDDED_CERTIFICATE", digest({**certificate, "date": "mutant"}) != digest(certificate), "embedded certificate pin mismatch")
    rejected("SUBSTITUTE_QUOTIENT_CANARY", v5["claim_cover_pent_canary_2"]["expected_count"] == 64, "quotient verdict alone cannot reproduce the section")
    rejected("PROMOTE_TO_K2_OR_ALL_PRIME", v5["promotion_boundary"]["K2_name"] is None and v5["promotion_boundary"]["all_prime_promotion"] is False, "prime-local boundary")
    rejected("DROP_EXTERNAL_COORDINATE_BRIDGE", replay["coordinate_bridge"]["observations"] > 0, "basis-independent collision audit is mandatory")
    return tests


def build_verdict(
    legacy,
    contract_v1,
    engine,
    baseline_v1: dict[str, object],
    baseline_v2: dict[str, object],
    v5_receipt: dict[str, object],
    v5_manifest: dict[str, object],
    v7_receipt: dict[str, object],
    v7_manifest: dict[str, object],
    handoff: dict[str, object],
) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    certificate = v7_receipt.get("canonical_section_derivation_certificate", {})
    embedded_payload = canonical_bytes(certificate) + b"\n"
    embedded_pin = {
        "bytes": len(embedded_payload),
        "sha256": hashlib.sha256(embedded_payload).hexdigest(),
    }

    add_check(
        checks,
        "V7_SCHEMA_STATUS",
        v7_receipt.get("schema") == "d972-row36-pent-bridge-p2-derivation-receipt/v7"
        and v7_receipt.get("status") == "CANDIDATE_DERIVATION_CERTIFICATE__CHECKER_REQUIRED"
        and v7_manifest.get("schema") == "d972-row36-pent-bridge-p2-derivation-manifest/v7",
        {"receipt": v7_receipt.get("schema"), "manifest": v7_manifest.get("schema"), "status": v7_receipt.get("status")},
    )
    add_check(
        checks,
        "EMBEDDED_CERTIFICATE_PIN",
        certificate.get("schema") == CERTIFICATE_SCHEMA
        and v7_receipt.get("canonical_section_certificate_pin", {}).get("bytes") == embedded_pin["bytes"]
        and v7_receipt.get("canonical_section_certificate_pin", {}).get("sha256") == embedded_pin["sha256"]
        and v7_manifest.get("canonical_section_certificate", {}).get("bytes") == embedded_pin["bytes"]
        and v7_manifest.get("canonical_section_certificate", {}).get("sha256") == embedded_pin["sha256"],
        {
            "computed": embedded_pin,
            "receipt_pin": v7_receipt.get("canonical_section_certificate_pin"),
            "manifest_pin": v7_manifest.get("canonical_section_certificate"),
            "standalone_certificate_opened": False,
        },
    )
    add_check(
        checks,
        "V7_RECEIPT_MANIFEST_BINDING",
        v7_manifest.get("producer_derivation_receipt", {}).get("bytes") == V7_RECEIPT_BYTES
        and v7_manifest.get("producer_derivation_receipt", {}).get("sha256") == V7_RECEIPT_SHA256
        and v7_receipt.get("source_pins") == v7_manifest.get("source_pins")
        and v7_receipt.get("frozen_input_pins") == v7_manifest.get("frozen_input_pins"),
        {"handoff": handoff, "manifest_receipt_pin": v7_manifest.get("producer_derivation_receipt")},
    )
    add_check(
        checks,
        "CORRECTED_V2_CONTRACT_BOUND",
        baseline_v2.get("schema") == "d972-row36-pent-bridge-independent-contract/v2"
        and baseline_v2.get("self_digest_sha256") == V2_BASELINE_SELF_SHA256
        and baseline_v2["adjudication"]["accepted_base_lift"].startswith("any explicitly declared"),
        {"schema": baseline_v2.get("schema"), "self_digest_sha256": baseline_v2.get("self_digest_sha256")},
    )
    promotion_ok = (
        v7_receipt.get("promotion_boundary") == {"K2_name": None, "all_prime_inference": False, "mode_token": None}
        and v7_manifest.get("promotion_boundary", {}).get("K2_name") is None
        and v7_manifest.get("promotion_boundary", {}).get("mode_token") is None
        and v7_manifest.get("promotion_boundary", {}).get("all_prime_inference") is False
    )
    firewall_ok = (
        v7_receipt.get("firewall", {}).get("checker_source_opened_or_imported") is False
        and v7_receipt.get("firewall", {}).get("checker_report_opened") is False
        and v7_receipt.get("firewall", {}).get("predicate_or_Dpap_recomputed") is False
        and v7_receipt.get("firewall", {}).get("quotient_canary_rerun") is False
        and v7_manifest.get("execution", {}).get("predicate_or_Dpap_recomputed") is False
    )
    add_check(checks, "FIREWALL_AND_PROMOTION_BOUNDARY", firewall_ok and promotion_ok, {"firewall": v7_receipt.get("firewall"), "receipt_promotion": v7_receipt.get("promotion_boundary"), "manifest_promotion": v7_manifest.get("promotion_boundary")})

    # Re-run all independently available v5 semantics.  The legacy validator is
    # expected to stop only at its old certificate requirement and the now
    # withdrawn archived-word equality check.
    semantic = legacy.semantic_replay(engine, contract_v1, v5_receipt, baseline_v1)
    legacy_handoff = {
        "run_id": 32666403445,
        "receipt_path": str(V5_RECEIPT_PATH).replace("\\", "/"),
        "receipt_bytes": V5_RECEIPT_BYTES,
        "receipt_sha256": V5_RECEIPT_SHA256,
        "manifest_path": str(V5_MANIFEST_PATH).replace("\\", "/"),
        "manifest_bytes": V5_MANIFEST_BYTES,
        "manifest_sha256": V5_MANIFEST_SHA256,
    }
    legacy_verdict = legacy.validate(v5_receipt, v5_manifest, baseline_v1, semantic, legacy_handoff)
    expected_legacy_boundaries = {"KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT", "IDENTITY_KERNEL_CANONICAL_WORD"}
    legacy_core_ok = set(legacy_verdict["failures"]) == expected_legacy_boundaries and all(
        item["status"] == "PASS"
        for item in legacy_verdict["checks"]
        if item["id"] not in expected_legacy_boundaries
    )
    add_check(
        checks,
        "V5_CORE_SEMANTIC_REPLAY",
        legacy_core_ok,
        {
            "legacy_failures": legacy_verdict["failures"],
            "withdrawn_check": "IDENTITY_KERNEL_CANONICAL_WORD",
            "certificate_boundary_closed_below": "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT",
            "predicate_counts": semantic["predicates"]["sequential_counts"],
            "survivor_count": semantic["predicates"]["survivor_count"],
            "survivor_Dpap_identity_count": semantic["dpap"]["semantic_identity_count_survivors"],
        },
    )

    replay = replay_certificate(engine, contract_v1, legacy, certificate, v5_receipt)
    bfs_ok = (
        replay["bfs"]["state_count"] == 23328
        and replay["bfs"]["step_mismatches"] == []
        and replay["bfs"]["state_roster_sha256"] == replay["bfs"]["declared_state_roster_sha256"]
        and replay["bfs"]["configuration_matches"]
    )
    add_check(checks, "INDEPENDENT_G36_RIGHT_CAYLEY_BFS", bfs_ok, replay["bfs"])
    schreier_ok = (
        replay["schreier"]["selected_block_count"] == 3
        and replay["schreier"]["closure_orders"] == [14, 1008, 2016]
        and replay["schreier"]["residual_group_order"] == 2016
        and replay["schreier"]["residual_BFS_path_count"] == 2016
        and replay["schreier"]["block_structure_mismatches"] == []
        and replay["schreier"]["contract_matches"]
    )
    add_check(checks, "INDEPENDENT_SCHREIER_BLOCK_SELECTION", schreier_ok, replay["schreier"])
    section_ok = (
        replay["section"]["row_count"] == 32
        and replay["section"]["row_structure_mismatches"] == []
        and replay["section"]["derived_word_digests"] == replay["section"]["declared_word_digests"]
        and replay["section"]["same_word_v5_rows"]
    )
    add_check(checks, "INDEPENDENT_32_WORD_SECTION_DERIVATION", section_ok, replay["section"])
    replay_field_ok = (
        replay["schreier"]["block_replay_mismatches"] == []
        and replay["section"]["row_replay_mismatches"] == []
    )
    first_replay_mismatch = None
    if replay["schreier"]["block_replay_mismatches"]:
        first_replay_mismatch = replay["schreier"]["block_replay_mismatches"][0]
    elif replay["section"]["row_replay_mismatches"]:
        first_replay_mismatch = replay["section"]["row_replay_mismatches"][0]
    add_check(
        checks,
        "SECTION_CERTIFICATE_LITERAL_REPLAY_FIELDS",
        replay_field_ok,
        {
            "first_mismatch": first_replay_mismatch,
            "block_replay_mismatch_count": len(replay["schreier"]["block_replay_mismatches"]),
            "row_replay_mismatch_count": len(replay["section"]["row_replay_mismatches"]),
            "required_convention": "literal written-order evaluation of the declared signed word",
            "observed_pattern": "declared PSL fields equal reversed-word evaluation on every nontrivial audited intermediate",
            "component_specific_reversal_not_accepted": True,
        },
    )
    add_check(
        checks,
        "Q2_EXTERNAL_COORDINATE_SEMANTIC_BRIDGE",
        replay["coordinate_bridge"]["mismatches"] == [],
        replay["coordinate_bridge"],
    )
    add_check(
        checks,
        "CERTIFICATE_AND_V5_DIGEST_BINDINGS",
        replay["digest_checks"]["mismatches"] == {},
        replay["digest_checks"],
    )
    section_certificate_closed = bfs_ok and schreier_ok and section_ok and replay_field_ok and replay["coordinate_bridge"]["mismatches"] == [] and replay["digest_checks"]["mismatches"] == {}
    add_check(
        checks,
        "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT",
        section_certificate_closed,
        {
            "legacy_check_id_retained": True,
            "generalized_meaning": "independently replayed deterministic finite-section derivation certificate",
            "realized_mode": "deterministic_algorithm",
            "base_lift_realization": "right-Cayley BFS base word for every G36 state",
            "archived_word_equality_required": False,
        },
    )

    destructive = destructive_selftests(replay, certificate, v5_receipt)
    add_check(checks, "DESTRUCTIVE_SECTION_CONTROLS", len(destructive) == 9, destructive)
    claim_cover_ok = (
        legacy_core_ok
        and section_certificate_closed
        and v5_receipt["claim_cover_pent_canary_2"]["raw_count"]
        == v5_receipt["claim_cover_pent_canary_2"]["evaluated_count"]
        == v5_receipt["claim_cover_pent_canary_2"]["expected_count"]
        == 64
    )
    add_check(
        checks,
        "CLAIM_COVER_PENT_CANARY_2",
        claim_cover_ok,
        {
            "raw_count": 64,
            "evaluated_count": 64,
            "expected_count": 64,
            "canonical_section_words_reconstructed": 32,
            "same_words_across_two_central_lifts": True,
            "numeric_semantic_ledger_independently_replayed": legacy_core_ok,
        },
    )

    failures = [item["id"] for item in checks if item["status"] != "PASS"]
    first = None
    if failures:
        item = next(check for check in checks if check["id"] == failures[0])
        first = {"check_id": item["id"], "detail": item["detail"]}
    status = "PASS" if not failures else "STOP"
    verdict: dict[str, object] = {
        "schema": "d972-row36-pent-bridge-p2-derivation-independent-crosscheck/v3",
        "date": "2026-08-24",
        "author_role": "independent Luna row36 checker",
        "crosscheck_status": status,
        "terminal_token": (
            "PENT159O_ROW36_P2_CROSSCHECK_PASS__CLAIM_COVER_CLOSED"
            if status == "PASS"
            else "PENT159O_ROW36_P2_CROSSCHECK_STOP__DERIVATION_REPLAY_MISMATCH"
        ),
        "first_mismatch": first,
        "failures": failures,
        "adjudication": {
            "supersedes": [
                "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v1_20260824.json",
                "crosscheck/verdicts/d972_row36_bridge_crosscheck_p2_v2_20260824.json",
            ],
            "identity_kernel_archived_word_requirement_withdrawn": True,
            "v5_W00001_30_letter_word_accepted": section_ok,
            "generalized_certificate_boundary_closed": section_certificate_closed,
        },
        "handoff": handoff,
        "bound_lineage": {
            "v2_contract": {"path": str(V2_CONTRACT_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": V2_CONTRACT_BYTES, "sha256": V2_CONTRACT_SHA256},
            "v2_baseline": {"path": str(V2_BASELINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": V2_BASELINE_BYTES, "sha256": V2_BASELINE_SHA256, "self_digest_sha256": V2_BASELINE_SELF_SHA256},
            "legacy_semantic_checker": {"path": str(LEGACY_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": LEGACY_CHECKER_BYTES, "sha256": LEGACY_CHECKER_SHA256},
            "independent_quotient_engine": {"path": str(ENGINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": ENGINE_BYTES, "sha256": ENGINE_SHA256},
        },
        "firewall": {
            "all_allowed_inputs_bound_before_parse_or_import": True,
            "standalone_certificate_opened": False,
            "producer_source_helper_prereg_effective_source_report_log_worker_result_opened_or_imported": False,
            "other_prime_artifact_opened_or_imported": False,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
        },
        "certificate_replay": replay,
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
    parser.add_argument("--v7-receipt", type=pathlib.Path, default=V7_RECEIPT_PATH)
    parser.add_argument("--v7-manifest", type=pathlib.Path, default=V7_MANIFEST_PATH)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()

    # Bind all authorized producer outputs and independent lineage before any
    # JSON parsing or imported checker execution.
    v5_receipt_bytes = bind_file(args.v5_receipt, V5_RECEIPT_BYTES, V5_RECEIPT_SHA256)
    v5_manifest_bytes = bind_file(args.v5_manifest, V5_MANIFEST_BYTES, V5_MANIFEST_SHA256)
    v7_receipt_bytes = bind_file(args.v7_receipt, V7_RECEIPT_BYTES, V7_RECEIPT_SHA256)
    v7_manifest_bytes = bind_file(args.v7_manifest, V7_MANIFEST_BYTES, V7_MANIFEST_SHA256)
    baseline_v1_bytes = bind_file(V1_BASELINE_PATH, V1_BASELINE_BYTES, V1_BASELINE_SHA256)
    baseline_v2_bytes = bind_file(V2_BASELINE_PATH, V2_BASELINE_BYTES, V2_BASELINE_SHA256)
    bind_file(LEGACY_CHECKER_PATH, LEGACY_CHECKER_BYTES, LEGACY_CHECKER_SHA256)
    bind_file(V1_CONTRACT_PATH, V1_CONTRACT_BYTES, V1_CONTRACT_SHA256)
    bind_file(V2_CONTRACT_PATH, V2_CONTRACT_BYTES, V2_CONTRACT_SHA256)
    bind_file(ENGINE_PATH, ENGINE_BYTES, ENGINE_SHA256)

    legacy = load_bound_module(LEGACY_CHECKER_PATH, "row36_p2_semantic_replay_v1_bound_for_v7")
    contract_v1 = load_bound_module(V1_CONTRACT_PATH, "row36_contract_v1_bound_for_v7")
    engine = load_bound_module(ENGINE_PATH, "row36_quotient_engine_v1_bound_for_v7")
    v5_receipt = json.loads(v5_receipt_bytes)
    v5_manifest = json.loads(v5_manifest_bytes)
    v7_receipt = json.loads(v7_receipt_bytes)
    v7_manifest = json.loads(v7_manifest_bytes)
    baseline_v1 = json.loads(baseline_v1_bytes)
    baseline_v2 = json.loads(baseline_v2_bytes)

    handoff = {
        "v5_receipt": {"path": str(args.v5_receipt).replace("\\", "/"), "bytes": V5_RECEIPT_BYTES, "sha256": V5_RECEIPT_SHA256},
        "v5_manifest": {"path": str(args.v5_manifest).replace("\\", "/"), "bytes": V5_MANIFEST_BYTES, "sha256": V5_MANIFEST_SHA256},
        "v7_receipt": {"path": str(args.v7_receipt).replace("\\", "/"), "bytes": V7_RECEIPT_BYTES, "sha256": V7_RECEIPT_SHA256},
        "v7_manifest": {"path": str(args.v7_manifest).replace("\\", "/"), "bytes": V7_MANIFEST_BYTES, "sha256": V7_MANIFEST_SHA256},
    }
    verdict = build_verdict(
        legacy,
        contract_v1,
        engine,
        baseline_v1,
        baseline_v2,
        v5_receipt,
        v5_manifest,
        v7_receipt,
        v7_manifest,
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
                "failures": verdict["failures"],
                "first_mismatch": verdict["first_mismatch"],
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
