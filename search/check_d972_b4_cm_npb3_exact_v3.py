#!/usr/bin/env python3
"""Independent centre-aware checker for the compact Q0 receipt.

This version derives all PB3 centre images from the literal three-generator
A.18 triples and the four deletion maps.  It does not hardcode the centre
conclusion.  It also recomputes every receipt permutation from XM,YM.
"""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "ci" / "out" / "d972_b4_cm_npb3_exact_v1.json"
COFACES = ("123", "234", "12,3,4", "1,23,4", "1,2,34")
EDGES = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
# Triple order is (x12,x13,x23), with PB4 edge indices as above.
A18_TRIPLES = (
    ((1,), (2,), (4,)),
    ((4,), (5,), (6,)),
    ((2, 4), (3, 5), (6,)),
    ((1, 2), (3,), (5, 6)),
    ((1,), (2, 3), (4, 5)),
)
RECEIPT_COFACE_WORDS = (
    ((1,), (4,)), ((4,), (6,)), ((2, 4), (6,)),
    ((1, 2), (5, 6)), ((1,), (4, 5)),
)


def require(ok: bool, msg: str) -> None:
    if not ok:
        raise AssertionError(msg)


def red(w: list[int] | tuple[int, ...]) -> list[int]:
    out: list[int] = []
    for z in w:
        require(isinstance(z, int) and z != 0, "signed word drift")
        if out and out[-1] == -z:
            out.pop()
        else:
            out.append(z)
    return out


def inv(w: list[int] | tuple[int, ...]) -> list[int]:
    return [-z for z in reversed(w)]


def mul(*words: list[int] | tuple[int, ...]) -> list[int]:
    out: list[int] = []
    for w in words:
        out = red(out + list(w))
    return out


def delete_edge(edge: tuple[int, int], deletion: int) -> list[int]:
    if deletion in edge:
        return []
    remain = [x for x in range(1, 5) if x != deletion]
    pair = (remain.index(edge[0]) + 1, remain.index(edge[1]) + 1)
    return {(1, 2): [1], (1, 3): [2], (2, 3): [3]}[pair]


def delete_word(word: tuple[int, ...], deletion: int) -> list[int]:
    out: list[int] = []
    for z in word:
        value = delete_edge(EDGES[abs(z) - 1], deletion)
        out = mul(out, inv(value) if z < 0 else value)
    return out


def f2_projection(pb3_word: list[int]) -> list[int]:
    """q(x12)=1, q(x13)=1^-1*2^-1, q(x23)=2."""
    out: list[int] = []
    for z in pb3_word:
        value = {1: [1], 2: [-1, -2], 3: [2]}[abs(z)]
        out = mul(out, inv(value) if z < 0 else value)
    return out


def substitute(word: list[int], first: list[int], second: list[int]) -> list[int]:
    out: list[int] = []
    for z in word:
        value = first if abs(z) == 1 else second if abs(z) == 2 else None
        require(value is not None, "non-F2 relator")
        out = mul(out, inv(value) if z < 0 else value)
    return out


def triple_after_deletion(deletion: int, coface: int) -> list[list[int]]:
    return [delete_word(word, deletion) for word in A18_TRIPLES[coface]]


def expected_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for deletion in range(1, 5):
        for coface in range(5):
            triple = triple_after_deletion(deletion, coface)
            rows.append({"deletion": deletion, "coface": coface + 1,
                         "coface_name": COFACES[coface],
                         "source_images": [triple[0], triple[2]],
                         "pb3_triple": triple,
                         "center_pb3_word": mul(triple[0], triple[1], triple[2]),
                         "center_f2_word": f2_projection(mul(triple[0], triple[1], triple[2]))})
    return rows


def ident(n: int) -> list[int]:
    return list(range(1, n + 1))


def compose(left: list[int], right: list[int]) -> list[int]:
    require(len(left) == len(right), "permutation degree mismatch")
    return [right[left[i] - 1] for i in range(len(left))]


def pinv(p: list[int]) -> list[int]:
    out = [0] * len(p)
    for i, image in enumerate(p, 1):
        out[image - 1] = i
    return out


def peval(word: list[int], gens: list[list[int]]) -> list[int]:
    out = ident(len(gens[0]))
    for z in word:
        out = compose(out, pinv(gens[abs(z) - 1]) if z < 0 else gens[abs(z) - 1])
    return out


def is_perm(x: Any, n: int) -> bool:
    return isinstance(x, list) and sorted(x) == list(range(1, n + 1))


def validate(obj: dict[str, Any], source: str = "artifact") -> dict[str, Any]:
    require(obj.get("schema") == "d972-b4-cm-npb3-exact/v1", f"{source}: schema")
    require(obj.get("status") == "Q0_F2_CENTER_KILLED_ONLY" and
            obj.get("source_group") == "F2=PB3/<c>" and
            obj.get("target_group") == "Q0=F2/M_F", f"{source}: domain")
    require(obj.get("center_typing") == "MISSING" and obj.get("pb3_m_claim") is False,
            f"{source}: unsafe PB3 promotion")
    q0 = obj.get("q0")
    require(isinstance(q0, dict) and q0.get("order") == 1469664 and
            q0.get("degree") == 36 and q0.get("generator_names") == ["XM", "YM"],
            f"{source}: Q0 anchor")
    gens = q0.get("generator_images")
    require(isinstance(gens, list) and len(gens) == 2 and all(is_perm(x, 36) for x in gens),
            f"{source}: generator images")
    relators = q0.get("relators")
    require(isinstance(relators, list) and q0.get("relator_count") == len(relators),
            f"{source}: relator ledger")
    for r in relators:
        require(isinstance(r, list) and all(isinstance(z, int) and 0 < abs(z) <= 2 for z in r),
                f"{source}: F2 relator alphabet")
    require(obj.get("cofaces") == [[list(x) for x in row]
                                    for row in RECEIPT_COFACE_WORDS],
            f"{source}: receipt coface words")
    rows = obj.get("composites")
    expected = expected_rows()
    require(isinstance(rows, list) and len(rows) == 20 and obj.get("composite_count") == 20,
            f"{source}: row count")
    descended: list[bool] = []
    first_bad: dict[str, int] | None = None
    for exp, row in zip(expected, rows, strict=True):
        for key in ("deletion", "coface", "coface_name", "source_images"):
            require(row.get(key) == exp[key], f"{source}: A.18 projection drift")
        target = row.get("target_images")
        require(isinstance(target, list) and len(target) == 2 and all(is_perm(x, 36) for x in target),
                f"{source}: target shape")
        require(target == [peval(w, gens) for w in exp["source_images"]],
                f"{source}: forged target permutation")
        relrows = row.get("relators")
        require(row.get("relator_count") == len(relators) and isinstance(relrows, list) and
                len(relrows) == len(relators), f"{source}: relator rows")
        bad = 0
        for k, (r, rr) in enumerate(zip(relators, relrows), 1):
            image_word = substitute(r, exp["source_images"][0], exp["source_images"][1])
            require(rr.get("index") == k and rr.get("relator") == r and
                    rr.get("image_word") == image_word, f"{source}: relator word")
            image_perm = rr.get("image_perm")
            require(is_perm(image_perm, 36) and image_perm == peval(image_word, gens),
                    f"{source}: forged relator permutation")
            ok = image_perm == ident(36)
            require(rr.get("identity") is ok, f"{source}: identity bit")
            if not ok:
                bad += 1
                if first_bad is None:
                    first_bad = {"deletion": exp["deletion"], "coface": exp["coface"],
                                 "relator_index": k}
        require(row.get("bad_relators") == bad and row.get("descends") is (bad == 0),
                f"{source}: descent aggregate")
        descended.append(bad == 0)
    require(obj.get("all_descend") is all(descended), f"{source}: all-descend bit")
    intersection = obj.get("intersection")
    require(isinstance(intersection, dict) and intersection.get("q0_order") == 1469664,
            f"{source}: intersection ledger")
    if obj["all_descend"]:
        require(intersection.get("status") == "COMPUTED_IN_Q0" and
                intersection.get("kernel_order") == 1 and
                intersection.get("quotient_order") == 1469664,
                f"{source}: computed intersection")
    else:
        require(intersection.get("status") == "NOT_AVAILABLE_NON_DESCENDING" and
                intersection.get("kernel_order") is None and
                intersection.get("quotient_order") is None,
                f"{source}: non-descending intersection")
    if first_bad is None:
        require(obj.get("first_failure") is None, f"{source}: first failure")
    else:
        ff = obj.get("first_failure")
        require(isinstance(ff, dict) and all(ff.get(k) == v for k, v in first_bad.items()),
                f"{source}: failure location")

    center_rows: list[dict[str, Any]] = []
    for exp in expected:
        image = peval(exp["center_f2_word"], gens)
        if image != ident(36):
            center_rows.append({"deletion": exp["deletion"], "coface": exp["coface"],
                                "center_pb3_word": exp["center_pb3_word"],
                                "center_f2_word": exp["center_f2_word"],
                                "center_image_perm": image})
    # This is a derived count, not an assumed centre table.  If the exact
    # PB3/M bridge is supplied later, these rows become strictness witnesses.
    require(len(center_rows) == 12, f"{source}: derived centre count")
    return {"q0_all_descend": bool(obj["all_descend"]),
            "derived_center_obstructions": center_rows,
            "full_pb3_status": "CONDITIONAL_STRICTNESS_IF_EXACT_PB3_BRIDGE"}


def fixture() -> dict[str, Any]:
    x, y = ident(36), ident(36)
    x[0], x[1] = 2, 1
    y[1], y[2] = 3, 2
    gens = [x, y]
    relators = [[1, -1], [2, -2]]
    rows = []
    for exp in expected_rows():
        relrows = []
        for k, r in enumerate(relators, 1):
            iw = substitute(r, exp["source_images"][0], exp["source_images"][1])
            ip = peval(iw, gens)
            relrows.append({"index": k, "relator": r, "image_word": iw,
                            "image_perm": ip, "identity": ip == ident(36)})
        rows.append({**exp, "target_images": [peval(w, gens) for w in exp["source_images"]],
                     "relator_count": 2, "bad_relators": 0, "descends": True,
                     "relators": relrows})
    return {"schema": "d972-b4-cm-npb3-exact/v1", "status": "Q0_F2_CENTER_KILLED_ONLY",
            "source_group": "F2=PB3/<c>", "target_group": "Q0=F2/M_F",
            "center_typing": "MISSING", "pb3_m_claim": False,
            "q0": {"order": 1469664, "degree": 36, "generator_names": ["XM", "YM"],
                   "generator_images": gens, "relator_count": 2, "relators": relators},
            "cofaces": [[list(x) for x in row] for row in RECEIPT_COFACE_WORDS],
            "composite_count": 20, "all_descend": True, "composites": rows,
            "first_failure": None,
            "intersection": {"status": "COMPUTED_IN_Q0", "q0_order": 1469664,
                              "kernel_order": 1, "quotient_order": 1469664},
            "scope": "No PB3 center/order typing; no B4/NFI claim"}


def selftest() -> None:
    good = fixture()
    validate(good, "valid fixture")
    bad = copy.deepcopy(good)
    bad["composites"][0]["target_images"][1] = ident(36)
    try:
        validate(bad, "target mutation")
    except AssertionError:
        pass
    else:
        raise AssertionError("target permutation mutation accepted")
    print("D972_CM_NPB3_EXACT_V3_CHECKER_SELFTEST_PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--check", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if args.selftest:
        selftest()
    else:
        result = validate(json.loads(args.check.read_text(encoding="utf-8")), str(args.check))
        print("D972_CM_NPB3_EXACT_V3_CHECK_PASS", args.check,
              "status=", result["full_pb3_status"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
