#!/usr/bin/env python3
"""Typed permutation-serialization bridge for the p2 row36 derivation.

This is a certificate-only extension of the frozen v7 derivation.  It preserves
the exact p2-v5 32-word/64-row roster and does not evaluate any row predicate,
coface, Dpap value, or quotient.  The only repair is to make explicit that PSL
one-line arrays use GAP's right-action product, while G36 and Q2 coordinates use
their ordinary abstract products.
"""

from __future__ import annotations

import hashlib
import sys
from typing import Any, Sequence

import d972_row36_pent_bridge_common_v1 as base
import d972_row36_pent_bridge_p2_derivation_v7 as v7


DATE = base.DATE
SOURCE_PATH = "search/d972_row36_pent_bridge_p2_derivation_v8.py"
CERT_PATH = (
    "search/certs/"
    "d972_row36_pent_bridge_p2_canonical_section_certificate_v8_20260824.json"
)
RECEIPT_PATH = (
    "search/certs/"
    "d972_row36_pent_bridge_p2_derivation_receipt_v8_20260824.json"
)
MANIFEST_PATH = (
    "search/certs/"
    "d972_row36_pent_bridge_p2_derivation_manifest_v8_20260824.json"
)

V7_PINS: dict[str, tuple[int, str]] = {
    "search/d972_row36_pent_bridge_p2_derivation_v7.py": (
        24756,
        "a5a8a8f83326ec0c78040eecf8c65e446db96f5adb782561667b39a3cdd231a4",
    ),
    "search/certs/d972_row36_pent_bridge_p2_canonical_section_certificate_v7_20260824.json": (
        96216,
        "d118b46671b4d71ed0a6d60bee8f58bc6bdd716d90ac55a0bab97570a8118e41",
    ),
    "search/certs/d972_row36_pent_bridge_p2_derivation_receipt_v7_20260824.json": (
        98365,
        "1eab7c226f04d650f880a16b8d412bdf1b76120f26b0ea8ca6c2252536025219",
    ),
    "search/certs/d972_row36_pent_bridge_p2_derivation_manifest_v7_20260824.json": (
        2419,
        "442f2594e566ca5142fa2da88b378ff37e3a21944bd2e0f8dad9d8cfbabb55f3",
    ),
}


def left_function_compose(left: base.Perm, right: base.Perm) -> base.Perm:
    """Standard function composition left after right: (left o right)(i)."""
    base.require(len(left) == len(right), "P2_V8_PERM_WIDTH")
    return tuple(left[right[i]] for i in range(len(left)))


def signed_psl_factor(letter: int) -> base.Perm:
    base.require(letter in (-2, -1, 1, 2), "P2_V8_SIGNED_LETTER", str(letter))
    value = (base.X_PSL, base.Y_PSL)[abs(letter) - 1]
    return value if letter > 0 else base.pinv(value)


def standard_left_replay(iteration: Sequence[int]) -> base.Perm:
    out = base.PSL_ID
    for letter in iteration:
        out = left_function_compose(out, signed_psl_factor(int(letter)))
    return out


def typed_replay(word: Sequence[int], qcol: base.PcCollector,
                 qmarks: Sequence[bytes]) -> tuple[dict[str, Any], tuple[Any, ...]]:
    fixed = tuple(int(x) for x in word)
    joint = base.eval_joint(fixed, qcol, qmarks)
    right_action = joint[1]
    naive_left_written = standard_left_replay(fixed)
    left_parser_bridge = standard_left_replay(tuple(reversed(fixed)))
    base.require(right_action == left_parser_bridge,
                 "P2_V8_RIGHT_ACTION_SERIALIZATION_BRIDGE", base.digest(list(fixed)))
    row = {
        "fixed_abstract_signed_F2_word": list(fixed),
        "fixed_word_sha256": base.digest(list(fixed)),
        "same_word_for_all_components": True,
        "G36_natural_written_order_replay": base.encode_g(joint[0]),
        "PSL_typed_replay": {
            "one_line_indexing": "one-based images in stored JSON",
            "native_product": "GAP right action: right_mul(a,b)[i]=b[a[i]]",
            "right_action_written_order": base.encode_perm(right_action),
            "standard_left_function_written_order_diagnostic":
                base.encode_perm(naive_left_written),
            "standard_left_function_reverse_factor_iteration_bridge":
                base.encode_perm(left_parser_bridge),
            "bridge_law": (
                "the fixed abstract word is unchanged; a standard left-function "
                "array parser must iterate its factors from last to first to encode "
                "the same GAP right-action product"
            ),
            "right_action_equals_left_parser_bridge": True,
            "semantic_word_reversal_performed": False,
        },
        "Q2_natural_written_order_replay": list(joint[2]),
    }
    return row, joint


def require_declared_joint(actual: tuple[Any, ...], declared: dict[str, Any],
                           q_key: str, code: str) -> None:
    g_key = "G36" if "G36" in declared else "g36"
    base.require(base.encode_g(actual[0]) == declared[g_key] and
                 base.encode_perm(actual[1]) == declared["psl_one_line"] and
                 list(actual[2]) == declared[q_key], code)


def build_v8_certificate() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    v7_pins = [base.file_pin(path, expected) for path, expected in V7_PINS.items()]
    v7_certificate, frozen_input_pins = v7.build_certificate()
    disk_v7 = base.load_json(
        "search/certs/d972_row36_pent_bridge_p2_canonical_section_certificate_v7_20260824.json"
    )
    base.require(v7_certificate == disk_v7, "P2_V8_V7_CERTIFICATE_REBUILD_DRIFT")

    _, canary = base.authenticate_inputs(2)
    q2 = canary["quotients"]["Q2"]
    qcol = base.PcCollector(q2)
    qmarks = base.pc_marks(q2, qcol)

    # Exhaustive typed replay of the complete frozen G36 right-Cayley section.
    # This is still certificate-only: it evaluates neither row predicates nor
    # any B4/PB4 coface.  The edge gate is the concrete anti-isomorphism check
    # beta(p star_R q)=beta(q) o beta(p), with beta the identity on arrays.
    words, psl_values, q_values = base.build_g36_transversal(qcol, qmarks)
    base.require(len(words) == 23328, "P2_V8_BFS_STATE_COUNT")
    bfs_index = {state: index for index, state in enumerate(words)}
    edge_steps = (
        (1, base.gx(36), base.X_PSL, qmarks[0]),
        (-1, base.ginv(base.gx(36), 36), base.pinv(base.X_PSL),
         qcol.inverse(qmarks[0])),
        (2, base.gy(36), base.Y_PSL, qmarks[1]),
        (-2, base.ginv(base.gy(36), 36), base.pinv(base.Y_PSL),
         qcol.inverse(qmarks[1])),
    )
    bfs_rows_again: list[dict[str, Any]] = []
    edge_hasher = hashlib.sha256()
    edge_count = 0
    for state, word in words.items():
        direct = base.eval_joint(word, qcol, qmarks)
        base.require(direct == (state, psl_values[state], q_values[state]),
                     "P2_V8_BFS_DIRECT_REPLAY", str(bfs_index[state]))
        bfs_rows_again.append({
            "G36": base.encode_g(state),
            "signed_F2_word": list(word),
            "PSL_replay": base.encode_perm(direct[1]),
            "Q2_replay": list(direct[2]),
        })
        for letter, step_g, step_p, step_q in edge_steps:
            target_g = base.gmul(state, step_g, 36)
            target_p = base.pmul(psl_values[state], step_p)
            target_q = qcol.mul(q_values[state], step_q)
            appended = tuple(word) + (letter,)
            appended_direct = base.eval_joint(appended, qcol, qmarks)
            base.require(appended_direct == (target_g, target_p, target_q),
                         "P2_V8_BFS_EDGE_DIRECT_REPLAY",
                         repr((bfs_index[state], letter)))
            base.require(target_p == left_function_compose(step_p,
                                                           psl_values[state]),
                         "P2_V8_ANTI_ISOMORPHISM_EDGE",
                         repr((bfs_index[state], letter)))
            edge_row = {
                "source_BFS_index_zero_based": bfs_index[state],
                "signed_letter": letter,
                "target_BFS_index_zero_based": bfs_index[target_g],
                "appended_word_sha256": base.digest(list(appended)),
                "G36": base.encode_g(target_g),
                "PSL_GAP_right_action_one_line": base.encode_perm(target_p),
                "Q2_coords": list(target_q),
            }
            edge_hasher.update(base.canonical_bytes(edge_row))
            edge_count += 1
    base.require(len(bfs_rows_again) == 23328 and edge_count == 93312,
                 "P2_V8_BFS_EDGE_COVER",
                 repr((len(bfs_rows_again), edge_count)))
    base.require(base.digest(bfs_rows_again) ==
                 v7_certificate["G36_right_Cayley_BFS"]
                               ["ordered_full_replay_roster_sha256"],
                 "P2_V8_BFS_V7_DIGEST_DRIFT")

    expected_residual = int(v7_certificate["Schreier_contract"]
                                          ["expected_and_reconstructed_order"])
    chosen_again, blocks_again = v7.detailed_schreier(
        words, psl_values, q_values, qcol, qmarks, expected_residual
    )
    base.require(blocks_again ==
                 v7_certificate["ordered_signed_Schreier_block_preimages"],
                 "P2_V8_BLOCK_ROSTER_REBUILD_DRIFT")
    closure_orders = [int(row["generated_residual_closure_order"])
                      for row in blocks_again]
    base.require(closure_orders == [14, 1008, 2016],
                 "P2_V8_BLOCK_CLOSURE_LADDER", repr(closure_orders))
    correction_paths_again, correction_blocks_again = \
        base.residual_correction_paths(chosen_again, qcol, expected_residual)
    base.require(len(correction_paths_again) == 2016 and
                 len(correction_blocks_again) == 3,
                 "P2_V8_CORRECTION_PATH_COVER")
    path_rows = [{
        "residual": v7.residual_json(residual),
        "signed_block_path": list(path),
    } for residual, path in correction_paths_again.items()]
    exhaustive_audit = {
        "typed_anti_isomorphism": (
            "beta is identity on one-line arrays from RightActionPerm9 to "
            "PermConv9^op; beta(p star_R q)=beta(q) o beta(p)"
        ),
        "beta_preserves_arrays": True,
        "abstract_source_word_G36_and_Q2_unchanged": True,
        "G36_BFS_states_directly_replayed": len(bfs_rows_again),
        "G36_BFS_state_roster_sha256": base.digest(bfs_rows_again),
        "right_Cayley_signed_edges_directly_replayed": edge_count,
        "right_Cayley_signed_edge_JSONL_sha256": edge_hasher.hexdigest(),
        "edge_order": "BFS state order, then signed letters [1,-1,2,-2]",
        "signed_Schreier_blocks": 6,
        "positive_block_closure_ladder": closure_orders,
        "residual_paths": len(correction_paths_again),
        "residual_path_signed_step_scans": len(correction_paths_again) * 6,
        "residual_path_ordered_roster_sha256": base.digest(path_rows),
        "residual_path_order": (
            "right-Cayley FIFO discovery using +block1,-block1,+block2,"
            "-block2,+block3,-block3"
        ),
        "all_gates_passed": True,
    }

    block_ledgers: list[dict[str, Any]] = []
    block_rows = v7_certificate["ordered_signed_Schreier_block_preimages"]
    base.require(len(block_rows) == 3, "P2_V8_BLOCK_COUNT", str(len(block_rows)))
    for block in block_rows:
        for sign in ("positive", "negative"):
            word = tuple(block[f"{sign}_signed_F2_preimage_word"])
            replay, actual = typed_replay(word, qcol, qmarks)
            require_declared_joint(actual, block[f"{sign}_replay"], "Q2_coords",
                                   "P2_V8_BLOCK_DECLARED_REPLAY")
            replay.update({
                "block_index_one_based": block["block_index_one_based"],
                "sign": sign,
                "declared_v7_replay_exact_match": True,
            })
            block_ledgers.append(replay)
    base.require(len(block_ledgers) == 6, "P2_V8_SIGNED_BLOCK_REPLAY_COUNT")

    row_ledgers: list[dict[str, Any]] = []
    derivations = v7_certificate["per_kernel_coordinate_derivation"]
    base.require(len(derivations) == 32, "P2_V8_DERIVATION_COUNT")
    for row in derivations:
        word_id = row["word_id"]
        base_word = tuple(row["G36_base_word_signed_xy"])
        base_ledger, base_actual = typed_replay(base_word, qcol, qmarks)
        require_declared_joint(base_actual, row["G36_base_word_replay"], "Qp_coords",
                               "P2_V8_BASE_WORD_DECLARED_REPLAY")
        base_ledger.update({"word_id": word_id,
                            "component_field": "G36_base_word_replay",
                            "declared_v7_replay_exact_match": True})
        row_ledgers.append(base_ledger)

        correction_unreduced = tuple(
            letter
            for segment in row["expanded_signed_block_segments"]
            for letter in segment["signed_F2_word"]
        )
        correction_word = base.reduce_word(correction_unreduced)
        correction_ledger, correction_actual = typed_replay(
            correction_word, qcol, qmarks
        )
        declared_residual = row["signed_residual_block_path_replay"]
        base.require(correction_actual[0] == base.gid() and
                     base.encode_perm(correction_actual[1]) ==
                     declared_residual["psl_one_line"] and
                     list(correction_actual[2]) == declared_residual["Q2_coords"],
                     "P2_V8_RESIDUAL_PATH_DECLARED_REPLAY", word_id)
        correction_ledger.update({
            "word_id": word_id,
            "component_field": "signed_residual_block_path_replay",
            "unreduced_concatenated_signed_blocks": list(correction_unreduced),
            "unreduced_concatenated_sha256": base.digest(list(correction_unreduced)),
            "free_reduction_preserves_typed_joint_replay": True,
            "declared_v7_replay_exact_match": True,
        })
        row_ledgers.append(correction_ledger)

        canonical_word = tuple(row["canonical_signed_xy_after_free_reduce"])
        canonical_ledger, canonical_actual = typed_replay(
            canonical_word, qcol, qmarks
        )
        require_declared_joint(canonical_actual, row["canonical_joint_replay"],
                               "Qp_coords", "P2_V8_CANONICAL_DECLARED_REPLAY")
        base.require(canonical_ledger["fixed_word_sha256"] ==
                     row["canonical_word_sha256"],
                     "P2_V8_CANONICAL_DIGEST", word_id)
        canonical_ledger.update({
            "word_id": word_id,
            "component_field": "canonical_joint_replay",
            "declared_v7_replay_exact_match": True,
            "exact_v5_preregistered_word_and_digest_match": True,
        })
        row_ledgers.append(canonical_ledger)
    base.require(len(row_ledgers) == 96, "P2_V8_ROW_REPLAY_FIELD_COUNT")

    first_word = tuple(block_rows[0]["positive_signed_F2_preimage_word"])
    first_ledger = block_ledgers[0]
    expected_right = [5, 1, 4, 8, 7, 6, 3, 2, 9]
    expected_naive = [1, 9, 6, 3, 4, 2, 5, 8, 7]
    base.require(first_word == (-1, 2, -1, -1, -2, -1) and
                 first_ledger["PSL_typed_replay"]["right_action_written_order"] ==
                 expected_right and
                 first_ledger["PSL_typed_replay"]
                     ["standard_left_function_written_order_diagnostic"] ==
                 expected_naive and expected_right != expected_naive,
                 "P2_V8_FULL_BLOCK_SERIALIZATION_CANARY")
    left_factor = signed_psl_factor(-1)
    right_factor = signed_psl_factor(2)
    left_then_right = base.pmul(left_factor, right_factor)
    right_then_left = base.pmul(right_factor, left_factor)
    base.require(left_then_right != right_then_left,
                 "P2_V8_NONCOMMUTING_FACTOR_CANARY")

    fixed_word_digests = [
        row["canonical_word_sha256"] for row in derivations
    ]
    base.require(fixed_word_digests ==
                 v7_certificate["ordered_resulting_word_digests"],
                 "P2_V8_WORD_ROSTER_CHANGED")
    bridge = {
        "schema": "d972-row36-pent-bridge-p2-typed-joint-serialization-bridge/v8",
        "abstract_word_contract": (
            "one fixed signed F2 word is evaluated in G36, PSL(2,8), and Q2; "
            "no component-specific word reversal or mutation is permitted"
        ),
        "component_products": {
            "G36": "natural abstract multiplication, factors in written order",
            "PSL_one_line": (
                "GAP right action; product a*b serializes as b[a[i]]; a standard "
                "left-function array parser recovers the same product by reverse "
                "factor iteration without changing the abstract word"
            ),
            "Q2": "natural pc-group multiplication, factors in written order",
        },
        "exhaustive_finite_section_gate": exhaustive_audit,
        "noncommuting_destructive_canary": {
            "signed_factor_pair": [-1, 2],
            "right_action_minus_x_then_y": base.encode_perm(left_then_right),
            "right_action_y_then_minus_x": base.encode_perm(right_then_left),
            "factors_do_not_commute": True,
            "first_signed_Schreier_block": list(first_word),
            "first_block_GAP_right_action_one_line": expected_right,
            "first_block_naive_standard_left_written_order_one_line": expected_naive,
            "first_block_conventions_distinct": True,
        },
        "signed_Schreier_block_replay_ledger": block_ledgers,
        "signed_Schreier_block_fields_replayed": len(block_ledgers),
        "per_kernel_coordinate_replay_ledger": row_ledgers,
        "per_kernel_coordinate_fields_replayed": len(row_ledgers),
        "all_6_signed_block_fields_match_v7_right_action_values": True,
        "all_96_row_fields_match_v7_right_action_values": True,
        "ordered_32_word_roster_sha256":
            v7_certificate["frozen_canonical_word_roster_sha256"],
        "ordered_word_digests_sha256":
            v7_certificate["ordered_resulting_word_digests_sha256"],
        "raw_64_row_roster_sha256":
            v7_certificate["frozen_raw_64_row_roster_sha256"],
        "word_roster_or_predicate_change": False,
        "terminal_token": "PENT159O_ROW36_P2_V8_TYPED_SERIALIZATION_BRIDGE_PASS",
    }

    certificate = dict(v7_certificate)
    certificate["schema"] = \
        "d972-row36-pent-bridge-p2-canonical-section-certificate/v8"
    certificate["scope"] = (
        "typed right-action serialization bridge over the exact p2-v5/v7 "
        "canonical section; no word, quotient, predicate, coface, Dpap, or outcome change"
    )
    certificate["v7_derivation_pins"] = v7_pins
    certificate["typed_joint_serialization_bridge"] = bridge
    certificate["exact_v7_word_roster_preserved"] = True
    certificate["independent_helper_disjoint_replay_pending"] = True
    certificate["terminal_token"] = (
        "PENT159O_ROW36_P2_V8_TYPED_DERIVATION_CANDIDATE__CHECKER_REQUIRED"
    )
    return certificate, frozen_input_pins + v7_pins


def main() -> int:
    try:
        certificate, frozen_pins = build_v8_certificate()
        certificate_pin = base.immutable_write(CERT_PATH, certificate)
        source_pins = [base.file_pin("search/d972_row36_pent_bridge_common_v1.py"),
                       base.file_pin(SOURCE_PATH)]
        receipt = {
            "schema": "d972-row36-pent-bridge-p2-derivation-receipt/v8",
            "date": DATE,
            "role": "Luna producer typed derivation addendum; independent checker required",
            "status": "CANDIDATE_TYPED_DERIVATION_CERTIFICATE__CHECKER_REQUIRED",
            "scope": (
                "permutation serialization bridge only; exact v5/v7 word roster and "
                "all predicate outcomes preserved without recomputation"
            ),
            "firewall": {
                "checker_source_opened_or_imported": False,
                "checker_report_or_artifact_opened": False,
                "authorized_frozen_verdict_only": base.CANARY_VERDICT[2],
                "relayed_checker_datum_used": (
                    "right-action versus standard-left array convention only"
                ),
                "predicate_or_Dpap_recomputed": False,
                "quotient_canary_rerun": False,
                "GAP_or_NQ_invoked": False,
            },
            "source_pins": source_pins,
            "frozen_input_and_v7_pins": frozen_pins,
            "canonical_section_certificate_pin": certificate_pin,
            "canonical_section_derivation_certificate": certificate,
            "word_roster_change": False,
            "signed_block_replay_fields": 6,
            "row_replay_fields": 96,
            "independent_helper_disjoint_replay_pending": True,
            "promotion_boundary": {
                "mode_token": None, "K2_name": None,
                "all_prime_inference": False,
            },
            "terminal_token": (
                "PENT159O_ROW36_P2_V8_DERIVATION_RECEIPT_"
                "CANDIDATE__CHECKER_REQUIRED"
            ),
        }
        receipt_pin = base.immutable_write(RECEIPT_PATH, receipt)
        manifest = {
            "schema": "d972-row36-pent-bridge-p2-derivation-manifest/v8",
            "date": DATE,
            "role": "immutable producer typed-derivation-manifest addendum",
            "scope": "serialization-certificate repair only; no word, row, or outcome change",
            "source_pins": source_pins,
            "frozen_input_and_v7_pins": frozen_pins,
            "canonical_section_certificate": certificate_pin,
            "producer_derivation_receipt": receipt_pin,
            "checker_handoff_allowlist": [RECEIPT_PATH, MANIFEST_PATH],
            "checker_handoff_forbidden": [
                "producer source", "producer logs", "producer report",
                "GAP worker/result", "other checker artifacts",
            ],
            "execution": {
                "command": "python search/d972_row36_pent_bridge_p2_derivation_v8.py",
                "local_deterministic": True,
                "GHA_required": False,
                "predicate_or_Dpap_recomputed": False,
                "quotient_canary_rerun": False,
            },
            "typed_bridge_counts": {
                "signed_Schreier_block_fields": 6,
                "per_kernel_coordinate_fields": 96,
            },
            "promotion_boundary": {
                "independent_helper_disjoint_replay_required": True,
                "mode_token": None, "K2_name": None,
                "all_prime_inference": False,
            },
            "terminal_token": "PENT159O_ROW36_P2_V8_DERIVATION_MANIFEST_FROZEN",
        }
        manifest_pin = base.immutable_write(MANIFEST_PATH, manifest)
        print("PENT159O_ROW36_P2_V8_CERTIFICATE_WRITTEN "
              f"path={certificate_pin['path']} bytes={certificate_pin['bytes']} "
              f"sha256={certificate_pin['sha256']}")
        print("PENT159O_ROW36_P2_V8_RECEIPT_WRITTEN "
              f"path={receipt_pin['path']} bytes={receipt_pin['bytes']} "
              f"sha256={receipt_pin['sha256']}")
        print("PENT159O_ROW36_P2_V8_MANIFEST_WRITTEN "
              f"path={manifest_pin['path']} bytes={manifest_pin['bytes']} "
              f"sha256={manifest_pin['sha256']}")
        print("PENT159O_ROW36_P2_V8_FINAL TYPED_DERIVATION_CANDIDATE_CHECKER_REQUIRED")
        return 0
    except base.ProducerStop as exc:
        print(f"PENT159O_ROW36_P2_V8_STATE_STOP {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
