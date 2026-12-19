# Luna 856 -- bounded scalar entrypoint v4

## Result

Stopped at the first concrete code blocker.  I did not add a fixture which
passes by rewriting production constants or counters.

The v11 scalar entrypoints cannot currently accept a bounded parent by
injecting only at a file-reader boundary.  Before any reader abstraction is
reached, the following production layers all independently require the full
8,059-row universe and immutable production receipts:

- `validate_launch` / `validate_p1_parent` require the production P1 manifest,
  `rows=8059`, fixed widths and full cache byte count;
- `validate_task554_parent` requires the five literal production body digests
  and fixed old/new ranks;
- `Presentation1` and its segment map use the fixed eight production ranges;
- `_global_relations` and `scan_defect_pairings` require exactly 8,059 actor
  rows and EOF 32,280.

The existing bounded parent builder `_bounded_v9_parent_fixture` constructs
and returns only a rho2 validation result.  It does not emit a reusable P1 or
five-state Task554 launch.  Therefore a two-old/two-new miniature cannot reach
the same `scalar_live_owner` / `scalar_live_check` functions without
monkey-patching authentication digests, ranks, segment constants and scalar
EOF together.  That is not the commissioned “file-reader boundary only”
injection and would make the claimed production trace circular.

I preserved v11 as versioned v12 files without adding such a bypass.  The
production constants remain directly fixed at `P1_ROWS=8059` and
`SCALAR_ORIGINS=32280`.

## Bounded checks

```powershell
$env:PYTHONPYCACHEPREFIX=Join-Path $env:TEMP 'task856_pycache'
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v12.py search/check_d972_r07_targeted_grade2_owner_generated_join_v12.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v12.py --task712-smoke C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v12.py --task712-smoke C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157
```

All exited 0.  Both complete Task712 envelope smokes retained manifest digest
`48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`.
No scalar production-entrypoint fixture was claimed.

## File receipts

| file | bytes | LF | CR | SHA-256 |
|---|---:|---:|---:|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v12.py` | 160669 | 3256 | 0 | `bcf8f6834f7d763f1fee644f4addc334885e7df8e12f51d6f6cbc865823240ba` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v12.py` | 125208 | 2456 | 0 | `6fc07b87c7c96276066d1d57a92bd65fceeb3f45f10cf3ca6b132d015e6dbbf0` |

```text
ACTUAL_GRADE2_SCALAR_RUN=false
cross_checked=false
verified=false
GRADE2_MEMBER=NOT_DECIDED
GRADE2_NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
```

BLOCKED: v11 has no reader-boundary universe descriptor; bounded r currently requires forbidden cross-layer production-constant mutation
