#!/usr/bin/env python3
"""Independent finite-data closure checker for IDX3 pins 1 and 2.

This checker does not import any search producer or prior checker.  It binds
the existing isolation evidence into one receipt and reconstructs, from the
explicit GF(8) marking and component shadow rows, the bijection between the
new 972-row split-roof roster and the archived D972 canonical word/key cache.

No arithmetic/Galois typing is attempted.  In particular, this file neither
constructs a 324-element arithmetic subgroup nor infers 648 from 972/3.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "crosscheck/verdicts/idx3_pins12_crosscheck_v1_20260823.json"

PINNED: dict[str, tuple[int, str]] = {
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (
        500548,
        "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab",
    ),
    "docs/notes/d972_h1_adjudication_v1.md": (
        14700,
        "42cc54b38dab0f035e064e8fa74def91be68d67fbe501b8f49350245bbe1dc0d",
    ),
    "search/certs/d972_h1_ns4_v1_20260813.json": (
        5920,
        "a100893d151b4f4885bab8d950d09fc9d7b875d5651481ae9496f6edc93c8292",
    ),
    "search/certs/s4_settled54_v2_20260812.json": (
        9674,
        "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38",
    ),
    "crosscheck/verdicts/S4.psl.verdict.json": (
        470,
        "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28",
    ),
    "certificates/K9.v1.json": (
        173224,
        "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e",
    ),
    "crosscheck/verdicts/K9.v1.verdict.json": (
        20991,
        "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9",
    ),
    "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (
        176474,
        "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9",
    ),
    "search/check_d972_b4_word_key_artifact_v1.py": (
        12836,
        "24c379d6fc5fa99695676bdcaf0d1a4e5c9fb39d5b6348b6ca13625a367ad2fd",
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

ARCHIVED_ROWS_SHA256 = "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930"
ARCHIVED_TUPLE_SHA256 = "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91"
ARCHIVED_TARGET_SHA256 = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"
NEW_TARGET_ROSTER_SHA256 = "6dfac1f00a9d82150d018bf273f6dad47700b283ef0d51dbce2b6de9213d0962"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_bytes(value: Any, *, newline: bool = False) -> bytes:
    raw = json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return (raw + ("\n" if newline else "")).encode("ascii")


def digest(value: Any, *, newline: bool = False) -> str:
    return hashlib.sha256(canonical_bytes(value, newline=newline)).hexdigest()


def load_json(relative: str) -> Any:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def pin_inputs() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for relative, (expected_bytes, expected_sha) in PINNED.items():
        path = ROOT / relative
        actual_bytes = path.stat().st_size
        actual_sha = file_sha(path)
        require(actual_bytes == expected_bytes, f"byte drift: {relative}")
        require(actual_sha == expected_sha, f"SHA-256 drift: {relative}")
        out.append({
            "path": relative,
            "bytes": actual_bytes,
            "sha256": actual_sha,
            "expected_match": True,
        })
    return out


# Permutations use GAP's right-action convention: i^(p*q)=(i^p)^q.
Perm = tuple[int, ...]


def identity(n: int) -> Perm:
    return tuple(range(1, n + 1))


def compose(p: Perm, q: Perm) -> Perm:
    require(len(p) == len(q), "permutation degree mismatch")
    return tuple(q[p[i] - 1] for i in range(len(p)))


def inverse(p: Perm) -> Perm:
    out = [0] * len(p)
    for source, target in enumerate(p, 1):
        out[target - 1] = source
    return tuple(out)


def power(p: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return power(inverse(p), -exponent)
    out = identity(len(p))
    base = p
    n = exponent
    while n:
        if n & 1:
            out = compose(out, base)
        base = compose(base, base)
        n //= 2
    return out


def direct_sum(p: Perm, q: Perm) -> Perm:
    offset = len(p)
    return tuple(p) + tuple(offset + x for x in q)


def block(p: Perm, offset: int, size: int) -> Perm:
    values = tuple(p[offset + i] - offset for i in range(size))
    require(set(values) == set(range(1, size + 1)), "requested block is not invariant")
    return values


def make_dn(n: int) -> tuple[Perm, Perm]:
    r = tuple(list(range(2, n + 1)) + [1])
    s = tuple(((n - (j - 1)) % n) + 1 for j in range(1, n + 1))
    require(compose(compose(s, r), inverse(s)) == inverse(r), "D_n convention failure")
    return r, s


def make_gn(n: int) -> tuple[Perm, Perm]:
    r, s = make_dn(n)

    def translate(p: Perm, which: int) -> Perm:
        result = list(range(1, 3 * n + 1))
        offset = (which - 1) * n
        for j in range(1, n + 1):
            result[offset + j - 1] = offset + p[j - 1]
        return tuple(result)

    x = compose(compose(translate(r, 1), translate(s, 2)), translate(s, 3))
    sr = compose(s, r)
    y = compose(compose(translate(sr, 1), translate(r, 2)), translate(sr, 3))
    return x, y


def gf8_mul(a: int, b: int) -> int:
    result = 0
    for i in range(3):
        if (b >> i) & 1:
            result ^= a << i
    for i in (4, 3):
        if (result >> i) & 1:
            result ^= 0b1011 << (i - 3)
    return result


def gf8_inv(a: int) -> int:
    require(a != 0, "zero has no GF(8) inverse")
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise ValueError("GF(8) inverse table incomplete")


def matrix_permutation(matrix: tuple[tuple[int, int], tuple[int, int]]) -> Perm:
    (a, b), (c, d) = matrix
    out = [1 if c == 0 else 2 + gf8_mul(a, gf8_inv(c))]
    for x in range(8):
        numerator = gf8_mul(a, x) ^ b
        denominator = gf8_mul(c, x) ^ d
        out.append(1 if denominator == 0 else 2 + gf8_mul(numerator, gf8_inv(denominator)))
    require(set(out) == set(range(1, 10)), "matrix action is not a permutation")
    return tuple(out)


def component_generators() -> tuple[Perm, Perm, Perm, Perm]:
    x9, y9 = make_gn(9)
    s = matrix_permutation(((1, 0), (1, 1)))
    t = matrix_permutation(((4, 3), (1, 5)))
    w = compose(s, inverse(t))
    x4 = power(w, 2)
    y4 = compose(compose(inverse(s), x4), s)
    return x9, y9, x4, y4


def evaluate_signed_word(word: Iterable[int], x: Perm, y: Perm) -> Perm:
    out = identity(len(x))
    generators = (x, y)
    for letter in word:
        require(isinstance(letter, int) and 0 < abs(letter) <= 2, "invalid signed word")
        generator = generators[abs(letter) - 1]
        out = compose(out, power(generator, 1 if letter > 0 else -1))
    return out


def evaluate_psl_word(word: Iterable[list[Any]], x: Perm, y: Perm, *, prepend: bool) -> Perm:
    out = identity(len(x))
    for item in word:
        require(isinstance(item, list) and len(item) == 2, "invalid PSL word item")
        name, exponent = item
        require(name in ("x", "y") and exponent in (-1, 1), "invalid PSL word letter")
        generator = power(x if name == "x" else y, int(exponent))
        out = compose(generator, out) if prepend else compose(out, generator)
    return out


def d9_coordinates(p: Perm) -> tuple[int, int]:
    r, s = make_dn(9)
    for a in range(9):
        for e in range(2):
            if p == compose(power(r, a), power(s, e)):
                return (a, e)
    raise ValueError("permutation outside fixed D9 normal form")


def key_from_signed_word(m: int, word: list[int], x: Perm, y: Perm) -> tuple[Any, ...]:
    value = evaluate_signed_word(word, x, y)
    first = block(value, 0, 27)
    second = block(value, 27, 9)
    can9 = tuple(d9_coordinates(block(first, 9 * i, 9)) for i in range(3))
    return (int(m), can9, tuple(second))


def key_from_archived(key: list[Any]) -> tuple[Any, ...]:
    require(isinstance(key, list) and len(key) == 3, "invalid archived key")
    return (int(key[0]), tuple(tuple(int(z) for z in pair) for pair in key[1]), tuple(int(z) for z in key[2]))


def row_hash_like_census(row: Any) -> str:
    raw = (json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def validate_isolation_bundle(k9: dict[str, Any], s4: dict[str, Any], h1: dict[str, Any],
                              v9: dict[str, Any], vs4: dict[str, Any]) -> dict[str, Any]:
    require(k9["target"]["id"] == "K9", "wrong K9 target")
    require(k9["target"]["invariants"]["index_PB3"] == 2916, "K9 index drift")
    require(len(k9["shadows"]) == 108, "K9 shadow count drift")
    require(v9.get("all_pass") is True and v9.get("cross_checked") is True, "K9 verdict not cross-checked")

    detail = s4["b_kernel_equality"]["detail"]
    require(len(detail) == 54, "N_S4 detail count drift")
    require(s4["a_enumeration_completeness"]["shadow_total"] == 54, "N_S4 shadow total drift")
    require(s4["b_kernel_equality"]["well_defined_count"] == 54, "N_S4 well-defined count drift")
    require(s4["b_kernel_equality"]["kernel_trivial_count"] == 54, "N_S4 kernel count drift")
    require(all(r["well_defined"] and r["kernel_trivial"] and r["kernel_size"] == 1 for r in detail),
            "N_S4 has a non-settled row")
    require(vs4.get("ok") is True and not vs4.get("errors"), "N_S4 independent verdict failed")
    require(vs4["observed"]["settled_count_observed"] == 54, "N_S4 verdict count drift")

    identity = h1["a5_window_identity"]
    for field in (
        "x_generator_literally_equal",
        "y_generator_literally_equal",
        "group_literally_equal_as_element_set",
        "order_equal",
        "n_ord_equal",
        "source_matrix_S_equal",
        "source_matrix_T_equal",
    ):
        require(identity.get(field) is True, f"H1 window identity failed: {field}")
    rerun = h1["a1_a3_independent_reexecution"]
    require(rerun["shadow_total"] == rerun["kernel_trivial_count"] == 54,
            "H1 independent reexecution count drift")
    require(rerun["all_kernel_trivial"] is True, "H1 independent reexecution failed")

    return {
        "status": "READY_FOR_SOL_ACCEPTANCE",
        "dedicated_bundle_complete": True,
        "finite_input_grade": "cross-checked component data",
        "N_S4": {
            "PB3_quotient_order": 504,
            "B3_candidate_count": 3024,
            "shadow_count": 54,
            "settled_count": 54,
            "literal_window_identity": True,
        },
        "K9": {
            "PB3_index": 2916,
            "GT_rows": 108,
            "finite_certificate_cross_checked": True,
            "isolated_dependency": "2401 Thm. 4.3",
        },
        "intersection_step": {
            "statement": "isolated K^(9) and isolated N_S4 imply isolated M=K^(9) intersection N_S4",
            "sources": ["2401 Prop. 3.15", "docs/notes/d972_h1_adjudication_v1.md section 2 independent proof"],
            "machine_claim": False,
        },
        "claim_boundary": "dedicated evidence bundle only; Sol adjudicates the paper/elementary intersection step; not Lean verified",
        "first_missing_datum": "NONE_AFTER_SOL_ACCEPTS_PINNED_INTERSECTION_STEP",
    }


def validate_base_bijection(k9: dict[str, Any], s4: dict[str, Any], cache: dict[str, Any],
                            census: dict[str, Any], census_verdict: dict[str, Any]) -> dict[str, Any]:
    require(cache.get("schema") == "d972-b4-word-key-artifact/v1", "cache schema drift")
    require(cache.get("count") == 972, "cache count drift")
    require(cache.get("canonical_bytes_sha256") == ARCHIVED_ROWS_SHA256, "cache rows metadata drift")
    require(cache.get("frozen_tuple_sha256") == ARCHIVED_TUPLE_SHA256, "cache tuple metadata drift")
    require(cache.get("source_target_key_digest") == ARCHIVED_TARGET_SHA256, "cache target metadata drift")
    archived_rows = cache.get("rows")
    require(isinstance(archived_rows, list) and len(archived_rows) == 972, "cache rows missing")
    require(digest(archived_rows) == ARCHIVED_ROWS_SHA256, "cache rows digest drift")

    require(census_verdict.get("status") == "PASS", "source census verdict is not PASS")
    replay = census_verdict["replay"]
    require(replay.get("cross_checked") is True, "source census not cross-checked")
    require(replay["CLAIM-COVER-1"]["target_roster_sha256"] == NEW_TARGET_ROSTER_SHA256,
            "source census target digest drift")
    require(census["CLAIM-COVER-1"]["independent_checker_closed"] is False,
            "producer receipt unexpectedly self-promotes its checker status")
    require(replay["CLAIM-COVER-1"]["independent_checker_closed"] is True,
            "source census independent verdict did not close coverage")
    target_roster = census.get("target_roster")
    require(isinstance(target_roster, list) and len(target_roster) == 972, "new target roster missing")
    require(digest(target_roster, newline=True) == NEW_TARGET_ROSTER_SHA256, "new target roster digest drift")

    x9, y9, x4, y4 = component_generators()
    compact_x, compact_y = direct_sum(x9, x4), direct_sum(y9, y4)

    supplied_keys: list[tuple[Any, ...]] = []
    computed_keys: list[tuple[Any, ...]] = []
    representative_free_cancel = 0
    representative_quotient_relator = 0
    for index, row in enumerate(archived_rows):
        require(isinstance(row, list) and len(row) == 3, f"invalid cache row {index}")
        m, supplied, word = row
        require(isinstance(m, int) and isinstance(word, list), f"invalid cache row types {index}")
        supplied_key = key_from_archived(supplied)
        computed_key = key_from_signed_word(m, word, compact_x, compact_y)
        require(supplied_key == computed_key, f"archived representative mismatch at row {index}")
        supplied_keys.append(supplied_key)
        computed_keys.append(computed_key)
        if key_from_signed_word(m, word + [1, -1], compact_x, compact_y) == computed_key:
            representative_free_cancel += 1
        if key_from_signed_word(m, word + [1] * 18, compact_x, compact_y) == computed_key:
            representative_quotient_relator += 1
    require(len(set(supplied_keys)) == len(set(computed_keys)) == 972, "archived key duplication")
    require(representative_free_cancel == representative_quotient_relator == 972,
            "representative-invariance controls failed")

    k9_rows = k9["shadows"]
    s4_rows = s4["b_kernel_equality"]["detail"]
    expected_roster: list[dict[str, Any]] = []
    product_keys: list[tuple[Any, ...]] = []
    wrong_orientation_keys: list[tuple[Any, ...]] = []
    for k9_index, k9_row in enumerate(k9_rows):
        for s4_index, s4_row in enumerate(s4_rows):
            if int(k9_row["m"]) % 9 != int(s4_row["m"]) % 9:
                continue
            expected_roster.append({
                "target_id": f"T{len(expected_roster) + 1:04d}",
                "k9_row_index": k9_index,
                "ns4_row_index": s4_index,
                "m_mod_18": int(k9_row["m"]) % 18,
                "m_mod_9": int(s4_row["m"]) % 9,
                "k9_row_sha256": row_hash_like_census(k9_row),
                "ns4_row_sha256": row_hash_like_census(s4_row),
            })
            triple = tuple((int(a) % 9, int(e)) for a, e in k9_row["f_triple"])
            correct_psl = evaluate_psl_word(s4_row["f_word"], x4, y4, prepend=True)
            wrong_psl = evaluate_psl_word(s4_row["f_word"], x4, y4, prepend=False)
            product_keys.append((int(k9_row["m"]) % 18, triple, correct_psl))
            wrong_orientation_keys.append((int(k9_row["m"]) % 18, triple, wrong_psl))
    require(expected_roster == target_roster, "new target roster is not the reconstructed component product")
    require(len(product_keys) == len(set(product_keys)) == 972, "component product is not a 972-set")
    require(set(product_keys) == set(computed_keys), "new roster and archived cache are not bijective")

    old_position = {key: index for index, key in enumerate(computed_keys)}
    mapping = [
        {"target_id": target_roster[index]["target_id"], "archived_row_index": old_position[key]}
        for index, key in enumerate(product_keys)
    ]
    require(len({row["archived_row_index"] for row in mapping}) == 972, "bijection mapping repeats a cache row")

    wrong_set = set(wrong_orientation_keys)
    correct_set = set(computed_keys)
    orientation_intersection = len(wrong_set & correct_set)
    require(len(wrong_set) == 972, "wrong-orientation control collapsed internally")
    require(orientation_intersection == 108, "word-orientation falsifier drift")

    tampered_word = list(archived_rows[0][2]) + [1]
    require(key_from_signed_word(int(archived_rows[0][0]), tampered_word, compact_x, compact_y)
            != computed_keys[0], "word tamper was not detected")

    return {
        "status": "CLOSED_CROSS_CHECKED",
        "old_cache_rows": 972,
        "new_split_roof_rows": 972,
        "unique_component_pairs": len({(r["k9_row_index"], r["ns4_row_index"]) for r in target_roster}),
        "old_cache_key_set_sha256": digest([list(k) for k in sorted(computed_keys)]),
        "new_product_key_set_sha256": digest([list(k) for k in sorted(product_keys)]),
        "target_to_archived_row_bijection_sha256": digest(mapping),
        "bijection_complete": True,
        "representative_independence": {
            "definition": "canonical key is computed from the evaluated compact group element",
            "all_archived_words_replayed": 972,
            "free_cancel_x_xinv_unchanged": representative_free_cancel,
            "quotient_relator_x18_unchanged": representative_quotient_relator,
        },
        "falsifiers": {
            "natural_instead_of_historical_prepend_orientation": {
                "correct_matches": orientation_intersection,
                "mismatches": 972 - orientation_intersection,
                "rejected": True,
            },
            "tampered_identity_word_append_x": {"rejected": True},
        },
        "arithmetic_typing": "NOT_CLAIMED_AND_NOT_NEEDED_FOR_PIN_2",
        "first_missing_datum": "NONE_FOR_FINITE_972_BASE_AND_OLD_CACHE_BIJECTION",
    }


def build_result() -> dict[str, Any]:
    inputs = pin_inputs()
    k9 = load_json("certificates/K9.v1.json")
    v9 = load_json("crosscheck/verdicts/K9.v1.verdict.json")
    s4 = load_json("search/certs/s4_settled54_v2_20260812.json")
    vs4 = load_json("crosscheck/verdicts/S4.psl.verdict.json")
    h1 = load_json("search/certs/d972_h1_ns4_v1_20260813.json")
    cache = load_json("search/certs/d972_b4_word_key_artifact_v1_20260816.json")
    census = load_json("search/certs/b3_gentle_source_census_preflight_v1_20260823.json")
    census_verdict = load_json("crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json")

    pin1 = validate_isolation_bundle(k9, s4, h1, v9, vs4)
    pin2 = validate_base_bijection(k9, s4, cache, census, census_verdict)
    return {
        "schema": "idx3-pins12-independent-crosscheck/v1",
        "status": "PASS",
        "generated_by": {
            "script": "crosscheck/check_idx3_pins12_v1.py",
            "script_sha256": file_sha(Path(__file__).resolve()),
            "python": "3.13",
            "producer_or_prior_checker_imported": False,
        },
        "claim": "IDX3 pin 2 is closed on finite data; pin 1 has a dedicated complete evidence bundle ready for Sol acceptance.",
        "pin_status": {
            "IDX3-1-M-ISOLATION": pin1,
            "IDX3-2-972-BASE": pin2,
            "IDX3-3-ARITHMETIC-324": {
                "status": "OUT_OF_SCOPE_OPEN",
                "claim": "not inferred from the 972 finite bijection",
            },
            "IDX3-4-INDEX-3": {
                "status": "OUT_OF_SCOPE_CONDITIONAL",
                "claim": "not inferred from 972/3",
            },
            "IDX3-5-TYPED-ARITHMETIC-MAP": {
                "status": "OUT_OF_SCOPE_OPEN",
                "claim": "no Galois/arithmetic row typing is introduced",
            },
        },
        "input_pins": inputs,
        "verified": False,
        "nonimplications": [
            "no complete 324-element A_ar list",
            "no typed a_M=PR_M composed with Ih",
            "no arithmetic row membership",
            "no 648 promotion",
            "no genuine/fake conclusion",
        ],
    }


def selftest() -> None:
    require(gf8_mul(2, gf8_mul(2, 2)) == 3, "GF(8) polynomial selftest failed")
    x9, y9, x4, y4 = component_generators()
    require(len(x9) == len(y9) == 27 and len(x4) == len(y4) == 9, "generator degree selftest failed")
    require(evaluate_signed_word([1, -1, 2, -2], direct_sum(x9, x4), direct_sum(y9, y4)) == identity(36),
            "signed-word inverse selftest failed")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=str(DEFAULT_OUT))
    parser.add_argument("--selftest-only", action="store_true")
    args = parser.parse_args()
    selftest()
    if args.selftest_only:
        print("IDX3_PINS12_SELFTEST_PASS")
        return 0
    result = build_result()
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "pin1": result["pin_status"]["IDX3-1-M-ISOLATION"]["status"],
        "pin2": result["pin_status"]["IDX3-2-972-BASE"]["status"],
        "output": str(output),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
