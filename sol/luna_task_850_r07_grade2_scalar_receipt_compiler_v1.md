# Luna Task 850 — implement the v533/v534 grade-two scalar receipt compiler

## Role and objective

You are Luna.  Implement the already audited v533/v534 scalar lane so that,
once the authenticated P1 cache and a physical separator are supplied, the
owner can scan the **actual 32,280 global grade-two defect origins** without
constructing a dense defect matrix.  This is implementation/mechanical work;
do not invent new mathematics or claim a grade-two terminal.

The mathematical authorities, which must be read completely before editing,
are:

- `sol/proof_r07_grade2_dual_scalar_defect_compiler_v533.md`;
- `sol/proof_r07_grade2_joined_scalar_violation_receipts_v534.md`;
- `sol/sol_reply_846_audit_r07_grade2_dual_scalar_compiler_v533.md`;
- `sol/sol_reply_847_reaudit_r07_joined_scalar_receipts_v534.md`.

Reuse the authenticated-parent and source-relation machinery already present
in the accepted v8 pair rather than building a second Task554 universe:

- `search/d972_r07_targeted_grade2_owner_generated_join_v8.py`;
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v8.py`.

For Task712 table format and direction, also read:

- `search/d972_r07_grade2_forward_adjoint_maps_v3.py`;
- `search/check_d972_r07_grade2_forward_adjoint_maps_v4.py`;
- `sol/sol_reply_719_audit_r07_task712_grade2_maps_v1.md` and the later
  accepted Task712/731 repair papers referenced by the v533 audit.

An already downloaded, repository-external copy of the accepted Task712
artifact is available only for bounded parsing/authentication tests at:

`C:\Users\81905\AppData\Local\Temp\shadow-atelier-task712-9915928157`

It is run/attempt `33814194630/1`, artifact id `9915928157`, archive digest
`sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858`.
Do not copy it into the repository and do not make the local path a default or
an authority encoded in source.

## Authorized output files only

Create exactly:

1. `search/d972_r07_targeted_grade2_owner_generated_join_v9.py`
2. `search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py`
3. `sol/luna_reply_850_r07_grade2_scalar_receipt_compiler_v1.md`

Do not edit v8 or any other file.  Do not use git, GitHub credentials, GHA,
`codex exec`, or es7ops.  Temporary generated data belongs outside the repo.

## Required production implementation

Start from the v8 pair and make the smallest versioned v9 delta.  Preserve all
v8 authentication gates and existing honest stops.  Add the following real
callable path; it must not exist only in selftest code.

### 1. Strict object typing

Implement disjoint, schema-checked records/classes for

```text
RawDual -> Violation -> RawMaterialization -> PhysicalPivot
```

and retain `DualPivot` as a separate normalized reducer referring to one
`RawDual`.  A pairing or actor-child record must name the raw descriptor, not
a normalized pivot id.  Bind separator generation `n`, lambda digest,
character, nonreversed actor word, root `B_alpha^*` table, every adjoint table
identity, packed raw-q receipt, and adjoint-parent chain exactly as v534 §1.

### 2. Actual Task712 map-artifact reader

Implement a launch-supplied Task712 parent reader that authenticates the
manifest and every used JSONL table by basename, byte length, SHA-256, schema,
source/destination widths, character/actor identity, and direction.  Forward
entries are source-to-destination; adjoints are independently derived by
coordinate transposition.  Fix actor order `(1,-1,2,-2)` and nonreversed right
extension.  Do not import a producer helper in the checker.

The bounded suite must optionally parse the repository-external accepted
artifact above when explicitly passed, but ordinary selftest must remain
self-contained and fast.  No embedded result-dependent digest may turn an
unlisted file into an accepted parent.

### 3. One chronological P1-cache pass for five vectors

For one accepted `RawDual q`, first form `q` and its four raw adjoint children.
Then scan the authenticated 8,059-row P1 cache **once, sequentially**, extract
the chosen 36,288-trit character slice, and compute all five dot products.
The live path must retain only the five 8,059-value arrays (or their packed
form) plus bounded scratch; it must not construct `32280 x 36288`, reopen the
cache per origin, or keep all decoded P1 rows.  Seal cache EOF, exact row count,
rolling hash, and all five value-vector digests.

### 4. Exact global SeedRed/ActRed scalar scan

Use the complete authenticated Task554/v531 relation streams already rebuilt
by v8.  Implement v533 (2.1)–(2.3) coefficient-for-coefficient, including all
old and all target-new blocks and the required minus sign.  The only accepted
order is:

```text
44 seeds, then i=0..8058 and t=(1,-1,2,-2)
```

so EOF is exactly `44 + 4*8059 = 32280`, never 8,232.  Return the first nonzero
`Violation`, or a zero scalar-EOF receipt only after cache EOF, relation-stream
EOF, and all 32,280 values.  A resource cap is `UNKNOWN_RESOURCE`, never
NONMEMBER.

### 5. Joined receipt interfaces

On a violation, expose the actual production call boundary for the v534
`RawMaterialization` receipt: exact origin, complete canonical coefficient
stream, P1 DAG roots, 96,776-coordinate lower-zero gate, character projector,
nonreversed forward-T word, forward-B table, raw source/acted/physical row
digests, and both equal nonzero pairings.  Then expose a separate current-S
insertion boundary returning `PhysicalPivot` with generation/head/rank before
and after, ordered reductions, actual remainder/lead, scale, normalized row,
and scaled-pairing check.

If the current v8 physical row generator is still honestly absent, do **not**
fabricate it.  Make the scalar scan live and make materialization/insertion a
strict typed callback boundary that accepts only a separately authenticated
physical provider; without one it must stop at a named `NOT_READY`, never at a
fake fixture terminal.  State that boundary exactly in the reply.

### 6. Independent checker

The checker must not import either v9 or v8 producer code.  Independently
reconstruct raw q and its four children, make its own one-pass five-vector
calculation, rebuild all global coefficient streams, replay all 32,280 scalar
records or the first violation, and check the joined receipt layers that are
present.  Reject normalized-dual substitution, separator-generation mismatch,
parent/table-direction mismatch, reversed actor word, omitted new block,
wrong sign, 8,232 EOF, truncated cache/relation stream, broken digest join,
dependent physical remainder, and unscaled/scaled pairing confusion.

## Bounded tests and performance guard

Run only bounded local tests.  They must reach the same production callables,
using dependency injection only for tiny rows/tables/Task554 streams.  Counters
must be incremented in the production methods themselves, not assigned after
return.  Include decisive mutations for every error class listed above.

Also include a bounded performance assertion/receipt showing one P1 cache pass
for five covectors and no per-origin cache reopen.  Do not add broad SELFTEST
work, repeated durable-file hashing, dense copies, or audits unrelated to this
delta.  Prefer iterators/memory maps and bounded reusable buffers.

Run:

```powershell
python -B -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v9.py search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v9.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py --selftest
```

If you add an explicit option for the accepted Task712 root, run only its
manifest/table authentication smoke test, not a full grade-two computation.

## Claim boundary and reply

The reply must give exact commands, exits, relevant counters, actual remaining
NOT_READY boundary, bytes/LF/CR/BOM/SHA-256 for all outputs, and an honest
performance account.  Unless actual authenticated production parents were
fully consumed and independently replayed, keep:

```text
cross_checked=false
verified=false
GRADE2_MEMBER=NOT_DECIDED
GRADE2_NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
```

