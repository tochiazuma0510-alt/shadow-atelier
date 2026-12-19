# Luna Task 864 -- actual grade-two violation materializer and physical pivot v1

## Objective and boundary

You are Luna. Read completely:

- `sol/proof_r07_actual_grade2_defect_roster_on_demand_v531.md`;
- `sol/proof_r07_grade2_joined_scalar_violation_receipts_v534.md`;
- `sol/proof_r07_actual_grade2_cegar_join_to_literal_member_v535.md`;
- the v13 grade-two scalar producer/checker and their independent audit reply
  when available;
- the immutable P1-v10/Task554/Task712 readers already used by those files.

Implement J2 of v535: one accepted scalar Violation is deterministically
materialized to its exact raw physical row, then offered once to the current
file-backed physical echelon. This is an on-demand single-row owner. Do not
build all 32,280 defects, a primal actor closure, A4, a full CEGAR driver, or a
workflow. Do not run GHA/production, use git/credentials/es7ops, or download
large artifacts.

Create only:

1. `search/d972_r07_grade2_violation_materializer_v1.py`;
2. `search/check_d972_r07_grade2_violation_materializer_v1.py`;
3. `sol/luna_reply_864_r07_grade2_violation_materializer_v1.md`.

If Task863 rejects the v13 parent while you work, keep the materializer
strictly typed to v534/v535 and report that the parent join remains pending;
do not weaken an input gate.

## 1. Exact source-origin reconstruction

Consume a sealed v13 `Violation`, its named topological `RawDual` chain and
DualPivot, the authenticated base launch, the complete P1 cache/instructions,
five Task554 state roots and accepted Task712 envelope.

- Decode the exact v531 origin order: seeds `0..43`, then
  `(basis_i, actor)` for `i=0..8058`, actors `(1,-1,2,-2)`.
- Independently build the full global `SeedRed` or `ActRed` coefficients from
  every required Task554 old/new record using v531 (1.1)--(1.3). A local
  character reduction is not sufficient.
- Reconstruct the direct side and the reduced P1-lift side through degree two
  using authenticated positioned reads and named P1 DAG roots. Compare all
  96,776 lower coordinates with zero before projection.
- Bind exact source-origin/relation receipts, ordered nonzero P1 lift roots,
  direct/reduced ancestry, lower dense digest and zero count.

## 2. Forward word and physical materialization

- Project only after the lower-zero gate to the Violation character's packed
  36,288-trit defect row.
- Reconstruct the nonreversed actor tuple from the RawDual parent chain. Apply
  the exact accepted Task712 **forward** T table at each edge in that order,
  then the occurrence-first forward B table exactly once, obtaining the raw
  48,384-trit physical row `G`.
- Recompute and require both equalities
  `<raw_q,d> = <lambda,G> = Violation.scalar in {1,2}`.
- Emit the exact sealed v534 `RawMaterialization`. Keep raw source, acted
  source, raw physical row and every normalization object distinct.

## 3. Separate physical-pivot owner

Consume the same generation's sealed separator/S parent. Stream the current
packed physical echelon and its ordered pivot transcript once, authenticate
rank/head/order, and reduce `G` in the registered first-nonzero-coordinate
order.

- Require the current lambda kills every S pivot and the separator parent
  binds the same rho2/generation/head.
- The nonzero scalar guarantees a nonzero remainder; reject dependence.
- Record ordered prior-pivot coefficients, actual lead, raw leading scalar,
  normalization scale in `{1,2}`, normalized row, pivot id and exact
  before/after generation/rank/head.
- Require rank_after=rank_before+1 and recompute the scaled pairing relation
  from v534 (4.1).
- Commit packed row, pivot instruction and state HEAD atomically. A resource
  stop before commit leaves the prior state byte-identical.

## 4. Independent checker

The checker may share immutable artifacts/data but must not import producer or
producer-only executable helpers. Independently repeat:

1. global v531 SeedRed/ActRed construction;
2. positioned P1 lift reconstruction and all 96,776 lower-zero checks;
3. projector and each forward T/B sparse-table operation;
4. both scalar pairings and all joined hashes;
5. current-S replay, exact reduction coefficients/lead/scale/rank transition,
   and atomic output roster/head.

Reject wrong origin dialect/order, truncated coefficients, a local instead of
global relation, lower nonzero, pre-projection, reversed word, adjoint in place
of forward table, missing/repeated B, q/lambda/scalar mismatch, normalized
dual substituted for RawDual, dependent G, wrong generation/head/rank/scale,
extra files and partial publish.

## 5. Bounded reached fixtures and resource discipline

Build small independent producer/checker authorities that enter the public
`--violation-step` and `--check-violation-step` paths with:

- one seed and one actor-origin positive case;
- a nonempty two-pivot S, including a raw leading scalar two and stored
  normalization scale one case;
- at least a two-edge noncommuting word so reversed order changes the row;
- all mutations named in Sections 1--4 at their actual validators;
- rollback after a forced precommit resource stop.

Keep only one materialized source/physical row and reusable packed buffers in
memory. Report exact input opens/positioned reads, peak resident large arrays,
and prove no 32,280-row or full-closure allocation occurs. Use external
pycache/temp data.

Run compile and bounded producer/checker/public-path tests. Report exact
commands, counters, bytes/LF/SHA-256 receipts. End with either

```text
R07_GRADE2_VIOLATION_MATERIALIZER_V1_IMPLEMENTED_AUDIT_REQUIRED
```

or the first honest blocker. Preserve:

```text
ACTUAL_VIOLATION_MATERIALIZED=false
ACTUAL_PHYSICAL_PIVOT_INSERTED=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```
