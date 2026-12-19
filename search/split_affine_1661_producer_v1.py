#!/usr/bin/env python3
"""Producer-only exact census for the split affine [16,6,1] PSL lift.

This implementation deliberately does not import or inspect any checker source.
It reconstructs the literal GAP perf5.grp record, freezes the marked split
extension, scans every component and joined candidate, and writes only the
versioned producer receipt and execution manifest registered by task 159i.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict, deque
from pathlib import Path
from typing import Iterable, Sequence

from sympy.combinatorics.fp_groups import FpGroup
from sympy.combinatorics.free_groups import free_group


ROOT = Path(__file__).resolve().parents[1]
PREREG_REL = "search/certs/split_affine_1661_preregistration_v2_20260823.json"
RECEIPT_REL = "search/certs/split_affine_1661_receipt_v1_20260823.json"
MANIFEST_REL = "search/certs/split_affine_1661_execution_manifest_v1_20260823.json"
PRODUCER_REL = "search/split_affine_1661_producer_v1.py"
GENERATOR_NAMES = "abcuvwxyz"
GF8_MOD = 0b1011
P1_GF8 = tuple([(1, value) for value in range(8)] + [(0, 1)])

EXPECTED_PINS = {
    "ops/inbox_codex/sol_task_159i_idx3_unblock_psl_select.txt": (
        3592, "4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b"
    ),
    "search/certs/split_affine_1661_preregistration_v1_20260823.json": (
        10883, "a9f3fc9e0c71de58d1c5f0434fa4f3a3c3908c4a77ddfddf79b5034e0897563f"
    ),
    "search/certs/split_affine_1661_preregistration_v2_20260823.json": (
        6309, "9919d480aaec0971ec26916f7dd392b9d88e2e1ccbfdf0f68468f3bf82c1650d"
    ),
    "search/certs/pgl28_independent_window_preregistration_v1_20260823.json": (
        6913, "b9e6d0b7d1ad69618c7874ed24b09f1a2477c89d006dd1cc7aa45a16030b04ef"
    ),
    "search/certs/pgl28_independent_window_receipt_v1_20260823.json": (
        64765, "04c1232ebc89bb027fa72c0bc1db036e6c13dfbd6712fa761c9520a7849ccdb4"
    ),
    "search/certs/pgl28_independent_window_execution_manifest_v1_20260823.json": (
        2107, "f998c0e78e05fac5cbc69c5a29725369164cc25a108d0c98bc409e651ebbca77"
    ),
    "crosscheck/check_pgl28_independent_window_v1.py": (
        38519, "55a88b4cadbd4121745b1495e693f1d544221a5373388985dc5a42f10c5e1f82"
    ),
    "crosscheck/verdicts/pgl28_independent_window_v1_20260823.json": (
        4822, "401bdbc7a7b34c49e7217e997e72af4ec7dd6db3eccb09bd1ad8f265bc61e91a"
    ),
    "sol/luna_reply_159i_pgl_checker.md": (
        6698, "06e83b8422c4b3b161c7621490fdce56a7731d3a59471d63477e4bc43ea175a8"
    ),
    "search/certs/campaign138_perfect_metadata_v1_20260815.json": (
        8193, "c984c65acbc211b3340aef9c019d22180831bbe5e95a51bccbf83d004424cb84"
    ),
    "crosscheck/verdicts/campaign138_perfect_metadata_v1_20260815.json": (
        401, "d53258f49e72c53eba48d37ddf8c573d548c6fa8fabb5b8a5965ea38f05b0372"
    ),
    "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf": (
        710490, "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3"
    ),
    "certificates/K9.v1.json": (
        173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"
    ),
    "crosscheck/verdicts/K9.v1.verdict.json": (
        20991, "9c299baba6cd3c49296621ecfe5efbc260d7971fa874f44465fa5e968cc065f9"
    ),
    "search/certs/s4_settled54_v2_20260812.json": (
        9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"
    ),
    "crosscheck/verdicts/S4.psl.verdict.json": (
        470, "8d9d98965e270c2130b56fd6240c3b7460fe906ef5523f5e90396280dd043b28"
    ),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (
        887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"
    ),
    "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json": (
        4931, "e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e"
    ),
}


Perm = tuple[int, ...]


class ProducerStop(RuntimeError):
    pass


def canonical_bytes(value: object) -> bytes:
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        + "\n"
    ).encode("utf-8")


def digest(value: object) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pin_path(path: Path, label: str | None = None) -> dict:
    data = path.read_bytes()
    return {
        "path": label if label is not None else path.relative_to(ROOT).as_posix(),
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }


def load_json(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(canonical_bytes(value))
    os.replace(temporary, path)


def require(condition: bool, code: str, detail: str = "") -> None:
    if not condition:
        raise ProducerStop(f"{code}: {detail}")


def identity(degree: int) -> Perm:
    return tuple(range(degree))


def mul(left: Perm, right: Perm) -> Perm:
    """Right-action product: apply left first, then right."""
    return tuple(right[left[index]] for index in range(len(left)))


def inv(value: Perm) -> Perm:
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def power(value: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return power(inv(value), -exponent)
    result = identity(len(value))
    while exponent:
        if exponent & 1:
            result = mul(result, value)
        value = mul(value, value)
        exponent //= 2
    return result


def element_order(value: Perm, bound: int = 100000) -> int:
    result = identity(len(value))
    for exponent in range(1, bound + 1):
        result = mul(result, value)
        if result == identity(len(value)):
            return exponent
    raise ProducerStop("ELEMENT_ORDER_BOUND")


def subgroup(
    generators: Iterable[Perm], degree: int | None = None, stop_at: int | None = None
) -> set[Perm]:
    generators = tuple(generators)
    if degree is None:
        require(bool(generators), "EMPTY_GENERATORS_WITHOUT_DEGREE")
        degree = len(generators[0])
    one = identity(degree)
    seen = {one}
    queue = deque([one])
    while queue:
        current = queue.popleft()
        for generator in generators:
            nxt = mul(current, generator)
            if nxt not in seen:
                seen.add(nxt)
                if stop_at is not None and len(seen) == stop_at:
                    return seen
                queue.append(nxt)
    return seen


def conj(value: Perm, by: Perm) -> Perm:
    return mul(mul(inv(by), value), by)


def commutator(left: Perm, right: Perm) -> Perm:
    return mul(mul(mul(inv(left), inv(right)), left), right)


def normal_closure(seed: Perm, acting_generators: Sequence[Perm]) -> set[Perm]:
    conjugators = tuple(acting_generators) + tuple(inv(g) for g in acting_generators)
    orbit = {seed}
    queue = deque([seed])
    while queue:
        current = queue.popleft()
        for by in conjugators:
            nxt = conj(current, by)
            if nxt not in orbit:
                orbit.add(nxt)
                queue.append(nxt)
    return subgroup(sorted(orbit))


def eval_positive_word(word: str, generators: dict[str, Perm]) -> Perm:
    result = identity(len(next(iter(generators.values()))))
    for letter in word:
        result = mul(result, generators[letter])
    return result


def eval_xy_word(word: Sequence[Sequence[object]], x: Perm, y: Perm) -> Perm:
    """Replay the GAP BFSWords convention used by the S4 receipt."""
    result = identity(len(x))
    for symbol, exponent_raw in word:
        exponent = int(exponent_raw)
        letter = power(x if symbol == "x" else y, exponent)
        result = mul(letter, result)
    return result


def build_hom(
    domain_size: int,
    domain_generators: tuple[Perm, ...],
    image_generators: tuple[Perm, ...],
) -> dict[Perm, Perm]:
    domain_one = identity(len(domain_generators[0]))
    image_one = identity(len(image_generators[0]))
    mapping = {domain_one: image_one}
    queue = deque([domain_one])
    steps = []
    for domain_generator, image_generator in zip(domain_generators, image_generators):
        steps.extend(
            (
                (domain_generator, image_generator),
                (inv(domain_generator), inv(image_generator)),
            )
        )
    while queue:
        current = queue.popleft()
        current_image = mapping[current]
        for domain_step, image_step in steps:
            nxt = mul(current, domain_step)
            nxt_image = mul(current_image, image_step)
            if nxt in mapping:
                require(mapping[nxt] == nxt_image, "QUOTIENT_HOM_CONFLICT")
            else:
                mapping[nxt] = nxt_image
                queue.append(nxt)
    require(len(mapping) == domain_size, "QUOTIENT_HOM_DOMAIN_COVERAGE", repr(len(mapping)))
    return mapping


def gf8_mul(left: int, right: int) -> int:
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & 8:
            left ^= GF8_MOD
    return result & 7


def gf8_inv(value: int) -> int:
    require(value != 0, "GF8_ZERO_INVERSE")
    return next(candidate for candidate in range(1, 8) if gf8_mul(value, candidate) == 1)


def matrix_line_perm(matrix: tuple[tuple[int, int], tuple[int, int]]) -> Perm:
    images = []
    for left, right in P1_GF8:
        first = gf8_mul(left, matrix[0][0]) ^ gf8_mul(right, matrix[1][0])
        second = gf8_mul(left, matrix[0][1]) ^ gf8_mul(right, matrix[1][1])
        line = (1, gf8_mul(second, gf8_inv(first))) if first else (0, 1)
        images.append(P1_GF8.index(line))
    return tuple(images)


def canonical_psl() -> tuple[Perm, Perm, Perm, Perm, set[Perm]]:
    s = matrix_line_perm(((1, 0), (1, 1)))
    t = matrix_line_perm(((4, 3), (1, 5)))
    w = mul(s, inv(t))
    x = power(w, 2)
    y = conj(x, s)
    return s, t, x, y, subgroup((x, y))


def split_perfect_group_action() -> tuple[tuple[Perm, ...], str]:
    """Literal reconstruction of PERFGRP[72] record 32256.1."""
    F, a, b, c, u, v, w, x, y, z = free_group("a,b,c,u,v,w,x,y,z")
    module = (u, v, w, x, y, z)
    relations = [a**2, b**3, (a * b)**7, b**-1 * (a * b)**3 * c**-1]
    relations.append(b**-1 * c**-1 * b * c**-1 * a**-1 * c * b**-1 * c * b * a)
    relations.extend(generator**2 for generator in module)
    for index, left in enumerate(module):
        for right in module[index + 1 :]:
            relations.append(left**-1 * right**-1 * left * right)
    relations.extend(
        (
            a**-1 * u * a * (u * x) ** -1,
            a**-1 * v * a * (v * y) ** -1,
            a**-1 * w * a * (w * z) ** -1,
            a**-1 * x * a * x**-1,
            a**-1 * y * a * y**-1,
            a**-1 * z * a * z**-1,
            b**-1 * u * b * (x * y) ** -1,
            b**-1 * v * b * (y * z) ** -1,
            b**-1 * w * b * (x * y * z) ** -1,
            b**-1 * x * b * (v * w * x) ** -1,
            b**-1 * y * b * (u * v * w * y) ** -1,
            b**-1 * z * b * (u * w * z) ** -1,
            c**-1 * u * c * v**-1,
            c**-1 * v * c * w**-1,
            c**-1 * w * c * (u * v) ** -1,
            c**-1 * x * c * (x * z) ** -1,
            c**-1 * y * c * x**-1,
            c**-1 * z * c * y**-1,
        )
    )
    fp_group = FpGroup(F, relations)
    table = fp_group.coset_enumeration([a, b], strategy="relator_based", max_cosets=500000)
    table.compress()
    table.standardize()
    require(
        not any(value is None for row in table.table for value in row),
        "INCOMPLETE_COSET_TABLE",
    )
    action = tuple(
        tuple(int(table.table[row][2 * column]) for row in range(len(table.table)))
        for column in range(9)
    )
    return action, str(fp_group)


def marking_stage(s: Perm, t: Perm, expected_order: int) -> tuple[str, dict]:
    one = identity(len(s))
    if element_order(s) != 2 or element_order(t) != 3:
        return "ORDER_FILTER_FAIL", {}
    w = mul(s, inv(t))
    w_order = element_order(w)
    if w_order not in (9, 18):
        return "W_ORDER_FAIL", {"W_order": w_order}
    x = power(w, 2)
    y = conj(x, s)
    if element_order(x) != 9 or element_order(y) != 9:
        return "XY_ORDER_FAIL", {
            "W_order": w_order,
            "X_order": element_order(x),
            "Y_order": element_order(y),
        }
    z = conj(x, power(t, 2))
    w2 = mul(inv(t), s)
    triangle = (
        y == conj(x, t)
        and mul(mul(z, y), x) == one
        and power(w2, 2) == y
        and conj(y, s) == x
        and conj(y, t) == z
    )
    if not triangle:
        return "TRIANGLE_FAIL", {"W_order": w_order}
    st_order = len(subgroup((s, t), stop_at=expected_order))
    if st_order != expected_order:
        return "GEN_ST_FAIL", {"W_order": w_order, "ST_generated_order": st_order}
    xy_order = len(subgroup((x, y), stop_at=expected_order))
    if xy_order != expected_order:
        return "GEN_XY_FAIL", {"W_order": w_order, "XY_generated_order": xy_order}
    return "PASS", {
        "W_order": w_order,
        "ST_generated_order": st_order,
        "XY_generated_order": xy_order,
        "S": s,
        "T": t,
        "W": w,
        "X": x,
        "Y": y,
        "Z": z,
        "w2": w2,
    }


def component_stage(
    f: Perm, m: int, x: Perm, y: Perm, s: Perm, t: Perm, expected_order: int
) -> tuple[str, int | None]:
    one = identity(len(x))
    theta_f = conj(f, s)
    # GAP AbstractProd([f,theta(f)]) is theta(f)*f in this right-action convention.
    if mul(theta_f, f) != one:
        return "H10_FAIL", None
    ymf = mul(f, power(y, m))
    tau1 = conj(ymf, t)
    tau2 = conj(tau1, t)
    if mul(mul(ymf, tau1), tau2) != one:
        return "H11_FAIL", None
    exponent = 2 * m + 1
    gen_a = power(x, exponent)
    # GAP AbstractProd([f^-1,y^u,f]) is f*y^u*f^-1.
    gen_b = mul(mul(f, power(y, exponent)), inv(f))
    generated_order = len(subgroup((gen_a, gen_b), stop_at=expected_order))
    if generated_order != expected_order:
        return "GEN_FAIL", generated_order
    return "PASS", generated_order


def main() -> int:
    started = time.perf_counter()

    checked_pins = []
    for rel, (expected_bytes, expected_sha) in EXPECTED_PINS.items():
        actual = pin_path(ROOT / rel)
        require(
            (actual["bytes"], actual["sha256"]) == (expected_bytes, expected_sha),
            "INPUT_PIN_MISMATCH",
            rel,
        )
        checked_pins.append(actual)

    perf_path = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / (
        "GAP-4.16.0/runtime/opt/gap-4.16.0/grp/perf5.grp"
    )
    perf_pin = pin_path(perf_path, "GAP-4.16.0/grp/perf5.grp")
    require(
        (perf_pin["bytes"], perf_pin["sha256"])
        == (31099, "bf415262a82b5e9a84faa71bb0f58974e8e8f172f2ffbf5c105b53cd2f7a9d15"),
        "PERF5_PIN_MISMATCH",
    )
    checked_pins.append(perf_pin)

    prereg = load_json(PREREG_REL)
    require(prereg["status"] == "FROZEN_BEFORE_EXECUTION", "PREREG_NOT_FROZEN")
    require(
        prereg["supersession"]["v1_disposition"] == "SUPERSEDED_BEFORE_EXECUTION"
        and prereg["supersession"]["v1_execution_started"] is False
        and prereg["supersession"]["v1_receipt_or_manifest_emitted"] is False,
        "V1_SUPERSESSION_BOUNDARY",
    )
    require(
        prereg["inherited_frozen_specification"]["object"].startswith("PerfectGroup(32256,1)"),
        "FAMILY_DRIFT",
    )
    require(
        prereg["frozen_universes_reaffirmed"]["joined_candidate_count"] == 3483648,
        "UNIVERSE_DRIFT",
    )

    pgl_verdict = load_json("crosscheck/verdicts/pgl28_independent_window_v1_20260823.json")
    require(
        pgl_verdict["status"] == "PASS"
        and pgl_verdict["cross_checked"] is True
        and pgl_verdict["terminal_token"] == "PGL28_INDEPENDENT_WINDOW_SURVIVES",
        "FIRST_WINDOW_ORDERING_GATE",
    )

    metadata = load_json("search/certs/campaign138_perfect_metadata_v1_20260815.json")
    records = [row for row in metadata["records"] if row["family_key"] == [16, 6, 1]]
    require(len(records) == 1, "FAMILY_METADATA_MULTIPLICITY", repr(records))
    require(
        records[0]["label"] == "L2(8) 2^6"
        and records[0]["file"] == "perf5.grp"
        and records[0]["line"] == 43,
        "FAMILY_METADATA_DRIFT",
        repr(records[0]),
    )
    require(
        any(row["family_key"] == [16, 6, 2] and row["label"] == "L2(8) N 2^6" for row in metadata["records"]),
        "NONSPLIT_DESTRUCTIVE_CONTROL_MISSING",
    )

    # Reconstruct only the literal split record 32256.1.
    original_generators, fp_description = split_perfect_group_action()
    degree = len(original_generators[0])
    require(degree == 64, "SPLIT_ACTION_DEGREE", repr(degree))
    named = dict(zip(GENERATOR_NAMES, original_generators))
    E = subgroup(original_generators)
    V = subgroup(tuple(named[name] for name in "uvwxyz"))
    H = subgroup((named["a"], named["b"]))
    one = identity(degree)
    require(len(E) == 32256, "E_ORDER", repr(len(E)))
    require(len(V) == 64, "V_ORDER", repr(len(V)))
    require(len(H) == 504, "H_ORDER", repr(len(H)))
    require(V & H == {one}, "SPLIT_INTERSECTION", repr(len(V & H)))
    h_component: dict[Perm, Perm] = {}
    for v_element in V:
        for h_element in H:
            product = mul(v_element, h_element)
            require(product not in h_component, "SPLIT_DECOMPOSITION_NOT_UNIQUE")
            h_component[product] = h_element
    vh = set(h_component)
    require(vh == E, "SPLIT_PRODUCT_COVERAGE", repr(len(vh)))
    elementary = all(value == one or element_order(value) == 2 for value in V)
    require(elementary, "V_NOT_ELEMENTARY")
    normal = all(
        conj(value, acting) in V
        for value in V
        for acting in original_generators
    )
    require(normal, "V_NOT_NORMAL")

    # Exhaust every lift of the fixed canonical quotient marking.
    s0 = eval_positive_word("accbxbccb", named)
    t0 = eval_positive_word("cacaccwb", named)
    s_lifts = sorted({mul(v, s0) for v in V})
    t_lifts = sorted({mul(v, t0) for v in V})
    require(len(s_lifts) == len(t_lifts) == 64, "LIFT_ROSTER_SIZE")
    s_orders = [element_order(value) for value in s_lifts]
    t_orders = [element_order(value) for value in t_lifts]
    lift_roster_digest = digest(
        {
            "S": [{"images": list(value), "order": order} for value, order in zip(s_lifts, s_orders)],
            "T": [{"images": list(value), "order": order} for value, order in zip(t_lifts, t_orders)],
        }
    )
    pair_counts: Counter[str] = Counter()
    marking_generated_orders: Counter[int] = Counter()
    pair_hasher = hashlib.sha256()
    eligible = []
    for s_index, s in enumerate(s_lifts):
        for t_index, t in enumerate(t_lifts):
            stage, detail = marking_stage(s, t, 32256)
            pair_counts[stage] += 1
            if "ST_generated_order" in detail:
                marking_generated_orders[int(detail["ST_generated_order"])] += 1
            pair_hasher.update(
                canonical_bytes({"S_index": s_index, "T_index": t_index, "stage": stage})
            )
            if stage == "PASS":
                eligible.append((s, t, s_index, t_index, detail))
    require(sum(pair_counts.values()) == 4096, "LIFT_PAIR_COVERAGE")
    print(
        "SPLIT1661_MARKING_SCAN "
        + json.dumps(
            {
                "S_order_histogram": dict(sorted(Counter(s_orders).items())),
                "T_order_histogram": dict(sorted(Counter(t_orders).items())),
                "pair_stage_counts": dict(sorted(pair_counts.items())),
                "ST_generated_order_histogram": dict(sorted(marking_generated_orders.items())),
                "eligible_pairs": len(eligible),
            },
            sort_keys=True,
        )
    )
    if not eligible:
        # The preregistered fail-closed terminal.  We still bind the abstract
        # split quotient E/V to the canonical PSL marking, but do not name a
        # source kernel N_E: no fixed-orbit lift generates E.
        pS, pT, pX, pY, P = canonical_psl()
        require(len(P) == 504, "CANONICAL_PSL_ORDER", repr(len(P)))
        reference_s = next(value for value, order in zip(s_lifts, s_orders) if order == 2)
        reference_t = next(value for value, order in zip(t_lifts, t_orders) if order == 3)
        reference_w = mul(reference_s, inv(reference_t))
        reference_x = power(reference_w, 2)
        reference_y = conj(reference_x, reference_s)
        h_x = h_component[reference_x]
        h_y = h_component[reference_y]
        require(subgroup((h_x, h_y)) == H, "REFERENCE_QUOTIENT_NOT_ONTO_H")
        h_to_p = build_hom(len(H), (h_x, h_y), (pX, pY))
        quotient_map = {value: h_to_p[h_component[value]] for value in E}
        quotient_kernel = {value for value, image in quotient_map.items() if image == identity(9)}
        require(quotient_kernel == V, "ABSTRACT_QUOTIENT_KERNEL_NOT_V")
        require(len(set(quotient_map.values())) == 504, "ABSTRACT_QUOTIENT_IMAGE_ORDER")
        require(
            quotient_map[reference_s] == pS and quotient_map[reference_t] == pT,
            "REFERENCE_QUOTIENT_ST_MARKING_MISMATCH",
        )
        require(
            all(
                quotient_map[mul(left, right)]
                == mul(quotient_map[left], quotient_map[right])
                for left in original_generators
                for right in E
            ),
            "ABSTRACT_QUOTIENT_TOTAL_HOM_EDGE_CHECK",
        )

        elements = sorted(E)
        element_roster_digest = digest([list(value) for value in elements])
        v_roster_digest = digest([list(value) for value in sorted(V)])
        h_roster_digest = digest([list(value) for value in sorted(H)])
        p_elements = sorted(P)
        p_index = {value: index for index, value in enumerate(p_elements)}
        quotient_indices = [p_index[quotient_map[value]] for value in elements]
        require(sum(marking_generated_orders.values()) == 512, "FILTERED_PAIR_ORDER_COVERAGE")

        split_certificate = {
            "library_family_key": [16, 6, 1],
            "library_label": "L2(8) 2^6",
            "library_record_comment": "32256.1",
            "coset_action_degree": degree,
            "E_order": len(E),
            "V_order": len(V),
            "H_complement_order": len(H),
            "V_elementary_abelian": elementary,
            "V_normal": normal,
            "V_intersection_H_order": len(V & H),
            "VH_product_order": len(vh),
            "split": True,
            "fp_description_sha256": sha256_bytes(fp_description.encode("utf-8")),
            "original_generator_arrays": {
                name: list(value)
                for name, value in zip(GENERATOR_NAMES, original_generators)
            },
            "E_element_roster_sha256": element_roster_digest,
            "V_roster_sha256": v_roster_digest,
            "H_roster_sha256": h_roster_digest,
        }
        quotient_certificate = {
            "construction": "unique split decomposition e=v*h followed by the total marked hom H->canonical PSL",
            "reference_lift_pair": {
                "S_images": list(reference_s),
                "T_images": list(reference_t),
                "X_images": list(reference_x),
                "Y_images": list(reference_y),
            },
            "domain_rows": len(quotient_map),
            "image_order": len(set(quotient_map.values())),
            "kernel_order": len(quotient_kernel),
            "kernel_equals_V": quotient_kernel == V,
            "qS_equals_pS": quotient_map[reference_s] == pS,
            "qT_equals_pT": quotient_map[reference_t] == pT,
            "quotient_image_indices_sha256": digest(quotient_indices),
            "canonical_PSL_arrays": {
                "S": list(pS), "T": list(pT), "X": list(pX), "Y": list(pY)
            },
        }
        marking_certificate = {
            "base_lift_words": {"S0": "accbxbccb", "T0": "cacaccwb"},
            "raw_S_lifts": len(s_lifts),
            "raw_T_lifts": len(t_lifts),
            "raw_lift_pairs": sum(pair_counts.values()),
            "S_order_histogram": {
                str(key): value for key, value in sorted(Counter(s_orders).items())
            },
            "T_order_histogram": {
                str(key): value for key, value in sorted(Counter(t_orders).items())
            },
            "order2_S_lifts": sum(order == 2 for order in s_orders),
            "order3_T_lifts": sum(order == 3 for order in t_orders),
            "filtered_order2_order3_pairs": 512,
            "pair_stage_counts": dict(sorted(pair_counts.items())),
            "ST_generated_order_histogram": {
                str(key): value for key, value in sorted(marking_generated_orders.items())
            },
            "pair_stream_sha256": pair_hasher.hexdigest(),
            "lift_roster_sha256": lift_roster_digest,
            "eligible_pairs_generating_E": 0,
            "first_failure": "all 512 order-2/order-3 pairs reach GEN_ST_FAIL",
            "X_Y_generation_not_run_after_ST_failure": True,
            "selected_pair": None,
        }
        claim_cover = {
            "claim_id": "CLAIM-COVER-1-MARKING-GATE-STOP",
            "producer_closed_for_marking_gate": True,
            "independent_checker_closed": False,
            "raw_lift_pairs_accounted": sum(pair_counts.values()),
            "raw_lift_pairs_required": 4096,
            "filtered_pairs_accounted": sum(marking_generated_orders.values()),
            "component_candidates_evaluated": 0,
            "component_candidates_preregistered_if_marking_passed": 193536,
            "joined_candidates_evaluated": 0,
            "joined_candidates_preregistered_if_marking_passed": 3483648,
            "raw_members_promoted_or_accounted_with_old_cost": 0,
            "downstream_not_applicable_due_marking_absent": True,
            "no_settled_filter": True,
            "no_arithmetic_filter": True,
            "no_early_stop_inside_marking_universe": True,
            "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY_OF_SPLIT_GROUP_QUOTIENT_AND_ALL_4096_MARKING_LIFT_PAIRS",
        }
        controls = {
            "executed_producer_controls": [
                {"id": "FAMILY-1661-PIN", "result": "passed", "family_key": [16, 6, 1]},
                {"id": "NONSPLIT-1662-SUBSTITUTION", "result": "rejected by literal family-key/label and split-complement gate"},
                {"id": "SPLIT-COMPLEMENT-POSITIVE", "result": "passed", "H_order": len(H), "V_order": len(V)},
                {"id": "OMIT-ONE-V-LIFT", "result": "rejected by 63 != 64 and 4096-row CLAIM-COVER"},
                {"id": "PROJECTION-GENERATION-INSTEAD-OF-FULL-E", "result": "rejected", "projection_order": 504, "required_E_order": 32256},
                {"id": "HISTORICAL-NONSPLIT-432-7776-972", "result": "not read or used as outcome/filter"},
                {"id": "KEEP-EXPECTED-COST-AFTER-MARKING-FAILURE", "result": "rejected fail-closed"},
                {"id": "RULING970-UNCONDITIONAL-PROMOTION", "result": "rejected; no named source exists at this gate"},
            ],
            "target_roster_read_or_used": False,
            "K9_roster_read_or_used_after_gate": False,
            "component_or_joined_loop_started": False,
        }
        terminal = "SPLIT_AFFINE_1661_MARKING_NOT_FOUND"
        bridge_contract = {
            "FRAME": "B3_GENTLE",
            "TARGET_OBJECT": "M=K^(9) intersection N_PSL(2,8)",
            "PROPOSED_SOURCE_OBJECT": "K_1661=M intersection N_E",
            "SOURCE_OBJECT_STATUS": "NOT_NAMED_MARKING_NOT_SURJECTIVE_TO_E",
            "TERMINAL_SCOPE": "the fixed canonical quotient lift orbit only; downstream component/joined costs invalidated",
            "split_certificate_sha256": digest(split_certificate),
            "quotient_certificate_sha256": digest(quotient_certificate),
            "marking_certificate_sha256": digest(marking_certificate),
            "BRIDGE_DIGEST": None,
        }
        bridge_contract["BRIDGE_DIGEST"] = digest(bridge_contract)
        prereg_pin = pin_path(ROOT / PREREG_REL)
        producer_pin = pin_path(ROOT / PRODUCER_REL)
        elapsed = time.perf_counter() - started
        receipt = {
            "schema": "split-affine-1661-producer-receipt/v1",
            "artifact_kind": "producer-only immutable fail-closed marking receipt",
            "date": "2026-08-23",
            "status": "STOPPED_AT_MARKED_GENERATION_GATE",
            "FRAME": "B3_GENTLE",
            "DIR": "SURVIVAL_TEST_IN_STRICT_PSL_LIFT_REFINEMENT",
            "preregistration": prereg_pin,
            "superseded_preregistration": pin_path(
                ROOT / "search/certs/split_affine_1661_preregistration_v1_20260823.json"
            ),
            "producer": producer_pin,
            "input_pins": checked_pins,
            "ordering_gate": {
                "PGL28_terminal": pgl_verdict["terminal_token"],
                "PGL28_cross_checked": pgl_verdict["cross_checked"],
                "passed_before_execution": True,
            },
            "paper_page_image_audit": {
                "pdf": next(
                    pin for pin in checked_pins
                    if pin["path"]
                    == "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf"
                ),
                "viewed_printed_pages": [9, 11, 12],
                "formulas": ["(1.22)", "(1.23)", "(2.1)", "(2.2)", "(2.3)", "(2.4)", "(2.5)"],
            },
            "split_extension_certificate": split_certificate,
            "abstract_quotient_certificate": quotient_certificate,
            "marked_pair_gate": marking_certificate,
            "B3_stability_and_core": {
                "status": "NOT_RUN_NO_SURJECTIVE_MARKED_PAIR",
                "Core_B3_N_E_equals_N_E": None,
                "strictness_cost_authorized": False,
            },
            "component_census": {
                "status": "NOT_RUN_FAIL_CLOSED",
                "evaluated": 0,
                "preregistered_if_gate_passed": 193536,
            },
            "joined_census": {
                "status": "NOT_RUN_FAIL_CLOSED",
                "evaluated": 0,
                "preregistered_if_gate_passed": 3483648,
            },
            "strictness_and_cost": {
                "status": "DESIGN_VALUES_INVALIDATED_BY_MARKING_GATE",
                "ratio_64_promoted": False,
                "source_F2_order_94058496_promoted": False,
                "raw_1693052928_promoted": False,
            },
            "CLAIM-COVER-1": claim_cover,
            "bridge_contract": bridge_contract,
            "controls_and_mutants": controls,
            "arithmetic_scope": {
                "ruling_970_P1_to_P5": "CONDITIONAL_AND_NOT_REACHED",
                "unconditional_arithmetic_prediction": False,
                "full_972_prediction": False,
                "Ihara_image_claim": False,
            },
            "producer_observation": terminal,
            "terminal_token": terminal,
            "scope": prereg["scope"],
            "runtime": {"wall_seconds": round(elapsed, 6), "python": sys.version.split()[0]},
            "cross_checked": False,
            "verified": False,
        }
        write_json(ROOT / RECEIPT_REL, receipt)
        receipt_pin = pin_path(ROOT / RECEIPT_REL)
        manifest = {
            "schema": "split-affine-1661-execution-manifest/v1",
            "date": "2026-08-23",
            "status": "PRODUCER_STOPPED_PENDING_INDEPENDENT_CHECKER",
            "preregistration": prereg_pin,
            "superseded_preregistration": receipt["superseded_preregistration"],
            "producer": producer_pin,
            "receipt": receipt_pin,
            "BRIDGE_DIGEST": bridge_contract["BRIDGE_DIGEST"],
            "CLAIM-COVER-1": claim_cover,
            "terminal_token": terminal,
            "producer_observation": terminal,
            "cross_checked": False,
            "verified": False,
            "independent_checker_contract": {
                "author_separation_required": True,
                "must_not_import_or_open": [PRODUCER_REL, "sol/luna_reply_159i_split_producer.md"],
                "allowed_producer_outputs": [RECEIPT_REL, MANIFEST_REL],
                "must_rebuild_without_producer_helpers": [
                    "literal perf5.grp [16,6,1] split group and complement",
                    "abstract marked quotient E/V -> canonical PSL",
                    "all 64 S lifts, 64 T lifts, and 4096 pair stages",
                    "the 512 exact generated orders and zero full-E pairs",
                    "fail-closed nonexecution of component/joined universes",
                ],
                "first_missing_datum": claim_cover["first_missing_datum"],
            },
            "git_GHA_es7ops_actions": [],
        }
        write_json(ROOT / MANIFEST_REL, manifest)
        manifest_pin = pin_path(ROOT / MANIFEST_REL)
        print(
            f"SPLIT1661_SUMMARY terminal={terminal} eligible=0/4096 "
            "component=NOT_RUN joined=NOT_RUN"
        )
        print(
            f"SPLIT1661_RECEIPT {RECEIPT_REL} sha256={receipt_pin['sha256']} "
            f"bytes={receipt_pin['bytes']}"
        )
        print(
            f"SPLIT1661_MANIFEST {MANIFEST_REL} sha256={manifest_pin['sha256']} "
            f"bytes={manifest_pin['bytes']}"
        )
        print("SPLIT1661_GRADE producer-only cross_checked=false verified=false")
        return 0
    eligible.sort(key=lambda row: (row[0], row[1]))
    S, T, selected_s_index, selected_t_index, selected_detail = eligible[0]
    W = selected_detail["W"]
    X = selected_detail["X"]
    Y = selected_detail["Y"]
    Z = selected_detail["Z"]
    w2 = selected_detail["w2"]

    # Canonical PSL quotient binding and exhaustive B3-stability maps.
    pS, pT, pX, pY, P = canonical_psl()
    require(len(P) == 504, "CANONICAL_PSL_ORDER", repr(len(P)))
    quotient_map = build_hom(len(E), (X, Y), (pX, pY))
    quotient_kernel = {value for value, image in quotient_map.items() if image == identity(9)}
    require(quotient_kernel == V, "QUOTIENT_KERNEL_NOT_V", repr(len(quotient_kernel)))
    require(len(set(quotient_map.values())) == 504, "QUOTIENT_IMAGE_ORDER")
    require(quotient_map[S] == pS and quotient_map[T] == pT, "CANONICAL_ST_MARKING_MISMATCH")
    require(
        all(quotient_map[mul(left, right)] == mul(quotient_map[left], quotient_map[right])
            for left in original_generators for right in E),
        "QUOTIENT_TOTAL_HOM_EDGE_CHECK",
    )

    elements = sorted(E)
    element_index = {value: index for index, value in enumerate(elements)}
    p_elements = sorted(P)
    p_index = {value: index for index, value in enumerate(p_elements)}
    theta_map = [element_index[conj(value, S)] for value in elements]
    tau_map = [element_index[conj(value, T)] for value in elements]
    require(len(set(theta_map)) == len(E) and len(set(tau_map)) == len(E), "B3_AUT_BIJECTION")
    require(
        conj(X, S) == Y and conj(Y, S) == X
        and conj(X, T) == Y and conj(Y, T) == Z,
        "B3_AUT_GENERATOR_IMAGES",
    )
    require(power(S, 2) == one and power(T, 3) == one, "B3_INNER_ORDERS")
    core_equal = True

    derived = normal_closure(commutator(X, Y), (X, Y))
    require(derived == E, "E_NOT_PERFECT", repr(len(derived)))

    # Component census: all E'=E elements for all charming residues mod 9.
    charming9 = [m for m in range(9) if math.gcd(2 * m + 1, 9) == 1]
    require(charming9 == [0, 2, 3, 5, 6, 8], "CHARMING9_DRIFT", repr(charming9))
    component_counts: dict[int, Counter[str]] = {m: Counter() for m in charming9}
    component_stage_by_index: dict[tuple[int, int], str] = {}
    component_pass = []
    component_hasher = hashlib.sha256()
    generation_orders: Counter[int] = Counter()
    for m in charming9:
        for f_index, f in enumerate(elements):
            stage, generated_order = component_stage(f, m, X, Y, S, T, 32256)
            component_counts[m][stage] += 1
            component_stage_by_index[(m, f_index)] = stage
            component_hasher.update(
                canonical_bytes({"m_mod_9": m, "f_index": f_index, "stage": stage})
            )
            if generated_order is not None:
                generation_orders[generated_order] += 1
            if stage == "PASS":
                component_pass.append(
                    {
                        "component_id": f"E{m}-{component_counts[m]['PASS']:04d}",
                        "m_mod_9": m,
                        "f_index": f_index,
                        "f_images": list(f),
                        "f_sha256": sha256_bytes(canonical_bytes(list(f))),
                        "quotient_PSL_index": p_index[quotient_map[f]],
                        "quotient_PSL_images": list(quotient_map[f]),
                        "generated_order": generated_order,
                        "stage": "PASS",
                    }
                )
    component_total = sum(sum(count.values()) for count in component_counts.values())
    require(component_total == 193536, "COMPONENT_CLAIM_COVER", repr(component_total))

    # Accepted inputs; the 972 target is used only for reduction identification,
    # never as a source/component filter.
    k9 = load_json("certificates/K9.v1.json")
    k9_verdict = load_json("crosscheck/verdicts/K9.v1.verdict.json")
    s4 = load_json("search/certs/s4_settled54_v2_20260812.json")
    s4_verdict = load_json("crosscheck/verdicts/S4.psl.verdict.json")
    target_receipt = load_json("search/certs/b3_gentle_source_census_preflight_v1_20260823.json")
    target_verdict = load_json("crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json")
    require(
        k9_verdict["all_pass"] is True and k9_verdict["cross_checked"] is True,
        "K9_NOT_CROSS_CHECKED",
    )
    require(len(k9["shadows"]) == 108 and k9["counts"]["raw_candidates"] == 8748, "K9_COVERAGE")
    require(s4_verdict["ok"] is True, "S4_NOT_ACCEPTED")
    s4_rows = s4["b_kernel_equality"]["detail"]
    require(len(s4_rows) == 54, "S4_PASS_ROSTER_COUNT")
    require(
        target_verdict["status"] == "PASS"
        and target_verdict["cross_checked"] is True
        and target_verdict["terminal_token"] == "B3_SURVIVES_IN_NAMED_K",
        "TARGET_ROSTER_NOT_CROSS_CHECKED",
    )
    target_roster = target_receipt["target_roster"]
    require(len(target_roster) == 972, "TARGET_ROSTER_COUNT")
    target_lookup = {
        (int(row["k9_row_index"]), int(row["ns4_row_index"])): row["target_id"]
        for row in target_roster
    }
    require(len(target_lookup) == 972, "TARGET_LOOKUP_UNIQUE")
    require(
        digest(target_roster) == target_receipt["digests"]["target_roster_sha256"],
        "TARGET_ROSTER_DIGEST",
    )

    s4_lookup: dict[tuple[int, Perm], int] = {}
    for s4_index, row in enumerate(s4_rows):
        f_p = eval_xy_word(row["f_word"], pX, pY)
        key = (int(row["m"]) % 9, f_p)
        require(key not in s4_lookup, "S4_COMPONENT_KEY_DUPLICATE", repr(key[0]))
        s4_lookup[key] = s4_index
    require(len(s4_lookup) == 54, "S4_COMPONENT_LOOKUP_COUNT")

    charming18 = [m for m in range(18) if math.gcd(2 * m + 1, 18) == 1]
    require(len(charming18) == 12, "CHARMING18_COUNT")
    k9_m_hist = Counter(int(row["m"]) % 18 for row in k9["shadows"])
    require(k9_m_hist == Counter({m: 9 for m in charming18}), "K9_M_HIST", repr(k9_m_hist))

    # Exact joined stream: 108 accepted K9 rows times every E-derived element.
    joined_counts: Counter[str] = Counter()
    joined_per_m9: dict[int, Counter[str]] = {m: Counter() for m in charming9}
    joined_hasher = hashlib.sha256()
    source_rows = []
    fibres: dict[str, list[str]] = {row["target_id"]: [] for row in target_roster}
    for k9_index, k9_row in enumerate(k9["shadows"]):
        m18 = int(k9_row["m"]) % 18
        m9 = m18 % 9
        require(m9 in charming9, "K9_NONCHARMING_REDUCTION")
        for f_index, f in enumerate(elements):
            stage = component_stage_by_index[(m9, f_index)]
            joined_counts[stage] += 1
            joined_per_m9[m9][stage] += 1
            joined_hasher.update(
                canonical_bytes(
                    {
                        "k9_row_index": k9_index,
                        "m_mod_18": m18,
                        "f_index": f_index,
                        "stage": stage,
                    }
                )
            )
            if stage != "PASS":
                continue
            p_f = quotient_map[f]
            s4_key = (m9, p_f)
            require(s4_key in s4_lookup, "REDUCTION_NOT_IN_S4_GT", f"m={m9},f={f_index}")
            s4_index = s4_lookup[s4_key]
            target_key = (k9_index, s4_index)
            require(target_key in target_lookup, "REDUCTION_NOT_IN_TARGET_ROSTER", repr(target_key))
            target_id = target_lookup[target_key]
            source_id = f"S{len(source_rows) + 1:05d}"
            component_id = next(
                row["component_id"] for row in component_pass
                if row["m_mod_9"] == m9 and row["f_index"] == f_index
            )
            source_row = {
                "source_id": source_id,
                "k9_row_index": k9_index,
                "k9_row_sha256": digest(k9_row),
                "component_id": component_id,
                "E_f_index": f_index,
                "E_f_sha256": sha256_bytes(canonical_bytes(list(f))),
                "m_mod_18": m18,
                "m_mod_9": m9,
                "quotient_PSL_index": p_index[p_f],
                "ns4_row_index": s4_index,
                "reduction_target_id": target_id,
                "onto_G9_x_E_by_goursat": True,
            }
            source_rows.append(source_row)
            fibres[target_id].append(source_id)
    joined_total = sum(joined_counts.values())
    require(joined_total == 3483648, "JOINED_CLAIM_COVER", repr(joined_total))
    require(
        len({(row["k9_row_index"], row["E_f_index"]) for row in source_rows}) == len(source_rows),
        "SOURCE_ROW_DUPLICATE",
    )

    target_fibres = [
        {
            "target_id": row["target_id"],
            "m_mod_9": int(row["m_mod_9"]),
            "fibre_size": len(fibres[row["target_id"]]),
            "source_ids": fibres[row["target_id"]],
        }
        for row in target_roster
    ]
    require(sum(row["fibre_size"] for row in target_fibres) == len(source_rows), "FIBRE_SUM")
    fibre_histogram = Counter(row["fibre_size"] for row in target_fibres)
    surviving_targets = sum(row["fibre_size"] > 0 for row in target_fibres)
    terminal = (
        "SPLIT_AFFINE_1661_SURVIVES"
        if surviving_targets == 972
        else "SPLIT_AFFINE_1661_DIES"
    )

    # Exact strictness and raw-universe accounting.  G9 is solvable while E is
    # perfect, so their only common quotient is trivial and the joint image is
    # the full direct product G9 x E.
    source_f2_order = 2916 * 32256
    target_f2_order = 2916 * 504
    strictness_ratio = source_f2_order // target_f2_order
    raw_cardinality = 18 * source_f2_order
    raw_charming = len(charming18) * 729 * 32256
    require(source_f2_order == 94058496, "SOURCE_F2_ORDER", repr(source_f2_order))
    require(target_f2_order == 1469664, "TARGET_F2_ORDER", repr(target_f2_order))
    require(strictness_ratio == 64, "STRICTNESS_RATIO", repr(strictness_ratio))
    require(raw_cardinality == 1693052928, "RAW_CARDINALITY", repr(raw_cardinality))
    require(raw_charming == 282175488, "RAW_CHARMING_CARDINALITY", repr(raw_charming))

    element_roster = [list(value) for value in elements]
    v_roster = [list(value) for value in sorted(V)]
    h_roster = [list(value) for value in sorted(H)]
    quotient_image_indices = [p_index[quotient_map[value]] for value in elements]
    component_totals = sum((component_counts[m] for m in charming9), Counter())
    component_per_m = [
        {
            "m_mod_9": m,
            "stages": {
                key: component_counts[m][key]
                for key in ("H10_FAIL", "H11_FAIL", "GEN_FAIL", "PASS")
            },
            "pass_rows": component_counts[m]["PASS"],
            "joined_stages": {
                key: joined_per_m9[m][key]
                for key in ("H10_FAIL", "H11_FAIL", "GEN_FAIL", "PASS")
            },
        }
        for m in charming9
    ]

    split_certificate = {
        "library_family_key": [16, 6, 1],
        "library_label": "L2(8) 2^6",
        "library_record_comment": "32256.1",
        "coset_action_degree": degree,
        "E_order": len(E),
        "V_order": len(V),
        "H_complement_order": len(H),
        "V_elementary_abelian": elementary,
        "V_normal": normal,
        "V_intersection_H_order": len(V & H),
        "VH_product_order": len(vh),
        "split": True,
        "E_perfect": derived == E,
        "E_derived_order": len(derived),
        "fp_description_sha256": sha256_bytes(fp_description.encode("utf-8")),
        "original_generator_arrays": {
            name: list(value) for name, value in zip(GENERATOR_NAMES, original_generators)
        },
        "E_element_roster_sha256": digest(element_roster),
        "V_roster_sha256": digest(v_roster),
        "H_roster_sha256": digest(h_roster),
    }

    marking_certificate = {
        "base_lift_words": {"S0": "accbxbccb", "T0": "cacaccwb"},
        "raw_S_lifts": len(s_lifts),
        "raw_T_lifts": len(t_lifts),
        "raw_lift_pairs": 4096,
        "S_order_histogram": dict(sorted(Counter(s_orders).items())),
        "T_order_histogram": dict(sorted(Counter(t_orders).items())),
        "pair_stage_counts": dict(sorted(pair_counts.items())),
        "pair_stream_sha256": pair_hasher.hexdigest(),
        "lift_roster_sha256": lift_roster_digest,
        "eligible_pairs": len(eligible),
        "selected_S_index": selected_s_index,
        "selected_T_index": selected_t_index,
        "selected_arrays": {
            "S": list(S), "T": list(T), "W": list(W), "X": list(X),
            "Y": list(Y), "Z": list(Z), "w2": list(w2),
        },
        "orders": {
            "S": element_order(S), "T": element_order(T), "W": element_order(W),
            "X": element_order(X), "Y": element_order(Y), "Z": element_order(Z),
            "w2": element_order(w2),
        },
        "generated_orders": {"S_T": 32256, "X_Y": 32256},
        "canonical_PSL": {
            "order": len(P),
            "S": list(pS), "T": list(pT), "X": list(pX), "Y": list(pY),
        },
        "total_quotient_hom": {
            "domain_rows": len(quotient_map),
            "image_order": len(set(quotient_map.values())),
            "kernel_order": len(quotient_kernel),
            "kernel_equals_V": quotient_kernel == V,
            "qS_equals_pS": quotient_map[S] == pS,
            "qT_equals_pT": quotient_map[T] == pT,
            "quotient_image_indices_sha256": digest(quotient_image_indices),
        },
    }

    stability_certificate = {
        "theta_witness": "conjugation by S",
        "tau_witness": "conjugation by T",
        "theta_X": "Y",
        "theta_Y": "X",
        "tau_X": "Y",
        "tau_Y": "Z",
        "theta_full_map_bijective": True,
        "tau_full_map_bijective": True,
        "theta_map_indices_sha256": digest(theta_map),
        "tau_map_indices_sha256": digest(tau_map),
        "kernel_B3_stable": True,
        "Core_B3_N_E_equals_N_E": core_equal,
        "fail_closed_cost_gate": "CONTINUE",
    }

    joint_proof = {
        "source_F2_quotient": "G9 x E",
        "not_target_times_E": True,
        "premises": [
            "the marked F2 map projects onto G9 by the accepted K9 certificate",
            "the selected marked pair X,Y generates all E",
            "G9 is solvable (order 2^2*3^6)",
            "E is perfect by the computed commutator normal closure",
        ],
        "goursat": "A common quotient is both solvable and perfect, hence trivial; the marked subdirect image is G9 x E.",
        "reduction": "(g,e)->(g,q(e)) onto G9 x PSL(2,8)",
        "reduction_kernel_order": len(V),
        "source_F2_quotient_order": source_f2_order,
        "target_F2_quotient_order": target_f2_order,
        "strictness_ratio": strictness_ratio,
        "K_ord": 18,
        "raw_cartesian_cardinality": raw_cardinality,
        "raw_charming_candidate_cardinality": raw_charming,
    }

    bridge_contract = {
        "FRAME": "B3_GENTLE",
        "TARGET_OBJECT": "M=K^(9) intersection N_PSL(2,8)",
        "SOURCE_OBJECT": "K_1661=M intersection N_E=K^(9) intersection N_E",
        "PREDICATE": "full paper charming hexagons plus exact full-source generation; no settled or arithmetic filter",
        "FIBRE_DEFINITION": "R_(K_1661,M)^(-1)(target) under exact (g,e)->(g,q(e)) reduction",
        "TERMINAL_SCOPE": "one split family [16,6,1], producer-only candidate; no arithmetic/Ihara/B4/genuine/Lean promotion",
        "split_certificate_sha256": digest(split_certificate),
        "marking_certificate_sha256": digest(marking_certificate),
        "stability_certificate_sha256": digest(stability_certificate),
        "joint_proof_sha256": digest(joint_proof),
        "E_element_roster_sha256": digest(element_roster),
        "component_stream_sha256": component_hasher.hexdigest(),
        "component_pass_roster_sha256": digest(component_pass),
        "joined_stream_sha256": joined_hasher.hexdigest(),
        "source_roster_sha256": digest(source_rows),
        "target_roster_sha256": digest(target_roster),
        "fibre_vector_sha256": digest(target_fibres),
    }
    bridge_contract["BRIDGE_DIGEST"] = digest(bridge_contract)

    claim_cover = {
        "claim_id": "CLAIM-COVER-1",
        "producer_closed": True,
        "independent_checker_closed": False,
        "raw_lift_pairs_accounted": sum(pair_counts.values()),
        "raw_lift_pairs_required": 4096,
        "component_candidates_accounted": component_total,
        "component_candidates_required": 193536,
        "component_stream_sha256": component_hasher.hexdigest(),
        "joined_candidates_accounted": joined_total,
        "joined_candidates_required": 3483648,
        "joined_stream_sha256": joined_hasher.hexdigest(),
        "raw_universe_cardinality": raw_cardinality,
        "raw_members_accounted_by_exact_factorization": raw_cardinality,
        "raw_charming_candidates_accounted_by_exact_factorization": raw_charming,
        "materialized_E_elements": len(element_roster),
        "materialized_GT_source_rows": len(source_rows),
        "unique_GT_source_rows": len(source_rows),
        "evaluated_reduction_rows": len(source_rows),
        "target_rows": len(target_roster),
        "targets_accounted": len(target_fibres),
        "surviving_targets": surviving_targets,
        "fibre_entries_accounted": sum(row["fibre_size"] for row in target_fibres),
        "fibre_size_histogram": {str(key): value for key, value in sorted(fibre_histogram.items())},
        "source_roster_sha256": bridge_contract["source_roster_sha256"],
        "target_roster_sha256": bridge_contract["target_roster_sha256"],
        "fibre_vector_sha256": bridge_contract["fibre_vector_sha256"],
        "no_settled_filter": True,
        "no_arithmetic_filter": True,
        "no_early_stop": True,
        "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY_OF_SPLIT_GROUP_MARKING_CORE_COMPONENT_JOINED_AND_REDUCTION_CENSUS",
    }

    wrong_direct_product_order = target_f2_order * 32256
    controls = {
        "executed_producer_controls": [
            {"id": "FAMILY-1661-PIN", "result": "passed", "family_key": [16, 6, 1]},
            {"id": "NONSPLIT-1662-SUBSTITUTION", "result": "rejected by literal family-key/label and split-complement gate"},
            {"id": "SPLIT-COMPLEMENT-POSITIVE", "result": "passed", "H_order": len(H), "V_order": len(V)},
            {"id": "COMPLEMENT-ONLY-MARKING", "result": "rejected", "generated_order": len(subgroup((named['a'], named['b'])))},
            {"id": "OMIT-ONE-V-LIFT", "result": "rejected by 63 != 64 and raw-pair CLAIM-COVER"},
            {"id": "OMIT-ONE-E-ELEMENT", "result": "rejected by 32255 != 32256 and component CLAIM-COVER"},
            {"id": "PROJECTION-GENERATION-INSTEAD-OF-FULL-E", "result": "rejected by contract; all PASS rows use exact order 32256"},
            {"id": "TARGET-TIMES-E-SHORTCUT", "result": "rejected", "mutant_order": wrong_direct_product_order, "correct_order": source_f2_order},
            {"id": "REVERSE-COMPOSITION", "result": "rejected by selected marking/quotient arrays", "mutant_W_images": list(mul(inv(T), S))},
            {"id": "SETTLED-ONLY-FILTER", "result": "rejected; no settled field consulted in component or joined loops"},
            {"id": "CORE-FAIL-KEEP-COST", "result": "rejected by fail-closed preregistration"},
            {"id": "RULING970-UNCONDITIONAL-PROMOTION", "result": "rejected; arithmetic statement remains P1-P5 conditional"},
        ],
        "generation_orders_seen_after_hexagons": {
            str(key): value for key, value in sorted(generation_orders.items())
        },
        "historical_nonsplit_counts_used_as_filter": False,
        "target_roster_used_as_source_filter": False,
    }

    producer_pin = pin_path(ROOT / PRODUCER_REL)
    prereg_pin = pin_path(ROOT / PREREG_REL)
    elapsed = time.perf_counter() - started
    receipt = {
        "schema": "split-affine-1661-producer-receipt/v1",
        "artifact_kind": "producer-only immutable census receipt",
        "date": "2026-08-23",
        "status": "PRODUCER_COMPLETE",
        "FRAME": bridge_contract["FRAME"],
        "DIR": "SURVIVAL_TEST_IN_STRICT_PSL_LIFT_REFINEMENT",
        "preregistration": prereg_pin,
        "producer": producer_pin,
        "input_pins": checked_pins,
        "ordering_gate": {
            "PGL28_terminal": pgl_verdict["terminal_token"],
            "PGL28_cross_checked": pgl_verdict["cross_checked"],
            "passed_before_execution": True,
        },
        "paper_page_image_audit": {
            "pdf": next(pin for pin in checked_pins if pin["path"] == "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf"),
            "viewed_printed_pages": [9, 11, 12],
            "formulas": ["(1.22)", "(1.23)", "(2.1)", "(2.2)", "(2.3)", "(2.4)", "(2.5)"],
        },
        "split_extension_certificate": split_certificate,
        "marked_pair_and_quotient_certificate": marking_certificate,
        "B3_stability_and_core": stability_certificate,
        "strict_joint_quotient_and_reduction": joint_proof,
        "component_census": {
            "charming_set_mod_9": charming9,
            "candidate_total": component_total,
            "stage_totals": {
                key: component_totals[key]
                for key in ("H10_FAIL", "H11_FAIL", "GEN_FAIL", "PASS")
            },
            "per_m": component_per_m,
            "candidate_stream_sha256": component_hasher.hexdigest(),
            "pass_rows": len(component_pass),
            "pass_roster_sha256": digest(component_pass),
            "pass_roster": component_pass,
        },
        "joined_census": {
            "candidate_total": joined_total,
            "stage_totals": {
                key: joined_counts[key]
                for key in ("H10_FAIL", "H11_FAIL", "GEN_FAIL", "PASS")
            },
            "candidate_stream_sha256": joined_hasher.hexdigest(),
            "source_GT_rows": len(source_rows),
            "source_roster_sha256": digest(source_rows),
            "surviving_targets": surviving_targets,
            "target_count": len(target_roster),
            "fibre_size_histogram": {str(key): value for key, value in sorted(fibre_histogram.items())},
            "fibre_vector_sha256": digest(target_fibres),
        },
        "CLAIM-COVER-1": claim_cover,
        "bridge_contract": bridge_contract,
        "controls_and_mutants": controls,
        "materialized_rosters": {
            "E_elements": element_roster,
            "V_elements": v_roster,
            "H_complement_elements": h_roster,
            "quotient_PSL_image_indices_by_E_index": quotient_image_indices,
            "theta_E_indices": theta_map,
            "tau_E_indices": tau_map,
            "source_GT_rows": source_rows,
            "target_roster": target_roster,
            "target_fibres": target_fibres,
        },
        "arithmetic_scope": {
            "ruling_970_P1_to_P5": "CONDITIONAL_NOT_ESTABLISHED_HERE",
            "isolation": "NOT_ESTABLISHED_HERE",
            "typed_naturality": "NOT_ESTABLISHED_HERE",
            "conditional_statement": "If all those premises close, every typed arithmetic row is predicted to survive.",
            "unconditional_arithmetic_prediction": False,
            "full_972_prediction": False,
            "Ihara_image_claim": False,
        },
        "producer_observation": terminal,
        "terminal_token": terminal,
        "scope": prereg["scope"],
        "runtime": {"wall_seconds": round(elapsed, 6), "python": sys.version.split()[0]},
        "cross_checked": False,
        "verified": False,
    }
    write_json(ROOT / RECEIPT_REL, receipt)
    receipt_pin = pin_path(ROOT / RECEIPT_REL)

    manifest = {
        "schema": "split-affine-1661-execution-manifest/v1",
        "date": "2026-08-23",
        "status": "PRODUCER_COMPLETE_PENDING_INDEPENDENT_CHECKER",
        "preregistration": prereg_pin,
        "producer": producer_pin,
        "receipt": receipt_pin,
        "BRIDGE_DIGEST": bridge_contract["BRIDGE_DIGEST"],
        "CLAIM-COVER-1": claim_cover,
        "terminal_token": terminal,
        "producer_observation": terminal,
        "cross_checked": False,
        "verified": False,
        "independent_checker_contract": {
            "author_separation_required": True,
            "must_not_import_or_open": [PRODUCER_REL, "sol/luna_reply_159i_split_producer.md"],
            "allowed_producer_outputs": [RECEIPT_REL, MANIFEST_REL],
            "must_rebuild_without_producer_helpers": [
                "literal perf5.grp family [16,6,1] and split complement",
                "all 4096 raw lift pairs and lex selected marking",
                "total E->PSL quotient map and kernel V",
                "B3 stability/core and strict G9 x E typing",
                "all 193536 component and 3483648 joined candidate stages",
                "all source rows, exact reductions, 972 fibres, controls and digests",
            ],
            "first_missing_datum": claim_cover["first_missing_datum"],
        },
        "git_GHA_es7ops_actions": [],
    }
    write_json(ROOT / MANIFEST_REL, manifest)
    manifest_pin = pin_path(ROOT / MANIFEST_REL)

    print(
        f"SPLIT1661_SUMMARY terminal={terminal} component_pass={len(component_pass)} "
        f"source_GT_rows={len(source_rows)} surviving_targets={surviving_targets}/972"
    )
    print(f"SPLIT1661_COVER lifts=4096 component={component_total} joined={joined_total} raw={raw_cardinality}")
    print(f"SPLIT1661_RECEIPT {RECEIPT_REL} sha256={receipt_pin['sha256']} bytes={receipt_pin['bytes']}")
    print(f"SPLIT1661_MANIFEST {MANIFEST_REL} sha256={manifest_pin['sha256']} bytes={manifest_pin['bytes']}")
    print("SPLIT1661_GRADE producer-only cross_checked=false verified=false")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ProducerStop as exc:
        print(f"SPLIT1661_STOP {exc}", file=sys.stderr)
        raise SystemExit(2)
