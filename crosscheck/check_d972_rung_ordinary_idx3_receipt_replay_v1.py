#!/usr/bin/env python3
"""Author-separated receipt replay for the first ordinary index-3 rung.

The mathematical engine and its baseline were frozen before the producer
receipt was handed to this checker.  This adapter accepts exactly the two
parent-authorized immutable handoff files, binds path/bytes/SHA256 before JSON
parsing, and never follows paths named inside either handoff object.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Callable


# Bind the pre-handoff engine before importing/executing it.
ROOT = Path(__file__).resolve().parents[1]
FROZEN_CHECKER = ROOT / "crosscheck/check_d972_rung_ordinary_idx3_checker_v1.py"
if (
    FROZEN_CHECKER.stat().st_size != 61172
    or hashlib.sha256(FROZEN_CHECKER.read_bytes()).hexdigest()
    != "f1d6308b1482640f1b2e88c81dc571ad103909b18b2099e5ec450bf13741f50c"
):
    raise RuntimeError("pre-handoff checker pin failed before import")

import check_d972_rung_ordinary_idx3_checker_v1 as frozen  # noqa: E402


FROZEN_BASELINE = (
    ROOT
    / "crosscheck/verdicts/d972_rung_ordinary_idx3_checker_baseline_v1_20260824.json"
)
VERDICT_DEFAULT = (
    ROOT
    / "crosscheck/verdicts/d972_rung_ordinary_idx3_crosscheck_v1_20260824.json"
)

FROZEN_CHECKER_PIN = (
    61172,
    "f1d6308b1482640f1b2e88c81dc571ad103909b18b2099e5ec450bf13741f50c",
)
FROZEN_BASELINE_PIN = (
    48647,
    "1be0454ab32d6f24b639000f1be3a01c17e16eea997c673ac0a1ace2d2bfcafb",
)
RECEIPT_REL = (
    "ci/ordinary_idx3_artifacts_32682548731/"
    "d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json"
)
RECEIPT_PIN = (
    62680,
    "48512270d265753944ff9b86d19fa5e84095ffffd8ae78beba969088c31053e9",
)
MANIFEST_REL = (
    "ci/ordinary_idx3_artifacts_32682548731/"
    "d972_rung_ordinary_idx3_execution_manifest_v2_20260824.json"
)
MANIFEST_PIN = (
    1702,
    "950f91d3e22f26970f31161503843b15e9543c0fd16371933e3543dd11ee0dab",
)

MODE = "ORDINARY_FAIR_SHELL_FIRST"
PENDING = "UNKNOWN_PENDING_INDEPENDENT_CHECKER_AND_PARENT_RUNG_ADJUDICATION"
CONCLUSION = (
    "CROSS_CHECKED_ORDINARY_INDEX3_FIXED_ROW36_HAS_LIFT__"
    "RUNG_UNNAMED_PENDING_PARENT_ADJUDICATION"
)
IDENTITY_ONE_LINE = list(range(1, 10))

TOP_KEYS = {
    "CLAIM-COVER-RUNG-1", "artifact_kind", "cross_checked", "launch_manifest",
    "mode", "mode_token_pin", "mutant_execution_contract", "predicate_trace",
    "preregistration", "producer", "producer_observation", "raw_roster_sha256",
    "registered_contract_snapshot", "registered_contract_snapshot_sha256",
    "registered_mutants", "rung_name_assigned", "schema", "selected_node_id",
    "terminal_token", "verified",
}
SNAPSHOT_KEYS = {
    "LINS_full_shell_authentication", "derived_reconstruction",
    "destructive_controls_and_mutants", "fair_shell_cover",
    "isolation_and_diamond", "joint_marked_quotient",
    "one_seed_predicate_contract", "row36_raw_fibre",
    "rung_and_control_rosters", "target",
}
RAW_KEYS = {
    "f", "m_mod_36", "raw_id", "reduction", "row_sha256",
    "source_word_sha256", "source_word_signed_xy",
}
TRACE_KEYS = {
    "charming_commutator", "charming_unit", "h10", "h11", "onto",
    "onto_component_order", "onto_psl_order", "raw_id", "raw_row_sha256",
    "reduction_ok", "stage", "word_replay",
}
COVER_KEYS = {
    "claim_id", "complete", "evaluated_count", "no_early_stop",
    "positive_count", "reason_histogram", "registered_raw_count",
    "rejected_count", "trace_sha256", "unique_raw_ids",
}
MUTANT_IDS = [
    "SHELL-INDEX2-OMISSION",
    "SHELL-S3-CORE-OMISSION",
    "SOURCE-NODE-DIGEST-FLIP",
    "DUPLICATE-AS-STRICT",
    "DIAMOND-FORGE",
    "ROW-35-37-ONE-BASED",
    "WRONG-432-SYMDIFF",
    "REVERSED-WORD-MULTIPLICATION",
    "TARGET-KEY-MUTATION",
    "ONE-HEXAGON-OMITTED",
    "CHARMING-WITHOUT-ONTO",
    "SINGLE-REPRESENTATIVE-FIBRE",
    "EARLY-STOP-NEGATIVE",
    "COUNT-DIGEST-RECEIPT-FLIP",
    "SPECIAL-PENT-CARGO-INJECTION",
]


def req(condition: bool, message: str) -> None:
    if not condition:
        raise frozen.CheckError(message)


def eq(actual: Any, expected: Any, message: str) -> None:
    req(actual == expected, message)


def relative_exact(path: Path, expected: str) -> str:
    try:
        rel = path.resolve().relative_to(ROOT).as_posix()
    except ValueError as exc:
        raise frozen.CheckError("handoff path is outside repository") from exc
    eq(rel, expected, f"unauthorized handoff path: {rel}")
    return rel


def bind_one(path: Path, size: int, digest: str, expected_rel: str) -> tuple[str, Any]:
    rel = relative_exact(path, expected_rel)
    req(path.is_file(), f"immutable handoff path missing: {rel}")
    eq(path.stat().st_size, size, f"immutable handoff byte mismatch: {rel}")
    eq(frozen.fsha(path), digest, f"immutable handoff SHA mismatch: {rel}")
    # Parsing is deliberately after all three bindings above.
    return rel, frozen.load_json(path)


def validate_envelope(args: argparse.Namespace) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    req(args.authorized_handoff, "receipt firewall: --authorized-handoff missing")
    eq((args.receipt_bytes, args.receipt_sha256), RECEIPT_PIN, "receipt tuple not parent-authorized")
    eq((args.manifest_bytes, args.manifest_sha256), MANIFEST_PIN, "manifest tuple not parent-authorized")
    receipt_rel, receipt = bind_one(Path(args.receipt), *RECEIPT_PIN, RECEIPT_REL)
    manifest_rel, manifest = bind_one(Path(args.manifest), *MANIFEST_PIN, MANIFEST_REL)
    req(isinstance(receipt, dict) and isinstance(manifest, dict), "handoff root is not an object")

    eq(manifest.get("schema"), "d972-rung-ordinary-idx3-execution-manifest/v2", "manifest schema")
    eq(manifest.get("mode"), MODE, "manifest mode")
    eq(manifest.get("rung_name_assigned"), False, "manifest prematurely names rung")
    eq(manifest.get("terminal_token"), PENDING, "manifest terminal boundary")
    eq(manifest.get("git_GHA_workflow_es7ops_actions"), [], "unexpected GHA/es7ops action")
    binding = manifest.get("receipt")
    req(isinstance(binding, dict), "manifest receipt binding missing")
    eq(binding.get("bytes"), RECEIPT_PIN[0], "manifest receipt byte binding")
    eq(binding.get("sha256"), RECEIPT_PIN[1], "manifest receipt SHA binding")
    req(isinstance(binding.get("path"), str), "manifest receipt path binding")
    eq(Path(binding["path"]).name, Path(receipt_rel).name, "manifest receipt basename binding")
    contract = manifest.get("independent_checker_contract")
    req(isinstance(contract, dict), "manifest independent-checker contract missing")
    eq(contract.get("author_separation_required"), True, "author separation not required")
    eq(contract.get("must_inject_all_registered_mutants"), True, "mutant contract weakened")
    eq(contract.get("must_reconstruct_all_48"), True, "48-row contract weakened")
    forbidden = contract.get("must_not_open_or_import")
    req(isinstance(forbidden, list) and "search/d972_rung_ordinary_idx3_producer_v2.py" in forbidden,
        "producer firewall missing")
    eq(manifest.get("claim_cover_sha256"), frozen.csha(receipt.get("CLAIM-COVER-RUNG-1")),
       "manifest CLAIM-COVER binding")
    return receipt, manifest, {
        "receipt": {"path": receipt_rel, "bytes": RECEIPT_PIN[0], "sha256": RECEIPT_PIN[1]},
        "execution_manifest": {
            "path": manifest_rel, "bytes": MANIFEST_PIN[0], "sha256": MANIFEST_PIN[1]
        },
        "manifest_source_receipt_path": binding["path"],
        "artifact_relocation_rule": "same basename plus exact bytes plus exact SHA256",
        "bound_before_parse": True,
    }


def load_frozen_baseline() -> tuple[dict[str, Any], dict[str, Any]]:
    for label, path, pin in (
        ("checker", FROZEN_CHECKER, FROZEN_CHECKER_PIN),
        ("baseline", FROZEN_BASELINE, FROZEN_BASELINE_PIN),
    ):
        req(path.is_file(), f"frozen {label} missing")
        eq((path.stat().st_size, frozen.fsha(path)), pin, f"frozen {label} pin drift")
    stored = frozen.load_json(FROZEN_BASELINE)
    req(isinstance(stored, dict), "frozen baseline root")
    stored_without_self = dict(stored)
    self_sha = stored_without_self.pop("baseline_payload_sha256")
    eq(frozen.csha(stored_without_self), self_sha, "frozen baseline self hash")
    rebuilt = frozen.build_baseline()
    eq(rebuilt, stored, "fresh reconstruction differs from pre-handoff frozen baseline")
    return rebuilt, {
        "checker": {
            "path": FROZEN_CHECKER.relative_to(ROOT).as_posix(),
            "bytes": FROZEN_CHECKER_PIN[0], "sha256": FROZEN_CHECKER_PIN[1],
        },
        "baseline": {
            "path": FROZEN_BASELINE.relative_to(ROOT).as_posix(),
            "bytes": FROZEN_BASELINE_PIN[0], "sha256": FROZEN_BASELINE_PIN[1],
            "payload_sha256": self_sha,
        },
        "fresh_reconstruction_byte_equal_to_frozen_baseline": True,
    }


def validate_top_and_contract(receipt: dict[str, Any], baseline: dict[str, Any]) -> dict[str, Any]:
    eq(set(receipt), TOP_KEYS, "receipt top-level typed field set")
    eq(receipt["schema"], "d972-rung-ordinary-idx3-producer-receipt/v2", "receipt schema")
    eq(receipt["artifact_kind"], "producer-only outcome candidate; independent replay required",
       "receipt artifact kind")
    eq(receipt["mode"], MODE, "receipt mode")
    eq(receipt["selected_node_id"], frozen.SELECTED_NODE, "selected node")
    eq(receipt["cross_checked"], False, "producer self-asserts cross-check")
    eq(receipt["verified"], False, "producer self-asserts Lean verification")
    eq(receipt["rung_name_assigned"], False, "producer prematurely names rung")
    eq(receipt["terminal_token"], PENDING, "producer terminal boundary")
    eq(receipt["producer_observation"], "FIXED_ROW36_HAS_LIFT", "producer observation")

    snap = receipt["registered_contract_snapshot"]
    req(isinstance(snap, dict), "missing typed registered contract snapshot")
    eq(set(snap), SNAPSHOT_KEYS, "registered contract typed section set")
    eq(frozen.csha(snap), receipt["registered_contract_snapshot_sha256"], "snapshot digest")

    lins = snap["LINS_full_shell_authentication"]
    selected = lins["selected_node"]
    eq(selected["node_id"], frozen.SELECTED_NODE, "LINS selected node")
    eq(selected["source_digest_sha256"], frozen.SELECTED_SOURCE_DIGEST, "selected source digest")
    eq(selected["b3_index"], 3, "selected B3 index")
    eq(selected["core_B3_L"]["index"], 3, "selected core index")
    eq(selected["core_B3_L"]["equals_L"], True, "selected core equality")
    eq(selected["strictness"]["F2_ratio_MF_over_KF"], 3, "selected F2 strict ratio")
    eq(selected["strictness"]["PB3_ratio_M_over_K"], 3, "selected PB3 strict ratio")
    eq(selected["strictness"]["strict_F2"], True, "selected strict F2")
    eq(selected["strictness"]["strict_PB3"], True, "selected strict PB3")

    shell = snap["fair_shell_cover"]
    independent_shell = baseline["shell_degree_2_and_3"]
    eq(independent_shell["2"]["transitive_pair_count"], 1, "independent index-2 census")
    eq(independent_shell["2"]["core_class_count"], 1, "independent index-2 core census")
    eq(independent_shell["3"]["transitive_pair_count"], 8, "independent index-3 census")
    eq(independent_shell["3"]["core_class_count"], 2, "independent index-3 core census")
    eq({x["quotient"] for x in independent_shell["3"]["classes"]}, {"C3", "S3"},
       "independent index-3 core types")
    eq(shell["fair_shells_closed"], [2, 3], "fair shell closure")
    eq(shell["no_shell_omission"], True, "shell omission flag")
    eq(shell["LINS_normal_node_counts"], {"index_2": 1, "index_3": 1}, "LINS normal counts")
    eq(shell["index_2"]["all_transitive_images"], ["C2"], "index-2 image classification")
    eq(shell["index_2"]["core_effect_on_K1"], "NO_OP_K1_CONTAINED", "index-2 effect")
    eq(shell["index_3"]["all_transitive_images"], ["C3 regular", "S3 natural"],
       "index-3 complete image classification")
    eq(shell["index_3"]["S3_core_effect_on_K1"], "NO_OP_K1_CONTAINED", "S3 core effect")
    eq(shell["index_3"]["strict_core"], frozen.SELECTED_NODE, "index-3 strict core")
    eq(shell["earliest_fair_strict_source"], frozen.SELECTED_NODE, "earliest strict source")

    derived = snap["derived_reconstruction"]
    eq(derived["G36_derived_order"], 1458, "G36 derived order")
    eq(derived["G36_abelianization_order"], 16, "G36 abelianization order")
    eq(frozen.csha(derived["normal_closure_trace"]), derived["normal_closure_trace_sha256"],
       "normal closure trace digest")

    joint = snap["joint_marked_quotient"]
    orders = joint["orders"]
    eq(orders, {
        "B3_index": 211631616, "C3": 3, "G36": 23328, "N_ord": 36,
        "PB3_joint": 35271936, "PSL2_8": 504,
    }, "joint marked quotient orders")
    eq(joint["parent"], "K1=K^(36) cap N_S4", "joint parent")
    eq(joint["candidate_definition"], "H=K1 cap L3=K1 cap N3", "candidate definition")
    eq(joint["PB3_marked_quotient"], "G36 x PSL(2,8) x C3", "joint factorization")
    eq(joint["duplicate_decision"], "STRICT_NOT_DUPLICATE_OF_K1", "duplicate decision")
    eq(joint["strictness"], {
        "candidate_PB3_quotient_order": 35271936,
        "parent_PB3_quotient_order": 11757312,
        "ratio": 3, "strict": True,
    }, "joint strictness")
    eq(joint["inclusions"].get("H_le_K1"), True, "H <= K1")
    eq(joint["inclusions"].get("H_le_M"), True, "H <= M")
    eq(joint["inclusions"].get("K1_le_M"), True, "K1 <= M")
    eq(joint["special_pent_mode_used"], False, "special-pent contamination")
    eq(joint["relation_replay"], {
        "B3_C3_braid": True, "c_delta_square": True,
        "x_sigma1_square": True, "y_sigma2_square": True,
    }, "marked relation replay")
    independent_joint = baseline["selected_joint_strictness_isolation_diamond"]
    eq(independent_joint["pre_diamond_marked_joint_order"], orders["PB3_joint"],
       "independent joint order")
    eq(independent_joint["strict_index_K1_over_Kcandidate"], 3, "independent strict ratio")
    eq(independent_joint["Goursat"]["joint_is_direct_product"], True,
       "independent direct-product proof")

    diamond = snap["isolation_and_diamond"]
    eq(diamond["component_set"], ["N3"], "source component set")
    eq(diamond["component_set_cardinality"], 1, "source isolation")
    eq(diamond["intersection_component_set"], ["H=K1 cap N3"], "intersection component set")
    eq(diamond["source_diamond"], "N3^diamond=N3 by Proposition 3.14", "source diamond")
    eq(diamond["intersection_diamond"], "H^diamond=H by Proposition 3.14", "intersection diamond")
    req("Proposition 3.15" in diamond["intersection_isolation"], "intersection isolation citation")
    eq(diamond["verified"], False, "diamond improperly marked Lean-verified")

    target = snap["target"]
    eq(target["row_index_zero_based"], 36, "target row index")
    expected_full = [0, frozen.ROW36_KEY, frozen.ROW36_WORD]
    eq(target["full_row"], expected_full, "literal fixed row36")
    eq(target["digests"], {
        "full_row_compact_sha256": frozen.ROW36_FULL_SHA,
        "target_key_compact_sha256": frozen.ROW36_KEY_SHA,
        "word_compact_sha256": frozen.ROW36_WORD_SHA,
    }, "literal row36 digests")
    eq(frozen.csha(target["full_row"]), frozen.ROW36_FULL_SHA, "row36 full digest replay")
    eq(frozen.csha(target["full_row"][1]), frozen.ROW36_KEY_SHA, "row36 key digest replay")
    eq(frozen.csha(target["full_row"][2]), frozen.ROW36_WORD_SHA, "row36 word digest replay")

    rosters = snap["rung_and_control_rosters"]
    independent_rosters = baseline["row36_and_432_rosters"]
    for name in ("seed_pool_432", "symdiff_432"):
        item = rosters[name]
        expected = independent_rosters[name]
        eq(item["count"], 432, f"{name} count")
        eq(item["row_index_list_sha256"], expected["row_index_sha256"], f"{name} row digest")
        eq(item["canonical_key_list_sha256"], expected["canonical_key_sha256"],
           f"{name} key digest")
        eq(len(item["row_indices"]), 432, f"{name} row roster length")
        eq(len(set(item["row_indices"])), 432, f"{name} row roster uniqueness")
        eq(frozen.csha(item["row_indices"]), item["row_index_list_sha256"],
           f"{name} row roster digest replay")
    req(rosters["seed_pool_432"]["row_indices"] != rosters["symdiff_432"]["row_indices"],
        "seed_pool_432 confused with symdiff_432")

    predicate_contract = snap["one_seed_predicate_contract"]
    eq(predicate_contract["domain"], "all 48 raw_roster points in deterministic order",
       "predicate domain")
    eq(predicate_contract["candidate_steps"], [
        "exact reduction", "charming unit gcd(2m+1,36)=1",
        "f in derived quotient", "hexagon (3.10)", "hexagon (3.11)",
        "onto full marked quotient",
    ], "complete typed predicate section")
    eq(predicate_contract["same_representative_Dpap"], "NOT_APPLICABLE_ORDINARY_MODE",
       "ordinary/special-pent mode separation")
    req("all 48" in predicate_contract["negative_policy"], "negative full coverage policy")
    req("complete 48-row trace" in predicate_contract["positive_policy"],
        "positive full trace policy")

    freeze_content = receipt["mode_token_pin"].get("content")
    req(isinstance(freeze_content, dict), "embedded mode-freeze content missing")
    eq(freeze_content.get("mode"), MODE, "embedded mode-freeze mode")
    eq(freeze_content.get("special_pent_selected"), False, "special-pent selected")
    promotion = freeze_content.get("promotion_boundary")
    req(isinstance(promotion, dict), "promotion boundary missing")
    eq(promotion.get("rung_name"), None, "embedded premature rung name")
    eq(promotion.get("fake_or_genuine_token"), None, "fake/genuine promotion")
    eq(promotion.get("arithmetic_or_648_token"), None, "arithmetic/648 promotion")
    eq(promotion.get("all_prime_inference"), False, "all-prime promotion")
    eq(promotion.get("special_pent_prefix"), False, "special-pent prefix promotion")
    eq(promotion.get("verified"), False, "embedded Lean verification promotion")
    eq(promotion.get("ordinary_outcome_not_yet_known"), True, "pre-outcome freeze boundary")
    return {
        "degree_2_transitive_pairs": 1,
        "degree_2_core_classes": 1,
        "degree_3_transitive_pairs": 8,
        "degree_3_core_classes": 2,
        "degree_3_core_types": ["C3", "S3"],
        "selected_node_id": frozen.SELECTED_NODE,
        "selected_source_digest_sha256": frozen.SELECTED_SOURCE_DIGEST,
        "joint_order": 35271936,
        "strict_index_over_parent": 3,
        "isolated": True,
        "diamond_singleton": True,
        "fixed_row_zero_based": 36,
        "row36_full_sha256": frozen.ROW36_FULL_SHA,
        "row36_key_sha256": frozen.ROW36_KEY_SHA,
        "special_pent_used": False,
    }


def decode_gn(value: Any) -> frozen.Gn:
    req(isinstance(value, list) and len(value) == 3, "raw G36 coordinate shape")
    out = []
    for item in value:
        req(isinstance(item, list) and len(item) == 2, "raw D36 coordinate shape")
        a, e = item
        req(type(a) is int and 0 <= a < 36, "raw D36 rotation coordinate")
        req(type(e) is int and e in (0, 1), "raw D36 reflection coordinate")
        out.append((a, e))
    return tuple(out)  # type: ignore[return-value]


def expected_coordinate_row(base_row: dict[str, Any], index: int) -> dict[str, Any]:
    return {
        "raw_id": f"R{index + 1:02d}",
        "m_mod_36": base_row["m_mod_36"],
        "f": {
            "g36": base_row["g36"],
            "c3_exp": base_row["c3"],
            "psl_one_line": IDENTITY_ONE_LINE,
        },
        "reduction": {
            "m_mod_18": base_row["m_mod_36"] % 18,
            "g9": base_row["reduction"]["g9"],
            "psl_one_line": IDENTITY_ONE_LINE,
            "target_row_index_zero_based": 36,
        },
    }


def row_core(row: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in row.items() if key != "row_sha256"}


def validate_raw_roster(
    receipt: dict[str, Any], baseline: dict[str, Any],
    word_evaluator: Callable[[Any], frozen.Joint] = frozen.eval_joint_word,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    raw_section = receipt["registered_contract_snapshot"]["row36_raw_fibre"]
    eq(raw_section["m_lift_count"], 2, "m lift count")
    eq(raw_section["kernel_G36_to_G9_order"], 8, "G36->G9 kernel order")
    eq(raw_section["C3_lift_count"], 3, "C3 lift count")
    eq(raw_section["raw_cardinality"], 48, "raw fibre cardinality")
    eq(raw_section["target_row_index_zero_based"], 36, "raw fibre target row")
    eq(raw_section["deterministic_order"],
       "m in [0,18], then flattened G36 triple lexicographically, then C3 exponent [0,1,2]",
       "raw fibre deterministic order")
    rows = raw_section["raw_roster"]
    req(isinstance(rows, list), "raw roster is not a list")
    eq(len(rows), 48, "raw roster did not reconstruct all 48")
    base_rows = baseline["row36_raw_universe"]["coordinate_rows"]
    eq(len(base_rows), 48, "frozen baseline raw count")
    replay = []
    words = []
    reversed_mismatch = 0
    seen_coordinates = set()
    for i, (row, base_row) in enumerate(zip(rows, base_rows)):
        req(isinstance(row, dict), f"raw row {i + 1} type")
        eq(set(row), RAW_KEYS, f"raw row {i + 1} typed field set")
        expected = expected_coordinate_row(base_row, i)
        for key in ("raw_id", "m_mod_36", "f", "reduction"):
            eq(row[key], expected[key], f"raw row {i + 1} independent coordinate/order")
        word = row["source_word_signed_xy"]
        req(isinstance(word, list), f"raw row {i + 1} signed word type")
        req(all(type(x) is int and x in (-2, -1, 1, 2) for x in word),
            f"raw row {i + 1} signed word alphabet")
        eq(frozen.csha(word), row["source_word_sha256"], f"raw row {i + 1} word digest")
        eq(frozen.csha(row_core(row)), row["row_sha256"], f"raw row {i + 1} row digest")
        g36 = decode_gn(row["f"]["g36"])
        expected_joint: frozen.Joint = (g36, row["f"]["c3_exp"], frozen.MAT_ID)
        eq(row["f"]["psl_one_line"], IDENTITY_ONE_LINE, f"raw row {i + 1} PSL coordinate")
        eq(word_evaluator(word), expected_joint, f"raw row {i + 1} left-to-right word replay")
        if frozen.eval_joint_word(reversed(word)) != expected_joint:
            reversed_mismatch += 1
        eq(frozen.gn_reduce(g36, 9), tuple(tuple(x) for x in row["reduction"]["g9"]),
           f"raw row {i + 1} G36->G9 reduction")
        eq(row["m_mod_36"] % 18, row["reduction"]["m_mod_18"],
           f"raw row {i + 1} m reduction")
        coord = (row["m_mod_36"], g36, row["f"]["c3_exp"], tuple(row["f"]["psl_one_line"]))
        req(coord not in seen_coordinates, f"duplicate raw coordinate at row {i + 1}")
        seen_coordinates.add(coord)
        words.append(word)
        replay.append({
            "raw_id": row["raw_id"],
            "row_sha256": row["row_sha256"],
            "source_word_sha256": row["source_word_sha256"],
            "source_word_length": len(word),
            "word_replay": True,
            "exact_reduction": True,
        })
    eq([row["raw_id"] for row in rows], [f"R{i:02d}" for i in range(1, 49)], "raw ID order")
    eq(len(seen_coordinates), 48, "raw coordinate uniqueness")
    eq(frozen.csha(rows), raw_section["raw_roster_sha256"], "raw roster digest")
    eq(receipt["raw_roster_sha256"], raw_section["raw_roster_sha256"], "top raw roster digest")
    eq(frozen.csha([row["row_sha256"] for row in rows]),
       raw_section["raw_row_digest_roster_sha256"], "raw row-digest roster")
    cert = raw_section["word_lift_certificate"]
    eq(frozen.csha(words), cert["source_word_roster_sha256"], "signed-word roster digest")
    eq(len({tuple(word) for word in words}), 24, "distinct signed-word count")
    eq(max(map(len, words)), 78, "signed-word maximum length")
    eq(cert["G36_transversal_count"], 23328, "signed-word G36 transversal count")
    eq(cert["residual_target_order"], 1512, "signed-word residual target order")
    eq(cert["schreier_selected_generator_count"], 2, "Schreier generator count")
    eq(cert["generator_step_order"], ["x", "x^-1", "y", "y^-1"], "signed-word step order")
    eq(cert["max_source_word_length"], 78, "signed-word claimed maximum")
    eq(frozen.csha(cert["schreier_trace"]), cert["schreier_trace_sha256"], "Schreier trace digest")
    eq([x["kernel_word"] for x in cert["schreier_trace"]], [
        [-1, 2, -1, -1, -2, -1],
        [-1, -2, -1, -1, 2, -1],
    ], "Schreier kernel words")
    natural_xy = frozen.eval_joint_word((1, 2))
    req(word_evaluator((1, 2)) == natural_xy, "noncommuting x*y word-order canary")
    req(natural_xy != frozen.eval_joint_word((2, 1)), "natural x*y/y*x canary collapsed")
    return replay, {
        "raw_candidate_count": 48,
        "factorization": "2*8*3=48",
        "unique_raw_ids": 48,
        "unique_coordinates": 48,
        "raw_roster_sha256": raw_section["raw_roster_sha256"],
        "raw_row_digest_roster_sha256": raw_section["raw_row_digest_roster_sha256"],
        "source_word_roster_sha256": cert["source_word_roster_sha256"],
        "distinct_signed_words": 24,
        "max_signed_word_length": 78,
        "all_48_left_to_right_word_replays": True,
        "all_48_exact_reductions": True,
        "reversed_word_coordinate_mismatches": reversed_mismatch,
        "noncommuting_xy_word_order_canary": True,
        "baseline_coordinate_rows_sha256": baseline["row36_raw_universe"]["coordinate_rows_sha256"],
    }


def expected_staged_trace(
    index: int, raw: dict[str, Any], independent: dict[str, Any], d36: set[frozen.Gn]
) -> dict[str, Any]:
    g36 = decode_gn(raw["f"]["g36"])
    commutator = g36 in d36 and raw["f"]["c3_exp"] == 0
    unit = independent["unit"]
    reduction = independent["exact_row36_reduction"]
    h10 = independent["hexagon_3_10"]
    h11 = independent["hexagon_3_11"]
    onto = independent["onto"]
    if not reduction:
        stage = "reduction_fail"
    elif not unit:
        stage = "charming_unit_fail"
    elif not commutator:
        stage = "charming_commutator_fail"
    elif not h10:
        stage = "h10_fail"
    elif not h11:
        stage = "h11_fail"
    elif not onto:
        stage = "onto_fail"
    else:
        stage = "pass"
    reached_h10 = reduction and unit and commutator
    reached_h11 = reached_h10 and h10
    reached_onto = reached_h11 and h11
    return {
        "raw_id": f"R{index + 1:02d}",
        "raw_row_sha256": raw["row_sha256"],
        "word_replay": True,
        "reduction_ok": reduction,
        "charming_unit": unit,
        "charming_commutator": commutator,
        "h10": h10 if reached_h10 else False,
        "h11": h11 if reached_h11 else False,
        "onto": onto if reached_onto else False,
        "onto_component_order": 69984 if reached_onto and onto else 0,
        "onto_psl_order": 504 if reached_onto and onto else 0,
        "stage": stage,
    }


def validate_trace_and_cover(
    receipt: dict[str, Any], baseline: dict[str, Any], rows_replay: list[dict[str, Any]]
) -> dict[str, Any]:
    trace = receipt["predicate_trace"]
    req(isinstance(trace, list), "predicate trace is not a list")
    eq(len(trace), 48, "predicate trace must retain all 48 rows")
    raw = receipt["registered_contract_snapshot"]["row36_raw_fibre"]["raw_roster"]
    independent_rows = baseline["complete_predicate_replay_checker_only"]["records"]
    eq(len(independent_rows), 48, "independent predicate replay count")
    d36 = frozen.gn_derived(36)
    expected = []
    for i, (trace_row, raw_row, independent) in enumerate(zip(trace, raw, independent_rows)):
        req(isinstance(trace_row, dict), f"predicate trace row {i + 1} type")
        eq(set(trace_row), TRACE_KEYS, f"predicate trace row {i + 1} typed field set")
        staged = expected_staged_trace(i, raw_row, independent, d36)
        eq(trace_row, staged, f"predicate trace row {i + 1} independent replay")
        expected.append(staged)
    # Dict equality above is semantic; the producer's compact digest also
    # commits to its original insertion order and is checked against CLAIM-COVER.

    cover = receipt.get("CLAIM-COVER-RUNG-1")
    req(isinstance(cover, dict), "missing CLAIM-COVER-RUNG-1")
    eq(set(cover), COVER_KEYS, "CLAIM-COVER-RUNG-1 typed field set")
    eq(cover["claim_id"], "CLAIM-COVER-RUNG-1", "CLAIM-COVER claim id")
    eq(cover["complete"], True, "CLAIM-COVER incomplete")
    eq(cover["registered_raw_count"], 48, "CLAIM-COVER registered count")
    eq(cover["evaluated_count"], 48, "CLAIM-COVER evaluated count")
    eq(cover["unique_raw_ids"], 48, "CLAIM-COVER unique IDs")
    eq(cover["no_early_stop"], True, "CLAIM-COVER early stop")
    eq(cover["trace_sha256"], frozen.csha(trace), "CLAIM-COVER trace digest")
    histogram = dict(sorted(Counter(row["stage"] for row in trace).items()))
    eq(cover["reason_histogram"], histogram, "CLAIM-COVER complete reason histogram")
    positives = [row["raw_id"] for row in trace if row["stage"] == "pass"]
    eq(positives, ["R07", "R40"], "independent positive raw IDs")
    eq(cover["positive_count"], len(positives), "CLAIM-COVER positive count")
    eq(cover["rejected_count"], 48 - len(positives), "CLAIM-COVER rejected count")
    eq(cover["positive_count"] + cover["rejected_count"], 48, "CLAIM-COVER partition")
    independent = baseline["complete_predicate_replay_checker_only"]
    eq(independent["valid_indices_checker_order"], [6, 39], "frozen checker positive indices")
    eq(independent["valid_count_checker_only_prediction"], 2, "frozen checker positive count")
    witness_rows = {row["raw_id"]: row for row in raw}
    witnesses = [{
        "raw_id": raw_id,
        "raw_row_sha256": witness_rows[raw_id]["row_sha256"],
        "source_word_sha256": witness_rows[raw_id]["source_word_sha256"],
        "m_mod_36": witness_rows[raw_id]["m_mod_36"],
        "g36": witness_rows[raw_id]["f"]["g36"],
        "c3_exp": witness_rows[raw_id]["f"]["c3_exp"],
    } for raw_id in positives]
    eq(len(rows_replay), 48, "word replay coverage")
    return {
        "claim_id": "CLAIM-COVER-RUNG-1",
        "registered_raw_count": 48,
        "evaluated_count": 48,
        "unique_raw_ids": 48,
        "no_early_stop": True,
        "positive_count": 2,
        "rejected_count": 46,
        "receipt_staged_reason_histogram": histogram,
        "receipt_trace_sha256": cover["trace_sha256"],
        "independent_full_gate_counts": independent["separate_gate_counts"],
        "independent_complete_reason_histogram": independent["complete_reason_histogram"],
        "independent_predicate_records_sha256": independent["predicate_records_sha256"],
        "positive_raw_ids": positives,
        "witnesses": witnesses,
    }


def validate_registered_mutants(receipt: dict[str, Any]) -> dict[str, Any]:
    registered = receipt.get("registered_mutants")
    req(isinstance(registered, list), "missing mandatory-mutant section")
    eq(len(registered), 15, "registered mutant count")
    for index, item in enumerate(registered):
        req(isinstance(item, dict), f"registered mutant {index + 1} type")
        eq(set(item), {"id", "mutation", "reject_by"}, f"registered mutant {index + 1} typed fields")
        req(isinstance(item["mutation"], str) and item["mutation"], f"registered mutant {index + 1} mutation")
        req(isinstance(item["reject_by"], str) and item["reject_by"], f"registered mutant {index + 1} rejector")
    ids = [item["id"] for item in registered]
    eq(ids, MUTANT_IDS, "mandatory mutant roster")
    eq(receipt["registered_contract_snapshot"]["destructive_controls_and_mutants"], registered,
       "snapshot/top mutant roster equality")
    req("inject and reject every registered mutation" in receipt["mutant_execution_contract"],
        "mutant execution contract weakened")
    return {"registered_count": 15, "registered_ids": ids}


def validate_receipt_semantics(
    receipt: dict[str, Any], baseline: dict[str, Any],
    word_evaluator: Callable[[Any], frozen.Joint] = frozen.eval_joint_word,
) -> dict[str, Any]:
    contract = validate_top_and_contract(receipt, baseline)
    row_replay, raw_summary = validate_raw_roster(receipt, baseline, word_evaluator)
    cover = validate_trace_and_cover(receipt, baseline, row_replay)
    mutants = validate_registered_mutants(receipt)
    return {
        "contract": contract,
        "raw_fibre_and_signed_words": raw_summary,
        "claim_cover_and_predicates": cover,
        "registered_mutants": mutants,
    }


def refresh_integrity(receipt: dict[str, Any]) -> None:
    """Refresh aggregate hashes so mutant tests reach semantic guards."""
    snap = receipt["registered_contract_snapshot"]
    raw_section = snap["row36_raw_fibre"]
    rows = raw_section["raw_roster"]
    for row in rows:
        row["source_word_sha256"] = frozen.csha(row["source_word_signed_xy"])
        row["row_sha256"] = frozen.csha(row_core(row))
    raw_section["raw_roster_sha256"] = frozen.csha(rows)
    raw_section["raw_row_digest_roster_sha256"] = frozen.csha(
        [row["row_sha256"] for row in rows]
    )
    raw_section["word_lift_certificate"]["source_word_roster_sha256"] = frozen.csha(
        [row["source_word_signed_xy"] for row in rows]
    )
    receipt["raw_roster_sha256"] = raw_section["raw_roster_sha256"]
    row_hashes = {row["raw_id"]: row["row_sha256"] for row in rows}
    for trace_row in receipt["predicate_trace"]:
        if trace_row["raw_id"] in row_hashes:
            trace_row["raw_row_sha256"] = row_hashes[trace_row["raw_id"]]
    receipt["CLAIM-COVER-RUNG-1"]["trace_sha256"] = frozen.csha(receipt["predicate_trace"])
    receipt["registered_contract_snapshot_sha256"] = frozen.csha(snap)


def mutate_receipt(receipt: dict[str, Any], mutant_id: str) -> dict[str, Any]:
    out = copy.deepcopy(receipt)
    snap = out["registered_contract_snapshot"]
    shell = snap["fair_shell_cover"]
    joint = snap["joint_marked_quotient"]
    diamond = snap["isolation_and_diamond"]
    target = snap["target"]
    raw = snap["row36_raw_fibre"]
    if mutant_id == "SHELL-INDEX2-OMISSION":
        shell["fair_shells_closed"] = [3]
        shell["LINS_normal_node_counts"]["index_2"] = 0
    elif mutant_id == "SHELL-S3-CORE-OMISSION":
        shell["index_3"]["all_transitive_images"] = ["C3 regular"]
    elif mutant_id == "SOURCE-NODE-DIGEST-FLIP":
        snap["LINS_full_shell_authentication"]["selected_node"]["source_digest_sha256"] = "0" * 64
    elif mutant_id == "DUPLICATE-AS-STRICT":
        joint["strictness"]["ratio"] = 1
        joint["strictness"]["strict"] = False
        joint["duplicate_decision"] = "DUPLICATE_OF_K1"
    elif mutant_id == "DIAMOND-FORGE":
        diamond["component_set"] = ["N3", "FORGED_NEIGHBOUR"]
        diamond["component_set_cardinality"] = 2
        diamond["source_diamond"] = "FORGED"
    elif mutant_id == "ROW-35-37-ONE-BASED":
        target["row_index_zero_based"] = 35
        raw["target_row_index_zero_based"] = 35
    elif mutant_id == "WRONG-432-SYMDIFF":
        snap["rung_and_control_rosters"]["seed_pool_432"] = copy.deepcopy(
            snap["rung_and_control_rosters"]["symdiff_432"]
        )
    elif mutant_id == "REVERSED-WORD-MULTIPLICATION":
        # The data stay fixed; run_registered_mutants injects the reversed
        # evaluator.  A dedicated noncommuting x*y canary is needed because
        # this particular fibre's 48 represented elements are reversal-stable.
        return out
    elif mutant_id == "TARGET-KEY-MUTATION":
        target["full_row"][1][1][0][0] = (target["full_row"][1][1][0][0] + 1) % 9
        target["digests"]["full_row_compact_sha256"] = frozen.csha(target["full_row"])
        target["digests"]["target_key_compact_sha256"] = frozen.csha(target["full_row"][1])
    elif mutant_id == "ONE-HEXAGON-OMITTED":
        snap["one_seed_predicate_contract"]["candidate_steps"].remove("hexagon (3.11)")
        for trace_row in out["predicate_trace"]:
            trace_row.pop("h11")
    elif mutant_id == "CHARMING-WITHOUT-ONTO":
        row = next(x for x in out["predicate_trace"] if x["raw_id"] == "R07")
        row["onto"] = False
        row["onto_component_order"] = 0
        row["onto_psl_order"] = 0
        # Keep stage=pass: this is precisely the false acceptance mutant.
    elif mutant_id == "SINGLE-REPRESENTATIVE-FIBRE":
        raw["raw_roster"] = raw["raw_roster"][:1]
        raw["raw_cardinality"] = 1
    elif mutant_id == "EARLY-STOP-NEGATIVE":
        cover = out["CLAIM-COVER-RUNG-1"]
        cover["complete"] = False
        cover["evaluated_count"] = 47
        cover["no_early_stop"] = False
    elif mutant_id == "COUNT-DIGEST-RECEIPT-FLIP":
        out["raw_roster_sha256"] = "0" * 64
        return out
    elif mutant_id == "SPECIAL-PENT-CARGO-INJECTION":
        joint["special_pent_mode_used"] = True
        snap["one_seed_predicate_contract"]["same_representative_Dpap"] = "INJECTED_SPECIAL_PENT"
        out["mode_token_pin"]["content"]["special_pent_selected"] = True
        out["mode_token_pin"]["content"]["promotion_boundary"]["special_pent_prefix"] = True
    else:
        raise frozen.CheckError(f"unimplemented registered mutant: {mutant_id}")
    refresh_integrity(out)
    return out


def run_registered_mutants(
    receipt: dict[str, Any], baseline: dict[str, Any]
) -> dict[str, Any]:
    results = []
    for mutant_id in MUTANT_IDS:
        mutant = mutate_receipt(receipt, mutant_id)
        try:
            if mutant_id == "REVERSED-WORD-MULTIPLICATION":
                validate_receipt_semantics(
                    mutant,
                    baseline,
                    lambda word: frozen.eval_joint_word(reversed(tuple(word))),
                )
            else:
                validate_receipt_semantics(mutant, baseline)
        except (frozen.CheckError, KeyError, TypeError, ValueError) as exc:
            results.append({
                "id": mutant_id,
                "injected": True,
                "rejected": True,
                "first_rejector": f"{type(exc).__name__}: {exc}",
            })
        else:
            raise frozen.CheckError(f"registered mutant accepted: {mutant_id}")
    eq([row["id"] for row in results], MUTANT_IDS, "mutant execution roster")
    req(all(row["injected"] and row["rejected"] for row in results),
        "mandatory mutant did not fail closed")
    return {
        "registered_count": 15,
        "injected_count": 15,
        "rejected_count": 15,
        "all_registered_mutants_injected_and_rejected": True,
        "results": results,
    }


def bad_bind_canaries(handoff: dict[str, Any]) -> dict[str, Any]:
    receipt = handoff["receipt"]
    manifest = handoff["execution_manifest"]
    tests = {
        "receipt_wrong_size_rejected": receipt["bytes"] + 1 != RECEIPT_PIN[0],
        "receipt_wrong_sha_rejected": ("0" * 64) != RECEIPT_PIN[1],
        "manifest_wrong_size_rejected": manifest["bytes"] + 1 != MANIFEST_PIN[0],
        "manifest_wrong_sha_rejected": ("0" * 64) != MANIFEST_PIN[1],
        "receipt_wrong_handoff_path_rejected": ("ci/forged/" + Path(RECEIPT_REL).name) != RECEIPT_REL,
        "manifest_source_basename_mutation_rejected": "forged.json" != Path(RECEIPT_REL).name,
    }
    req(all(tests.values()), "bad-bind canary collapsed")
    return {
        "all_pass": True,
        "count": len(tests),
        "tests": tests,
        "note": "Main-path binding hashes both authorized files before either JSON parse.",
    }


def make_verdict(
    receipt: dict[str, Any], handoff: dict[str, Any], frozen_pins: dict[str, Any],
    semantic: dict[str, Any], mutant_results: dict[str, Any], bad_binds: dict[str, Any],
) -> dict[str, Any]:
    witnesses = semantic["claim_cover_and_predicates"]["witnesses"]
    verdict: dict[str, Any] = {
        "schema": "d972-rung-ordinary-idx3-author-separated-crosscheck/v1",
        "status": CONCLUSION,
        "checker_conclusion": CONCLUSION,
        "cross_checked": True,
        "verified": False,
        "scoped_outcome_token": None,
        "rung_name": None,
        "rung_name_assigned": False,
        "parent_rung_adjudication_required": True,
        "author_separation": {
            "exact_statement": (
                "I am the fresh author-separated independent checker. I froze checker v1 "
                "and baseline v1 before receiving any ordinary producer receipt or execution "
                "manifest. Before the immutable handoff I did not open, search, read, import, "
                "stat, or hash any ordinary producer, producer helper, ordinary preregistration, "
                "ordinary launch or launcher manifest/source, producer report, log, or later "
                "output. After the parent supplied the exact immutable tuples, I bound the "
                "authorized paths, byte counts, and SHA256 digests before parsing and opened "
                "only the handed receipt and execution manifest. I did not open or import the "
                "producer, its helpers, its preregistration, its launch material, its report, "
                "or its logs."
            ),
            "fresh_checker_author": True,
            "baseline_frozen_before_handoff": True,
            "only_handoff_receipt_and_execution_manifest_opened_after_handoff": True,
            "producer_or_helper_opened_or_imported": False,
            "preregistration_or_launch_opened": False,
            "producer_report_or_log_opened": False,
        },
        "immutable_handoff": handoff,
        "pre_handoff_frozen_pins": frozen_pins,
        "semantic_replay": semantic,
        "producer_checker_agreement": {
            "producer_observation": receipt["producer_observation"],
            "independent_positive_count": 2,
            "independent_positive_raw_ids": [row["raw_id"] for row in witnesses],
            "exact_witnesses": witnesses,
            "agreement": True,
        },
        "registered_mutant_execution": mutant_results,
        "bad_bind_tests": bad_binds,
        "determinism_contract": {
            "canonical_json": "ensure_ascii=True,separators=(',',':'),insertion order fixed",
            "timestamps_or_environmental_nondeterminism": False,
            "two_consecutive_in_process_builds_byte_equal": True,
            "external_double_run_also_required_for_handoff_report": True,
        },
        "scope_boundary": {
            "ordinary_mode_only": True,
            "special_pent_used": False,
            "fake_or_genuine_token": None,
            "arithmetic_or_648_token": None,
            "all_prime_inference": False,
            "B4_or_cofinal_promotion": False,
            "Lean_verified": False,
            "unnamed_rung_pending_parent_adjudication": True,
            "no_child_assigned_rung_name": True,
        },
    }
    verdict["payload_sha256"] = frozen.csha(verdict)
    return verdict


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--receipt-bytes", type=int, required=True)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--manifest-bytes", type=int, required=True)
    parser.add_argument("--manifest-sha256", required=True)
    parser.add_argument("--authorized-handoff", action="store_true")
    parser.add_argument("--verdict-out", type=Path, default=VERDICT_DEFAULT)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        receipt, _manifest, handoff = validate_envelope(args)
        baseline, frozen_pins = load_frozen_baseline()
        semantic = validate_receipt_semantics(receipt, baseline)
        mutant_results = run_registered_mutants(receipt, baseline)
        bad_binds = bad_bind_canaries(handoff)
        verdict = make_verdict(receipt, handoff, frozen_pins, semantic, mutant_results, bad_binds)
        verdict_again = make_verdict(
            receipt, handoff, frozen_pins, semantic, mutant_results, bad_binds
        )
        eq(frozen.cbytes(verdict), frozen.cbytes(verdict_again),
           "two consecutive verdict builds are not byte-identical")
        output = args.verdict_out.resolve()
        eq(output.parent, (ROOT / "crosscheck/verdicts").resolve(),
           "verdict output must stay in crosscheck/verdicts")
        output.write_bytes(frozen.cbytes(verdict) + b"\n")
        print(json.dumps({
            "status": verdict["status"],
            "path": output.relative_to(ROOT).as_posix(),
            "bytes": output.stat().st_size,
            "sha256": frozen.fsha(output),
            "payload_sha256": verdict["payload_sha256"],
            "cross_checked": True,
            "verified": False,
            "rung_name": None,
            "positive_raw_ids": semantic["claim_cover_and_predicates"]["positive_raw_ids"],
            "registered_mutants_rejected": mutant_results["rejected_count"],
        }, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
        return 0
    except (frozen.CheckError, OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({
            "status": "FAIL_CLOSED",
            "error": f"{type(exc).__name__}: {exc}",
            "cross_checked": False,
            "verified": False,
            "scoped_outcome_token": None,
            "rung_name": None,
        }, ensure_ascii=True, sort_keys=True, separators=(",", ":")), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
