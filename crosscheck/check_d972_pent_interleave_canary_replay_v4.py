#!/usr/bin/env python3
"""Independent p=2 v10 pent-canary replay with an explicit convention bridge.

Only the immutable receipt/manifest and the hash-bound independent v3 lineage
are consumed.  Producer source, helpers, preregistration, reports, overlays,
effective sources, and run logs are outside this checker's input surface.
"""

from __future__ import annotations

import argparse
import copy
import functools
import hashlib
import importlib.util
import itertools
import json
import pathlib
import time


ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_replay_v3.py"
BASE_BYTES = 32332
BASE_SHA256 = "87bc0eda311701d086c9738187a9eb84059aad939c12ea1a8d45d5b26b1ac08f"
EXPECTED_RUN_ID = 32652710118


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


def load_base():
    bind_file(BASE_PATH, BASE_BYTES, BASE_SHA256)
    spec = importlib.util.spec_from_file_location("pent_replay_v3_frozen", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import frozen independent v3 replay")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_base()
v1 = base.v1


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def reverse_receipt_words(receipt: dict[str, object]) -> dict[str, object]:
    """Translate receipt-native stored F2 words to coherent paper order."""
    translated = copy.deepcopy(receipt)
    for row in translated["commutator_instrument"]["rows"]:
        row["f_word"] = list(reversed(row["f_word"]))
    for row in translated["actual_charming_onto_gate"]["full_gate_trace"]:
        row["f_word"] = list(reversed(row["f_word"]))
    for row in translated["actual_charming_onto_gate"]["survivors"]:
        row["f_word"] = list(reversed(row["f_word"]))
    first = translated["brunnian_degree3"]["concrete_first_nonzero"]
    first["f_word"] = list(reversed(first["f_word"]))
    return translated


def corrected_semantics(receipt: dict[str, object]) -> dict[str, object]:
    """Replay in one convention: native PB4 relators plus reversed A.18 words.

    Printed A.18 gives paper products such as x13*x23.  The frozen relator
    tuples and producer pc presentation use the native convention, in which a
    paper product is represented in reverse.  The earlier replay-v3 mixed the
    paper coface products with the native relator tuples; this function makes
    the bridge explicit and restores the original globals afterward.
    """
    translated = reverse_receipt_words(receipt)
    old_cofaces = v1.COFACES
    v1.COFACES = {
        name: tuple(tuple(reversed(word)) for word in images)
        for name, images in old_cofaces.items()
    }
    try:
        semantic = base.independent_semantics(translated)
        alg4 = v1.TruncatedGroupAlgebra(2, 6, v1.PB4_RELATORS)
        trace = translated["actual_charming_onto_gate"]["full_gate_trace"]
        literal_names = (
            "phi12_3_4^-1",
            "phi1_2_34^-1",
            "phi234",
            "phi1_23_4",
            "phi123",
        )
        source_names = (
            "phi_12_3_4",
            "phi_1_2_34",
            "phi_234",
            "phi_1_23_4",
            "phi_123",
        )
        distinct = 0
        factor_noncommuting_rows = 0
        both = 0
        residual_noncommuting_rows = 0
        factor_pair_total = 0
        first = None
        for row in (item for item in trace if item["m"] == 0):
            word = tuple(row["f_word"])
            raw = {
                name: alg4.eval_word(v1.coface_word(name, word))
                for name in source_names
            }
            factors = (
                alg4.inv(raw["phi_12_3_4"]),
                alg4.inv(raw["phi_1_2_34"]),
                raw["phi_234"],
                raw["phi_1_23_4"],
                raw["phi_123"],
            )
            literal = alg4.one
            mutant = alg4.one
            for value in factors:
                literal = alg4.mul(literal, value)
            for value in reversed(factors):
                mutant = alg4.mul(mutant, value)
            pair_labels = [
                [literal_names[i], literal_names[j]]
                for i, j in itertools.combinations(range(5), 2)
                if alg4.mul(factors[i], factors[j]) != alg4.mul(factors[j], factors[i])
            ]
            is_distinct = literal != mutant
            has_noncommuting_factor = bool(pair_labels)
            residuals_noncommute = v1.comm(alg4, literal, mutant) != alg4.one
            distinct += int(is_distinct)
            factor_noncommuting_rows += int(has_noncommuting_factor)
            both += int(is_distinct and has_noncommuting_factor)
            residual_noncommuting_rows += int(residuals_noncommute)
            factor_pair_total += len(pair_labels)
            if is_distinct and has_noncommuting_factor and first is None:
                first = {
                    "receipt_f_word": list(reversed(word)),
                    "translated_f_word": list(word),
                    "factor_pair_labels": pair_labels,
                    "literal_semantic_coords": alg4.coords(literal),
                    "mutant_semantic_coords": alg4.coords(mutant),
                }
        semantic["corrected_wrong_order"] = {
            "universe_count": 128,
            "distinct_count": distinct,
            "factor_noncommuting_row_count": factor_noncommuting_rows,
            "distinct_and_factor_noncommuting_row_count": both,
            "residual_noncommuting_row_count": residual_noncommuting_rows,
            "factor_noncommuting_pair_total": factor_pair_total,
            "first": first,
        }
        return semantic
    finally:
        v1.COFACES = old_cofaces


class Pc2Collector:
    """Independent collector for receipt-supplied relative-order-two pc data."""

    def __init__(self, record: dict[str, object], label: str):
        self.label = label
        self.n = record["pc_generator_count"]
        if record["relative_orders"] != [2] * self.n:
            raise RuntimeError(f"{label}: unsupported relative orders")
        self.identity = (0,) * self.n
        self.powers = tuple(tuple(row) for row in record["pc_power_relations"])
        self.inverses = tuple(tuple(row) for row in record["pc_inverse_relations"])
        self.conjugates = {
            (row["i"], row["j"]): tuple(row["coords"])
            for row in record["pc_conjugate_relations"]
        }
        self.inverse_conjugates = {
            (row["i"], row["j"]): tuple(row["coords"])
            for row in record["pc_inverse_conjugate_relations"]
        }
        self.marked = tuple(tuple(row["coords"]) for row in record["marked_generators"])
        self.marked_inverse = tuple(tuple(row["inverse_coords"]) for row in record["marked_generators"])
        expected_pairs = self.n * (self.n - 1) // 2
        if not (
            len(self.powers) == len(self.inverses) == self.n
            and len(self.conjugates) == len(self.inverse_conjugates) == expected_pairs
        ):
            raise RuntimeError(f"{label}: incomplete pc relation tables")
        for i, row in enumerate(self.powers, 1):
            if len(row) != self.n or any(value not in (0, 1) for value in row):
                raise RuntimeError(f"{label}: malformed power row {i}")
        for table_name, table in (("conjugate", self.conjugates), ("inverse_conjugate", self.inverse_conjugates)):
            for (i, j), row in table.items():
                if not (1 <= j < i <= self.n and len(row) == self.n and all(value in (0, 1) for value in row)):
                    raise RuntimeError(f"{label}: malformed {table_name} row {(i, j)}")

    @staticmethod
    def _expand(coords: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(i for i, exponent in enumerate(coords, 1) for _ in range(exponent))

    @functools.lru_cache(maxsize=None)
    def collect(self, letters: tuple[int, ...]) -> tuple[int, ...]:
        word = list(letters)
        for _ in range(3_000_000):
            bad = next((k for k in range(len(word) - 1) if word[k] >= word[k + 1]), None)
            if bad is None:
                result = [0] * self.n
                for letter in word:
                    result[letter - 1] += 1
                return tuple(result)
            left, right = word[bad], word[bad + 1]
            replacement = self._expand(self.powers[left - 1]) if left == right else (right,) + self._expand(self.conjugates[(left, right)])
            word[bad:bad + 2] = replacement
        raise RuntimeError(f"{self.label}: collector did not terminate")

    @functools.lru_cache(maxsize=None)
    def mul(self, left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
        return self.collect(self._expand(left) + self._expand(right))

    @functools.lru_cache(maxsize=None)
    def inv(self, value: tuple[int, ...]) -> tuple[int, ...]:
        result = self.identity
        for i in range(self.n, 0, -1):
            if value[i - 1]:
                result = self.mul(result, self.inverses[i - 1])
        return result

    def product(self, values) -> tuple[int, ...]:
        result = self.identity
        for value in values:
            result = self.mul(result, value)
        return result

    def eval_marked(self, word) -> tuple[int, ...]:
        result = self.identity
        for letter in word:
            result = self.mul(result, self.marked[letter - 1] if letter > 0 else self.marked_inverse[-letter - 1])
        return result

    def calibrate(self) -> dict[str, object]:
        failures = []
        for i in range(1, self.n + 1):
            element = tuple(int(k == i - 1) for k in range(self.n))
            if self.mul(element, element) != self.powers[i - 1]:
                failures.append(["power", i])
            if self.mul(element, self.inverses[i - 1]) != self.identity or self.mul(self.inverses[i - 1], element) != self.identity:
                failures.append(["inverse", i])
        for (i, j), expected in self.conjugates.items():
            ei = tuple(int(k == i - 1) for k in range(self.n))
            ej = tuple(int(k == j - 1) for k in range(self.n))
            if self.mul(self.mul(self.inv(ej), ei), ej) != expected:
                failures.append(["conjugate", i, j])
            if self.mul(self.mul(ej, ei), self.inv(ej)) != self.inverse_conjugates[(i, j)]:
                failures.append(["inverse_conjugate", i, j])
        for i, (element, inverse) in enumerate(zip(self.marked, self.marked_inverse), 1):
            if self.mul(element, inverse) != self.identity or self.mul(inverse, element) != self.identity:
                failures.append(["marked_inverse", i])
        return {"status": "PASS" if not failures else "FAIL", "failures": failures}


def pc_full_control(receipt: dict[str, object]) -> dict[str, object]:
    q2 = Pc2Collector(receipt["quotients"]["Q2"], "Q2")
    q3 = Pc2Collector(receipt["quotients"]["Q3"], "Q3")
    q4 = Pc2Collector(receipt["quotients"]["Q4"], "Q4")
    calibrations = {"Q2": q2.calibrate(), "Q3": q3.calibrate(), "Q4": q4.calibrate()}
    trace = [row for row in receipt["actual_charming_onto_gate"]["full_gate_trace"] if row["m"] == 0]
    f_coordinate_mismatches = [
        index
        for index, row in enumerate(trace)
        if q2.eval_marked(tuple(reversed(row["f_word"]))) != tuple(row["f_coords"])
    ]
    paper_images = {
        "A": ((2, 4), (6,)),
        "B": ((1,), (4, 5)),
        "C": ((4,), (6,)),
        "E": ((1, 2), (5, 6)),
        "F": ((1,), (4,)),
    }
    native_generators = {
        name: tuple(q4.eval_marked(tuple(reversed(word))) for word in images)
        for name, images in paper_images.items()
    }

    @functools.lru_cache(maxsize=None)
    def factor(name: str, word: tuple[int, ...]) -> tuple[int, ...]:
        if not word:
            return q4.identity
        letter = word[-1]
        generator = native_generators[name][abs(letter) - 1]
        if letter < 0:
            generator = q4.inv(generator)
        return q4.mul(generator, factor(name, word[:-1]))

    literal_labels = ("phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123")
    distinct = 0
    factor_rows = 0
    both = 0
    residual_rows = 0
    pair_total = 0
    first = None
    for row in trace:
        word = tuple(row["f_word"])
        raw = {name: factor(name, word) for name in "ABCEF"}
        paper_factors = (q4.inv(raw["A"]), q4.inv(raw["B"]), raw["C"], raw["E"], raw["F"])
        correct = q4.product(reversed(paper_factors))
        mutant = q4.product(paper_factors)
        pairs = [
            [literal_labels[i], literal_labels[j]]
            for i, j in itertools.combinations(range(5), 2)
            if q4.mul(paper_factors[i], paper_factors[j]) != q4.mul(paper_factors[j], paper_factors[i])
        ]
        is_distinct = correct != mutant
        has_factor_noncommutation = bool(pairs)
        residual_commutator = q4.product((q4.inv(correct), q4.inv(mutant), correct, mutant))
        residuals_noncommute = residual_commutator != q4.identity
        distinct += int(is_distinct)
        factor_rows += int(has_factor_noncommutation)
        both += int(is_distinct and has_factor_noncommutation)
        residual_rows += int(residuals_noncommute)
        pair_total += len(pairs)
        if is_distinct and has_factor_noncommutation and first is None:
            first = {
                "f_word": list(word),
                "correct_coords": list(correct),
                "mutant_coords": list(mutant),
                "factor_pair_labels": pairs,
                "residual_commutator_coords": list(residual_commutator),
            }
    return {
        "calibrations": calibrations,
        "Q2_f_coordinate_mismatches": f_coordinate_mismatches,
        "universe_count": len(trace),
        "distinct_count": distinct,
        "factor_noncommuting_row_count": factor_rows,
        "distinct_and_factor_noncommuting_row_count": both,
        "residual_noncommuting_row_count": residual_rows,
        "factor_noncommuting_pair_total": pair_total,
        "first": first,
    }


def validate(receipt: dict[str, object], manifest: dict[str, object], handoff: dict[str, object]) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    failures: list[str] = []
    add_check(checks, failures, "RECEIPT_SCHEMA_STATUS", receipt.get("schema") == "d972-pent-interleave-canary-p2/v10" and receipt.get("status") == "MEASURED_P2_STAGE_CONTROL_REPAIR_V10", {"schema": receipt.get("schema"), "status": receipt.get("status")})
    add_check(checks, failures, "MANIFEST_SCHEMA_STATUS", manifest.get("schema") == "d972-pent-interleave-canary-p2-execution-manifest/v10" and manifest.get("status") == "DISPATCH_READY_NOT_RUN", {"schema": manifest.get("schema"), "status": manifest.get("status")})
    add_check(checks, failures, "HANDOFF_RUN_ID", handoff.get("run_id") == EXPECTED_RUN_ID, handoff.get("run_id"))
    gate_contract = manifest.get("receipt_semantic_gate", {})
    add_check(checks, failures, "MANIFEST_ACTUAL_COFACE_CONTRACT", gate_contract.get("complete_Q2_universe_count") == 128 and gate_contract.get("external_S3_calibration_accepted_as_pass") is False and gate_contract.get("first_witness_requires_actual_coface_row") is True and gate_contract.get("first_witness_requires_distinct_residuals") is True and gate_contract.get("first_witness_requires_nonempty_factor_pair_list") is True, gate_contract)
    diagnostics = manifest.get("diagnostic_and_terminal_gate", {})
    add_check(checks, failures, "MANIFEST_FAIL_CLOSED", all(diagnostics.get(key) is True for key in ("all_ordered_markers_required", "broker_must_recompute_downloaded_receipt_bytes_sha256", "fail_closed_if_any_requirement_missing", "receipt_artifact_required", "workflow_success_alone_is_insufficient")), diagnostics)
    inputs = {row["path"]: row for row in manifest.get("immutable_inputs", [])}
    provenance = receipt.get("provenance", {})
    add_check(checks, failures, "SOURCE_HASH_METADATA_CROSS_BIND", inputs.get(provenance.get("source_path"), {}).get("sha256") == provenance.get("source_sha256_measured_at_runtime"), {"path": provenance.get("source_path"), "sha256": provenance.get("source_sha256_measured_at_runtime")})
    add_check(checks, failures, "STAGE0_HASH_METADATA_CROSS_BIND", inputs.get(provenance.get("stage0_source"), {}).get("sha256") == provenance.get("stage0_source_sha256"), {"path": provenance.get("stage0_source"), "sha256": provenance.get("stage0_source_sha256")})

    corrections = receipt.get("frozen_corrections", {})
    expected_order = ["phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123"]
    add_check(checks, failures, "D4_2_FORMULA", corrections.get("corrected_window") == "D4_2(G)=G^4 gamma2(G)^2 gamma4(G)", corrections.get("corrected_window"))
    add_check(checks, failures, "LITERAL_DPAP_ORDER", corrections.get("dpap_definition") == "RHS^-1 * LHS" and corrections.get("dpap_paper_factor_order") == expected_order, {"definition": corrections.get("dpap_definition"), "order": corrections.get("dpap_paper_factor_order")})
    add_check(checks, failures, "PAPER_NATIVE_RULE", corrections.get("paper_product_native_rule") == "paper f1*...*fk evaluates as native GAP fk*...*f1", corrections.get("paper_product_native_rule"))
    original_w2 = corrections.get("original_W2", {})
    add_check(checks, failures, "ORIGINAL_W2_REJECTED", original_w2.get("status") == v1.ORIGINAL_W2_TOKEN and original_w2.get("executed_as_class3") is False and original_w2.get("PB4_class") == 1, original_w2)
    raw_lie = corrections.get("raw_lie", {})
    add_check(checks, failures, "RAW_LIE_CALIBRATION_ONLY", raw_lie.get("status") == v1.RAW_TOKEN and raw_lie.get("imported_as_finite_survival_evidence") is False, raw_lie)
    add_check(checks, failures, "TAU_WORD_CORRECTION", corrections.get("tau_y_paper") == "y^-1*x^-1" and corrections.get("tau_y_native_gap") == "X^-1*Y^-1", {"paper": corrections.get("tau_y_paper"), "native": corrections.get("tau_y_native_gap")})

    marked = receipt.get("marked_maps", {})
    expected_cofaces = [[[4], [5], [6]], [[2, 4], [3, 5], [6]], [[1, 2], [3], [5, 6]], [[1], [2, 3], [4, 5]], [[1], [2], [4]]]
    expected_deletions = [[[], [], [], [1], [2], [3]], [[], [1], [2], [], [], [3]], [[1], [], [2], [], [3], []], [[1], [2], [], [3], [], []]]
    add_check(checks, failures, "COFACE_TABLE_EXACT", marked.get("coface_count") == 5 and marked.get("coface_table") == expected_cofaces and marked.get("coface_table_sha256") == digest(expected_cofaces), {"count": marked.get("coface_count"), "sha256": marked.get("coface_table_sha256")})
    add_check(checks, failures, "DELETION_TABLE_EXACT", marked.get("deletion_count") == 4 and marked.get("deletion_table") == expected_deletions and marked.get("deletion_table_sha256") == digest(expected_deletions), {"count": marked.get("deletion_count"), "sha256": marked.get("deletion_table_sha256")})
    add_check(checks, failures, "MARKED_MAPS_WELL_DEFINED", marked.get("F2_to_PB3", {}).get("well_defined") is True and all(row.get("well_defined") is True for row in marked.get("cofaces", [])) and all(row.get("well_defined") is True for row in marked.get("deletions", [])), {"cofaces": len(marked.get("cofaces", [])), "deletions": len(marked.get("deletions", []))})

    semantic = corrected_semantics(receipt)
    quotients = receipt.get("quotients", {})
    expected_orders = [semantic["quotients"]["Q2_order"], semantic["quotients"]["Q3_order"], semantic["quotients"]["Q4_order_theorem"]]
    producer_orders = [int(quotients[name]["order_decimal"]) for name in ("Q2", "Q3", "Q4")]
    add_check(checks, failures, "EXACT_ZASSENHAUS_QUOTIENT_ORDERS", producer_orders == expected_orders == [128, 512, 2**26], {"producer": producer_orders, "checker": expected_orders})
    add_check(checks, failures, "Q2_Q3_LOWER_CENTRAL", quotients["Q2"]["lower_central_series_sizes"] == [str(value) for value in semantic["quotients"]["Q2_lower_central_series_sizes"]] and quotients["Q3"]["lower_central_series_sizes"] == [str(value) for value in semantic["quotients"]["Q3_lower_central_series_sizes"]], {"Q2": semantic["quotients"]["Q2_lower_central_series_sizes"], "Q3": semantic["quotients"]["Q3_lower_central_series_sizes"]})
    add_check(checks, failures, "QUOTIENT_PC_SHAPES", all(quotients[name]["pc_generator_count"] == count and quotients[name]["relative_orders"] == [2] * count and quotients[name]["nilpotency_class"] == 3 and quotients[name]["exponent"] == 4 for name, count in (("Q2", 7), ("Q3", 9), ("Q4", 26))), {name: {key: quotients[name][key] for key in ("pc_generator_count", "nilpotency_class", "exponent")} for name in ("Q2", "Q3", "Q4")})

    instrument = semantic["instrument"]
    producer_instrument = receipt["commutator_instrument"]
    add_check(checks, failures, "COMMUTATOR_UNIVERSE_COMPLETE", instrument["semantic_set_complete"] and instrument["semantic_unique_count"] == producer_instrument["enumerated_count"] == producer_instrument["derived_order"] == 8 and producer_instrument["no_omission_duplicate"] is True, {"checker_unique": instrument["semantic_unique_count"], "producer_count": producer_instrument["enumerated_count"]})
    add_check(checks, failures, "COMMUTATOR_ROWS_SEMANTIC_REPLAY", not instrument["row_mismatches"] and (instrument["identity_count"], instrument["nonidentity_count"]) == (4, 4) and producer_instrument["nonzero_count"] == 4, {"mismatches": instrument["row_mismatches"], "identity": instrument["identity_count"], "nonidentity": instrument["nonidentity_count"], "semantic_sha256": instrument["semantic_rows_sha256"]})
    add_check(checks, failures, "PRODUCER_INSTRUMENT_COVERAGE_DIGEST", producer_instrument.get("coverage_sha256") == digest(producer_instrument.get("rows")), producer_instrument.get("coverage_sha256"))

    brunnian = semantic["brunnian"]
    producer_brunnian = receipt["brunnian_degree3"]
    add_check(checks, failures, "BRUNNIAN_NONZERO_FOUR_DELETIONS", brunnian["first_word_nonidentity"] and brunnian["first_word_four_deletions_identity"] == [True] * 4 and producer_brunnian.get("canary1_pass") is True, brunnian)
    add_check(checks, failures, "DEGREE3_DELETION_KERNEL_ORDER", int(producer_brunnian.get("finite_degree3_deletion_kernel_order_decimal")) == brunnian["degree3_deletion_kernel_order_from_v2_raw_lie"] == 4, {"producer": producer_brunnian.get("finite_degree3_deletion_kernel_order_decimal"), "checker": brunnian["degree3_deletion_kernel_order_from_v2_raw_lie"]})

    gate = semantic["gate"]
    producer_gate = receipt["actual_charming_onto_gate"]
    add_check(checks, failures, "FULL_GATE_KEY_UNIVERSE", gate["complete_cartesian_universe"] and gate["semantic_pair_count"] == producer_gate["raw_pair_count"] == producer_gate["evaluated_count"] == 512 and producer_gate["no_omission_duplicate"] is True and gate["pc_coordinate_bijection"], {"semantic_pairs": gate["semantic_pair_count"], "pc_bijection": gate["pc_coordinate_bijection"]})
    add_check(checks, failures, "SEQUENTIAL_GATE_REPLAY", not gate["trace_mismatches"] and gate["rejection_counts"] == {"derived_fail": 480, "hexagon_310_fail": 16, "hexagon_311_fail": 8, "pass": 8}, {"mismatch_count": len(gate["trace_mismatches"]), "counts": gate["rejection_counts"], "semantic_sha256": gate["semantic_trace_sha256"]})
    add_check(checks, failures, "SURVIVOR_SET_AND_DPAP", gate["receipt_survivors_equal_independent"] and not gate["survivor_mismatches"] and gate["independent_survivor_count"] == producer_gate["surviving_count"] == 8 and gate["nonidentity_survivor_count"] == producer_gate["nonzero_survivor_count"] == 0 and producer_gate["actual_charming_witness_exists"] is False, {"survivors": gate["independent_survivor_count"], "nonidentity": gate["nonidentity_survivor_count"], "semantic_sha256": gate["semantic_survivors_sha256"]})
    add_check(checks, failures, "PRODUCER_SURVIVOR_DIGEST", producer_gate.get("survivor_sha256") == digest(producer_gate.get("survivors")), producer_gate.get("survivor_sha256"))

    pc = pc_full_control(receipt)
    add_check(checks, failures, "PC_PRESENTATIONS_INDEPENDENTLY_COLLECT", all(row["status"] == "PASS" for row in pc["calibrations"].values()), pc["calibrations"])
    add_check(checks, failures, "Q2_RECEIPT_WORD_COORDINATES", not pc["Q2_f_coordinate_mismatches"], pc["Q2_f_coordinate_mismatches"][:10])
    controls = receipt.get("destructive_controls", {})
    corrected = semantic["corrected_wrong_order"]
    expected_control = {
        "universe_count": 128,
        "distinct_count": 96,
        "factor_noncommuting_row_count": 96,
        "distinct_and_factor_noncommuting_row_count": 96,
        "residual_noncommuting_row_count": 0,
        "factor_noncommuting_pair_total": 928,
    }
    independent_projection = {key: corrected[key] for key in expected_control}
    pc_projection = {key: pc[key] for key in expected_control}
    add_check(checks, failures, "FULL_ACTUAL_FIVE_COFACE_SAME_MUTANT_INDEPENDENT", independent_projection == expected_control, independent_projection)
    add_check(checks, failures, "FULL_ACTUAL_FIVE_COFACE_SAME_MUTANT_PC_REPLAY", pc_projection == expected_control, pc_projection)
    receipt_projection = {
        "universe_count": controls.get("wrong_order_full_Q2_universe_count"),
        "distinct_count": controls.get("wrong_order_full_Q2_distinct_count"),
        "factor_noncommuting_row_count": controls.get("wrong_order_factor_noncommuting_row_count"),
        "distinct_and_factor_noncommuting_row_count": controls.get("wrong_order_actual_distinct_and_factor_noncommuting_row_count"),
        "residual_noncommuting_row_count": controls.get("wrong_order_full_Q2_noncommuting_count"),
        "factor_noncommuting_pair_total": controls.get("wrong_order_noncommuting_factor_pair_total"),
    }
    add_check(checks, failures, "RECEIPT_ACTUAL_COFACE_AGGREGATES", receipt_projection == expected_control, receipt_projection)
    add_check(checks, failures, "PAPER_NATIVE_FACTOR_ORDERS", controls.get("wrong_order_correct_paper_factors") == ["A^-1", "B^-1", "C", "E", "F"] and controls.get("wrong_order_correct_native_factors") == ["F", "E", "C", "B^-1", "A^-1"] and controls.get("wrong_order_mutant_paper_factors") == ["F", "E", "C", "B^-1", "A^-1"] and controls.get("wrong_order_mutant_native_factors") == ["A^-1", "B^-1", "C", "E", "F"], {key: controls.get(key) for key in ("wrong_order_correct_paper_factors", "wrong_order_correct_native_factors", "wrong_order_mutant_paper_factors", "wrong_order_mutant_native_factors")})
    witness = controls.get("wrong_order_noncommuting_discriminator", {})
    witness_pairs = sorted(tuple(row["labels"]) for row in witness.get("noncommuting_factor_pairs", []))
    pc_pairs = sorted(tuple(row) for row in pc["first"]["factor_pair_labels"])
    independent_pairs = sorted(tuple(row) for row in corrected["first"]["factor_pair_labels"])
    witness_ok = witness.get("actual_coface_Dpap_row") is True and witness.get("source") == "actual complete-Q2 coface-derived Dpap row" and witness.get("residuals_distinct") is True and witness.get("relevant_factor_noncommutation") is True and witness.get("f_word") == pc["first"]["f_word"] == corrected["first"]["receipt_f_word"] == [1, 1, 2] and witness.get("correct_coords") == pc["first"]["correct_coords"] and witness.get("mutant_coords") == pc["first"]["mutant_coords"] and witness.get("residual_commutator_coords") == pc["first"]["residual_commutator_coords"] and witness_pairs == pc_pairs == independent_pairs and len(witness_pairs) == 10
    add_check(checks, failures, "SAME_ROW_ACTUAL_COFACE_WITNESS", witness_ok, {"f_word": witness.get("f_word"), "pair_count": len(witness_pairs), "pc_pair_count": len(pc_pairs), "independent_pair_count": len(independent_pairs)})
    add_check(checks, failures, "EXTERNAL_S3_CALIBRATION_NOT_ACCEPTED", controls.get("wrong_order_external_S3_calibration_accepted_as_pass") is False and controls.get("wrong_order_control_requires_actual_coface_row") is True, {"external_accepted": controls.get("wrong_order_external_S3_calibration_accepted_as_pass"), "actual_required": controls.get("wrong_order_control_requires_actual_coface_row")})
    add_check(checks, failures, "OTHER_DESTRUCTIVE_CONTROLS", all(controls.get(key) is True for key in ("charming_without_onto_rejected", "coface_slot_order_exact_gate", "identity_only_canary_rejected", "lhs_rhs_inversion_checked_in_every_Dpap_call", "one_deletion_omitted_rejected", "row35_37_substitution_not_in_scope", "single_representative_not_reported_as_fibre", "strand_renumbering_exact_table_gate")) and controls.get("deletion_actual_count") == controls.get("deletion_expected_count") == 4 and controls.get("lhs_rhs_inversion_discriminator", {}).get("distinct") is True and controls.get("swapped_coface_discriminator", {}).get("distinct") is True and controls.get("wrong_tau_mutant_disagreement_count") == 8, {"deletions": [controls.get("deletion_actual_count"), controls.get("deletion_expected_count")], "wrong_tau": controls.get("wrong_tau_mutant_disagreement_count")})

    twist = receipt.get("pb3_full_twist_A5", {})
    add_check(checks, failures, "PB3_FULL_TWIST_CONVENTION_CALIBRATION", twist.get("multiplication_convention") == "faithful Artin/native, not global Paper reversal" and twist.get("artin_images_equal") is True and twist.get("source_central") is True and twist.get("quotient_central") is True and twist.get("quotient_forms_equal") is True and twist.get("quotient_order") == 4 and twist.get("rejected_reversal_central_bits") == [False, False], twist)
    firewall = receipt.get("firewall", {})
    add_check(checks, failures, "PRODUCER_FIREWALL", all(firewall.get(key) is False for key in ("checker_report_opened_or_imported", "checker_source_opened_or_imported", "checker_verdict_opened_or_imported", "es7ops_used", "gha_dispatched_by_child", "git_used", "main_sol_reply_edited", "workflow_edited")), firewall)
    routing = receipt.get("execution_routing_addendum_159o", {})
    post = manifest.get("post_run_routing", {})
    add_check(checks, failures, "PRIME_LOCAL_ROUTING", routing.get("automatic_K2_naming_forbidden") is True and routing.get("p3_required_if_p2_actual_charming_blind") is True and post.get("no_universal_prime_inference") is True and post.get("automatic_K2_naming") is False and post.get("p2_and_p3_reported_separately") is True, {"receipt": routing, "manifest": post})
    deferred = receipt.get("deferred", {})
    add_check(checks, failures, "DEFERRED_SCOPE_NOT_PROMOTED", all(deferred.get(key) is not None and str(deferred.get(key)).startswith(("NOT_IN_", "ROUTE_")) for key in ("K1_intersection_isolation_diamond", "claim_cover_pent_canary_2", "p3_instrument", "p_specific_M_containment", "row36_full_fibre")), deferred)

    terminal = "CORRECTED_PENT_CANARIES_FAIL_CLOSED_CONTRACT_MISMATCH" if failures else "PENT159N_P2_INSTRUMENT_SENSITIVE_ACTUAL_CHARMING_BLIND__P3_REQUIRED"
    verdict = {
        "schema": "d972-pent-interleave-canary-p2-independent-crosscheck/v4",
        "date": "2026-08-24",
        "author_role": "independent Luna checker",
        "handoff": handoff,
        "bound_lineage": {"path": BASE_PATH.relative_to(ROOT).as_posix(), "bytes": BASE_BYTES, "sha256": BASE_SHA256},
        "firewall": {"bound_before_parse": True, "producer_source_opened_or_imported": False, "producer_helper_opened_or_imported": False, "producer_prereg_opened": False, "producer_overlay_or_effective_source_opened": False, "producer_report_opened": False, "producer_run_log_opened": False},
        "convention_correction": {"printed_A18_checked": "paper printed p.49", "paper_coface_products_reversed_into_native_relator_convention": True, "receipt_F2_words_reversed_into_paper_order": True, "v3_mixed_convention_not_reused": True},
        "checks": checks,
        "failures": failures,
        "first_mismatch": failures[0] if failures else None,
        "core_p2_semantic_replay": {"status": "PASS" if not any(check["status"] == "FAIL" and check["id"] in {"COMMUTATOR_UNIVERSE_COMPLETE", "COMMUTATOR_ROWS_SEMANTIC_REPLAY", "FULL_GATE_KEY_UNIVERSE", "SEQUENTIAL_GATE_REPLAY", "SURVIVOR_SET_AND_DPAP", "BRUNNIAN_NONZERO_FOUR_DELETIONS"} for check in checks) else "FAIL", "instrument": semantic["instrument"], "gate": semantic["gate"], "brunnian": semantic["brunnian"]},
        "wrong_order_independent_jennings_replay": corrected,
        "wrong_order_independent_pc_replay": pc,
        "scope": {"prime": 2, "p3_crosschecked": False, "row36_literal_fibre_crosschecked": False, "all_prime_inference_forbidden": True, "K2_naming_forbidden": True},
        "routing": {"p2_core_observation": "instrument sensitive (4/8 nonidentity); actual charming+onto subset blind (0/8 nonidentity)", "p3_required_separately": True, "row36_claim_cover_required": True},
        "terminal_token": terminal,
    }
    verdict["self_digest_sha256"] = digest(verdict)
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
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    receipt_bytes = bind_file(args.receipt, args.receipt_bytes, args.receipt_sha256)
    manifest_bytes = bind_file(args.manifest, args.manifest_bytes, args.manifest_sha256)
    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    handoff = {
        "run_id": args.run_id,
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
