#!/usr/bin/env python3
"""Pre-receipt v3 checker baseline for the 159n/159o pentagon rung.

The program binds only frozen checker lineage, accepted pre-existing evidence,
and the cited papers.  It does not open a Stage0 producer source, helper,
report, receipt, or manifest.  Its new work is the exact K1--D4_p common
marked quotient and the complete abstract raw fibre over zero-based row 36.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import pathlib
import time
from collections import deque


ROOT = pathlib.Path(__file__).resolve().parents[1]
V2_PATH = ROOT / "crosscheck" / "check_d972_pent_interleave_canary_v2.py"
V2_BYTES = 29177
V2_SHA256 = "171c631559a4b51cd65b90d42f0f7002a56d3b3fd8cc11bce1a5fcfc9b9e69fd"
V2_BASELINE_PATH = ROOT / "crosscheck" / "verdicts" / "d972_pent_interleave_canary_checker_baseline_v2_20260824.json"
V2_BASELINE_BYTES = 86235
V2_BASELINE_SHA256 = "3e7780760e2b046125b927540ce18229fe7777bb848a641c94256c8ffe8257b8"
K36_PATH = ROOT / "certificates" / "K36.v1.json"
K36_BYTES = 727834
K36_SHA256 = "feac2a0202e5b78a017272a972e105ac7daf7eb5ca0b4de102b6664b098d8719"
NS4_PATH = ROOT / "search" / "certs" / "d972_h1_ns4_v1_20260813.json"
NS4_BYTES = 5920
NS4_SHA256 = "a100893d151b4f4885bab8d950d09fc9d7b875d5651481ae9496f6edc93c8292"
PAPER_DIH_PATH = ROOT / "papers" / "2405.11725-nonabelian-quotients-gt-elementary.pdf"
PAPER_DIH_BYTES = 710490
PAPER_DIH_SHA256 = "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3"
PAPER_GTSH_PATH = ROOT / "papers" / "2401.06870-gt-shadows-gentle-version.pdf"
PAPER_GTSH_BYTES = 500548
PAPER_GTSH_SHA256 = "4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab"


def canonical_bytes(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest(obj: object) -> str:
    return hashlib.sha256(canonical_bytes(obj)).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def bind_file(path: pathlib.Path, expected_bytes: int, expected_sha256: str) -> bytes:
    actual_bytes = path.stat().st_size
    if actual_bytes != expected_bytes:
        raise RuntimeError(f"PIN_BYTES_MISMATCH:{path}:{actual_bytes}!={expected_bytes}")
    actual_sha = sha256_file(path)
    if actual_sha != expected_sha256:
        raise RuntimeError(f"PIN_SHA256_MISMATCH:{path}:{actual_sha}!={expected_sha256}")
    return path.read_bytes()


def load_v2():
    bind_file(V2_PATH, V2_BYTES, V2_SHA256)
    spec = importlib.util.spec_from_file_location("pent_v2_frozen", V2_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load frozen v2 checker")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


v2 = load_v2()
v1 = v2.v1


def d_mul(n: int, left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    sign = -1 if left[1] else 1
    return ((left[0] + sign * right[0]) % n, (left[1] + right[1]) % 2)


def d_inv(n: int, value: tuple[int, int]) -> tuple[int, int]:
    return (((-value[0]) if value[1] == 0 else value[0]) % n, value[1])


def g_mul(n: int, left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    out: list[int] = []
    for i in (0, 2, 4):
        out.extend(d_mul(n, left[i:i + 2], right[i:i + 2]))
    return tuple(out)


def g_inv(n: int, value: tuple[int, ...]) -> tuple[int, ...]:
    out: list[int] = []
    for i in (0, 2, 4):
        out.extend(d_inv(n, value[i:i + 2]))
    return tuple(out)


G_ONE = (0, 0, 0, 0, 0, 0)
G36_X = (1, 0, 0, 1, 0, 1)
G36_Y = (1, 1, 1, 0, 1, 1)


def g_power(n: int, value: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    out = G_ONE
    base = value
    e = exponent
    while e:
        if e & 1:
            out = g_mul(n, out, base)
        base = g_mul(n, base, base)
        e >>= 1
    return out


def g_order(n: int, value: tuple[int, ...]) -> int:
    out = G_ONE
    for k in range(1, 8 * n + 1):
        out = g_mul(n, out, value)
        if out == G_ONE:
            return k
    raise AssertionError("dihedral-triple order bound failed")


def subgroup_g36(generators: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
    signed = []
    for value in generators:
        signed.extend((value, g_inv(36, value)))
    seen = {G_ONE}
    queue = deque([G_ONE])
    while queue:
        value = queue.popleft()
        for step in signed:
            nxt = g_mul(36, value, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def enumerate_g36(q_alg=None):
    gx, gy = G36_X, G36_Y
    ggens = (gx, gy, g_inv(36, gx), g_inv(36, gy))
    if q_alg is None:
        qgens = (None, None, None, None)
        representatives = {G_ONE: None}
    else:
        qx, qy = q_alg.generators
        qgens = (qx, qy, q_alg.inv(qx), q_alg.inv(qy))
        representatives = {G_ONE: q_alg.one}
    queue = deque([G_ONE])
    while queue:
        value = queue.popleft()
        qvalue = representatives[value]
        for gstep, qstep in zip(ggens, qgens):
            nxt = g_mul(36, value, gstep)
            if nxt not in representatives:
                representatives[nxt] = None if q_alg is None else q_alg.mul(qvalue, qstep)
                queue.append(nxt)
    return representatives, ggens


def normal_closure(alg, seeds: set[tuple[int, ...]]) -> set[tuple[int, ...]]:
    subgroup = v1.subgroup_generated(alg, list(seeds))
    while True:
        enlarged = list(subgroup)
        for value in subgroup:
            for generator in alg.generators:
                enlarged.append(alg.mul(alg.mul(alg.inv(generator), value), generator))
        next_subgroup = v1.subgroup_generated(alg, enlarged)
        if len(next_subgroup) == len(subgroup):
            return subgroup
        subgroup = next_subgroup


def quotient_model(alg, elements: list[tuple[int, ...]], normal: set[tuple[int, ...]]) -> dict[str, object]:
    def coset_key(value):
        return min(alg.mul(value, nvalue) for nvalue in normal)

    keys = sorted({coset_key(value) for value in elements})
    key_to_index = {key: index for index, key in enumerate(keys)}
    element_to_coset = {value: key_to_index[coset_key(value)] for value in elements}
    transitions = []
    for generator in alg.generators:
        transitions.append([element_to_coset[alg.mul(key, generator)] for key in keys])

    def permutation_order(images: list[int]) -> int:
        seen = [False] * len(images)
        answer = 1
        for start in range(len(images)):
            if seen[start]:
                continue
            length = 0
            value = start
            while not seen[value]:
                seen[value] = True
                length += 1
                value = images[value]
            answer = math.lcm(answer, length)
        return answer

    qx, qy = alg.generators
    qcomm = v1.comm(alg, qx, qy)
    q_elements = set(elements)
    conjugates = {alg.mul(alg.mul(alg.inv(g), qcomm), g) for g in q_elements}
    qderived = v1.subgroup_generated(alg, list(conjugates))
    derived_cosets = {element_to_coset[value] for value in qderived}
    return {
        "order": len(keys),
        "normal_subgroup_order": len(normal),
        "degree": len(keys),
        "right_regular_marked_permutations_zero_based": transitions,
        "marked_orders": [permutation_order(row) for row in transitions],
        "derived_order": len(derived_cosets),
        "abelianization_order": len(keys) // len(derived_cosets),
        "coset_representative_coords": [alg.coords(key) for key in keys],
        "operation_model_sha256": digest(transitions),
        "element_to_coset": element_to_coset,
    }


def enumerate_permutation_group(marked: tuple[tuple[int, ...], tuple[int, ...]]):
    identity = tuple(range(len(marked[0])))
    signed = (marked[0], marked[1], v2.perm_inv(marked[0]), v2.perm_inv(marked[1]))
    words = {identity: ()}
    queue = deque([identity])
    while queue:
        value = queue.popleft()
        for letter, step in zip((1, 2, -1, -2), signed):
            nxt = v2.perm_mul(value, step)
            if nxt not in words:
                words[nxt] = words[value] + (letter,)
                queue.append(nxt)
    return words, signed


def subgroup_permutation(generators: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
    identity = tuple(range(len(generators[0])))
    signed = []
    for value in generators:
        signed.extend((value, v2.perm_inv(value)))
    seen = {identity}
    queue = deque([identity])
    while queue:
        value = queue.popleft()
        for step in signed:
            nxt = v2.perm_mul(value, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def ns4_independent_replay(q0: dict[str, object]) -> dict[str, object]:
    model = q0["coarse_models"]["P"]
    marked = tuple(tuple(image - 1 for image in row) for row in model["marked_permutations"])
    words, signed = enumerate_permutation_group(marked)
    elements = sorted(words)
    identity = tuple(range(model["degree"]))
    if len(elements) != 504:
        raise AssertionError("P marked group order mismatch")

    sympy_group = v2.PermutationGroup([v2.Permutation(list(row)) for row in marked])
    if int(sympy_group.derived_subgroup().order()) != 504:
        raise AssertionError("P is not perfect")

    theta_images = ((2,), (1,))
    tau_images = ((2,), (-2, -1))
    tau2_images = ((-2, -1), (1,))
    eligible_m = [m for m in range(9) if math.gcd(2 * m + 1, 9) == 1]
    rows = []
    survivors = []
    for m in eligible_m:
        for f_index, f in enumerate(elements):
            fword = words[f]
            theta = v2.eval_perm_word(v1.substitute_word(fword, theta_images), marked)
            h1 = v2.perm_mul(f, theta) == identity
            ymf_word = (2,) * m + fword
            tau2 = v2.eval_perm_word(v1.substitute_word(ymf_word, tau2_images), marked)
            tau1 = v2.eval_perm_word(v1.substitute_word(ymf_word, tau_images), marked)
            ymf = v2.eval_perm_word(ymf_word, marked)
            h2 = v2.perm_mul(v2.perm_mul(tau2, tau1), ymf) == identity
            u = 2 * m + 1
            image_x = v2.eval_perm_word((1,) * u, marked)
            image_y = v2.perm_mul(v2.perm_mul(v2.perm_inv(f), v2.eval_perm_word((2,) * u, marked)), f)
            onto = len(subgroup_permutation([image_x, image_y])) == 504
            well_defined = False
            if h1 and h2 and onto:
                image_signed = (image_x, image_y, v2.perm_inv(image_x), v2.perm_inv(image_y))
                mapped = {value: v2.eval_perm_word(word, (image_x, image_y)) for value, word in words.items()}
                well_defined = all(
                    mapped[v2.perm_mul(value, source_step)] == v2.perm_mul(mapped[value], image_step)
                    for value in elements
                    for source_step, image_step in zip(signed, image_signed)
                )
            row = [m, f_index, int(h1), int(h2), int(onto), int(well_defined)]
            rows.append(row)
            if h1 and h2 and onto and well_defined:
                survivors.append({"m": m, "f_index": f_index, "f_word": fword, "f_word_sha256": digest(fword)})
    if len(rows) != 3024 or len(survivors) != 54:
        raise AssertionError(f"NS4 replay mismatch rows/survivors={len(rows)}/{len(survivors)}")
    return {
        "engine": "independent Python permutation Cayley replay",
        "P_order": 504,
        "P_perfect": True,
        "eligible_m": eligible_m,
        "registered_count": len(rows),
        "evaluated_count": len(rows),
        "settled_shadow_count": len(survivors),
        "all_survivors_well_defined_onto_automorphisms": True,
        "gate_row_columns": ["m", "f_index", "hexagon_1", "hexagon_2", "onto", "well_defined"],
        "gate_rows_sha256": digest(rows),
        "survivors": survivors,
        "survivor_coverage_sha256": digest([[row["m"], row["f_index"]] for row in survivors]),
    }


def common_quotient_and_fibre(p: int, g36_lifts: list[tuple[int, ...]]) -> dict[str, object]:
    alg = v1.TruncatedGroupAlgebra(p, 2, ())
    _, q2_set = v1.enumerate_group(alg, alg.generators)
    q2_elements = sorted(q2_set)
    q2_index = {value: index for index, value in enumerate(q2_elements)}

    if p == 2:
        representatives, ggens = enumerate_g36(alg)
        qx, qy = alg.generators
        qgens = (qx, qy, alg.inv(qx), alg.inv(qy))
        defects = set()
        for value, qvalue in representatives.items():
            for gstep, qstep in zip(ggens, qgens):
                nxt = g_mul(36, value, gstep)
                defects.add(alg.mul(alg.mul(qvalue, qstep), alg.inv(representatives[nxt])))
        normal = normal_closure(alg, defects)
        model = quotient_model(alg, q2_elements, normal)
        element_to_coset = model.pop("element_to_coset")
        if len(defects) != 4 or len(normal) != 4 or model["order"] != 32:
            raise AssertionError("p=2 maximal common quotient mismatch")
        compatible = []
        for lift in g36_lifts:
            values = sorted({alg.mul(representatives[lift], nvalue) for nvalue in normal})
            compatible.append([q2_index[value] for value in values])
        maximality = {
            "method": "complete Reidemeister-Schreier edge defects for marked F2 -> G36, then normal closure in Q2",
            "G36_spanning_tree_vertices": len(representatives),
            "oriented_edges_checked": len(representatives) * 4,
            "distinct_edge_defect_images": len(defects),
            "edge_defect_coords": [alg.coords(value) for value in sorted(defects)],
            "normal_closure_order_in_Q2": len(normal),
            "normal_closure_coords_sha256": digest([alg.coords(value) for value in sorted(normal)]),
            "quotient_operation_model": model,
            "compatibility_coset_check": all(
                len({element_to_coset[q2_elements[index]] for index in indices}) == 1
                for indices in compatible
            ),
        }
        common_order = 32
    else:
        normal = set(q2_elements)
        compatible = [list(range(len(q2_elements))) for _ in g36_lifts]
        maximality = {
            "method": "exact p-group abelianization obstruction",
            "argument": [
                "every common quotient is a finite 3-group",
                "the perfect PSL(2,8) factor maps trivially to every 3-group",
                "G36_ab has order 16, so every homomorphism G36 -> nontrivial 3-group is impossible because a nontrivial finite 3-group has nontrivial abelianization",
            ],
            "quotient_operation_model": {
                "order": 1,
                "degree": 1,
                "right_regular_marked_permutations_zero_based": [[0], [0]],
                "marked_orders": [1, 1],
                "derived_order": 1,
                "abelianization_order": 1,
                "operation_model_sha256": digest([[0], [0]]),
            },
        }
        common_order = 1

    candidate_rows = []
    candidate_id = 0
    for m in (0, 18):
        for lift_index, indices in enumerate(compatible):
            for q_index_value in indices:
                candidate_rows.append([candidate_id, m, lift_index, q_index_value])
                candidate_id += 1
    expected = 16 * (p**7 // common_order)
    if len(candidate_rows) != expected or len({tuple(row[1:]) for row in candidate_rows}) != expected:
        raise AssertionError(f"p={p} raw fibre coverage mismatch")
    if [row[0] for row in candidate_rows] != list(range(expected)):
        raise AssertionError(f"p={p} candidate IDs are not contiguous")

    k1_pb3_order = 23328 * 504
    return {
        "prime": p,
        "maximal_common_marked_quotient": {
            "objects": ["PB3/K1", f"PB3/D4_{p}(PB3)"],
            "central_generator_common_image": "identity because c is killed by K1",
            "PSL2_8_factor_common_image": "identity because PSL(2,8) is perfect and the other target is a p-group",
            "order": common_order,
            "maximality_certificate": maximality,
        },
        "intersection_J": {
            "definition": f"J_{p}=K1 cap D4_{p}(PB3)",
            "N_ord": 36,
            "PB3_quotient_order": k1_pb3_order * p**9 // common_order,
            "F2_quotient_order": k1_pb3_order * p**7 // common_order,
            "relative_PB3_index_J_in_K1": p**9 // common_order,
            "relative_F2_index_JF2_in_K1F2": p**7 // common_order,
            "isolated": True,
            "diamond_equals_self": True,
        },
        "row36_raw_fibre": {
            "seed_zero_based_row": 36,
            "m_lifts_mod_36": [0, 18],
            "G36_lift_count_over_exact_G9_f_key": len(g36_lifts),
            "relative_Q2_compatibility_count_per_G36_lift": p**7 // common_order,
            "count_formula": f"2 * 8 * ({p**7}/{common_order})",
            "formula_count": expected,
            "materialized_count": len(candidate_rows),
            "evaluated_key_count": len(candidate_rows),
            "unique_key_count": len({tuple(row[1:]) for row in candidate_rows}),
            "candidate_columns": ["candidate_id_zero_based", "m_mod_36", "G36_lift_index", "Q2_canonical_index"],
            "candidate_rows": candidate_rows,
            "candidate_rows_sha256": digest(candidate_rows),
            "q2_canonical_order": "lexicographic Jennings element tuple",
            "q2_index_to_coords": [alg.coords(value) for value in q2_elements],
            "q2_index_to_coords_sha256": digest([alg.coords(value) for value in q2_elements]),
            "compatible_q2_indices_by_G36_lift": compatible if p == 2 else "ALL_Q2_INDICES_FOR_EACH_OF_8_LIFTS",
            "abstract_cosets_complete": True,
            "literal_word_gate": "producer must supply one word per key; checker must replay G36, PSL(2,8), Q2, both hexagons, charming, onto, and Dpap from that same word",
            "may_emit_pentagon_outcome_before_literal_word_replay": False,
        },
    }


def build_baseline() -> dict[str, object]:
    v2_payload = bind_file(V2_BASELINE_PATH, V2_BASELINE_BYTES, V2_BASELINE_SHA256)
    v2_baseline = json.loads(v2_payload)
    v2_self_digest = v2_baseline.pop("self_digest_sha256")
    if digest(v2_baseline) != v2_self_digest:
        raise AssertionError("frozen v2 baseline self-digest mismatch")

    k36 = json.loads(bind_file(K36_PATH, K36_BYTES, K36_SHA256))
    ns4 = json.loads(bind_file(NS4_PATH, NS4_BYTES, NS4_SHA256))
    bind_file(PAPER_DIH_PATH, PAPER_DIH_BYTES, PAPER_DIH_SHA256)
    bind_file(PAPER_GTSH_PATH, PAPER_GTSH_BYTES, PAPER_GTSH_SHA256)
    q0 = json.loads(bind_file(v2.Q0_PATH, v2.Q0_BYTES, v2.Q0_SHA256))

    if k36["target"]["id"] != "K36" or k36["target"]["invariants"] != {
        "index_PB3": 23328,
        "index_B3": 139968,
        "N_ord": 36,
        "derived_order": 1458,
    }:
        raise AssertionError("K36 frozen invariant mismatch")
    if k36["counts"]["raw_candidates"] != 34992 or k36["counts"]["kernel_cert_fail"] != 0:
        raise AssertionError("K36 frozen isolation receipt mismatch")
    ns4_values = ns4["a1_a3_independent_reexecution"]
    if (ns4_values["candidate_total"], ns4_values["shadow_total"], ns4_values["kernel_trivial_count"], ns4_values["all_kernel_trivial"]) != (3024, 54, 54, True):
        raise AssertionError("NS4 frozen isolation receipt mismatch")

    g36_representatives, _ = enumerate_g36()
    g36_elements = sorted(g36_representatives)
    if len(g36_elements) != 23328 or g_order(36, G36_X) != 36 or g_order(36, G36_Y) != 36:
        raise AssertionError("G36 reconstruction mismatch")
    commutator = g_mul(36, g_mul(36, g_inv(36, G36_X), g_inv(36, G36_Y)), g_mul(36, G36_X, G36_Y))
    conjugates = {g_mul(36, g_mul(36, g_inv(36, value), commutator), value) for value in g36_elements}
    g36_derived = subgroup_g36(list(conjugates))
    if len(g36_derived) != 1458:
        raise AssertionError("G36 derived subgroup mismatch")

    row_seed = v2_baseline["pinned_Q0_and_containment"]["row36_seed"]
    q0_pin = v2_baseline["pinned_Q0_and_containment"]["pinned_Q0"]
    if q0_pin["marked_orders"] != [18, 18] or not row_seed["zero_based_row"] == 36:
        raise AssertionError("M row36/N_ord=18 pin mismatch")
    roof_key = row_seed["roof_key"]
    if roof_key[0] != 0 or roof_key[2] != list(range(1, 10)):
        raise AssertionError("row36 target is not m=0 with identity PSL coordinate")
    target_g9 = tuple(value for pair in roof_key[1] for value in pair)

    def reduce_g36_to_g9(value: tuple[int, ...]) -> tuple[int, ...]:
        out = []
        for i in (0, 2, 4):
            out.extend((value[i] % 9, value[i + 1]))
        return tuple(out)

    g36_lifts = sorted(value for value in g36_elements if reduce_g36_to_g9(value) == target_g9)
    if len(g36_lifts) != 8:
        raise AssertionError("exact row36 G36/G9 lift count mismatch")

    ns4_replay = ns4_independent_replay(q0)
    if ns4_replay["settled_shadow_count"] != ns4_values["shadow_total"]:
        raise AssertionError("independent NS4 replay disagrees with frozen receipt")

    p2 = common_quotient_and_fibre(2, g36_lifts)
    p3 = common_quotient_and_fibre(3, g36_lifts)
    if p2["row36_raw_fibre"]["formula_count"] != 64:
        raise AssertionError("p=2 full row36 raw fibre count mismatch")
    if p3["row36_raw_fibre"]["formula_count"] != 34992:
        raise AssertionError("p=3 full row36 raw fibre count mismatch")

    baseline = {
        "schema": "d972-pent-interleave-independent-checker-baseline-v3",
        "date": "2026-08-24",
        "author_role": "independent Luna checker",
        "firewall": {
            "stage0_producer_source_opened_or_imported": False,
            "stage0_producer_helper_opened_or_imported": False,
            "stage0_producer_report_opened": False,
            "stage0_producer_receipt_opened": False,
            "stage0_producer_manifest_opened": False,
            "stage": "STOPPED_BEFORE_IMMUTABLE_STAGE0_RECEIPT_HANDOFF",
        },
        "lineage": {
            "v2_checker": {"path": V2_PATH.relative_to(ROOT).as_posix(), "bytes": V2_BYTES, "sha256": V2_SHA256},
            "v2_baseline": {"path": V2_BASELINE_PATH.relative_to(ROOT).as_posix(), "bytes": V2_BASELINE_BYTES, "sha256": V2_BASELINE_SHA256, "self_digest_sha256": v2_self_digest},
            "v2_semantics_retained_without_relaxation": True,
        },
        "paper_pins_visually_checked": [
            {"path": PAPER_DIH_PATH.relative_to(ROOT).as_posix(), "bytes": PAPER_DIH_BYTES, "sha256": PAPER_DIH_SHA256, "pdf_pages": [17, 18], "result": "Lemma 4.2 and Theorem 4.3: K^(36) is isolated"},
            {"path": PAPER_GTSH_PATH.relative_to(ROOT).as_posix(), "bytes": PAPER_GTSH_BYTES, "sha256": PAPER_GTSH_SHA256, "pdf_pages": [20, 21], "result": "Definition 3.13 and Propositions 3.14/3.15; intersection of isolated objects is isolated"},
        ],
        "accepted_preexisting_evidence_pins": {
            "K36": {"path": K36_PATH.relative_to(ROOT).as_posix(), "bytes": K36_BYTES, "sha256": K36_SHA256},
            "NS4": {"path": NS4_PATH.relative_to(ROOT).as_posix(), "bytes": NS4_BYTES, "sha256": NS4_SHA256},
            "Q0": {"path": v2.Q0_PATH.relative_to(ROOT).as_posix(), "bytes": v2.Q0_BYTES, "sha256": v2.Q0_SHA256},
        },
        "isolation_proof": {
            "K36": "isolated by 2405.11725 Theorem 4.3 (paper pages 17-18); frozen 216-shadow receipt agrees",
            "NS4": {
                "isolated": True,
                "reason": "complete independent permutation replay: every one of 54 shadows is a well-defined onto endomorphism of the marked finite quotient and hence an automorphism",
                "independent_replay": ns4_replay,
            },
            "K1": "K1=K^(36) cap N_S4 is isolated by 2401.06870 Proposition 3.15",
            "D4p": {
                "isolated_for_each_prime": True,
                "proof": [
                    "D4_p(PB3)=product_{i*p^j>=4} gamma_i(PB3)^(p^j) is fully invariant and finite index",
                    "PB3 is characteristic in B3, so D4_p(PB3) is B3-normal and is an NFI object",
                    "a target shadow restricts to the PB3 endomorphism x->x^(2m+1), y->f^-1 y^(2m+1) f, c->c^(2m+1)",
                    "full invariance makes this descend to PB3/D4_p; onto on a finite quotient makes it an automorphism, so its source kernel is exactly D4_p",
                ],
            },
            "Jp": "J_p=K1 cap D4_p(PB3) is isolated by Proposition 3.15",
            "diamond": "because J_p is already isolated, its connected component has the single object J_p; hence J_p^diamond=J_p and there is no index change",
        },
        "K1_marked_quotient": {
            "G36": {
                "construction": "subgroup of D36^3 generated by x=(r,s,s), y=(rs,r,rs)",
                "order": len(g36_elements),
                "marked_orders": [g_order(36, G36_X), g_order(36, G36_Y)],
                "derived_order": len(g36_derived),
                "abelianization_order": len(g36_elements) // len(g36_derived),
                "solvable": True,
            },
            "P": {"isomorphism_type": "PSL(2,8)", "order": 504, "perfect": True},
            "direct_product_proof": "the marked image is subdirect in solvable G36 times perfect simple P; Goursat's common quotient is both solvable and perfect, hence trivial",
            "PB3_over_K1_order": 23328 * 504,
            "F2_over_K1F2_order": 23328 * 504,
            "N_ord": 36,
            "central_c_killed": True,
            "exact_row36_G36_lifts": g36_lifts,
            "exact_row36_G36_lifts_sha256": digest(g36_lifts),
        },
        "prime_refinements": {"2": p2, "3": p3},
        "claim_cover_pre_receipt": {
            "token": "CLAIM-COVER-PENT-CANARY-2-PREFLIGHT-V3",
            "p2_formula_materialized_evaluated_unique": [64, 64, 64, 64],
            "p3_formula_materialized_evaluated_unique": [34992, 34992, 34992, 34992],
            "literal_word_gate_pending": True,
            "hexagon_charming_onto_Dpap_pending": True,
            "may_emit_scoped_pentagon_or_rung_outcome": False,
        },
        "routing": {
            "blindness_is_prime_local": True,
            "p2_does_not_imply_p3_or_all_class3_primes": True,
            "canary_receipt_may_not_name_K2": True,
            "K2_requires_parent_isolation_cost_fairness_adjudication": True,
            "ladder": "PROVISIONAL_UNFROZEN",
        },
        "first_missing_datum": "IMMUTABLE_STAGE0_PRODUCER_RECEIPT_AND_MANIFEST_PATHS_BYTES_SHA256",
        "terminal_token": "V3_ISOLATION_AND_FULL_RAW_FIBRES_FROZEN__STOPPED_AT_RECEIPT_FIREWALL",
    }
    baseline["self_digest_sha256"] = digest({key: value for key, value in baseline.items() if key != "self_digest_sha256"})
    return baseline


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline-out", type=pathlib.Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    try:
        baseline = build_baseline()
        payload = canonical_bytes(baseline) + b"\n"
        args.baseline_out.parent.mkdir(parents=True, exist_ok=True)
        if args.baseline_out.exists() and args.baseline_out.read_bytes() != payload:
            raise RuntimeError("REFUSE_OVERWRITE_DIFFERENT_V3_BASELINE")
        args.baseline_out.write_bytes(payload)
        print(json.dumps({
            "baseline": str(args.baseline_out),
            "bytes": len(payload),
            "runtime_seconds": round(time.perf_counter() - started, 6),
            "sha256": hashlib.sha256(payload).hexdigest(),
            "status": baseline["terminal_token"],
        }, sort_keys=True))
        return 0
    except Exception as exc:
        print(f"CHECKER_V3_FAIL_CLOSED:{type(exc).__name__}:{exc}", file=__import__("sys").stderr)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
