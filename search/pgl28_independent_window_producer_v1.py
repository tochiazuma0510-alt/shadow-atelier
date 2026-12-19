#!/usr/bin/env python3
"""Exact producer for the preregistered PGammaL(2,8) independent window.

This is deliberately self-contained.  It does not import a checker or any
search helper.  Permutations use GAP's right-action product convention:
``p*q`` means first ``p``, then ``q``.
"""

from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from collections import Counter, deque
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "search/pgl28_independent_window_producer_v1.py"
PREREG = ROOT / "search/certs/pgl28_independent_window_preregistration_v1_20260823.json"
RECEIPT = ROOT / "search/certs/pgl28_independent_window_receipt_v1_20260823.json"
MANIFEST = ROOT / "search/certs/pgl28_independent_window_execution_manifest_v1_20260823.json"

EXPECTED_PINS = {
    "ops/inbox_codex/sol_task_159i_idx3_unblock_psl_select.txt": (3592, "4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b"),
    "search/week3-psl-common.g": (22184, "e48e50d55562983415b5691d07e3d893182620b1f73b8fe35ea77815ad9695c4"),
    "search/week3-battery-common.g": (35094, "aadf1afa5e1a171d10d0aa1f9657e823cad669b960e08da7b9e7618f2ea4f998"),
    "search/week3-psl-S4.g": (1361, "72cc07454d35d1d371d095f5fa6b0c7044bdd8b509d4bfeceaaa482b6479a9f7"),
    "certificates/K9.v1.json": (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    "certificates/S4.v2.json": (287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    "search/certs/s4_settled54_v2_20260812.json": (9674, "6975c6863fda385f7f95e873094d85613c1a36047a069485078eee5011c7df38"),
    "search/certs/b3_gentle_source_census_preflight_v1_20260823.json": (887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json": (4931, "e308a71323dc429d771d7fb86f507b3c17936716505dd6ca3ee3fbfdeecf7f4e"),
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pin(path: Path) -> dict:
    data = path.read_bytes()
    return {"path": path.relative_to(ROOT).as_posix(), "bytes": len(data), "sha256": sha256_bytes(data)}


def canonical_bytes(obj: object) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def write_json(path: Path, obj: object) -> None:
    path.write_bytes(canonical_bytes(obj))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


# GF(8) = F2[a]/(a^3+a+1), bit encoding b0+2*b1+4*b2.
def gf_add(a: int, b: int) -> int:
    return a ^ b


def gf_mul(a: int, b: int) -> int:
    raw = 0
    for i in range(3):
        if (b >> i) & 1:
            raw ^= a << i
    # x^3+x+1 is binary 0b1011.
    for i in (4, 3):
        if (raw >> i) & 1:
            raw ^= 0b1011 << (i - 3)
    return raw


def gf_pow(a: int, n: int) -> int:
    out = 1
    base = a
    while n:
        if n & 1:
            out = gf_mul(out, base)
        base = gf_mul(base, base)
        n >>= 1
    return out


def gf_inv(a: int) -> int:
    require(a != 0, "zero has no GF(8) inverse")
    return gf_pow(a, 6)


Perm = tuple[int, ...]
IDENTITY: Perm = tuple(range(9))


def pmul(p: Perm, q: Perm) -> Perm:
    """GAP/right-action product: first p, then q."""
    return tuple(q[p[i]] for i in range(9))


def pinv(p: Perm) -> Perm:
    out = [0] * 9
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def ppow(p: Perm, n: int) -> Perm:
    if n < 0:
        return ppow(pinv(p), -n)
    out = IDENTITY
    base = p
    while n:
        if n & 1:
            out = pmul(out, base)
        base = pmul(base, base)
        n >>= 1
    return out


def porder(p: Perm) -> int:
    seen = [False] * 9
    out = 1
    for i in range(9):
        if not seen[i]:
            j = i
            length = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                length += 1
            out = math.lcm(out, length)
    return out


def conj(g: Perm, h: Perm) -> Perm:
    """GAP h^-1*g*h."""
    return pmul(pmul(pinv(h), g), h)


def commutator(a: Perm, b: Perm) -> Perm:
    return pmul(pmul(pmul(pinv(a), pinv(b)), a), b)


def subgroup(generators: Iterable[Perm], stop_at: int | None = None) -> set[Perm]:
    moves = []
    for g in generators:
        if g not in moves:
            moves.append(g)
        gi = pinv(g)
        if gi not in moves:
            moves.append(gi)
    seen = {IDENTITY}
    queue = deque([IDENTITY])
    while queue:
        h = queue.popleft()
        for g in moves:
            hg = pmul(h, g)
            if hg not in seen:
                seen.add(hg)
                if stop_at is not None and len(seen) > stop_at:
                    return seen
                queue.append(hg)
    return seen


def canonical_matrix(matrix: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    first = next(x for x in matrix if x != 0)
    scale = gf_inv(first)
    return tuple(gf_mul(x, scale) for x in matrix)


def matrix_det(matrix: tuple[int, int, int, int]) -> int:
    a, b, c, d = matrix
    return gf_add(gf_mul(a, d), gf_mul(b, c))


def matrix_perm(matrix: tuple[int, int, int, int]) -> Perm:
    a, b, c, d = matrix
    images = [0] * 9
    images[0] = 0 if c == 0 else 1 + gf_mul(a, gf_inv(c))
    for x in range(8):
        num = gf_add(gf_mul(a, x), b)
        den = gf_add(gf_mul(c, x), d)
        images[1 + x] = 0 if den == 0 else 1 + gf_mul(num, gf_inv(den))
    return tuple(images)


def enumerate_pgl() -> dict[Perm, tuple[int, int, int, int]]:
    out: dict[Perm, tuple[int, int, int, int]] = {}
    seen_matrices: set[tuple[int, int, int, int]] = set()
    for a in range(8):
        for b in range(8):
            for c in range(8):
                for d in range(8):
                    matrix = (a, b, c, d)
                    if matrix_det(matrix) == 0:
                        continue
                    normalized = canonical_matrix(matrix)
                    if normalized in seen_matrices:
                        continue
                    seen_matrices.add(normalized)
                    perm = matrix_perm(normalized)
                    require(perm not in out, "two normalized PGL matrices induce the same permutation")
                    out[perm] = normalized
    require(len(seen_matrices) == len(out) == 504, "PGL(2,8) enumeration did not have order 504")
    return out


def cycle_perm(cycles: list[tuple[int, ...]], degree: int = 9) -> Perm:
    out = list(range(degree))
    for cyc in cycles:
        for i, x in enumerate(cyc):
            out[x] = cyc[(i + 1) % len(cyc)]
    return tuple(out)


def matrix_json(matrix: tuple[int, int, int, int]) -> list[list[int]]:
    return [[matrix[0], matrix[1]], [matrix[2], matrix[3]]]


def semilinear_json(perm: Perm, reps: dict[Perm, tuple[int, tuple[int, int, int, int]]]) -> dict:
    exponent, matrix = reps[perm]
    return {"pgl_matrix": matrix_json(matrix), "frobenius_exponent_after_matrix": exponent, "images": list(perm)}


def stage_component(
    f: Perm,
    m: int,
    x: Perm,
    y: Perm,
    s: Perm,
    t: Perm,
    e_order: int,
) -> str:
    theta_f = conj(f, s)
    # AbstractProd([f,theta(f)]) = theta(f)*f in GAP convention.
    if pmul(theta_f, f) != IDENTITY:
        return "H10_FAIL"
    ymf = pmul(f, ppow(y, m))  # AbstractProd([y^m,f]) = f*y^m.
    tau_ymf = conj(ymf, t)
    tau2_ymf = conj(tau_ymf, t)
    # AbstractProd([tau2,tau1,ymf]) = ymf*tau1*tau2.
    if pmul(pmul(ymf, tau_ymf), tau2_ymf) != IDENTITY:
        return "H11_FAIL"
    u = 2 * m + 1
    gen_a = ppow(x, u)
    # AbstractProd([f^-1,y^u,f]) = f*y^u*f^-1.
    gen_b = pmul(pmul(f, ppow(y, u)), pinv(f))
    if len(subgroup([gen_a, gen_b], stop_at=e_order)) != e_order:
        return "GEN_FAIL"
    return "PASS"


def hash_records(records: Iterable[dict]) -> str:
    h = hashlib.sha256()
    for record in records:
        h.update(canonical_bytes(record))
    return h.hexdigest()


def main() -> int:
    started = time.perf_counter()

    checked_pins = []
    for rel, (expected_bytes, expected_sha) in EXPECTED_PINS.items():
        actual = pin(ROOT / rel)
        require(actual["bytes"] == expected_bytes and actual["sha256"] == expected_sha, f"input pin mismatch: {rel}")
        checked_pins.append(actual)
    prereg_pin = pin(PREREG)
    prereg = json.loads(PREREG.read_text(encoding="utf-8"))
    require(prereg["status"] == "FROZEN_BEFORE_EXECUTION", "preregistration status is not frozen")
    require(prereg["FRAME"] == "B3_GENTLE" and prereg["DIR"] == "SURVIVAL_TEST_IN_STRICT_INDEPENDENT_INTERSECTION", "FRAME/DIR mismatch")

    # Field controls.
    require(gf_mul(2, 2) == 4 and gf_mul(4, 2) == 3, "GF8 polynomial control a^3=a+1 failed")
    require(all(gf_mul(a, gf_inv(a)) == 1 for a in range(1, 8)), "GF8 inverse control failed")
    field_table_digest = sha256_bytes(canonical_bytes([[gf_mul(a, b) for b in range(8)] for a in range(8)]))

    pgl = enumerate_pgl()
    frobenius: Perm = tuple([0] + [1 + gf_mul(x, x) for x in range(8)])
    require(porder(frobenius) == 3, "Frobenius does not have order 3")

    semilinear_reps: dict[Perm, tuple[int, tuple[int, int, int, int]]] = {}
    frob_cosets: dict[int, set[Perm]] = {0: set(), 1: set(), 2: set()}
    for exponent in range(3):
        fe = ppow(frobenius, exponent)
        for p, matrix in pgl.items():
            semiperm = pmul(p, fe)
            require(semiperm not in semilinear_reps, "semilinear normal forms are not unique")
            semilinear_reps[semiperm] = (exponent, matrix)
            frob_cosets[exponent].add(semiperm)
    elements = sorted(semilinear_reps)
    element_set = set(elements)
    require(len(elements) == 1512, "PGammaL enumeration did not have order 1512")
    require(all(len(frob_cosets[e]) == 504 for e in range(3)), "Frobenius coset size mismatch")
    require(set(pgl) == frob_cosets[0], "exponent-zero coset differs from PGL")
    # The exponent map must be a homomorphism.  Full 1512^2 checking is small and closes the coset law.
    for left in elements:
        e_left = semilinear_reps[left][0]
        for right in elements:
            product = pmul(left, right)
            require(product in element_set, "semilinear set is not closed")
            require(semilinear_reps[product][0] == (e_left + semilinear_reps[right][0]) % 3, "Frobenius exponent is not a homomorphism")

    # A5 word-convention calibration, zero-based version of GAP's (1,3,2,4,5),(1,3,4,5,2).
    a5x = cycle_perm([(0, 2, 1, 3, 4)])
    a5y = cycle_perm([(0, 2, 3, 4, 1)])
    a5_expected = cycle_perm([(0, 1, 3)])
    a5_observed = pmul(pinv(a5x), a5y)
    require(a5_observed == a5_expected, "A5 right-action word-convention calibration failed")

    s_candidates = [g for g in elements if porder(g) == 2]
    t_candidates = [g for g in elements if porder(g) == 3]
    require(s_candidates == sorted(s_candidates) and t_candidates == sorted(t_candidates), "candidate sorting failed")

    tested_pairs = 0
    order_gate = 0
    triangle_gate = 0
    generation_gate = 0
    selected: tuple[Perm, Perm, Perm, Perm, Perm, Perm, Perm] | None = None
    for s in s_candidates:
        for t in t_candidates:
            tested_pairs += 1
            w = pmul(s, pinv(t))
            if porder(w) not in (9, 18):
                continue
            x = ppow(w, 2)
            if porder(x) != 9:
                continue
            order_gate += 1
            y = conj(x, s)
            y_via_t = conj(x, t)
            z = conj(x, ppow(t, 2))
            w2 = pmul(pinv(t), s)
            if not (y == y_via_t and pmul(pmul(z, y), x) == IDENTITY and ppow(w2, 2) == y):
                continue
            triangle_gate += 1
            if len(subgroup([s, t], stop_at=1512)) != 1512:
                continue
            if len(subgroup([x, y], stop_at=1512)) != 1512:
                continue
            generation_gate += 1
            selected = (s, t, w, x, y, z, w2)
            break
        if selected is not None:
            break

    require(selected is not None, "PGL28_MARKING_NOT_FOUND")
    s, t, w, x, y, z, w2 = selected

    # Exact B3 stability: theta and tau are the displayed inner automorphisms of the full E.
    theta_images = (conj(x, s), conj(y, s))
    tau_images = (conj(x, t), conj(y, t))
    require(theta_images == (y, x), "theta witness fails on marked generators")
    require(tau_images == (y, z), "tau witness fails on marked generators")
    require(ppow(s, 2) == IDENTITY and ppow(t, 3) == IDENTITY, "inner automorphism order witness failed")

    # Derived subgroup: normal closure of [X,Y] in <X,Y>, compared elementwise to exponent zero.
    comm = commutator(x, y)
    orbit = {comm}
    queue = deque([comm])
    conjugators = [x, y, pinv(x), pinv(y)]
    while queue:
        h = queue.popleft()
        for generator in conjugators:
            image = conj(h, generator)
            if image not in orbit:
                orbit.add(image)
                queue.append(image)
    derived = subgroup(sorted(orbit))
    require(len(derived) == 504, "derived subgroup does not have order 504")
    require(derived == frob_cosets[0], "derived subgroup differs from Frobenius-exponent-zero subgroup")
    derived_elements = sorted(derived)

    charming = [0, 2, 3, 5, 6, 8]
    require(charming == [m for m in range(9) if math.gcd(2 * m + 1, 9) == 1], "charming set mismatch")

    component_counts: dict[int, Counter[str]] = {m: Counter() for m in charming}
    component_pass: dict[int, list[Perm]] = {m: [] for m in charming}
    component_stage: dict[tuple[int, Perm], str] = {}
    component_hasher = hashlib.sha256()
    for m in charming:
        for f in derived_elements:
            stage = stage_component(f, m, x, y, s, t, 1512)
            component_counts[m][stage] += 1
            component_stage[(m, f)] = stage
            if stage == "PASS":
                component_pass[m].append(f)
            component_hasher.update(canonical_bytes({"m": m, "f_images": list(f), "stage": stage}))
    require(sum(sum(c.values()) for c in component_counts.values()) == 3024, "component CLAIM-COVER count mismatch")

    component_rows = []
    for m in charming:
        for index, f in enumerate(component_pass[m], 1):
            component_rows.append({
                "component_id": f"E{m}-{index:04d}",
                "m_mod_9": m,
                "f": semilinear_json(f, semilinear_reps),
                "stage": "PASS",
            })

    base_path = ROOT / "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
    base = json.loads(base_path.read_text(encoding="utf-8"))
    checker = json.loads((ROOT / "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json").read_text(encoding="utf-8"))
    require(checker["status"] == "PASS" and checker["terminal_token"] == "B3_SURVIVES_IN_NAMED_K", "accepted target roster checker is not PASS")
    target_roster = base["target_roster"]
    require(len(target_roster) == 972 and len({r["target_id"] for r in target_roster}) == 972, "target roster is not 972 unique rows")
    target_m_hist = Counter(int(r["m_mod_9"]) for r in target_roster)
    require(target_m_hist == Counter({m: 162 for m in charming}), "target roster is not 162 rows per charming residue")
    target_roster_canonical_sha = sha256_bytes(canonical_bytes(target_roster))

    joined_counts: Counter[str] = Counter()
    joined_per_m: dict[int, Counter[str]] = {m: Counter() for m in charming}
    fibres = []
    joined_hasher = hashlib.sha256()
    for target in sorted(target_roster, key=lambda row: row["target_id"]):
        m = int(target["m_mod_9"])
        fibre_size = 0
        for f in derived_elements:
            stage = component_stage[(m, f)]
            joined_counts[stage] += 1
            joined_per_m[m][stage] += 1
            if stage == "PASS":
                fibre_size += 1
            joined_hasher.update(canonical_bytes({
                "target_id": target["target_id"],
                "m_mod_9": m,
                "f_images": list(f),
                "stage": stage,
            }))
        fibres.append({"target_id": target["target_id"], "m_mod_9": m, "fibre_size": fibre_size})
    require(sum(joined_counts.values()) == 489888, "joined CLAIM-COVER count mismatch")
    require(len(fibres) == 972, "fibre vector coverage mismatch")
    fibre_vector_sha = sha256_bytes(canonical_bytes(fibres))
    surviving_targets = sum(row["fibre_size"] > 0 for row in fibres)
    source_gt_rows = sum(row["fibre_size"] for row in fibres)

    # Strictness calculation.  The target quotient is G9 x PSL(2,8):
    # G9 has order 2916 and derived order 729, hence abelianization order 4;
    # its PSL factor is perfect.  E's only nontrivial proper quotient is C3.
    # PSL is a subgroup, not a quotient, of E.  An E quotient is also impossible:
    # the direct PSL factor's centralizer in E is trivial and G9 is solvable.
    target_order = 1_469_664
    e_order = 1512
    joint_order = target_order * e_order
    raw_cardinality = 18 * joint_order
    require(joint_order == 2_222_131_968 and raw_cardinality == 39_998_375_424, "strictness arithmetic mismatch")

    all_targets_survive = surviving_targets == 972
    terminal = "PGL28_INDEPENDENT_WINDOW_SURVIVES" if all_targets_survive else "PGL28_INDEPENDENT_WINDOW_DIES"

    per_m = []
    for m in charming:
        per_m.append({
            "m_mod_9": m,
            "target_rows": target_m_hist[m],
            "component_stages": {k: component_counts[m][k] for k in ("H10_FAIL", "H11_FAIL", "GEN_FAIL", "PASS")},
            "component_pass_rows": len(component_pass[m]),
            "joined_stages": {k: joined_per_m[m][k] for k in ("H10_FAIL", "H11_FAIL", "GEN_FAIL", "PASS")},
            "source_GT_rows": target_m_hist[m] * len(component_pass[m]),
        })

    controls = {
        "gf8_a_squared": gf_mul(2, 2),
        "gf8_a_cubed": gf_mul(gf_mul(2, 2), 2),
        "gf8_expected_a_plus_1": 3,
        "gf8_table_sha256": field_table_digest,
        "PGL_order": len(pgl),
        "PGammaL_order": len(elements),
        "frobenius_order": porder(frobenius),
        "frobenius_coset_sizes": {str(e): len(frob_cosets[e]) for e in range(3)},
        "full_coset_multiplication_pairs_checked": len(elements) ** 2,
        "A5_word_convention": {"observed_images": list(a5_observed), "expected_images": list(a5_expected), "pass": a5_observed == a5_expected},
        "omit_one_frobenius_coset_mutant_size": len(frob_cosets[0] | frob_cosets[1]),
        "omit_one_frobenius_coset_mutant_rejected": len(frob_cosets[0] | frob_cosets[1]) != 1512,
        "settled_filter_used": False,
        "arithmetic_subset_filter_used": False,
        "early_stop_used": False,
    }

    elapsed = time.perf_counter() - started
    script_pin = pin(SCRIPT)
    receipt = {
        "schema": "pgl28-independent-window-producer-receipt/v1",
        "date": "2026-08-23",
        "artifact_kind": "producer-only exact finite census",
        "FRAME": "B3_GENTLE",
        "DIR": "SURVIVAL_TEST_IN_STRICT_INDEPENDENT_INTERSECTION",
        "terminal_token": terminal,
        "producer_observation": terminal,
        "scope": "One PGammaL(2,8) independent-intersection window; no arithmetic prediction, Ihara/B4/genuine claim, second-window execution, or Lean verification.",
        "type_ruling": {
            "construction": "K_PGammaL=M intersection N_E",
            "E": "PGammaL(2,8)",
            "not_a_PSL_lift": True,
            "natural_epimorphism_PGammaL_to_PSL": False,
            "arithmetic_prediction": "NONE",
        },
        "preregistration": prereg_pin,
        "producer": script_pin,
        "input_pins": checked_pins,
        "field_and_group": {
            "field": "F2[a]/(a^3+a+1)",
            "basis": ["1", "a", "a^2"],
            "projective_point_order": prereg["frozen_field_and_encoding"]["projective_point_order"],
            "frobenius": {"images": list(frobenius), "order": porder(frobenius)},
            "PGL_order": len(pgl),
            "PGammaL_order": len(elements),
            "PGammaL_elements_sha256": sha256_bytes(canonical_bytes([list(g) for g in elements])),
            "derived_order": len(derived),
            "derived_equals_frobenius_exponent_zero": derived == frob_cosets[0],
            "derived_elements_sha256": sha256_bytes(canonical_bytes([list(g) for g in derived_elements])),
            "derived_normal_generator_conjugacy_orbit_size": len(orbit),
            "quotient_exponent_homomorphism": "C3",
        },
        "lex_marking": {
            "selection_key": "(S_images,T_images)",
            "order_2_candidates": len(s_candidates),
            "order_3_candidates": len(t_candidates),
            "candidate_pairs_in_full_ordered_universe": len(s_candidates) * len(t_candidates),
            "prefix_pairs_tested_through_selection": tested_pairs,
            "order_gate_prefix_pass": order_gate,
            "triangle_gate_prefix_pass": triangle_gate,
            "generation_gate_prefix_pass": generation_gate,
            "lex_first_proved_by_exhaustive_prefix": True,
            "S": semilinear_json(s, semilinear_reps),
            "T": semilinear_json(t, semilinear_reps),
            "W_images": list(w),
            "X_images": list(x),
            "Y_images": list(y),
            "Z_images": list(z),
            "w2_images": list(w2),
            "orders": {"S": porder(s), "T": porder(t), "W": porder(w), "X": porder(x), "Y": porder(y), "Z": porder(z), "w2": porder(w2)},
            "field_quotient_exponents": {"S": semilinear_reps[s][0], "T": semilinear_reps[t][0], "W": semilinear_reps[w][0], "X": semilinear_reps[x][0], "Y": semilinear_reps[y][0]},
            "generation": {"S_T": len(subgroup([s, t])), "X_Y": len(subgroup([x, y]))},
            "triangle_relations": {"Y_eq_SinvXS": True, "Y_eq_TinvXT": True, "Z_Y_X_eq_1": True, "w2_squared_eq_Y": True},
        },
        "B3_stability_and_core": {
            "theta": {"witness": "conjugation by S", "X_image": "Y", "Y_image": "X", "automorphism": True},
            "tau": {"witness": "conjugation by T", "X_image": "Y", "Y_image": "Z", "automorphism": True},
            "kernel_B3_stable": True,
            "Core_B3_N_E_equals_N_E": True,
            "old_costs_invalidated": False,
        },
        "strictness": {
            "target_quotient": "G9 x PSL(2,8)",
            "target_F2_quotient_order": target_order,
            "E_order": e_order,
            "goursat_no_common_quotient": {
                "result": True,
                "facts": [
                    "E'=PSL(2,8), E/E'=C3, and PSL is a subgroup rather than a quotient of E",
                    "G9 has order 2916 and derived order 729, hence abelianization order 4",
                    "the target PSL factor is perfect",
                    "an E quotient of the direct product is excluded because G9 is solvable and C_E(PSL)=1",
                ],
            },
            "source_joint_image": "(G9 x PSL(2,8)) x PGammaL(2,8)",
            "ratio_M_over_K_in_F2": e_order,
            "source_F2_quotient_order": joint_order,
            "raw_cartesian_cardinality": raw_cardinality,
            "cost_recomputed": False,
        },
        "component_census": {
            "derived_f_values": len(derived_elements),
            "charming_set": charming,
            "candidate_total": 3024,
            "candidate_stream_order": "m ascending, then f image tuple lexicographic",
            "candidate_stream_sha256": component_hasher.hexdigest(),
            "stage_totals": dict(sorted(sum((component_counts[m] for m in charming), Counter()).items())),
            "pass_rows": len(component_rows),
            "pass_roster_sha256": sha256_bytes(canonical_bytes(component_rows)),
            "pass_roster": component_rows,
        },
        "joined_census": {
            "target_roster_source": pin(base_path),
            "accepted_independent_checker": pin(ROOT / "crosscheck/verdicts/b3_gentle_source_census_v1_20260823.json"),
            "target_rows": len(target_roster),
            "target_roster_canonical_sha256": target_roster_canonical_sha,
            "target_m_histogram": {str(k): target_m_hist[k] for k in charming},
            "candidate_total": sum(joined_counts.values()),
            "candidate_stream_order": "target_id lexicographic, then f image tuple lexicographic",
            "candidate_stream_sha256": joined_hasher.hexdigest(),
            "stage_totals": dict(sorted(joined_counts.items())),
            "source_GT_rows": source_gt_rows,
            "surviving_targets": surviving_targets,
            "dead_targets": 972 - surviving_targets,
            "all_972_targets_survive": all_targets_survive,
            "fibre_vector_sha256": fibre_vector_sha,
            "fibre_size_histogram": {str(k): v for k, v in sorted(Counter(row["fibre_size"] for row in fibres).items())},
            "fibre_vector": fibres,
            "per_m": per_m,
        },
        "CLAIM-COVER-1": {
            "all_E_elements": len(elements),
            "all_derived_elements": len(derived_elements),
            "component_candidates_accounted": sum(sum(c.values()) for c in component_counts.values()),
            "component_candidates_required": 3024,
            "target_rows_accounted": len(fibres),
            "target_rows_required": 972,
            "joined_candidates_accounted": sum(joined_counts.values()),
            "joined_candidates_required": 489888,
            "raw_members_accounted_by_exact_factorization": raw_cardinality,
            "raw_members_required": 39_998_375_424,
            "no_early_stop": True,
            "no_settled_filter": True,
            "no_arithmetic_subset_filter": True,
            "producer_closed": True,
            "independent_checker_closed": False,
            "first_missing_datum": "INDEPENDENT_CHECKER_REPLAY_OF_GROUP_MARKING_CORE_COMPONENT_AND_JOINED_CENSUS",
        },
        "controls_and_mutants": controls,
        "status": "PASS_PRODUCER_ONLY",
        "cross_checked": False,
        "verified": False,
        "runtime": {"wall_seconds": round(elapsed, 6), "python": sys.version.split()[0]},
    }
    write_json(RECEIPT, receipt)

    receipt_pin = pin(RECEIPT)
    manifest = {
        "schema": "pgl28-independent-window-execution-manifest/v1",
        "date": "2026-08-23",
        "command": "python search/pgl28_independent_window_producer_v1.py",
        "preregistration": prereg_pin,
        "producer": script_pin,
        "inputs": checked_pins,
        "outputs": [receipt_pin],
        "terminal_token": terminal,
        "claim_cover_closed_by_producer": True,
        "independent_checker_required": True,
        "cross_checked": False,
        "verified": False,
    }
    write_json(MANIFEST, manifest)

    print(f"PGL28_SUMMARY terminal={terminal} component_pass={len(component_rows)} source_GT_rows={source_gt_rows} surviving_targets={surviving_targets}/972")
    print(f"PGL28_MARKING S={list(s)} T={list(t)} ordW={porder(w)} ordX={porder(x)}")
    print(f"PGL28_COVER component=3024 joined={sum(joined_counts.values())} raw={raw_cardinality}")
    print(f"PGL28_RECEIPT {RECEIPT.relative_to(ROOT).as_posix()} sha256={receipt_pin['sha256']} bytes={receipt_pin['bytes']}")
    print(f"PGL28_MANIFEST {MANIFEST.relative_to(ROOT).as_posix()} sha256={pin(MANIFEST)['sha256']} bytes={pin(MANIFEST)['bytes']}")
    print("ALL_DONE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
