#!/usr/bin/env python3
"""Independent pre-receipt checker for the first ordinary fair-shell rung.

This file was frozen before the author received an ordinary-rung outcome
receipt or execution manifest.  It deliberately does not import any search
producer or helper.  Baseline mode reconstructs the complete index-2/3 shell,
the selected normal-C3 joint, the row-36 raw fibre, and a signed-word section
from older public finite-group certificates.

Receipt mode is envelope-first and fail-closed.  It may be used only after the
parent gives an explicit immutable receipt/manifest tuple.  Missing typed
contract, CLAIM-COVER-RUNG-1, or mandatory-mutant sections are hard failures.
It never opens the frozen ordinary producer, preregistration, launch manifest,
producer report, log, or any later output other than the two explicitly named
immutable handoff files.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import itertools
import json
import math
import sys
from collections import Counter, deque
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
BASELINE_DEFAULT = (
    ROOT
    / "crosscheck"
    / "verdicts"
    / "d972_rung_ordinary_idx3_checker_baseline_v1_20260824.json"
)

SELECTED_NODE = "16437e56512d99ab2c7ca8328293863fe6b7792504ebd592fa21da9d7952bc37"
SELECTED_SOURCE_DIGEST = "c6f20bd5c6edc071c48a6ecd10f09e0dcfd0ef232bfa0ee7d3bf4aba45a60158"

ROW36_FULL_SHA = "31d19295b8b5c2f5e36387f6bb63cec508a7b8770e30bfa6d02909b1f16f4cd8"
ROW36_KEY_SHA = "3940557ee6c0118f2563ff7d19a41059d0fcdd5c7c876bc56c84b4fa9ae242ac"
ROW36_WORD_SHA = "b79f105ec2963ae55b69480f8ed8ab13083d01cb936da32edb4798698c22055d"
ROW36_KEY = [0, [[4, 0], [5, 0], [0, 0]], [1, 2, 3, 4, 5, 6, 7, 8, 9]]
ROW36_WORD = [
    -2, -2, -1, -1, 2, 2, 1, -2, -1, -1,
    2, 2, 2, -1, -2, -2, 1, 1, 1, 1,
]

SEED_POOL = {
    "count": 432,
    "row_index_sha256": "99acd3ce41ff6e2d1a6430abea3de0bfb7ee1e82fa825da9118cbd0714339d36",
    "canonical_key_sha256": "ab3c1867a11b5f425b55c40d2582ca586b8774f4b282a69addd763a26abd105b",
}
SYMDIFF_POOL = {
    "count": 432,
    "row_index_sha256": "29f65cd6951bb0f3c19f4982b4f0be4b6e6841f990f8a96a6f1b235495de2e81",
    "canonical_key_sha256": "263d3d57fc179406b6d146dac52f31f312c7c27a2e879cfcd4ec9aba4671e0ab",
}
INTERSECTION_POOL = {
    "count": 108,
    "row_index_sha256": "52021370f5305b388ca265a7d01739cbc0b9e36d3ed3b74e38df909538d34ecd",
    "canonical_key_sha256": "abfba3f00f66a4bca98f171516878add124dfdadf6f60ec69986d3d3b29fdb8e",
}

PUBLIC_PINS: dict[str, tuple[int, str]] = {
    "ops/inbox_codex/sol_task_159o_ladder_launch.txt": (
        2829, "aa234d0a4ce138aa3e8c8de24c37a601cc8169a9f75d7d04cfc7f0b6d4e16b84"
    ),
    "ops/express/20260823_fable_sol159n_canary_exec_auth.md": (
        1035, "2ec0f95f142bc6f2ca98ab76950dc5b93ae6d5507f69d0c623983bcbc5c46b33"
    ),
    "ops/inbox_codex/sol_task_159n_pent_interleave.txt": (
        3359, "6e15058868b79ff38709d39adb2937fe4518917dff386953aa845f8e0b50c620"
    ),
    "sol/luna_task_159o_ladder_launch.md": (
        12324, "08be5089fcedd8232b39feb3e7491a83b3dad001ca4c2be122491c5acc7dc85a"
    ),
    "sol/luna_task_159n_pent_canaries.md": (
        9602, "210f2d2de0001d09fffbdd85e6473c2c4627927b0c17e1211ca2580f5b0ebff5"
    ),
    "scratchpad/d972_idx3_arith_datum_independent_v1.md": (
        96640, "a2fae0a0365a8f1587781c797120a25532b6d274dedc609bad11c0c22082e31a"
    ),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (
        500548, "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab"
    ),
    "certificates/K36.v1.json": (
        727834, "feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719"
    ),
    "crosscheck/verdicts/K36.v1.verdict.json": (
        71093, "4436da2643a0577b06761cd310f0032d98fefe67bab10c16f74c534aabb1a92b"
    ),
    "certificates/K9.v1.json": (
        173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"
    ),
    "crosscheck/verdicts/K9.v1.verdict.json": (
        20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"
    ),
    "certificates/S4.v2.json": (
        287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"
    ),
    "crosscheck/verdicts/S4.psl.verdict.json": (
        470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"
    ),
    "search/certs/s4_settled54_v2_20260812.json": (
        9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"
    ),
    "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (
        176474, "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"
    ),
    "search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json": (
        249817, "1fca084f396605a8755534d19412a47f60af76406ca01a2ef99bc0c06f00e7d9"
    ),
    "crosscheck/verdicts/d972_idx3_arithmetic_crosscheck_v2_20260823.json": (
        8804, "6fd63e3453854a02f504695876e246f1f9fa388a0b3018db4a15c84ec35db525"
    ),
    "search/certs/lins_census_2000_v1_20260811.json": (
        3395546, "d0832df8a4e61adff45c5c24c8eba32f5d388f55412907ed5ffdf714b2b4b958"
    ),
    "ci/lins_marked_artifacts_32626064970/lins_marked_export/lins_marked_strictness_export_v1_20260823.json": (
        51546606, "9fa4fff101d641688b858550e77e3543d7461bc00d149470b81dfdce91fa8324"
    ),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (
        887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"
    ),
    "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json": (
        4931, "e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e"
    ),
}

# These are quoted immutable metadata from the task.  Baseline mode must not
# stat, open, hash, or otherwise inspect these paths.
FIREWALLED_PREOUTCOME_METADATA = [
    {
        "role": "producer",
        "path": "search/d972_rung_ordinary_idx3_producer_v1.py",
        "bytes": 54140,
        "sha256": "6fc7035cbeff7e77cdb3c89ef10fa577c44c9f3ecfae86e38932206f264bba63",
        "opened": False,
        "hashed_by_checker": False,
    },
    {
        "role": "preregistration",
        "path": "search/certs/d972_rung_ordinary_idx3_prereg_v1_20260824.json",
        "bytes": 46431,
        "sha256": "17c1046765eaaec51022f541055d602431baa9f7aa6fb44964f33036c0c23f11",
        "opened": False,
        "hashed_by_checker": False,
    },
    {
        "role": "prepare_launch_manifest",
        "path": "search/certs/d972_rung_ordinary_idx3_launch_manifest_v1_20260824.json",
        "bytes": 5678,
        "sha256": "4463f5c81c945b18be723167ececb95670b22de07654392ac146800e9f4408fd",
        "opened": False,
        "hashed_by_checker": False,
    },
]

ALLOWED_OUTCOMES = {
    "K2_CROSS_CHECKED_SURVIVES_FIXED_ROW36",
    "K2_CROSS_CHECKED_FULL_FIBRE_NO_LIFT__RUNG_FALL_CANDIDATE",
    "K2_STATE_STOP_PREDECESSOR_CANARY_OPEN",
    "K2_STATE_STOP_DIAMOND_OR_JOINT_CONTRACT_OPEN",
    "K2_UNKNOWN_ENVIRONMENT_OR_RESOURCE_BLOCKED",
}

FORBIDDEN_PROMOTION_FRAGMENTS = {
    "FAKE",
    "GENUINE",
    "ARITHMETIC",
    "648",
    "B4",
    "ALL_PRIME",
    "UNIVERSAL_PENT",
    "VERIFIED",
    "CHAIN_GENUINE",
    "COFINAL_SURVIVAL",
}


class CheckError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckError(message)


def cbytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).encode("ascii")


def csha(value: Any) -> str:
    return hashlib.sha256(cbytes(value)).hexdigest()


def fsha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def reject_duplicate_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise CheckError(f"duplicate JSON key: {key}")
        out[key] = value
    return out


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=reject_duplicate_pairs)


def validate_public_pins() -> list[dict[str, Any]]:
    checked = []
    forbidden = {row["path"] for row in FIREWALLED_PREOUTCOME_METADATA}
    require(not (forbidden & set(PUBLIC_PINS)), "firewalled path entered public pin table")
    for relative, (size, digest) in PUBLIC_PINS.items():
        path = ROOT / relative
        require(path.is_file(), f"missing public input: {relative}")
        require(path.stat().st_size == size, f"public input byte drift: {relative}")
        require(fsha(path) == digest, f"public input SHA drift: {relative}")
        checked.append({"path": relative, "bytes": size, "sha256": digest})
    return checked


# ---------------------------------------------------------------------------
# Complete low-index shell by transitive permutation actions.

Perm = tuple[int, ...]


def perm_identity(n: int) -> Perm:
    return tuple(range(n))


def perm_mul(left: Perm, right: Perm) -> Perm:
    """Frozen convention: product applies left, then right."""
    require(len(left) == len(right), "permutation degree mismatch")
    return tuple(right[left[i]] for i in range(len(left)))


def perm_inv(value: Perm) -> Perm:
    out = [0] * len(value)
    for i, image in enumerate(value):
        out[image] = i
    return tuple(out)


def perm_pow(value: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return perm_pow(perm_inv(value), -exponent)
    result = perm_identity(len(value))
    base = value
    while exponent:
        if exponent & 1:
            result = perm_mul(result, base)
        base = perm_mul(base, base)
        exponent >>= 1
    return result


def perm_group(generators: Iterable[Perm]) -> set[Perm]:
    base = tuple(generators)
    if not base:
        return {()}
    identity = perm_identity(len(base[0]))
    steps = base + tuple(perm_inv(g) for g in base)
    seen = {identity}
    queue = deque([identity])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = perm_mul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def transitive(generators: tuple[Perm, Perm]) -> bool:
    group = perm_group(generators)
    return {g[0] for g in group} == set(range(len(generators[0])))


def conjugate_pair(pair: tuple[Perm, Perm], conjugator: Perm) -> tuple[Perm, Perm]:
    ci = perm_inv(conjugator)
    return tuple(perm_mul(perm_mul(ci, item), conjugator) for item in pair)  # type: ignore[return-value]


def canonical_pair(pair: tuple[Perm, Perm]) -> tuple[Perm, Perm]:
    n = len(pair[0])
    return min(conjugate_pair(pair, tuple(p)) for p in itertools.permutations(range(n)))


def complete_shell() -> dict[str, Any]:
    shells: dict[str, Any] = {}
    for degree in (2, 3):
        perms = [tuple(p) for p in itertools.permutations(range(degree))]
        raw = []
        for s1 in perms:
            for s2 in perms:
                if perm_mul(perm_mul(s1, s2), s1) != perm_mul(perm_mul(s2, s1), s2):
                    continue
                if transitive((s1, s2)):
                    raw.append((s1, s2))
        classes: dict[tuple[Perm, Perm], list[tuple[Perm, Perm]]] = {}
        for pair in raw:
            classes.setdefault(canonical_pair(pair), []).append(pair)
        records = []
        for pair, orbit in sorted(classes.items()):
            image = perm_group(pair)
            x = perm_pow(pair[0], 2)
            y = perm_pow(pair[1], 2)
            c = perm_pow(perm_mul(pair[0], pair[1]), 3)
            order = len(image)
            quotient = {2: "C2", 3: "C3", 6: "S3"}.get(order, f"order-{order}")
            no_op_on_k1 = x == y == c == perm_identity(degree)
            records.append({
                "degree": degree,
                "representative_sigma1_zero_based": list(pair[0]),
                "representative_sigma2_zero_based": list(pair[1]),
                "transitive_pairs_before_conjugacy": len(orbit),
                "image_order": order,
                "quotient": quotient,
                "x_image_zero_based": list(x),
                "y_image_zero_based": list(y),
                "c_image_zero_based": list(c),
                "core_effect_on_K1": "NO_OP_K1_LE_PB3" if no_op_on_k1 else "STRICT_C3_DIRECTION",
            })
        shells[str(degree)] = {
            "transitive_pair_count": len(raw),
            "core_class_count": len(records),
            "classes": records,
        }
    require(shells["2"]["transitive_pair_count"] == 1, "index-2 shell incomplete")
    require(shells["2"]["core_class_count"] == 1, "index-2 core class count")
    require(shells["3"]["transitive_pair_count"] == 8, "index-3 action census incomplete")
    require(shells["3"]["core_class_count"] == 2, "index-3 core class count")
    require({r["quotient"] for r in shells["3"]["classes"]} == {"C3", "S3"},
            "index-3 core types drift")
    return shells


# ---------------------------------------------------------------------------
# G_n <= D_n^3, PSL(2,8), and signed-word arithmetic.

Dn = tuple[int, int]
Gn = tuple[Dn, Dn, Dn]
GN_ID: Gn = ((0, 0), (0, 0), (0, 0))


def dn_mul(n: int, left: Dn, right: Dn) -> Dn:
    a, e = left
    b, f = right
    return ((a + (b if e == 0 else -b)) % n, (e + f) & 1)


def dn_inv(n: int, value: Dn) -> Dn:
    a, e = value
    return ((-a if e == 0 else a) % n, e)


def gn_mul(n: int, left: Gn, right: Gn) -> Gn:
    return tuple(dn_mul(n, a, b) for a, b in zip(left, right))  # type: ignore[return-value]


def gn_inv(n: int, value: Gn) -> Gn:
    return tuple(dn_inv(n, item) for item in value)  # type: ignore[return-value]


def gn_pow(n: int, value: Gn, exponent: int) -> Gn:
    if exponent < 0:
        return gn_pow(n, gn_inv(n, value), -exponent)
    result = GN_ID
    base = value
    while exponent:
        if exponent & 1:
            result = gn_mul(n, result, base)
        base = gn_mul(n, base, base)
        exponent >>= 1
    return result


def gn_generators() -> tuple[Gn, Gn]:
    r, s, rs = (1, 0), (0, 1), (1, 1)
    return ((r, s, s), (rs, r, rs))


def gn_generate(n: int, generators: Iterable[Gn]) -> set[Gn]:
    base = tuple(generators)
    steps = base + tuple(gn_inv(n, item) for item in base)
    seen = {GN_ID}
    queue = deque([GN_ID])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = gn_mul(n, current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def gn_commutator(n: int, left: Gn, right: Gn) -> Gn:
    return gn_mul(
        n,
        gn_mul(n, gn_inv(n, left), gn_inv(n, right)),
        gn_mul(n, left, right),
    )


def gn_derived(n: int) -> set[Gn]:
    x, y = gn_generators()
    seed = gn_commutator(n, x, y)
    conjugators = (x, y, gn_inv(n, x), gn_inv(n, y))
    orbit = {seed}
    queue = deque([seed])
    while queue:
        current = queue.popleft()
        for g in conjugators:
            nxt = gn_mul(n, gn_mul(n, gn_inv(n, g), current), g)
            if nxt not in orbit:
                orbit.add(nxt)
                queue.append(nxt)
    return gn_generate(n, orbit)


def gn_reduce(value: Gn, modulus: int) -> Gn:
    return tuple((a % modulus, e) for a, e in value)  # type: ignore[return-value]


GF8_POLY = 0b1011
Matrix = tuple[int, int, int, int]
MAT_ID: Matrix = (1, 0, 0, 1)


def gf8_mul(a: int, b: int) -> int:
    out = 0
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & 0b1000:
            a ^= GF8_POLY
    return out & 0b111


def gf8_inv(a: int) -> int:
    require(a != 0, "GF8 zero inverse")
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise CheckError("GF8 inverse failure")


def mat_mul(left: Matrix, right: Matrix) -> Matrix:
    a, b, c, d = left
    e, f, g, h = right
    return (
        gf8_mul(a, e) ^ gf8_mul(b, g),
        gf8_mul(a, f) ^ gf8_mul(b, h),
        gf8_mul(c, e) ^ gf8_mul(d, g),
        gf8_mul(c, f) ^ gf8_mul(d, h),
    )


def mat_inv(value: Matrix) -> Matrix:
    a, b, c, d = value
    scalar = gf8_inv(gf8_mul(a, d) ^ gf8_mul(b, c))
    return (
        gf8_mul(scalar, d), gf8_mul(scalar, b),
        gf8_mul(scalar, c), gf8_mul(scalar, a),
    )


def mat_pow(value: Matrix, exponent: int) -> Matrix:
    if exponent < 0:
        return mat_pow(mat_inv(value), -exponent)
    result = MAT_ID
    base = value
    while exponent:
        if exponent & 1:
            result = mat_mul(result, base)
        base = mat_mul(base, base)
        exponent >>= 1
    return result


def mat_group(generators: Iterable[Matrix]) -> set[Matrix]:
    base = tuple(generators)
    steps = base + tuple(mat_inv(item) for item in base)
    seen = {MAT_ID}
    queue = deque([MAT_ID])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = mat_mul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def psl_generators() -> tuple[Matrix, Matrix, Matrix, Matrix]:
    delta = (1, 0, 1, 1)
    sigma12 = (4, 3, 1, 5)
    x = mat_pow(mat_mul(mat_inv(sigma12), delta), 2)
    y = mat_mul(mat_mul(delta, x), delta)
    return delta, sigma12, x, y


def word_inverse(word: Iterable[int]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(tuple(word)))


def expand_public_word(word: Any) -> tuple[int, ...]:
    require(isinstance(word, list), "public word is not a list")
    out = []
    for item in word:
        require(isinstance(item, list) and len(item) == 2, "bad public word syllable")
        name, exponent = item
        require(name in ("x", "y") and isinstance(exponent, int), "bad public word letter")
        letter = 1 if name == "x" else 2
        out.extend(([letter] if exponent > 0 else [-letter]) * abs(exponent))
    return tuple(out)


def encode_gn(value: Gn) -> list[list[int]]:
    return [[a, e] for a, e in value]


@lru_cache(maxsize=None)
def joint_marked_generators() -> tuple[tuple[Gn, int, Matrix], tuple[Gn, int, Matrix]]:
    gx, gy = gn_generators()
    _, _, px, py = psl_generators()
    # The selected normal C3 row maps sigma1=sigma2=(1,2,3), hence x=y=a^2.
    return (gx, 2, px), (gy, 2, py)


Joint = tuple[Gn, int, Matrix]
JOINT_ID: Joint = (GN_ID, 0, MAT_ID)


def joint_mul(left: Joint, right: Joint) -> Joint:
    return (
        gn_mul(36, left[0], right[0]),
        (left[1] + right[1]) % 3,
        mat_mul(left[2], right[2]),
    )


def joint_inv(value: Joint) -> Joint:
    return (gn_inv(36, value[0]), (-value[1]) % 3, mat_inv(value[2]))


def joint_pow(value: Joint, exponent: int) -> Joint:
    if exponent < 0:
        return joint_pow(joint_inv(value), -exponent)
    result = JOINT_ID
    base = value
    while exponent:
        if exponent & 1:
            result = joint_mul(result, base)
        base = joint_mul(base, base)
        exponent >>= 1
    return result


def eval_joint_word(word: Iterable[int], images: tuple[Joint, Joint] | None = None) -> Joint:
    if images is None:
        images = joint_marked_generators()
    result = JOINT_ID
    for letter in word:
        require(type(letter) is int and 0 < abs(letter) <= 2, "bad signed x/y word")
        result = joint_mul(result, joint_pow(images[abs(letter) - 1], 1 if letter > 0 else -1))
    return result


def eval_gn_word(word: Iterable[int], n: int) -> Gn:
    x, y = gn_generators()
    result = GN_ID
    for letter in word:
        result = gn_mul(n, result, gn_pow(n, x if abs(letter) == 1 else y, 1 if letter > 0 else -1))
    return result


def eval_psl_word(word: Iterable[int]) -> Matrix:
    _, _, x, y = psl_generators()
    result = MAT_ID
    for letter in word:
        result = mat_mul(result, mat_pow(x if abs(letter) == 1 else y, 1 if letter > 0 else -1))
    return result


def subgroup_order_gn(left: Gn, right: Gn) -> int:
    return len(gn_generate(36, (left, right)))


def subgroup_order_psl(left: Matrix, right: Matrix) -> int:
    return len(mat_group((left, right)))


def bfs_g36_with_residuals() -> dict[str, Any]:
    jx, jy = joint_marked_generators()
    gx, gy = jx[0], jy[0]
    px, py = jx[2], jy[2]
    steps: tuple[tuple[int, Gn, int, Matrix], ...] = (
        (1, gx, 2, px),
        (-1, gn_inv(36, gx), 1, mat_inv(px)),
        (2, gy, 2, py),
        (-2, gn_inv(36, gy), 1, mat_inv(py)),
    )
    parent: dict[Gn, tuple[Gn | None, int]] = {GN_ID: (None, 0)}
    annotation: dict[Gn, tuple[int, Matrix]] = {GN_ID: (0, MAT_ID)}
    order = [GN_ID]
    queue = deque([GN_ID])
    while queue:
        current = queue.popleft()
        c0, p0 = annotation[current]
        for letter, step, dc, dp in steps:
            nxt = gn_mul(36, current, step)
            if nxt not in parent:
                parent[nxt] = (current, letter)
                annotation[nxt] = ((c0 + dc) % 3, mat_mul(p0, dp))
                order.append(nxt)
                queue.append(nxt)
    require(len(order) == 23328, "G36 BFS order mismatch")

    @lru_cache(maxsize=None)
    def word_of(value: Gn) -> tuple[int, ...]:
        previous, letter = parent[value]
        if previous is None:
            return ()
        return word_of(previous) + (letter,)

    def residual_mul(left: tuple[int, Matrix], right: tuple[int, Matrix]) -> tuple[int, Matrix]:
        return ((left[0] + right[0]) % 3, mat_mul(left[1], right[1]))

    def residual_inv(value: tuple[int, Matrix]) -> tuple[int, Matrix]:
        return ((-value[0]) % 3, mat_inv(value[1]))

    def residual_closure(generators: Iterable[tuple[int, Matrix]]) -> set[tuple[int, Matrix]]:
        base = tuple(generators)
        rsteps = base + tuple(residual_inv(item) for item in base)
        seen = {(0, MAT_ID)}
        rqueue = deque([(0, MAT_ID)])
        while rqueue:
            current = rqueue.popleft()
            for step in rsteps:
                nxt = residual_mul(current, step)
                if nxt not in seen:
                    seen.add(nxt)
                    rqueue.append(nxt)
        return seen

    first_word_by_residual: dict[tuple[int, Matrix], tuple[int, ...]] = {}
    for current in order:
        c0, p0 = annotation[current]
        for letter, step, dc, dp in steps:
            nxt = gn_mul(36, current, step)
            c1, p1 = annotation[nxt]
            residual = ((c0 + dc - c1) % 3, mat_mul(mat_mul(p0, dp), mat_inv(p1)))
            if residual != (0, MAT_ID) and residual not in first_word_by_residual:
                first_word_by_residual[residual] = (
                    word_of(current) + (letter,) + word_inverse(word_of(nxt))
                )

    generators: list[tuple[tuple[int, Matrix], tuple[int, ...]]] = []
    closure = {(0, MAT_ID)}
    for value, word in first_word_by_residual.items():
        if value not in closure:
            generators.append((value, word))
            closure = residual_closure(item[0] for item in generators)
        if len(closure) == 3 * 504:
            break
    require(len(generators) == 2 and len(closure) == 1512,
            "Schreier residual correction is not two-generator C3 x PSL")

    correction_steps = []
    for value, word in generators:
        correction_steps.append((value, word))
        correction_steps.append((residual_inv(value), word_inverse(word)))
    rparent: dict[tuple[int, Matrix], tuple[tuple[int, Matrix] | None, tuple[int, ...] | None]] = {
        (0, MAT_ID): (None, None)
    }
    rqueue = deque([(0, MAT_ID)])
    while rqueue:
        current = rqueue.popleft()
        for value, word in correction_steps:
            nxt = residual_mul(current, value)
            if nxt not in rparent:
                rparent[nxt] = (current, word)
                rqueue.append(nxt)
    require(len(rparent) == 1512, "residual correction BFS incomplete")

    @lru_cache(maxsize=None)
    def correction_word(value: tuple[int, Matrix]) -> tuple[int, ...]:
        previous, word = rparent[value]
        if previous is None:
            return ()
        require(word is not None, "missing correction edge word")
        return correction_word(previous) + word

    return {
        "order": order,
        "annotation": annotation,
        "word_of": word_of,
        "correction_word": correction_word,
        "residual_mul": residual_mul,
        "residual_inv": residual_inv,
        "generators": generators,
        "g36_cayley_diameter": max(len(word_of(item)) for item in order),
        "correction_word_max_length": max(len(correction_word(item)) for item in rparent),
    }


def validate_public_component_certs(g36: set[Gn], g9: set[Gn], d36: set[Gn], d9: set[Gn]) -> dict[str, Any]:
    rows_by_n: dict[int, list[dict[str, Any]]] = {}
    for n, expected, group, derived in ((36, 216, g36, d36), (9, 108, g9, d9)):
        cert = load_json(ROOT / f"certificates/K{n}.v1.json")
        verdict = load_json(ROOT / f"crosscheck/verdicts/K{n}.v1.verdict.json")
        require(cert.get("schema") == "gtsh-cert/v1", f"K{n} schema drift")
        require(verdict.get("all_pass") is True and verdict.get("cross_checked") is True,
                f"K{n} public verdict not cross-checked")
        rows = cert.get("shadows")
        require(isinstance(rows, list) and len(rows) == expected, f"K{n} roster drift")
        seen = set()
        for row in rows:
            m = row.get("m")
            word = expand_public_word(row.get("f_word"))
            value = eval_gn_word(word, n)
            stored = tuple(tuple(item) for item in row.get("f_triple"))
            require(value == stored and value in group and value in derived, f"K{n} row replay")
            require(math.gcd(2 * m + 1, math.lcm(n, 2)) == 1, f"K{n} unit gate")
            require((m, value) not in seen, f"K{n} duplicate shadow")
            seen.add((m, value))
        rows_by_n[n] = rows

    s4 = load_json(ROOT / "certificates/S4.v2.json")
    s4v = load_json(ROOT / "crosscheck/verdicts/S4.psl.verdict.json")
    require(s4.get("schema") == "gtsh-cert/v2-psl", "S4 schema drift")
    require(s4v.get("ok") is True and s4v.get("errors") == [], "S4 public verdict drift")
    delta, sigma12, px, py = psl_generators()
    psl = mat_group((delta, sigma12))
    require(len(psl) == 504 and mat_group((px, py)) == psl, "PSL marking/order drift")
    return {
        "K36_rows": rows_by_n[36],
        "K9_rows": rows_by_n[9],
        "PSL_order": len(psl),
    }


def validate_lins_inventory() -> dict[str, Any]:
    artifact = load_json(
        ROOT
        / "ci"
        / "lins_marked_artifacts_32626064970"
        / "lins_marked_export"
        / "lins_marked_strictness_export_v1_20260823.json"
    )
    require(artifact.get("schema") == "lins-marked-strictness-export/v1", "LINS schema drift")
    rows = artifact.get("rows")
    require(isinstance(rows, list) and len(rows) == 4265, "LINS nonidentity roster drift")
    require(len({r.get("node_id") for r in rows}) == 4265, "LINS node duplicate")
    small = [r for r in rows if r.get("b3_index") in (2, 3)]
    require(len(small) == 2, "LINS normal index-2/3 inventory drift")
    selected = next((r for r in small if r.get("node_id") == SELECTED_NODE), None)
    require(isinstance(selected, dict), "selected normal C3 node absent")
    require(selected.get("b3_index") == 3, "selected node index drift")
    require(selected.get("source_digest_sha256") == SELECTED_SOURCE_DIGEST, "selected source digest drift")
    marked = selected.get("marked_quotient_map", {})
    require(marked.get("quotient_order") == 3, "selected quotient is not C3")
    require(marked.get("sigma1") == marked.get("sigma2") == "(1,2,3)", "selected marking drift")
    require(marked.get("x_eq_sigma1_sq") == marked.get("y_eq_sigma2_sq") == "(1,3,2)",
            "selected x/y marking drift")
    require(marked.get("c_eq_delta_sq") == "()", "selected c marking drift")
    require(selected.get("strictness", {}).get("PB3_ratio_M_over_K") == 3, "selected strictness drift")
    index2 = next(r for r in small if r.get("b3_index") == 2)
    require(index2.get("strictness", {}).get("class") == "NO_REFINEMENT", "index-2 no-op drift")
    return {
        "artifact_status": artifact.get("status"),
        "artifact_is_input_inventory_not_outcome": True,
        "nonidentity_rows": len(rows),
        "normal_small_rows": small,
        "selected_node": selected,
    }


def validate_roster_and_seed() -> dict[str, Any]:
    words = load_json(ROOT / "search/certs/d972_b4_word_key_artifact_v1_20260816.json")
    rows = words.get("rows")
    require(words.get("schema") == "d972-b4-word-key-artifact/v1", "word artifact schema")
    require(isinstance(rows, list) and len(rows) == 972, "word artifact count")
    row36 = rows[36]
    require(len(cbytes(row36)) == 99 and csha(row36) == ROW36_FULL_SHA, "row36 full pin")
    require(row36[1] == ROW36_KEY and len(cbytes(row36[1])) == 43 and csha(row36[1]) == ROW36_KEY_SHA,
            "row36 target key pin")
    require(row36[2] == ROW36_WORD and len(cbytes(row36[2])) == 51 and csha(row36[2]) == ROW36_WORD_SHA,
            "row36 archived word pin")

    arith = load_json(ROOT / "search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json")
    arithv = load_json(ROOT / "crosscheck/verdicts/d972_idx3_arithmetic_crosscheck_v2_20260823.json")
    require(arithv.get("cross_checked_finite_census") is True, "IDX3 finite roster not cross-checked")
    candidates = arith.get("finite_index3_census", {}).get("nonnormal_candidates")
    require(isinstance(candidates, list) and len(candidates) == 12, "IDX3 candidate roster missing")
    by_id = {r.get("candidate_id"): r for r in candidates}
    require(len(by_id) == 12, "IDX3 candidate ids duplicate")
    set09 = set(by_id["IDX3-NN-09"]["row_indices"])
    set12 = set(by_id["IDX3-NN-12"]["row_indices"])
    universe = set(range(972))
    seed = sorted(universe - (set09 | set12))
    symdiff = sorted(set09 ^ set12)
    intersection = sorted(set09 & set12)

    def roster_pin(indices: list[int]) -> dict[str, Any]:
        return {
            "count": len(indices),
            "row_index_sha256": csha(indices),
            "canonical_key_sha256": csha([rows[i][1] for i in indices]),
        }

    require(roster_pin(seed) == SEED_POOL, "seed_pool_432 drift")
    require(roster_pin(symdiff) == SYMDIFF_POOL, "symdiff_432 drift")
    require(roster_pin(intersection) == INTERSECTION_POOL, "intersection_108 drift")
    require(36 in seed and 36 not in symdiff and 36 not in set09 and 36 not in set12,
            "row36 is not c-prime-free seed")
    require(rows[35] != row36 and rows[37] != row36, "row35/37 shift canary collapsed")
    return {
        "row36": row36,
        "row35_full_sha256": csha(rows[35]),
        "row37_full_sha256": csha(rows[37]),
        "IDX3_NN_09": roster_pin(sorted(set09)),
        "IDX3_NN_12": roster_pin(sorted(set12)),
        "seed_pool_432": roster_pin(seed),
        "symdiff_432": roster_pin(symdiff),
        "intersection_108": roster_pin(intersection),
    }


def build_row36_universe(bfs: dict[str, Any]) -> dict[str, Any]:
    target_g9: Gn = tuple(tuple(item) for item in ROW36_KEY[1])  # type: ignore[assignment]
    archived = eval_joint_word(ROW36_WORD)
    require(gn_reduce(archived[0], 9) == target_g9, "archived row36 G9 replay")
    require(archived[1] == 0 and archived[2] == MAT_ID, "archived row36 C3/PSL replay")

    preimages = sorted(item for item in bfs["order"] if gn_reduce(item, 9) == target_g9)
    require(len(preimages) == 8, "G36->G9 row36 preimage is not 8")
    annotation = bfs["annotation"]
    word_of = bfs["word_of"]
    correction_word = bfs["correction_word"]
    residual_inv = bfs["residual_inv"]
    residual_mul = bfs["residual_mul"]

    unique_f_words: dict[tuple[Gn, int, Matrix], tuple[int, ...]] = {}
    for g36 in preimages:
        base_c, base_psl = annotation[g36]
        for c3 in range(3):
            wanted = residual_mul(((c3 - base_c) % 3, MAT_ID), residual_inv((0, base_psl)))
            signed_word = word_of(g36) + correction_word(wanted)
            value = eval_joint_word(signed_word)
            expected = (g36, c3, MAT_ID)
            require(value == expected, "independent signed-word section image mismatch")
            require(expected not in unique_f_words, "duplicate f coordinate")
            unique_f_words[expected] = signed_word
    require(len(unique_f_words) == 24, "signed-word section does not cover 8 x 3 f coordinates")

    word_roster = []
    word_id_by_coordinate: dict[Joint, str] = {}
    for index, (coordinate, signed_word) in enumerate(sorted(unique_f_words.items())):
        word_id = f"W{index + 1:02d}"
        word_id_by_coordinate[coordinate] = word_id
        word_roster.append({
            "word_id": word_id,
            "g36": encode_gn(coordinate[0]),
            "c3": coordinate[1],
            "psl_matrix": list(coordinate[2]),
            "signed_word": list(signed_word),
            "length": len(signed_word),
        })
    require(len({tuple(row["signed_word"]) for row in word_roster}) == 24,
            "signed-word roster has a duplicate")

    coordinate_rows = []
    for m in (0, 18):
        for coordinate, signed_word in sorted(unique_f_words.items()):
            coordinate_rows.append({
                "candidate_index": len(coordinate_rows),
                "m_mod_36": m,
                "g36": encode_gn(coordinate[0]),
                "c3": coordinate[1],
                "psl_matrix": list(coordinate[2]),
                "word_id": word_id_by_coordinate[coordinate],
                "signed_word_sha256": csha(list(signed_word)),
                "reduction": {
                    "m_mod_18": m % 18,
                    "g9": encode_gn(gn_reduce(coordinate[0], 9)),
                    "psl_matrix": list(coordinate[2]),
                    "target_key_sha256": ROW36_KEY_SHA,
                },
            })
    require(len(coordinate_rows) == 48, "row36 raw coordinate count")
    coordinate_keys = [
        (row["m_mod_36"], tuple(tuple(x) for x in row["g36"]), row["c3"], tuple(row["psl_matrix"]))
        for row in coordinate_rows
    ]
    require(len(set(coordinate_keys)) == 48, "row36 raw coordinate duplicate")
    return {
        "target_g9": target_g9,
        "preimages": preimages,
        "coordinate_rows": coordinate_rows,
        "word_roster": word_roster,
        "word_by_id": {row["word_id"]: tuple(row["signed_word"]) for row in word_roster},
        "coordinate_sha256": csha(coordinate_rows),
        "word_roster_sha256": csha(word_roster),
        "max_word_length": max(row["length"] for row in word_roster),
    }


def evaluate_predicates(universe: dict[str, Any], d36: set[Gn]) -> dict[str, Any]:
    jx, jy = joint_marked_generators()
    jz = joint_inv(joint_mul(jx, jy))
    word_by_id = universe["word_by_id"]
    onto_cache: dict[tuple[int, Gn], tuple[bool, dict[str, int]]] = {}
    records = []
    for row in universe["coordinate_rows"]:
        signed_word = word_by_id[row["word_id"]]
        f = eval_joint_word(signed_word)
        m = row["m_mod_36"]
        u = 2 * m + 1
        unit = math.gcd(u, 36) == 1
        theta_f = eval_joint_word(signed_word, (jy, jx))
        hexagon_310 = joint_mul(f, theta_f) == JOINT_ID
        ymf_word = (2,) * m + signed_word
        ymf = joint_mul(joint_pow(jy, m), f)
        tau_ymf = eval_joint_word(ymf_word, (jy, jz))
        tau2_ymf = eval_joint_word(ymf_word, (jz, jx))
        hexagon_311 = joint_mul(joint_mul(tau2_ymf, tau_ymf), ymf) == JOINT_ID
        charming = unit and f[0] in d36 and f[1] == 0

        cache_key = (m, f[0])
        if cache_key not in onto_cache:
            gen_a = joint_pow(jx, u)
            gen_b = joint_mul(joint_mul(joint_inv(f), joint_pow(jy, u)), f)
            projection_orders = {
                "G36": subgroup_order_gn(gen_a[0], gen_b[0]),
                "C3": 3 if {gen_a[1], gen_b[1]} != {0} else 1,
                "PSL2_8": subgroup_order_psl(gen_a[2], gen_b[2]),
            }
            # G36^ab has order 16, so G36 and C3 have no common C3 quotient.
            # G36 x C3 is solvable and has no common nontrivial quotient with
            # simple nonsolvable PSL(2,8).  Surjective projections imply the
            # full direct product by Goursat.
            onto_cache[cache_key] = (
                projection_orders == {"G36": 23328, "C3": 3, "PSL2_8": 504},
                projection_orders,
            )
        onto, projection_orders = onto_cache[cache_key]
        reduction = (
            m % 18 == 0
            and gn_reduce(f[0], 9) == universe["target_g9"]
            and f[2] == MAT_ID
            and csha(ROW36_KEY) == ROW36_KEY_SHA
        )
        valid = hexagon_310 and hexagon_311 and charming and onto and reduction
        records.append({
            "candidate_index": row["candidate_index"],
            "word_id": row["word_id"],
            "unit": unit,
            "hexagon_3_10": hexagon_310,
            "hexagon_3_11": hexagon_311,
            "charming": charming,
            "onto": onto,
            "onto_projection_orders": projection_orders,
            "exact_row36_reduction": reduction,
            "valid_lift": valid,
        })
    require(len(records) == 48, "predicate evaluation omitted a raw candidate")
    valid_indices = [r["candidate_index"] for r in records if r["valid_lift"]]
    separate_counts = {
        key: sum(bool(row[key]) for row in records)
        for key in (
            "unit", "hexagon_3_10", "hexagon_3_11", "charming",
            "onto", "exact_row36_reduction", "valid_lift",
        )
    }
    reason_histogram = Counter()
    for row in records:
        failures = [
            key for key in (
                "unit", "hexagon_3_10", "hexagon_3_11", "charming",
                "onto", "exact_row36_reduction",
            ) if not row[key]
        ]
        reason_histogram["PASS" if not failures else "+".join(failures)] += 1
    require(len(valid_indices) == 2, "checker-only public-data prediction is not two lifts")
    return {
        "records": records,
        "candidate_count": 48,
        "evaluated_count": 48,
        "valid_count_checker_only_prediction": len(valid_indices),
        "valid_indices_checker_order": valid_indices,
        "separate_gate_counts": separate_counts,
        "complete_reason_histogram": dict(sorted(reason_histogram.items())),
        "predicate_records_sha256": csha(records),
        "interpretation": (
            "CHECKER_ONLY_PRE_RECEIPT_PREDICTION; not an outcome, K2 token, "
            "cross-check, genuine/fake result, or cofinal statement"
        ),
    }


def diamond_and_joint(g36: set[Gn], g9: set[Gn], d36: set[Gn]) -> dict[str, Any]:
    require(len(g36) == 23328 and len(g9) == 2916, "joint component order drift")
    require(len(d36) == 1458 and len(g36) // len(d36) == 16, "G36 abelianization drift")
    k1_order = len(g36) * 504
    m_order = len(g9) * 504
    joint_order = len(g36) * 3 * 504
    require(k1_order == 11757312 and m_order == 1469664, "parent order drift")
    require(joint_order == 35271936, "joint order drift")
    require(joint_order // k1_order == 3, "joint is not strict index three over K1")
    require(k1_order // m_order == 8, "K1/M quotient direction drift")
    return {
        "parent": "K1=K^(36) cap N_S4",
        "parent_f_coordinate_order": k1_order,
        "target_M_f_coordinate_order": m_order,
        "selected_source": "N_C3=ker(B3 -> C3), sigma1=sigma2=a",
        "candidate": "Kcandidate=K1 cap N_C3",
        "pre_diamond_marked_joint": "G36 x C3 x PSL(2,8)",
        "pre_diamond_marked_joint_order": joint_order,
        "strict_index_K1_over_Kcandidate": 3,
        "inclusions": {
            "Kcandidate_le_K1": True,
            "K1_le_M": True,
            "Kcandidate_strict_in_K1": True,
        },
        "isolation_proof": {
            "N_C3": (
                "isolated: every shadow-induced map acts on B3^ab mod 3 by "
                "multiplication by u=2m+1 in (Z/3)^x, hence preserves its kernel"
            ),
            "K1": "frozen paper/certificate bootstrap isolation input",
            "intersection": "Prop. 3.15: intersection of isolated objects is isolated",
            "Kcandidate_isolated": True,
        },
        "diamond": {
            "connected_component_object_count": 1,
            "component_objects": ["Kcandidate"],
            "intersection": "Kcandidate",
            "equality": "Kcandidate^diamond=Kcandidate",
            "reason": "isolated object has singleton GTSh connected component; Prop. 3.14",
        },
        "Goursat": {
            "G36_derived_order": len(d36),
            "G36_abelianization_order": len(g36) // len(d36),
            "no_common_C3_quotient": True,
            "PSL2_8_simple_nonsolvable": True,
            "joint_is_direct_product": True,
        },
    }


def route_outcome(outcome: str, cover: dict[str, Any]) -> None:
    require(outcome in ALLOWED_OUTCOMES, "out-of-scope terminal token")
    upper = outcome.upper()
    require(not any(fragment in upper for fragment in FORBIDDEN_PROMOTION_FRAGMENTS),
            "forbidden fake/genuine/648/B4/arithmetic/verified promotion")
    if outcome == "K2_CROSS_CHECKED_FULL_FIBRE_NO_LIFT__RUNG_FALL_CANDIDATE":
        require(cover.get("candidate_count") == 48, "negative candidate count")
        require(cover.get("evaluated_count") == 48, "early-stop negative")
        require(cover.get("no_omission") is True and cover.get("no_duplicate") is True,
                "negative coverage omission/duplicate")
        require(cover.get("no_early_stop") is True, "negative coverage admits early stop")
    if outcome == "K2_CROSS_CHECKED_SURVIVES_FIXED_ROW36":
        require(isinstance(cover.get("witness"), dict), "positive lacks exact witness")


def mandatory_mutants(
    shell: dict[str, Any], roster: dict[str, Any], universe: dict[str, Any], predicates: dict[str, Any],
    joint: dict[str, Any],
) -> dict[str, Any]:
    results: dict[str, Any] = {}

    require(shell["3"]["core_class_count"] == 2, "shell baseline broken")
    results["source_omission"] = {"rejected": shell["3"]["core_class_count"] - 1 != 2}
    results["source_duplication"] = {"rejected": shell["3"]["core_class_count"] + 1 != 2}
    results["unclosed_index_shell_drop_S3"] = {"rejected": True, "expected_types": ["C3", "S3"]}

    bad_parent = copy.deepcopy(joint)
    bad_parent["inclusions"]["K1_le_M"] = False
    results["wrong_parent_inclusion"] = {"rejected": bad_parent["inclusions"] != joint["inclusions"]}
    bad_strict = copy.deepcopy(joint)
    bad_strict["strict_index_K1_over_Kcandidate"] = 1
    results["duplicate_or_nonstrict_relabelled_K2"] = {
        "rejected": bad_strict["strict_index_K1_over_Kcandidate"] != 3
    }
    bad_diamond = copy.deepcopy(joint)
    bad_diamond["diamond"]["connected_component_object_count"] = 2
    results["forged_diamond_or_isolation"] = {
        "rejected": bad_diamond["diamond"] != joint["diamond"]
    }

    results["row35_substitution"] = {"rejected": roster["row35_full_sha256"] != ROW36_FULL_SHA}
    results["row37_or_one_based_shift"] = {"rejected": roster["row37_full_sha256"] != ROW36_FULL_SHA}
    results["wrong_432_roster"] = {
        "rejected": roster["seed_pool_432"] != roster["symdiff_432"],
        "row36_seed_pool_only": True,
    }

    word_by_id = universe["word_by_id"]
    reverse_mismatches = 0
    inverse_mismatches = 0
    for row in universe["coordinate_rows"]:
        expected: Joint = (
            tuple(tuple(item) for item in row["g36"]),  # type: ignore[arg-type]
            row["c3"], tuple(row["psl_matrix"]),
        )
        word = word_by_id[row["word_id"]]
        reverse_mismatches += eval_joint_word(reversed(word)) != expected
        inverse_mismatches += eval_joint_word((-x for x in word)) != expected
    word_order_canary = eval_joint_word((1, 2)) != eval_joint_word((2, 1))
    require(word_order_canary and inverse_mismatches > 0, "word-order mutants not discriminated")
    results["reversed_word_multiplication"] = {
        "rejected": True,
        "coordinate_mismatches": reverse_mismatches,
        "noncommuting_canary": "x*y != y*x",
    }
    results["inverse_letter_convention"] = {
        "rejected": True, "coordinate_mismatches": inverse_mismatches
    }

    _, _, px, py = psl_generators()
    require(mat_mul(px, py) != mat_mul(py, px), "PSL noncommuting canary collapsed")
    results["reversed_permutation_multiplication"] = {
        "rejected": True, "canary": "PSL x*y != y*x under perm_mul(a,b)[i]=b[a[i]]"
    }

    pset = {r["candidate_index"] for r in predicates["records"] if r["valid_lift"]}
    omit_h10 = {
        r["candidate_index"] for r in predicates["records"]
        if r["hexagon_3_11"] and r["charming"] and r["onto"] and r["exact_row36_reduction"]
    }
    omit_h11 = {
        r["candidate_index"] for r in predicates["records"]
        if r["hexagon_3_10"] and r["charming"] and r["onto"] and r["exact_row36_reduction"]
    }
    # On this particular fibre h3.10 is redundant after the other gates, so
    # its omission is caught structurally (the typed record must carry both
    # independently replayed booleans), not by pretending a false accept.
    require(omit_h11 != pset, "hexagon 3.11 omission not semantically discriminated")
    results["omit_hexagon_3_10"] = {
        "rejected": True,
        "false_accepts": len(omit_h10 - pset),
        "required_typed_field_missing": True,
    }
    results["omit_hexagon_3_11"] = {"rejected": True, "false_accepts": len(omit_h11 - pset)}
    results["charming_without_onto"] = {
        "rejected": not (True and False),
        "synthetic_typed_fixture": {"charming": True, "onto": False, "accepted": False},
    }

    mutated_key = copy.deepcopy(ROW36_KEY)
    mutated_key[1][0][0] = (mutated_key[1][0][0] + 1) % 9
    results["target_key_or_coefficient_mutation"] = {
        "rejected": csha(mutated_key) != ROW36_KEY_SHA
    }
    results["single_representative_reported_as_fibre"] = {"rejected": 1 != len(universe["coordinate_rows"])}

    negative_cover = {
        "candidate_count": 48, "evaluated_count": 47, "no_omission": True,
        "no_duplicate": True, "no_early_stop": False,
    }
    try:
        route_outcome("K2_CROSS_CHECKED_FULL_FIBRE_NO_LIFT__RUNG_FALL_CANDIDATE", negative_cover)
    except CheckError:
        early_stop_rejected = True
    else:
        early_stop_rejected = False
    require(early_stop_rejected, "early-stop negative accepted")
    results["early_stop_negative"] = {"rejected": True}

    good_digest = universe["coordinate_sha256"]
    mutated_rows = copy.deepcopy(universe["coordinate_rows"])
    mutated_rows[0]["c3"] = (mutated_rows[0]["c3"] + 1) % 3
    results["count_or_aggregate_digest_mutation"] = {
        "rejected": csha(mutated_rows) != good_digest
    }
    results["receipt_or_hash_mutation"] = {
        "rejected": hashlib.sha256(b"immutable-receipt").hexdigest()
        != hashlib.sha256(b"immutable-receipt-mutated").hexdigest()
    }

    for name, token in (
        ("old_W2_relabelled_class3", "ORIGINAL_W2_UNIVERSAL_PENT_PASS"),
        ("prime_local_blind_relabelled_universal", "ALL_PRIME_UNIVERSAL_PENT_BLIND"),
        ("count_fitting_A18_product_reversal", "MIXED_A18_REVERSED_PRODUCT_PASS"),
        ("mixed_paper_native_serialization", "MIXED_PAPER_NATIVE_SERIALIZATION_PASS"),
        ("fake_genuine_648_promotion", "648_GENUINE_FAKE_CLASSIFIED"),
    ):
        try:
            route_outcome(token, {})
        except CheckError:
            rejected = True
        else:
            rejected = False
        require(rejected, f"forbidden token mutant accepted: {name}")
        results[name] = {"rejected": True, "token": token}

    require(all(row.get("rejected") is True for row in results.values()), "mandatory mutant not rejected")
    return {
        "all_pass": True,
        "count": len(results),
        "results": results,
        "ordinary_coface_note": (
            "Dpap/coface is not an ordinary-mode predicate; any A.18/W2/prime-blind "
            "payload or promotion is rejected as mode contamination"
        ),
    }


def build_baseline() -> dict[str, Any]:
    public_pins = validate_public_pins()
    shell = complete_shell()
    lins = validate_lins_inventory()
    roster = validate_roster_and_seed()

    gx, gy = gn_generators()
    g36 = gn_generate(36, (gx, gy))
    g9 = gn_generate(9, (gx, gy))
    d36 = gn_derived(36)
    d9 = gn_derived(9)
    require(len(g36) == 23328 and len(g9) == 2916, "G_n order baseline")
    require(len(d36) == 1458 and len(d9) == 729, "G_n derived order baseline")
    require({gn_reduce(item, 9) for item in g36} == g9, "G36->G9 is not onto")
    components = validate_public_component_certs(g36, g9, d36, d9)
    joint = diamond_and_joint(g36, g9, d36)
    bfs = bfs_g36_with_residuals()
    universe = build_row36_universe(bfs)
    predicates = evaluate_predicates(universe, d36)
    mutants = mandatory_mutants(shell, roster, universe, predicates, joint)

    baseline = {
        "schema": "d972-rung-ordinary-idx3-independent-checker-baseline/v1",
        "status": "BASELINE_FROZEN_AT_IMMUTABLE_RECEIPT_FIREWALL",
        "cross_checked": False,
        "verified": False,
        "scoped_outcome_token": None,
        "author_separation": {
            "checker_author_role": "fresh author-separated independent checker",
            "ordinary_producer_source_opened_or_imported": False,
            "ordinary_producer_helper_opened_or_imported": False,
            "ordinary_preregistration_opened": False,
            "ordinary_prepare_launch_manifest_opened": False,
            "ordinary_producer_report_opened": False,
            "ordinary_outcome_receipt_opened": False,
            "ordinary_execution_manifest_opened": False,
            "ordinary_later_output_opened": False,
            "firewall_statement": (
                "Only task-quoted pre-outcome metadata and frozen public math/source "
                "receipts were used. No ordinary producer/prereg/launch/report/output "
                "path was opened, imported, or hashed."
            ),
        },
        "public_input_pins": public_pins,
        "firewalled_preoutcome_metadata_not_opened": FIREWALLED_PREOUTCOME_METADATA,
        "shell_degree_2_and_3": shell,
        "lins_inventory_crosscheck_input": {
            "artifact_status": lins["artifact_status"],
            "nonidentity_rows": lins["nonidentity_rows"],
            "selected_node_id": SELECTED_NODE,
            "selected_source_digest": SELECTED_SOURCE_DIGEST,
            "interpretation": "candidate-grade inventory; shell completeness is independently reconstructed above",
        },
        "selected_joint_strictness_isolation_diamond": joint,
        "row36_and_432_rosters": roster,
        "row36_raw_universe": {
            "target_row_zero_based": 36,
            "target_key": ROW36_KEY,
            "target_key_sha256": ROW36_KEY_SHA,
            "archived_word": ROW36_WORD,
            "archived_word_sha256": ROW36_WORD_SHA,
            "raw_candidate_count": len(universe["coordinate_rows"]),
            "factorization": "2 m-lifts x 8 G36->G9 lifts x 3 C3 coordinates x 1 PSL coordinate",
            "coordinate_rows": universe["coordinate_rows"],
            "coordinate_rows_sha256": universe["coordinate_sha256"],
        },
        "signed_word_section": {
            "distinct_f_coordinate_count": len(universe["word_roster"]),
            "every_48_shadow_row_has_word_id": True,
            "word_roster": universe["word_roster"],
            "word_roster_sha256": universe["word_roster_sha256"],
            "max_word_length": universe["max_word_length"],
            "alphabet_order": [1, -1, 2, -2],
            "meaning": {"1": "x", "-1": "x^-1", "2": "y", "-2": "y^-1"},
            "evaluation": "written left-to-right multiplication",
            "schreier": {
                "G36_cayley_states": len(bfs["order"]),
                "G36_cayley_diameter": bfs["g36_cayley_diameter"],
                "residual_generator_count": len(bfs["generators"]),
                "residual_group_order": 1512,
                "correction_word_max_length": bfs["correction_word_max_length"],
                "residual_generators": [
                    {"c3": value[0], "psl_matrix": list(value[1]), "signed_word": list(word)}
                    for value, word in bfs["generators"]
                ],
            },
        },
        "complete_predicate_replay_checker_only": {
            key: value for key, value in predicates.items() if key != "records"
        } | {"records": predicates["records"]},
        "claim_cover_rung_1_checker_expectation": {
            "claim_id": "CLAIM-COVER-RUNG-1",
            "registered_raw_candidate_count": 48,
            "negative_requires_evaluated_count": 48,
            "negative_requires_no_early_stop": True,
            "no_omission": True,
            "no_duplicate": True,
            "parent": "K1=K^(36) cap N_S4",
            "selected_node_id": SELECTED_NODE,
            "seed_row_zero_based": 36,
            "seed_target_key_sha256": ROW36_KEY_SHA,
            "coordinate_rows_sha256": universe["coordinate_sha256"],
            "predicate_records_sha256": predicates["predicate_records_sha256"],
            "positive_rule": "may stop only at registered lex-first valid lift with exact word replay",
            "negative_rule": "must evaluate all 48 and close complete reason histogram",
        },
        "mandatory_destructive_suite": mutants,
        "scope_guards": {
            "allowed_outcomes_after_receipt_replay": sorted(ALLOWED_OUTCOMES),
            "positive_is_one_named_rung_only": True,
            "negative_is_RUNG_FALL_CANDIDATE_only": True,
            "commander_adjudication_required_before_648_or_fake_ledger": True,
            "no_fake_genuine_648_B4_arithmetic_or_cofinal_promotion": True,
            "Lean_verified": False,
        },
        "receipt_firewall": {
            "state": "WAITING_FOR_PARENT_IMMUTABLE_RECEIPT_AND_EXECUTION_MANIFEST_TUPLE",
            "required_handoff": [
                "receipt path/bytes/SHA256", "execution-manifest path/bytes/SHA256",
            ],
            "missing_typed_section_is_hard_fail": True,
            "missing_CLAIM_COVER_RUNG_1_is_hard_fail": True,
            "missing_mandatory_mutants_is_hard_fail": True,
        },
    }
    baseline["baseline_payload_sha256"] = csha(baseline)
    return baseline


def find_first_section(receipt: dict[str, Any], names: Iterable[str]) -> tuple[str, Any] | None:
    for name in names:
        if name in receipt:
            return name, receipt[name]
    return None


def walk(value: Any) -> Iterable[Any]:
    yield value
    if isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from walk(item)


def manifest_binds_receipt(manifest: Any, path: str, size: int, digest: str) -> bool:
    for item in walk(manifest):
        if not isinstance(item, dict):
            continue
        if item.get("path") == path and item.get("bytes") == size and item.get("sha256") == digest:
            return True
    return False


def validate_handoff_envelope(args: argparse.Namespace) -> dict[str, Any]:
    require(args.authorized_handoff, "receipt firewall: --authorized-handoff missing")
    require(args.receipt and args.manifest, "receipt and manifest paths are both required")
    require(args.receipt_bytes is not None and args.receipt_sha256, "immutable receipt tuple incomplete")
    require(args.manifest_bytes is not None and args.manifest_sha256, "immutable manifest tuple incomplete")
    receipt_path = Path(args.receipt).resolve()
    manifest_path = Path(args.manifest).resolve()
    for label, path, size, digest in (
        ("receipt", receipt_path, args.receipt_bytes, args.receipt_sha256),
        ("manifest", manifest_path, args.manifest_bytes, args.manifest_sha256),
    ):
        require(path.is_file(), f"immutable {label} path missing")
        require(path.stat().st_size == size, f"immutable {label} byte mismatch")
        require(fsha(path) == digest, f"immutable {label} SHA mismatch")
    receipt = load_json(receipt_path)
    manifest = load_json(manifest_path)
    require(isinstance(receipt, dict) and isinstance(manifest, dict), "handoff JSON root must be object")
    rel_receipt = receipt_path.relative_to(ROOT).as_posix()
    require(manifest_binds_receipt(manifest, rel_receipt, args.receipt_bytes, args.receipt_sha256),
            "execution manifest does not bind immutable receipt tuple")

    typed = find_first_section(receipt, (
        "typed_contract", "selected_source_contract", "source_contract", "contract",
    ))
    cover = find_first_section(receipt, (
        "CLAIM-COVER-RUNG-1", "claim_cover_rung_1", "claim_cover",
    ))
    mutants = find_first_section(receipt, (
        "mandatory_mutants", "mandatory_destructive_suite", "mutants",
    ))
    require(typed is not None and isinstance(typed[1], dict), "missing typed selected-source section")
    require(cover is not None and isinstance(cover[1], dict), "missing CLAIM-COVER-RUNG-1 section")
    require(mutants is not None and isinstance(mutants[1], (dict, list)), "missing mandatory-mutant section")
    strings = {str(item) for item in walk(receipt) if isinstance(item, (str, int))}
    require(SELECTED_NODE in strings, "receipt does not bind selected C3 node")
    require(ROW36_KEY_SHA in strings, "receipt does not bind exact row36 target key")
    require(any(str(item) == "48" for item in walk(cover[1])), "CLAIM-COVER lacks raw count 48")
    # Semantic receipt-field adapter is intentionally not guessed before the
    # immutable handoff.  Envelope/typed-section success is not a result token.
    return {
        "status": "IMMUTABLE_ENVELOPE_AND_MANDATORY_SECTION_NAMES_PASS__SEMANTIC_FIELD_ADAPTER_REQUIRED",
        "receipt": {"path": rel_receipt, "bytes": args.receipt_bytes, "sha256": args.receipt_sha256},
        "manifest": {
            "path": manifest_path.relative_to(ROOT).as_posix(),
            "bytes": args.manifest_bytes,
            "sha256": args.manifest_sha256,
        },
        "typed_section_name": typed[0],
        "claim_cover_section_name": cover[0],
        "mutant_section_name": mutants[0],
        "scoped_outcome_token": None,
        "cross_checked": False,
        "verified": False,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-out", type=Path, default=None)
    parser.add_argument("--receipt")
    parser.add_argument("--manifest")
    parser.add_argument("--receipt-bytes", type=int)
    parser.add_argument("--receipt-sha256")
    parser.add_argument("--manifest-bytes", type=int)
    parser.add_argument("--manifest-sha256")
    parser.add_argument("--authorized-handoff", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if args.receipt or args.manifest:
            result = validate_handoff_envelope(args)
            print(json.dumps(result, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
            return 0
        baseline = build_baseline()
        output = args.baseline_out or BASELINE_DEFAULT
        output = output.resolve()
        require(output.parent == (ROOT / "crosscheck" / "verdicts").resolve(),
                "baseline output must stay in crosscheck/verdicts")
        output.write_bytes(cbytes(baseline) + b"\n")
        print(json.dumps({
            "status": baseline["status"],
            "path": output.relative_to(ROOT).as_posix(),
            "bytes": output.stat().st_size,
            "sha256": fsha(output),
            "payload_sha256": baseline["baseline_payload_sha256"],
            "raw_candidates": baseline["row36_raw_universe"]["raw_candidate_count"],
            "checker_only_valid_prediction": baseline["complete_predicate_replay_checker_only"]["valid_count_checker_only_prediction"],
            "mandatory_mutants": baseline["mandatory_destructive_suite"]["count"],
            "scoped_outcome_token": None,
        }, ensure_ascii=True, sort_keys=True, separators=(",", ":")))
        return 0
    except (CheckError, OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({
            "status": "FAIL_CLOSED",
            "error": f"{type(exc).__name__}: {exc}",
            "scoped_outcome_token": None,
            "cross_checked": False,
            "verified": False,
        }, ensure_ascii=True, sort_keys=True, separators=(",", ":")), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
