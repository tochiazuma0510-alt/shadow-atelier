#!/usr/bin/env python3
"""Independent Campaign-138 C4 checker.

This checker deliberately does not import the producer.  It rebuilds the
F3 Hom collision systems with a separate Kronecker construction and a
vectorised elimination routine, then compares the frozen 16-pair inventory
and every nonzero diagonal class decision.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np

P = 3


def canonical(x: object) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode()


def sha(x: object) -> str:
    return hashlib.sha256(canonical(x)).hexdigest()


def rank(a: np.ndarray) -> int:
    w = np.asarray(a, dtype=np.int64).copy() % P
    nr, nc = w.shape
    r = 0
    for c in range(nc):
        found = np.flatnonzero(w[r:, c])
        if not len(found):
            continue
        q = r + int(found[0])
        if q != r:
            w[[r, q]] = w[[q, r]]
        w[r] = (w[r] * pow(int(w[r, c]), -1, P)) % P
        other = np.flatnonzero(w[:, c])
        other = other[other != r]
        if len(other):
            w[other] = (w[other] - w[other, c, None] * w[r]) % P
        r += 1
        if r == nr:
            break
    return r


def rref(a: np.ndarray) -> tuple[np.ndarray, list[int]]:
    w = np.asarray(a, dtype=np.int64).copy() % P
    nr, nc = w.shape
    pivots: list[int] = []
    r = 0
    for c in range(nc):
        found = np.flatnonzero(w[r:, c])
        if not len(found):
            continue
        q = r + int(found[0])
        if q != r:
            w[[r, q]] = w[[q, r]]
        w[r] = (w[r] * pow(int(w[r, c]), -1, P)) % P
        other = np.flatnonzero(w[:, c])
        other = other[other != r]
        if len(other):
            w[other] = (w[other] - w[other, c, None] * w[r]) % P
        pivots.append(c)
        r += 1
        if r == nr:
            break
    return w, pivots


def nullspace(a: np.ndarray) -> np.ndarray:
    red, piv = rref(a)
    free = [c for c in range(red.shape[1]) if c not in piv]
    out = np.zeros((red.shape[1], len(free)), dtype=np.int64)
    for j, c in enumerate(free):
        out[c, j] = 1
        for i, p in enumerate(piv):
            out[p, j] = (-red[i, c]) % P
    return out


def independent_hom(left: np.ndarray, right: np.ndarray) -> np.ndarray:
    """Hom(I,J) action, reconstructed as a Kronecker map independently."""
    red, piv = rref(np.column_stack((right, np.eye(right.shape[0], dtype=np.int64))))
    if piv[:right.shape[0]] != list(range(right.shape[0])):
        raise RuntimeError("singular quotient action")
    inverse = red[:, right.shape[0]:] % P
    return np.kron(left, inverse.T) % P


def collision_system(hx: np.ndarray, hy: np.ndarray) -> tuple[np.ndarray, list[np.ndarray], int]:
    d = hx.shape[0]
    ident = np.eye(d, dtype=np.int64)
    zero = np.zeros((d, 2 * d), dtype=np.int64)
    gx = zero.copy(); gx[:, :d] = ident
    gy = zero.copy(); gy[:, d:] = ident
    actions: dict[tuple[int, ...], tuple[np.ndarray, np.ndarray]] = {
        tuple(ident.flat): (ident, zero)
    }
    todo = [ident]
    collisions: list[np.ndarray] = []
    while todo:
        old = todo.pop(0)
        old_action, old_expr = actions[tuple(old.flat)]
        for gen, gen_expr in ((hx, gx), (hy, gy)):
            new = old_action @ gen % P
            expr = (old_expr + old_action @ gen_expr) % P
            key = tuple(new.flat)
            if key in actions:
                collisions.append((expr - actions[key][1]) % P)
            else:
                actions[key] = (new, expr)
                todo.append(new)
    if not collisions:
        system = np.zeros((0, 2 * d), dtype=np.int64)
    else:
        system = np.vstack(collisions) % P
    return system, [entry[1] for entry in actions.values()], len(collisions)


def pair_inventory(sub: dict[str, Any], quot: dict[str, Any]) -> dict[str, Any]:
    xi = np.asarray(sub["rho_x"], dtype=np.int64) % P
    yi = np.asarray(sub["rho_y"], dtype=np.int64) % P
    xj = np.asarray(quot["rho_x"], dtype=np.int64) % P
    yj = np.asarray(quot["rho_y"], dtype=np.int64) % P
    hx = independent_hom(xi, xj)
    hy = independent_hom(yi, yj)
    system, expressions, collision_count = collision_system(hx, hy)
    cycles = nullspace(system)
    boundary = np.vstack((np.eye(hx.shape[0], dtype=np.int64) - hx,
                          np.eye(hx.shape[0], dtype=np.int64) - hy)) % P
    b_rank = rank(boundary)
    # Start quotient selection from the actual coboundary span, not an empty
    # placeholder; otherwise every Z1 basis vector is incorrectly retained.
    current = boundary.copy()
    current_rank = b_rank
    chosen: list[np.ndarray] = []
    for col in range(cycles.shape[1]):
        trial = np.column_stack((current, cycles[:, col]))
        new_rank = rank(trial)
        if new_rank > current_rank:
            chosen.append(cycles[:, col])
            current, current_rank = trial, new_rank
    basis = np.column_stack(chosen) if chosen else np.zeros((cycles.shape[0], 0), dtype=np.int64)
    nonzero_surj: dict[str, bool] = {}
    for c in range(1, P) if basis.shape[1] else []:
        vector = basis @ np.array([c] + [0] * (basis.shape[1] - 1), dtype=np.int64) % P
        translated = np.vstack([expr @ vector % P for expr in expressions])
        nonzero_surj[str(c)] = bool(rank(translated) == 49)
    return {
        "Z1_dimension": int(cycles.shape[1]),
        "B1_dimension": int(b_rank),
        "Ext1_dimension": int(basis.shape[1]),
        "cayley_group_order": len(expressions),
        "cayley_relation_rank": rank(system),
        "cayley_collision_count": collision_count,
        "surjective_nonzero": nonzero_surj,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--freeze", type=Path, required=True)
    ap.add_argument("--producer", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    freeze = json.loads(args.freeze.read_text(encoding="utf-8"))
    produced = json.loads(args.producer.read_text(encoding="utf-8"))
    if freeze.get("status") != "FROZEN_BEFORE_LIFT_OUTCOME":
        raise RuntimeError("freeze status is not pre-lift")
    if len(freeze["modules"]) != 4 or freeze["roof"]["row_count"] != 324:
        raise RuntimeError("freeze universe/cardinality mismatch")
    if freeze["roof"]["row_order_digest"] != "d28755fd54fdf25bb0a92e3bde48c5cc75649400dabc05c8d347674fd45af06d":
        raise RuntimeError("roof row order digest mismatch")
    if produced.get("status") != "COMPLETE_NO_RETAINED_CLASS" or produced.get("pair_count") != 16:
        raise RuntimeError("producer did not close the exact C4 inventory negatively")
    checks = []
    for row in [x for group in produced["pairs"] for x in group]:
        i, j = row["submodule_index"], row["quotient_index"]
        rebuilt = pair_inventory(freeze["modules"][i], freeze["modules"][j])
        for key in ("Z1_dimension", "B1_dimension", "Ext1_dimension",
                    "cayley_group_order", "cayley_relation_rank"):
            if rebuilt[key] != row[key]:
                raise RuntimeError(f"pair {i},{j} mismatch in {key}: {rebuilt[key]} != {row[key]}")
        if rebuilt["cayley_collision_count"] is not None and rebuilt["cayley_collision_count"] != row["cayley_collision_count"]:
            raise RuntimeError(f"pair {i},{j} collision count mismatch")
        for entry in row["classes"]:
            c = str(entry["coordinates"][0])
            if entry["surjective"] != rebuilt["surjective_nonzero"].get(c, False):
                raise RuntimeError(f"pair {i},{j} SURJ mismatch class {c}")
            if entry["retained"]:
                raise RuntimeError("unexpected retained class in closed C4 universe")
        checks.append({"pair": [i, j], "Ext1_dimension": rebuilt["Ext1_dimension"],
                       "nonzero_surjective": rebuilt["surjective_nonzero"]})
    verdict = {
        "schema": "campaign138-c4-independent-check/v1",
        "status": "CROSSCHECKED_COMPLETE_NO_RETAINED_CLASS",
        "freeze_sha256": sha(freeze),
        "producer_sha256": sha(produced),
        "pair_count": len(checks),
        "roof_rows": 324,
        "retained_classes": 0,
        "rank_gate": "NOT_APPLICABLE_NO_RETAINED_CLASS",
        "checks": checks,
        "method": "independent Kronecker Hom reconstruction + vectorised F3 elimination",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(verdict, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"schema": verdict["schema"], "status": verdict["status"],
                      "pair_count": len(checks), "output_sha256": sha(verdict)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
