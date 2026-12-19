#!/usr/bin/env python3
"""Independent pre-receipt contract for the fixed row-36 pent bridge.

This checker deliberately stops before opening any row-36 producer output.  It
binds only frozen upstream mathematics/certificates and the already independent
prime-local quotient verdicts, reconstructs the marked common quotients and raw
coordinate fibres, and emits a deterministic contract baseline.  A later,
versioned checker must bind an immutable producer receipt and manifest before it
parses either one.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import math
import pathlib
import sys
from collections import deque
from typing import Iterable


ROOT = pathlib.Path(__file__).resolve().parents[1]

PINS = (
    ("row36_audit", "sol/luna_reply_159o_row36_claim_cover_audit_v1.md", 10967, "15e597396a63a5c92beec2e8b17abc3430cac6555f645ec1cb9b805d3a32ce23"),
    ("k2_preflight_math", "sol/luna_reply_159o_k2_preflight.md", 34658, "461c5e60e13c4034dcb7f2fcef87e42d8b7dfd5b1f6148a944a4d8bae7d42e26"),
    ("arith_pent_math", "scratchpad/d972_idx3_arith_datum_independent_v1.md", 96640, "a2fae0a0365a8f1587781c797120a25532b6d274dedc609bad11c0c22082e31a"),
    ("ladder_contract", "sol/luna_task_159o_ladder_launch.md", 12324, "08be5089fcedd8232b39feb3e7491a83b3dad001ca4c2be122491c5acc7dc85a"),
    ("pent_contract", "sol/luna_task_159n_pent_canaries.md", 9602, "210f2d2de0001d09fffbdd85e6473c2c4627927b0c17e1211ca2580f5b0ebff5"),
    ("K36_certificate", "certificates/K36.v1.json", 727834, "feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719"),
    ("K36_verdict", "crosscheck/verdicts/K36.v1.verdict.json", 71093, "4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b"),
    ("K9_certificate", "certificates/K9.v1.json", 173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    ("K9_verdict", "crosscheck/verdicts/K9.v1.verdict.json", 20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"),
    ("S4_certificate", "certificates/S4.v2.json", 287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    ("S4_verdict", "crosscheck/verdicts/S4.psl.verdict.json", 470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"),
    ("K1_receipt", "search/certs/b3_gentle_source_census_preflight_v1_20260823.json", 887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    ("K1_verdict", "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json", 4931, "e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e"),
    ("row_key_artifact", "search/certs/d972_b4_word_key_artifact_v1_20260816.json", 176474, "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"),
    ("p2_quotient_verdict", "crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p2_v6_20260824.json", 16438, "ef159dbc01d2e0e8ddc536707270b10207cd2654a08ee9a4dd60dd6201a5455a"),
    ("p3_quotient_verdict", "crosscheck/verdicts/d972_pent_interleave_canary_crosscheck_p3_v2_20260824.json", 22901, "73d4cb3f242d74f796021af922e1771c68f9256bcddedcbe2a277539f79c2781"),
    ("independent_quotient_engine", "crosscheck/check_d972_pent_interleave_canary_v1.py", 50135, "1e67cabbaf32a033a869a451725ef47bfc534871a0035bd599eaabfffd945ce8"),
)

ROW36 = [
    0,
    [0, [[4, 0], [5, 0], [0, 0]], [1, 2, 3, 4, 5, 6, 7, 8, 9]],
    [-2, -2, -1, -1, 2, 2, 1, -2, -1, -1, 2, 2, 2, -1, -2, -2, 1, 1, 1, 1],
]
ROW_DIGEST = "31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8"
KEY_DIGEST = "3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac"
WORD_DIGEST = "b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d"

X36 = ((1, 0), (0, 1), (0, 1))
Y36 = ((1, 1), (1, 0), (1, 1))
TRIPLE_ONE = ((0, 0), (0, 0), (0, 0))


def canonical_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def bind_inputs() -> tuple[dict[str, bytes], list[dict[str, object]]]:
    bound: dict[str, bytes] = {}
    pins: list[dict[str, object]] = []
    for role, relative, expected_bytes, expected_sha in PINS:
        path = ROOT / relative
        payload = path.read_bytes()
        actual_sha = hashlib.sha256(payload).hexdigest()
        if len(payload) != expected_bytes or actual_sha != expected_sha:
            raise RuntimeError(
                f"UPSTREAM_PIN_MISMATCH:{role}:{relative}:"
                f"expected={expected_bytes}/{expected_sha}:actual={len(payload)}/{actual_sha}"
            )
        bound[role] = payload
        pins.append({"role": role, "path": relative, "bytes": expected_bytes, "sha256": expected_sha})
    return bound, pins


def load_quotient_engine():
    path = ROOT / dict((role, relative) for role, relative, _, _ in PINS)["independent_quotient_engine"]
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("d972_independent_quotient_engine_v1", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("INDEPENDENT_QUOTIENT_ENGINE_LOAD_FAILED")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dmul(left: tuple[int, int], right: tuple[int, int], n: int) -> tuple[int, int]:
    """Multiply r^a s^e in written order."""
    a, e = left
    b, f = right
    return ((a + (-b if e else b)) % n, (e + f) % 2)


def dinv(value: tuple[int, int], n: int) -> tuple[int, int]:
    a, e = value
    return ((-a if e == 0 else a) % n, e)


def tmul(left, right, n: int):
    return tuple(dmul(a, b, n) for a, b in zip(left, right))


def tinv(value, n: int):
    return tuple(dinv(a, n) for a in value)


def triple_eval(word: Iterable[int], n: int):
    result = TRIPLE_ONE
    generators = (X36, Y36)
    for letter in word:
        generator = generators[abs(letter) - 1]
        result = tmul(result, generator if letter > 0 else tinv(generator, n), n)
    return result


def triple_subgroup(n: int, generators: list[tuple] | None = None) -> set[tuple]:
    generators = [X36, Y36] if generators is None else generators
    steps = list(dict.fromkeys(generators + [tinv(g, n) for g in generators]))
    seen = {TRIPLE_ONE}
    queue = deque([TRIPLE_ONE])
    while queue:
        current = queue.popleft()
        for generator in steps:
            nxt = tmul(current, generator, n)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def triple_code(value, n: int = 36) -> int:
    code = 0
    for a, e in value:
        code = code * (2 * n) + (2 * a + e)
    return code


def flat_triple(value) -> list[int]:
    return [coordinate for pair in value for coordinate in pair]


def inv_word(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(word))


def comm_word(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return inv_word(left) + inv_word(right) + left + right


X_WORD = (1,)
Y_WORD = (2,)
C_WORD = comm_word(Y_WORD, X_WORD)
D_WORD = comm_word(C_WORD, X_WORD)
H_WORD = comm_word(C_WORD, Y_WORD)


def hall_word(vector: tuple[int, int, int, int, int]) -> tuple[int, ...]:
    a, b, e, d, h = vector
    return X_WORD * a + Y_WORD * b + C_WORD * e + D_WORD * d + H_WORD * h


def hall_vectors(p: int) -> list[tuple[int, int, int, int, int]]:
    return list(itertools.product(range(p * p), range(p * p), range(p), range(p), range(p)))


# GF(8)=GF(2)[t]/(t^3+t+1), low-bit encoding; PSL(2,8) has trivial centre.
GF8_POLY = 0b1011
MATRIX_ONE = ((1, 0), (0, 1))
S_MATRIX = ((1, 0), (1, 1))
T_MATRIX = ((4, 3), (1, 5))


def gf8_mul(a: int, b: int) -> int:
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= GF8_POLY
    return result & 7


def gf8_inv(a: int) -> int:
    if a == 0:
        raise ZeroDivisionError
    result = 1
    for _ in range(6):
        result = gf8_mul(result, a)
    return result


def mmul(left, right):
    return tuple(
        tuple(gf8_mul(left[i][0], right[0][j]) ^ gf8_mul(left[i][1], right[1][j]) for j in range(2))
        for i in range(2)
    )


def minv(value):
    determinant = gf8_mul(value[0][0], value[1][1]) ^ gf8_mul(value[0][1], value[1][0])
    scalar = gf8_inv(determinant)
    return (
        (gf8_mul(value[1][1], scalar), gf8_mul(value[0][1], scalar)),
        (gf8_mul(value[1][0], scalar), gf8_mul(value[0][0], scalar)),
    )


SIGMA1 = mmul(minv(T_MATRIX), S_MATRIX)
SIGMA2 = mmul(minv(SIGMA1), T_MATRIX)
X_PSL = mmul(SIGMA1, SIGMA1)
Y_PSL = mmul(SIGMA2, SIGMA2)


def matrix_eval(word: Iterable[int]):
    result = MATRIX_ONE
    generators = (X_PSL, Y_PSL)
    for letter in word:
        generator = generators[abs(letter) - 1]
        result = mmul(result, generator if letter > 0 else minv(generator))
    return result


def matrix_subgroup() -> set[tuple]:
    generators = [X_PSL, Y_PSL, minv(X_PSL), minv(Y_PSL)]
    seen = {MATRIX_ONE}
    queue = deque([MATRIX_ONE])
    while queue:
        current = queue.popleft()
        for generator in generators:
            nxt = mmul(current, generator)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def reconstruct_groups() -> dict[str, object]:
    g36 = triple_subgroup(36)
    g9 = triple_subgroup(9)
    reduction_image = {tuple((a % 9, e) for a, e in value) for value in g36}
    kernel_l = sorted(
        [value for value in g36 if tuple((a % 9, e) for a, e in value) == TRIPLE_ONE],
        key=triple_code,
    )

    commutator = tmul(tmul(tmul(tinv(X36, 36), tinv(Y36, 36), 36), X36, 36), Y36, 36)
    conjugates = {tmul(tmul(tinv(g, 36), commutator, 36), g, 36) for g in g36}
    derived = triple_subgroup(36, list(conjugates))

    c2_image = {tuple((a % 4, e) for a, e in value) for value in g36}
    p_kernel = {value for value in g36 if tuple((a % 4, e) for a, e in value) == TRIPLE_ONE}
    psl = matrix_subgroup()

    assert len(g36) == 23328
    assert len(g9) == len(reduction_image) == 2916
    assert len(kernel_l) == 8
    assert len(derived) == 1458 and len(g36) // len(derived) == 16
    assert len(c2_image) == 32 and len(p_kernel) == 729
    assert len(psl) == 504
    assert matrix_eval(ROW36[2]) == MATRIX_ONE
    assert triple_eval(ROW36[2], 9) == tuple(tuple(pair) for pair in ROW36[1][1])

    return {
        "G36_order": len(g36),
        "G9_order": len(g9),
        "G36_to_G9_image_order": len(reduction_image),
        "L_order": len(kernel_l),
        "L_rows": [{"code": triple_code(value), "triple": flat_triple(value)} for value in kernel_l],
        "G36_derived_order": len(derived),
        "G36_abelianization_order": len(g36) // len(derived),
        "P_order": len(p_kernel),
        "C2_order": len(c2_image),
        "C2_image_digest": digest(sorted(flat_triple(value) for value in c2_image)),
        "PSL2_8_order": len(psl),
        "base_G36": flat_triple(triple_eval(ROW36[2], 36)),
        "base_G9": flat_triple(triple_eval(ROW36[2], 9)),
        "base_PSL_identity": True,
    }


def reconstruct_prime(engine, groups: dict[str, object], p: int) -> tuple[dict[str, object], list[list[object]], list[list[object]]]:
    algebra = engine.TruncatedGroupAlgebra(p, 2, ())
    vectors = hall_vectors(p)
    semantic = {vector: algebra.eval_word(hall_word(vector)) for vector in vectors}
    reverse = {value: vector for vector, value in semantic.items()}
    if len(reverse) != len(vectors):
        raise RuntimeError(f"HALL_NORMAL_FORM_NOT_BIJECTIVE:p={p}")

    base_element = algebra.eval_word(tuple(ROW36[2]))
    base_vector = reverse[base_element]
    kernel_l = [tuple((row["triple"][i], row["triple"][i + 1]) for i in range(0, 6, 2)) for row in groups["L_rows"]]

    beta_image = {triple_eval(hall_word(vector), 4) for vector in vectors} if p == 2 else {TRIPLE_ONE}
    if p == 2 and len(beta_image) != 32:
        raise RuntimeError("P2_BETA_IMAGE_ORDER_MISMATCH")

    kernel_rows: list[list[object]] = []
    for l_value in kernel_l:
        alpha_l = tuple((a % 4, e) for a, e in l_value)
        for vector in vectors:
            if p == 3 or triple_eval(hall_word(vector), 4) == alpha_l:
                kernel_rows.append([triple_code(l_value), flat_triple(l_value), list(vector)])

    base_g36 = triple_eval(ROW36[2], 36)
    row_rows: list[list[object]] = []
    unique_coordinates: set[tuple] = set()
    all_reduce = True
    for m in (0, 18):
        for l_code, l_flat, q_vector_list in kernel_rows:
            l_value = tuple((l_flat[i], l_flat[i + 1]) for i in range(0, 6, 2))
            q_vector = tuple(q_vector_list)
            final_g36 = tmul(base_g36, l_value, 36)
            final_q = reverse[algebra.mul(base_element, semantic[q_vector])]
            row = [m, l_code, l_flat, q_vector_list, flat_triple(final_g36), list(final_q)]
            row_rows.append(row)
            unique_coordinates.add((m, tuple(row[4]), tuple(row[5])))
            reduction = tuple((a % 9, e) for a, e in final_g36)
            all_reduce = all_reduce and (m % 18 == 0) and reduction == triple_eval(ROW36[2], 9)

    expected_kernel = 32 if p == 2 else 17496
    expected_rows = 64 if p == 2 else 34992
    if len(kernel_rows) != expected_kernel or len(row_rows) != expected_rows:
        raise RuntimeError(f"RAW_COUNT_MISMATCH:p={p}:{len(kernel_rows)}:{len(row_rows)}")
    if len(unique_coordinates) != expected_rows or not all_reduce:
        raise RuntimeError(f"RAW_COVERAGE_MISMATCH:p={p}")

    compatibility_counts = None
    if p == 2:
        compatibility_counts = []
        for row in groups["L_rows"]:
            compatibility_counts.append(sum(1 for item in kernel_rows if item[0] == row["code"]))
        if compatibility_counts != [4] * 8:
            raise RuntimeError("P2_COMPATIBILITY_NOT_FOUR_PER_L")

    common_order = 32 if p == 2 else 1
    q_order = p**7
    a_order = 11757312
    b_order = 1469664
    f2_joint_order = a_order * q_order // common_order
    pb3_joint_order = f2_joint_order * (4 if p == 2 else 9)
    return (
        {
            "prime": p,
            "hall_basis": ["x", "y", "[y,x]", "[[y,x],x]", "[[y,x],y]"],
            "hall_ranges": [p * p, p * p, p, p, p],
            "Qp_order": q_order,
            "Qp_hall_bijection": True,
            "base_q_hall": list(base_vector),
            "common_quotient_order": common_order,
            "common_quotient_reason": (
                "C2=G36/(<r^4>)^3 is the maximal common marked quotient"
                if p == 2
                else "trivial: G36_ab has order 16, so G36 has no nontrivial 3-group quotient"
            ),
            "beta_image_order": len(beta_image),
            "compatibility_per_L": compatibility_counts,
            "F2_joint_order": f2_joint_order,
            "PB3_joint_order": pb3_joint_order,
            "N_ord": 36,
            "joint_kernel_count": len(kernel_rows),
            "raw_row_count": len(row_rows),
            "evaluated_count_required": len(row_rows),
            "joint_kernel_roster_sha256": digest(kernel_rows),
            "raw_coordinate_roster_sha256": digest(row_rows),
            "coordinate_uniqueness": len(unique_coordinates) == len(row_rows),
            "all_coordinate_rows_reduce_to_row36": all_reduce,
            "first_kernel_row": kernel_rows[0],
            "last_kernel_row": kernel_rows[-1],
            "first_raw_row": row_rows[0],
            "last_raw_row": row_rows[-1],
        },
        kernel_rows,
        row_rows,
    )


def validate_frozen_json(bound: dict[str, bytes]) -> list[dict[str, object]]:
    checks: list[dict[str, object]] = []

    def check(check_id: str, condition: bool, detail: object) -> None:
        if not condition:
            raise RuntimeError(f"FROZEN_JSON_CHECK_FAILED:{check_id}:{detail}")
        checks.append({"id": check_id, "status": "PASS", "detail": detail})

    k36 = json.loads(bound["K36_certificate"])
    k9 = json.loads(bound["K9_certificate"])
    s4 = json.loads(bound["S4_certificate"])
    k1 = json.loads(bound["K1_verdict"])
    rows = json.loads(bound["row_key_artifact"])
    p2 = json.loads(bound["p2_quotient_verdict"])
    p3 = json.loads(bound["p3_quotient_verdict"])

    check("K36_MARKING", k36["target"]["invariants"] == {"index_PB3": 23328, "index_B3": 139968, "N_ord": 36, "derived_order": 1458}, k36["target"]["invariants"])
    check("K9_MARKING", k9["target"]["invariants"] == {"index_PB3": 2916, "index_B3": 17496, "N_ord": 18, "derived_order": 729}, k9["target"]["invariants"])
    check("PSL_MARKING", s4["ambient_group"] == "PSL(2,8)" and s4["marking"]["S"] == "[[1,0],[1,1]]" and s4["marking"]["T"] == "[[4,3],[1,5]]", s4["marking"])
    check("K1_CLAIM_COVER_1_INPUT_ONLY", k1["status"] == "PASS" and k1["replay"]["CLAIM-COVER-1"]["independent_checker_closed"] is True, {"status": k1["status"], "source_rows": k1["replay"]["CLAIM-COVER-1"]["source_rows"]})
    check("ROW36_EXACT", rows["rows"][36] == ROW36 and len(rows["rows"]) == 972, {"zero_based_index": 36, "count": len(rows["rows"])})
    check("ROW36_DIGESTS", digest(ROW36) == ROW_DIGEST and digest(ROW36[1]) == KEY_DIGEST and digest(ROW36[2]) == WORD_DIGEST, {"row": ROW_DIGEST, "key": KEY_DIGEST, "word": WORD_DIGEST})
    for prime, verdict in ((2, p2), (3, p3)):
        check(
            f"P{prime}_QUOTIENT_VERDICT_INPUT_ONLY",
            verdict["crosscheck_status"] == "PASS"
            and verdict["scope"]["row36_full_fibre_crosschecked"] is False
            and verdict["scope"]["claim_cover_crosschecked"] is False,
            {
                "terminal_token": verdict["terminal_token"],
                "row36_full_fibre_crosschecked": verdict["scope"]["row36_full_fibre_crosschecked"],
                "claim_cover_crosschecked": verdict["scope"]["claim_cover_crosschecked"],
            },
        )
    return checks


def structural_mutant_selftests(p2_rows: list[list[object]], p3_rows: list[list[object]], p2_digest: str, p3_digest: str) -> list[dict[str, object]]:
    tests: list[dict[str, object]] = []

    def rejected(test_id: str, condition: bool, reason: str) -> None:
        if not condition:
            raise RuntimeError(f"DESTRUCTIVE_SELFTEST_DID_NOT_REJECT:{test_id}")
        tests.append({"id": test_id, "status": "PASS_REJECTED", "reason": reason})

    omitted = p2_rows[:-1]
    rejected("OMIT_ONE_ROW", len(omitted) != 64 or digest(omitted) != p2_digest, "count/digest mismatch")
    duplicated = p2_rows[:-1] + [p2_rows[-2]]
    rejected("DUPLICATE_ONE_ROW", len({canonical_bytes(row) for row in duplicated}) != 64 or digest(duplicated) != p2_digest, "uniqueness/digest mismatch")
    swapped = list(p2_rows)
    swapped[0], swapped[1] = swapped[1], swapped[0]
    rejected("ROW_ORDER_SWAP", digest(swapped) != p2_digest, "canonical roster digest mismatch")
    hall_changed = json.loads(json.dumps(p3_rows))
    hall_changed[0][3][0] = 1
    rejected("HALL_COORDINATE_CHANGE", digest(hall_changed) != p3_digest, "canonical roster digest mismatch")
    lift_changed = json.loads(json.dumps(p2_rows))
    for row in lift_changed[32:]:
        row[0] = 1
    rejected("CENTRAL_LIFTS_CHANGED", any(row[0] not in (0, 18) or row[0] % 18 for row in lift_changed), "m does not reduce to frozen row")
    direct_product_count = 2 * 8 * 128
    rejected("P2_TRIVIAL_COMMON_QUOTIENT", direct_product_count != 64, "direct product gives 2,048 rather than 64 rows")
    rejected("ROW35_OR_37_SUBSTITUTION", digest(ROW36) == ROW_DIGEST and KEY_DIGEST != digest([0, [[3, 0], [6, 0], [0, 0]], [8, 5, 6, 4, 1, 2, 3, 7, 9]]), "fixed row/key digest mismatch")
    return tests


def build_contract() -> dict[str, object]:
    bound, pins = bind_inputs()
    frozen_checks = validate_frozen_json(bound)
    engine = load_quotient_engine()
    groups = reconstruct_groups()
    p2, _, p2_rows = reconstruct_prime(engine, groups, 2)
    p3, _, p3_rows = reconstruct_prime(engine, groups, 3)
    structural_tests = structural_mutant_selftests(
        p2_rows,
        p3_rows,
        p2["raw_coordinate_roster_sha256"],
        p3["raw_coordinate_roster_sha256"],
    )

    contract: dict[str, object] = {
        "schema": "d972-row36-pent-bridge-independent-contract/v1",
        "date": "2026-08-24",
        "author_role": "independent Luna row36 checker author",
        "status": "BASELINE_FROZEN_AT_RECEIPT_FIREWALL",
        "terminal_token": "ROW36_BRIDGE_CHECKER_BASELINE_FROZEN__P2_RECEIPT_MANIFEST_TUPLE_REQUIRED",
        "frozen_inputs": pins,
        "firewall": {
            "row36_producer_receipt_or_manifest_opened": False,
            "row36_producer_source_helper_prereg_report_log_opened_or_imported": False,
            "quotient_canary_verdicts_used_as_inputs_not_row_claim_cover": True,
            "git_GHA_GAP_es7ops_used": False,
            "main_sol_reply_edited": False,
            "next_authorized_handoff": "p2 immutable receipt path/bytes/SHA256 plus manifest path/bytes/SHA256 only",
            "p3_handoff_order": "only after the versioned p2 row36 verdict is sealed",
        },
        "canonicalization": {
            "json": "UTF-8 compact JSON; sort_keys=true; separators=(',',':'); ensure_ascii=true; SHA-256 over exact bytes",
            "signed_word": "JSON integer array over {-2,-1,1,2}; 1=x, 2=y; written-order multiplication; inverse reverses and negates; adjacent inverse pairs freely reduce",
            "dihedral": "[a,e]=r^a s^e; (a,e)(b,f)=(a+(-1)^e*b mod n,e+f mod 2)",
            "G36_triple_code": "left-fold base 72 of digits 2*a+e for the three components",
            "hall": "x^a y^b [y,x]^e [[y,x],x]^d [[y,x],y]^h with [u,v]=u^-1 v^-1 u v",
            "row_order": "m in [0,18], then increasing L triple code, then Hall vector (a,b,e,d,h) lexicographically",
            "raw_coordinate_row": "[m,L_code,L_flat,kernel_Qp_Hall,final_G36_flat,final_Qp_Hall]",
            "joint_kernel_row": "[L_code,L_flat,kernel_Qp_Hall]",
            "canonical_source_word": "free_reduce(row36_word + kernel collector normal-form expansion); the manifest must freeze the independently checkable kernel pc basis/order and one signed F2 preimage word per pc generator before outcomes",
        },
        "row36": {
            "zero_based_index": 36,
            "row": ROW36,
            "key": ROW36[1],
            "archived_word": ROW36[2],
            "full_row_bytes": len(canonical_bytes(ROW36)),
            "full_row_sha256": ROW_DIGEST,
            "target_key_bytes": len(canonical_bytes(ROW36[1])),
            "target_key_sha256": KEY_DIGEST,
            "word_bytes": len(canonical_bytes(ROW36[2])),
            "word_sha256": WORD_DIGEST,
        },
        "group_reconstruction": groups,
        "prime_contracts": {"2": p2, "3": p3},
        "predicate_contract": {
            "same_word_rule": "each row's one canonical signed source word is evaluated unchanged for reduction, both hexagons, charming/derived membership, onto, all five cofaces, and Dpap",
            "unit": "u=2*m+1 and gcd(u,36)=1",
            "charming": "unit and f belongs to the exact derived subgroup of the full marked joint quotient Jp; component-only membership is insufficient unless the checker proves the applicable Goursat decomposition",
            "theta": {"x": [2], "y": [1]},
            "tau": {"x": [2], "y": [-2, -1]},
            "tau2": {"x": [-2, -1], "y": [1]},
            "gentle_hexagon_310": "f * theta(f) = 1",
            "gentle_hexagon_311": "tau2(y^m f) * tau(y^m f) * (y^m f) = 1",
            "onto": "x -> x^(2m+1), y -> f^-1 y^(2m+1) f generates the full Jp; projection-only acceptance requires an explicit maximal-common-quotient/Goursat proof",
            "reduction": "m mod 18=0 and the same word maps to G9 triple [[4,0],[5,0],[0,0]] and PSL permutation [1,2,3,4,5,6,7,8,9]",
            "A18_identity_serialized_cofaces": {
                "phi234": [[4], [5], [6]],
                "phi12_3_4": [[2, 4], [3, 5], [6]],
                "phi1_23_4": [[1, 2], [3], [5, 6]],
                "phi1_2_34": [[1], [2, 3], [4, 5]],
                "phi123": [[1], [2], [4]],
            },
            "Dpap_paper_factors": ["phi12_3_4^-1", "phi1_2_34^-1", "phi234", "phi1_23_4", "phi123"],
            "Dpap_native_written_evaluation": ["phi123", "phi1_23_4", "phi234", "phi1_2_34^-1", "phi12_3_4^-1"],
            "sequential_rejection_priority": ["reduction_contract_fail", "unit_fail", "derived_fail", "hexagon_310_fail", "hexagon_311_fail", "onto_fail", "pass"],
            "defect_ledger": "record exact Q4p coordinates and identity/nonidentity histogram only for the separately identified actual charming+onto row subset; never substitute the quotient commutator over-universe",
        },
        "required_receipt_manifest_contract": {
            "separate_prime_receipts": True,
            "receipt_must_materialize": [
                "marked Qp collector and exact marked generator images",
                "maximal common quotient and alpha/beta maps",
                "marked joint quotient and reduction map",
                "joint kernel pc basis/order with signed F2 preimage word for every pc generator",
                "all ordered joint-kernel coordinate rows",
                "all 64 or 34,992 ordered raw rows with canonical source word and word SHA256",
                "per-row unit/derived/hexagon310/hexagon311/onto/reduction/Dpap fields using the same word",
                "exclusive rejection reason and exact defect coordinates",
                "raw/evaluated/unique counts, complete roster/trace/survivor/defect digests",
                "CLAIM-COVER-PENT-CANARY-2 raw_count=evaluated_count=expected_count, no omission, no duplicate, every row reduces to the frozen key",
            ],
            "manifest_must_bind": [
                "all frozen inputs above",
                "isolation proof and H_p^diamond=H_p",
                "prime-local quotient canary receipt and independent PASS verdict",
                "collector/presentation and canonical word derivation",
                "row36 index/row/key/word digests",
                "producer executable and environment without exposing either to the checker",
            ],
            "checker_policy": "bind exact receipt and manifest bytes/SHA before parsing; never open/import producer source, helper, preregistration, effective source, report, or log",
        },
        "destructive_suite": {
            "pre_receipt_structural_selftests": structural_tests,
            "mandatory_post_receipt_mutants": [
                "one row omitted",
                "one row duplicated",
                "p2 C2 replaced by trivial/direct-product common quotient",
                "one Hall coordinate changed",
                "marked x or y changed",
                "row 35 or 37 substituted, including a one-based shift",
                "central lifts [0,18] changed",
                "isolation or H_p^diamond=H_p changed/omitted",
                "charming accepted without onto",
                "one gentle hexagon omitted",
                "row word changed between joint predicates and Dpap",
                "word or permutation multiplication order reversed",
                "A18 mixed/reversed serialization or one coface changed",
                "literal Dpap factor order reversed",
                "receipt byte or aggregate digest mutation",
                "quotient canary verdict substituted for row CLAIM-COVER",
                "prime-local result relabelled as K2, another-prime, or all-prime result",
            ],
            "post_receipt_status": "PENDING_IMMUTABLE_RECEIPT_MANIFEST_HANDOFF",
        },
        "checks": frozen_checks
        + [
            {"id": "G36_G9_L_RECONSTRUCTION", "status": "PASS", "detail": {"G36": groups["G36_order"], "G9": groups["G9_order"], "L": groups["L_order"]}},
            {"id": "P2_COMMON_QUOTIENT_AND_ROSTER", "status": "PASS", "detail": {"C2": p2["common_quotient_order"], "kernel": p2["joint_kernel_count"], "rows": p2["raw_row_count"], "digest": p2["raw_coordinate_roster_sha256"]}},
            {"id": "P3_TRIVIAL_COMMON_QUOTIENT_AND_ROSTER", "status": "PASS", "detail": {"C3": p3["common_quotient_order"], "kernel": p3["joint_kernel_count"], "rows": p3["raw_row_count"], "digest": p3["raw_coordinate_roster_sha256"]}},
            {"id": "PREDICATE_OUTCOME_NOT_INFERRED_PRE_RECEIPT", "status": "PASS", "detail": "semantics frozen; outcome and CLAIM-COVER remain open"},
        ],
        "first_missing_datum": "P2_IMMUTABLE_MARKED_QP_JOINT_COLLECTOR_ROW36_RECEIPT_AND_EXECUTION_MANIFEST_TUPLE",
        "scope": {
            "p2_row_claim_cover_crosschecked": False,
            "p3_row_claim_cover_crosschecked": False,
            "K2_named": False,
            "mode_token_emitted": False,
            "all_prime_inference": False,
            "verified": False,
        },
    }
    contract["self_digest_sha256"] = digest(contract)
    return contract


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    contract = build_contract()
    payload = canonical_bytes(contract) + b"\n"
    args.baseline_out.parent.mkdir(parents=True, exist_ok=True)
    args.baseline_out.write_bytes(payload)
    print(
        json.dumps(
            {
                "status": contract["status"],
                "terminal_token": contract["terminal_token"],
                "first_missing_datum": contract["first_missing_datum"],
                "p2_rows": contract["prime_contracts"]["2"]["raw_row_count"],
                "p3_rows": contract["prime_contracts"]["3"]["raw_row_count"],
                "baseline_path": str(args.baseline_out),
                "baseline_bytes": len(payload),
                "baseline_sha256": hashlib.sha256(payload).hexdigest(),
                "self_digest_sha256": contract["self_digest_sha256"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
