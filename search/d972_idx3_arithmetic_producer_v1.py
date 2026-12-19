#!/usr/bin/env python3
"""Fail-closed producer for the D972 IDX3 arithmetic datum.

The producer authenticates the frozen 972-key universe and the accepted
abstract compositum theorem.  It emits no 324-key subgroup unless the frozen
inputs also provide a finite Galois source quotient, marked generators, and
their generator-level Ihara projections.  Cardinality 324 is deliberately not
used as a membership classifier.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
RECEIPT = ROOT / "search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json"
MANIFEST = ROOT / "search/certs/d972_idx3_arithmetic_execution_manifest_v1_20260823.json"

PINS = {
    "mail": (
        "ops/inbox_codex/sol_task_159h_next_axis.txt",
        2983,
        "92ff294a880ad641325578566a9dd7d2afd06e4a39cc6ba0895377851672a18f",
    ),
    "reroute": (
        "ops/express/20260823_fable_sol_idx3_supply_reroute.md",
        1425,
        "17ffadf4f43c88ad649489c9c9512ae7ae09e4f4e3d77dd8e15d307585231838",
    ),
    "paper_2405": (
        "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf",
        710490,
        "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3",
    ),
    "dialogue": (
        "docs/対話帳.md",
        234377,
        "a5eadcc04468b593e0a1c7896409a59b55c6442ca489df6a91aac60d6e128a06",
    ),
    "p5prime": (
        "docs/notes/c1prime_s4_p5prime_closure_v2.md",
        8155,
        "3ce5f53923c63c20de95c5f5d36377457918ab5a7aa5ebb277de09a76e764bfc",
    ),
    "canonical_addendum": (
        "docs/notes/triad972_canonical_addendum_v2.md",
        3753,
        "5dc660dd0023bf9b1986cefa65ec9947ad5b3b366f210933dbe09ac2544c7659",
    ),
    "premise_reconciliation": (
        "sol/luna_reply_157bt_q5_premise_reconciliation.md",
        15379,
        "1f255b12093934a3944f5ac6a896b3b05d977c1441bdd6814c92b9f2c002817a",
    ),
    "word_keys": (
        "search/certs/d972_b4_word_key_artifact_v1_20260816.json",
        176474,
        "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
    ),
    "k9": (
        "certificates/K9.v1.json",
        173224,
        "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e",
    ),
    "s4": (
        "certificates/S4.v2.json",
        287984,
        "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d",
    ),
    "nf972": (
        "search/certs/nf972_sourcemap_a_tuples_v2_20260804.json",
        43751,
        "cfa1f3a917e2cd9d21ceaa7f77539633ccb22e8585da8b3248609008d0391801",
    ),
    "prior_negative_audit": (
        "search/certs/a_ar_membership_audit_v1_20260816.json",
        3620,
        "70ce07610e28c3ccceba703fc88a0a4dea55b6c3e2d0f06db73406054cfed212",
    ),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def load_pins() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    values: dict[str, Any] = {}
    ledger: list[dict[str, Any]] = []
    for name, (rel, expected_bytes, expected_sha) in PINS.items():
        path = ROOT / rel
        raw = path.read_bytes()
        actual_sha = sha256_bytes(raw)
        if len(raw) != expected_bytes or actual_sha != expected_sha:
            raise RuntimeError(
                f"pinned input drift: {rel}: bytes={len(raw)}, sha256={actual_sha}"
            )
        ledger.append(
            {
                "name": name,
                "path": rel,
                "bytes": len(raw),
                "sha256": actual_sha,
                "expected_match": True,
            }
        )
        if path.suffix == ".json":
            values[name] = json.loads(raw.decode("utf-8"))
        elif path.suffix in {".md", ".txt"}:
            values[name] = raw.decode("utf-8")
    return values, ledger


def frozen(value: Any) -> Any:
    if isinstance(value, list):
        return tuple(frozen(x) for x in value)
    if isinstance(value, dict):
        return tuple((k, frozen(v)) for k, v in sorted(value.items()))
    return value


def canonical_json_digest(value: Any) -> str:
    blob = json.dumps(
        value, ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("ascii")
    return sha256_bytes(blob)


def preflight_contract(candidate: dict[str, Any]) -> tuple[bool, str]:
    subgroup = candidate.get("finite_subgroup", {})
    bridge = candidate.get("arithmetic_bridge", {})
    keys = subgroup.get("sorted_keys", [])
    if len(keys) != 324:
        return False, "finite_subgroup.sorted_keys must contain exactly 324 rows"
    if len({frozen(k) for k in keys}) != 324:
        return False, "finite_subgroup.sorted_keys are not unique"
    if not subgroup.get("identity") or not subgroup.get("generators"):
        return False, "identity and subgroup generators are required"
    if not subgroup.get("closure_witness") or not subgroup.get("inverse_witness"):
        return False, "full closure and inverse witnesses are required"
    source = bridge.get("source_quotient", {})
    if source.get("order") != 324 or not source.get("multiplication_table"):
        return False, "a full order-324 finite Galois source quotient is required"
    images = bridge.get("generator_images", [])
    if not images:
        return False, "generator-level Ihara images are required"
    required = {"chi_mod36", "f_word", "key"}
    if any(not required.issubset(row) for row in images):
        return False, "every generator image needs chi_mod36, f_word, and key"
    if len(bridge.get("image_rows", [])) != 324:
        return False, "the complete 324-row image is required"
    if len(bridge.get("image_to_A_witness", [])) != 324:
        return False, "image_to_A needs 324 row witnesses"
    if len(bridge.get("A_to_image_witness", [])) != 324:
        return False, "A_to_image needs 324 row witnesses"
    return True, "PASS"


def mutant_results(keys: list[Any]) -> list[dict[str, Any]]:
    mutants = [
        (
            "MUT-SCALAR-324",
            {"finite_subgroup": {"claimed_count": 324}},
        ),
        (
            "MUT-FIRST-324-KEYS",
            {"finite_subgroup": {"sorted_keys": keys[:324]}},
        ),
        (
            "MUT-NO-SOURCE-TABLE",
            {
                "finite_subgroup": {
                    "sorted_keys": keys[:324],
                    "identity": keys[0],
                    "generators": [keys[1]],
                    "closure_witness": {"claimed": True},
                    "inverse_witness": {"claimed": True},
                },
                "arithmetic_bridge": {"source_quotient": {"order": 324}},
            },
        ),
        (
            "MUT-NO-GENERATOR-IMAGES",
            {
                "finite_subgroup": {
                    "sorted_keys": keys[:324],
                    "identity": keys[0],
                    "generators": [keys[1]],
                    "closure_witness": {"claimed": True},
                    "inverse_witness": {"claimed": True},
                },
                "arithmetic_bridge": {
                    "source_quotient": {
                        "order": 324,
                        "multiplication_table": [[0]],
                    }
                },
            },
        ),
        (
            "MUT-ONE-WAY-WITNESS",
            {
                "finite_subgroup": {
                    "sorted_keys": keys[:324],
                    "identity": keys[0],
                    "generators": [keys[1]],
                    "closure_witness": {"claimed": True},
                    "inverse_witness": {"claimed": True},
                },
                "arithmetic_bridge": {
                    "source_quotient": {
                        "order": 324,
                        "multiplication_table": [[0]],
                    },
                    "generator_images": [
                        {"chi_mod36": 1, "f_word": [], "key": keys[0]}
                    ],
                    "image_rows": keys[:324],
                    "image_to_A_witness": list(range(324)),
                    "A_to_image_witness": [],
                },
            },
        ),
    ]
    out = []
    for name, candidate in mutants:
        accepted, reason = preflight_contract(candidate)
        if accepted:
            raise RuntimeError(f"destructive mutant unexpectedly accepted: {name}")
        out.append({"name": name, "rejected": True, "first_failure": reason})
    return out


def main() -> int:
    values, ledger = load_pins()
    word_artifact = values["word_keys"]
    prior = values["prior_negative_audit"]
    dialogue = values["dialogue"]
    p5prime = values["p5prime"]

    rows = word_artifact["rows"]
    keys = [[row[0], row[1]] for row in rows]
    key_set = {frozen(key) for key in keys}
    universe_checks = {
        "word_artifact_schema": word_artifact["schema"]
        == "d972-b4-word-key-artifact/v1",
        "row_count_972": len(rows) == 972,
        "canonical_key_count_972": len(keys) == 972,
        "canonical_keys_unique": len(key_set) == 972,
        "word_artifact_declared_count_972": word_artifact["count"] == 972,
        "prior_audit_typed_map_absent": prior["checks"][
            "typed_arithmetic_map_present"
        ]
        is False,
        "prior_audit_complete_list_absent": prior["checks"][
            "complete_A_ar_list_present"
        ]
        is False,
        "t37_abstract_fibre_product_present": "A=G_1\\times_H G_2" in dialogue,
        "t37_no_row_classifier_statement_present": "row classifier" in dialogue,
        "p5prime_unit_exponent_present": "\\varepsilon\\in(\\mathbf Z/9)^\\times"
        in p5prime,
        "p5prime_exact_representative_disclaimed": "代表元の厳密等号は主張しない"
        in p5prime,
    }
    if not all(universe_checks.values()):
        failed = [name for name, ok in universe_checks.items() if not ok]
        raise RuntimeError(f"frozen-universe preflight failed: {failed}")

    first_missing = {
        "code": "IDX3-MARKED-COMMON-H-RESTRICTIONS-MISSING",
        "statement": (
            "The frozen corpus does not serialize the marked restriction "
            "homomorphisms res_1:G1->H and res_2:G2->H on the canonical "
            "K9/S4 rows.  In particular, no frozen unit-exponent/conjugator "
            "choice turns the P5' Kummer-subgroup equality into equality of "
            "marked representatives."
        ),
        "why_first": (
            "The marked restriction maps are needed before one can enumerate "
            "the fibre product Gamma=G1 x_H G2.  Consequently there is no "
            "canonical identity/table/generator serialization for Gamma and "
            "no typed generator images under PR_M o Ih; selecting any 324 "
            "of the 972 rows would be an untyped membership guess."
        ),
        "additional_relative_marking_gap": (
            "P5' pins equality of cyclic Kummer subgroups only, allows a unit "
            "exponent epsilon in (Z/9)^x, and explicitly disclaims equality of "
            "representatives.  The restriction maps to the common H are not "
            "serialized on the D972 row coordinates."
        ),
        "repair_payload": {
            "common_H_marking": [
                "canonical row list and multiplication table for H",
                "total res_1 and res_2 tables on the frozen G1/G2 rows",
                "the unit exponent, conjugator, and representative convention",
            ],
            "source_quotient": [
                "canonical element list for Gamma",
                "identity, inverse map, total multiplication table",
                "named generators and a checked presentation",
            ],
            "typed_generator_rows": [
                "chi(gamma_i) mod 36",
                "Ihara f_{gamma_i} as a signed F2 word",
                "PR_M image as the frozen canonical D972 key",
                "restriction images in G1, G2, and common H",
            ],
            "completion": [
                "enumerate the image from the generators",
                "prove exactly 324 distinct rows",
                "replay subgroup closure/inverses inside X972",
                "emit rowwise image_to_A and A_to_image witnesses",
            ],
        },
    }

    receipt = {
        "schema": "d972-idx3-arithmetic-receipt/v1",
        "status": "BLOCKED_UNKNOWN",
        "verified": False,
        "claim": (
            "No A_cand list and no arithmetic membership classification are "
            "emitted; the first irreducible typed source datum is absent."
        ),
        "generated_by": {
            "script": "search/d972_idx3_arithmetic_producer_v1.py",
            "script_sha256": sha256(Path(__file__).resolve()),
            "python": "3.13",
            "author_role": "producer; current independent checker not read",
        },
        "input_pins": ledger,
        "canonical_universe": {
            "status": "AUTHENTICATED_FINITE_UNIVERSE_ONLY",
            "count": len(keys),
            "unique_count": len(key_set),
            "sorted_key_list_sha256": canonical_json_digest(keys),
            "word_artifact_frozen_tuple_sha256": word_artifact[
                "frozen_tuple_sha256"
            ],
            "word_artifact_canonical_bytes_sha256": word_artifact[
                "canonical_bytes_sha256"
            ],
            "checks": universe_checks,
        },
        "accepted_abstract_package": {
            "X_order": 972,
            "G1_order": 108,
            "G2_order": 54,
            "U_order": 6,
            "H_order": 18,
            "A_abstract_order": 324,
            "A_abstract_index_in_X": 3,
            "A_abstract_core_order": 162,
            "abstract_description": "A=G1 x_H G2 inside X=G1 x_U G2",
            "grade": "paper-proof/theorem-framework-relative, not row membership",
            "source_pin": {
                "input_pin_name": "dialogue",
                "locator": "T-37 (including the explicit no-row-classifier caveat)",
            },
        },
        "finite_subgroup": {
            "status": "NOT_EMITTED_BLOCKED_UNKNOWN",
            "name": "A_cand",
            "sorted_keys": [],
            "count": 0,
            "identity": None,
            "generators": [],
            "closure_witness": None,
            "inverse_witness": None,
            "inclusion_witness": None,
            "reason": first_missing["why_first"],
        },
        "arithmetic_bridge": {
            "status": "NOT_EMITTED_BLOCKED_UNKNOWN",
            "map_type": "a_M = PR_M o Ih : G_Q -> GT(M)",
            "frozen_source_pins": {
                "abstract_compositum_theorem": {
                    "input_pin_name": "dialogue",
                    "locator": "T-37",
                },
                "relative_kummer_marking": {
                    "input_pin_name": "p5prime",
                    "locators": ["section 4, line 175", "section 4, line 185"],
                },
                "ihara_definition": {
                    "input_pin_name": "paper_2405",
                    "physical_pdf_pages": [4, 5],
                    "equations": [
                        "(1.5)",
                        "(1.6)",
                        "(1.7)",
                        "(1.8)",
                        "(1.9)",
                        "(1.10)",
                        "(1.11)",
                        "(1.12)",
                        "(1.13)",
                    ],
                },
            },
            "source_quotient": {
                "status": "MISSING_FROM_FROZEN_CORPUS",
                "expected_name": "Gamma = Gal(L_1 L_2/Q)",
                "expected_order": 324,
                "elements": [],
                "identity": None,
                "identity_index": None,
                "inverse_map": [],
                "multiplication_table": [],
                "generators": [],
                "presentation": None,
            },
            "generator_images": [],
            "ihara_projection_action_witnesses": [],
            "image_rows": [],
            "image_to_A_witness": [],
            "A_to_image_witness": [],
            "first_missing_datum": first_missing,
        },
        "paper_page_image_audit": {
            "pdf": "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf",
            "input_pin_name": "paper_2405",
            "physical_pages": [4, 5],
            "equations_checked": [
                "(1.5)",
                "(1.6)",
                "(1.7)",
                "(1.8)",
                "(1.9)",
                "(1.10)",
                "(1.11)",
                "(1.12)",
                "(1.13)",
            ],
            "finding": (
                "These pages define Ih, PR_N, Ih_N, GT_arith(N), and the "
                "cyclotomic diagrams.  They do not provide a finite source "
                "quotient, named Galois generators, or D972 generator rows."
            ),
            "inspection_mode": "pdftocairo PNG at 150 dpi; page images viewed at original detail",
        },
        "destructive_mutants": mutant_results(keys),
        "nonimplications": [
            "The abstract equality |A|=324 is not a 324-row classifier.",
            "The 324 escape28 roof targets are not elements of A_ar by type.",
            "The equation 972/3=324 does not select rows or prove closure.",
            "P5' cyclic-subgroup equality does not pin a representative or row map.",
            "No finite Galois quotient or generator image may be reconstructed by lexicographic choice.",
            "Nothing here proves arithmetic membership, non-membership, B4-A, or B4-B.",
        ],
    }

    RECEIPT.parent.mkdir(parents=True, exist_ok=True)
    RECEIPT.write_text(
        json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    receipt_bytes = RECEIPT.read_bytes()

    manifest = {
        "schema": "d972-idx3-arithmetic-execution-manifest/v1",
        "status": "COMPLETED_BLOCKED_UNKNOWN",
        "result": "first missing datum localized; no untyped 324-row artifact emitted",
        "producer": {
            "path": "search/d972_idx3_arithmetic_producer_v1.py",
            "bytes": Path(__file__).resolve().stat().st_size,
            "sha256": sha256(Path(__file__).resolve()),
        },
        "receipt": {
            "path": "search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json",
            "bytes": len(receipt_bytes),
            "sha256": sha256_bytes(receipt_bytes),
            "schema": receipt["schema"],
            "status": receipt["status"],
        },
        "commands": [
            "python -B search/d972_idx3_arithmetic_producer_v1.py --selftest-only",
            "python -B search/d972_idx3_arithmetic_producer_v1.py",
        ],
        "heavy_computation_required": False,
        "gha_required": False,
        "git_or_network_used": False,
        "checker_or_checker_output_read": False,
    }
    MANIFEST.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(
        json.dumps(
            {
                "status": receipt["status"],
                "receipt": str(RECEIPT.relative_to(ROOT)).replace("\\", "/"),
                "receipt_sha256": sha256(RECEIPT),
                "manifest": str(MANIFEST.relative_to(ROOT)).replace("\\", "/"),
                "manifest_sha256": sha256(MANIFEST),
            },
            separators=(",", ":"),
        )
    )
    return 0


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--selftest-only"]:
        values, _ = load_pins()
        rows = values["word_keys"]["rows"]
        keys = [[row[0], row[1]] for row in rows]
        results = mutant_results(keys)
        if not all(row["rejected"] for row in results):
            raise SystemExit("selftest failure")
        print("D972_IDX3_ARITHMETIC_PRODUCER_SELFTEST_PASS")
    elif sys.argv[1:]:
        raise SystemExit("usage: d972_idx3_arithmetic_producer_v1.py [--selftest-only]")
    else:
        raise SystemExit(main())
