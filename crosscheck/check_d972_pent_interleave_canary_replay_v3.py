#!/usr/bin/env python3
"""Bind and independently replay the immutable p=2 Stage0 receipt.

This checker imports only the frozen independent v3 checker lineage.  Producer
source, helpers, reports, run logs, and generated GAP sources are never opened.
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
V3_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v3.py"
V3_BYTES = 28236
V3_SHA256 = "c1ed5823d3667b521205edb94508ad55d017328f1f60d534ef6517162e6ff0cd"
V3_BASELINE_PATH = ROOT / "crosscheck" / "verdicts" / "d972_pent_interleave_canary_checker_baseline_v3_20260824.json"
V3_BASELINE_BYTES = 676127
V3_BASELINE_SHA256 = "d232dfb851b9ff0918e056fa9936aa1c36de84f3d91320941bbe0ae850535de1"
V2_BASELINE_PATH = ROOT / "crosscheck" / "verdicts" / "d972_pent_interleave_canary_checker_baseline_v2_20260824.json"
V2_BASELINE_BYTES = 86235
V2_BASELINE_SHA256 = "3e7780760e2b046125b927540ce18229fe7777bb848a641c94256c8ffe8257b8"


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
    actual_sha = sha256_file(path)
    if actual_sha != expected_sha256:
        raise RuntimeError(f"BIND_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256}")
    return path.read_bytes()


def load_v3():
    bind_file(V3_PATH, V3_BYTES, V3_SHA256)
    spec = importlib.util.spec_from_file_location("pent_v3_frozen", V3_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import frozen v3 checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


v3 = load_v3()
v2 = v3.v2
v1 = v3.v1


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def semantic_lower_central(alg, elements: set[tuple[int, ...]]) -> list[int]:
    current = set(elements)
    sizes = [len(current)]
    while len(current) > 1:
        seeds = {
            v1.comm(alg, value, generator)
            for value in current
            for generator in alg.generators
        }
        current = v3.normal_closure(alg, seeds)
        sizes.append(len(current))
    return sizes


def independent_semantics(receipt: dict[str, object]) -> dict[str, object]:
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
    instrument_semantic_rows = []
    instrument_row_mismatches = []
    producer_pc_to_semantic: dict[tuple[int, ...], tuple[int, ...]] = {}
    for index, row in enumerate(instrument["rows"]):
        word = tuple(row["f_word"])
        fvalue = alg2.eval_word(word)
        defect = v1.q4_defect(alg4, word)
        deletions = v1.deletion_values(alg3, v1.residual_word(word))
        deletion_flags = [value == alg3.one for value in deletions]
        if row["nonzero"] != (defect != alg4.one):
            instrument_row_mismatches.append([index, "nonzero"])
        if row["four_deletions"] != deletion_flags:
            instrument_row_mismatches.append([index, "four_deletions"])
        pc_key = tuple(row["f_coords"])
        if pc_key in producer_pc_to_semantic and producer_pc_to_semantic[pc_key] != fvalue:
            instrument_row_mismatches.append([index, "pc_coordinate_collision"])
        producer_pc_to_semantic[pc_key] = fvalue
        instrument_seen.add(fvalue)
        instrument_semantic_rows.append({
            "f_coords": alg2.coords(fvalue),
            "defect_coords": alg4.coords(defect),
            "deletions_identity": deletion_flags,
        })

    trace = receipt["actual_charming_onto_gate"]["full_gate_trace"]
    theta_images = ((2,), (1,))
    tau_images = ((2,), (-2, -1))
    tau2_images = ((-2, -1), (1,))
    trace_seen = set()
    trace_mismatches = []
    trace_semantic_rows = []
    independent_rejections: Counter[str] = Counter()
    independent_survivors = set()
    pc_coord_consistency = True
    pc_to_semantic = dict(producer_pc_to_semantic)
    semantic_to_pc: dict[tuple[int, ...], tuple[int, ...]] = {
        value: key for key, value in pc_to_semantic.items()
    }
    for index, row in enumerate(trace):
        m = row["m"]
        word = tuple(row["f_word"])
        fvalue = alg2.eval_word(word)
        pc_key = tuple(row["f_coords"])
        if pc_key in pc_to_semantic and pc_to_semantic[pc_key] != fvalue:
            pc_coord_consistency = False
        if fvalue in semantic_to_pc and semantic_to_pc[fvalue] != pc_key:
            pc_coord_consistency = False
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
        h2 = (
            alg2.mul(
                alg2.mul(
                    v1.automorphism_value(alg2, ymf_word, tau2_images),
                    v1.automorphism_value(alg2, ymf_word, tau_images),
                ),
                alg2.eval_word(ymf_word),
            )
            == alg2.one
        )
        image_x = alg2.power(x, u)
        image_y = alg2.mul(alg2.mul(alg2.inv(fvalue), alg2.power(y, u)), fvalue)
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
        independent_rejections[reason] += 1
        if passed:
            independent_survivors.add(pair)

        for field, expected in (("m", m), ("u", u), ("unit", unit), ("derived", is_derived), ("passed", passed), ("rejection_reason", reason)):
            if row[field] != expected:
                trace_mismatches.append([index, field, row[field], expected])
        # The producer records a sequential trace: later gates are false/null
        # after the first rejection.  Compare every gate that was reached.
        if is_derived and row["literal_gentle_hexagon_310"] != h1:
            trace_mismatches.append([index, "literal_gentle_hexagon_310", row["literal_gentle_hexagon_310"], h1])
        if is_derived and h1 and row["literal_gentle_hexagon_311"] != h2:
            trace_mismatches.append([index, "literal_gentle_hexagon_311", row["literal_gentle_hexagon_311"], h2])
        if is_derived and h1 and h2:
            if row["onto"] != onto:
                trace_mismatches.append([index, "onto", row["onto"], onto])
            if row["generated_order_decimal"] != str(generated_order):
                trace_mismatches.append([index, "generated_order_decimal", row["generated_order_decimal"], str(generated_order)])
        trace_semantic_rows.append([
            m,
            alg2.coords(fvalue),
            unit,
            is_derived,
            h1,
            h2,
            onto,
            passed,
            reason,
        ])

    survivor_rows = receipt["actual_charming_onto_gate"]["survivors"]
    receipt_survivors = set()
    survivor_mismatches = []
    survivor_semantics = []
    for index, row in enumerate(survivor_rows):
        m = row["m"]
        word = tuple(row["f_word"])
        fvalue = alg2.eval_word(word)
        defect = v1.q4_defect(alg4, word)
        pair = (m, fvalue)
        receipt_survivors.add(pair)
        if row["nonzero"] != (defect != alg4.one):
            survivor_mismatches.append([index, "nonzero"])
        survivor_semantics.append([m, alg2.coords(fvalue), alg4.coords(defect)])

    wrong_distinct = 0
    wrong_noncommuting = 0
    wrong_both = 0
    first_wrong_discriminator = None
    # Use the producer's complete m=0 transversal, not checker-selected words.
    q2_transversal = [row for row in trace if row["m"] == 0]
    for row in q2_transversal:
        word = tuple(row["f_word"])
        literal = v1.q4_defect(alg4, word)
        mutant = v1.q4_defect(alg4, word, True)
        distinct = literal != mutant
        factors = {name: alg4.eval_word(v1.coface_word(name, word)) for name in v1.COFACES}
        noncommuting_pairs = [
            [left, right]
            for left, right in itertools.combinations(v1.COFACES, 2)
            if alg4.mul(factors[left], factors[right]) != alg4.mul(factors[right], factors[left])
        ]
        noncommuting = bool(noncommuting_pairs)
        wrong_distinct += int(distinct)
        wrong_noncommuting += int(noncommuting)
        wrong_both += int(distinct and noncommuting)
        if distinct and noncommuting and first_wrong_discriminator is None:
            first_wrong_discriminator = {
                "f_word": word,
                "f_semantic_coords": alg2.coords(alg2.eval_word(word)),
                "literal_defect_coords": alg4.coords(literal),
                "mutant_defect_coords": alg4.coords(mutant),
                "noncommuting_factor_pair": noncommuting_pairs[0],
            }

    first_nonzero = receipt["brunnian_degree3"]["concrete_first_nonzero"]
    first_word = tuple(first_nonzero["f_word"])
    first_defect = v1.q4_defect(alg4, first_word)
    first_deletions = v1.deletion_values(alg3, v1.residual_word(first_word))

    return {
        "quotients": {
            "Q2_order": len(q2_elements),
            "Q3_order": len(q3_elements),
            "Q4_order_theorem": 2**26,
            "Q2_lower_central_series_sizes": semantic_lower_central(alg2, q2_elements),
            "Q3_lower_central_series_sizes": semantic_lower_central(alg3, q3_elements),
            "Q2_derived_order": len(derived),
            "filtration_dimensions": {
                "F2": alg2.filtration_dimensions(),
                "PB3": alg3.filtration_dimensions(),
                "PB4": alg4.filtration_dimensions(),
            },
        },
        "instrument": {
            "semantic_set_complete": instrument_seen == derived,
            "semantic_unique_count": len(instrument_seen),
            "row_mismatches": instrument_row_mismatches,
            "semantic_rows_sha256": digest(instrument_semantic_rows),
            "identity_count": sum(row["defect_coords"] == alg4.coords(alg4.one) for row in instrument_semantic_rows),
            "nonidentity_count": sum(row["defect_coords"] != alg4.coords(alg4.one) for row in instrument_semantic_rows),
        },
        "gate": {
            "semantic_pair_count": len(trace_seen),
            "complete_cartesian_universe": len(trace_seen) == 512 and {m for m, _ in trace_seen} == {0, 1, 2, 3} and all(sum(pair[0] == m for pair in trace_seen) == 128 for m in range(4)),
            "pc_coordinate_bijection": pc_coord_consistency and len(pc_to_semantic) == len(semantic_to_pc) == 128,
            "trace_mismatches": trace_mismatches,
            "semantic_trace_sha256": digest(trace_semantic_rows),
            "rejection_counts": dict(sorted(independent_rejections.items())),
            "independent_survivor_count": len(independent_survivors),
            "receipt_survivors_equal_independent": receipt_survivors == independent_survivors,
            "survivor_mismatches": survivor_mismatches,
            "semantic_survivors_sha256": digest(sorted(survivor_semantics, key=canonical_bytes)),
            "nonidentity_survivor_count": sum(row[2] != alg4.coords(alg4.one) for row in survivor_semantics),
        },
        "brunnian": {
            "first_word_nonidentity": first_defect != alg4.one,
            "first_word_four_deletions_identity": [value == alg3.one for value in first_deletions],
            "first_word_semantic_defect_coords": alg4.coords(first_defect),
            "degree3_deletion_kernel_order_from_v2_raw_lie": 2 ** v1.raw_lie_calibration(2)["kernel_dimension"],
        },
        "wrong_order": {
            "universe_count": len(q2_transversal),
            "distinct_count": wrong_distinct,
            "noncommuting_count": wrong_noncommuting,
            "distinct_and_noncommuting_count": wrong_both,
            "commuting_all": wrong_noncommuting == 0,
            "equal_all": wrong_distinct == 0,
            "first_actual_coface_discriminator": first_wrong_discriminator,
        },
    }


def validate(receipt: dict[str, object], manifest: dict[str, object], handoff: dict[str, object]) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    failures: list[str] = []
    baseline_bytes = bind_file(V3_BASELINE_PATH, V3_BASELINE_BYTES, V3_BASELINE_SHA256)
    baseline = json.loads(baseline_bytes)
    baseline_self = baseline.pop("self_digest_sha256")
    add_check(checks, failures, "V3_BASELINE_SELF_DIGEST", digest(baseline) == baseline_self, baseline_self)
    v2_baseline_bytes = bind_file(V2_BASELINE_PATH, V2_BASELINE_BYTES, V2_BASELINE_SHA256)
    v2_baseline = json.loads(v2_baseline_bytes)
    v2_baseline_self = v2_baseline.pop("self_digest_sha256")
    add_check(checks, failures, "V2_BASELINE_SELF_DIGEST", digest(v2_baseline) == v2_baseline_self, v2_baseline_self)

    add_check(checks, failures, "RECEIPT_SCHEMA", receipt.get("schema") == "d972-pent-interleave-canary-p2/v9", receipt.get("schema"))
    add_check(checks, failures, "RECEIPT_SCOPE_P2_ONLY", receipt.get("status") == "MEASURED_P2_STAGE" and "p=2" in receipt.get("scope", ""), {"status": receipt.get("status"), "scope": receipt.get("scope")})
    add_check(checks, failures, "MANIFEST_SCHEMA", manifest.get("schema") == "d972-pent-interleave-canary-p2-execution-manifest/v9", manifest.get("schema"))
    add_check(
        checks,
        failures,
        "HANDOFF_RUN_COMMIT",
        handoff.get("run_id") == 32651230906
        and handoff.get("commit") == "a95248f5fab34c1ccf1186bd6d5697d8f72e15a4",
        {"run_id": handoff.get("run_id"), "commit": handoff.get("commit")},
    )

    immutable = {row["path"]: row for row in manifest.get("immutable_inputs", [])}
    generated = {row["path"]: row for row in manifest.get("generated_source_pins", [])}
    provenance = receipt.get("provenance", {})
    add_check(checks, failures, "SOURCE_HASH_METADATA_CROSS_BIND", immutable.get(provenance.get("source_path"), {}).get("sha256") == provenance.get("source_sha256_measured_at_runtime"), {"path": provenance.get("source_path"), "sha256": provenance.get("source_sha256_measured_at_runtime")})
    add_check(checks, failures, "EFFECTIVE_SOURCE_HASH_METADATA_CROSS_BIND", generated.get(provenance.get("effective_v9_source_path"), {}).get("sha256") == provenance.get("effective_v9_source_sha256"), {"path": provenance.get("effective_v9_source_path"), "sha256": provenance.get("effective_v9_source_sha256")})
    add_check(checks, failures, "STAGE0_HASH_METADATA_CROSS_BIND", immutable.get(provenance.get("stage0_source"), {}).get("sha256") == provenance.get("stage0_source_sha256"), {"path": provenance.get("stage0_source"), "sha256": provenance.get("stage0_source_sha256")})
    add_check(checks, failures, "MANIFEST_EXPECTS_RECEIPT", any(path.endswith("d972_pent_interleave_canary_p2_receipt_v9_20260824.json") for path in manifest.get("expected_artifact_paths", [])), manifest.get("expected_artifact_paths"))
    diagnostic = manifest.get("diagnostic_and_terminal_gate", {})
    add_check(checks, failures, "MANIFEST_FAIL_CLOSED_GATES", all(diagnostic.get(key) is True for key in ("all_ordered_markers_required", "generated_source_hashes_must_match", "receipt_artifact_required", "receipt_closed_write_and_outer_readback_required", "broker_must_recompute_downloaded_receipt_bytes_sha256", "fail_closed_if_any_requirement_missing")), diagnostic)

    corrections = receipt.get("frozen_corrections", {})
    add_check(checks, failures, "D4_2_FORMULA", corrections.get("corrected_window") == "D4_2(G)=G^4 gamma2(G)^2 gamma4(G)", corrections.get("corrected_window"))
    expected_order = ["phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123"]
    add_check(checks, failures, "LITERAL_DPAP_FACTOR_ORDER", corrections.get("dpap_definition") == "RHS^-1 * LHS" and corrections.get("dpap_paper_factor_order") == expected_order, {"definition": corrections.get("dpap_definition"), "order": corrections.get("dpap_paper_factor_order")})
    w2 = corrections.get("original_W2", {})
    add_check(checks, failures, "ORIGINAL_W2_REJECTED", w2.get("status") == v1.ORIGINAL_W2_TOKEN and w2.get("executed_as_class3") is False and w2.get("PB4_class") == 1, w2)
    raw = corrections.get("raw_lie", {})
    add_check(checks, failures, "RAW_LIE_CALIBRATION_ONLY", raw.get("status") == v1.RAW_TOKEN and raw.get("imported_as_finite_survival_evidence") is False, raw)
    add_check(checks, failures, "TAU_WORD_CORRECTION", corrections.get("tau_y_paper") == "y^-1*x^-1" and corrections.get("tau_y_native_gap") == "X^-1*Y^-1", {"paper": corrections.get("tau_y_paper"), "native": corrections.get("tau_y_native_gap")})

    marked = receipt.get("marked_maps", {})
    expected_cofaces = [[[4], [5], [6]], [[2, 4], [3, 5], [6]], [[1, 2], [3], [5, 6]], [[1], [2, 3], [4, 5]], [[1], [2], [4]]]
    expected_deletions = [[[], [], [], [1], [2], [3]], [[], [1], [2], [], [], [3]], [[1], [], [2], [], [3], []], [[1], [2], [], [3], [], []]]
    add_check(checks, failures, "COFACE_TABLE_EXACT", marked.get("coface_count") == 5 and marked.get("coface_table") == expected_cofaces and marked.get("coface_table_sha256") == digest(expected_cofaces), {"count": marked.get("coface_count"), "sha256": marked.get("coface_table_sha256")})
    add_check(checks, failures, "DELETION_TABLE_EXACT", marked.get("deletion_count") == 4 and marked.get("deletion_table") == expected_deletions and marked.get("deletion_table_sha256") == digest(expected_deletions), {"count": marked.get("deletion_count"), "sha256": marked.get("deletion_table_sha256")})
    add_check(checks, failures, "MARKED_MAPS_WELL_DEFINED", marked.get("F2_to_PB3", {}).get("well_defined") is True and all(row.get("well_defined") is True for row in marked.get("cofaces", [])) and all(row.get("well_defined") is True for row in marked.get("deletions", [])), {"cofaces": len(marked.get("cofaces", [])), "deletions": len(marked.get("deletions", []))})

    semantic = independent_semantics(receipt)
    quotient = semantic["quotients"]
    producer_quotients = receipt.get("quotients", {})
    quotient_orders_ok = [int(producer_quotients[name]["order_decimal"]) for name in ("Q2", "Q3", "Q4")] == [quotient["Q2_order"], quotient["Q3_order"], quotient["Q4_order_theorem"]]
    add_check(checks, failures, "EXACT_ZASSENHAUS_QUOTIENT_ORDERS", quotient_orders_ok, {"producer": [producer_quotients[name]["order_decimal"] for name in ("Q2", "Q3", "Q4")], "checker": [quotient["Q2_order"], quotient["Q3_order"], quotient["Q4_order_theorem"]]})
    add_check(checks, failures, "Q2_Q3_LOWER_CENTRAL", producer_quotients["Q2"]["lower_central_series_sizes"] == [str(value) for value in quotient["Q2_lower_central_series_sizes"]] and producer_quotients["Q3"]["lower_central_series_sizes"] == [str(value) for value in quotient["Q3_lower_central_series_sizes"]], {"Q2": quotient["Q2_lower_central_series_sizes"], "Q3": quotient["Q3_lower_central_series_sizes"]})
    add_check(checks, failures, "QUOTIENT_PC_SHAPES", all(producer_quotients[name]["pc_generator_count"] == count and producer_quotients[name]["relative_orders"] == [2] * count and producer_quotients[name]["nilpotency_class"] == 3 and producer_quotients[name]["exponent"] == 4 for name, count in (("Q2", 7), ("Q3", 9), ("Q4", 26))), {name: {key: producer_quotients[name][key] for key in ("pc_generator_count", "nilpotency_class", "exponent")} for name in ("Q2", "Q3", "Q4")})

    inst = semantic["instrument"]
    producer_inst = receipt["commutator_instrument"]
    add_check(checks, failures, "COMMUTATOR_UNIVERSE_COMPLETE", inst["semantic_set_complete"] and inst["semantic_unique_count"] == producer_inst["enumerated_count"] == producer_inst["derived_order"] == 8 and producer_inst["no_omission_duplicate"] is True, {"checker_unique": inst["semantic_unique_count"], "producer_count": producer_inst["enumerated_count"]})
    add_check(checks, failures, "COMMUTATOR_ROWS_SEMANTIC_REPLAY", not inst["row_mismatches"] and (inst["identity_count"], inst["nonidentity_count"]) == (4, 4) and producer_inst["nonzero_count"] == 4, {"mismatches": inst["row_mismatches"], "identity": inst["identity_count"], "nonidentity": inst["nonidentity_count"], "semantic_sha256": inst["semantic_rows_sha256"]})
    add_check(checks, failures, "PRODUCER_INSTRUMENT_COVERAGE_DIGEST", producer_inst.get("coverage_sha256") == digest(producer_inst.get("rows")), producer_inst.get("coverage_sha256"))

    brun = semantic["brunnian"]
    producer_brun = receipt["brunnian_degree3"]
    add_check(checks, failures, "BRUNNIAN_NONZERO_FOUR_DELETIONS", brun["first_word_nonidentity"] and brun["first_word_four_deletions_identity"] == [True] * 4 and producer_brun.get("canary1_pass") is True, brun)
    add_check(checks, failures, "DEGREE3_DELETION_KERNEL_ORDER", int(producer_brun.get("finite_degree3_deletion_kernel_order_decimal")) == brun["degree3_deletion_kernel_order_from_v2_raw_lie"] == 4, {"producer": producer_brun.get("finite_degree3_deletion_kernel_order_decimal"), "checker": brun["degree3_deletion_kernel_order_from_v2_raw_lie"]})

    gate = semantic["gate"]
    producer_gate = receipt["actual_charming_onto_gate"]
    add_check(checks, failures, "FULL_GATE_KEY_UNIVERSE", gate["complete_cartesian_universe"] and gate["semantic_pair_count"] == producer_gate["raw_pair_count"] == producer_gate["evaluated_count"] == 512 and producer_gate["no_omission_duplicate"] is True and gate["pc_coordinate_bijection"], {"semantic_pairs": gate["semantic_pair_count"], "pc_bijection": gate["pc_coordinate_bijection"]})
    add_check(checks, failures, "SEQUENTIAL_GATE_REPLAY", not gate["trace_mismatches"] and gate["rejection_counts"] == {"derived_fail": 480, "hexagon_310_fail": 16, "hexagon_311_fail": 8, "pass": 8}, {"mismatches": gate["trace_mismatches"][:10], "mismatch_count": len(gate["trace_mismatches"]), "counts": gate["rejection_counts"], "semantic_sha256": gate["semantic_trace_sha256"]})
    add_check(checks, failures, "SURVIVOR_SET_AND_DPAP", gate["receipt_survivors_equal_independent"] and not gate["survivor_mismatches"] and gate["independent_survivor_count"] == producer_gate["surviving_count"] == 8 and gate["nonidentity_survivor_count"] == producer_gate["nonzero_survivor_count"] == 0 and producer_gate["actual_charming_witness_exists"] is False, {"survivors": gate["independent_survivor_count"], "nonidentity": gate["nonidentity_survivor_count"], "semantic_sha256": gate["semantic_survivors_sha256"]})
    add_check(checks, failures, "PRODUCER_SURVIVOR_DIGEST", producer_gate.get("survivor_sha256") == digest(producer_gate.get("survivors")), producer_gate.get("survivor_sha256"))

    controls = receipt.get("destructive_controls", {})
    wrong = semantic["wrong_order"]
    add_check(checks, failures, "WRONG_ORDER_FULL_Q2_DISTINCT_COUNT", controls.get("wrong_order_full_Q2_distinct_count") == wrong["distinct_count"], {"producer": controls.get("wrong_order_full_Q2_distinct_count"), "checker": wrong["distinct_count"]})
    add_check(checks, failures, "WRONG_ORDER_FULL_Q2_NONCOMMUTING_COUNT", controls.get("wrong_order_full_Q2_noncommuting_count") == wrong["noncommuting_count"], {"producer": controls.get("wrong_order_full_Q2_noncommuting_count"), "checker": wrong["noncommuting_count"]})
    add_check(checks, failures, "WRONG_ORDER_FULL_Q2_COMMUTING_ALL", controls.get("wrong_order_full_Q2_commuting_all") == wrong["commuting_all"], {"producer": controls.get("wrong_order_full_Q2_commuting_all"), "checker": wrong["commuting_all"]})
    add_check(checks, failures, "WRONG_ORDER_ACTUAL_COFACE_DISCRIMINATOR", wrong["distinct_and_noncommuting_count"] > 0 and wrong["first_actual_coface_discriminator"] is not None, {"count": wrong["distinct_and_noncommuting_count"], "first": wrong["first_actual_coface_discriminator"]})
    baseline_controls = v2_baseline["prime_semantics"]["2"]["destructive_controls"]
    add_check(checks, failures, "INDEPENDENT_BASELINE_MUTANTS_PRESENT", baseline_controls.get("wrong_order_noncommuting_discriminator") is not None and baseline_controls.get("orientation_discriminator") is not None and baseline_controls.get("deletion_omission_discriminator") is not None, {"wrong_order": baseline_controls.get("wrong_order_noncommuting_discriminator") is not None, "orientation": baseline_controls.get("orientation_discriminator") is not None, "deletion": baseline_controls.get("deletion_omission_discriminator") is not None})

    firewall = receipt.get("firewall", {})
    add_check(checks, failures, "PRODUCER_FIREWALL", all(firewall.get(key) is False for key in ("checker_report_opened_or_imported", "checker_source_opened_or_imported", "checker_verdict_opened_or_imported", "es7ops_used", "gha_dispatched_by_child", "git_used", "main_sol_reply_edited", "workflow_edited")), firewall)
    routing = receipt.get("execution_routing_addendum_159o", {})
    manifest_p3 = manifest.get("p3_followup", {})
    add_check(checks, failures, "PRIME_LOCAL_ROUTING", routing.get("automatic_K2_naming_forbidden") is True and routing.get("p3_required_if_p2_actual_charming_blind") is True and manifest_p3.get("no_universal_prime_inference") is True and manifest_p3.get("automatic_K2_naming") is False, {"receipt": routing, "manifest": manifest_p3})
    deferred = receipt.get("deferred", {})
    add_check(checks, failures, "DEFERRED_SCOPE_NOT_FALSELY_PROMOTED", all(deferred.get(key) is not None and str(deferred.get(key)).startswith(("NOT_IN_", "ROUTE_")) for key in ("K1_intersection_isolation_diamond", "claim_cover_pent_canary_2", "p3_instrument", "p_specific_M_containment", "row36_full_fibre")), deferred)

    terminal = "CORRECTED_PENT_CANARIES_FAIL_CLOSED_CONTRACT_MISMATCH" if failures else "PENT159N_P2_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_REQUIRED"
    verdict = {
        "schema": "d972-pent-interleave-canary-p2-independent-crosscheck/v3",
        "date": "2026-08-24",
        "author_role": "independent Luna checker",
        "handoff": handoff,
        "bound_artifacts": {
            "receipt": {"path": str(handoff["receipt_path"]), "bytes": handoff["receipt_bytes"], "sha256": handoff["receipt_sha256"]},
            "manifest": {"path": str(handoff["manifest_path"]), "bytes": handoff["manifest_bytes"], "sha256": handoff["manifest_sha256"]},
            "checker": {"path": V3_PATH.relative_to(ROOT).as_posix(), "bytes": V3_BYTES, "sha256": V3_SHA256},
            "baseline": {"path": V3_BASELINE_PATH.relative_to(ROOT).as_posix(), "bytes": V3_BASELINE_BYTES, "sha256": V3_BASELINE_SHA256, "self_digest_sha256": baseline_self},
            "v2_semantic_baseline": {"path": V2_BASELINE_PATH.relative_to(ROOT).as_posix(), "bytes": V2_BASELINE_BYTES, "sha256": V2_BASELINE_SHA256, "self_digest_sha256": v2_baseline_self},
        },
        "firewall": {
            "bound_before_parse": True,
            "producer_source_opened_or_imported": False,
            "producer_helper_opened_or_imported": False,
            "producer_report_opened": False,
            "producer_run_log_opened": False,
        },
        "checks": checks,
        "failures": failures,
        "first_mismatch": failures[0] if failures else None,
        "core_p2_semantic_replay": {
            "status": "PASS" if not any(failure in failures for failure in ("COMMUTATOR_UNIVERSE_COMPLETE", "COMMUTATOR_ROWS_SEMANTIC_REPLAY", "FULL_GATE_KEY_UNIVERSE", "SEQUENTIAL_GATE_REPLAY", "SURVIVOR_SET_AND_DPAP")) else "FAIL",
            "instrument": semantic["instrument"],
            "gate": semantic["gate"],
            "brunnian": semantic["brunnian"],
        },
        "wrong_order_independent_replay": wrong,
        "scope": {
            "prime": 2,
            "p3_crosschecked": False,
            "row36_literal_fibre_crosschecked": False,
            "all_prime_inference_forbidden": True,
            "K2_naming_forbidden": True,
        },
        "routing": {
            "p2_core_observation": "instrument sensitive (4/8 nonidentity); actual charming+onto subset blind (0/8 nonidentity)",
            "promotion_blocked_by_contract_mismatch": bool(failures),
            "p3_required": True,
            "row36_claim_cover_required": True,
        },
        "terminal_token": terminal,
    }
    verdict["self_digest_sha256"] = digest({key: value for key, value in verdict.items() if key != "self_digest_sha256"})
    return verdict


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=pathlib.Path, required=True)
    parser.add_argument("--receipt-bytes", type=int, required=True)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--manifest", type=pathlib.Path, required=True)
    parser.add_argument("--manifest-bytes", type=int, required=True)
    parser.add_argument("--manifest-sha256", required=True)
    parser.add_argument("--run-id", type=int, required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    receipt_bytes = bind_file(args.receipt, args.receipt_bytes, args.receipt_sha256)
    manifest_bytes = bind_file(args.manifest, args.manifest_bytes, args.manifest_sha256)
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    handoff = {
        "run_id": args.run_id,
        "commit": args.commit,
        "receipt_path": args.receipt.as_posix(),
        "receipt_bytes": args.receipt_bytes,
        "receipt_sha256": args.receipt_sha256,
        "manifest_path": args.manifest.as_posix(),
        "manifest_bytes": args.manifest_bytes,
        "manifest_sha256": args.manifest_sha256,
    }
    verdict = validate(receipt, manifest, handoff)
    payload = canonical_bytes(verdict) + b"\n"
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    if args.verdict_out.exists():
        raise RuntimeError(f"REFUSE_TO_OVERWRITE_VERDICT:{args.verdict_out}")
    args.verdict_out.write_bytes(payload)
    print(json.dumps({
        "status": verdict["terminal_token"],
        "first_mismatch": verdict["first_mismatch"],
        "verdict": str(args.verdict_out),
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "runtime_seconds": round(time.perf_counter() - started, 6),
    }, sort_keys=True))
    return 0 if not verdict["failures"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
