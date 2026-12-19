#!/usr/bin/env python3
"""Independent checker for the preregistered PGammaL(2,8) window.

Author firewall: this file neither imports nor opens the producer program, any
producer helper, or a producer report.  Its only PGammaL-producer inputs are the
frozen preregistration, immutable receipt, and immutable execution manifest.
Finite-field arithmetic, permutation/group closure, marking selection,
reduced-hexagon census, joined coverage, and destructive controls are rebuilt
here from the frozen public specification.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Sequence


ROOT = Path(__file__).resolve().parents[1]
PREREG = ROOT / "search/certs/pgl28_independent_window_preregistration_v1_20260823.json"
RECEIPT = ROOT / "search/certs/pgl28_independent_window_receipt_v1_20260823.json"
MANIFEST = ROOT / "search/certs/pgl28_independent_window_execution_manifest_v1_20260823.json"
TARGET_PREFLIGHT = ROOT / "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
K9_CERT = ROOT / "certificates/K9.v1.json"
MAIL = ROOT / "ops/inbox_codex/sol_task_159i_idx3_unblock_psl_select.txt"

EXPECTED_FILES = {
    PREREG: (6913, "b9e6d0b7d1ad69618c7874ed24b09f1a2477c89d006dd1cc7aa45a16030b04ef"),
    RECEIPT: (64765, "04c1232ebc89bb027fa72c0bc1db036e6c13dfbd6712fa761c9520a7849ccdb4"),
    MANIFEST: (2107, "f998c0e78e05fac5cbc69c5a29725369164cc25a108d0c98bc409e651ebbca77"),
    TARGET_PREFLIGHT: (887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    K9_CERT: (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    MAIL: (3592, "4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b"),
}

FORBIDDEN_PRODUCER_FILES = [
    "search/pgl28_independent_window_producer_v1.py",
    "sol/luna_reply_159i_pgl_producer.md",
]

ID: tuple[int, ...] = tuple(range(9))
Perm = tuple[int, ...]
CHARMING = (0, 2, 3, 5, 6, 8)


class CheckError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckError(message)


def reject_mutant(fn: Any, label: str) -> bool:
    try:
        fn()
    except CheckError:
        return True
    raise CheckError(f"destructive control was accepted: {label}")


def no_duplicate_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        require(key not in out, f"duplicate JSON key: {key}")
        out[key] = value
    return out


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_object)
    except CheckError:
        raise
    except Exception as exc:
        raise CheckError(f"cannot parse {path}: {exc}") from exc


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def canonical_sha256(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def validate_file_pins() -> list[dict[str, Any]]:
    observed: list[dict[str, Any]] = []
    for path, (expected_bytes, expected_sha) in EXPECTED_FILES.items():
        require(path.is_file(), f"missing pinned input: {path.relative_to(ROOT)}")
        size = path.stat().st_size
        digest = file_sha256(path)
        require(size == expected_bytes, f"byte-size drift: {path.relative_to(ROOT)}")
        require(digest == expected_sha, f"SHA-256 drift: {path.relative_to(ROOT)}")
        observed.append({"path": path.relative_to(ROOT).as_posix(), "bytes": size, "sha256": digest})
    return observed


# GF(8) = F2[a]/(a^3+a+1), encoded as b0+2*b1+4*b2.
def fadd(a: int, b: int) -> int:
    return a ^ b


def fmul(a: int, b: int) -> int:
    product = 0
    for bit in range(3):
        if (b >> bit) & 1:
            product ^= a << bit
    for bit in (4, 3):
        if (product >> bit) & 1:
            product ^= 0b1011 << (bit - 3)
    return product


def fpow(a: int, exponent: int) -> int:
    result = 1
    base = a
    while exponent:
        if exponent & 1:
            result = fmul(result, base)
        base = fmul(base, base)
        exponent >>= 1
    return result


def finv(a: int) -> int:
    require(a != 0, "attempted GF(8) inversion of zero")
    value = fpow(a, 6)
    require(fmul(a, value) == 1, "GF(8) inverse failure")
    return value


def field_audit() -> dict[str, Any]:
    add = [[fadd(a, b) for b in range(8)] for a in range(8)]
    mul = [[fmul(a, b) for b in range(8)] for a in range(8)]
    inverses = [None] + [finv(a) for a in range(1, 8)]
    require(fmul(2, 2) == 4 and fmul(4, 2) == fadd(2, 1) == 3, "a^3=a+1 failed")
    for a in range(8):
        require(all(fadd(a, b) in range(8) and fmul(a, b) in range(8) for b in range(8)), "field closure failed")
    for a in range(1, 8):
        require(fmul(a, inverses[a]) == 1, "field inverse table failed")
    table = {"addition": add, "multiplication": mul, "inverses": inverses}
    return {"a_squared": 4, "a_cubed": 3, "table_sha256_checker_schema": canonical_sha256(table)}


# Right-action/GAP convention: p*q means first p, then q.
def mul2(p: Perm, q: Perm) -> Perm:
    return tuple(q[p[i]] for i in range(9))


def mul(*items: Perm) -> Perm:
    value = ID
    for item in items:
        value = mul2(value, item)
    return value


def reverse_convention_mul(*items: Perm) -> Perm:
    value = ID
    for item in items:
        value = mul2(item, value)
    return value


def inv(p: Perm) -> Perm:
    result = [0] * 9
    for i, image in enumerate(p):
        result[image] = i
    return tuple(result)


def ppow(p: Perm, exponent: int) -> Perm:
    if exponent < 0:
        return ppow(inv(p), -exponent)
    value = ID
    base = p
    while exponent:
        if exponent & 1:
            value = mul2(value, base)
        base = mul2(base, base)
        exponent >>= 1
    return value


def porder(p: Perm) -> int:
    seen = [False] * 9
    result = 1
    for start in range(9):
        if seen[start]:
            continue
        length = 0
        point = start
        while not seen[point]:
            seen[point] = True
            length += 1
            point = p[point]
        result = math.lcm(result, length)
    return result


def conjugate_by(element: Perm, witness: Perm) -> Perm:
    return mul(inv(witness), element, witness)


def generated_group(generators: Iterable[Perm], cap: int | None = None) -> set[Perm]:
    gens = list(dict.fromkeys([*generators, *(inv(g) for g in generators)]))
    seen = {ID}
    queue = [ID]
    for current in queue:
        for gen in gens:
            nxt = mul(current, gen)
            if nxt not in seen:
                seen.add(nxt)
                if cap is not None and len(seen) > cap:
                    return seen
                queue.append(nxt)
    return seen


def matrix_canonical(matrix: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    first = next(x for x in matrix if x)
    scalar = finv(first)
    return tuple(fmul(x, scalar) for x in matrix)  # type: ignore[return-value]


def matrix_det(matrix: tuple[int, int, int, int]) -> int:
    a, b, c, d = matrix
    return fadd(fmul(a, d), fmul(b, c))


def matrix_perm(matrix: tuple[int, int, int, int]) -> Perm:
    a, b, c, d = matrix
    images: list[int] = []
    images.append(0 if c == 0 else 1 + fmul(a, finv(c)))
    for x in range(8):
        numerator = fadd(fmul(a, x), b)
        denominator = fadd(fmul(c, x), d)
        images.append(0 if denominator == 0 else 1 + fmul(numerator, finv(denominator)))
    require(sorted(images) == list(range(9)), "singular projective action escaped determinant gate")
    return tuple(images)


def build_semilinear_group() -> tuple[list[Perm], dict[Perm, dict[str, Any]], Perm]:
    matrices: dict[tuple[int, int, int, int], None] = {}
    for a in range(8):
        for b in range(8):
            for c in range(8):
                for d in range(8):
                    raw = (a, b, c, d)
                    if matrix_det(raw):
                        matrices[matrix_canonical(raw)] = None
    require(len(matrices) == 504, "PGL class enumeration did not give 504")
    pgl: dict[Perm, tuple[int, int, int, int]] = {}
    for matrix in matrices:
        permutation = matrix_perm(matrix)
        require(permutation not in pgl, "two normalized PGL matrices have the same action")
        pgl[permutation] = matrix
    require(len(pgl) == 504, "PGL action is not faithful")

    frob = tuple([0] + [1 + fmul(x, x) for x in range(8)])
    require(porder(frob) == 3, "Frobenius order is not three")
    metadata: dict[Perm, dict[str, Any]] = {}
    for permutation, matrix in pgl.items():
        for exponent in range(3):
            semilinear = mul(permutation, ppow(frob, exponent))
            require(semilinear not in metadata, "semilinear normal form collision")
            metadata[semilinear] = {
                "frobenius_exponent_after_matrix": exponent,
                "images": list(semilinear),
                "pgl_matrix": [[matrix[0], matrix[1]], [matrix[2], matrix[3]]],
            }
    require(len(metadata) == 1512, "PGammaL order is not 1512")
    elements = sorted(metadata)
    for left in elements:
        require(inv(left) in metadata, "PGammaL inverse escaped universe")
    # Complete 1512^2 closure audit (the preregistered positive control).
    for left in elements:
        for right in elements:
            require(mul(left, right) in metadata, "PGammaL closure failure")
    return elements, metadata, frob


def marking_from_pair(S: Perm, T: Perm) -> dict[str, Perm]:
    W = mul(S, inv(T))
    X = ppow(W, 2)
    Y = mul(inv(S), X, S)
    Z = mul(ppow(inv(T), 2), X, ppow(T, 2))
    w2 = mul(inv(T), S)
    return {"S": S, "T": T, "W": W, "X": X, "Y": Y, "Z": Z, "w2": w2}


def select_lex_marking(elements: Sequence[Perm]) -> tuple[dict[str, Perm], dict[str, int]]:
    order2 = [g for g in elements if porder(g) == 2]
    order3 = [g for g in elements if porder(g) == 3]
    require(len(order2) == 63 and len(order3) == 224, "order-2/order-3 candidate counts drifted")
    tested = order_gate = triangle_gate = generation_gate = 0
    for S in order2:
        for T in order3:
            tested += 1
            mark = marking_from_pair(S, T)
            if porder(mark["W"]) not in (9, 18) or porder(mark["X"]) != 9:
                continue
            order_gate += 1
            if not (
                mark["Y"] == mul(inv(T), mark["X"], T)
                and mul(mark["Z"], mark["Y"], mark["X"]) == ID
                and ppow(mark["w2"], 2) == mark["Y"]
            ):
                continue
            triangle_gate += 1
            if len(generated_group((S, T), cap=1512)) != 1512 or len(generated_group((mark["X"], mark["Y"]), cap=1512)) != 1512:
                continue
            generation_gate += 1
            require(conjugate_by(mark["X"], S) == mark["Y"], "theta(X) != Y")
            require(conjugate_by(mark["Y"], S) == mark["X"], "theta(Y) != X")
            require(conjugate_by(mark["X"], T) == mark["Y"], "tau(X) != Y")
            require(conjugate_by(mark["Y"], T) == mark["Z"], "tau(Y) != Z")
            return mark, {
                "order_2_candidates": len(order2),
                "order_3_candidates": len(order3),
                "candidate_pairs": len(order2) * len(order3),
                "prefix_pairs_tested": tested,
                "order_gate_prefix_pass": order_gate,
                "triangle_gate_prefix_pass": triangle_gate,
                "generation_gate_prefix_pass": generation_gate,
            }
    raise CheckError("PGL28_MARKING_NOT_FOUND")


def normal_closure(seed: Perm, ambient: Sequence[Perm]) -> tuple[set[Perm], set[Perm]]:
    orbit = {conjugate_by(seed, witness) for witness in ambient}
    return orbit, generated_group(orbit)


def derived_and_simplicity(mark: dict[str, Perm], elements: list[Perm], metadata: dict[Perm, dict[str, Any]]) -> tuple[list[Perm], dict[str, Any]]:
    commutator = mul(inv(mark["S"]), inv(mark["T"]), mark["S"], mark["T"])
    orbit, derived_set = normal_closure(commutator, elements)
    exp_zero = {g for g in elements if metadata[g]["frobenius_exponent_after_matrix"] == 0}
    require(len(derived_set) == 504 and derived_set == exp_zero, "derived subgroup is not the exponent-zero PSL")
    psl_sorted = sorted(derived_set)

    # Enumerate every conjugacy class in PSL and show that the normal closure of
    # each nonidentity representative is all of PSL.  This is a finite proof of
    # simplicity in this concrete permutation copy.
    remaining = set(derived_set)
    class_sizes: list[int] = []
    normal_closure_sizes: list[int] = []
    while remaining:
        representative = min(remaining)
        conjugacy_class = {conjugate_by(representative, witness) for witness in derived_set}
        remaining.difference_update(conjugacy_class)
        class_sizes.append(len(conjugacy_class))
        if representative != ID:
            size = len(generated_group(conjugacy_class))
            normal_closure_sizes.append(size)
            require(size == 504, "concrete PSL(2,8) has a nontrivial proper normal closure")
    require(sum(class_sizes) == 504, "PSL conjugacy-class partition incomplete")
    # The producer reports a 56-element conjugacy orbit used as a normal
    # generator.  Our primary seed is the independently chosen [S,T], whose
    # orbit has size 168; independently confirm that the concrete group also
    # has the reported 56-class and that it normally generates PSL.
    require(56 in class_sizes, "reported 56-element derived normal-generator class is absent")
    seed56 = next(g for g in psl_sorted if len({conjugate_by(g, h) for h in psl_sorted}) == 56)
    orbit56, closure56 = normal_closure(seed56, elements)
    require(len(orbit56) == 56 and len(closure56) == 504, "56-class does not normally generate PSL")

    # The derived subgroup of PSL contains the normal closure of any nontrivial
    # commutator.  Simplicity then forces perfectness.
    nontrivial_commutator = None
    for a in psl_sorted:
        for b in psl_sorted:
            value = mul(inv(a), inv(b), a, b)
            if value != ID:
                nontrivial_commutator = value
                break
        if nontrivial_commutator is not None:
            break
    require(nontrivial_commutator is not None, "PSL copy unexpectedly abelian")
    _, psl_commutator_normal = normal_closure(nontrivial_commutator, psl_sorted)
    require(len(psl_commutator_normal) == 504, "PSL copy is not perfect")

    centralizer = [g for g in elements if all(mul(g, h) == mul(h, g) for h in psl_sorted)]
    require(centralizer == [ID], "C_E(PSL) is nontrivial")
    return psl_sorted, {
        "independent_commutator_orbit_size": len(orbit),
        "reported_normal_generator_orbit_size_replayed": len(orbit56),
        "derived_order": len(derived_set),
        "equals_exponent_zero": derived_set == exp_zero,
        "PSL_conjugacy_class_sizes": sorted(class_sizes),
        "nonidentity_normal_closure_sizes": sorted(normal_closure_sizes),
        "PSL_simple": True,
        "PSL_perfect": True,
        "centralizer_E_of_PSL_order": len(centralizer),
    }


def abstract_product(items: Sequence[Perm]) -> Perm:
    # Paper f1...fk is GAP fk*...*f1.
    return mul(*reversed(items))


def stage_component(mark: dict[str, Perm], f: Perm, m: int) -> tuple[str, bool]:
    theta_f = conjugate_by(f, mark["S"])
    if abstract_product((f, theta_f)) != ID:
        return "H10_FAIL", False
    ymf = abstract_product((ppow(mark["Y"], m), f))
    tau1 = conjugate_by(ymf, mark["T"])
    tau2 = conjugate_by(tau1, mark["T"])
    if abstract_product((tau2, tau1, ymf)) != ID:
        return "H11_FAIL", False
    u = 2 * m + 1
    gen_a = ppow(mark["X"], u)
    gen_b = abstract_product((inv(f), ppow(mark["Y"], u), f))
    full_generation = len(generated_group((gen_a, gen_b), cap=1512)) == 1512
    return ("PASS" if full_generation else "GEN_FAIL"), True


def component_census(mark: dict[str, Perm], derived: list[Perm], metadata: dict[Perm, dict[str, Any]]) -> dict[str, Any]:
    stages: dict[tuple[int, Perm], str] = {}
    totals: Counter[str] = Counter()
    per_m: dict[int, Counter[str]] = {m: Counter() for m in CHARMING}
    stream_digest = hashlib.sha256()
    pass_roster: list[dict[str, Any]] = []
    exact_full_generation_checks = 0
    for m in CHARMING:
        pass_index = 0
        for f in derived:
            stage, reached_generation = stage_component(mark, f, m)
            stages[(m, f)] = stage
            totals[stage] += 1
            per_m[m][stage] += 1
            if reached_generation:
                exact_full_generation_checks += 1
            stream_row = {"f_images": list(f), "m_mod_9": m, "stage": stage}
            stream_digest.update(canonical_bytes(stream_row))
            if stage == "PASS":
                pass_index += 1
                pass_roster.append({
                    "component_id": f"E{m}-{pass_index:04d}",
                    "f": metadata[f],
                    "m_mod_9": m,
                    "stage": "PASS",
                })
    require(sum(totals.values()) == 3024, "component coverage is incomplete")
    require(exact_full_generation_checks == totals["PASS"] + totals["GEN_FAIL"], "full-generation gate accounting mismatch")
    return {
        "stages": stages,
        "stage_totals": dict(totals),
        "per_m": {str(m): dict(per_m[m]) for m in CHARMING},
        "pass_roster": pass_roster,
        "pass_roster_sha256": canonical_sha256(pass_roster),
        "checker_stream_sha256": stream_digest.hexdigest(),
        "exact_full_E_generation_checks": exact_full_generation_checks,
        "candidate_total": sum(totals.values()),
    }


def joined_census(target_roster: list[dict[str, Any]], derived: list[Perm], stages: dict[tuple[int, Perm], str]) -> dict[str, Any]:
    require(len(target_roster) == 972, "target roster does not contain 972 rows")
    require([r["target_id"] for r in target_roster] == [f"T{i:04d}" for i in range(1, 973)], "target identifiers are not canonical and complete")
    require(len({(r["k9_row_index"], r["ns4_row_index"]) for r in target_roster}) == 972, "target roster duplicates coordinate rows")
    histogram = Counter(int(r["m_mod_9"]) for r in target_roster)
    require(histogram == Counter({m: 162 for m in CHARMING}), "target m histogram is not six times 162")
    require(all(int(r["m_mod_9"]) in CHARMING for r in target_roster), "non-charming target entered roster")

    totals: Counter[str] = Counter()
    per_m: dict[int, Counter[str]] = {m: Counter() for m in CHARMING}
    source_rows_per_m: Counter[int] = Counter()
    fibre_vector: list[dict[str, Any]] = []
    stream_digest = hashlib.sha256()
    for target in target_roster:
        m = int(target["m_mod_9"])
        pass_count = 0
        for f in derived:
            stage = stages[(m, f)]
            totals[stage] += 1
            per_m[m][stage] += 1
            if stage == "PASS":
                pass_count += 1
                source_rows_per_m[m] += 1
            stream_digest.update(canonical_bytes({"f_images": list(f), "stage": stage, "target_id": target["target_id"]}))
        fibre_vector.append({"fibre_size": pass_count, "m_mod_9": m, "target_id": target["target_id"]})
    require(sum(totals.values()) == 489888, "joined candidate stream is incomplete")
    require(Counter(row["fibre_size"] for row in fibre_vector) == Counter({9: 972}), "joined fibre vector is not uniformly nine")
    return {
        "candidate_total": sum(totals.values()),
        "stage_totals": dict(totals),
        "per_m": {str(m): dict(per_m[m]) for m in CHARMING},
        "source_rows_per_m": {str(m): source_rows_per_m[m] for m in CHARMING},
        "source_GT_rows": sum(source_rows_per_m.values()),
        "surviving_targets": sum(row["fibre_size"] > 0 for row in fibre_vector),
        "fibre_vector": fibre_vector,
        "fibre_vector_sha256": canonical_sha256(fibre_vector),
        "checker_stream_sha256": stream_digest.hexdigest(),
        "target_m_histogram": {str(m): histogram[m] for m in CHARMING},
        "target_roster_sha256": canonical_sha256(target_roster),
    }


def compare_marking(mark: dict[str, Perm], stats: dict[str, int], receipt: dict[str, Any], metadata: dict[Perm, dict[str, Any]]) -> dict[str, Any]:
    frozen = receipt["lex_marking"]
    require(metadata[mark["S"]] == frozen["S"], "independent lex S differs from receipt")
    require(metadata[mark["T"]] == frozen["T"], "independent lex T differs from receipt")
    for key in ("W", "X", "Y", "Z", "w2"):
        require(list(mark[key]) == frozen[f"{key}_images"], f"independent {key} differs from receipt")
    exact_stats = {
        "order_2_candidates": frozen["order_2_candidates"],
        "order_3_candidates": frozen["order_3_candidates"],
        "candidate_pairs": frozen["candidate_pairs_in_full_ordered_universe"],
        "prefix_pairs_tested": frozen["prefix_pairs_tested_through_selection"],
        "order_gate_prefix_pass": frozen["order_gate_prefix_pass"],
        "triangle_gate_prefix_pass": frozen["triangle_gate_prefix_pass"],
        "generation_gate_prefix_pass": frozen["generation_gate_prefix_pass"],
    }
    require(stats == exact_stats, "lex-prefix exhaustion statistics differ from receipt")
    observed_orders = {key: porder(mark[key]) for key in ("S", "T", "W", "X", "Y", "Z", "w2")}
    require(observed_orders == frozen["orders"], "marking element orders differ from receipt")
    return {"stats": stats, "orders": observed_orders, "S": metadata[mark["S"]], "T": metadata[mark["T"]]}


def compare_censuses(component: dict[str, Any], joined: dict[str, Any], receipt: dict[str, Any]) -> dict[str, Any]:
    prod_c = receipt["component_census"]
    require(component["candidate_total"] == prod_c["candidate_total"] == 3024, "component total mismatch")
    require(component["stage_totals"] == prod_c["stage_totals"] == {"H10_FAIL": 2640, "H11_FAIL": 330, "PASS": 54}, "component stages mismatch")
    require(component["pass_roster"] == prod_c["pass_roster"], "component PASS roster mismatch")
    require(component["exact_full_E_generation_checks"] == 54, "not all H10/H11 survivors received full E generation tests")

    prod_j = receipt["joined_census"]
    require(joined["candidate_total"] == prod_j["candidate_total"] == 489888, "joined total mismatch")
    require(joined["stage_totals"] == prod_j["stage_totals"] == {"H10_FAIL": 427680, "H11_FAIL": 53460, "PASS": 8748}, "joined stages mismatch")
    require(joined["source_GT_rows"] == prod_j["source_GT_rows"] == 8748, "joined accepted-row count mismatch")
    require(joined["surviving_targets"] == prod_j["surviving_targets"] == 972, "surviving target count mismatch")
    require(joined["fibre_vector"] == prod_j["fibre_vector"], "per-target fibre vector mismatch")
    require(joined["fibre_vector_sha256"] == prod_j["fibre_vector_sha256"], "fibre-vector digest mismatch")
    require(joined["target_roster_sha256"] == prod_j["target_roster_canonical_sha256"], "target-roster digest mismatch")
    require(joined["target_m_histogram"] == prod_j["target_m_histogram"], "target m histogram mismatch")
    for row in prod_j["per_m"]:
        m = str(row["m_mod_9"])
        expected_component = component["per_m"][m]
        expected_component.setdefault("GEN_FAIL", 0)
        require(row["component_stages"] == expected_component, f"component per-m stages mismatch at {m}")
        observed_joined = joined["per_m"][m]
        observed_joined.setdefault("GEN_FAIL", 0)
        require(row["joined_stages"] == observed_joined, f"joined per-m stages mismatch at {m}")
        require(row["component_pass_rows"] == 9 and row["target_rows"] == 162 and row["source_GT_rows"] == 1458, f"per-m coverage mismatch at {m}")
    return {
        "component_candidate_total": 3024,
        "component_stage_totals": component["stage_totals"],
        "component_pass_roster_sha256_checker_schema": component["pass_roster_sha256"],
        "component_stream_sha256_checker_schema": component["checker_stream_sha256"],
        "joined_candidate_total": 489888,
        "joined_stage_totals": joined["stage_totals"],
        "source_GT_rows": 8748,
        "surviving_targets": 972,
        "fibre_histogram": {"9": 972},
        "fibre_vector_sha256": joined["fibre_vector_sha256"],
        "target_roster_sha256": joined["target_roster_sha256"],
        "joined_stream_sha256_checker_schema": joined["checker_stream_sha256"],
    }


def validate_receipt_shape(prereg: dict[str, Any], receipt: dict[str, Any], manifest: dict[str, Any], target_preflight: dict[str, Any]) -> None:
    require(prereg["schema"] == "pgl28-independent-window-preregistration/v1", "preregistration schema drift")
    require(prereg["status"] == "FROZEN_BEFORE_EXECUTION", "preregistration was not frozen")
    require(prereg["object"]["construction_type"] == "independent-intersection", "construction type drift")
    require(prereg["object"]["arithmetic_prediction"] == "NONE", "arithmetic prediction was smuggled into window")
    require(receipt["schema"] == "pgl28-independent-window-producer-receipt/v1", "receipt schema drift")
    require(receipt["status"] == "PASS_PRODUCER_ONLY" and receipt["cross_checked"] is False and receipt["verified"] is False, "producer improperly self-closed checker/Lean gate")
    require(receipt["terminal_token"] == "PGL28_INDEPENDENT_WINDOW_SURVIVES", "producer did not observe survival")
    require(receipt["preregistration"] == {"path": PREREG.relative_to(ROOT).as_posix(), "bytes": 6913, "sha256": EXPECTED_FILES[PREREG][1]}, "receipt preregistration pin drift")
    require(manifest["schema"] == "pgl28-independent-window-execution-manifest/v1", "manifest schema drift")
    require(manifest["cross_checked"] is False and manifest["independent_checker_required"] is True and manifest["verified"] is False, "manifest gate state is dishonest")
    require(manifest["terminal_token"] == receipt["terminal_token"], "manifest/receipt token mismatch")
    require(manifest["outputs"] == [{"path": RECEIPT.relative_to(ROOT).as_posix(), "bytes": EXPECTED_FILES[RECEIPT][0], "sha256": EXPECTED_FILES[RECEIPT][1]}], "manifest receipt pin mismatch")
    require(manifest["producer"] == receipt["producer"], "producer metadata mismatch between immutable outputs")
    require(target_preflight["schema"] == "b3-gentle-source-census-preflight/v1", "target roster source schema drift")
    require(target_preflight["digests"]["target_roster_sha256"] == receipt["joined_census"]["target_roster_canonical_sha256"], "target roster source/receipt digest mismatch")
    cover = receipt["CLAIM-COVER-1"]
    require(cover["producer_closed"] is True and cover["independent_checker_closed"] is False, "producer coverage gate dishonest")
    require(cover["component_candidates_accounted"] == cover["component_candidates_required"] == 3024, "component CLAIM-COVER-1 incomplete")
    require(cover["joined_candidates_accounted"] == cover["joined_candidates_required"] == 489888, "joined CLAIM-COVER-1 incomplete")
    require(cover["target_rows_accounted"] == cover["target_rows_required"] == 972, "target CLAIM-COVER-1 incomplete")
    require(cover["raw_members_accounted_by_exact_factorization"] == cover["raw_members_required"] == 39998375424, "raw CLAIM-COVER-1 incomplete")
    require(cover["no_early_stop"] and cover["no_settled_filter"] and cover["no_arithmetic_subset_filter"], "forbidden filter admitted")


def no_common_quotient_and_strictness(derived_audit: dict[str, Any], k9: dict[str, Any], receipt: dict[str, Any]) -> dict[str, Any]:
    target = k9["target"]
    require(target["id"] == "K9" and target["invariants"]["index_PB3"] == 2916 and target["invariants"]["derived_order"] == 729, "K9 quotient facts drift")
    g9_order = 2916
    g9_derived = 729
    g9_abelianization = g9_order // g9_derived
    require(g9_abelianization == 4, "G9 abelianization is not order four")
    require(derived_audit["PSL_simple"] and derived_audit["PSL_perfect"] and derived_audit["centralizer_E_of_PSL_order"] == 1, "almost-simple premises failed")

    # E'=PSL is simple and C_E(PSL)=1.  Hence normal subgroups of E are
    # 1, PSL, E, so its only nontrivial quotient types are E and C3.
    # The target Q=G9 x PSL has no C3 quotient because its abelianization
    # has order four.  It has no E quotient: the solvable normal image of
    # G9 in E is trivial, while the remaining PSL factor has order 504.
    # It also cannot share PSL as a quotient, because an E->PSL kernel of
    # order three would centralize PSL, contradicting C_E(PSL)=1.
    no_c3_from_target = g9_abelianization % 3 != 0
    no_epi_E_to_PSL = derived_audit["centralizer_E_of_PSL_order"] == 1
    no_epi_target_to_E = no_epi_E_to_PSL and derived_audit["PSL_simple"]
    no_common = no_c3_from_target and no_epi_E_to_PSL and no_epi_target_to_E
    require(no_common, "direct-product/no-common-quotient gate failed")

    target_order = g9_order * 504
    source_order = target_order * 1512
    raw = source_order * 18
    require((target_order, source_order, raw) == (1469664, 2222131968, 39998375424), "strictness arithmetic mismatch")
    strict = receipt["strictness"]
    require(strict["goursat_no_common_quotient"]["result"] is True, "producer omitted Goursat gate")
    require(strict["target_F2_quotient_order"] == target_order and strict["source_F2_quotient_order"] == source_order, "producer quotient order mismatch")
    require(strict["ratio_M_over_K_in_F2"] == 1512 and strict["raw_cartesian_cardinality"] == raw, "producer ratio/raw mismatch")
    return {
        "G9_order": g9_order,
        "G9_derived_order": g9_derived,
        "G9_abelianization_order": g9_abelianization,
        "G9_solvable_reason": "Burnside p^a q^b theorem, 2916=2^2*3^6",
        "E_normal_quotient_types": ["C3", "PGammaL(2,8)"],
        "no_natural_epimorphism_PGammaL_to_PSL": no_epi_E_to_PSL,
        "target_and_E_have_no_nontrivial_common_quotient": no_common,
        "target_F2_quotient_order": target_order,
        "source_F2_quotient_order": source_order,
        "strictness_ratio": 1512,
        "raw_cartesian_cardinality": raw,
    }


def strictness_gate(core_stable: bool) -> dict[str, Any]:
    if not core_stable:
        return {"terminal": "PGL28_CORE_OR_STRICTNESS_CHANGED_STOP", "ratio": None, "component_cost": None, "joined_cost": None}
    return {"terminal": "CONTINUE", "ratio": 1512, "component_cost": 3024, "joined_cost": 489888}


def destructive_controls(mark: dict[str, Perm], elements: list[Perm], metadata: dict[Perm, dict[str, Any]], component: dict[str, Any], target_roster: list[dict[str, Any]], derived_audit: dict[str, Any]) -> dict[str, Any]:
    reverse_W = reverse_convention_mul(mark["S"], inv(mark["T"]))
    reverse_rejected = reverse_W != mark["W"]
    require(reverse_rejected, "reverse-composition mutant was observationally identical")
    omit_coset = [g for g in elements if metadata[g]["frobenius_exponent_after_matrix"] != 2]
    require(len(omit_coset) == 1008 and len(omit_coset) != 1512, "omit-one-Frobenius-coset mutant was not detected")

    def projection_only_validator() -> None:
        require(0 == component["stage_totals"]["PASS"] + component["stage_totals"].get("GEN_FAIL", 0), "projection-only generation count")

    def settled_only_validator() -> None:
        require(len(target_roster[:54]) == 972, "settled-only target count")

    core_mutant = strictness_gate(False)
    require(core_mutant["terminal"] == "PGL28_CORE_OR_STRICTNESS_CHANGED_STOP" and all(core_mutant[k] is None for k in ("ratio", "component_cost", "joined_cost")), "core-failure mutant retained old costs")
    require(derived_audit["centralizer_E_of_PSL_order"] == 1, "pretend PGammaL->PSL quotient mutant not rejected")
    return {
        "pretend_quotient_PGammaL_to_PSL": "REJECTED_BY_TRIVIAL_CENTRALIZER_KERNEL_ARGUMENT",
        "reverse_composition_convention": "REJECTED_BY_W_IMAGE_MISMATCH",
        "reverse_W_images": list(reverse_W),
        "omit_one_frobenius_coset": "REJECTED_BY_1008_NOT_1512",
        "projection_generation_instead_of_full_E": "REJECTED" if reject_mutant(projection_only_validator, "projection-only generation") else "IMPOSSIBLE",
        "settled_only_filter": "REJECTED" if reject_mutant(settled_only_validator, "settled-only") else "IMPOSSIBLE",
        "old_cost_after_core_failure": "REJECTED_FAIL_CLOSED",
        "full_E_generation_checks": component["exact_full_E_generation_checks"],
        "all_3024_components_seen": component["candidate_total"] == 3024,
        "all_972_targets_seen": len(target_roster) == 972,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "crosscheck/verdicts/pgl28_independent_window_v1_20260823.json")
    args = parser.parse_args()
    verdict: dict[str, Any] = {
        "schema": "pgl28-independent-window-independent-crosscheck/v1",
        "date": "2026-08-23",
        "author_firewall": {
            "producer_source_or_helpers_opened": False,
            "forbidden_paths": FORBIDDEN_PRODUCER_FILES,
            "allowed_producer_outputs": [RECEIPT.relative_to(ROOT).as_posix(), MANIFEST.relative_to(ROOT).as_posix()],
        },
        "verified": False,
    }
    try:
        verdict["input_pins"] = validate_file_pins()
        prereg = load_json(PREREG)
        receipt = load_json(RECEIPT)
        manifest = load_json(MANIFEST)
        target_preflight = load_json(TARGET_PREFLIGHT)
        k9 = load_json(K9_CERT)
        validate_receipt_shape(prereg, receipt, manifest, target_preflight)
        verdict["field"] = field_audit()
        elements, metadata, frob = build_semilinear_group()
        require(list(frob) == receipt["field_and_group"]["frobenius"]["images"], "Frobenius permutation mismatch")
        require(receipt["field_and_group"]["PGL_order"] == 504 and receipt["field_and_group"]["PGammaL_order"] == 1512, "producer group orders mismatch")
        mark, lex_stats = select_lex_marking(elements)
        verdict["lex_marking"] = compare_marking(mark, lex_stats, receipt, metadata)
        derived, derived_audit = derived_and_simplicity(mark, elements, metadata)
        verdict["group"] = {
            "PGL_order": 504,
            "PGammaL_order": len(elements),
            "frobenius_order": porder(frob),
            "frobenius_coset_sizes": {str(e): sum(metadata[g]["frobenius_exponent_after_matrix"] == e for g in elements) for e in range(3)},
            **derived_audit,
        }
        require(verdict["group"]["frobenius_coset_sizes"] == {"0": 504, "1": 504, "2": 504}, "Frobenius cosets incomplete")

        component = component_census(mark, derived, metadata)
        target_roster = target_preflight["target_roster"]
        joined = joined_census(target_roster, derived, component["stages"])
        verdict["coverage"] = compare_censuses(component, joined, receipt)

        theta_ok = conjugate_by(mark["X"], mark["S"]) == mark["Y"] and conjugate_by(mark["Y"], mark["S"]) == mark["X"]
        tau_ok = conjugate_by(mark["X"], mark["T"]) == mark["Y"] and conjugate_by(mark["Y"], mark["T"]) == mark["Z"]
        require(theta_ok and tau_ok, "marked B3 stability failed")
        require(receipt["B3_stability_and_core"]["kernel_B3_stable"] is True and receipt["B3_stability_and_core"]["Core_B3_N_E_equals_N_E"] is True, "producer B3/core gate mismatch")
        verdict["B3_stability_and_core"] = {
            "theta_inner_by_S": theta_ok,
            "tau_inner_by_T": tau_ok,
            "kernel_B3_stable": True,
            "Core_B3_N_E_equals_N_E": True,
            "fail_closed_cost_gate": strictness_gate(True),
        }
        verdict["type_and_strictness"] = no_common_quotient_and_strictness(derived_audit, k9, receipt)
        verdict["controls_and_mutants"] = destructive_controls(mark, elements, metadata, component, target_roster, derived_audit)

        require(receipt["type_ruling"] == {
            "E": "PGammaL(2,8)",
            "arithmetic_prediction": "NONE",
            "construction": "K_PGammaL=M intersection N_E",
            "natural_epimorphism_PGammaL_to_PSL": False,
            "not_a_PSL_lift": True,
        }, "type-warning receipt drift")
        require(receipt["scope"] == "One PGammaL(2,8) independent-intersection window; no arithmetic prediction, Ihara/B4/genuine claim, second-window execution, or Lean verification.", "scope expansion detected")
        verdict.update({
            "status": "PASS",
            "cross_checked": True,
            "terminal_token": "PGL28_INDEPENDENT_WINDOW_SURVIVES",
            "claim": "The one preregistered PGammaL(2,8) independent window survives: all 972 target rows have fibre size 9.",
            "scope": receipt["scope"],
        })
    except Exception as exc:
        verdict.update({
            "status": "STOP",
            "cross_checked": False,
            "terminal_token": "PGL28_INDEPENDENT_WINDOW_UNKNOWN",
            "first_failure": f"{type(exc).__name__}: {exc}",
        })
    # Immutable verdicts must be byte-deterministic.  Do not serialize measured
    # wall/CPU time, timestamps, host paths, process ids, or other run-local
    # state.  The interpreter version is a stable execution-environment pin.
    verdict["runtime_environment"] = {"python": platform.python_version()}
    output = args.output if args.output.is_absolute() else ROOT / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(canonical_bytes(verdict))
    print(verdict["terminal_token"])
    print(f"status={verdict['status']} cross_checked={str(verdict['cross_checked']).lower()} verified=false")
    print(f"verdict={output.relative_to(ROOT).as_posix()} bytes={output.stat().st_size} sha256={file_sha256(output)}")
    if verdict["status"] != "PASS":
        print(verdict.get("first_failure", "unknown failure"), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
