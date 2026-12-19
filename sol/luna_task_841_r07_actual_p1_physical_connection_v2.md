# Luna Task 841 — make the actual P1 physical-connection pass executable (v2)

Author: root Sol / 2026-09-04

## 1. Objective

Repair only the honest `P1_PHYSICAL_CONNECTION_V1_BLOCKED` boundary reported
in Luna Reply833.  Read that reply, its Task833 commission, and
`sol/proof_r07_p1_physical_connection_bundle_and_resume_v532.md` completely.
Implement the actual forward `(d0,d1,d2,aux) -> (ell,g)` source adapter, true
prefix continuation, and a production packed kernel.  The exact source
artifacts are available; absence from the local checkout is not a reason to
leave an unconditional production stop.

This remains the finite 8,059-offer connection pass only.  Do not implement
the 32,280 defects, CEGAR, A4, cofinal recursion, fake, or Ihara.

## 2. Authorized versioned files

Write only:

1. `search/d972_r07_canonical_p1_physical_connection_v2.py`;
2. `search/check_d972_r07_canonical_p1_physical_connection_v2.py`;
3. `.github/workflows/d972-r07-canonical-p1-physical-connection-v2.yml`;
4. `sol/luna_reply_841_r07_actual_p1_physical_connection_v2.md`.

Do not modify v1 or any upstream producer.  Do not commit, push, dispatch GHA,
or perform a full local production run.

## 3. Exact bundle wiring

Reuse the immutable identities already pinned in the P1-v8 workflow:

- Task554 run/attempt/head `33677346616/1` /
  `22c6dddb43d107c05e65f53ad898823ae8ebe276`, with prepare artifact
  `9865061266` and blocks `9865238399,9865242284,9865193269,9865239848`;
- semantic checker artifact `9918207444` from run `33819301663/1`;
- Task712 map artifact `9915928157` from `33814194630/1`; and
- the exact tracked source/import hashes from P1-v9.

The workflow must authenticate then download the five Task554 roots and the
semantic-checker bundle exactly as the audited P1-v8 workflow does.  Its only
dynamic parent is the final P1-v8 candidate envelope supplied at manual
dispatch.  Compare that candidate's normalized source ancestry to the freshly
authenticated roots/receipts; ignore runner-local absolute paths/inodes.

The producer may load the hash-pinned P1-v9, grade1-v4 and prebuild-v1 modules
as its audited forward arithmetic.  Construct their context once and use the
P1-v9 `LazyP1` formula (or an exactly equivalent small read-only adapter) for
the 96,776-trit precision-one row.  Read the distinct 145,152-trit row from
the final P1 cache and authenticate its instruction record.  Call the complete
filtered `aggregate_precision2`, then pack

```text
ell=concat(p0,p1,paux), width 32260 / 8065 bytes,
g=p2,                  width 48384 / 12096 bytes.
```

Delete both unconditional production `UNKNOWN_RESOURCE` stops from the live
path.  Missing/mutated inputs may still terminate honestly as
`UNKNOWN_RESOURCE`/`REJECTED`.  Never accept caller-provided `ell`, `g`, or a
physical row.

## 4. Fast exact transducer

Preserve v492's lower-first recurrence and all three synchronized rows.  The
v1 Python-trit unpack/loop/repack `axpy` is fixture-only performance and must
not be used in production.  Build the exact `2*81*81` packed base-three AXPY
table and apply it by vectorized `uint8` indexing on one accumulator/mmap row.
Use a packed first-nonzero table/vectorized byte search.  Check byte range and
the coefficient padding trit at every stored boundary.

Keep pivot rows file-backed and address them by offsets.  Do not retain a
Python tuple containing every pivot's three complete byte strings.  A small
lead/offset table is allowed.  No decoded all-row matrix or repeated whole
input copy is allowed.

## 5. True checkpoint/resume

The checkpoint binds immutable normalized inputs, five exact store lengths
and prefix digests, cursor/rank/dependent, rolling head, generation and
wall/RSS.  At least every 128 completed offers, flush/fsync stores and
instruction stream before atomically replacing the HEAD.

On resume, open the downloaded prefix in place, authenticate it once, truncate
only orphan suffix bytes, scan the committed instruction prefix once to
rebuild lead-to-pivot and pivot offsets, then continue at the committed
cursor.  Do not merely validate and restart, do not open stores with truncating
mode, and do not rehash/rescan the prefix per later offer.  A bounded fixture
must compare uninterrupted and interrupted/resumed outputs byte-for-byte for
all stores, instruction stream, terminal manifest and counts.

## 6. Independent checker

The checker imports neither connection producer nor its helpers.  It may use
the same immutable raw artifacts, but reconstructs independently:

- Task554/P1 chronological precision-one rows;
- P1 cache/instruction semantics;
- affine/Walsh/truncated-polynomial six-occurrence aggregation;
- packed codec and synchronized v492 reductions; and
- checkpoint/final EOF and Task712 pure-grade restriction.

If full actual checker wiring cannot be completed, return `BLOCKED` and name
the exact smallest missing function; do not relabel producer output as
cross-checked.  A fixture-only checker is not a production checker.

## 7. Bounded tests and honest performance evidence

Run serial `py_compile`, producer/checker selftests and workflow YAML plus
extracted-shell syntax.  Fixtures must reach the actual source adapter with a
tiny dependency-injected source bundle, nonzero lower-to-top prefix mixing,
scale two, nonzero and zero connections, early interruption, orphan rollback,
cross-runner resume, padding/mutation rejection and checker mismatch.

Also benchmark, on bounded synthetic packed rows, the v1 trit-loop kernel and
the v2 lookup kernel and report their ratio.  Inspect the live call graph for:

```text
one chronological source pass,
one resume-prefix scan only when resuming,
no per-offer prefix hash,
no resident all-pivot byte-string dictionary,
no unconditional production stop.
```

End with exactly one:

```text
P1_PHYSICAL_CONNECTION_V2_IMPLEMENTED_AUDIT_REQUIRED
P1_PHYSICAL_CONNECTION_V2_BLOCKED
```

In either case keep all downstream claims false and `verified=false`.
