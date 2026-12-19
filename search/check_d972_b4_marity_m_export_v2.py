#!/usr/bin/env python3
"""Independent checker for the correctly typed Phase-A PB3/M v2 artifact."""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARTIFACT = ROOT / "ci" / "out" / "d972_b4_marity_m_export_v2.json"


def _perm(x: object, d: int) -> bool:
    return isinstance(x, list) and sorted(x) == list(range(1, d + 1))


def validate(obj: dict, source: str = "artifact") -> None:
    if not isinstance(obj, dict) or obj.get("schema") != "d972-b4-marity-m-export/v2":
        raise AssertionError(f"{source}: schema drift")
    if obj.get("status") != "PROVED_M_PB3_TYPED" or obj.get("source_group") != "PB3":
        raise AssertionError(f"{source}: status/domain drift")
    if obj.get("target_group") != "PB3/M":
        raise AssertionError(f"{source}: target drift")
    p = obj.get("presentation")
    if not isinstance(p, dict) or p.get("name") != "PB3_kernel_of_B3_to_S3" or p.get("generator_labels") != ["x12", "x13", "x23"]:
        raise AssertionError(f"{source}: pure PB3 presentation marking drift")
    if not isinstance(p.get("relator_count"), int) or p["relator_count"] < 1 or p.get("relator_replay") is not True:
        raise AssertionError(f"{source}: PB3 relator replay missing")
    comps = obj.get("components")
    if not isinstance(comps, dict) or set(comps) != {"K^(9)", "N_S4"}:
        raise AssertionError(f"{source}: component names drift")
    for name, d, order in (("K^(9)", 27, 2916), ("N_S4", 9, 504)):
        c = comps[name]
        if c.get("degree") != d or c.get("order") != order:
            raise AssertionError(f"{source}: {name} anchor drift")
        imgs = c.get("generator_images")
        if not isinstance(imgs, list) or len(imgs) != 3 or any(not _perm(x, d) for x in imgs):
            raise AssertionError(f"{source}: {name} image losslessness drift")
    combined = obj.get("combined")
    if not isinstance(combined, dict) or combined.get("name") != "M" or combined.get("definition") != "K^(9) intersect N_S4":
        raise AssertionError(f"{source}: M definition drift")
    if combined.get("degree") != 36 or combined.get("order") != 1469664 or combined.get("generator_names") != ["XM", "X13M", "YM"]:
        raise AssertionError(f"{source}: M anchor/marking drift")
    imgs = combined.get("generator_images")
    if not isinstance(imgs, list) or len(imgs) != 3 or any(not _perm(x, 36) for x in imgs):
        raise AssertionError(f"{source}: M image losslessness drift")
    for i in range(3):
        expected = comps["K^(9)"]["generator_images"][i] + [v + 27 for v in comps["N_S4"]["generator_images"][i]]
        if imgs[i] != expected:
            raise AssertionError(f"{source}: block-sum component mismatch")
    proof = obj.get("named_intersection_proof")
    if proof != {"status": "PROVED_BY_PB3_COMMON_KERNEL_IDENTITY", "identity": "ker(delta_M)=ker(q_K9) intersect ker(q_N_S4)", "component_relator_replay": True, "diagonal_relator_replay": True}:
        raise AssertionError(f"{source}: named-kernel proof drift")
    boundary = obj.get("typing_boundary")
    if boundary != {"M_normal_in": "PB3", "M_B4_stable": False, "four_face_GT_descent": "UNPROVED"}:
        raise AssertionError(f"{source}: B4/GT descent boundary drift")


def selftest() -> None:
    identity27 = list(range(1, 28)); identity9 = list(range(1, 10)); identity36 = list(range(1, 37))
    fixture = {
        "schema": "d972-b4-marity-m-export/v2", "status": "PROVED_M_PB3_TYPED", "source_group": "PB3", "target_group": "PB3/M",
        "presentation": {"name": "PB3_kernel_of_B3_to_S3", "generator_labels": ["x12", "x13", "x23"], "relator_count": 1, "relator_replay": True},
        "components": {"K^(9)": {"degree": 27, "order": 2916, "generator_images": [identity27[:], identity27[:], identity27[:]]}, "N_S4": {"degree": 9, "order": 504, "generator_images": [identity9[:], identity9[:], identity9[:]]}},
        "combined": {"name": "M", "definition": "K^(9) intersect N_S4", "degree": 36, "order": 1469664, "generator_names": ["XM", "X13M", "YM"], "generator_images": [identity36[:], identity36[:], identity36[:]]},
        "named_intersection_proof": {"status": "PROVED_BY_PB3_COMMON_KERNEL_IDENTITY", "identity": "ker(delta_M)=ker(q_K9) intersect ker(q_N_S4)", "component_relator_replay": True, "diagonal_relator_replay": True},
        "typing_boundary": {"M_normal_in": "PB3", "M_B4_stable": False, "four_face_GT_descent": "UNPROVED"},
    }
    validate(fixture, "selftest fixture")
    bad = copy.deepcopy(fixture); bad["typing_boundary"]["M_B4_stable"] = True
    try: validate(bad, "B4 mutation")
    except AssertionError: pass
    else: raise AssertionError("B4 mutation accepted")
    bad = copy.deepcopy(fixture); bad["presentation"]["name"] = "B3"
    try: validate(bad, "domain mutation")
    except AssertionError: pass
    else: raise AssertionError("domain mutation accepted")
    print("D972_B4_MARITY_M_EXPORT_V2_SELFTEST_PASS")


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--check", type=Path, default=DEFAULT_ARTIFACT); args = ap.parse_args()
    if args.selftest: selftest()
    else:
        validate(json.loads(args.check.read_text(encoding="utf-8")), str(args.check)); print("D972_B4_MARITY_M_EXPORT_V2_CHECK_PASS", args.check)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
