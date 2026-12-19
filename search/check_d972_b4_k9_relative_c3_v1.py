#!/usr/bin/env python3
"""Independent checker for the k=9 split C9 relative-module receipt.

This checker does not run GAP and does not import the producer.  It rebuilds
the finite stable-vector universe over Z/9Z, verifies the exact cardinalities,
checks every reported vector and row-bit length, and enforces the fail-closed
arithmetic/outside bridge boundary.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORD_ARTIFACT = ROOT / "search" / "certs" / "d972_b4_word_key_artifact_v1_20260816.json"
WORD_SHA = "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
EXPECTED = {"all_stable": 81, "B3_stable": 81, "B4_stable": 9,
            "B3_center_active": 54, "B4_center_active": 6}
PAIRS = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
UNITS = (1, 2, 4, 5, 7, 8)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def perms(n: int, fix4: bool) -> list[tuple[int, ...]]:
    out = []
    for q in itertools.permutations((1, 2, 3) if fix4 else (1, 2, 3, 4)):
        p = list(q) + ([4] if fix4 else [])
        out.append(tuple(p))
    return out


P3 = perms(3, True)
P4 = perms(4, False)


def permute(z: tuple[int, ...], p: tuple[int, ...]) -> tuple[int, ...]:
    idx = {pair: i for i, pair in enumerate(PAIRS)}
    return tuple(z[idx[tuple(sorted((p[a - 1], p[b - 1])))] ] for a, b in PAIRS)


def stable(z: tuple[int, ...], ps: list[tuple[int, ...]]) -> bool:
    return all(any(permute(z, p) == tuple((u * x) % 9 for x in z) for u in UNITS)
               for p in ps)


def universe() -> tuple[list[tuple[int, ...]], list[tuple[int, ...]], list[tuple[int, ...]]]:
    all_stable: list[tuple[int, ...]] = []
    b3: list[tuple[int, ...]] = []
    b4: list[tuple[int, ...]] = []
    for z in itertools.product(range(9), repeat=6):
        s3, s4 = stable(z, P3), stable(z, P4)
        if s3 or s4:
            all_stable.append(z)
        if s3:
            b3.append(z)
        if s4:
            b4.append(z)
    return all_stable, b3, b4


def selftest() -> None:
    all_stable, b3, b4 = universe()
    active3 = [z for z in b3 if sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6)]
    active4 = [z for z in b4 if sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6)]
    got = {"all_stable": len(all_stable), "B3_stable": len(b3),
           "B4_stable": len(b4), "B3_center_active": len(active3),
           "B4_center_active": len(active4)}
    assert got == EXPECTED, got
    assert all(sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6) for z in active3 + active4)
    assert all(z in b3 for z in active4)
    print("D972_B4_K9_RELATIVE_C3_V1_SELFTEST_PASS", got)


def validate(obj: dict, *, artifact: Path) -> None:
    assert obj.get("schema") == "d972-b4-k9-relative-c3/v1"
    assert obj.get("status") == "SPLIT_C9_MODULE_UNIVERSE_EXHAUSTED"
    assert obj.get("target") == "M=K9_intersect_N_S4"
    assert obj.get("M_order") == 1_469_664
    src = obj.get("source_word_artifact", {})
    assert src.get("row_count") == 972
    assert src.get("sha256") == WORD_SHA
    assert artifact.exists() and sha256(artifact) == WORD_SHA
    assert obj.get("edge_order") == ["12", "13", "14", "23", "24", "34"]
    assert obj.get("coefficient_ring") == "Z/9Z"
    uni = obj.get("universe", {})
    assert {k: uni.get(k) for k in EXPECTED} == EXPECTED
    all_stable, b3, b4 = universe()
    active3 = {z for z in b3 if sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6)}
    active4 = {z for z in b4 if sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6)}
    rows = obj.get("results")
    assert isinstance(rows, list) and len(rows) == len(active3)
    seen = set()
    for row in rows:
        z = tuple(row.get("vector", []))
        assert z in active3 and z not in seen
        seen.add(z)
        modes = row.get("modes")
        assert "B3" in modes and ("B4" in modes) == (z in active4)
        assert row.get("center_value") in (3, 6)
        assert row.get("center_order") == 3
        assert row.get("center_central") is True
        assert row.get("M_order") == 1_469_664
        assert isinstance(row.get("F2_lift_order"), int) and row["F2_lift_order"] >= 1
        assert isinstance(row.get("row_bits"), list) and len(row["row_bits"]) == 972
        fails = row.get("fail_indices")
        assert isinstance(fails, list)
        assert fails == [i + 1 for i, bit in enumerate(row["row_bits"]) if not bit]
        assert row.get("typed_extension") is (row.get("unique_derived_lift") is True
                                                and row.get("center_order") == 3
                                                and row.get("center_central") is True)
    assert seen == active3
    bridge = obj.get("bridge", {})
    assert bridge.get("terminal_allowed") is False
    assert bridge.get("arithmetic_label") == "UNAVAILABLE_TYPED_ARITHMETIC_BRIDGE"
    assert bridge.get("outside_label") == "UNAVAILABLE_TYPED_OUTSIDE_LABEL"
    print("D972_B4_K9_RELATIVE_C3_V1_CHECK_PASS", len(rows), "candidate extensions")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--receipt", type=Path, default=ROOT / "ci" / "out" / "d972_b4_k9_relative_c3_v1.json")
    ap.add_argument("--artifact", type=Path, default=WORD_ARTIFACT)
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return 0
    validate(json.loads(args.receipt.read_text(encoding="utf-8")), artifact=args.artifact)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
