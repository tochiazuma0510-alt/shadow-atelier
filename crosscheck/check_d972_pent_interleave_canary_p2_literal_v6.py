#!/usr/bin/env python3
"""Independent p=2 literal-A.18 replay for the immutable v14 handoff.

Only the immutable receipt/manifest and hash-bound independent checker lineage
are consumed.  Producer source, helpers, preregistration, effective sources,
reports, and logs are outside this checker's input surface.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import pathlib
import time
from collections import Counter


ROOT = pathlib.Path(__file__).resolve().parents[1]
RECEIPT_PATH = ROOT / "ci" / "pent159n_p2_v14_artifacts_32660080668" / "d972_pent_interleave_canary_p2_receipt_v14_20260824.json"
RECEIPT_BYTES = 234702
RECEIPT_SHA256 = "2722e4acfd7087a613bdc63b15a8741c34c84480658682565e3b5af833f75ed5"
MANIFEST_PATH = ROOT / "search" / "certs" / "d972_pent_interleave_canary_p2_manifest_v14_20260824.json"
MANIFEST_BYTES = 7566
MANIFEST_SHA256 = "199178782a709723e215e37e6be32346ce369b6ad4335679a0770d64ec3d6fe2"
RUN_ID = 32660080668
COMMIT = "a2cdcd2c95d5ac031bb45641132a4f9a16935a08"

V1_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
V1_BYTES = 50135
V1_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"
BASELINE_PATH = ROOT / "crosscheck" / "verdicts" / "d972_pent_interleave_canary_checker_baseline_v2_20260824.json"
BASELINE_BYTES = 86235
BASELINE_SHA256 = "3e7780760e2b046125b927540ce18229fe7777bb848a641c94256c8ffe8257b8"
BASELINE_SELF_SHA256 = "60f0806a4fe45af33448c6705aeae3e23a8243ade6d376b40979f1f0ecba6126"

COFACE_LABELS = ("phi234", "phi12_3_4", "phi1_23_4", "phi1_2_34", "phi123")
PRINTED_A18 = (
    ((4,), (5,), (6,)),
    ((2, 4), (3, 5), (6,)),
    ((1, 2), (3,), (5, 6)),
    ((1,), (2, 3), (4, 5)),
    ((1,), (2,), (4,)),
)
F2_CONTEXTS = (
    ((4,), (6,)),
    ((2, 4), (6,)),
    ((1, 2), (5, 6)),
    ((1,), (4, 5)),
    ((1,), (4,)),
)
PAPER_FACTOR_LABELS = ("phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123")
PAPER_FACTOR_CODES = ("A^-1", "B^-1", "C", "E", "F")
NATIVE_LITERAL_CODES = ("F", "E", "C", "B^-1", "A^-1")
REVERSED_RELATOR_FLAGS = (True, True, False, True, True, False, False, False, True, True)
REVERSED_FIRST_COORDS_SHA256 = "5950226121a327d496ebfc908d7dddfb8c447bfc82a6d5c34d2b4b419b17a5b1"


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
    spec = importlib.util.spec_from_file_location("pent_literal_v1_frozen", V1_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import frozen independent v1 checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def product(alg, values) -> tuple[int, ...]:
    result = alg.one
    for value in values:
        result = alg.mul(result, value)
    return result


def f2_coface_values(v1, alg4, word: tuple[int, ...]) -> dict[str, tuple[int, ...]]:
    names = ("phi_234", "phi_12_3_4", "phi_1_23_4", "phi_1_2_34", "phi_123")
    return {
        name: alg4.eval_word(word, tuple(alg4.eval_word(image) for image in images))
        for name, images in zip(names, F2_CONTEXTS)
    }


def dpap_values(v1, alg4, word: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, ...], tuple[tuple[int, ...], ...]]:
    """Return literal Dpap, section-9.1 order mutant, and paper factors.

    A.18 generator-image products are consumed unchanged.  The separate outer
    paper-product bridge reverses the five paper factors in native evaluation.
    """
    raw = f2_coface_values(v1, alg4, word)
    paper_factors = (
        alg4.inv(raw["phi_12_3_4"]),
        alg4.inv(raw["phi_1_2_34"]),
        raw["phi_234"],
        raw["phi_1_23_4"],
        raw["phi_123"],
    )
    literal = product(alg4, reversed(paper_factors))
    mutant = product(alg4, paper_factors)
    return literal, mutant, paper_factors


def literal_residual_word(v1, word: tuple[int, ...]) -> tuple[int, ...]:
    # v1's named order-mutant word is exactly the native evaluation of the
    # literal paper Dpap after the separate outer factor bridge.
    return v1.residual_word(word, True)


def relation_audit(v1, alg4) -> dict[str, object]:
    direct_rows = []
    reversed_rows = []
    first_reversed_failure = None
    for slot, (label, images) in enumerate(zip(COFACE_LABELS, PRINTED_A18)):
        direct_images = tuple(alg4.eval_word(image) for image in images)
        reversed_images = tuple(alg4.eval_word(tuple(reversed(image))) for image in images)
        for relator_index, relator in enumerate(v1.PB3_RELATORS):
            direct_value = alg4.eval_word(relator, direct_images)
            reversed_value = alg4.eval_word(relator, reversed_images)
            direct_coords = alg4.coords(direct_value)
            reversed_coords = alg4.coords(reversed_value)
            direct_rows.append({
                "slot_zero_based": slot,
                "slot": label,
                "relator_zero_based": relator_index,
                "images": [list(image) for image in images],
                "identity": direct_value == alg4.one,
                "coords_sha256": digest(direct_coords),
            })
            row = {
                "slot_zero_based": slot,
                "slot": label,
                "relator_zero_based": relator_index,
                "images": [list(reversed(image)) for image in images],
                "identity": reversed_value == alg4.one,
                "coords_sha256": digest(reversed_coords),
            }
            reversed_rows.append(row)
            if first_reversed_failure is None and reversed_value != alg4.one:
                first_reversed_failure = dict(row, coords=list(reversed_coords), source_relator=list(relator))
    return {
        "literal_rows": direct_rows,
        "literal_identity_flags": [row["identity"] for row in direct_rows],
        "old_reversal_rows": reversed_rows,
        "old_reversal_identity_flags": [row["identity"] for row in reversed_rows],
        "first_old_reversal_failure": first_reversed_failure,
    }


def replay(v1, receipt: dict[str, object]) -> dict[str, object]:
    alg2 = v1.TruncatedGroupAlgebra(2, 2, ())
    alg3 = v1.TruncatedGroupAlgebra(2, 3, v1.PB3_RELATORS)
    alg4 = v1.TruncatedGroupAlgebra(2, 6, v1.PB4_RELATORS)
    q2_words, q2_elements = v1.enumerate_group(alg2, alg2.generators)
    _, q3_elements = v1.enumerate_group(alg3, alg3.generators)
    x, y = alg2.generators
    seed = v1.comm(alg2, x, y)
    conjugates = {alg2.mul(alg2.mul(alg2.inv(g), seed), g) for g in q2_elements}
    derived = v1.subgroup_generated(alg2, list(conjugates))

    instrument = receipt["commutator_instrument"]
    instrument_seen: set[tuple[int, ...]] = set()
    instrument_rows = []
    instrument_mismatches = []
    pc_to_semantic: dict[tuple[int, ...], tuple[int, ...]] = {}
    semantic_to_pc: dict[tuple[int, ...], tuple[int, ...]] = {}
    for index, row in enumerate(instrument["rows"]):
        word = tuple(row["f_word"])
        fvalue = alg2.eval_word(word)
        literal, _, _ = dpap_values(v1, alg4, word)
        deletion_values = v1.deletion_values(alg3, literal_residual_word(v1, word))
        deletion_flags = [value == alg3.one for value in deletion_values]
        nonzero = literal != alg4.one
        if row["nonzero"] != nonzero:
            instrument_mismatches.append([index, "nonzero", row["nonzero"], nonzero])
        if row["four_deletions"] != deletion_flags:
            instrument_mismatches.append([index, "four_deletions", row["four_deletions"], deletion_flags])
        pc_key = tuple(row["f_coords"])
        if pc_key in pc_to_semantic and pc_to_semantic[pc_key] != fvalue:
            instrument_mismatches.append([index, "pc_to_semantic_collision"])
        if fvalue in semantic_to_pc and semantic_to_pc[fvalue] != pc_key:
            instrument_mismatches.append([index, "semantic_to_pc_collision"])
        pc_to_semantic[pc_key] = fvalue
        semantic_to_pc[fvalue] = pc_key
        instrument_seen.add(fvalue)
        instrument_rows.append({
            "f_coords": list(alg2.coords(fvalue)),
            "defect_coords": list(alg4.coords(literal)),
            "nonzero": nonzero,
            "four_deletions": deletion_flags,
        })

    trace = receipt["actual_charming_onto_gate"]["full_gate_trace"]
    theta_images = ((2,), (1,))
    tau_images = ((2,), (-2, -1))
    tau2_images = ((-2, -1), (1,))
    trace_seen: set[tuple[int, tuple[int, ...]]] = set()
    trace_mismatches = []
    trace_rows = []
    rejection_counts: Counter[str] = Counter()
    independent_survivors: set[tuple[int, tuple[int, ...]]] = set()
    pc_coordinate_bijection = True
    for index, row in enumerate(trace):
        m = row["m"]
        word = tuple(row["f_word"])
        fvalue = alg2.eval_word(word)
        pc_key = tuple(row["f_coords"])
        if pc_key in pc_to_semantic and pc_to_semantic[pc_key] != fvalue:
            pc_coordinate_bijection = False
        if fvalue in semantic_to_pc and semantic_to_pc[fvalue] != pc_key:
            pc_coordinate_bijection = False
        pc_to_semantic[pc_key] = fvalue
        semantic_to_pc[fvalue] = pc_key
        pair = (m, fvalue)
        if pair in trace_seen:
            trace_mismatches.append([index, "duplicate_semantic_pair"])
        trace_seen.add(pair)

        u = 2 * m + 1
        unit = math.gcd(u, 4) == 1
        is_derived = fvalue in derived
        h1 = alg2.mul(fvalue, v1.automorphism_value(alg2, word, theta_images)) == alg2.one
        ymf_word = (2,) * m + word
        h2 = product(alg2, (
            v1.automorphism_value(alg2, ymf_word, tau2_images),
            v1.automorphism_value(alg2, ymf_word, tau_images),
            alg2.eval_word(ymf_word),
        )) == alg2.one
        image_x = alg2.power(x, u)
        image_y = product(alg2, (alg2.inv(fvalue), alg2.power(y, u), fvalue))
        generated_order = len(v1.subgroup_generated(alg2, [image_x, image_y]))
        onto = generated_order == len(q2_elements)
        passed = unit and is_derived and h1 and h2 and onto
        if not unit:
            reason = "unit_fail"
        elif not is_derived:
            reason = "derived_fail"
        elif not h1:
            reason = "hexagon_310_fail"
        elif not h2:
            reason = "hexagon_311_fail"
        elif not onto:
            reason = "onto_fail"
        else:
            reason = "pass"
        rejection_counts[reason] += 1
        if passed:
            independent_survivors.add(pair)
        for field, expected in (("m", m), ("u", u), ("unit", unit), ("derived", is_derived), ("passed", passed), ("rejection_reason", reason)):
            if row.get(field) != expected:
                trace_mismatches.append([index, field, row.get(field), expected])
        if is_derived and row.get("literal_gentle_hexagon_310") != h1:
            trace_mismatches.append([index, "literal_gentle_hexagon_310", row.get("literal_gentle_hexagon_310"), h1])
        if is_derived and h1 and row.get("literal_gentle_hexagon_311") != h2:
            trace_mismatches.append([index, "literal_gentle_hexagon_311", row.get("literal_gentle_hexagon_311"), h2])
        if is_derived and h1 and h2:
            if row.get("onto") != onto:
                trace_mismatches.append([index, "onto", row.get("onto"), onto])
            if row.get("generated_order_decimal") != str(generated_order):
                trace_mismatches.append([index, "generated_order_decimal", row.get("generated_order_decimal"), str(generated_order)])
        trace_rows.append([m, list(alg2.coords(fvalue)), unit, is_derived, h1, h2, onto, passed, reason])

    survivor_mismatches = []
    receipt_survivors: set[tuple[int, tuple[int, ...]]] = set()
    survivor_rows = []
    for index, row in enumerate(receipt["actual_charming_onto_gate"]["survivors"]):
        m = row["m"]
        word = tuple(row["f_word"])
        fvalue = alg2.eval_word(word)
        literal, _, _ = dpap_values(v1, alg4, word)
        nonzero = literal != alg4.one
        pair = (m, fvalue)
        receipt_survivors.add(pair)
        if row["nonzero"] != nonzero:
            survivor_mismatches.append([index, "nonzero", row["nonzero"], nonzero])
        survivor_rows.append([m, list(alg2.coords(fvalue)), list(alg4.coords(literal)), nonzero])

    distinct = 0
    factor_rows = 0
    both = 0
    residual_rows = 0
    pair_total = 0
    first_wrong = None
    q2_transversal = [row for row in trace if row["m"] == 0]
    for row in q2_transversal:
        word = tuple(row["f_word"])
        literal, mutant, paper_factors = dpap_values(v1, alg4, word)
        pair_labels = [
            [PAPER_FACTOR_LABELS[i], PAPER_FACTOR_LABELS[j]]
            for i, j in itertools.combinations(range(5), 2)
            if alg4.mul(paper_factors[i], paper_factors[j]) != alg4.mul(paper_factors[j], paper_factors[i])
        ]
        is_distinct = literal != mutant
        has_pair = bool(pair_labels)
        residuals_noncommute = v1.comm(alg4, literal, mutant) != alg4.one
        distinct += int(is_distinct)
        factor_rows += int(has_pair)
        both += int(is_distinct and has_pair)
        residual_rows += int(residuals_noncommute)
        pair_total += len(pair_labels)
        if first_wrong is None and is_distinct and has_pair:
            first_wrong = {
                "f_word": list(word),
                "f_semantic_coords": list(alg2.coords(alg2.eval_word(word))),
                "literal_coords": list(alg4.coords(literal)),
                "mutant_coords": list(alg4.coords(mutant)),
                "factor_pair_labels": pair_labels,
                "residuals_noncommute": residuals_noncommute,
            }

    first_nonzero = receipt["brunnian_degree3"]["concrete_first_nonzero"]
    first_word = tuple(first_nonzero["f_word"])
    first_literal, _, _ = dpap_values(v1, alg4, first_word)
    first_deletions = v1.deletion_values(alg3, literal_residual_word(v1, first_word))

    return {
        "quotients": {
            "orders": [len(q2_elements), len(q3_elements), 2**26],
            "filtration_dimensions": [list(alg2.filtration_dimensions()), list(alg3.filtration_dimensions()), list(alg4.filtration_dimensions())],
            "derived_order": len(derived),
        },
        "relation_audit": relation_audit(v1, alg4),
        "instrument": {
            "complete": instrument_seen == derived,
            "unique_count": len(instrument_seen),
            "identity_count": sum(not row["nonzero"] for row in instrument_rows),
            "nonidentity_count": sum(row["nonzero"] for row in instrument_rows),
            "row_mismatches": instrument_mismatches,
            "semantic_rows_sha256": digest(instrument_rows),
        },
        "gate": {
            "semantic_pair_count": len(trace_seen),
            "pc_coordinate_bijection": pc_coordinate_bijection and len(pc_to_semantic) == len(semantic_to_pc) == 128,
            "trace_mismatches": trace_mismatches,
            "rejection_counts": dict(sorted(rejection_counts.items())),
            "independent_survivor_count": len(independent_survivors),
            "receipt_survivor_count": len(receipt_survivors),
            "survivor_sets_equal": independent_survivors == receipt_survivors,
            "survivor_mismatches": survivor_mismatches,
            "nonidentity_survivor_count": sum(row[-1] for row in survivor_rows),
            "semantic_trace_sha256": digest(trace_rows),
            "semantic_survivors_sha256": digest(survivor_rows),
            "receipt_full_trace_canonical_sha256": digest(trace),
            "receipt_coverage_projection": ["f_coords", "m", "rejection_reason"],
            "receipt_coverage_projection_sha256": digest([
                {"f_coords": row["f_coords"], "m": row["m"], "rejection_reason": row["rejection_reason"]}
                for row in trace
            ]),
            "receipt_coverage_pin": receipt["actual_charming_onto_gate"].get("coverage_sha256"),
        },
        "wrong_order": {
            "universe_count": len(q2_transversal),
            "distinct_count": distinct,
            "factor_noncommuting_row_count": factor_rows,
            "distinct_and_factor_noncommuting_row_count": both,
            "residual_noncommuting_row_count": residual_rows,
            "factor_noncommuting_pair_total": pair_total,
            "first": first_wrong,
        },
        "brunnian": {
            "first_receipt_word_nonidentity": first_literal != alg4.one,
            "first_receipt_word_four_deletions_identity": [value == alg3.one for value in first_deletions],
            "first_receipt_word_coords_sha256": digest(alg4.coords(first_literal)),
        },
        "unused_canonical_q2_word_count": len(q2_words),
    }


def validate(v1, receipt: dict[str, object], manifest: dict[str, object], handoff: dict[str, object]) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    failures: list[str] = []
    baseline_bytes = bind_file(BASELINE_PATH, BASELINE_BYTES, BASELINE_SHA256)
    baseline = json.loads(baseline_bytes)
    baseline_self = digest({key: value for key, value in baseline.items() if key != "self_digest_sha256"})
    semantic = replay(v1, receipt)

    add_check(checks, failures, "RECEIPT_SCHEMA_STATUS", receipt.get("schema") == "d972-pent-interleave-canary-p2/v14" and receipt.get("status") == "MEASURED_P2_LITERAL_A18_IDENTITY_SERIALIZATION_REPAIR_V14", {"schema": receipt.get("schema"), "status": receipt.get("status")})
    add_check(checks, failures, "MANIFEST_SCHEMA_STATUS", manifest.get("schema") == "d972-pent-interleave-canary-p2-execution-manifest/v14" and manifest.get("status") == "DISPATCH_READY_NOT_RUN", {"schema": manifest.get("schema"), "status": manifest.get("status")})
    add_check(checks, failures, "HANDOFF_RUN_COMMIT", handoff["run_id"] == RUN_ID and handoff["commit"] == COMMIT, {"run_id": handoff["run_id"], "commit": handoff["commit"]})
    add_check(checks, failures, "FROZEN_BASELINE_BIND", baseline.get("self_digest_sha256") == baseline_self == BASELINE_SELF_SHA256, baseline_self)

    q3_source = receipt["quotients"]["Q3"]["source_presentation"]
    q4_source = receipt["quotients"]["Q4"]["source_presentation"]
    add_check(checks, failures, "SOURCE_PRESENTATIONS_EXACT", q3_source.get("relations") == [list(row) for row in v1.PB3_RELATORS] and q4_source.get("relations") == [list(row) for row in v1.PB4_RELATORS] and q3_source.get("faithful_artin_replay") is True and q4_source.get("faithful_artin_replay") is True, {"PB3_relators": q3_source.get("relation_count"), "PB4_relators": q4_source.get("relation_count")})
    marked = receipt["marked_maps"]
    expected_table = [[list(word) for word in images] for images in PRINTED_A18]
    expected_contexts = [[list(word) for word in images] for images in F2_CONTEXTS]
    table_ok = all(marked.get(key) == expected_table for key in ("a18_printed_paper_table", "a18_serialized_native_table", "coface_table")) and marked.get("a18_printed_paper_table_sha256") == marked.get("a18_serialized_native_table_sha256") == marked.get("coface_table_sha256") == digest(expected_table) and marked.get("coface_table_serialization") == "literal printed A.18 group products consumed unchanged in native multiplication order"
    add_check(checks, failures, "LITERAL_A18_IDENTITY_SERIALIZATION", table_ok and marked.get("a18_F2_context_paper_words_by_slot_0_to_4") == expected_contexts and marked.get("a18_F2_context_native_words_by_slot_0_to_4") == expected_contexts, {"table_sha256": digest(expected_table), "serialization": marked.get("coface_table_serialization")})

    relation = semantic["relation_audit"]
    receipt_gate = marked["a18_source_relator_gate"]
    receipt_literal_flags = [row["passed"] for row in receipt_gate["literal_relator_gate_rows"]]
    receipt_reversal_flags = [row["passed"] for row in receipt_gate["old_reversal_mutant_rows"]]
    add_check(checks, failures, "ALL_FIVE_COFACES_BOTH_PB3_RELATORS_LITERAL", relation["literal_identity_flags"] == [True] * 10 and receipt_literal_flags == [True] * 10 and receipt_gate.get("literal_all_relators_preserved") is True and receipt_gate.get("literal_relator_gate_row_count") == 10, {"checker": relation["literal_identity_flags"], "receipt": receipt_literal_flags})
    first_reversal = relation["first_old_reversal_failure"]
    reversal_ok = tuple(relation["old_reversal_identity_flags"]) == REVERSED_RELATOR_FLAGS and tuple(receipt_reversal_flags) == REVERSED_RELATOR_FLAGS and first_reversal is not None and first_reversal["slot_zero_based"] == 1 and first_reversal["relator_zero_based"] == 0 and first_reversal["coords_sha256"] == REVERSED_FIRST_COORDS_SHA256 and receipt_gate.get("old_reversal_mutant_accepted_as_coface") is False
    add_check(checks, failures, "OLD_REVERSED_WORD_MUTANT_REJECTED", reversal_ok, {"checker_flags": relation["old_reversal_identity_flags"], "receipt_flags": receipt_reversal_flags, "first_checker_failure": first_reversal, "receipt_required_failure": receipt_gate.get("required_old_reversal_mutant_failure")})

    controls = receipt["destructive_controls"]
    add_check(checks, failures, "A18_GATE_PRECEDES_CENSUS", controls.get("literal_A18_source_relator_gate_before_census") is True and controls.get("literal_A18_source_relator_gate_pass") is True and controls.get("direct_use_count_fitting_reversal_accepted_as_coface") is False and receipt_gate.get("gate_phase") == "after marked Q4 construction and before marked maps or any Q2 census", {"gate_phase": receipt_gate.get("gate_phase")})
    add_check(checks, failures, "DPAP_OUTER_BRIDGE_SEPARATE", controls.get("literal_Dpap_paper_factors") == list(PAPER_FACTOR_CODES) and controls.get("literal_Dpap_native_factors") == list(NATIVE_LITERAL_CODES) and controls.get("section_9_1_mutant_paper_factors") == list(reversed(PAPER_FACTOR_CODES)) and controls.get("section_9_1_mutant_native_factors") == list(PAPER_FACTOR_CODES) and controls.get("section_9_1_order_mutant_only") is True, {key: controls.get(key) for key in ("literal_Dpap_paper_factors", "literal_Dpap_native_factors", "section_9_1_mutant_paper_factors", "section_9_1_mutant_native_factors")})

    quotient = semantic["quotients"]
    producer_orders = [int(receipt["quotients"][name]["order_decimal"]) for name in ("Q2", "Q3", "Q4")]
    add_check(checks, failures, "EXACT_ZASSENHAUS_QUOTIENT_ORDERS", quotient["orders"] == producer_orders == [128, 512, 2**26], {"checker": quotient["orders"], "receipt": producer_orders})
    add_check(checks, failures, "JENNINGS_FILTRATION_AND_DERIVED", quotient["filtration_dimensions"] == [[1, 2, 4, 8], [1, 3, 7, 15], [1, 6, 25, 90]] and quotient["derived_order"] == 8, quotient)

    inst = semantic["instrument"]
    producer_inst = receipt["commutator_instrument"]
    add_check(checks, failures, "COMPLETE_COMMUTATOR_UNIVERSE", inst["complete"] and inst["unique_count"] == producer_inst["enumerated_count"] == producer_inst["derived_order"] == 8 and producer_inst["no_omission_duplicate"] is True, {"checker_unique": inst["unique_count"], "receipt": producer_inst["enumerated_count"]})
    add_check(checks, failures, "INSTRUMENT_LITERAL_DPAP_REPLAY", not inst["row_mismatches"] and (inst["identity_count"], inst["nonidentity_count"]) == (4, 4) and producer_inst["nonzero_count"] == 4, {"identity": inst["identity_count"], "nonidentity": inst["nonidentity_count"], "mismatches": inst["row_mismatches"], "semantic_sha256": inst["semantic_rows_sha256"]})
    add_check(checks, failures, "INSTRUMENT_RECEIPT_COVERAGE_DIGEST", producer_inst.get("coverage_sha256") == digest(producer_inst.get("rows")), producer_inst.get("coverage_sha256"))

    gate = semantic["gate"]
    producer_gate = receipt["actual_charming_onto_gate"]
    add_check(checks, failures, "FULL_GATE_UNIVERSE_AND_BIJECTION", gate["semantic_pair_count"] == producer_gate["raw_pair_count"] == producer_gate["evaluated_count"] == 512 and gate["pc_coordinate_bijection"] and producer_gate["no_omission_duplicate"] is True, {"semantic_pairs": gate["semantic_pair_count"], "pc_bijection": gate["pc_coordinate_bijection"]})
    expected_rejections = {"derived_fail": 480, "hexagon_310_fail": 16, "hexagon_311_fail": 8, "pass": 8}
    add_check(checks, failures, "SEQUENTIAL_CHARMING_ONTO_GATE_REPLAY", not gate["trace_mismatches"] and gate["rejection_counts"] == expected_rejections, {"counts": gate["rejection_counts"], "mismatch_count": len(gate["trace_mismatches"]), "semantic_sha256": gate["semantic_trace_sha256"]})
    add_check(checks, failures, "ACTUAL_CHARMING_ONTO_SURVIVORS_LITERAL_DPAP", gate["survivor_sets_equal"] and not gate["survivor_mismatches"] and gate["independent_survivor_count"] == gate["receipt_survivor_count"] == producer_gate["surviving_count"] == 8 and gate["nonidentity_survivor_count"] == producer_gate["nonzero_survivor_count"] == 0 and producer_gate["actual_charming_witness_exists"] is False, {"survivors": gate["independent_survivor_count"], "nonidentity": gate["nonidentity_survivor_count"], "mismatches": gate["survivor_mismatches"], "semantic_sha256": gate["semantic_survivors_sha256"]})
    coverage_pin = producer_gate.get("coverage_sha256")
    add_check(checks, failures, "GATE_RECEIPT_COVERAGE_DIGESTS", coverage_pin == gate["receipt_coverage_projection_sha256"] and producer_gate.get("survivor_sha256") == digest(producer_gate.get("survivors")), {"coverage_projection": gate["receipt_coverage_projection"], "coverage_sha256": coverage_pin, "canonical_full_trace_sha256": gate["receipt_full_trace_canonical_sha256"], "survivor_sha256": producer_gate.get("survivor_sha256")})

    wrong = semantic["wrong_order"]
    expected_wrong = {
        "universe_count": 128,
        "distinct_count": 64,
        "factor_noncommuting_row_count": 96,
        "distinct_and_factor_noncommuting_row_count": 64,
        "residual_noncommuting_row_count": 0,
        "factor_noncommuting_pair_total": 896,
    }
    checker_wrong = {key: wrong[key] for key in expected_wrong}
    receipt_wrong = {
        "universe_count": controls.get("wrong_order_full_Q2_universe_count"),
        "distinct_count": controls.get("wrong_order_full_Q2_distinct_count"),
        "factor_noncommuting_row_count": controls.get("wrong_order_factor_noncommuting_row_count"),
        "distinct_and_factor_noncommuting_row_count": controls.get("wrong_order_actual_distinct_and_factor_noncommuting_row_count"),
        "residual_noncommuting_row_count": controls.get("wrong_order_full_Q2_noncommuting_count"),
        "factor_noncommuting_pair_total": controls.get("wrong_order_noncommuting_factor_pair_total"),
    }
    add_check(checks, failures, "FULL_ACTUAL_FIVE_COFACE_WRONG_ORDER_UNIVERSE", checker_wrong == receipt_wrong == expected_wrong, {"checker": checker_wrong, "receipt": receipt_wrong})
    witness = controls.get("wrong_order_noncommuting_discriminator", {})
    receipt_pairs = sorted(tuple(row["labels"]) for row in witness.get("noncommuting_factor_pairs", []))
    checker_pairs = sorted(tuple(row) for row in wrong["first"]["factor_pair_labels"])
    witness_ok = witness.get("actual_coface_Dpap_row") is True and witness.get("source") == "actual complete-Q2 literal-A.18 homomorphism-gated Dpap row" and witness.get("residuals_distinct") is True and witness.get("relevant_factor_noncommutation") is True and witness.get("f_word") == wrong["first"]["f_word"] == [1, 1, 2] and receipt_pairs == checker_pairs and len(checker_pairs) == 10 and wrong["first"]["residuals_noncommute"] is False
    add_check(checks, failures, "SAME_ROW_NONCOMMUTING_ORDER_MUTANT", witness_ok, {"f_word": wrong["first"]["f_word"], "factor_pair_count": len(checker_pairs), "residuals_noncommute": wrong["first"]["residuals_noncommute"]})
    add_check(checks, failures, "EXTERNAL_S3_NOT_ACCEPTED", controls.get("wrong_order_external_S3_calibration_accepted_as_pass") is False and controls.get("wrong_order_control_requires_actual_coface_row") is True, {"external_accepted": controls.get("wrong_order_external_S3_calibration_accepted_as_pass"), "actual_required": controls.get("wrong_order_control_requires_actual_coface_row")})

    brun = semantic["brunnian"]
    receipt_brun = receipt["brunnian_degree3"]
    add_check(checks, failures, "BRUNNIAN_NONZERO_FOUR_DELETIONS", brun["first_receipt_word_nonidentity"] and brun["first_receipt_word_four_deletions_identity"] == [True] * 4 and receipt_brun.get("canary1_pass") is True, brun)
    add_check(checks, failures, "DEGREE3_DELETION_KERNEL_ORDER", int(receipt_brun.get("finite_degree3_deletion_kernel_order_decimal")) == 4 and baseline["raw_lie_calibration"][0]["kernel_dimension"] == 2, {"finite_order": receipt_brun.get("finite_degree3_deletion_kernel_order_decimal"), "raw_lie_dimension_calibration_only": 2})

    corrections = receipt["frozen_corrections"]
    add_check(checks, failures, "ORIGINAL_W2_REJECTED", corrections.get("original_W2", {}).get("status") == v1.ORIGINAL_W2_TOKEN and corrections.get("original_W2", {}).get("executed_as_class3") is False, corrections.get("original_W2"))
    add_check(checks, failures, "RAW_LIE_CALIBRATION_ONLY", corrections.get("raw_lie", {}).get("status") == v1.RAW_TOKEN and corrections.get("raw_lie", {}).get("imported_as_finite_survival_evidence") is False, corrections.get("raw_lie"))
    post = manifest.get("post_run", {})
    routing = receipt.get("execution_routing_addendum_159o", {})
    add_check(checks, failures, "PRIME_LOCAL_ROUTING", routing.get("automatic_K2_naming_forbidden") is True and post.get("automatic_K2_naming") is False and post.get("no_all_prime_inference") is True and post.get("producer_output_candidate_until_independent_replay") is True, {"receipt": routing, "manifest": post})
    deferred = receipt.get("deferred", {})
    add_check(checks, failures, "DEFERRED_SCOPE_NOT_PROMOTED", all(str(deferred.get(key, "")).startswith(("NOT_IN_", "ROUTE_")) for key in ("K1_intersection_isolation_diamond", "claim_cover_pent_canary_2", "p3_instrument", "p_specific_M_containment", "row36_full_fibre")), deferred)

    terminal = "PENT159N_P2_LITERAL_A18_CROSSCHECK_STOP" if failures else "PENT159N_P2_LITERAL_A18_CROSSCHECK_PASS__SCOPED"
    verdict: dict[str, object] = {
        "schema": "d972-pent-interleave-canary-p2-literal-a18-independent-crosscheck/v6",
        "date": "2026-08-24",
        "author_role": "independent Luna checker",
        "crosscheck_status": "STOP" if failures else "PASS",
        "terminal_token": terminal,
        "first_mismatch": failures[0] if failures else None,
        "handoff": handoff,
        "bound_lineage": {
            "checker_v1": {"path": V1_PATH.relative_to(ROOT).as_posix(), "bytes": V1_BYTES, "sha256": V1_SHA256},
            "pre_receipt_baseline_v2": {"path": BASELINE_PATH.relative_to(ROOT).as_posix(), "bytes": BASELINE_BYTES, "sha256": BASELINE_SHA256, "self_digest_sha256": BASELINE_SELF_SHA256},
        },
        "firewall": {
            "bound_before_parse": True,
            "producer_source_helper_prereg_effective_source_report_log_opened_or_imported": False,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
        },
        "semantic_replay": semantic,
        "checks": checks,
        "failures": failures,
        "scoped_result": {
            "prime": 2,
            "literal_A18_maps": "10/10 PB3 source-relator images identity",
            "old_reversal_mutant": "rejected at phi12_3_4 / PB3 relator 1",
            "commutator_instrument": "4/8 nonidentity",
            "actual_charming_onto_subset": "0/8 nonidentity",
            "wrong_order_aggregate": expected_wrong,
        },
        "receipt_digest_semantics": {
            "receipt_gate_coverage_sha256": gate["receipt_coverage_pin"],
            "coverage_projection": gate["receipt_coverage_projection"],
            "coverage_projection_sha256": gate["receipt_coverage_projection_sha256"],
            "canonical_full_gate_trace_sha256": gate["receipt_full_trace_canonical_sha256"],
            "projection_pin_matches": gate["receipt_coverage_pin"] == gate["receipt_coverage_projection_sha256"],
        },
        "scope": {
            "p3_crosschecked_or_inferred": False,
            "K2_named": False,
            "all_prime_inference": False,
            "row36_full_fibre_crosschecked": False,
            "isolation_diamond_crosschecked": False,
            "claim_cover_crosschecked": False,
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

    # Bind the complete immutable pair before parsing either JSON document.
    receipt_bytes = bind_file(args.receipt, RECEIPT_BYTES, RECEIPT_SHA256)
    manifest_bytes = bind_file(args.manifest, MANIFEST_BYTES, MANIFEST_SHA256)
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    v1 = load_v1()
    handoff = {
        "run_id": RUN_ID,
        "commit": COMMIT,
        "receipt_path": RECEIPT_PATH.relative_to(ROOT).as_posix(),
        "receipt_bytes": RECEIPT_BYTES,
        "receipt_sha256": RECEIPT_SHA256,
        "manifest_path": MANIFEST_PATH.relative_to(ROOT).as_posix(),
        "manifest_bytes": MANIFEST_BYTES,
        "manifest_sha256": MANIFEST_SHA256,
    }
    verdict = validate(v1, receipt, manifest, handoff)
    payload = canonical_bytes(verdict) + b"\n"
    if args.verdict_out.exists():
        raise RuntimeError(f"REFUSE_TO_OVERWRITE_VERDICT:{args.verdict_out}")
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    args.verdict_out.write_bytes(payload)
    print(json.dumps({
        "bytes": len(payload),
        "first_mismatch": verdict["first_mismatch"],
        "runtime_seconds": round(time.perf_counter() - started, 6),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "status": verdict["terminal_token"],
        "verdict": str(args.verdict_out),
    }, sort_keys=True))
    return 0 if not verdict["failures"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
