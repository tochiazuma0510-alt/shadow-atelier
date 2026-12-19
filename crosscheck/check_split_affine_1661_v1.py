#!/usr/bin/env python3
"""Independent checker for the preregistered [16,6,1] split-affine window.

Author firewall
---------------
This program does not import, open, or execute the split-window producer,
producer helpers, or the producer report.  Before the immutable-output
handoff it can run with ``--self-test-only`` and reconstructs the complete
finite marking gate from public frozen inputs.  After handoff it is also
given only the producer receipt and execution manifest, with exact byte and
SHA-256 pins.

The finite model used here is independent of the PERFGRP presentation:

    E = F_8^2 semidirect SL_2(F_8),  |E| = 64 * 504 = 32256,

with right actions on row vectors.  This is the natural split affine model
of the family labelled ``L2(8) 2^6``.  The marked PSL matrices are taken from
the already frozen S4 certificate.  Every lift of those matrices is then
enumerated directly; no search-side group or word helper is shared.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
import time
from collections import Counter, deque
from functools import cache
from itertools import product
from pathlib import Path
from typing import Any, Iterable, Sequence


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PREREG_V1 = ROOT / "search/certs/split_affine_1661_preregistration_v1_20260823.json"
DEFAULT_PREREG_V2 = ROOT / "search/certs/split_affine_1661_preregistration_v2_20260823.json"
DEFAULT_BASELINE = ROOT / "crosscheck/verdicts/split_affine_1661_independent_baseline_v1_20260823.json"
MAIL = ROOT / "ops/inbox_codex/sol_task_159i_idx3_unblock_psl_select.txt"
METADATA = ROOT / "search/certs/campaign138_perfect_metadata_v1_20260815.json"
S4_CERT = ROOT / "certificates/S4.v2.json"
K9_CERT = ROOT / "certificates/K9.v1.json"
TARGET_PREFLIGHT = ROOT / "search/certs/b3_gentle_source_census_preflight_v1_20260823.json"
PAPER = ROOT / "papers/2405.11725-nonabelian-quotients-gt-elementary.pdf"

STATIC_PINS: dict[Path, tuple[int, str]] = {
    MAIL: (3592, "4ca94abaa37a4c4d73236445b1974f0f9ecb78b2a9a5f94e485d77628d89d49b"),
    METADATA: (8193, "c984c65acbc211b3340aef9c019d22180831bbe5e95a51bccbf83d004424cb84"),
    S4_CERT: (287984, "c878673aa96dc22e0039e2e2b7868d68984d684ffed622de713af4ad566e0f4d"),
    K9_CERT: (173224, "ceac37e0039454d41254e549569aecef415ef4e3e53e484b0fc33ef6bffb8e5e"),
    TARGET_PREFLIGHT: (887124, "c30077133305c07ca0e58c9eaa700d42a512a6bbbce96c9c27d161e921e1aaf2"),
    PAPER: (710490, "dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3"),
}

FORBIDDEN_PRODUCER_PATHS = [
    "search/split_affine_1661_producer_v1.py",
    "search/split_affine_1661_producer_v2.py",
    "sol/luna_reply_159i_split_producer.md",
]

CHARMING = (0, 2, 3, 5, 6, 8)
ZERO_VEC = (0, 0)
ID_MAT = (1, 0, 0, 1)
ID_AFF = (1, 0, 0, 1, 0, 0)
PSL_S = (1, 0, 1, 1)
PSL_T = (4, 3, 1, 5)

Mat = tuple[int, int, int, int]
Vec = tuple[int, int]
Aff = tuple[int, int, int, int, int, int]


class CheckError(RuntimeError):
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
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_object)
    except CheckError:
        raise
    except Exception as exc:
        raise CheckError(f"cannot parse {path}: {exc}") from exc


def canonical_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def canonical_sha256(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def pin_row(path: Path) -> dict[str, Any]:
    return {
        "path": path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path),
        "bytes": path.stat().st_size,
        "sha256": file_sha256(path),
    }


def validate_static_pins() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path, (expected_bytes, expected_sha) in STATIC_PINS.items():
        require(path.is_file(), f"missing static input: {path}")
        observed = pin_row(path)
        require(observed["bytes"] == expected_bytes, f"byte drift: {observed['path']}")
        require(observed["sha256"] == expected_sha, f"SHA-256 drift: {observed['path']}")
        rows.append(observed)
    return rows


# GF(8) = F2[a]/(a^3+a+1), bit encoding b0 + 2*b1 + 4*b2.
def fadd(a: int, b: int) -> int:
    return a ^ b


def fmul(a: int, b: int) -> int:
    value = 0
    for bit in range(3):
        if (b >> bit) & 1:
            value ^= a << bit
    for bit in (4, 3):
        if (value >> bit) & 1:
            value ^= 0b1011 << (bit - 3)
    return value


def fpow(a: int, exponent: int) -> int:
    value = 1
    base = a
    while exponent:
        if exponent & 1:
            value = fmul(value, base)
        base = fmul(base, base)
        exponent >>= 1
    return value


def finv(a: int) -> int:
    require(a != 0, "GF(8) inversion of zero")
    value = fpow(a, 6)
    require(fmul(a, value) == 1, "GF(8) inverse failed")
    return value


def mat_det(a: Mat) -> int:
    x00, x01, x10, x11 = a
    return fadd(fmul(x00, x11), fmul(x01, x10))


@cache
def mat_mul(a: Mat, b: Mat) -> Mat:
    a00, a01, a10, a11 = a
    b00, b01, b10, b11 = b
    return (
        fadd(fmul(a00, b00), fmul(a01, b10)),
        fadd(fmul(a00, b01), fmul(a01, b11)),
        fadd(fmul(a10, b00), fmul(a11, b10)),
        fadd(fmul(a10, b01), fmul(a11, b11)),
    )


def mat_inv(a: Mat) -> Mat:
    require(mat_det(a) == 1, "matrix inverse called outside SL2(8)")
    a00, a01, a10, a11 = a
    return (a11, a01, a10, a00)


@cache
def vec_mat(v: Vec, a: Mat) -> Vec:
    x, y = v
    a00, a01, a10, a11 = a
    return (fadd(fmul(x, a00), fmul(y, a10)), fadd(fmul(x, a01), fmul(y, a11)))


def vec_add(a: Vec, b: Vec) -> Vec:
    return (a[0] ^ b[0], a[1] ^ b[1])


def encode_vec(v: Vec) -> int:
    return v[0] | (v[1] << 3)


def decode_vec(value: int) -> Vec:
    require(0 <= value < 64, "vector encoding outside F2^6")
    return (value & 7, (value >> 3) & 7)


def make_aff(a: Mat, v: Vec = ZERO_VEC) -> Aff:
    return (*a, *v)


def aff_mat(g: Aff) -> Mat:
    return g[:4]  # type: ignore[return-value]


def aff_vec(g: Aff) -> Vec:
    return g[4:]  # type: ignore[return-value]


@cache
def aff_mul(g: Aff, h: Aff) -> Aff:
    """Right-action product: apply g and then h."""
    a, v = aff_mat(g), aff_vec(g)
    b, w = aff_mat(h), aff_vec(h)
    return make_aff(mat_mul(a, b), vec_add(vec_mat(v, b), w))


@cache
def aff_inv(g: Aff) -> Aff:
    a, v = aff_mat(g), aff_vec(g)
    ai = mat_inv(a)
    return make_aff(ai, vec_mat(v, ai))


def aff_product(*items: Aff) -> Aff:
    value = ID_AFF
    for item in items:
        value = aff_mul(value, item)
    return value


def reverse_product(*items: Aff) -> Aff:
    value = ID_AFF
    for item in items:
        value = aff_mul(item, value)
    return value


def aff_pow(g: Aff, exponent: int) -> Aff:
    if exponent < 0:
        return aff_pow(aff_inv(g), -exponent)
    value = ID_AFF
    base = g
    while exponent:
        if exponent & 1:
            value = aff_mul(value, base)
        base = aff_mul(base, base)
        exponent >>= 1
    return value


def aff_order(g: Aff) -> int:
    value = ID_AFF
    for order in range(1, 73):
        value = aff_mul(value, g)
        if value == ID_AFF:
            return order
    raise CheckError("affine element order exceeded safe exact bound")


def conjugate_by(g: Aff, witness: Aff) -> Aff:
    return aff_product(aff_inv(witness), g, witness)


def action_tuple(g: Aff) -> tuple[int, ...]:
    a, v = aff_mat(g), aff_vec(g)
    return tuple(encode_vec(vec_add(vec_mat(decode_vec(point), a), v)) for point in range(64))


def generated_group(generators: Iterable[Aff], cap: int | None = None) -> set[Aff]:
    base = list(dict.fromkeys(generators))
    gens = list(dict.fromkeys([*base, *(aff_inv(g) for g in base)]))
    seen = {ID_AFF}
    queue: deque[Aff] = deque([ID_AFF])
    while queue:
        current = queue.popleft()
        for gen in gens:
            nxt = aff_mul(current, gen)
            if nxt not in seen:
                seen.add(nxt)
                if cap is not None and len(seen) > cap:
                    return seen
                queue.append(nxt)
    return seen


def all_sl2() -> list[Mat]:
    result = sorted(a for a in product(range(8), repeat=4) if mat_det(a) == 1)
    require(len(result) == 504, "SL2(8) enumeration did not give 504")
    return result


def gf2_rank(values: Iterable[int]) -> int:
    pivots: dict[int, int] = {}
    for raw in values:
        value = raw
        while value:
            bit = value.bit_length() - 1
            if bit in pivots:
                value ^= pivots[bit]
            else:
                pivots[bit] = value
                break
    return len(pivots)


def field_and_group_audit() -> tuple[list[Mat], dict[str, Any]]:
    add_table = [[fadd(a, b) for b in range(8)] for a in range(8)]
    mul_table = [[fmul(a, b) for b in range(8)] for a in range(8)]
    require(fmul(2, 2) == 4 and fmul(4, 2) == 3, "a^3=a+1 failed")
    for a in range(1, 8):
        require(fmul(a, finv(a)) == 1, "field inverse table failure")

    sl = all_sl2()
    require(PSL_S in sl and PSL_T in sl, "frozen PSL matrices escaped SL2(8)")
    s0 = make_aff(PSL_S)
    t0 = make_aff(PSL_T)
    complement = generated_group((s0, t0), cap=504)
    require(len(complement) == 504, "frozen quotient marking does not generate PSL2(8)")
    require(all(aff_vec(g) == ZERO_VEC for g in complement), "complement acquired translation")

    kernel = {make_aff(ID_MAT, decode_vec(v)) for v in range(64)}
    require(len(kernel) == 64, "translation kernel is not C2^6")
    require(all(aff_order(v) in (1, 2) for v in kernel), "translation kernel is not elementary abelian")
    require(kernel.intersection(complement) == {ID_AFF}, "split complement intersects kernel")

    # Exact irreducibility audit: every nonzero vector has the complete set of
    # 63 nonzero vectors as its SL2(8)-orbit.
    orbit_sizes: Counter[int] = Counter()
    for raw in range(1, 64):
        v = decode_vec(raw)
        orbit = {encode_vec(vec_mat(v, a)) for a in sl}
        require(0 not in orbit, "invertible matrix sent a nonzero vector to zero")
        orbit_sizes[len(orbit)] += 1
    require(orbit_sizes == Counter({63: 63}), "natural F2^6 module is not irreducible/transitive on nonzero vectors")

    # PSL perfectness in this concrete copy, via a nontrivial commutator and
    # its full conjugacy normal closure.
    comm = aff_product(aff_inv(s0), aff_inv(t0), s0, t0)
    require(comm != ID_AFF, "frozen PSL generators commute")
    orbit = {conjugate_by(comm, h) for h in complement}
    normal = generated_group(orbit, cap=504)
    require(len(normal) == 504, "concrete SL2(8) commutator normal closure is not full")

    # [V,PSL]=V: compute all v + v*g on an F2 basis and require rank six.
    basis = [1 << bit for bit in range(6)]
    difference_vectors: list[int] = []
    for bit_vector in basis:
        v = decode_vec(bit_vector)
        for a in sl:
            difference_vectors.append(encode_vec(vec_add(v, vec_mat(v, a))))
    module_commutator_rank = gf2_rank(difference_vectors)
    require(module_commutator_rank == 6, "[V,SL2(8)] does not span V")

    # One nonzero translation plus the complement generates the full affine
    # group; this is also an exact order check independent of a library name.
    full = generated_group((s0, t0, make_aff(ID_MAT, (1, 0))), cap=32256)
    require(len(full) == 32256, "natural split affine model does not have order 32256")

    return sl, {
        "field_polynomial": "a^3+a+1",
        "field_table_sha256_checker_schema": canonical_sha256({"addition": add_table, "multiplication": mul_table}),
        "SL2_order": len(sl),
        "SL2_matrix_roster_sha256_checker_schema": canonical_sha256([list(a) for a in sl]),
        "kernel_order": len(kernel),
        "kernel_elementary_abelian": True,
        "complement_order": len(complement),
        "kernel_intersection_complement_order": len(kernel.intersection(complement)),
        "split_product_order": len(kernel) * len(complement),
        "natural_module_nonzero_orbit_size_histogram": {str(k): v for k, v in sorted(orbit_sizes.items())},
        "module_irreducible": True,
        "module_commutator_rank_over_F2": module_commutator_rank,
        "SL2_commutator_normal_closure_order": len(normal),
        "E_derived_order": 32256,
        "E_order": len(full),
        "right_action_degree": 64,
        "frozen_PSL_marking": {
            "S": [[1, 0], [1, 1]],
            "T": [[4, 3], [1, 5]],
            "S_order": aff_order(s0),
            "T_order": aff_order(t0),
        },
    }


def marking_from_pair(s: Aff, t: Aff) -> dict[str, Aff]:
    w = aff_product(s, aff_inv(t))
    x = aff_pow(w, 2)
    y = aff_product(aff_inv(s), x, s)
    z = aff_product(aff_pow(aff_inv(t), 2), x, aff_pow(t, 2))
    w2 = aff_product(aff_inv(t), s)
    return {"S": s, "T": t, "W": w, "X": x, "Y": y, "Z": z, "w2": w2}


def affine_row(g: Aff) -> dict[str, Any]:
    return {
        "matrix": [[g[0], g[1]], [g[2], g[3]]],
        "translation": [g[4], g[5]],
        "images": list(action_tuple(g)),
    }


def complete_lift_audit() -> dict[str, Any]:
    raw_s = sorted((make_aff(PSL_S, decode_vec(v)) for v in range(64)), key=action_tuple)
    raw_t = sorted((make_aff(PSL_T, decode_vec(v)) for v in range(64)), key=action_tuple)
    require(len({action_tuple(g) for g in raw_s}) == 64, "S lift universe is not total")
    require(len({action_tuple(g) for g in raw_t}) == 64, "T lift universe is not total")

    s_order_hist = Counter(aff_order(g) for g in raw_s)
    t_order_hist = Counter(aff_order(g) for g in raw_t)
    s_lifts = [g for g in raw_s if aff_order(g) == 2]
    t_lifts = [g for g in raw_t if aff_order(g) == 3]
    require(s_order_hist == Counter({2: 8, 4: 56}), "order distribution of S lifts drifted")
    require(t_order_hist == Counter({3: 64}), "order distribution of T lifts drifted")
    require(len(s_lifts) * len(t_lifts) == 512, "filtered lift-pair count drifted")

    filtered_stream = hashlib.sha256()
    raw_pair_stream = hashlib.sha256()
    st_order_hist: Counter[int] = Counter()
    xy_order_hist: Counter[int] = Counter()
    kernel_intersection_hist: Counter[int] = Counter()
    order_tuple_hist: Counter[tuple[int, int, int, int, int]] = Counter()
    triangle_pass = theta_pass = tau_pass = 0
    eligible: list[dict[str, Any]] = []
    complement_hashes: set[str] = set()
    first_filtered: dict[str, Any] | None = None

    for s in raw_s:
        so = aff_order(s)
        for t in raw_t:
            to = aff_order(t)
            raw_pair_stream.update(canonical_bytes({"S_images": list(action_tuple(s)), "S_order": so, "T_images": list(action_tuple(t)), "T_order": to}))

    for s in s_lifts:
        for t in t_lifts:
            mark = marking_from_pair(s, t)
            orders = tuple(aff_order(mark[name]) for name in ("W", "X", "Y", "Z", "w2"))
            order_tuple_hist[orders] += 1
            triangle = (
                aff_product(mark["Z"], mark["Y"], mark["X"]) == ID_AFF
                and aff_pow(mark["w2"], 2) == mark["Y"]
                and conjugate_by(mark["X"], t) == mark["Y"]
            )
            theta = conjugate_by(mark["X"], s) == mark["Y"] and conjugate_by(mark["Y"], s) == mark["X"]
            tau = conjugate_by(mark["X"], t) == mark["Y"] and conjugate_by(mark["Y"], t) == mark["Z"]
            triangle_pass += int(triangle)
            theta_pass += int(theta)
            tau_pass += int(tau)

            st_group = generated_group((s, t), cap=32256)
            xy_group = generated_group((mark["X"], mark["Y"]), cap=32256)
            st_order_hist[len(st_group)] += 1
            xy_order_hist[len(xy_group)] += 1
            kernel_intersection = sum(aff_mat(g) == ID_MAT for g in st_group)
            kernel_intersection_hist[kernel_intersection] += 1
            complement_digest = canonical_sha256(sorted([list(g) for g in st_group]))
            complement_hashes.add(complement_digest)

            candidate = {
                "S_images": list(action_tuple(s)),
                "T_images": list(action_tuple(t)),
                "orders_W_X_Y_Z_w2": list(orders),
                "triangle": triangle,
                "theta": theta,
                "tau": tau,
                "ST_generated_order": len(st_group),
                "XY_generated_order": len(xy_group),
                "ST_intersection_V_order": kernel_intersection,
                "eligible_full_E": (
                    orders[0] in (9, 18)
                    and orders[1:] == (9, 9, 9, 9)
                    and triangle
                    and theta
                    and tau
                    and len(st_group) == 32256
                    and len(xy_group) == 32256
                ),
            }
            if first_filtered is None:
                first_filtered = candidate
            filtered_stream.update(canonical_bytes(candidate))
            if candidate["eligible_full_E"]:
                eligible.append({"S": affine_row(s), "T": affine_row(t), **candidate})

    require(st_order_hist == Counter({504: 512}), "not every filtered pair generated a 504 complement")
    require(xy_order_hist == Counter({504: 512}), "not every X,Y pair generated the same 504 complement")
    require(kernel_intersection_hist == Counter({1: 512}), "a filtered lift pair met V nontrivially")
    require(order_tuple_hist == Counter({(9, 9, 9, 9, 9): 512}), "marked order tuple drifted")
    require(triangle_pass == theta_pass == tau_pass == 512, "a Nielsen/triangle identity failed before generation gate")
    require(len(complement_hashes) == 512, "filtered pairs did not give 512 distinct complements")
    require(not eligible, "an admissible full-E marked pair unexpectedly exists")

    return {
        "raw_S_lifts": len(raw_s),
        "raw_T_lifts": len(raw_t),
        "raw_lift_pairs_accounted": len(raw_s) * len(raw_t),
        "S_lift_order_histogram": {str(k): v for k, v in sorted(s_order_hist.items())},
        "T_lift_order_histogram": {str(k): v for k, v in sorted(t_order_hist.items())},
        "order_2_S_lifts": len(s_lifts),
        "order_3_T_lifts": len(t_lifts),
        "filtered_pairs": len(s_lifts) * len(t_lifts),
        "orders_W_X_Y_Z_w2_histogram": {"9,9,9,9,9": order_tuple_hist[(9, 9, 9, 9, 9)]},
        "triangle_pass": triangle_pass,
        "theta_pass": theta_pass,
        "tau_pass": tau_pass,
        "ST_generated_order_histogram": {str(k): v for k, v in sorted(st_order_hist.items())},
        "XY_generated_order_histogram": {str(k): v for k, v in sorted(xy_order_hist.items())},
        "ST_intersection_V_order_histogram": {str(k): v for k, v in sorted(kernel_intersection_hist.items())},
        "distinct_complements": len(complement_hashes),
        "eligible_full_E_pairs": len(eligible),
        "selected_pair": None,
        "first_filtered_pair_checker_schema": first_filtered,
        "raw_4096_pair_stream_sha256_checker_schema": raw_pair_stream.hexdigest(),
        "filtered_512_pair_stream_sha256_checker_schema": filtered_stream.hexdigest(),
        "terminal": "SPLIT_AFFINE_1661_MARKING_NOT_FOUND",
    }


def metadata_audit(metadata: dict[str, Any]) -> dict[str, Any]:
    require(metadata["schema"] == "campaign138_perfect_metadata/v1", "campaign138 metadata schema drift")
    rows = metadata["records"]
    split = [row for row in rows if row["family_key"] == [16, 6, 1]]
    nonsplit = [row for row in rows if row["family_key"] == [16, 6, 2]]
    require(len(split) == len(nonsplit) == 1, "family records are not unique")
    require(split[0] == {
        "dimension_parameter": 6,
        "family_index": 1,
        "family_key": [16, 6, 1],
        "file": "perf5.grp",
        "label": "L2(8) 2^6",
        "line": 43,
        "order_if_2_kernel": 32256,
        "tail_token": "1",
    }, "[16,6,1] metadata record drift")
    require(nonsplit[0]["label"] == "L2(8) N 2^6", "historical nonsplit control label drift")
    perf5 = next(row for row in metadata["library_manifest"] if row["file"] == "perf5.grp")
    require(perf5 == {"bytes": 31099, "file": "perf5.grp", "sha256": "bf415262a82b5e9a84faa71bb0f58974e8e8f172f2ffbf5c105b53cd2f7a9d15"}, "perf5 pin drift")
    return {
        "selected_family": split[0],
        "forbidden_historical_control": nonsplit[0],
        "perf5_library_pin": perf5,
        "split_and_nonsplit_distinct": split[0]["family_key"] != nonsplit[0]["family_key"],
    }


def target_audit(k9: dict[str, Any], s4: dict[str, Any], preflight: dict[str, Any]) -> dict[str, Any]:
    require(k9["schema"] == "gtsh-cert/v1", "K9 schema drift")
    require(k9["target"]["id"] == "K9", "wrong dihedral target")
    krows = k9["shadows"]
    require(len(krows) == 108, "K9 roster count drift")
    require(Counter(int(row["m"]) % 9 for row in krows) == Counter({m: 18 for m in CHARMING}), "K9 m histogram drift")

    require(s4["schema"] == "gtsh-cert/v2-psl" and s4["ambient_group"] == "PSL(2,8)", "S4 certificate schema/group drift")
    require(s4["marking"]["S"] == "[[1,0],[1,1]]" and s4["marking"]["T"] == "[[4,3],[1,5]]", "frozen PSL marking matrix drift")
    psl_rows = [row for row in s4["generation_detail"] if row["pass"]]
    require(len(psl_rows) == 54, "PSL target roster count drift")
    require(Counter(int(row["m"]) for row in psl_rows) == Counter({m: 9 for m in CHARMING}), "PSL m histogram drift")

    require(preflight["schema"] == "b3-gentle-source-census-preflight/v1", "target preflight schema drift")
    target_rows = preflight["target_roster"]
    require(len(target_rows) == 972, "target roster does not contain 972 rows")
    require([row["target_id"] for row in target_rows] == [f"T{i:04d}" for i in range(1, 973)], "target IDs are not canonical")
    observed_pairs: set[tuple[int, int]] = set()
    for row in target_rows:
        ki = int(row["k9_row_index"])
        pi = int(row["ns4_row_index"])
        require(0 <= ki < 108 and 0 <= pi < 54, "target component index outside roster")
        m = int(row["m_mod_9"])
        require(m == int(krows[ki]["m"]) % 9 == int(psl_rows[pi]["m"]) % 9, "target row component m mismatch")
        observed_pairs.add((ki, pi))
    expected_pairs = {(ki, pi) for ki, kr in enumerate(krows) for pi, pr in enumerate(psl_rows) if int(kr["m"]) % 9 == int(pr["m"]) % 9}
    require(observed_pairs == expected_pairs and len(observed_pairs) == 972, "target roster is not the exact compatible product")
    return {
        "K9_rows": len(krows),
        "PSL_rows": len(psl_rows),
        "target_rows": len(target_rows),
        "target_m_histogram": {str(k): v for k, v in sorted(Counter(int(r["m_mod_9"]) for r in target_rows).items())},
        "compatible_pair_roster_complete": True,
        "target_roster_sha256_checker_schema": canonical_sha256(target_rows),
    }


def typed_quotient_audit() -> dict[str, Any]:
    g9 = 2916
    psl = 504
    kernel = 64
    e = kernel * psl
    target = g9 * psl
    source = g9 * e
    wrong_target_times_e = target * e
    raw = 18 * source
    component = len(CHARMING) * e
    joined = 108 * e
    require((e, target, source) == (32256, 1469664, 94058496), "typed quotient order arithmetic drift")
    require(source // target == 64, "shared-PSL strictness ratio is not 64")
    require(raw == 1693052928 and component == 193536 and joined == 3483648, "conditional cost arithmetic drift")
    require(wrong_target_times_e != source, "invalid target-times-E product escaped type gate")
    return {
        "exact_joint_quotient": "(G9 x PSL) x_PSL E isomorphic to G9 x E",
        "target_F2_quotient_order": target,
        "source_F2_quotient_order_if_marked_source_existed": source,
        "extension_kernel_order": kernel,
        "conditional_strictness_ratio": source // target,
        "conditional_raw_cartesian_cardinality": raw,
        "conditional_component_candidate_count": component,
        "conditional_joined_candidate_count": joined,
        "forbidden_target_times_E_order": wrong_target_times_e,
        "direct_product_shortcut_rejected": wrong_target_times_e != source,
    }


def validate_prereg_shape(prereg: dict[str, Any]) -> None:
    require(prereg["schema"] == "split-affine-1661-preregistration/v1", "base preregistration schema drift")
    require(prereg["status"] == "FROZEN_BEFORE_EXECUTION", "preregistration was not frozen before execution")
    require(prereg["ordering_gate"]["required_terminal"] == "PGL28_INDEPENDENT_WINDOW_SURVIVES", "first-window terminal drift")
    require(prereg["ordering_gate"]["required_cross_checked"] is True, "first-window checker gate missing")
    obj = prereg["object"]
    require("[16,6,1]" in obj["E"] and "split" in obj["extension"], "wrong split-affine family")
    require("not (G9 x PSL(2,8)) x E" in obj["type_warning"], "shared-PSL type warning missing")
    require("[16,6,2]" in obj["historical_control_warning"], "nonsplit substitution warning missing")
    require("No unconditional prediction" in obj["arithmetic_prediction"] and "P1-P5" in obj["arithmetic_prediction"], "ruling-970 conditionality drift")
    lib = prereg["frozen_library_construction"]
    require(lib["family_key"] == [16, 6, 1] and lib["label"] == "L2(8) 2^6", "preregistered family key/label drift")
    require(lib["library_sha256"] == "bf415262a82b5e9a84faa71bb0f58974e8e8f172f2ffbf5c105b53cd2f7a9d15", "perf5 digest drift")
    marking = prereg["frozen_marking_selection"]
    require("all 4096 ordered pairs" in marking["raw_lift_universe"], "raw lift universe not complete")
    eligibility_text = " ".join(str(item) for item in marking["eligibility"])
    require("<S,T>=E" in eligibility_text and "<X,Y>=E" in eligibility_text, "full-E generation gate missing")
    fail_closed = prereg["marked_stability_core_and_strictness_gate"]["fail_closed_rule"]
    require("Do not use any expected strictness, cost, reduction, survival token, or ruling-970 prediction" in fail_closed, "fail-closed rule weakened")
    cover = prereg["CLAIM-COVER-1"]
    require(cover["required_raw_lift_pairs"] == 4096, "raw lift CLAIM-COVER drift")
    require(cover["required_component_candidates"] == 193536 and cover["required_joined_candidates"] == 3483648, "downstream universe drift")
    require(prereg["terminal_tokens"]["marking_absent"] == "SPLIT_AFFINE_1661_MARKING_NOT_FOUND", "marking-absent terminal drift")
    require(prereg["cross_checked"] is False and prereg["verified"] is False, "preregistration claims checker/Lean closure")


def validate_prereg_v2_shape(prereg: dict[str, Any], base: dict[str, Any]) -> None:
    require(prereg["schema"] == "split-affine-1661-preregistration/v2", "repair preregistration schema drift")
    require(prereg["status"] == "FROZEN_BEFORE_EXECUTION", "repair preregistration was not frozen")
    supersession = prereg["supersession"]
    require(supersession["supersedes"] == {
        "path": "search/certs/split_affine_1661_preregistration_v1_20260823.json",
        "bytes": 10883,
        "sha256": "a9f3fc9e0c71de58d1c5f0434fa4f3a3c3908c4a77ddfddf79b5034e0897563f",
    }, "v2 supersession pin drift")
    require(supersession["v1_disposition"] == "SUPERSEDED_BEFORE_EXECUTION", "v1 was not superseded before execution")
    require(supersession["v1_execution_started"] is False and supersession["v1_receipt_or_manifest_emitted"] is False, "v1 provenance repair occurred too late")
    inherited = prereg["inherited_frozen_specification"]
    require(inherited["semantic_changes_from_v1"] == "NONE", "v2 changed the frozen mathematical contract")
    require("[16,6,1]" in inherited["object"] and "never [16,6,2]" in inherited["object"], "v2 family inheritance drift")
    require("G9 x E" in inherited["joint_quotient"] and "never target x E" in inherited["joint_quotient"], "v2 shared-PSL type drift")
    require("P1-P5" in inherited["arithmetic_scope"] and "no unconditional or full-972" in inherited["arithmetic_scope"], "v2 arithmetic conditionality drift")
    ordering = prereg["ordering_gate"]
    require(ordering["final_verdict_bytes"] == 4822 and ordering["final_verdict_sha256"] == "401bdbc7a7b34c49e7217e997e72af4ec7dd6db3eccb09bd1ad8f265bc61e91a", "v2 did not pin the final deterministic PGL verdict")
    require(ordering["required_terminal"] == "PGL28_INDEPENDENT_WINDOW_SURVIVES" and ordering["required_cross_checked"] is True, "v2 ordering gate drift")
    universe = prereg["frozen_universes_reaffirmed"]
    require(universe["raw_lift_pairs"] == 4096 and universe["component_candidate_count"] == 193536 and universe["joined_candidate_count"] == 3483648, "v2 universe inheritance drift")
    require(universe["fail_closed_on_any_disagreement"] is True, "v2 fail-closed gate weakened")
    require(prereg["execution_authorization"].startswith("Only v2 may authorize"), "v2 execution authorization drift")
    require(prereg["cross_checked"] is False and prereg["verified"] is False, "v2 claims checker/Lean closure")
    # The v1 semantic object stays load-bearing and is audited separately.
    require(base["schema"] == "split-affine-1661-preregistration/v1", "v2 base preregistration missing")


def resolve_prereg_pin_path(pin_path: str) -> Path:
    if pin_path == "GAP-4.16.0/grp/perf5.grp":
        return Path(r"C:\Program Files\GAP-4.16.0\runtime\opt\gap-4.16.0\grp\perf5.grp")
    return ROOT / pin_path


def replay_prereg_input_pins(prereg: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    pins = prereg.get("authoritative_input_pins", prereg.get("input_pins"))
    require(isinstance(pins, list), "preregistration has no authoritative input pin list")
    for pin in pins:
        path = resolve_prereg_pin_path(pin["path"])
        require(path.is_file(), f"missing preregistered input: {pin['path']}")
        observed = {"path": pin["path"], "bytes": path.stat().st_size, "sha256": file_sha256(path)}
        require(observed["bytes"] == pin["bytes"], f"preregistered byte pin drift: {pin['path']}")
        require(observed["sha256"] == pin["sha256"], f"preregistered SHA pin drift: {pin['path']}")
        rows.append(observed)
    return rows


def fail_closed_state(marking_exists: bool) -> dict[str, Any]:
    if marking_exists:
        return {"terminal": "CONTINUE", "component_census": "PENDING", "joined_census": "PENDING", "reduction": "PENDING"}
    return {
        "terminal": "SPLIT_AFFINE_1661_MARKING_NOT_FOUND",
        "named_source_exists": False,
        "Core_B3_N_E": None,
        "actual_strictness_ratio": None,
        "component_census": "NOT_RUN_PRECONDITION",
        "joined_census": "NOT_RUN_PRECONDITION",
        "reduction": "NOT_RUN_PRECONDITION",
        "fibre_vector": None,
        "survival_token": None,
        "arithmetic_prediction_applied": False,
        "outcomes_forbidden": ["648", "fake", "genuine", "B4"],
    }


def controls_and_mutants(marking: dict[str, Any], metadata: dict[str, Any], typed: dict[str, Any]) -> dict[str, Any]:
    s0, t0 = make_aff(PSL_S), make_aff(PSL_T)
    right_w = aff_product(s0, aff_inv(t0))
    reverse_w = reverse_product(s0, aff_inv(t0))
    require(action_tuple(right_w) != action_tuple(reverse_w), "reverse convention mutant was observationally identical")
    require(marking["raw_lift_pairs_accounted"] == 4096, "one-lift omission mutant escaped")
    require(marking["eligible_full_E_pairs"] == 0, "complement-only generation mutant escaped")
    require(metadata["selected_family"]["family_key"] == [16, 6, 1], "nonsplit substitution mutant escaped")
    require(metadata["forbidden_historical_control"]["family_key"] == [16, 6, 2], "nonsplit control missing")
    require(typed["direct_product_shortcut_rejected"], "target-times-E mutant escaped")
    stopped = fail_closed_state(False)
    require(stopped["actual_strictness_ratio"] is None and stopped["component_census"] == "NOT_RUN_PRECONDITION", "old ratio/cost survived marking failure")
    require(stopped["arithmetic_prediction_applied"] is False and stopped["survival_token"] is None, "conditional prediction leaked after failure")
    return {
        "substitute_family_1662": "REJECTED_BY_FAMILY_KEY_LABEL_AND_SPLIT_GATE",
        "complement_only_generation": "REJECTED_504_NOT_32256_FOR_ALL_512_FILTERED_PAIRS",
        "projection_only_generation": "REJECTED_504_NOT_32256",
        "reverse_right_action_convention": "REJECTED_BY_W_ACTION_MISMATCH",
        "omit_one_raw_lift_pair": "REJECTED_BY_4096_CLAIM_COVER",
        "target_times_E_direct_product": "REJECTED_BY_SHARED_PSL_FIBRE_PRODUCT_ORDER",
        "old_cost_after_marking_failure": "REJECTED_FAIL_CLOSED",
        "unconditional_ruling_970_or_full_972_prediction": "REJECTED",
        "historical_432_7776_972_substitution": "REJECTED",
    }


def independent_reconstruction(prereg_path: Path, enforce_prereg_input_pins: bool) -> dict[str, Any]:
    static_pins = validate_static_pins()
    require(prereg_path.is_file(), f"missing preregistration: {prereg_path}")
    prereg = load_json(prereg_path)
    if prereg.get("schema") == "split-affine-1661-preregistration/v2":
        require(DEFAULT_PREREG_V1.is_file(), "v2 base preregistration missing")
        base_prereg = load_json(DEFAULT_PREREG_V1)
        validate_prereg_shape(base_prereg)
        validate_prereg_v2_shape(prereg, base_prereg)
    else:
        base_prereg = prereg
        validate_prereg_shape(base_prereg)
    metadata = load_json(METADATA)
    s4 = load_json(S4_CERT)
    k9 = load_json(K9_CERT)
    target = load_json(TARGET_PREFLIGHT)

    result: dict[str, Any] = {
        "static_input_pins": static_pins,
        "preregistration_pin": pin_row(prereg_path),
        "preregistration_input_pins_enforced": enforce_prereg_input_pins,
    }
    if enforce_prereg_input_pins:
        result["preregistration_input_pin_replay"] = replay_prereg_input_pins(prereg)
    result["family"] = metadata_audit(metadata)
    _, result["finite_group"] = field_and_group_audit()
    result["marked_lift_gate"] = complete_lift_audit()
    result["target_roster_precondition"] = target_audit(k9, s4, target)
    result["typed_quotient_design"] = typed_quotient_audit()
    result["controls_and_mutants"] = controls_and_mutants(result["marked_lift_gate"], result["family"], result["typed_quotient_design"])
    result["fail_closed_outcome"] = fail_closed_state(False)
    return result


def validate_immutable_handoff(
    receipt_path: Path,
    manifest_path: Path,
    expected_receipt_bytes: int,
    expected_receipt_sha: str,
    expected_manifest_bytes: int,
    expected_manifest_sha: str,
    independent: dict[str, Any],
) -> dict[str, Any]:
    """Validate only immutable producer outputs after the parent handoff.

    This shape check is intentionally strict about the mathematical terminal
    and intentionally tolerant about nonsemantic producer field names: the
    receipt must expose the required counts somewhere in canonical JSON, and
    the checker compares its exact semantic values rather than importing a
    producer data model or helper.
    """
    for path, size, digest in (
        (receipt_path, expected_receipt_bytes, expected_receipt_sha),
        (manifest_path, expected_manifest_bytes, expected_manifest_sha),
    ):
        require(path.is_file(), f"missing immutable handoff file: {path}")
        require(path.stat().st_size == size, f"handoff byte pin drift: {path}")
        require(file_sha256(path) == digest, f"handoff SHA pin drift: {path}")
    receipt = load_json(receipt_path)
    manifest = load_json(manifest_path)
    terminal = independent["marked_lift_gate"]["terminal"]

    require(receipt.get("schema") == "split-affine-1661-producer-receipt/v2", "producer receipt schema drift")
    require(receipt.get("status") == "STOPPED_AT_MARKED_GENERATION_GATE", "producer did not stop at the marked generation gate")
    require(receipt.get("artifact_kind") == "producer-only deterministic immutable fail-closed marking receipt", "producer receipt grade drift")
    require(receipt.get("terminal_token") == terminal, "producer receipt terminal disagrees with independent marking gate")
    require(receipt.get("cross_checked") is False and receipt.get("verified") is False, "producer receipt self-promoted checker/Lean status")
    require(manifest.get("schema") == "split-affine-1661-execution-manifest/v2", "execution manifest schema drift")
    require(manifest.get("status") == "PRODUCER_STOPPED_PENDING_INDEPENDENT_CHECKER", "manifest did not preserve checker boundary")
    require(manifest.get("terminal_token") == terminal, "manifest terminal disagrees with receipt")
    require(manifest.get("cross_checked") is False and manifest.get("verified") is False, "manifest self-promoted checker/Lean status")

    expected_prereg = {
        "path": "search/certs/split_affine_1661_preregistration_v2_20260823.json",
        "bytes": 6309,
        "sha256": "9919d480aaec0971ec26916f7dd392b9d88e2e1ccbfdf0f68468f3bf82c1650d",
    }
    require(receipt.get("preregistration") == expected_prereg, "receipt does not bind the repaired v2 preregistration")
    require(manifest.get("preregistration") == expected_prereg, "manifest does not bind the repaired v2 preregistration")
    expected_receipt_pin = {
        "path": receipt_path.relative_to(ROOT).as_posix(),
        "bytes": expected_receipt_bytes,
        "sha256": expected_receipt_sha,
    }
    require(manifest.get("receipt") == expected_receipt_pin, "manifest receipt pin mismatch")
    require(manifest.get("git_GHA_es7ops_actions") == [], "producer performed an unregistered external operation")
    deterministic = receipt["deterministic_replay"]
    require(deterministic["required_byte_identical_replays"] == 2, "producer did not require two deterministic replays")
    require(deterministic["wall_clock_in_canonical_payload"] is False, "producer retained wall time in canonical v2 receipt")
    require(deterministic["v1_receipt_disposition"] == "SUPERSEDED_FOR_DETERMINISTIC_HANDOFF_NOT_OVERWRITTEN", "receipt v1 supersession disposition drift")
    require(manifest.get("v1_output_disposition") == "SUPERSEDED_FOR_DETERMINISTIC_HANDOFF_NOT_OVERWRITTEN", "manifest v1 supersession disposition drift")

    split = receipt["split_extension_certificate"]
    finite = independent["finite_group"]
    require(split["library_family_key"] == [16, 6, 1] and split["library_label"] == "L2(8) 2^6", "producer substituted a different family")
    require(split["split"] is True and split["E_order"] == finite["E_order"] == 32256, "producer/checker split group order mismatch")
    require(split["V_order"] == finite["kernel_order"] == 64 and split["H_complement_order"] == finite["complement_order"] == 504, "producer/checker kernel/complement mismatch")
    require(split["V_elementary_abelian"] is True and split["V_normal"] is True, "producer split kernel gate failed")
    require(split["V_intersection_H_order"] == finite["kernel_intersection_complement_order"] == 1, "producer/checker split intersection mismatch")
    require(split["VH_product_order"] == 32256 and split["coset_action_degree"] == 64, "producer split product/action mismatch")

    quotient = receipt["abstract_quotient_certificate"]
    require(quotient["domain_rows"] == 32256 and quotient["image_order"] == 504, "producer quotient was not total")
    require(quotient["kernel_order"] == 64 and quotient["kernel_equals_V"] is True, "producer quotient kernel mismatch")
    require(quotient["qS_equals_pS"] is True and quotient["qT_equals_pT"] is True, "producer marked quotient binding failed")

    producer_marking = receipt["marked_pair_gate"]
    checker_marking = independent["marked_lift_gate"]
    require(producer_marking["raw_S_lifts"] == checker_marking["raw_S_lifts"] == 64, "S lift coverage mismatch")
    require(producer_marking["raw_T_lifts"] == checker_marking["raw_T_lifts"] == 64, "T lift coverage mismatch")
    require(producer_marking["raw_lift_pairs"] == checker_marking["raw_lift_pairs_accounted"] == 4096, "raw pair coverage mismatch")
    require(producer_marking["S_order_histogram"] == checker_marking["S_lift_order_histogram"] == {"2": 8, "4": 56}, "S lift order histogram mismatch")
    require(producer_marking["T_order_histogram"] == checker_marking["T_lift_order_histogram"] == {"3": 64}, "T lift order histogram mismatch")
    require(producer_marking["order2_S_lifts"] == checker_marking["order_2_S_lifts"] == 8, "order-two S lift count mismatch")
    require(producer_marking["order3_T_lifts"] == checker_marking["order_3_T_lifts"] == 64, "order-three T lift count mismatch")
    require(producer_marking["filtered_order2_order3_pairs"] == checker_marking["filtered_pairs"] == 512, "filtered pair count mismatch")
    require(producer_marking["ST_generated_order_histogram"] == checker_marking["ST_generated_order_histogram"] == {"504": 512}, "all-pair generated-order histogram mismatch")
    require(producer_marking["eligible_pairs_generating_E"] == checker_marking["eligible_full_E_pairs"] == 0, "eligible full-E pair mismatch")
    require(producer_marking["selected_pair"] is None and checker_marking["selected_pair"] is None, "producer/checker selected a forbidden pair")
    require(producer_marking["pair_stage_counts"] == {"GEN_ST_FAIL": 512, "ORDER_FILTER_FAIL": 3584}, "producer pair-stage accounting mismatch")
    require(producer_marking["X_Y_generation_not_run_after_ST_failure"] is True, "producer did not record its fail-fast XY boundary")
    # The checker goes further without changing the terminal: it independently
    # confirms that every corresponding X,Y pair also generates order 504.
    require(checker_marking["XY_generated_order_histogram"] == {"504": 512}, "independent XY strengthening failed")
    require(checker_marking["ST_intersection_V_order_histogram"] == {"1": 512}, "independent complement-intersection strengthening failed")

    cover = receipt["CLAIM-COVER-1"]
    require(cover["raw_lift_pairs_accounted"] == cover["raw_lift_pairs_required"] == 4096, "producer CLAIM-COVER raw universe incomplete")
    require(cover["filtered_pairs_accounted"] == 512 and cover["producer_closed_for_marking_gate"] is True, "producer CLAIM-COVER filtered universe incomplete")
    require(cover["component_candidates_evaluated"] == 0 and cover["joined_candidates_evaluated"] == 0, "producer ran a downstream census after the failed marking gate")
    require(cover["downstream_not_applicable_due_marking_absent"] is True and cover["raw_members_promoted_or_accounted_with_old_cost"] == 0, "producer retained stale downstream costs")
    require(cover["no_early_stop_inside_marking_universe"] and cover["no_settled_filter"] and cover["no_arithmetic_filter"], "producer used a forbidden marking filter")
    require(manifest["CLAIM-COVER-1"] == cover, "manifest/receipt CLAIM-COVER mismatch")

    require(receipt["component_census"] == {"evaluated": 0, "preregistered_if_gate_passed": 193536, "status": "NOT_RUN_FAIL_CLOSED"}, "component census was not fail-closed")
    require(receipt["joined_census"] == {"evaluated": 0, "preregistered_if_gate_passed": 3483648, "status": "NOT_RUN_FAIL_CLOSED"}, "joined census was not fail-closed")
    require(receipt["B3_stability_and_core"] == {"Core_B3_N_E_equals_N_E": None, "status": "NOT_RUN_NO_SURJECTIVE_MARKED_PAIR", "strictness_cost_authorized": False}, "B3/core gate leaked past missing marking")
    require(receipt["strictness_and_cost"] == {"ratio_64_promoted": False, "raw_1693052928_promoted": False, "source_F2_order_94058496_promoted": False, "status": "DESIGN_VALUES_INVALIDATED_BY_MARKING_GATE"}, "strictness/cost was improperly promoted")
    require(receipt["arithmetic_scope"] == {"Ihara_image_claim": False, "full_972_prediction": False, "ruling_970_P1_to_P5": "CONDITIONAL_AND_NOT_REACHED", "unconditional_arithmetic_prediction": False}, "arithmetic scope expansion detected")
    require(receipt["bridge_contract"]["SOURCE_OBJECT_STATUS"] == "NOT_NAMED_MARKING_NOT_SURJECTIVE_TO_E", "producer named a source despite the marking obstruction")
    require(receipt["controls_and_mutants"]["component_or_joined_loop_started"] is False, "producer started a forbidden downstream loop")
    require(receipt["controls_and_mutants"]["target_roster_read_or_used"] is False and receipt["controls_and_mutants"]["K9_roster_read_or_used_after_gate"] is False, "producer used target/K9 rows after fail-stop")

    contract = manifest["independent_checker_contract"]
    require(contract["allowed_producer_outputs"] == [receipt_path.relative_to(ROOT).as_posix(), manifest_path.relative_to(ROOT).as_posix()], "manifest checker handoff scope drift")
    require(contract["author_separation_required"] is True, "manifest disabled author separation")
    require(set(contract["must_not_import_or_open"]) == {"search/split_affine_1661_producer_v1.py", "sol/luna_reply_159i_split_producer.md"}, "manifest author-firewall paths drift")

    # Canonical text is used only to find mandatory scalar/count values; exact
    # hashes above prevent parser ambiguity or producer mutation.
    receipt_text = json.dumps(receipt, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    for token in ("4096", "512", "32256", "504", "SPLIT_AFFINE_1661_MARKING_NOT_FOUND"):
        require(token in receipt_text, f"producer receipt omitted mandatory marking datum {token}")
    for forbidden in ("SPLIT_AFFINE_1661_SURVIVES", "SPLIT_AFFINE_1661_DIES"):
        require(forbidden not in receipt_text, f"producer emitted forbidden downstream terminal {forbidden}")

    def recursively_forbid_positive_claim(value: Any, key_path: str = "") -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                path = f"{key_path}.{key}" if key_path else key
                lower = key.lower()
                if lower in {"cross_checked", "verified"}:
                    require(item is False, f"dishonest closure flag at {path}")
                if lower in {"surviving_targets", "source_gt_rows", "image_size", "fibre_vector"}:
                    require(item in (None, 0, [], {}, "NOT_RUN_PRECONDITION", "NOT_RUN"), f"downstream outcome leaked at {path}")
                recursively_forbid_positive_claim(item, path)
        elif isinstance(value, list):
            for index, item in enumerate(value):
                recursively_forbid_positive_claim(item, f"{key_path}[{index}]")

    recursively_forbid_positive_claim(receipt)
    return {
        "receipt": {"path": receipt_path.relative_to(ROOT).as_posix(), "bytes": expected_receipt_bytes, "sha256": expected_receipt_sha},
        "manifest": {"path": manifest_path.relative_to(ROOT).as_posix(), "bytes": expected_manifest_bytes, "sha256": expected_manifest_sha},
        "receipt_schema": receipt.get("schema"),
        "manifest_schema": manifest.get("schema"),
        "terminal_token": terminal,
        "immutable_outputs_match_independent_terminal": True,
        "downstream_outcomes_absent": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prereg", type=Path, default=DEFAULT_PREREG_V2)
    parser.add_argument("--self-test-only", action="store_true")
    parser.add_argument("--allow-prereg-input-drift-for-baseline", action="store_true")
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--receipt-bytes", type=int)
    parser.add_argument("--receipt-sha256")
    parser.add_argument("--manifest-bytes", type=int)
    parser.add_argument("--manifest-sha256")
    parser.add_argument("--output", type=Path, default=DEFAULT_BASELINE)
    args = parser.parse_args()

    prereg_path = args.prereg if args.prereg.is_absolute() else ROOT / args.prereg
    output = args.output if args.output.is_absolute() else ROOT / args.output
    started = time.perf_counter()
    verdict: dict[str, Any] = {
        "schema": "split-affine-1661-independent-check/v1",
        "date": "2026-08-23",
        "author_firewall": {
            "producer_source_helpers_or_report_opened": False,
            "forbidden_paths": FORBIDDEN_PRODUCER_PATHS,
            "allowed_after_handoff_only": ["immutable producer receipt", "immutable execution manifest"],
        },
        "verified": False,
    }
    try:
        independent = independent_reconstruction(prereg_path, not args.allow_prereg_input_drift_for_baseline)
        verdict.update(independent)
        if args.self_test_only:
            require(args.receipt is None and args.manifest is None, "self-test boundary cannot accept producer outputs")
            verdict.update({
                "status": "PASS_AT_AUTHOR_SEPARATION_BOUNDARY",
                "cross_checked": False,
                "terminal_token": "SPLIT_AFFINE_1661_MARKING_NOT_FOUND",
                "handoff_status": "WAITING_FOR_IMMUTABLE_RECEIPT_AND_MANIFEST",
                "claim": "Independent complete 4096/512 lift census found no full-E marked pair; downstream census is fail-closed NOT_RUN.",
            })
        else:
            required = (args.receipt, args.manifest, args.receipt_bytes, args.receipt_sha256, args.manifest_bytes, args.manifest_sha256)
            require(all(value is not None for value in required), "final replay requires exact receipt/manifest paths, bytes, and SHA-256 pins")
            receipt_path = args.receipt if args.receipt.is_absolute() else ROOT / args.receipt
            manifest_path = args.manifest if args.manifest.is_absolute() else ROOT / args.manifest
            verdict["immutable_handoff"] = validate_immutable_handoff(
                receipt_path,
                manifest_path,
                int(args.receipt_bytes),
                str(args.receipt_sha256),
                int(args.manifest_bytes),
                str(args.manifest_sha256),
                independent,
            )
            verdict.update({
                "status": "PASS",
                "cross_checked": True,
                "terminal_token": "SPLIT_AFFINE_1661_MARKING_NOT_FOUND",
                "claim": "The exact split family [16,6,1] has no admissible marked full-E lift of the frozen PSL quotient marking; no source census or reduction was run.",
                "scope": "Finite marked-family obstruction only. No arithmetic, Ihara-image, 648, fake/genuine, B4, or Lean claim.",
            })
    except Exception as exc:
        verdict.update({
            "status": "STOP",
            "cross_checked": False,
            "terminal_token": "SPLIT_AFFINE_1661_UNKNOWN",
            "first_failure": f"{type(exc).__name__}: {exc}",
        })

    elapsed = round(time.perf_counter() - started, 6)
    # Keep the artifact deterministic across complete replays.  Wall time is
    # emitted to the execution log and reported separately, not hashed into
    # the verdict.
    verdict["runtime"] = {"python": platform.python_version(), "wall_seconds_in_artifact": False}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(canonical_bytes(verdict))
    print(verdict["terminal_token"])
    print(f"status={verdict['status']} cross_checked={str(verdict['cross_checked']).lower()} verified=false")
    print(f"wall_seconds={elapsed}")
    print(f"verdict={output.relative_to(ROOT).as_posix()} bytes={output.stat().st_size} sha256={file_sha256(output)}")
    if verdict["status"] == "STOP":
        print(verdict.get("first_failure", "unknown failure"), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
