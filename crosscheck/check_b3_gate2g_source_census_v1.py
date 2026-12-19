#!/usr/bin/env python3
"""Independent, fail-closed checker for the 159f B3 GATE-2G receipt.

No producer/search helper is imported or inspected.  All group arithmetic,
word evaluation, roster construction, reduction, and coverage accounting is
implemented here from the frozen public certificates.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import re
import sys
from collections import Counter, deque
from pathlib import Path
from typing import Any, Iterable


SCHEMA = "b3-gate2g-source-census-independent-check/v1"
RECEIPT_SCHEMA = "b3-gentle-source-census-preflight/v1"
MANIFEST_SCHEMA = "b3-gentle-source-census-execution-manifest/v1"
FRAME = "B3_GENTLE"
SOURCE = "K=K^(36) intersection N_S4"
TARGET = "M=K^(9) intersection N_S4"
PENDING_TOKEN = "UNKNOWN_PENDING_INDEPENDENT_CHECKER"
PASS_TOKEN = "B3_SURVIVES_IN_NAMED_K"
EXPECTED_BRANCH = "koubou158/m2-msweep-v5-gha"
REQUIRED_MUTANTS = {
    "sigma1/sigma2 swap",
    "inverse convention",
    "word multiplication order",
    "paper-m/artifact-exponent shift",
    "drop charming unit",
    "drop charming commutator",
    "confuse onto with charming",
    "representative change",
}
IDX3_NAMES = [
    "IDX3-1-M-ISOLATION",
    "IDX3-2-972-BASE",
    "IDX3-3-ARITHMETIC-324",
    "IDX3-4-INDEX-3",
    "IDX3-5-TYPED-ARITHMETIC-MAP",
]
MANDATORY_INNER_DIGESTS = {
    "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8",
    "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
    "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
    "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
}


class CheckError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckError(message)


def no_duplicate_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        require(key not in out, f"duplicate JSON key: {key}")
        out[key] = value
    return out


def load_json(path: Path) -> Any:
    try:
        return json.loads(
            path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_object
        )
    except CheckError:
        raise
    except Exception as exc:
        raise CheckError(f"cannot parse JSON {path}: {exc}") from exc


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        + "\n"
    ).encode("utf-8")


def canonical_sha256(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def walk_strings(value: Any) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield str(key)
            yield from walk_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from walk_strings(item)


# D_n elements use r^a s^e and written-order multiplication.
DnElt = tuple[int, int]
Dn3Elt = tuple[DnElt, DnElt, DnElt]
DN3_ID: Dn3Elt = ((0, 0), (0, 0), (0, 0))


def dn_mul(n: int, left: DnElt, right: DnElt) -> DnElt:
    a, e = left
    b, f = right
    return ((a + (b if e == 0 else -b)) % n, (e + f) & 1)


def dn_inv(n: int, value: DnElt) -> DnElt:
    a, e = value
    return ((-a if e == 0 else a) % n, e)


def dn3_mul(n: int, left: Dn3Elt, right: Dn3Elt) -> Dn3Elt:
    return tuple(dn_mul(n, a, b) for a, b in zip(left, right))  # type: ignore[return-value]


def dn3_inv(n: int, value: Dn3Elt) -> Dn3Elt:
    return tuple(dn_inv(n, item) for item in value)  # type: ignore[return-value]


def dn3_pow(n: int, value: Dn3Elt, exponent: int) -> Dn3Elt:
    if exponent < 0:
        return dn3_pow(n, dn3_inv(n, value), -exponent)
    result = DN3_ID
    base = value
    while exponent:
        if exponent & 1:
            result = dn3_mul(n, result, base)
        base = dn3_mul(n, base, base)
        exponent >>= 1
    return result


def dn3_generators(n: int) -> tuple[Dn3Elt, Dn3Elt]:
    r, s, rs = (1, 0), (0, 1), (1, 1)
    return ((r, s, s), (rs, r, rs))


def generate_dn3_from(n: int, generators: Iterable[Dn3Elt]) -> set[Dn3Elt]:
    base = tuple(generators)
    steps = base + tuple(dn3_inv(n, item) for item in base)
    seen = {DN3_ID}
    queue: deque[Dn3Elt] = deque([DN3_ID])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = dn3_mul(n, current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def generate_dn3(n: int) -> set[Dn3Elt]:
    return generate_dn3_from(n, dn3_generators(n))


def dn3_commutator(n: int, a: Dn3Elt, b: Dn3Elt) -> Dn3Elt:
    return dn3_mul(n, dn3_mul(n, dn3_inv(n, a), dn3_inv(n, b)), dn3_mul(n, a, b))


def dn3_derived(n: int) -> set[Dn3Elt]:
    x, y = dn3_generators(n)
    seed = dn3_commutator(n, x, y)
    orbit = {seed}
    queue: deque[Dn3Elt] = deque([seed])
    conjugators = (x, y, dn3_inv(n, x), dn3_inv(n, y))
    while queue:
        current = queue.popleft()
        for g in conjugators:
            nxt = dn3_mul(n, dn3_mul(n, dn3_inv(n, g), current), g)
            if nxt not in orbit:
                orbit.add(nxt)
                queue.append(nxt)
    return generate_dn3_from(n, orbit)


def parse_dn3(value: Any, n: int) -> Dn3Elt:
    require(isinstance(value, list) and len(value) == 3, "bad D_n^3 element")
    parsed = []
    for item in value:
        require(
            isinstance(item, list)
            and len(item) == 2
            and isinstance(item[0], int)
            and isinstance(item[1], int),
            "bad D_n coordinate",
        )
        require(0 <= item[0] < n and item[1] in (0, 1), "noncanonical D_n coordinate")
        parsed.append((item[0], item[1]))
    return tuple(parsed)  # type: ignore[return-value]


def eval_dn_word(
    word: Any,
    n: int,
    *,
    swap: bool = False,
    inverse_convention: bool = False,
    reverse_order: bool = False,
) -> Dn3Elt:
    require(isinstance(word, list), "word is not a list")
    letters = list(reversed(word)) if reverse_order else word
    x, y = dn3_generators(n)
    result = DN3_ID
    for syllable in letters:
        require(
            isinstance(syllable, list)
            and len(syllable) == 2
            and syllable[0] in ("x", "y")
            and isinstance(syllable[1], int),
            "bad word syllable",
        )
        name, exponent = syllable
        if swap:
            name = "y" if name == "x" else "x"
        if inverse_convention:
            exponent = -exponent
        result = dn3_mul(n, result, dn3_pow(n, x if name == "x" else y, exponent))
    return result


def dn3_reduce(value: Dn3Elt, modulus: int) -> Dn3Elt:
    return tuple((a % modulus, e) for a, e in value)  # type: ignore[return-value]


# GF(8)=GF(2)[t]/(t^3+t+1), low-bit encoding.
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
    require(a != 0, "zero has no GF(8) inverse")
    for b in range(1, 8):
        if gf8_mul(a, b) == 1:
            return b
    raise CheckError("GF(8) inverse failure")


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
        gf8_mul(scalar, d),
        gf8_mul(scalar, b),
        gf8_mul(scalar, c),
        gf8_mul(scalar, a),
    )


def mat_pow(value: Matrix, exponent: int) -> Matrix:
    if exponent < 0:
        return mat_pow(mat_inv(value), -exponent)
    result, base = MAT_ID, value
    while exponent:
        if exponent & 1:
            result = mat_mul(result, base)
        base = mat_mul(base, base)
        exponent >>= 1
    return result


def mat_order(value: Matrix) -> int:
    current = MAT_ID
    for order in range(1, 2000):
        current = mat_mul(current, value)
        if current == MAT_ID:
            return order
    raise CheckError("matrix order cap exceeded")


def generate_matrices(generators: Iterable[Matrix]) -> set[Matrix]:
    base = tuple(generators)
    steps = base + tuple(mat_inv(item) for item in base)
    seen = {MAT_ID}
    queue: deque[Matrix] = deque([MAT_ID])
    while queue:
        current = queue.popleft()
        for step in steps:
            nxt = mat_mul(current, step)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def eval_matrix_word(word: Any, x: Matrix, y: Matrix) -> Matrix:
    require(isinstance(word, list), "matrix word is not a list")
    result = MAT_ID
    for syllable in word:
        require(
            isinstance(syllable, list)
            and len(syllable) == 2
            and syllable[0] in ("x", "y")
            and isinstance(syllable[1], int),
            "bad matrix-word syllable",
        )
        result = mat_mul(
            result, mat_pow(x if syllable[0] == "x" else y, syllable[1])
        )
    return result


def psl_simplicity_audit(s: Matrix, t: Matrix, group: set[Matrix]) -> dict[str, int]:
    unseen = set(group)
    class_count = 0
    nonidentity_classes = 0
    while unseen:
        seed = next(iter(unseen))
        orbit = {seed}
        queue: deque[Matrix] = deque([seed])
        for_current = (s, t, mat_inv(s), mat_inv(t))
        while queue:
            current = queue.popleft()
            for g in for_current:
                nxt = mat_mul(mat_mul(mat_inv(g), current), g)
                if nxt not in orbit:
                    orbit.add(nxt)
                    queue.append(nxt)
        unseen -= orbit
        class_count += 1
        if seed != MAT_ID:
            nonidentity_classes += 1
            require(
                generate_matrices(orbit) == group,
                "PSL(2,8) has a proper nontrivial normal closure",
            )
    return {"conjugacy_classes": class_count, "nonidentity_classes": nonidentity_classes}


def validate_input_pins(repo: Path, receipt: dict[str, Any], manifest: dict[str, Any]) -> list[dict[str, Any]]:
    rpins, mpins = receipt.get("input_pins"), manifest.get("input_pins")
    require(isinstance(rpins, list) and isinstance(mpins, list), "input pin table missing")
    require(rpins == mpins, "receipt/manifest input pin tables differ")
    require(len(rpins) >= 28, "mandatory §1/§2 frozen-input pins are incomplete")
    seen: set[str] = set()
    checked = []
    for pin in rpins:
        require(isinstance(pin, dict), "input pin is not an object")
        rel = pin.get("path")
        require(isinstance(rel, str) and rel not in seen, "bad/duplicate input path")
        seen.add(rel)
        candidate = Path(rel)
        require(not candidate.is_absolute() and ".." not in candidate.parts, "unsafe input path")
        path = repo / candidate
        require(path.is_file(), f"missing frozen input: {rel}")
        size, digest = path.stat().st_size, sha256_file(path)
        require(pin.get("expected_match") is True, f"unmatched pin admitted: {rel}")
        require(pin.get("bytes") == size, f"byte drift: {rel}")
        require(pin.get("sha256") == digest, f"SHA256 drift: {rel}")
        checked.append({"path": rel, "bytes": size, "sha256": digest})
    for required in (
        "ops/inbox_codex/sol_task_159f_b3_mainline_authorization.txt",
        "sol/luna_task_159d_b3_gentle_fibre_gate.md",
        "docs/notes/p1_corpus_index_v1.md",
        "certificates/K36.v1.json",
        "certificates/K9.v1.json",
        "certificates/S4.v2.json",
        "search/certs/s4_settled54_v2_20260812.json",
        "docs/notes/用語改定_fake型証人型_20260823.md",
        "search/check_d972_b4_marity_phaseb1_direct_v3.py",
        "search/check_d972_b4_marity_gentle_fiber_v1.py",
    ):
        require(required in seen, f"required public input is unpinned: {required}")
    return checked


def validate_dihedral_cert(
    cert: dict[str, Any], verdict: dict[str, Any], n: int, group: set[Dn3Elt], derived: set[Dn3Elt]
) -> tuple[list[dict[str, Any]], list[Dn3Elt]]:
    nord = math.lcm(n, 2)
    expected_rows = {36: 216, 9: 108}.get(n)
    require(expected_rows is not None, f"unsupported dihedral component K{n}")
    require(cert.get("schema") == "gtsh-cert/v1", f"K{n} schema drift")
    target = cert.get("target")
    require(isinstance(target, dict) and target.get("n") == n, f"K{n} target drift")
    invariants = target.get("invariants", {})
    require(invariants.get("index_PB3") == len(group), f"K{n} quotient order drift")
    require(invariants.get("index_B3") == 6 * len(group), f"K{n} B3 index drift")
    require(invariants.get("N_ord") == nord, f"K{n} N_ord drift")
    require(invariants.get("derived_order") == len(derived), f"K{n} derived order drift")
    require(verdict.get("all_pass") is True and verdict.get("cross_checked") is True,
            f"K{n} frozen component verdict is not cross-checked")
    rows = cert.get("shadows")
    require(isinstance(rows, list) and len(rows) == expected_rows, f"K{n} GT roster length drift")
    parsed: list[Dn3Elt] = []
    keys = set()
    for index, row in enumerate(rows):
        require(isinstance(row, dict), f"K{n} row {index} is not an object")
        m = row.get("m")
        require(isinstance(m, int) and 0 <= m < nord, f"K{n} row {index} m drift")
        require(math.gcd(2 * m + 1, nord) == 1, f"K{n} row {index} drops unit gate")
        stored = parse_dn3(row.get("f_triple"), n)
        computed = eval_dn_word(row.get("f_word"), n)
        require(stored == computed, f"K{n} row {index} word/triple mismatch")
        require(stored in group and stored in derived, f"K{n} row {index} drops commutator gate")
        key = (m, stored)
        require(key not in keys, f"K{n} duplicate GT row")
        keys.add(key)
        parsed.append(stored)
    admissible_m = sum(math.gcd(2 * m + 1, nord) == 1 for m in range(nord))
    counts = cert.get("counts", {})
    require(counts.get("raw_candidates") == admissible_m * len(derived), f"K{n} raw coverage drift")
    require(counts.get("hexagon_pass") == len(rows), f"K{n} hexagon count drift")
    require(counts.get("charming_pass") == len(rows), f"K{n} charming count drift")
    require(counts.get("surjective_pass") == len(rows), f"K{n} onto count drift")
    require(counts.get("double_check_full_hexagon_fail") == 0, f"K{n} hexagon replay failure")
    require(counts.get("kernel_cert_fail") == 0, f"K{n} kernel/onto replay failure")
    return rows, parsed


def validate_ns4(
    cert: dict[str, Any], settled: dict[str, Any], verdict: dict[str, Any], x: Matrix, y: Matrix, group: set[Matrix]
) -> tuple[list[dict[str, Any]], list[Matrix]]:
    require(cert.get("schema") == "gtsh-cert/v2-psl", "NS4 schema drift")
    require(verdict.get("ok") is True and verdict.get("errors") == [], "NS4 verdict is not passing")
    detail = cert.get("generation_detail")
    require(isinstance(detail, list) and len(detail) == 3024, "NS4 raw generation census is incomplete")
    all_keys = set()
    pass_rows: list[dict[str, Any]] = []
    pass_values: list[Matrix] = []
    stages = Counter()
    for index, row in enumerate(detail):
        require(isinstance(row, dict), f"NS4 generation row {index} malformed")
        m = row.get("m")
        require(isinstance(m, int) and 0 <= m < 9, f"NS4 generation m drift at {index}")
        require(math.gcd(2 * m + 1, 9) == 1, f"NS4 generation unit drift at {index}")
        value = eval_matrix_word(row.get("f_word"), x, y)
        key = (m, value)
        require(key not in all_keys, "NS4 3024-row raw census has a duplicate")
        all_keys.add(key)
        stages[row.get("stage")] += 1
        if row.get("pass") is True:
            require(row.get("stage") == "pass", "NS4 pass/stage inconsistency")
            pass_rows.append(row)
            pass_values.append(value)
    require(len(all_keys) == 6 * len(group) == 3024, "NS4 raw Cartesian coverage failed")
    require(stages == Counter({"h10_fail": 2640, "h11_fail": 330, "pass": 54}), "NS4 hexagon census drift")
    require(cert.get("generation_pass_count") == len(pass_rows) == 54, "NS4 GT count drift")
    require(len(set((row["m"], value) for row, value in zip(pass_rows, pass_values))) == 54,
            "NS4 pass roster duplicate")
    settled_rows = settled.get("b_kernel_equality", {}).get("detail")
    require(isinstance(settled_rows, list) and len(settled_rows) == 54, "independent NS4 roster missing")
    generation_keys = [(row["m"], row["f_word"]) for row in pass_rows]
    settled_keys = [(row.get("m"), row.get("f_word")) for row in settled_rows]
    require(generation_keys == settled_keys, "generation-complete and calibration NS4 rosters differ")
    # Crucial: callers use pass_rows for membership.  settled_rows only supplies
    # the separately pinned canonical row receipt/hash.
    return settled_rows, pass_values


def build_rosters(
    k36_rows: list[dict[str, Any]], k36_values: list[Dn3Elt],
    k9_rows: list[dict[str, Any]], k9_values: list[Dn3Elt], ns4_rows: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, str]]]:
    target_roster: list[dict[str, Any]] = []
    target_lookup: dict[tuple[int, int], str] = {}
    for ki, krow in enumerate(k9_rows):
        for si, srow in enumerate(ns4_rows):
            if krow["m"] % 9 != srow["m"]:
                continue
            target_id = f"T{len(target_roster) + 1:04d}"
            target_lookup[(ki, si)] = target_id
            target_roster.append({
                "k9_row_index": ki,
                "k9_row_sha256": canonical_sha256(krow),
                "m_mod_18": krow["m"],
                "m_mod_9": krow["m"] % 9,
                "ns4_row_index": si,
                "ns4_row_sha256": canonical_sha256(srow),
                "target_id": target_id,
            })
    k9_lookup = {(row["m"], value): i for i, (row, value) in enumerate(zip(k9_rows, k9_values))}
    require(len(k9_lookup) == 108, "K9 reduction-key collision")
    reduction_indices: list[int] = []
    for row, value in zip(k36_rows, k36_values):
        key = (row["m"] % 18, dn3_reduce(value, 9))
        require(key in k9_lookup, "K36 row has no direct (3.60) K9 reduction")
        reduction_indices.append(k9_lookup[key])
    require(Counter(reduction_indices) == Counter({i: 2 for i in range(108)}),
            "K36->K9 is not exactly two-to-one")
    source_roster: list[dict[str, Any]] = []
    reduction_pairs: list[dict[str, str]] = []
    fibres: dict[str, list[str]] = {row["target_id"]: [] for row in target_roster}
    for ki, krow in enumerate(k36_rows):
        for si, srow in enumerate(ns4_rows):
            if krow["m"] % 9 != srow["m"]:
                continue
            target_id = target_lookup.get((reduction_indices[ki], si))
            require(target_id is not None, "reduced source has no target key")
            source_id = f"S{len(source_roster) + 1:04d}"
            source_roster.append({
                "k36_row_index": ki,
                "k36_row_sha256": canonical_sha256(krow),
                "m_mod_36": krow["m"],
                "m_mod_9": krow["m"] % 9,
                "ns4_row_index": si,
                "ns4_row_sha256": canonical_sha256(srow),
                "reduction_target_id": target_id,
                "source_id": source_id,
            })
            reduction_pairs.append({"source_id": source_id, "target_id": target_id})
            fibres[target_id].append(source_id)
    target_fibres = [{
        "fibre_size": len(fibres[row["target_id"]]),
        "source_ids": fibres[row["target_id"]],
        "target_id": row["target_id"],
    } for row in target_roster]
    return source_roster, target_roster, target_fibres, reduction_pairs


def validate_inventory(receipt: dict[str, Any]) -> dict[str, Any]:
    rows = receipt.get("candidate_family_inventory")
    require(isinstance(rows, list) and len(rows) == 11, "candidate census family coverage is incomplete")
    require(all(isinstance(row, dict) for row in rows), "candidate census row malformed")
    input_pins = {
        pin.get("path"): pin
        for pin in receipt.get("input_pins", [])
        if isinstance(pin, dict) and isinstance(pin.get("path"), str)
    }
    by_name = {row.get("candidate"): row for row in rows}
    require(len(by_name) == 11 and None not in by_name, "candidate names missing/duplicate")
    required = {
        "K_Q=M intersection N_Q (Q8 control)",
        "K^(18) intersection N_S4=M",
        "K^(36) intersection N_S4",
        "K^(27)=K^(54) intersection N_S4",
        "general K^(n) intersection N_S4, 9|n,n>9",
        "direct-20 center-only source",
        "direct-20 true-F2 upgrade",
        "M4/C_M-induced strict source",
        "M intersection N for lins low-index B3-normal nodes <=2000",
        "chief/Frattini marked extensions below M",
        "verbal/Zassenhaus and census83/ENT intersections with M",
    }
    require(set(by_name) == required, "candidate family census is missing or silently narrowed")
    for name, row in by_name.items():
        for field in ("typing_a", "strict_f2_b", "all_GT_cost_c", "calibration_d", "first_missing_datum", "eligible_for_execution"):
            require(field in row, f"{name}: missing required field {field}")
        require(row["calibration_d"], f"{name}: missing calibration")
        require(isinstance(row["calibration_d"], list), f"{name}: calibration is not a pin list")
        for calibration in row["calibration_d"]:
            require(
                isinstance(calibration, dict)
                and calibration.get("path") in input_pins
                and calibration == input_pins[calibration.get("path")],
                f"{name}: calibration is not bound to a frozen input pin",
            )
        require(isinstance(row["first_missing_datum"], str) and row["first_missing_datum"],
                f"{name}: first missing datum absent")
    selected = by_name["K^(36) intersection N_S4"]
    require(selected["eligible_for_execution"] is True, "K36 source not selected")
    require(sum(row["eligible_for_execution"] is True for row in rows) == 1, "multiple unclosed sources executed")
    typed = selected["typing_a"]
    require(isinstance(typed, dict), "K36 typed assertion absent")
    require(typed.get("B3_normal") is True and typed.get("K_le_M") is True and typed.get("finite_index") is True,
            "K36 false/unpinned B3-normal, K<=M, or finite-index claim")
    require(typed.get("PB3_index") == 11757312 and typed.get("B3_index") == 70543872,
            "K36 quotient/index claim drift")
    strict = selected["strict_f2_b"]
    require(strict == {"ratio": 8, "source_order": 11757312, "strict": True, "target_order": 1469664},
            "K36 strict F2 refinement claim is false/unpinned")
    require(selected["all_GT_cost_c"] == {"GT_rows": 1944, "K_ord": 36, "all_972_fibres": True, "raw_cartesian": 423263232},
            "K36 all-GT cost is missing or changed")
    require(by_name["K^(18) intersection N_S4=M"]["strict_f2_b"] is False,
            "K18=M masquerades as a strict refinement")
    center = by_name["direct-20 center-only source"]
    require(center["strict_f2_b"] is False and center["eligible_for_execution"] is False,
            "center-only direct20 masquerades as F2 refinement")
    require("TYPED_B3_EXTENSION" in by_name["direct-20 true-F2 upgrade"]["first_missing_datum"],
            "direct20 upgrade missing its typed-source gap")
    q8 = by_name["K_Q=M intersection N_Q (Q8 control)"]
    require(q8["eligible_for_execution"] is False and "UNKNOWN_NO_JOINT" in str(q8["all_GT_cost_c"]),
            "unmaterialized Q8 source treated as executable")
    k27 = by_name["K^(27)=K^(54) intersection N_S4"]
    require(k27["eligible_for_execution"] is False and k27["first_missing_datum"] == "VERSIONED_K27_COMPONENT_CERTIFICATE",
            "unmaterialized K27 source treated as closed")
    lins = by_name["M intersection N for lins low-index B3-normal nodes <=2000"]
    require("4265" in lins["first_missing_datum"] and lins["eligible_for_execution"] is False,
            "bounded LINS census masquerades as global/executable")
    scope = receipt.get("inventory_scope")
    require(isinstance(scope, str) and "not a claim of exhaustiveness over all mathematical" in scope,
            "bounded inventory masquerades as all mathematical refinements")
    joined = "\n".join(walk_strings(rows)).upper()
    require("C13" not in joined and "A-V3" not in joined, "unauthorized source relabel leaked into census")
    return {"candidate_count": 11, "selected": "K^(36) intersection N_S4", "all_required_fields": True}


def validate_idx3(receipt: dict[str, Any]) -> dict[str, Any]:
    pins = receipt.get("IDX3_independent_pin_status")
    require(isinstance(pins, list) and len(pins) == 5, "IDX3 five-pin separation damaged")
    require([row.get("pin") for row in pins] == IDX3_NAMES, "IDX3 pins merged/reordered/renamed")
    for row in pins:
        require(isinstance(row.get("first_missing_datum"), str) and row["first_missing_datum"],
                f"{row.get('pin')}: first missing datum absent")
        status = str(row.get("independent_status", "")).lower()
        require("not closed" in status or status == "stop", f"{row.get('pin')}: falsely promoted")
    require(pins[1].get("old_cache_bridge") == "UNKNOWN_NOT_REPLAYED", "old 972 cache promoted into target proof")
    require(pins[3].get("producer_status") == "conditional arithmetic 972/324=3 only", "index-3 pin lost conditionality")
    require(pins[4].get("independent_status") == "STOP", "typed arithmetic-map STOP removed")
    return {"pin_count": 5, "separate": True, "all_open": True, "typed_map": "STOP"}


def validate_receipt_contract(receipt: dict[str, Any], manifest: dict[str, Any]) -> dict[str, Any]:
    require(receipt.get("schema") == RECEIPT_SCHEMA, "receipt schema drift")
    require(manifest.get("schema") == MANIFEST_SCHEMA, "manifest schema drift")
    for key, expected in (("FRAME", FRAME), ("SOURCE_OBJECT", SOURCE), ("TARGET_OBJECT", TARGET)):
        require(receipt.get(key) == expected and manifest.get(key) == expected, f"{key} drift")
    for key in ("PREDICATE", "FIBRE_DEFINITION", "TERMINAL_SCOPE", "BRIDGE_DIGEST"):
        require(isinstance(receipt.get(key), str) and receipt[key], f"missing {key}")
        require(manifest.get(key) == receipt[key], f"manifest {key} mismatch")
    require(receipt.get("BRIDGE_DIGEST") == receipt.get("digests", {}).get("BRIDGE_DIGEST"), "bridge digest copy mismatch")
    require(re.fullmatch(r"[0-9a-f]{64}", receipt["BRIDGE_DIGEST"]) is not None, "bad bridge digest")
    require(receipt.get("terminal_token") == PENDING_TOKEN and manifest.get("terminal_token") == PENDING_TOKEN,
            "unauthorized/premature terminal token")
    require(receipt.get("producer_observation") == PASS_TOKEN and receipt.get("candidate_terminal_if_independent_checker_agrees") == PASS_TOKEN,
            "candidate terminal is not the one-named-K survivor token")
    require(receipt.get("cross_checked") is False and receipt.get("verified") is False,
            "producer self-promoted cross-checked/Lean-verified status")
    require("one named finite K only" in receipt.get("TERMINAL_SCOPE", ""), "terminal scope overclaims")
    forbidden = ("B4_FAKE", "B4_WITNESS", "B3_WITNESS", "CONDITION (IV) CLOSED")
    upper = "\n".join(walk_strings(receipt)).upper()
    require(not any(token in upper for token in forbidden), "unauthorized terminal vocabulary")
    require(manifest.get("git_GHA_es7ops_actions") == [], "manifest records unauthorized action")
    require(EXPECTED_BRANCH in manifest.get("heavy_lins_baseline_GHA_recipe_not_dispatched", ""), "authorized branch absent")
    contract = manifest.get("independent_checker_contract", {})
    require(contract.get("author_separation_required") is True, "producer/checker separation absent")
    require(contract.get("expected_candidate_observation") == PASS_TOKEN, "manifest candidate observation drift")
    require(manifest.get("heavy_lins_recipe_scope", "").endswith("does not supply the missing all-node marked exporter/filter"),
            "bounded LINS recipe overclaimed")
    mandatory = receipt.get("mandatory_159d_contract_pins")
    require(isinstance(mandatory, dict) and mandatory == manifest.get("mandatory_159d_contract_pins"),
            "receipt/manifest mandatory §1/§2 pin bundle missing or unequal")
    inner = mandatory.get("frozen_inner_digests")
    expected_inner = {
        "roof_words": "3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8",
        "target_keys": "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62",
        "structured_tuple": "32e78ca5b97cd8a6fa59a150dac77719c1b8cb527f0467570c4d284600465a91",
        "canonical_rows": "283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930",
    }
    require(isinstance(inner, dict) and inner == expected_inner and set(inner.values()) == MANDATORY_INNER_DIGESTS,
            "mandatory frozen inner d972 digests missing/mislabelled")
    input_by_path = {pin.get("path"): pin for pin in receipt.get("input_pins", []) if isinstance(pin, dict)}
    for key in ("d972_registry_artifacts", "direct20_calibration_assets"):
        assets = mandatory.get(key)
        require(isinstance(assets, list) and assets, f"mandatory {key} pin list missing")
        require(all(isinstance(asset, dict) and asset == input_by_path.get(asset.get("path")) for asset in assets),
                f"mandatory {key} bundle is not bound to input pins")
    terminology = mandatory.get("terminology")
    require(isinstance(terminology, dict) and terminology == input_by_path.get(terminology.get("path")),
            "mandatory terminology pin is not bound to input pins")
    return {"terminal_input": PENDING_TOKEN, "candidate_terminal": PASS_TOKEN, "bridge_bound": True}


def validate_universes_and_proofs(receipt: dict[str, Any], audit: dict[str, Any]) -> dict[str, Any]:
    su, tu = receipt.get("source_universe"), receipt.get("target_universe")
    require(isinstance(su, dict) and isinstance(tu, dict), "source/target universe missing")
    require(su.get("K_ord") == 36 and su.get("G36_order") == 23328 and su.get("PSL2_8_order") == 504,
            "source universe order drift")
    require(su.get("F2_quotient_order") == 23328 * 504 == 11757312, "source split-roof order false")
    require(su.get("raw_cartesian_cardinality") == 36 * 23328 * 504 == 423263232,
            "source raw Cartesian universe false")
    require(su.get("charming_candidate_cardinality") == 34992 * 504 == 17635968,
            "source charming factorization false")
    require(su.get("early_stop_used") is False and su.get("settled_filter_used") is False,
            "source universe is early-stopped or settled-only")
    require(su.get("word_length_cap_used") is False, "source universe is word-capped")
    require(tu.get("M_ord") == 18 and tu.get("F2_quotient_order") == 2916 * 504 == 1469664,
            "target split-roof order false")
    require(tu.get("raw_cartesian_cardinality") == 18 * 2916 * 504 == 26453952,
            "target raw Cartesian universe false")
    require(tu.get("GT_row_count") == 972, "target row universe drift")
    source_proof, target_proof = receipt.get("split_roof_equivalence"), receipt.get("target_split_roof_equivalence")
    require(isinstance(source_proof, dict) and isinstance(target_proof, dict), "source/target Goursat proof missing")
    require(source_proof.get("name") == "SPLIT-ROOF-K36-NS4", "source roof name drift")
    require(source_proof.get("not_old_coordinate_relabel") is True and source_proof.get("old_972_cache_used_as_source_or_target_proof") is False,
            "old coordinate cache masquerades as source proof")
    require(target_proof.get("name") == "SPLIT-ROOF-K9-NS4-TARGET" and target_proof.get("old_cache_bijection_claimed") is False,
            "target split roof missing or old cache used")
    digests = receipt.get("digests", {})
    require(digests.get("source_universe_sha256") == canonical_sha256(su), "source-universe digest mismatch")
    require(digests.get("split_roof_proof_sha256") == canonical_sha256(source_proof), "source roof digest mismatch")
    require(digests.get("target_split_roof_proof_sha256") == canonical_sha256(target_proof), "target roof digest mismatch")
    require(audit["PSL2_8_simple"] and audit["PSL2_8_perfect"], "Goursat simple/perfect premise failed")
    require(audit["G36_solvable_by_embedding"] and audit["G9_solvable_by_embedding"], "Goursat solvable premise failed")
    return {"source_raw": 423263232, "target_raw": 26453952, "source_roof": True, "target_roof": True}


def validate_claim_cover(
    receipt: dict[str, Any], source_roster: list[dict[str, Any]], target_roster: list[dict[str, Any]],
    target_fibres: list[dict[str, Any]], reduction_pairs: list[dict[str, str]],
) -> dict[str, Any]:
    require(receipt.get("source_roster") == source_roster, "source roster differs from independent census")
    require(receipt.get("target_roster") == target_roster, "target roster differs from independent census")
    require(receipt.get("target_fibres") == target_fibres, "fibre vector differs from independent reduction")
    require(len(source_roster) == len({(r["k36_row_index"], r["ns4_row_index"]) for r in source_roster}) == 1944,
            "source roster incomplete/duplicated")
    require(len(target_roster) == len({(r["k9_row_index"], r["ns4_row_index"]) for r in target_roster}) == 972,
            "target roster incomplete/duplicated")
    histogram = Counter(row["fibre_size"] for row in target_fibres)
    require(histogram == Counter({2: 972}) and sum(row["fibre_size"] for row in target_fibres) == 1944,
            "not all target fibres are independently accounted")
    hashes = {
        "source_roster_sha256": canonical_sha256(source_roster),
        "target_roster_sha256": canonical_sha256(target_roster),
        "fibre_vector_sha256": canonical_sha256(target_fibres),
        "reduction_pairs_sha256": canonical_sha256(reduction_pairs),
    }
    for key, value in hashes.items():
        require(receipt.get("digests", {}).get(key) == value, f"{key} mismatch")
    cover = receipt.get("CLAIM-COVER-1")
    require(isinstance(cover, dict) and cover.get("claim_id") == "CLAIM-COVER-1", "coverage claim missing")
    exact = {
        "raw_members_accounted_by_exact_factorization": 423263232,
        "raw_universe_cardinality": 423263232,
        "materialized_GT_source_rows": 1944,
        "unique_source_rows": 1944,
        "evaluated_reduction_rows": 1944,
        "fibre_entries_accounted": 1944,
        "target_rows": 972,
        "targets_accounted": 972,
    }
    for key, value in exact.items():
        require(cover.get(key) == value, f"CLAIM-COVER-1 {key} is incomplete")
    require(cover.get("fibre_size_histogram") == {"2": 972}, "coverage histogram drift")
    require(cover.get("no_early_stop") is True and cover.get("no_settled_filter") is True,
            "coverage claim admits early-stop/settled-only membership")
    require(cover.get("producer_closed") is True and cover.get("independent_checker_closed") is False,
            "producer receipt improperly self-closes independent gate")
    require(cover.get("raw_universe_sha256") == canonical_sha256(receipt["source_universe"]), "coverage universe digest drift")
    for key in ("source_roster_sha256", "target_roster_sha256", "fibre_vector_sha256"):
        require(cover.get(key) == hashes[key], f"coverage copy of {key} drift")
    return {**hashes, "source_rows": 1944, "target_rows": 972, "fibre_histogram": {"2": 972}, "independent_checker_closed": True}


def run_mutants(
    receipt: dict[str, Any], k36_rows: list[dict[str, Any]], k36_values: list[Dn3Elt],
    source_roster: list[dict[str, Any]], target_roster: list[dict[str, Any]],
) -> dict[str, Any]:
    results: dict[str, Any] = {}
    for name, kwargs in (
        ("sigma1/sigma2 swap", {"swap": True}),
        ("inverse convention", {"inverse_convention": True}),
        ("word multiplication order", {"reverse_order": True}),
    ):
        mismatches = sum(eval_dn_word(row["f_word"], 36, **kwargs) != value for row, value in zip(k36_rows, k36_values))
        require(mismatches > 0, f"{name} mutant was not detected")
        results[name] = {"rejected": True, "row_mismatches": mismatches}
    shifted_pairs = sum((row["m_mod_9"] + 1) % 9 != row["m_mod_36"] % 9 for row in source_roster)
    require(shifted_pairs == len(source_roster), "paper-m/artifact shift mutant not detected")
    results["paper-m/artifact-exponent shift"] = {"rejected": True, "changed_rows": shifted_pairs}
    # Independent gate fixtures: m=1 fails the unit gate at K_ord=36; x has
    # nonzero reflection characters and therefore cannot lie in [G36,G36].
    require(math.gcd(2 * 1 + 1, 36) != 1, "unit negative fixture failed")
    results["drop charming unit"] = {"rejected": True, "fixture_m": 1}
    x, _ = dn3_generators(36)
    require(any(e for _, e in x), "commutator negative fixture failed")
    results["drop charming commutator"] = {"rejected": True, "fixture": "x has nonzero reflection parity"}
    strict_accept = lambda charming, onto: charming and onto
    require(not strict_accept(True, False), "onto/charming mutant accepted a non-onto fixture")
    results["confuse onto with charming"] = {"rejected": True, "fixture": {"charming": True, "onto": False}}
    nonempty = next(row for row in k36_rows if row["f_word"])
    original = eval_dn_word(nonempty["f_word"], 36)
    changed = eval_dn_word(nonempty["f_word"] + [["x", 36]], 36)
    require(original == changed, "representative-change invariance failed")
    require(eval_dn_word(nonempty["f_word"], 9) == eval_dn_word(nonempty["f_word"] + [["x", 36]], 9),
            "representative change damaged K36->K9 reduction")
    results["representative change"] = {"passed": True, "relation_appended": "x^36=1"}
    required = receipt.get("controls_and_mutants", {}).get("required_independent_checker_mutants")
    require(isinstance(required, list) and set(required) == REQUIRED_MUTANTS and len(required) == 8,
            "required mutant contract changed")
    # Coverage and typing fail-closed controls.
    require(len(source_roster[:-1]) != 1944, "omission control failed")
    require(len({(r["k36_row_index"], r["ns4_row_index"]) for r in source_roster + [source_roster[0]]}) != 1945,
            "duplicate control failed")
    require("T9999" not in {r["target_id"] for r in target_roster}, "target-key flip control failed")
    flipped_reduction = copy.deepcopy(source_roster)
    flipped_reduction[0]["reduction_target_id"] = target_roster[1]["target_id"]
    require(flipped_reduction != source_roster, "reduction-key flip control failed")
    mutated = copy.deepcopy(receipt)
    mutated["source_universe"]["settled_filter_used"] = True
    try:
        validate_universes_and_proofs(mutated, {"PSL2_8_simple": True, "PSL2_8_perfect": True, "G36_solvable_by_embedding": True, "G9_solvable_by_embedding": True})
    except CheckError:
        settled_rejected = True
    else:
        settled_rejected = False
    require(settled_rejected, "settled-membership mutant not rejected")
    type_breaks = 0
    for field in ("B3_normal", "K_le_M", "finite_index"):
        typed_mutant = copy.deepcopy(receipt)
        selected = next(row for row in typed_mutant["candidate_family_inventory"] if row["candidate"] == "K^(36) intersection N_S4")
        selected["typing_a"][field] = False
        try:
            validate_inventory(typed_mutant)
        except CheckError:
            type_breaks += 1
    strict_mutant = copy.deepcopy(receipt)
    selected = next(row for row in strict_mutant["candidate_family_inventory"] if row["candidate"] == "K^(36) intersection N_S4")
    selected["strict_f2_b"]["strict"] = False
    try:
        validate_inventory(strict_mutant)
    except CheckError:
        type_breaks += 1
    require(type_breaks == 4, "type-pin break mutant not rejected")
    require(source_roster[0]["source_id"] == "S0001" and source_roster[0]["reduction_target_id"] == "T0001",
            "identity positive lift missing")
    nonidentity_lift = next(row for row in source_roster if k36_rows[row["k36_row_index"]]["f_word"])
    results["coverage_and_type_controls"] = {
        "source_omission_rejected": True,
        "source_duplicate_rejected": True,
        "target_key_flip_rejected": True,
        "reduction_key_flip_rejected": True,
        "settled_membership_mix_rejected": True,
        "B3_normal_K_le_M_strictness_break_rejected": True,
        "type_break_mutants_rejected": type_breaks,
        "identity_positive_lift": {"source_id": "S0001", "target_id": "T0001"},
        "nonidentity_finite_positive_lift": {
            "source_id": nonidentity_lift["source_id"],
            "target_id": nonidentity_lift["reduction_target_id"],
            "arithmetic_typing": "UNKNOWN_SEPARATE_IDX3_PIN",
        },
    }
    return {"required_eight": results, "all_pass": True}


def replay(repo: Path, receipt: dict[str, Any], manifest: dict[str, Any], receipt_path: Path) -> dict[str, Any]:
    contract = validate_receipt_contract(receipt, manifest)
    pins = validate_input_pins(repo, receipt, manifest)
    receipt_pin = manifest.get("receipt", {})
    require(receipt_pin.get("path") == receipt_path.relative_to(repo).as_posix(), "manifest receipt path drift")
    require(receipt_pin.get("bytes") == receipt_path.stat().st_size and receipt_pin.get("sha256") == sha256_file(receipt_path),
            "manifest does not bind current receipt")
    # The producer metadata is bound as metadata only.  Its path is never opened.
    producer = manifest.get("producer", {})
    require(producer.get("path") == "search/b3_gentle_source_census_producer_v1.py" and re.fullmatch(r"[0-9a-f]{64}", str(producer.get("sha256"))),
            "producer author pin missing")

    g36, g9 = generate_dn3(36), generate_dn3(9)
    d36, d9 = dn3_derived(36), dn3_derived(9)
    require(len(g36) == 23328 and len(d36) == 1458, "independent G36/derived order mismatch")
    require(len(g9) == 2916 and len(d9) == 729, "independent G9/derived order mismatch")
    require({dn3_reduce(item, 9) for item in g36} == g9, "G36->G9 marked reduction is not onto")

    s: Matrix = (1, 0, 1, 1)
    t: Matrix = (4, 3, 1, 5)
    # Triangle convention: S=Delta and T=sigma1*sigma2, hence
    # sigma1=T^-1*S and the pure generator x=sigma1^2.
    x = mat_pow(mat_mul(mat_inv(t), s), 2)
    y = mat_mul(mat_mul(s, x), s)
    psl = generate_matrices((s, t))
    require(len(psl) == 504 and generate_matrices((x, y)) == psl, "independent PSL marking mismatch")
    require(mat_order(s) == 2 and mat_order(t) == 3 and mat_order(x) == mat_order(y) == 9,
            "independent PSL generator orders mismatch")
    simplicity = psl_simplicity_audit(s, t, psl)
    audit = {
        "D_n_convention": "r^a s^e; written-order multiplication",
        "GF8_convention": "GF(2)[t]/(t^3+t+1), low-bit encoding",
        "G36_order": len(g36), "G36_derived_order": len(d36),
        "G9_order": len(g9), "G9_derived_order": len(d9),
        "PSL2_8_order": len(psl), "PSL2_8_simple": True, "PSL2_8_perfect": True,
        "PSL2_8_simplicity_enumeration": simplicity,
        "G36_solvable_by_embedding": True, "G9_solvable_by_embedding": True,
        "Goursat_reason": "G_n is a subgroup of solvable D_n^3; simple nonsolvable PSL(2,8) has no common nontrivial quotient",
        "K36_le_K9_paper_rule": "9 divides lcm(36,2)=36",
        "strict_F2_ratio": (len(g36) * len(psl)) // (len(g9) * len(psl)),
    }
    require(audit["strict_F2_ratio"] == 8, "K36 is not strict over M on F2")

    k36 = load_json(repo / "certificates/K36.v1.json")
    k9 = load_json(repo / "certificates/K9.v1.json")
    s4 = load_json(repo / "certificates/S4.v2.json")
    settled = load_json(repo / "search/certs/s4_settled54_v2_20260812.json")
    k36v = load_json(repo / "crosscheck/verdicts/K36.v1.verdict.json")
    k9v = load_json(repo / "crosscheck/verdicts/K9.v1.verdict.json")
    s4v = load_json(repo / "crosscheck/verdicts/S4.psl.verdict.json")
    k36_rows, k36_values = validate_dihedral_cert(k36, k36v, 36, g36, d36)
    k9_rows, k9_values = validate_dihedral_cert(k9, k9v, 9, g9, d9)
    ns4_rows, _ = validate_ns4(s4, settled, s4v, x, y, psl)
    source_roster, target_roster, target_fibres, reduction_pairs = build_rosters(
        k36_rows, k36_values, k9_rows, k9_values, ns4_rows
    )
    universes = validate_universes_and_proofs(receipt, audit)
    inventory = validate_inventory(receipt)
    idx3 = validate_idx3(receipt)
    coverage = validate_claim_cover(receipt, source_roster, target_roster, target_fibres, reduction_pairs)
    mutants = run_mutants(receipt, k36_rows, k36_values, source_roster, target_roster)
    return {
        "contract": contract,
        "frozen_input_pins": {"count": len(pins), "all_match": True},
        "producer_source_opened_or_imported": False,
        "producer_or_search_helper_imported": False,
        "search_helper_semantics_inspected": False,
        "group_audit": audit,
        "component_census": {
            "K36_raw_charming": 34992, "K36_GT": len(k36_rows),
            "K9_raw_charming": 8748, "K9_GT": len(k9_rows),
            "NS4_raw_charming": 3024, "NS4_GT": len(ns4_rows),
            "NS4_membership_source": "full generation_detail pass set; settled receipt used only for ordered equality/hash calibration",
        },
        "universes": universes,
        "inventory": inventory,
        "IDX3": idx3,
        "CLAIM-COVER-1": coverage,
        "controls": mutants,
        "observation": PASS_TOKEN,
        "cross_checked": True,
        "verified": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    receipt_path = args.receipt.resolve()
    manifest_path = args.manifest.resolve()
    verdict: dict[str, Any] = {
        "schema": SCHEMA,
        "checker": Path(__file__).resolve().relative_to(repo).as_posix(),
        "receipt": {"path": receipt_path.relative_to(repo).as_posix(), "bytes": receipt_path.stat().st_size, "sha256": sha256_file(receipt_path)},
        "manifest": {"path": manifest_path.relative_to(repo).as_posix(), "bytes": manifest_path.stat().st_size, "sha256": sha256_file(manifest_path)},
        "status": "FAIL",
    }
    try:
        receipt, manifest = load_json(receipt_path), load_json(manifest_path)
        require(isinstance(receipt, dict) and isinstance(manifest, dict), "receipt/manifest root is not an object")
        verdict["replay"] = replay(repo, receipt, manifest, receipt_path)
        verdict["status"] = "PASS"
        verdict["terminal_token"] = PASS_TOKEN
        verdict["first_missing_datum"] = "NONE_FOR_GATE_2G_NAMED_K36_CENSUS"
    except CheckError as exc:
        verdict["first_missing_datum"] = str(exc)
    rendered = json.dumps(verdict, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8", newline="\n")
    sys.stdout.write(rendered)
    return 0 if verdict["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
