# R07 P1 physical connection: available source bundle and executable resume normal form (v532)

Author: root Sol / 2026-09-04

Status: finite release repair of the implementation boundary exposed by Luna
Task833.  The mathematics is v530/v485/v487/v492.  This note proves that the
reported missing source bundle is not a mathematical or archival blocker and
specifies the smallest genuine producer path.  It does not run P1 or the
connection pass and proves no grade-two terminal, A0, lift, fake, or Ihara.
`verified=false`.

## 1. Exact diagnosis of Task833

Task833 correctly refused to invent physical rows, but its v1 executable is
only a transducer skeleton.  Its production `build` ends unconditionally in

```text
UNKNOWN_RESOURCE:authenticated_parent_arithmetic_bundle_required
```

and `PhysicalSource.pair` ends unconditionally in

```text
UNKNOWN_RESOURCE:precision_one_source_not_attached.
```

Moreover the optional checkpoint is only validated; its prefix is not opened
as continuation state.  Thus `P1_PHYSICAL_CONNECTION_V1_BLOCKED` is a true
description of that executable, not evidence that the required data or map is
unknown.

## 2. The complete immutable bundle is still available

The canonical P1-v8 workflow already registers the exact five Task554 roots,
the independent semantic-checker artifact, all source executables and the word
file needed by the connection pass.  A direct GitHub artifact query on
2026-09-04 returned `expired=false` for every entry below:

| role | run | artifact id | archive bytes | expiry |
|---|---:|---:|---:|---|
| prepare | 33677346616 | 9865061266 | 204,360,988 | 2026-12-01 |
| block 0 | 33677346616 | 9865238399 | 81,729,645 | 2026-12-01 |
| block 1 | 33677346616 | 9865242284 | 82,259,824 | 2026-12-01 |
| block 2 | 33677346616 | 9865193269 | 82,200,189 | 2026-12-01 |
| block 3 | 33677346616 | 9865239848 | 82,266,526 | 2026-12-01 |
| semantic checker | 33819301663 | 9918207444 | 24,694 | 2026-12-02 |
| homogeneous T/B maps | 33814194630 | 9915928157 | 22,404,961 | 2026-10-03 |

The first five archive digests are respectively the literal values pinned at
lines 102--120 of the P1-v8 workflow.  Their combined archive size is
532,817,172 bytes; this is an ordinary one-time GHA download, not a resident
dense matrix.  The accepted source modules are also tracked and hash-pinned:

```text
grade1-v4, grade2-prebuild-v1, P1-semantic-v5,
semantic-checker-v5, structural-v1, floor-v1, a0_paper_words_v1.json.
```

Reproduction command for the live-envelope assertion:

```text
gh api repos/tochiazuma0510-alt/shadow-atelier/actions/artifacts/<id>
```

checking `id,name,size_in_bytes,digest,expired,workflow_run.id` against the
frozen P1-v8 constants.  Therefore the only still-missing new input is the
final P1-v8 candidate produced by the pending resumable P1 run.

## 3. Direct owner construction of every pair

After authenticating the final P1 manifest/cache/instruction stream and the
same Task554/semantic bundle, construct the already-defined read-only
`LazyP1` view.  Its chronological row formula is explicit.

For an old row `i=O_a+p`, read the packed old lower basis and lifted grade-one
basis.  Put the old lower row into the `a`-character degree-zero slice, put
the lifted row into all four degree-one slices as recorded, and retain the
last eight lower coordinates as auxiliary data.  For a new row `i=H_a+p`,
put its packed block row into the `a`-character degree-one slice, with zero
degree-zero and auxiliary parts.  This is precisely P1-v9 `LazyP1.row(i)` and
returns the authenticated 96,776-trit precision-one row.

Read row `i` of the final P1 cache at offset `36,288*i`, authenticate it
against instruction `i`, and unpack it as the 145,152-trit degree-two row.
Then call the fixed complete filtered function, not the homogeneous map:

```text
(d0,d1,aux)       = split_precision1(LazyP1.row(i))
d2                = unpack(P1_cache[i]).reshape(4,36288)
(p0,p1,p2,paux)   = aggregate_precision2(context,d0,d1,d2,aux)
ell_i             = pack(concat(p0,p1,paux))  # 8,065 bytes
g_i               = pack(p2)                  # 12,096 bytes.
```

The context is built once from the pinned word file.  This is the literal
implementation of v530 (1.1).  The P1 final manifest's normalized source
ancestry must equal the newly authenticated Task554/semantic identities;
runner paths and inodes are not mathematical identities.

### Proposition 3.1

The preceding construction has no missing preimage or selector call.  For
every `i` its output is exactly the owner-produced pair used by the v492
connection recurrence.

**Proof.** `LazyP1.row(i)` is the same fixed direct-sum embedding used when
P1-v9 computed and hashed the precision-one component of instruction `i`.
The cache supplies the distinct degree-two component of that instruction.
V530 proves that the registered six-occurrence filtered evaluation of this
ordered pair splits as `(ell_i,g_i)`.  All operations above are forward
reads, fixed embeddings, substitutions, translations and additions.  No
physical row is supplied by a caller and no inverse is taken. QED.

## 4. Genuine continuation state

A connection checkpoint must commit five append-only streams:

```text
coefficient.bin, lower.bin, top.bin, instructions.jsonl, checkpoint.json.
```

For a resumed cursor `c`, authenticate the immutable P1/source identity and
the exact committed byte lengths and prefix digests.  Truncate only bytes
after those committed offsets.  In one chronological scan of the `c`
instructions, reconstruct

```text
lead -> pivot id,
pivot id -> coefficient/lower/top offsets,
rank, dependent count, rolling instruction head.
```

Every packed pivot row remains in its file and is read by offset; the scan
must not decode or retain all pivot rows.  Rehashing the five committed
prefixes once on resume is necessary authentication.  Rescanning them once
per later offer is forbidden.  Continue source evaluation at row `c`.

This gives byte-for-byte the same recurrence as an uninterrupted run because
the reconstructed table contains exactly the normalized earlier pivots used
by v492; future reductions depend on no discarded transient state.

## 5. The packed kernel must be the fast kernel

Task833-v1's current `axpy` fully unpacks both rows into Python objects, loops
over every trit in Python, and repacks them for every pivot reduction.  That
is a correct bounded fixture kernel but is not an acceptable production
kernel.

For packed bytes `u,v in {0,...,80}` and `s in {1,2}`, precompute

```text
A[s,u,v] = pack4(unpack4(u)-s*unpack4(v) mod 3).
```

There are only `2*81*81=13,122` entries.  Production AXPY applies this table
to `uint8` mmap slices by one vectorized indexed operation, independently to
the coefficient, lower and top accumulators.  A second 81-entry table gives
the first nonzero trit within a nonzero packed byte.  The final coefficient
padding trit is checked after every update.

This is exactly coordinatewise F3 subtraction, so it changes performance but
not the recurrence.  A bounded local measurement of the already-pinned
complete `aggregate_precision2` on twenty nonzero synthetic rows was
0.425 seconds total (`0.0213 s/row`, about 171 seconds for 8,059 rows on that
machine).  This is only a sizing measurement, not a GHA runtime prediction;
it shows that the unavoidable occurrence map itself is not the reported
bundle blocker.  The actual connection time will be governed by the number
of pivot reductions and must be measured with the vectorized packed kernel.

## 6. Independent replay and release order

The checker independently reconstructs the same Task554 precision-one rows,
P1 instruction/cache semantics and complete filtered aggregation; it may
share the immutable artifacts but imports neither connection producer nor its
helpers.  It replays every v492 reduction and compares all three packed
stores.  The Task712 T/B artifact checks the pure-degree restriction only.

The shortest valid release order is therefore:

1. finish and retain the resumable P1-v8 candidate;
2. repair Task833 with Sections 2--5 and run its bounded audit;
3. dispatch the connection producer on GHA, resuming from its own prefix if
   capped;
4. independently replay to connection EOF; and
5. join that fixed connection family with v531's 32,280-defect source.

```text
MISSING MATHEMATICAL MAP:                 NO
TASK554/SEMANTIC/TB ARTIFACTS AVAILABLE: YES (LIVE QUERY 2026-09-04)
TASK833-V1 ACTUAL SOURCE ADAPTER:         BLOCKED SKELETON
TASK833-V1 TRUE PREFIX CONTINUATION:      NOT IMPLEMENTED
PRODUCTION PACKED KERNEL:                REPAIR REQUIRED
P1 FINAL CANDIDATE:                      PENDING GHA
ACTUAL CONNECTION/CROSS-CHECK:           NOT RUN
GRADE2/A0/LIFT/FAKE/IHARA:               NOT DECLARED
verified=false
```

`R07_P1_PHYSICAL_CONNECTION_BUNDLE_AND_RESUME_V532_CANDIDATE`
