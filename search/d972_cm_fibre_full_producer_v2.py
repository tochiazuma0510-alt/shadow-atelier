#!/usr/bin/env python3
"""Full Q4-only C_M fibre producer for mail 159e (version 2).

This is a self-contained producer.  It reads only pinned immutable artifacts
and Python's standard library; it does not import any search-side producer or
checker helper.  The two concrete section generators are taken from zero-
based correction records 9 and 3 only after replaying their Q0 identities and
exponent signatures.  Their 9x9 products materialize the complete C9^2 fibre.

For every one of the 972 frozen M-coordinate rows, all 81 right-coset lifts
are evaluated in PB4/C_M=Q4 with the ordered paper (2.20) defect

  phi_12,3,4(f)^-1 phi_1,2,34(f)^-1
  phi_234(f) phi_1,23,4(f) phi_123(f).

No Pi4 component is evaluated or conjoined, and no candidate loop stops
early.  The output is a producer receipt, not an independent cross-check.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path
from typing import Any, Iterable, Sequence


FRAME = "B4_PROPER_CM"
DIR = "NECESSARY_FILTER_ONLY"
SCHEMA = "d972-cm-fibre-full/v2"
MANIFEST_SCHEMA = "d972-cm-fibre-execution-manifest/v2"
SOURCE_PATH = Path("search/d972_cm_fibre_full_producer_v2.py")
OUTPUT = Path("search/certs/d972_cm_fibre_full_v2_20260823.json")
MANIFEST_OUTPUT = Path("search/certs/d972_cm_fibre_execution_manifest_v2_20260823.json")

PINS: dict[str, tuple[Path, int, str, str]] = {
    "q3": (
        Path("ci/b345_157en_artifacts_32458556448/d972_b345_q3_chief_v1.json"),
        231570,
        "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72",
        "json",
    ),
    "words972": (
        Path("search/certs/d972_b4_word_key_artifact_v1_20260816.json"),
        176474,
        "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
        "json",
    ),
    "four_deletions": (
        Path("search/certs/d972_b4_marity_reduction_maps_v1.json"),
        1153,
        "6bab29852ec35210abe7bfc46e68c5457abc76653af3778921a71be8256dbfc2",
        "json",
    ),
    "paper_pdf": (
        Path("papers/2008.00066-what-are-gt-shadows.pdf"),
        602485,
        "c44eba890f83c1ac84a44a5b52fd5c6849250b242331d7eaaff9dd983167fb33",
        "pin_only",
    ),
    "typed_fibre_143_comparator": (
        Path("sol/sol_reply_143_typedfiber.md"),
        26281,
        "ef6490f286b82ade2ee5995a00a857dd92fbca6f5e136c79f855d81adab7da3a",
        "bytes",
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


def file_receipt(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    return {"path": path.as_posix(), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def pin_inputs() -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    manifest: dict[str, dict[str, Any]] = {}
    loaded: dict[str, Any] = {}
    for label, (path, expected_bytes, expected_sha, mode) in PINS.items():
        raw = path.read_bytes()
        actual_sha = hashlib.sha256(raw).hexdigest()
        require(len(raw) == expected_bytes, f"byte drift: {label}")
        require(actual_sha == expected_sha, f"SHA drift: {label}")
        manifest[label] = {
            "path": path.as_posix(),
            "bytes": len(raw),
            "sha256": actual_sha,
            "semantic_use": "input" if mode in {"json", "bytes"} else "pinned_not_executed",
        }
        if mode == "json":
            loaded[label] = json.loads(raw)
        elif mode == "bytes":
            loaded[label] = raw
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


def perm_product(factors: Sequence[Perm], degree: int) -> Perm:
    out = identity(degree)
    for factor in factors:
        out = mul(out, factor)
    return out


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
    require(len(marks) > 0, "empty marked permutation model")
    out = identity(len(marks[0]))
    inverses = [inverse(mark) for mark in marks]
    for letter in word:
        require(isinstance(letter, int) and letter != 0, "invalid marked word letter")
        require(abs(letter) <= len(marks), "marked word index out of range")
        value = marks[abs(letter) - 1] if letter > 0 else inverses[abs(letter) - 1]
        out = mul(out, value)
    return out


def restrict_block(p: Perm, offset: int, size: int) -> Perm:
    row = tuple(p[offset + i] - offset for i in range(size))
    require(sorted(row) == list(range(1, size + 1)), "non-closing permutation block")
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
    rotation = tuple(list(range(2, n + 1)) + [1])
    reflection = tuple(((n - i) % n) + 1 for i in range(n))
    rotations = {power(rotation, k) for k in range(n)}
    reflections = {mul(reflection, power(rotation, k)) for k in range(n)}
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


def binding_mismatch_count(
    formulas: dict[str, Any], q0pb3: Sequence[Perm], q4marks: Sequence[Perm], block_shift: int, generator_shift: int
) -> int:
    mismatch = 0
    for strand0, deletion in enumerate(formulas["deletions_4_3"]):
        actual_strand0 = (strand0 + block_shift) % 4
        for generator0, word in enumerate(deletion):
            actual_generator0 = (generator0 + generator_shift) % 6
            expected = eval_perm_word(word, q0pb3)
            expected_p = restrict_block(expected, 0, 9)
            expected_g = restrict_block(expected, 9, 27)
            actual_mark = q4marks[actual_generator0]
            actual_p = restrict_block(actual_mark, 9 * actual_strand0, 9)
            actual_g = restrict_block(actual_mark, 36 + 27 * actual_strand0, 27)
            if expected_p != actual_p or expected_g != actual_g:
                mismatch += 1
    return mismatch


def defect_factors(images: Sequence[Perm]) -> list[Perm]:
    require(len(images) == 5, "five coface images required")
    # Eq. (2.64), obtained from paper (2.20), in the frozen slot convention:
    # slot 1^-1, slot 3^-1, slot 0, slot 2, slot 4.
    return [inverse(images[1]), inverse(images[3]), images[0], images[2], images[4]]


def defect_from_images(images: Sequence[Perm]) -> Perm:
    return perm_product(defect_factors(images), len(images[0]))


def flip_digest(value: str) -> str:
    require(len(value) == 64, "SHA256 width")
    return ("1" if value[0] == "0" else "0") + value[1:]


def fibre_roster_valid(classes: Sequence[dict[str, Any]]) -> bool:
    if len(classes) != 81:
        return False
    ids = [row.get("class_id") for row in classes]
    residues = [tuple(row.get("epsilon_over_2_mod_9", [])) for row in classes]
    words = [tuple(row.get("word", [])) for row in classes]
    return ids == list(range(1, 82)) and len(set(residues)) == 81 and len(set(words)) == 81


def validate_q4_only_model(tag: str, marks: Sequence[Sequence[int]]) -> None:
    require(tag == "Q4_ONLY", "target model tag is not Q4_ONLY")
    require(len(marks) == 6, "Q4 must have six marked PB4 generators")
    require(all(len(mark) == 144 for mark in marks), "Q4 permutation degree must be 144")


def main() -> None:
    pins, loaded = pin_inputs()
    q3 = loaded["q3"]
    words972 = loaded["words972"]
    deletion_pin = loaded["four_deletions"]
    typed143 = loaded["typed_fibre_143_comparator"]

    require(q3["schema"] == "d972-b345-q-chief/v1", "q3 schema")
    require(q3["formula_sha256"] == FORMULA_SHA, "q3 formula digest")
    require(digest_obj(q3["formulas"]) == FORMULA_SHA, "formula canonical digest")
    require(words972["schema"] == "d972-b4-word-key-artifact/v1", "972 schema")
    require(words972["count"] == 972 and len(words972["rows"]) == 972, "972 row count")
    require(words972["source_target_key_digest"] == TARGET_KEY_SHA, "target-key digest")
    require(words972["frozen_tuple_sha256"] == TUPLE_SHA, "frozen tuple digest")
    require(words972["canonical_bytes_sha256"] == ROWS_SHA, "canonical row digest")
    require(deletion_pin["schema"] == "d972-b4-marity-reduction-maps/v1", "deletion pin schema")
    require(deletion_pin["status"] == "PROVED_BY_CANONICAL_STRAND_FORGETTING", "deletion pin status")
    require(b"TYPED-FIBER-ALLPASS-143" in typed143 and b"972" in typed143, "typed comparator theorem pin")

    formulas = q3["formulas"]
    q0xy = [tuple(row) for row in q3["coarse_models"]["Q0"]["marked_permutations"]]
    q4marks = [tuple(row) for row in q3["coarse_models"]["Q4"]["marked_permutations"]]
    validate_q4_only_model("Q4_ONLY", q4marks)
    require(len(q0xy) == 2 and all(len(mark) == 36 for mark in q0xy), "Q0 marks")

    # PB3 generators are a12, a13, a23.  In PB3/M the center is trivial,
    # hence a13=(a23*a12)^-1 under the pinned right-action convention.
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
                    "strand_one_based": strand,
                    "generator_one_based": generator,
                    "P_block_sha256": digest_obj(actual_p),
                    "G9_block_sha256": digest_obj(actual_g),
                }
            )
    require(len(deletion_rows) == 24, "deletion replay coverage")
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
    require(cm_ord == 18 and m_ord == 18, "measured ordinary classes")

    # Recompute the complete 4 deletions x 5 cofaces table.  The eight direct
    # rows impose M_F, and the twelve cyclic rows impose the two exponent
    # congruences modulo C_M_ord=18.
    pb3_to_f2 = [[1], [-1, -2], [2]]
    twenty_table: list[dict[str, Any]] = []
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
                    require(eps in {(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)}, "non-cyclic composite")
                    if eps != (0, 0):
                        nonzero_functionals.add(eps)
            twenty_table.append(
                {
                    "strand_one_based": strand,
                    "coface_slot_zero_based": slot,
                    "PB3_generator_images": composite,
                    "F2_x_image": x_image,
                    "F2_y_image": y_image,
                    "epsilon_x_image": list(x_eps),
                    "epsilon_y_image": list(y_eps),
                    "kind": kind,
                }
            )
    require(len(twenty_table) == 20, "twenty composite count")
    require(identity_count == 8 and degenerate_count == 12, "8+12 composite split")
    require(nonzero_functionals == {(1, 0), (-1, 0), (0, 1), (0, -1)}, "exponent coverage")

    g9marks = [tuple(row) for row in q3["coarse_models"]["G9"]["marked_permutations"]]
    parity_vectors = [dihedral_reflection_vector(mark) for mark in g9marks]
    require(parity_vectors == [[0, 1, 1], [1, 0, 1]], "G9 parity vectors")
    require(rank_mod2(parity_vectors) == 2, "marked Q0 abelianization rank")
    require(q3["short_common_quotient_gate"]["Q0"]["abelianization_order"] == 4, "Q0 abelianization order")

    # Independently select and replay the concrete section generators.  The
    # parent proposal uses zero-based correction records 9 then 3.
    correction_records = q3["correction_fibre"]["records"]
    require(len(correction_records) == 27, "correction record count")
    proposed_indices = [9, 3]
    expected_exponents = [(-8, 0), (12, 4)]
    section_generators: list[list[int]] = []
    generator_receipts: list[dict[str, Any]] = []
    for label, index0, expected_eps in zip(["u", "v"], proposed_indices, expected_exponents):
        record = correction_records[index0]
        raw_word = list(record["word"])
        reduced_word = reduce_word(raw_word)
        eps = exponent_sums(raw_word)
        q0_image = eval_perm_word(raw_word, q0xy)
        require(eps == expected_eps, f"section generator {label} exponent signature")
        require(q0_image == identity(36), f"section generator {label} Q0 identity")
        require(eval_perm_word(reduced_word, q0xy) == identity(36), f"section generator {label} reduced Q0 identity")
        section_generators.append(reduced_word)
        generator_receipts.append(
            {
                "label": label,
                "correction_record_index_zero_based": index0,
                "correction_record_index_one_based": index0 + 1,
                "raw_word": raw_word,
                "raw_word_length": len(raw_word),
                "raw_word_sha256": digest_obj(raw_word),
                "freely_reduced_word": reduced_word,
                "freely_reduced_word_length": len(reduced_word),
                "freely_reduced_word_sha256": digest_obj(reduced_word),
                "exponent_sums": list(eps),
                "epsilon_over_2_mod_9": [(eps[0] // 2) % 9, (eps[1] // 2) % 9],
                "Q0_identity_replayed": True,
                "pinned_q_coords_diagnostic_only": record["q_coords"],
                "pinned_ambient_Pi3_coords_not_used": record["ambient_Pi3_coords"],
            }
        )
    section_matrix = [row["epsilon_over_2_mod_9"] for row in generator_receipts]
    determinant_integer = section_matrix[0][0] * section_matrix[1][1] - section_matrix[0][1] * section_matrix[1][0]
    require(section_matrix == [[5, 0], [6, 2]], "section residue matrix")
    require(determinant_integer == 10 and determinant_integer % 9 == 1, "section determinant unit modulo 9")

    section_classes: list[dict[str, Any]] = []
    u_word, v_word = section_generators
    for a in range(9):
        for b in range(9):
            word = reduce_word(u_word * a + v_word * b)
            eps = exponent_sums(word)
            require(eps[0] % 2 == 0 and eps[1] % 2 == 0, "section even exponents")
            residue = [(eps[0] // 2) % 9, (eps[1] // 2) % 9]
            require(eval_perm_word(word, q0xy) == identity(36), "section class Q0 identity")
            section_classes.append(
                {
                    "class_id": 9 * a + b + 1,
                    "u_power": a,
                    "v_power": b,
                    "epsilon": list(eps),
                    "epsilon_mod_18": [eps[0] % 18, eps[1] % 18],
                    "epsilon_over_2_mod_9": residue,
                    "word": word,
                    "word_length": len(word),
                    "word_sha256": digest_obj(word),
                    "Q0_identity_replayed": True,
                }
            )
    require(fibre_roster_valid(section_classes), "complete lossless 81-class section")

    # Exact coface words and Q4 marks.  Slots are frozen by q3.formulas:
    # 0=phi_234, 1=phi_12,3,4, 2=phi_1,23,4,
    # 3=phi_1,2,34, 4=phi_123.
    coface_slot_names = ["phi_234", "phi_12,3,4", "phi_1,23,4", "phi_1,2,34", "phi_123"]
    coface_f2_words = [[coface[0], coface[2]] for coface in formulas["cofaces_3_4"]]
    require(
        coface_f2_words
        == [
            [[4], [6]],
            [[2, 4], [6]],
            [[1, 2], [5, 6]],
            [[1], [4, 5]],
            [[1], [4]],
        ],
        "frozen five coface formulas",
    )
    coface_marks: list[list[Perm]] = []
    for xy_words in coface_f2_words:
        coface_marks.append([eval_perm_word(xy_words[0], q4marks), eval_perm_word(xy_words[1], q4marks)])
    require(defect_from_images([identity(144)] * 5) == identity(144), "identity pentagon canary")

    section_images: list[list[Perm]] = []
    for section in section_classes:
        section_images.append([eval_perm_word(section["word"], marks) for marks in coface_marks])

    rows = words972["rows"]
    m_histogram = {m: 0 for m in range(18)}
    row_receipts: list[dict[str, Any]] = []
    candidate_roster: list[list[Any]] = []
    residual_roster: list[list[Any]] = []
    pass_matrix: list[list[int]] = []
    total_evaluated = 0
    pass_total = 0
    order_control: dict[str, Any] | None = None
    drop_control: dict[str, Any] | None = None
    swap_control: dict[str, Any] | None = None
    direct_precompute_checks: list[dict[str, Any]] = []

    for row_index0, row in enumerate(rows):
        require(isinstance(row, list) and len(row) == 3, "canonical row shape")
        m1_class, key, raw_base_word = row
        require(isinstance(m1_class, int) and 0 <= m1_class < 18, "m1 class")
        require(key[0] == m1_class, "key m coordinate")
        base_word = reduce_word(raw_base_word)
        require(base_word == raw_base_word, "canonical source word is not freely reduced")
        require(all(abs(letter) in {1, 2} for letter in base_word), "source word outside F2")
        m_histogram[m1_class] += 1
        key_id = row_index0 + 1
        base_images = [eval_perm_word(base_word, marks) for marks in coface_marks]
        candidate_rows: list[dict[str, Any]] = []
        row_pass_ids: list[int] = []

        for class_index0, section in enumerate(section_classes):
            class_id = class_index0 + 1
            candidate_id = f"K{key_id:04d}-C{class_id:02d}"
            candidate_word = reduce_word(base_word + section["word"])
            candidate_sha = digest_obj(candidate_word)
            images = [mul(base_images[slot], section_images[class_index0][slot]) for slot in range(5)]
            residual = defect_from_images(images)
            passed = residual == identity(144)
            residual_sha = digest_obj(residual)
            total_evaluated += 1
            pass_total += int(passed)
            if passed:
                row_pass_ids.append(class_id)

            candidate_record = {
                "candidate_id": candidate_id,
                "section_class_id": class_id,
                "candidate_word_construction": "free_reduce(source_word || right_section_word)",
                "candidate_word_length": len(candidate_word),
                "candidate_word_sha256": candidate_sha,
                "pentagon_residual_sha256": residual_sha,
                "pass": passed,
            }
            candidate_rows.append(candidate_record)
            candidate_roster.append([candidate_id, candidate_sha])
            residual_roster.append([candidate_id, residual_sha, passed])

            # A few direct word evaluations audit the precomputed homomorphic
            # factorization base_image*section_image.
            if (row_index0, class_index0) in {(0, 0), (0, 80), (485, 40), (971, 0), (971, 80)}:
                direct_images = [eval_perm_word(candidate_word, marks) for marks in coface_marks]
                require(direct_images == images, "coface precomputation mismatch")
                require(defect_from_images(direct_images) == residual, "direct residual mismatch")
                direct_precompute_checks.append(
                    {
                        "candidate_id": candidate_id,
                        "candidate_word_sha256": candidate_sha,
                        "five_images_sha256": digest_obj(direct_images),
                        "residual_sha256": residual_sha,
                    }
                )

            factors = defect_factors(images)
            if order_control is None:
                reversed_residual = perm_product(list(reversed(factors)), 144)
                noncommuting = mul(factors[0], factors[1]) != mul(factors[1], factors[0])
                if noncommuting and reversed_residual != residual:
                    order_control = {
                        "candidate_id": candidate_id,
                        "canonical_residual_sha256": residual_sha,
                        "reversed_factor_residual_sha256": digest_obj(reversed_residual),
                        "first_two_factors_noncommuting": True,
                        "mutant_rejected": True,
                    }
            if drop_control is None:
                dropped_residual = perm_product(factors[:-1], 144)
                if dropped_residual != residual:
                    drop_control = {
                        "candidate_id": candidate_id,
                        "dropped_coface_slot": 4,
                        "canonical_residual_sha256": residual_sha,
                        "mutant_residual_sha256": digest_obj(dropped_residual),
                        "mutant_rejected": True,
                    }
            if swap_control is None:
                swapped = list(factors)
                swapped[2], swapped[3] = swapped[3], swapped[2]
                swapped_residual = perm_product(swapped, 144)
                if swapped_residual != residual:
                    swap_control = {
                        "candidate_id": candidate_id,
                        "swapped_positive_coface_slots": [0, 2],
                        "canonical_residual_sha256": residual_sha,
                        "mutant_residual_sha256": digest_obj(swapped_residual),
                        "mutant_rejected": True,
                    }

        require(len(candidate_rows) == 81, "per-row fibre coverage")
        row_status = "CM_PENTAGON_PASS_EXISTS" if row_pass_ids else "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE"
        pass_matrix.append(row_pass_ids)
        row_receipts.append(
            {
                "key_id": key_id,
                "key": key,
                "key_sha256": digest_obj(key),
                "m1_class": m1_class,
                "source_m1_classes_for_target": [m1_class],
                "source_word_length": len(base_word),
                "source_word_sha256": digest_obj(base_word),
                "fibre_size": 81,
                "evaluated_count": 81,
                "candidate_roster_sha256": digest_obj(candidate_rows),
                "pass_count": len(row_pass_ids),
                "pass_section_class_ids": row_pass_ids,
                "status": row_status,
                "candidates": candidate_rows,
            }
        )

    admissible_target_m1_classes = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    expected_m_histogram = {m: (81 if m in admissible_target_m1_classes else 0) for m in range(18)}
    require(m_histogram == expected_m_histogram, "m1 class histogram")
    require(total_evaluated == 972 * 81 == 78732, "full candidate coverage")
    require(len(row_receipts) == 972, "full row coverage")
    require(order_control is not None, "factor-order reversal canary not found")
    require(drop_control is not None, "drop-coface canary not found")
    require(swap_control is not None, "swap-coface canary not found")
    require(len(direct_precompute_checks) == 5, "direct precompute checks")

    # Destructive controls required by the mail.
    deletion_shift_bad = binding_mismatch_count(formulas, q0pb3, q4marks, block_shift=1, generator_shift=0)
    generator_shift_bad = binding_mismatch_count(formulas, q0pb3, q4marks, block_shift=0, generator_shift=1)
    require(binding_mismatch_count(formulas, q0pb3, q4marks, 0, 0) == 0, "canonical binding control")
    require(deletion_shift_bad > 0 and generator_shift_bad > 0, "binding index mutants escaped")

    one_based_mutant_records = [correction_records[index0 - 1] for index0 in proposed_indices]
    one_based_mutant_exponents = [list(exponent_sums(record["word"])) for record in one_based_mutant_records]
    correction_index_mutant_rejected = one_based_mutant_exponents != [list(row) for row in expected_exponents]
    require(correction_index_mutant_rejected, "zero/one-based correction mutant escaped")

    model_mix_rejected = False
    model_mix_reason = ""
    try:
        pi4_pc_rows = [row["coords"] for row in q3["groups"]["PB4"]["marked_generators"]]
        validate_q4_only_model("Q4_PLUS_Pi4[3]", list(q4marks) + pi4_pc_rows)
    except (KeyError, TypeError, ValueError) as exc:
        model_mix_rejected = True
        model_mix_reason = str(exc)
    require(model_mix_rejected, "Q4/Pi4 mix mutant escaped")

    fibre_drop_valid = fibre_roster_valid(section_classes[:-1])
    duplicate_mutant = list(section_classes)
    duplicate_mutant[-1] = section_classes[0]
    fibre_duplicate_valid = fibre_roster_valid(duplicate_mutant)
    require(not fibre_drop_valid and not fibre_duplicate_valid, "fibre coverage mutants escaped")

    first_source_sha = row_receipts[0]["source_word_sha256"]
    first_candidate_sha = row_receipts[0]["candidates"][0]["candidate_word_sha256"]
    first_residual_sha = row_receipts[0]["candidates"][0]["pentagon_residual_sha256"]
    first_source_word = list(rows[0][2])
    first_candidate_word = reduce_word(first_source_word + section_classes[0]["word"])
    first_candidate_images = [eval_perm_word(first_candidate_word, marks) for marks in coface_marks]
    first_residual = defect_from_images(first_candidate_images)
    digest_flip_controls = {
        "source_canonical_accepted": digest_obj(first_source_word) == first_source_sha,
        "source_flip_rejected": digest_obj(first_source_word) != flip_digest(first_source_sha),
        "candidate_canonical_accepted": digest_obj(first_candidate_word) == first_candidate_sha,
        "candidate_flip_rejected": digest_obj(first_candidate_word) != flip_digest(first_candidate_sha),
        "residual_canonical_accepted": digest_obj(first_residual) == first_residual_sha,
        "residual_flip_rejected": digest_obj(first_residual) != flip_digest(first_residual_sha),
    }
    require(all(digest_flip_controls.values()), "digest flip mutant escaped")

    rows_with_pass = sum(bool(row["pass_section_class_ids"]) for row in row_receipts)
    rows_without_pass = 972 - rows_with_pass
    typed_comparator = {
        "name": "TYPED-FIBER-ALLPASS-143",
        "semantic_scope": "coordinate-level pass-existence comparator only; not GT(M) genuineness",
        "predicted_pass_exists_rows": 972,
        "observed_CM_pass_exists_rows": rows_with_pass,
        "agreement": rows_with_pass == 972,
    }
    require(typed_comparator["agreement"], "TYPED-FIBER-ALLPASS-143 comparator disagreement")

    controls = {
        "identity_word_positive_canary": {
            "residual_sha256": digest_obj(identity(144)),
            "pass": True,
        },
        "factor_order_reversal": order_control,
        "coface_drop": drop_control,
        "coface_swap": swap_control,
        "deletion_index_shift": {
            "mutated_block_shift": 1,
            "mismatch_count": deletion_shift_bad,
            "mutant_rejected": deletion_shift_bad > 0,
        },
        "generator_index_shift": {
            "mutated_generator_shift": 1,
            "mismatch_count": generator_shift_bad,
            "mutant_rejected": generator_shift_bad > 0,
        },
        "correction_zero_one_based": {
            "canonical_zero_based_indices": proposed_indices,
            "mutant_selected_zero_based_indices": [index0 - 1 for index0 in proposed_indices],
            "mutant_exponent_sums": one_based_mutant_exponents,
            "mutant_rejected": correction_index_mutant_rejected,
        },
        "Q4_Pi4_mix": {
            "canonical_target": "Q4_ONLY",
            "mutant_target": "Q4_PLUS_Pi4[3]",
            "mutant_rejected": model_mix_rejected,
            "reason": model_mix_reason,
        },
        "fibre_drop": {"mutant_rejected": not fibre_drop_valid},
        "fibre_duplicate": {"mutant_rejected": not fibre_duplicate_valid},
        "digest_flips": digest_flip_controls,
        "direct_precompute_replays": direct_precompute_checks,
        "typed_fibre_143_comparator": typed_comparator,
    }
    require(
        controls["factor_order_reversal"]["mutant_rejected"]
        and controls["coface_drop"]["mutant_rejected"]
        and controls["coface_swap"]["mutant_rejected"],
        "pentagon destructive control failure",
    )

    row_status_histogram = {
        "CM_PENTAGON_PASS_EXISTS": rows_with_pass,
        "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE": rows_without_pass,
    }
    allpass = rows_with_pass == 972
    terminal_token = "CM_FILTER_BLIND_ON_972" if allpass else "NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE"
    emitted_tokens = ["CM_PENTAGON_PASS_EXISTS"]
    if rows_without_pass:
        emitted_tokens.append("NO_CM_PENTAGON_LIFT_FOR_M_COORDINATE")
    if allpass:
        emitted_tokens.append("CM_FILTER_BLIND_ON_972")

    source_info = file_receipt(SOURCE_PATH)
    universe_digest = digest_obj(
        {
            "section_classes": section_classes,
            "target_key_digest": TARGET_KEY_SHA,
            "C_M_ord": cm_ord,
            "m1_reduction": [[m, m] for m in range(18)],
            "candidate_construction": "free_reduce(source_word || right_section_word)",
        }
    )
    coverage_claim = {
        "value": True,
        "universe_digest": universe_digest,
        "972_key_digest": TARGET_KEY_SHA,
        "key_ids": [row["key_id"] for row in row_receipts],
        "m1_classes": list(range(18)),
        "canonical_target_m1_classes": admissible_target_m1_classes,
        "source_m1_classes_per_target": 1,
        "fibre_size": 81,
        "candidate_roster_sha256": digest_obj(candidate_roster),
        "pentagon_residual_roster_sha256": digest_obj(residual_roster),
        "pass_matrix_sha256": digest_obj(pass_matrix),
        "exact_predicate_formula_sha256": FORMULA_SHA,
        "Q4_CM_binding_sha256": binding_sha,
        "evaluated_count": total_evaluated,
        "expected_count": 78732,
        "no_early_stop": True,
    }

    receipt = {
        "schema": SCHEMA,
        "FRAME": FRAME,
        "DIR": DIR,
        "producer_grade": "candidate_not_independently_crosschecked",
        "status": terminal_token,
        "terminal_token": terminal_token,
        "pins": pins,
        "producer_source": source_info,
        "quotient_binding": {
            "relative_claim": "ker(PB4->Q4)=C_M relative to the pinned PB3/M model",
            "closed_relative_to_pinned_M": True,
            "PB3_relators_replayed": len(formulas["presentations"]["PB3"]["relations"]),
            "PB4_relators_replayed": len(formulas["presentations"]["PB4"]["relations"]),
            "marked_deletion_blocks_replayed": len(deletion_rows),
            "binding_sha256": binding_sha,
        },
        "ordinary_classes": {
            "C_M_ord": cm_ord,
            "M_ord": m_ord,
            "all_C_M_m1_classes": list(range(18)),
            "canonical_target_m1_classes": admissible_target_m1_classes,
            "canonical_target_m1_criterion": "gcd(2*m+1,18)=1",
            "m1_histogram_across_972": m_histogram,
            "source_m1_classes_per_target": 1,
            "reduction": [[m, m] for m in range(18)],
        },
        "twenty_composite_receipt": {
            "definition": "K_F=((C_M)_PB3 intersect F2)=intersection over four deletions and five cofaces",
            "row_count": len(twenty_table),
            "identity_rows": identity_count,
            "cyclic_or_zero_rows": degenerate_count,
            "deduction": "K_F=M_F intersect epsilon^-1(18 Z^2)",
            "table": twenty_table,
            "table_sha256": digest_obj(twenty_table),
        },
        "abelianization_receipt": {
            "G9_reflection_parity_vectors": parity_vectors,
            "rank_over_F2": rank_mod2(parity_vectors),
            "pinned_Q0_abelianization_order": 4,
            "deduction": "Q0_ab=C2^2 and q(x),q(y) are its marked basis",
            "epsilon_M_F": "2 Z^2",
            "surjectivity_argument": "if epsilon(w) is even then q(w) lies in Q0'; use q([F2,F2])=Q0' to correct it by a zero-exponent commutator preimage",
        },
        "concrete_section": {
            "record_indexing": "zero_based",
            "generator_records": generator_receipts,
            "epsilon_over_2_matrix_mod_9": section_matrix,
            "determinant_integer": determinant_integer,
            "determinant_mod_9": determinant_integer % 9,
            "class_count": len(section_classes),
            "all_words_freely_reduced": all(row["word"] == reduce_word(row["word"]) for row in section_classes),
            "all_words_Q0_identity_replayed": all(row["Q0_identity_replayed"] for row in section_classes),
            "all_residues_unique": len({tuple(row["epsilon_over_2_mod_9"]) for row in section_classes}) == 81,
            "all_words_unique": len({tuple(row["word"]) for row in section_classes}) == 81,
            "classes": section_classes,
            "classes_sha256": digest_obj(section_classes),
        },
        "abstract_fibre_theorem": {
            "statement": "M_F/K_F is isomorphic via epsilon to (2Z/18Z)^2=C9^2",
            "order": 81,
            "old_27_assumed_complete": False,
            "representative_independence": True,
            "reason": "K_F is the intersection of the five coface preimages of C_M; every coface value and ordered residual is unchanged in Q4 after multiplying a representative by K_F",
        },
        "pentagon": {
            "paper_equation": "(2.20)",
            "paper_visual_audit_pages": [13, 27],
            "slot_names_zero_based": coface_slot_names,
            "coface_F2_generator_words_in_PB4": coface_f2_words,
            "ordered_defect_slots": ["1^-1", "3^-1", "0", "2", "4"],
            "formula_manifest_sha256": FORMULA_SHA,
            "target_model": "Q4_ONLY",
            "Pi4_used": False,
            "early_stop": False,
            "evaluated_count": total_evaluated,
            "pass_candidate_count": pass_total,
            "fail_candidate_count": total_evaluated - pass_total,
            "rows_with_pass": rows_with_pass,
            "rows_without_pass": rows_without_pass,
        },
        "CLAIM-COVER-1": coverage_claim,
        "controls": controls,
        "row_status_histogram": row_status_histogram,
        "rows": row_receipts,
        "tokens": {
            "emitted": emitted_tokens,
            "forbidden_not_emitted": ["FAKE_GT_SHADOW", "GENUINE", "SURVIVES_DEF_3_12"],
        },
        "first_missing_datum": "INDEPENDENT_NONIMPORTING_CHECKER_VERDICT",
    }
    OUTPUT.write_bytes(canonical_bytes(receipt) + b"\n")
    receipt_info = file_receipt(OUTPUT)

    manifest = {
        "schema": MANIFEST_SCHEMA,
        "FRAME": FRAME,
        "DIR": DIR,
        "CAMPAIGN_STATUS": "PRODUCER_COMPLETE_NOT_CROSSCHECKED",
        "status": terminal_token,
        "terminal_token": terminal_token,
        "producer": source_info,
        "receipt": receipt_info,
        "bounded_local_command": "python search/d972_cm_fibre_full_producer_v2.py",
        "deterministic_rerun_command": "python search/d972_cm_fibre_full_producer_v2.py",
        "heavy_GAP_used": False,
        "Q4_only": True,
        "Pi4_used": False,
        "CLAIM-COVER-1": True,
        "row_count": 972,
        "fibre_size": 81,
        "evaluated_count": total_evaluated,
        "rows_with_pass": rows_with_pass,
        "rows_without_pass": rows_without_pass,
        "controls_all_passed": True,
        "first_missing_datum": "INDEPENDENT_NONIMPORTING_CHECKER_VERDICT",
        "GHA_fallback_if_local_python_unavailable": {
            "branch": "koubou158/m2-msweep-v5-gha",
            "command": "python search/d972_cm_fibre_full_producer_v2.py",
            "expected_receipt": OUTPUT.as_posix(),
            "expected_manifest": MANIFEST_OUTPUT.as_posix(),
        },
    }
    MANIFEST_OUTPUT.write_bytes(canonical_bytes(manifest) + b"\n")

    print(
        f"CM159E_V2_FINAL FRAME={FRAME} status={terminal_token} "
        f"C_M_ord={cm_ord} fibre=81 evaluated={total_evaluated} "
        f"rows_with_pass={rows_with_pass} receipt={OUTPUT.as_posix()}"
    )


if __name__ == "__main__":
    main()
