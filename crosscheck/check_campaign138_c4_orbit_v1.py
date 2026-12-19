#!/usr/bin/env python3
"""Independent checker for the C4 marked 42D orbit candidate."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np

P = 3


def canon(x: object) -> bytes:
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode()


def sha(x: object) -> str:
    return hashlib.sha256(canon(x)).hexdigest()


def rref(a: np.ndarray) -> tuple[np.ndarray, list[int]]:
    w = np.asarray(a, dtype=np.int64).copy() % P
    r = 0; piv: list[int] = []
    for c in range(w.shape[1]):
        q = np.flatnonzero(w[r:, c])
        if not len(q):
            continue
        q = r + int(q[0])
        if q != r: w[[r, q]] = w[[q, r]]
        w[r] = w[r] * pow(int(w[r, c]), -1, P) % P
        rows = np.flatnonzero(w[:, c]); rows = rows[rows != r]
        if len(rows): w[rows] = (w[rows] - w[rows, c, None] * w[r]) % P
        piv.append(c); r += 1
        if r == w.shape[0]: break
    return w, piv


def rank(a: np.ndarray) -> int:
    return len(rref(a)[1])


def inv(a: np.ndarray) -> np.ndarray:
    n = a.shape[0]
    red, piv = rref(np.column_stack((a, np.eye(n, dtype=np.int64))))
    if piv[:n] != list(range(n)): raise RuntimeError("singular mark")
    return red[:, n:] % P


def mul(a: tuple[np.ndarray, np.ndarray, np.ndarray],
        b: tuple[np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    return a[0] @ b[0] % P, (a[0] @ b[1] + a[1] @ b[2]) % P, a[2] @ b[2] % P


def invup(a: tuple[np.ndarray, np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    ai, z, aj = a; ii, jj = inv(ai), inv(aj)
    return ii, -ii @ z @ jj % P, jj


def power(a: tuple[np.ndarray, np.ndarray, np.ndarray], n: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    if n < 0: return power(invup(a), -n)
    d, q = a[0].shape[0], a[2].shape[0]
    out = np.eye(d, dtype=np.int64), np.zeros((d, q), dtype=np.int64), np.eye(q, dtype=np.int64)
    while n:
        if n & 1: out = mul(out, a)
        a = mul(a, a); n >>= 1
    return out


def derived(t: np.ndarray, s: np.ndarray, a: np.ndarray, b: np.ndarray):
    d = (t, a, t); q = (s, b, s)
    u = mul(invup(q), d); v = mul(invup(d), power(q, 2))
    return power(u, 2)[1], power(v, 2)[1], power(d, 2)[1], power(q, 3)[1]


def system(t: np.ndarray, s: np.ndarray) -> np.ndarray:
    d = t.shape[0]; n = d * d; z = np.zeros((d, d), dtype=np.int64)
    values = derived(t, s, z, z)
    masks = []
    for i, v in enumerate(values):
        mask = np.zeros_like(v, dtype=bool)
        if i < 2: mask[:] = True
        else:
            for r in range(3):
                for c in range(3):
                    if r != c: mask[7*r:7*(r+1), 7*c:7*(c+1)] = True
        masks.append(mask)
    cols = []
    for k in range(2*n):
        a = np.zeros((d, d), dtype=np.int64); b = np.zeros((d, d), dtype=np.int64)
        (a if k < n else b).flat[k if k < n else k-n] = 1
        vals = derived(t, s, a, b)
        cols.append(np.concatenate([v[m].reshape(-1) for v, m in zip(vals, masks)]) % P)
    return np.column_stack(cols) % P


def main() -> int:
    ap = argparse.ArgumentParser(); ap.add_argument("--freeze", type=Path, required=True)
    ap.add_argument("--orbit", type=Path, required=True); ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    freeze = json.loads(args.freeze.read_text(encoding="utf-8"))
    orbit = json.loads(args.orbit.read_text(encoding="utf-8"))
    if freeze.get("status") != "FROZEN_BEFORE_LIFT_OUTCOME" or freeze["roof"]["row_count"] != 324:
        raise RuntimeError("bad C4 freeze")
    if orbit.get("status") != "NO_MARKED_SURJ_CLASS" or orbit.get("retained") is not False:
        raise RuntimeError("orbit lane is not closed negative")
    t = np.asarray(freeze["marking"]["theta_28"], dtype=np.int64)[:21, :21] % P
    s = np.asarray(freeze["marking"]["tau_28"], dtype=np.int64)[:21, :21] % P
    rebuilt = system(t, s)
    kernel_dim = 882 - rank(rebuilt)
    if kernel_dim != orbit["homogeneous_marked_kernel_dimension"]:
        raise RuntimeError(f"kernel mismatch {kernel_dim} != {orbit['homogeneous_marked_kernel_dimension']}")
    if orbit["orbit_candidates"]:
        raise RuntimeError("unexpected marked orbit candidate")
    verdict = {
        "schema": "campaign138-c4-orbit-independent-check/v1",
        "status": "CROSSCHECKED_NO_MARKED_SURJ_CLASS",
        "freeze_sha256": sha(freeze), "orbit_sha256": sha(orbit),
        "roof_rows": 324, "kernel_dimension": kernel_dim,
        "marked_candidates": 0, "rank_stage": "NOT_RUN_NO_MARKED_SURJ_CLASS",
        "method": "independent block-upper relation reconstruction and F3 elimination",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(verdict, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"schema": verdict["schema"], "status": verdict["status"],
                      "output_sha256": sha(verdict)}, sort_keys=True))
    return 0


if __name__ == "__main__": raise SystemExit(main())
