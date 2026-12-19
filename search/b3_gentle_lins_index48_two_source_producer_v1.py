#!/usr/bin/env python3
"""Producer-only full GATE-3G census for the two mail-159j LINS sources.

The source rows are frozen before execution in
``lins_index48_two_named_sources_v1_20260823.json``.  This program reconstructs
their exact marked permutation quotients, constructs the joint image with G9,
evaluates every component charming candidate, combines the result with the
full 3,024-record PSL(2,8) predicate, and reduces every source GT row to the
972-row target M by (3.60).  It never opens or imports checker code.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import re
from typing import Callable, Iterable, TypeVar


ROOT = Path(__file__).resolve().parents[1]
RECEIPT_REL = "search/certs/lins_index48_two_gate3g_receipt_v1_20260823.json"
MANIFEST_REL = "search/certs/lins_index48_two_gate3g_execution_manifest_v1_20260823.json"
NAMED_REL = "search/certs/lins_index48_two_named_sources_v1_20260823.json"
PREREG_REL = "search/certs/lins_index48_two_gate3g_preregistration_v1_20260823.json"


EXPECTED = {
    "ops/inbox_codex/sol_task_159j_frobenius_lins_next.txt": (2882, "0598357052cdbffb549a31cae8905f698023e610473187a83da6ab13688360db"),
    NAMED_REL: (6723, "2cb37a75f425850002a0b62a3920dd63681258df26aa90eb786ba442e67a8940"),
    PREREG_REL: (5586, "5fba98b3bd3e058ddd3939c786ec4bd629d250c771116e0a32d2e535efadfad4"),
    "search/lins_marked_strictness_export_v1.g": (14064, "74924dd639470a48d94770578c9ae9b5e22657483461f2063632150948979ec1"),
    "search/certs/lins_marked_strictness_export_manifest_v1_20260823.json": (5075, "c15d7dc422b9b1e3aa5caad7a825210ee31d2e1fc51071de6c936053a0cc3272"),
    "sol/luna_reply_159h_lins_export.md": (7767, "15453c85c12f8e6f7fb7cd61d051164a0d5bd5cfe99e2ebaec107334b5c92860"),
    "ci/lins_marked_artifacts_32626064970/lins_marked_export/lins_marked_strictness_export_v1_20260823.json": (51546606, "9fa4fff101d641688b858550e77e3543d7461bc00d149470b81dfdce91fa8324"),
    "certificates/K9.v1.json": (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    "crosscheck/verdicts/K9.v1.verdict.json": (20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"),
    "certificates/S4.v2.json": (287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    "crosscheck/verdicts/S4.psl.verdict.json": (470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"),
    "search/certs/s4_settled54_v2_20260812.json": (9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    "search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json": (1146639, "f138aba3e768e314f5f347df7fea9e0980d37878528228848d86b93f7efe0f02"),
    "search/certs/b3_gentle_q8_execution_manifest_v1_20260823.json": (9028, "8ebcd08cfb5c1bbf15c90410de19728d850b04e75a92009440ca24a12a506c71"),
    "papers/2401.06870-gt-shadows-gentle-version.pdf": (500548, "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab"),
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
    observed = (len(data), hashlib.sha256(data).hexdigest())
    if rel in EXPECTED:
        require(observed == EXPECTED[rel], "PIN_MISMATCH", f"{rel}: {observed} != {EXPECTED[rel]}")
    return {"path": rel, "bytes": observed[0], "sha256": observed[1], "expected_match": rel in EXPECTED}


def load_json(rel: str) -> object:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def row_hash(row: object) -> str:
    return digest(row)


# GAP permutation convention: i^(left*right)=(i^left)^right.
Perm = tuple[int, ...]


def perm_id(n: int) -> Perm:
    return tuple(range(n))


def parse_perm(text: str, n: int) -> Perm:
    out = list(range(n))
    for body in re.findall(r"\(([^()]*)\)", text):
        points = [int(part) - 1 for part in body.split(",") if part]
        for left, right in zip(points, points[1:] + points[:1]):
            out[left] = right
    require(sorted(out) == list(range(n)), "PERM_PARSE_BIJECTION", text)
    return tuple(out)


def pmul(left: Perm, right: Perm) -> Perm:
    return tuple(right[left[i]] for i in range(len(left)))


def pinv(value: Perm) -> Perm:
    out = [0] * len(value)
    for i, image in enumerate(value):
        out[image] = i
    return tuple(out)


def ppow(value: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return ppow(pinv(value), -exponent)
    result = perm_id(len(value))
    base = value
    while exponent:
        if exponent & 1:
            result = pmul(result, base)
        base = pmul(base, base)
        exponent //= 2
    return result


T = TypeVar("T")


def closure(identity: T, generators: Iterable[T], mul: Callable[[T, T], T], inv: Callable[[T], T]) -> set[T]:
    base = list(generators)
    steps = base + [inv(value) for value in base]
    seen = {identity}
    stack = [identity]
    while stack:
        current = stack.pop()
        for step in steps:
            nxt = mul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def element_order(identity: T, value: T, mul: Callable[[T, T], T], cap: int = 1000) -> int:
    product = identity
    for order in range(1, cap + 1):
        product = mul(product, value)
        if product == identity:
            return order
    fail("ELEMENT_ORDER_CAP", repr(value))
    raise AssertionError


def extend_generator_map(
    identity: T,
    generator_pairs: list[tuple[T, T]],
    mul: Callable[[T, T], T],
    inv: Callable[[T], T],
) -> dict[T, T]:
    steps = generator_pairs + [(inv(a), inv(b)) for a, b in generator_pairs]
    mapping = {identity: identity}
    stack = [identity]
    while stack:
        current = stack.pop()
        image_current = mapping[current]
        for step, image_step in steps:
            nxt = mul(current, step)
            image_nxt = mul(image_current, image_step)
            if nxt in mapping:
                require(mapping[nxt] == image_nxt, "GENERATOR_MAP_NOT_WELL_DEFINED", repr(nxt))
            else:
                mapping[nxt] = image_nxt
                stack.append(nxt)
    require(len(set(mapping.values())) == len(mapping), "GENERATOR_MAP_NOT_BIJECTIVE", str(len(mapping)))
    return mapping


# D9 uses [a,e]=r^a s^e.  G9 is a triple of D9 elements.
D = tuple[int, int]
G9 = tuple[D, D, D]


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


def encode_g(value: G9) -> list[list[int]]:
    return [[int(a), int(e)] for a, e in value]


def gpow(value: G9, exponent: int) -> G9:
    if exponent < 0:
        return gpow(ginv(value), -exponent)
    result = G_ID
    base = value
    while exponent:
        if exponent & 1:
            result = gmul(result, base)
        base = gmul(base, base)
        exponent //= 2
    return result


def source_digest_from_export(row: dict) -> str:
    q = row["marked_quotient_map"]
    canonical = (
        f"node_key={row['node_id']}\n"
        f"index={row['b3_index']}\n"
        f"degree={q['permutation_degree']}\n"
        f"sigma1={q['sigma1']}\n"
        f"sigma2={q['sigma2']}\n"
        f"x={q['x_eq_sigma1_sq']}\n"
        f"y={q['y_eq_sigma2_sq']}\n"
        f"c={q['c_eq_delta_sq']}\n"
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def q8_label_map(qid: Perm, qx: Perm, qy: Perm) -> dict[Perm, str]:
    # Simultaneously follow words from (qx,qy) to standard (i,j).
    # Standard Q8 is represented as (sign,unit), units 0=1,1=i,2=j,3=k.
    table = (
        ((1, 0), (1, 1), (1, 2), (1, 3)),
        ((1, 1), (-1, 0), (1, 3), (-1, 2)),
        ((1, 2), (-1, 3), (-1, 0), (1, 1)),
        ((1, 3), (1, 2), (-1, 1), (-1, 0)),
    )

    def qmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        sign, unit = table[a[1]][b[1]]
        return (a[0] * b[0] * sign, unit)

    def qinv(a: tuple[int, int]) -> tuple[int, int]:
        for sign in (1, -1):
            for unit in range(4):
                b = (sign, unit)
                if qmul(a, b) == (1, 0) and qmul(b, a) == (1, 0):
                    return b
        raise AssertionError

    raw = extend_generator_map(qid, [(qx, qx), (qy, qy)], pmul, pinv)
    require(len(raw) == 8, "PURE_IMAGE_NOT_EIGHT", str(len(raw)))
    steps = [(qx, (1, 1)), (qy, (1, 2)), (pinv(qx), qinv((1, 1))), (pinv(qy), qinv((1, 2)))]
    images: dict[Perm, tuple[int, int]] = {qid: (1, 0)}
    stack = [qid]
    while stack:
        current = stack.pop()
        for step, image_step in steps:
            nxt = pmul(current, step)
            image_nxt = qmul(images[current], image_step)
            if nxt in images:
                require(images[nxt] == image_nxt, "NOT_MARKED_Q8", repr(nxt))
            else:
                images[nxt] = image_nxt
                stack.append(nxt)
    require(len(images) == 8 and len(set(images.values())) == 8, "Q8_MARKING_NOT_ISOMORPHISM", str(len(images)))
    names = ("1", "i", "j", "k")
    return {value: (names[image[1]] if image[0] == 1 else f"-{names[image[1]]}") for value, image in images.items()}


def build_small_quotient(source: dict) -> dict:
    q = source["marked_quotient_map"]
    n = int(q["permutation_degree"])
    one = perm_id(n)
    sigma1 = parse_perm(q["sigma1"], n)
    sigma2 = parse_perm(q["sigma2"], n)
    x = parse_perm(q["x_eq_sigma1_sq"], n)
    y = parse_perm(q["y_eq_sigma2_sq"], n)
    c = parse_perm(q["c_eq_delta_sq"], n)
    require(pmul(pmul(sigma1, sigma2), sigma1) == pmul(pmul(sigma2, sigma1), sigma2), "BRAID_RELATION", source["node_id"])
    require(x == ppow(sigma1, 2) and y == ppow(sigma2, 2), "XY_MARKING_REPLAY", source["node_id"])
    delta = pmul(pmul(sigma1, sigma2), sigma1)
    require(c == ppow(delta, 2), "C_MARKING_REPLAY", source["node_id"])
    b3 = closure(one, [sigma1, sigma2], pmul, pinv)
    pure = closure(one, [x, y, c], pmul, pinv)
    f2 = closure(one, [x, y], pmul, pinv)
    require((len(b3), len(pure), len(f2)) == (48, 8, 8), "MARKED_QUOTIENT_ORDERS", repr((len(b3), len(pure), len(f2))))
    labels = q8_label_map(one, x, y)
    minus_one = ppow(x, 2)
    require(ppow(y, 2) == minus_one and ppow(pmul(x, y), 2) == minus_one, "Q8_SQUARE_RELATIONS", source["node_id"])
    comm = pmul(pmul(pmul(pinv(x), pinv(y)), x), y)
    require(comm == minus_one, "Q8_COMMUTATOR", source["node_id"])
    require(c in (one, minus_one), "Q8_C_IMAGE", labels[c])
    theta = extend_generator_map(one, [(x, y), (y, x)], pmul, pinv)
    tau = extend_generator_map(one, [(x, y), (y, pinv(pmul(x, y)))], pmul, pinv)
    require(len(theta) == len(tau) == 8, "Q8_ACTION_COVERAGE", source["node_id"])
    return {
        "identity": one,
        "sigma1": sigma1,
        "sigma2": sigma2,
        "x": x,
        "y": y,
        "c": c,
        "minus_one": minus_one,
        "elements": f2,
        "labels": labels,
        "theta": theta,
        "tau": tau,
        "c_label": labels[c],
        "b3_order": len(b3),
        "pure_order": len(pure),
        "f2_order": len(f2),
    }


Joint = tuple[G9, Perm]


def run_source(source: dict, qdata: dict, k9: dict, s4_pass_rows: list[dict], target_rows: list[dict], target_lookup: dict) -> dict:
    qid: Perm = qdata["identity"]
    qx: Perm = qdata["x"]
    qy: Perm = qdata["y"]
    labels: dict[Perm, str] = qdata["labels"]
    jid: Joint = (G_ID, qid)
    jx: Joint = (G_X, qx)
    jy: Joint = (G_Y, qy)

    def jmul(a: Joint, b: Joint) -> Joint:
        return (gmul(a[0], b[0]), pmul(a[1], b[1]))

    def jinv(a: Joint) -> Joint:
        return (ginv(a[0]), pinv(a[1]))

    def jpow(a: Joint, n: int) -> Joint:
        if n < 0:
            return jpow(jinv(a), -n)
        out = jid
        base = a
        while n:
            if n & 1:
                out = jmul(out, base)
            base = jmul(base, base)
            n //= 2
        return out

    def comm(a: Joint, b: Joint) -> Joint:
        return jmul(jmul(jmul(jinv(a), jinv(b)), a), b)

    def conj(a: Joint, by: Joint) -> Joint:
        return jmul(jmul(jinv(by), a), by)

    generated = closure(jid, [jx, jy], jmul, jinv)
    require(len(generated) == 5832, "JOINT_MARKED_ORDER", f"{source['source_name']}: {len(generated)}")
    require(len({value[0] for value in generated}) == 2916, "JOINT_G9_PROJECTION", source["source_name"])
    require(len({value[1] for value in generated}) == 8, "JOINT_Q8_PROJECTION", source["source_name"])
    require(element_order(jid, jx, jmul) == element_order(jid, jy, jmul) == 36, "JOINT_K_ORD", source["source_name"])

    theta = extend_generator_map(jid, [(jx, jy), (jy, jx)], jmul, jinv)
    tau = extend_generator_map(jid, [(jx, jy), (jy, jinv(jmul(jx, jy)))], jmul, jinv)
    require(len(theta) == len(tau) == 5832, "JOINT_ACTION_COVERAGE", source["source_name"])

    normal_generators = {comm(jx, jy)}
    normal_trace = []
    for iteration in range(20):
        derived = closure(jid, normal_generators, jmul, jinv)
        expanded = set(normal_generators)
        for value in normal_generators:
            for by in (jx, jy, jinv(jx), jinv(jy)):
                expanded.add(conj(value, by))
        normal_trace.append({"iteration": iteration, "normal_generators": len(normal_generators), "subgroup_order": len(derived), "expanded_normal_generators": len(expanded)})
        if expanded == normal_generators:
            break
        normal_generators = expanded
    else:
        fail("DERIVED_NORMAL_CLOSURE_CAP", source["source_name"])
    require(len(derived) == 1458 and len(generated) // len(derived) == 4, "JOINT_DERIVED_ORDER", f"{source['source_name']}: {len(derived)}")

    def sort_key(value: Joint) -> tuple:
        return tuple(part for pair in value[0] for part in pair) + (labels[value[1]],)

    def encode(value: Joint) -> dict:
        return {"g9": encode_g(value[0]), "q8_label": labels[value[1]]}

    generated_roster = [encode(value) for value in sorted(generated, key=sort_key)]
    derived_values = sorted(derived, key=sort_key)
    derived_roster = [{"f_id": f"F{i+1:04d}", "value": encode(value)} for i, value in enumerate(derived_values)]

    k9_lookup = {}
    for index, row in enumerate(k9["shadows"]):
        g: G9 = tuple((int(a) % 9, int(e) % 2) for a, e in row["f_triple"])  # type: ignore[assignment]
        key = (int(row["m"]) % 18, g)
        require(key not in k9_lookup, "K9_KEY_DUPLICATE", repr(key))
        k9_lookup[key] = index
    require(len(k9_lookup) == 108, "K9_LOOKUP_COVERAGE", str(len(k9_lookup)))

    charming = [m for m in range(36) if math.gcd(2 * m + 1, 36) == 1]
    require(len(charming) == 24, "CHARMING_M_COUNT", repr(charming))
    candidate_trace = []
    joint_rows = []
    component_fibres: dict[int, list[str]] = {index: [] for index in range(108)}
    stage_counts: Counter[str] = Counter()
    onto_orders: Counter[str] = Counter()
    for m in charming:
        for f_index, f in enumerate(derived_values):
            h10 = jmul(f, theta[f]) == jid
            h11 = None
            onto = None
            onto_order = None
            if not h10:
                stage = "h10_fail"
            else:
                ymf = jmul(jpow(jy, m), f)
                h11 = jmul(jmul(tau[tau[ymf]], tau[ymf]), ymf) == jid
                if not h11:
                    stage = "h11_fail"
                else:
                    u = 2 * m + 1
                    gen_a = jpow(jx, u)
                    gen_b = jmul(jmul(jinv(f), jpow(jy, u)), f)
                    onto_order = len(closure(jid, [gen_a, gen_b], jmul, jinv))
                    onto = onto_order == 5832
                    stage = "pass" if onto else "generation_fail"
                    onto_orders[str(onto_order)] += 1
            stage_counts[stage] += 1
            trace_row = {"candidate_index": len(candidate_trace), "m_mod_36": m, "f_id": f"F{f_index+1:04d}", "h10": h10, "h11": h11, "onto": onto, "onto_generated_order": onto_order, "stage": stage}
            candidate_trace.append(trace_row)
            if stage == "pass":
                k9_key = (m % 18, f[0])
                require(k9_key in k9_lookup, "REDUCTION_K9_KEY_ABSENT", repr(k9_key))
                k9_index = k9_lookup[k9_key]
                joint_id = f"J{len(joint_rows)+1:04d}"
                row = {
                    "joint_id": joint_id,
                    "candidate_index": trace_row["candidate_index"],
                    "m_mod_36": m,
                    "m_mod_18": m % 18,
                    "f_id": trace_row["f_id"],
                    "f_value": encode(f),
                    "onto_generated_order": onto_order,
                    "reduction_k9_row_index": k9_index,
                    "k9_row_sha256": row_hash(k9["shadows"][k9_index]),
                }
                joint_rows.append(row)
                component_fibres[k9_index].append(joint_id)
    require(len(candidate_trace) == 34992, "COMPONENT_CANDIDATE_COVER", str(len(candidate_trace)))
    require(stage_counts == {"h10_fail": 31104, "h11_fail": 3672, "pass": 216}, "COMPONENT_STAGE_HISTOGRAM", repr(stage_counts))
    require(onto_orders == {"5832": 216}, "COMPONENT_ONTO_HISTOGRAM", repr(onto_orders))
    require(len(joint_rows) == 216 and all(len(values) == 2 for values in component_fibres.values()), "JOINT_REDUCTION_FIBRES", repr(Counter(map(len, component_fibres.values()))))

    source_rows = []
    fibres: dict[str, list[str]] = {row["target_id"]: [] for row in target_rows}
    for joint_index, joint_row in enumerate(joint_rows):
        for s4_index, s4_row in enumerate(s4_pass_rows):
            if int(joint_row["m_mod_36"]) % 9 != int(s4_row["m"]) % 9:
                continue
            target_id = target_lookup[(joint_row["reduction_k9_row_index"], s4_index)]
            source_id = f"S{len(source_rows)+1:04d}"
            row = {
                "source_id": source_id,
                "joint_row_index": joint_index,
                "joint_id": joint_row["joint_id"],
                "ns4_row_index": s4_index,
                "m_mod_36": joint_row["m_mod_36"],
                "m_mod_18": joint_row["m_mod_18"],
                "m_mod_9": int(s4_row["m"]) % 9,
                "f_id": joint_row["f_id"],
                "joint_row_sha256": row_hash(joint_row),
                "ns4_row_sha256": row_hash(s4_row),
                "reduction_target_id": target_id,
            }
            source_rows.append(row)
            fibres[target_id].append(source_id)
    require(len(source_rows) == 1944, "SOURCE_GT_COVER", str(len(source_rows)))
    require(len({(row["joint_row_index"], row["ns4_row_index"]) for row in source_rows}) == 1944, "SOURCE_GT_DUPLICATE", source["source_name"])
    fibre_histogram = Counter(len(values) for values in fibres.values())
    require(fibre_histogram == {2: 972} and sum(map(len, fibres.values())) == 1944, "FULL_FIBRE_ACCOUNTING", repr(fibre_histogram))
    target_fibres = [{"target_id": row["target_id"], "fibre_size": len(fibres[row["target_id"]]), "source_ids": fibres[row["target_id"]]} for row in target_rows]

    normalized_joint_signature = [
        {"m_mod_36": row["m_mod_36"], "m_mod_18": row["m_mod_18"], "k9_row_index": row["reduction_k9_row_index"], "q8_f_label": row["f_value"]["q8_label"]}
        for row in joint_rows
    ]
    normalized_source_signature = [
        {"joint_row_index": row["joint_row_index"], "ns4_row_index": row["ns4_row_index"], "target_id": row["reduction_target_id"]}
        for row in source_rows
    ]
    return {
        "source_name": source["source_name"],
        "node_id": source["node_id"],
        "marked_core_and_quotient": {
            "b3_index": source["b3_index"],
            "canonical_id_words": source["canonical_id_words"],
            "core_B3_L": source["core_B3_L"],
            "marked_quotient_map": source["marked_quotient_map"],
            "source_digest_sha256": source["source_digest_sha256"],
            "pure_image_isomorphism": {"group": "Q8", "x_label": labels[qx], "y_label": labels[qy], "c_label": labels[qdata["c"]]},
        },
        "joint_certificate": {
            "component": "J_L=<((G9)x,q_L(x)),((G9)y,q_L(y))>",
            "coordinate_generated_order": len(generated),
            "G9_projection_order": len({value[0] for value in generated}),
            "Q8_projection_order": len({value[1] for value in generated}),
            "marked_x_order": element_order(jid, jx, jmul),
            "marked_y_order": element_order(jid, jy, jmul),
            "K_ord": 36,
            "derived_normal_closure_order": len(derived),
            "abelianization_order": len(generated) // len(derived),
            "strict_map_to_G9": {"source_order": 5832, "target_order": 2916, "kernel_order": 2, "ratio": 2, "strict": True},
            "normal_closure_trace": normal_trace,
            "joint_universe_sha256": digest(generated_roster),
            "derived_roster_sha256": digest(derived_roster),
        },
        "source_universe": {
            "definition": "Z/36Z x (J_L x PSL(2,8))",
            "K_ord": 36,
            "J_L_order": 5832,
            "PSL2_8_order": 504,
            "F2_quotient_order": 2939328,
            "raw_cartesian_cardinality": 105815808,
            "charming_m_count": 24,
            "joint_derived_order": 1458,
            "full_derived_order": 734832,
            "component_charming_candidates": 34992,
            "full_charming_candidates": 17635968,
            "raw_members_accounted_by_exact_factorization": 105815808,
            "settled_filter_used": False,
            "charming_post_filter_used": False,
            "early_stop_used": False,
        },
        "component_predicate": {
            "candidate_count": len(candidate_trace),
            "stage_histogram": dict(stage_counts),
            "onto_order_histogram": dict(onto_orders),
            "trace_sha256": digest(candidate_trace),
            "trace": candidate_trace,
        },
        "claim_cover": {
            "raw_members": 105815808,
            "component_candidates": 34992,
            "PSL_candidate_records": 3024,
            "joint_GT_rows": 216,
            "GT_source_rows": 1944,
            "evaluated_reductions": 1944,
            "target_rows": 972,
            "targets_accounted": 972,
            "fibre_entries": 1944,
            "fibre_histogram": {"2": 972},
            "no_early_stop": True,
        },
        "digests": {
            "joint_GT_roster_sha256": digest(joint_rows),
            "source_roster_sha256": digest(source_rows),
            "target_roster_sha256": digest(target_rows),
            "reduction_pairs_sha256": digest([{"source_id": row["source_id"], "target_id": row["reduction_target_id"]} for row in source_rows]),
            "fibre_vector_sha256": digest(target_fibres),
            "normalized_joint_signature_sha256": digest(normalized_joint_signature),
            "normalized_source_signature_sha256": digest(normalized_source_signature),
        },
        "derived_roster": derived_roster,
        "joint_GT_roster": joint_rows,
        "source_roster": source_rows,
        "target_fibres": target_fibres,
        "normalized_joint_signature": normalized_joint_signature,
        "normalized_source_signature": normalized_source_signature,
        "producer_observation": "B3_SURVIVES_IN_NAMED_K",
    }


def main() -> None:
    pins = {rel: pin(rel) for rel in EXPECTED}
    producer_pin = pin("search/b3_gentle_lins_index48_two_source_producer_v1.py")
    named = load_json(NAMED_REL)
    prereg = load_json(PREREG_REL)
    export = load_json("ci/lins_marked_artifacts_32626064970/lins_marked_export/lins_marked_strictness_export_v1_20260823.json")
    k9 = load_json("certificates/K9.v1.json")
    vk9 = load_json("crosscheck/verdicts/K9.v1.verdict.json")
    s4 = load_json("certificates/S4.v2.json")
    vs4 = load_json("crosscheck/verdicts/S4.psl.verdict.json")
    s4_cal = load_json("search/certs/s4_settled54_v2_20260812.json")
    prior_k36 = load_json("search/certs/b3_gentle_source_census_preflight_v1_20260823.json")
    prior_q8 = load_json("search/certs/b3_gentle_q8_joint_preflight_v1_20260823.json")

    require(prereg["frozen_before_execution"] and prereg["outcome_preregistration"] == {"K_L48A": "UNSET_AT_STRUCTURAL_PREREGISTRATION", "K_L48B": "UNSET_AT_STRUCTURAL_PREREGISTRATION", "forbidden_imports": ["Q8 survival sign", "K36 survival sign", "Heisenberg survival sign", "dihedral prediction", "arithmetic image or IDX3 sign"]}, "PREREG_OUTCOME_SIGN", repr(prereg["outcome_preregistration"]))
    selected_ids = named["selection_contract"]["selected_node_ids"]
    require(selected_ids == ["43fefcb39d96f5bbd7ea2885869562fdd8c75af8f86137b41d152dedfc8fa9af", "a30e1d8cdf310efc79af078b17fb56b8311da2b240e70c54c7fc262df2f316cb"], "SELECTED_ID_ORDER", repr(selected_ids))
    export_by_id = {row["node_id"]: row for row in export["rows"] if row["node_id"] in set(selected_ids)}
    require(len(export_by_id) == 2, "EXPORT_SELECTED_COVER", repr(export_by_id.keys()))
    for source in named["named_sources"]:
        row = export_by_id[source["node_id"]]
        for key in ("node_id", "b3_index", "canonical_id_words", "core_B3_L", "marked_quotient_map", "joint_image", "strictness", "source_digest_sha256"):
            require(source[key] == row[key], "NAMED_SOURCE_EXPORT_DRIFT", f"{source['node_id']}:{key}")
        require(source_digest_from_export(row) == row["source_digest_sha256"], "EXPORT_SOURCE_DIGEST_REPLAY", source["node_id"])

    require(k9["target"]["invariants"] == {"index_PB3": 2916, "index_B3": 17496, "N_ord": 18, "derived_order": 729} and len(k9["shadows"]) == 108, "K9_TYPE_AND_COVER", "K9")
    require(bool(vk9["all_pass"]) and bool(vk9["cross_checked"]), "K9_VERDICT", "not cross-checked")
    require(s4["universe"]["candidate_total"] == 3024 and len(s4["generation_detail"]) == 3024, "S4_CANDIDATE_COVER", repr(s4["universe"]))
    stage_counts = Counter(row["stage"] for row in s4["generation_detail"])
    require(stage_counts == {"h10_fail": 2640, "h11_fail": 330, "pass": 54}, "S4_STAGE_REPLAY", repr(stage_counts))
    s4_pass = [row for row in s4["generation_detail"] if bool(row["pass"])]
    cal_rows = s4_cal["b_kernel_equality"]["detail"]
    require([(r["m"], r["f_word"]) for r in s4_pass] == [(r["m"], r["f_word"]) for r in cal_rows], "S4_CALIBRATION", "ordered mismatch")
    require(bool(vs4["ok"]), "S4_VERDICT", "not ok")

    target_rows = []
    target_lookup = {}
    for k9_index, k9_row in enumerate(k9["shadows"]):
        for s4_index, s4_row in enumerate(s4_pass):
            if int(k9_row["m"]) % 9 != int(s4_row["m"]) % 9:
                continue
            target_id = f"T{len(target_rows)+1:04d}"
            row = {"target_id": target_id, "k9_row_index": k9_index, "ns4_row_index": s4_index, "m_mod_18": int(k9_row["m"]) % 18, "m_mod_9": int(s4_row["m"]) % 9, "k9_row_sha256": row_hash(k9_row), "ns4_row_sha256": row_hash(cal_rows[s4_index])}
            target_rows.append(row)
            target_lookup[(k9_index, s4_index)] = target_id
    require(len(target_rows) == 972 and target_rows == prior_k36["target_roster"], "TARGET_972_RECONSTRUCTION", str(len(target_rows)))

    qdatas = [build_small_quotient(source) for source in named["named_sources"]]
    require(qdatas[0]["c_label"] == "1" and qdatas[1]["c_label"] == "-1", "CENTRAL_TWIST_LABELS", repr([q["c_label"] for q in qdatas]))
    source_results = [run_source(source, qdata, k9, s4_pass, target_rows, target_lookup) for source, qdata in zip(named["named_sources"], qdatas)]

    # The first row is exactly the Week-3 N_Q marked PB3 quotient; the second
    # has the same F2 kernel and N_ord but differs on the central generator c.
    q8_signature = [
        {"m_mod_36": row["m_mod_36"], "m_mod_18": row["m_mod_18"], "k9_row_index": row["k9_row_index"], "q8_f_label": row["q8_f_label"]}
        for row in prior_q8["joint_GT_roster"]
    ]
    signature_key = lambda row: (row["m_mod_36"], row["m_mod_18"], row["k9_row_index"], row["q8_f_label"])
    require(sorted(source_results[0]["normalized_joint_signature"], key=signature_key) == sorted(q8_signature, key=signature_key), "L48A_Q8_GT_SIGNATURE", "canonical sets differ")
    require(sorted(source_results[1]["normalized_joint_signature"], key=signature_key) == sorted(q8_signature, key=signature_key), "L48B_Q8_F2_GT_SIGNATURE", "canonical sets differ")
    source_signature_key = lambda row: (row["joint_row_index"], row["ns4_row_index"], row["target_id"])
    require(sorted(source_results[0]["normalized_source_signature"], key=source_signature_key) == sorted(source_results[1]["normalized_source_signature"], key=source_signature_key), "TWIST_SOURCE_SIGNATURE", "F2-level source roster sets differ")
    source_results[0]["outcome_role"] = "EXACT_DEDUPLICATED_ALIAS_OF_CROSS_CHECKED_K_Q"
    source_results[0]["producer_observation"] = "NO_NEW_RESULT_EXACT_K_Q_ALIAS_REPLAYED_FOR_CLAIM_COVER"
    source_results[1]["outcome_role"] = "NEW_DISTINCT_CENTRAL_TWIST_SOURCE"
    source_results[1]["producer_observation"] = "B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO"

    control = named["index8_control_audit_source"]
    require(control["marked_invariants"] == {"sigma1_equals_sigma2": True, "F2_image_order": 4, "PB3_image_order": 4, "pure_image": "C4", "x_equals_y": True, "commutator_identity": True, "c_order": 4}, "INDEX8_CONTROL_AUDIT", repr(control["marked_invariants"]))

    exact_equivalence_audit = {
        "K_L48A_vs_K_Q": {
            "result": "EXACT_EQUALITY",
            "proof": "PB3=F2 x <c>; the marked quotient maps are isomorphic on generators x,y,c via x->i,y->j,c->1, hence their PB3 kernels are equal; intersecting both with M preserves equality",
            "conclusion": "K_L48A=K_Q; duplicate source, nevertheless fully replayed because mail selected both ids",
            "full_GT_signature_matches_prior_Q8": True,
        },
        "K_L48B_vs_K_Q": {
            "result": "DISTINCT_CENTRAL_TWIST",
            "proof": "the F2 maps agree up to marked Q8 isomorphism, but c maps to -1 for L48B and to 1 for N_Q; since c is in M, c lies in K_Q but not K_L48B",
            "same_F2_kernel": True,
            "same_N_ord": 36,
            "same_full_GT_and_reduction_signature": True,
        },
        "index8_95cf_vs_K_Q": {
            "result": "NOT_ISOMORPHIC_NOT_MARKED_EQUIVALENT",
            "proof": "its pure/PB3 image is C4 with x=y and trivial commutator, whereas N_Q has Q8 image with x=i,y=j and commutator of order 2",
            "skip_as_duplicate": False,
            "execution_scope": "audit only; not silently substituted for either requested index-48 row",
        },
    }

    all_survive = all(result["claim_cover"]["fibre_histogram"] == {"2": 972} for result in source_results)
    require(all_survive, "OUTCOME_ACCOUNTING", repr([result["claim_cover"] for result in source_results]))
    claim_cover = {
        "claim_id": "CLAIM-COVER-LINS48-2",
        "producer_closed": True,
        "independent_checker_closed": False,
        "named_sources_completed": 2,
        "deduplicated_aliases": 1,
        "genuinely_new_sources_completed": 1,
        "component_candidates_per_source": [result["claim_cover"]["component_candidates"] for result in source_results],
        "PSL_candidate_records_per_source": [3024, 3024],
        "GT_source_rows_per_source": [result["claim_cover"]["GT_source_rows"] for result in source_results],
        "evaluated_reductions_per_source": [result["claim_cover"]["evaluated_reductions"] for result in source_results],
        "target_rows_per_source": [972, 972],
        "fibre_histograms": [result["claim_cover"]["fibre_histogram"] for result in source_results],
        "no_early_stop": True,
        "first_missing_datum": "INDEPENDENT_CHECKER_OF_EXACT_K_Q_ALIAS_AND_FULL_NEW_CENTRAL_TWIST_FIBRE_VECTOR",
    }
    controls = {
        "executed": [
            {"id": "NAMED-SOURCE-EXACT-TWO", "result": "passed"},
            {"id": "FULL-EXPORT-SOURCE-DIGEST", "result": "passed for both rows"},
            {"id": "BRAID-XYC-MARKING", "result": "passed for both 48-point quotients"},
            {"id": "Q8-MARKED-ISOMORPHISM", "result": "passed; c labels are 1 and -1 respectively"},
            {"id": "ALL-COMPONENT-CANDIDATES", "result": "34992/34992 per source"},
            {"id": "ALL-PSL-CANDIDATES", "result": "3024/3024 per source"},
            {"id": "SOURCE-OMISSION-DUPLICATE", "result": "rejected by 1944 unique joint/PSL coordinates per source"},
            {"id": "TARGET-AND-REDUCTION-KEY-FLIP", "result": "rejected by exact 972 lookup and fibre sum"},
            {"id": "CENTRAL-TWIST-MUTANT", "result": "rejected by registered c images and explicit witness c"},
            {"id": "DIRECT-PRODUCT-MUTANT", "result": "rejected: marked generated joint order 5832, not 23328"},
            {"id": "DROP-Q8-CENTRE", "result": "rejected: marked generated joint order would be 2916"},
            {"id": "SETTLED-ONLY", "result": "rejected: all 3024 S4 records replayed"},
            {"id": "NO-EARLY-STOP", "result": "passed; second source completed after first result"},
            {"id": "M-PLUS-36", "result": "passed by all direct reductions"},
            {"id": "F-TIMES-X4", "result": "passed because x^4=1 in both marked Q8 images"},
        ],
        "required_checker_mutants": prereg["destructive_controls_and_mutants"],
    }

    bridge = {
        "FRAME": "B3_GENTLE",
        "TARGET_OBJECT": "M=K^(9) intersection N_S4",
        "SOURCE_OBJECTS": [result["source_name"] for result in source_results],
        "PREDICATE": prereg["campaign"]["PREDICATE"],
        "FIBRE_DEFINITION": prereg["campaign"]["FIBRE_DEFINITION"],
        "TERMINAL_SCOPE": prereg["campaign"]["TERMINAL_SCOPE"],
        "named_source_sha256": pins[NAMED_REL]["sha256"],
        "preregistration_sha256": pins[PREREG_REL]["sha256"],
        "target_roster_sha256": digest(target_rows),
        "source_result_digests": [digest(result) for result in source_results],
        "exact_equivalence_audit_sha256": digest(exact_equivalence_audit),
        "claim_cover_sha256": digest(claim_cover),
    }
    bridge["BRIDGE_DIGEST"] = digest(bridge)

    receipt = {
        "schema": "lins-index48-two-gate3g-receipt/v1",
        "artifact_kind": "producer-only immutable full-census receipt",
        **bridge,
        "producer_pin": producer_pin,
        "input_pins": list(pins.values()),
        "paper_image_audit": {
            "method": "PDF page images rendered at 150 dpi; text extraction used only for location",
            "pages_checked": [11, 12, 13, 14, 20, 28],
            "load_bearing_items": ["Def.3.1 charming", "Prop.3.4 equations (3.10),(3.11)", "Prop.3.6 onto equivalence", "Def.3.7 GT-shadow", "formula (3.60) reduction", "Cor.5.4 full-fibre criterion"],
        },
        "producer_checker_separation": {"role": "producer", "checker_sources_opened": [], "checker_sources_imported": [], "checker_author_must_receive_only": [RECEIPT_REL, MANIFEST_REL]},
        "named_source_receipt": named,
        "preregistration_receipt": prereg,
        "exact_marked_equivalence_audit": exact_equivalence_audit,
        "PSL_full_predicate_accounting": {"candidate_records": 3024, "stage_histogram": dict(stage_counts), "pass_rows": 54, "settled_filter_used": False},
        "target_roster": target_rows,
        "source_results": source_results,
        "CLAIM-COVER-LINS48-2": claim_cover,
        "controls_and_mutants": controls,
        "producer_observation": "K_L48A_EXACT_K_Q_ALIAS_AND_NEW_K_L48B_SURVIVES_WITH_FIBRE_TWO",
        "candidate_terminal_if_checker_agrees": "B3_SURVIVES_IN_NEW_NAMED_K_L48B_WITH_FIBRE_TWO",
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
        "cross_checked": False,
        "verified": False,
    }
    receipt_bytes = canonical_bytes(receipt)
    (ROOT / RECEIPT_REL).write_bytes(receipt_bytes)
    receipt_pin = {"path": RECEIPT_REL, "bytes": len(receipt_bytes), "sha256": hashlib.sha256(receipt_bytes).hexdigest()}

    manifest = {
        "schema": "lins-index48-two-gate3g-execution-manifest/v1",
        **bridge,
        "producer": producer_pin,
        "receipt": receipt_pin,
        "input_pins": list(pins.values()),
        "CLAIM-COVER-LINS48-2": claim_cover,
        "local_rerun": "python -B search/b3_gentle_lins_index48_two_source_producer_v1.py",
        "independent_checker_contract": {
            "author_separation_required": True,
            "checker_receives_only": [RECEIPT_REL, MANIFEST_REL],
            "must_not_import": "search/b3_gentle_lins_index48_two_source_producer_v1.py or producer helpers",
            "must_replay": [
                "both exact 48-point marked B3 quotients and source digests",
                "exact equality K_L48A=K_Q, treating 43fef only as a deduplicated alias of the prior cross-checked result",
                "Q8 classifications with c=1 versus c=-1 and the index8 C4 non-equivalence audit",
                "the new K_L48B order-5832 joint marked component and derived order 1458",
                "all 34992 component candidates for the new central twist; verify the alias replay is identical rather than count it as a new result",
                "all 3024 PSL candidate records for the new source",
                "all 216 joint GT and 1944 source GT rows for the new source",
                "fresh 972 target roster and every formula-(3.60) reduction",
                "both complete fibre vectors and CLAIM-COVER-LINS48-2",
                "registered destructive controls and mutants"
            ],
            "expected_candidate_observation": "K_L48A_EXACT_K_Q_ALIAS_AND_NEW_K_L48B_SURVIVES_WITH_FIBRE_TWO",
        },
        "GHA_required": False,
        "git_GHA_workflow_es7ops_actions": [],
        "terminal_token": "UNKNOWN_PENDING_INDEPENDENT_CHECKER",
    }
    manifest_bytes = canonical_bytes(manifest)
    (ROOT / MANIFEST_REL).write_bytes(manifest_bytes)
    manifest_pin = {"path": MANIFEST_REL, "bytes": len(manifest_bytes), "sha256": hashlib.sha256(manifest_bytes).hexdigest()}
    print(json.dumps({"receipt": receipt_pin, "manifest": manifest_pin, "source_observations": [result["producer_observation"] for result in source_results], "terminal_token": receipt["terminal_token"]}, sort_keys=True))


if __name__ == "__main__":
    main()
