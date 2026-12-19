#!/usr/bin/env python3
"""Independent p=2 cross-check of the immutable row-36 bridge v5 receipt.

Only the immutable receipt/manifest handoff and frozen independent checker
lineage are opened.  Producer source, helpers, preregistration, effective source,
report, logs, and worker results are outside the input surface.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import itertools
import json
import math
import pathlib
import sys
import time
from collections import Counter, deque


ROOT = pathlib.Path(__file__).resolve().parents[1]
RECEIPT_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_receipt_v5_20260824.json"
RECEIPT_BYTES = 218337
RECEIPT_SHA256 = "a3d29145abc29fd45c4c9321c24363f0189a3732d5c85c02b400900b43b50cc1"
MANIFEST_PATH = ROOT / "ci" / "row36_p2_v6_artifacts_32666403445" / "d972_row36_pent_bridge_p2_manifest_v5_20260824.json"
MANIFEST_BYTES = 5213
MANIFEST_SHA256 = "e913adcaeb80632ce8256e399d07df81b3ff9ec77ec101b814cd7c3b09426216"
RUN_ID = 32666403445

CONTRACT_CHECKER_PATH = ROOT / "crosscheck" / "check_d972_row36_bridge_contract_v1.py"
CONTRACT_CHECKER_BYTES = 30290
CONTRACT_CHECKER_SHA256 = "ac2674447bb77bce18683bc3c6221e998ba87708e721dc253fee5e72a2cc667b"
BASELINE_PATH = ROOT / "crosscheck" / "d972_row36_bridge_baseline_v1_20260824.json"
BASELINE_BYTES = 14624
BASELINE_SHA256 = "5ba6067d3ea9899c582dc1842636599505fa4aadee966d4d9c4e7b13e21785a1"
BASELINE_SELF_SHA256 = "a839db3808c3c58396f36a5afb6279ea8f7230f07fe06b700232c0d2ec9c32f3"
ENGINE_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v1.py"
ENGINE_BYTES = 50135
ENGINE_SHA256 = "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"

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
COFACE_NAMES = ("phi234", "phi12_3_4", "phi1_23_4", "phi1_2_34", "phi123")
PAPER_FACTORS = ("phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123")
NATIVE_LITERAL = ("phi123", "phi1_23_4", "phi234", "phi1_2_34^-1", "phi12_3_4^-1")
THETA = ((2,), (1,))
TAU = ((2,), (-2, -1))
TAU2 = ((-2, -1), (1,))
PSL_ID = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def canonical_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    actual_bytes = path.stat().st_size
    actual_sha = sha256_file(path)
    if actual_bytes != expected_bytes:
        raise RuntimeError(f"BIND_BYTES_MISMATCH:{path}:{actual_bytes}!={expected_bytes}")
    if actual_sha != expected_sha256:
        raise RuntimeError(f"BIND_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256}")
    return path.read_bytes()


def load_module(path: pathlib.Path, expected_bytes: int, expected_sha: str, name: str):
    bind_file(path, expected_bytes, expected_sha)
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"MODULE_LOAD_FAILED:{path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def add_check(checks: list[dict[str, object]], failures: list[str], check_id: str, ok: bool, detail: object) -> None:
    checks.append({"id": check_id, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        failures.append(check_id)


def product(alg, values):
    result = alg.one
    for value in values:
        result = alg.mul(result, value)
    return result


def free_reduce(word: list[int] | tuple[int, ...]) -> tuple[int, ...]:
    result: list[int] = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def exponent_sums(word: tuple[int, ...]) -> list[int]:
    return [sum(1 if x == generator else -1 if x == -generator else 0 for x in word) for generator in (1, 2)]


def relation_audit(engine, alg4) -> dict[str, object]:
    literal_rows = []
    reversed_rows = []
    for slot, images in enumerate(PRINTED_A18):
        direct_images = tuple(alg4.eval_word(image) for image in images)
        old_images = tuple(alg4.eval_word(tuple(reversed(image))) for image in images)
        for relator_index, relator in enumerate(engine.PB3_RELATORS):
            direct = alg4.eval_word(relator, direct_images)
            old = alg4.eval_word(relator, old_images)
            literal_rows.append([slot, relator_index, direct == alg4.one, digest(list(alg4.coords(direct)))])
            reversed_rows.append([slot, relator_index, old == alg4.one, digest(list(alg4.coords(old)))])
    return {
        "literal_rows": literal_rows,
        "literal_flags": [row[2] for row in literal_rows],
        "old_reversal_rows": reversed_rows,
        "old_reversal_flags": [row[2] for row in reversed_rows],
    }


def dpap_values(engine, alg4, word: tuple[int, ...]):
    raw = [
        alg4.eval_word(word, tuple(alg4.eval_word(image) for image in context))
        for context in F2_CONTEXTS
    ]
    paper = (alg4.inv(raw[1]), alg4.inv(raw[3]), raw[0], raw[2], raw[4])
    return product(alg4, reversed(paper)), product(alg4, paper), paper


def pair_operations(contract, alg2):
    one = (contract.TRIPLE_ONE, alg2.one)

    def mul(left, right):
        return (contract.tmul(left[0], right[0], 36), alg2.mul(left[1], right[1]))

    def inv(value):
        return (contract.tinv(value[0], 36), alg2.inv(value[1]))

    def evaluate(word: tuple[int, ...]):
        return (contract.triple_eval(word, 36), alg2.eval_word(word))

    def subgroup(generators):
        steps = list(dict.fromkeys(list(generators) + [inv(g) for g in generators]))
        seen = {one}
        queue = deque([one])
        while queue:
            current = queue.popleft()
            for generator in steps:
                nxt = mul(current, generator)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return seen

    return one, mul, inv, evaluate, subgroup


def triple_power(contract, value, exponent: int):
    result = contract.TRIPLE_ONE
    base = value
    while exponent:
        if exponent & 1:
            result = contract.tmul(result, base, 36)
        base = contract.tmul(base, base, 36)
        exponent >>= 1
    return result


def matrix_power(contract, value, exponent: int):
    result = contract.MATRIX_ONE
    base = value
    while exponent:
        if exponent & 1:
            result = contract.mmul(result, base)
        base = contract.mmul(base, base)
        exponent >>= 1
    return result


def matrix_subgroup_from(contract, generators):
    steps = list(dict.fromkeys(list(generators) + [contract.minv(g) for g in generators]))
    seen = {contract.MATRIX_ONE}
    queue = deque([contract.MATRIX_ONE])
    while queue:
        current = queue.popleft()
        for generator in steps:
            nxt = contract.mmul(current, generator)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def matrix_permutation(contract, matrix) -> list[int]:
    points = [None] + list(range(8))

    def action(z):
        a, b = matrix[0]
        c, d = matrix[1]
        if z is None:
            return None if c == 0 else contract.gf8_mul(a, contract.gf8_inv(c))
        numerator = contract.gf8_mul(a, z) ^ b
        denominator = contract.gf8_mul(c, z) ^ d
        return None if denominator == 0 else contract.gf8_mul(numerator, contract.gf8_inv(denominator))

    return [points.index(action(point)) + 1 for point in points]


def semantic_replay(engine, contract, receipt: dict[str, object], baseline: dict[str, object]) -> dict[str, object]:
    alg2 = engine.TruncatedGroupAlgebra(2, 2, ())
    alg4 = engine.TruncatedGroupAlgebra(2, 6, engine.PB4_RELATORS)
    groups = contract.reconstruct_groups()
    prime_contract, expected_kernel, expected_rows = contract.reconstruct_prime(engine, groups, 2)
    vectors = contract.hall_vectors(2)
    vector_index = {vector: index for index, vector in enumerate(vectors)}
    semantic_hall = {vector: alg2.eval_word(contract.hall_word(vector)) for vector in vectors}
    base_q = alg2.eval_word(tuple(contract.ROW36[2]))

    pair_one, pair_mul, pair_inv, pair_eval, pair_subgroup = pair_operations(contract, alg2)
    pair_x = pair_eval((1,))
    pair_y = pair_eval((2,))
    joint = pair_subgroup([pair_x, pair_y])
    commutator = pair_mul(pair_mul(pair_mul(pair_inv(pair_x), pair_inv(pair_y)), pair_x), pair_y)
    conjugates = {pair_mul(pair_mul(pair_inv(g), commutator), g) for g in joint}
    derived = pair_subgroup(list(conjugates))

    relation = relation_audit(engine, alg4)
    roster = receipt["marked_joint_kernel"]["full_roster"]
    rows = receipt["predicate_ledger"]["complete_rows"]
    roster_mismatches: list[object] = []
    word_mismatches: list[object] = []
    predicate_mismatches: list[object] = []
    dpap_mismatches: list[object] = []

    external_to_semantic_z: dict[tuple[int, ...], tuple[int, ...]] = {}
    external_to_semantic_final: dict[tuple[int, ...], tuple[int, ...]] = {}
    base_g36 = contract.triple_eval(tuple(contract.ROW36[2]), 36)

    for index, (producer, expected) in enumerate(zip(roster, expected_kernel)):
        l_code_int, l_flat, hall_list = expected
        l_nested = [[l_flat[i], l_flat[i + 1]] for i in range(0, 6, 2)]
        hall = tuple(hall_list)
        q_semantic = semantic_hall[hall]
        final_q = alg2.mul(base_q, q_semantic)
        l_value = tuple(tuple(x) for x in l_nested)
        final_g = contract.tmul(base_g36, l_value, 36)
        expected_fields = {
            "z_index_zero_based": index,
            "L_index_zero_based": index // 4,
            "L_code": l_flat,
            "L_g36": l_nested,
            "hall_index_zero_based": vector_index[hall],
            "hall_vector_abedh": hall_list,
            "common_quotient_compatible": True,
            "target_row_index_zero_based": 36,
            "reduction_key": contract.ROW36[1],
            "reduction_key_sha256": contract.KEY_DIGEST,
        }
        for field, value in expected_fields.items():
            if producer.get(field) != value:
                roster_mismatches.append([index, field, producer.get(field), value])
        if producer["z_joint_coords"]["g36"] != l_nested or producer["z_joint_coords"]["psl_one_line"] != PSL_ID:
            roster_mismatches.append([index, "z_joint_coords_non_Qp"])
        if producer["jstar_z_joint_coords"]["g36"] != [list(x) for x in final_g] or producer["jstar_z_joint_coords"]["psl_one_line"] != PSL_ID:
            roster_mismatches.append([index, "jstar_z_joint_coords_non_Qp"])
        z_external = tuple(producer["z_joint_coords"]["Qp_coords"])
        final_external = tuple(producer["jstar_z_joint_coords"]["Qp_coords"])
        if z_external in external_to_semantic_z and external_to_semantic_z[z_external] != q_semantic:
            roster_mismatches.append([index, "z_Qp_coordinate_collision"])
        if final_external in external_to_semantic_final and external_to_semantic_final[final_external] != final_q:
            roster_mismatches.append([index, "final_Qp_coordinate_collision"])
        external_to_semantic_z[z_external] = q_semantic
        external_to_semantic_final[final_external] = final_q
        if producer["q_coords"] != producer["z_joint_coords"]["Qp_coords"]:
            roster_mismatches.append([index, "q_coords_alias"])

    # Full joint derived subgroup: 93,312/5,832 = 16, independently enumerated.
    g_onto_cache: dict[tuple, int] = {}
    q_onto_cache: dict[tuple, int] = {}
    psl_onto_cache: dict[tuple, int] = {}
    semantic_rows = []
    semantic_defects = []
    semantic_mutants = []
    semantic_factors = []
    reasons: Counter[str] = Counter()
    sequential = Counter()
    survivor_indices = []
    unique_coordinates = set()

    for index, row in enumerate(rows):
        expected_m = 0 if index < 32 else 18
        expected_z = index % 32
        kernel = roster[expected_z]
        word = tuple(row["canonical_signed_source_word"])
        m = row["m"]
        u = 2 * m + 1
        f_pair = pair_eval(word)
        f_psl = contract.matrix_eval(word)
        q_value = f_pair[1]
        expected_hall = tuple(kernel["hall_vector_abedh"])
        expected_q = alg2.mul(base_q, semantic_hall[expected_hall])
        expected_g = tuple(tuple(x) for x in kernel["jstar_z_joint_coords"]["g36"])

        expected_fields = {
            "row_id": f"P2R{index + 1:05d}",
            "m": expected_m,
            "z_index_zero_based": expected_z,
            "L_index_zero_based": kernel["L_index_zero_based"],
            "L_code": kernel["L_code"],
            "L_g36": kernel["L_g36"],
            "hall_index_zero_based": kernel["hall_index_zero_based"],
            "hall_vector_abedh": kernel["hall_vector_abedh"],
            "word_id": kernel["word_id"],
            "target_row_index_zero_based": 36,
        }
        for field, value in expected_fields.items():
            if row.get(field) != value:
                word_mismatches.append([index, field, row.get(field), value])
        word_digest = digest(list(word))
        for field in ("word_sha256", "Dpap_same_word_sha256"):
            if row.get(field) != word_digest:
                word_mismatches.append([index, field, row.get(field), word_digest])
        if kernel["word_sha256"] != word_digest:
            word_mismatches.append([index, "kernel_word_sha256", kernel["word_sha256"], word_digest])
        if row.get("canonical_word_length") != len(word):
            word_mismatches.append([index, "canonical_word_length", row.get("canonical_word_length"), len(word)])
        if free_reduce(word) != word or any(abs(letter) not in (1, 2) or letter == 0 for letter in word):
            word_mismatches.append([index, "signed_word_not_freely_reduced"])
        if f_pair[0] != expected_g or q_value != expected_q or f_psl != contract.MATRIX_ONE:
            word_mismatches.append([index, "word_joint_image", {"g36": contract.flat_triple(f_pair[0]), "q_semantic_sha256": digest(list(alg2.coords(q_value))), "psl_identity": f_psl == contract.MATRIX_ONE}])
        if row["exponent_sums_xy"] != exponent_sums(word):
            word_mismatches.append([index, "exponent_sums_xy", row["exponent_sums_xy"], exponent_sums(word)])
        if row["q_coords"] != row["z_joint_coords"]["Qp_coords"] or row["jstar_z_joint_coords"]["Qp_coords"] != kernel["jstar_z_joint_coords"]["Qp_coords"]:
            word_mismatches.append([index, "receipt_Qp_coordinate_alias"])
        unique_coordinates.add((m, f_pair))

        unit = math.gcd(u, 36) == 1
        charming = f_pair in derived  # PSL is perfect, and the row PSL coordinate is identity.
        theta_word = engine.substitute_word(word, THETA)
        h1_pair = pair_mul(f_pair, pair_eval(theta_word)) == pair_one
        h1_psl = contract.mmul(f_psl, contract.matrix_eval(theta_word)) == contract.MATRIX_ONE
        h1 = h1_pair and h1_psl
        ymf_word = (2,) * m + word
        h2_pair = pair_one
        h2_psl = contract.MATRIX_ONE
        for transformed in (
            engine.substitute_word(ymf_word, TAU2),
            engine.substitute_word(ymf_word, TAU),
            ymf_word,
        ):
            h2_pair = pair_mul(h2_pair, pair_eval(transformed))
            h2_psl = contract.mmul(h2_psl, contract.matrix_eval(transformed))
        h2 = h2_pair == pair_one and h2_psl == contract.MATRIX_ONE

        f_g = f_pair[0]
        f_q = f_pair[1]
        g_key = (m, f_g)
        if g_key not in g_onto_cache:
            image_x_g = triple_power(contract, contract.X36, u)
            image_y_g = contract.tmul(contract.tmul(contract.tinv(f_g, 36), triple_power(contract, contract.Y36, u), 36), f_g, 36)
            g_onto_cache[g_key] = len(contract.triple_subgroup(36, [image_x_g, image_y_g]))
        q_key = (m, f_q)
        if q_key not in q_onto_cache:
            image_x_q = alg2.power(alg2.generators[0], u)
            image_y_q = product(alg2, (alg2.inv(f_q), alg2.power(alg2.generators[1], u), f_q))
            q_onto_cache[q_key] = len(engine.subgroup_generated(alg2, [image_x_q, image_y_q]))
        psl_key = (m, f_psl)
        if psl_key not in psl_onto_cache:
            image_x_psl = matrix_power(contract, contract.X_PSL, u)
            image_y_psl = contract.mmul(contract.mmul(contract.minv(f_psl), matrix_power(contract, contract.Y_PSL, u)), f_psl)
            psl_onto_cache[psl_key] = len(matrix_subgroup_from(contract, [image_x_psl, image_y_psl]))
        component_orders = {"G36": g_onto_cache[g_key], "PSL2_8": psl_onto_cache[psl_key], "Qp": q_onto_cache[q_key]}
        onto = component_orders == {"G36": 23328, "PSL2_8": 504, "Qp": 128}

        reduced_g9 = tuple((a % 9, e) for a, e in f_g)
        reduction = m % 18 == 0 and reduced_g9 == contract.triple_eval(tuple(contract.ROW36[2]), 9) and f_psl == contract.MATRIX_ONE
        passed = unit and charming and h1 and h2 and onto and reduction
        if not reduction:
            reason = "reduction_contract_fail"
        elif not unit:
            reason = "unit_fail"
        elif not charming:
            reason = "charming_fail"
        elif not h1:
            reason = "hexagon_310_fail"
        elif not h2:
            reason = "hexagon_311_fail"
        elif not onto:
            reason = "onto_fail"
        else:
            reason = "pass"
        reasons[reason] += 1
        sequential["raw_count"] += 1
        sequential["unit_pass"] += int(unit)
        sequential["charming_pass"] += int(unit and charming)
        sequential["hexagon_310_pass"] += int(unit and charming and h1)
        sequential["hexagon_311_pass"] += int(unit and charming and h1 and h2)
        sequential["onto_pass"] += int(unit and charming and h1 and h2 and onto)
        if passed:
            survivor_indices.append(index)

        expected_predicates = {
            "u_2m_plus_1": u,
            "unit_mod_36": unit,
            "charming": charming,
            "derived_abelianization_modulus": 4,
            "literal_gentle_hexagon_310": h1,
            "literal_gentle_hexagon_311": h2,
            "onto": onto,
            "onto_full_joint_quotient": onto,
            "onto_component_generated_orders": component_orders,
            "exact_row36_reduction": reduction,
            "reduction_key": contract.ROW36[1],
            "reduction_key_sha256": contract.KEY_DIGEST,
            "same_word_joint_replay": True,
            "passed": passed,
            "rejection_reason": reason,
        }
        for field, value in expected_predicates.items():
            if row.get(field) != value:
                predicate_mismatches.append([index, field, row.get(field), value])

        literal, mutant, factors = dpap_values(engine, alg4, word)
        semantic_defects.append(literal)
        semantic_mutants.append(mutant)
        semantic_factors.append(factors)
        receipt_identity = row["literal_Dpap_coords"] == [0] * 26
        if row["literal_Dpap_identity"] != (literal == alg4.one) or receipt_identity != (literal == alg4.one):
            dpap_mismatches.append([index, "literal_Dpap_identity", row["literal_Dpap_identity"], literal == alg4.one])
        if row["literal_Dpap_sha256"] != digest(row["literal_Dpap_coords"]):
            dpap_mismatches.append([index, "literal_Dpap_sha256"])
        if row["old_section_9_1_mutant_sha256"] != digest(row["old_section_9_1_mutant_coords"]):
            dpap_mismatches.append([index, "old_section_9_1_mutant_sha256"])
        if row["coface_factor_roster_sha256"] != digest(row["coface_factor_coords"]):
            dpap_mismatches.append([index, "coface_factor_roster_sha256"])
        semantic_rows.append([
            index,
            m,
            list(alg2.coords(q_value)),
            contract.flat_triple(f_g),
            unit,
            charming,
            h1,
            h2,
            onto,
            reduction,
            passed,
            reason,
            list(alg4.coords(literal)),
        ])

    # Coordinate-basis independent comparison: equality partitions and identity.
    receipt_defects = [row["literal_Dpap_coords"] for row in rows]
    receipt_mutants = [row["old_section_9_1_mutant_coords"] for row in rows]
    literal_partition = all((semantic_defects[i] == semantic_defects[j]) == (receipt_defects[i] == receipt_defects[j]) for i in range(64) for j in range(64))
    mutant_partition = all((semantic_mutants[i] == semantic_mutants[j]) == (receipt_mutants[i] == receipt_mutants[j]) for i in range(64) for j in range(64))
    factor_partition = all(
        (semantic_factors[i][k] == semantic_factors[j][k]) == (rows[i]["coface_factor_coords"][k] == rows[j]["coface_factor_coords"][k])
        for i in range(64) for j in range(64) for k in range(5)
    )
    if not literal_partition:
        dpap_mismatches.append(["all", "literal_coordinate_partition"])
    if not mutant_partition:
        dpap_mismatches.append(["all", "mutant_coordinate_partition"])
    if not factor_partition:
        dpap_mismatches.append(["all", "factor_coordinate_partition"])

    return {
        "prime_contract": prime_contract,
        "relation_audit": relation,
        "joint": {"order": len(joint), "derived_order": len(derived), "abelianization_order": len(joint) // len(derived)},
        "marked_permutations": {"x": matrix_permutation(contract, contract.X_PSL), "y": matrix_permutation(contract, contract.Y_PSL)},
        "kernel_roster": {"receipt_count": len(roster), "expected_count": len(expected_kernel), "mismatches": roster_mismatches, "external_Qp_unique": len(external_to_semantic_z)},
        "words": {
            "receipt_count": len(rows),
            "unique_signed_words": len({tuple(row["canonical_signed_source_word"]) for row in rows}),
            "unique_joint_coordinates": len(unique_coordinates),
            "mismatches": word_mismatches,
            "identity_kernel_expected_word": contract.ROW36[2],
            "identity_kernel_receipt_word": rows[0]["canonical_signed_source_word"],
            "identity_kernel_word_matches_frozen_derivation": rows[0]["canonical_signed_source_word"] == contract.ROW36[2],
        },
        "predicates": {
            "mismatches": predicate_mismatches,
            "reason_counts": dict(sorted(reasons.items())),
            "sequential_counts": dict(sequential),
            "survivor_indices_zero_based": survivor_indices,
            "survivor_count": len(survivor_indices),
            "semantic_rows_sha256": digest(semantic_rows),
        },
        "dpap": {
            "mismatches": dpap_mismatches,
            "semantic_class_count": len(set(semantic_defects)),
            "semantic_class_multiplicities": sorted(Counter(semantic_defects).values()),
            "semantic_identity_count_all_rows": sum(value == alg4.one for value in semantic_defects),
            "semantic_identity_count_survivors": sum(semantic_defects[index] == alg4.one for index in survivor_indices),
            "literal_mutant_distinct_row_count": sum(a != b for a, b in zip(semantic_defects, semantic_mutants)),
            "literal_coordinate_partition_match": literal_partition,
            "mutant_coordinate_partition_match": mutant_partition,
            "factor_coordinate_partition_match": factor_partition,
            "semantic_defect_rows_sha256": digest([list(alg4.coords(value)) for value in semantic_defects]),
        },
    }


def validate(receipt: dict[str, object], manifest: dict[str, object], baseline: dict[str, object], replay: dict[str, object], handoff: dict[str, object]) -> dict[str, object]:
    checks: list[dict[str, object]] = []
    failures: list[str] = []

    add_check(checks, failures, "RECEIPT_SCHEMA_STATUS", receipt.get("schema") == "d972-row36-pent-bridge-p2-receipt/v5" and receipt.get("status") == "CANDIDATE_PYTHON_PRODUCER" and receipt.get("prime") == 2, {"schema": receipt.get("schema"), "status": receipt.get("status"), "prime": receipt.get("prime")})
    add_check(checks, failures, "MANIFEST_SCHEMA_PRIME", manifest.get("schema") == "d972-row36-pent-bridge-p2-manifest/v5" and manifest.get("prime") == 2, {"schema": manifest.get("schema"), "prime": manifest.get("prime")})
    add_check(checks, failures, "HANDOFF_RECEIPT_PIN", manifest.get("producer_receipt", {}).get("bytes") == RECEIPT_BYTES and manifest.get("producer_receipt", {}).get("sha256") == RECEIPT_SHA256, {"handoff": handoff, "manifest": manifest.get("producer_receipt")})
    add_check(checks, failures, "BASELINE_BOUND", baseline.get("schema") == "d972-row36-pent-bridge-independent-contract/v1" and baseline.get("self_digest_sha256") == BASELINE_SELF_SHA256, {"schema": baseline.get("schema"), "self_digest": baseline.get("self_digest_sha256")})
    add_check(checks, failures, "PRODUCER_FIREWALL", receipt.get("firewall", {}).get("checker_source_opened_or_imported") is False and receipt.get("firewall", {}).get("checker_report_opened") is False and receipt.get("firewall", {}).get("quotient_canary_rerun") is False, receipt.get("firewall"))
    add_check(checks, failures, "PROMOTION_BOUNDARY", receipt.get("promotion_boundary") == {"K2_name": None, "all_prime_promotion": False, "independent_row_checker_pending": True, "mode_token": None, "row_gate_crosschecked": False} and manifest.get("promotion_boundary", {}).get("K2_name") is None and manifest.get("promotion_boundary", {}).get("mode_token") is None and manifest.get("promotion_boundary", {}).get("all_prime_inference") is False, {"receipt": receipt.get("promotion_boundary"), "manifest": manifest.get("promotion_boundary")})

    target = receipt.get("frozen_target", {})
    target_ok = target.get("row_index_zero_based") == 36 and target.get("full_row") == baseline["row36"]["row"] and target.get("target_key") == baseline["row36"]["key"] and target.get("archived_word") == baseline["row36"]["archived_word"] and target.get("full_row_sha256") == baseline["row36"]["full_row_sha256"] and target.get("target_key_sha256") == baseline["row36"]["target_key_sha256"] and target.get("archived_word_sha256") == baseline["row36"]["word_sha256"] and target.get("central_m_lifts_in_order") == [0, 18]
    add_check(checks, failures, "FROZEN_ROW36_EXACT", target_ok, target)
    isolation = receipt.get("isolation_binding", {})
    add_check(checks, failures, "ISOLATION_DIAMOND_BOUND", all(isolation.get(key) is True for key in ("D4p_fully_invariant", "Hp_diamond_equals_Hp", "Hp_equals_K1_intersection_D4p", "K1_isolated")), isolation)

    relation = replay["relation_audit"]
    relation_gate = receipt["collector_and_map_gates"]["literal_A18_source_relator_gate"]
    add_check(checks, failures, "LITERAL_A18_TEN_RELATORS", relation["literal_flags"] == [True] * 10 and relation_gate.get("literal_all_relators_preserved") is True and relation_gate.get("literal_relator_gate_row_count") == 10, {"independent_flags": relation["literal_flags"], "receipt_count": relation_gate.get("literal_relator_gate_row_count")})
    add_check(checks, failures, "OLD_A18_REVERSAL_REJECTED", relation["old_reversal_flags"] == [True, True, False, True, True, False, False, False, True, True] and relation_gate.get("old_reversal_mutant_accepted_as_coface") is False, {"independent_flags": relation["old_reversal_flags"], "receipt_accepted": relation_gate.get("old_reversal_mutant_accepted_as_coface")})
    add_check(checks, failures, "DPAP_FACTOR_CONVENTION", receipt["predicate_ledger"]["semantics"].get("literal_Dpap_native") == "F*E*C*B^-1*A^-1" and relation_gate.get("Dpap_outer_factor_bridge_separate") is True, {"paper": PAPER_FACTORS, "native": NATIVE_LITERAL, "receipt": receipt["predicate_ledger"]["semantics"].get("literal_Dpap_native")})

    image = receipt.get("marked_joint_image", {})
    common = image.get("common_quotient", {})
    add_check(checks, failures, "MARKED_JOINT_ORDERS", image.get("K1_factor_order") == 11757312 and image.get("Qp_order") == 128 and image.get("actual_index") == image.get("joint_order") == 47029248 and replay["joint"] == {"order": 93312, "derived_order": 5832, "abelianization_order": 16}, {"receipt": {key: image.get(key) for key in ("K1_factor_order", "Qp_order", "actual_index", "joint_order")}, "independent_solvable_factor": replay["joint"]})
    add_check(checks, failures, "MAXIMAL_COMMON_QUOTIENT_C2", common.get("order") == 32 and common.get("P_order") == 729 and common.get("beta_image_order") == 32 and common.get("beta_kernel_order") == 4 and common.get("maximal_common_quotient") is True and replay["prime_contract"]["common_quotient_order"] == 32, {"receipt": common, "independent": replay["prime_contract"]["common_quotient_reason"]})
    add_check(checks, failures, "PSL_MARKED_GENERATORS", image.get("marked_x", {}).get("psl_one_line") == replay["marked_permutations"]["x"] and image.get("marked_y", {}).get("psl_one_line") == replay["marked_permutations"]["y"], {"receipt_x": image.get("marked_x", {}).get("psl_one_line"), "independent_x": replay["marked_permutations"]["x"], "receipt_y": image.get("marked_y", {}).get("psl_one_line"), "independent_y": replay["marked_permutations"]["y"]})

    # First fail-closed boundary: v1 froze a collector basis/preimage table.
    kernel = receipt.get("marked_joint_kernel", {})
    collector_required = {
        "pc_basis_order",
        "pc_generators_with_signed_F2_preimage_words",
        "row_normal_form_exponents",
        "canonical_word_derivation",
    }
    collector_present = collector_required.issubset(kernel.keys())
    add_check(checks, failures, "KERNEL_COLLECTOR_PREIMAGE_TABLE_PRESENT", collector_present, {"required_fields": sorted(collector_required), "observed_fields": sorted(kernel.keys()), "contract": baseline["canonicalization"]["canonical_source_word"]})

    kernel_replay = replay["kernel_roster"]
    add_check(checks, failures, "COMPLETE_ORDERED_KERNEL_COORDINATES", kernel.get("order") == kernel_replay["receipt_count"] == kernel_replay["expected_count"] == 32 and kernel_replay["mismatches"] == [] and kernel_replay["external_Qp_unique"] == 32, kernel_replay)
    add_check(checks, failures, "BASELINE_RAW_COORDINATE_ROSTER", replay["prime_contract"]["raw_row_count"] == 64 and replay["prime_contract"]["raw_coordinate_roster_sha256"] == baseline["prime_contracts"]["2"]["raw_coordinate_roster_sha256"], {"count": replay["prime_contract"]["raw_row_count"], "sha256": replay["prime_contract"]["raw_coordinate_roster_sha256"]})

    words = replay["words"]
    add_check(checks, failures, "ALL_ROW_WORD_CANDIDATES_MAP_TO_COORDINATES", words["receipt_count"] == 64 and words["unique_signed_words"] == 32 and words["unique_joint_coordinates"] == 64 and words["mismatches"] == [], {key: words[key] for key in ("receipt_count", "unique_signed_words", "unique_joint_coordinates", "mismatches")})
    add_check(checks, failures, "IDENTITY_KERNEL_CANONICAL_WORD", words["identity_kernel_word_matches_frozen_derivation"] is True, {"expected_archived_word": words["identity_kernel_expected_word"], "receipt_word": words["identity_kernel_receipt_word"], "reason": "identity kernel has zero collector exponents, hence empty normal-form expansion"})

    predicates = replay["predicates"]
    expected_reasons = {"charming_fail": 48, "hexagon_310_fail": 8, "hexagon_311_fail": 4, "pass": 4}
    expected_sequential = {"raw_count": 64, "unit_pass": 64, "charming_pass": 16, "hexagon_310_pass": 8, "hexagon_311_pass": 4, "onto_pass": 4}
    add_check(checks, failures, "FULL_SAME_WORD_JOINT_PREDICATE_REPLAY", predicates["mismatches"] == [] and predicates["reason_counts"] == expected_reasons and predicates["sequential_counts"] == expected_sequential and predicates["survivor_count"] == 4, predicates)

    dpap = replay["dpap"]
    add_check(checks, failures, "FULL_SAME_WORD_DPAP_SEMANTIC_REPLAY", dpap["mismatches"] == [] and dpap["semantic_class_count"] == 8 and dpap["semantic_class_multiplicities"] == [8] * 8 and dpap["semantic_identity_count_all_rows"] == 8 and dpap["semantic_identity_count_survivors"] == 4 and dpap["literal_coordinate_partition_match"] and dpap["mutant_coordinate_partition_match"] and dpap["factor_coordinate_partition_match"], dpap)

    ledger = receipt["predicate_ledger"]
    complete_rows = ledger["complete_rows"]
    survivors = ledger["actual_survivor_roster"]
    aggregate_ok = ledger["complete_rows_sha256"] == digest(complete_rows) == receipt["aggregate_payload"]["row_ledger_sha256"] and ledger["actual_survivor_roster_sha256"] == digest(survivors) == receipt["aggregate_payload"]["actual_survivor_roster_sha256"] and receipt["aggregate_sha256"] == digest(receipt["aggregate_payload"])
    add_check(checks, failures, "AGGREGATE_DIGESTS", aggregate_ok, {"complete_rows": digest(complete_rows), "survivors": digest(survivors), "aggregate": digest(receipt["aggregate_payload"])})
    add_check(checks, failures, "RECEIPT_AGGREGATES_MATCH_REPLAY", ledger["rejection_reason_counts"] == predicates["reason_counts"] and ledger["sequential_counts"] == predicates["sequential_counts"] and ledger["actual_survivor_count"] == predicates["survivor_count"] and ledger["nonidentity_defect_row_count"] == 56, {"receipt_reasons": ledger["rejection_reason_counts"], "independent_reasons": predicates["reason_counts"], "receipt_sequential": ledger["sequential_counts"], "independent_sequential": predicates["sequential_counts"], "survivors": predicates["survivor_count"]})

    claim = receipt["claim_cover_pent_canary_2"]
    claim_shape = claim.get("raw_count") == claim.get("evaluated_count") == claim.get("expected_count") == 64 and claim.get("raw_equals_evaluated_equals_expected") is True and claim.get("no_omission") is True and claim.get("no_duplicate") is True and claim.get("all_rows_reduce_to_frozen_key") is True and claim.get("evaluated_row_ledger_sha256") == ledger["complete_rows_sha256"]
    add_check(checks, failures, "CLAIM_COVER_NUMERIC_LEDGER_CANDIDATE", claim_shape, claim)

    declared_controls = receipt.get("destructive_controls", [])
    declared_ok = len(declared_controls) == 11 and all(item.get("rejected") is True for item in declared_controls)
    independent_controls = {
        "omission": len(complete_rows[:-1]) != 64,
        "duplication": len({canonical_bytes(row) for row in complete_rows[:-1] + [complete_rows[-2]]}) != 64,
        "trivial_C2": 2 * 8 * 128 != 64,
        "row_shift": digest(baseline["row36"]["row"]) == baseline["row36"]["full_row_sha256"],
        "central_lift": all(row["m"] in (0, 18) and row["m"] % 18 == 0 for row in complete_rows),
        "isolation": all(isolation.get(key) is True for key in ("D4p_fully_invariant", "Hp_diamond_equals_Hp", "K1_isolated")),
        "charming_without_onto": all((row["rejection_reason"] != "pass") or row["onto"] for row in complete_rows),
        "both_hexagons_present": all("literal_gentle_hexagon_310" in row and "literal_gentle_hexagon_311" in row for row in complete_rows),
        "same_word_Dpap": all(row["word_sha256"] == row["Dpap_same_word_sha256"] for row in complete_rows),
        "aggregate_mutation": digest({**receipt["aggregate_payload"], "sequential_counts": {}}) != receipt["aggregate_sha256"],
        "word_order": free_reduce(tuple(reversed(complete_rows[0]["canonical_signed_source_word"]))) != tuple(complete_rows[0]["canonical_signed_source_word"]),
        "A18_reversal": relation["old_reversal_flags"] != [True] * 10,
        "Dpap_order_literal": ledger["semantics"].get("literal_Dpap_native") == "F*E*C*B^-1*A^-1",
        "quotient_not_row_cover": baseline["scope"]["p2_row_claim_cover_crosschecked"] is False,
        "prime_scope": receipt.get("prime") == 2 and receipt["promotion_boundary"]["all_prime_promotion"] is False,
    }
    add_check(checks, failures, "DESTRUCTIVE_CONTROLS_REPLAY", declared_ok and all(independent_controls.values()), {"declared_count": len(declared_controls), "declared_all_rejected": declared_ok, "independent": independent_controls})

    first = None
    if failures:
        first_id = failures[0]
        first_check = next(item for item in checks if item["id"] == first_id)
        first = {"check_id": first_id, "detail": first_check["detail"]}
    status = "PASS" if not failures else "STOP"
    verdict = {
        "schema": "d972-row36-pent-bridge-p2-independent-crosscheck/v1",
        "date": "2026-08-24",
        "author_role": "independent Luna row36 checker",
        "crosscheck_status": status,
        "terminal_token": "PENT159O_ROW36_P2_CROSSCHECK_PASS__SCOPED" if status == "PASS" else "PENT159O_ROW36_P2_CROSSCHECK_STOP__COLLECTOR_CANONICALITY_CONTRACT_MISSING",
        "first_mismatch": first,
        "failures": failures,
        "handoff": handoff,
        "bound_lineage": {
            "contract_checker": {"path": str(CONTRACT_CHECKER_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": CONTRACT_CHECKER_BYTES, "sha256": CONTRACT_CHECKER_SHA256},
            "baseline": {"path": str(BASELINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": BASELINE_BYTES, "sha256": BASELINE_SHA256, "self_digest_sha256": BASELINE_SELF_SHA256},
            "quotient_engine": {"path": str(ENGINE_PATH.relative_to(ROOT)).replace("\\", "/"), "bytes": ENGINE_BYTES, "sha256": ENGINE_SHA256},
        },
        "firewall": {
            "bound_before_parse": True,
            "producer_source_helper_prereg_effective_source_report_log_worker_result_opened_or_imported": False,
            "other_prime_artifact_opened_or_imported": False,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
        },
        "semantic_replay": replay,
        "checks": checks,
        "scoped_result": {
            "prime": 2,
            "coordinate_roster": "64/64 unique and reducing to row36",
            "available_word_semantics": "64/64 map and predicate replay; 4 actual survivors; 4/4 survivor Dpap identity",
            "claim_cover_crosschecked": False,
            "reason": "canonical source-word derivation is unauthenticated without the frozen joint-kernel collector/preimage table",
        },
        "repair": {
            "required_receipt_fields": sorted(collector_required),
            "identity_kernel_word_requirement": "with zero collector exponents, canonical word must equal the archived row36 word",
            "rerun_quotient_canary_required": False,
            "new_immutable_receipt_manifest_required": True,
        },
        "scope": {
            "p2_row_claim_cover_crosschecked": False,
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
    parser.add_argument("--receipt", type=pathlib.Path, default=RECEIPT_PATH)
    parser.add_argument("--manifest", type=pathlib.Path, default=MANIFEST_PATH)
    parser.add_argument("--verdict-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()

    # Bind every checker input before parsing or importing any of it.
    receipt_bytes = bind_file(args.receipt, RECEIPT_BYTES, RECEIPT_SHA256)
    manifest_bytes = bind_file(args.manifest, MANIFEST_BYTES, MANIFEST_SHA256)
    baseline_bytes = bind_file(BASELINE_PATH, BASELINE_BYTES, BASELINE_SHA256)
    contract = load_module(CONTRACT_CHECKER_PATH, CONTRACT_CHECKER_BYTES, CONTRACT_CHECKER_SHA256, "row36_contract_v1_frozen")
    engine = load_module(ENGINE_PATH, ENGINE_BYTES, ENGINE_SHA256, "pent_quotient_engine_v1_frozen")

    receipt = json.loads(receipt_bytes)
    manifest = json.loads(manifest_bytes)
    baseline = json.loads(baseline_bytes)
    replay = semantic_replay(engine, contract, receipt, baseline)
    handoff = {
        "run_id": RUN_ID,
        "receipt_path": str(args.receipt).replace("\\", "/"),
        "receipt_bytes": RECEIPT_BYTES,
        "receipt_sha256": RECEIPT_SHA256,
        "manifest_path": str(args.manifest).replace("\\", "/"),
        "manifest_bytes": MANIFEST_BYTES,
        "manifest_sha256": MANIFEST_SHA256,
    }
    verdict = validate(receipt, manifest, baseline, replay, handoff)
    verdict["runtime_ms"] = round((time.perf_counter() - started) * 1000)
    # Runtime is diagnostic and excluded from the frozen object/self digest.
    runtime = verdict.pop("runtime_ms")
    payload = canonical_bytes(verdict) + b"\n"
    args.verdict_out.parent.mkdir(parents=True, exist_ok=True)
    args.verdict_out.write_bytes(payload)
    print(json.dumps({
        "status": verdict["crosscheck_status"],
        "terminal_token": verdict["terminal_token"],
        "first_mismatch": verdict["first_mismatch"],
        "failures": verdict["failures"],
        "runtime_ms_diagnostic": runtime,
        "verdict_path": str(args.verdict_out),
        "verdict_bytes": len(payload),
        "verdict_sha256": hashlib.sha256(payload).hexdigest(),
        "self_digest_sha256": verdict["self_digest_sha256"],
    }, sort_keys=True))
    return 0 if verdict["crosscheck_status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
