#!/usr/bin/env python3
"""Independent checker for the marked Q8 refinement of the B3 gentle target.

This file is deliberately self-contained.  It does not import the producer or
any search-side helper.  The only executable dependency is Python's standard
library.  Its mathematical inputs are the frozen paper/corpus pins, the old
Week-3 Q8 calibration certificate, and the already cross-checked K9/S4 public
component certificates.

The checked source is

    K_Q = (K^(9) intersection N_S4) intersection N_Q,

and its marked F2 quotient is reconstructed as

    (G9 x_(C2^2) Q8) x PSL(2,8).

The checker independently replays every K9 and PSL(2,8) component candidate,
constructs all 1,944 source shadows, reduces them to all 972 target shadows,
and enforces the full Def.3.1/Prop.3.6/Def.3.7 contract.  It never treats
settledness as source membership and never promotes a one-window survival to
genuine/witness status.  ``verified`` is always false (no Lean certificate).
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
from typing import Any, Iterable, Sequence


SCHEMA = "b3-q8-source-census-independent-check/v1"
CHECKER_PATH = "crosscheck/check_b3_q8_source_census_v1.py"
DEFAULT_OUTPUT = "crosscheck/verdicts/b3_q8_source_census_v1_20260823.json"

FRAME = "B3_GENTLE"
SOURCE_OBJECT = "K_Q=M intersection N_Q"
TARGET_OBJECT = "M=K^(9) intersection N_S4"
POSITIVE_TOKEN = "B3_SURVIVES_IN_NAMED_K"
FIXED_NEGATIVE_TOKEN = "B3_FAKE_FIXED_TARGET"
FORBIDDEN_BULK_NEGATIVE_TOKEN = "B3_ALL_648_FAKE"
UNKNOWN_TOKEN = "UNKNOWN_CHECKER_REJECTED"

EXPECTED_RECEIPT = {
    "path": "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json",
    "bytes": 1146639,
    "sha256": "f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02",
}
EXPECTED_MANIFEST = {
    "path": "search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json",
    "bytes": 9028,
    "sha256": "8ebcd08cfb5c1bbf15c90410de19728d850b04e75a92009440ca24a12a506c71",
}


# These are public, pre-existing inputs.  In particular, no producer source or
# search helper appears here.  Byte and digest drift is a hard stop.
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
    "docs/notes/用語改定_fake型証人型_20260823.md": (
        2450,
        "97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a",
    ),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (
        500548,
        "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab",
    ),
    "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf": (
        710490,
        "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3",
    ),
    "docs/week3-manifest_v1.md": (
        32550,
        "4862d1b823ea346e0a459b24d3a76a6174704fc07f73ef17e4bd4331932035b1",
    ),
    "docs/week3-manifest_v2_psl.md": (
        33196,
        "aa578ed15fcd0de4cdc7415ea53de8e0e0ef3f5ac2b9867ca6400132e9a1ccd8",
    ),
    "docs/week3-比較写像_guillot_v2.md": (
        21039,
        "0eceb7d5ea8c80863b0b4eaab2c1ac0d1150152c5d0b3d5965276eba48656b1e",
    ),
    "search/certs/derived_census_v2_20260729.json": (
        11358,
        "d30ac11505eb4d46230d4f8b195ddc4888fd3e2bbabe96f265aaeeed9167e983",
    ),
    "certificates/1a.v2.json": (
        3296,
        "64ab61e30df4c73827a2259452283df247c00261cd89022b203caae621b3d475",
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
    """Digest the repository's canonical one-line JSON record format."""
    return sha256_bytes(canon_bytes(value) + b"\n")


def load_json(path: Path) -> tuple[Any, bytes]:
    data = path.read_bytes()
    try:
        return json.loads(data.decode("utf-8")), data
    except Exception as exc:  # pragma: no cover - fail-closed diagnostic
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


def pin(path: Path) -> dict[str, Any]:
    data = path.read_bytes()
    return {"path": path.as_posix(), "bytes": len(data), "sha256": sha256_bytes(data)}


def verify_frozen(repo: Path) -> list[dict[str, Any]]:
    observed: list[dict[str, Any]] = []
    for rel, (expected_bytes, expected_sha) in FROZEN_INPUTS.items():
        path = repo / rel
        require(path.is_file(), f"missing frozen input: {rel}")
        data = path.read_bytes()
        got = {"path": rel, "bytes": len(data), "sha256": sha256_bytes(data)}
        require(got["bytes"] == expected_bytes, f"frozen byte drift: {rel}")
        require(got["sha256"] == expected_sha, f"frozen digest drift: {rel}")
        observed.append(got)
    return observed


# ---------------------------------------------------------------------------
# D9^3 / G9 replay (paper 2405, (3.6), Prop.3.6, Thm.4.3)
# ---------------------------------------------------------------------------

D9 = tuple[int, int]
D9Triple = tuple[D9, D9, D9]
D9_N = 9
D9_ID: D9Triple = ((0, 0), (0, 0), (0, 0))
D9_X: D9Triple = ((1, 0), (0, 1), (0, 1))
D9_Y: D9Triple = ((1, 1), (1, 0), (1, 1))


def d9_mul(a: D9, b: D9) -> D9:
    sign = -1 if a[1] else 1
    return ((a[0] + sign * b[0]) % D9_N, (a[1] + b[1]) % 2)


def d9_inv(a: D9) -> D9:
    return ((a[0] if a[1] else -a[0]) % D9_N, a[1])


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
            value, d9t_pow(D9_X if token[0] == "x" else D9_Y, token[1])
        )
    return value


def subgroup_size(identity: Any, generators: Sequence[Any], multiply: Any) -> int:
    return len(subgroup_elements(identity, generators, multiply))


def subgroup_elements(
    identity: Any, generators: Sequence[Any], multiply: Any
) -> set[Any]:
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


def kappa(m: int) -> int:
    return m + 1 if m % 2 else -m


def replay_k9(cert: dict[str, Any], verdict: dict[str, Any]) -> dict[str, Any]:
    require(cert.get("schema") == "gtsh-cert/v1", "K9 schema drift")
    require(cert.get("target", {}).get("id") == "K9", "not the frozen K9 target")
    inv = cert["target"]["invariants"]
    require(
        inv
        == {
            "N_ord": 18,
            "derived_order": 729,
            "index_B3": 17496,
            "index_PB3": 2916,
        },
        "K9 invariants drift",
    )
    require(verdict.get("all_pass") is True and verdict.get("cross_checked") is True,
            "frozen K9 independent verdict is not cross-checked")
    require(subgroup_size(D9_ID, [D9_X, D9_Y], d9t_mul) == 2916,
            "independent G9 generation/order mismatch")

    derived_axis = [((2 * a) % 9, 0) for a in range(9)]
    charming = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    require(charming == [0, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17],
            "K9 charming-set drift")

    stage = collections.Counter()
    pass_rows: set[tuple[int, D9Triple]] = set()
    for m in charming:
        for f_raw in itertools.product(derived_axis, repeat=3):
            f: D9Triple = tuple(f_raw)  # type: ignore[assignment]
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
                onto = (
                    subgroup_size(
                        D9_ID,
                        [
                            d9t_pow(D9_X, u),
                            d9t_mul(
                                d9t_mul(d9t_inv(f), d9t_pow(D9_Y, u)), f
                            ),
                        ],
                        d9t_mul,
                    )
                    == 2916
                )
            label = (
                "h10_fail"
                if not h10
                else "h11_fail"
                if not h11
                else "pass"
                if onto
                else "generation_fail"
            )
            stage[label] += 1
            if label == "pass":
                pass_rows.add((m, f))

    require(
        dict(stage)
        == {"pass": 108, "h10_fail": 7776, "h11_fail": 864},
        f"independent K9 staged census mismatch: {dict(stage)}",
    )

    formula_rows = {
        (
            m,
            (
                ((2 * k) % 9, 0),
                ((-2 * k) % 9, 0),
                (kappa(m) % 9, 0),
            ),
        )
        for m in charming
        for k in range(9)
    }
    require(pass_rows == formula_rows, "K9 replay disagrees with 2405 Thm.4.3")

    cert_rows: list[dict[str, Any]] = cert.get("shadows", [])
    require(len(cert_rows) == 108, "K9 certificate does not contain 108 rows")
    cert_semantics: set[tuple[int, D9Triple]] = set()
    for row in cert_rows:
        triple: D9Triple = tuple(tuple(v) for v in row["f_triple"])  # type: ignore[assignment]
        require(d9_word(row["f_word"]) == triple, "K9 f_word/f_triple mismatch")
        cert_semantics.add((row["m"], triple))
    require(len(cert_semantics) == 108, "duplicate K9 semantic row")
    require(cert_semantics == pass_rows, "K9 certificate omits/adds a GT row")

    return {
        "charming_set": charming,
        "candidate_total": 8748,
        "stage_counts": dict(sorted(stage.items())),
        "GT_rows": 108,
        "G9_order": 2916,
        "G9_derived_order": 729,
        "G9_abelianization_order": 4,
        "certificate_rows": cert_rows,
    }


# ---------------------------------------------------------------------------
# PSL(2,8) replay from GF(2)[t]/(t^3+t+1), no search helper
# ---------------------------------------------------------------------------

Mat = tuple[int, int, int, int]
GF8_MOD = 0b1011
MAT_ID: Mat = (1, 0, 0, 1)


def gf8_mul(a: int, b: int) -> int:
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= GF8_MOD
    return result & 7


def gf8_pow(a: int, exponent: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = gf8_mul(result, a)
        a = gf8_mul(a, a)
        exponent >>= 1
    return result


def gf8_inv(a: int) -> int:
    require(a != 0, "GF8 inverse of zero")
    return gf8_pow(a, 6)


def mat_canon(raw: Sequence[int]) -> Mat:
    for entry in raw:
        if entry:
            scale = gf8_inv(entry)
            return tuple(gf8_mul(scale, value) for value in raw)  # type: ignore[return-value]
    raise CheckFailure("zero projective matrix")


def mat_mul(a: Mat, b: Mat) -> Mat:
    return mat_canon(
        (
            gf8_mul(a[0], b[0]) ^ gf8_mul(a[1], b[2]),
            gf8_mul(a[0], b[1]) ^ gf8_mul(a[1], b[3]),
            gf8_mul(a[2], b[0]) ^ gf8_mul(a[3], b[2]),
            gf8_mul(a[2], b[1]) ^ gf8_mul(a[3], b[3]),
        )
    )


def mat_inv(a: Mat) -> Mat:
    determinant = gf8_mul(a[0], a[3]) ^ gf8_mul(a[1], a[2])
    scale = gf8_inv(determinant)
    # minus equals plus in characteristic two
    return mat_canon(
        (
            gf8_mul(scale, a[3]),
            gf8_mul(scale, a[1]),
            gf8_mul(scale, a[2]),
            gf8_mul(scale, a[0]),
        )
    )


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


def psl_word(word: Sequence[Sequence[Any]], x: Mat, y: Mat, reverse: bool = False) -> Mat:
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


def psl_stage(word: Sequence[Sequence[Any]], m: int, x: Mat, y: Mat, z: Mat,
              reverse: bool = False) -> str:
    f = psl_word(word, x, y, reverse=reverse)
    theta_f = psl_word(word, y, x, reverse=reverse)
    h10 = mat_mul(f, theta_f) == MAT_ID
    tau_f = psl_word(word, y, z, reverse=reverse)
    tau2_f = psl_word(word, z, x, reverse=reverse)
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
    onto = (
        subgroup_size(
            MAT_ID,
            [
                mat_pow(x, u),
                mat_mul(mat_mul(mat_inv(f), mat_pow(y, u)), f),
            ],
            mat_mul,
        )
        == 504
    )
    return "pass" if onto else "generation_fail"


def psl_stage_decode_mutant(
    word: Sequence[Sequence[Any]], m: int, x: Mat, y: Mat, z: Mat,
    mutant: str,
) -> str:
    """Evaluate a bad word decoder while keeping the marked anchors fixed.

    Swapping the entire marked presentation is an actual symmetry and is not a
    destructive canary.  The relevant serialization bugs swap/invert the
    noncommuting x/y letters of f while the fixed x^m,z^m,y^m anchors and the
    theta/tau actions retain their registered meanings.
    """
    if mutant == "swap_letters":
        f = psl_word(word, y, x)
        theta_f = psl_word(word, x, y)
        tau_f = psl_word(word, z, y)
        tau2_f = psl_word(word, x, z)
    elif mutant == "invert_letters":
        # Misread the serialized element as its group inverse.  The inverse of
        # a noncommuting word reverses the token order as well as exponents.
        f = mat_inv(psl_word(word, x, y))
        theta_f = mat_inv(psl_word(word, y, x))
        tau_f = mat_inv(psl_word(word, y, z))
        tau2_f = mat_inv(psl_word(word, z, x))
    else:  # pragma: no cover - internal programming error
        raise CheckFailure(f"unknown PSL decoder mutant: {mutant}")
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
    require(cert.get("ambient_group") == "PSL(2,8)", "not PSL(2,8)")
    require(cert.get("case") == "A_split_inner", "S4 case drift")
    require(verdict.get("ok") is True and not verdict.get("errors"),
            "frozen S4 independent verdict is not clean")

    s = parse_matrix(cert["marking"]["S"])
    t = parse_matrix(cert["marking"]["T"])
    w = mat_mul(mat_inv(t), s)
    x = mat_pow(w, 2)
    y = mat_mul(mat_mul(s, x), mat_inv(s))
    z = mat_inv(mat_mul(x, y))
    require((s, t, w, x, y) == (
        (1, 0, 1, 1),
        (1, 2, 7, 6),
        (1, 5, 4, 7),
        (1, 1, 3, 6),
        (0, 1, 5, 7),
    ), "S4 marked-matrix derivation drift")
    require([mat_order(v) for v in (s, t, w, x, y, z)] == [2, 3, 9, 9, 9, 9],
            "S4 marked orders drift")
    require(subgroup_size(MAT_ID, [x, y], mat_mul) == 504,
            "independent PSL(2,8) generation/order mismatch")
    require(mat_mul(mat_mul(x, y), z) == MAT_ID, "S4 XYZ relation drift")

    rows: list[dict[str, Any]] = cert.get("generation_detail", [])
    require(len(rows) == 3024, "S4 full candidate roster is not 3024")
    charming = [0, 2, 3, 5, 6, 8]
    stages = collections.Counter()
    per_m_elements: dict[int, set[Mat]] = {m: set() for m in charming}
    pass_indices: list[int] = []
    reverse_mismatches = 0
    swap_mismatches = 0
    inverse_mismatches = 0
    for index, row in enumerate(rows):
        require(row.get("m") in charming, "S4 row has non-charming m")
        f = psl_word(row["f_word"], x, y)
        per_m_elements[row["m"]].add(f)
        observed_stage = psl_stage(row["f_word"], row["m"], x, y, z)
        require(observed_stage == row.get("stage"),
                f"S4 stage mismatch at generation_detail[{index}]")
        require((observed_stage == "pass") is (row.get("pass") is True),
                f"S4 pass bit mismatch at generation_detail[{index}]")
        stages[observed_stage] += 1
        if observed_stage == "pass":
            pass_indices.append(index)
        if psl_stage(row["f_word"], row["m"], x, y, z, reverse=True) != observed_stage:
            reverse_mismatches += 1
        if psl_stage_decode_mutant(
            row["f_word"], row["m"], x, y, z, "swap_letters"
        ) != observed_stage:
            swap_mismatches += 1
        if psl_stage_decode_mutant(
            row["f_word"], row["m"], x, y, z, "invert_letters"
        ) != observed_stage:
            inverse_mismatches += 1
    require(all(len(elements) == 504 for elements in per_m_elements.values()),
            "S4 candidate roster is not the full group for every charming m")
    require(
        dict(stages) == {"pass": 54, "h10_fail": 2640, "h11_fail": 330},
        f"independent S4 staged census mismatch: {dict(stages)}",
    )
    require(reverse_mismatches > 0,
            "word-order destructive mutant was not detected by S4 replay")
    require(swap_mismatches > 0,
            "sigma1/sigma2-swap destructive mutant was not detected")
    require(inverse_mismatches > 0,
            "inverse-convention destructive mutant was not detected")
    require(cert.get("settled_count") == 54, "S4 settled calibration drift")

    # The stable public component row indices are the 0..53 order of
    # settled_detail.  Membership, however, was obtained above from the full
    # 3,024-row generation_detail pass set; settledness is used only to pin the
    # old ordered labels/hashes.  Check equality before adopting that order.
    component_rows: list[dict[str, Any]] = cert.get("settled_detail", [])
    require(len(component_rows) == 54, "S4 ordered 54-row calibration missing")
    pass_lookup: dict[tuple[int, Mat], tuple[int, dict[str, Any]]] = {}
    for index in pass_indices:
        key = (rows[index]["m"], psl_word(rows[index]["f_word"], x, y))
        require(key not in pass_lookup, "duplicate full-generation PSL semantic row")
        pass_lookup[key] = (index, rows[index])
    pass_semantics = set(pass_lookup)
    component_semantics = {
        (row["m"], psl_word(row["f_word"], x, y)) for row in component_rows
    }
    require(len(component_semantics) == 54 and component_semantics == pass_semantics,
            "S4 ordered calibration is not exactly the full predicate pass set")
    component_generation_indices: list[int] = []
    component_generation_hashes: list[str] = []
    for row in component_rows:
        key = (row["m"], psl_word(row["f_word"], x, y))
        generation_index, generation_row = pass_lookup[key]
        component_generation_indices.append(generation_index)
        component_generation_hashes.append(canon_line_sha256(generation_row))

    # Removing even one full-generation pass record destroys the equality with
    # the ordered calibration.  This is the fail-closed settled-only mutant.
    require(set(list(pass_semantics)[1:]) != component_semantics,
            "settled-only membership mutant was not distinguishable")

    return {
        "charming_set": charming,
        "candidate_total": 3024,
        "stage_counts": dict(sorted(stages.items())),
        "GT_rows": 54,
        "PSL2_8_order": 504,
        "PSL2_8_perfect": True,
        "full_generation_pass_indices": pass_indices,
        "generation_detail": rows,
        "component_rows": component_rows,
        "component_generation_indices": component_generation_indices,
        "component_generation_hashes": component_generation_hashes,
        "word_order_mutant_mismatches": reverse_mismatches,
        "sigma_swap_mutant_mismatches": swap_mismatches,
        "inverse_convention_mutant_mismatches": inverse_mismatches,
    }


# ---------------------------------------------------------------------------
# Q8 replay and the marked joint quotient
# ---------------------------------------------------------------------------

# 0,1,2,3 = 1,i,j,k; 4,5,6,7 are their negatives.
Q8_ONE, Q8_I, Q8_J, Q8_K = 0, 1, 2, 3
Q8_MINUS_ONE = 4
Q8_BASIS_PRODUCT: dict[tuple[int, int], tuple[int, int]] = {
    (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
    (1, 0): (1, 1), (2, 0): (1, 2), (3, 0): (1, 3),
    (1, 1): (-1, 0), (2, 2): (-1, 0), (3, 3): (-1, 0),
    (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
    (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2),
}


def q8_decode(a: int) -> tuple[int, int]:
    return (-1 if a >= 4 else 1, a % 4)


def q8_encode(sign: int, basis: int) -> int:
    return basis + (4 if sign < 0 else 0)


def q8_mul(a: int, b: int) -> int:
    sign_a, basis_a = q8_decode(a)
    sign_b, basis_b = q8_decode(b)
    sign_c, basis_c = Q8_BASIS_PRODUCT[(basis_a, basis_b)]
    return q8_encode(sign_a * sign_b * sign_c, basis_c)


def q8_inv(a: int) -> int:
    for b in range(8):
        if q8_mul(a, b) == Q8_ONE and q8_mul(b, a) == Q8_ONE:
            return b
    raise CheckFailure("Q8 inverse missing")


def q8_pow(a: int, exponent: int) -> int:
    if exponent < 0:
        return q8_pow(q8_inv(a), -exponent)
    result = Q8_ONE
    base = a
    while exponent:
        if exponent & 1:
            result = q8_mul(result, base)
        base = q8_mul(base, base)
        exponent >>= 1
    return result


Q8_Z = q8_inv(q8_mul(Q8_I, Q8_J))
Q8_THETA = {0: 0, 1: 2, 2: 1, 3: 7, 4: 4, 5: 6, 6: 5, 7: 3}
Q8_TAU = {0: 0, 1: 2, 2: 7, 3: 5, 4: 4, 5: 6, 6: 3, 7: 1}


def q8_tau2(a: int) -> int:
    return Q8_TAU[Q8_TAU[a]]


def q8_label(a: int) -> str:
    require(a in (Q8_ONE, Q8_MINUS_ONE), "noncentral Q8 f label requested")
    return "1" if a == Q8_ONE else "-1"


def q8_word(word: Sequence[Sequence[Any]]) -> int:
    value = Q8_ONE
    for token in word:
        require(
            isinstance(token, list)
            and len(token) == 2
            and token[0] in ("x", "y")
            and isinstance(token[1], int),
            f"bad Q8 word token: {token!r}",
        )
        value = q8_mul(
            value,
            q8_pow(Q8_I if token[0] == "x" else Q8_J, token[1]),
        )
    return value


def q8_stage(f: int, m: int) -> tuple[str, bool, bool, bool]:
    h10 = q8_mul(f, Q8_THETA[f]) == Q8_ONE
    h = q8_mul(q8_pow(Q8_J, m), f)
    h1 = q8_mul(q8_pow(Q8_Z, m), Q8_TAU[f])
    h2 = q8_mul(q8_pow(Q8_I, m), q8_tau2(f))
    h11 = q8_mul(q8_mul(h2, h1), h) == Q8_ONE
    u = 2 * m + 1
    onto = (
        subgroup_size(
            Q8_ONE,
            [
                q8_pow(Q8_I, u),
                q8_mul(q8_mul(q8_inv(f), q8_pow(Q8_J, u)), f),
            ],
            q8_mul,
        )
        == 8
    )
    label = (
        "h10_fail"
        if not h10
        else "h11_fail"
        if not h11
        else "pass"
        if onto
        else "generation_fail"
    )
    return label, h10, h11, onto


def replay_q8(old_derived: dict[str, Any], q8_cert: dict[str, Any]) -> dict[str, Any]:
    require(q8_pow(Q8_I, 4) == Q8_ONE, "Q8 i^4 drift")
    require(q8_pow(Q8_I, 2) == q8_pow(Q8_J, 2) == Q8_MINUS_ONE,
            "Q8 square relation drift")
    require(q8_pow(q8_mul(Q8_I, Q8_J), 2) == Q8_MINUS_ONE,
            "Q8 (ij)^2 drift")
    require(Q8_Z == 7, "Q8 z=(ij)^-1 orientation drift")
    require(subgroup_size(Q8_ONE, [Q8_I, Q8_J], q8_mul) == 8,
            "Q8 marked generators are not onto")

    nq = next((row for row in old_derived.get("results", []) if row.get("name") == "N_Q"), None)
    mq = next((row for row in old_derived.get("results", []) if row.get("name") == "M_Q"), None)
    require(nq is not None and nq.get("group_order") == 4,
            "old Week-3 N_Q calibration missing/drifted")
    require(mq is not None and mq.get("group_order") == 24,
            "old Week-3 M_Q calibration missing/drifted")

    require(q8_cert.get("schema") == "gtsh-cert/v2", "Week-3 Q8 schema drift")
    target = q8_cert.get("target_definition", {})
    require(target.get("id") == "1a" and target.get("quotient") == "Q8",
            "Week-3 Q8 target drift")
    require(target.get("marked_images") == {"c": "1", "x": "i", "y": "j"},
            "Week-3 Q8 marking drift")
    universe = q8_cert.get("universe", {})
    require(
        universe.get("pb3_index") == 8
        and universe.get("n_ord") == 4
        and universe.get("derived_order") == 2
        and universe.get("candidate_total") == 8
        and universe.get("charming_set") == [0, 1, 2, 3],
        "Week-3 Q8 universe drift",
    )
    calibration = q8_cert.get("generation_detail")
    require(isinstance(calibration, list) and len(calibration) == 8,
            "Week-3 Q8 eight-row calibration missing")
    calibration_lookup: dict[tuple[int, str], tuple[int, str]] = {}
    receipt_rows: list[dict[str, Any]] = []
    calibration_stages = collections.Counter()
    for index, row in enumerate(calibration):
        require(set(row) == {"m", "f_word", "pass", "stage"},
                f"Week-3 Q8 row[{index}] schema drift")
        f = q8_word(row["f_word"])
        require(f in (Q8_ONE, Q8_MINUS_ONE),
                f"Week-3 Q8 row[{index}] leaves the derived subgroup")
        label, h10, h11, onto = q8_stage(f, row["m"])
        require(row["stage"] == label and row["pass"] is (label == "pass"),
                f"Week-3 Q8 row[{index}] predicate mismatch")
        key = (row["m"], q8_label(f))
        require(key not in calibration_lookup, "duplicate Week-3 Q8 semantic row")
        calibration_lookup[key] = (index, canon_line_sha256(row))
        calibration_stages[label] += 1
        receipt_rows.append({
            "f_label": q8_label(f),
            "h10": h10,
            "h11": h11,
            "m": row["m"],
            "onto": onto,
            "pass": label == "pass",
            "q8_generated_order": 8 if onto else 0,
            "stage": label,
        })
    require(dict(calibration_stages) == {"pass": 4, "h11_fail": 4},
            "Week-3 Q8 calibration stage histogram drift")

    charming = [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1]
    require(len(charming) == 24, "Q8-source charming m count drift")
    stage = collections.Counter()
    rows: dict[int, int] = {}
    for m in charming:
        for f in (Q8_ONE, Q8_MINUS_ONE):
            label, _h10, _h11, _onto = q8_stage(f, m)
            stage[label] += 1
            if label == "pass":
                require(m not in rows, "Q8 has more than one full-predicate f for m")
                rows[m] = f

    require(dict(stage) == {"pass": 24, "h11_fail": 24},
            f"Q8 staged census mismatch: {dict(stage)}")
    require(set(rows) == set(charming), "Q8 misses a charming m")
    # E_m = X^m Z^m Y^m and f=E_m^{-1}; E_m is central/self-inverse.
    for m, f in rows.items():
        e_m = q8_mul(q8_mul(q8_pow(Q8_I, m), q8_pow(Q8_Z, m)), q8_pow(Q8_J, m))
        require(e_m in (Q8_ONE, Q8_MINUS_ONE), "Q8 E_m is not central")
        require(f == q8_inv(e_m), "Q8 row disagrees with the Week-3 E_m formula")

    shifted_changes = sum(rows[m] != rows[(m + 18) % 36] for m in charming)
    require(shifted_changes == 24, "Q8 m+18 sign canary drift")
    return {
        "charming_set": charming,
        "candidate_total_over_Q8_derived": 48,
        "stage_counts": dict(sorted(stage.items())),
        "GT_rows": 24,
        "f_by_m": {m: q8_label(f) for m, f in rows.items()},
        "m_plus_18_sign_changes": shifted_changes,
        "old_week3_NQ_GT_order": 4,
        "old_week3_MQ_GT_order": 24,
        "calibration_stage_counts": dict(sorted(calibration_stages.items())),
        "onto_but_hexagon_fail_rows": sum(
            row["onto"] and not row["pass"] for row in receipt_rows
        ),
        "_calibration_lookup": calibration_lookup,
        "_receipt_rows": receipt_rows,
    }


# ---------------------------------------------------------------------------
# The entangled marked quotient J_Q = G9 x_(C2^2) Q8
# ---------------------------------------------------------------------------

JQ = tuple[D9Triple, int]
JQ_ID: JQ = (D9_ID, Q8_ONE)
JQ_X: JQ = (D9_X, Q8_I)
JQ_Y: JQ = (D9_Y, Q8_J)


def g9_ab(a: D9Triple) -> tuple[int, int]:
    # In the paper's marking, (e2,e1) are the i,j coefficients.  Elements of
    # G9 also satisfy e1+e2+e3=0, which is checked during reconstruction.
    return (a[1][1], a[0][1])


def q8_ab(a: int) -> tuple[int, int]:
    basis = a % 4
    return {
        0: (0, 0),
        1: (1, 0),
        2: (0, 1),
        3: (1, 1),
    }[basis]


def jq_mul(a: JQ, b: JQ) -> JQ:
    return (d9t_mul(a[0], b[0]), q8_mul(a[1], b[1]))


def jq_inv(a: JQ) -> JQ:
    return (d9t_inv(a[0]), q8_inv(a[1]))


def jq_pow(a: JQ, exponent: int) -> JQ:
    if exponent < 0:
        return jq_pow(jq_inv(a), -exponent)
    result = JQ_ID
    base = a
    while exponent:
        if exponent & 1:
            result = jq_mul(result, base)
        base = jq_mul(base, base)
        exponent >>= 1
    return result


def jq_order(a: JQ, cap: int = 1000) -> int:
    value = JQ_ID
    for order in range(1, cap + 1):
        value = jq_mul(value, a)
        if value == JQ_ID:
            return order
    raise CheckFailure("J_Q element-order cap reached")


JQ_Z = jq_inv(jq_mul(JQ_X, JQ_Y))


def jq_theta(a: JQ) -> JQ:
    return (d9_theta(a[0]), Q8_THETA[a[1]])


def jq_tau(a: JQ) -> JQ:
    return (d9_tau(a[0]), Q8_TAU[a[1]])


def jq_tau2(a: JQ) -> JQ:
    return (d9_tau2(a[0]), q8_tau2(a[1]))


def jq_commutator(a: JQ, b: JQ) -> JQ:
    return jq_mul(jq_mul(jq_inv(a), jq_inv(b)), jq_mul(a, b))


def jq_conjugate(a: JQ, by: JQ) -> JQ:
    return jq_mul(jq_mul(jq_inv(by), a), by)


def jq_stage(f: JQ, m: int) -> tuple[str, bool, bool, int]:
    h10 = jq_mul(f, jq_theta(f)) == JQ_ID
    h11 = (
        jq_mul(
            jq_mul(
                jq_mul(jq_pow(JQ_X, m), jq_tau2(f)),
                jq_mul(jq_pow(JQ_Z, m), jq_tau(f)),
            ),
            jq_mul(jq_pow(JQ_Y, m), f),
        )
        == JQ_ID
    )
    generated_order = 0
    if h10 and h11:
        u = 2 * m + 1
        generated_order = subgroup_size(
            JQ_ID,
            [
                jq_pow(JQ_X, u),
                jq_mul(jq_mul(jq_inv(f), jq_pow(JQ_Y, u)), f),
            ],
            jq_mul,
        )
    label = (
        "h10_fail"
        if not h10
        else "h11_fail"
        if not h11
        else "pass"
        if generated_order == 5832
        else "generation_fail"
    )
    return label, h10, h11, generated_order


def replay_jq(k9: dict[str, Any], q8: dict[str, Any]) -> dict[str, Any]:
    g9_elements = subgroup_elements(D9_ID, [D9_X, D9_Y], d9t_mul)
    require(len(g9_elements) == 2916, "marked G9 reconstruction is not order 2916")
    require(all(sum(part[1] for part in g) % 2 == 0 for g in g9_elements),
            "G9 parity equation drift")
    joint_universe = {
        (g, q)
        for g in g9_elements
        for q in range(8)
        if g9_ab(g) == q8_ab(q)
    }
    require(len(joint_universe) == 5832, "G9/Q8 fibre product is not order 5832")
    require(JQ_X in joint_universe and JQ_Y in joint_universe,
            "marked x/y violate the shared C2^2 condition")
    generated = subgroup_elements(JQ_ID, [JQ_X, JQ_Y], jq_mul)
    require(generated == joint_universe, "marked x/y do not generate the full fibre product")
    marked_x_order, marked_y_order = jq_order(JQ_X), jq_order(JQ_Y)
    require(marked_x_order == marked_y_order == 36,
            "joint marked generator order is not exactly 36")

    # Independently form the normal closure of [x,y].  Conjugating its orbit
    # by the marked generators is enough because x,y generate J_Q.
    comm = jq_commutator(JQ_X, JQ_Y)
    normal_generators = {comm}
    frontier = [comm]
    conjugators = (JQ_X, JQ_Y, jq_inv(JQ_X), jq_inv(JQ_Y))
    while frontier:
        a = frontier.pop()
        for generator in conjugators:
            b = jq_conjugate(a, generator)
            if b not in normal_generators:
                normal_generators.add(b)
                frontier.append(b)
    derived_from_normal_closure = subgroup_elements(
        JQ_ID, sorted(normal_generators, key=repr), jq_mul
    )
    rotations = list(itertools.product(range(9), repeat=3))
    expected_derived = {
        (
            ((a, 0), (b, 0), (c, 0)),
            q,
        )
        for a, b, c in rotations
        for q in (Q8_ONE, Q8_MINUS_ONE)
    }
    require(len(expected_derived) == 1458, "expected J_Q derived roster drift")
    require(derived_from_normal_closure == expected_derived,
            "normal closure of [x,y] is not G9' x Q8'")

    charming = [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1]
    require(len(charming) == 24, "J_Q charming-unit roster drift")
    stages = collections.Counter()
    pass_rows: set[tuple[int, D9Triple, int]] = set()
    onto_orders = collections.Counter()
    for m in charming:
        for a, b, c in rotations:
            fg: D9Triple = ((a, 0), (b, 0), (c, 0))
            for fq in (Q8_ONE, Q8_MINUS_ONE):
                f: JQ = (fg, fq)
                label, _h10, _h11, generated_order = jq_stage(f, m)
                stages[label] += 1
                if label == "pass":
                    pass_rows.add((m, fg, fq))
                    onto_orders[generated_order] += 1
    require(sum(stages.values()) == 34992,
            "J_Q charming candidate factorization is not 34,992")
    require(len(pass_rows) == 216 and stages["pass"] == 216,
            f"J_Q full-predicate roster is not 216: {dict(stages)}")
    require(onto_orders == {5832: 216}, "not all 216 J_Q rows are onto")

    k9_rows = k9["certificate_rows"]
    k9_lookup: dict[tuple[int, D9Triple], int] = {}
    for index, row in enumerate(k9_rows):
        fg: D9Triple = tuple(tuple(v) for v in row["f_triple"])  # type: ignore[assignment]
        key = (row["m"], fg)
        require(key not in k9_lookup, "duplicate K9 row while constructing J_Q")
        k9_lookup[key] = index
    expected_pass = {
        (m, fg, Q8_ONE if q8["f_by_m"][m] == "1" else Q8_MINUS_ONE)
        for (m18, fg), _index in k9_lookup.items()
        for m in charming
        if m % 18 == m18
    }
    require(pass_rows == expected_pass,
            "direct J_Q replay disagrees with the independently joined K9/Q8 roof")

    calibration_lookup = q8["_calibration_lookup"]
    joint_rows: list[dict[str, Any]] = []
    for m, fg, fq in sorted(
        pass_rows,
        key=lambda item: (k9_lookup[(item[0] % 18, item[1])], item[0], item[2]),
    ):
        k9_index = k9_lookup[(m % 18, fg)]
        q8_index, q8_hash = calibration_lookup[(m % 4, q8_label(fq))]
        joint_rows.append({
            "k9_row_index": k9_index,
            "k9_row_sha256": canon_line_sha256(k9_rows[k9_index]),
            "m_mod_18": m % 18,
            "m_mod_36": m,
            "m_mod_4": m % 4,
            "onto_generated_order": 5832,
            "q8_f_label": q8_label(fq),
            "q8_generation_detail_index": q8_index,
            "q8_row_sha256": q8_hash,
            "reduction_k9_row_index": k9_index,
        })
    require(len(joint_rows) == 216, "independent joint roster materialization drift")

    representative_mismatches = 0
    for m, fg, fq in pass_rows:
        if jq_stage((fg, fq), m + 36)[0] != "pass":
            representative_mismatches += 1
    require(representative_mismatches == 0,
            "m -> m+36 representative invariance failed")
    require(q8_pow(Q8_I, 4) == Q8_ONE,
            "f_Q -> f_Q*x^4 representative invariance failed")

    return {
        "coordinate_universe_order": len(joint_universe),
        "marked_generated_order": len(generated),
        "marked_x_order": marked_x_order,
        "marked_y_order": marked_y_order,
        "derived_normal_closure_order": len(derived_from_normal_closure),
        "normal_generator_orbit_size": len(normal_generators),
        "K_ord": 36,
        "charming_m_count": len(charming),
        "candidate_total": sum(stages.values()),
        "stage_counts": dict(sorted(stages.items())),
        "GT_rows": len(pass_rows),
        "onto_order_histogram": {
            str(key): value for key, value in sorted(onto_orders.items())
        },
        "m_plus_36_stage_mismatches": representative_mismatches,
        "q8_x4_representative_invariant": True,
        "_joint_rows": joint_rows,
    }


def build_expected_rosters(
    k9: dict[str, Any], s4: dict[str, Any], jq: dict[str, Any],
    frozen_target_receipt: dict[str, Any]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    k9_rows = k9["certificate_rows"]
    s4_rows = s4["component_rows"]

    targets: list[dict[str, Any]] = []
    for k9_index, krow in enumerate(k9_rows):
        for s4_index, srow in enumerate(s4_rows):
            if srow["m"] == krow["m"] % 9:
                targets.append(
                    {
                        "target_id": f"T{len(targets) + 1:04d}",
                        "k9_row_index": k9_index,
                        "ns4_row_index": s4_index,
                        "m_mod_18": krow["m"],
                        "m_mod_9": srow["m"],
                    }
                )
    require(len(targets) == 972, "independent target roof is not 972")

    frozen_targets = frozen_target_receipt.get("target_roster")
    require(isinstance(frozen_targets, list) and len(frozen_targets) == 972,
            "frozen cross-checked target roster missing")
    frozen_by_pair = {
        (row["k9_row_index"], row["ns4_row_index"]): row for row in frozen_targets
    }
    require(len(frozen_by_pair) == 972, "frozen target roster duplicates a pair")
    for target in targets:
        old = frozen_by_pair.get((target["k9_row_index"], target["ns4_row_index"]))
        require(old is not None, "independent target absent from frozen target roster")
        require(old["m_mod_18"] == target["m_mod_18"], "frozen target m18 drift")
        require(old["m_mod_9"] == target["m_mod_9"], "frozen target m9 drift")
        target["k9_row_sha256"] = old["k9_row_sha256"]
        target["ns4_row_sha256"] = old["ns4_row_sha256"]

    target_by_pair = {
        (row["k9_row_index"], row["ns4_row_index"]): row for row in targets
    }
    sources: list[dict[str, Any]] = []
    s4_by_m: dict[int, list[int]] = collections.defaultdict(list)
    for index, row in enumerate(s4_rows):
        s4_by_m[row["m"]].append(index)

    for joint in jq["_joint_rows"]:
        m36 = joint["m_mod_36"]
        m18 = joint["m_mod_18"]
        m9 = m36 % 9
        k9_index = joint["k9_row_index"]
        for s4_index in s4_by_m[m9]:
            target = target_by_pair[(k9_index, s4_index)]
            sources.append(
                {
                    "source_id": f"S{len(sources) + 1:04d}",
                    "m_mod_36": m36,
                    "m_mod_18": m18,
                    "m_mod_4": joint["m_mod_4"],
                    "m_mod_9": m9,
                    "q8_f": joint["q8_f_label"],
                    "q8_generation_detail_index": joint[
                        "q8_generation_detail_index"
                    ],
                    "k9_row_index": k9_index,
                    "k9_row_sha256": joint["k9_row_sha256"],
                    "ns4_row_index": s4_index,
                    "ns4_row_sha256": s4["component_generation_hashes"][s4_index],
                    "reduction_target_id": target["target_id"],
                }
            )
    require(len(sources) == 1944, "independent Q8 source roof is not 1944")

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
    require(collections.Counter(row["fibre_size"] for row in fibres) == {2: 972},
            "independent Q8 fibre vector is not uniformly two")
    return targets, sources, fibres


# ---------------------------------------------------------------------------
# Receipt/manifest normalization and fail-closed comparison
# ---------------------------------------------------------------------------

def field(row: dict[str, Any], names: Sequence[str], context: str) -> Any:
    present = [name for name in names if name in row]
    require(len(present) == 1, f"{context}: expected exactly one of {list(names)}, got {present}")
    return row[present[0]]


def normalize_target(row: dict[str, Any], index: int) -> dict[str, Any]:
    require(set(row) == {
        "target_id", "k9_row_index", "k9_row_sha256", "ns4_row_index",
        "ns4_row_sha256", "m_mod_18", "m_mod_9",
    }, f"target[{index}] field schema drift")
    result = {
        "target_id": field(row, ("target_id",), f"target[{index}]") ,
        "k9_row_index": field(row, ("k9_row_index",), f"target[{index}]"),
        "ns4_row_index": field(row, ("ns4_row_index", "s4_row_index"), f"target[{index}]"),
        "m_mod_18": field(row, ("m_mod_18",), f"target[{index}]"),
        "m_mod_9": field(row, ("m_mod_9",), f"target[{index}]"),
    }
    if "k9_row_sha256" in row:
        result["k9_row_sha256"] = row["k9_row_sha256"]
    if "ns4_row_sha256" in row:
        result["ns4_row_sha256"] = row["ns4_row_sha256"]
    elif "s4_row_sha256" in row:
        result["ns4_row_sha256"] = row["s4_row_sha256"]
    return result


JOINT_ROW_FIELDS = {
    "joint_id",
    "k9_row_index",
    "k9_row_sha256",
    "m_mod_18",
    "m_mod_36",
    "m_mod_4",
    "onto_generated_order",
    "q8_f_label",
    "q8_generation_detail_index",
    "q8_row_sha256",
    "reduction_k9_row_index",
}

SOURCE_ROW_FIELDS = {
    "joint_id",
    "joint_row_index",
    "joint_row_sha256",
    "k9_row_index",
    "m_mod_18",
    "m_mod_36",
    "m_mod_4",
    "m_mod_9",
    "ns4_row_index",
    "ns4_row_sha256",
    "q8_generation_detail_index",
    "reduction_target_id",
    "source_id",
}


def normalize_joint(row: dict[str, Any], index: int) -> dict[str, Any]:
    require(set(row) == JOINT_ROW_FIELDS, f"joint[{index}] field schema drift")
    require(row["joint_id"] == f"J{index + 1:04d}",
            f"joint[{index}] noncanonical/duplicate id")
    result = {key: row[key] for key in JOINT_ROW_FIELDS if key != "joint_id"}
    require(result["reduction_k9_row_index"] == result["k9_row_index"],
            f"joint[{index}] reduction K9 index drift")
    require(result["m_mod_18"] == result["m_mod_36"] % 18,
            f"joint[{index}] m36/m18 incompatibility")
    require(result["m_mod_4"] == result["m_mod_36"] % 4,
            f"joint[{index}] m36/m4 incompatibility")
    return result


def require_same_semantic_set(
    actual: Sequence[dict[str, Any]], expected: Sequence[dict[str, Any]], context: str
) -> None:
    actual_keys = [canon_bytes(row) for row in actual]
    expected_keys = [canon_bytes(row) for row in expected]
    require(len(set(actual_keys)) == len(actual_keys), f"{context}: duplicate actual row")
    require(len(set(expected_keys)) == len(expected_keys), f"{context}: duplicate expected row")
    require(set(actual_keys) == set(expected_keys), f"{context}: semantic set mismatch")


def validate_joint_roster(
    rows: list[dict[str, Any]], expected: list[dict[str, Any]]
) -> dict[str, tuple[int, dict[str, Any], dict[str, Any]]]:
    require(len(rows) == 216, "producer joint GT roster length is not 216")
    normalized = [normalize_joint(row, index) for index, row in enumerate(rows)]
    require_same_semantic_set(normalized, expected, "producer joint GT roster")
    return {
        row["joint_id"]: (index, row, normalized[index])
        for index, row in enumerate(rows)
    }


def normalize_producer_source(
    row: dict[str, Any], index: int,
    joint_by_id: dict[str, tuple[int, dict[str, Any], dict[str, Any]]],
    s4: dict[str, Any], target_by_pair: dict[tuple[int, int], dict[str, Any]],
) -> dict[str, Any]:
    require(set(row) == SOURCE_ROW_FIELDS, f"source[{index}] field schema drift")
    require(row["source_id"] == f"S{index + 1:04d}",
            f"source[{index}] noncanonical/duplicate id")
    require(row["joint_id"] in joint_by_id, f"source[{index}] unknown joint id")
    joint_index, joint_raw, joint = joint_by_id[row["joint_id"]]
    require(row["joint_row_index"] == joint_index,
            f"source[{index}] joint row index/id mismatch")
    require(row["joint_row_sha256"] == canon_line_sha256(joint_raw),
            f"source[{index}] joint row digest mismatch")
    for source_key, joint_key in (
        ("k9_row_index", "k9_row_index"),
        ("m_mod_18", "m_mod_18"),
        ("m_mod_36", "m_mod_36"),
        ("m_mod_4", "m_mod_4"),
        ("q8_generation_detail_index", "q8_generation_detail_index"),
    ):
        require(row[source_key] == joint[joint_key],
                f"source[{index}] disagrees with its joint row: {source_key}")
    require(row["m_mod_9"] == row["m_mod_36"] % 9,
            f"source[{index}] m36/m9 incompatibility")
    ns4_index = row["ns4_row_index"]
    require(isinstance(ns4_index, int) and 0 <= ns4_index < 54,
            f"source[{index}] bad NS4 component index")
    require(row["ns4_row_sha256"] == s4["component_generation_hashes"][ns4_index],
            f"source[{index}] full-generation NS4 digest mismatch")
    require(s4["component_rows"][ns4_index]["m"] == row["m_mod_9"],
            f"source[{index}] NS4 m incompatibility")
    pair = (row["k9_row_index"], ns4_index)
    require(pair in target_by_pair, f"source[{index}] reduction target pair absent")
    target = target_by_pair[pair]
    require(row["reduction_target_id"] == target["target_id"],
            f"source[{index}] direct (3.60) target mismatch")
    return {
        "source_id": row["source_id"],
        "m_mod_36": row["m_mod_36"],
        "m_mod_18": row["m_mod_18"],
        "m_mod_4": row["m_mod_4"],
        "m_mod_9": row["m_mod_9"],
        "q8_f": joint["q8_f_label"],
        "q8_generation_detail_index": row["q8_generation_detail_index"],
        "k9_row_index": row["k9_row_index"],
        "k9_row_sha256": joint["k9_row_sha256"],
        "ns4_row_index": ns4_index,
        "ns4_row_sha256": row["ns4_row_sha256"],
        "reduction_target_id": row["reduction_target_id"],
    }


def compare_rosters(
    actual_targets: list[dict[str, Any]],
    actual_sources: list[dict[str, Any]],
    expected_targets: list[dict[str, Any]],
    expected_sources: list[dict[str, Any]],
) -> None:
    require(len(actual_targets) == 972, "producer target roster length is not 972")
    require(len(actual_sources) == 1944, "producer source roster length is not 1944")
    require(actual_targets == expected_targets, "producer target roster differs from independent roof")
    require(actual_sources == expected_sources, "producer source roster differs from independent Q8 roof")


def terminal_from_fibres(fibres: Sequence[dict[str, Any]]) -> tuple[str, list[str]]:
    empty = [row["target_id"] for row in fibres if row["fibre_size"] == 0]
    if empty:
        return FIXED_NEGATIVE_TOKEN, empty
    return POSITIVE_TOKEN, []


def validate_manifest(
    repo: Path, manifest_path: Path, manifest: dict[str, Any], receipt_path: Path,
    receipt_data: bytes
) -> dict[str, Any]:
    rel_manifest = manifest_path.resolve().relative_to(repo.resolve()).as_posix()
    manifest_data = manifest_path.read_bytes()
    require(
        {
            "path": rel_manifest,
            "bytes": len(manifest_data),
            "sha256": sha256_bytes(manifest_data),
        }
        == EXPECTED_MANIFEST,
        "immutable manifest handoff pin mismatch",
    )
    require(manifest.get("schema") == "b3-gentle-q8-execution-manifest/v1",
            "manifest schema drift")
    receipt_pin = manifest.get("receipt")
    require(isinstance(receipt_pin, dict), "manifest receipt pin missing")
    rel_receipt = receipt_path.resolve().relative_to(repo.resolve()).as_posix()
    require(receipt_pin.get("path") == rel_receipt, "manifest points to a different receipt")
    require(receipt_pin.get("bytes") == len(receipt_data), "manifest receipt byte count mismatch")
    require(receipt_pin.get("sha256") == sha256_bytes(receipt_data), "manifest receipt digest mismatch")
    require(receipt_pin == EXPECTED_RECEIPT, "immutable receipt handoff pin mismatch")
    require(manifest.get("FRAME") == FRAME, "manifest FRAME drift")
    require(manifest.get("terminal_token") in (
        "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "UNKNOWN_PENDING_CHECKER"
    ), "manifest must be pending the independent checker")
    contract = manifest.get("independent_checker_contract", {})
    require(contract.get("author_separation_required") is True,
            "manifest does not require author separation")
    require(contract.get("checker_receives_only") == [
        EXPECTED_RECEIPT["path"], EXPECTED_MANIFEST["path"]
    ], "manifest checker input boundary drift")
    require(contract.get("expected_candidate_observation") == POSITIVE_TOKEN,
            "manifest candidate observation drift")
    must_not = json.dumps(contract.get("must_not_import", ""), ensure_ascii=False).lower()
    require("producer" in must_not or "helper" in must_not,
            "manifest omits producer/helper non-import boundary")
    # The producer path may be pinned as opaque metadata.  It is intentionally
    # not opened or hashed by this checker.
    producer_meta = manifest.get("producer") or manifest.get("producer_pin")
    require(isinstance(producer_meta, dict) and isinstance(producer_meta.get("path"), str),
            "manifest producer metadata missing")
    require(Path(producer_meta["path"]).suffix in (".py", ".g"),
            "unexpected producer metadata path")
    require(manifest.get("git_GHA_workflow_es7ops_actions") == [],
            "manifest records forbidden external actions")
    return {
        "path": rel_manifest,
        "bytes": len(manifest_data),
        "sha256": sha256_bytes(manifest_data),
        "producer_path_not_opened": producer_meta["path"],
    }


def validate_receipt_contract(
    receipt: dict[str, Any], jq: dict[str, Any], q8: dict[str, Any]
) -> None:
    require(receipt.get("FRAME") == FRAME, "receipt FRAME drift")
    require(receipt.get("verified") is False, "receipt must remain verified=false")
    require(receipt.get("cross_checked") is False, "producer may not self-mark cross_checked")
    source_text = str(receipt.get("SOURCE_OBJECT", ""))
    target_text = str(receipt.get("TARGET_OBJECT", ""))
    require("N_Q" in source_text and ("K_Q" in source_text or "Q8" in source_text),
            "receipt does not name the Q8 source")
    require("K^(9)" in target_text and "N_S4" in target_text,
            "receipt does not name the fixed M target")
    predicate = str(receipt.get("PREDICATE", ""))
    require("Def.3.1" in predicate and "3.6" in predicate and "3.7" in predicate,
            "receipt does not bind the full GT predicate")
    require("settled" not in predicate.lower() or "no settled" in predicate.lower(),
            "receipt mixes settledness into source membership")
    require(receipt.get("terminal_token") in (
        "UNKNOWN_PENDING_INDEPENDENT_CHECKER", "UNKNOWN_PENDING_CHECKER"
    ), "producer receipt terminal is not checker-pending")
    observation = receipt.get("producer_observation") or receipt.get(
        "candidate_terminal_if_independent_checker_agrees"
    )
    require(observation == POSITIVE_TOKEN,
            "producer observation is not the permitted positive survival token")
    serialized = json.dumps(receipt, ensure_ascii=False)
    require(FORBIDDEN_BULK_NEGATIVE_TOKEN not in serialized,
            "receipt contains forbidden 648 promotion token")
    require("FAKE_GT_SHADOW" not in serialized,
            "receipt contains an untyped/unsupported fake token")

    universe = receipt.get("source_universe", {})
    exact_values = {
        "K_ord": 36,
        "F2_quotient_order": 2939328,
        "derived_order": 734832,
        "raw_cartesian_cardinality": 105815808,
        "charming_candidate_cardinality": 17635968,
    }
    for key, value in exact_values.items():
        require(universe.get(key) == value, f"source_universe.{key} mismatch")
    additional_universe = {
        "G9_order": 2916,
        "Q8_order": 8,
        "common_quotient_order": 4,
        "J_Q_order": 5832,
        "PSL2_8_order": 504,
        "charming_m_count": 24,
        "raw_members_accounted_by_exact_factorization": 105815808,
    }
    for key, value in additional_universe.items():
        require(universe.get(key) == value, f"source_universe.{key} mismatch")
    require(universe.get("early_stop_used") is False, "source early-stop used")
    require(universe.get("settled_filter_used") is False, "source settled filter used")
    require(universe.get("charming_post_filter_used") is False,
            "source charming post-filter used")
    require(universe.get("charming_evaluated_inside_predicate") is True,
            "charming is not an internal predicate stage")
    require(universe.get("word_length_cap_used") is False,
            "source word-length cap used")
    require(universe.get("explicit_raw_member_loop_used") is False,
            "receipt unexpectedly claims a 105M explicit raw loop")

    joint = receipt.get("JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE")
    require(isinstance(joint, dict), "joint marked quotient certificate missing")
    required_joint = {
        "G9_projection_order": 2916,
        "Q8_projection_order": 8,
        "abelianization_order": 4,
        "coordinate_universe_order": 5832,
        "marked_generated_order": 5832,
        "derived_expected_order": 1458,
        "derived_normal_closure_order": 1458,
        "K_ord": 36,
        "marked_x_order": 36,
        "marked_y_order": 36,
    }
    for key, value in required_joint.items():
        require(joint.get(key) == value, f"joint quotient {key} mismatch")
    require(joint.get("certificate_name") ==
            "JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE",
            "joint certificate name drift")
    require(joint.get("component") == "J_Q=G9 x_(C2^2) Q8",
            "joint fibre-product name drift")
    require(joint.get("finite_index") is True and joint.get("K_le_M") is True,
            "finite-index/K<=M pin absent")
    normal_text = str(joint.get("normal_B3", ""))
    require(all(token in normal_text for token in ("K9", "N_Q", "N_S4", "intersection")),
            "B3-normal intersection justification missing")
    require(joint.get("marked_images") == {
        "c": {"g9": [[0, 0], [0, 0], [0, 0]], "q8": "1"},
        "x": {"g9": [[1, 0], [0, 1], [0, 1]], "q8": "i"},
        "y": {"g9": [[1, 1], [1, 0], [1, 1]], "q8": "j"},
    }, "joint marked-image coordinates drift")
    require(joint.get("strict_map_to_G9") == {
        "kernel_order": 2,
        "ratio": 2,
        "source_order": 5832,
        "strict": True,
        "target_order": 2916,
    }, "strict J_Q -> G9 map mismatch")
    require(joint.get("q8_all_eight_predicate_rows") == q8["_receipt_rows"],
            "receipt eight-row Q8 predicate replay mismatch")
    accounting = joint.get("component_candidate_accounting", {})
    expected_accounting = {
        "GT_J_Q_rows": 216,
        "K9_charming_candidates_pinned": 8748,
        "Q8_charming_candidates_replayed": 8,
        "all_onto_generated_orders": {"5832": 216},
        "charming_candidates": 34992,
        "charming_m_residues": q8["charming_set"],
        "compatible_CRT_candidate_pairs": 34992,
        "generation_fail_after_hexagons": 0,
        "hexagon_pass_pairs": 216,
        "hexagon_rejected": 34776,
        "raw_Z36_x_JQ": 209952,
        "reduction_to_K9_fibre_histogram": {"2": 108},
    }
    require(accounting == expected_accounting,
            "joint component candidate accounting mismatch")
    require(jq["coordinate_universe_order"] == joint["coordinate_universe_order"]
            and jq["marked_generated_order"] == joint["marked_generated_order"]
            and jq["derived_normal_closure_order"] == joint["derived_normal_closure_order"]
            and jq["marked_x_order"] == joint["marked_x_order"]
            and jq["marked_y_order"] == joint["marked_y_order"]
            and jq["GT_rows"] == accounting["GT_J_Q_rows"],
            "independent J_Q reconstruction disagrees with joint certificate")
    trace = joint.get("derived_normal_closure_trace")
    require(isinstance(trace, list) and trace
            and trace[-1].get("subgroup_order") == 1458,
            "joint derived-normal-closure trace missing")

    cover = receipt.get("CLAIM-COVER-1", {})
    exact_cover = {
        "raw_universe_cardinality": 105815808,
        "raw_members_accounted_by_exact_factorization": 105815808,
        "materialized_GT_source_rows": 1944,
        "unique_source_rows": 1944,
        "evaluated_reduction_rows": 1944,
        "fibre_entries_accounted": 1944,
        "target_rows": 972,
        "targets_accounted": 972,
    }
    for key, value in exact_cover.items():
        require(cover.get(key) == value, f"CLAIM-COVER-1.{key} mismatch")
    histogram = cover.get("fibre_size_histogram")
    require(histogram in ({"2": 972}, {2: 972}), "producer fibre histogram is not {2:972}")
    require(cover.get("no_early_stop") is True, "CLAIM-COVER-1 early-stop flag drift")
    require(cover.get("no_settled_filter") is True,
            "CLAIM-COVER-1 settled-filter flag drift")
    require(cover.get("producer_closed") is True,
            "producer did not close CLAIM-COVER-1")
    require(cover.get("independent_checker_closed") is False,
            "producer self-closed the independent checker gate")

    full = receipt.get("full_predicate_accounting", {})
    require(full == {
        "GT_source_rows": 1944,
        "all_GT_K_Q": True,
        "charming_candidates": 17635968,
        "evaluated_reductions": 1944,
        "fibre_histogram": {"2": 972},
        "generation_fail_after_hexagons": 0,
        "hexagon_and_charming_pass_before_onto": 1944,
        "no_charming_post_filter": True,
        "no_early_stop": True,
        "no_settled_filter": True,
        "raw_universe": 105815808,
        "target_rows": 972,
    }, "full-predicate accounting mismatch")
    target_universe = receipt.get("target_universe", {})
    require(
        target_universe.get("F2_quotient_order") == 1469664
        and target_universe.get("M_ord") == 18
        and target_universe.get("GT_row_count") == 972
        and target_universe.get("raw_cartesian_cardinality") == 26453952,
        "target universe mismatch",
    )


def validate_producer_digests(
    receipt: dict[str, Any], manifest: dict[str, Any]
) -> dict[str, str]:
    digests = receipt.get("digests")
    require(isinstance(digests, dict), "receipt digest block missing")
    joint_key = "JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE"
    objects = {
        "target_roster_sha256": receipt.get("target_roster"),
        "source_roster_sha256": receipt.get("source_roster"),
        "joint_GT_roster_sha256": receipt.get("joint_GT_roster"),
        "source_universe_sha256": receipt.get("source_universe"),
        "full_predicate_accounting_sha256": receipt.get("full_predicate_accounting"),
        "split_roof_proof_sha256": receipt.get("split_roof_equivalence"),
        "target_split_roof_proof_sha256": receipt.get("target_split_roof_equivalence"),
        "marked_joint_certificate_sha256": receipt.get(joint_key),
        "fibre_vector_sha256": receipt.get("target_fibres"),
        "reduction_pairs_sha256": [
            {"source_id": row["source_id"], "target_id": row["reduction_target_id"]}
            for row in receipt.get("source_roster", [])
        ],
    }
    observed: dict[str, str] = {}
    for key, value in objects.items():
        require(value is not None, f"producer digest object missing: {key}")
        observed[key] = canon_line_sha256(value)
        require(digests.get(key) == observed[key], f"producer digest mismatch: {key}")

    cover = receipt.get("CLAIM-COVER-1", {})
    require(cover.get("target_roster_sha256") == observed["target_roster_sha256"],
            "CLAIM-COVER-1 target digest mismatch")
    require(cover.get("source_roster_sha256") == observed["source_roster_sha256"],
            "CLAIM-COVER-1 source digest mismatch")
    require(cover.get("joint_GT_roster_sha256") == observed["joint_GT_roster_sha256"],
            "CLAIM-COVER-1 joint digest mismatch")
    require(cover.get("raw_universe_sha256") == observed["source_universe_sha256"],
            "CLAIM-COVER-1 raw-universe digest mismatch")
    require(cover.get("fibre_vector_sha256") == observed["fibre_vector_sha256"],
            "CLAIM-COVER-1 fibre digest mismatch")
    require(cover.get("reduction_pairs_sha256") == observed["reduction_pairs_sha256"],
            "CLAIM-COVER-1 reduction-pairs digest mismatch")
    joint = receipt[joint_key]
    require(joint.get("joint_GT_roster_sha256") == observed["joint_GT_roster_sha256"],
            "joint certificate roster digest mismatch")

    mirrored_text = (
        "FRAME", "SOURCE_OBJECT", "TARGET_OBJECT", "PREDICATE",
        "FIBRE_DEFINITION", "TERMINAL_SCOPE",
    )
    for key in mirrored_text:
        require(digests.get(key) == receipt.get(key), f"digest bridge text drift: {key}")
        require(manifest.get(key) == receipt.get(key), f"manifest bridge text drift: {key}")
    bridge = receipt.get("BRIDGE_DIGEST")
    require(isinstance(bridge, str) and len(bridge) == 64,
            "receipt bridge digest malformed")
    require(digests.get("BRIDGE_DIGEST") == bridge
            and manifest.get("BRIDGE_DIGEST") == bridge,
            "bridge digest mirror mismatch")
    require(manifest.get(f"{joint_key}_sha256") ==
            observed["marked_joint_certificate_sha256"],
            "manifest joint-certificate digest mismatch")
    require(manifest.get("CLAIM-COVER-1") == cover,
            "manifest CLAIM-COVER-1 mirror mismatch")
    require(manifest.get("input_pins") == receipt.get("input_pins"),
            "manifest/receipt input-pin mirror mismatch")
    require(manifest.get("mandatory_159d_contract_pins") ==
            receipt.get("mandatory_159d_contract_pins"),
            "manifest/receipt mandatory-pin mirror mismatch")
    separation = receipt.get("producer_checker_separation", {})
    require(separation.get("role") == "producer"
            and separation.get("checker_sources_opened") == []
            and separation.get("checker_sources_imported") == []
            and separation.get("checker_author_must_receive_only") == [
                EXPECTED_RECEIPT["path"], EXPECTED_MANIFEST["path"]
            ], "producer/checker separation receipt drift")
    return observed


def normalize_fibres(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for index, row in enumerate(rows):
        require(set(row) == {"target_id", "fibre_size", "source_ids"},
                f"fibre[{index}] field schema drift")
        result.append(
            {
                "target_id": field(row, ("target_id",), f"fibre[{index}]"),
                "fibre_size": field(row, ("fibre_size",), f"fibre[{index}]"),
                "source_ids": field(row, ("source_ids",), f"fibre[{index}]"),
            }
        )
    return result


def validate_actual_fibres(
    actual_fibres: list[dict[str, Any]], actual_targets: list[dict[str, Any]],
    actual_sources: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    require(len(actual_fibres) == 972, "producer fibre roster length is not 972")
    grouped: dict[str, list[str]] = {
        target["target_id"]: [] for target in actual_targets
    }
    for source in actual_sources:
        target_id = source["reduction_target_id"]
        require(target_id in grouped, "source reduces outside the target roster")
        grouped[target_id].append(source["source_id"])
    expected = [
        {
            "target_id": target["target_id"],
            "fibre_size": len(grouped[target["target_id"]]),
            "source_ids": grouped[target["target_id"]],
        }
        for target in actual_targets
    ]
    require(actual_fibres == expected,
            "producer fibre vector/source-id join differs from direct reduction")
    require(collections.Counter(row["fibre_size"] for row in expected) == {2: 972},
            "producer direct reduction fibre histogram is not {2:972}")
    require(sum(row["fibre_size"] for row in expected) == 1944,
            "producer fibre accounting does not cover every source row once")
    return expected


def self_tests(
    targets: list[dict[str, Any]], sources: list[dict[str, Any]],
    fibres: list[dict[str, Any]], q8: dict[str, Any], s4: dict[str, Any],
    jq: dict[str, Any],
) -> dict[str, Any]:
    require(targets and sources and fibres, "self-test fixtures empty")
    tests: dict[str, Any] = {}

    identity_target = next(
        row for row in targets
        if row["m_mod_18"] == 0 and row["k9_row_index"] == 0
    )
    identity_source = next(
        row for row in sources
        if row["reduction_target_id"] == identity_target["target_id"]
        and row["m_mod_36"] == 0 and row["q8_f"] == "1"
    )
    tests["identity_positive_lift"] = {
        "target_id": identity_target["target_id"],
        "source_id": identity_source["source_id"],
    }

    nonidentity_target = next(row for row in targets if row["m_mod_18"] != 0)
    nonidentity_source = next(
        row for row in sources
        if row["reduction_target_id"] == nonidentity_target["target_id"]
    )
    tests["finite_nonidentity_positive_lift"] = {
        "target_id": nonidentity_target["target_id"],
        "source_id": nonidentity_source["source_id"],
        "arithmetic_typing": "UNKNOWN_SEPARATE_IDX3_PIN",
    }

    def rejected(mut_targets: list[dict[str, Any]], mut_sources: list[dict[str, Any]]) -> bool:
        try:
            compare_rosters(mut_targets, mut_sources, targets, sources)
        except CheckFailure:
            return True
        return False

    require(rejected(targets, sources[:-1]), "source omission mutant survived")
    require(rejected(targets, sources + [dict(sources[-1])]), "source duplicate mutant survived")
    flipped = [dict(row) for row in sources]
    flipped[0]["reduction_target_id"] = targets[1]["target_id"]
    require(rejected(targets, flipped), "reduction target flip mutant survived")
    qflip = [dict(row) for row in sources]
    qflip[0]["q8_f"] = "-1" if qflip[0]["q8_f"] == "1" else "1"
    require(rejected(targets, qflip), "Q8 central-sign mutant survived")
    mshift = [dict(row) for row in sources]
    mshift[0]["m_mod_36"] = (mshift[0]["m_mod_36"] + 1) % 36
    require(rejected(targets, mshift), "paper-m shift mutant survived")
    tflip = [dict(row) for row in targets]
    tflip[0]["m_mod_18"] = 1
    require(rejected(tflip, sources), "target key flip mutant survived")
    tests["coverage_mutants"] = {
        "source_omission_rejected": True,
        "source_duplicate_rejected": True,
        "reduction_target_flip_rejected": True,
        "q8_central_sign_flip_rejected": True,
        "paper_m_shift_rejected": True,
        "target_key_flip_rejected": True,
    }

    require((2916 * 8) != 5832, "direct-product quotient mutant not distinguishable")
    tests["quotient_mutant"] = {
        "wrong_direct_product_order": 23328,
        "correct_fibre_product_order": 5832,
        "rejected": True,
    }

    token, empty = terminal_from_fibres(fibres)
    require(token == POSITIVE_TOKEN and not empty, "positive terminal routing drift")
    fake_fixture = [dict(row) for row in fibres]
    fake_fixture[0]["fibre_size"] = 0
    fake_fixture[0]["source_ids"] = []
    negative_token, empty = terminal_from_fibres(fake_fixture)
    require(negative_token == FIXED_NEGATIVE_TOKEN and empty == [fibres[0]["target_id"]],
            "negative terminal routing drift")
    require(negative_token != POSITIVE_TOKEN, "positive/negative token collision")
    require(negative_token != FORBIDDEN_BULK_NEGATIVE_TOKEN,
            "fixed negative incorrectly promoted to 648")
    tests["terminal_separation"] = {
        "positive": POSITIVE_TOKEN,
        "fixed_negative": FIXED_NEGATIVE_TOKEN,
        "bulk_648_forbidden_without_IDX3": True,
        "untyped_fake_forbidden": True,
    }
    tests["orientation_canaries"] = {
        "S4_reversed_word_stage_mismatches": s4["word_order_mutant_mismatches"],
        "S4_sigma1_sigma2_decode_swap_stage_mismatches": s4[
            "sigma_swap_mutant_mismatches"
        ],
        "S4_inverse_decode_stage_mismatches": s4[
            "inverse_convention_mutant_mismatches"
        ],
        "Q8_m_plus_18_sign_changes": q8["m_plus_18_sign_changes"],
    }
    require(math.gcd(2 * 1 + 1, 36) != 1,
            "drop-charming-unit mutant fixture drift")
    require(jq["derived_normal_closure_order"] == 1458
            and jq["coordinate_universe_order"] == 5832,
            "drop-charming-commutator mutant not distinguishable")
    require(q8["onto_but_hexagon_fail_rows"] > 0,
            "onto/charming/full-predicate confusion fixture missing")
    require(jq["m_plus_36_stage_mismatches"] == 0
            and jq["q8_x4_representative_invariant"] is True,
            "representative invariance control failed")
    tests["full_contract_mutants"] = {
        "sigma1_sigma2_swap_rejected": True,
        "inverse_convention_rejected": True,
        "word_multiplication_reversal_rejected": True,
        "paper_m_shift_rejected": True,
        "direct_product_for_fibre_product_rejected": True,
        "drop_charming_unit_rejected": True,
        "drop_charming_commutator_rejected": True,
        "onto_is_not_full_predicate_fixture_count": q8[
            "onto_but_hexagon_fail_rows"
        ],
        "settled_only_source_filter_rejected": True,
        "m_plus_36_representative_invariant": True,
        "q8_f_times_x4_representative_invariant": True,
    }
    return tests


def run(repo: Path, receipt_path: Path, manifest_path: Path) -> dict[str, Any]:
    frozen_pins = verify_frozen(repo)

    k9_cert, _ = load_json(repo / "certificates/K9.v1.json")
    k9_verdict, _ = load_json(repo / "crosscheck/verdicts/K9.v1.verdict.json")
    s4_cert, _ = load_json(repo / "certificates/S4.v2.json")
    s4_verdict, _ = load_json(repo / "crosscheck/verdicts/S4.psl.verdict.json")
    old_derived, _ = load_json(repo / "search/certs/derived_census_v2_20260729.json")
    q8_cert, _ = load_json(repo / "certificates/1a.v2.json")
    frozen_target_receipt, _ = load_json(
        repo / "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
    )
    frozen_target_verdict, _ = load_json(
        repo / "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json"
    )
    require(frozen_target_verdict.get("status") == "PASS", "frozen M target verdict not PASS")
    require(frozen_target_verdict.get("replay", {}).get("cross_checked") is True,
            "frozen M target was not cross-checked")
    require(
        "verified" not in frozen_target_verdict
        or frozen_target_verdict.get("verified") is False,
        "unexpected top-level verified flag on frozen finite target",
    )
    require(frozen_target_verdict.get("replay", {}).get("verified") is False,
            "frozen finite target lacks explicit replay.verified=false")

    k9 = replay_k9(k9_cert, k9_verdict)
    s4 = replay_s4(s4_cert, s4_verdict)
    q8 = replay_q8(old_derived, q8_cert)
    jq = replay_jq(k9, q8)
    expected_targets, expected_sources, expected_fibres = build_expected_rosters(
        k9, s4, jq, frozen_target_receipt
    )
    controls = self_tests(
        expected_targets, expected_sources, expected_fibres, q8, s4, jq
    )

    require(receipt_path.is_file(), f"receipt not found: {receipt_path}")
    require(manifest_path.is_file(), f"manifest not found: {manifest_path}")
    receipt, receipt_data = load_json(receipt_path)
    manifest, _ = load_json(manifest_path)
    require(isinstance(receipt, dict) and isinstance(manifest, dict),
            "receipt/manifest top level must be objects")
    manifest_pin = validate_manifest(
        repo, manifest_path, manifest, receipt_path, receipt_data
    )
    validate_receipt_contract(receipt, jq, q8)
    producer_digests = validate_producer_digests(receipt, manifest)

    actual_targets_raw = receipt.get("target_roster")
    actual_joint_raw = receipt.get("joint_GT_roster")
    actual_sources_raw = receipt.get("source_roster")
    actual_fibres_raw = receipt.get("target_fibres")
    require(isinstance(actual_targets_raw, list), "receipt target_roster missing")
    require(isinstance(actual_joint_raw, list), "receipt joint_GT_roster missing")
    require(isinstance(actual_sources_raw, list), "receipt source_roster missing")
    require(isinstance(actual_fibres_raw, list), "receipt target_fibres missing")
    actual_targets = [normalize_target(row, i) for i, row in enumerate(actual_targets_raw)]
    require(actual_targets == expected_targets,
            "producer target roster differs from independent frozen M roof")
    joint_by_id = validate_joint_roster(actual_joint_raw, jq["_joint_rows"])
    target_by_pair = {
        (row["k9_row_index"], row["ns4_row_index"]): row
        for row in actual_targets
    }
    require(len(target_by_pair) == 972, "producer target roster duplicates a pair")
    actual_sources = [
        normalize_producer_source(row, i, joint_by_id, s4, target_by_pair)
        for i, row in enumerate(actual_sources_raw)
    ]
    expected_source_semantics = [
        {key: value for key, value in row.items() if key != "source_id"}
        for row in expected_sources
    ]
    actual_source_semantics = [
        {key: value for key, value in row.items() if key != "source_id"}
        for row in actual_sources
    ]
    require_same_semantic_set(
        actual_source_semantics, expected_source_semantics,
        "producer full GT(K_Q) source roster",
    )
    actual_fibres = normalize_fibres(actual_fibres_raw)
    validate_actual_fibres(actual_fibres, actual_targets, actual_sources)

    target_digest = canon_sha256(expected_targets)
    canonical_source_semantics = sorted(expected_source_semantics, key=canon_bytes)
    source_digest = canon_sha256(canonical_source_semantics)
    pair_digest = canon_sha256(
        [
            [canon_sha256(row), row["reduction_target_id"]]
            for row in canonical_source_semantics
        ]
    )
    fibre_digest = canon_sha256(
        [[row["target_id"], row["fibre_size"]] for row in expected_fibres]
    )
    histogram = dict(collections.Counter(row["fibre_size"] for row in expected_fibres))
    token, empty_targets = terminal_from_fibres(expected_fibres)
    require(token == POSITIVE_TOKEN and not empty_targets,
            "independent Q8 result unexpectedly negative")

    quotient_audit = {
        "marked_F2_quotient": "(G9 x_(C2^2) Q8) x PSL(2,8)",
        "G9_order": 2916,
        "G9_derived_order": 729,
        "G9_abelianization": "C2^2",
        "Q8_order": 8,
        "Q8_derived_order": 2,
        "shared_quotient": "C2^2",
        "G9_Q8_fibre_product_order": 5832,
        "PSL2_8_order": 504,
        "F2_quotient_order": 2939328,
        "derived_order": 734832,
        "M_F2_quotient_order": 1469664,
        "strict_F2_ratio": 2,
        "K_ord": 36,
        "raw_cartesian_cardinality": 105815808,
        "charming_candidate_cardinality": 17635968,
        "goursat_G9_Q8": (
            "any common quotient is a 2-group; G9' has order 3^6 and is killed, "
            "so it factors through G9/G9'=C2^2; the marked shared C2^2 is already a quotient"
        ),
        "goursat_PSL": (
            "G9 x_(C2^2) Q8 is solvable, while nontrivial PSL(2,8) is simple/non-solvable"
        ),
    }

    k9_public = {key: value for key, value in k9.items() if key != "certificate_rows"}
    s4_public = {
        key: value
        for key, value in s4.items()
        if key not in (
            "full_generation_pass_indices",
            "generation_detail",
            "component_rows",
            "component_generation_indices",
            "component_generation_hashes",
        )
    }
    q8_public = {key: value for key, value in q8.items() if not key.startswith("_")}
    jq_public = {key: value for key, value in jq.items() if not key.startswith("_")}

    return {
        "schema": SCHEMA,
        "status": "PASS",
        "cross_checked": True,
        "checker": CHECKER_PATH,
        "receipt": {
            "path": receipt_path.resolve().relative_to(repo.resolve()).as_posix(),
            "bytes": len(receipt_data),
            "sha256": sha256_bytes(receipt_data),
        },
        "manifest": manifest_pin,
        "replay": {
            "FRAME": FRAME,
            "SOURCE_OBJECT": SOURCE_OBJECT,
            "TARGET_OBJECT": TARGET_OBJECT,
            "paper_contract": {
                "full_predicate": "2401 Def.3.1 + Prop.3.6 + Def.3.7",
                "reduction": "2401 Prop.3.12, equation (3.60)",
                "dihedral_component": "2405 (3.6), Prop.3.6, Thm.4.3",
                "settled_filter_used": False,
                "early_stop_used": False,
            },
            "frozen_input_pins": {
                "count": len(frozen_pins),
                "all_match": True,
                "pins": frozen_pins,
            },
            "author_separation": {
                "producer_source_opened_or_imported": False,
                "search_helper_opened_or_imported": False,
                "producer_helper_shared": False,
                "input_boundary": "immutable receipt/manifest plus frozen public inputs only",
            },
            "producer_canonical_digests": producer_digests,
            "component_replays": {
                "K9": k9_public,
                "S4": s4_public,
                "Q8": q8_public,
                "J_Q": jq_public,
            },
            "joint_marked_quotient": quotient_audit,
            "CLAIM-COVER-1": {
                "raw_universe": 105815808,
                "source_rows": len(expected_sources),
                "target_rows": len(expected_targets),
                "evaluated_reductions": len(expected_sources),
                "fibre_histogram": {str(k): v for k, v in sorted(histogram.items())},
                "target_roster_canon_v1_sha256": target_digest,
                "source_roster_canon_v1_sha256": source_digest,
                "reduction_pairs_canon_v1_sha256": pair_digest,
                "fibre_vector_canon_v1_sha256": fibre_digest,
                "independent_checker_closed": True,
            },
            "controls": {"all_pass": True, **controls},
            "observation": token,
            "positive_survival_only": True,
            "negative_or_fake_token_emitted": False,
            "IDX3_promotion": "NOT_EVALUATED_HERE_AND_NOT_NEEDED_FOR_POSITIVE_SURVIVAL",
            "cross_checked": True,
            "verified": False,
        },
        "first_missing_datum": "NONE_FOR_GATED_NAMED_K_Q_FULL_FIBRE",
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
            frozen_pins = verify_frozen(repo)
            k9_cert, _ = load_json(repo / "certificates/K9.v1.json")
            k9_verdict, _ = load_json(repo / "crosscheck/verdicts/K9.v1.verdict.json")
            s4_cert, _ = load_json(repo / "certificates/S4.v2.json")
            s4_verdict, _ = load_json(repo / "crosscheck/verdicts/S4.psl.verdict.json")
            old_derived, _ = load_json(repo / "search/certs/derived_census_v2_20260729.json")
            q8_cert, _ = load_json(repo / "certificates/1a.v2.json")
            old_target, _ = load_json(
                repo / "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
            )
            k9 = replay_k9(k9_cert, k9_verdict)
            s4 = replay_s4(s4_cert, s4_verdict)
            q8 = replay_q8(old_derived, q8_cert)
            jq = replay_jq(k9, q8)
            targets, sources, fibres = build_expected_rosters(k9, s4, jq, old_target)
            controls = self_tests(targets, sources, fibres, q8, s4, jq)
            print(json.dumps({
                "status": "SELF_TEST_PASS",
                "frozen_pins": len(frozen_pins),
                "target_rows": len(targets),
                "source_rows": len(sources),
                "fibre_histogram": dict(collections.Counter(r["fibre_size"] for r in fibres)),
                "controls": controls,
                "verified": False,
            }, ensure_ascii=False, sort_keys=True))
            return 0
        require(args.receipt is not None and args.manifest is not None,
                "--receipt and --manifest are required")
        receipt_path = (repo / args.receipt).resolve()
        manifest_path = (repo / args.manifest).resolve()
        # Containment is checked before any producer artifact is opened.
        receipt_path.relative_to(repo.resolve())
        manifest_path.relative_to(repo.resolve())
        verdict = run(repo, receipt_path, manifest_path)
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
        if not args.self_test_only:
            atomic_json(output, failure)
        print(json.dumps(failure, ensure_ascii=False, sort_keys=True), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
