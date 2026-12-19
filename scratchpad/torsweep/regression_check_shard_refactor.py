#!/usr/bin/env python3
"""One-off regression/additivity check for the edim_semidirect_v1.py
refactor (accumulate_nu_j_restricted_range extraction, 裁定789/792).
Not part of the pipeline -- scratchpad only, per 拘束.

Checks, for several small k and two independent primes:
  (1) rank_nu_j_on_subspace_ambient (the thin wrapper) still returns the
      SAME value as directly summing two/three tree-range shards via the
      new accumulate_nu_j_restricted_range helper (additivity + no
      behavior change from the refactor).
  (2) Also checks a non-trivial, non-full subspace (not just identity),
      since callers of the wrapper (TOR-SWEEP T2/T3) always pass a genuine
      H_k subspace basis, not the full ambient identity.
"""
import os
import sys

import numpy as np

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO_ROOT, "search"))
import edim_semidirect_v1 as ed  # noqa: E402

random_state = np.random.default_rng(20260811)

ALL_OK = True
for k in (5, 6, 7, 9):
    for p in (998244353, 1000000007):
        h_alg = ed.GradedLie(2, k, p)
        dim_h = h_alg.dim[k]

        # (a) full ambient identity subspace
        subspace_id = np.eye(dim_h, dtype=np.int64)
        # (b) a genuinely non-trivial random subspace (random 0/1/-1 combos,
        # width = min(dim_h, 5) columns) -- more representative of a real
        # H_k basis than the identity.
        width = min(dim_h, 5)
        subspace_rand = random_state.integers(-2, 3, size=(dim_h, width)).astype(np.int64)

        for label, subspace in (("identity", subspace_id), ("random", subspace_rand)):
            rank_direct = ed.rank_nu_j_on_subspace_ambient(k, h_alg, subspace, p)

            # sum of 3 disjoint tree-range shards (uneven split on purpose)
            n_trees = len(h_alg.trees[k])
            cuts = sorted({0, n_trees // 5, (2 * n_trees) // 3, n_trees})
            restricted_sum = None
            for a, b in zip(cuts, cuts[1:]):
                part, stats = ed.accumulate_nu_j_restricted_range(
                    k, h_alg, subspace, p, tree_start=a, tree_end=b)
                restricted_sum = part if restricted_sum is None else (
                    (restricted_sum + part) % p)
            rank_sharded, _cert = ed.rank_dense_restricted_ambient_modp(
                restricted_sum, p, tag_boundary=stats["n_ambient_dim"])

            ok = (rank_direct == rank_sharded)
            ALL_OK = ALL_OK and ok
            print(f"k={k} p={p} subspace={label}: rank_direct={rank_direct} "
                  f"rank_sharded(3-way)={rank_sharded} match={ok}")

print(f"ALL_OK={ALL_OK}")
if not ALL_OK:
    sys.exit(1)
