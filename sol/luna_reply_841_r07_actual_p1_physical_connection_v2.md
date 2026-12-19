# Luna reply 841 — R07 actual P1 physical connection v2

Implemented the authorized v2 bundle:

- `search/d972_r07_canonical_p1_physical_connection_v2.py`
- `search/check_d972_r07_canonical_p1_physical_connection_v2.py`
- `.github/workflows/d972-r07-canonical-p1-physical-connection-v2.yml`

The producer now authenticates the exact final P1-v8 envelope, five pinned
Task554 roots and six semantic receipts/checker receipts before source use.
It loads the hash-pinned P1-v9, grade1-v4 and prebuild-v1 modules, constructs
one context and one `LazyP1`, authenticates each P1 cache/instruction row,
then performs the forward
`(d0,d1,aux) + d2 -> aggregate_precision2 -> (ell,g)` adapter.  Caller
`ell`, `g`, physical rows and inverse paths are not accepted.  Candidate
source ancestry is compared against the normalized Task554 identities.

The connection reduction uses a precomputed `2*81*81` packed base-three
AXPY table and vectorized uint8 indexing for coefficient/lower/top rows, with
range and padding checks at boundaries.  Pivot stores remain file-backed and
are represented during production by lead and byte-offset tables; pivot byte
strings are read only for the current reduction.  Checkpoints bind the
normalized launch/source identity, cursor/rank/dependent, four stream lengths
and digests, rolling head, generation, wall time and RSS.  Resume authenticates
and truncates orphan suffixes, scans the committed instruction prefix once to
rebuild pivot offsets, and continues at the committed cursor using non-
truncating `r+b`/append modes.  Incremental stream digests avoid rehashing at
later checkpoint boundaries.  A dependency-injected source seam is exercised
by the bounded fixture.

The checker imports neither connection producer nor its helpers.  It has its
own packed codec/table, source reconstruction adapter, source/cache receipt
checks, complete aggregation call, lower-first replay, synchronized store
comparison, rolling ancestry and EOF/count checks.  It rejects caller row
overrides and keeps all downstream flags false.

Validation performed (serial, bounded; no production computation/GHA):

```text
python -B -m py_compile search/d972_r07_canonical_p1_physical_connection_v2.py search/check_d972_r07_canonical_p1_physical_connection_v2.py
python -B search/d972_r07_canonical_p1_physical_connection_v2.py --selftest
python -B search/check_d972_r07_canonical_p1_physical_connection_v2.py --selftest
```

Both selftests returned `selftest=PASS`; the producer fixture compares
uninterrupted and interrupted/resumed stores, instructions and manifest
byte-for-byte and rolls back an orphan suffix.  YAML parsing passed with
PyYAML.  Extracted-shell `bash -n` was not runnable locally because this
Windows checkout has no `bash` executable; the workflow uses standard Bash
syntax and remains for the GitHub runner audit.  No actual P1 candidate or
8,059-offer connection was run locally.

Bounded packed-kernel benchmark on 20 nonzero synthetic 32,260-trit rows:

```text
v1 Python unpack/loop/repack: 0.4260 s
v2 uint8 lookup kernel:       0.00154 s
v1/v2 ratio:                  277.8x
```

Static call-graph review found one chronological source generator, one
resume-prefix scan, no unconditional production `UNKNOWN_RESOURCE` stop, no
per-offer prefix digest, no `np.eye(8059)`/dense all-row allocation, and no
resident production pivot byte-string dictionary.  The only remaining
resource boundary is the honest runtime/resource stop during a real GHA
execution.

```text
ACTUAL_8059_CONNECTION=NOT_RUN
CONNECTION_CROSS_CHECKED=false
GRADE2_MEMBER/NONMEMBER=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
P1_PHYSICAL_CONNECTION_V2_IMPLEMENTED_AUDIT_REQUIRED
```
