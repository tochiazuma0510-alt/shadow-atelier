#!/usr/bin/env python3
"""GAP-independent finite classifier for the D972 k=8 G9-side cells.

The PSL(2,8) factor is already removed by the split-centralizing theorem in
the v2 receipt.  This module makes the remaining finite datum explicit:

* G9 is represented as (C9^3) semidirect V4, with the literal MakeGn(9)
  marked generators;
* all homomorphisms G9 -> Aut(H) and G9 -> Out(H) are enumerated from the
  semidirect presentation (no H^158 cursor);
* for abelian H, H^2(G9,H_alpha) is reduced by the odd-order C9^3 factor to
  H^2(V4,H^C9^3) and its normalized cocycles are enumerated modulo
  coboundaries;
* for D8 and Q8, failure to lift an outer action is the abstract-kernel
  obstruction, while every actual lift receives the complete central
  H^2(V4,Z(H)) raw cell list.

This is an independent algorithm, not a GAP-output parser.  It is intended
for a GHA runner; no local GAP is called by this file.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ("C8", "C4xC2", "C2^3", "D8", "Q8")
SMALLGROUP_ID = {"C8": 1, "C4xC2": 2, "C2^3": 5, "D8": 3, "Q8": 4}
AUT_EXPECTED = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 8, "Q8": 24}
OUT_EXPECTED = {"C8": 4, "C4xC2": 8, "C2^3": 168, "D8": 2, "Q8": 6}
OUTER_HOM_EXPECTED = {"C8": 16, "C4xC2": 28, "C2^3": 652, "D8": 4, "Q8": 28}
ACTION_HOM_EXPECTED = {"C8": 16, "C4xC2": 28, "C2^3": 652, "D8": 28, "Q8": 124}
TARGET_SHA = "9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    """Permutation product matching GAP's right-action product convention."""
    return tuple(q[p[i]] for i in range(len(p)))


def pinv(p: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def ppow(p: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    out = tuple(range(len(p)))
    base = p if exponent >= 0 else pinv(p)
    for _ in range(abs(exponent)):
        out = compose(out, base)
    return out


def porder(p: tuple[int, ...]) -> int:
    out = tuple(range(len(p)))
    for n in range(1, 1000):
        out = compose(out, p)
        if out == tuple(range(len(p))):
            return n
    raise ValueError("permutation order cap exceeded")


def table_from(elements: list[Any], multiply: Any) -> list[list[int]]:
    pos = {x: i for i, x in enumerate(elements)}
    return [[pos[multiply(a, b)] for b in elements] for a in elements]


def group_tables() -> dict[str, list[list[int]]]:
    c8 = list(range(8))
    c42 = [(a, b) for a in range(4) for b in range(2)]
    d8 = [(a, b) for a in range(4) for b in range(2)]
    q8 = [(s, u) for s in (1, -1) for u in range(4)]

    def dmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return ((a[0] + (-1 if a[1] else 1) * b[0]) % 4, a[1] ^ b[1])

    def qmul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        s, u = a
        t, v = b
        if u == 0:
            return (s * t, v)
        if v == 0:
            return (s * t, u)
        if u == v:
            return (-s * t, 0)
        cyclic = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
                  (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
        sign, w = cyclic[(u, v)]
        return (s * t * sign, w)

    return {
        "C8": table_from(c8, lambda a, b: (a + b) % 8),
        "C4xC2": table_from(c42, lambda a, b: ((a[0] + b[0]) % 4, a[1] ^ b[1])),
        "C2^3": table_from(c8, lambda a, b: a ^ b),
        "D8": table_from(d8, dmul),
        "Q8": table_from(q8, qmul),
    }


def table_auts(table: list[list[int]]) -> list[tuple[int, ...]]:
    out: list[tuple[int, ...]] = []
    for tail in itertools.permutations(range(1, 8)):
        p = (0,) + tail
        if all(p[table[a][b]] == table[p[a]][p[b]]
               for a in range(8) for b in range(8)):
            out.append(p)
    return out


def inner_auts(table: list[list[int]]) -> list[tuple[int, ...]]:
    out = []
    for h in range(8):
        inv = next(i for i in range(8) if table[h][i] == 0 and table[i][h] == 0)
        out.append(tuple(table[table[h][x]][inv] for x in range(8)))
    return sorted(set(out))


def digest(value: Any) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"),
                     ensure_ascii=True).encode()
    return hashlib.sha256(raw).hexdigest()


@dataclass(frozen=True)
class FiniteGroup:
    elements: tuple[tuple[int, ...], ...]
    identity: tuple[int, ...]

    def mul(self, a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return compose(a, b)


def regular_group(elements: list[tuple[int, ...]], identity: tuple[int, ...]) -> FiniteGroup:
    """Turn an abstract permutation group into its regular permutation model."""
    elems = list(elements)
    require(identity in elems, "regular group identity missing")
    elems.remove(identity)
    elems.insert(0, identity)
    index = {e: i for i, e in enumerate(elems)}
    regs = []
    for a in elems:
        regs.append(tuple(index[compose(b, a)] for b in elems))
    return FiniteGroup(tuple(regs), tuple(range(len(elems))))


def quotient_group(auts: list[tuple[int, ...]], inn: list[tuple[int, ...]]) -> tuple[FiniteGroup, dict[tuple[int, ...], int]]:
    """Build Aut(H)/Inn(H) as an independent regular permutation group."""
    def qkey(a: tuple[int, ...]) -> tuple[int, ...]:
        return min(compose(a, i) for i in inn)

    keys = sorted({qkey(a) for a in auts})
    identity = tuple(range(8))
    keys.remove(qkey(identity))
    keys.insert(0, qkey(identity))
    key_index = {k: i for i, k in enumerate(keys)}
    reps = keys
    qmul = lambda a, b: key_index[qkey(compose(reps[a], reps[b]))]
    regs = [tuple(qmul(b, a) for b in range(len(reps))) for a in range(len(reps))]
    group = FiniteGroup(tuple(regs), tuple(range(len(reps))))
    amap = {a: key_index[qkey(a)] for a in auts}
    return group, amap


def cyclic_three_blocks(group: FiniteGroup) -> list[tuple[tuple[int, ...], ...]]:
    identity = group.identity
    blocks: dict[tuple[tuple[int, ...], ...], None] = { (identity,): None }
    for g in group.elements:
        o = porder(g)
        if o == 3:
            block = tuple(sorted((identity, g, compose(g, g))))
            blocks[block] = None
    return list(blocks)


def hom_tuples(group: FiniteGroup) -> list[dict[str, Any]]:
    """Enumerate homomorphisms from MakeGn(9) to a target group.

    G9=(C9^3) semidirect V4.  Every installed target below has cyclic
    3-Sylow, so the A-image lies in one of the cyclic blocks enumerated here.
    """
    identity = group.identity
    blocks = cyclic_three_blocks(group)
    involutions = [g for g in group.elements if porder(g) in (1, 2)]
    out: dict[tuple[tuple[int, ...], tuple[int, ...]], dict[str, Any]] = {}
    for block in blocks:
        for ai in itertools.product(block, repeat=3):
            a1, a2, a3 = ai
            if not (compose(a1, a2) == compose(a2, a1) and
                    compose(a1, a3) == compose(a3, a1) and
                    compose(a2, a3) == compose(a3, a2)):
                continue
            for u in involutions:
                uinv = u
                for v in involutions:
                    if compose(u, v) != compose(v, u):
                        continue
                    vinv = v
                    ok = True
                    for ai0, su, sv in zip(ai, (1, -1, -1), (-1, 1, -1)):
                        target_u = ai0 if su == 1 else ppow(ai0, -1)
                        target_v = ai0 if sv == 1 else ppow(ai0, -1)
                        if compose(compose(u, ai0), uinv) != target_u:
                            ok = False
                            break
                        if compose(compose(v, ai0), vinv) != target_v:
                            ok = False
                            break
                    if not ok:
                        continue
                    ax = compose(a1, u)
                    ay = compose(compose(compose(pinv(a1), a2), pinv(a3)), v)
                    key = (ax, ay)
                    out.setdefault(key, {"ax": ax, "ay": ay,
                                         "a_images": ai, "u": u, "v": v})
    return list(out.values())


def g9_elements() -> tuple[tuple[tuple[int, int, int], tuple[int, int, int]], ...]:
    bs = ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0))
    return tuple((a, b) for b in bs for a in itertools.product(range(9), repeat=3))


def g9_mul(x: tuple[tuple[int, int, int], tuple[int, int, int]],
           y: tuple[tuple[int, int, int], tuple[int, int, int]]) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    a, b = x
    c, d = y
    return (tuple((a[i] + (-1 if b[i] else 1) * c[i]) % 9 for i in range(3)),
            tuple(b[i] ^ d[i] for i in range(3)))


def g9_model_check() -> dict[str, Any]:
    elems = set(g9_elements())
    one = ((0, 0, 0), (0, 0, 0))
    x = ((1, 0, 0), (0, 1, 1))
    y = ((8, 1, 8), (1, 0, 1))
    seen = {one}
    queue = [one]
    while queue:
        a = queue.pop()
        for b in (x, y):
            c = g9_mul(a, b)
            if c not in seen:
                seen.add(c)
                queue.append(c)
    require(seen == elems and len(elems) == 2916, "G9 semidirect model drift")
    return {"order": len(elems), "generated_by_xy": True,
            "x": [list(x[0]), list(x[1])], "y": [list(y[0]), list(y[1])],
            "A_order": 729, "quotient_order": 4}


def module_cocycles(table: list[list[int]], actions: list[tuple[int, ...]],
                    module_elems: list[int]) -> dict[str, Any]:
    """Enumerate normalized H^2(V4,M) exactly modulo 1-coboundaries."""
    require(module_elems[0] == 0, "module identity must be first")
    pos = {x: i for i, x in enumerate(module_elems)}
    msize = len(module_elems)
    add = lambda a, b: pos[table[module_elems[a]][module_elems[b]]]
    inv = lambda a: next(i for i, x in enumerate(module_elems)
                         if table[module_elems[a]][x] == 0 and table[x][module_elems[a]] == 0)
    act = []
    for p in actions:
        act.append(tuple(pos[p[module_elems[i]]] for i in range(msize)))
    ident = tuple(range(msize))
    act = [ident, act[0], act[1], tuple(act[0][act[1][i]] for i in range(msize))]
    pairs = [(g, h) for g in range(1, 4) for h in range(1, 4)]
    var_index = {p: i for i, p in enumerate(pairs)}

    def term(g: int, h: int, op: int, sign: int) -> tuple[int, tuple[int, ...], int] | None:
        if g == 0 or h == 0:
            return None
        return (var_index[(g, h)], act[op], sign)

    equations = []
    for g, h, k in itertools.product(range(4), repeat=3):
        raw = [term(h, k, g, 1), term(g ^ h, k, 0, -1),
               term(g, h ^ k, 0, 1), term(g, h, 0, -1)]
        equations.append([x for x in raw if x is not None])

    def evaluate(eq: list[tuple[int, tuple[int, ...], int]], assignment: dict[int, int]) -> tuple[int, set[int]]:
        total = 0
        unknown: set[int] = set()
        for vi, operator, sign in eq:
            if vi not in assignment:
                unknown.add(vi)
                continue
            value = operator[assignment[vi]]
            if sign < 0:
                value = inv(value)
            total = add(total, value)
        return total, unknown

    def propagate(assignment: dict[int, int]) -> dict[int, int] | None:
        changed = True
        while changed:
            changed = False
            for eq in equations:
                total, unknown = evaluate(eq, assignment)
                if not unknown:
                    if total != 0:
                        return None
                elif len(unknown) == 1:
                    vi = next(iter(unknown))
                    choices = []
                    for value in range(msize):
                        trial = dict(assignment)
                        trial[vi] = value
                        t, u = evaluate(eq, trial)
                        if not u and t == 0:
                            choices.append(value)
                    if not choices:
                        return None
                    if vi in assignment and assignment[vi] not in choices:
                        return None
                    if vi not in assignment and len(choices) == 1:
                        assignment[vi] = choices[0]
                        changed = True
        return assignment

    incidence = {i: 0 for i in range(len(pairs))}
    for eq in equations:
        for vi, _, _ in eq:
            incidence[vi] += 1
    solutions: set[tuple[int, ...]] = set()

    def search(assignment: dict[int, int]) -> None:
        assignment = propagate(dict(assignment))
        if assignment is None:
            return
        if len(assignment) == len(pairs):
            solutions.add(tuple(assignment[i] for i in range(len(pairs))))
            return
        vi = max((i for i in range(len(pairs)) if i not in assignment),
                 key=lambda i: incidence[i])
        for value in range(msize):
            nxt = dict(assignment)
            nxt[vi] = value
            search(nxt)

    search({})

    def add_vectors(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(add(x, y) for x, y in zip(a, b))

    coboundaries: set[tuple[int, ...]] = set()
    for tv in itertools.product(range(msize), repeat=3):
        t = (0,) + tv
        vals = []
        for g, h in pairs:
            value = act[g][t[h]]
            value = add(value, inv(t[g ^ h]))
            value = add(value, t[g])
            vals.append(value)
        coboundaries.add(tuple(vals))

    def negate(v: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(inv(x) for x in v)

    classes: dict[tuple[int, ...], None] = {}
    for cocycle in sorted(solutions):
        orbit = [add_vectors(cocycle, negate(cob)) for cob in coboundaries]
        classes[min(orbit)] = None
    reps = sorted(classes)
    return {"module_order": msize, "cocycle_count": len(solutions),
            "coboundary_count": len(coboundaries), "class_count": len(reps),
            "classes": [list(v) for v in reps],
            "pair_order": [list(p) for p in pairs]}


def action_key(p: tuple[int, ...]) -> list[int]:
    return list(p)


def classify(label: str) -> dict[str, Any]:
    tables = group_tables()
    table = tables[label]
    auts = table_auts(table)
    inn = inner_auts(table)
    aut_group = FiniteGroup(tuple(auts), tuple(range(8)))
    out_group, qmap = quotient_group(auts, inn)
    require(len(auts) == AUT_EXPECTED[label], f"Aut({label}) drift")
    require(len(out_group.elements) == OUT_EXPECTED[label], f"Out({label}) drift")
    outer = hom_tuples(out_group)
    actual = hom_tuples(aut_group)
    actual_by_q: dict[tuple[int, int], list[dict[str, Any]]] = {}
    for rec in actual:
        qpair = (qmap[rec["ax"]], qmap[rec["ay"]])
        actual_by_q.setdefault(qpair, []).append(rec)
    outer_qpairs = {(out_group.elements.index(r["ax"]),
                     out_group.elements.index(r["ay"])) for r in outer}
    require(set(actual_by_q).issubset(outer_qpairs), f"outer binding drift {label}")

    abelian = label in ("C8", "C4xC2", "C2^3")
    cells = []
    for rec in actual:
        if abelian:
            fixed = [h for h in range(8)
                     if all(ai[h] == h for ai in rec["a_images"])]
            fixed.sort()
            require(fixed and fixed[0] == 0, f"fixed module malformed {label}")
            actions = [rec["u"], rec["v"]]
            h2 = module_cocycles(table, actions, fixed)
            cells.append({"action": {"x": action_key(rec["ax"]),
                                      "y": action_key(rec["ay"])},
                          "a_image": [action_key(a) for a in rec["a_images"]],
                          "v4_images": [action_key(rec["u"]), action_key(rec["v"])],
                          "fixed_module": fixed, "h2": h2})
        else:
            center = [h for h in range(8)
                      if all(table[h][x] == table[x][h] for x in range(8))]
            center.sort()
            h2 = module_cocycles(table, [tuple(range(8)), tuple(range(8))], center)
            qpair = [qmap[rec["ax"]], qmap[rec["ay"]]]
            cells.append({"outer_action": qpair,
                          "lift": {"x": action_key(rec["ax"]),
                                   "y": action_key(rec["ay"])},
                          "abstract_kernel_obstruction": False,
                          "central_module": center, "h2": h2})
    obstruction = []
    if not abelian:
        for qpair in sorted(outer_qpairs):
            if qpair not in actual_by_q:
                obstruction.append({"outer_action": list(qpair),
                                    "abstract_kernel_obstruction": True,
                                    "lift_count": 0})
    return {
        "label": label, "smallgroup_id": SMALLGROUP_ID[label],
        "automorphism_count": len(auts), "inner_count": len(inn),
        "outer_count": len(out_group.elements), "outer_hom_count": len(outer),
        "actual_action_count": len(actual), "abelian_kernel": abelian,
        "outer_actions_without_lift": obstruction,
        "cells": cells,
    }


def classify_all() -> dict[str, Any]:
    model = g9_model_check()
    rows = [classify(label) for label in GROUPS]
    return {"schema": "d972-k8-extension-classification/v3", "k": 8,
            "avoids_k_le_7": True, "p_factor": "split-centralizing",
            "source_target_sha256": TARGET_SHA, "g9": model,
            "groups": rows,
            "terminal_policy": {"zero_fibre_only_A": True,
                                "finite_allpass_not_B": True,
                                "972_outside_gate_required": True}}


def self_test() -> None:
    g9_model_check()
    tables = group_tables()
    for label in GROUPS:
        auts = table_auts(tables[label])
        require(len(auts) == AUT_EXPECTED[label], f"Aut selftest {label}")
        inn = inner_auts(tables[label])
        require(len(auts) // len(inn) == OUT_EXPECTED[label], f"Out selftest {label}")
        out_group, _ = quotient_group(auts, inn)
        require(len(hom_tuples(out_group)) == OUTER_HOM_EXPECTED[label],
                f"outer Hom selftest {label}")
        require(len(hom_tuples(FiniteGroup(tuple(auts), tuple(range(8))))) ==
                ACTION_HOM_EXPECTED[label], f"Aut Hom selftest {label}")
    c2 = [0, 1]
    ident = tuple(range(8))
    trivial = module_cocycles(tables["C2^3"], [ident, ident], c2)
    require(trivial["class_count"] == 8, "H2(V4,C2) selftest drift")
    print("D972_K8_EXTENSION_V3_STATIC_SELFTEST_PASS groups=5 g9=2916 h2_v4_c2=8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--classify", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.self_test or not args.classify:
        self_test()
    if args.classify:
        result = classify_all()
        raw = json.dumps(result, ensure_ascii=True, sort_keys=True, indent=2) + "\n"
        if args.output:
            args.output.write_text(raw, encoding="utf-8")
        else:
            print(raw, end="")


if __name__ == "__main__":
    main()
