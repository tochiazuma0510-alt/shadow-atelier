#!/usr/bin/env python3
"""Construct the first marked orbit-sum above the closed C4 universe.

The three nontrivial-character 7D constituents form a theta/tau orbit.  This
lane freezes their 21D direct-sum endpoint, lifts one nonzero self-Ext class
on each orbit member, and solves the marked theta/tau equations over F3 for
the 42D length-2 module.  It intentionally stops before any 648-fiber claim.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "search"))
import campaign138_c4_producer_v1 as c4  # source for frozen W Ext equations

P = 3


def canon(x: object) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode()


def sha(x: object) -> str:
    return hashlib.sha256(canon(x)).hexdigest()


def rank(a: np.ndarray) -> int:
    return c4.rank(a)


def rref(a: np.ndarray) -> tuple[np.ndarray, list[int]]:
    return c4.rref(a)


def solve(a: np.ndarray, b: np.ndarray) -> tuple[bool, np.ndarray | None, int, int]:
    aa = np.asarray(a, dtype=np.int64) % P
    bb = np.asarray(b, dtype=np.int64).reshape(-1, 1) % P
    ra, rb = rank(aa), rank(np.column_stack((aa, bb)))
    if ra != rb:
        return False, None, ra, rb
    red, piv = rref(np.column_stack((aa, bb)))
    x = np.zeros(aa.shape[1], dtype=np.int64)
    for row, pivot in enumerate(piv):
        if pivot < aa.shape[1]:
            x[pivot] = red[row, -1]
    return True, x, ra, rb


def inv(a: np.ndarray) -> np.ndarray:
    n = a.shape[0]
    red, piv = rref(np.column_stack((a % P, np.eye(n, dtype=np.int64))))
    if piv[:n] != list(range(n)):
        raise RuntimeError("singular marking/action matrix")
    return red[:, n:] % P


def upper_mul(a: tuple[np.ndarray, np.ndarray, np.ndarray],
              b: tuple[np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    return (a[0] @ b[0] % P,
            (a[0] @ b[1] + a[1] @ b[2]) % P,
            a[2] @ b[2] % P)


def upper_inv(a: tuple[np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    ai, z, aj = a
    ii, jj = inv(ai), inv(aj)
    return ii, (-ii @ z @ jj) % P, jj


def upper_pow(a: tuple[np.ndarray, np.ndarray, np.ndarray], n: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    if n < 0:
        return upper_pow(upper_inv(a), -n)
    d, q = a[0].shape[0], a[2].shape[0]
    out = (np.eye(d, dtype=np.int64), np.zeros((d, q), dtype=np.int64),
           np.eye(q, dtype=np.int64))
    while n:
        if n & 1:
            out = upper_mul(out, a)
        a = upper_mul(a, a)
        n >>= 1
    return out


def derived(theta: np.ndarray, tau: np.ndarray,
            a: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    delta = (theta, a, theta)
    small = (tau, b, tau)
    s1 = upper_mul(upper_inv(small), delta)
    s2 = upper_mul(upper_inv(delta), upper_pow(small, 2))
    x = upper_pow(s1, 2)
    y = upper_pow(s2, 2)
    return x[1], y[1], upper_pow(delta, 2)[1], upper_pow(small, 3)[1]


def block_diag(items: list[np.ndarray]) -> np.ndarray:
    n = sum(x.shape[0] for x in items)
    out = np.zeros((n, n), dtype=np.int64)
    cursor = 0
    for item in items:
        d = item.shape[0]
        out[cursor:cursor + d, cursor:cursor + d] = item
        cursor += d
    return out % P


def solve_marked_lift(theta: np.ndarray, tau: np.ndarray, target_x: np.ndarray,
                      target_y: np.ndarray) -> dict[str, Any]:
    d = theta.shape[0]
    n = d * d
    zero = np.zeros((d, d), dtype=np.int64)
    base_values = derived(theta, tau, zero, zero)
    base = np.concatenate((base_values[2].flat, base_values[3].flat,
                           (base_values[0] - target_x).flat,
                           (base_values[1] - target_y).flat)) % P
    columns = []
    for k in range(2 * n):
        a = np.zeros((d, d), dtype=np.int64)
        b = np.zeros((d, d), dtype=np.int64)
        if k < n:
            a.flat[k] = 1
        else:
            b.flat[k - n] = 1
        vals = derived(theta, tau, a, b)
        columns.append(np.concatenate((vals[2].flat, vals[3].flat,
                                       vals[0].flat, vals[1].flat)) % P)
    matrix = np.column_stack(columns) % P
    ok, solution, rr, ra = solve(matrix, -base)
    return {"solvable": ok, "solution": None if solution is None else solution.tolist(),
            "equation_rank": rr, "augmented_rank": ra,
            "equation_count": int(matrix.shape[0]), "unknown_count": int(matrix.shape[1])}


def orbit_relation_system(theta: np.ndarray, tau: np.ndarray) -> np.ndarray:
    """Relations plus vanishing off-orbit blocks, with target cocycle free."""
    d, n = theta.shape[0], theta.shape[0] ** 2
    zero = np.zeros((d, d), dtype=np.int64)
    base = derived(theta, tau, zero, zero)
    selectors = []
    for index, value in enumerate((base[2], base[3], base[0], base[1])):
        keep = np.zeros_like(value, dtype=bool)
        if index < 2:
            keep[:, :] = True
        else:
            for i in range(3):
                for j in range(3):
                    if i != j:
                        keep[7*i:7*(i+1), 7*j:7*(j+1)] = True
        selectors.append(keep)
    cols = []
    for k in range(2 * n):
        a = np.zeros((d, d), dtype=np.int64); b = np.zeros((d, d), dtype=np.int64)
        (a if k < n else b).flat[k if k < n else k - n] = 1
        vals = derived(theta, tau, a, b)
        cols.append(np.concatenate(tuple(v[mask].reshape(-1) for v, mask in zip(vals, selectors))) % P)
    return np.column_stack(cols) % P


def orbit_translations(wx: np.ndarray, wy: np.ndarray, zx: np.ndarray, zy: np.ndarray) -> int:
    d = wx.shape[0]
    ident = np.eye(d, dtype=np.int64)
    zero = np.zeros((d, 2*d), dtype=np.int64)
    ex = zero.copy(); ex[:, :d] = ident
    ey = zero.copy(); ey[:, d:] = ident
    seen = {tuple(ident.flat): (ident, zero)}
    todo = [ident]
    while todo:
        old = todo.pop(0); oa, oe = seen[tuple(old.flat)]
        for gen, ge in ((wx, ex), (wy, ey)):
            na = oa @ gen % P; ne = (oe + oa @ ge) % P
            key = tuple(na.flat)
            if key not in seen:
                seen[key] = (na, ne); todo.append(na)
    translations = [entry[1] @ np.concatenate((zx.flat, zy.flat)) % P
                    for entry in seen.values()]
    return rank(np.vstack(translations))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--freeze", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    freeze = json.loads(args.freeze.read_text(encoding="utf-8"))
    if freeze.get("status") != "FROZEN_BEFORE_LIFT_OUTCOME":
        raise RuntimeError("C4 freeze status is not pre-lift")
    if len(freeze["modules"]) != 4 or freeze["roof"]["row_count"] != 324:
        raise RuntimeError("C4 freeze cardinality mismatch")

    mods = freeze["modules"][:3]
    ext = []
    for mod in mods:
        space = c4.ext_space(mod, mod)
        if space["h_basis"].shape[1] != 1:
            raise RuntimeError("three-cycle endpoint self-Ext dimension drift")
        vector = space["h_basis"][:, 0] % P
        ext.append({"z_x": vector[:49].reshape(7, 7),
                    "z_y": vector[49:].reshape(7, 7),
                    "representative_sha256": sha(vector.tolist()),
                    "surjective": bool(rank(np.vstack([
                        entry[1] @ vector % P for entry in space["graph"]["data"].values()
                    ])) == 49)})

    theta_full = np.asarray(freeze["marking"]["theta_28"], dtype=np.int64) % P
    tau_full = np.asarray(freeze["marking"]["tau_28"], dtype=np.int64) % P
    theta = theta_full[:21, :21]
    tau = tau_full[:21, :21]
    wx = block_diag([np.asarray(m["rho_x"], dtype=np.int64) for m in mods])
    wy = block_diag([np.asarray(m["rho_y"], dtype=np.int64) for m in mods])
    target_x = block_diag([e["z_x"] for e in ext])
    target_y = block_diag([e["z_y"] for e in ext])
    # Check the frozen marks normalize the orbit W action before solving.
    intertwining = {
        "theta_x": bool(np.array_equal(theta @ wx @ inv(theta) % P, wx)),
        "theta_y": bool(np.array_equal(theta @ wy @ inv(theta) % P, wy)),
        "tau_x": bool(np.array_equal(tau @ wx @ inv(tau) % P, wx)),
        "tau_y": bool(np.array_equal(tau @ wy @ inv(tau) % P, wy)),
    }
    lift = solve_marked_lift(theta, tau, target_x, target_y)
    # The diagonal representatives from C4 need not be in the transported
    # marked gauge.  Open the exact homogeneous marked orbit system and test
    # its finite solution space for diagonal nonzero cocycles.
    orbit_matrix = orbit_relation_system(theta, tau)
    orbit_kernel = c4.nullspace(orbit_matrix)
    orbit_candidates = []
    # Build the linear output map once, then exhaust all 3^14 kernel
    # coefficients in vectorized batches (rather than an incomplete basis
    # probe).  The relation system already forces all off-orbit blocks to zero.
    kdim = orbit_kernel.shape[1]
    output_cols = []
    for k in range(kdim):
        ab = orbit_kernel[:, k]
        zx, zy, _, _ = derived(theta, tau, ab[:441].reshape(21, 21), ab[441:].reshape(21, 21))
        output_cols.append(np.concatenate([zx[7*i:7*(i+1), 7*i:7*(i+1)].reshape(-1)
                                           for i in range(3)] +
                                          [zy[7*i:7*(i+1), 7*i:7*(i+1)].reshape(-1)
                                           for i in range(3)]))
    output_map = np.column_stack(output_cols) % P
    total = P ** kdim
    for start in range(1, total, 100000):
        stop = min(total, start + 100000)
        nums = np.arange(start, stop, dtype=np.int64)
        coeff = np.zeros((len(nums), kdim), dtype=np.int64)
        work = nums.copy()
        for j in range(kdim):
            coeff[:, j] = work % P; work //= P
        outputs = coeff @ output_map.T % P
        for row_index in np.flatnonzero(np.any(outputs.reshape(len(nums), 6, 49) != 0, axis=2).all(axis=1)):
            coefficients = coeff[row_index]
            ab = orbit_kernel @ coefficients % P
            a = ab[:441].reshape(21, 21); b = ab[441:].reshape(21, 21)
            zx, zy, _, _ = derived(theta, tau, a, b)
            orbit_candidates.append({
                "coefficient_sha256": sha(coefficients.tolist()),
                "translation_rank": orbit_translations(wx, wy, zx, zy),
                "diagonal_nonzero": True, "offdiagonal_zero": True,
                "zx_sha256": sha(zx.tolist()), "zy_sha256": sha(zy.tolist()),
            })
    retained = bool(orbit_candidates and any(c["translation_rank"] == 21 for c in orbit_candidates))
    artifact = {
        "schema": "campaign138-c4-orbit/v1",
        "status": "RETAINED_NEEDS_RANK_STAGE" if retained else "NO_MARKED_SURJ_CLASS",
        "freeze_sha256": sha(freeze),
        "orbit": {"module_indices": [0, 1, 2], "endpoint_dimension": 21,
                  "extension_dimension": 42, "marking": "theta/tau frozen 21D blocks"},
        "self_ext": [{**e, "z_x": e["z_x"].tolist(), "z_y": e["z_y"].tolist()} for e in ext],
        "intertwining": intertwining,
        "marked_lift": lift,
        "homogeneous_marked_kernel_dimension": int(orbit_kernel.shape[1]),
        "orbit_candidates": orbit_candidates,
        "surjective_all_orbit_members": all(e["surjective"] for e in ext),
        "retained": retained,
        "rank_stage": "NOT_RUN_NO_MARKED_SURJ_CLASS" if not retained else "PENDING",
        "fiber_target": 648,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(artifact, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"schema": artifact["schema"], "status": artifact["status"],
                      "retained": retained, "output_sha256": sha(artifact)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
