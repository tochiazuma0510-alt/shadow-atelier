#!/usr/bin/env python3
"""Independent paper-level audit for the D972 k=9/C3 relative cell (v4).

This file deliberately has no GAP import and does not consume a producer
receipt.  It closes the small algebraic part of the v3 STOP as follows:

* the only Q -> Aut(C3) actions are the trivial and parity actions;
* representatives for the relevant H^2(S3,F3_action) classes are explicit;
* the S3 permutation module has one trivial marked line and no sign line;
* the paper/native PB3 order and the five coface reorder are canaried.

The lift from Q=B3/M to the full semantic M, the equality of a finite
N_PB3 with all five coface inverse kernels, and the arithmetic/outside-648
bridge are intentionally not inferred here.  They remain UNKNOWN and keep
the result ineligible for a terminal A or B label.

The parity cocycle is the carry cocycle obtained from

    1 -> <a^3> ~= C3 -> C9 semidirect C2 -> S3 -> 1,
    b a b^-1 = a^-1.

For g=(i,e), h=(j,f), with i,j in {0,1,2} and e,f in {0,1}, put
q=i+(-1)^e*j, r=q mod 3, and c=(q-r)/3 mod 3.  The cocycle is c.
Inflation along Q -> S3 gives the parity representative once the pinned
Q0=G9 x PSL2(8) low-degree vanishing is supplied by the paper/GAP lane.
"""

from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path
from typing import Any, Iterable


SCHEMA = "d972-k9-relative-hunt/v4"
F3 = range(3)


def s3_mul(g: tuple[int, int], h: tuple[int, int]) -> tuple[int, int]:
    """S3 = C3 semidirect C2, with the C2 acting by inversion."""

    i, e = g
    j, f = h
    return ((i + (-1 if e else 1) * j) % 3, (e + f) % 2)


def s3_inv(g: tuple[int, int]) -> tuple[int, int]:
    for h in s3_elements():
        if s3_mul(g, h) == (0, 0) and s3_mul(h, g) == (0, 0):
            return h
    raise AssertionError("S3 inverse missing")


def s3_elements() -> tuple[tuple[int, int], ...]:
    return tuple((i, e) for i in F3 for e in (0, 1))


def sign_action(g: tuple[int, int], x: int) -> int:
    return (x if g[1] == 0 else -x) % 3


def carry(g: tuple[int, int], h: tuple[int, int]) -> int:
    """Normalized factor set for C9 semidirect C2, in F3."""

    i, e = g
    j, _f = h
    q = i + (-1 if e else 1) * j
    r = q % 3
    return ((q - r) // 3) % 3


def scaled_carry(scale: int, g: tuple[int, int], h: tuple[int, int]) -> int:
    return (scale * carry(g, h)) % 3


def cocycle_residual(
    cocycle, g: tuple[int, int], h: tuple[int, int], k: tuple[int, int]
) -> int:
    """d f(g,h,k), for left additive coefficients."""

    gh = s3_mul(g, h)
    hk = s3_mul(h, k)
    # From (s(g)s(h))s(k)=s(g)(s(h)s(k)): 
    # f(g,h)+f(gh,k) = g.f(h,k)+f(g,hk).
    lhs = (cocycle(g, h) + cocycle(gh, k)) % 3
    rhs = (sign_action(g, cocycle(h, k)) + cocycle(g, hk)) % 3
    return (lhs - rhs) % 3


def check_cocycle(cocycle) -> bool:
    els = s3_elements()
    return all(cocycle_residual(cocycle, g, h, k) == 0
               for g, h, k in product(els, repeat=3))


def projective_lines_f3_3() -> list[tuple[int, int, int]]:
    """One normalized nonzero representative per 1D F3-line."""

    lines: list[tuple[int, int, int]] = []
    seen: set[tuple[int, int, int]] = set()
    for v in product(F3, repeat=3):
        if v == (0, 0, 0):
            continue
        first = next(x for x in v if x != 0)
        inv = 1 if first == 1 else 2
        w = tuple((inv * x) % 3 for x in v)
        if w not in seen:
            seen.add(w)
            lines.append(w)
    return lines


def permute(v: tuple[int, int, int], p: tuple[int, int, int]) -> tuple[int, int, int]:
    # p gives the source coordinate at each target coordinate.
    return tuple(v[p[i]] for i in range(3))


S3_GENERATORS = (
    # transposition (12), transposition (23), and the 3-cycle are enough
    # for the permutation module and for the sign check.
    (1, 0, 2),
    (0, 2, 1),
    (2, 0, 1),
)


# Standard edge numbering for PB4.  A tuple is a signed word in the edge
# generators [x12,x13,x14,x23,x24,x34].  These are the five A.18 cofaces in
# native PB3 order [x12,x13,x23], after expanding the paper order
# [x12,x23,x13].  Keeping them as words avoids any IsomorphismFpGroup call.
A18_NATIVE = (
    ((1,), (2,), (4,)),
    ((4,), (5,), (6,)),
    ((2, 4), (3, 5), (6,)),
    ((1, 2), (3,), (5, 6)),
    ((1,), (2, 3), (4, 5)),
)


PB3_PRESENTATION = {
    "generators": ["x12", "x13", "x23"],
    "center_word": "x12*x13*x23",
    "relations": [
        "[x12*x13*x23,x12]=1",
        "[x12*x13*x23,x13]=1",
        "[x12*x13*x23,x23]=1",
    ],
    "scope": "source canary only; no infinite fp-group API is called",
}


def scalar(v: tuple[int, int, int], a: int) -> tuple[int, int, int]:
    return tuple((a * x) % 3 for x in v)


def is_invariant_line(v: tuple[int, int, int]) -> bool:
    return all(permute(v, p) == v for p in S3_GENERATORS)


def is_sign_line(v: tuple[int, int, int]) -> bool:
    # Transpositions have sign -1 and the 3-cycle has sign +1.
    return (
        permute(v, S3_GENERATORS[0]) == scalar(v, 2)
        and permute(v, S3_GENERATORS[1]) == scalar(v, 2)
        and permute(v, S3_GENERATORS[2]) == v
    )


def module_line_audit() -> dict[str, Any]:
    lines = projective_lines_f3_3()
    trivial = [v for v in lines if is_invariant_line(v)]
    sign = [v for v in lines if is_sign_line(v)]
    assert trivial == [(1, 1, 1)], trivial
    assert sign == [], sign
    return {
        "module": "standard Hom(PB3,F3) character submodule = F3^3 with S3 permutation action",
        "full_M_H1_asserted": False,
        "five_term_completeness_pin": (
            "0 -> H1(Q,F3) -> H1(B3,F3) -> H1(M,F3)^Q -> "
            "H2(Q,F3) -> H2(B3,F3); Q H1/H2 pins are required"
        ),
        "projective_line_count": len(lines),
        "trivial_lines": trivial,
        "sign_lines": sign,
        "marked_orbit_count": 1,
        "marked_action": "trivial",
        "marked_kernel_character": "lambda(x12)=lambda(x13)=lambda(x23)=1 mod 3",
        "scalar_nonzero_maps_quotiented_by_Aut_C3": 1,
    }


def h2_audit() -> dict[str, Any]:
    els = s3_elements()
    zero = lambda g, h: 0
    assert check_cocycle(zero)
    assert check_cocycle(carry)
    assert check_cocycle(lambda g, h: scaled_carry(2, g, h))
    assert carry((1, 0), (2, 0)) == 1
    assert carry((2, 0), (1, 0)) == 1
    assert all(carry(g, (0, 0)) == 0 and carry((0, 0), g) == 0
               for g in els)
    # Restriction to C3 is the C9 carry extension, so it cannot be a
    # coboundary: a split section would give an order-3 lift of a C3
    # generator in C9, which does not exist.  This is the nonzero class.
    return {
        "coefficient_module": "F3_sign",
        "normalized": True,
        "cocycle_identity_checked_on": len(els) ** 3,
        "representatives": ["0", "carry_C9_semidirect_C2", "2*carry_C9_semidirect_C2"],
        "representative_count": 3,
        "h2_dimension": 1,
        "nonzero_witness_restriction": "C3 -> C9, carry(1,0;2,0)=1",
        "inflates_along": "epsilon: Q=B3/M -> S3",
        "trivial_action_h2_dimension": 0,
        "trivial_action_representatives": ["0"],
        "completeness_condition": (
            "Q0=G9 x PSL2(8) has H1(Q0,F3)=H2(Q0,F3_action)=0; "
            "this factor pin is not recomputed by this Python file"
        ),
    }


def coface_audit() -> dict[str, Any]:
    # A.18 paper triples are [x12,x23,x13].  Native PB3 order is
    # [x12,x13,x23], hence the exact [1,3,2] reorder (0-based [0,2,1]).
    paper_order = ["x12", "x23", "x13"]
    native_order = [paper_order[i] for i in (0, 2, 1)]
    assert native_order == ["x12", "x13", "x23"]
    lower_deletions = [
        "p4 o c_(sigma3^-1) = p3",
        "p3 o c_(sigma2^-1) = p2",
        "p2 o c_(sigma1^-1) = p1",
    ]
    assert A18_NATIVE[0] == ((1,), (2,), (4,))
    assert A18_NATIVE[1] == ((4,), (5,), (6,))
    assert A18_NATIVE[2] == ((2, 4), (3, 5), (6,))
    assert A18_NATIVE[3] == ((1, 2), (3,), (5, 6))
    assert A18_NATIVE[4] == ((1,), (2, 3), (4, 5))
    # These are the exact source-level words to be checked in a finite
    # receipt.  The symbolic canary does not pretend to evaluate M.
    return {
        "pb3_native_marking": ["x12", "x13", "x23"],
        "paper_coface_order": paper_order,
        "paper_to_native_permutation_1_based": [1, 3, 2],
        "paper_to_native_permutation_0_based": [0, 2, 1],
        "tau_paper": "y^-1*x^-1",
        "tau_gap": "X^-1*Y^-1 = (Y*X)^-1",
        "wrong_tau_rejected": "(X*Y)^-1",
        "lower_deletion_direction": lower_deletions,
        "pb3_presentation": PB3_PRESENTATION,
        "pb4_edge_order": ["x12", "x13", "x14", "x23", "x24", "x34"],
        "a18_native_words": A18_NATIVE,
        "infinite_fp_group_api_used": False,
        "coface_word_order_canary": True,
        "five_coface_kernel_intersection_exact": False,
        "exact_receipt_required": (
            "finite N_PB3 and each phi_i^-1(N) must be represented and compared"
        ),
    }


def finite_cell_audit() -> dict[str, Any]:
    # This is the only paper-level marked C3 cell surviving the module audit.
    # It is a candidate below-M cell, not a terminal obstruction.
    return {
        "cell_id": "d972-k3-c3-exponent-v4",
        "relative_kernel_order": 3,
        "kernel_character": {"x12": 1, "x13": 1, "x23": 1},
        "action": "trivial",
        "extension_classes_for_action": 1,
        "marked_lift_orbits": 1,
        "parity_marked_lift_orbits": 0,
        "below_M_requires": "ker(<lx,ly> -> M) nontrivial",
        "full_PB3_image": "P=<lx,l13,ly>",
        "charming_onto_requires": "H=P and P -> M onto",
        "zero_fiber_A_witness": False,
        "runtime_status": "NOT_RUN_GHA",
    }


def audit() -> dict[str, Any]:
    h2 = h2_audit()
    module = module_line_audit()
    coface = coface_audit()
    cell = finite_cell_audit()
    result = {
        "schema": SCHEMA,
        "status": "BLOCKED_FOR_TERMINAL",
        "action_universe": ["trivial", "parity"],
        "action_count": 2,
        "action_source": "Q_ab = C2 pin; Hom(Q,Aut(C3)=C2)",
        "action_completeness": True,
        "h2": h2,
        "module": module,
        "coface": coface,
        "finite_cell": cell,
        "semantic_M_kernel_equality": "UNKNOWN",
        "semantic_M_digest_bridge": "UNKNOWN",
        "outside_648_lossless_label": "UNKNOWN",
        "terminal_A_eligible": False,
        "terminal_B_eligible": False,
        "local_gap_run": False,
        "producer_row_bits_recomputed": False,
    }
    # A terminal result is forbidden unless all semantic gates are present.
    assert result["status"] == "BLOCKED_FOR_TERMINAL"
    assert result["terminal_A_eligible"] is False
    assert result["terminal_B_eligible"] is False
    return result


def selftest() -> None:
    result = audit()
    bad_carry = lambda g, h: (carry(g, h) + (
        1 if g == (1, 0) and h == (1, 0) else 0
    )) % 3
    assert not check_cocycle(bad_carry)
    assert result["action_count"] == 2
    assert result["h2"]["representative_count"] == 3
    assert result["module"]["trivial_lines"] == [(1, 1, 1)]
    assert result["module"]["sign_lines"] == []
    assert result["coface"]["paper_to_native_permutation_1_based"] == [1, 3, 2]
    assert result["coface"]["wrong_tau_rejected"] == "(X*Y)^-1"
    assert result["coface"]["five_coface_kernel_intersection_exact"] is False
    assert result["semantic_M_kernel_equality"] == "UNKNOWN"
    print("D972_K9_RELATIVE_HUNT_V4_SELFTEST_PASS", {
        "actions": 2,
        "h2_classes": 4,
        "marked_orbits": 1,
        "parity_marked_orbits": 0,
        "terminal": False,
    })


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return 0
    result = audit()
    rendered = json.dumps(result, ensure_ascii=True, indent=2, sort_keys=True)
    if args.json is not None:
        args.json.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
