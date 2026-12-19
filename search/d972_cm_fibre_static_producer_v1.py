#!/usr/bin/env python3
"""Static producer for the B4_PROPER_CM completeness pre-gate (mail 159e).

This source uses only pinned immutable JSON/byte inputs and Python's standard
library.  It does not import any search-side producer/checker helper.  It
proves the abstract 81-class C_M fibre from the frozen four-deletion/five-
coface table, but deliberately does not claim CLAIM-COVER-1 or a pentagon
outcome: concrete lossless representatives and residuals remain missing.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
from typing import Any, Iterable, Sequence


FRAME = "B4_PROPER_CM"
SCHEMA = "d972-cm-fibre-static-preflight/v1"
OUTPUT = Path("search/certs/d972_cm_fibre_static_preflight_v1_20260823.json")

PINS: dict[str, tuple[Path, int, str, bool]] = {
    "q3": (
        Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json"),
        231570,
        "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72",
        True,
    ),
    "words972": (
        Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json"),
        176474,
        "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
        True,
    ),
    "q3_checker_negative_comparator_only": (
        Path("search/check_d972_b345_q3_chief_v1.py"),
        89082,
        "ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73",
        False,
    ),
    "atype_v3_negative_comparator_only": (
        Path("scratchpad/d972_atype_v3_2_production.py"),
        26386,
        "d70c904a4b7e1a16d381e8f50a607a6b1ed75115e4abd2594192efd009dbeda9",
        False,
    ),
    "atype_v3_cert_negative_comparator_only": (
        Path("search/certs/d972_atype_v3_3_final_20260822.json"),
        6259,
        "d5508cdaddc733d641a6f93b938b9723410cf80d9f13115de9981fe461ad46f3",
        False,
    ),
    "four_deletions": (
        Path("search/certs/d972_b4_marity_reduction_maps_v1.json"),
        1153,
        "6bab29852ec35210abe7bfc46e68c5457abc76653af3778921a71be8256dbfc2",
        True,
    ),
    "phase2b": (
        Path("search/certs/d972_phase2b_nonsplit_v1_20260813.json"),
        15792,
        "648335000ff70f37d357c9c27ec5054cd4366b281c616f0391c4c7580cd4bcb9",
        True,
    ),
    "phase2b_check": (
        Path("search/certs/d972_phase2b_nonsplit_v1_check_20260813.json"),
        1565,
        "90db0fc500eb44bd905059d7a00dfaf4920c8c9890ed151d773141456fd059bb",
        True,
    ),
    "paper_pdf": (
        Path("papers/2008.00066-what-are-gt-shadows.pdf"),
        602485,
        "c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33",
        False,
    ),
}

FORMULA_SHA = "b43284edac5b4dae945bb3b30ac0f177dc47df8724cb32acd6057b26d82a27ef"
TARGET_KEY_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
TUPLE_SHA = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ROWS_SHA = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def canonical_bytes(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest_obj(obj: Any) -> str:
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()


def pin_inputs() -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    manifest: dict[str, dict[str, Any]] = {}
    loaded: dict[str, Any] = {}
    for label, (path, expected_bytes, expected_sha, parse_json) in PINS.items():
        raw = path.read_bytes()
        actual_sha = hashlib.sha256(raw).hexdigest()
        require(len(raw) == expected_bytes, f"byte drift: {label}")
        require(actual_sha == expected_sha, f"SHA drift: {label}")
        manifest[label] = {
            "path": path.as_posix(),
            "bytes": len(raw),
            "sha256": actual_sha,
            "semantic_use": "input" if parse_json else "pinned_not_executed",
        }
        if parse_json:
            loaded[label] = json.loads(raw)
    return manifest, loaded


Perm = tuple[int, ...]


def identity(n: int) -> Perm:
    return tuple(range(1, n + 1))


def mul(left: Perm, right: Perm) -> Perm:
    """GAP right-action product: i^(left*right)=(i^left)^right."""
    require(len(left) == len(right), "permutation degree mismatch")
    return tuple(right[left[i] - 1] for i in range(len(left)))


def inverse(p: Perm) -> Perm:
    out = [0] * len(p)
    for i, value in enumerate(p, 1):
        out[value - 1] = i
    return tuple(out)


def power(p: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return power(inverse(p), -exponent)
    out = identity(len(p))
    base = p
    while exponent:
        if exponent & 1:
            out = mul(out, base)
        base = mul(base, base)
        exponent >>= 1
    return out


def perm_order(p: Perm) -> int:
    seen = [False] * len(p)
    result = 1
    for start in range(len(p)):
        if seen[start]:
            continue
        cur = start
        length = 0
        while not seen[cur]:
            seen[cur] = True
            length += 1
            cur = p[cur] - 1
        result = math.lcm(result, length)
    return result


def eval_perm_word(word: Sequence[int], marks: Sequence[Perm]) -> Perm:
    out = identity(len(marks[0]))
    for letter in word:
        require(letter != 0 and abs(letter) <= len(marks), "invalid marked word")
        value = marks[abs(letter) - 1]
        out = mul(out, value if letter > 0 else inverse(value))
    return out


def restrict_block(p: Perm, offset: int, size: int) -> Perm:
    row = tuple(p[offset + i] - offset for i in range(size))
    require(sorted(row) == list(range(1, size + 1)), "non-closing block")
    return row


def reduce_word(word: Iterable[int]) -> list[int]:
    out: list[int] = []
    for letter in word:
        require(isinstance(letter, int) and letter != 0, "invalid free word")
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def inverse_word(word: Sequence[int]) -> list[int]:
    return reduce_word(-letter for letter in reversed(word))


def eval_free_word(word: Sequence[int], images: Sequence[Sequence[int]]) -> list[int]:
    out: list[int] = []
    for letter in word:
        require(letter != 0 and abs(letter) <= len(images), "free map index")
        image = list(images[abs(letter) - 1])
        out = reduce_word(out + (image if letter > 0 else inverse_word(image)))
    return out


def compose_maps(first: Sequence[Sequence[int]], second: Sequence[Sequence[int]]) -> list[list[int]]:
    return [eval_free_word(word, second) for word in first]


def exponent_sums(word: Sequence[int]) -> tuple[int, int]:
    return (
        sum(letter == 1 for letter in word) - sum(letter == -1 for letter in word),
        sum(letter == 2 for letter in word) - sum(letter == -2 for letter in word),
    )


def rank_mod2(rows: Sequence[Sequence[int]]) -> int:
    work = [[value & 1 for value in row] for row in rows]
    rank = 0
    for col in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][col]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for i in range(len(work)):
            if i != rank and work[i][col]:
                work[i] = [a ^ b for a, b in zip(work[i], work[rank])]
        rank += 1
    return rank


def dihedral_reflection_vector(mark: Perm) -> list[int]:
    require(len(mark) == 27, "G9 degree")
    n = 9
    r = tuple(list(range(2, n + 1)) + [1])
    s = tuple(((n - i) % n) + 1 for i in range(n))
    rotations = {power(r, k) for k in range(n)}
    reflections = {mul(s, power(r, k)) for k in range(n)}
    result: list[int] = []
    for block in range(3):
        value = restrict_block(mark, block * n, n)
        if value in rotations:
            result.append(0)
        elif value in reflections:
            result.append(1)
        else:
            raise ValueError("marked G9 block is not dihedral")
    return result


def main() -> None:
    pins, loaded = pin_inputs()
    q3 = loaded["q3"]
    words = loaded["words972"]
    maps = loaded["four_deletions"]
    phase2b = loaded["phase2b"]
    phase2b_check = loaded["phase2b_check"]

    require(q3["schema"] == "d972-b345-q-chief/v1", "q3 schema")
    require(q3["formula_sha256"] == FORMULA_SHA, "formula pin")
    require(digest_obj(q3["formulas"]) == FORMULA_SHA, "formula canonical digest")
    require(words["schema"] == "d972-b4-word-key-artifact/v1" and words["count"] == 972, "972 schema")
    require(words["source_target_key_digest"] == TARGET_KEY_SHA, "target-key digest")
    require(words["frozen_tuple_sha256"] == TUPLE_SHA, "tuple digest")
    require(words["canonical_bytes_sha256"] == ROWS_SHA, "row digest")
    require(maps["schema"] == "d972-b4-marity-reduction-maps/v1", "map schema")
    require(maps["status"] == "PROVED_BY_CANONICAL_STRAND_FORGETTING", "map status")
    require(phase2b["schema"] == "d972_phase2b_nonsplit/v1", "phase2b schema")
    require(phase2b_check["schema"] == "d972_phase2b_nonsplit_check/v1", "phase2b checker schema")
    require(phase2b_check["all_checks_true"] is True, "phase2b checker status")

    formulas = q3["formulas"]
    q0xy = [tuple(row) for row in q3["coarse_models"]["Q0"]["marked_permutations"]]
    q4marks = [tuple(row) for row in q3["coarse_models"]["Q4"]["marked_permutations"]]
    require(len(q0xy) == 2 and len(q4marks) == 6, "mark width")
    q0pb3 = [q0xy[0], inverse(mul(q0xy[1], q0xy[0])), q0xy[1]]
    for relator in formulas["presentations"]["PB3"]["relations"]:
        require(eval_perm_word(relator, q0pb3) == identity(36), "PB3/M relator")
    for relator in formulas["presentations"]["PB4"]["relations"]:
        require(eval_perm_word(relator, q4marks) == identity(144), "PB4/Q4 relator")

    deletion_rows: list[dict[str, Any]] = []
    for strand, deletion in enumerate(formulas["deletions_4_3"], 1):
        for generator, word in enumerate(deletion, 1):
            expected = eval_perm_word(word, q0pb3)
            expected_p = restrict_block(expected, 0, 9)
            expected_g = restrict_block(expected, 9, 27)
            actual_p = restrict_block(q4marks[generator - 1], 9 * (strand - 1), 9)
            actual_g = restrict_block(q4marks[generator - 1], 36 + 27 * (strand - 1), 27)
            require(expected_p == actual_p and expected_g == actual_g, "joint deletion block")
            deletion_rows.append(
                {
                    "strand": strand,
                    "generator": generator,
                    "P_block_sha256": digest_obj(actual_p),
                    "G9_block_sha256": digest_obj(actual_g),
                }
            )
    require(len(deletion_rows) == 24, "deletion block coverage")
    binding_sha = digest_obj(
        {
            "convention": formulas["convention"],
            "deletions_4_3": formulas["deletions_4_3"],
            "Q0_marked": q3["coarse_models"]["Q0"]["marked_permutations"],
            "Q4_marked": q3["coarse_models"]["Q4"]["marked_permutations"],
            "replay": deletion_rows,
        }
    )

    cm_ord = perm_order(q4marks[0])
    m_ord = perm_order(q0xy[0])
    require(cm_ord == 18 and m_ord == 18, "measured ordinary indices")

    # Freeze the full 4x5 composite table on F2.  In PB3/M, c=1 and hence
    # a13=(a23*a12)^-1=a12^-1*a23^-1 under the pinned right-action order.
    pb3_to_f2 = [[1], [-1, -2], [2]]
    table: list[dict[str, Any]] = []
    identity_count = 0
    degenerate_count = 0
    nonzero_functionals: set[tuple[int, int]] = set()
    for strand, deletion in enumerate(formulas["deletions_4_3"], 1):
        for slot, coface in enumerate(formulas["cofaces_3_4"]):
            composite = compose_maps(coface, deletion)
            x_image = eval_free_word(composite[0], pb3_to_f2)
            y_image = eval_free_word(composite[2], pb3_to_f2)
            x_eps, y_eps = exponent_sums(x_image), exponent_sums(y_image)
            if x_image == [1] and y_image == [2]:
                kind = "IDENTITY_M_CONDITION"
                identity_count += 1
            else:
                kind = "CYCLIC_OR_ZERO_EXPONENT_CONDITION"
                degenerate_count += 1
                for eps in (x_eps, y_eps):
                    require(eps in {(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)}, "non-cyclic row")
                    if eps != (0, 0):
                        nonzero_functionals.add(eps)
            table.append(
                {
                    "strand": strand,
                    "coface_slot": slot,
                    "PB3_generator_images": composite,
                    "F2_x_image": x_image,
                    "F2_y_image": y_image,
                    "epsilon_x_image": list(x_eps),
                    "epsilon_y_image": list(y_eps),
                    "kind": kind,
                }
            )
    require(len(table) == 20 and identity_count == 8 and degenerate_count == 12, "8+12 table split")
    require(nonzero_functionals == {(1, 0), (-1, 0), (0, 1), (0, -1)}, "exponent functional coverage")

    g9marks = [tuple(row) for row in q3["coarse_models"]["G9"]["marked_permutations"]]
    parity_vectors = [dihedral_reflection_vector(mark) for mark in g9marks]
    require(parity_vectors == [[0, 1, 1], [1, 0, 1]], "G9 marked parity vectors")
    require(rank_mod2(parity_vectors) == 2, "independent C2 abelianizations")
    q0_ab = q3["short_common_quotient_gate"]["Q0"]
    require(q0_ab["abelianization_order"] == 4, "Q0 abelianization order")

    # Abstract fibre roster.  The proof recorded below identifies M_F/K_F
    # with 2Z^2/18Z^2; (a,b) in {0,...,8}^2 records (2a,2b) modulo 18.
    abstract_classes = [
        {"class_id": 9 * a + b + 1, "a": a, "b": b, "epsilon_mod_18": [2 * a, 2 * b]}
        for a in range(9)
        for b in range(9)
    ]
    require(len(abstract_classes) == 81, "abstract fibre count")

    rows = words["rows"]
    require(len(rows) == 972, "972 rows")
    key_encodings = [canonical_bytes(row[1]) for row in rows]
    require(len(set(key_encodings)) == 972, "972 key uniqueness")
    row_inventory = []
    candidate_ids = []
    for row_id, row in enumerate(rows, 1):
        require(len(row) == 3 and isinstance(row[0], int) and 0 <= row[0] < 18, "row shape")
        ids = [f"r{row_id:04d}-c{entry['class_id']:02d}" for entry in abstract_classes]
        candidate_ids.extend(ids)
        row_inventory.append(
            {
                "row_id": row_id,
                "M_m_class": row[0],
                "unique_C_M_m1_class": row[0],
                "key_sha256": digest_obj(row[1]),
                "source_word_sha256": digest_obj(row[2]),
                "abstract_fibre_size": 81,
                "abstract_candidate_id_digest": digest_obj(ids),
            }
        )
    require(len(candidate_ids) == 972 * 81 and len(set(candidate_ids)) == 972 * 81, "abstract candidate coverage")

    receipt: dict[str, Any] = {
        "schema": SCHEMA,
        "FRAME": FRAME,
        "DIR": "NECESSARY_FILTER_ONLY",
        "status": "UNKNOWN",
        "reason": "UNKNOWN_INCOMPLETE_FIBRE",
        "first_missing_datum": "CONCRETE_LOSSLESS_F2_WORD_SECTION_FOR_ALL_81_C9_SQUARED_CLASSES",
        "pins": pins,
        "quotient_binding": {
            "relative_claim": "the six Q4 marks are exactly the image of the four canonical deletions into the pinned PB3/M model; therefore the marked-map kernel is C_M=intersection_i d_i^-1(M)",
            "PB3_relators_replayed": len(formulas["presentations"]["PB3"]["relations"]),
            "PB4_relators_replayed": len(formulas["presentations"]["PB4"]["relations"]),
            "marked_deletion_blocks_replayed": len(deletion_rows),
            "binding_sha256": binding_sha,
            "closed_relative_to_pinned_M": True,
        },
        "ordinary_classes": {
            "C_M_ord": cm_ord,
            "M_ord": m_ord,
            "assumed_18": False,
            "all_C_M_m1_classes": list(range(18)),
            "reduction": [[value, value] for value in range(18)],
            "source_m1_classes_per_target": 1,
        },
        "twenty_composite_receipt": {
            "definition": "K_F=((C_M)_PB3 intersect F2)=intersection over 4 deletions and 5 cofaces",
            "row_count": len(table),
            "identity_rows": identity_count,
            "cyclic_or_zero_rows": degenerate_count,
            "table_sha256": digest_obj(table),
            "table": table,
            "deduction": "K_F=M_F intersect epsilon^-1(18 Z^2)",
        },
        "abelianization_receipt": {
            "G9_reflection_parity_vectors": parity_vectors,
            "rank_over_F2": 2,
            "pinned_Q0_abelianization_order": 4,
            "deduction": "Q0_ab=C2^2 and q(x),q(y) are its marked basis",
            "epsilon_M_F": "2 Z^2",
            "surjectivity_argument": "if epsilon(w) is even then q(w) lies in Q0'; since q([F2,F2])=Q0', multiply w by a zero-exponent commutator preimage to enter M_F without changing epsilon",
        },
        "abstract_fibre_theorem": {
            "statement": "M_F/K_F is isomorphic via epsilon to (2Z/18Z)^2=C9^2",
            "order": 81,
            "old_27_assumed_complete": False,
            "class_parameterization": abstract_classes,
            "class_parameterization_sha256": digest_obj(abstract_classes),
            "representative_independence_abstract": True,
            "representative_independence_reason": "K_F is the intersection of all five coface preimages of C_M, so every coface value and the ordered pentagon residual factor through F2/K_F",
            "concrete_lossless_words_present": False,
        },
        "coverage_inventory": {
            "row_count": len(row_inventory),
            "abstract_candidates_per_row": 81,
            "abstract_candidate_total": len(candidate_ids),
            "frozen_target_key_digest": TARGET_KEY_SHA,
            "frozen_tuple_sha256": TUPLE_SHA,
            "frozen_canonical_rows_sha256": ROWS_SHA,
            "row_inventory_sha256": digest_obj(row_inventory),
            "abstract_candidate_roster_sha256": digest_obj(candidate_ids),
            "CLAIM_COVER_1": False,
            "why_not_CLAIM_COVER_1": "candidate word digests and pentagon residual digests are absent",
        },
        "pentagon": {
            "executed": False,
            "formula": "paper (2.20) ordered five-coface defect",
            "formula_manifest_sha256": FORMULA_SHA,
            "positive_and_destructive_controls_executed": False,
            "TYPED_FIBER_ALLPASS_143_comparator_executed": False,
        },
        "tokens": {
            "emitted": "UNKNOWN",
            "not_emitted": [
                "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE",
                "CM_PENTAGON_PASS_EXISTS",
                "CM_FILTER_BLIND_ON_972",
                "FAKE_GT_SHADOW",
            ],
        },
        "next_stage": {
            "producer": "search/d972_cm_fibre_completeness_producer_v1.g",
            "command": ".\\gap.ps1 search\\d972_cm_fibre_completeness_producer_v1.g",
            "required_output": "search/certs/d972_cm_fibre_completeness_producer_v1_20260823.json",
            "required_extension": "materialize a lossless word for every abstract class before evaluating all 972*81 candidates; no early stop",
        },
    }
    OUTPUT.write_bytes(canonical_bytes(receipt) + b"\n")
    print(
        f"CM159E_STATIC_FINAL FRAME={FRAME} status=UNKNOWN "
        f"C_M_ord={cm_ord} fibre_order=81 abstract_candidates={len(candidate_ids)} "
        f"output={OUTPUT.as_posix()}"
    )


if __name__ == "__main__":
    main()
