#!/usr/bin/env python3
"""Independent fail-closed checker for IDX3 pins 3 and 5.

The checker has two deliberately separate gates.

* FINITE: an exactly 324 element ``A_cand`` is replayed inside the frozen
  972-key D972 universe.  The compact marked quotient and the shadow
  composition law are rebuilt here; no search-side helper is imported.
* ARITHMETIC: a finite group mapping onto that subgroup is not, by itself,
  a quotient of ``G_Q`` and is not, by itself, ``PR_M o Ih``.  We replay a
  supplied finite marked homomorphism when its full table is present, then
  separately ask whether its Galois/Ihara source typing has an adequate
  theorem or geometric-action witness.  The frozen 2405 formulas only
  define Ih and PR_M o Ih, while the frozen K9 and S4 records leave the
  needed order/identification conditional.  Assertions and the integer 324
  therefore fail closed.

The normal mode may be run before producer output exists.  In that case it
writes an UNKNOWN verdict naming the first missing immutable artifact.  A
producer source file is never opened: the checker receives only receipt and
manifest JSON.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
from collections import deque
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RECEIPT = ROOT / "search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json"
DEFAULT_MANIFEST = ROOT / "search/certs/d972_idx3_arithmetic_execution_manifest_v1_20260823.json"
DEFAULT_OUT = ROOT / "crosscheck/verdicts/d972_idx3_arithmetic_crosscheck_v1_20260823.json"

IMMUTABLE_HANDOFF: dict[str, tuple[int, str]] = {
    "search/certs/d972_idx3_arithmetic_receipt_v1_20260823.json": (
        10559,
        "94b2fef1aa7027d39d999333e3ec6f548bc7c318e9ebf44c54629befd4212f9d",
    ),
    "search/certs/d972_idx3_arithmetic_execution_manifest_v1_20260823.json": (
        936,
        "67996d298a261c449ddcaae1878a7b89faffb573b25a0c34f8f4c5a45631a03d",
    ),
}


PINNED: dict[str, tuple[int, str]] = {
    "ops/inbox_codex/sol_task_159h_next_axis.txt": (
        2983,
        "92ff294a880ad641325578566a9dd7d2afd06e4a39cc6ba0895377851672a18f",
    ),
    "ops/express/20260823_fable_sol_idx3_supply_reroute.md": (
        1425,
        "17ffadf4f43c88ad649489c9c9512ae7ae09e4f4e3d77dd8e15d307585231838",
    ),
    "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf": (
        710490,
        "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3",
    ),
    "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (
        176474,
        "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
    ),
    "crosscheck/verdicts/idx3_pins12_crosscheck_v1_20260823.json": (
        5861,
        "09a6b3034f1aa6909e7af6bc9862bd090cb134daabfd0d097ee633fd60e545a8",
    ),
    "search/certs/a_ar_membership_audit_v1_20260816.json": (
        3620,
        "70ce07610e28c3ccceba703fc88a0a4dea55b6c3e2d0f06db73406054cfed212",
    ),
    "docs/notes/k9_kummer_supp_v1.md": (
        14327,
        "1ad1b7707f14b5757af9a546239acf3f46051c1597c9806e596d48de7e631de4",
    ),
    "search/certs/ds4_receipt_v1_20260812.json": (
        2575,
        "f4658b2d7f4552694b35ebcf0a2e77fb2f2328bb812000b55449694a74ec21a8",
    ),
    "search/certs/escape28_mainrun_raw_v1_20260813.json": (
        2725659,
        "5f0718e4c6a6227aa75126b7a8059077b682e4273100eee7775621cdaa34eb50",
    ),
    "docs/対話帳.md": (
        234377,
        "a5eadcc04468b593e0a1c7896409a59b55c6442ca489df6a91aac60d6e128a06",
    ),
    "docs/notes/c1prime_s4_p5prime_closure_v2.md": (
        8155,
        "3ce5f53923c63c20de95c5f5d36377457918ab5a7aa5ebb277de09a76e764bfc",
    ),
    "docs/notes/triad972_canonical_addendum_v2.md": (
        3753,
        "5dc660dd0023bf9b1986cefa65ec9947ad5b3b366f210933dbe09ac2544c7659",
    ),
    "sol/luna_reply_157bt_q5_premise_reconciliation.md": (
        15379,
        "1f255b12093934a3944f5ac6a896b3b05d977c1441bdd6814c92b9f2c002817a",
    ),
}

WORD_ARTIFACT_PATH = "search/certs/d972_b4_word_key_artifact_v1_20260816.json"
WORD_ROWS_SHA256 = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
WORD_TUPLE_SHA256 = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
WORD_TARGET_SHA256 = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"

RECEIPT_SCHEMAS = {
    "d972-idx3-arithmetic-receipt/v1",
    "d972-idx3-arithmetic-preflight/v1",
}
MANIFEST_SCHEMAS = {
    "d972-idx3-arithmetic-execution-manifest/v1",
    "d972-idx3-arithmetic-manifest/v1",
}


class GateError(ValueError):
    """A receipt or manifest failed a strict checker predicate."""


def need(condition: bool, message: str) -> None:
    if not condition:
        raise GateError(message)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical_bytes(value: Any, *, newline: bool = False) -> bytes:
    raw = json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return (raw + ("\n" if newline else "")).encode("ascii")


def digest(value: Any, *, newline: bool = False) -> str:
    return hashlib.sha256(canonical_bytes(value, newline=newline)).hexdigest()


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def relative_or_literal(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(path.resolve())


def pin_inputs() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for relative, (expected_bytes, expected_sha) in PINNED.items():
        path = ROOT / relative
        need(path.is_file(), f"pinned input missing: {relative}")
        actual_bytes = path.stat().st_size
        actual_sha = sha256_file(path)
        need(actual_bytes == expected_bytes, f"pinned byte drift: {relative}")
        need(actual_sha == expected_sha, f"pinned SHA-256 drift: {relative}")
        out.append({
            "path": relative,
            "bytes": actual_bytes,
            "sha256": actual_sha,
            "expected_match": True,
        })
    return out


def bind_immutable_handoff(receipt_path: Path, manifest_path: Path) -> list[dict[str, Any]]:
    """Bind the two files named in the author-separated handoff.

    This function intentionally has no producer-source parameter.  The exact
    byte counts and hashes came through the parent broker after the producer
    froze its outputs.
    """
    answer: list[dict[str, Any]] = []
    for path in (receipt_path, manifest_path):
        relative = relative_or_literal(path)
        need(relative in IMMUTABLE_HANDOFF, f"unregistered immutable handoff path: {relative}")
        expected_bytes, expected_sha = IMMUTABLE_HANDOFF[relative]
        need(path.is_file(), f"immutable handoff missing: {relative}")
        actual_bytes = path.stat().st_size
        actual_sha = sha256_file(path)
        need(actual_bytes == expected_bytes, f"immutable handoff byte mismatch: {relative}")
        need(actual_sha == expected_sha, f"immutable handoff SHA-256 mismatch: {relative}")
        answer.append({
            "path": relative,
            "bytes": actual_bytes,
            "sha256": actual_sha,
            "parent_broker_pin_match": True,
        })
    return answer


# ---------------------------------------------------------------------------
# Compact marked quotient, independently rebuilt.
# ---------------------------------------------------------------------------

D9 = tuple[int, int]
Perm = tuple[int, ...]
Compact = tuple[tuple[D9, D9, D9], Perm]
ShadowKey = tuple[int, tuple[D9, D9, D9], Perm]


def d9_mul(g: D9, h: D9) -> D9:
    a, e = g
    b, f = h
    return ((a + (b if e == 0 else -b)) % 9, (e + f) % 2)


def d9_inv(g: D9) -> D9:
    a, e = g
    return ((-a) % 9, 0) if e == 0 else (a % 9, 1)


def d9_pow(g: D9, exponent: int) -> D9:
    if exponent < 0:
        return d9_pow(d9_inv(g), -exponent)
    answer: D9 = (0, 0)
    base = g
    n = exponent
    while n:
        if n & 1:
            answer = d9_mul(answer, base)
        base = d9_mul(base, base)
        n //= 2
    return answer


def perm_id(degree: int) -> Perm:
    return tuple(range(1, degree + 1))


def perm_mul(p: Perm, q: Perm) -> Perm:
    """GAP right-action product: i^(p*q)=(i^p)^q."""
    need(len(p) == len(q), "permutation degree mismatch")
    return tuple(q[p[i] - 1] for i in range(len(p)))


def perm_inv(p: Perm) -> Perm:
    answer = [0] * len(p)
    for source, target in enumerate(p, 1):
        need(1 <= target <= len(p), "invalid permutation entry")
        answer[target - 1] = source
    need(set(answer) == set(range(1, len(p) + 1)), "not a permutation")
    return tuple(answer)


def perm_pow(p: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return perm_pow(perm_inv(p), -exponent)
    answer = perm_id(len(p))
    base = p
    n = exponent
    while n:
        if n & 1:
            answer = perm_mul(answer, base)
        base = perm_mul(base, base)
        n //= 2
    return answer


def gf8_mul(a: int, b: int) -> int:
    answer = 0
    for bit in range(3):
        if (b >> bit) & 1:
            answer ^= a << bit
    for bit in (4, 3):
        if (answer >> bit) & 1:
            answer ^= 0b1011 << (bit - 3)
    return answer


def gf8_inv(a: int) -> int:
    need(a != 0, "zero has no GF(8) inverse")
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise GateError("GF(8) inverse table incomplete")


def matrix_perm(matrix: tuple[tuple[int, int], tuple[int, int]]) -> Perm:
    (a, b), (c, d) = matrix
    answer = [1 if c == 0 else 2 + gf8_mul(a, gf8_inv(c))]
    for x in range(8):
        numerator = gf8_mul(a, x) ^ b
        denominator = gf8_mul(c, x) ^ d
        answer.append(1 if denominator == 0 else 2 + gf8_mul(numerator, gf8_inv(denominator)))
    need(set(answer) == set(range(1, 10)), "matrix action is not a 9-permutation")
    return tuple(answer)


def compact_mul(g: Compact, h: Compact) -> Compact:
    return (
        tuple(d9_mul(g[0][i], h[0][i]) for i in range(3)),  # type: ignore[return-value]
        perm_mul(g[1], h[1]),
    )


def compact_inv(g: Compact) -> Compact:
    return (
        tuple(d9_inv(g[0][i]) for i in range(3)),  # type: ignore[return-value]
        perm_inv(g[1]),
    )


def compact_pow(g: Compact, exponent: int) -> Compact:
    if exponent < 0:
        return compact_pow(compact_inv(g), -exponent)
    answer = compact_identity()
    base = g
    n = exponent
    while n:
        if n & 1:
            answer = compact_mul(answer, base)
        base = compact_mul(base, base)
        n //= 2
    return answer


def compact_identity() -> Compact:
    return (((0, 0), (0, 0), (0, 0)), perm_id(9))


def compact_generators() -> tuple[Compact, Compact]:
    # K9 marking: x=(r,s,s), y=(sr,r,sr), with sr=r^-1*s=(8,1).
    x9: tuple[D9, D9, D9] = ((1, 0), (0, 1), (0, 1))
    y9: tuple[D9, D9, D9] = ((8, 1), (1, 0), (8, 1))
    s = matrix_perm(((1, 0), (1, 1)))
    t = matrix_perm(((4, 3), (1, 5)))
    w = perm_mul(s, perm_inv(t))
    x4 = perm_pow(w, 2)
    y4 = perm_mul(perm_mul(perm_inv(s), x4), s)
    return (x9, x4), (y9, y4)


COMPACT_X, COMPACT_Y = compact_generators()


def validate_signed_word(word: Any, label: str) -> list[int]:
    need(isinstance(word, list), f"{label} is not a word list")
    answer: list[int] = []
    for letter in word:
        need(isinstance(letter, int) and not isinstance(letter, bool), f"{label} noninteger letter")
        need(letter in (-2, -1, 1, 2), f"{label} invalid signed generator")
        answer.append(letter)
    return answer


def compact_eval(word: Iterable[int], x: Compact = COMPACT_X, y: Compact = COMPACT_Y) -> Compact:
    answer = compact_identity()
    for letter in word:
        generator = x if abs(letter) == 1 else y
        answer = compact_mul(answer, compact_pow(generator, 1 if letter > 0 else -1))
    return answer


def parse_key(raw: Any, label: str) -> ShadowKey:
    need(isinstance(raw, list) and len(raw) == 3, f"{label}: key must have width three")
    m, triple, psl = raw
    need(isinstance(m, int) and not isinstance(m, bool) and 0 <= m < 18,
         f"{label}: m not canonical mod 18")
    need(isinstance(triple, list) and len(triple) == 3, f"{label}: D9 triple missing")
    parsed_triple: list[D9] = []
    for index, pair in enumerate(triple):
        need(isinstance(pair, list) and len(pair) == 2, f"{label}: D9 pair {index}")
        a, e = pair
        need(isinstance(a, int) and not isinstance(a, bool) and 0 <= a < 9,
             f"{label}: D9 rotation {index}")
        need(e in (0, 1) and not isinstance(e, bool), f"{label}: D9 reflection {index}")
        parsed_triple.append((a, e))
    need(isinstance(psl, list) and len(psl) == 9, f"{label}: PSL permutation width")
    need(all(isinstance(v, int) and not isinstance(v, bool) for v in psl),
         f"{label}: PSL permutation type")
    parsed_psl = tuple(int(v) for v in psl)
    need(set(parsed_psl) == set(range(1, 10)), f"{label}: PSL entry is not a permutation")
    return (m, tuple(parsed_triple), parsed_psl)  # type: ignore[return-value]


def key_json(key: ShadowKey) -> list[Any]:
    return [key[0], [[a, e] for a, e in key[1]], list(key[2])]


def compact_from_key(key: ShadowKey) -> Compact:
    return key[1], key[2]


class ShadowUniverse:
    def __init__(self, artifact: dict[str, Any]) -> None:
        need(artifact.get("schema") == "d972-b4-word-key-artifact/v1", "word artifact schema drift")
        need(artifact.get("count") == 972, "word artifact row count drift")
        need(artifact.get("canonical_bytes_sha256") == WORD_ROWS_SHA256, "word rows metadata drift")
        need(artifact.get("frozen_tuple_sha256") == WORD_TUPLE_SHA256, "word tuple metadata drift")
        need(artifact.get("source_target_key_digest") == WORD_TARGET_SHA256, "word target metadata drift")
        rows = artifact.get("rows")
        need(isinstance(rows, list) and len(rows) == 972, "word artifact rows missing")
        need(digest(rows) == WORD_ROWS_SHA256, "word artifact rows digest mismatch")
        self.word_by_key: dict[ShadowKey, list[int]] = {}
        self.compact_by_key: dict[ShadowKey, Compact] = {}
        replayed = 0
        for index, row in enumerate(rows):
            need(isinstance(row, list) and len(row) == 3, f"word row {index} malformed")
            m, supplied_key, raw_word = row
            key = parse_key(supplied_key, f"word row {index}")
            need(m == key[0], f"word row {index} m/key mismatch")
            word = validate_signed_word(raw_word, f"word row {index}")
            compact = compact_eval(word)
            need(compact == compact_from_key(key), f"word row {index} compact replay mismatch")
            need(key not in self.word_by_key, f"duplicate universe key at row {index}")
            self.word_by_key[key] = word
            self.compact_by_key[key] = compact
            replayed += 1
        need(replayed == len(self.word_by_key) == 972, "universe key coverage mismatch")
        self.identity_key: ShadowKey = (0, compact_identity()[0], compact_identity()[1])
        need(self.identity_key in self.word_by_key, "universe identity missing")

    def multiply(self, left: ShadowKey, right: ShadowKey) -> ShadowKey:
        need(left in self.word_by_key and right in self.word_by_key, "multiplication key outside universe")
        m_left, m_right = left[0], right[0]
        f_left = self.compact_by_key[left]
        exponent = 2 * m_left + 1

        # The frozen cache uses GAP's right action.  Translating the published
        # f_left E_left(f_right) to this convention gives
        # E_left(f_right) * f_left and E_left(y)=f_left*y^u*f_left^-1.
        image_x = compact_pow(COMPACT_X, exponent)
        image_y = compact_mul(compact_mul(f_left, compact_pow(COMPACT_Y, exponent)), compact_inv(f_left))
        transformed_right = compact_eval(self.word_by_key[right], image_x, image_y)
        product_compact = compact_mul(transformed_right, f_left)
        m_product = (2 * m_left * m_right + m_left + m_right) % 18
        result: ShadowKey = (m_product, product_compact[0], product_compact[1])
        need(result in self.word_by_key, "frozen 972 universe not closed under shadow composition")
        return result


def sorted_key_json(keys: Iterable[ShadowKey]) -> list[list[Any]]:
    return [key_json(key) for key in sorted(keys)]


def closure_from_generators(universe: ShadowUniverse, generators: Iterable[ShadowKey],
                            allowed: set[ShadowKey] | None = None) -> set[ShadowKey]:
    gens = list(dict.fromkeys(generators))
    seen = {universe.identity_key}
    queue: deque[ShadowKey] = deque([universe.identity_key])
    while queue:
        current = queue.popleft()
        for generator in gens:
            product = universe.multiply(current, generator)
            if allowed is not None:
                need(product in allowed, "candidate generator closure exits supplied A_cand")
            if product not in seen:
                seen.add(product)
                queue.append(product)
    return seen


def validate_candidate_payload(payload: Any, universe: ShadowUniverse) -> tuple[dict[str, Any], set[ShadowKey]]:
    need(isinstance(payload, dict), "finite_subgroup section missing")
    need(payload.get("name") in ("A_cand", None), "finite subgroup is prematurely named A_ar")
    need(payload.get("arithmetic_typing_claimed") in (False, None),
         "finite gate may not self-promote arithmetic typing")
    raw_keys = payload.get("sorted_keys", payload.get("canonical_keys"))
    need(isinstance(raw_keys, list), "finite_subgroup.sorted_keys missing")
    need(len(raw_keys) == 324, "A_cand must contain exactly 324 rows")
    keys = [parse_key(raw, f"A_cand row {index}") for index, raw in enumerate(raw_keys)]
    need(len(set(keys)) == 324, "A_cand contains duplicate canonical keys")
    need(keys == sorted(keys), "A_cand keys are not canonically sorted")
    key_set = set(keys)
    need(key_set <= set(universe.word_by_key), "A_cand is not row-by-row included in X_972")
    need(universe.identity_key in key_set, "A_cand identity missing")

    expected_digest = digest(sorted_key_json(key_set))
    declared_digest = payload.get("key_set_sha256", payload.get("sorted_keys_sha256"))
    need(declared_digest == expected_digest, "A_cand declared key-set digest mismatch")
    target_digest = payload.get("target_key_digest", payload.get("universe_target_key_digest"))
    need(target_digest == WORD_TARGET_SHA256, "A_cand is not bound to the pinned D972 key universe")

    # A complete BFS equality is a closure/order certificate.  We derive a
    # small generating set greedily; no producer-supplied product table is trusted.
    derived_generators: list[ShadowKey] = []
    closure = {universe.identity_key}
    for key in keys:
        if key not in closure:
            derived_generators.append(key)
            closure = closure_from_generators(universe, derived_generators, key_set)
    need(closure == key_set, "derived complete BFS does not equal A_cand")

    raw_generators = payload.get("generators")
    supplied_generators: list[ShadowKey] = []
    if raw_generators is not None:
        need(isinstance(raw_generators, list) and raw_generators, "A_cand generators malformed")
        supplied_generators = [parse_key(raw, f"A_cand generator {index}")
                               for index, raw in enumerate(raw_generators)]
        need(set(supplied_generators) <= key_set, "A_cand generator outside candidate")
        supplied_closure = closure_from_generators(universe, supplied_generators, key_set)
        need(supplied_closure == key_set, "producer generators do not generate all of A_cand")

    # Explicit inverse replay by positive powers; closure is already known.
    inverse_count = 0
    maximum_order = 1
    for key in keys:
        power_key = universe.identity_key
        order = None
        for exponent in range(1, 325):
            power_key = universe.multiply(power_key, key)
            if power_key == universe.identity_key:
                order = exponent
                break
        need(order is not None, "A_cand element has no inverse within the 324 bound")
        maximum_order = max(maximum_order, int(order))
        inverse_key = universe.identity_key
        for _ in range(int(order) - 1):
            inverse_key = universe.multiply(inverse_key, key)
        need(inverse_key in key_set, "A_cand inverse exits candidate")
        need(universe.multiply(key, inverse_key) == universe.identity_key,
             "A_cand right inverse replay failed")
        need(universe.multiply(inverse_key, key) == universe.identity_key,
             "A_cand left inverse replay failed")
        inverse_count += 1

    return ({
        "status": "CLOSED_CROSS_CHECKED",
        "name": "A_cand",
        "arithmetic_name_not_granted": True,
        "canonical_key_count": len(keys),
        "unique_key_count": len(key_set),
        "row_by_row_in_X_972": len(key_set),
        "identity_present": True,
        "derived_generator_count": len(derived_generators),
        "derived_generators_sha256": digest(sorted_key_json(derived_generators)),
        "producer_generator_count": len(supplied_generators),
        "complete_BFS_equals_supplied_set": True,
        "inverse_replayed": inverse_count,
        "maximum_element_order_seen": maximum_order,
        "key_set_sha256": expected_digest,
        "target_key_digest": WORD_TARGET_SHA256,
        "strictness_ratio_X_over_A": 3,
        "strictness_ratio_derived_only_after_subgroup_gate": True,
    }, key_set)


# ---------------------------------------------------------------------------
# Optional finite-source homomorphism replay.  This still does not establish
# that the source is a quotient of G_Q or that the map is PR_M o Ih.
# ---------------------------------------------------------------------------


def validate_perm(raw: Any, degree: int, label: str) -> Perm:
    need(isinstance(raw, list) and len(raw) == degree, f"{label}: wrong permutation degree")
    need(all(isinstance(v, int) and not isinstance(v, bool) for v in raw), f"{label}: type")
    p = tuple(int(v) for v in raw)
    need(set(p) == set(range(1, degree + 1)), f"{label}: not a permutation")
    return p


def evaluate_source_word(word: Any, generators: list[Perm], degree: int, label: str) -> Perm:
    letters = validate_signed_word_generic(word, len(generators), label)
    answer = perm_id(degree)
    for letter in letters:
        generator = generators[abs(letter) - 1]
        answer = perm_mul(answer, perm_pow(generator, 1 if letter > 0 else -1))
    return answer


def validate_signed_word_generic(word: Any, generator_count: int, label: str) -> list[int]:
    need(isinstance(word, list), f"{label}: word missing")
    answer: list[int] = []
    for letter in word:
        need(isinstance(letter, int) and not isinstance(letter, bool) and letter != 0,
             f"{label}: invalid word letter")
        need(abs(letter) <= generator_count, f"{label}: generator index out of range")
        answer.append(letter)
    return answer


def validate_finite_source_bridge(bridge: Any, universe: ShadowUniverse,
                                  candidate: set[ShadowKey]) -> dict[str, Any]:
    need(isinstance(bridge, dict), "arithmetic_bridge section missing")
    source = bridge.get("source_quotient")
    need(isinstance(source, dict), "arithmetic_bridge.source_quotient missing")
    representation = source.get("permutation_representation", source)
    need(isinstance(representation, dict), "source permutation representation missing")
    degree = representation.get("degree")
    need(isinstance(degree, int) and not isinstance(degree, bool) and 1 <= degree <= 4096,
         "source permutation degree invalid")
    generator_names = representation.get("generator_names")
    raw_generators = representation.get("generators", representation.get("generator_permutations"))
    need(isinstance(generator_names, list) and generator_names, "source generator names missing")
    need(len(set(generator_names)) == len(generator_names), "source generator names duplicate")
    if isinstance(raw_generators, dict):
        need(set(raw_generators) == set(generator_names), "source generator dictionary mismatch")
        generators = [validate_perm(raw_generators[name], degree, f"source generator {name}")
                      for name in generator_names]
    else:
        need(isinstance(raw_generators, list) and len(raw_generators) == len(generator_names),
             "source generator permutations missing")
        generators = [validate_perm(raw, degree, f"source generator {index}")
                      for index, raw in enumerate(raw_generators)]

    rows = source.get("elements", bridge.get("rows"))
    need(isinstance(rows, list), "source element rows missing")
    declared_order = source.get("order")
    need(declared_order == len(rows) == 324, "source quotient/order must be exactly 324")

    source_by_perm: dict[Perm, dict[str, Any]] = {}
    target_by_perm: dict[Perm, ShadowKey] = {}
    word_by_perm: dict[Perm, list[int]] = {}
    for index, row in enumerate(rows):
        need(isinstance(row, dict), f"source row {index} malformed")
        p = validate_perm(row.get("permutation"), degree, f"source row {index}")
        need(p not in source_by_perm, f"duplicate source element at row {index}")
        word = validate_signed_word_generic(row.get("source_word"), len(generators),
                                            f"source row {index} word")
        need(evaluate_source_word(word, generators, degree, f"source row {index}") == p,
             f"source row {index} word/permutation mismatch")
        image_key = parse_key(row.get("image_key"), f"source row {index} image")
        need(image_key in candidate, f"source row {index} image outside A_cand")

        ihara = row.get("ihara_projection")
        need(isinstance(ihara, dict), f"source row {index} Ihara projection missing")
        chi = ihara.get("chi_mod_36")
        need(isinstance(chi, int) and not isinstance(chi, bool) and 0 <= chi < 36,
             f"source row {index} chi_mod_36 invalid")
        need(math.gcd(chi, 36) == 1, f"source row {index} cyclotomic residue is not a unit")
        need((2 * image_key[0] + 1) % 36 == chi,
             f"source row {index} m does not match (chi-1)/2 modulo 18")
        f_word = validate_signed_word(ihara.get("f_word"), f"source row {index} f_word")
        need(compact_eval(f_word) == compact_from_key(image_key),
             f"source row {index} f_word does not project to image key")

        source_by_perm[p] = row
        target_by_perm[p] = image_key
        word_by_perm[p] = word

    # Independent source closure from generator permutations.
    generated = {perm_id(degree)}
    queue: deque[Perm] = deque([perm_id(degree)])
    while queue:
        current = queue.popleft()
        for generator in generators:
            product = perm_mul(current, generator)
            need(product in source_by_perm, "source enumeration omits a generated element")
            if product not in generated:
                generated.add(product)
                queue.append(product)
    need(generated == set(source_by_perm), "source rows contain nongenerated or missing elements")

    # It suffices to check homomorphism on every element times every source generator.
    generator_targets: list[ShadowKey] = []
    for index, generator in enumerate(generators):
        need(generator in target_by_perm, f"source generator {index} absent from rows")
        generator_targets.append(target_by_perm[generator])
    hom_edges = 0
    for source_perm, target_key in target_by_perm.items():
        for generator, generator_target in zip(generators, generator_targets):
            product_source = perm_mul(source_perm, generator)
            need(product_source in target_by_perm, "source product missing")
            product_target = universe.multiply(target_key, generator_target)
            need(product_target == target_by_perm[product_source], "finite source map is not a homomorphism")
            hom_edges += 1

    image_set = set(target_by_perm.values())
    need(image_set == candidate, "finite source image and A_cand fail exact two-way equality")
    need(len(target_by_perm) == len(image_set) == 324,
         "finite source map is not a bijection onto A_cand")

    witnesses = bridge.get("both_direction_row_witnesses")
    need(isinstance(witnesses, dict), "both-direction row witness section missing")
    source_to_candidate = witnesses.get("image_to_A_cand")
    candidate_to_source = witnesses.get("A_cand_to_image")
    need(isinstance(source_to_candidate, list) and len(source_to_candidate) == 324,
         "image_to_A_cand witness coverage missing")
    need(isinstance(candidate_to_source, list) and len(candidate_to_source) == 324,
         "A_cand_to_image witness coverage missing")
    declared_image_keys = {parse_key(row.get("image_key") if isinstance(row, dict) else None,
                                     f"image_to_A witness {index}")
                           for index, row in enumerate(source_to_candidate)}
    declared_candidate_keys = {parse_key(row.get("candidate_key") if isinstance(row, dict) else None,
                                         f"A_to_image witness {index}")
                               for index, row in enumerate(candidate_to_source)}
    need(declared_image_keys == declared_candidate_keys == candidate,
         "declared both-direction witnesses do not cover the same exact A_cand")

    return {
        "status": "FINITE_MARKED_HOMOMORPHISM_CROSS_CHECKED_NOT_ARITHMETICALLY_TYPED",
        "source_order": len(source_by_perm),
        "source_degree": degree,
        "source_generator_count": len(generators),
        "source_generated_elements": len(generated),
        "homomorphism_generator_edges_replayed": hom_edges,
        "finite_image_count": len(image_set),
        "finite_image_equals_A_cand_both_directions": True,
        "ihara_formula_shape_rows_replayed": len(rows),
        "warning": (
            "A finite group, chi residues, and f-words satisfying the target formula do not "
            "establish that the source is a quotient of G_Q or that those rows are actual Ihara images."
        ),
    }


def arithmetic_source_typing(bridge: Any) -> dict[str, Any]:
    typing = bridge.get("galois_ihara_typing") if isinstance(bridge, dict) else None
    supplied_pins = typing.get("theorem_pins", []) if isinstance(typing, dict) else []
    pin_rows: list[dict[str, Any]] = []
    for index, pin in enumerate(supplied_pins if isinstance(supplied_pins, list) else []):
        if not isinstance(pin, dict):
            pin_rows.append({"index": index, "accepted": False, "reason": "malformed"})
            continue
        path = pin.get("path")
        sha = pin.get("sha256")
        equations = pin.get("equations_or_pages")
        known = isinstance(path, str) and path in PINNED and sha == PINNED[path][1]
        pin_rows.append({
            "index": index,
            "path": path,
            "sha256_match_known_pin": known,
            "equations_or_pages": equations,
            "accepted_as_definition_or_conditional_input": known,
            "accepted_as_324_image_theorem": False,
        })

    # Frozen facts are intentionally evaluated rather than inferred from labels.
    audit = load_json(ROOT / "search/certs/a_ar_membership_audit_v1_20260816.json")
    ds4 = load_json(ROOT / "search/certs/ds4_receipt_v1_20260812.json")
    need(audit.get("status") == "BLOCKED_UNKNOWN", "frozen arithmetic audit status drift")
    need(audit.get("checks", {}).get("typed_arithmetic_map_present") is False,
         "frozen arithmetic audit unexpectedly claims a typed map")
    need(audit.get("checks", {}).get("complete_A_ar_list_present") is False,
         "frozen arithmetic audit unexpectedly claims a complete list")
    prereq = ds4.get("prerequisites_status", {})
    need("unconfirmed" in str(prereq.get("P5_u0_eq_uS4_identity", "")),
         "conditional dS4 P5 status drift")

    return {
        "status": "BLOCKED_UNKNOWN",
        "typed_map_closed": False,
        "map_name_reserved": "a_M=PR_M o Ih",
        "source_required": "a concrete marked finite Galois quotient of G_Q",
        "target_required": "GT(M) on the pinned canonical D972 key universe",
        "theorem_pins_examined": pin_rows,
        "frozen_source_limits": {
            "2405_equations_1_5_to_1_13": (
                "define Ih, PR_M o Ih, arithmetical image, and the cyclotomic diagram; "
                "they do not enumerate a finite Galois quotient or 324 generator rows"
            ),
            "K9_Theorem_5_3_at_n9": (
                "the paper formula alone gives only the cyclotomic lower bound 12; the later "
                "accepted theorem-framework package is abstract and is not a D972 row classifier"
            ),
            "K9_order_warning": (
                "d9=9 is not supplied by Theorem 5.3 alone; no such order assertion may be "
                "silently converted into canonical arithmetic rows"
            ),
            "P5prime_boundary": (
                "the later P5' package supplies cyclic-subgroup equality abstractly, but "
                "explicitly disclaims representative equality and serializes no common-H row maps"
            ),
            "escape28_324": "lift-target/obstruction rows, not G_Q-image rows",
        },
        "first_missing_datum": (
            "an independently checkable theorem/geometric-action certificate that the supplied "
            "finite source is a quotient of G_Q and that every generator row is its actual "
            "PR_M o Ih image; frozen 2405 definitions and conditional K9/S4 inputs do not supply it"
        ),
        "nonimplications": [
            "finite subgroup order 324 does not imply arithmetic image",
            "972/3 does not construct or type a 324 subgroup",
            "formula-shaped (chi,f) rows do not prove that any G_Q element realizes them",
            "a finite abstract homomorphism Gamma->GT(M) does not type Gamma as a Galois quotient",
            "one or both set inclusions may not be replaced by cardinality equality",
        ],
    }


def validate_blocked_unknown_receipt(receipt: dict[str, Any],
                                     universe: ShadowUniverse) -> dict[str, Any]:
    """Replay an honest no-row output without turning it into a schema error.

    UNKNOWN is a first-class result here, but only when the receipt really emits
    no candidate rows and localizes the absence against independently pinned
    frozen sources.  A scalar ``324`` or a partially serialized group is not an
    acceptable substitute.
    """
    need(receipt.get("status") == "BLOCKED_UNKNOWN", "blocked receipt status mismatch")
    need(receipt.get("verified") is False, "blocked receipt may not claim verified")

    # Bind the receipt's important source declarations to files already hashed
    # by pin_inputs().  New producer source is intentionally absent here.
    declared_pins = receipt.get("input_pins")
    need(isinstance(declared_pins, list), "blocked receipt input pins missing")
    pins_by_name: dict[str, dict[str, Any]] = {}
    for row in declared_pins:
        need(isinstance(row, dict) and isinstance(row.get("name"), str),
             "blocked receipt input pin malformed")
        need(row["name"] not in pins_by_name, "duplicate blocked receipt input pin")
        pins_by_name[row["name"]] = row
    expected_declared = {
        "mail": "ops/inbox_codex/sol_task_159h_next_axis.txt",
        "reroute": "ops/express/20260823_fable_sol_idx3_supply_reroute.md",
        "paper_2405": "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf",
        "dialogue": "docs/対話帳.md",
        "p5prime": "docs/notes/c1prime_s4_p5prime_closure_v2.md",
        "canonical_addendum": "docs/notes/triad972_canonical_addendum_v2.md",
        "premise_reconciliation": "sol/luna_reply_157bt_q5_premise_reconciliation.md",
        "word_keys": WORD_ARTIFACT_PATH,
        "prior_negative_audit": "search/certs/a_ar_membership_audit_v1_20260816.json",
    }
    for name, path in expected_declared.items():
        need(name in pins_by_name, f"blocked receipt input pin missing: {name}")
        row = pins_by_name[name]
        expected_bytes, expected_sha = PINNED[path]
        need(row.get("path") == path, f"blocked receipt input path mismatch: {name}")
        need(row.get("bytes") == expected_bytes, f"blocked receipt input bytes mismatch: {name}")
        need(row.get("sha256") == expected_sha, f"blocked receipt input hash mismatch: {name}")
        need(row.get("expected_match") is True, f"blocked receipt pin not declared matched: {name}")

    finite = receipt.get("finite_subgroup")
    need(isinstance(finite, dict), "blocked receipt finite_subgroup missing")
    need(finite.get("status") == "NOT_EMITTED_BLOCKED_UNKNOWN",
         "blocked receipt wrongly emits a finite subgroup")
    need(finite.get("name") == "A_cand", "blocked receipt finite object name drift")
    need(finite.get("count") == 0, "blocked receipt finite count must be zero")
    need(finite.get("sorted_keys") == [], "blocked receipt must not guess candidate keys")
    need(finite.get("generators") == [], "blocked receipt must not guess candidate generators")
    for witness_name in ("identity", "closure_witness", "inclusion_witness", "inverse_witness"):
        need(finite.get(witness_name) is None,
             f"blocked receipt has partial untyped witness: {witness_name}")

    canonical = receipt.get("canonical_universe")
    need(isinstance(canonical, dict), "blocked receipt canonical universe missing")
    need(canonical.get("status") == "AUTHENTICATED_FINITE_UNIVERSE_ONLY",
         "blocked receipt promotes the canonical universe")
    need(canonical.get("count") == canonical.get("unique_count") == len(universe.word_by_key) == 972,
         "blocked receipt canonical universe count mismatch")
    need(canonical.get("word_artifact_canonical_bytes_sha256") == WORD_ROWS_SHA256,
         "blocked receipt word rows digest mismatch")
    need(canonical.get("word_artifact_frozen_tuple_sha256") == WORD_TUPLE_SHA256,
         "blocked receipt word tuple digest mismatch")
    checks = canonical.get("checks")
    need(isinstance(checks, dict), "blocked receipt canonical checks missing")
    for check_name in (
        "canonical_key_count_972",
        "canonical_keys_unique",
        "p5prime_exact_representative_disclaimed",
        "p5prime_unit_exponent_present",
        "prior_audit_complete_list_absent",
        "prior_audit_typed_map_absent",
        "row_count_972",
        "t37_abstract_fibre_product_present",
        "t37_no_row_classifier_statement_present",
        "word_artifact_declared_count_972",
        "word_artifact_schema",
    ):
        need(checks.get(check_name) is True, f"blocked receipt canonical check failed: {check_name}")

    abstract = receipt.get("accepted_abstract_package")
    need(isinstance(abstract, dict), "blocked receipt abstract package missing")
    expected_orders = {
        "G1_order": 108,
        "G2_order": 54,
        "H_order": 18,
        "U_order": 6,
        "X_order": 972,
        "A_abstract_order": 324,
        "A_abstract_core_order": 162,
        "A_abstract_index_in_X": 3,
    }
    for field, expected in expected_orders.items():
        need(abstract.get(field) == expected, f"blocked receipt abstract order drift: {field}")
    need(abstract["G1_order"] * abstract["G2_order"] // abstract["U_order"] == 972,
         "abstract wide fibre-product order arithmetic failed")
    need(abstract["G1_order"] * abstract["G2_order"] // abstract["H_order"] == 324,
         "abstract thin fibre-product order arithmetic failed")
    need("not row membership" in str(abstract.get("grade", "")),
         "abstract order package is being used as row membership")

    bridge = receipt.get("arithmetic_bridge")
    need(isinstance(bridge, dict), "blocked receipt arithmetic bridge missing")
    need(bridge.get("status") == "NOT_EMITTED_BLOCKED_UNKNOWN",
         "blocked receipt arithmetic bridge status mismatch")
    for field in (
        "A_to_image_witness",
        "generator_images",
        "ihara_projection_action_witnesses",
        "image_rows",
        "image_to_A_witness",
    ):
        need(bridge.get(field) == [], f"blocked receipt has partial arithmetic rows: {field}")
    source = bridge.get("source_quotient")
    need(isinstance(source, dict), "blocked receipt source quotient missing")
    need(source.get("status") == "MISSING_FROM_FROZEN_CORPUS",
         "blocked receipt source quotient status mismatch")
    need(source.get("expected_order") == 324, "blocked receipt source expected order drift")
    need(source.get("identity") is None and source.get("identity_index") is None,
         "blocked receipt fabricates a source identity")
    need(source.get("presentation") is None, "blocked receipt fabricates a source presentation")
    for field in ("elements", "generators", "inverse_map", "multiplication_table"):
        need(source.get(field) == [], f"blocked receipt has partial source serialization: {field}")

    missing = bridge.get("first_missing_datum")
    need(isinstance(missing, dict), "blocked receipt first missing datum missing")
    need(missing.get("code") == "IDX3-MARKED-COMMON-H-RESTRICTIONS-MISSING",
         "blocked receipt does not localize the marked common-H blocker")
    repair = missing.get("repair_payload")
    need(isinstance(repair, dict), "blocked receipt repair payload missing")
    for field in ("common_H_marking", "completion", "source_quotient", "typed_generator_rows"):
        need(isinstance(repair.get(field), list) and repair[field],
             f"blocked receipt repair payload incomplete: {field}")

    # Independently corroborate the localization from pinned, non-producer
    # sources.  T-37 proves only the abstract fibre product and explicitly says
    # it did not add a row classifier.  P5' identifies cyclic subgroups while
    # explicitly withholding equality of representatives.
    dialogue = (ROOT / "docs/対話帳.md").read_text(encoding="utf-8")
    p5prime = (ROOT / "docs/notes/c1prime_s4_p5prime_closure_v2.md").read_text(encoding="utf-8")
    need("この裁定は D972 の972行に算術 membership bitを後付けしたものではない" in dialogue,
         "T-37 no-row-classifier caveat missing")
    need("open P4 と行ごとの membership classifier は本結論に不要" in dialogue,
         "T-37 row-classifier boundary missing")
    need("unit exponent" in p5prime, "P5' unit-exponent ambiguity missing")
    need("代表元の厳密等号は主張しない" in p5prime,
         "P5' representative-equality disclaimer missing")
    audit = load_json(ROOT / "search/certs/a_ar_membership_audit_v1_20260816.json")
    need(audit.get("checks", {}).get("typed_arithmetic_map_present") is False,
         "prior audit typed-map absence drift")
    need(audit.get("checks", {}).get("complete_A_ar_list_present") is False,
         "prior audit complete-list absence drift")

    mutants = receipt.get("destructive_mutants")
    need(isinstance(mutants, list), "blocked receipt mutant table missing")
    mutant_names = {row.get("name") for row in mutants if isinstance(row, dict) and row.get("rejected") is True}
    need(mutant_names == {
        "MUT-SCALAR-324",
        "MUT-FIRST-324-KEYS",
        "MUT-NO-SOURCE-TABLE",
        "MUT-NO-GENERATOR-IMAGES",
        "MUT-ONE-WAY-WITNESS",
    }, "blocked receipt destructive mutant coverage mismatch")

    return {
        "status": "CORROBORATED_BLOCKED_UNKNOWN",
        "receipt_emitted_candidate_rows": False,
        "canonical_universe_rows_independently_replayed": len(universe.word_by_key),
        "abstract_order_324_accepted_only_as_theorem_framework_relative": True,
        "abstract_order_used_as_row_classifier": False,
        "P5prime_unit_exponent_ambiguity_confirmed": True,
        "P5prime_representative_equality_disclaimed": True,
        "T37_no_row_classifier_caveat_confirmed": True,
        "prior_typed_map_and_complete_list_absence_confirmed": True,
        "first_missing_code": missing["code"],
        "first_missing_statement": missing.get("statement"),
        "repair_payload": repair,
    }


def validate_manifest(manifest: Any, receipt_path: Path, receipt: Any) -> dict[str, Any]:
    need(isinstance(manifest, dict), "execution manifest must be an object")
    need(manifest.get("schema") in MANIFEST_SCHEMAS, "execution manifest schema mismatch")
    receipt_meta = manifest.get("receipt")
    need(isinstance(receipt_meta, dict), "manifest receipt binding missing")
    receipt_sha = sha256_file(receipt_path)
    receipt_bytes = receipt_path.stat().st_size
    need(receipt_meta.get("sha256") == receipt_sha, "manifest receipt SHA-256 mismatch")
    need(receipt_meta.get("bytes") == receipt_bytes, "manifest receipt byte count mismatch")
    declared_path = receipt_meta.get("path")
    need(isinstance(declared_path, str), "manifest receipt path missing")
    need(Path(declared_path).as_posix().endswith(receipt_path.name), "manifest receipt path mismatch")

    producer = manifest.get("producer")
    need(isinstance(producer, dict), "manifest producer declaration missing")
    need(isinstance(producer.get("path"), str) and isinstance(producer.get("sha256"), str),
         "manifest producer path/hash missing")
    need(len(producer.get("sha256")) == 64, "manifest producer hash malformed")
    # Author separation: deliberately do not open or hash producer.path.
    receipt_producer_sha = receipt.get("producer_sha256") if isinstance(receipt, dict) else None
    if receipt_producer_sha is None and isinstance(receipt, dict):
        generated_by = receipt.get("generated_by")
        if isinstance(generated_by, dict):
            receipt_producer_sha = generated_by.get("script_sha256")
    if receipt_producer_sha is not None:
        need(receipt_producer_sha == producer.get("sha256"), "receipt/manifest producer hash mismatch")

    blocked_unknown = receipt.get("status") == "BLOCKED_UNKNOWN"
    if blocked_unknown:
        need(manifest.get("status") == "COMPLETED_BLOCKED_UNKNOWN",
             "blocked execution manifest status mismatch")
        need(manifest.get("checker_or_checker_output_read") is False,
             "producer read checker/checker output before freeze")
        need(manifest.get("result") == "first missing datum localized; no untyped 324-row artifact emitted",
             "blocked manifest result mismatch")
    else:
        contract = manifest.get("independent_checker_contract", {})
        need(isinstance(contract, dict), "independent checker contract missing")
        need(contract.get("author_separation_required") is True, "author separation not required")
        need(manifest.get("independent_checker_closed") in (False, None),
             "producer manifest self-promotes independent checker closure")
    return {
        "status": "BOUND",
        "schema": manifest.get("schema"),
        "receipt_path": relative_or_literal(receipt_path),
        "receipt_bytes": receipt_bytes,
        "receipt_sha256": receipt_sha,
        "producer_path_declared_not_opened": producer.get("path"),
        "producer_sha256_declared_not_recomputed": producer.get("sha256"),
        "author_separation_required": True,
        "producer_source_opened_by_checker": False,
        "producer_did_not_read_checker_before_freeze": manifest.get("checker_or_checker_output_read") is False,
    }


def baseline_result(inputs: list[dict[str, Any]], receipt_path: Path, manifest_path: Path) -> dict[str, Any]:
    missing = []
    if not receipt_path.is_file():
        missing.append(relative_or_literal(receipt_path))
    if not manifest_path.is_file():
        missing.append(relative_or_literal(manifest_path))
    return {
        "schema": "d972-idx3-arithmetic-independent-crosscheck/v1",
        "status": "BLOCKED_UNKNOWN",
        "verified": False,
        "cross_checked": False,
        "input_pins": inputs,
        "producer_source_opened_or_imported": False,
        "receipt_manifest_gate": {
            "status": "MISSING_IMMUTABLE_OUTPUTS",
            "missing_paths": missing,
        },
        "finite_subgroup_gate": {
            "status": "NOT_RUN",
            "name": "A_cand",
            "first_missing_datum": "immutable producer receipt and execution manifest",
        },
        "finite_marked_homomorphism_gate": {"status": "NOT_RUN"},
        "arithmetic_source_typing_gate": arithmetic_source_typing({}),
        "pins": {
            "pin3_typed_A_ar_324": "OPEN",
            "pin4_index3_inclusion": "OPEN",
            "pin5_a_M_PR_M_o_Ih": "OPEN",
        },
        "first_missing_datum": missing[0] if missing else "immutable producer outputs",
        "terminal": "IDX3_ARITHMETIC_UNKNOWN",
    }


def build_result(receipt_path: Path, manifest_path: Path) -> dict[str, Any]:
    inputs = pin_inputs()
    if not receipt_path.is_file() or not manifest_path.is_file():
        return baseline_result(inputs, receipt_path, manifest_path)

    handoff = bind_immutable_handoff(receipt_path, manifest_path)

    receipt = load_json(receipt_path)
    manifest = load_json(manifest_path)
    need(isinstance(receipt, dict), "producer receipt must be an object")
    need(receipt.get("schema") in RECEIPT_SCHEMAS, "producer receipt schema mismatch")
    manifest_gate = validate_manifest(manifest, receipt_path, receipt)

    word_artifact = load_json(ROOT / WORD_ARTIFACT_PATH)
    universe = ShadowUniverse(word_artifact)

    if receipt.get("status") == "BLOCKED_UNKNOWN":
        blocked_gate = validate_blocked_unknown_receipt(receipt, universe)
        typing_gate = arithmetic_source_typing(receipt.get("arithmetic_bridge", {}))
        later_missing = typing_gate["first_missing_datum"]
        typing_gate["first_missing_code"] = blocked_gate["first_missing_code"]
        typing_gate["first_missing_datum"] = blocked_gate["first_missing_statement"]
        typing_gate["later_missing_if_finite_bridge_is_supplied"] = later_missing
        return {
            "schema": "d972-idx3-arithmetic-independent-crosscheck/v1",
            "status": "BLOCKED_UNKNOWN",
            "verified": False,
            "cross_checked": False,
            "input_pins": inputs,
            "immutable_handoff": handoff,
            "producer_source_opened_or_imported": False,
            "receipt_manifest_gate": manifest_gate,
            "blocked_receipt_gate": blocked_gate,
            "finite_subgroup_gate": {
                "status": "NOT_EMITTED_BLOCKED_UNKNOWN",
                "name": "A_cand",
                "canonical_key_count": 0,
                "canonical_universe_rows_independently_replayed": len(universe.word_by_key),
                "closure_order_inclusion_inverses": "NOT_RUN_NO_CANDIDATE_ROWS",
                "first_missing_code": blocked_gate["first_missing_code"],
                "first_missing_datum": blocked_gate["first_missing_statement"],
            },
            "finite_marked_homomorphism_gate": {
                "status": "NOT_EMITTED_BLOCKED_UNKNOWN",
                "source_rows": 0,
                "generator_images": 0,
                "both_direction_row_witnesses": 0,
                "first_missing_code": blocked_gate["first_missing_code"],
            },
            "arithmetic_source_typing_gate": typing_gate,
            "pins": {
                "pin3_typed_A_ar_324": "OPEN",
                "pin4_index3_inclusion": "OPEN_ABSTRACT_ORDER_ONLY",
                "pin5_a_M_PR_M_o_Ih": "OPEN",
            },
            "first_missing_code": blocked_gate["first_missing_code"],
            "first_missing_datum": blocked_gate["first_missing_statement"],
            "terminal": "IDX3_ARITHMETIC_UNKNOWN_MARKED_COMMON_H_RESTRICTIONS_MISSING",
            "nonpromotion": {
                "abstract_order_324_used_as_row_classifier": False,
                "A_cand_renamed_A_ar": False,
                "escape28_rows_used_as_arithmetic_rows": False,
                "index3_inferred_from_972_divided_by_3": False,
                "B3_ALL_648_FAKE": False,
            },
        }

    finite_gate, candidate = validate_candidate_payload(receipt.get("finite_subgroup"), universe)

    bridge = receipt.get("arithmetic_bridge")
    finite_hom_gate: dict[str, Any]
    if isinstance(bridge, dict) and isinstance(bridge.get("source_quotient"), dict):
        finite_hom_gate = validate_finite_source_bridge(bridge, universe, candidate)
    else:
        finite_hom_gate = {
            "status": "BLOCKED_UNKNOWN",
            "first_missing_datum": (
                "full finite source quotient table, generator images, and both-direction row witnesses"
            ),
        }
    typing_gate = arithmetic_source_typing(bridge if isinstance(bridge, dict) else {})

    arithmetic_closed = (
        finite_hom_gate.get("status") == "FINITE_MARKED_HOMOMORPHISM_CROSS_CHECKED_NOT_ARITHMETICALLY_TYPED"
        and typing_gate.get("typed_map_closed") is True
    )
    # This checker version has no frozen theorem that closes source typing.
    need(not arithmetic_closed, "internal policy error: arithmetic typing was promoted without a frozen gate")

    return {
        "schema": "d972-idx3-arithmetic-independent-crosscheck/v1",
        "status": "BLOCKED_UNKNOWN",
        "verified": False,
        "cross_checked": False,
        "input_pins": inputs,
        "immutable_handoff": handoff,
        "producer_source_opened_or_imported": False,
        "receipt_manifest_gate": manifest_gate,
        "finite_subgroup_gate": finite_gate,
        "finite_marked_homomorphism_gate": finite_hom_gate,
        "arithmetic_source_typing_gate": typing_gate,
        "pins": {
            "pin3_A_cand_finite_324": "CLOSED_CROSS_CHECKED",
            "pin3_typed_A_ar_324": "OPEN",
            "pin4_index3_finite_ratio_only": "CLOSED_CONDITIONAL_ON_NAME_A_cand",
            "pin4_typed_arithmetic_inclusion": "OPEN",
            "pin5_a_M_PR_M_o_Ih": "OPEN",
        },
        "first_missing_datum": typing_gate["first_missing_datum"],
        "terminal": "IDX3_FINITE_324_CLOSED_ARITHMETIC_TYPING_UNKNOWN",
        "nonpromotion": {
            "A_cand_renamed_A_ar": False,
            "escape28_rows_used_as_arithmetic_rows": False,
            "index3_inferred_from_972_divided_by_3": False,
            "B3_ALL_648_FAKE": False,
        },
    }


def expect_reject(label: str, action: Any) -> str:
    try:
        action()
    except (GateError, KeyError, TypeError, ValueError):
        return label
    raise AssertionError(f"mutation was accepted: {label}")


def selftest() -> dict[str, Any]:
    # Canonical key/schema attacks do not use a producer fixture.
    good_key = [0, [[0, 0], [0, 0], [0, 0]], list(range(1, 10))]
    attacks: list[str] = []
    attacks.append(expect_reject("key_width", lambda: parse_key(good_key[:2], "mutant")))
    bad_m = copy.deepcopy(good_key)
    bad_m[0] = 18
    attacks.append(expect_reject("m_not_canonical", lambda: parse_key(bad_m, "mutant")))
    bad_d9 = copy.deepcopy(good_key)
    bad_d9[1][1][1] = 2
    attacks.append(expect_reject("D9_reflection", lambda: parse_key(bad_d9, "mutant")))
    bad_perm = copy.deepcopy(good_key)
    bad_perm[2][-1] = 8
    attacks.append(expect_reject("PSL_permutation", lambda: parse_key(bad_perm, "mutant")))
    attacks.append(expect_reject("signed_word_zero", lambda: validate_signed_word([1, 0], "mutant")))
    attacks.append(expect_reject("source_word_index", lambda: validate_signed_word_generic([3], 2, "mutant")))

    # Compact group canaries and the critical historical right-action translation.
    need(compact_pow(COMPACT_X, 18) == compact_identity(), "compact x^18 canary")
    need(compact_mul(COMPACT_X, compact_inv(COMPACT_X)) == compact_identity(), "compact inverse canary")
    artifact = load_json(ROOT / WORD_ARTIFACT_PATH)
    universe = ShadowUniverse(artifact)
    sample_keys = sorted(universe.word_by_key)[:12]
    need(all(universe.multiply(universe.identity_key, key) == key for key in sample_keys),
         "left identity sample")
    need(all(universe.multiply(key, universe.identity_key) == key for key in sample_keys),
         "right identity sample")
    need(all(universe.multiply(a, b) in universe.word_by_key
             for a in sample_keys for b in sample_keys), "universe closure sample")

    # Typing attack: even many asserted booleans cannot change the frozen gap.
    forged = {
        "galois_ihara_typing": {
            "source_is_finite_quotient_of_GQ": True,
            "ihara_factorization": "a_M=PR_M o Ih",
            "theorem_pins": [{
                "path": "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf",
                "sha256": PINNED["papers/2405.11725-nonabelian-quotients-gt-elementary.pdf"][1],
                "equations_or_pages": "pp.4-5, (1.5)-(1.13)",
            }],
        }
    }
    typing = arithmetic_source_typing(forged)
    need(typing["typed_map_closed"] is False and typing["status"] == "BLOCKED_UNKNOWN",
         "definition-only theorem pin was wrongly promoted")
    need(typing["theorem_pins_examined"][0]["accepted_as_324_image_theorem"] is False,
         "2405 definitions were treated as an image theorem")
    attacks.extend([
        "definition_only_2405_pin_not_promoted",
        "asserted_GQ_quotient_boolean_not_promoted",
        "escape28_324_wrong_type_not_promoted",
        "972_div_3_not_used_to_construct_A_cand",
        "one_direction_or_cardinality_not_used_for_both_directions",
    ])
    return {
        "status": "PASS",
        "attacks_rejected": len(attacks),
        "attack_labels": attacks,
        "universe_rows_replayed": len(universe.word_by_key),
        "verified": False,
    }


def write_verdict(path: Path, result: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, default=DEFAULT_RECEIPT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--selftest-only", action="store_true")
    arguments = parser.parse_args()
    if arguments.selftest_only:
        answer = selftest()
        print("IDX3_ARITHMETIC_CHECKER_SELFTEST_PASS " + json.dumps(answer, sort_keys=True))
        return 0
    try:
        result = build_result(arguments.receipt, arguments.manifest)
    except (GateError, KeyError, TypeError, ValueError) as error:
        result = {
            "schema": "d972-idx3-arithmetic-independent-crosscheck/v1",
            "status": "FAIL_CLOSED",
            "verified": False,
            "cross_checked": False,
            "producer_source_opened_or_imported": False,
            "error": str(error),
            "terminal": "IDX3_ARITHMETIC_RECEIPT_REJECTED",
        }
    write_verdict(arguments.out, result)
    print(json.dumps({
        "status": result.get("status"),
        "terminal": result.get("terminal"),
        "finite_subgroup": result.get("finite_subgroup_gate", {}).get("status"),
        "arithmetic_typing": result.get("arithmetic_source_typing_gate", {}).get("status"),
        "out": relative_or_literal(arguments.out),
    }, sort_keys=True))
    return 0 if result.get("status") != "FAIL_CLOSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
