#!/usr/bin/env python3
"""Independent checker for the compact F2/Q0 twenty-composite receipt.

This checker intentionally knows only the centre-killed source F2 and the
lossless receipt.  It does not infer PB3/M, B4 stability, or an NFI claim.
It reconstructs the A.18 edge substitutions and the four strand deletions
without importing the GAP producer.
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
    ((1,), (4,)),
    ((4,), (6,)),
    ((2, 4), (6,)),
    ((1, 2), (5, 6)),
    ((1,), (4, 5)),
)
EDGES = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))


def fail(message: str) -> None:
    raise AssertionError(message)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def reduce_word(word: list[int] | tuple[int, ...]) -> list[int]:
    out: list[int] = []
    for z in word:
        require(isinstance(z, int) and z != 0, "zero/noninteger signed letter")
        if out and out[-1] == -z:
            out.pop()
        else:
            out.append(z)
    return out


def inv(word: list[int] | tuple[int, ...]) -> list[int]:
    return [-z for z in reversed(word)]


def mul(*words: list[int] | tuple[int, ...]) -> list[int]:
    result: list[int] = []
    for word in words:
        result = reduce_word(result + list(word))
    return result


def deleted_edge(edge: tuple[int, int], deletion: int) -> list[int]:
    if deletion in edge:
        return []
    remain = [x for x in range(1, 5) if x != deletion]
    a, b = (remain.index(edge[0]) + 1, remain.index(edge[1]) + 1)
    if (a, b) == (1, 2):
        return [1]
    if (a, b) == (2, 3):
        return [2]
    if (a, b) == (1, 3):
        return [-1, -2]
    fail(f"deletion edge shape drift: {edge}, d={deletion}")


def composite(deletion: int, coface: int, source: int) -> list[int]:
    result: list[int] = []
    for z in COFACE_WORDS[coface][source]:
        value = deleted_edge(EDGES[abs(z) - 1], deletion)
        result = mul(result, inv(value) if z < 0 else value)
    return result


def substitute(word: list[int], first: list[int], second: list[int]) -> list[int]:
    result: list[int] = []
    for z in word:
        value = first if abs(z) == 1 else second if abs(z) == 2 else None
        require(value is not None, "relator is not an F2 word")
        result = mul(result, inv(value) if z < 0 else value)
    return result


def is_perm(value: Any, degree: int) -> bool:
    return isinstance(value, list) and sorted(value) == list(range(1, degree + 1))


def expected_composites() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for deletion in range(1, 5):
        for coface in range(5):
            rows.append({
                "deletion": deletion,
                "coface": coface + 1,
                "coface_name": COFACES[coface],
                "source_images": [
                    composite(deletion, coface, 0),
                    composite(deletion, coface, 1),
                ],
            })
    return rows


def validate(obj: dict[str, Any], source: str = "artifact") -> None:
    require(obj.get("schema") == SCHEMA, f"{source}: schema drift")
    require(obj.get("status") == "Q0_F2_CENTER_KILLED_ONLY",
            f"{source}: status must remain centre-killed")
    require(obj.get("source_group") == "F2=PB3/<c>" and
            obj.get("target_group") == "Q0=F2/M_F",
            f"{source}: group typing drift")
    require(obj.get("center_typing") == "MISSING" and
            obj.get("pb3_m_claim") is False,
            f"{source}: forbidden PB3/M promotion")

    q0 = obj.get("q0")
    require(isinstance(q0, dict), f"{source}: q0 missing")
    require(q0.get("order") == 1469664 and q0.get("degree") == 36,
            f"{source}: Q0 order/degree drift")
    require(q0.get("generator_names") == ["XM", "YM"],
            f"{source}: generator names drift")
    generator_images = q0.get("generator_images")
    require(isinstance(generator_images, list) and len(generator_images) == 2,
            f"{source}: Q0 generator images missing")
    for image in generator_images:
        require(is_perm(image, 36), f"{source}: Q0 image is not a permutation")

    relators = q0.get("relators")
    require(isinstance(relators, list) and
            q0.get("relator_count") == len(relators),
            f"{source}: Q0 relator ledger drift")
    for row in relators:
        require(isinstance(row, list) and all(isinstance(z, int) and z != 0 for z in row),
                f"{source}: malformed Q0 relator")

    require(obj.get("cofaces") == [[list(x) for x in row] for row in COFACE_WORDS],
            f"{source}: A.18 coface words drift")
    expected = expected_composites()
    rows = obj.get("composites")
    require(obj.get("composite_count") == 20 and isinstance(rows, list) and len(rows) == 20,
            f"{source}: composite count drift")

    observed_descends: list[bool] = []
    first_bad: dict[str, Any] | None = None
    for exp, row in zip(expected, rows, strict=True):
        for key in ("deletion", "coface", "coface_name", "source_images"):
            require(row.get(key) == exp[key], f"{source}: composite {key} drift")
        require(isinstance(row.get("target_images"), list) and
                len(row["target_images"]) == 2,
                f"{source}: target image pair missing")
        for image in row["target_images"]:
            require(is_perm(image, 36), f"{source}: target image is not a permutation")
        require(row.get("relator_count") == len(relators),
                f"{source}: composite relator count drift")
        rel_rows = row.get("relators")
        require(isinstance(rel_rows, list) and len(rel_rows) == len(relators),
                f"{source}: composite relator rows missing")
        bad = 0
        for index, (relator, rel_row) in enumerate(zip(relators, rel_rows), start=1):
            expected_image_word = substitute(relator, exp["source_images"][0],
                                              exp["source_images"][1])
            require(rel_row.get("index") == index and rel_row.get("relator") == relator,
                    f"{source}: relator identity row drift")
            require(rel_row.get("image_word") == expected_image_word,
                    f"{source}: relator image word drift")
            require(is_perm(rel_row.get("image_perm"), 36),
                    f"{source}: relator image permutation missing")
            identity = rel_row["image_perm"] == list(range(1, 37))
            require(rel_row.get("identity") is identity,
                    f"{source}: relator identity bit drift")
            if not identity:
                bad += 1
                if first_bad is None:
                    first_bad = {
                        "deletion": exp["deletion"],
                        "coface": exp["coface"],
                        "relator_index": index,
                    }
        require(row.get("bad_relators") == bad,
                f"{source}: bad-relator count drift")
        descends = bad == 0
        require(row.get("descends") is descends,
                f"{source}: descent bit drift")
        observed_descends.append(descends)

    all_descend = all(observed_descends)
    require(obj.get("all_descend") is all_descend,
            f"{source}: all-descend aggregate drift")
    receipt_first = obj.get("first_failure")
    if first_bad is None:
        require(receipt_first is None, f"{source}: unexpected first failure")
    else:
        require(isinstance(receipt_first, dict), f"{source}: first failure missing")
        for key, value in first_bad.items():
            require(receipt_first.get(key) == value,
                    f"{source}: first failure location drift")

    intersection = obj.get("intersection")
    require(isinstance(intersection, dict), f"{source}: intersection ledger missing")
    require(intersection.get("q0_order") == 1469664,
            f"{source}: intersection Q0 order drift")
    if all_descend:
        require(intersection.get("status") == "COMPUTED_IN_Q0" and
                intersection.get("kernel_order") == 1 and
                intersection.get("quotient_order") == 1469664,
                f"{source}: descended intersection ledger drift")
    else:
        require(intersection.get("status") == "NOT_AVAILABLE_NON_DESCENDING" and
                intersection.get("kernel_order") is None and
                intersection.get("quotient_order") is None,
                f"{source}: non-descending intersection must fail closed")

    require(obj.get("scope") == "No PB3 center/order typing; no B4/NFI claim",
            f"{source}: scope promotion")


def fixture(all_identity: bool = True) -> dict[str, Any]:
    relators = [[1, -1], [2, -2]]
    identity = list(range(1, 37))
    rows: list[dict[str, Any]] = []
    first_failure: dict[str, Any] | None = None
    for expected in expected_composites():
        rel_rows = []
        bad = 0
        for index, relator in enumerate(relators, start=1):
            image_word = substitute(relator, expected["source_images"][0],
                                    expected["source_images"][1])
            image_perm = identity if all_identity else list(range(2, 37)) + [1]
            ok = image_perm == identity
            if not ok:
                bad += 1
                if first_failure is None:
                    first_failure = {"deletion": expected["deletion"],
                                     "coface": expected["coface"],
                                     "relator_index": index}
            rel_rows.append({"index": index, "relator": relator,
                             "image_word": image_word, "image_perm": image_perm,
                             "identity": ok})
        rows.append({**expected, "target_images": [identity, identity],
                     "relator_count": len(relators), "bad_relators": bad,
                     "descends": bad == 0, "relators": rel_rows})
    return {
        "schema": SCHEMA, "status": "Q0_F2_CENTER_KILLED_ONLY",
        "source_group": "F2=PB3/<c>", "target_group": "Q0=F2/M_F",
        "center_typing": "MISSING", "pb3_m_claim": False,
        "q0": {"order": 1469664, "degree": 36,
               "generator_names": ["XM", "YM"],
               "generator_images": [identity, identity],
               "relator_count": len(relators), "relators": relators},
        "cofaces": [[list(x) for x in row] for row in COFACE_WORDS],
        "composite_count": 20, "all_descend": all_identity,
        "composites": rows, "first_failure": first_failure,
        "intersection": {"status": "COMPUTED_IN_Q0" if all_identity else
                          "NOT_AVAILABLE_NON_DESCENDING",
                          "q0_order": 1469664,
                          "kernel_order": 1 if all_identity else None,
                          "quotient_order": 1469664 if all_identity else None},
        "scope": "No PB3 center/order typing; no B4/NFI claim",
    }


def selftest() -> None:
    good = fixture(True)
    validate(good, "valid fixture")
    bad = copy.deepcopy(good)
    bad["composites"][0]["source_images"][0] = [99]
    try:
        validate(bad, "source mutation")
    except AssertionError:
        pass
    else:
        fail("source-image mutation was accepted")
    bad = fixture(False)
    validate(bad, "non-descending fixture")
    print("D972_CM_NPB3_EXACT_V1_CHECKER_SELFTEST_PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--check", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if args.selftest:
        selftest()
    else:
        validate(json.loads(args.check.read_text(encoding="utf-8")), str(args.check))
        print("D972_CM_NPB3_EXACT_V1_CHECK_PASS", args.check)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

