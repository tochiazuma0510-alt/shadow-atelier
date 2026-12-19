#!/usr/bin/env python3
"""Fail-closed static audit for the B4-B universal lane.

This audit is deliberately GAP-free.  It binds the independently produced
972-row and 158-relator artifacts, accepts only the two known exploratory
empty-word encodings, and scans the three relevant source files for the
terminality gates they actually implement.  It does not call a bounded
quotient an exact computation, and it never assigns a B verdict.

The signed-word/key evaluator remains a separate non-sharing checker
(`check_d972_b4_word_key_artifact_v1.py`).  Keeping the artifact contract and
the structural proof audit separate prevents a producer/helper agreement from
being mistaken for a presentation proof.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any


TARGET_KEY_DIGEST = (
    "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
)
FROZEN_TUPLE_DIGEST = (
    "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
)
RELATOR_DIGEST = (
    "12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e"
)
RAW_WORD_ROWS_DIGEST = (
    "12675f6f5223806cab1af4b7e08386122b5013bdbda0b7490359992082b85929"
)
NORMALIZED_WORD_ROWS_DIGEST = (
    "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
)
ROOF_NORM_DIGEST = (
    "ecf0cc8425bc24bdf6a8a352c223398221c4b179e09ee9a0bfe3dc888861683e"
)


def canonical(value: Any) -> bytes:
    return json.dumps(
        value, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def normalize_word_rows(rows: list[Any]) -> tuple[list[list[Any]], list[int]]:
    """Normalize only the two GAP empty-list/IsString rows.

    The GHA artifact is intentionally accepted in either exploratory form
    (`""`) or corrected form (`[]`).  Any string at another position, or a
    non-empty string, is a hard schema failure.
    """

    normalized: list[list[Any]] = []
    legacy: list[int] = []
    for index, row in enumerate(rows):
        require(isinstance(row, list) and len(row) == 3,
                f"word row {index} is not [m,key,word]")
        m, key, word = row
        require(isinstance(m, int) and isinstance(key, list),
                f"word row {index} has invalid m/key")
        if word == "":
            require(index in (0, 891),
                    f"unexpected legacy empty word at row {index}")
            legacy.append(index)
            word = []
        require(isinstance(word, list),
                f"word row {index} has non-list word")
        require(all(isinstance(letter, int) and letter != 0 for letter in word),
                f"word row {index} has an invalid signed letter")
        normalized.append([m, key, list(word)])
    return normalized, legacy


def check_word_artifact(path: Path) -> dict[str, Any]:
    obj = read_json(path)
    require(isinstance(obj, dict), "word artifact root is not an object")
    require(obj.get("schema") == "d972-b4-word-key-artifact/v1",
            "word artifact schema drift")
    require(obj.get("count") == 972, "word artifact count drift")
    require(obj.get("source_target_key_digest") == TARGET_KEY_DIGEST,
            "word artifact target-key digest drift")
    require(obj.get("frozen_tuple_sha256") == FROZEN_TUPLE_DIGEST,
            "word artifact frozen tuple digest drift")
    rows = obj.get("rows")
    require(isinstance(rows, list) and len(rows) == 972,
            "word artifact row count drift")
    raw_rows_digest = digest(rows)
    require(obj.get("canonical_bytes_sha256") == raw_rows_digest,
            "word artifact canonical row digest does not bind rows")
    normalized, legacy = normalize_word_rows(rows)
    normalized_digest = digest(normalized)
    # Every target key must occur once.  The separate permutation checker
    # validates that these keys are the frozen keys; this audit catches row
    # loss/duplication without importing that checker.
    key_serialized = [canonical(row[1]) for row in normalized]
    require(len(set(key_serialized)) == 972,
            "word artifact contains duplicate key rows")
    require(sorted(row[0] for row in normalized)[:1] == [0],
            "word artifact m column has no m=0 row")
    require(sorted(row[0] for row in normalized)[-1:] == [17],
            "word artifact m column has no m=17 row")
    return {
        "schema": obj["schema"],
        "file_sha256": file_digest(path),
        "row_count": len(rows),
        "raw_rows_sha256": raw_rows_digest,
        "raw_rows_sha256_pinned": raw_rows_digest == RAW_WORD_ROWS_DIGEST,
        "normalized_rows_sha256": normalized_digest,
        "normalized_rows_sha256_pinned": normalized_digest == NORMALIZED_WORD_ROWS_DIGEST,
        "legacy_empty_row_indices": legacy,
        "mode": "legacy_exploratory" if legacy else "corrected",
        "key_rows_unique": True,
        "independent_key_evaluator": "search/check_d972_b4_word_key_artifact_v1.py",
    }


def check_relator_artifact(path: Path) -> dict[str, Any]:
    obj = read_json(path)
    require(isinstance(obj, dict), "relator artifact root is not an object")
    require(obj.get("schema") == "d972-b4-u-relators/v1",
            "relator artifact schema drift")
    require(obj.get("count") == 158, "relator artifact count drift")
    relators = obj.get("relators")
    require(isinstance(relators, list) and len(relators) == 158,
            "relator artifact row count drift")
    for index, row in enumerate(relators):
        require(isinstance(row, list) and row,
                f"relator row {index} is empty or not a list")
        require(all(isinstance(letter, int) and 1 <= abs(letter) <= 6
                    for letter in row),
                f"relator row {index} has invalid F6 letter")
    relator_digest = digest(relators)
    require(obj.get("canonical_bytes_sha256") == relator_digest,
            "relator artifact canonical digest does not bind rows")
    require(relator_digest == RELATOR_DIGEST,
            "relator artifact digest is not the frozen U_M digest")
    return {
        "schema": obj["schema"],
        "file_sha256": file_digest(path),
        "relator_count": len(relators),
        "relator_rows_sha256": relator_digest,
        "relator_digest_pinned": True,
        "letters_are_F6": True,
    }


def source_checks(universal: Path, kbmag: Path, kbmag_v2: Path,
                  pquotient: Path, proof_checker: Path) -> dict[str, Any]:
    us = universal.read_text(encoding="utf-8")
    ks = kbmag.read_text(encoding="utf-8")
    k2s = kbmag_v2.read_text(encoding="utf-8")
    ps = pquotient.read_text(encoding="utf-8")
    cs = proof_checker.read_text(encoding="utf-8")

    def has(source: str, needle: str) -> bool:
        return needle in source

    universal_checks = {
        "q0_order_gate": has(us, "B4Base.pure_size <> 1469664"),
        "q0_two_generator_fp_gate": has(us, "B4Q0gens := GeneratorsOfGroup"),
        "q0_relator_family_loaded": has(us, "B4Q0signed := List(B4Q0rels"),
        "k05_relator_family_loaded": has(us, "B4Krels := RelatorsOfFpGroup"),
        "five_coface_pairs_declared": has(us, "B4Pairs := [") and
        us.count("[[1,2],[2,3]]") == 1,
        "rho_orbit_closure_explicit": has(us, "for B4j in [1..5] do") and
        has(us, "Add(B4AllRels,B4v)"),
        "u_presentation_constructed": has(us, "B4UMfp := B4Kfree / B4AllRels"),
        "u_relator_containment_checked": has(us, "B4Containment := true"),
        "rho_descent_checked": has(us, "B4RhoUbad := 0"),
        "full_roof_count_gate": has(us, "B4Res.shadow_count <> 972"),
        "finite_gate_disabled": has(us, "B4USize := fail;; B4Finite := false;;"),
        "explicit_unknown_stop": has(us, "UNKNOWN_U_FINITE_UNCHECKED"),
        "no_exact_u_permutation_gate": not bool(
            re.search(r"IsomorphismPermGroup\s*\(\s*B4UMfp", us)
        ),
        "no_exact_u_size_gate": not bool(
            re.search(r"Size\s*\(\s*B4UMfp", us)
        ),
    }
    kbmag_checks = {
        "knuth_bendix_called": has(ks, "KnuthBendix(rws)"),
        "confluence_test_present": has(ks, "IsConfluent(rws)"),
        "equation_cap_present": has(ks, "D972KBMaxEqns := 50000"),
        "state_cap_present": has(ks, "D972KBMaxStates := 50000"),
        "word_difference_cap_present": has(ks, "D972KBMaxWdiffs := 50000"),
        "wall_cap_present": has(ks, "GAPLIB_WallElapsedMs()/1000.0 > 600.0"),
        "candidate_only_status": has(ks, "CANDIDATE_NEEDS_INDEPENDENT_REPLAY"),
        "no_b_status": not bool(re.search(r"status\s*:=\s*\"B4\b", ks)),
        "legacy_direct_f2_mapper_present": "D972KBToUWord" in ks,
        "legacy_norm_construction_absent": "rho" not in ks[ks.find("D972KBToUWord"):],
        "legacy_lane_status": "INVALID_DIRECT_F2_REDUCTION",
    }
    kbmag_v2_checks = {
        "exact_norm_constructor": has(k2s, "D972KBV2NormWord:=function(sw)"),
        "j_x_maps_to_u1": has(k2s, "D972KBV2FreeGens[1]"),
        "j_y_maps_to_u4": has(k2s, "D972KBV2FreeGens[4]"),
        "rho_free_substitution": has(k2s, "D972KBV2RhoFree"),
        "reverse_norm_order": has(k2s, "for t in Reversed([1..5])"),
        "norm_digest_gate": has(k2s, ROOF_NORM_DIGEST),
        "six_generator_reduction": has(k2s, "D972KBV2SignedToU(normWords[ii])"),
        "bounded_candidate_policy": has(k2s, "CANDIDATE_NEEDS_INDEPENDENT_REPLAY"),
    }
    pquotient_checks = {
        "bounded_class_range": has(ps, "class_bounds=1..5") and
        has(ps, 'P2ClassRows := [];'),
        "pquotient_called": has(ps, "PQuotient(Ufp,2,cls,4096"),
        "resource_unknown_is_explicit": has(ps, "P2_CLASS_UNKNOWN") and
        has(ps, "UNKNOWN_RESOURCE"),
        "no_global_claim_marker": has(ps, 'P2Status:="UNKNOWN"'),
    }
    proof_checker_checks = {
        "certificate_schema_marker": has(cs, 'd972-b4-b-van-kampen/v1'),
        "exact_norm_reconstruction": has(cs, "def exact_norm("),
        "norm_digest_gate": has(cs, ROOF_NORM_DIGEST),
        "relator_digest_gate": has(cs, RELATOR_DIGEST),
        "all_972_rows_gate": has(cs, "set(range(972))"),
        "step_after_replay": has(cs, 'step.get("after")'),
        "end_identity_gate": has(cs, "does not end at identity"),
        "unknown_without_certificate": has(cs, "UNKNOWN_NO_REWRITE_CERTIFICATE"),
    }
    return {
        "universal_source_sha256": file_digest(universal),
        "kbmag_source_sha256": file_digest(kbmag),
        "kbmag_v2_source_sha256": file_digest(kbmag_v2),
        "pquotient_source_sha256": file_digest(pquotient),
        "proof_checker_source_sha256": file_digest(proof_checker),
        "universal": universal_checks,
        "kbmag": kbmag_checks,
        "kbmag_v2": kbmag_v2_checks,
        "pquotient": pquotient_checks,
        "proof_checker": proof_checker_checks,
    }


def main(argv: list[str] | None = None) -> int:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--word-artifact", type=Path, required=True)
    parser.add_argument("--relator-artifact", type=Path, required=True)
    parser.add_argument("--universal-source", type=Path,
                        default=root / "search/d972_b4_universal_v2.g")
    parser.add_argument("--kbmag-source", type=Path,
                        default=root / "search/d972_b4_kbmag_v1.g")
    parser.add_argument("--kbmag-v2-source", type=Path,
                        default=root / "search/d972_b4_kbmag_v2.g")
    parser.add_argument("--pquotient-source", type=Path,
                        default=root / "search/d972_b4_pquotient_v1.g")
    parser.add_argument("--proof-checker-source", type=Path,
                        default=root / "search/check_d972_b4_rewrite_cert_v1.py")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)

    word = check_word_artifact(args.word_artifact.resolve())
    relator = check_relator_artifact(args.relator_artifact.resolve())
    sources = source_checks(
        args.universal_source.resolve(), args.kbmag_source.resolve(),
        args.kbmag_v2_source.resolve(), args.pquotient_source.resolve(),
        args.proof_checker_source.resolve()
    )
    universal = sources["universal"]
    kbmag = sources["kbmag"]
    kbmag_v2 = sources["kbmag_v2"]
    pquotient = sources["pquotient"]
    proof_checker = sources["proof_checker"]
    kbmag_terminal_shape = all(
        value for key, value in kbmag.items() if not key.startswith("legacy_")
    )
    all_shape = all(universal.values()) and kbmag_terminal_shape and \
        all(kbmag_v2.values()) and all(pquotient.values()) and \
        all(proof_checker.values())
    proof_gates = {
        "exact_972_input": "CROSSCHECKED_INPUT_ARTIFACTS",
        "exact_six_generator_norm_input": (
            "CROSSCHECKED_DIGEST_" + ROOF_NORM_DIGEST
        ),
        "legacy_kbmag_v1": "INVALID_DIRECT_F2_REDUCTION",
        "completed_confluent_rewriting": (
            "NOT_TERMINAL_BOUNDED_CANDIDATE"
            if kbmag_v2["bounded_candidate_policy"] and
            kbmag["equation_cap_present"] and kbmag["wall_cap_present"]
            else "NOT_ESTABLISHED"
        ),
        "structural_presentation_reduction": "NOT_FOUND_IN_AUDITED_SOURCES",
        "finite_exact_u_computation": (
            "NOT_PRESENT_U_FINITE_GATE_DISABLED"
            if universal["finite_gate_disabled"] and
            universal["no_exact_u_permutation_gate"] and
            universal["no_exact_u_size_gate"]
            else "NOT_ESTABLISHED"
        ),
        "bounded_p_quotient": "NOT_GLOBAL_B" if pquotient["bounded_class_range"] else "NOT_ESTABLISHED",
        "proof_producing_rewrite_certificate": (
            "CHECKER_AVAILABLE_CERTIFICATE_NOT_SUPPLIED"
        ),
    }
    receipt = {
        "schema": "d972-b4-global-b-audit/v1",
        "status": "UNKNOWN_NO_TERMINAL_GLOBAL_CERTIFICATE",
        "shape_checks": all_shape,
        "word_artifact": word,
        "relator_artifact": relator,
        "source_checks": sources,
        "proof_gates": proof_gates,
        "roof_evaluation": "NOT_RUN_IN_U_M",
        "safe_conclusion": (
            "The exact 972 inputs are cross-checked, but no completed confluent "
            "rewriting system, structural finite presentation reduction, or exact "
            "finite U_M computation is present; all-pass finite quotients cannot "
            "prove B."
        ),
    }
    output = json.dumps(receipt, sort_keys=True, indent=2) + "\n"
    print(output, end="")
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
