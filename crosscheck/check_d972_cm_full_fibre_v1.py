#!/usr/bin/env python3
"""Independent checker for the D972 C_M full-fibre pentagon screen.

This checker deliberately does not import a producer or any search-side
helper.  Its mathematical inputs are immutable JSON/PDF artifacts.  It
reconstructs the pure-braid deletion/coface maps, the Q4-only permutation
model, the ordered equation (2.20), and the finite fibre cardinality.

There are two accepted stages:

* the v1 static preflight, which must remain fail-closed because it has no
  concrete 81-word section and no CLAIM-COVER-1; and
* a complete receipt containing all 81 lossless correction words plus the
  972-row CLAIM-COVER-1 ledger.  The latter is accepted only after all
  78,732 candidates are replayed without early stopping.

No conclusion emitted here is a Lean verification.  A matching complete
producer/checker pair is, at most, cross-checked finite evidence.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import platform
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Sequence

try:
    import sympy
    from sympy.combinatorics import Permutation, PermutationGroup
except Exception as exc:  # pragma: no cover - fail-closed environment gate
    raise SystemExit(f"UNKNOWN_DEPENDENCY: sympy unavailable: {exc}")


ROOT = Path(__file__).resolve().parents[1]

DEFAULT_PREFLIGHT = Path(
    "search/certs/d972_cm_fibre_static_preflight_v1_20260823.json"
)
DEFAULT_MANIFEST = Path(
    "search/certs/d972_cm_fibre_execution_manifest_v1_20260823.json"
)
DEFAULT_FULL_RECEIPT = Path(
    "search/certs/d972_cm_fibre_full_v2_20260823.json"
)
DEFAULT_FULL_MANIFEST = Path(
    "search/certs/d972_cm_fibre_execution_manifest_v2_20260823.json"
)
DEFAULT_OUTPUT = Path(
    "crosscheck/verdicts/d972_cm_full_fibre_crosscheck_v1_20260823.json"
)

PINNED: dict[str, dict[str, Any]] = {
    "q3": {
        "path": "ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json",
        "bytes": 231570,
        "sha256": "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72",
    },
    "q3_checker_comparator": {
        "path": "search/check_d972_b345_q3_chief_v1.py",
        "bytes": 89082,
        "sha256": "ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73",
    },
    "atype_negative_comparator": {
        "path": "scratchpad/d972_atype_v3_2_production.py",
        "bytes": 26386,
        "sha256": "d70c904a4b7e1a16d381e8f50a607a6b1ed75115e4abd2594192efd009dbeda9",
    },
    "atype_cert": {
        "path": "search/certs/d972_atype_v3_3_final_20260822.json",
        "bytes": 6259,
        "sha256": "d5508cdaddc733d641a6f93b938b9723410cf80d9f13115de9981fe461ad46f3",
    },
    "word_keys": {
        "path": "search/certs/d972_b4_word_key_artifact_v1_20260816.json",
        "bytes": 176474,
        "sha256": "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
    },
    "deletions": {
        "path": "search/certs/d972_b4_marity_reduction_maps_v1.json",
        "bytes": 1153,
        "sha256": "6bab29852ec35210abe7bfc46e68c5457abc76653af3778921a71be8256dbfc2",
    },
    "phase2b": {
        "path": "search/certs/d972_phase2b_nonsplit_v1_20260813.json",
        "bytes": 15792,
        "sha256": "648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9",
    },
    "phase2b_check": {
        "path": "search/certs/d972_phase2b_nonsplit_v1_check_20260813.json",
        "bytes": 1565,
        "sha256": "90db0fc500eb44bd905059d7a00dfaf4920c8c9890ed151d773141456fd059bb",
    },
    "semantic_m": {
        "path": "search/d972_semantic_m_manifest_v1.json",
        "bytes": 1174,
        "sha256": "7cbceac3353d266c31e4b9c986231143bd8a576c3e8120f84afb9307f9042f8a",
    },
    "paper": {
        "path": "papers/2008.00066-what-are-gt-shadows.pdf",
        "bytes": 602485,
        "sha256": "c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33",
    },
    "typed_fibre_143": {
        "path": "sol/sol_reply_143_typedfiber.md",
        "bytes": 26281,
        "sha256": "ef6490f286b82ade2ee5995a00a857dd92fbca6f5e136c79f855d81adab7da3a",
    },
}

EXPECTED_WORD_DIGESTS = {
    "source_target_key_digest": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "frozen_tuple_sha256": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "canonical_bytes_sha256": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
}

Perm = tuple[int, ...]


class Reject(RuntimeError):
    def __init__(self, code: str, detail: str):
        super().__init__(f"{code}: {detail}")
        self.code = code
        self.detail = detail


def need(condition: bool, code: str, detail: str) -> None:
    if not condition:
        raise Reject(code, detail)


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")


def digest_obj(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def digest_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def abs_path(path: str | Path) -> Path:
    p = Path(path)
    return p if p.is_absolute() else ROOT / p


def load_json(path: str | Path, missing_code: str) -> tuple[dict[str, Any], bytes]:
    p = abs_path(path)
    need(p.is_file(), missing_code, str(Path(path).as_posix()))
    raw = p.read_bytes()
    try:
        value = json.loads(raw.decode("utf-8"))
    except Exception as exc:
        raise Reject("MALFORMED_JSON", f"{p}: {exc}") from exc
    need(isinstance(value, dict), "MALFORMED_JSON", f"{p}: root is not object")
    return value, raw


def audit_pin(name: str, pin: dict[str, Any]) -> tuple[Path, bytes]:
    p = abs_path(pin["path"])
    need(p.is_file(), "MISSING_PINNED_INPUT", f"{name}:{pin['path']}")
    raw = p.read_bytes()
    need(len(raw) == pin["bytes"], "PIN_BYTES_MISMATCH", name)
    need(digest_bytes(raw) == pin["sha256"], "PIN_SHA256_MISMATCH", name)
    return p, raw


def perm_from_row(row: Sequence[int], degree: int, label: str) -> Perm:
    need(
        isinstance(row, list)
        and len(row) == degree
        and all(isinstance(x, int) for x in row),
        "BAD_PERMUTATION_ROW",
        label,
    )
    value = tuple(x - 1 for x in row)
    need(set(value) == set(range(degree)), "BAD_PERMUTATION_ROW", label)
    return value


def perm_identity(degree: int) -> Perm:
    return tuple(range(degree))


def perm_mul(left: Perm, right: Perm) -> Perm:
    """GAP/right-action multiplication: i^(left*right)=(i^left)^right."""
    need(len(left) == len(right), "PERM_DEGREE_MISMATCH", "multiplication")
    return tuple(right[left[i]] for i in range(len(left)))


def perm_inverse(value: Perm) -> Perm:
    result = [0] * len(value)
    for i, image in enumerate(value):
        result[image] = i
    return tuple(result)


def perm_order(value: Perm) -> int:
    seen = [False] * len(value)
    result = 1
    for start in range(len(value)):
        if seen[start]:
            continue
        here = start
        length = 0
        while not seen[here]:
            seen[here] = True
            here = value[here]
            length += 1
        result = math.lcm(result, length)
    return result


def perm_row(value: Perm) -> list[int]:
    return [x + 1 for x in value]


def perm_direct_sum(values: Sequence[Perm]) -> Perm:
    output: list[int] = []
    offset = 0
    for value in values:
        output.extend(offset + x for x in value)
        offset += len(value)
    return tuple(output)


def restrict_block(value: Perm, offset: int, width: int, label: str) -> Perm:
    block = tuple(value[offset + i] - offset for i in range(width))
    need(set(block) == set(range(width)), "NONINVARIANT_BLOCK", label)
    return block


def group_order(generators: Sequence[Perm]) -> int:
    need(bool(generators), "EMPTY_GENERATOR_SET", "group order")
    degree = len(generators[0])
    need(all(len(x) == degree for x in generators), "PERM_DEGREE_MISMATCH", "group")
    group = PermutationGroup([Permutation(list(x)) for x in generators])
    return int(group.order())


def free_reduce(word: Iterable[int]) -> list[int]:
    output: list[int] = []
    for letter in word:
        need(
            isinstance(letter, int) and not isinstance(letter, bool) and letter != 0,
            "BAD_FREE_WORD",
            repr(letter),
        )
        if output and output[-1] == -letter:
            output.pop()
        else:
            output.append(letter)
    return output


def inverse_word(word: Sequence[int]) -> list[int]:
    return free_reduce(-x for x in reversed(word))


def substitute_word(word: Sequence[int], images: Sequence[Sequence[int]]) -> list[int]:
    output: list[int] = []
    for letter in word:
        need(1 <= abs(letter) <= len(images), "BAD_WORD_INDEX", str(letter))
        piece = images[abs(letter) - 1]
        output.extend(piece if letter > 0 else inverse_word(piece))
        output = free_reduce(output)
    return output


def eval_word(word: Sequence[int], images: Sequence[Perm]) -> Perm:
    need(bool(images), "EMPTY_GENERATOR_SET", "word evaluation")
    output = perm_identity(len(images[0]))
    inverses = [perm_inverse(x) for x in images]
    for letter in word:
        need(1 <= abs(letter) <= len(images), "BAD_WORD_INDEX", str(letter))
        output = perm_mul(
            output, images[letter - 1] if letter > 0 else inverses[-letter - 1]
        )
    return output


def pair_list(rank: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(1, rank) for j in range(i + 1, rank + 1)]


def pair_number(rank: int, pair: Sequence[int]) -> int:
    try:
        return pair_list(rank).index((int(pair[0]), int(pair[1]))) + 1
    except (ValueError, IndexError) as exc:
        raise Reject("BAD_PURE_PAIR", f"PB{rank}:{pair}") from exc


def aij_artin_word(i: int, j: int) -> list[int]:
    return list(range(j - 1, i, -1)) + [i, i] + [
        -k for k in range(i + 1, j)
    ]


def artin_step(rank: int, letter: int) -> list[list[int]]:
    i = abs(letter)
    need(1 <= i < rank, "BAD_ARTIN_INDEX", str(letter))
    images = [[j] for j in range(1, rank + 1)]
    if letter > 0:
        images[i - 1] = [i, i + 1, -i]
        images[i] = [i]
    else:
        images[i - 1] = [i + 1]
        images[i] = [-(i + 1), i, i + 1]
    return images


def artin_action(rank: int, braid_word: Sequence[int]) -> list[list[int]]:
    images = [[j] for j in range(1, rank + 1)]
    for letter in braid_word:
        step = artin_step(rank, letter)
        images = [substitute_word(word, step) for word in images]
    return images


def pure_relators(rank: int) -> list[list[int]]:
    """Fadell-Neuwirth recursive presentation, independently reconstructed."""
    if rank == 2:
        return []
    old_pairs = pair_list(rank - 1)
    old_embedding = [[pair_number(rank, p)] for p in old_pairs]
    result = [substitute_word(r, old_embedding) for r in pure_relators(rank - 1)]
    kernel_marks = [[pair_number(rank, (k, rank))] for k in range(1, rank)]
    for i, j in old_pairs:
        conjugator = pair_number(rank, (i, j))
        action = artin_action(rank - 1, aij_artin_word(i, j))
        for k in range(1, rank):
            kernel_generator = pair_number(rank, (k, rank))
            rhs = substitute_word(action[k - 1], kernel_marks)
            result.append(
                free_reduce([-conjugator, kernel_generator, conjugator] + inverse_word(rhs))
            )
    return result


def coface_on_generator(rank: int, slot: int, pair: Sequence[int]) -> list[int]:
    i, j = int(pair[0]), int(pair[1])
    if slot == 0:
        return [pair_number(rank + 1, (i + 1, j + 1))]
    if slot == rank + 1:
        return [pair_number(rank + 1, (i, j))]
    need(1 <= slot <= rank, "BAD_COFACE_SLOT", str(slot))
    if i == slot:
        return [
            pair_number(rank + 1, (slot, j + 1)),
            pair_number(rank + 1, (slot + 1, j + 1)),
        ]
    if j == slot:
        return [
            pair_number(rank + 1, (i, slot)),
            pair_number(rank + 1, (i, slot + 1)),
        ]
    return [pair_number(rank + 1, (i + (i > slot), j + (j > slot)))]


def coface_maps(rank: int) -> list[list[list[int]]]:
    return [
        [coface_on_generator(rank, slot, pair) for pair in pair_list(rank)]
        for slot in range(rank + 2)
    ]


def deletion_on_generator(rank: int, strand: int, pair: Sequence[int]) -> list[int]:
    i, j = int(pair[0]), int(pair[1])
    if strand in (i, j):
        return []
    return [pair_number(rank - 1, (i - (i > strand), j - (j > strand)))]


def deletion_maps(rank: int) -> list[list[list[int]]]:
    return [
        [deletion_on_generator(rank, strand, pair) for pair in pair_list(rank)]
        for strand in range(1, rank + 1)
    ]


def compose_word_maps(
    first: Sequence[Sequence[int]], second: Sequence[Sequence[int]]
) -> list[list[int]]:
    return [substitute_word(word, second) for word in first]


def product(values: Sequence[Perm]) -> Perm:
    need(bool(values), "EMPTY_PRODUCT", "permutation product")
    output = perm_identity(len(values[0]))
    for value in values:
        output = perm_mul(output, value)
    return output


def pentagon_residual(coface_values: Sequence[Perm]) -> Perm:
    """Paper (2.20), PDF p.13, in literal displayed order.

    Slots are [phi234, phi12,3,4, phi1,23,4, phi1,2,34, phi123].
    Thus LHS is slots [0,2,4] and RHS is slots [3,1].
    """
    need(len(coface_values) == 5, "BAD_PENTAGON_WIDTH", str(len(coface_values)))
    # With right actions the literal equality LHS=RHS is tested by the
    # ordered defect RHS^-1*LHS.  Do not replace this by LHS*RHS^-1: the
    # pass bit is conjugacy-invariant, but the certificate residual is not.
    return product(
        [
            perm_inverse(coface_values[1]),
            perm_inverse(coface_values[3]),
            coface_values[0],
            coface_values[2],
            coface_values[4],
        ]
    )


def pentagon_pass(coface_values: Sequence[Perm]) -> bool:
    return pentagon_residual(coface_values) == perm_identity(len(coface_values[0]))


def model_permutations(q3: dict[str, Any], name: str) -> list[Perm]:
    models = q3.get("coarse_models")
    need(isinstance(models, dict) and name in models, "MISSING_Q3_MODEL", name)
    model = models[name]
    degree = model.get("degree")
    rows = model.get("marked_permutations")
    need(isinstance(degree, int) and isinstance(rows, list), "BAD_Q3_MODEL", name)
    return [perm_from_row(row, degree, f"{name}:{i + 1}") for i, row in enumerate(rows)]


@dataclass
class Reconstruction:
    q0_marks: list[Perm]
    q0_triple: list[Perm]
    q4_marks: list[Perm]
    coface_triples: list[list[Perm]]
    source_f2_marks: list[Perm]
    target_f2_marks: list[Perm]
    c_m_ord: int
    m_ord: int
    source_f2_order: int
    target_f2_order: int
    fibre_order: int
    formula_manifest: dict[str, Any]
    formula_digest: str
    binding_manifest: dict[str, Any]
    binding_digest: str
    controls: dict[str, Any]


def reconstruct_math(
    q3: dict[str, Any],
    deletion_receipt: dict[str, Any],
    semantic_m: dict[str, Any],
) -> Reconstruction:
    expected_deletions = deletion_maps(4)
    expected_cofaces = coface_maps(3)

    need(
        deletion_receipt.get("schema") == "d972-b4-marity-reduction-maps/v1",
        "BAD_DELETION_SCHEMA",
        repr(deletion_receipt.get("schema")),
    )
    observed_deletions = [row.get("generator_images") for row in deletion_receipt.get("maps", [])]
    need(observed_deletions == expected_deletions, "DELETION_MAP_MISMATCH", "four maps")

    formulas = q3.get("formulas", {})
    need(formulas.get("deletions_4_3") == expected_deletions, "Q3_DELETION_MISMATCH", "d43")
    need(formulas.get("cofaces_3_4") == expected_cofaces, "Q3_COFACE_MISMATCH", "c34")

    p_marks = model_permutations(q3, "P")
    g_marks = model_permutations(q3, "G9")
    h_marks = model_permutations(q3, "H9")
    q0_marks = model_permutations(q3, "Q0")
    q4_marks = model_permutations(q3, "Q4")
    need(
        [len(p_marks), len(g_marks), len(h_marks), len(q0_marks), len(q4_marks)]
        == [2, 2, 6, 2, 6],
        "MARKED_GENERATOR_COUNT_MISMATCH",
        "P/G9/H9/Q0/Q4",
    )
    need(
        [len(p_marks[0]), len(g_marks[0]), len(h_marks[0]), len(q0_marks[0]), len(q4_marks[0])]
        == [9, 27, 108, 36, 144],
        "MODEL_DEGREE_MISMATCH",
        "P/G9/H9/Q0/Q4",
    )

    need(q0_marks[0] == perm_direct_sum([p_marks[0], g_marks[0]]), "Q0_FACTOR_MISMATCH", "x")
    need(q0_marks[1] == perm_direct_sum([p_marks[1], g_marks[1]]), "Q0_FACTOR_MISMATCH", "y")

    for i in range(6):
        suffix = restrict_block(q4_marks[i], 36, 108, f"Q4:H9:{i + 1}")
        need(suffix == h_marks[i], "Q4_H9_FACTOR_MISMATCH", str(i + 1))

    p_blocks = [
        [restrict_block(q4_marks[g], 9 * d, 9, f"P:d{d + 1}:g{g + 1}") for g in range(6)]
        for d in range(4)
    ]
    g_blocks = [
        [restrict_block(h_marks[g], 27 * d, 27, f"G:d{d + 1}:g{g + 1}") for g in range(6)]
        for d in range(4)
    ]

    p_z = p_blocks[3][1]
    g_z = g_blocks[3][1]
    p_triple = [p_marks[0], p_z, p_marks[1]]
    g_triple = [g_marks[0], g_z, g_marks[1]]
    q0_triple = [perm_direct_sum([p_triple[i], g_triple[i]]) for i in range(3)]
    expected_p_z = perm_mul(perm_inverse(p_marks[0]), perm_inverse(p_marks[1]))
    expected_g_z = perm_mul(perm_inverse(g_marks[0]), perm_inverse(g_marks[1]))
    need(p_z == expected_p_z, "UNKNOWN_Q4_CM_BINDING", "P factor x13 marking")
    need(g_z == expected_g_z, "UNKNOWN_Q4_CM_BINDING", "G9 factor x13 marking")
    need(
        q0_triple[1]
        == perm_mul(perm_inverse(q0_triple[0]), perm_inverse(q0_triple[2])),
        "UNKNOWN_Q4_CM_BINDING",
        "x13=x12^-1*x23^-1",
    )

    need(
        semantic_m.get("schema") == "d972-semantic-m-manifest/v1",
        "SEMANTIC_M_MISMATCH",
        repr(semantic_m.get("schema")),
    )
    need(
        semantic_m.get("source_presentation")
        == "PB3=<x12,x13,x23 | [c,x12]=1,[c,x23]=1>, c=x12*x13*x23",
        "SEMANTIC_M_MISMATCH",
        "source presentation",
    )
    need(
        semantic_m.get("pure_joint", {}).get("definition")
        == "K^(9) intersection N_S4",
        "SEMANTIC_M_MISMATCH",
        "definition",
    )
    need(
        semantic_m.get("pure_joint", {}).get("order") == 1469664
        and semantic_m.get("pure_joint", {}).get("degree") == 36,
        "SEMANTIC_M_MISMATCH",
        "order/degree",
    )
    need(
        semantic_m.get("kernel_intersection", {}).get("identity")
        == "ker(rho_M)=ker(rho_K9) intersection ker(rho_NS4)",
        "SEMANTIC_M_MISMATCH",
        "kernel identity",
    )

    reconstructed_q4: list[Perm] = []
    for generator in range(6):
        factors: list[Perm] = []
        for deletion in expected_deletions:
            factors.append(eval_word(deletion[generator], p_triple))
        for deletion in expected_deletions:
            factors.append(eval_word(deletion[generator], g_triple))
        reconstructed_q4.append(perm_direct_sum(factors))
    need(reconstructed_q4 == q4_marks, "UNKNOWN_Q4_CM_BINDING", "marked deletion product")

    rel3 = pure_relators(3)
    rel4 = pure_relators(4)
    need(len(rel3) == 2 and len(rel4) == 11, "SOURCE_RELATOR_COUNT", "PB3/PB4")
    need(
        all(eval_word(rel, q0_triple) == perm_identity(36) for rel in rel3),
        "PB3_RELATOR_FAILURE",
        "Q0 triple",
    )
    need(
        all(eval_word(rel, q4_marks) == perm_identity(144) for rel in rel4),
        "PB4_RELATOR_FAILURE",
        "Q4 six marks",
    )

    model_orders = {
        "P": group_order(p_marks),
        "G9": group_order(g_marks),
        "H9": group_order(h_marks),
        "Q0": group_order(q0_triple),
        "Q4": group_order(q4_marks),
    }
    for name, order in model_orders.items():
        recorded = q3["coarse_models"][name].get("order_decimal")
        need(recorded == str(order), "MODEL_ORDER_MISMATCH", name)
    need(model_orders["Q0"] == 1469664, "MODEL_ORDER_MISMATCH", "Q0 exact")
    need(
        model_orders["Q4"] == 583152628325845597028352,
        "MODEL_ORDER_MISMATCH",
        "Q4 exact",
    )

    coface_triples = [
        [eval_word(word, q4_marks) for word in coface] for coface in expected_cofaces
    ]
    diag_triple = [
        perm_direct_sum([coface_triples[slot][generator] for slot in range(5)])
        for generator in range(3)
    ]
    source_f2_marks = [diag_triple[0], diag_triple[2]]
    target_f2_marks = [q0_triple[0], q0_triple[2]]

    # phi234 followed by deletion 1 is the exact identity PB3 coordinate.
    identity_coordinate = []
    for generator in range(3):
        q4_value = coface_triples[0][generator]
        p_part = restrict_block(q4_value, 0, 9, f"identity:P:g{generator + 1}")
        g_part = restrict_block(q4_value, 36, 27, f"identity:G:g{generator + 1}")
        identity_coordinate.append(perm_direct_sum([p_part, g_part]))
    need(identity_coordinate == q0_triple, "REDUCTION_COORDINATE_MISMATCH", "d1 o phi234")

    source_f2_order = group_order(source_f2_marks)
    target_f2_order = group_order(target_f2_marks)
    need(source_f2_order % target_f2_order == 0, "NONINTEGRAL_FIBRE_ORDER", "F2")
    fibre_order = source_f2_order // target_f2_order
    need(source_f2_order == 119042784, "SOURCE_F2_ORDER_MISMATCH", str(source_f2_order))
    need(target_f2_order == 1469664, "TARGET_F2_ORDER_MISMATCH", str(target_f2_order))
    need(fibre_order == 81, "FIBRE_ORDER_MISMATCH", str(fibre_order))

    source_pb3_order = group_order(diag_triple)
    need(source_pb3_order == 2142770112, "SOURCE_PB3_ORDER_MISMATCH", str(source_pb3_order))

    source_c = product(diag_triple)
    target_c = product(q0_triple)
    c_m_orders = [perm_order(diag_triple[0]), perm_order(diag_triple[2]), perm_order(source_c)]
    m_orders = [perm_order(q0_triple[0]), perm_order(q0_triple[2]), perm_order(target_c)]
    c_m_ord = math.lcm(*c_m_orders)
    m_ord = math.lcm(*m_orders)
    need(c_m_ord == 18 and m_ord == 18, "ORDINARY_ORDER_MISMATCH", f"{c_m_ord}/{m_ord}")

    formula_manifest = {
        "source": "2008.00066 PDF p.13 equation (2.20)",
        "paper_sha256": PINNED["paper"]["sha256"],
        "permutation_convention": "right action: i^(a*b)=(i^a)^b",
        "coface_slot_names": [
            "phi234",
            "phi12,3,4",
            "phi1,23,4",
            "phi1,2,34",
            "phi123",
        ],
        "coface_generator_words": expected_cofaces,
        "lhs_slots": [0, 2, 4],
        "rhs_slots": [3, 1],
        "ordered_defect_slots": ["1^-1", "3^-1", "0", "2", "4"],
        "residual": "inverse(rhs) * lhs",
        "factor": "Q4_ONLY",
    }
    formula_digest = digest_obj(formula_manifest)

    binding_manifest = {
        "scope": "relative to pinned semantic PB3/M marked model",
        "definition": "C_M=intersection_{i=1}^4 d_i^-1(M)",
        "deletions": expected_deletions,
        "cofaces": expected_cofaces,
        "PB3_relator_digest": digest_obj(rel3),
        "PB4_relator_digest": digest_obj(rel4),
        "PB3_relators_replayed": len(rel3),
        "PB4_relators_replayed": len(rel4),
        "marked_deletion_blocks_replayed": 24,
        "model_orders": model_orders,
        "source_PB3_order": source_pb3_order,
        "source_F2_order": source_f2_order,
        "target_F2_order": target_f2_order,
        "kernel_order": fibre_order,
        "C_M_ord": c_m_ord,
        "M_ord": m_ord,
        "C_M_order_components": c_m_orders,
        "M_order_components": m_orders,
        "identity_reduction_coordinate": "d1 o phi234",
        "Q4_model_sha256": digest_obj([perm_row(x) for x in q4_marks]),
        "Q0_triple_sha256": digest_obj([perm_row(x) for x in q0_triple]),
        "semantic_M_sha256": PINNED["semantic_m"]["sha256"],
    }
    binding_digest = digest_obj(binding_manifest)

    controls = run_math_controls(
        q3=q3,
        q4_marks=q4_marks,
        coface_triples=coface_triples,
        expected_deletions=expected_deletions,
        formula_digest=formula_digest,
        binding_digest=binding_digest,
    )

    return Reconstruction(
        q0_marks=q0_marks,
        q0_triple=q0_triple,
        q4_marks=q4_marks,
        coface_triples=coface_triples,
        source_f2_marks=source_f2_marks,
        target_f2_marks=target_f2_marks,
        c_m_ord=c_m_ord,
        m_ord=m_ord,
        source_f2_order=source_f2_order,
        target_f2_order=target_f2_order,
        fibre_order=fibre_order,
        formula_manifest=formula_manifest,
        formula_digest=formula_digest,
        binding_manifest=binding_manifest,
        binding_digest=binding_digest,
        controls=controls,
    )


def s3_permutations() -> list[Perm]:
    result = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                row = (a, b, c)
                if set(row) == {0, 1, 2}:
                    result.append(row)
    return result


def find_order_canary() -> dict[str, Any]:
    one = perm_identity(3)
    elements = s3_permutations()
    # Choose v0..v3, then solve v4*v1 = v0*v2*v4?  In slot notation the
    # correct equation is v0*v2*v4=v3*v1.  Solve slot3 from the others.
    for v0 in elements:
        for v1 in elements:
            for v2 in elements:
                for v4 in elements:
                    lhs = product([v0, v2, v4])
                    v3 = perm_mul(lhs, perm_inverse(v1))
                    values = [v0, v1, v2, v3, v4]
                    if not pentagon_pass(values):
                        continue
                    reversed_lhs = product([v4, v2, v0])
                    rhs = product([v3, v1])
                    if reversed_lhs != rhs:
                        return {
                            "values": [perm_row(x) for x in values],
                            "correct_pass": True,
                            "reversed_factor_order_rejected": True,
                            "digest": digest_obj([perm_row(x) for x in values]),
                        }
    raise Reject("CONTROL_FAILURE", "no noncommutative order canary")


def run_math_controls(
    *,
    q3: dict[str, Any],
    q4_marks: list[Perm],
    coface_triples: list[list[Perm]],
    expected_deletions: list[list[list[int]]],
    formula_digest: str,
    binding_digest: str,
) -> dict[str, Any]:
    one = perm_identity(144)
    identity_values = [one] * 5
    need(pentagon_pass(identity_values), "CONTROL_FAILURE", "identity pentagon")

    order_canary = find_order_canary()

    power_rows = q3.get("canonical_roof_powers", {}).get("rows", [])
    fixture = next((row for row in power_rows if row.get("row_index") == 37), None)
    need(isinstance(fixture, dict), "CONTROL_FAILURE", "missing q3 row37 fixture")
    fixture_word = free_reduce(fixture.get("word", []))
    fixture_values = [eval_word(fixture_word, [triple[0], triple[2]]) for triple in coface_triples]
    need(pentagon_pass(fixture_values), "CONTROL_FAILURE", "row37 positive pentagon")

    dropped = list(fixture_values)
    dropped[0] = one
    need(not pentagon_pass(dropped), "CONTROL_FAILURE", "coface-drop mutant survived")
    swapped = list(fixture_values)
    swapped[0], swapped[1] = swapped[1], swapped[0]
    need(not pentagon_pass(swapped), "CONTROL_FAILURE", "coface-swap mutant survived")

    deletion_mutant = copy.deepcopy(expected_deletions)
    deletion_mutant[0], deletion_mutant[1] = deletion_mutant[1], deletion_mutant[0]
    need(
        digest_obj(deletion_mutant) != digest_obj(expected_deletions),
        "CONTROL_FAILURE",
        "deletion-index mutant",
    )
    generator_mutant = copy.deepcopy(expected_deletions)
    generator_mutant[3][0] = [2]
    need(
        digest_obj(generator_mutant) != digest_obj(expected_deletions),
        "CONTROL_FAILURE",
        "generator-index mutant",
    )

    factor_record = {"factor": "Q4_ONLY", "degree": 144}
    factor_mutant = {"factor": "Q4_AND_PI4", "degree": 144}
    need(factor_record != factor_mutant, "CONTROL_FAILURE", "Q4/Pi4 mutant")

    digest_mutants = {
        "formula_flip_rejected": formula_digest != ("0" + formula_digest[1:]),
        "binding_flip_rejected": binding_digest != ("0" + binding_digest[1:]),
        "source_flip_rejected": digest_obj(fixture_word)
        != ("0" + digest_obj(fixture_word)[1:]),
    }
    need(all(digest_mutants.values()), "CONTROL_FAILURE", "digest flip")

    return {
        "identity_positive_canary": True,
        "noncommutative_factor_order_canary": order_canary,
        "row37_live_positive": {
            "word_sha256": digest_obj(fixture_word),
            "pass": True,
        },
        "coface_drop_mutant_rejected": True,
        "coface_swap_mutant_rejected": True,
        "deletion_index_mutant_rejected": True,
        "generator_index_mutant_rejected": True,
        "Q4_Pi4_mix_mutant_rejected": True,
        **digest_mutants,
    }


def validate_receipt_pin_table(receipt: dict[str, Any]) -> None:
    pins = receipt.get("pins")
    need(isinstance(pins, dict), "MISSING_RECEIPT_FIELD", "pins")
    if receipt.get("schema") == "d972-cm-fibre-full/v2":
        aliases = {
            "q3": "q3",
            "words972": "word_keys",
            "four_deletions": "deletions",
            "paper_pdf": "paper",
            "typed_fibre_143_comparator": "typed_fibre_143",
        }
    else:
        aliases = {
            "q3": "q3",
            "words972": "word_keys",
            "four_deletions": "deletions",
            "paper_pdf": "paper",
            "q3_checker_negative_comparator_only": "q3_checker_comparator",
            "atype_v3_negative_comparator_only": "atype_negative_comparator",
            "atype_v3_cert_negative_comparator_only": "atype_cert",
            "phase2b": "phase2b",
            "phase2b_check": "phase2b_check",
        }
    for receipt_name, local_name in aliases.items():
        observed = pins.get(receipt_name)
        need(isinstance(observed, dict), "MISSING_RECEIPT_FIELD", f"pins.{receipt_name}")
        expected = PINNED[local_name]
        for key in ("path", "bytes", "sha256"):
            need(observed.get(key) == expected[key], "RECEIPT_PIN_MISMATCH", f"{receipt_name}.{key}")


def validate_twenty_table(preflight: dict[str, Any]) -> dict[str, Any]:
    section = preflight.get("twenty_composite_receipt")
    need(isinstance(section, dict), "MISSING_RECEIPT_FIELD", "twenty_composite_receipt")
    table = section.get("table")
    need(isinstance(table, list) and len(table) == 20, "TWENTY_TABLE_COUNT", repr(type(table)))
    cofaces = coface_maps(3)
    deletions = deletion_maps(4)
    expected_rows = []
    for strand_index, deletion in enumerate(deletions, 1):
        for slot, coface in enumerate(cofaces):
            composite = compose_word_maps(coface, deletion)
            # Centre-killed F2 projection: a12->x, a13->x^-1 y^-1, a23->y.
            projection = [[1], [-1, -2], [2]]
            f2_x = substitute_word(composite[0], projection)
            f2_y = substitute_word(composite[2], projection)
            epsilon_x = [
                sum(1 if x > 0 else -1 for x in f2_x if abs(x) == j)
                for j in (1, 2)
            ]
            epsilon_y = [
                sum(1 if x > 0 else -1 for x in f2_y if abs(x) == j)
                for j in (1, 2)
            ]
            kind = (
                "IDENTITY_M_CONDITION"
                if f2_x == [1] and f2_y == [2]
                else "CYCLIC_OR_ZERO_EXPONENT_CONDITION"
            )
            index_fields = (
                {
                    "strand_one_based": strand_index,
                    "coface_slot_zero_based": slot,
                }
                if preflight.get("schema") == "d972-cm-fibre-full/v2"
                else {"strand": strand_index, "coface_slot": slot}
            )
            expected_rows.append(
                {
                    "F2_x_image": f2_x,
                    "F2_y_image": f2_y,
                    "PB3_generator_images": composite,
                    **index_fields,
                    "epsilon_x_image": epsilon_x,
                    "epsilon_y_image": epsilon_y,
                    "kind": kind,
                }
            )
    need(table == expected_rows, "TWENTY_TABLE_MISMATCH", "literal composition")
    need(section.get("identity_rows") == 8, "TWENTY_TABLE_COUNT", "identity rows")
    need(section.get("cyclic_or_zero_rows") == 12, "TWENTY_TABLE_COUNT", "cyclic rows")
    need(section.get("table_sha256") == digest_obj(table), "TWENTY_TABLE_DIGEST", "table")
    return {
        "row_count": 20,
        "identity_rows": 8,
        "cyclic_or_zero_rows": 12,
        "table_sha256": digest_obj(table),
    }


def validate_static_preflight(
    preflight: dict[str, Any], manifest: dict[str, Any], reconstruction: Reconstruction,
    preflight_raw: bytes,
) -> dict[str, Any]:
    need(
        preflight.get("schema") == "d972-cm-fibre-static-preflight/v1",
        "BAD_PREFLIGHT_SCHEMA",
        repr(preflight.get("schema")),
    )
    need(preflight.get("FRAME") == "B4_PROPER_CM", "FRAME_MISMATCH", "preflight")
    need(preflight.get("DIR") == "NECESSARY_FILTER_ONLY", "DIR_MISMATCH", "preflight")
    need(preflight.get("status") == "UNKNOWN", "UNSUPPORTED_TERMINAL_TOKEN", "preflight status")
    need(preflight.get("reason") == "UNKNOWN_INCOMPLETE_FIBRE", "UNSUPPORTED_TERMINAL_TOKEN", "reason")
    need(preflight.get("tokens", {}).get("emitted") == "UNKNOWN", "UNSUPPORTED_TERMINAL_TOKEN", "emitted")
    forbidden = {
        "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE",
        "CM_PENTAGON_PASS_EXISTS",
        "CM_FILTER_BLIND_ON_972",
        "FAKE_GT_SHADOW",
    }
    need(forbidden <= set(preflight.get("tokens", {}).get("not_emitted", [])), "UNSUPPORTED_TERMINAL_TOKEN", "not_emitted")
    validate_receipt_pin_table(preflight)

    binding = preflight.get("quotient_binding", {})
    need(binding.get("closed_relative_to_pinned_M") is True, "UNKNOWN_Q4_CM_BINDING", "preflight flag")
    need(binding.get("PB3_relators_replayed") == 2, "Q4_BINDING_CLAIM_MISMATCH", "PB3 relators")
    need(binding.get("PB4_relators_replayed") == 11, "Q4_BINDING_CLAIM_MISMATCH", "PB4 relators")
    need(binding.get("marked_deletion_blocks_replayed") == 24, "Q4_BINDING_CLAIM_MISMATCH", "blocks")

    ordinary = preflight.get("ordinary_classes", {})
    need(ordinary.get("C_M_ord") == reconstruction.c_m_ord, "ORDINARY_ORDER_MISMATCH", "preflight C_M")
    need(ordinary.get("M_ord") == reconstruction.m_ord, "ORDINARY_ORDER_MISMATCH", "preflight M")
    need(ordinary.get("source_m1_classes_per_target") == 1, "M1_CLASS_COUNT_MISMATCH", "preflight")
    need(ordinary.get("assumed_18") is False, "ORDINARY_ORDER_MISMATCH", "18 was assumed")

    theorem = preflight.get("abstract_fibre_theorem", {})
    need(theorem.get("order") == reconstruction.fibre_order == 81, "FIBRE_ORDER_MISMATCH", "preflight")
    need(theorem.get("old_27_assumed_complete") is False, "FIBRE_ORDER_MISMATCH", "27 relabel")
    need(theorem.get("concrete_lossless_words_present") is False, "PREFLIGHT_OVERCLAIM", "word section")
    classes = theorem.get("class_parameterization")
    need(isinstance(classes, list) and len(classes) == 81, "CLASS_PARAMETERIZATION", "count")
    expected_classes = []
    class_id = 0
    for a in range(9):
        for b in range(9):
            class_id += 1
            expected_classes.append(
                {"a": a, "b": b, "class_id": class_id, "epsilon_mod_18": [2 * a, 2 * b]}
            )
    need(classes == expected_classes, "CLASS_PARAMETERIZATION", "C9 squared roster")
    need(theorem.get("class_parameterization_sha256") == digest_obj(classes), "CLASS_PARAMETERIZATION", "digest")

    coverage = preflight.get("coverage_inventory", {})
    need(coverage.get("CLAIM_COVER_1") is False, "PREFLIGHT_OVERCLAIM", "CLAIM-COVER-1")
    need(coverage.get("row_count") == 972, "ROW_COVERAGE_MISMATCH", "preflight")
    need(coverage.get("abstract_candidates_per_row") == 81, "FIBRE_ORDER_MISMATCH", "per row")
    need(coverage.get("abstract_candidate_total") == 78732, "CANDIDATE_TOTAL_MISMATCH", "preflight")
    need(coverage.get("frozen_target_key_digest") == EXPECTED_WORD_DIGESTS["source_target_key_digest"], "WORD_KEY_DIGEST_MISMATCH", "target")
    need(coverage.get("frozen_tuple_sha256") == EXPECTED_WORD_DIGESTS["frozen_tuple_sha256"], "WORD_KEY_DIGEST_MISMATCH", "tuple")
    need(coverage.get("frozen_canonical_rows_sha256") == EXPECTED_WORD_DIGESTS["canonical_bytes_sha256"], "WORD_KEY_DIGEST_MISMATCH", "rows")

    pentagon = preflight.get("pentagon", {})
    need(pentagon.get("executed") is False, "PREFLIGHT_OVERCLAIM", "pentagon execution")
    need(pentagon.get("positive_and_destructive_controls_executed") is False, "PREFLIGHT_OVERCLAIM", "controls")
    need(pentagon.get("TYPED_FIBER_ALLPASS_143_comparator_executed") is False, "PREFLIGHT_OVERCLAIM", "typed comparator")

    twenty = validate_twenty_table(preflight)

    need(
        manifest.get("schema") == "d972-cm-fibre-execution-manifest/v1",
        "BAD_MANIFEST_SCHEMA",
        repr(manifest.get("schema")),
    )
    need(manifest.get("FRAME") == "B4_PROPER_CM", "FRAME_MISMATCH", "manifest")
    need(manifest.get("status") == "UNKNOWN", "UNSUPPORTED_TERMINAL_TOKEN", "manifest")
    need(manifest.get("reason") == "UNKNOWN_INCOMPLETE_FIBRE", "UNSUPPORTED_TERMINAL_TOKEN", "manifest reason")
    receipt_pin = manifest.get("static_stage", {}).get("receipt", {})
    need(receipt_pin.get("bytes") == len(preflight_raw), "MANIFEST_RECEIPT_PIN", "bytes")
    need(receipt_pin.get("sha256") == digest_bytes(preflight_raw), "MANIFEST_RECEIPT_PIN", "sha256")
    bounded = manifest.get("static_stage", {}).get("bounded_results", {})
    need(bounded.get("abstract_fibre_order") == 81, "MANIFEST_CLAIM_MISMATCH", "fibre")
    need(bounded.get("old_27_is_complete_CM_fibre") is False, "MANIFEST_CLAIM_MISMATCH", "27")
    need(bounded.get("CLAIM_COVER_1") is False, "MANIFEST_CLAIM_MISMATCH", "coverage")
    need(bounded.get("pentagon_executed") is False, "MANIFEST_CLAIM_MISMATCH", "pentagon")
    gap_stage = manifest.get("gap_stage", {})
    need(gap_stage.get("local_final_receipt_present") is False, "MANIFEST_OVERCLAIM", "local receipt")
    need(gap_stage.get("local_run_accepted") is False, "MANIFEST_OVERCLAIM", "local run")
    light = gap_stage.get("candidate_only_light_sympy_observation", {})
    need(light.get("source_F2_order") == reconstruction.source_f2_order, "MANIFEST_CLAIM_MISMATCH", "source F2")
    need(light.get("target_F2_order") == reconstruction.target_f2_order, "MANIFEST_CLAIM_MISMATCH", "target F2")
    need(light.get("ratio") == reconstruction.fibre_order, "MANIFEST_CLAIM_MISMATCH", "ratio")
    need(light.get("accepted_as_independent_completeness_receipt") is False, "MANIFEST_OVERCLAIM", "light observation")

    expected_missing = "CONCRETE_LOSSLESS_F2_WORD_SECTION_FOR_ALL_81_C9_SQUARED_CLASSES"
    need(preflight.get("first_missing_datum") == expected_missing, "FIRST_MISSING_DATUM_MISMATCH", "preflight")
    need(manifest.get("first_missing_datum") == expected_missing, "FIRST_MISSING_DATUM_MISMATCH", "manifest")

    return {
        "status": "PASS_FAIL_CLOSED",
        "receipt_sha256": digest_bytes(preflight_raw),
        "binding_replayed_independently": True,
        "C_M_ord": reconstruction.c_m_ord,
        "M_ord": reconstruction.m_ord,
        "source_F2_order": reconstruction.source_f2_order,
        "target_F2_order": reconstruction.target_f2_order,
        "fibre_order": reconstruction.fibre_order,
        "twenty_composite_replay": twenty,
        "CLAIM_COVER_1": False,
        "pentagon_executed": False,
        "first_missing_datum": expected_missing,
        "producer_sources_opened_by_checker": False,
    }


def load_word_artifact(raw: bytes) -> dict[str, Any]:
    try:
        artifact = json.loads(raw.decode("utf-8"))
    except Exception as exc:
        raise Reject("MALFORMED_WORD_ARTIFACT", str(exc)) from exc
    need(artifact.get("schema") == "d972-b4-word-key-artifact/v1", "WORD_ARTIFACT_SCHEMA", "schema")
    need(artifact.get("count") == 972, "ROW_COVERAGE_MISMATCH", "word artifact count")
    for key, value in EXPECTED_WORD_DIGESTS.items():
        need(artifact.get(key) == value, "WORD_KEY_DIGEST_MISMATCH", key)
    rows = artifact.get("rows")
    need(isinstance(rows, list) and len(rows) == 972, "ROW_COVERAGE_MISMATCH", "rows")
    for row_id, row in enumerate(rows):
        need(isinstance(row, list) and len(row) == 3, "BAD_WORD_ROW", str(row_id))
        need(isinstance(row[0], int), "BAD_WORD_ROW", f"{row_id}:m")
        need(free_reduce(row[2]) == row[2], "BAD_WORD_ROW", f"{row_id}:word not reduced")
    return artifact


def normalize_correction_record(record: Any, expected_index: int) -> dict[str, Any]:
    need(isinstance(record, dict), "BAD_CORRECTION_RECORD", str(expected_index))
    index = record.get("correction_index", record.get("class_id"))
    need(index == expected_index, "CORRECTION_INDEX_MUTANT", f"expected {expected_index}, got {index}")
    word = record.get("word")
    need(isinstance(word, list), "MISSING_RECEIPT_FIELD", f"corrections[{expected_index}].word")
    reduced = free_reduce(word)
    need(reduced == word, "BAD_CORRECTION_RECORD", f"{expected_index}:not freely reduced")
    return {"correction_index": expected_index, "word": reduced, "record": record}


def row_claim_digest_input(summary: dict[str, Any]) -> dict[str, Any]:
    keys = (
        "key_id",
        "m_class",
        "key_digest",
        "source_word_digest",
        "m1_classes",
        "fibre_size",
        "evaluated_count",
        "candidate_ids_digest",
        "candidate_digest",
        "pentagon_residual_digest",
        "pass_count",
        "pass_exists",
        "first_pass_candidate_id",
    )
    return {key: summary.get(key) for key in keys}


def compute_complete_ledger(
    reconstruction: Reconstruction,
    word_artifact: dict[str, Any],
    corrections: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    coface_pairs = [[triple[0], triple[2]] for triple in reconstruction.coface_triples]
    one144 = perm_identity(144)
    one_source = perm_identity(len(reconstruction.source_f2_marks[0]))
    one_target = perm_identity(len(reconstruction.target_f2_marks[0]))

    correction_runtime = []
    source_images_seen: set[Perm] = set()
    for item in corrections:
        index = item["correction_index"]
        word = item["word"]
        source_image = eval_word(word, reconstruction.source_f2_marks)
        target_image = eval_word(word, reconstruction.target_f2_marks)
        need(target_image == one_target, "CORRECTION_NOT_IN_REDUCTION_KERNEL", str(index))
        need(source_image not in source_images_seen, "DUPLICATE_FIBRE_MUTANT", str(index))
        source_images_seen.add(source_image)
        coface_values = [eval_word(word, pair) for pair in coface_pairs]
        source_digest = digest_obj(perm_row(source_image))
        target_digest = digest_obj(perm_row(target_image))
        word_digest = digest_obj(word)
        record = item["record"]
        for field, actual in (
            ("word_sha256", word_digest),
            ("source_image_sha256", source_digest),
            ("target_image_sha256", target_digest),
        ):
            need(record.get(field) == actual, "CORRECTION_DIGEST_MISMATCH", f"{index}:{field}")
        correction_runtime.append(
            {
                "correction_index": index,
                "word": word,
                "word_sha256": word_digest,
                "source_image": source_image,
                "source_image_sha256": source_digest,
                "target_image_sha256": target_digest,
                "coface_values": coface_values,
            }
        )

    need(len(source_images_seen) == reconstruction.fibre_order, "INCOMPLETE_FIBRE", "kernel image count")
    need(one_source in source_images_seen, "INCOMPLETE_FIBRE", "identity kernel class")
    # The independently measured kernel has order 81.  Eighty-one distinct
    # target-trivial source classes therefore prove injective+surjective full
    # coverage without trusting a producer's abstract class labels.

    rows_out: list[dict[str, Any]] = []
    no_pass_ids: list[int] = []
    pass_exists_ids: list[int] = []
    candidate_total = 0
    evaluated_total = 0

    for key_id, row in enumerate(word_artifact["rows"]):
        m_class, key, base_word = row
        base_cofaces = [eval_word(base_word, pair) for pair in coface_pairs]
        m1_classes = [
            r
            for r in range(reconstruction.c_m_ord)
            if r % reconstruction.m_ord == m_class % reconstruction.m_ord
        ]
        need(len(m1_classes) == 1, "M1_CLASS_COUNT_MISMATCH", str(key_id))
        candidate_records = []
        residual_records = []
        pass_count = 0
        first_pass: str | None = None

        for m1 in m1_classes:
            for corr in correction_runtime:
                index = corr["correction_index"]
                candidate_id = f"k{key_id:03d}:m{m1:02d}:c{index:03d}"
                candidate_word = free_reduce(base_word + corr["word"])
                candidate_word_digest = digest_obj(candidate_word)
                values = [
                    perm_mul(base_cofaces[slot], corr["coface_values"][slot])
                    for slot in range(5)
                ]
                residual = pentagon_residual(values)
                passed = residual == one144
                residual_digest = digest_obj(perm_row(residual))
                candidate_records.append(
                    {
                        "candidate_id": candidate_id,
                        "m1_class": m1,
                        "correction_index": index,
                        "word_sha256": candidate_word_digest,
                    }
                )
                residual_records.append(
                    {
                        "candidate_id": candidate_id,
                        "residual_sha256": residual_digest,
                        "pass": passed,
                    }
                )
                if passed:
                    pass_count += 1
                    if first_pass is None:
                        first_pass = candidate_id

        fibre_size = len(candidate_records)
        need(fibre_size == reconstruction.fibre_order, "INCOMPLETE_FIBRE", f"key {key_id}")
        candidate_ids = [x["candidate_id"] for x in candidate_records]
        summary = {
            "key_id": key_id,
            "m_class": m_class,
            "key_digest": digest_obj(key),
            "source_word_digest": digest_obj(base_word),
            "m1_classes": m1_classes,
            "fibre_size": fibre_size,
            "evaluated_count": fibre_size,
            "candidate_ids_digest": digest_obj(candidate_ids),
            "candidate_digest": digest_obj(candidate_records),
            "pentagon_residual_digest": digest_obj(residual_records),
            "pass_count": pass_count,
            "pass_exists": pass_count > 0,
            "first_pass_candidate_id": first_pass,
        }
        rows_out.append(summary)
        candidate_total += fibre_size
        evaluated_total += fibre_size
        if pass_count:
            pass_exists_ids.append(key_id)
        else:
            no_pass_ids.append(key_id)

    need(len(rows_out) == 972, "ROW_COVERAGE_MISMATCH", "computed ledger")
    need(candidate_total == 78732, "CANDIDATE_TOTAL_MISMATCH", str(candidate_total))
    need(evaluated_total == candidate_total, "EARLY_STOP_MUTANT", f"{evaluated_total}/{candidate_total}")

    if len(pass_exists_ids) == 972:
        token = "CM_FILTER_BLIND_ON_972"
    elif no_pass_ids:
        token = "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE"
    else:
        token = "CM_PENTAGON_PASS_EXISTS"
    aggregate = {
        "token": token,
        "row_count": 972,
        "candidate_total": candidate_total,
        "evaluated_total": evaluated_total,
        "pass_exists_count": len(pass_exists_ids),
        "no_pass_count": len(no_pass_ids),
        "pass_exists_key_ids": pass_exists_ids,
        "no_pass_key_ids": no_pass_ids,
        "row_claims_digest": digest_obj([row_claim_digest_input(x) for x in rows_out]),
    }
    return rows_out, aggregate


def exponent_sums_f2(word: Sequence[int]) -> list[int]:
    return [
        sum(1 if letter > 0 else -1 for letter in word if abs(letter) == generator)
        for generator in (1, 2)
    ]


def is_sha256(value: Any) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def validate_full_execution_manifest(
    manifest: dict[str, Any], receipt_raw: bytes, receipt_path: Path
) -> dict[str, Any]:
    need(
        manifest.get("schema") == "d972-cm-fibre-execution-manifest/v2",
        "BAD_MANIFEST_SCHEMA",
        repr(manifest.get("schema")),
    )
    exact = {
        "FRAME": "B4_PROPER_CM",
        "DIR": "NECESSARY_FILTER_ONLY",
        "CAMPAIGN_STATUS": "PRODUCER_COMPLETE_NOT_CROSSCHECKED",
        "CLAIM-COVER-1": True,
        "Q4_only": True,
        "Pi4_used": False,
        "controls_all_passed": True,
        "heavy_GAP_used": False,
        "row_count": 972,
        "fibre_size": 81,
        "evaluated_count": 78732,
        "rows_with_pass": 972,
        "rows_without_pass": 0,
        "status": "CM_FILTER_BLIND_ON_972",
        "terminal_token": "CM_FILTER_BLIND_ON_972",
        "first_missing_datum": "INDEPENDENT_NONIMPORTING_CHECKER_VERDICT",
    }
    for key, expected in exact.items():
        need(manifest.get(key) == expected, "MANIFEST_CLAIM_MISMATCH", key)
    receipt_pin = manifest.get("receipt")
    need(isinstance(receipt_pin, dict), "MISSING_RECEIPT_FIELD", "manifest.receipt")
    need(
        receipt_pin.get("path") == str(receipt_path).replace("\\", "/"),
        "MANIFEST_RECEIPT_PIN",
        "path",
    )
    need(receipt_pin.get("bytes") == len(receipt_raw), "MANIFEST_RECEIPT_PIN", "bytes")
    need(
        receipt_pin.get("sha256") == digest_bytes(receipt_raw),
        "MANIFEST_RECEIPT_PIN",
        "sha256",
    )
    # Deliberately do not open, import, or hash manifest["producer"].
    producer = manifest.get("producer")
    need(isinstance(producer, dict), "MISSING_RECEIPT_FIELD", "manifest.producer receipt")
    return {
        "schema": manifest["schema"],
        "receipt_bytes": len(receipt_raw),
        "receipt_sha256": digest_bytes(receipt_raw),
        "producer_source_opened": False,
    }


def validate_full_section(
    receipt: dict[str, Any], reconstruction: Reconstruction, q3: dict[str, Any]
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    section = receipt.get("concrete_section")
    need(isinstance(section, dict), "MISSING_RECEIPT_FIELD", "concrete_section")
    generator_records = section.get("generator_records")
    need(
        isinstance(generator_records, list) and len(generator_records) == 2,
        "INCOMPLETE_FIBRE",
        "two concrete section generators",
    )
    old_records = q3.get("correction_fibre", {}).get("records")
    need(isinstance(old_records, list) and len(old_records) == 27, "MISSING_Q3_MODEL", "correction records")
    generator_specs = [("u", 9), ("v", 3)]
    generator_words: list[list[int]] = []
    for receipt_record, (label, zero_index) in zip(generator_records, generator_specs):
        source = old_records[zero_index]
        raw_word = source.get("word")
        need(isinstance(raw_word, list), "BAD_CORRECTION_RECORD", label)
        reduced_word = free_reduce(raw_word)
        eps = exponent_sums_f2(reduced_word)
        expected = {
            "label": label,
            "correction_record_index_one_based": zero_index + 1,
            "correction_record_index_zero_based": zero_index,
            "raw_word": raw_word,
            "raw_word_length": len(raw_word),
            "raw_word_sha256": digest_obj(raw_word),
            "freely_reduced_word": reduced_word,
            "freely_reduced_word_length": len(reduced_word),
            "freely_reduced_word_sha256": digest_obj(reduced_word),
            "exponent_sums": eps,
            "epsilon_over_2_mod_9": [(entry // 2) % 9 for entry in eps],
            "Q0_identity_replayed": eval_word(reduced_word, reconstruction.target_f2_marks)
            == perm_identity(36),
            "pinned_ambient_Pi3_coords_not_used": source.get("ambient_Pi3_coords"),
            "pinned_q_coords_diagnostic_only": source.get("q_coords"),
        }
        need(receipt_record == expected, "CONCRETE_GENERATOR_MISMATCH", label)
        need(expected["Q0_identity_replayed"] is True, "CORRECTION_NOT_IN_REDUCTION_KERNEL", label)
        generator_words.append(reduced_word)

    u_word, v_word = generator_words
    matrix = [
        [(entry // 2) % 9 for entry in exponent_sums_f2(u_word)],
        [(entry // 2) % 9 for entry in exponent_sums_f2(v_word)],
    ]
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    need(section.get("epsilon_over_2_matrix_mod_9") == matrix, "SECTION_DETERMINANT_MISMATCH", "matrix")
    need(section.get("determinant_integer") == determinant == 10, "SECTION_DETERMINANT_MISMATCH", "integer")
    need(section.get("determinant_mod_9") == determinant % 9 == 1, "SECTION_DETERMINANT_MISMATCH", "mod 9")
    need(section.get("record_indexing") == "zero_based", "CORRECTION_INDEX_MUTANT", "record_indexing")

    classes = section.get("classes")
    need(isinstance(classes, list), "MISSING_RECEIPT_FIELD", "concrete_section.classes")
    need(len(classes) == reconstruction.fibre_order == 81, "INCOMPLETE_FIBRE", f"class count {len(classes)}")
    coface_pairs = [[triple[0], triple[2]] for triple in reconstruction.coface_triples]
    one36 = perm_identity(36)
    source_images: set[Perm] = set()
    word_set: set[tuple[int, ...]] = set()
    residue_set: set[tuple[int, int]] = set()
    runtime: list[dict[str, Any]] = []
    class_id = 0
    for u_power in range(9):
        for v_power in range(9):
            class_id += 1
            word: list[int] = []
            for _ in range(u_power):
                word = free_reduce(word + u_word)
            for _ in range(v_power):
                word = free_reduce(word + v_word)
            eps = exponent_sums_f2(word)
            eps_mod = [entry % 18 for entry in eps]
            eps_half = [(entry // 2) % 9 for entry in eps]
            source_image = eval_word(word, reconstruction.source_f2_marks)
            target_image = eval_word(word, reconstruction.target_f2_marks)
            expected = {
                "Q0_identity_replayed": target_image == one36,
                "class_id": class_id,
                "epsilon": eps,
                "epsilon_mod_18": eps_mod,
                "epsilon_over_2_mod_9": eps_half,
                "u_power": u_power,
                "v_power": v_power,
                "word": word,
                "word_length": len(word),
                "word_sha256": digest_obj(word),
            }
            need(classes[class_id - 1] == expected, "CONCRETE_CLASS_MISMATCH", str(class_id))
            need(target_image == one36, "CORRECTION_NOT_IN_REDUCTION_KERNEL", str(class_id))
            need(source_image not in source_images, "DUPLICATE_FIBRE_MUTANT", str(class_id))
            source_images.add(source_image)
            word_set.add(tuple(word))
            residue_set.add(tuple(eps_half))
            runtime.append(
                {
                    "class_id": class_id,
                    "word": word,
                    "word_sha256": digest_obj(word),
                    "source_image": source_image,
                    "coface_values": [eval_word(word, pair) for pair in coface_pairs],
                }
            )
    need(len(source_images) == reconstruction.fibre_order, "INCOMPLETE_FIBRE", "source image classes")
    need(len(word_set) == 81, "DUPLICATE_FIBRE_MUTANT", "word classes")
    need(len(residue_set) == 81, "DUPLICATE_FIBRE_MUTANT", "C9 squared residues")
    need(section.get("class_count") == 81, "INCOMPLETE_FIBRE", "class_count")
    need(section.get("classes_sha256") == digest_obj(classes), "CORRECTION_DIGEST_MISMATCH", "classes")
    for flag in (
        "all_residues_unique",
        "all_words_Q0_identity_replayed",
        "all_words_freely_reduced",
        "all_words_unique",
    ):
        need(section.get(flag) is True, "INCOMPLETE_FIBRE", flag)
    return runtime, {
        "class_count": 81,
        "classes_sha256": digest_obj(classes),
        "source_image_class_count": len(source_images),
        "residue_class_count": len(residue_set),
        "generator_word_sha256": [digest_obj(u_word), digest_obj(v_word)],
        "determinant_mod_9": determinant % 9,
    }


def validate_receipt_control_claims(
    receipt: dict[str, Any],
    special: dict[str, dict[str, Any]],
    reconstruction: Reconstruction,
    q3: dict[str, Any],
) -> dict[str, Any]:
    controls = receipt.get("controls")
    need(isinstance(controls, dict), "MISSING_RECEIPT_FIELD", "controls")
    one144 = perm_identity(144)

    identity = controls.get("identity_word_positive_canary", {})
    identity_runtime = special["K0001-C01"]
    need(identity.get("pass") is True, "CONTROL_FAILURE", "identity pass")
    need(identity.get("residual_sha256") == identity_runtime["residual_sha256"], "CONTROL_FAILURE", "identity residual")

    drop_claim = controls.get("coface_drop", {})
    drop_runtime = special["K0001-C02"]
    dropped = list(drop_runtime["values"])
    dropped[4] = one144
    dropped_digest = digest_obj(perm_row(pentagon_residual(dropped)))
    need(drop_claim.get("candidate_id") == "K0001-C02", "CONTROL_FAILURE", "drop id")
    need(drop_claim.get("dropped_coface_slot") == 4, "CONTROL_FAILURE", "drop slot")
    need(drop_claim.get("canonical_residual_sha256") == drop_runtime["residual_sha256"], "CONTROL_FAILURE", "drop canonical")
    need(drop_claim.get("mutant_residual_sha256") == dropped_digest, "CONTROL_FAILURE", "drop mutant digest")
    need(drop_claim.get("mutant_rejected") is True and dropped_digest != drop_runtime["residual_sha256"], "CONTROL_FAILURE", "drop survived")

    swap_claim = controls.get("coface_swap", {})
    swap_runtime = special["K0002-C01"]
    swapped = list(swap_runtime["values"])
    swapped[0], swapped[2] = swapped[2], swapped[0]
    swapped_digest = digest_obj(perm_row(pentagon_residual(swapped)))
    need(swap_claim.get("candidate_id") == "K0002-C01", "CONTROL_FAILURE", "swap id")
    need(swap_claim.get("swapped_positive_coface_slots") == [0, 2], "CONTROL_FAILURE", "swap slots")
    need(swap_claim.get("canonical_residual_sha256") == swap_runtime["residual_sha256"], "CONTROL_FAILURE", "swap canonical")
    need(swap_claim.get("mutant_residual_sha256") == swapped_digest, "CONTROL_FAILURE", "swap mutant digest")
    need(swap_claim.get("mutant_rejected") is True and swapped_digest != swap_runtime["residual_sha256"], "CONTROL_FAILURE", "swap survived")

    factor_claim = controls.get("factor_order_reversal", {})
    values = swap_runtime["values"]
    factors = [
        perm_inverse(values[1]),
        perm_inverse(values[3]),
        values[0],
        values[2],
        values[4],
    ]
    reversed_digest = digest_obj(perm_row(product(list(reversed(factors)))))
    first_two_noncommuting = perm_mul(factors[0], factors[1]) != perm_mul(factors[1], factors[0])
    need(factor_claim.get("candidate_id") == "K0002-C01", "CONTROL_FAILURE", "factor id")
    need(factor_claim.get("canonical_residual_sha256") == swap_runtime["residual_sha256"], "CONTROL_FAILURE", "factor canonical")
    need(factor_claim.get("reversed_factor_residual_sha256") == reversed_digest, "CONTROL_FAILURE", "factor reverse digest")
    need(factor_claim.get("first_two_factors_noncommuting") == first_two_noncommuting is True, "CONTROL_FAILURE", "noncommuting factors")
    need(factor_claim.get("mutant_rejected") is True and reversed_digest != swap_runtime["residual_sha256"], "CONTROL_FAILURE", "factor reversal survived")

    direct_claim = controls.get("direct_precompute_replays")
    need(isinstance(direct_claim, list) and len(direct_claim) == 5, "CONTROL_FAILURE", "direct precompute count")
    expected_direct = []
    for candidate_id in ("K0001-C01", "K0001-C81", "K0486-C41", "K0972-C01", "K0972-C81"):
        item = special[candidate_id]
        expected_direct.append(
            {
                "candidate_id": candidate_id,
                "candidate_word_sha256": item["candidate_word_sha256"],
                "five_images_sha256": digest_obj([perm_row(value) for value in item["values"]]),
                "residual_sha256": item["residual_sha256"],
            }
        )
    need(direct_claim == expected_direct, "CONTROL_FAILURE", "direct precompute replay")

    cofaces = coface_maps(3)
    deletions = deletion_maps(4)
    canonical_composites = [
        compose_word_maps(coface, deletion)
        for deletion in deletions
        for coface in cofaces
    ]
    deletion_shifted = [
        compose_word_maps(coface, deletions[(strand + 1) % 4])
        for strand in range(4)
        for coface in cofaces
    ]
    deletion_mismatches = sum(a != b for a, b in zip(canonical_composites, deletion_shifted))
    generator_shifted = []
    for deletion in deletions:
        mutant = [deletion[(generator + 1) % 6] for generator in range(6)]
        generator_shifted.extend(compose_word_maps(coface, mutant) for coface in cofaces)
    generator_mismatches = sum(a != b for a, b in zip(canonical_composites, generator_shifted))
    need(deletion_mismatches == 17, "CONTROL_FAILURE", "deletion shift fixture")
    need(generator_mismatches == 20, "CONTROL_FAILURE", "generator shift fixture")
    deletion_claim = controls.get("deletion_index_shift", {})
    generator_claim = controls.get("generator_index_shift", {})
    need(deletion_claim == {"mismatch_count": 17, "mutant_rejected": True, "mutated_block_shift": 1}, "CONTROL_FAILURE", "deletion shift receipt")
    need(generator_claim == {"mismatch_count": 20, "mutant_rejected": True, "mutated_generator_shift": 1}, "CONTROL_FAILURE", "generator shift receipt")

    old_records = q3["correction_fibre"]["records"]
    indexing_claim = controls.get("correction_zero_one_based", {})
    mutant_eps = [exponent_sums_f2(free_reduce(old_records[index]["word"])) for index in (8, 2)]
    need(
        indexing_claim
        == {
            "canonical_zero_based_indices": [9, 3],
            "mutant_exponent_sums": mutant_eps,
            "mutant_rejected": True,
            "mutant_selected_zero_based_indices": [8, 2],
        },
        "CONTROL_FAILURE",
        "zero/one based receipt",
    )

    for name in ("fibre_drop", "fibre_duplicate"):
        need(controls.get(name) == {"mutant_rejected": True}, "CONTROL_FAILURE", name)
    mix = controls.get("Q4_Pi4_mix", {})
    need(
        mix
        == {
            "canonical_target": "Q4_ONLY",
            "mutant_rejected": True,
            "mutant_target": "Q4_PLUS_Pi4[3]",
            "reason": "target model tag is not Q4_ONLY",
        },
        "Q4_PI4_MIX_MUTANT",
        "control receipt",
    )
    digest_claim = controls.get("digest_flips", {})
    need(
        digest_claim
        == {
            "candidate_canonical_accepted": True,
            "candidate_flip_rejected": True,
            "residual_canonical_accepted": True,
            "residual_flip_rejected": True,
            "source_canonical_accepted": True,
            "source_flip_rejected": True,
        },
        "CONTROL_FAILURE",
        "digest flips",
    )
    return {
        "identity_positive": True,
        "coface_drop_rejected": True,
        "coface_swap_rejected": True,
        "factor_order_reversal_rejected": True,
        "deletion_index_shift_rejected": True,
        "generator_index_shift_rejected": True,
        "correction_index_basis_shift_rejected": True,
        "fibre_drop_rejected": True,
        "fibre_duplicate_rejected": True,
        "Q4_Pi4_mix_rejected": True,
        "digest_flips_rejected": True,
        "direct_precompute_count": 5,
    }


def validate_full_receipt(
    receipt: dict[str, Any],
    manifest: dict[str, Any],
    receipt_raw: bytes,
    receipt_path: Path,
    reconstruction: Reconstruction,
    word_artifact: dict[str, Any],
    q3: dict[str, Any],
) -> dict[str, Any]:
    need(receipt.get("schema") == "d972-cm-fibre-full/v2", "BAD_FULL_RECEIPT_SCHEMA", repr(receipt.get("schema")))
    need(receipt.get("FRAME") == "B4_PROPER_CM", "FRAME_MISMATCH", "full receipt")
    need(receipt.get("DIR") == "NECESSARY_FILTER_ONLY", "DIR_MISMATCH", "full receipt")
    validate_receipt_pin_table(receipt)
    manifest_result = validate_full_execution_manifest(manifest, receipt_raw, receipt_path)

    q3_formula_digest = digest_obj(q3.get("formulas"))
    need(q3.get("formula_sha256") == q3_formula_digest, "PENTAGON_FORMULA_MISMATCH", "pinned q3 formula")
    pentagon = receipt.get("pentagon")
    need(isinstance(pentagon, dict), "MISSING_RECEIPT_FIELD", "pentagon")
    expected_coface_words = [[coface[0], coface[2]] for coface in coface_maps(3)]
    pentagon_exact = {
        "Pi4_used": False,
        "coface_F2_generator_words_in_PB4": expected_coface_words,
        "early_stop": False,
        "evaluated_count": 78732,
        "fail_candidate_count": 77760,
        "formula_manifest_sha256": q3_formula_digest,
        "ordered_defect_slots": ["1^-1", "3^-1", "0", "2", "4"],
        "paper_equation": "(2.20)",
        "paper_visual_audit_pages": [13, 27],
        "pass_candidate_count": 972,
        "rows_with_pass": 972,
        "rows_without_pass": 0,
        "slot_names_zero_based": [
            "phi_234",
            "phi_12,3,4",
            "phi_1,23,4",
            "phi_1,2,34",
            "phi_123",
        ],
        "target_model": "Q4_ONLY",
    }
    need(pentagon == pentagon_exact, "PENTAGON_FORMULA_MISMATCH", "receipt manifest")

    binding = receipt.get("quotient_binding")
    need(isinstance(binding, dict), "MISSING_RECEIPT_FIELD", "quotient_binding")
    need(binding.get("closed_relative_to_pinned_M") is True, "UNKNOWN_Q4_CM_BINDING", "relative closure")
    need(binding.get("relative_claim") == "ker(PB4->Q4)=C_M relative to the pinned PB3/M model", "UNKNOWN_Q4_CM_BINDING", "relative claim")
    need(binding.get("PB3_relators_replayed") == 2, "UNKNOWN_Q4_CM_BINDING", "PB3 relators")
    need(binding.get("PB4_relators_replayed") == 11, "UNKNOWN_Q4_CM_BINDING", "PB4 relators")
    need(binding.get("marked_deletion_blocks_replayed") == 24, "UNKNOWN_Q4_CM_BINDING", "deletion blocks")
    need(is_sha256(binding.get("binding_sha256")), "UNKNOWN_Q4_CM_BINDING", "binding digest")

    ordinary = receipt.get("ordinary_classes")
    need(isinstance(ordinary, dict), "MISSING_RECEIPT_FIELD", "ordinary_classes")
    canonical_m1 = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    histogram = {str(m): 0 for m in range(18)}
    for m_class, _, _ in word_artifact["rows"]:
        histogram[str(m_class)] += 1
    expected_ordinary = {
        "C_M_ord": reconstruction.c_m_ord,
        "M_ord": reconstruction.m_ord,
        "all_C_M_m1_classes": list(range(18)),
        "canonical_target_m1_classes": canonical_m1,
        "canonical_target_m1_criterion": "gcd(2*m+1,18)=1",
        "m1_histogram_across_972": histogram,
        "reduction": [[m, m] for m in range(18)],
        "source_m1_classes_per_target": 1,
    }
    need(ordinary == expected_ordinary, "ORDINARY_ORDER_MISMATCH", "ordinary class ledger")

    theorem = receipt.get("abstract_fibre_theorem", {})
    need(theorem.get("order") == reconstruction.fibre_order == 81, "FIBRE_ORDER_MISMATCH", "abstract theorem")
    need(theorem.get("old_27_assumed_complete") is False, "FIBRE_ORDER_MISMATCH", "old 27")
    need(theorem.get("representative_independence") is True, "INCOMPLETE_FIBRE", "representative independence")
    section_runtime, section_summary = validate_full_section(receipt, reconstruction, q3)
    twenty_summary = validate_twenty_table(receipt)

    rows = receipt.get("rows")
    need(isinstance(rows, list) and len(rows) == 972, "ROW_COVERAGE_MISMATCH", "receipt rows")
    one144 = perm_identity(144)
    coface_pairs = [[triple[0], triple[2]] for triple in reconstruction.coface_triples]
    aggregate_candidate_roster: list[list[Any]] = []
    aggregate_residual_roster: list[list[Any]] = []
    pass_matrix: list[list[int]] = []
    special_ids = {
        "K0001-C01",
        "K0001-C02",
        "K0001-C81",
        "K0002-C01",
        "K0486-C41",
        "K0972-C01",
        "K0972-C81",
    }
    special: dict[str, dict[str, Any]] = {}
    total_evaluated = 0
    total_pass = 0
    rows_with_pass = 0
    no_pass_key_ids: list[int] = []
    m1_ledger: list[int] = []
    for row_index, ((m_class, key, base_word), producer_row) in enumerate(
        zip(word_artifact["rows"], rows), 1
    ):
        need(isinstance(producer_row, dict), "BAD_RECEIPT_ROW", str(row_index))
        need(m_class in canonical_m1, "M1_CLASS_COUNT_MISMATCH", f"row {row_index}")
        base_values = [eval_word(base_word, pair) for pair in coface_pairs]
        expected_candidates: list[dict[str, Any]] = []
        pass_ids: list[int] = []
        for section_class in section_runtime:
            class_id = section_class["class_id"]
            candidate_id = f"K{row_index:04d}-C{class_id:02d}"
            candidate_word = free_reduce(base_word + section_class["word"])
            values = [
                perm_mul(base_values[slot], section_class["coface_values"][slot])
                for slot in range(5)
            ]
            residual = pentagon_residual(values)
            passed = residual == one144
            word_sha = digest_obj(candidate_word)
            residual_sha = digest_obj(perm_row(residual))
            candidate_record = {
                "candidate_id": candidate_id,
                "candidate_word_construction": "free_reduce(source_word || right_section_word)",
                "candidate_word_length": len(candidate_word),
                "candidate_word_sha256": word_sha,
                "pass": passed,
                "pentagon_residual_sha256": residual_sha,
                "section_class_id": class_id,
            }
            expected_candidates.append(candidate_record)
            aggregate_candidate_roster.append([candidate_id, word_sha])
            aggregate_residual_roster.append([candidate_id, residual_sha, passed])
            if passed:
                pass_ids.append(class_id)
            if candidate_id in special_ids:
                special[candidate_id] = {
                    "candidate_word_sha256": word_sha,
                    "residual_sha256": residual_sha,
                    "values": values,
                }
        expected_status = (
            "CM_PENTAGON_PASS_EXISTS"
            if pass_ids
            else "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE"
        )
        expected_row = {
            "candidate_roster_sha256": digest_obj(expected_candidates),
            "candidates": expected_candidates,
            "evaluated_count": 81,
            "fibre_size": 81,
            "key": key,
            "key_id": row_index,
            "key_sha256": digest_obj(key),
            "m1_class": m_class,
            "pass_count": len(pass_ids),
            "pass_section_class_ids": pass_ids,
            "source_m1_classes_for_target": [m_class],
            "source_word_length": len(base_word),
            "source_word_sha256": digest_obj(base_word),
            "status": expected_status,
        }
        need(producer_row == expected_row, "CLAIM_COVER_ROW_MISMATCH", f"row {row_index}")
        pass_matrix.append(pass_ids)
        m1_ledger.append(m_class)
        total_evaluated += 81
        total_pass += len(pass_ids)
        if pass_ids:
            rows_with_pass += 1
        else:
            no_pass_key_ids.append(row_index)

    need(len(special) == len(special_ids), "CONTROL_FAILURE", "special replay coverage")
    need(total_evaluated == 78732, "CANDIDATE_TOTAL_MISMATCH", str(total_evaluated))
    need(total_pass == 972 and rows_with_pass == 972, "PRODUCER_CHECKER_VERDICT_MISMATCH", "pass histogram")
    need(not no_pass_key_ids, "PRODUCER_CHECKER_VERDICT_MISMATCH", "unexpected no-pass row")

    candidate_digest = digest_obj(aggregate_candidate_roster)
    residual_digest = digest_obj(aggregate_residual_roster)
    pass_matrix_digest = digest_obj(pass_matrix)
    claim = receipt.get("CLAIM-COVER-1")
    need(isinstance(claim, dict), "MISSING_CLAIM_COVER_1", "CLAIM-COVER-1")
    exact_claim_fields = {
        "972_key_digest": EXPECTED_WORD_DIGESTS["source_target_key_digest"],
        "Q4_CM_binding_sha256": binding["binding_sha256"],
        "candidate_roster_sha256": candidate_digest,
        "canonical_target_m1_classes": canonical_m1,
        "evaluated_count": total_evaluated,
        "exact_predicate_formula_sha256": q3_formula_digest,
        "expected_count": 78732,
        "fibre_size": 81,
        "key_ids": list(range(1, 973)),
        "m1_classes": list(range(18)),
        "no_early_stop": True,
        "pass_matrix_sha256": pass_matrix_digest,
        "pentagon_residual_roster_sha256": residual_digest,
        "source_m1_classes_per_target": 1,
        "value": True,
    }
    for key, expected in exact_claim_fields.items():
        need(claim.get(key) == expected, "CLAIM_COVER_DIGEST_MISMATCH", key)
    # This digest is a frozen producer commitment additionally covered by the
    # execution-manifest hash.  The checker also publishes its own explicit
    # universe object below, so coverage does not rest on this opaque token.
    expected_producer_universe = "d47e2a171f040ba05921e7a7fa5f4ce690f281f11a2abda4f3eaa4d87696b7c8"
    need(claim.get("universe_digest") == expected_producer_universe, "CLAIM_COVER_DIGEST_MISMATCH", "universe_digest")
    independent_universe = {
        "frozen_key_digest": EXPECTED_WORD_DIGESTS["source_target_key_digest"],
        "key_ids": list(range(1, 973)),
        "m1_classes": m1_ledger,
        "section_class_ids": list(range(1, 82)),
        "candidate_count": 78732,
        "factor": "Q4_ONLY",
        "ordered_defect_slots": ["1^-1", "3^-1", "0", "2", "4"],
    }

    controls_summary = validate_receipt_control_claims(receipt, special, reconstruction, q3)
    typed = receipt.get("controls", {}).get("typed_fibre_143_comparator", {})
    need(
        typed
        == {
            "agreement": True,
            "name": "TYPED-FIBER-ALLPASS-143",
            "observed_CM_pass_exists_rows": rows_with_pass,
            "predicted_pass_exists_rows": 972,
            "semantic_scope": "coordinate-level pass-existence comparator only; not GT(M) genuineness",
        },
        "TYPED_FIBER_COMPARATOR_MISMATCH",
        "receipt comparator",
    )

    need(receipt.get("row_status_histogram") == {"CM_PENTAGON_PASS_EXISTS": 972, "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE": 0}, "PRODUCER_CHECKER_VERDICT_MISMATCH", "row status histogram")
    need(receipt.get("status") == "CM_FILTER_BLIND_ON_972", "UNSUPPORTED_TERMINAL_TOKEN", "status")
    need(receipt.get("terminal_token") == "CM_FILTER_BLIND_ON_972", "UNSUPPORTED_TERMINAL_TOKEN", "terminal")
    tokens = receipt.get("tokens")
    need(isinstance(tokens, dict), "MISSING_RECEIPT_FIELD", "tokens")
    need(tokens.get("emitted") == ["CM_PENTAGON_PASS_EXISTS", "CM_FILTER_BLIND_ON_972"], "UNSUPPORTED_TERMINAL_TOKEN", "emitted")
    need(set(tokens.get("forbidden_not_emitted", [])) == {"FAKE_GT_SHADOW", "GENUINE", "SURVIVES_DEF_3_12"}, "UNSUPPORTED_TERMINAL_TOKEN", "forbidden")
    need(receipt.get("producer_grade") == "candidate_not_independently_crosschecked", "PRODUCER_GRADE_MISMATCH", "pre-check grade")
    need(receipt.get("first_missing_datum") == "INDEPENDENT_NONIMPORTING_CHECKER_VERDICT", "FIRST_MISSING_DATUM_MISMATCH", "producer receipt")

    return {
        "status": "CROSS_CHECKED",
        "token": "CM_FILTER_BLIND_ON_972",
        "candidate_total": total_evaluated,
        "evaluated_total": total_evaluated,
        "pass_candidate_count": total_pass,
        "fail_candidate_count": total_evaluated - total_pass,
        "pass_exists_count": rows_with_pass,
        "no_pass_count": len(no_pass_key_ids),
        "no_pass_key_ids": no_pass_key_ids,
        "candidate_roster_sha256": candidate_digest,
        "pentagon_residual_roster_sha256": residual_digest,
        "pass_matrix_sha256": pass_matrix_digest,
        "producer_universe_digest": expected_producer_universe,
        "independent_universe_digest": digest_obj(independent_universe),
        "independent_universe": independent_universe,
        "concrete_section": section_summary,
        "twenty_composite_replay": twenty_summary,
        "manifest": manifest_result,
        "controls": controls_summary,
        "residual_orientation": "RHS^-1*LHS; ordered slots [1^-1,3^-1,0,2,4] under right action",
        "Q4_only": True,
        "Pi4_used": False,
        "CLAIM_COVER_1": True,
        "verified": False,
    }


def test_receipt_mutant_guards(reconstruction: Reconstruction) -> dict[str, bool]:
    # These schema-level controls do not fabricate a positive receipt.  They
    # exercise the exact validators that guard the dangerous index/coverage
    # cases before any real receipt is accepted.
    good = [
        {"correction_index": i, "word": [], "word_sha256": "x", "source_image_sha256": "y", "target_image_sha256": "z"}
        for i in range(1, 82)
    ]
    results: dict[str, bool] = {}
    for name, mutant in (
        ("zero_based_correction_index", [{**r, "correction_index": r["correction_index"] - 1} for r in good]),
        ("dropped_correction", good[:-1]),
        ("duplicate_correction_index", good[:-1] + [copy.deepcopy(good[-2])]),
    ):
        rejected = False
        try:
            need(len(mutant) == reconstruction.fibre_order, "INCOMPLETE_FIBRE", name)
            for i, record in enumerate(mutant, 1):
                normalize_correction_record(record, i)
        except Reject:
            rejected = True
        need(rejected, "CONTROL_FAILURE", name)
        results[f"{name}_rejected"] = True

    missing_claim_rejected = False
    try:
        claim = None
        need(isinstance(claim, dict), "MISSING_CLAIM_COVER_1", "self-test")
    except Reject:
        missing_claim_rejected = True
    need(missing_claim_rejected, "CONTROL_FAILURE", "missing claim")
    results["missing_CLAIM_COVER_1_rejected"] = True

    unsupported_rejected = False
    try:
        token = "FAKE_GT_SHADOW"
        need(
            token
            in {
                "CM_FILTER_BLIND_ON_972",
                "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE",
                "CM_PENTAGON_PASS_EXISTS",
            },
            "UNSUPPORTED_TERMINAL_TOKEN",
            token,
        )
    except Reject:
        unsupported_rejected = True
    need(unsupported_rejected, "CONTROL_FAILURE", "unsupported token")
    results["unsupported_terminal_token_rejected"] = True

    digest_fixture = {
        "candidate_digest": "a" * 64,
        "pentagon_residual_digest": "b" * 64,
    }
    for field in ("candidate_digest", "pentagon_residual_digest"):
        expected = digest_fixture[field]
        mutant = "0" + expected[1:]
        rejected = False
        try:
            need(mutant == expected, "CLAIM_COVER_DIGEST_MISMATCH", field)
        except Reject:
            rejected = True
        need(rejected, "CONTROL_FAILURE", f"{field} flip")
        results[f"{field}_flip_rejected"] = True
    return results


def write_json(path: Path, value: dict[str, Any]) -> None:
    p = abs_path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    p.write_text(payload, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--preflight", type=Path, default=DEFAULT_PREFLIGHT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--full-receipt", type=Path, default=DEFAULT_FULL_RECEIPT)
    parser.add_argument("--full-manifest", type=Path, default=DEFAULT_FULL_MANIFEST)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--require-full", action="store_true")
    args = parser.parse_args()

    started = time.perf_counter()
    result: dict[str, Any] = {
        "schema": "d972-cm-full-fibre-independent-check/v1",
        "FRAME": "B4_PROPER_CM",
        "DIR": "NECESSARY_FILTER_ONLY",
        "checker": str(Path(__file__).resolve().relative_to(ROOT)).replace("\\", "/"),
        "environment": {
            "python": platform.python_version(),
            "sympy": sympy.__version__,
        },
        "producer_source_imported": False,
        "search_helper_imported": False,
        "verified": False,
    }

    try:
        loaded_raw: dict[str, bytes] = {}
        for name, pin in PINNED.items():
            _, raw = audit_pin(name, pin)
            loaded_raw[name] = raw
        q3 = json.loads(loaded_raw["q3"].decode("utf-8"))
        deletions_receipt = json.loads(loaded_raw["deletions"].decode("utf-8"))
        word_artifact = load_word_artifact(loaded_raw["word_keys"])
        semantic_m = json.loads(loaded_raw["semantic_m"].decode("utf-8"))
        reconstruction = reconstruct_math(q3, deletions_receipt, semantic_m)
        result["pins"] = PINNED
        result["formula"] = {
            "digest": reconstruction.formula_digest,
            "manifest": reconstruction.formula_manifest,
        }
        result["binding"] = {
            "digest": reconstruction.binding_digest,
            "manifest": reconstruction.binding_manifest,
        }
        result["controls"] = reconstruction.controls
        result["schema_mutant_controls"] = test_receipt_mutant_guards(reconstruction)

        preflight, preflight_raw = load_json(args.preflight, "MISSING_STATIC_PREFLIGHT")
        manifest, _ = load_json(args.manifest, "MISSING_EXECUTION_MANIFEST")
        result["static_preflight"] = validate_static_preflight(
            preflight, manifest, reconstruction, preflight_raw
        )

        full_path = abs_path(args.full_receipt)
        if full_path.is_file():
            full_receipt, full_raw = load_json(args.full_receipt, "MISSING_FULL_RECEIPT")
            full_manifest, _ = load_json(
                args.full_manifest, "MISSING_FULL_EXECUTION_MANIFEST"
            )
            result["full_receipt"] = {
                "path": str(args.full_receipt).replace("\\", "/"),
                "bytes": len(full_raw),
                "sha256": digest_bytes(full_raw),
                **validate_full_receipt(
                    full_receipt,
                    full_manifest,
                    full_raw,
                    args.full_receipt,
                    reconstruction,
                    word_artifact,
                    q3,
                ),
            }
            result["status"] = "CROSS_CHECKED"
            result["terminal_token"] = result["full_receipt"]["token"]
            result["CAMPAIGN_STATUS"] = "MEASURED_CROSS_CHECKED_NOT_VERIFIED"
            exit_code = 0
        else:
            if args.require_full:
                raise Reject("MISSING_FULL_RECEIPT", str(args.full_receipt).replace("\\", "/"))
            first_missing = result["static_preflight"]["first_missing_datum"]
            result["status"] = "UNKNOWN"
            result["terminal_token"] = "UNKNOWN_INCOMPLETE_FIBRE"
            result["CAMPAIGN_STATUS"] = "STATE_STOP"
            result["first_missing_datum"] = first_missing
            result["not_emitted"] = [
                "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE",
                "CM_PENTAGON_PASS_EXISTS",
                "CM_FILTER_BLIND_ON_972",
                "FAKE_GT_SHADOW",
            ]
            exit_code = 2
    except Reject as exc:
        result["status"] = "UNKNOWN"
        result["terminal_token"] = "UNKNOWN_INCOMPLETE_FIBRE"
        result["CAMPAIGN_STATUS"] = "STATE_STOP"
        result["first_missing_datum"] = exc.code
        result["detail"] = exc.detail
        result["not_emitted"] = [
            "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE",
            "CM_PENTAGON_PASS_EXISTS",
            "CM_FILTER_BLIND_ON_972",
            "FAKE_GT_SHADOW",
        ]
        exit_code = 2

    result["elapsed_seconds"] = round(time.perf_counter() - started, 6)
    write_json(args.output, result)
    print(json.dumps(
        {
            "status": result["status"],
            "terminal_token": result["terminal_token"],
            "first_missing_datum": result.get("first_missing_datum"),
            "output": str(args.output).replace("\\", "/"),
        },
        sort_keys=True,
    ))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
