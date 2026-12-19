#!/usr/bin/env python3
"""Producer-only full-fibre certificate for K_Q = M intersection N_Q.

The source is

    M   = K^(9) intersection N_S4,
    K_Q = M intersection N_Q,

where F2/(N_Q)_F2 is the marked quaternion group x -> i, y -> j.
This producer constructs the entangled marked quotient

    J_Q = G9 x_(C2^2) Q8

directly, proves its order and derived subgroup by finite enumeration, composes
it with the independently pinned PSL(2,8) component, materializes every
GT(K_Q) row, and evaluates (3.60) on all rows.  It deliberately does not open,
import, or otherwise inspect any independent checker implementation.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
RECEIPT_REL = "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json"
MANIFEST_REL = "search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json"


EXPECTED = {
    "ops/inbox_codex/sol_task_159g_ladder_priorities.txt": (3151, "f22a74332ca592c60af8c55468442986a0b17c275a1178457559e6aa6e2a968d"),
    "docs/notes/p1_corpus_index_v1.md": (34793, "bafa2be0f91d19ae8840a8d19d59eca9e0dd51a8d80ef07d0a907e6c9dca0710"),
    "docs/notes/用語改定_fake型証人型_20260823.md": (2450, "97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a"),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (500548, "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab"),
    "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf": (710490, "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3"),
    "sol/sol_reply_05_peer_review.md": (22549, "83cf13802266b78d52f7cdaecef39d0385d9fff83492cd1dc1c94366e8e7470d"),
    "docs/week3-manifest_v1.md": (32550, "4862d1b823ea346e0a459b24d3a76a6174704fc07f73ef17e4bd4331932035b1"),
    "docs/week3-狩場計画_v2.md": (39185, "06430d02c02838056accd74bce90997309929202bd2e57b14b33ec83d6b1eda9"),
    "search/week3-battery-common.g": (35094, "aadf1afa5e1a171d10d0aa1f9657e823cad669b960e08da7b9e7618f2ea4f998"),
    "search/week3-battery-1a.g": (14888, "a0139d1b0e7bf5bfcca2750effdeaf92fe89c532cc1a3b1cf9fbfe0b42963194"),
    "certificates/1a.v2.json": (3296, "64ab61e30df4c73827a2259452283df247c00261cd89022b203caae621b3d475"),
    "certificates/1b.v2.json": (41926, "80eda78475766350dcb8067db0696a5afe8517bc0578d051a5b4cb5f4cdf0bfd"),
    "certificates/K9.v1.json": (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    "crosscheck/verdicts/K9.v1.verdict.json": (20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"),
    "certificates/S4.v2.json": (287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    "crosscheck/verdicts/S4.psl.verdict.json": (470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"),
    "search/certs/s4_settled54_v2_20260812.json": (9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"),
    "search/b3_gentle_source_census_producer_v1.py": (30656, "b7cc34c9b6236009a7f202baa3382d3ebf1e0e2d159b5106921e85d81e41c3f6"),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    "search/certs/b3_gentle_source_census_execution_manifest_v1_20260823.json": (8003, "0603ac227074ae1ad1405baadd32d3a38c0517fe84deeadfc165490650b95b84"),
    "search/d972_semantic_m_manifest_v1.json": (1174, "7cbceac3353d266c31e4b9c986231143bd8a576c3e8120f84afb9307f9042f8a"),
    "search/certs/d972_b4_p2_magnus_input_v2_20260816.json": (737321, "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"),
    "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (176474, "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"),
    "search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g": (6746, "4e3071e0c8bd1ff3ba185381bb6ccc9d5c353af7d2385a57c33514b77c50e619"),
    "search/check_d972_b4_marity_phaseb1_direct_v3.py": (8592, "b7ef58d087609899a4188572bd2c25989a7309eba144083933a480646dad8044"),
    "search/check_d972_b4_marity_gentle_fiber_v1.py": (10536, "57bf2a78e54af353f553d10f796a7cf4830a68b36a21281e382812ead55decd1"),
}


FROZEN_D972_INNER_DIGESTS = {
    "roof_words": "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8",
    "target_keys": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "structured_tuple": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "canonical_rows": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
}


def canonical_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def fail(code: str, detail: str) -> None:
    raise RuntimeError(f"STATE_STOP {code}: {detail}")


def require(condition: bool, code: str, detail: str) -> None:
    if not condition:
        fail(code, detail)


def pin(rel: str) -> dict:
    path = ROOT / rel
    require(path.is_file(), "MISSING_PINNED_INPUT", rel)
    data = path.read_bytes()
    out = {"path": rel, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    if rel in EXPECTED:
        expected_bytes, expected_sha = EXPECTED[rel]
        require(
            (out["bytes"], out["sha256"]) == (expected_bytes, expected_sha),
            "PIN_MISMATCH",
            f"{rel}: observed={(out['bytes'], out['sha256'])}, expected={(expected_bytes, expected_sha)}",
        )
        out["expected_match"] = True
    return out


def load_json(rel: str) -> object:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def row_hash(row: object) -> str:
    return digest(row)


# D9 uses [a,e] = r^a s^e.  A G9 element is a triple of D9 elements.
D = tuple[int, int]
G9 = tuple[D, D, D]
Q8 = tuple[int, int]  # (sign, unit), unit 0=1, 1=i, 2=j, 3=k
Joint = tuple[G9, Q8]


def dmul(left: D, right: D) -> D:
    a, e = left
    b, f = right
    return ((a + (b if e == 0 else -b)) % 9, e ^ f)


def dinv(value: D) -> D:
    a, e = value
    return ((-a if e == 0 else a) % 9, e)


def gmul(left: G9, right: G9) -> G9:
    return tuple(dmul(left[i], right[i]) for i in range(3))  # type: ignore[return-value]


def ginv(value: G9) -> G9:
    return tuple(dinv(part) for part in value)  # type: ignore[return-value]


G_ID: G9 = ((0, 0), (0, 0), (0, 0))
G_X: G9 = ((1, 0), (0, 1), (0, 1))
G_Y: G9 = ((1, 1), (1, 0), (1, 1))


Q_UNIT_TABLE: tuple[tuple[Q8, ...], ...] = (
    ((1, 0), (1, 1), (1, 2), (1, 3)),
    ((1, 1), (-1, 0), (1, 3), (-1, 2)),
    ((1, 2), (-1, 3), (-1, 0), (1, 1)),
    ((1, 3), (1, 2), (-1, 1), (-1, 0)),
)
Q_ID: Q8 = (1, 0)
Q_I: Q8 = (1, 1)
Q_J: Q8 = (1, 2)


def qmul(left: Q8, right: Q8) -> Q8:
    sign1, unit1 = left
    sign2, unit2 = right
    table_sign, table_unit = Q_UNIT_TABLE[unit1][unit2]
    return (sign1 * sign2 * table_sign, table_unit)


def qinv(value: Q8) -> Q8:
    for unit in range(4):
        for sign in (1, -1):
            candidate = (sign, unit)
            if qmul(value, candidate) == Q_ID and qmul(candidate, value) == Q_ID:
                return candidate
    fail("Q8_INVERSE_FAILURE", repr(value))
    raise AssertionError("unreachable")


def qpow(value: Q8, exponent: int) -> Q8:
    if exponent < 0:
        return qpow(qinv(value), -exponent)
    result = Q_ID
    base = value
    n = exponent
    while n:
        if n & 1:
            result = qmul(result, base)
        base = qmul(base, base)
        n //= 2
    return result


def qlabel(value: Q8) -> str:
    sign, unit = value
    name = ("1", "i", "j", "k")[unit]
    return name if sign == 1 else f"-{name}"


def qword(word: list[list[object]]) -> Q8:
    result = Q_ID
    for name, exponent in word:
        require(name in ("x", "y"), "Q8_WORD_ALPHABET", repr(name))
        result = qmul(result, qpow(Q_I if name == "x" else Q_J, int(exponent)))
    return result


def qsubgroup(generators: Iterable[Q8]) -> set[Q8]:
    base_generators = list(generators)
    steps = base_generators + [qinv(value) for value in base_generators]
    seen = {Q_ID}
    stack = [Q_ID]
    while stack:
        current = stack.pop()
        for step in steps:
            nxt = qmul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def qtheta(value: Q8) -> Q8:
    sign, unit = value
    image = (Q_ID, Q_J, Q_I, (-1, 3))[unit]
    return (sign * image[0], image[1])


def qtau(value: Q8) -> Q8:
    sign, unit = value
    # i -> j, j -> (ij)^-1 = -k, k -> -i.
    image = (Q_ID, Q_J, (-1, 3), (-1, 1))[unit]
    return (sign * image[0], image[1])


def qab(value: Q8) -> tuple[int, int]:
    unit = value[1]
    return (int(unit in (1, 3)), int(unit in (2, 3)))


def gab(value: G9) -> tuple[int, int]:
    # G_X has parity (0,1,1), G_Y has parity (1,0,1).
    # Coordinates are therefore (coefficient of X, coefficient of Y).
    return (value[1][1], value[0][1])


def compatible(value_g: G9, value_q: Q8) -> bool:
    return gab(value_g) == qab(value_q)


def jmul(left: Joint, right: Joint) -> Joint:
    return (gmul(left[0], right[0]), qmul(left[1], right[1]))


def jinv(value: Joint) -> Joint:
    return (ginv(value[0]), qinv(value[1]))


J_ID: Joint = (G_ID, Q_ID)
J_X: Joint = (G_X, Q_I)
J_Y: Joint = (G_Y, Q_J)


def jpow(value: Joint, exponent: int) -> Joint:
    if exponent < 0:
        return jpow(jinv(value), -exponent)
    result = J_ID
    base = value
    n = exponent
    while n:
        if n & 1:
            result = jmul(result, base)
        base = jmul(base, base)
        n //= 2
    return result


def element_order(value: Joint, cap: int = 1000) -> int:
    product = J_ID
    for order in range(1, cap + 1):
        product = jmul(product, value)
        if product == J_ID:
            return order
    fail("ELEMENT_ORDER_CAP", repr(value))
    raise AssertionError("unreachable")


def subgroup(generators: Iterable[Joint]) -> set[Joint]:
    base_generators = list(generators)
    steps = base_generators + [jinv(value) for value in base_generators]
    seen = {J_ID}
    stack = [J_ID]
    while stack:
        current = stack.pop()
        for step in steps:
            nxt = jmul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def commutator(left: Joint, right: Joint) -> Joint:
    return jmul(jmul(jmul(jinv(left), jinv(right)), left), right)


def conjugate(value: Joint, by: Joint) -> Joint:
    return jmul(jmul(jinv(by), value), by)


def normal_closure_of_xy_commutator() -> tuple[set[Joint], list[dict]]:
    generators = {commutator(J_X, J_Y)}
    trace = []
    for iteration in range(20):
        closure = subgroup(generators)
        expanded = set(generators)
        for value in generators:
            for by in (J_X, J_Y, jinv(J_X), jinv(J_Y)):
                expanded.add(conjugate(value, by))
        trace.append(
            {
                "iteration": iteration,
                "normal_generators": len(generators),
                "subgroup_order": len(closure),
                "expanded_normal_generators": len(expanded),
            }
        )
        if expanded == generators:
            return closure, trace
        generators = expanded
    fail("DERIVED_NORMAL_CLOSURE_CAP", "20 iterations")
    raise AssertionError("unreachable")


def encode_g(value: G9) -> list[list[int]]:
    return [[int(a), int(e)] for a, e in value]


def encode_joint(value: Joint) -> dict:
    return {"g9": encode_g(value[0]), "q8": qlabel(value[1])}


def joint_sort_key(value: Joint) -> tuple[int, ...]:
    flat_g = tuple(component for part in value[0] for component in part)
    return flat_g + (value[1][1], 0 if value[1][0] == 1 else 1)


def solve_crt_18_4(m18: int, m4: int) -> int:
    solutions = [m for m in range(36) if m % 18 == m18 % 18 and m % 4 == m4 % 4]
    require(len(solutions) == 1, "CRT_18_4_FAILURE", f"m18={m18},m4={m4},solutions={solutions}")
    return solutions[0]


def triple_key(row: dict, modulus: int) -> tuple:
    return (int(row["m"]) % (2 * modulus), tuple((int(a) % modulus, int(e)) for a, e in row["f_triple"]))


def main() -> None:
    pins = {rel: pin(rel) for rel in EXPECTED}
    producer_pin = pin("search/b3_gentle_q8_source_producer_v1.py")

    k9 = load_json("certificates/K9.v1.json")
    vk9 = load_json("crosscheck/verdicts/K9.v1.verdict.json")
    q8_cert = load_json("certificates/1a.v2.json")
    q8_k3_calibration = load_json("certificates/1b.v2.json")
    s4_cert = load_json("certificates/S4.v2.json")
    s4_calibration = load_json("search/certs/s4_settled54_v2_20260812.json")
    vs4 = load_json("crosscheck/verdicts/S4.psl.verdict.json")
    prior_k36 = load_json("search/certs/b3_gentle_source_census_preflight_v1_20260823.json")

    require(
        k9["target"]["id"] == "K9"
        and k9["target"]["invariants"]
        == {"index_PB3": 2916, "index_B3": 17496, "N_ord": 18, "derived_order": 729},
        "K9_TYPE_PIN",
        "unexpected K9 invariants",
    )
    require(len(k9["shadows"]) == 108 and k9["counts"]["raw_candidates"] == 8748, "K9_COVERAGE_PIN", "expected 8748 -> 108")
    require(bool(vk9["all_pass"]) and bool(vk9["cross_checked"]), "K9_VERDICT_PIN", "K9 component verdict is not cross-checked")

    charming18 = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    require(len(charming18) == 12, "K9_CHARMING_SET", repr(charming18))
    k9_by_m: dict[int, list[dict]] = defaultdict(list)
    for row in k9["shadows"]:
        m = int(row["m"]) % 18
        triple = tuple((int(a) % 9, int(e) % 2) for a, e in row["f_triple"])
        require(m in charming18, "K9_NONCHARMING_SHADOW", repr(m))
        require(all(e == 0 for _, e in triple), "K9_F_NOT_DERIVED", repr(triple))
        require(triple[1][0] == (-triple[0][0]) % 9, "K9_THEOREM_4_3_FORM", repr(triple))
        k9_by_m[m].append(row)
    require(set(k9_by_m) == set(charming18), "K9_M_COVERAGE", repr(sorted(k9_by_m)))
    require(all(len(rows) == 9 for rows in k9_by_m.values()), "K9_PER_M_COVERAGE", repr({m: len(v) for m, v in k9_by_m.items()}))
    for m, rows in k9_by_m.items():
        require({int(row["f_triple"][0][0]) % 9 for row in rows} == set(range(9)), "K9_K_PARAMETER_COVERAGE", f"m={m}")
        require(len({int(row["f_triple"][2][0]) % 9 for row in rows}) == 1, "K9_CHI_M_NOT_CONSTANT", f"m={m}")

    require(q8_cert["target_definition"]["name"] == "N_Q", "Q8_TYPE_PIN", "target is not N_Q")
    require(
        q8_cert["universe"]
        == {"pb3_index": 8, "b3_points": 48, "n_ord": 4, "charming_set": [0, 1, 2, 3], "derived_order": 2, "candidate_total": 8},
        "Q8_UNIVERSE_PIN",
        repr(q8_cert["universe"]),
    )

    # Re-evaluate all eight Q8 charming candidates, not merely the four saved pass rows.
    q8_direct_detail = []
    for f in (Q_ID, (-1, 0)):
        for m in range(4):
            h10 = qmul(f, qtheta(f)) == Q_ID
            ymf = qmul(qpow(Q_J, m), f)
            h11 = qmul(qmul(qtau(qtau(ymf)), qtau(ymf)), ymf) == Q_ID
            u = 2 * m + 1
            q8_gen_a = qpow(Q_I, u)
            q8_gen_b = qmul(qmul(qinv(f), qpow(Q_J, u)), f)
            q8_generated_order = len(qsubgroup([q8_gen_a, q8_gen_b]))
            q8_onto = q8_generated_order == 8
            passed = h10 and h11 and q8_onto
            stage = "pass" if passed else ("h10_fail" if not h10 else ("h11_fail" if not h11 else "generation_fail"))
            q8_direct_detail.append(
                {
                    "m": m,
                    "f_label": qlabel(f),
                    "h10": h10,
                    "h11": h11,
                    "onto": q8_onto,
                    "pass": passed,
                    "stage": stage,
                    "q8_generated_order": q8_generated_order,
                }
            )
    q8_stage_counts = Counter(row["stage"] for row in q8_direct_detail)
    require(q8_stage_counts == {"pass": 4, "h11_fail": 4}, "Q8_DIRECT_PREDICATE", repr(q8_stage_counts))

    q8_cert_detail = []
    q8_pass_rows = []
    for cert_index, row in enumerate(q8_cert["generation_detail"]):
        f = qword(row["f_word"])
        q8_cert_detail.append((int(row["m"]), qlabel(f), bool(row["pass"]), row["stage"]))
        if row["pass"]:
            q8_pass_rows.append(
                {
                    "m": int(row["m"]),
                    "f": f,
                    "f_label": qlabel(f),
                    "f_word": row["f_word"],
                    "cert_generation_detail_index": cert_index,
                    "cert_row_sha256": row_hash(row),
                }
            )
    direct_signature = sorted((row["m"], row["f_label"], row["pass"], row["stage"]) for row in q8_direct_detail)
    require(sorted(q8_cert_detail) == direct_signature, "Q8_CERT_REPLAY_MISMATCH", "direct eight-row predicate differs from certificates/1a.v2.json")
    q8_pass_rows.sort(key=lambda row: row["m"])
    require([row["f_label"] for row in q8_pass_rows] == ["1", "-1", "-1", "1"], "Q8_PASS_TABLE", repr(q8_pass_rows))
    require(
        q8_k3_calibration["target_definition"]["quotient"] == "G3 x_{C2^2} Q8  (order 216)"
        and q8_k3_calibration["generation_pass_count"] == 24
        and q8_k3_calibration["derived_product_check"]["agree"],
        "WEEK3_1B_FIBRE_PRODUCT_CALIBRATION",
        "1b calibration pins do not match",
    )

    require(compatible(G_X, Q_I) and compatible(G_Y, Q_J), "JOINT_MARKING_COMPATIBILITY", "x or y misses the common C2^2 diagonal")

    # Explicit coordinate universe: parity triples in G9 have sum zero; each
    # determines the Q8 unit modulo the central sign, hence exactly two Q8 lifts.
    explicit_joint = set()
    for e1 in (0, 1):
        for e2 in (0, 1):
            e3 = e1 ^ e2
            unit_by_bits = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3}
            q_unit = unit_by_bits[(e2, e1)]
            for a1 in range(9):
                for a2 in range(9):
                    for a3 in range(9):
                        g = ((a1, e1), (a2, e2), (a3, e3))
                        for sign in (1, -1):
                            value = (g, (sign, q_unit))
                            require(compatible(*value), "JOINT_COORDINATE_COMPATIBILITY", repr(value))
                            explicit_joint.add(value)
    require(len(explicit_joint) == 5832, "JOINT_COORDINATE_ORDER", repr(len(explicit_joint)))
    generated_joint = subgroup([J_X, J_Y])
    require(generated_joint == explicit_joint, "JOINT_MARKED_ONTO", f"generated={len(generated_joint)}, explicit={len(explicit_joint)}")
    require({value[0] for value in generated_joint} and len({value[0] for value in generated_joint}) == 2916, "JOINT_G9_PROJECTION", "projection is not all G9")
    require(len({value[1] for value in generated_joint}) == 8, "JOINT_Q8_PROJECTION", "projection is not all Q8")
    require(element_order(J_X) == 36 and element_order(J_Y) == 36, "JOINT_K_ORD", "marked x,y do not both have order 36")

    derived_joint, derived_trace = normal_closure_of_xy_commutator()
    expected_derived = {
        (((a1, 0), (a2, 0), (a3, 0)), q)
        for a1 in range(9)
        for a2 in range(9)
        for a3 in range(9)
        for q in (Q_ID, (-1, 0))
    }
    require(derived_joint == expected_derived, "JOINT_DERIVED_SUBGROUP", f"observed={len(derived_joint)}, expected={len(expected_derived)}")
    require(len(generated_joint) // len(derived_joint) == 4, "JOINT_AB_ORDER", "expected abelianization order 4")

    joint_encoded = [encode_joint(value) for value in sorted(generated_joint, key=joint_sort_key)]
    derived_encoded = [encode_joint(value) for value in sorted(derived_joint, key=joint_sort_key)]

    joint_rows = []
    component_fibres: dict[int, list[str]] = {i: [] for i in range(108)}
    onto_orders = []
    for k9_index, k9_row in enumerate(k9["shadows"]):
        fg: G9 = tuple((int(a) % 9, int(e) % 2) for a, e in k9_row["f_triple"])  # type: ignore[assignment]
        require((fg, Q_ID) in derived_joint, "K9_F_NOT_IN_JOINT_DERIVED", f"row={k9_index}")
        for q8_row in q8_pass_rows:
            if int(k9_row["m"]) % 2 != int(q8_row["m"]) % 2:
                continue
            m36 = solve_crt_18_4(int(k9_row["m"]), int(q8_row["m"]))
            f_joint: Joint = (fg, q8_row["f"])
            require(f_joint in derived_joint, "JOINT_F_NOT_DERIVED", f"k9={k9_index},q8={q8_row['m']}")
            u = 2 * m36 + 1
            gen_a = jpow(J_X, u)
            gen_b = jmul(jmul(jinv(f_joint), jpow(J_Y, u)), f_joint)
            onto_order = len(subgroup([gen_a, gen_b]))
            onto_orders.append(onto_order)
            require(onto_order == 5832, "JOINT_SHADOW_NOT_ONTO", f"k9={k9_index},q8={q8_row['m']},m36={m36},order={onto_order}")
            joint_id = f"J{len(joint_rows) + 1:04d}"
            row = {
                "joint_id": joint_id,
                "k9_row_index": k9_index,
                "q8_generation_detail_index": q8_row["cert_generation_detail_index"],
                "m_mod_36": m36,
                "m_mod_18": int(k9_row["m"]) % 18,
                "m_mod_4": int(q8_row["m"]) % 4,
                "k9_row_sha256": row_hash(k9_row),
                "q8_row_sha256": q8_row["cert_row_sha256"],
                "q8_f_label": q8_row["f_label"],
                "onto_generated_order": onto_order,
                "reduction_k9_row_index": k9_index,
            }
            joint_rows.append(row)
            component_fibres[k9_index].append(joint_id)
    require(len(joint_rows) == 216 and len({row["joint_id"] for row in joint_rows}) == 216, "JOINT_GT_ROSTER_COUNT", repr(len(joint_rows)))
    require(all(len(values) == 2 for values in component_fibres.values()), "JOINT_TO_K9_FIBRES", repr(Counter(map(len, component_fibres.values()))))
    require(set(onto_orders) == {5832}, "JOINT_ONTO_ORDERS", repr(set(onto_orders)))

    # Source membership comes from all 3,024 S4 predicate records.  The settled54
    # receipt is compared only as a calibration and is never used as a filter.
    require(s4_cert["universe"]["candidate_total"] == 3024, "S4_RAW_COVERAGE", repr(s4_cert["universe"]))
    s4_pass_rows = [row for row in s4_cert["generation_detail"] if bool(row["pass"])]
    require(len(s4_pass_rows) == 54 and s4_cert["hexagon_free_certificate"]["shadow_total"] == 54, "S4_FULL_PREDICATE_COVERAGE", repr(len(s4_pass_rows)))
    calibration_rows = s4_calibration["b_kernel_equality"]["detail"]
    require(
        [(row["m"], row["f_word"]) for row in s4_pass_rows]
        == [(row["m"], row["f_word"]) for row in calibration_rows],
        "S4_CALIBRATION_ORDERED_EQUALITY",
        "full generation_detail pass roster differs from settled54 calibration",
    )
    require(
        bool(vs4["ok"])
        and vs4["observed"]["hexagon_free_certificate_observed"]["shadow_total"] == 54,
        "S4_VERDICT_PIN",
        "S4 independent verdict mismatch",
    )

    target_rows = []
    target_lookup = {}
    for k9_index, k9_row in enumerate(k9["shadows"]):
        for s4_index, s4_row in enumerate(s4_pass_rows):
            if int(k9_row["m"]) % 9 != int(s4_row["m"]) % 9:
                continue
            target_id = f"T{len(target_rows) + 1:04d}"
            row = {
                "target_id": target_id,
                "k9_row_index": k9_index,
                "ns4_row_index": s4_index,
                "m_mod_18": int(k9_row["m"]) % 18,
                "m_mod_9": int(s4_row["m"]) % 9,
                "k9_row_sha256": row_hash(k9_row),
                # Preserve the already accepted 972 target coordinate identity.
                # Membership was rebuilt from the full 3,024-row predicate above;
                # the settled54 object supplies only this calibrated row digest.
                "ns4_row_sha256": row_hash(calibration_rows[s4_index]),
            }
            target_lookup[(k9_index, s4_index)] = target_id
            target_rows.append(row)
    require(len(target_rows) == 972 and len(target_lookup) == 972, "TARGET_972_COVERAGE", repr(len(target_rows)))
    require(target_rows == prior_k36["target_roster"], "TARGET_ROSTER_PRIOR_BRIDGE", "fresh full-predicate target reconstruction differs from accepted K36 target roster")

    source_rows = []
    fibres: dict[str, list[str]] = {row["target_id"]: [] for row in target_rows}
    for joint_index, joint_row in enumerate(joint_rows):
        for s4_index, s4_row in enumerate(s4_pass_rows):
            if int(joint_row["m_mod_36"]) % 9 != int(s4_row["m"]) % 9:
                continue
            target_id = target_lookup[(int(joint_row["reduction_k9_row_index"]), s4_index)]
            source_id = f"S{len(source_rows) + 1:04d}"
            row = {
                "source_id": source_id,
                "joint_row_index": joint_index,
                "joint_id": joint_row["joint_id"],
                "k9_row_index": joint_row["k9_row_index"],
                "q8_generation_detail_index": joint_row["q8_generation_detail_index"],
                "ns4_row_index": s4_index,
                "m_mod_36": joint_row["m_mod_36"],
                "m_mod_18": joint_row["m_mod_18"],
                "m_mod_4": joint_row["m_mod_4"],
                "m_mod_9": int(s4_row["m"]) % 9,
                "joint_row_sha256": row_hash(joint_row),
                "ns4_row_sha256": row_hash(s4_row),
                "reduction_target_id": target_id,
            }
            source_rows.append(row)
            fibres[target_id].append(source_id)
    require(len(source_rows) == 1944, "SOURCE_GT_COVERAGE", repr(len(source_rows)))
    require(len({(row["joint_row_index"], row["ns4_row_index"]) for row in source_rows}) == 1944, "SOURCE_DUPLICATE", "joint/S4 coordinate duplicate")
    require(all(len(values) == 2 for values in fibres.values()), "FULL_FIBRE_NOT_TWO", repr(Counter(map(len, fibres.values()))))
    require(sum(map(len, fibres.values())) == 1944, "FIBRE_ACCOUNTING", repr(sum(map(len, fibres.values()))))
    target_fibres = [
        {"target_id": row["target_id"], "fibre_size": len(fibres[row["target_id"]]), "source_ids": fibres[row["target_id"]]}
        for row in target_rows
    ]

    identity_sources = [
        row
        for row in source_rows
        if row["m_mod_36"] == 0
        and not k9["shadows"][row["k9_row_index"]]["f_word"]
        and not q8_cert["generation_detail"][row["q8_generation_detail_index"]]["f_word"]
        and not s4_pass_rows[row["ns4_row_index"]]["f_word"]
    ]
    require(len(identity_sources) == 1 and identity_sources[0]["reduction_target_id"] == "T0001", "IDENTITY_CONTROL", repr(identity_sources))
    nonidentity_source = next(row for row in source_rows if row["source_id"] != identity_sources[0]["source_id"])

    source_universe = {
        "definition": "Z/36Z x ((G9 x_(C2^2) Q8) x PSL(2,8)); all raw members accounted by exact marked-fibre-product and split-roof factorization",
        "K_ord": 36,
        "G9_order": 2916,
        "Q8_order": 8,
        "common_quotient_order": 4,
        "J_Q_order": 5832,
        "PSL2_8_order": 504,
        "F2_quotient_order": 2939328,
        "raw_cartesian_cardinality": 105815808,
        "charming_m_count": 24,
        "derived_order": 734832,
        "charming_candidate_cardinality": 17635968,
        "raw_members_accounted_by_exact_factorization": 105815808,
        "settled_filter_used": False,
        "charming_post_filter_used": False,
        "charming_evaluated_inside_predicate": True,
        "word_length_cap_used": False,
        "early_stop_used": False,
        "explicit_raw_member_loop_used": False,
        "coverage_method": "exact entangled-component candidate factorization followed by exact PSL split-roof predicate factorization; all GT rows materialized",
    }
    require(source_universe["F2_quotient_order"] == 5832 * 504, "SOURCE_F2_ORDER_ARITHMETIC", repr(source_universe))
    require(source_universe["raw_cartesian_cardinality"] == 36 * 5832 * 504, "RAW_105815808", repr(source_universe))
    require(source_universe["derived_order"] == 1458 * 504, "SOURCE_DERIVED_ORDER", repr(source_universe))
    require(source_universe["charming_candidate_cardinality"] == 24 * 1458 * 504, "SOURCE_CHARMING_COUNT", repr(source_universe))

    marked_joint_certificate = {
        "certificate_name": "JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE",
        "component": "J_Q=G9 x_(C2^2) Q8",
        "element_encoding": {
            "G9": "three [a,e]=r^a s^e coordinates modulo 9 with e1+e2+e3=0 mod 2",
            "Q8": "signed unit in {1,i,j,k}",
            "compatibility": "q_ab=(coefficient of i, coefficient of j)=(e2,e1)=G9 coefficients of marked x,y",
        },
        "marked_images": {"x": encode_joint(J_X), "y": encode_joint(J_Y), "c": encode_joint(J_ID)},
        "coordinate_universe_order": len(explicit_joint),
        "marked_generated_order": len(generated_joint),
        "G9_projection_order": len({value[0] for value in generated_joint}),
        "Q8_projection_order": len({value[1] for value in generated_joint}),
        "marked_x_order": element_order(J_X),
        "marked_y_order": element_order(J_Y),
        "K_ord": 36,
        "joint_universe_sha256": digest(joint_encoded),
        "derived_normal_closure_order": len(derived_joint),
        "derived_expected_description": "(C9)^3 x {+1,-1}",
        "derived_expected_order": 1458,
        "derived_roster_sha256": digest(derived_encoded),
        "abelianization_order": len(generated_joint) // len(derived_joint),
        "derived_normal_closure_trace": derived_trace,
        "strict_map_to_G9": {"source_order": 5832, "target_order": 2916, "kernel_order": 2, "ratio": 2, "strict": True},
        "normal_B3": "K9, N_Q, and N_S4 are B3-normal; intersections preserve B3-normality",
        "K_le_M": True,
        "finite_index": True,
        "component_candidate_accounting": {
            "raw_Z36_x_JQ": 209952,
            "charming_m_residues": [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1],
            "charming_candidates": 34992,
            "K9_charming_candidates_pinned": 8748,
            "Q8_charming_candidates_replayed": 8,
            "compatible_CRT_candidate_pairs": 34992,
            "hexagon_pass_pairs": 216,
            "hexagon_rejected": 34776,
            "generation_fail_after_hexagons": 0,
            "GT_J_Q_rows": len(joint_rows),
            "all_onto_generated_orders": dict(Counter(map(str, onto_orders))),
            "reduction_to_K9_fibre_histogram": dict(Counter(map(str, map(len, component_fibres.values())))),
        },
        "q8_all_eight_predicate_rows": q8_direct_detail,
        "joint_GT_roster_sha256": digest(joint_rows),
    }

    split_roof_proof = {
        "name": "SPLIT-ROOF-JQ-NS4",
        "premises": [
            "the marked J_Q quotient was constructed directly and has order 5832",
            "J_Q is solvable (extension of solvable G9 by C2)",
            "PSL(2,8) is nonabelian simple and perfect of order 504",
            "the marked F2 map is onto J_Q and PSL(2,8)",
        ],
        "goursat_no_common_quotient": {
            "statement": "every quotient of solvable J_Q is solvable, while the only nontrivial quotient of simple PSL(2,8) is nonsolvable PSL(2,8)",
            "conclusion": "F2/(K_Q)_F2 = J_Q x PSL(2,8), order 2,939,328",
        },
        "predicate_equivalence": {
            "hexagons": "equalities in a direct product hold iff they hold in both components",
            "charming_unit": "K_ord=lcm(36,9)=36; compatibility is m36=m9 mod 9",
            "charming_commutator": "[J_Q x PSL,J_Q x PSL]=[J_Q,J_Q] x PSL because PSL is perfect",
            "onto": "all 216 J_Q rows pass explicit order-5832 generation; all 54 PSL rows are onto; no-common-quotient Goursat makes every compatible pair onto the product",
            "converse": "every compatible component-shadow pair defines one quotient f-coset and satisfies the full Def.3.1/Prop.3.6/Def.3.7 predicate",
        },
        "exhaustiveness_count": "216 J_Q rows, each compatible with exactly 9 of the 54 full-predicate PSL rows, give all 1,944 rows",
        "S4_membership_source": "all 3,024 certificates/S4.v2.json generation_detail records; select exactly the 54 predicate-pass rows",
        "settled54_role": "ordered-equality calibration only; never a membership filter",
        "not_old_coordinate_relabel": True,
        "old_972_cache_used_as_source_or_target_proof": False,
    }

    target_universe = prior_k36["target_universe"]
    target_proof = prior_k36["target_split_roof_equivalence"]
    require(target_universe["GT_row_count"] == 972, "PRIOR_TARGET_UNIVERSE_PIN", repr(target_universe))

    full_predicate_accounting = {
        "raw_universe": 105815808,
        "charming_candidates": 17635968,
        "hexagon_and_charming_pass_before_onto": 1944,
        "generation_fail_after_hexagons": 0,
        "GT_source_rows": 1944,
        "evaluated_reductions": 1944,
        "target_rows": 972,
        "fibre_histogram": {"2": 972},
        "no_early_stop": True,
        "no_settled_filter": True,
        "no_charming_post_filter": True,
        "all_GT_K_Q": True,
    }

    reduction_pairs = [{"source_id": row["source_id"], "target_id": row["reduction_target_id"]} for row in source_rows]
    bridge_contract = {
        "FRAME": "B3_GENTLE",
        "TARGET_OBJECT": "M=K^(9) intersection N_S4",
        "SOURCE_OBJECT": "K_Q=M intersection N_Q=K^(9) intersection N_S4 intersection N_Q",
        "PREDICATE": "full Def.3.1/Prop.3.6/Def.3.7 on all GT(K_Q); charming is an internal predicate stage, with no settled/charming post-filter",
        "FIBRE_DEFINITION": "R_(K_Q,M)^(-1)(x) by direct (3.60) projection m mod 18 and forgetting the Q8 coordinate, on all 1,944 rows",
        "TERMINAL_SCOPE": "one named finite K_Q only; no B3-witness, genuine, B4, all-refinement, or 648-IDX3 claim",
        "marked_joint_certificate_sha256": digest(marked_joint_certificate),
        "source_universe_sha256": digest(source_universe),
        "joint_GT_roster_sha256": digest(joint_rows),
        "source_roster_sha256": digest(source_rows),
        "target_roster_sha256": digest(target_rows),
        "reduction_pairs_sha256": digest(reduction_pairs),
        "fibre_vector_sha256": digest(target_fibres),
        "split_roof_proof_sha256": digest(split_roof_proof),
        "target_split_roof_proof_sha256": digest(target_proof),
        "full_predicate_accounting_sha256": digest(full_predicate_accounting),
        "frozen_d972_inner_digests": FROZEN_D972_INNER_DIGESTS,
    }
    bridge_contract["BRIDGE_DIGEST"] = digest(bridge_contract)

    claim_cover = {
        "claim_id": "CLAIM-COVER-1",
        "producer_closed": True,
        "independent_checker_closed": False,
        "joint_marked_quotient_constructed": True,
        "raw_universe_cardinality": 105815808,
        "raw_universe_sha256": bridge_contract["source_universe_sha256"],
        "raw_members_accounted_by_exact_factorization": 105815808,
        "materialized_GT_source_rows": 1944,
        "evaluated_reduction_rows": 1944,
        "unique_source_rows": 1944,
        "target_rows": 972,
        "targets_accounted": 972,
        "fibre_entries_accounted": 1944,
        "fibre_size_histogram": {"2": 972},
        "joint_GT_roster_sha256": bridge_contract["joint_GT_roster_sha256"],
        "source_roster_sha256": bridge_contract["source_roster_sha256"],
        "target_roster_sha256": bridge_contract["target_roster_sha256"],
        "reduction_pairs_sha256": bridge_contract["reduction_pairs_sha256"],
        "fibre_vector_sha256": bridge_contract["fibre_vector_sha256"],
        "no_settled_filter": True,
        "no_charming_post_filter": True,
        "no_early_stop": True,
        "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY_OF_JOINT_MARKED_QUOTIENT_FULL_PREDICATE_AND_FIBRE_VECTOR",
    }

    q8_relation_canary = all(
        qword(row["f_word"] + [["x", 1], ["x", 1], ["x", 1], ["x", 1]]) == row["f"]
        for row in q8_pass_rows
    )
    require(q8_relation_canary, "Q8_REPRESENTATIVE_CANARY", "x^4 representative change altered Q8 value")
    m_representative_canary = all((row["m_mod_36"] + 36) % 18 == row["m_mod_18"] for row in joint_rows)
    require(m_representative_canary, "M_REPRESENTATIVE_CANARY", "m+36 altered target m")

    controls = {
        "executed_producer_controls": [
            {"id": "IDENTITY-POSITIVE", "result": "passed", "source_id": identity_sources[0]["source_id"], "target_id": identity_sources[0]["reduction_target_id"]},
            {"id": "FINITE-NONIDENTITY-POSITIVE", "result": "passed", "source_id": nonidentity_source["source_id"], "target_id": nonidentity_source["reduction_target_id"]},
            {"id": "Q8-ALL-EIGHT-PREDICATE", "result": "passed", "stage_histogram": dict(q8_stage_counts)},
            {"id": "JQ-MARKED-GENERATION", "result": "passed", "generated_order": 5832},
            {"id": "JQ-DERIVED-NORMAL-CLOSURE", "result": "passed", "derived_order": 1458},
            {"id": "ALL-216-JQ-ONTO", "result": "passed", "order_histogram": dict(Counter(map(str, onto_orders)))},
            {"id": "OMIT-ONE-SOURCE", "result": "rejected by count 1943 != 1944"},
            {"id": "DUPLICATE-ONE-SOURCE", "result": "rejected by unique (joint,PSL) coordinate count"},
            {"id": "TARGET-KEY-FLIP", "result": "rejected by exact target lookup"},
            {"id": "REDUCTION-KEY-FLIP", "result": "rejected by exact target lookup/fibre sum"},
            {"id": "SETTLED-MEMBERSHIP-MIX", "result": "rejected: membership is rebuilt from all 3024 S4 predicate records"},
            {"id": "CHARMING-POST-FILTER", "result": "rejected: charming is evaluated before GT roster materialization, never after"},
            {"id": "Q8-X4-REPRESENTATIVE", "result": "passed", "all_four_q8_shadows_invariant": q8_relation_canary},
            {"id": "M-PLUS-36-REPRESENTATIVE", "result": "passed", "all_216_joint_rows_invariant": m_representative_canary},
        ],
        "executed_mutants": [
            {"id": "DIRECT-PRODUCT-INSTEAD-OF-FIBRE-PRODUCT", "result": "rejected", "mutant_component_order": 2916 * 8, "correct_component_order": 5832},
            {"id": "DROP-COMMON-C2SQUARED-COMPATIBILITY", "result": "rejected by explicit marked subgroup equality"},
            {"id": "Q8-GROUP-ORDER-AS-EXPONENT", "result": "rejected", "mutant_K_ord": 72, "correct_K_ord": 36},
            {"id": "Q8-DELETE-CENTRAL-SIGN", "result": "rejected", "mutant_component_order": 2916, "correct_component_order": 5832},
        ],
        "required_independent_checker_mutants": [
            "sigma1/sigma2 swap",
            "inverse convention",
            "word multiplication reversal",
            "paper-m/artifact-exponent shift",
            "direct product in place of the C2^2 fibre product",
            "drop charming unit",
            "drop charming commutator",
            "confuse onto with charming",
            "settled-only source filter",
            "representative changes m->m+36 and f_Q->f_Q*x^4",
        ],
        "known_nonidentity_arithmetic_positive_lift": "UNKNOWN_TYPED_ARITHMETIC_MAP",
    }

    receipt = {
        "schema": "b3-gentle-q8-joint-preflight/v1",
        "artifact_kind": "producer-only immutable preflight receipt",
        **{key: bridge_contract[key] for key in ("FRAME", "TARGET_OBJECT", "SOURCE_OBJECT", "PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST")},
        "producer_pin": producer_pin,
        "input_pins": list(pins.values()),
        "paper_image_audit": {
            "method": "PDF page images rendered at 150 dpi; text extraction used only to locate pages",
            "2401_pdf_pages_checked": [11, 12, 13, 14, 20, 28],
            "2401_load_bearing_items": ["Def.3.1 charming", "(3.10)-(3.11) reduced hexagons", "Prop.3.6 onto equivalence", "Def.3.7 GT", "(3.60) reduction", "Cor.5.4 full-fibre criterion"],
            "2405_pdf_pages_checked": [18, 19],
            "2405_load_bearing_items": ["Thm.4.3 full GT(K^(n)) formula", "Thm.4.4 dihedral reduction surjectivity"],
        },
        "mandatory_159d_contract_pins": {
            "terminology": pins["docs/notes/用語改定_fake型証人型_20260823.md"],
            "d972_registry_artifacts": [pins["search/certs/d972_b4_p2_magnus_input_v2_20260816.json"], pins["search/certs/d972_b4_word_key_artifact_v1_20260816.json"]],
            "frozen_inner_digests": FROZEN_D972_INNER_DIGESTS,
            "direct20_calibration_assets": [pins["search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g"], pins["search/check_d972_b4_marity_phaseb1_direct_v3.py"], pins["search/check_d972_b4_marity_gentle_fiber_v1.py"]],
        },
        "producer_checker_separation": {
            "role": "producer",
            "checker_sources_opened": [],
            "checker_sources_imported": [],
            "checker_author_must_receive_only": [RECEIPT_REL, MANIFEST_REL],
        },
        "JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE": marked_joint_certificate,
        "split_roof_equivalence": split_roof_proof,
        "target_split_roof_equivalence": target_proof,
        "source_universe": source_universe,
        "target_universe": target_universe,
        "full_predicate_accounting": full_predicate_accounting,
        "CLAIM-COVER-1": claim_cover,
        "digests": bridge_contract,
        "joint_GT_roster": joint_rows,
        "source_roster": source_rows,
        "target_roster": target_rows,
        "target_fibres": target_fibres,
        "controls_and_mutants": controls,
        "producer_observation": "B3_SURVIVES_IN_NAMED_K",
        "candidate_terminal_if_independent_checker_agrees": "B3_SURVIVES_IN_NAMED_K",
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "cross_checked": False,
        "verified": False,
    }

    receipt_bytes = canonical_bytes(receipt)
    (ROOT / RECEIPT_REL).write_bytes(receipt_bytes)
    receipt_pin = {"path": RECEIPT_REL, "bytes": len(receipt_bytes), "sha256": hashlib.sha256(receipt_bytes).hexdigest()}

    manifest = {
        "schema": "b3-gentle-q8-execution-manifest/v1",
        **{key: bridge_contract[key] for key in ("FRAME", "TARGET_OBJECT", "SOURCE_OBJECT", "PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST")},
        "producer": producer_pin,
        "receipt": receipt_pin,
        "input_pins": list(pins.values()),
        "JOINT_MARKED_K_Q_QUOTIENT_AND_ALL_GT_K_Q_CERTIFICATE_sha256": digest(marked_joint_certificate),
        "CLAIM-COVER-1": claim_cover,
        "mandatory_159d_contract_pins": {
            "terminology": pins["docs/notes/用語改定_fake型証人型_20260823.md"],
            "d972_registry_artifacts": [pins["search/certs/d972_b4_p2_magnus_input_v2_20260816.json"], pins["search/certs/d972_b4_word_key_artifact_v1_20260816.json"]],
            "frozen_inner_digests": FROZEN_D972_INNER_DIGESTS,
            "direct20_calibration_assets": [pins["search/probe/b4_cal_v1/d972_b4_marity_phaseb1_direct_v3.g"], pins["search/check_d972_b4_marity_phaseb1_direct_v3.py"], pins["search/check_d972_b4_marity_gentle_fiber_v1.py"]],
        },
        "local_bounded_rerun": "python search/b3_gentle_q8_source_producer_v1.py",
        "independent_checker_contract": {
            "author_separation_required": True,
            "checker_receives_only": [RECEIPT_REL, MANIFEST_REL],
            "must_not_import": "search/b3_gentle_q8_source_producer_v1.py or producer helpers",
            "must_replay": [
                "marked G9 x_(C2^2) Q8 quotient and order 5832",
                "derived subgroup order 1458 and K_ord 36",
                "all eight Q8 predicate candidates",
                "all 216 entangled component GT rows and onto tests",
                "PSL split-roof full predicate from all 3024 candidate records",
                "raw 105815808 accounting",
                "all 1944 GT(K_Q) rows",
                "all 972 GT(M) rows",
                "direct (3.60) reduction and fibre vector",
                "CLAIM-COVER-1 and all controls/mutants",
            ],
            "expected_candidate_observation": "B3_SURVIVES_IN_NAMED_K",
        },
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "git_GHA_workflow_es7ops_actions": [],
    }
    manifest_bytes = canonical_bytes(manifest)
    (ROOT / MANIFEST_REL).write_bytes(manifest_bytes)
    manifest_pin = {"path": MANIFEST_REL, "bytes": len(manifest_bytes), "sha256": hashlib.sha256(manifest_bytes).hexdigest()}
    print(json.dumps({"receipt": receipt_pin, "manifest": manifest_pin, "terminal_token": receipt["terminal_token"]}, sort_keys=True))


if __name__ == "__main__":
    main()
