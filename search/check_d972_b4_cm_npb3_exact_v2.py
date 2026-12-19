#!/usr/bin/env python3
"""Independent v2 checker for the compact Q0 receipt.

Unlike v1, this checker evaluates every target permutation and every
relator-image permutation from the receipt's Q0 generator images.  It also
replays the centre images of the actual PB3 composites.  Therefore an
``all_descend`` result is never silently promoted to a full PB3 claim.
"""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "ci" / "out" / "d972_b4_cm_npb3_exact_v1.json"
SCHEMA = "d972-b4-cm-npb3-exact/v1"
COFACES = ("123", "234", "12,3,4", "1,23,4", "1,2,34")
COFACE_WORDS = (
    ((1,), (4,)), ((4,), (6,)), ((2, 4), (6,)),
    ((1, 2), (5, 6)), ((1,), (4, 5)),
)
EDGES = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))

# Actual h_(i,j)(c), with c represented by [] because q(c)=1.  A nonempty
# row is a centre obstruction, not an F2 source image.
CENTER_WORDS = (
    ((1,), (), (), (-1,), (-2,)),
    ((1,), (2,), (), (), (-2,)),
    ((1,), (2,), (-1,), (), ()),
    ((), (2,), (-1,), (-2,), ()),
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def reduce_word(word: list[int] | tuple[int, ...]) -> list[int]:
    out: list[int] = []
    for z in word:
        require(isinstance(z, int) and z != 0, "signed-word drift")
        if out and out[-1] == -z:
            out.pop()
        else:
            out.append(z)
    return out


def inv_word(word: list[int] | tuple[int, ...]) -> list[int]:
    return [-z for z in reversed(word)]


def mul_words(*words: list[int] | tuple[int, ...]) -> list[int]:
    result: list[int] = []
    for word in words:
        result = reduce_word(result + list(word))
    return result


def deleted_edge(edge: tuple[int, int], deletion: int) -> list[int]:
    if deletion in edge:
        return []
    remain = [x for x in range(1, 5) if x != deletion]
    a, b = remain.index(edge[0]) + 1, remain.index(edge[1]) + 1
    if (a, b) == (1, 2):
        return [1]
    if (a, b) == (2, 3):
        return [2]
    if (a, b) == (1, 3):
        return [-1, -2]
    raise AssertionError("deletion-edge convention drift")


def composite(deletion: int, coface: int, source: int) -> list[int]:
    result: list[int] = []
    for z in COFACE_WORDS[coface][source]:
        value = deleted_edge(EDGES[abs(z) - 1], deletion)
        result = mul_words(result, inv_word(value) if z < 0 else value)
    return result


def substitute(word: list[int], first: list[int], second: list[int]) -> list[int]:
    result: list[int] = []
    for z in word:
        value = first if abs(z) == 1 else second if abs(z) == 2 else None
        require(value is not None, "non-F2 relator")
        result = mul_words(result, inv_word(value) if z < 0 else value)
    return result


def identity_perm(degree: int) -> list[int]:
    return list(range(1, degree + 1))


def compose(left: list[int], right: list[int]) -> list[int]:
    """GAP right action: i^(left*right)=(i^left)^right."""
    require(len(left) == len(right), "permutation degree mismatch")
    return [right[left[i] - 1] for i in range(len(left))]


def inverse_perm(value: list[int]) -> list[int]:
    out = [0] * len(value)
    for i, image in enumerate(value, start=1):
        out[image - 1] = i
    return out


def eval_perm(word: list[int], generators: list[list[int]]) -> list[int]:
    result = identity_perm(len(generators[0]))
    for z in word:
        generator = generators[abs(z) - 1]
        result = compose(result, inverse_perm(generator) if z < 0 else generator)
    return result


def is_perm(value: Any, degree: int) -> bool:
    return isinstance(value, list) and sorted(value) == list(range(1, degree + 1))


def expected_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for deletion in range(1, 5):
        for coface in range(5):
            rows.append({
                "deletion": deletion, "coface": coface + 1,
                "coface_name": COFACES[coface],
                "source_images": [composite(deletion, coface, 0),
                                  composite(deletion, coface, 1)],
            })
    return rows


def validate(obj: dict[str, Any], source: str = "artifact") -> dict[str, Any]:
    require(obj.get("schema") == SCHEMA, f"{source}: schema drift")
    require(obj.get("status") == "Q0_F2_CENTER_KILLED_ONLY",
            f"{source}: unsafe status")
    require(obj.get("source_group") == "F2=PB3/<c>" and
            obj.get("target_group") == "Q0=F2/M_F",
            f"{source}: source/target typing drift")
    require(obj.get("center_typing") == "MISSING" and
            obj.get("pb3_m_claim") is False,
            f"{source}: forbidden PB3 promotion")
    q0 = obj.get("q0")
    require(isinstance(q0, dict) and q0.get("order") == 1469664 and
            q0.get("degree") == 36 and q0.get("generator_names") == ["XM", "YM"],
            f"{source}: Q0 anchor drift")
    generators = q0.get("generator_images")
    require(isinstance(generators, list) and len(generators) == 2 and
            all(is_perm(x, 36) for x in generators),
            f"{source}: Q0 generator images malformed")
    relators = q0.get("relators")
    require(isinstance(relators, list) and q0.get("relator_count") == len(relators),
            f"{source}: Q0 relator ledger drift")
    for relator in relators:
        require(isinstance(relator, list) and
                all(isinstance(z, int) and z != 0 and abs(z) <= 2 for z in relator),
                f"{source}: non-F2 relator")
    require(obj.get("cofaces") == [[list(x) for x in row] for row in COFACE_WORDS],
            f"{source}: coface table drift")

    rows = obj.get("composites")
    expected = expected_rows()
    require(obj.get("composite_count") == 20 and isinstance(rows, list) and len(rows) == 20,
            f"{source}: composite count drift")
    observed_descends: list[bool] = []
    first_bad: dict[str, int] | None = None
    for expected_row, row in zip(expected, rows, strict=True):
        for key in ("deletion", "coface", "coface_name", "source_images"):
            require(row.get(key) == expected_row[key], f"{source}: source-map drift")
        target_images = row.get("target_images")
        require(isinstance(target_images, list) and len(target_images) == 2 and
                all(is_perm(x, 36) for x in target_images),
                f"{source}: target image shape drift")
        recomputed_targets = [eval_perm(word, generators)
                              for word in expected_row["source_images"]]
        require(target_images == recomputed_targets,
                f"{source}: forged target permutation accepted")
        rel_rows = row.get("relators")
        require(row.get("relator_count") == len(relators) and
                isinstance(rel_rows, list) and len(rel_rows) == len(relators),
                f"{source}: relator row count drift")
        bad = 0
        for index, (relator, rel_row) in enumerate(zip(relators, rel_rows), start=1):
            image_word = substitute(relator, expected_row["source_images"][0],
                                     expected_row["source_images"][1])
            require(rel_row.get("index") == index and rel_row.get("relator") == relator,
                    f"{source}: relator row identity drift")
            require(rel_row.get("image_word") == image_word,
                    f"{source}: relator image word drift")
            image_perm = rel_row.get("image_perm")
            require(is_perm(image_perm, 36), f"{source}: relator permutation shape drift")
            recomputed = eval_perm(image_word, generators)
            require(image_perm == recomputed,
                    f"{source}: forged relator permutation accepted")
            identity = recomputed == identity_perm(36)
            require(rel_row.get("identity") is identity,
                    f"{source}: relator identity bit drift")
            if not identity:
                bad += 1
                if first_bad is None:
                    first_bad = {"deletion": expected_row["deletion"],
                                 "coface": expected_row["coface"],
                                 "relator_index": index}
        require(row.get("bad_relators") == bad and row.get("descends") is (bad == 0),
                f"{source}: descent ledger drift")
        observed_descends.append(bad == 0)
    require(obj.get("all_descend") is all(observed_descends),
            f"{source}: all-descend aggregate drift")
    if first_bad is None:
        require(obj.get("first_failure") is None, f"{source}: unexpected first failure")
    else:
        failure = obj.get("first_failure")
        require(isinstance(failure, dict), f"{source}: first failure missing")
        for key, value in first_bad.items():
            require(failure.get(key) == value, f"{source}: first failure location drift")

    intersection = obj.get("intersection")
    require(isinstance(intersection, dict) and intersection.get("q0_order") == 1469664,
            f"{source}: intersection ledger drift")
    if obj["all_descend"]:
        require(intersection.get("status") == "COMPUTED_IN_Q0" and
                intersection.get("kernel_order") == 1 and
                intersection.get("quotient_order") == 1469664,
                f"{source}: computed intersection drift")
    else:
        require(intersection.get("status") == "NOT_AVAILABLE_NON_DESCENDING" and
                intersection.get("kernel_order") is None and
                intersection.get("quotient_order") is None,
                f"{source}: non-descending fail-closed drift")
    require(obj.get("scope") == "No PB3 center/order typing; no B4/NFI claim",
            f"{source}: scope promotion")

    center_obstructions: list[dict[str, Any]] = []
    for deletion in range(1, 5):
        for coface in range(5):
            word = list(CENTER_WORDS[deletion - 1][coface])
            image = eval_perm(word, generators)
            if image != identity_perm(36):
                center_obstructions.append({"deletion": deletion,
                                            "coface": coface + 1,
                                            "center_image_word": word,
                                            "center_image_perm": image})
    require(len(center_obstructions) == 12,
            f"{source}: centre-obstruction table/order drift")
    return {"q0_all_descend": obj["all_descend"],
            "center_obstruction_count": len(center_obstructions),
            "full_pb3_verdict": "STRICT_BY_CENTER_WITNESS",
            "center_obstructions": center_obstructions}


def fixture() -> dict[str, Any]:
    # Small nontrivial permutations, embedded in degree 36.  This makes the
    # centre witness and permutation recomputation meaningful in selftest.
    x = identity_perm(36); x[0], x[1] = 2, 1
    y = identity_perm(36); y[1], y[2] = 3, 2
    generators = [x, y]
    relators = [[1, -1], [2, -2]]
    rows: list[dict[str, Any]] = []
    for expected_row in expected_rows():
        target_images = [eval_perm(w, generators) for w in expected_row["source_images"]]
        rel_rows = []
        for index, relator in enumerate(relators, start=1):
            image_word = substitute(relator, expected_row["source_images"][0],
                                    expected_row["source_images"][1])
            image_perm = eval_perm(image_word, generators)
            rel_rows.append({"index": index, "relator": relator,
                             "image_word": image_word, "image_perm": image_perm,
                             "identity": image_perm == identity_perm(36)})
        rows.append({**expected_row, "target_images": target_images,
                     "relator_count": len(relators), "bad_relators": 0,
                     "descends": True, "relators": rel_rows})
    return {
        "schema": SCHEMA, "status": "Q0_F2_CENTER_KILLED_ONLY",
        "source_group": "F2=PB3/<c>", "target_group": "Q0=F2/M_F",
        "center_typing": "MISSING", "pb3_m_claim": False,
        "q0": {"order": 1469664, "degree": 36,
               "generator_names": ["XM", "YM"], "generator_images": generators,
               "relator_count": len(relators), "relators": relators},
        "cofaces": [[list(x) for x in row] for row in COFACE_WORDS],
        "composite_count": 20, "all_descend": True, "composites": rows,
        "first_failure": None,
        "intersection": {"status": "COMPUTED_IN_Q0", "q0_order": 1469664,
                          "kernel_order": 1, "quotient_order": 1469664},
        "scope": "No PB3 center/order typing; no B4/NFI claim",
    }


def selftest() -> None:
    good = fixture()
    verdict = validate(good, "valid fixture")
    require(verdict["center_obstruction_count"] == 12,
            "centre witness selftest drift")
    bad = copy.deepcopy(good)
    bad["composites"][0]["target_images"][0] = identity_perm(36)
    try:
        validate(bad, "target mutation")
    except AssertionError:
        pass
    else:
        raise AssertionError("forged target permutation was accepted")
    bad = copy.deepcopy(good)
    bad["composites"][0]["relators"][0]["image_perm"] = good["q0"]["generator_images"][0]
    try:
        validate(bad, "relator mutation")
    except AssertionError:
        pass
    else:
        raise AssertionError("forged relator permutation was accepted")
    print("D972_CM_NPB3_EXACT_V2_CHECKER_SELFTEST_PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--check", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if args.selftest:
        selftest()
    else:
        verdict = validate(json.loads(args.check.read_text(encoding="utf-8")), str(args.check))
        print("D972_CM_NPB3_EXACT_V2_CHECK_PASS", args.check,
              "full_pb3_verdict=", verdict["full_pb3_verdict"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
