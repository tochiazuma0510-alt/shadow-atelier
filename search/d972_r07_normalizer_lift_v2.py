#!/usr/bin/env python3
"""Producer-only v2 repair for the R07 literal A.18 class-five replay.

This file does not import checker code.  It consumes the frozen producer GAP
receipt made with the genuine Fadell--Neuwirth generators
``n=(x14,x24,x34), h=(x12,x23)`` and distinguishes the literal PaB cofaces
from the cyclic rho norm used in the superseded v1 derivation.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
import os
import sys
import zipfile
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import d972_r07_normalizer_lift_v1 as v1  # producer library only


def pin(path: Path, size: int, digest: str) -> dict:
    payload = path.read_bytes()
    receipt = {
        "path": str(path),
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "expected_bytes": size,
        "expected_sha256": digest,
    }
    receipt["match"] = receipt["bytes"] == size and receipt["sha256"] == digest
    if not receipt["match"]:
        raise AssertionError(("pin_mismatch", receipt))
    return receipt


def rank_mod(matrix: sp.Matrix, prime: int):
    rows = [[int(matrix[i, j]) % prime for j in range(matrix.cols)]
            for i in range(matrix.rows)]
    rank = 0
    pivots = []
    for col in range(matrix.cols):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][col], -1, prime)
        rows[rank] = [(inverse * value) % prime for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [(a - factor * b) % prime
                           for a, b in zip(rows[i], rows[rank])]
        pivots.append(col)
        rank += 1
    return rank, rows, pivots


def primitive_integer_kernel(matrix: sp.Matrix) -> list[int]:
    basis = matrix.nullspace()
    if len(basis) != 1:
        raise AssertionError(("kernel_dimension", len(basis)))
    vector = basis[0]
    denominator = math.lcm(*(int(sp.denom(value)) for value in vector))
    values = [int(value * denominator) for value in vector]
    divisor = math.gcd(*[abs(value) for value in values if value])
    values = [value // divisor for value in values]
    if next(value for value in values if value) < 0:
        values = [-value for value in values]
    return values


def canonical_minor(matrix: sp.Matrix, labels: list[str]) -> dict:
    rank, _, _ = rank_mod(matrix, 3)
    for columns in __import__("itertools").combinations(range(matrix.cols), rank):
        selected_rows = []
        current = 0
        for row in range(matrix.rows):
            candidate = matrix.extract(selected_rows + [row], list(columns))
            new_rank, _, _ = rank_mod(candidate, 3)
            if new_rank > current:
                selected_rows.append(row)
                current = new_rank
                if current == rank:
                    break
        if current == rank:
            determinant = int(matrix.extract(selected_rows, list(columns)).det())
            if determinant % 3:
                return {
                    "rows_zero_based": selected_rows,
                    "row_labels": [labels[row] for row in selected_rows],
                    "columns_zero_based": list(columns),
                    "determinant": determinant,
                    "determinant_mod_3": determinant % 3,
                }
    raise AssertionError("mod3_minor_not_found")


class SymbolicWord:
    def __init__(self, letters=()):
        self.letters = tuple(letters)

    def __mul__(self, other):
        return SymbolicWord(self.letters + other.letters)


def pab_coface_receipt() -> dict:
    """Execute the five PaB.py function bodies with a math-product adapter."""
    archive = ROOT / "thirdparty/packageGT/PackageGT.zip"
    archive_payload = archive.read_bytes()
    with zipfile.ZipFile(archive) as package:
        source_payload = package.read("PackageGT/PaB.py")
    source = source_payload.decode("utf-8")
    tree = ast.parse(source)
    names = ["fi234", "fi1_23_4", "fi123", "fi1_2_34", "fi12_3_4"]
    definitions = [node for node in tree.body
                   if isinstance(node, ast.FunctionDef) and node.name in names]
    if {node.name for node in definitions} != set(names):
        raise AssertionError("PaB_coface_definition_missing")
    module = ast.Module(body=definitions, type_ignores=[])
    namespace = {"comp": lambda left, right: left * right}
    exec(compile(module, "PackageGT/PaB.py:cofaces", "exec"), namespace)
    labels = ["x12", "x23", "x13", "x14", "x24", "x34"]
    generators = tuple(SymbolicWord((label,)) for label in labels)
    outputs = {
        name: [list(word.letters) for word in namespace[name](generators)]
        for name in names
    }
    expected = {
        "fi234": [["x23"], ["x34"], ["x24"]],
        "fi1_23_4": [["x12", "x13"], ["x24", "x34"], ["x14"]],
        "fi123": [["x12"], ["x23"], ["x13"]],
        "fi1_2_34": [["x12"], ["x23", "x24"], ["x13", "x14"]],
        "fi12_3_4": [["x13", "x23"], ["x34"], ["x14", "x24"]],
    }
    if outputs != expected:
        raise AssertionError(("PaB_coface_output", outputs))
    function_ast = {node.name: ast.dump(node, include_attributes=False)
                    for node in definitions}
    return {
        "archive_path": str(archive),
        "archive_sha256": hashlib.sha256(archive_payload).hexdigest(),
        "PaB_py_member": "PackageGT/PaB.py",
        "PaB_py_sha256": hashlib.sha256(source_payload).hexdigest(),
        "selected_function_ast_sha256": v1.canonical_digest(function_ast),
        "execution_adapter": "comp(left,right)=left*right in mathematical PB4 order",
        "outputs": outputs,
        "expected_outputs_match": True,
        "A18_identity_order": (
            "fi12_3_4(f)^-1 * fi1_2_34(f)^-1 * fi234(f) * "
            "fi1_23_4(f) * fi123(f)"
        ),
    }


def main():
    temp = Path(os.environ["TEMP"])
    gap_source = temp / "d972_r07_k05_literal_fn_v2.g"
    gap_output = temp / "d972_r07_k05_literal_fn_v2_output.dat"
    f2_source = temp / "d972_r07_f2_nq5_hex_producer.g"
    f2_output = temp / "d972_r07_f2_nq5_hex_output.dat"
    pins = {
        "v2_gap_source": pin(
            gap_source, 7074,
            "14670297a08a2561e18b81ad1ae7b03a08db2c10334211de98f9eaa77960ba65",
        ),
        "v2_gap_output": pin(
            gap_output, 27754,
            "4da2ce17023fffd0f83081a391a421f14bcbeae13839a182e87653f62cb68a92",
        ),
        "f2_gap_source": pin(
            f2_source, 3050,
            "2b72a9a6b103ec2ff1c868c2f12cdaef27c3070dbbf655a6d486adb058ff64d7",
        ),
        "f2_gap_output": pin(
            f2_output, 895,
            "3734a2733b59f75ba9ae986fc033aed2ecea3af58c380169f65f242300bfb4f8",
        ),
        "frozen_v1_script": pin(
            ROOT / "search/d972_r07_normalizer_lift_v1.py", 60140,
            "ae84da9f319eb6c64636eed10ce7a1b5c84648731ac4b6032e677dc598117a41",
        ),
        "frozen_v1_cert": pin(
            ROOT / "search/certs/d972_r07_normalizer_lift_v1_20260825.json", 727381,
            "5fc9dcd3291668890dfafe0e7a739b69bca7088556ccbf80948e506e2401b8e8",
        ),
    }
    k05 = v1.parse_gap_assignment_file(gap_output)
    f2 = v1.parse_gap_assignment_file(f2_output)

    # Genuine FN Hall lattice in all 95 PC coordinates.  The final column is
    # the exact identity relation for the unique relative-order-two pc letter.
    forward = sp.Matrix.hstack(*[sp.Matrix(column)
                                 for column in k05["R07_V2_BASIS_EXP"]])
    relative_orders = [int(value) for value in k05["R07_V2_RELORDERS"]]
    torsion = [i for i, value in enumerate(relative_orders) if value]
    if torsion != [68] or relative_orders[68] != 2:
        raise AssertionError(("relative_order_pin", torsion))
    relation = sp.zeros(95, 1)
    relation[68] = 2
    relation -= sp.Matrix(k05["R07_V2_TORSION_POWER_EXP"])
    augmented = forward.row_join(relation)
    rows = list(range(40, 95))
    square = augmented.extract(rows, list(range(55)))
    inverse = square.inv()
    if int(square.det()) != 1 or inverse * square != sp.eye(55):
        raise AssertionError("genuine_FN_conversion_not_unimodular")

    def convert(full_vector):
        full = sp.Matrix(full_vector)
        coordinates = inverse * full[rows, :]
        if augmented * coordinates != full:
            raise AssertionError("full_95_coordinate_roundtrip_failed")
        if any(sp.denom(value) != 1 for value in coordinates):
            raise AssertionError("nonintegral_genuine_FN_coordinate")
        return coordinates

    literal_beta_full = convert(k05["R07_V2_LITERAL_DEFECT_EXP"])
    rho_beta_full = convert(k05["R07_V2_RHO_DEFECT_EXP"])
    difference_full = convert(k05["R07_V2_RHO_MINUS_LITERAL_EXP"])
    literal_columns_full = [convert(column)
                            for column in k05["R07_V2_LITERAL_COLUMN_EXP"]]
    rho_columns_full = [convert(column)
                        for column in k05["R07_V2_RHO_COLUMN_EXP"]]
    if difference_full != rho_beta_full - literal_beta_full:
        raise AssertionError("rho_literal_difference_not_additive_in_gamma5")

    literal_pent = sp.Matrix.hstack(
        *[column[:54, :] for column in literal_columns_full]
    )
    rho_pent = sp.Matrix.hstack(
        *[column[:54, :] for column in rho_columns_full]
    )
    if literal_pent == rho_pent:
        raise AssertionError("rho_and_literal_maps_unexpectedly_equal")

    old_d5 = v1.build_d5()
    f2_forward = sp.Matrix.hstack(*[sp.Matrix(column)
                                    for column in f2["R07_BASIS_EXP"]])
    f2_rows = list(range(8, 14))
    f2_square = f2_forward.extract(f2_rows, list(range(6)))
    if int(f2_square.det()) != 1:
        raise AssertionError("F2_conversion_not_unimodular")
    f2_inverse = f2_square.inv()
    beta_theta = f2_inverse * sp.Matrix(f2["R07_THETA_EXP"])[f2_rows, :]
    beta_tau = f2_inverse * sp.Matrix(f2["R07_TAU_EXP"])[f2_rows, :]
    if f2_forward * beta_theta != sp.Matrix(f2["R07_THETA_EXP"]):
        raise AssertionError("theta_full_roundtrip")
    if f2_forward * beta_tau != sp.Matrix(f2["R07_TAU_EXP"]):
        raise AssertionError("tau_full_roundtrip")

    literal_d5 = sp.Matrix(
        old_d5["theta_block_integral"]
        + old_d5["tau_block_integral"]
        + v1.matrix_int_lists(literal_pent)
    )
    rho_d5 = sp.Matrix(
        old_d5["theta_block_integral"]
        + old_d5["tau_block_integral"]
        + v1.matrix_int_lists(rho_pent)
    )
    literal_beta = beta_theta.col_join(beta_tau).col_join(literal_beta_full[:54, :])
    rho_beta = beta_theta.col_join(beta_tau).col_join(rho_beta_full[:54, :])
    old_c = sp.Matrix([int(value) for value in k05["R07_V2_OLD_C"]])
    if literal_d5 * old_c != -literal_beta:
        raise AssertionError("old_C_fails_literal_affine_equation")
    if rho_d5 * old_c != -rho_beta:
        raise AssertionError("old_C_fails_rho_affine_equation")
    delta_d = rho_d5 - literal_d5
    delta_beta = rho_beta - literal_beta
    if delta_d * old_c + delta_beta != sp.zeros(66, 1):
        raise AssertionError("exact_disagreement_identity_failed")

    rank_q = int(literal_d5.rank())
    rank_f3, rref_f3, pivots_f3 = rank_mod(literal_d5, 3)
    free = [col for col in range(6) if col not in pivots_f3]
    kernel_f3 = []
    for free_col in free:
        vector = [0] * 6
        vector[free_col] = 1
        for row, pivot_col in enumerate(pivots_f3):
            vector[pivot_col] = (-rref_f3[row][free_col]) % 3
        kernel_f3.append(vector)
    smith = smith_normal_form(literal_d5, domain=sp.ZZ)
    smith_nonzero = [abs(int(smith[i, i])) for i in range(min(smith.shape))
                     if smith[i, i]]
    if (rank_q, rank_f3, smith_nonzero) != (5, 5, [1, 1, 1, 1, 1]):
        raise AssertionError(("literal_D5_gate", rank_q, rank_f3, smith_nonzero))
    kernel_z = primitive_integer_kernel(literal_d5)

    direct_literal = bool(k05["R07_V2_OLD_CORRECTED_ID"])
    direct_equals_factored = bool(k05["R07_V2_LITERAL_DIRECT_EQUALS_FACTORED"])
    raw_rho_equals_literal = (
        k05["R07_V2_RHO_DEFECT_EXP"] == k05["R07_V2_LITERAL_DEFECT_EXP"]
    )
    if not direct_literal or not direct_equals_factored or raw_rho_equals_literal:
        raise AssertionError(("literal_terminals", direct_literal,
                              direct_equals_factored, raw_rho_equals_literal))

    target_labels = list(old_d5["target_basis_labels"])
    result = {
        "schema": "shadow-atelier/d972-r07-literal-a18-fn-repair/v2",
        "role": "producer",
        "evidence_grade": "candidate",
        "cross_checked": False,
        "verified": False,
        "promotion_guard": "independent checker must compare frozen v2 bytes",
        "v1_status": {
            "files_frozen_and_unchanged": True,
            "rho_equals_literal_derivation": "withdrawn",
            "v1_literal_PASS_as_derivation": "superseded by this direct v2 replay",
            "same_C5_survives_direct_literal_replay": True,
        },
        "producer_pins": pins,
        "PaB_literal_cofaces": pab_coface_receipt(),
        "genuine_FN_integral_conversion": {
            "N_generators": ["x14", "x24", "x34"],
            "H_generators": ["x12", "x23"],
            "N_Hall_words_one_based": k05["R07_V2_N_WORDS"],
            "H_Hall_words_one_based": k05["R07_V2_H_WORDS"],
            "full_pc_dimension": 95,
            "Hall_columns": 54,
            "identity_relation_column": "2*pc69-Exponents(pc69^2)",
            "relative_orders": relative_orders,
            "torsion_power_relation_vector": v1.vector_int_list(relation),
            "selected_rows_zero_based": rows,
            "selected_augmented_matrix": v1.matrix_int_lists(square),
            "selected_inverse": v1.matrix_int_lists(inverse),
            "determinant": int(square.det()),
            "index": abs(int(square.det())),
            "inverse_times_forward_identity": inverse * square == sp.eye(55),
            "all_95_coordinate_roundtrips": True,
            "all_coordinates_integral": True,
            "literal_beta_relation_coordinate": int(literal_beta_full[54]),
            "literal_column_relation_coordinates": [int(column[54])
                                                     for column in literal_columns_full],
            "rho_beta_relation_coordinate": int(rho_beta_full[54]),
            "rho_column_relation_coordinates": [int(column[54])
                                                 for column in rho_columns_full],
        },
        "literal_A18_replay": {
            "factor_order": (
                "fi12_3_4(f)^-1 * fi1_2_34(f)^-1 * fi234(f) * "
                "fi1_23_4(f) * fi123(f)"
            ),
            "raw_literal_defect_full_PC": k05["R07_V2_LITERAL_DEFECT_EXP"],
            "C5": v1.vector_int_list(old_c),
            "literal_correction_full_PC": k05["R07_V2_OLD_CORRECTION_EXP"],
            "corrected_full_PC": k05["R07_V2_OLD_CORRECTED_EXP"],
            "old_C_literal_identity": direct_literal,
            "direct_f0c5_cofaces_equal_defect_times_correction": direct_equals_factored,
            "literal_beta_FN_Hall": v1.vector_int_list(literal_beta_full[:54, :]),
            "literal_pentagon_matrix": v1.matrix_int_lists(literal_pent),
            "literal_D5": v1.matrix_int_lists(literal_d5),
            "literal_D5_sha256": v1.canonical_digest({
                "rows": target_labels,
                "columns": old_d5["source_basis_labels"],
                "matrix": v1.matrix_int_lists(literal_d5),
            }),
            "literal_beta_joint": v1.vector_int_list(literal_beta),
            "literal_beta_joint_sha256": v1.canonical_digest({
                "rows": target_labels,
                "coordinates": v1.vector_int_list(literal_beta),
            }),
            "affine_equation_D5_C_equals_minus_beta": True,
            "rank_Q": rank_q,
            "rank_F3": rank_f3,
            "kernel_F3": kernel_f3,
            "primitive_kernel_Z": kernel_z,
            "nonzero_Smith_invariants": smith_nonzero,
            "canonical_mod3_unit_minor": canonical_minor(literal_d5, target_labels),
            "integer_solution_family": f"C5 + t*{kernel_z}, t in Z",
        },
        "rho_literal_disagreement": {
            "raw_rho_equals_literal": raw_rho_equals_literal,
            "raw_rho_defect_full_PC": k05["R07_V2_RHO_DEFECT_EXP"],
            "raw_rho_times_literal_inverse_full_PC": k05["R07_V2_RHO_MINUS_LITERAL_EXP"],
            "difference_FN_Hall": v1.vector_int_list(difference_full[:54, :]),
            "difference_relation_coordinate": int(difference_full[54]),
            "literal_pentagon_matrix_sha256": v1.canonical_digest(
                v1.matrix_int_lists(literal_pent)
            ),
            "rho_pentagon_matrix_sha256": v1.canonical_digest(
                v1.matrix_int_lists(rho_pent)
            ),
            "matrix_difference_rank_Q": int((rho_pent - literal_pent).rank()),
            "matrix_difference": v1.matrix_int_lists(rho_pent - literal_pent),
            "beta_difference": v1.vector_int_list(delta_beta),
            "same_C5_solves_rho_affine_system_too": True,
            "exact_cancellation_deltaD_C_plus_deltabeta_zero": True,
            "hexagon_normal_closure_status": (
                "NOT_TESTED_SEPARATELY; no inference from the literal A.18 PASS"
            ),
        },
        "terminal": "R07_D5_LITERAL_A18_REPLAY_PASS_CANDIDATE",
    }

    output = ROOT / "search/certs/d972_r07_normalizer_lift_v2_20260825.json"
    payload = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode("utf-8")
    output.write_bytes(payload)
    print(json.dumps({
        "output": str(output),
        "bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "old_C_literal_identity": direct_literal,
        "raw_rho_equals_literal": raw_rho_equals_literal,
        "direct_equals_factored": direct_equals_factored,
        "FN_determinant": int(square.det()),
        "all_95_coordinate_roundtrips": True,
        "rank_Q": rank_q,
        "rank_F3": rank_f3,
        "terminal": result["terminal"],
    }, indent=2))


if __name__ == "__main__":
    main()
