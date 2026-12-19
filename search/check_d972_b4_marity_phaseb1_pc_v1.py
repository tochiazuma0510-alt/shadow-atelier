#!/usr/bin/env python3
"""Independent fail-closed checker for the Phase-B1 PB4 PC artifact."""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARTIFACT = ROOT / "ci" / "out" / "d972_b4_marity_phaseb1_pc_export_v1.json"
EXPECTED_ROWS = [
    [[], [], [], [1], [2], [3]],
    [[], [1], [2], [], [], [3]],
    [[1], [], [2], [], [3], []],
    [[1], [2], [], [3], [], []],
]
PB4_LABELS = ["x12", "x13", "x14", "x23", "x24", "x34"]


def _is_perm(row: object, degree: int) -> bool:
    return isinstance(row, list) and sorted(row) == list(range(1, degree + 1))


def _check_pc(pc: dict, source: str) -> None:
    if pc.get("generator_count") != 41:
        raise AssertionError(f"{source}: PCGS generator count is not 41")
    orders = pc.get("relative_orders")
    if orders != [7] * 41:
        raise AssertionError(f"{source}: PCGS relative-order contract drift")
    powers = pc.get("power_relations")
    if not isinstance(powers, list) or len(powers) != 41:
        raise AssertionError(f"{source}: power relation count drift")
    for row in powers:
        if not isinstance(row, list) or len(row) != 41 or any(not isinstance(x, int) for x in row):
            raise AssertionError(f"{source}: malformed power relation")
    conjugates = pc.get("conjugate_relations")
    expected_count = 41 * 40 // 2
    if not isinstance(conjugates, list) or len(conjugates) != expected_count:
        raise AssertionError(f"{source}: conjugate relation count drift")
    seen: set[tuple[int, int]] = set()
    for row in conjugates:
        if not isinstance(row, list) or len(row) != 3:
            raise AssertionError(f"{source}: malformed conjugate relation")
        i, j, exponents = row
        if not isinstance(i, int) or not isinstance(j, int) or not (2 <= i <= 41 and 1 <= j < i):
            raise AssertionError(f"{source}: conjugate relation indices drift")
        if not isinstance(exponents, list) or len(exponents) != 41 or any(not isinstance(x, int) for x in exponents):
            raise AssertionError(f"{source}: malformed conjugate exponent vector")
        seen.add((i, j))
    if len(seen) != expected_count:
        raise AssertionError(f"{source}: duplicate/missing conjugate relation")


def validate(obj: dict, source: str = "artifact") -> None:
    if not isinstance(obj, dict) or obj.get("schema") != "d972-b4-marity-phaseb1-pb4-pc/v1":
        raise AssertionError(f"{source}: schema drift")
    if obj.get("status") != "B1_PC_CONSTRUCTED_ORDER_CHECKED":
        raise AssertionError(f"{source}: status drift")
    if obj.get("source_group") != "PB4" or obj.get("quotient_name") != "R_7_class4":
        raise AssertionError(f"{source}: source/quotient typing drift")
    construction = obj.get("construction")
    if not isinstance(construction, dict):
        raise AssertionError(f"{source}: construction record missing")
    if tuple(construction.get(k) for k in ("prime", "class_bound", "exponent")) != (7, 4, 7):
        raise AssertionError(f"{source}: p-quotient parameters drift")
    if construction.get("pb4_index_in_b4") != 24 or construction.get("order_match") is not True or construction.get("relator_replay") is not True:
        raise AssertionError(f"{source}: PB4/order gate failed")
    if construction.get("order") != construction.get("expected_order") or construction.get("order") != 7 ** 41:
        raise AssertionError(f"{source}: 7^41 order is not runtime-bound")
    _check_pc(obj.get("pc_presentation", {}), source)

    marked = obj.get("marked_pb4_generators")
    if not isinstance(marked, dict) or marked.get("labels") != PB4_LABELS:
        raise AssertionError(f"{source}: marked PB4 labels drift")
    images = marked.get("pc_exponent_images")
    if not isinstance(images, list) or len(images) != 6:
        raise AssertionError(f"{source}: marked PB4 image count drift")
    for row in images:
        if not isinstance(row, list) or len(row) != 41 or any(not isinstance(x, int) for x in row):
            raise AssertionError(f"{source}: malformed marked PB4 PC image")

    target = obj.get("phase_a_target")
    if target != {"name": "M", "definition": "K^(9) intersect N_S4", "degree": 36, "order": 1469664, "generator_names": ["XM", "X13M", "YM"]}:
        raise AssertionError(f"{source}: Phase-A target drift")
    reductions = obj.get("strand_forgetting_reductions")
    if not isinstance(reductions, list) or len(reductions) != 4:
        raise AssertionError(f"{source}: reduction count drift")
    for index, row in enumerate(reductions):
        if row.get("index") != index + 1 or row.get("name") != f"p{index + 1}":
            raise AssertionError(f"{source}: reduction identity drift")
        if row.get("deleted_strand") != index + 1 or row.get("source_images") != EXPECTED_ROWS[index]:
            raise AssertionError(f"{source}: strand map drift")
        if row.get("target_group") != "PB3/M" or row.get("target_degree") != 36:
            raise AssertionError(f"{source}: reduction target typing drift")
        if row.get("well_defined") is not True:
            raise AssertionError(f"{source}: target map replay did not pass")
        if not isinstance(row.get("target_image_order"), int) or row["target_image_order"] < 1:
            raise AssertionError(f"{source}: target image order missing")
        if row.get("factors_through_R") is not False:
            raise AssertionError(f"{source}: R-factor claim was not fail-closed")
        target_images = row.get("target_generator_images")
        if not isinstance(target_images, list) or len(target_images) != 6:
            raise AssertionError(f"{source}: target image count drift")
        if any(not _is_perm(image, 36) for image in target_images):
            raise AssertionError(f"{source}: target image is not a permutation")

    cfaces = obj.get("c_m_and_cofaces")
    if not isinstance(cfaces, dict) or cfaces.get("status") != "RUNTIME_COMPUTED":
        raise AssertionError(f"{source}: C_M/coface computation missing")
    for key in ("cm_quotient_order", "five_coface_npb3_order", "four_lower_coface_npb2_order", "N_ord"):
        if not isinstance(cfaces.get(key), int) or cfaces[key] < 1:
            raise AssertionError(f"{source}: {key} is not a computed positive order")
    if cfaces.get("coface_count") != 5 or cfaces.get("lower_coface_count") != 4 or cfaces["N_ord"] != cfaces["four_lower_coface_npb2_order"]:
        raise AssertionError(f"{source}: coface/lower-coface count drift")
    cm = obj.get("cm_target_action")
    if not isinstance(cm, dict) or cm.get("status") != "BLOCKED_MISSING_GT_ACTION_DESCENT":
        raise AssertionError(f"{source}: C_M action was falsely completed")
    if cm.get("target") != "C_M=C_{PB3}(M)" or cm.get("normality_target") != "C_M normal in PB4":
        raise AssertionError(f"{source}: C_M typing boundary drift")
    fibers = obj.get("fiber_gate")
    if fibers != {"status": "BLOCKED_MISSING_GT_ACTION_DESCENT", "expected_count": 972, "enumerated_count": None, "typed": False, "next_stage": "B2_CM_ACTION_AND_FIBERS"}:
        raise AssertionError(f"{source}: fiber gate was weakened")
    boundary = obj.get("typing_boundary")
    if not isinstance(boundary, dict) or boundary.get("M_normal_in") != "PB3" or boundary.get("M_B4_stable") is not False:
        raise AssertionError(f"{source}: M/B4 typing boundary drift")
    if boundary.get("R_to_M_factor_checked") is not False:
        raise AssertionError(f"{source}: R-to-M factor boundary drift")


def _selftest_fixture() -> dict:
    zero = [0] * 41
    pc = {
        "generator_count": 41,
        "relative_orders": [7] * 41,
        "power_relations": [zero[:] for _ in range(41)],
        "conjugate_relations": [[i, j, zero[:]] for i in range(2, 42) for j in range(1, i)],
    }
    identity = list(range(1, 37))
    reductions = [{
        "index": i + 1, "name": f"p{i + 1}", "deleted_strand": i + 1,
        "source_images": EXPECTED_ROWS[i], "target_group": "PB3/M", "target_degree": 36,
        "target_generator_images": [identity[:] for _ in range(6)],
        "well_defined": True, "target_image_order": 1, "factors_through_R": False,
    } for i in range(4)]
    return {
        "schema": "d972-b4-marity-phaseb1-pb4-pc/v1", "status": "B1_PC_CONSTRUCTED_ORDER_CHECKED",
        "source_group": "PB4", "quotient_name": "R_7_class4",
        "construction": {"prime": 7, "class_bound": 4, "exponent": 7, "pb4_index_in_b4": 24, "order": 7 ** 41, "expected_order": 7 ** 41, "order_match": True, "relator_replay": True},
        "pc_presentation": pc,
        "marked_pb4_generators": {"labels": PB4_LABELS, "pc_exponent_images": [zero[:] for _ in range(6)]},
        "phase_a_target": {"name": "M", "definition": "K^(9) intersect N_S4", "degree": 36, "order": 1469664, "generator_names": ["XM", "X13M", "YM"]},
        "strand_forgetting_reductions": reductions,
        "c_m_and_cofaces": {"cm_quotient_order": 1, "five_coface_npb3_order": 1, "four_lower_coface_npb2_order": 1, "N_ord": 1, "coface_count": 5, "lower_coface_count": 4, "status": "RUNTIME_COMPUTED"},
        "cm_target_action": {"status": "BLOCKED_MISSING_GT_ACTION_DESCENT", "target": "C_M=C_{PB3}(M)", "normality_target": "C_M normal in PB4"},
        "fiber_gate": {"status": "BLOCKED_MISSING_GT_ACTION_DESCENT", "expected_count": 972, "enumerated_count": None, "typed": False, "next_stage": "B2_CM_ACTION_AND_FIBERS"},
        "typing_boundary": {"M_normal_in": "PB3", "M_B4_stable": False, "R_to_M_factor_checked": False},
    }


def selftest() -> None:
    fixture = _selftest_fixture()
    validate(fixture, "selftest fixture")
    bad = copy.deepcopy(fixture)
    bad["typing_boundary"]["M_B4_stable"] = True
    try:
        validate(bad, "B4 mutation")
    except AssertionError:
        pass
    else:
        raise AssertionError("M.B4_stable mutation accepted")
    bad = copy.deepcopy(fixture)
    bad["fiber_gate"]["typed"] = True
    try:
        validate(bad, "fiber mutation")
    except AssertionError:
        pass
    else:
        raise AssertionError("fiber gate mutation accepted")
    print("D972_B4_MARITY_PHASEB1_PC_V1_SELFTEST_PASS")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--check", type=Path, default=DEFAULT_ARTIFACT)
    args = parser.parse_args()
    if args.selftest:
        selftest()
    else:
        validate(json.loads(args.check.read_text(encoding="utf-8")), str(args.check))
        print("D972_B4_MARITY_PHASEB1_PC_V1_CHECK_PASS", args.check)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
