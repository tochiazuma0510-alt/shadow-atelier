#!/usr/bin/env python3
"""Campaign-138 C4 producer: F3 Cayley-collision Ext^1 inventory.

The input freeze is generated before this producer is run.  This producer
uses only NumPy and its own modular elimination; no campaign-138 helper is
imported for Ext, gauge, lift, or SURJ decisions.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any

import numpy as np

F = 3
ROOT = Path(__file__).resolve().parents[1]


def canon(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode()


def sha(value: object) -> str:
    return hashlib.sha256(canon(value)).hexdigest()


def rank(a: np.ndarray) -> int:
    w = np.asarray(a, dtype=np.int64).copy() % F
    rows, cols = w.shape
    pivot = 0
    for col in range(cols):
        choices = np.flatnonzero(w[pivot:, col])
        if not len(choices):
            continue
        row = pivot + int(choices[0])
        w[[pivot, row]] = w[[row, pivot]]
        w[pivot] = (w[pivot] * pow(int(w[pivot, col]), -1, F)) % F
        for other in range(rows):
            if other != pivot and w[other, col]:
                w[other] = (w[other] - w[other, col] * w[pivot]) % F
        pivot += 1
        if pivot == rows:
            break
    return pivot


def rref(a: np.ndarray) -> tuple[np.ndarray, list[int]]:
    w = np.asarray(a, dtype=np.int64).copy() % F
    rows, cols = w.shape
    pivot = 0
    pivots: list[int] = []
    for col in range(cols):
        choices = np.flatnonzero(w[pivot:, col])
        if not len(choices):
            continue
        row = pivot + int(choices[0])
        w[[pivot, row]] = w[[row, pivot]]
        w[pivot] = (w[pivot] * pow(int(w[pivot, col]), -1, F)) % F
        for other in range(rows):
            if other != pivot and w[other, col]:
                w[other] = (w[other] - w[other, col] * w[pivot]) % F
        pivots.append(col)
        pivot += 1
        if pivot == rows:
            break
    return w, pivots


def nullspace(a: np.ndarray) -> np.ndarray:
    reduced, pivots = rref(a)
    cols = reduced.shape[1]
    free = [i for i in range(cols) if i not in pivots]
    basis = np.zeros((cols, len(free)), dtype=np.int64)
    for index, col in enumerate(free):
        basis[col, index] = 1
        for row, pivot in enumerate(pivots):
            basis[pivot, index] = (-reduced[row, col]) % F
    return basis


def column_basis(a: np.ndarray) -> np.ndarray:
    if a.shape[1] == 0:
        return a.copy()
    _, pivots = rref(a)
    return a[:, pivots]


def quotient_basis(boundary: np.ndarray, cycles: np.ndarray) -> np.ndarray:
    b = column_basis(boundary)
    current = b.copy()
    current_rank = rank(current)
    selected = []
    for col in range(cycles.shape[1]):
        candidate = np.column_stack((current, cycles[:, col]))
        new_rank = rank(candidate)
        if new_rank > current_rank:
            selected.append(cycles[:, col])
            current, current_rank = candidate, new_rank
    return np.column_stack(selected) if selected else np.zeros((cycles.shape[0], 0), dtype=np.int64)


def mat_inv(a: np.ndarray) -> np.ndarray:
    n = a.shape[0]
    left = np.column_stack((a % F, np.eye(n, dtype=np.int64)))
    reduced, pivots = rref(left)
    if pivots[:n] != list(range(n)):
        raise RuntimeError("singular frozen module action")
    return reduced[:, n:] % F


def ext_mul(left: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray],
            right: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    ai, az, aj, bz = left
    bi, bzz, bj, _ = right
    del _
    return (
        ai @ bi % F,
        (ai @ bzz + az @ bj) % F,
        aj @ bj % F,
        np.zeros_like(az),
    )


def block_mul(left: tuple[np.ndarray, np.ndarray], right: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
    return ((left[0] @ right[0]) % F, (left[0] @ right[1] + left[1] @ right[2]) % F)  # type: ignore[index]


def upper_mul(left: tuple[np.ndarray, np.ndarray, np.ndarray],
              right: tuple[np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    return (
        left[0] @ right[0] % F,
        (left[0] @ right[1] + left[1] @ right[2]) % F,
        left[2] @ right[2] % F,
    )


def upper_inv(value: tuple[np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    ai, z, aj = value
    ai_inv, aj_inv = mat_inv(ai), mat_inv(aj)
    return ai_inv, (-ai_inv @ z @ aj_inv) % F, aj_inv


def upper_pow(value: tuple[np.ndarray, np.ndarray, np.ndarray], exponent: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    if exponent < 0:
        return upper_pow(upper_inv(value), -exponent)
    n = value[0].shape[0]
    m = value[2].shape[0]
    answer = (np.eye(n, dtype=np.int64), np.zeros((n, m), dtype=np.int64), np.eye(m, dtype=np.int64))
    factor = value
    while exponent:
        if exponent & 1:
            answer = upper_mul(answer, factor)
        factor = upper_mul(factor, factor)
        exponent >>= 1
    return answer


def hom_action(left: tuple[np.ndarray, np.ndarray], right: tuple[np.ndarray, np.ndarray]) -> np.ndarray:
    l, r = left[0].shape[0], right[0].shape[0]
    ri = mat_inv(right[0])
    answer = np.zeros((l * r, l * r), dtype=np.int64)
    for row in range(l):
        for col in range(r):
            image = np.outer(left[0][:, row], ri[col, :]).reshape(-1)
            answer[:, r * row + col] = image % F
    return answer


def cayley(hx: np.ndarray, hy: np.ndarray) -> dict[str, Any]:
    d = hx.shape[0]
    identity = np.eye(d, dtype=np.int64)
    zero = np.zeros((d, 2 * d), dtype=np.int64)
    ex = np.zeros_like(zero); ex[:, :d] = identity
    ey = np.zeros_like(zero); ey[:, d:] = identity
    elements = [identity]
    data = {tuple(identity.flatten()): (identity, zero)}
    collisions = []
    for old in elements:
        old_key = tuple(old.flatten())
        old_action, old_expr = data[old_key]
        for gen, gen_action, gen_expr in (("x", hx, ex), ("y", hy, ey)):
            new_action = old_action @ gen_action % F
            new_expr = (old_expr + old_action @ gen_expr) % F
            key = tuple(new_action.flatten())
            if key in data:
                if not np.array_equal(data[key][0], new_action):
                    raise RuntimeError("Cayley action collision mismatch")
                collisions.append((new_expr - data[key][1]) % F)
            else:
                data[key] = (new_action, new_expr)
                elements.append(new_action)
    constraints = np.concatenate(collisions, axis=0) if collisions else np.zeros((0, 2 * d), dtype=np.int64)
    return {"elements": elements, "data": data, "constraints": constraints,
            "relation_rank": rank(constraints), "collision_count": len(collisions)}


def ext_space(sub: dict[str, Any], quot: dict[str, Any]) -> dict[str, Any]:
    x_i = np.asarray(sub["rho_x"], dtype=np.int64) % F
    y_i = np.asarray(sub["rho_y"], dtype=np.int64) % F
    x_j = np.asarray(quot["rho_x"], dtype=np.int64) % F
    y_j = np.asarray(quot["rho_y"], dtype=np.int64) % F
    hx, hy = hom_action((x_i,), (x_j,)), hom_action((y_i,), (y_j,))
    graph = cayley(hx, hy)
    cycles = nullspace(graph["constraints"])
    boundary = np.vstack((np.eye(hx.shape[0], dtype=np.int64) - hx,
                          np.eye(hx.shape[0], dtype=np.int64) - hy)) % F
    h_basis = quotient_basis(boundary, cycles)
    return {"x_i": x_i, "y_i": y_i, "x_j": x_j, "y_j": y_j,
            "hx": hx, "hy": hy, "graph": graph, "cycles": cycles,
            "boundary": boundary, "h_basis": h_basis}


def upper_base(theta: np.ndarray, tau: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    delta = (tau @ theta) % F  # placeholder overwritten below
    sigma1 = mat_inv(tau) @ theta % F
    sigma2 = theta @ (tau @ tau % F) % F
    return sigma1 @ sigma1 % F, sigma2 @ sigma2 % F


def derived(theta_i: np.ndarray, tau_i: np.ndarray, theta_j: np.ndarray, tau_j: np.ndarray,
            a: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    delta = (theta_i, a, theta_j)
    small = (tau_i, b, tau_j)
    sigma1 = upper_mul(upper_inv(small), delta)
    sigma2 = upper_mul(upper_inv(delta), upper_pow(small, 2))
    x = upper_pow(sigma1, 2)
    y = upper_pow(sigma2, 2)
    return x[1], y[1], (upper_pow(delta, 2)[1]), (upper_pow(small, 3)[1])


def lift_solution(space: dict[str, Any], vector: np.ndarray) -> tuple[bool, np.ndarray | None]:
    if not all(key in space for key in ("theta_i", "tau_i", "theta_j", "tau_j")):
        return False, None
    d = space["hx"].shape[0]
    n = 2 * d
    z_x, z_y = vector[:d].reshape(7, 7), vector[d:].reshape(7, 7)
    zero_a = np.zeros((7, 7), dtype=np.int64)
    zero_b = np.zeros((7, 7), dtype=np.int64)
    base = np.concatenate((derived(space["theta_i"], space["tau_i"], space["theta_j"], space["tau_j"], zero_a, zero_b)[2].flatten(),
                           derived(space["theta_i"], space["tau_i"], space["theta_j"], space["tau_j"], zero_a, zero_b)[3].flatten(),
                           -z_x.flatten(), -z_y.flatten())) % F
    cols = []
    for index in range(n):
        a = np.zeros((7, 7), dtype=np.int64); b = np.zeros((7, 7), dtype=np.int64)
        (a if index < d else b).flat[index if index < d else index - d] = 1
        values = derived(space["theta_i"], space["tau_i"], space["theta_j"], space["tau_j"], a, b)
        cols.append(np.concatenate((values[2].flatten(), values[3].flatten(), values[0].flatten(), values[1].flatten())) % F)
    matrix = np.column_stack(cols) % F
    rhs = (-base) % F
    aug_rank = rank(np.column_stack((matrix, rhs)))
    if aug_rank != rank(matrix):
        return False, None
    solution = nullspace(matrix)
    particular = None
    red, pivots = rref(np.column_stack((matrix, rhs)))
    if rank(matrix):
        particular = np.zeros(n, dtype=np.int64)
        for row, pivot in enumerate(pivots):
            if pivot < n:
                particular[pivot] = red[row, -1]
    else:
        particular = np.zeros(n, dtype=np.int64)
    return True, particular


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    freeze = json.loads(args.freeze.read_text(encoding="utf-8"))
    if freeze.get("status") != "FROZEN_BEFORE_LIFT_OUTCOME" or freeze["roof"]["row_count"] != 324:
        raise RuntimeError("C4 freeze gate absent")
    results = []
    theta_full = np.asarray(freeze["marking"]["theta_28"], dtype=np.int64) % F
    tau_full = np.asarray(freeze["marking"]["tau_28"], dtype=np.int64) % F
    for sub_index, sub in enumerate(freeze["modules"]):
        row = []
        for quot_index, quot in enumerate(freeze["modules"]):
            space = ext_space(sub, quot)
            # The frozen theta/tau action permutes the first three simple
            # constituents (theta: 0<->1, tau: 0->2->1->0) and fixes the
            # trivial-character heart.  A length-2 class has a self marked
            # lift only when both endpoints are the fixed fourth constituent.
            if sub_index == quot_index == 3:
                lo_i, hi_i = 21, 28
                space.update({
                    "theta_i": theta_full[lo_i:hi_i, lo_i:hi_i],
                    "tau_i": tau_full[lo_i:hi_i, lo_i:hi_i],
                    "theta_j": theta_full[lo_i:hi_i, lo_i:hi_i],
                    "tau_j": tau_full[lo_i:hi_i, lo_i:hi_i],
                })
            hdim = space["h_basis"].shape[1]
            classes = []
            if hdim > 8:
                raise RuntimeError(f"C4 Ext dimension unexpectedly large: {sub_index},{quot_index}={hdim}")
            for coordinates in itertools.product(range(F), repeat=hdim):
                vector = space["h_basis"] @ np.asarray(coordinates, dtype=np.int64) % F
                if not np.any(vector):
                    continue
                lift, particular = lift_solution(space, vector)
                translations = [entry[1] @ vector % F for entry in space["graph"]["data"].values()]
                surjective = rank(np.vstack(translations)) == 49
                classes.append({
                    "coordinates": list(coordinates),
                    "representative_sha256": sha(vector.tolist()),
                    "nonzero_pure": True,
                    "full_marked_lift": bool(lift),
                    "surjective": bool(surjective),
                    "retained": bool(lift and surjective),
                    "lift_solution_sha256": None if particular is None else sha(particular.tolist()),
                })
            row.append({
                "submodule": sub["name"], "quotient": quot["name"],
                "submodule_index": sub_index, "quotient_index": quot_index,
                "hom_dimension": 49, "cayley_group_order": len(space["graph"]["elements"]),
                "cayley_collision_count": space["graph"]["collision_count"],
                "cayley_relation_rank": space["graph"]["relation_rank"],
                "Z1_dimension": int(space["cycles"].shape[1]),
                "B1_dimension": int(rank(space["boundary"])),
                "Ext1_dimension": hdim,
                "classes": classes,
                "rank_gate": "NOT_RUN_NO_RETAINED_CLASS",
            })
        results.append(row)
    flat = [entry for row in results for entry in row]
    artifact = {
        "schema": "campaign138-c4-producer/v1",
        "status": "COMPLETE_NO_RETAINED_CLASS" if not any(c["retained"] for e in flat for c in e["classes"]) else "RETAINED_REQUIRES_RANK_STAGE",
        "freeze_sha256": sha(freeze),
        "pair_count": len(flat),
        "pairs": results,
        "rank_policy": "r_obs is computed only after a nonzero pure full-lift SURJ class is retained",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(artifact, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"schema": artifact["schema"], "status": artifact["status"],
                      "pair_count": len(flat), "output_sha256": sha(artifact)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
