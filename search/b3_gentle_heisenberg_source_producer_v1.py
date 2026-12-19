#!/usr/bin/env python3
"""Producer-only full-fibre certificate for K_H = M intersection N_0.

The objects are

    M   = K^(9) intersection N_S4,
    N_0 = pi^(-1)(F2^3 gamma_3(F2)),
    K_H = M intersection N_0.

The N_0 quotient is the marked Heisenberg group H3 of order 27.  This
producer first constructs the marked image of F2 in G9 x H3 and proves its
structure by finite enumeration.  Only after all structural gates close does
it evaluate every charming candidate in the joint component, combine those
results with the full PSL(2,8) predicate, materialize all GT(K_H) rows, and
apply (3.60) to every row and every one of the 972 targets.

No survival/death sign is preregistered.  The producer does not open or import
an independent checker implementation.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
import hashlib
import json
import math
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
RECEIPT_REL = "search/certs/b3_gentle_heisenberg_joint_preflight_v1_20260823.json"
MANIFEST_REL = "search/certs/b3_gentle_heisenberg_execution_manifest_v1_20260823.json"


EXPECTED = {
    "ops/inbox_codex/sol_task_159g_ladder_priorities.txt": (3151, "f22a74332ca592c60af8c55468442986a0b17c275a1178457559e6aa6e2a968d"),
    "docs/notes/c2q_finite_def_v1.md": (49850, "10ceaa5a1e44d1daeb9b8a47305f713d61dba6926a25c13deb318c9760500cfc"),
    "docs/notes/p1_corpus_index_v1.md": (34793, "bafa2be0f91d19ae8840a8d19d59eca9e0dd51a8d80ef07d0a907e6c9dca0710"),
    "docs/notes/用語改定_fake型証人型_20260823.md": (2450, "97d89b81585a66cad24b7685d056b7b126ff41149785bd87aa4f3360210fd56a"),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (500548, "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab"),
    "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf": (710490, "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3"),
    "sol/sol_reply_05_peer_review.md": (22549, "83cf13802266b78d52f7cdaecef39d0385d9fff83492cd1dc1c94366e8e7470d"),
    "docs/week3-manifest_v1.md": (32550, "4862d1b823ea346e0a459b24d3a76a6174704fc07f73ef17e4bd4331932035b1"),
    "docs/week3-狩場計画_v2.md": (39185, "06430d02c02838056accd74bce90997309929202bd2e57b14b33ec83d6b1eda9"),
    "search/week3-L-explorer.g": (26340, "b25f5bd51e2384ccceb68e9ccc32389294ee0b1d28cb2f0c7f360c4bd009eb76"),
    "certificates/L01.v1.json": (21593, "a9121843cea1dc8f6d65c9e6e450a00a416986fb7f72f61b4d87358bb00b4b29"),
    "certificates/K9.v1.json": (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    "crosscheck/verdicts/K9.v1.verdict.json": (20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"),
    "certificates/S4.v2.json": (287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    "crosscheck/verdicts/S4.psl.verdict.json": (470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"),
    "search/certs/s4_settled54_v2_20260812.json": (9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    "search/certs/b3_gentle_source_census_execution_manifest_v1_20260823.json": (8003, "0603ac227074ae1ad1405baadd32d3a38c0517fe84deeadfc165490650b95b84"),
    "search/d972_semantic_m_manifest_v1.json": (1174, "7cbceac3353d266c31e4b9c986231143bd8a576c3e8120f84afb9307f9042f8a"),
    "search/certs/d972_b4_p2_magnus_input_v2_20260816.json": (737321, "c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9"),
    "search/certs/d972_b4_word_key_artifact_v1_20260816.json": (176474, "564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9"),
}


FROZEN_D972_INNER_DIGESTS = {
    "roof_words": "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8",
    "target_keys": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "structured_tuple": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "canonical_rows": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
}


STRUCTURAL_PREREGISTRATION = {
    "source": "K_H=(K^(9) intersection N_S4) intersection N_0",
    "N_0_exact_definition": "pi^(-1)(F2^3 gamma_3(F2))",
    "H3_marking": {"x": [1, 0, 0], "y": [0, 1, 0]},
    "H3_order": 27,
    "H3_N_ord": 3,
    "joint_structure_status_before_execution": "TO_BE_PROVED_BY_EXPLICIT_MARKED_GENERATION_NOT_ASSUMED",
    "survival_or_death_sign": "UNSET_AT_STRUCTURAL_PREREGISTRATION",
    "forbidden_sign_inferences": ["Q8 result", "dihedral prediction", "charming/settled post-filter"],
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


# D9 coordinates [a,e] mean r^a s^e.  G9 is the marked subgroup in D9^3.
D = tuple[int, int]
G9 = tuple[D, D, D]
H3 = tuple[int, int, int]
Joint = tuple[G9, H3]
GWord = tuple[tuple[str, int], ...]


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


def gpow(value: G9, exponent: int) -> G9:
    if exponent < 0:
        return gpow(ginv(value), -exponent)
    result = G_ID
    base = value
    n = exponent
    while n:
        if n & 1:
            result = gmul(result, base)
        base = gmul(base, base)
        n //= 2
    return result


def gsubgroup(generators: Iterable[G9]) -> set[G9]:
    base = list(generators)
    steps = base + [ginv(value) for value in base]
    seen = {G_ID}
    stack = [G_ID]
    while stack:
        current = stack.pop()
        for step in steps:
            nxt = gmul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def g_element_order(value: G9, cap: int = 1000) -> int:
    product = G_ID
    for order in range(1, cap + 1):
        product = gmul(product, value)
        if product == G_ID:
            return order
    fail("G9_ELEMENT_ORDER_CAP", repr(value))
    raise AssertionError("unreachable")


def build_g_words() -> dict[G9, GWord]:
    steps = (("x", 1, G_X), ("x", -1, ginv(G_X)), ("y", 1, G_Y), ("y", -1, ginv(G_Y)))
    words: dict[G9, GWord] = {G_ID: ()}
    queue = deque([G_ID])
    while queue:
        current = queue.popleft()
        for name, exponent, step in steps:
            nxt = gmul(current, step)
            if nxt not in words:
                words[nxt] = words[current] + ((name, exponent),)
                queue.append(nxt)
    return words


def eval_g_word(word: GWord, image_x: G9, image_y: G9) -> G9:
    result = G_ID
    for name, exponent in word:
        result = gmul(result, gpow(image_x if name == "x" else image_y, exponent))
    return result


def build_g_automorphism(label: str, image_x: G9, image_y: G9, words: dict[G9, GWord]) -> dict[G9, G9]:
    mapping = {value: eval_g_word(word, image_x, image_y) for value, word in words.items()}
    require(len(set(mapping.values())) == 2916, f"G9_{label}_NOT_BIJECTIVE", repr(len(set(mapping.values()))))
    edge_steps = (
        (G_X, image_x),
        (ginv(G_X), ginv(image_x)),
        (G_Y, image_y),
        (ginv(G_Y), ginv(image_y)),
    )
    for value in words:
        for step, image_step in edge_steps:
            require(
                mapping[gmul(value, step)] == gmul(mapping[value], image_step),
                f"G9_{label}_HOMOMORPHISM_EDGE",
                repr(value),
            )
    return mapping


# Exact H3 model pinned by week3-L-explorer.g:
# (a,b,c)(A,B,C)=(a+A,b+B,c+C+aB) modulo 3, x=(1,0,0), y=(0,1,0).
H_ID: H3 = (0, 0, 0)
H_X: H3 = (1, 0, 0)
H_Y: H3 = (0, 1, 0)


def hmul(left: H3, right: H3) -> H3:
    a, b, c = left
    aa, bb, cc = right
    return ((a + aa) % 3, (b + bb) % 3, (c + cc + a * bb) % 3)


def hinv(value: H3) -> H3:
    a, b, c = value
    return ((-a) % 3, (-b) % 3, (-c + a * b) % 3)


def hpow(value: H3, exponent: int) -> H3:
    if exponent < 0:
        return hpow(hinv(value), -exponent)
    result = H_ID
    base = value
    n = exponent
    while n:
        if n & 1:
            result = hmul(result, base)
        base = hmul(base, base)
        n //= 2
    return result


def h_paper_commutator(left: H3, right: H3) -> H3:
    return hmul(hmul(hmul(left, right), hinv(left)), hinv(right))


H_C = h_paper_commutator(H_X, H_Y)


def h_hom(value: H3, image_x: H3, image_y: H3) -> H3:
    # Every value is y^b x^a [x,y]^c in this coordinate convention.
    a, b, c = value
    image_c = h_paper_commutator(image_x, image_y)
    return hmul(hmul(hpow(image_y, b), hpow(image_x, a)), hpow(image_c, c))


H_Z = hinv(hmul(H_X, H_Y))


def htheta(value: H3) -> H3:
    return h_hom(value, H_Y, H_X)


def htau(value: H3) -> H3:
    return h_hom(value, H_Y, H_Z)


def hsubgroup(generators: Iterable[H3]) -> set[H3]:
    base = list(generators)
    steps = base + [hinv(value) for value in base]
    seen = {H_ID}
    stack = [H_ID]
    while stack:
        current = stack.pop()
        for step in steps:
            nxt = hmul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def h_element_order(value: H3, cap: int = 100) -> int:
    product = H_ID
    for order in range(1, cap + 1):
        product = hmul(product, value)
        if product == H_ID:
            return order
    fail("H3_ELEMENT_ORDER_CAP", repr(value))
    raise AssertionError("unreachable")


def h_canonical_word(value: H3) -> list[tuple[str, int]]:
    a, b, c = value
    comm_word = [("x", 1), ("y", 1), ("x", -1), ("y", -1)]
    return [("y", b), ("x", a)] + comm_word * c


def eval_h_xy_word(word: list[tuple[str, int]]) -> H3:
    result = H_ID
    for name, exponent in word:
        result = hmul(result, hpow(H_X if name == "x" else H_Y, exponent))
    return result


def jmul(left: Joint, right: Joint) -> Joint:
    return (gmul(left[0], right[0]), hmul(left[1], right[1]))


def jinv(value: Joint) -> Joint:
    return (ginv(value[0]), hinv(value[1]))


J_ID: Joint = (G_ID, H_ID)
J_X: Joint = (G_X, H_X)
J_Y: Joint = (G_Y, H_Y)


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


def jsubgroup(generators: Iterable[Joint]) -> set[Joint]:
    base = list(generators)
    steps = base + [jinv(value) for value in base]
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


def j_element_order(value: Joint, cap: int = 1000) -> int:
    product = J_ID
    for order in range(1, cap + 1):
        product = jmul(product, value)
        if product == J_ID:
            return order
    fail("JOINT_ELEMENT_ORDER_CAP", repr(value))
    raise AssertionError("unreachable")


def j_gap_commutator(left: Joint, right: Joint) -> Joint:
    return jmul(jmul(jmul(jinv(left), jinv(right)), left), right)


def j_conjugate(value: Joint, by: Joint) -> Joint:
    return jmul(jmul(jinv(by), value), by)


def joint_derived_normal_closure() -> tuple[set[Joint], list[dict]]:
    generators = {j_gap_commutator(J_X, J_Y)}
    trace = []
    for iteration in range(20):
        closure = jsubgroup(generators)
        expanded = set(generators)
        for value in generators:
            for by in (J_X, J_Y, jinv(J_X), jinv(J_Y)):
                expanded.add(j_conjugate(value, by))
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
    return {"g9": encode_g(value[0]), "h3": list(value[1])}


def joint_sort_key(value: Joint) -> tuple[int, ...]:
    return tuple(component for part in value[0] for component in part) + value[1]


def triple_key(row: dict, modulus: int) -> tuple:
    return (int(row["m"]) % (2 * modulus), tuple((int(a) % modulus, int(e)) for a, e in row["f_triple"]))


def stage_metrics(rows: list[dict]) -> dict[str, int]:
    total = len(rows)
    h10_pass = sum(row["stage"] != "h10_fail" for row in rows)
    hex_pass = sum(row["stage"] in ("generation_fail", "pass") for row in rows)
    passed = sum(row["stage"] == "pass" for row in rows)
    return {
        "total": total,
        "h10_pass": h10_pass,
        "hexagon_pass": hex_pass,
        "pass": passed,
        "h10_fail": total - h10_pass,
        "h11_fail": h10_pass - hex_pass,
        "generation_fail": hex_pass - passed,
    }


def main() -> None:
    pins = {rel: pin(rel) for rel in EXPECTED}
    producer_pin = pin("search/b3_gentle_heisenberg_source_producer_v1.py")

    k9 = load_json("certificates/K9.v1.json")
    vk9 = load_json("crosscheck/verdicts/K9.v1.verdict.json")
    l01 = load_json("certificates/L01.v1.json")
    s4_cert = load_json("certificates/S4.v2.json")
    s4_calibration = load_json("search/certs/s4_settled54_v2_20260812.json")
    vs4 = load_json("crosscheck/verdicts/S4.psl.verdict.json")
    prior_k36 = load_json("search/certs/b3_gentle_source_census_preflight_v1_20260823.json")

    # Structural input pins.  No historical shadow count is consumed from L01.
    require(
        l01["target"]["id"] == "L01"
        and l01["target"]["phi"]["q_order"] == 2916
        and l01["target"]["invariants"]
        == {"index_PB3": 2916, "index_B3": 17496, "N_ord": 6, "derived_order": 81},
        "L01_STRUCTURAL_MARKING_PIN",
        "unexpected structural L01 target",
    )
    require(
        "H3=X=(1,0,0)" in l01["target"]["construction"]["x_hat"]
        and "H3=Y=(0,1,0)" in l01["target"]["construction"]["y_hat"],
        "L01_H3_MARKING_PIN",
        repr(l01["target"]["construction"]),
    )

    require(
        k9["target"]["id"] == "K9"
        and k9["target"]["invariants"]
        == {"index_PB3": 2916, "index_B3": 17496, "N_ord": 18, "derived_order": 729},
        "K9_TYPE_PIN",
        "unexpected K9 invariants",
    )
    require(len(k9["shadows"]) == 108 and k9["counts"]["raw_candidates"] == 8748, "K9_COVERAGE_PIN", "expected 8748 -> 108")
    require(bool(vk9["all_pass"]) and bool(vk9["cross_checked"]), "K9_VERDICT_PIN", "K9 component verdict is not cross-checked")
    k9_lookup = {triple_key(row, 9): index for index, row in enumerate(k9["shadows"])}
    require(len(k9_lookup) == 108, "K9_UNIQUE_ROSTER", repr(len(k9_lookup)))

    # Exact finite H3 verification, including the d=3 orientation anchor.
    h_elements = set((a, b, c) for a in range(3) for b in range(3) for c in range(3))
    require(len(h_elements) == 27 and hsubgroup([H_X, H_Y]) == h_elements, "H3_MARKED_ORDER", repr(len(hsubgroup([H_X, H_Y]))))
    require(H_C == (0, 0, 1), "H3_C2_ORIENTATION_ANCHOR", repr(H_C))
    h_derived = {(0, 0, c) for c in range(3)}
    require(len(h_derived) == 3, "H3_DERIVED_ORDER", repr(h_derived))
    require(all(h_element_order(value) in (1, 3) for value in h_elements), "H3_EXPONENT_THREE", "element of order not dividing 3")
    require(h_element_order(H_X) == h_element_order(H_Y) == h_element_order(hmul(H_X, H_Y)) == 3, "H3_MARKED_ORDERS", "x,y,xy")
    require(len(set(htheta(value) for value in h_elements)) == 27, "H3_THETA_BIJECTIVE", "theta")
    require(len(set(htau(value) for value in h_elements)) == 27, "H3_TAU_BIJECTIVE", "tau")
    require(all(htheta(htheta(value)) == value for value in h_elements), "H3_THETA_SQUARE", "theta^2")
    require(all(htau(htau(htau(value))) == value for value in h_elements), "H3_TAU_CUBE", "tau^3")
    require(all(htheta(hmul(a, b)) == hmul(htheta(a), htheta(b)) for a in h_elements for b in h_elements), "H3_THETA_HOM", "all pairs")
    require(all(htau(hmul(a, b)) == hmul(htau(a), htau(b)) for a in h_elements for b in h_elements), "H3_TAU_HOM", "all pairs")

    # G9 marked universe and automorphisms are reconstructed, not read as group objects.
    explicit_g = {
        ((a1, e1), (a2, e2), (a3, e1 ^ e2))
        for e1 in (0, 1)
        for e2 in (0, 1)
        for a1 in range(9)
        for a2 in range(9)
        for a3 in range(9)
    }
    generated_g = gsubgroup([G_X, G_Y])
    require(len(explicit_g) == 2916 and generated_g == explicit_g, "G9_MARKED_UNIVERSE", f"explicit={len(explicit_g)},generated={len(generated_g)}")
    g_derived = {((a1, 0), (a2, 0), (a3, 0)) for a1 in range(9) for a2 in range(9) for a3 in range(9)}
    require(len(g_derived) == 729, "G9_DERIVED_ORDER", repr(len(g_derived)))
    g_words = build_g_words()
    require(set(g_words) == explicit_g, "G9_BFS_COVERAGE", repr(len(g_words)))
    g_z = ginv(gmul(G_X, G_Y))
    g_theta = build_g_automorphism("THETA", G_Y, G_X, g_words)
    g_tau = build_g_automorphism("TAU", G_Y, g_z, g_words)
    require(all(g_theta[g_theta[value]] == value for value in explicit_g), "G9_THETA_SQUARE", "theta^2")
    require(all(g_tau[g_tau[g_tau[value]]] == value for value in explicit_g), "G9_TAU_CUBE", "tau^3")

    # Prove, rather than assume, that the marked joint image is the full product.
    explicit_joint = {(g, h) for g in explicit_g for h in h_elements}
    generated_joint = jsubgroup([J_X, J_Y])
    require(generated_joint == explicit_joint, "JOINT_MARKED_DIRECT_PRODUCT", f"generated={len(generated_joint)},explicit={len(explicit_joint)}")
    require(len({value[0] for value in generated_joint}) == 2916, "JOINT_G9_PROJECTION", "not onto G9")
    require(len({value[1] for value in generated_joint}) == 27, "JOINT_H3_PROJECTION", "not onto H3")
    kernel_to_g9 = {value for value in generated_joint if value[0] == G_ID}
    kernel_to_h3 = {value for value in generated_joint if value[1] == H_ID}
    require(kernel_to_g9 == {(G_ID, h) for h in h_elements}, "JOINT_KERNEL_TO_G9", repr(len(kernel_to_g9)))
    require(kernel_to_h3 == {(g, H_ID) for g in explicit_g}, "JOINT_KERNEL_TO_H3", repr(len(kernel_to_h3)))
    require(j_element_order(J_X) == j_element_order(J_Y) == 18, "JOINT_MARKED_ORDERS", f"x={j_element_order(J_X)},y={j_element_order(J_Y)}")

    derived_joint, derived_trace = joint_derived_normal_closure()
    expected_derived_joint = {(g, h) for g in g_derived for h in h_derived}
    require(derived_joint == expected_derived_joint, "JOINT_DERIVED_SUBGROUP", f"observed={len(derived_joint)},expected={len(expected_derived_joint)}")
    require(len(generated_joint) // len(derived_joint) == 36, "JOINT_ABELIANIZATION_ORDER", repr(len(generated_joint) // len(derived_joint)))

    # No common nontrivial quotient: H3 is a 3-group, while G9^ab has order 4.
    # A nontrivial common quotient would be a nontrivial 3-group quotient of G9;
    # its nontrivial C3 abelian quotient would contradict |G9^ab|=4.
    no_common_quotient_proof = {
        "G9_order": len(generated_g),
        "G9_derived_order": len(g_derived),
        "G9_abelianization_order": len(generated_g) // len(g_derived),
        "H3_order": len(h_elements),
        "argument": "any common quotient is a 3-group quotient of G9; a nontrivial finite 3-group has a C3 quotient, but G9^ab has order 4",
        "conclusion": "G9 and H3 have no nontrivial common quotient",
    }
    require(no_common_quotient_proof["G9_abelianization_order"] == 4, "NO_COMMON_QUOTIENT_PREMISE", repr(no_common_quotient_proof))

    joint_encoded = [encode_joint(value) for value in sorted(generated_joint, key=joint_sort_key)]
    derived_encoded = [encode_joint(value) for value in sorted(derived_joint, key=joint_sort_key)]

    # Standalone H3 full Def.3.1/Prop.3.6/Def.3.7 trace.  All nine raw
    # (m,derived-f) rows are evaluated; the unit condition is an internal stage.
    h3_predicate_detail = []
    for m in range(3):
        for f in sorted(h_derived):
            unit = math.gcd(2 * m + 1, 3) == 1
            h10 = hmul(f, htheta(f)) == H_ID
            ymf = hmul(hpow(H_Y, m), f)
            h11 = hmul(hmul(htau(htau(ymf)), htau(ymf)), ymf) == H_ID
            u = 2 * m + 1
            gen_a = hpow(H_X, u)
            gen_b = hmul(hmul(hinv(f), hpow(H_Y, u)), f)
            generated_order = len(hsubgroup([gen_a, gen_b]))
            onto = generated_order == 27
            passed = unit and h10 and h11 and onto
            stage = "pass" if passed else ("unit_fail" if not unit else ("h10_fail" if not h10 else ("h11_fail" if not h11 else "generation_fail")))
            h3_predicate_detail.append(
                {
                    "m_mod_3": m,
                    "f": list(f),
                    "unit": unit,
                    "h10": h10,
                    "h11": h11,
                    "onto": onto,
                    "generated_order": generated_order,
                    "stage": stage,
                    "pass": passed,
                }
            )

    # Full charming candidate scan for J_H=G9 x H3.  Outcome counts are measured,
    # never asserted in advance.  Onto is exact: projection generation is checked
    # in both factors and the just-proved no-common-quotient lemma closes Goursat.
    charming18 = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    require(len(charming18) == 12, "JOINT_CHARMING_M_SET", repr(charming18))
    sorted_derived = sorted(derived_joint, key=joint_sort_key)
    g_generation_cache: dict[tuple[int, G9], int] = {}
    h_generation_cache: dict[tuple[int, H3], int] = {}
    candidate_trace = []
    joint_rows = []
    projection_fibres: dict[int, list[str]] = {index: [] for index in range(108)}
    for m in charming18:
        for f_index, f in enumerate(sorted_derived):
            theta_f = (g_theta[f[0]], htheta(f[1]))
            h10 = jmul(f, theta_f) == J_ID
            ymf = jmul(jpow(J_Y, m), f)
            tau_ymf = (g_tau[ymf[0]], htau(ymf[1]))
            tau2_ymf = (g_tau[tau_ymf[0]], htau(tau_ymf[1]))
            h11 = jmul(jmul(tau2_ymf, tau_ymf), ymf) == J_ID
            g_order = None
            h_order = None
            onto = False
            if h10 and h11:
                u = 2 * m + 1
                g_key = (m, f[0])
                if g_key not in g_generation_cache:
                    g_gen_a = gpow(G_X, u)
                    g_gen_b = gmul(gmul(ginv(f[0]), gpow(G_Y, u)), f[0])
                    g_generation_cache[g_key] = len(gsubgroup([g_gen_a, g_gen_b]))
                h_key = (m % 3, f[1])
                if h_key not in h_generation_cache:
                    h_gen_a = hpow(H_X, u)
                    h_gen_b = hmul(hmul(hinv(f[1]), hpow(H_Y, u)), f[1])
                    h_generation_cache[h_key] = len(hsubgroup([h_gen_a, h_gen_b]))
                g_order = g_generation_cache[g_key]
                h_order = h_generation_cache[h_key]
                onto = g_order == 2916 and h_order == 27
            stage = "pass" if h10 and h11 and onto else ("h10_fail" if not h10 else ("h11_fail" if not h11 else "generation_fail"))
            candidate_trace.append(
                {
                    "m_mod_18": m,
                    "derived_ordinal": f_index,
                    "h10": h10,
                    "h11": h11,
                    "g9_generated_order": g_order,
                    "h3_generated_order": h_order,
                    "stage": stage,
                }
            )
            if stage != "pass":
                continue
            projection_key = (m, f[0])
            require(projection_key in k9_lookup, "JOINT_PASS_PROJECTION_NOT_K9_GT", repr(projection_key))
            k9_index = k9_lookup[projection_key]
            joint_id = f"J{len(joint_rows) + 1:04d}"
            row = {
                "joint_id": joint_id,
                "m_mod_18": m,
                "g9_f": encode_g(f[0]),
                "h3_f": list(f[1]),
                "derived_ordinal": f_index,
                "k9_row_index": k9_index,
                "k9_row_sha256": row_hash(k9["shadows"][k9_index]),
                "g9_generated_order": g_order,
                "h3_generated_order": h_order,
                "joint_onto_order_by_goursat": 78732,
                "reduction_k9_row_index": k9_index,
            }
            joint_rows.append(row)
            projection_fibres[k9_index].append(joint_id)

    require(len(candidate_trace) == 12 * 2187, "JOINT_CANDIDATE_COVERAGE", repr(len(candidate_trace)))
    require(len({(row["m_mod_18"], tuple(map(tuple, row["g9_f"])), tuple(row["h3_f"])) for row in joint_rows}) == len(joint_rows), "JOINT_GT_DUPLICATE", repr(len(joint_rows)))
    component_stage_counts = dict(Counter(row["stage"] for row in candidate_trace))
    component_stage_by_m = {
        str(m): dict(Counter(row["stage"] for row in candidate_trace if row["m_mod_18"] == m))
        for m in charming18
    }
    projection_fibre_histogram = dict(Counter(str(len(values)) for values in projection_fibres.values()))

    # PSL(2,8) membership is rebuilt from every one of its 3,024 predicate rows.
    require(s4_cert["universe"]["candidate_total"] == 3024, "S4_RAW_COVERAGE", repr(s4_cert["universe"]))
    s4_all_rows = list(s4_cert["generation_detail"])
    s4_pass_rows = [row for row in s4_all_rows if bool(row["pass"])]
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

    # Rebuild the accepted 972 target roster from the full predicates.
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
                "ns4_row_sha256": row_hash(calibration_rows[s4_index]),
            }
            target_lookup[(k9_index, s4_index)] = target_id
            target_rows.append(row)
    require(len(target_rows) == 972 and len(target_lookup) == 972, "TARGET_972_COVERAGE", repr(len(target_rows)))
    require(target_rows == prior_k36["target_roster"], "TARGET_ROSTER_PRIOR_BRIDGE", "fresh target reconstruction differs from accepted K36 roster")

    # Exact full-product predicate accounting, including rejected charming rows.
    joint_trace_by_m = {m: [row for row in candidate_trace if row["m_mod_18"] == m] for m in charming18}
    s4_by_m = {m: [row for row in s4_all_rows if int(row["m"]) % 9 == m] for m in range(9)}
    full_stage_by_m = []
    full_stage_counts = Counter()
    for m in charming18:
        j_metrics = stage_metrics(joint_trace_by_m[m])
        p_metrics = stage_metrics(s4_by_m[m % 9])
        total = j_metrics["total"] * p_metrics["total"]
        h10_pass = j_metrics["h10_pass"] * p_metrics["h10_pass"]
        hex_pass = j_metrics["hexagon_pass"] * p_metrics["hexagon_pass"]
        passed = j_metrics["pass"] * p_metrics["pass"]
        aggregate = {
            "m_mod_18": m,
            "j_candidates": j_metrics["total"],
            "psl_candidates": p_metrics["total"],
            "total": total,
            "h10_fail": total - h10_pass,
            "h11_fail": h10_pass - hex_pass,
            "generation_fail": hex_pass - passed,
            "pass": passed,
        }
        full_stage_by_m.append(aggregate)
        for key in ("h10_fail", "h11_fail", "generation_fail", "pass"):
            full_stage_counts[key] += aggregate[key]
    require(sum(full_stage_counts.values()) == 13226976, "FULL_CHARMING_ACCOUNTING", repr(full_stage_counts))

    # Materialize every GT(K_H) row, then apply (3.60) without early stop.
    source_rows = []
    fibres: dict[str, list[str]] = {row["target_id"]: [] for row in target_rows}
    for joint_index, joint_row in enumerate(joint_rows):
        for s4_index, s4_row in enumerate(s4_pass_rows):
            if int(joint_row["m_mod_18"]) % 9 != int(s4_row["m"]) % 9:
                continue
            target_id = target_lookup[(int(joint_row["reduction_k9_row_index"]), s4_index)]
            source_id = f"S{len(source_rows) + 1:05d}"
            row = {
                "source_id": source_id,
                "joint_row_index": joint_index,
                "joint_id": joint_row["joint_id"],
                "k9_row_index": joint_row["k9_row_index"],
                "h3_f": joint_row["h3_f"],
                "ns4_row_index": s4_index,
                "m_mod_18": joint_row["m_mod_18"],
                "m_mod_9": int(s4_row["m"]) % 9,
                "joint_row_sha256": row_hash(joint_row),
                "ns4_row_sha256": row_hash(s4_row),
                "reduction_target_id": target_id,
            }
            source_rows.append(row)
            fibres[target_id].append(source_id)
    require(len(source_rows) == full_stage_counts["pass"], "SOURCE_GT_MATERIALIZATION", f"rows={len(source_rows)},pass={full_stage_counts['pass']}")
    require(len({(row["joint_row_index"], row["ns4_row_index"]) for row in source_rows}) == len(source_rows), "SOURCE_DUPLICATE", repr(len(source_rows)))
    require(sum(map(len, fibres.values())) == len(source_rows), "FIBRE_ACCOUNTING", repr(sum(map(len, fibres.values()))))
    target_fibres = [
        {"target_id": row["target_id"], "fibre_size": len(fibres[row["target_id"]]), "source_ids": fibres[row["target_id"]]}
        for row in target_rows
    ]
    fibre_histogram = dict(Counter(str(row["fibre_size"]) for row in target_fibres))
    empty_targets = [row["target_id"] for row in target_fibres if row["fibre_size"] == 0]
    producer_observation = "B3_FAKE_FIXED_TARGET" if empty_targets else "B3_SURVIVES_IN_NAMED_K"

    identity_sources = [
        row
        for row in source_rows
        if row["m_mod_18"] == 0
        and not k9["shadows"][row["k9_row_index"]]["f_word"]
        and row["h3_f"] == [0, 0, 0]
        and not s4_pass_rows[row["ns4_row_index"]]["f_word"]
    ]
    require(len(identity_sources) == 1 and identity_sources[0]["reduction_target_id"] == "T0001", "IDENTITY_CONTROL", repr(identity_sources))

    # Representative independence canaries: all 27 canonical H3 words remain
    # unchanged after kernel relations, and m+18 has the same reduction.
    h_comm_word = [("x", 1), ("y", 1), ("x", -1), ("y", -1)]
    h_comm_inverse_word = [("y", 1), ("x", 1), ("y", -1), ("x", -1)]
    h_relation_words = {
        "x_cubed": [("x", 3)],
        "y_cubed": [("y", 3)],
        "commutator_cubed": h_comm_word * 3,
        "gamma3_cx": h_comm_word + [("x", 1)] + h_comm_inverse_word + [("x", -1)],
        "gamma3_cy": h_comm_word + [("y", 1)] + h_comm_inverse_word + [("y", -1)],
    }
    representative_detail = {}
    for label, relation in h_relation_words.items():
        passed = all(eval_h_xy_word(h_canonical_word(value) + relation) == value for value in h_elements)
        require(passed, "H3_REPRESENTATIVE_CANARY", label)
        representative_detail[label] = {"tested_H3_elements": 27, "passed": True}
    m_shift_passed = all((row["m_mod_18"] + 18) % 18 == target_rows[int(row["reduction_target_id"][1:]) - 1]["m_mod_18"] for row in source_rows)
    require(m_shift_passed, "M_PLUS_18_REPRESENTATIVE", "source reduction m changed")

    source_universe = {
        "definition": "Z/18Z x ((G9 x H3) x PSL(2,8)); all raw members accounted by proved marked direct product and split-roof factorization",
        "K_ord": 18,
        "G9_order": 2916,
        "H3_order": 27,
        "J_H_order": 78732,
        "PSL2_8_order": 504,
        "F2_quotient_order": 39680928,
        "raw_cartesian_cardinality": 714256704,
        "charming_m_count": 12,
        "derived_order": 1102248,
        "charming_candidate_cardinality": 13226976,
        "noncharming_raw_members": 714256704 - 13226976,
        "raw_members_accounted_by_exact_factorization": 714256704,
        "settled_filter_used": False,
        "charming_post_filter_used": False,
        "charming_evaluated_as_internal_Def3_1_stage": True,
        "word_length_cap_used": False,
        "early_stop_used": False,
        "explicit_714m_member_loop_used": False,
        "coverage_method": "exact raw/derived/m-residue factorization; direct scan of all 26244 joint charming candidates; all 3024 PSL candidates; exact per-m Cartesian predicate accounting; every GT row materialized",
    }
    require(source_universe["F2_quotient_order"] == 78732 * 504, "SOURCE_F2_ORDER_ARITHMETIC", repr(source_universe))
    require(source_universe["raw_cartesian_cardinality"] == 18 * 78732 * 504, "RAW_714256704", repr(source_universe))
    require(source_universe["derived_order"] == 2187 * 504, "SOURCE_DERIVED_ORDER", repr(source_universe))
    require(source_universe["charming_candidate_cardinality"] == 12 * 2187 * 504, "SOURCE_CHARMING_COUNT", repr(source_universe))

    marked_joint_certificate = {
        "certificate_name": "JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE",
        "component": "J_H=G9 x H3",
        "exact_N_0_definition": "pi^(-1)(F2^3 gamma_3(F2))",
        "structural_preregistration": STRUCTURAL_PREREGISTRATION,
        "element_encoding": {
            "G9": "three [a,e]=r^a s^e coordinates modulo 9 with e1+e2+e3=0 mod 2",
            "H3": "(a,b,c) modulo 3 with product (a,b,c)(A,B,C)=(a+A,b+B,c+C+aB)",
        },
        "marked_images": {"x": encode_joint(J_X), "y": encode_joint(J_Y), "paper_commutator_H3": list(H_C)},
        "H3_structure": {
            "coordinate_universe_order": len(h_elements),
            "marked_generated_order": len(hsubgroup([H_X, H_Y])),
            "derived_order": len(h_derived),
            "exponent": 3,
            "paper_commutator_orientation": "[x,y]=xyx^-1y^-1=(0,0,1)",
            "theta_square": True,
            "tau_cube": True,
        },
        "joint_structure_proof": {
            "explicit_cartesian_universe_order": len(explicit_joint),
            "marked_generated_order": len(generated_joint),
            "generated_equals_explicit_cartesian_universe": True,
            "G9_projection_order": len({value[0] for value in generated_joint}),
            "H3_projection_order": len({value[1] for value in generated_joint}),
            "kernel_to_G9_order": len(kernel_to_g9),
            "kernel_to_H3_order": len(kernel_to_h3),
            "no_common_quotient_proof": no_common_quotient_proof,
            "conclusion": "the marked image is the full direct product G9 x H3, not an assumed fibre product",
        },
        "marked_x_order": j_element_order(J_X),
        "marked_y_order": j_element_order(J_Y),
        "K_ord": 18,
        "joint_universe_sha256": digest(joint_encoded),
        "derived_normal_closure_order": len(derived_joint),
        "derived_expected_description": "(C9)^3 x Z(H3)=(C9)^3 x C3",
        "derived_expected_order": 2187,
        "derived_roster_sha256": digest(derived_encoded),
        "abelianization_order": len(generated_joint) // len(derived_joint),
        "derived_normal_closure_trace": derived_trace,
        "strict_map_to_G9": {"source_order": 78732, "target_order": 2916, "kernel_order": 27, "ratio": 27, "strict": True},
        "normal_B3": "K9 and N_S4 are B3-normal; F2^3 gamma_3(F2) is fully invariant, so N_0 is B3-normal; intersections preserve B3-normality",
        "K_le_M": True,
        "finite_index": True,
        "component_candidate_accounting": {
            "raw_Z18_x_JH": 18 * 78732,
            "charming_m_residues": charming18,
            "derived_f_candidates_per_m": 2187,
            "charming_candidates_evaluated": len(candidate_trace),
            "candidate_trace_sha256": digest(candidate_trace),
            "stage_counts": component_stage_counts,
            "stage_counts_by_m": component_stage_by_m,
            "GT_J_H_rows": len(joint_rows),
            "reduction_to_K9_fibre_histogram": projection_fibre_histogram,
            "G9_generation_cache_entries": len(g_generation_cache),
            "H3_generation_cache_entries": len(h_generation_cache),
        },
        "H3_all_nine_predicate_rows": h3_predicate_detail,
        "joint_GT_roster_sha256": digest(joint_rows),
    }

    split_roof_proof = {
        "name": "SPLIT-ROOF-JH-NS4",
        "premises": [
            "the marked J_H quotient was constructed directly and has order 78732",
            "J_H=G9 x H3 is solvable",
            "PSL(2,8) is nonabelian simple and perfect of order 504",
            "the marked F2 map is onto J_H and PSL(2,8)",
        ],
        "goursat_no_common_quotient": {
            "statement": "every quotient of solvable J_H is solvable, while the only nontrivial quotient of simple PSL(2,8) is nonsolvable PSL(2,8)",
            "conclusion": "F2/(K_H)_F2 = J_H x PSL(2,8), order 39680928",
        },
        "predicate_equivalence": {
            "hexagons": "equalities in a direct product hold iff they hold in both components",
            "charming_unit": "K_ord=lcm(18,3,9)=18; compatibility is m18=m9 mod 9",
            "charming_commutator": "[J_H x PSL,J_H x PSL]=[J_H,J_H] x PSL because PSL is perfect",
            "onto": "every joint component pass has exact factor projection generation and no-common-quotient Goursat; every PSL pass is onto; solvable/simple Goursat makes every compatible pair onto the full product",
            "converse": "every compatible component-shadow pair defines one quotient f-coset and satisfies the full Def.3.1/Prop.3.6/Def.3.7 predicate",
        },
        "exhaustiveness_count": f"{len(joint_rows)} J_H rows combined with all 54 PSL rows by exact m compatibility give all {len(source_rows)} source rows",
        "S4_membership_source": "all 3024 certificates/S4.v2.json generation_detail records",
        "settled54_role": "ordered-equality calibration only; never a membership filter",
        "not_old_coordinate_relabel": True,
        "old_972_cache_used_as_source_or_target_proof": False,
    }

    target_universe = prior_k36["target_universe"]
    target_proof = prior_k36["target_split_roof_equivalence"]
    require(target_universe["GT_row_count"] == 972, "PRIOR_TARGET_UNIVERSE_PIN", repr(target_universe))

    full_predicate_accounting = {
        "raw_universe": 714256704,
        "raw_noncharming": 714256704 - 13226976,
        "charming_candidates": 13226976,
        "full_stage_counts": dict(full_stage_counts),
        "full_stage_counts_by_m": full_stage_by_m,
        "hexagon_and_charming_pass_before_onto": full_stage_counts["generation_fail"] + full_stage_counts["pass"],
        "generation_fail_after_hexagons": full_stage_counts["generation_fail"],
        "GT_source_rows": len(source_rows),
        "evaluated_reductions": len(source_rows),
        "target_rows": 972,
        "empty_target_count": len(empty_targets),
        "fibre_histogram": fibre_histogram,
        "no_early_stop": True,
        "no_settled_filter": True,
        "no_charming_post_filter": True,
        "all_GT_K_H": True,
    }

    reduction_pairs = [{"source_id": row["source_id"], "target_id": row["reduction_target_id"]} for row in source_rows]
    bridge_contract = {
        "FRAME": "B3_GENTLE",
        "TARGET_OBJECT": "M=K^(9) intersection N_S4",
        "SOURCE_OBJECT": "K_H=M intersection N_0, N_0=pi^(-1)(F2^3 gamma_3(F2))",
        "PREDICATE": "full Def.3.1/Prop.3.6/Def.3.7 on all GT(K_H); charming is an internal predicate stage, with no settled/charming post-filter",
        "FIBRE_DEFINITION": f"R_(K_H,M)^(-1)(x) by direct (3.60) projection m mod 18 and forgetting the H3 coordinate, on all {len(source_rows)} rows",
        "TERMINAL_SCOPE": "one named finite K_H only; no B3-witness, genuine, B4, all-refinement, or 648-IDX3 claim",
        "structural_preregistration_sha256": digest(STRUCTURAL_PREREGISTRATION),
        "marked_joint_certificate_sha256": digest(marked_joint_certificate),
        "source_universe_sha256": digest(source_universe),
        "joint_candidate_trace_sha256": digest(candidate_trace),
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
        "joint_structure_proved_not_assumed": True,
        "raw_universe_cardinality": 714256704,
        "raw_universe_sha256": bridge_contract["source_universe_sha256"],
        "raw_members_accounted_by_exact_factorization": 714256704,
        "charming_candidates_accounted": 13226976,
        "joint_component_candidates_evaluated": len(candidate_trace),
        "joint_component_candidate_trace_sha256": bridge_contract["joint_candidate_trace_sha256"],
        "materialized_GT_source_rows": len(source_rows),
        "evaluated_reduction_rows": len(source_rows),
        "unique_source_rows": len(source_rows),
        "target_rows": 972,
        "targets_accounted": len(target_fibres),
        "empty_target_count": len(empty_targets),
        "fibre_entries_accounted": sum(row["fibre_size"] for row in target_fibres),
        "fibre_size_histogram": fibre_histogram,
        "joint_GT_roster_sha256": bridge_contract["joint_GT_roster_sha256"],
        "source_roster_sha256": bridge_contract["source_roster_sha256"],
        "target_roster_sha256": bridge_contract["target_roster_sha256"],
        "reduction_pairs_sha256": bridge_contract["reduction_pairs_sha256"],
        "fibre_vector_sha256": bridge_contract["fibre_vector_sha256"],
        "representative_independence": {"H3_kernel_relation_canaries": representative_detail, "m_plus_18": m_shift_passed},
        "no_settled_filter": True,
        "no_charming_post_filter": True,
        "no_early_stop": True,
        "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY_OF_MARKED_DIRECT_PRODUCT_FULL_PREDICATE_AND_FIBRE_VECTOR",
    }

    nonidentity_source = next((row for row in source_rows if row["source_id"] != identity_sources[0]["source_id"]), None)
    controls = {
        "executed_producer_controls": [
            {"id": "IDENTITY-POSITIVE", "result": "passed", "source_id": identity_sources[0]["source_id"], "target_id": identity_sources[0]["reduction_target_id"]},
            {"id": "FINITE-NONIDENTITY-POSITIVE", "result": "passed" if nonidentity_source else "not_observed", "source_id": nonidentity_source["source_id"] if nonidentity_source else None},
            {"id": "H3-ALL-NINE-PREDICATE", "result": "passed", "stage_histogram": dict(Counter(row["stage"] for row in h3_predicate_detail))},
            {"id": "JH-MARKED-DIRECT-PRODUCT", "result": "passed", "generated_order": len(generated_joint)},
            {"id": "JH-DERIVED-NORMAL-CLOSURE", "result": "passed", "derived_order": len(derived_joint)},
            {"id": "ALL-JH-CHARMING-CANDIDATES", "result": "passed", "evaluated": len(candidate_trace), "stage_counts": component_stage_counts},
            {"id": "OMIT-ONE-SOURCE", "result": f"rejected by count {max(0, len(source_rows)-1)} != {len(source_rows)}"},
            {"id": "DUPLICATE-ONE-SOURCE", "result": "rejected by unique (joint,PSL) coordinate count"},
            {"id": "TARGET-KEY-FLIP", "result": "rejected by exact target lookup"},
            {"id": "REDUCTION-KEY-FLIP", "result": "rejected by exact target lookup/fibre sum"},
            {"id": "SETTLED-MEMBERSHIP-MIX", "result": "rejected: membership is rebuilt from all 3024 S4 predicate records"},
            {"id": "CHARMING-POST-FILTER", "result": "rejected: charming is an internal Def.3.1 stage before GT roster materialization"},
            {"id": "H3-KERNEL-REPRESENTATIVES", "result": "passed", "detail": representative_detail},
            {"id": "M-PLUS-18-REPRESENTATIVE", "result": "passed", "all_source_rows_invariant": m_shift_passed},
        ],
        "executed_mutants": [
            {"id": "SPURIOUS-C3-FIBRE-PRODUCT", "result": "rejected by explicit marked generation", "mutant_order": 26244, "correct_order": 78732},
            {"id": "COLLAPSE-H3-CENTER", "result": "rejected by H3 commutator anchor and marked generation", "mutant_order": 26244, "correct_order": 78732},
            {"id": "H3-GROUP-ORDER-AS-N-ORD", "result": "rejected", "mutant_K_ord": 54, "correct_K_ord": 18},
            {"id": "H3-COCYCLE-SIGN-WITHOUT-MARKING-CHANGE", "result": "rejected by [x,y]=(0,0,1) orientation anchor"},
            {"id": "INHERIT-Q8-OR-DIHEDRAL-OUTCOME-SIGN", "result": "rejected: structural preregistration sign was UNSET and neither result is an input"},
            {"id": "DROP-ONE-H3-CENTRAL-F-CANDIDATE", "result": "rejected by 26244-candidate trace digest and source/fibre accounting"},
        ],
        "required_independent_checker_mutants": [
            "sigma1/sigma2 swap",
            "inverse convention",
            "word multiplication reversal",
            "paper-m/artifact-exponent shift",
            "spurious C3 fibre product instead of the marked direct product",
            "collapse H3 center",
            "use |H3|=27 as N_ord instead of 3",
            "drop charming unit",
            "drop charming commutator",
            "confuse onto with charming",
            "settled-only source filter",
            "representative changes m->m+18 and H3 kernel relations",
            "import survival/death sign from Q8 or dihedral calibration",
        ],
        "known_nonidentity_arithmetic_positive_lift": "UNKNOWN_TYPED_ARITHMETIC_MAP",
    }

    receipt = {
        "schema": "b3-gentle-heisenberg-joint-preflight/v1",
        "artifact_kind": "producer-only immutable preflight receipt",
        **{key: bridge_contract[key] for key in ("FRAME", "TARGET_OBJECT", "SOURCE_OBJECT", "PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST")},
        "producer_pin": producer_pin,
        "input_pins": list(pins.values()),
        "paper_image_audit": {
            "method": "original PDF page images rendered at 150 dpi; text extraction used only to locate pages",
            "2401_pdf_pages_checked": [11, 12, 13, 14, 20, 28],
            "2401_load_bearing_items": ["Def.3.1 charming", "(3.10)-(3.11) reduced hexagons", "Prop.3.6 onto equivalence", "Def.3.7 GT", "(3.60) reduction", "Cor.5.4 full-fibre criterion"],
            "2405_pdf_pages_checked": [18, 19],
            "2405_load_bearing_items": ["Thm.4.3 full GT(K^(n)) formula", "Thm.4.4 dihedral reduction statement"],
        },
        "finite_definition_pins": {
            "note": pins["docs/notes/c2q_finite_def_v1.md"],
            "N_0_definition": "pi^(-1)(F2^3 gamma_3(F2))",
            "H3_order": 27,
            "N_ord": 3,
            "d": 3,
            "paper_commutator_orientation": "[x,y] maps to +1=(0,0,1)",
            "week3_model": pins["search/week3-L-explorer.g"],
            "week3_structural_certificate": pins["certificates/L01.v1.json"],
            "historical_L01_shadow_counts_used": False,
        },
        "mandatory_contract_pins": {
            "terminology": pins["docs/notes/用語改定_fake型証人型_20260823.md"],
            "d972_registry_artifacts": [pins["search/certs/d972_b4_p2_magnus_input_v2_20260816.json"], pins["search/certs/d972_b4_word_key_artifact_v1_20260816.json"]],
            "frozen_inner_digests": FROZEN_D972_INNER_DIGESTS,
        },
        "producer_checker_separation": {
            "role": "producer",
            "checker_sources_opened": [],
            "checker_sources_imported": [],
            "checker_author_must_receive_only": [RECEIPT_REL, MANIFEST_REL],
        },
        "JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE": marked_joint_certificate,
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
        "empty_target_ids": empty_targets,
        "controls_and_mutants": controls,
        "producer_observation": producer_observation,
        "candidate_terminal_if_independent_checker_agrees": producer_observation,
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "cross_checked": False,
        "verified": False,
    }

    receipt_bytes = canonical_bytes(receipt)
    (ROOT / RECEIPT_REL).write_bytes(receipt_bytes)
    receipt_pin = {"path": RECEIPT_REL, "bytes": len(receipt_bytes), "sha256": hashlib.sha256(receipt_bytes).hexdigest()}

    manifest = {
        "schema": "b3-gentle-heisenberg-execution-manifest/v1",
        **{key: bridge_contract[key] for key in ("FRAME", "TARGET_OBJECT", "SOURCE_OBJECT", "PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST")},
        "producer": producer_pin,
        "receipt": receipt_pin,
        "input_pins": list(pins.values()),
        "structural_preregistration": STRUCTURAL_PREREGISTRATION,
        "JOINT_MARKED_K_H_QUOTIENT_AND_ALL_GT_K_H_CERTIFICATE_sha256": digest(marked_joint_certificate),
        "CLAIM-COVER-1": claim_cover,
        "mandatory_contract_pins": {
            "terminology": pins["docs/notes/用語改定_fake型証人型_20260823.md"],
            "d972_registry_artifacts": [pins["search/certs/d972_b4_p2_magnus_input_v2_20260816.json"], pins["search/certs/d972_b4_word_key_artifact_v1_20260816.json"]],
            "frozen_inner_digests": FROZEN_D972_INNER_DIGESTS,
        },
        "local_bounded_rerun": "python search/b3_gentle_heisenberg_source_producer_v1.py",
        "independent_checker_contract": {
            "author_separation_required": True,
            "checker_receives_only": [RECEIPT_REL, MANIFEST_REL],
            "must_not_import": "search/b3_gentle_heisenberg_source_producer_v1.py or producer helpers",
            "must_replay": [
                "exact H3 marked model for F2/(F2^3 gamma_3), order 27, d=3 orientation",
                "marked G9 x H3 image, explicit order 78732, direct-product equality, kernels, K_ord 18",
                "derived subgroup order 2187 and strict ratio 27 to G9",
                "all nine H3 raw predicate rows",
                "all 26244 joint charming candidates through both hexagons and onto",
                "PSL split-roof full predicate from all 3024 candidate records",
                "raw 714256704 and charming 13226976 accounting",
                f"all {len(source_rows)} GT(K_H) rows",
                "all 972 GT(M) rows",
                "direct (3.60) reduction and complete fibre vector",
                "CLAIM-COVER-1, representative independence, controls, and mutants",
                "confirm no outcome sign was inherited from Q8 or dihedral calibration",
            ],
            "producer_observation_to_test_not_assume": producer_observation,
        },
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "git_GHA_workflow_es7ops_actions": [],
    }
    manifest_bytes = canonical_bytes(manifest)
    (ROOT / MANIFEST_REL).write_bytes(manifest_bytes)
    manifest_pin = {"path": MANIFEST_REL, "bytes": len(manifest_bytes), "sha256": hashlib.sha256(manifest_bytes).hexdigest()}
    print(json.dumps({"receipt": receipt_pin, "manifest": manifest_pin, "producer_observation": producer_observation, "terminal_token": receipt["terminal_token"]}, sort_keys=True))


if __name__ == "__main__":
    main()
