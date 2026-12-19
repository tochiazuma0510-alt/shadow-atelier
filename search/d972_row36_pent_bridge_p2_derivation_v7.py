#!/usr/bin/env python3
"""Producer-side canonical-section derivation certificate for p2 row 36.

This is a certificate-only repair.  It preserves byte-for-byte the canonical
32-word section frozen in the p2-v5 preregistration and binds the 64-row
predicate receipt emitted by run 32666403445.  It does not evaluate a row
predicate, a coface, or a quotient canary.
"""

from __future__ import annotations

import hashlib
import json
import sys
from collections import deque
from pathlib import Path
from typing import Any, Sequence

import d972_row36_pent_bridge_common_v1 as base


VERSION = 7
DATE = base.DATE

PREREG_PATH = "search/certs/d972_row36_pent_bridge_p2_prereg_v5_20260824.json"
BASE_RECEIPT_PATH = (
    "ci/row36_p2_v6_artifacts_32666403445/"
    "d972_row36_pent_bridge_p2_receipt_v5_20260824.json"
)
BASE_MANIFEST_PATH = (
    "ci/row36_p2_v6_artifacts_32666403445/"
    "d972_row36_pent_bridge_p2_manifest_v5_20260824.json"
)
BASE_RESULT_PATH = (
    "ci/row36_p2_v6_artifacts_32666403445/"
    "d972_row36_pent_bridge_p2_dpap_results_v5_20260824.json"
)
SOURCE_PATH = "search/d972_row36_pent_bridge_p2_derivation_v7.py"

CERT_PATH = (
    "search/certs/"
    "d972_row36_pent_bridge_p2_canonical_section_certificate_v7_20260824.json"
)
RECEIPT_PATH = (
    "search/certs/"
    "d972_row36_pent_bridge_p2_derivation_receipt_v7_20260824.json"
)
MANIFEST_PATH = (
    "search/certs/"
    "d972_row36_pent_bridge_p2_derivation_manifest_v7_20260824.json"
)

FROZEN_PINS: dict[str, tuple[int, str]] = {
    PREREG_PATH: (
        114911,
        "bf58d269fa587c693dd3ab9872129fdc695fe141e37d5c2582b858227bf056d9",
    ),
    BASE_RECEIPT_PATH: (
        218337,
        "a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1",
    ),
    BASE_MANIFEST_PATH: (
        5213,
        "e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216",
    ),
    BASE_RESULT_PATH: (
        24601,
        "6a9e676642b18124a01b65b57fdafda8c53aba49aa47d33910d3eb1261aee97f",
    ),
}


Joint = tuple[base.G, base.Perm, bytes]
Residual = tuple[base.Perm, bytes]


def decode_g(value: Sequence[Sequence[int]]) -> base.G:
    base.require(len(value) == 3 and all(len(row) == 2 for row in value),
                 "DERIVATION_DECODE_G36")
    return tuple((int(row[0]), int(row[1])) for row in value)  # type: ignore[return-value]


def decode_perm(value: Sequence[int]) -> base.Perm:
    base.require(len(value) == 9, "DERIVATION_DECODE_PSL")
    return tuple(int(x) - 1 for x in value)


def decode_joint(value: dict[str, Any], qcol: base.PcCollector) -> Joint:
    return (decode_g(value["g36"]), decode_perm(value["psl_one_line"]),
            qcol.coord(value["Qp_coords"]))


def residual_json(value: Residual) -> dict[str, Any]:
    return {"psl_one_line": base.encode_perm(value[0]),
            "Q2_coords": list(value[1])}


def raw_sha(value: Any) -> str:
    return hashlib.sha256(base.canonical_bytes(value)).hexdigest()


def detailed_schreier(
    words: dict[base.G, tuple[int, ...]],
    psl_values: dict[base.G, base.Perm],
    q_values: dict[base.G, bytes],
    qcol: base.PcCollector,
    qmarks: Sequence[bytes],
    expected_order: int,
) -> tuple[list[tuple[Residual, tuple[int, ...]]], list[dict[str, Any]]]:
    edge_steps = (
        (1, base.gx(36), base.X_PSL, qmarks[0]),
        (-1, base.ginv(base.gx(36), 36), base.pinv(base.X_PSL),
         qcol.inverse(qmarks[0])),
        (2, base.gy(36), base.Y_PSL, qmarks[1]),
        (-2, base.ginv(base.gy(36), 36), base.pinv(base.Y_PSL),
         qcol.inverse(qmarks[1])),
    )
    identity: Residual = (base.PSL_ID, qcol.one())
    chosen: list[tuple[Residual, tuple[int, ...]]] = []
    current_closure = {identity}
    rows: list[dict[str, Any]] = []
    bfs_index = {value: index for index, value in enumerate(words)}

    for current in words:
        for letter, step_g, step_p, step_q in edge_steps:
            nxt = base.gmul(current, step_g, 36)
            residual = (
                base.pmul(base.pmul(psl_values[current], step_p),
                          base.pinv(psl_values[nxt])),
                qcol.mul(qcol.mul(q_values[current], step_q),
                         qcol.inverse(q_values[nxt])),
            )
            if residual in current_closure:
                continue
            unreduced = (words[current] + (letter,) +
                         base.inverse_word(words[nxt]))
            kernel_word = base.reduce_word(unreduced)
            replay = base.eval_joint(kernel_word, qcol, qmarks)
            base.require(replay[0] == base.gid(),
                         "DERIVATION_SCHREIER_G36", str(len(chosen) + 1))
            base.require((replay[1], replay[2]) == residual,
                         "DERIVATION_SCHREIER_RESIDUAL", str(len(chosen) + 1))
            chosen.append((residual, kernel_word))
            current_closure = base.residual_closure(
                [row[0] for row in chosen], qcol, expected_order
            )
            inverse_residual = base.residual_inv(residual, qcol)
            inverse_word = base.inverse_word(kernel_word)
            inverse_replay = base.eval_joint(inverse_word, qcol, qmarks)
            base.require(inverse_replay[0] == base.gid() and
                         (inverse_replay[1], inverse_replay[2]) == inverse_residual,
                         "DERIVATION_SCHREIER_INVERSE", str(len(chosen)))
            rows.append({
                "block_index_one_based": len(chosen),
                "source_edge": {
                    "current_BFS_index_zero_based": bfs_index[current],
                    "current_G36": base.encode_g(current),
                    "next_BFS_index_zero_based": bfs_index[nxt],
                    "next_G36": base.encode_g(nxt),
                    "signed_letter": letter,
                },
                "construction": (
                    "free_reduce(BFS_word(current) || [signed_letter] || "
                    "inverse_word(BFS_word(next)))"
                ),
                "unreduced_signed_xy": list(unreduced),
                "unreduced_sha256": base.digest(list(unreduced)),
                "positive_signed_F2_preimage_word": list(kernel_word),
                "positive_word_sha256": base.digest(list(kernel_word)),
                "positive_replay": {
                    "G36": base.encode_g(replay[0]),
                    **residual_json(residual),
                },
                "negative_signed_F2_preimage_word": list(inverse_word),
                "negative_word_sha256": base.digest(list(inverse_word)),
                "negative_replay": {
                    "G36": base.encode_g(inverse_replay[0]),
                    **residual_json(inverse_residual),
                },
                "generated_residual_closure_order": len(current_closure),
            })
            if len(current_closure) == expected_order:
                return chosen, rows
    base.fail("DERIVATION_SCHREIER_NOT_SURJECTIVE", str(len(current_closure)))
    raise AssertionError


def replay_signed_path(path: Sequence[int], chosen: Sequence[tuple[Residual, tuple[int, ...]]],
                       qcol: base.PcCollector) -> Residual:
    out: Residual = (base.PSL_ID, qcol.one())
    for signed_index in path:
        value = chosen[abs(int(signed_index)) - 1][0]
        if signed_index < 0:
            value = base.residual_inv(value, qcol)
        out = base.residual_mul(out, value, qcol)
    return out


def build_certificate() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    input_pins = [base.file_pin(path, expected)
                  for path, expected in FROZEN_PINS.items()]
    authenticated_pins, canary = base.authenticate_inputs(2)
    prereg = base.load_json(PREREG_PATH)
    receipt = base.load_json(BASE_RECEIPT_PATH)
    manifest = base.load_json(BASE_MANIFEST_PATH)

    base.require(prereg.get("schema") == "d972-row36-pent-bridge-p2-prereg/v5" and
                 prereg.get("status") == "PREREGISTERED_BEFORE_ROW_PREDICATE_OUTCOME",
                 "DERIVATION_PREREG_SCHEMA_STATUS")
    base.require(receipt.get("schema") == "d972-row36-pent-bridge-p2-receipt/v5" and
                 receipt.get("terminal_token") ==
                 "PENT159O_ROW36_P2_PRODUCER_V5_CANDIDATE__CHECKER_REQUIRED",
                 "DERIVATION_BASE_RECEIPT_SCHEMA_STATUS")
    base.require(receipt.get("preregistration_pin") == input_pins[0],
                 "DERIVATION_RECEIPT_PREREG_BINDING")
    base.require(manifest.get("preregistration") == input_pins[0] and
                 manifest.get("producer_receipt", {}).get("sha256") ==
                 FROZEN_PINS[BASE_RECEIPT_PATH][1],
                 "DERIVATION_BASE_MANIFEST_BINDING")

    q2 = canary["quotients"]["Q2"]
    qcol = base.PcCollector(q2)
    qmarks = base.pc_marks(q2, qcol)
    words, psl_values, q_values = base.build_g36_transversal(qcol, qmarks)
    base.require(len(words) == prereg["enumeration_contract"]["G36_transversal_count"] == 23328,
                 "DERIVATION_BFS_ORDER")

    bfs_rows = [{
        "G36": base.encode_g(g),
        "signed_F2_word": list(words[g]),
        "PSL_replay": base.encode_perm(psl_values[g]),
        "Q2_replay": list(q_values[g]),
    } for g in words]
    bfs_steps = []
    for letter in (1, -1, 2, -2):
        replay = base.eval_joint((letter,), qcol, qmarks)
        bfs_steps.append({"signed_letter": letter,
                          "G36": base.encode_g(replay[0]),
                          "PSL_one_line": base.encode_perm(replay[1]),
                          "Q2_coords": list(replay[2])})

    expected_residual = int(prereg["enumeration_contract"][
        "Schreier_residual_expected_order"])
    chosen, block_rows = detailed_schreier(
        words, psl_values, q_values, qcol, qmarks, expected_residual
    )
    chosen_reference, trace_reference = base.select_schreier_generators(
        words, psl_values, q_values, qcol, qmarks, expected_residual
    )
    base.require(chosen == chosen_reference,
                 "DERIVATION_SCHREIER_REFERENCE_DRIFT")
    base.require(trace_reference == prereg["enumeration_contract"][
                     "Schreier_selected_generators"],
                 "DERIVATION_PREREG_SCHREIER_TRACE_DRIFT")
    correction_paths, blocks = base.residual_correction_paths(
        chosen, qcol, expected_residual
    )
    base.require(base.digest([list(x) for x in blocks]) ==
                 prereg["enumeration_contract"]["Schreier_block_roster_sha256"],
                 "DERIVATION_BLOCK_ROSTER_DIGEST")

    kernel_rows = prereg["joint_kernel_roster"]
    word_rows = prereg["canonical_word_roster"]
    base.require(len(kernel_rows) == len(word_rows) == 32,
                 "DERIVATION_WORD_ROSTER_COUNT")
    derivation_rows: list[dict[str, Any]] = []
    ordered_word_digests: list[str] = []
    for index, (kernel_row, frozen_word_row) in enumerate(zip(kernel_rows, word_rows)):
        base.require(kernel_row["z_index_zero_based"] == index and
                     frozen_word_row["word_id"] == kernel_row["word_id"] ==
                     f"W{index + 1:05d}", "DERIVATION_WORD_ORDER", str(index))
        final = decode_joint(kernel_row["jstar_z_joint_coords"], qcol)
        base_word = words[final[0]]
        base.require(list(base_word) == frozen_word_row["g36_base_word_signed_xy"],
                     "DERIVATION_BASE_WORD_DRIFT", str(index))
        base_replay = base.eval_joint(base_word, qcol, qmarks)
        base.require(base_replay == (final[0], psl_values[final[0]], q_values[final[0]]),
                     "DERIVATION_BASE_WORD_REPLAY", str(index))
        needed: Residual = (
            base.pinv(psl_values[final[0]]),
            qcol.mul(qcol.inverse(q_values[final[0]]), final[2]),
        )
        base.require(needed in correction_paths,
                     "DERIVATION_CORRECTION_PATH_MISSING", str(index))
        path = correction_paths[needed]
        base.require(list(path) ==
                     frozen_word_row["residual_block_path_signed_indices"],
                     "DERIVATION_CORRECTION_PATH_DRIFT", str(index))
        path_replay = replay_signed_path(path, chosen, qcol)
        base.require(path_replay == needed,
                     "DERIVATION_CORRECTION_PATH_REPLAY", str(index))
        expanded_segments: list[dict[str, Any]] = []
        concatenated = tuple(base_word)
        for position, signed_index in enumerate(path):
            block = blocks[abs(signed_index) - 1]
            signed_word = tuple(block) if signed_index > 0 else base.inverse_word(block)
            concatenated += signed_word
            expanded_segments.append({
                "path_position_zero_based": position,
                "signed_block_index": signed_index,
                "operation": "positive block" if signed_index > 0 else "inverse_word(block)",
                "signed_F2_word": list(signed_word),
                "word_sha256": base.digest(list(signed_word)),
            })
        canonical = base.reduce_word(concatenated)
        base.require(list(canonical) == frozen_word_row["canonical_signed_xy"],
                     "DERIVATION_CANONICAL_WORD_DRIFT", str(index))
        base.require(base.digest(list(canonical)) == frozen_word_row["word_sha256"],
                     "DERIVATION_CANONICAL_DIGEST_DRIFT", str(index))
        final_replay = base.eval_joint(canonical, qcol, qmarks)
        base.require(final_replay == final,
                     "DERIVATION_FINAL_JOINT_REPLAY", str(index))
        reduction = [0, base.encode_g(base.reduce_g36(final[0], 9)),
                     base.encode_perm(final[1])]
        base.require(reduction == base.TARGET_KEY,
                     "DERIVATION_FINAL_ROW36_REDUCTION", str(index))
        ordered_word_digests.append(frozen_word_row["word_sha256"])
        derivation_rows.append({
            "z_index_zero_based": index,
            "word_id": frozen_word_row["word_id"],
            "joint_kernel_coordinate": kernel_row["z_joint_coords"],
            "target_coset_joint_coordinate": kernel_row["jstar_z_joint_coords"],
            "G36_base_word_signed_xy": list(base_word),
            "G36_base_word_sha256": base.digest(list(base_word)),
            "G36_base_word_replay": base.encode_joint(base_replay),
            "required_residual_after_base_word": residual_json(needed),
            "signed_residual_block_path": list(path),
            "signed_residual_block_path_replay": residual_json(path_replay),
            "expanded_signed_block_segments": expanded_segments,
            "concatenation_before_free_reduce_signed_xy": list(concatenated),
            "concatenation_before_free_reduce_sha256": base.digest(list(concatenated)),
            "canonical_signed_xy_after_free_reduce": list(canonical),
            "canonical_word_sha256": frozen_word_row["word_sha256"],
            "canonical_joint_replay": base.encode_joint(final_replay),
            "exact_zero_based_row36_reduction": reduction,
            "exact_v5_preregistered_word_and_digest_match": True,
        })

    base.require(base.digest(word_rows) ==
                 prereg["coverage_freeze"]["canonical_word_roster_sha256"],
                 "DERIVATION_FROZEN_WORD_ROSTER_DIGEST")
    receipt_rows = receipt["predicate_ledger"]["complete_rows"]
    base.require(len(receipt_rows) == 64, "DERIVATION_RECEIPT_ROW_COUNT")
    for index, row in enumerate(receipt_rows):
        frozen_word = word_rows[index % 32]
        base.require(row["word_id"] == frozen_word["word_id"] and
                     row["word_sha256"] == frozen_word["word_sha256"] and
                     row["canonical_signed_source_word"] == frozen_word["canonical_signed_xy"] and
                     row["Dpap_same_word_sha256"] == frozen_word["word_sha256"],
                     "DERIVATION_RECEIPT_SAME_WORD_BINDING", str(index))

    target_replay = base.eval_joint(base.TARGET_WORD, qcol, qmarks)
    w1_replay = base.eval_joint(tuple(word_rows[0]["canonical_signed_xy"]), qcol, qmarks)
    base.require(target_replay == w1_replay == decode_joint(
                     kernel_rows[0]["jstar_z_joint_coords"], qcol),
                 "DERIVATION_ARCHIVED_AND_SECTION_REPLAY")

    certificate = {
        "schema": "d972-row36-pent-bridge-p2-canonical-section-certificate/v7",
        "date": DATE,
        "role": "Luna producer derivation certificate; helper-disjoint replay required",
        "scope": (
            "derivation of the exact p2-v5 32-word canonical section only; "
            "no quotient, row predicate, coface, or outcome recomputation"
        ),
        "Sol_math_ruling": {
            "archived_20_letter_word_is_a_frozen_row_witness_not_a_required_section_root": True,
            "deterministic_canonical_signed_section_and_exact_reduction_are_required": True,
            "exact_p2_v5_word_roster_preserved": True,
            "W00001_length": len(word_rows[0]["canonical_signed_xy"]),
            "W00001_sha256": word_rows[0]["word_sha256"],
            "archived_word_length": len(base.TARGET_WORD),
            "archived_word_sha256": base.TARGET_WORD_DIGEST,
            "W00001_and_archived_word_same_joint_image": True,
        },
        "frozen_bindings": {
            "preregistration": input_pins[0],
            "producer_receipt": input_pins[1],
            "producer_manifest": input_pins[2],
            "GAP_same_word_result": input_pins[3],
            "canary_and_authorized_verdict_pins": authenticated_pins,
        },
        "G36_right_Cayley_BFS": {
            "root": {"G36": base.encode_g(base.gid()), "signed_F2_word": [],
                     "PSL_one_line": base.encode_perm(base.PSL_ID),
                     "Q2_coords": list(qcol.one())},
            "ordered_steps": bfs_steps,
            "multiplication_side": "right",
            "queue": "FIFO",
            "tie_rule": (
                "first discovery wins; process vertices in FIFO discovery order and "
                "outgoing signed letters in [1,-1,2,-2] order"
            ),
            "word_extension": "word(next)=word(current)||[signed_letter]",
            "state_count": len(bfs_rows),
            "ordered_G36_state_roster_sha256": base.digest(
                [row["G36"] for row in bfs_rows]
            ),
            "ordered_full_replay_roster_sha256": base.digest(bfs_rows),
        },
        "ordered_signed_Schreier_block_preimages": block_rows,
        "Schreier_contract": {
            "edge_scan_order": (
                "G36 BFS discovery order, then signed letters [1,-1,2,-2]"
            ),
            "selection_rule": (
                "select the first edge residual outside the closure generated by "
                "previously selected residuals"
            ),
            "residual_group": "PSL(2,8) x ker(Q2 -> C2)",
            "expected_and_reconstructed_order": expected_residual,
            "selected_block_count": len(block_rows),
            "block_roster_sha256": base.digest([list(x) for x in blocks]),
            "signed_path_step_order": (
                "+block1,-block1,+block2,-block2,... in right-Cayley FIFO BFS"
            ),
            "complete_residual_path_count": len(correction_paths),
        },
        "canonical_section_formula": {
            "formula": (
                "free_reduce(G36_base_word || signed_block(path[1]) || ... || "
                "signed_block(path[n]))"
            ),
            "signed_block_positive": "stored positive signed F2 preimage word",
            "signed_block_negative": (
                "inverse_word(block): reverse letter order and negate every letter"
            ),
            "free_reduce": (
                "single left-to-right stack; cancel only adjacent a,-a pairs"
            ),
            "kernel_coordinate_order": (
                "lexicographic flattened L code, then Hall vector (a,b,e,d,h)"
            ),
        },
        "per_kernel_coordinate_derivation": derivation_rows,
        "ordered_resulting_word_digests": ordered_word_digests,
        "ordered_resulting_word_digests_sha256": base.digest(ordered_word_digests),
        "frozen_canonical_word_roster_sha256": base.digest(word_rows),
        "frozen_raw_64_row_roster_sha256": base.digest(prereg["raw_rows"]),
        "receipt_same_word_64_of_64": True,
        "receipt_complete_rows_sha256": base.digest(receipt_rows),
        "outcome_fields_imported_but_not_recomputed": True,
        "independent_helper_disjoint_replay_pending": True,
        "promotion_boundary": {"mode_token": None, "K2_name": None,
                               "all_prime_inference": False},
        "terminal_token": (
            "PENT159O_ROW36_P2_V7_CANONICAL_SECTION_DERIVATION_"
            "CANDIDATE__CHECKER_REQUIRED"
        ),
    }
    return certificate, input_pins


def main() -> int:
    try:
        certificate, input_pins = build_certificate()
        certificate_pin = base.immutable_write(CERT_PATH, certificate)
        source_pins = [base.file_pin("search/d972_row36_pent_bridge_common_v1.py"),
                       base.file_pin(SOURCE_PATH)]
        receipt = {
            "schema": "d972-row36-pent-bridge-p2-derivation-receipt/v7",
            "date": DATE,
            "role": "Luna producer certificate addendum; independent checker required",
            "status": "CANDIDATE_DERIVATION_CERTIFICATE__CHECKER_REQUIRED",
            "scope": "canonical-section derivation only; exact v5 roster and outcomes preserved",
            "firewall": {
                "checker_source_opened_or_imported": False,
                "checker_report_opened": False,
                "authorized_frozen_verdict_only": base.CANARY_VERDICT[2],
                "predicate_or_Dpap_recomputed": False,
                "quotient_canary_rerun": False,
                "GAP_or_NQ_invoked": False,
            },
            "source_pins": source_pins,
            "frozen_input_pins": input_pins,
            "canonical_section_certificate_pin": certificate_pin,
            "canonical_section_derivation_certificate": certificate,
            "independent_helper_disjoint_replay_pending": True,
            "promotion_boundary": {"mode_token": None, "K2_name": None,
                                   "all_prime_inference": False},
            "terminal_token": (
                "PENT159O_ROW36_P2_V7_DERIVATION_RECEIPT_"
                "CANDIDATE__CHECKER_REQUIRED"
            ),
        }
        receipt_pin = base.immutable_write(RECEIPT_PATH, receipt)
        manifest = {
            "schema": "d972-row36-pent-bridge-p2-derivation-manifest/v7",
            "date": DATE,
            "role": "immutable producer derivation-manifest addendum",
            "scope": "certificate-only repair; no p2-v5 word, row, or outcome change",
            "source_pins": source_pins,
            "frozen_input_pins": input_pins,
            "canonical_section_certificate": certificate_pin,
            "producer_derivation_receipt": receipt_pin,
            "checker_handoff_allowlist": [RECEIPT_PATH, MANIFEST_PATH],
            "checker_handoff_forbidden": [
                "producer source", "producer logs", "producer report",
                "GAP worker/result", "other checker artifacts",
            ],
            "execution": {
                "command": "python search/d972_row36_pent_bridge_p2_derivation_v7.py",
                "local_deterministic": True,
                "GHA_required": False,
                "predicate_or_Dpap_recomputed": False,
                "quotient_canary_rerun": False,
            },
            "promotion_boundary": {
                "independent_helper_disjoint_replay_required": True,
                "mode_token": None, "K2_name": None,
                "all_prime_inference": False,
            },
            "terminal_token": "PENT159O_ROW36_P2_V7_DERIVATION_MANIFEST_FROZEN",
        }
        manifest_pin = base.immutable_write(MANIFEST_PATH, manifest)
        print("PENT159O_ROW36_P2_V7_CERTIFICATE_WRITTEN "
              f"path={certificate_pin['path']} bytes={certificate_pin['bytes']} "
              f"sha256={certificate_pin['sha256']}")
        print("PENT159O_ROW36_P2_V7_RECEIPT_WRITTEN "
              f"path={receipt_pin['path']} bytes={receipt_pin['bytes']} "
              f"sha256={receipt_pin['sha256']}")
        print("PENT159O_ROW36_P2_V7_MANIFEST_WRITTEN "
              f"path={manifest_pin['path']} bytes={manifest_pin['bytes']} "
              f"sha256={manifest_pin['sha256']}")
        print("PENT159O_ROW36_P2_V7_FINAL DERIVATION_CANDIDATE_CHECKER_REQUIRED")
        return 0
    except base.ProducerStop as exc:
        print(f"PENT159O_ROW36_P2_V7_STATE_STOP {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
