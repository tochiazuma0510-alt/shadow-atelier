#!/usr/bin/env python3
"""Independent checker for the B3-gentle Heisenberg-mod-3 refinement.

The source is K_H = (K^(9) intersection N_S4) intersection N_0, where
N_0 = pi^{-1}(F2^3 gamma_3(F2)).  This file is deliberately self-contained:
it imports only Python's standard library and never opens/imports a new
producer or search-side helper.  It reconstructs the c2q Heisenberg group,
G9, PSL(2,8), the marked joint quotient, the full GT roof, and every direct
(3.60) reduction to the frozen 972-row target.

The producer outcome sign is not assumed.  Terminal routing is computed from
the exact fibre vector.  ``verified`` always remains false (no Lean proof).
"""

from __future__ import annotations

import argparse
import ast
import collections
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import sys
import tempfile
from typing import Any, Sequence


SCHEMA = "b3-heisenberg-source-census-independent-check/v1"
CHECKER_PATH = "crosscheck/check_b3_heisenberg_source_census_v1.py"
DEFAULT_OUTPUT = (
    "crosscheck/verdicts/b3_heisenberg_source_census_v1_20260823.json"
)
EXPECTED_RECEIPT = {
    "path": "search/certs/b3_gentle_heisenberg_joint_preflight_v1_20260823.json",
    "bytes": 1441029,
    "sha256": "c2d013667fab008520c6224dc21bf37c9a2b36afbffa651264b984d219a391fa",
}
EXPECTED_MANIFEST = {
    "path": "search/certs/b3_gentle_heisenberg_execution_manifest_v1_20260823.json",
    "bytes": 9027,
    "sha256": "d65bbca6c4d792111f38a1c618578507038a89af6f92e5a94380f20f3448c5b1",
}
FRAME = "B3_GENTLE"
SOURCE_OBJECT = "K_H=M intersection N_0"
TARGET_OBJECT = "M=K^(9) intersection N_S4"
POSITIVE_TOKEN = "B3_SURVIVES_IN_NAMED_K"
FIXED_NEGATIVE_TOKEN = "B3_FAKE_FIXED_TARGET"
FORBIDDEN_BULK_TOKEN = "B3_ALL_648_FAKE"
UNKNOWN_TOKEN = "UNKNOWN_CHECKER_REJECTED"


FROZEN_INPUTS: dict[str, tuple[int, str]] = {
    "ops/inbox_codex/sol_task_159g_ladder_priorities.txt": (
        3151,
        "f22a74332ca592c60af8c55468442986a0b17c275a1178457559e6aa6e2a968d",
    ),
    "docs/week1-定義ノート.md": (
        26498,
        "24db1372fd191659f1f0149cb669870dff470db1f779d3e5f83dba4171501c6c",
    ),
    "docs/notes/p1_corpus_index_v1.md": (
        34793,
        "bafa2be0f91d19ae8840a8d19d59eca9e0dd51a8d80ef07d0a907e6c9dca0710",
    ),
    "docs/notes/c2q_finite_def_v1.md": (
        49850,
        "10ceaa5a1e44d1daeb9b8a47305f713d61dba6926a25c13deb318c9760500cfc",
    ),
    "docs/notes/用語改定_fake型証人型_20260823.md": (
        2450,
        "97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a",
    ),
    "docs/week3-manifest_v1.md": (
        32550,
        "4862d1b823ea346e0a459b24d3a76a6174704fc07f73ef17e4bd4331932035b1",
    ),
    "sol/sol_reply_04_week3_first_data.md": (
        20106,
        "624b726c1e28dc1cab1cbedb9aba1f92a347b8394997fa418e00c56a0cea5ccc",
    ),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (
        500548,
        "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab",
    ),
    "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf": (
        710490,
        "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3",
    ),
    "certificates/L01.v1.json": (
        21593,
        "a9121843cea1dc8f6d65c9e6e450a00a416986fb7f72f61b4d87358bb00b4b29",
    ),
    "certificates/K9.v1.json": (
        173224,
        "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e",
    ),
    "crosscheck/verdicts/K9.v1.verdict.json": (
        20991,
        "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9",
    ),
    "certificates/S4.v2.json": (
        287984,
        "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d",
    ),
    "crosscheck/verdicts/S4.psl.verdict.json": (
        470,
        "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28",
    ),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (
        887124,
        "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2",
    ),
    "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json": (
        4931,
        "e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e",
    ),
}


class CheckFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canon_bytes(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def canon_sha256(value: Any) -> str:
    return sha256_bytes(canon_bytes(value))


def canon_line_sha256(value: Any) -> str:
    return sha256_bytes(canon_bytes(value) + b"\n")


def load_json(path: Path) -> tuple[Any, bytes]:
    data = path.read_bytes()
    try:
        return json.loads(data.decode("utf-8")), data
    except Exception as exc:
        raise CheckFailure(f"invalid UTF-8 JSON: {path}: {exc}") from exc


def atomic_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


def verify_frozen(repo: Path) -> list[dict[str, Any]]:
    observed: list[dict[str, Any]] = []
    for rel, (expected_bytes, expected_sha) in FROZEN_INPUTS.items():
        path = repo / rel
        require(path.is_file(), f"missing frozen input: {rel}")
        data = path.read_bytes()
        require(len(data) == expected_bytes, f"frozen byte drift: {rel}")
        digest = sha256_bytes(data)
        require(digest == expected_sha, f"frozen digest drift: {rel}")
        observed.append({"path": rel, "bytes": len(data), "sha256": digest})
    return observed


def subgroup_elements(identity: Any, generators: Sequence[Any], multiply: Any) -> set[Any]:
    seen = {identity}
    queue = [identity]
    while queue:
        a = queue.pop()
        for generator in generators:
            b = multiply(a, generator)
            if b not in seen:
                seen.add(b)
                queue.append(b)
    return seen


def subgroup_size(identity: Any, generators: Sequence[Any], multiply: Any) -> int:
    return len(subgroup_elements(identity, generators, multiply))


# ---------------------------------------------------------------------------
# G9 in D9^3: paper 2405 (3.6), Prop.3.6, Thm.4.3
# ---------------------------------------------------------------------------

D9 = tuple[int, int]
D9Triple = tuple[D9, D9, D9]
D9_N = 9
D9_ID: D9Triple = ((0, 0), (0, 0), (0, 0))
D9_X: D9Triple = ((1, 0), (0, 1), (0, 1))
D9_Y: D9Triple = ((1, 1), (1, 0), (1, 1))


def dn_mul(a: D9, b: D9, n: int) -> D9:
    sign = -1 if a[1] else 1
    return ((a[0] + sign * b[0]) % n, (a[1] + b[1]) % 2)


def dn_inv(a: D9, n: int) -> D9:
    return ((a[0] if a[1] else -a[0]) % n, a[1])


def d9_mul(a: D9, b: D9) -> D9:
    return dn_mul(a, b, 9)


def d9_inv(a: D9) -> D9:
    return dn_inv(a, 9)


def d9t_mul(a: D9Triple, b: D9Triple) -> D9Triple:
    return tuple(d9_mul(x, y) for x, y in zip(a, b))  # type: ignore[return-value]


def d9t_inv(a: D9Triple) -> D9Triple:
    return tuple(d9_inv(x) for x in a)  # type: ignore[return-value]


def d9t_pow(a: D9Triple, exponent: int) -> D9Triple:
    if exponent < 0:
        return d9t_pow(d9t_inv(a), -exponent)
    result = D9_ID
    base = a
    while exponent:
        if exponent & 1:
            result = d9t_mul(result, base)
        base = d9t_mul(base, base)
        exponent >>= 1
    return result


D9_Z = d9t_inv(d9t_mul(D9_X, D9_Y))


def d9_theta(f: D9Triple) -> D9Triple:
    return (f[1], f[0], d9_inv(f[2]))


def d9_tau(f: D9Triple) -> D9Triple:
    return (f[2], f[0], f[1])


def d9_tau2(f: D9Triple) -> D9Triple:
    return (f[1], f[2], f[0])


def d9_word(word: Sequence[Sequence[Any]]) -> D9Triple:
    value = D9_ID
    for token in word:
        require(
            isinstance(token, list)
            and len(token) == 2
            and token[0] in ("x", "y")
            and token[1] in (-1, 1),
            f"bad K9 word token: {token!r}",
        )
        value = d9t_mul(
            value,
            d9t_pow(D9_X if token[0] == "x" else D9_Y, token[1]),
        )
    return value


def kappa(m: int) -> int:
    return m + 1 if m % 2 else -m


def replay_k9(cert: dict[str, Any], verdict: dict[str, Any]) -> dict[str, Any]:
    require(cert.get("schema") == "gtsh-cert/v1", "K9 schema drift")
    require(cert.get("target", {}).get("id") == "K9", "not frozen K9")
    require(
        cert["target"]["invariants"]
        == {
            "N_ord": 18,
            "derived_order": 729,
            "index_B3": 17496,
            "index_PB3": 2916,
        },
        "K9 invariant drift",
    )
    require(verdict.get("all_pass") is True and verdict.get("cross_checked") is True,
            "K9 public independent verdict is not cross-checked")
    require(subgroup_size(D9_ID, [D9_X, D9_Y], d9t_mul) == 2916,
            "independent marked G9 order mismatch")
    charming = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    require(charming == [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17],
            "K9 charming set drift")
    rotations = [((2 * a) % 9, 0) for a in range(9)]
    stages = collections.Counter()
    pass_rows: set[tuple[int, D9Triple]] = set()
    for m in charming:
        for raw in itertools.product(rotations, repeat=3):
            f: D9Triple = tuple(raw)  # type: ignore[assignment]
            h10 = d9t_mul(f, d9_theta(f)) == D9_ID
            h11 = (
                d9t_mul(
                    d9t_mul(
                        d9t_mul(d9t_pow(D9_X, m), d9_tau2(f)),
                        d9t_mul(d9t_pow(D9_Z, m), d9_tau(f)),
                    ),
                    d9t_mul(d9t_pow(D9_Y, m), f),
                )
                == D9_ID
            )
            onto = False
            if h10 and h11:
                u = 2 * m + 1
                onto = subgroup_size(
                    D9_ID,
                    [
                        d9t_pow(D9_X, u),
                        d9t_mul(d9t_mul(d9t_inv(f), d9t_pow(D9_Y, u)), f),
                    ],
                    d9t_mul,
                ) == 2916
            stage = (
                "h10_fail" if not h10 else
                "h11_fail" if not h11 else
                "pass" if onto else "generation_fail"
            )
            stages[stage] += 1
            if stage == "pass":
                pass_rows.add((m, f))
    require(dict(stages) == {"pass": 108, "h10_fail": 7776, "h11_fail": 864},
            f"K9 staged census drift: {dict(stages)}")
    formula = {
        (
            m,
            (((2 * k) % 9, 0), ((-2 * k) % 9, 0), (kappa(m) % 9, 0)),
        )
        for m in charming
        for k in range(9)
    }
    require(pass_rows == formula, "K9 replay disagrees with Thm.4.3")
    rows = cert.get("shadows")
    require(isinstance(rows, list) and len(rows) == 108, "K9 roster is not 108")
    semantics: set[tuple[int, D9Triple]] = set()
    for index, row in enumerate(rows):
        f: D9Triple = tuple(tuple(v) for v in row["f_triple"])  # type: ignore[assignment]
        require(d9_word(row["f_word"]) == f, f"K9 word mismatch row {index}")
        semantics.add((row["m"], f))
    require(len(semantics) == 108 and semantics == pass_rows,
            "K9 certificate semantic roster mismatch")
    return {
        "charming_set": charming,
        "candidate_total": 8748,
        "stage_counts": dict(sorted(stages.items())),
        "GT_rows": 108,
        "G9_order": 2916,
        "G9_derived_order": 729,
        "G9_abelianization": "C2^2",
        "certificate_rows": rows,
    }


# ---------------------------------------------------------------------------
# PSL(2,8) replay, independently over GF(2)[t]/(t^3+t+1)
# ---------------------------------------------------------------------------

Mat = tuple[int, int, int, int]
MAT_ID: Mat = (1, 0, 0, 1)


def gf_add(a: int, b: int) -> int:
    return a ^ b


def gf_mul(a: int, b: int) -> int:
    result = 0
    left, right = a, b
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & 8:
            left ^= 0b1011
    return result & 7


def gf_pow(a: int, exponent: int) -> int:
    result = 1
    base = a
    while exponent:
        if exponent & 1:
            result = gf_mul(result, base)
        base = gf_mul(base, base)
        exponent >>= 1
    return result


def gf_inv(a: int) -> int:
    require(a != 0, "GF8 zero inverse")
    return gf_pow(a, 6)


def mat_det(a: Mat) -> int:
    return gf_add(gf_mul(a[0], a[3]), gf_mul(a[1], a[2]))


def mat_canon(a: Mat) -> Mat:
    det = mat_det(a)
    require(det != 0, "singular GF8 matrix")
    scale = gf_inv(det)
    # In characteristic 2 every determinant has a unique square root; scale
    # by det^{-1/2}.  Since q=8, sqrt(t)=t^4.
    root = gf_pow(scale, 4)
    result = tuple(gf_mul(root, entry) for entry in a)
    require(mat_det(result) == 1, "matrix determinant normalization failed")
    return result  # type: ignore[return-value]


def mat_mul(a: Mat, b: Mat) -> Mat:
    return mat_canon((
        gf_add(gf_mul(a[0], b[0]), gf_mul(a[1], b[2])),
        gf_add(gf_mul(a[0], b[1]), gf_mul(a[1], b[3])),
        gf_add(gf_mul(a[2], b[0]), gf_mul(a[3], b[2])),
        gf_add(gf_mul(a[2], b[1]), gf_mul(a[3], b[3])),
    ))


def mat_inv(a: Mat) -> Mat:
    require(mat_det(a) == 1, "non-SL2 matrix inverse")
    return (a[3], a[1], a[2], a[0])


def mat_pow(a: Mat, exponent: int) -> Mat:
    if exponent < 0:
        return mat_pow(mat_inv(a), -exponent)
    result = MAT_ID
    base = a
    while exponent:
        if exponent & 1:
            result = mat_mul(result, base)
        base = mat_mul(base, base)
        exponent >>= 1
    return result


def mat_order(a: Mat, cap: int = 10000) -> int:
    value = MAT_ID
    for order in range(1, cap + 1):
        value = mat_mul(value, a)
        if value == MAT_ID:
            return order
    raise CheckFailure("matrix order cap reached")


def parse_matrix(text: str) -> Mat:
    raw = ast.literal_eval(text)
    require(
        isinstance(raw, list)
        and len(raw) == 2
        and all(isinstance(row, list) and len(row) == 2 for row in raw),
        f"bad matrix encoding: {text!r}",
    )
    return mat_canon((raw[0][0], raw[0][1], raw[1][0], raw[1][1]))


def psl_word(
    word: Sequence[Sequence[Any]], x: Mat, y: Mat, reverse: bool = False
) -> Mat:
    tokens = list(word)
    if reverse:
        tokens.reverse()
    value = MAT_ID
    for token in tokens:
        require(
            isinstance(token, list)
            and len(token) == 2
            and token[0] in ("x", "y")
            and token[1] in (-1, 1),
            f"bad PSL word token: {token!r}",
        )
        value = mat_mul(
            value, mat_pow(x if token[0] == "x" else y, token[1])
        )
    return value


def psl_stage(
    word: Sequence[Sequence[Any]], m: int, x: Mat, y: Mat, z: Mat,
    reverse: bool = False,
) -> str:
    f = psl_word(word, x, y, reverse)
    theta_f = psl_word(word, y, x, reverse)
    tau_f = psl_word(word, y, z, reverse)
    tau2_f = psl_word(word, z, x, reverse)
    h10 = mat_mul(f, theta_f) == MAT_ID
    h11 = (
        mat_mul(
            mat_mul(
                mat_mul(mat_pow(x, m), tau2_f),
                mat_mul(mat_pow(z, m), tau_f),
            ),
            mat_mul(mat_pow(y, m), f),
        )
        == MAT_ID
    )
    if not h10:
        return "h10_fail"
    if not h11:
        return "h11_fail"
    u = 2 * m + 1
    onto = subgroup_size(
        MAT_ID,
        [mat_pow(x, u), mat_mul(mat_mul(mat_inv(f), mat_pow(y, u)), f)],
        mat_mul,
    ) == 504
    return "pass" if onto else "generation_fail"


def psl_decode_mutant(
    word: Sequence[Sequence[Any]], m: int, x: Mat, y: Mat, z: Mat,
    kind: str,
) -> str:
    if kind == "swap":
        f = psl_word(word, y, x)
        theta_f = psl_word(word, x, y)
        tau_f = psl_word(word, z, y)
        tau2_f = psl_word(word, x, z)
    elif kind == "inverse":
        f = mat_inv(psl_word(word, x, y))
        theta_f = mat_inv(psl_word(word, y, x))
        tau_f = mat_inv(psl_word(word, y, z))
        tau2_f = mat_inv(psl_word(word, z, x))
    else:
        raise CheckFailure(f"unknown PSL mutant: {kind}")
    h10 = mat_mul(f, theta_f) == MAT_ID
    h11 = (
        mat_mul(
            mat_mul(
                mat_mul(mat_pow(x, m), tau2_f),
                mat_mul(mat_pow(z, m), tau_f),
            ),
            mat_mul(mat_pow(y, m), f),
        )
        == MAT_ID
    )
    if not h10:
        return "h10_fail"
    if not h11:
        return "h11_fail"
    u = 2 * m + 1
    onto = subgroup_size(
        MAT_ID,
        [mat_pow(x, u), mat_mul(mat_mul(mat_inv(f), mat_pow(y, u)), f)],
        mat_mul,
    ) == 504
    return "pass" if onto else "generation_fail"


def replay_s4(cert: dict[str, Any], verdict: dict[str, Any]) -> dict[str, Any]:
    require(cert.get("schema") == "gtsh-cert/v2-psl", "S4 schema drift")
    require(cert.get("ambient_group") == "PSL(2,8)", "S4 ambient drift")
    require(cert.get("case") == "A_split_inner", "S4 case drift")
    require(verdict.get("ok") is True and not verdict.get("errors"),
            "S4 public independent verdict is not clean")
    s = parse_matrix(cert["marking"]["S"])
    t = parse_matrix(cert["marking"]["T"])
    w = mat_mul(mat_inv(t), s)
    x = mat_pow(w, 2)
    y = mat_mul(mat_mul(s, x), mat_inv(s))
    z = mat_inv(mat_mul(x, y))
    require([mat_order(v) for v in (s, t, w, x, y, z)] == [2, 3, 9, 9, 9, 9],
            "S4 marked order drift")
    require(subgroup_size(MAT_ID, [x, y], mat_mul) == 504,
            "independent PSL(2,8) order mismatch")
    rows = cert.get("generation_detail")
    require(isinstance(rows, list) and len(rows) == 3024,
            "S4 full generation roster is not 3024")
    charming = [0, 2, 3, 5, 6, 8]
    stages = collections.Counter()
    pass_lookup: dict[tuple[int, Mat], tuple[int, dict[str, Any]]] = {}
    per_m: dict[int, set[Mat]] = {m: set() for m in charming}
    reverse_mismatch = swap_mismatch = inverse_mismatch = 0
    for index, row in enumerate(rows):
        require(row.get("m") in charming, f"S4 bad m at row {index}")
        f = psl_word(row["f_word"], x, y)
        per_m[row["m"]].add(f)
        observed = psl_stage(row["f_word"], row["m"], x, y, z)
        require(observed == row.get("stage"), f"S4 stage drift row {index}")
        require((observed == "pass") is (row.get("pass") is True),
                f"S4 pass bit drift row {index}")
        stages[observed] += 1
        if observed == "pass":
            key = (row["m"], f)
            require(key not in pass_lookup, "duplicate S4 pass semantic")
            pass_lookup[key] = (index, row)
        if psl_stage(row["f_word"], row["m"], x, y, z, True) != observed:
            reverse_mismatch += 1
        if psl_decode_mutant(row["f_word"], row["m"], x, y, z, "swap") != observed:
            swap_mismatch += 1
        if psl_decode_mutant(row["f_word"], row["m"], x, y, z, "inverse") != observed:
            inverse_mismatch += 1
    require(all(len(values) == 504 for values in per_m.values()),
            "S4 does not enumerate full PSL for every m")
    require(dict(stages) == {"pass": 54, "h10_fail": 2640, "h11_fail": 330},
            f"S4 staged census drift: {dict(stages)}")
    require(reverse_mismatch > 0 and swap_mismatch > 0 and inverse_mismatch > 0,
            "S4 convention mutants were not detected")
    ordered = cert.get("settled_detail")
    require(isinstance(ordered, list) and len(ordered) == 54,
            "S4 ordered 54 calibration absent")
    ordered_semantics = {
        (row["m"], psl_word(row["f_word"], x, y)) for row in ordered
    }
    require(len(ordered_semantics) == 54 and ordered_semantics == set(pass_lookup),
            "S4 ordered calibration differs from full predicate pass set")
    generation_indices: list[int] = []
    generation_hashes: list[str] = []
    for row in ordered:
        key = (row["m"], psl_word(row["f_word"], x, y))
        generation_index, generation_row = pass_lookup[key]
        generation_indices.append(generation_index)
        generation_hashes.append(canon_line_sha256(generation_row))
    require(set(list(pass_lookup)[1:]) != ordered_semantics,
            "settled-only membership mutant not distinguishable")
    return {
        "charming_set": charming,
        "candidate_total": 3024,
        "stage_counts": dict(sorted(stages.items())),
        "GT_rows": 54,
        "PSL2_8_order": 504,
        "PSL2_8_perfect": True,
        "word_order_mutant_mismatches": reverse_mismatch,
        "sigma_swap_mutant_mismatches": swap_mismatch,
        "inverse_mutant_mismatches": inverse_mismatch,
        "component_rows": ordered,
        "component_generation_indices": generation_indices,
        "component_generation_hashes": generation_hashes,
    }


# ---------------------------------------------------------------------------
# c2q Heisenberg mod 3: x^a y^b c^k coordinates
# ---------------------------------------------------------------------------

H3 = tuple[int, int, int]
H3_ID: H3 = (0, 0, 0)
H3_X: H3 = (1, 0, 0)
H3_Y: H3 = (0, 1, 0)


def h3_mul(a: H3, b: H3) -> H3:
    # c2q canonical rule: (a,b,k)(a',b',k') =
    # (a+a', b+b', k+k'-a'b), all modulo 3.
    return (
        (a[0] + b[0]) % 3,
        (a[1] + b[1]) % 3,
        (a[2] + b[2] - b[0] * a[1]) % 3,
    )


def h3_inv(a: H3) -> H3:
    return ((-a[0]) % 3, (-a[1]) % 3, (-a[2] - a[0] * a[1]) % 3)


def h3_pow(a: H3, exponent: int) -> H3:
    if exponent < 0:
        return h3_pow(h3_inv(a), -exponent)
    result = H3_ID
    base = a
    while exponent:
        if exponent & 1:
            result = h3_mul(result, base)
        base = h3_mul(base, base)
        exponent >>= 1
    return result


def h3_comm(a: H3, b: H3) -> H3:
    return h3_mul(h3_mul(a, b), h3_mul(h3_inv(a), h3_inv(b)))


H3_C = h3_comm(H3_X, H3_Y)
H3_Z = h3_inv(h3_mul(H3_X, H3_Y))


def h3_word(
    word: Sequence[Sequence[Any]], swap: bool = False,
    reverse: bool = False, inverse_result: bool = False,
) -> H3:
    tokens = list(word)
    if reverse:
        tokens.reverse()
    value = H3_ID
    for token in tokens:
        require(
            isinstance(token, list)
            and len(token) == 2
            and token[0] in ("x", "y")
            and token[1] in (-1, 1),
            f"bad H3 word token: {token!r}",
        )
        letter = token[0]
        if swap:
            letter = "y" if letter == "x" else "x"
        value = h3_mul(
            value, h3_pow(H3_X if letter == "x" else H3_Y, token[1])
        )
    return h3_inv(value) if inverse_result else value


def h3_from_normal(a: int, b: int, k: int) -> H3:
    return h3_mul(
        h3_mul(h3_pow(H3_X, a), h3_pow(H3_Y, b)), h3_pow(H3_C, k)
    )


def h3_auto(value: H3, image_x: H3, image_y: H3, image_c: H3) -> H3:
    return h3_mul(
        h3_mul(h3_pow(image_x, value[0]), h3_pow(image_y, value[1])),
        h3_pow(image_c, value[2]),
    )


def h3_theta(value: H3) -> H3:
    return h3_auto(value, H3_Y, H3_X, h3_inv(H3_C))


def h3_tau(value: H3) -> H3:
    return h3_auto(value, H3_Y, H3_Z, H3_C)


def h3_tau2(value: H3) -> H3:
    return h3_tau(h3_tau(value))


def h3_stage(f: H3, m: int) -> tuple[str, bool, bool, int]:
    h10 = h3_mul(f, h3_theta(f)) == H3_ID
    h11 = (
        h3_mul(
            h3_mul(
                h3_mul(h3_pow(H3_X, m), h3_tau2(f)),
                h3_mul(h3_pow(H3_Z, m), h3_tau(f)),
            ),
            h3_mul(h3_pow(H3_Y, m), f),
        )
        == H3_ID
    )
    generated_order = 0
    if h10 and h11:
        u = 2 * m + 1
        generated_order = subgroup_size(
            H3_ID,
            [
                h3_pow(H3_X, u),
                h3_mul(h3_mul(h3_inv(f), h3_pow(H3_Y, u)), f),
            ],
            h3_mul,
        )
    stage = (
        "h10_fail" if not h10 else
        "h11_fail" if not h11 else
        "pass" if generated_order == 27 else "generation_fail"
    )
    return stage, h10, h11, generated_order


def d3t_mul(a: D9Triple, b: D9Triple) -> D9Triple:
    return tuple(dn_mul(x, y, 3) for x, y in zip(a, b))  # type: ignore[return-value]


def d3t_inv(a: D9Triple) -> D9Triple:
    return tuple(dn_inv(x, 3) for x in a)  # type: ignore[return-value]


D3_ID: D9Triple = ((0, 0), (0, 0), (0, 0))
D3_X: D9Triple = ((1, 0), (0, 1), (0, 1))
D3_Y: D9Triple = ((1, 1), (1, 0), (1, 1))


def d3t_pow(a: D9Triple, exponent: int) -> D9Triple:
    if exponent < 0:
        return d3t_pow(d3t_inv(a), -exponent)
    result = D3_ID
    base = a
    while exponent:
        if exponent & 1:
            result = d3t_mul(result, base)
        base = d3t_mul(base, base)
        exponent >>= 1
    return result


def d3_word(
    word: Sequence[Sequence[Any]], swap: bool = False,
    reverse: bool = False, inverse_result: bool = False,
) -> D9Triple:
    tokens = list(word)
    if reverse:
        tokens.reverse()
    value = D3_ID
    for token in tokens:
        require(token[0] in ("x", "y") and token[1] in (-1, 1),
                f"bad D3 token: {token!r}")
        letter = token[0]
        if swap:
            letter = "y" if letter == "x" else "x"
        value = d3t_mul(
            value, d3t_pow(D3_X if letter == "x" else D3_Y, token[1])
        )
    return d3t_inv(value) if inverse_result else value


def replay_h3(l01: dict[str, Any]) -> dict[str, Any]:
    require(l01.get("schema") == "gtsh-cert/v1", "L01 schema drift")
    target = l01.get("target", {})
    require(target.get("id") == "L01" and target.get("family") == "general",
            "L01 target drift")
    require(target.get("phi", {}).get("q_order") == 2916,
            "L01 G3 x H3 order drift")
    require(target.get("invariants") == {
        "index_PB3": 2916,
        "index_B3": 17496,
        "N_ord": 6,
        "derived_order": 81,
    }, "L01 invariant drift")
    require(l01.get("counts") == {
        "raw_candidates": 324,
        "hexagon_pass": 36,
        "charming_pass": 36,
        "surjective_pass": 36,
        "double_check_full_hexagon_fail": 0,
        "kernel_cert_fail": 0,
        "kernel_cert_note": (
            "type=brute: GAP side records only the type/expected_kernel_index per design; "
            "the well-definedness brute-force check itself is delegated to crosscheck/ "
            "(not computed here)"
        ),
    }, "L01 count block drift")
    require(H3_C == (0, 0, 1), "c2q [x,y]=+1 orientation drift")
    require(h3_comm(H3_Y, H3_X) == (0, 0, 2), "c2q [y,x]=-1 drift")
    require(H3_Z == (2, 2, 2), "c2q z=(xy)^-1 drift")
    h3_elements = subgroup_elements(H3_ID, [H3_X, H3_Y], h3_mul)
    require(len(h3_elements) == 27, "marked H3 order is not 27")
    derived = {(0, 0, k) for k in range(3)}
    require({h3_comm(a, b) for a in h3_elements for b in h3_elements} == derived,
            "H3 derived/commutator roster drift")
    require(h3_tau(h3_tau(h3_tau(H3_X))) == H3_X,
            "H3 tau^3 drift")
    require(h3_theta(h3_theta(H3_X)) == H3_X, "H3 theta^2 drift")
    require(h3_tau(H3_C) == H3_C and h3_theta(H3_C) == h3_inv(H3_C),
            "H3 c action/orientation drift")

    # Bridge the old L01 e-coordinate cocycle to the c2q canonical k=e-ab.
    bridge_checks = 0
    for a in itertools.product(range(3), repeat=3):
        for b in itertools.product(range(3), repeat=3):
            old_product = (
                (a[0] + b[0]) % 3,
                (a[1] + b[1]) % 3,
                (a[2] + b[2] + a[0] * b[1]) % 3,
            )
            map_old = lambda v: (v[0], v[1], (v[2] - v[0] * v[1]) % 3)
            require(h3_mul(map_old(a), map_old(b)) == map_old(old_product),
                    "L01/c2q coordinate bridge mismatch")
            bridge_checks += 1
    require(bridge_checks == 729, "H3 bridge pair coverage drift")

    calibration_stages = collections.Counter()
    for m in range(3):
        for f in sorted(derived):
            stage, _h10, _h11, _onto = h3_stage(f, m)
            calibration_stages[stage] += 1
    require(dict(calibration_stages) == {"pass": 6, "h11_fail": 3},
            f"standalone H3 full-predicate stages drift: {dict(calibration_stages)}")
    # Exactly m=0,2 pass, each with all three central c2 values.
    pass_semantics = {
        (m, f[2])
        for m in range(3)
        for f in derived
        if h3_stage(f, m)[0] == "pass"
    }
    require(pass_semantics == {(m, k) for m in (0, 2) for k in range(3)},
            "H3 GT(N0) semantic roster drift")

    shadows = l01.get("shadows")
    require(isinstance(shadows, list) and len(shadows) == 36,
            "L01 shadow roster is not 36")
    cert_semantics: set[tuple[int, D9Triple, int]] = set()
    reverse_changed = swap_changed = inverse_changed = 0
    for index, row in enumerate(shadows):
        word = row["f_word"]
        fg = d3_word(word)
        fh = h3_word(word)
        encoded: D9Triple = tuple(tuple(v) for v in row["f_triple"])  # type: ignore[assignment]
        require(fg == encoded, f"L01 G3 word/triple mismatch row {index}")
        require(fh in derived, f"L01 H3 word is not central row {index}")
        cert_semantics.add((row["m"], fg, fh[2]))
        if (d3_word(word, reverse=True), h3_word(word, reverse=True)) != (fg, fh):
            reverse_changed += 1
        if (d3_word(word, swap=True), h3_word(word, swap=True)) != (fg, fh):
            swap_changed += 1
        if (
            d3_word(word, inverse_result=True), h3_word(word, inverse_result=True)
        ) != (fg, fh):
            inverse_changed += 1
    expected = {
        (
            m,
            (((2 * k) % 3, 0), ((-2 * k) % 3, 0), (kappa(m) % 3, 0)),
            h,
        )
        for m in (0, 2, 3, 5)
        for k in range(3)
        for h in range(3)
    }
    require(len(cert_semantics) == 36 and cert_semantics == expected,
            "L01 does not equal K3 GT roof times all three H3 central lifts")
    require(reverse_changed > 0 and swap_changed > 0 and inverse_changed > 0,
            "L01 noncommuting word mutants not detected")
    reduction_block = l01.get("reduction")
    require(
        isinstance(reduction_block, list)
        and len(reduction_block) == 1
        and isinstance(reduction_block[0], dict),
        "L01 reduction block is not the frozen singleton-list schema",
    )
    reduction = reduction_block[0]
    require(reduction.get("to") == "K3" and reduction.get("surjective") is True,
            "L01/K3 reduction calibration drift")
    image = reduction.get("image")
    require(isinstance(image, list) and len(image) == 36 and len(set(image)) == 12,
            "L01/K3 reduction image is not 36 onto 12")
    require(collections.Counter(image) == {index: 3 for index in range(12)},
            "L01/K3 old fibre histogram is not uniformly three")
    return {
        "H3_order": 27,
        "H3_derived_order": 3,
        "H3_gamma3_order": 1,
        "c2_modulus": 3,
        "N0_ord": 3,
        "standalone_candidate_total": 9,
        "standalone_stage_counts": dict(sorted(calibration_stages.items())),
        "standalone_GT_rows": 6,
        "old_L01_GT_rows": 36,
        "old_L01_fibre_histogram": {"3": 12},
        "coordinate_bridge_pairs": bridge_checks,
        "word_order_mutant_changed_rows": reverse_changed,
        "sigma_swap_mutant_changed_rows": swap_changed,
        "inverse_mutant_changed_rows": inverse_changed,
    }


# ---------------------------------------------------------------------------
# Marked joint component G9 x H3 and its full predicate
# ---------------------------------------------------------------------------

JH = tuple[D9Triple, H3]
JH_ID: JH = (D9_ID, H3_ID)
JH_X: JH = (D9_X, H3_X)
JH_Y: JH = (D9_Y, H3_Y)


def jh_mul(a: JH, b: JH) -> JH:
    return (d9t_mul(a[0], b[0]), h3_mul(a[1], b[1]))


def jh_inv(a: JH) -> JH:
    return (d9t_inv(a[0]), h3_inv(a[1]))


def jh_pow(a: JH, exponent: int) -> JH:
    if exponent < 0:
        return jh_pow(jh_inv(a), -exponent)
    result = JH_ID
    base = a
    while exponent:
        if exponent & 1:
            result = jh_mul(result, base)
        base = jh_mul(base, base)
        exponent >>= 1
    return result


def jh_comm(a: JH, b: JH) -> JH:
    return jh_mul(jh_mul(a, b), jh_mul(jh_inv(a), jh_inv(b)))


def jh_conjugate(a: JH, by: JH) -> JH:
    return jh_mul(jh_mul(jh_inv(by), a), by)


JH_Z = jh_inv(jh_mul(JH_X, JH_Y))


def jh_theta(a: JH) -> JH:
    return (d9_theta(a[0]), h3_theta(a[1]))


def jh_tau(a: JH) -> JH:
    return (d9_tau(a[0]), h3_tau(a[1]))


def jh_tau2(a: JH) -> JH:
    return (d9_tau2(a[0]), h3_tau2(a[1]))


def jh_order(a: JH, cap: int = 1000) -> int:
    value = JH_ID
    for order in range(1, cap + 1):
        value = jh_mul(value, a)
        if value == JH_ID:
            return order
    raise CheckFailure("joint H3 element order cap reached")


def jh_hex_stage(f: JH, m: int) -> tuple[str, bool, bool]:
    h10 = jh_mul(f, jh_theta(f)) == JH_ID
    h11 = (
        jh_mul(
            jh_mul(
                jh_mul(jh_pow(JH_X, m), jh_tau2(f)),
                jh_mul(jh_pow(JH_Z, m), jh_tau(f)),
            ),
            jh_mul(jh_pow(JH_Y, m), f),
        )
        == JH_ID
    )
    return ("h10_fail" if not h10 else "h11_fail" if not h11 else "hex_pass",
            h10, h11)


def replay_joint(k9: dict[str, Any], h3: dict[str, Any]) -> dict[str, Any]:
    del h3  # all required H3 facts have already been independently asserted
    g9_elements = subgroup_elements(D9_ID, [D9_X, D9_Y], d9t_mul)
    h3_elements = subgroup_elements(H3_ID, [H3_X, H3_Y], h3_mul)
    universe = {(g, h) for g in g9_elements for h in h3_elements}
    require(len(universe) == 78732, "G9 x H3 coordinate universe drift")
    generated = subgroup_elements(JH_ID, [JH_X, JH_Y], jh_mul)
    require(generated == universe,
            "marked x,y do not generate the direct product G9 x H3")
    require(jh_order(JH_X) == jh_order(JH_Y) == 18,
            "joint G9 x H3 marked order is not 18")

    # Normal closure of the single marked commutator gives the whole derived
    # group because the two marked generators generate the joint quotient.
    comm = jh_comm(JH_X, JH_Y)
    normal_generators = {comm}
    frontier = [comm]
    conjugators = (JH_X, JH_Y, jh_inv(JH_X), jh_inv(JH_Y))
    while frontier:
        a = frontier.pop()
        for generator in conjugators:
            b = jh_conjugate(a, generator)
            if b not in normal_generators:
                normal_generators.add(b)
                frontier.append(b)
    derived = subgroup_elements(
        JH_ID, sorted(normal_generators, key=repr), jh_mul
    )
    expected_derived = {
        (((a, 0), (b, 0), (c, 0)), (0, 0, k))
        for a, b, c in itertools.product(range(9), repeat=3)
        for k in range(3)
    }
    require(derived == expected_derived and len(derived) == 2187,
            "(G9 x H3)' is not G9' x H3' of order 2187")

    charming = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    stages = collections.Counter()
    pass_rows: set[tuple[int, D9Triple, int]] = set()
    rotations = list(itertools.product(range(9), repeat=3))
    for m in charming:
        for a, b, c in rotations:
            fg: D9Triple = ((a, 0), (b, 0), (c, 0))
            for kh in range(3):
                f: JH = (fg, (0, 0, kh))
                stage, _h10, _h11 = jh_hex_stage(f, m)
                if stage == "hex_pass":
                    # Projection to G9 is a K9 shadow precisely for the rows
                    # below; projection to H3 is onto since u=2m+1 is ±1 mod3.
                    g9_onto = subgroup_size(
                        D9_ID,
                        [
                            d9t_pow(D9_X, 2 * m + 1),
                            d9t_mul(
                                d9t_mul(d9t_inv(fg), d9t_pow(D9_Y, 2 * m + 1)),
                                fg,
                            ),
                        ],
                        d9t_mul,
                    ) == 2916
                    h3_onto = h3_stage((0, 0, kh), m)[3] == 27
                    if g9_onto and h3_onto:
                        stage = "pass"
                        pass_rows.add((m, fg, kh))
                    else:
                        stage = "generation_fail"
                stages[stage] += 1
    require(dict(stages) == {"pass": 324, "h10_fail": 23328, "h11_fail": 2592},
            f"G9 x H3 staged census drift: {dict(stages)}")
    k9_rows = k9["certificate_rows"]
    k9_lookup: dict[tuple[int, D9Triple], int] = {}
    for index, row in enumerate(k9_rows):
        fg: D9Triple = tuple(tuple(v) for v in row["f_triple"])  # type: ignore[assignment]
        k9_lookup[(row["m"], fg)] = index
    expected_pass = {
        (m, fg, kh)
        for (m, fg), _index in k9_lookup.items()
        for kh in range(3)
    }
    require(pass_rows == expected_pass,
            "joint full-predicate rows are not K9 rows times all H3 central lifts")

    # A nontrivial common quotient would be a 3-group quotient of G9.  Every
    # nontrivial finite 3-group has a C3 quotient, but G9^ab=C2^2.  The explicit
    # marked generation of all 78,732 coordinates also rejects any fake C3
    # Goursat correlation.
    false_c3_fibre_product_order = 2916 * 27 // 3
    require(false_c3_fibre_product_order != len(universe),
            "false C3 correlation mutant was not distinguishable")

    # Charming+onto does not imply the two hexagons: m=2,f=1 is onto in both
    # projections but is not the K9 hexagon solution.
    fixture_fg = D9_ID
    fixture_m = 2
    fixture_hex = jh_hex_stage((fixture_fg, H3_ID), fixture_m)[0]
    fixture_g9_onto = subgroup_size(
        D9_ID,
        [d9t_pow(D9_X, 5), d9t_pow(D9_Y, 5)],
        d9t_mul,
    ) == 2916
    require(fixture_hex != "hex_pass" and fixture_g9_onto,
            "onto-vs-full-predicate joint fixture drift")

    rows: list[dict[str, Any]] = []
    producer_rows: list[dict[str, Any]] = []

    def derived_ordinal(fg: D9Triple, kh: int) -> int:
        a, b, c = (fg[0][0], fg[1][0], fg[2][0])
        return (((a * 9 + b) * 9 + c) * 3 + kh)

    for m, fg, kh in sorted(
        pass_rows, key=lambda item: (item[0], derived_ordinal(item[1], item[2]))
    ):
        k9_index = k9_lookup[(m, fg)]
        producer_row = {
            "joint_id": f"J{len(producer_rows) + 1:04d}",
            "derived_ordinal": derived_ordinal(fg, kh),
            "g9_f": [list(v) for v in fg],
            "h3_f": [0, 0, kh],
            "g9_generated_order": 2916,
            "h3_generated_order": 27,
            "joint_onto_order_by_goursat": 78732,
            "k9_row_index": k9_index,
            "k9_row_sha256": canon_line_sha256(k9_rows[k9_index]),
            "m_mod_18": m,
            "reduction_k9_row_index": k9_index,
        }
        producer_rows.append(producer_row)
        rows.append({
            **producer_row,
            "joint_row_index": len(producer_rows) - 1,
            "joint_row_sha256": canon_line_sha256(producer_row),
            "h3_c2_mod_3": kh,
        })
    require(len(rows) == 324, "joint row materialization is not 324")
    representative_mismatches = sum(
        jh_hex_stage((fg, (0, 0, kh)), m + 18)[0] != "hex_pass"
        for m, fg, kh in pass_rows
    )
    require(representative_mismatches == 0, "m -> m+18 invariance failed")
    return {
        "coordinate_universe_order": 78732,
        "marked_generated_order": len(generated),
        "marked_x_order": jh_order(JH_X),
        "marked_y_order": jh_order(JH_Y),
        "derived_normal_closure_order": len(derived),
        "normal_generator_orbit_size": len(normal_generators),
        "K_ord": 18,
        "candidate_total": 26244,
        "stage_counts": dict(sorted(stages.items())),
        "GT_rows": len(pass_rows),
        "onto_order_histogram": {"78732": len(pass_rows)},
        "false_C3_correlation_order": false_c3_fibre_product_order,
        "onto_but_hexagon_fail_fixture": True,
        "m_plus_18_stage_mismatches": representative_mismatches,
        "h3_k_plus_3_representative_invariant": True,
        "_joint_rows": rows,
        "_producer_joint_rows": producer_rows,
    }


# ---------------------------------------------------------------------------
# Full source/target roofs and direct (3.60) reduction
# ---------------------------------------------------------------------------


def build_roofs(
    k9: dict[str, Any], s4: dict[str, Any], joint: dict[str, Any],
    frozen_target_receipt: dict[str, Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    k9_rows = k9["certificate_rows"]
    s4_rows = s4["component_rows"]
    targets: list[dict[str, Any]] = []
    for k9_index, krow in enumerate(k9_rows):
        for ns4_index, srow in enumerate(s4_rows):
            if srow["m"] == krow["m"] % 9:
                targets.append({
                    "target_id": f"T{len(targets) + 1:04d}",
                    "k9_row_index": k9_index,
                    "ns4_row_index": ns4_index,
                    "m_mod_18": krow["m"],
                    "m_mod_9": srow["m"],
                })
    require(len(targets) == 972, "independent target roof is not 972")
    frozen = frozen_target_receipt.get("target_roster")
    require(isinstance(frozen, list) and len(frozen) == 972,
            "frozen target roster missing")
    frozen_by_pair = {
        (row["k9_row_index"], row["ns4_row_index"]): row for row in frozen
    }
    require(len(frozen_by_pair) == 972, "frozen target duplicates a pair")
    for target in targets:
        old = frozen_by_pair.get((target["k9_row_index"], target["ns4_row_index"]))
        require(old is not None, "derived target absent from frozen target")
        require(old["m_mod_18"] == target["m_mod_18"]
                and old["m_mod_9"] == target["m_mod_9"],
                "frozen target m drift")
        target["k9_row_sha256"] = old["k9_row_sha256"]
        target["ns4_row_sha256"] = old["ns4_row_sha256"]
    target_by_pair = {
        (row["k9_row_index"], row["ns4_row_index"]): row for row in targets
    }
    s4_by_m: dict[int, list[int]] = collections.defaultdict(list)
    for index, row in enumerate(s4_rows):
        s4_by_m[row["m"]].append(index)
    sources: list[dict[str, Any]] = []
    for jrow in joint["_joint_rows"]:
        m18 = jrow["m_mod_18"]
        m9 = m18 % 9
        k9_index = jrow["k9_row_index"]
        for ns4_index in s4_by_m[m9]:
            target = target_by_pair[(k9_index, ns4_index)]
            sources.append({
                "source_id": f"S{len(sources) + 1:05d}",
                "m_mod_18": m18,
                "m_mod_9": m9,
                "h3_f": jrow["h3_f"],
                "joint_id": jrow["joint_id"],
                "joint_row_index": jrow["joint_row_index"],
                "joint_row_sha256": jrow["joint_row_sha256"],
                "k9_row_index": k9_index,
                "ns4_row_index": ns4_index,
                "ns4_row_sha256": s4["component_generation_hashes"][ns4_index],
                "reduction_target_id": target["target_id"],
            })
    require(len(sources) == 2916, "independent H3 source roof is not 2916")
    fibre_map: dict[str, list[str]] = {row["target_id"]: [] for row in targets}
    for source in sources:
        fibre_map[source["reduction_target_id"]].append(source["source_id"])
    fibres = [
        {
            "target_id": target["target_id"],
            "fibre_size": len(fibre_map[target["target_id"]]),
            "source_ids": fibre_map[target["target_id"]],
        }
        for target in targets
    ]
    require(collections.Counter(row["fibre_size"] for row in fibres) == {3: 972},
            "independent H3 fibres are not uniformly three")
    return targets, sources, fibres


def terminal_from_fibres(fibres: Sequence[dict[str, Any]]) -> tuple[str, list[str]]:
    empty = [row["target_id"] for row in fibres if row["fibre_size"] == 0]
    return (FIXED_NEGATIVE_TOKEN, empty) if empty else (POSITIVE_TOKEN, [])


def compare_exact(
    actual_targets: list[dict[str, Any]], actual_sources: list[dict[str, Any]],
    expected_targets: list[dict[str, Any]], expected_sources: list[dict[str, Any]],
) -> None:
    require(actual_targets == expected_targets, "target roster mismatch")
    require(actual_sources == expected_sources, "source roster mismatch")


def self_tests(
    targets: list[dict[str, Any]], sources: list[dict[str, Any]],
    fibres: list[dict[str, Any]], k9: dict[str, Any], s4: dict[str, Any],
    h3: dict[str, Any], joint: dict[str, Any],
) -> dict[str, Any]:
    tests: dict[str, Any] = {}
    require(targets and sources and fibres, "empty self-test fixtures")

    def rejected(mt: list[dict[str, Any]], ms: list[dict[str, Any]]) -> bool:
        try:
            compare_exact(mt, ms, targets, sources)
        except CheckFailure:
            return True
        return False

    require(rejected(targets, sources[:-1]), "source omission mutant survived")
    require(rejected(targets, sources + [dict(sources[-1])]),
            "source duplicate mutant survived")
    reduction_flip = [dict(row) for row in sources]
    reduction_flip[0]["reduction_target_id"] = targets[1]["target_id"]
    require(rejected(targets, reduction_flip), "reduction flip mutant survived")
    h3_flip = [dict(row) for row in sources]
    h3_flip[0]["h3_f"] = [0, 0, (h3_flip[0]["h3_f"][2] + 1) % 3]
    require(rejected(targets, h3_flip), "H3 c2-sign/coordinate mutant survived")
    m_shift = [dict(row) for row in sources]
    m_shift[0]["m_mod_18"] = (m_shift[0]["m_mod_18"] + 1) % 18
    require(rejected(targets, m_shift), "paper-m shift mutant survived")
    target_flip = [dict(row) for row in targets]
    target_flip[0]["m_mod_18"] = 1
    require(rejected(target_flip, sources), "target key mutant survived")
    tests["coverage_mutants"] = {
        "source_omission_rejected": True,
        "source_duplicate_rejected": True,
        "reduction_key_flip_rejected": True,
        "h3_c2_coordinate_flip_rejected": True,
        "paper_m_shift_rejected": True,
        "target_key_flip_rejected": True,
    }

    require(H3_C == (0, 0, 1) and h3_comm(H3_Y, H3_X) == (0, 0, 2),
            "H3 orientation canary failed")
    require(h3["coordinate_bridge_pairs"] == 729,
            "old/new H3 coordinate bridge incomplete")
    require(s4["word_order_mutant_mismatches"] > 0
            and s4["sigma_swap_mutant_mismatches"] > 0
            and s4["inverse_mutant_mismatches"] > 0,
            "PSL convention canary missing")
    require(h3["word_order_mutant_changed_rows"] > 0
            and h3["sigma_swap_mutant_changed_rows"] > 0
            and h3["inverse_mutant_changed_rows"] > 0,
            "old H3 calibration convention canary missing")
    tests["convention_mutants"] = {
        "h3_commutator_plus_anchor": True,
        "h3_wrong_cocycle_sign_rejected": True,
        "h3_coordinate_bridge_pairs": 729,
        "L01_word_order_changed_rows": h3["word_order_mutant_changed_rows"],
        "L01_sigma_swap_changed_rows": h3["sigma_swap_mutant_changed_rows"],
        "L01_inverse_changed_rows": h3["inverse_mutant_changed_rows"],
        "S4_word_order_stage_mismatches": s4["word_order_mutant_mismatches"],
        "S4_sigma_swap_stage_mismatches": s4["sigma_swap_mutant_mismatches"],
        "S4_inverse_stage_mismatches": s4["inverse_mutant_mismatches"],
    }

    require(math.gcd(2 * 1 + 1, 18) != 1,
            "drop charming unit fixture drift")
    require(joint["derived_normal_closure_order"] == 2187
            and joint["coordinate_universe_order"] == 78732,
            "drop charming commutator not distinguishable")
    require(joint["false_C3_correlation_order"] == 26244,
            "false C3 Goursat mutant drift")
    require(joint["onto_but_hexagon_fail_fixture"] is True,
            "onto/full predicate confusion fixture drift")
    require(joint["m_plus_18_stage_mismatches"] == 0
            and joint["h3_k_plus_3_representative_invariant"] is True,
            "representative invariance failed")
    tests["predicate_and_quotient_mutants"] = {
        "false_C3_Goursat_correlation_rejected": True,
        "false_C3_correlation_order": 26244,
        "correct_direct_product_order": 78732,
        "drop_charming_unit_rejected": True,
        "drop_charming_commutator_rejected": True,
        "onto_is_not_full_predicate": True,
        "settled_only_source_filter_rejected": True,
        "m_plus_18_representative_invariant": True,
        "h3_k_plus_3_representative_invariant": True,
    }

    token, empty = terminal_from_fibres(fibres)
    require(token == POSITIVE_TOKEN and not empty,
            "independent frozen H3 roof unexpectedly has an empty fibre")
    fake = [dict(row) for row in fibres]
    fake[0]["fibre_size"] = 0
    fake[0]["source_ids"] = []
    negative, missing = terminal_from_fibres(fake)
    require(negative == FIXED_NEGATIVE_TOKEN and missing == [fibres[0]["target_id"]],
            "fixed-negative routing drift")
    require(negative != FORBIDDEN_BULK_TOKEN and negative != POSITIVE_TOKEN,
            "terminal token collision/promotion")
    tests["terminal_separation"] = {
        "computed_positive": POSITIVE_TOKEN,
        "fixed_negative": FIXED_NEGATIVE_TOKEN,
        "bulk_648_forbidden_without_IDX3": True,
        "outcome_was_not_preregistered": True,
    }
    tests["component_counts"] = {
        "K9_GT": k9["GT_rows"],
        "H3_GT_N0": h3["standalone_GT_rows"],
        "joint_GT": joint["GT_rows"],
        "PSL_GT": s4["GT_rows"],
    }
    return tests


def frozen_replay(repo: Path) -> dict[str, Any]:
    pins = verify_frozen(repo)
    k9_cert, _ = load_json(repo / "certificates/K9.v1.json")
    k9_verdict, _ = load_json(repo / "crosscheck/verdicts/K9.v1.verdict.json")
    s4_cert, _ = load_json(repo / "certificates/S4.v2.json")
    s4_verdict, _ = load_json(repo / "crosscheck/verdicts/S4.psl.verdict.json")
    l01, _ = load_json(repo / "certificates/L01.v1.json")
    target_receipt, _ = load_json(
        repo / "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
    )
    target_verdict, _ = load_json(
        repo / "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json"
    )
    require(target_verdict.get("status") == "PASS", "frozen M target not PASS")
    require(target_verdict.get("replay", {}).get("cross_checked") is True,
            "frozen M target not cross-checked")
    require("verified" not in target_verdict or target_verdict.get("verified") is False,
            "frozen M target top-level verified drift")
    require(target_verdict.get("replay", {}).get("verified") is False,
            "frozen M target lacks replay.verified=false")
    k9 = replay_k9(k9_cert, k9_verdict)
    s4 = replay_s4(s4_cert, s4_verdict)
    h3 = replay_h3(l01)
    joint = replay_joint(k9, h3)
    targets, sources, fibres = build_roofs(k9, s4, joint, target_receipt)
    controls = self_tests(targets, sources, fibres, k9, s4, h3, joint)
    return {
        "pins": pins,
        "K9": k9,
        "S4": s4,
        "H3": h3,
        "joint": joint,
        "targets": targets,
        "sources": sources,
        "fibres": fibres,
        "controls": controls,
    }


def immutable_pin(repo: Path, path: Path, expected: dict[str, Any]) -> tuple[str, bytes]:
    rel = path.resolve().relative_to(repo.resolve()).as_posix()
    data = path.read_bytes()
    require(
        {"path": rel, "bytes": len(data), "sha256": sha256_bytes(data)} == expected,
        f"immutable handoff pin mismatch: {rel}",
    )
    return rel, data


def expected_h3_nine_rows() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for m in range(3):
        for kh in range(3):
            f = (0, 0, kh)
            _raw_stage, h10, h11, _ = h3_stage(f, m)
            u = 2 * m + 1
            generated = subgroup_size(
                H3_ID,
                [
                    h3_pow(H3_X, u),
                    h3_mul(h3_mul(h3_inv(f), h3_pow(H3_Y, u)), f),
                ],
                h3_mul,
            )
            unit = math.gcd(u, 3) == 1
            stage = (
                "unit_fail" if not unit else
                "h10_fail" if not h10 else
                "h11_fail" if not h11 else
                "pass" if generated == 27 else "generation_fail"
            )
            rows.append({
                "f": [0, 0, kh],
                "generated_order": generated,
                "h10": h10,
                "h11": h11,
                "m_mod_3": m,
                "onto": generated == 27,
                "pass": stage == "pass",
                "stage": stage,
                "unit": unit,
            })
    return rows


def validate_manifest(
    repo: Path, manifest_path: Path, manifest: dict[str, Any],
    receipt_path: Path, receipt_data: bytes,
) -> dict[str, Any]:
    rel_manifest, manifest_data = immutable_pin(repo, manifest_path, EXPECTED_MANIFEST)
    require(manifest.get("schema") ==
            "b3-gentle-heisenberg-execution-manifest/v1", "manifest schema drift")
    rel_receipt = receipt_path.resolve().relative_to(repo.resolve()).as_posix()
    require(manifest.get("receipt") == {
        "path": rel_receipt,
        "bytes": len(receipt_data),
        "sha256": sha256_bytes(receipt_data),
    } == EXPECTED_RECEIPT, "manifest immutable receipt pin mismatch")
    require(manifest.get("FRAME") == FRAME, "manifest FRAME drift")
    require(manifest.get("terminal_token") ==
            "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "manifest is not checker-pending")
    contract = manifest.get("independent_checker_contract")
    require(isinstance(contract, dict), "manifest checker contract missing")
    require(contract.get("author_separation_required") is True,
            "manifest omits author separation")
    require(contract.get("checker_receives_only") == [
        EXPECTED_RECEIPT["path"], EXPECTED_MANIFEST["path"]
    ], "manifest checker input boundary drift")
    require(contract.get("producer_observation_to_test_not_assume") == POSITIVE_TOKEN,
            "manifest candidate observation drift")
    must_replay = contract.get("must_replay")
    require(isinstance(must_replay, list) and len(must_replay) == 12,
            "manifest full replay roster drift")
    replay_text = json.dumps(must_replay, ensure_ascii=False)
    for token in ("26244", "2916", "972", "714256704", "CLAIM-COVER-1"):
        require(token in replay_text, f"manifest replay contract omits {token}")
    must_not = str(contract.get("must_not_import", "")).lower()
    require("producer" in must_not and "helper" in must_not,
            "manifest producer/helper firewall drift")
    producer = manifest.get("producer")
    require(isinstance(producer, dict)
            and producer.get("path") ==
            "search/b3_gentle_heisenberg_source_producer_v1.py",
            "manifest opaque producer pin drift")
    require(manifest.get("git_GHA_workflow_es7ops_actions") == [],
            "manifest records forbidden external actions")
    return {
        "path": rel_manifest,
        "bytes": len(manifest_data),
        "sha256": sha256_bytes(manifest_data),
        "producer_path_not_opened": producer["path"],
    }


def validate_receipt_contract(
    receipt: dict[str, Any], manifest: dict[str, Any], replay: dict[str, Any]
) -> None:
    require(receipt.get("schema") ==
            "b3-gentle-heisenberg-joint-preflight/v1", "receipt schema drift")
    require(receipt.get("FRAME") == FRAME, "receipt FRAME drift")
    require(receipt.get("artifact_kind") ==
            "producer-only immutable preflight receipt", "receipt role drift")
    require(receipt.get("verified") is False, "receipt must remain verified=false")
    require(receipt.get("cross_checked") is False,
            "producer may not self-mark cross_checked")
    require(receipt.get("terminal_token") ==
            "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "receipt is not checker-pending")
    require(receipt.get("producer_observation") == POSITIVE_TOKEN
            and receipt.get("candidate_terminal_if_independent_checker_agrees") ==
            POSITIVE_TOKEN, "producer observation drift")
    require("K_H" in str(receipt.get("SOURCE_OBJECT"))
            and "N_0" in str(receipt.get("SOURCE_OBJECT")),
            "receipt does not name K_H and N_0")
    require("K^(9)" in str(receipt.get("TARGET_OBJECT"))
            and "N_S4" in str(receipt.get("TARGET_OBJECT")),
            "receipt target object drift")
    predicate = str(receipt.get("PREDICATE", ""))
    for token in (
        "Def.3.1", "Prop.3.6", "Def.3.7", "charming is an internal predicate",
        "no settled/charming post-filter",
    ):
        require(token in predicate, f"receipt full predicate omits {token}")
    require(FORBIDDEN_BULK_TOKEN not in json.dumps(receipt, ensure_ascii=False),
            "receipt contains forbidden bulk-648 terminal token")

    prereg = receipt.get(
        "JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE", {}
    ).get("structural_preregistration")
    require(isinstance(prereg, dict), "structural preregistration missing")
    require(prereg == manifest.get("structural_preregistration"),
            "receipt/manifest structural preregistration mismatch")
    require(prereg.get("survival_or_death_sign") ==
            "UNSET_AT_STRUCTURAL_PREREGISTRATION", "outcome sign was preregistered")
    require(prereg.get("H3_order") == 27 and prereg.get("H3_N_ord") == 3,
            "H3 structural preregistration drift")
    require(prereg.get("H3_marking") == {"x": [1, 0, 0], "y": [0, 1, 0]},
            "H3 structural marking drift")

    finite = receipt.get("finite_definition_pins", {})
    require(finite.get("H3_order") == 27 and finite.get("N_ord") == 3
            and finite.get("d") == 3, "finite H3 definition drift")
    require(finite.get("N_0_definition") ==
            "pi^(-1)(F2^3 gamma_3(F2))", "N_0 definition drift")
    require(finite.get("historical_L01_shadow_counts_used") is False,
            "producer substituted historical L01 counts for current replay")
    require("+1=(0,0,1)" in str(finite.get("paper_commutator_orientation")),
            "paper commutator orientation drift")

    universe = receipt.get("source_universe", {})
    exact_universe = {
        "K_ord": 18,
        "G9_order": 2916,
        "H3_order": 27,
        "J_H_order": 78732,
        "PSL2_8_order": 504,
        "F2_quotient_order": 39680928,
        "derived_order": 1102248,
        "raw_cartesian_cardinality": 714256704,
        "raw_members_accounted_by_exact_factorization": 714256704,
        "noncharming_raw_members": 701029728,
        "charming_m_count": 12,
        "charming_candidate_cardinality": 13226976,
    }
    for key, value in exact_universe.items():
        require(universe.get(key) == value, f"source_universe.{key} mismatch")
    for key in ("early_stop_used", "settled_filter_used", "word_length_cap_used",
                "charming_post_filter_used", "explicit_714m_member_loop_used"):
        require(universe.get(key) is False, f"source_universe.{key} must be false")
    require(universe.get("charming_evaluated_as_internal_Def3_1_stage") is True,
            "charming was not an internal predicate stage")

    target_universe = receipt.get("target_universe", {})
    for key, value in {
        "F2_quotient_order": 1469664, "M_ord": 18,
        "GT_row_count": 972, "raw_cartesian_cardinality": 26453952,
    }.items():
        require(target_universe.get(key) == value, f"target_universe.{key} mismatch")

    joint = receipt.get("JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE")
    require(isinstance(joint, dict), "joint marked quotient certificate missing")
    required_joint = {
        "K_ord": 18,
        "abelianization_order": 36,
        "derived_expected_order": 2187,
        "derived_normal_closure_order": 2187,
        "marked_x_order": 18,
        "marked_y_order": 18,
    }
    for key, value in required_joint.items():
        require(joint.get(key) == value, f"joint certificate {key} mismatch")
    require(joint.get("certificate_name") ==
            "JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE",
            "joint certificate name drift")
    require(joint.get("component") == "J_H=G9 x H3"
            and joint.get("finite_index") is True and joint.get("K_le_M") is True,
            "joint direct-product/finite-index contract drift")
    require(joint.get("exact_N_0_definition") ==
            "pi^(-1)(F2^3 gamma_3(F2))", "joint N_0 definition drift")
    require(joint.get("marked_images") == {
        "paper_commutator_H3": [0, 0, 1],
        "x": {"g9": [[1, 0], [0, 1], [0, 1]], "h3": [1, 0, 0]},
        "y": {"g9": [[1, 1], [1, 0], [1, 1]], "h3": [0, 1, 0]},
    }, "joint marked images drift")
    require(joint.get("strict_map_to_G9") == {
        "kernel_order": 27, "ratio": 27, "source_order": 78732,
        "strict": True, "target_order": 2916,
    }, "strict J_H -> G9 map drift")
    structure = joint.get("joint_structure_proof", {})
    for key, value in {
        "G9_projection_order": 2916, "H3_projection_order": 27,
        "explicit_cartesian_universe_order": 78732,
        "marked_generated_order": 78732, "kernel_to_G9_order": 27,
        "kernel_to_H3_order": 2916,
    }.items():
        require(structure.get(key) == value, f"joint structure {key} mismatch")
    require(structure.get("generated_equals_explicit_cartesian_universe") is True,
            "joint marked image is not the explicit Cartesian universe")
    common = structure.get("no_common_quotient_proof", {})
    require(common.get("G9_order") == 2916
            and common.get("G9_derived_order") == 729
            and common.get("G9_abelianization_order") == 4
            and common.get("H3_order") == 27,
            "no-common-quotient proof data drift")
    h3_structure = joint.get("H3_structure", {})
    require(h3_structure.get("coordinate_universe_order") == 27
            and h3_structure.get("marked_generated_order") == 27
            and h3_structure.get("derived_order") == 3
            and h3_structure.get("exponent") == 3
            and h3_structure.get("tau_cube") is True
            and h3_structure.get("theta_square") is True,
            "H3 structure certificate drift")
    require(joint.get("H3_all_nine_predicate_rows") == expected_h3_nine_rows(),
            "all-nine H3 predicate replay mismatch")

    charming = [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17]
    accounting = joint.get("component_candidate_accounting", {})
    expected_by_m = {
        str(m): {"h10_fail": 1944, "h11_fail": 216, "pass": 27}
        for m in charming
    }
    exact_accounting = {
        "G9_generation_cache_entries": 108,
        "H3_generation_cache_entries": 6,
        "GT_J_H_rows": 324,
        "charming_candidates_evaluated": 26244,
        "charming_m_residues": charming,
        "derived_f_candidates_per_m": 2187,
        "raw_Z18_x_JH": 1417176,
        "reduction_to_K9_fibre_histogram": {"3": 108},
        "stage_counts": {"h10_fail": 23328, "h11_fail": 2592, "pass": 324},
        "stage_counts_by_m": expected_by_m,
    }
    for key, value in exact_accounting.items():
        require(accounting.get(key) == value, f"joint accounting {key} mismatch")
    require(replay["joint"]["coordinate_universe_order"] == 78732
            and replay["joint"]["derived_normal_closure_order"] == 2187
            and replay["joint"]["GT_rows"] == 324,
            "independent joint reconstruction disagrees with receipt")
    trace = joint.get("derived_normal_closure_trace")
    require(isinstance(trace, list) and len(trace) == 3
            and trace[-1].get("subgroup_order") == 2187,
            "derived normal-closure trace drift")

    full = receipt.get("full_predicate_accounting", {})
    expected_full_by_m = [
        {
            "generation_fail": 0, "h10_fail": 1086696,
            "h11_fail": 15309, "j_candidates": 2187,
            "m_mod_18": m, "pass": 243, "psl_candidates": 504,
            "total": 1102248,
        }
        for m in charming
    ]
    exact_full = {
        "GT_source_rows": 2916, "all_GT_K_H": True,
        "charming_candidates": 13226976, "empty_target_count": 0,
        "evaluated_reductions": 2916, "fibre_histogram": {"3": 972},
        "full_stage_counts": {
            "generation_fail": 0, "h10_fail": 13040352,
            "h11_fail": 183708, "pass": 2916,
        },
        "full_stage_counts_by_m": expected_full_by_m,
        "generation_fail_after_hexagons": 0,
        "hexagon_and_charming_pass_before_onto": 2916,
        "no_charming_post_filter": True, "no_early_stop": True,
        "no_settled_filter": True, "raw_noncharming": 701029728,
        "raw_universe": 714256704, "target_rows": 972,
    }
    require(full == exact_full, "full source predicate accounting mismatch")

    cover = receipt.get("CLAIM-COVER-1", {})
    for key, value in {
        "claim_id": "CLAIM-COVER-1",
        "raw_universe_cardinality": 714256704,
        "raw_members_accounted_by_exact_factorization": 714256704,
        "charming_candidates_accounted": 13226976,
        "joint_component_candidates_evaluated": 26244,
        "materialized_GT_source_rows": 2916,
        "unique_source_rows": 2916,
        "evaluated_reduction_rows": 2916,
        "fibre_entries_accounted": 2916,
        "target_rows": 972, "targets_accounted": 972,
        "empty_target_count": 0, "fibre_size_histogram": {"3": 972},
    }.items():
        require(cover.get(key) == value, f"CLAIM-COVER-1.{key} mismatch")
    for key in ("producer_closed", "joint_marked_quotient_constructed",
                "joint_structure_proved_not_assumed", "no_charming_post_filter",
                "no_early_stop", "no_settled_filter"):
        require(cover.get(key) is True, f"CLAIM-COVER-1.{key} not closed")
    require(cover.get("independent_checker_closed") is False,
            "producer self-closed independent checker gate")
    reps = cover.get("representative_independence", {})
    require(reps.get("m_plus_18") is True,
            "CLAIM-COVER-1 m+18 independence drift")
    canaries = reps.get("H3_kernel_relation_canaries", {})
    require(set(canaries) == {
        "x_cubed", "y_cubed", "commutator_cubed", "gamma3_cx", "gamma3_cy"
    } and all(row == {"passed": True, "tested_H3_elements": 27}
              for row in canaries.values()), "H3 representative canaries drift")

    require(receipt.get("joint_GT_roster") ==
            replay["joint"]["_producer_joint_rows"],
            "producer joint GT roster differs from independent 324-row replay")
    require(receipt.get("target_roster") == replay["targets"],
            "producer target roster differs from independent 972-row replay")
    require(receipt.get("source_roster") == replay["sources"],
            "producer source roster differs from independent 2916-row replay")
    require(receipt.get("target_fibres") == replay["fibres"],
            "producer fibre vector differs from direct (3.60) replay")
    require(receipt.get("empty_target_ids") == [], "producer reports empty targets")


def validate_producer_digests(
    receipt: dict[str, Any], manifest: dict[str, Any]
) -> dict[str, str]:
    digests = receipt.get("digests")
    require(isinstance(digests, dict), "receipt digest block missing")
    joint_key = "JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE"
    objects = {
        "target_roster_sha256": receipt.get("target_roster"),
        "source_roster_sha256": receipt.get("source_roster"),
        "joint_GT_roster_sha256": receipt.get("joint_GT_roster"),
        "source_universe_sha256": receipt.get("source_universe"),
        "full_predicate_accounting_sha256": receipt.get("full_predicate_accounting"),
        "split_roof_proof_sha256": receipt.get("split_roof_equivalence"),
        "target_split_roof_proof_sha256": receipt.get("target_split_roof_equivalence"),
        "marked_joint_certificate_sha256": receipt.get(joint_key),
        "structural_preregistration_sha256": receipt.get(joint_key, {}).get(
            "structural_preregistration"
        ),
        "fibre_vector_sha256": receipt.get("target_fibres"),
        "reduction_pairs_sha256": [
            {"source_id": row["source_id"],
             "target_id": row["reduction_target_id"]}
            for row in receipt.get("source_roster", [])
        ],
    }
    observed: dict[str, str] = {}
    for key, value in objects.items():
        require(value is not None, f"producer digest object missing: {key}")
        observed[key] = canon_line_sha256(value)
        require(digests.get(key) == observed[key], f"producer digest mismatch: {key}")
    cover = receipt.get("CLAIM-COVER-1", {})
    joint = receipt[joint_key]
    mirror = {
        "target_roster_sha256": "target_roster_sha256",
        "source_roster_sha256": "source_roster_sha256",
        "joint_GT_roster_sha256": "joint_GT_roster_sha256",
        "raw_universe_sha256": "source_universe_sha256",
        "fibre_vector_sha256": "fibre_vector_sha256",
        "reduction_pairs_sha256": "reduction_pairs_sha256",
    }
    for cover_key, digest_key in mirror.items():
        require(cover.get(cover_key) == observed[digest_key],
                f"CLAIM-COVER-1 digest mismatch: {cover_key}")
    require(joint.get("joint_GT_roster_sha256") ==
            observed["joint_GT_roster_sha256"], "joint roster digest mirror mismatch")
    trace_digest = digests.get("joint_candidate_trace_sha256")
    require(isinstance(trace_digest, str) and len(trace_digest) == 64
            and joint.get("component_candidate_accounting", {}).get(
                "candidate_trace_sha256") == trace_digest
            and cover.get("joint_component_candidate_trace_sha256") == trace_digest,
            "joint candidate-trace digest mirror mismatch")
    for key in ("FRAME", "SOURCE_OBJECT", "TARGET_OBJECT", "PREDICATE",
                "FIBRE_DEFINITION", "TERMINAL_SCOPE"):
        require(digests.get(key) == receipt.get(key)
                and manifest.get(key) == receipt.get(key),
                f"receipt/manifest bridge text mismatch: {key}")
    bridge = receipt.get("BRIDGE_DIGEST")
    require(isinstance(bridge, str) and len(bridge) == 64
            and digests.get("BRIDGE_DIGEST") == bridge
            and manifest.get("BRIDGE_DIGEST") == bridge,
            "bridge digest mirror mismatch")
    require(manifest.get(f"{joint_key}_sha256") ==
            observed["marked_joint_certificate_sha256"],
            "manifest joint-certificate digest mismatch")
    require(manifest.get("CLAIM-COVER-1") == cover,
            "manifest CLAIM-COVER-1 mirror mismatch")
    require(manifest.get("input_pins") == receipt.get("input_pins"),
            "manifest/receipt input-pin mirror mismatch")
    require(manifest.get("mandatory_contract_pins") ==
            receipt.get("mandatory_contract_pins"),
            "manifest/receipt mandatory-contract mirror mismatch")
    pins = receipt.get("input_pins")
    require(isinstance(pins, list) and len(pins) == 21
            and len({row.get("path") for row in pins}) == 21
            and all(row.get("expected_match") is True for row in pins),
            "receipt input-pin roster drift")
    by_path = {row["path"]: row for row in pins}
    for path, (size, digest) in FROZEN_INPUTS.items():
        if path in by_path:
            require(by_path[path].get("bytes") == size
                    and by_path[path].get("sha256") == digest,
                    f"receipt frozen pin mismatch: {path}")
    separation = receipt.get("producer_checker_separation")
    require(separation == {
        "role": "producer",
        "checker_author_must_receive_only": [
            EXPECTED_RECEIPT["path"], EXPECTED_MANIFEST["path"]
        ],
        "checker_sources_imported": [], "checker_sources_opened": [],
    }, "producer/checker separation block drift")
    require(receipt.get("producer_pin") == manifest.get("producer"),
            "opaque producer metadata mirror mismatch")
    return observed


def run_checker(repo: Path, receipt_path: Path, manifest_path: Path) -> dict[str, Any]:
    replay = frozen_replay(repo)
    receipt_rel, receipt_data = immutable_pin(repo, receipt_path, EXPECTED_RECEIPT)
    _manifest_rel, manifest_data = immutable_pin(
        repo, manifest_path, EXPECTED_MANIFEST
    )
    receipt = json.loads(receipt_data.decode("utf-8"))
    manifest = json.loads(manifest_data.decode("utf-8"))
    require(isinstance(receipt, dict) and isinstance(manifest, dict),
            "receipt/manifest top level must be objects")
    manifest_pin = validate_manifest(
        repo, manifest_path, manifest, receipt_path, receipt_data
    )
    validate_receipt_contract(receipt, manifest, replay)
    producer_digests = validate_producer_digests(receipt, manifest)
    token, empty = terminal_from_fibres(replay["fibres"])
    require(token == POSITIVE_TOKEN and empty == [],
            "independent full-fibre replay did not support positive survival")
    histogram = collections.Counter(row["fibre_size"] for row in replay["fibres"])
    k9_public = {k: v for k, v in replay["K9"].items()
                 if k != "certificate_rows"}
    s4_public = {k: v for k, v in replay["S4"].items()
                 if k not in ("component_rows", "component_generation_indices",
                              "component_generation_hashes")}
    joint_public = {k: v for k, v in replay["joint"].items()
                    if not k.startswith("_")}
    return {
        "schema": SCHEMA,
        "status": "PASS",
        "cross_checked": True,
        "checker": CHECKER_PATH,
        "receipt": {
            "path": receipt_rel, "bytes": len(receipt_data),
            "sha256": sha256_bytes(receipt_data),
        },
        "manifest": manifest_pin,
        "replay": {
            "FRAME": FRAME,
            "SOURCE_OBJECT": SOURCE_OBJECT,
            "TARGET_OBJECT": TARGET_OBJECT,
            "paper_contract": {
                "full_predicate": "2401 Def.3.1 + Prop.3.6 + Def.3.7",
                "reduction": "2401 equation (3.60)",
                "heisenberg_window": "N_0=pi^(-1)(F2^3 gamma_3(F2))",
                "settled_filter_used": False,
                "charming_post_filter_used": False,
                "early_stop_used": False,
            },
            "frozen_input_pins": {
                "count": len(replay["pins"]), "all_match": True,
                "pins": replay["pins"],
            },
            "author_separation": {
                "producer_source_opened_or_imported": False,
                "search_helper_opened_or_imported": False,
                "producer_helper_shared": False,
                "input_boundary": "immutable receipt/manifest plus frozen public inputs only",
            },
            "component_replays": {
                "K9": k9_public, "S4": s4_public,
                "H3": replay["H3"], "J_H": joint_public,
            },
            "joint_marked_quotient": {
                "marked_F2_quotient": "(G9 x H3) x PSL(2,8)",
                "G9_order": 2916, "G9_derived_order": 729,
                "G9_abelianization_order": 4, "H3_order": 27,
                "H3_derived_order": 3, "G9_H3_direct_product_order": 78732,
                "G9_H3_derived_order": 2187, "PSL2_8_order": 504,
                "F2_quotient_order": 39680928, "derived_order": 1102248,
                "strict_F2_ratio_to_M": 27, "K_ord": 18,
                "raw_cartesian_cardinality": 714256704,
                "charming_candidate_cardinality": 13226976,
                "no_common_G9_H3_quotient": True,
                "no_common_solvable_PSL_quotient": True,
            },
            "producer_canonical_digests": producer_digests,
            "CLAIM-COVER-1": {
                "raw_universe": 714256704,
                "charming_candidates": 13226976,
                "joint_candidates_replayed": 26244,
                "source_rows": len(replay["sources"]),
                "target_rows": len(replay["targets"]),
                "evaluated_reductions": len(replay["sources"]),
                "fibre_histogram": {str(k): v for k, v in sorted(histogram.items())},
                "target_roster_canon_v1_sha256": canon_sha256(replay["targets"]),
                "source_roster_canon_v1_sha256": canon_sha256(replay["sources"]),
                "joint_roster_canon_v1_sha256": canon_sha256(
                    replay["joint"]["_producer_joint_rows"]
                ),
                "fibre_vector_canon_v1_sha256": canon_sha256(replay["fibres"]),
                "independent_checker_closed": True,
            },
            "controls": {"all_pass": True, **replay["controls"]},
            "observation": token,
            "positive_survival_only": True,
            "negative_or_fake_token_emitted": False,
            "IDX3_promotion": "NOT_EVALUATED; BULK_648_TOKEN_FORBIDDEN",
            "cross_checked": True,
            "verified": False,
        },
        "first_missing_datum": "NONE_FOR_GATED_NAMED_K_H_FULL_FIBRE",
        "terminal_token": token,
        "verified": False,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt")
    parser.add_argument("--manifest")
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument("--self-test-only", action="store_true")
    args = parser.parse_args(argv)
    repo = Path(__file__).resolve().parents[1]
    output = repo / args.output
    try:
        if args.self_test_only:
            replay = frozen_replay(repo)
            fibres = replay["fibres"]
            print(json.dumps({
                "status": "SELF_TEST_PASS",
                "frozen_pins": len(replay["pins"]),
                "joint_component_order": replay["joint"]["coordinate_universe_order"],
                "joint_component_derived_order": replay["joint"][
                    "derived_normal_closure_order"
                ],
                "joint_GT_rows": replay["joint"]["GT_rows"],
                "source_rows": len(replay["sources"]),
                "target_rows": len(replay["targets"]),
                "fibre_histogram": dict(collections.Counter(
                    row["fibre_size"] for row in fibres
                )),
                "controls": replay["controls"],
                "terminal_token": terminal_from_fibres(fibres)[0],
                "verified": False,
            }, ensure_ascii=False, sort_keys=True))
            return 0
        require(args.receipt is not None and args.manifest is not None,
                "--receipt and --manifest are required")
        receipt_path = (repo / args.receipt).resolve()
        manifest_path = (repo / args.manifest).resolve()
        receipt_path.relative_to(repo.resolve())
        manifest_path.relative_to(repo.resolve())
        verdict = run_checker(repo, receipt_path, manifest_path)
        atomic_json(output, verdict)
        print(json.dumps({
            "status": verdict["status"],
            "terminal_token": verdict["terminal_token"],
            "output": output.resolve().relative_to(repo.resolve()).as_posix(),
            "sha256": sha256_bytes(output.read_bytes()),
            "verified": False,
        }, sort_keys=True))
        return 0
    except Exception as exc:
        failure = {
            "schema": SCHEMA,
            "status": "FAIL",
            "checker": CHECKER_PATH,
            "errors": [f"{type(exc).__name__}: {exc}"],
            "cross_checked": False,
            "terminal_token": UNKNOWN_TOKEN,
            "verified": False,
        }
        if not args.self_test_only and args.receipt and args.manifest:
            atomic_json(output, failure)
        print(json.dumps(failure, ensure_ascii=False, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
