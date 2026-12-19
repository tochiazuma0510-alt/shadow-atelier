# Luna reply 864 — grade-two Violation materializer v1

## Delivered boundary

Only the three authorized files were created/changed:

- `search/d972_r07_grade2_violation_materializer_v1.py`
- `search/check_d972_r07_grade2_violation_materializer_v1.py`
- `sol/luna_reply_864_r07_grade2_violation_materializer_v1.md`

The implementation remains typed to the v534/v535 input ABI,
`d972.r07.targeted-grade2.scalar-live.v13`.  It does not claim that the
Task863 parent is accepted: the parent join remains pending until the v14
parent passes its audit.

## Implemented J2 path

The producer now exposes `--violation-step [LAUNCH]` and performs one bounded
named path
`Violation -> RawMaterialization -> PhysicalPivot`.

- The v531 origin order is enforced (seeds first, then `(basis_i,(1,-1,2,-2))`).
- Seed direct values use the registered compact affine-Fox degree-two evaluator
  and pure-character projector; actor values use the named positioned P1 lift.
- The complete global SeedRed/ActRed stream is rebuilt from every authenticated
  Task554 old/new block, with global offsets and 832 new-block contributions.
- P1 roots, the 96,776-coordinate lower-zero gate, source/projector receipts,
  nonreversed forward T edges, and exactly one forward B edge are joined.
- Raw q is kept separate from DualPivot normalization.  Both scalar pairings
  are recomputed and required to equal `Violation.scalar` in `{1,2}`.
- The current two-row packed S stream is reduced in first-nonzero order.  The
  result records prior coefficients, lead, raw scalar, scale, pivot id,
  generation/rank/head before and after, and atomically publishes the three
  state files.
- A forced precommit stop is checked to leave the prior state byte-identical.

The checker exposes `--check-violation-step LAUNCH`, imports no producer
module, independently authenticates Task712 and all parent receipts, rebuilds
the global relation stream, replays the source/word/physical maps and scalar
pairings, and checks the exact materialization/pivot/state rosters.

## Bounded evidence

Commands run with external `%TEMP%` pycache/fixtures:

```text
python -m py_compile search/d972_r07_grade2_violation_materializer_v1.py search/check_d972_r07_grade2_violation_materializer_v1.py
python search/d972_r07_grade2_violation_materializer_v1.py --selftest
python search/check_d972_r07_grade2_violation_materializer_v1.py --selftest
```

All three exited 0.  Each selftest covered seed and positive actor fixtures,
two noncommuting word edges `(1,-1)`, two nonempty S pivots, and rollback.
The public producer/checker paths also exited 0 for both fixtures.

Public seed fixture (origin `2`) produced:

```text
RawMaterialization.sha256 = 161656e650fd32a0b66242e8059a2a57c01cda58ab7dc27d93fd844ecd93f35f
PhysicalPivot.sha256      = 0d6684de8ed0b805a4f6857ce65a2070f26250e4d5f11f430b181d9e5dab740e
checker                  = PASS, generation 7->8, rank 2->3
```

Public actor fixture (origin `44`, basis `0`, actor `1`) produced:

```text
RawMaterialization.sha256 = 94680012a9820dba16ac5caca3e4dbff8d123eafda03009de93e0b0ed45a2e2e
PhysicalPivot.sha256      = 1f2b5a1438d5c7bbb6ce968cb2ba4a9345eab1a1d1d6c60e2fbb8f00b3f8fe1a
checker                  = PASS, generation 7->8, rank 2->3
```

Both fixtures exercise raw leading scalar `2` and physical normalization
scale `2`; the stored v534 DualPivot normalization scale is `1`.  Checker
counters were `task712_tables=10`, `separator_rows=2`, `p1_sequential_rows=16`,
`p1_positioned_reads=8` (seed) / `6` (actor), `raw_edges=2`,
`lower_coordinates=96776`, `forward_T_edges=2`, `forward_B_calls=1`,
`physical_rows=2`, `physical_pivots=1`, and `projector_calls=1`.
The bounded report keeps `peak_large_arrays=3`, builds no 32,280-row defect
matrix, and does not close a primal actor orbit.

## File receipts

```text
search/d972_r07_grade2_violation_materializer_v1.py
bytes=98247 LF=1677 CR=0 BOM=false
sha256=d76bbc95cb58496856dfa9ea99bebf7e63b477ed168dab1b6f69d95644a9fc1d

search/check_d972_r07_grade2_violation_materializer_v1.py
bytes=87135 LF=1073 CR=0 BOM=false
sha256=875ca7b385e45117bad190813687bfdda4afaa31bbbb655a68b031cd5000c409

sol/luna_reply_864_r07_grade2_violation_materializer_v1.md
final LF=yes; self-receipt is measured by the parent after sealing
```

No GHA, production launch, git operation, credential, es7ops tool, or large
artifact download was used.

```text
ACTUAL_VIOLATION_MATERIALIZED=false
ACTUAL_PHYSICAL_PIVOT_INSERTED=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

R07_GRADE2_VIOLATION_MATERIALIZER_V1_IMPLEMENTED_AUDIT_REQUIRED
```
