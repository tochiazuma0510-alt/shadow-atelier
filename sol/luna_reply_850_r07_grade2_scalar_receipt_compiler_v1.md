# Luna 850 -- grade-two scalar receipt compiler v1

## Result

Implemented the v533/v534 scalar lane as the minimal versioned v8 -> v9
extension.  The v8 parent authentication, Task554 reconstruction, source
relations, and honest stops remain present and unchanged.  Equations
v533 (2.1)--(2.3), the minus sign, actor order `(1,-1,2,-2)`, and the exact
global order `44 + 4*8059 = 32280` were not altered.

The added production callables provide:

- disjoint sealed `RawDual`, `Violation`, `RawMaterialization`, and
  `PhysicalPivot` interfaces, with `DualPivot` remaining a separate v8
  normalized-reducer object;
- a launch-supplied Task712 map reader which authenticates each used forward
  table by manifest basename, byte count, SHA-256, schema, widths, character,
  actor, direction, canonical JSONL EOF, and derives adjoints by coordinate
  transposition;
- one chronological P1 pass computing the raw dual and four raw-child value
  vectors simultaneously;
- coefficient-stream scalar scanning in the exact 32,280-origin order,
  returning the first nonzero `Violation` or a sealed exact EOF;
- strict materialization and current-S callback boundaries; and
- an independent checker implementation which imports neither v8 nor v9
  producer code and independently reconstructs the five values and scalar
  stream.

## Honest remaining boundary

The accepted v8 lane still has no authenticated physical-row provider for the
new scalar violation.  Consequently production
`materialize_violation(violation)` returns
`NOT_READY:authenticated_physical_provider` unless a separately authenticated
provider is supplied.  The subsequent insertion boundary likewise returns
`NOT_READY:authenticated_current_S_provider` without a current-S provider.
No materialization or pivot terminal was fabricated in the producer fixture.

## Bounded results

Commands executed:

```powershell
$env:PYTHONPYCACHEPREFIX=Join-Path $env:TEMP 'task850_final_pycache'
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v9.py search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v9.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py --selftest
python -B search/d972_r07_targeted_grade2_owner_generated_join_v9.py --task712-smoke C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157\r07-grade2-maps-v4
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py --task712-smoke C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157\r07-grade2-maps-v4
```

All commands exited 0.  Both inherited v8 selftests and both new scalar
selftests reported PASS.  Both explicit Task712 smoke tests independently
accepted five character-zero forward tables and reported manifest SHA-256
`48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`.
The external directory was not copied or encoded as a source default.

Production scalar fixture counters:

```text
p1_cache_passes=1
p1_rows=8059
scalar_records=32281       # one complete 32280 EOF plus first violation
task712_tables=0           # ordinary selftest is self-contained
materialization_callbacks=0
pivot_callbacks=0
```

Independent checker fixture counters:

```text
p1_cache_passes=2
p1_rows=8060               # one full pass plus the one-row truncation mutation
scalar_records=96840       # complete replay plus mutation replays
receipt_checks=6
cache_reopens_per_origin=0
```

The checker decisively rejected normalized-dual substitution, separator
generation change, table-direction metadata, reversed word path, omitted
relation block/truncation, wrong actor/sign convention, 8,232 EOF, truncated
P1 cache, broken scalar digest join, dependent physical remainder, and
unscaled/scaled pairing confusion.

## Performance account

One producer pass retained exactly five `uint8[8059]` arrays, totaling 40,295
bytes, plus five covectors and one decoded row of bounded scratch.  It did not
build a `32280 x 36288` defect matrix, retain decoded P1 rows, or reopen the
cache per origin.  The checker uses the same one-pass representation.  Sparse
relation rows remain iterated and are never expanded to dense 8,059-coordinate
rows.

## File receipts

Both sources are final-LF, CR-free, BOM-free, and NUL-free.

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v9.py` | 151188 | 3107 | `ca3f81f3052fb60947e6a2975b7b8e028e099a609fb6a8fe506dd0acaa8633dc` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py` | 114748 | 2292 | `6e53d2947231f26183c4a97906fccee067d3d034d06d97a0b968ec5db2b209cd` |

The byte deltas from v8 are +10,938 producer bytes and +14,783 checker bytes.
The reply's post-seal digest is necessarily supplied externally.

```text
cross_checked=false
verified=false
GRADE2_MEMBER=NOT_DECIDED
GRADE2_NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
```

`R07_GRADE2_SCALAR_RECEIPT_COMPILER_V1_IMPLEMENTED_AUDIT_REQUIRED`
