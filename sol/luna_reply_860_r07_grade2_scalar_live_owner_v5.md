# Luna reply 860 — R07 grade-two scalar live owner v5

Implemented the bounded scalar-boundary repair in the two requested v13
files:

- `search/d972_r07_targeted_grade2_owner_generated_join_v13.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py`

The producer and checker are standalone files.  Both authenticate the pinned
Task712 workflow/checker/manifest and selected forward/adjoint tables, consume
the sealed file-backed separator parent, recompute `B^*lambda` and the
nonreversed actor-adjoint RawDual chain, bind the separate DualPivot to its
raw final node, stream the P1 cache once, and close the ScalarEOF/Violation
joins.  The checker has its own P1 reader, relation traversal, direct 44-seed
stream, and scalar scan; it does not import the producer or a seed helper.

The bounded fixture is deliberately separate from production dimensions:
two nonempty current-S rows, four raw-chain edges plus four children, 16 full
degree-two cache rows, and 108 fixture origins.  It exercises separator,
rho2-pairing, RawDual/DualPivot, P1 EOF, scalar-prefix, wrong-parent, and
provider-boundary checks.  The scalar loop reports zero extra cache opens and
does not construct a defect matrix or call `Presentation1.lift2`.

Checks run with an external task-specific `PYTHONPYCACHEPREFIX`:

- `python -m py_compile` for both v13 files: pass.
- Producer `--selftest`: pass (`rows=16`, `origins=108`, `p1_cache_passes=1`,
  `extra_open_count=0`, `verified=false`).
- Checker `--selftest`: pass with the same bounded values and 44 checker seed
  evaluations.
- Both `--task712-smoke` paths: pass against the accepted manifest
  `48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`.
- Public fixture `--scalar-run` exit 0 followed by `--scalar-check` exit 0;
  checker report is `ScalarEOF`, 108 origins, and zero extra opens.

Durable UTF-8/LF receipts (confirmed after the final bounded checks):

```text
search/d972_r07_targeted_grade2_owner_generated_join_v13.py
bytes=80847 LF=1443 CR=0 BOM=false
sha256=2f4f7a4c9085908562cb637377a78d44536c3fbb6c7c1f0e75bd66625a4ce16c

search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py
bytes=93148 LF=1653 CR=0 BOM=false
sha256=32bd9f564a61497f0fad3cb4e544cd4961778c79ed59f2a0330508f8a2ac938f
```

The completed P1 artifact is now present externally, but no authenticated
production base launch carrying the required Task554/rho2 reader envelope,
separator parent, and accepted RawDual/DualPivot parent is available to this
task.  Therefore no production scalar result is claimed, and the physical
materializer/current-S pivot providers remain explicitly pending.

```text
ACTUAL_GRADE2_SCALAR_RUN=false
cross_checked=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
```

R07_GRADE2_SCALAR_LIVE_OWNER_V5_IMPLEMENTED_AUDIT_REQUIRED
