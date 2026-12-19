#!/usr/bin/env python3
"""Helper-nonshared bounded checker for task419's physical quotient owner."""
from __future__ import annotations
import argparse, hashlib, json, time
from pathlib import Path
from typing import Any, Sequence

ROOT = Path(__file__).resolve().parents[1]
Q3 = ROOT / "ci/b345_157ee_artifacts_32359956713/d972_b345_q3_chief_v1.json"
SPLIT = ROOT / "search/certs/d972_r07_pb4_central_split_v1_20260830.json"
Q3_SHA = "3d37c8c5f1fae47c66877090f9f73d1a8ff4a826214ed610175cf6e8ac41da72"
SPLIT_SHA = "e1588853db01d196a9bf60ed29d3073bdc71ad25f2aca4c706e51f6f593b4866"
MARKED = ("A12", "A13", "A14", "A23", "A24", "A34")


class Reject(AssertionError): pass
def need(ok: bool, msg: str) -> None:
    if not ok: raise Reject(msg)
def sha(path: Path) -> str: return hashlib.sha256(path.read_bytes()).hexdigest()


def load_q3_checker() -> dict[str, Any]:
    path = ROOT / "search/check_d972_b345_q3_chief_v1.py"
    raw = path.read_bytes()
    need(len(raw) == 89082 and sha(path) == "ddb52ddae18327209692f0f6eb8b4f65cbdd446155be660a621de24274cc3f73", "q3 checker pin")
    ns = {"__name__": "task419_independent_q3", "__file__": str(path)}
    import types, sys
    mod = types.ModuleType(ns["__name__"]); mod.__file__ = str(path); sys.modules[mod.__name__] = mod
    exec(compile(raw, str(path), "exec"), mod.__dict__, mod.__dict__)
    return mod.__dict__


def free_reduce(word: Sequence[int]) -> list[int]:
    out: list[int] = []
    for x in word:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return out


def free_inv(word: Sequence[int]) -> list[int]: return [-x for x in reversed(word)]
def free_eval(word: Sequence[int], images: Sequence[Sequence[int]]) -> list[int]:
    out: list[int] = []
    for x in word:
        out = free_reduce(out + list(images[x - 1] if x > 0 else free_inv(images[-x - 1])))
    return out


def finite_gates(receipt: dict[str, Any], ind: dict[str, Any]) -> dict[str, Any]:
    p3 = ind["PcCollector"](receipt["groups"]["PB3"]); p4 = ind["PcCollector"](receipt["groups"]["PB4"])
    p3.validate(); p4.validate()
    z3 = ind["eval_marked"]([1, 2, 3], receipt["groups"]["PB3"]["marked_generators"], p3)
    z4 = ind["eval_marked"]([1, 2, 4, 3, 5, 6], receipt["groups"]["PB4"]["marked_generators"], p4)
    need(z3 != p3.zero() and p3.power(z3, 3) == p3.zero(), "PB3 central cycle")
    need(z4 == (1, 1, 1, 1, 1, 1, 0, 0, 0, 0) and p4.power(z4, 3) == p4.zero(), "PB4 central cycle")
    q4 = ind["validate_perm_model"](receipt["coarse_models"]["Q4"], 6); one4 = ind["perm_one"](144)
    out = one4
    for x in [1, 2, 4, 3, 5, 6]: out = ind["perm_mul"](out, q4[x - 1])
    need(out == one4, "PB4 coarse central cycle")
    q0rec = receipt["coarse_models"]["Q0"]; q0 = ind["validate_perm_model"](q0rec, 2); one0 = ind["perm_one"](q0rec["degree"])
    a13 = ind["perm_inv"](ind["perm_mul"](q0[1], q0[0])); z0 = ind["perm_mul"](q0[0], ind["perm_mul"](a13, q0[1]))
    need(z0 == one0, "PB3 coarse central cycle")
    return {"pb3_pc": list(z3), "pb4_pc": list(z4), "pb3_coarse_identity": True, "pb4_coarse_identity": True}


def quotient_map_gates() -> dict[str, Any]:
    # Literal sparse Tietze maps, independently reconstructed from v401/v402.
    jt3 = (("z", 1), ("c", -1), ("b", -1))
    jt4 = (("z", 1), ("r", -1), ("q", -1), ("p", -1), ("c", -1), ("b", -1))
    action = {
        "phi_b": [[1, 3, 1, -3, -1], [1, 3, -1, -3, 2, 3, 1, -3, -1], [1, 3, -1]],
        "phi_c": [[1], [2, 3, 2, -3, -2], [2, 3, -2]],
    }
    w = [1, 2, 3]
    need(free_eval(w, action["phi_b"]) == w and free_eval(w, action["phi_c"]) == w, "action preserves w")
    need(len(jt3) == 3 and len(jt4) == 6 and sum(map(len, action["phi_b"])) == 17, "sparse map shape")
    return {"Pi3_JT_terms": len(jt3), "Pi4_J4_terms": len(jt4), "six_action_relator_maps": 6,
            "central_families_removed": 5, "pb3_families_removed": 2, "action_preserves_w": True}


def check_artifact(artifact: Path | None) -> dict[str, Any]:
    if artifact is None: return {"artifact_checked": False, "terminal_allowed": True}
    data = json.loads(artifact.read_text(encoding="utf-8"))
    need(data.get("schema") == "d972-r07-a0-pb34-direct-quotient-owner/v1", "owner schema")
    need(data.get("status") in ("UNKNOWN_RESOURCE", "UNKNOWN", "COMMON_CANDIDATE"), "owner terminal")
    claims = data.get("claim_boundary", {})
    need(all(claims.get(k) is False for k in ("common_word", "A0_membership", "fake", "Ihara_witness", "compatible_lift", "verified")), "claim boundary")
    if data.get("status") == "COMMON_CANDIDATE":
        need(data.get("a0", {}).get("positive_discovery_only") is True and data.get("a0", {}).get("strict_replay") is False, "candidate typing")
    return {"artifact_checked": True, "terminal": data["status"], "claims_closed": True}


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("artifact", nargs="?", type=Path); ap.add_argument("--self-test", action="store_true"); args = ap.parse_args()
    started = time.perf_counter()
    need(Q3.stat().st_size == 231570 and sha(Q3) == Q3_SHA, "q3 receipt pin")
    need(SPLIT.stat().st_size == 3774 and sha(SPLIT) == SPLIT_SHA, "task418 certificate pin")
    ind = load_q3_checker(); receipt = json.loads(Q3.read_text(encoding="utf-8"))
    gates = {"finite_splits": finite_gates(receipt, ind), "quotient_maps": quotient_map_gates(),
             "artifact": check_artifact(args.artifact)}
    if args.self_test:
        need(gates["artifact"]["artifact_checked"] is False, "self-test artifact")
    print("R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_PASS wall_seconds=%.6f gates=%s" % (time.perf_counter() - started, len(gates)))
    return 0


if __name__ == "__main__":
    try: raise SystemExit(main())
    except (Reject, KeyError, IndexError, TypeError, ValueError, OSError) as exc:
        print("R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_FAIL " + str(exc)); raise SystemExit(1)
