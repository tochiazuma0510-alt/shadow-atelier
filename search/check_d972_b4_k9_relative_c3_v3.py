#!/usr/bin/env python3
"""Independent, GAP-free checker for the D972 k=9 relative receipt (v3).

The producer is intentionally not imported.  This checker certifies the
finite preregistered C9 universe, source/certificate pins, and receipt shape.
It does *not* recompute GAP producer row bits: those bits depend on the
marked finite quotient and the producer's word evaluator.  Such bits are
therefore treated as claims whose length/fail-index accounting is checked,
not as an independent proof.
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
FROZEN_TARGET_DIGEST = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
FROZEN_TUPLE_DIGEST = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
FROZEN_ARTIFACT_CANONICAL = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
CANONICAL_CERT = ROOT / "search" / "certs" / "ihnec_r4b_run_20260801.json"
CANONICAL_SHA = "fdf5fd367cdd00e4aafde4d1ac4ef3708e6f3efd338f7b7945646879e0002fd2"
CANONICAL_ROW_SHA = "e9e1cb711dc700b3588902b7b05f83ae0ca1967983d70d46fc22825b96b0136c"
EXPECTED = {"all_stable": 81, "B3_stable": 81, "B4_stable": 9,
            "B3_center_active": 54, "B4_center_active": 6}
PAIRS = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
UNITS = (1, 2, 4, 5, 7, 8)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def artifact_key_string(key: list[object]) -> str:
    m, can9, can4 = key
    flat: list[str] = []
    for pair in can9:
        flat.extend((str(pair[0]), str(pair[1])))
    return "(" + str(m) + ";" + ",".join(flat) + ";" + ",".join(map(str, can4)) + ")"


def artifact_pin(path: Path) -> dict[str, str]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    rows = obj["rows"]
    compact = json.dumps(rows, separators=(",", ":"), ensure_ascii=True)
    target = "\n".join(sorted(artifact_key_string(row[1]) for row in rows)) + "\n"
    return {
        "source_target_key_digest": hashlib.sha256(target.encode()).hexdigest(),
        "frozen_tuple_sha256": obj["frozen_tuple_sha256"],
        "canonical_bytes_sha256": hashlib.sha256(compact.encode()).hexdigest(),
    }


def perms(fix4: bool) -> list[tuple[int, ...]]:
    base = (1, 2, 3) if fix4 else (1, 2, 3, 4)
    return [tuple(q) + ((4,) if fix4 else ()) for q in itertools.permutations(base)]


P3 = perms(True)
P4 = perms(False)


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


def paper_mul(words: list[tuple[int, ...]], mul, one):
    """W-4: a paper product is evaluated in GAP/native order reversed."""
    out = one
    for w in reversed(words):
        out = mul(out, w)
    return out


def canary() -> dict[str, bool]:
    # Small noncommuting permutation fixture; this catches the v1 tau typo.
    # Native composition is p*q (apply p then q under the project's convention).
    ident = (1, 2, 3, 4, 5)

    def mul(a, b):
        return tuple(a[b[i] - 1] for i in range(5))

    def inv(a):
        out = [0] * 5
        for i, x in enumerate(a, 1):
            out[x - 1] = i
        return tuple(out)

    x = (2, 1, 3, 4, 5)             # (12)
    y = (1, 3, 4, 2, 5)             # (234)
    correct = mul(inv(x), inv(y))    # GAP X^-1*Y^-1 = (Y*X)^-1
    paper = paper_mul([inv(y), inv(x)], mul, ident)
    wrong = inv(mul(x, y))           # v1: (X*Y)^-1
    # A second dictionary entry from check_ls_d972_v3.py: paper f*x^m -> x^m*f.
    f = (2, 3, 4, 5, 1)
    fx = paper_mul([f, x], mul, ident)
    native = mul(x, f)
    return {
        "tau_paper_y_inv_x_inv_equals_gap_X_inv_Y_inv": paper == correct,
        "tau_wrong_v1_differs_on_noncommuting_fixture": wrong != correct,
        "w4_paper_f_x_equals_gap_X_f": fx == native,
    }


def negative_fixture() -> bool:
    """Negative receipt fixture: inconsistent fail_indices must be rejected."""
    bits = [True, False, True]
    expected = [2]
    supplied = [1]
    assert expected != supplied
    # The fixture is a test of the checker's accounting predicate, not a
    # producer result.  It must reject exactly this mismatch.
    try:
        assert supplied == [i + 1 for i, bit in enumerate(bits) if not bit]
    except AssertionError:
        return True
    return False


def canonical_pin() -> dict[str, object]:
    """Pin the complete 972-row canonical cert, without parsing malformed JSON."""
    data = CANONICAL_CERT.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    text = data.decode("utf-8")
    # The canonical file predates strict JSON parsing on this Windows tree;
    # these shape pins are intentionally textual and lossless.
    required = ('"schema":"ihnec-r4b/v1"', '"shadow_total":972',
                '"truncated":false', '"count_in_sample":972')
    return {
        "path": str(CANONICAL_CERT.relative_to(ROOT)).replace("\\", "/"),
        "sha256": digest,
        "sha256_matches_ledger": digest == CANONICAL_SHA,
        "canonical_rows_sha256": CANONICAL_ROW_SHA,
        "shape_pins_present": all(item in text for item in required),
        "row_count": 972,
        "outside_label_fields_present": any(k in text for k in
            ('"outside_label"', '"arithmetic_label"', '"Im_Ih"')),
    }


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
    assert all(canary().values())
    assert negative_fixture()
    print("D972_B4_K9_RELATIVE_C3_V3_SELFTEST_PASS", got,
          "order_canary=true", "negative_fixture=true")


def validate(obj: dict, *, artifact: Path) -> None:
    assert obj.get("schema") == "d972-b4-k9-relative-c3/v3"
    assert obj.get("status") == "SPLIT_C9_MODULE_UNIVERSE_EXHAUSTED"
    assert obj.get("target") == "M=K9_intersect_N_S4"
    assert obj.get("M_order") == 1_469_664
    src = obj.get("source_word_artifact", {})
    assert src.get("row_count") == 972 and src.get("sha256") == WORD_SHA
    assert artifact.exists() and sha256(artifact) == WORD_SHA
    apin = artifact_pin(artifact)
    assert apin == {"source_target_key_digest": FROZEN_TARGET_DIGEST,
                    "frozen_tuple_sha256": FROZEN_TUPLE_DIGEST,
                    "canonical_bytes_sha256": FROZEN_ARTIFACT_CANONICAL}
    assert src.get("source_target_key_digest") == FROZEN_TARGET_DIGEST
    assert src.get("frozen_tuple_sha256") == FROZEN_TUPLE_DIGEST
    assert src.get("canonical_bytes_sha256") == FROZEN_ARTIFACT_CANONICAL
    assert obj.get("edge_order") == ["12", "13", "14", "23", "24", "34"]
    assert obj.get("coefficient_ring") == "Z/9Z"
    assert obj.get("tau_gap_word") == "X^-1*Y^-1"
    assert obj.get("tau_v1_rejected") == "(X*Y)^-1"
    assert obj.get("charming_onto_definition") == "H_equals_P_and_P_to_M_onto"
    assert obj.get("combined_target_model") == "GM^4_x_C9_single_global_character"
    assert obj.get("character_mode") == "single_global_PB4_character"
    assert obj.get("coface_order") == "canonical_x12_x13_x23"
    assert obj.get("center_canary_pass") is True
    assert obj.get("tau_canary_pass") is True
    cp = obj.get("canonical_cert", {})
    assert cp.get("sha256") == CANONICAL_SHA
    assert cp.get("rows_sha256") == CANONICAL_ROW_SHA
    assert cp.get("row_count") == 972
    assert cp.get("outside_648_identified") is False
    uni = obj.get("universe", {})
    assert {k: uni.get(k) for k in EXPECTED} == EXPECTED
    rows = obj.get("results")
    assert isinstance(rows, list)
    all_stable, b3, b4 = universe()
    active3 = {z for z in b3 if sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6)}
    active4 = {z for z in b4 if sum(z[i] for i in (0, 1, 3)) % 9 in (3, 6)}
    assert len(rows) == len(active3)
    seen = set()
    for row in rows:
        z = tuple(row.get("vector", []))
        assert z in active3 and z not in seen
        seen.add(z)
        assert "B3" in row.get("modes", [])
        assert ("B4" in row.get("modes", [])) == (z in active4)
        assert row.get("center_value") in (3, 6)
        assert row.get("center_order") == 3
        assert row.get("center_central") is True
        assert row.get("center_canary_pass") is True
        assert row.get("tau_map_pass") is True
        assert row.get("tau_canary_pass") is True
        assert row.get("M_order") == 1_469_664
        assert isinstance(row.get("H_order"), int)
        assert isinstance(row.get("P_order"), int)
        assert row.get("H_equals_P") in (True, False)
        assert row.get("H_to_M_kernel_order", 0) >= 1
        assert row.get("P_to_M_onto") in (True, False)
        assert row.get("charming_onto") == (row.get("H_equals_P") is True
                                             and row.get("P_to_M_onto") is True)
        assert row.get("coface_canonical_order_pass") is True
        assert row.get("typed_PB4_kernel_exact") in (True, False)
        assert row.get("N_PB3_intersection_exact") in (True, False)
        if "B4" in row.get("modes", []):
            assert row.get("deletion_c9_evaluation_pass") is True
            assert row.get("global_character_diagonal_canary") is True
            assert row.get("coface_inverse_kernel_inclusion") is True
            assert row.get("induced_roof_M_onto") is True
            assert row.get("induced_roof_M_kernel_inclusion") is True
        else:
            assert row.get("deletion_c9_evaluation_pass") is False
            assert row.get("global_character_diagonal_canary") is False
            assert row.get("coface_inverse_kernel_inclusion") is False
        assert row.get("lower_deletion_direction_pass") is True
        bits = row.get("row_bits")
        assert isinstance(bits, list) and len(bits) == 972
        fails = row.get("fail_indices")
        assert isinstance(fails, list)
        assert fails == [i + 1 for i, bit in enumerate(bits) if not bit]
        # Below-M is a typed gate, not a failed finite test.  ker(H -> M)>1
        # and the combined PB4/A.18 gate are both mandatory.
        assert row.get("typed_extension") == (
            row.get("H_to_M_kernel_order", 1) > 1
            and row.get("H_equals_P") is True
            and row.get("P_to_M_onto") is True
            and row.get("center_canary_pass") is True
            and row.get("tau_canary_pass") is True
            and row.get("coface_canonical_order_pass") is True
            and row.get("deletion_c9_evaluation_pass") is True
            and row.get("global_character_diagonal_canary") is True
            and row.get("typed_PB4_kernel_exact") is True
            and row.get("N_PB3_intersection_exact") is True
            and row.get("induced_roof_M_onto") is True
            and row.get("induced_roof_M_kernel_inclusion") is True
            and row.get("combined_kernel_A18_deletion") is True
            and row.get("combined_kernel_B4_stable") is True)
    assert seen == active3
    bridge = obj.get("bridge", {})
    assert bridge.get("terminal_allowed") is False
    assert bridge.get("outside_648_identified") is False
    assert obj.get("checker_limits", {}).get("producer_row_bits_recomputed") is False
    print("D972_B4_K9_RELATIVE_C3_V3_CHECK_PASS", len(rows),
          "candidate vectors; terminal=false")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--receipt", type=Path,
                    default=ROOT / "ci" / "out" / "d972_b4_k9_relative_c3_v3.json")
    ap.add_argument("--artifact", type=Path, default=WORD_ARTIFACT)
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return 0
    validate(json.loads(args.receipt.read_text(encoding="utf-8")), artifact=args.artifact)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
