# Luna Task 833: actual P1 physical connection pass v1

Author: Sol / 2026-09-04

## 1. Objective and role

You are Luna, implementation support.  Implement the finite construction in
`sol/proof_r07_actual_p1_physical_connection_adapter_v530.md` together with
v485, v487, v492 and v496.  The output is one resumable producer and one
nonimporting checker for the 8,059 ordered pairs `(ell_i,g_i)` and their exact
lower-first connection transducer.

This is not a redesign of P1, A0, the 32,280 defect closure, CEGAR, A4, or the
all-depth theorem.  Do not run a production computation locally or dispatch
GHA.  Root alone will commit, push and dispatch after a narrow audit.

## 2. Authorized files

Write only:

1. `search/d972_r07_canonical_p1_physical_connection_v1.py`;
2. `search/check_d972_r07_canonical_p1_physical_connection_v1.py`;
3. `.github/workflows/d972-r07-canonical-p1-physical-connection-v1.yml`;
4. `sol/luna_reply_833_r07_actual_p1_physical_connection_v1.md`.

Do not modify any existing producer/checker/workflow/proof/ledger.  Temporary
fixtures belong outside the repository.  Python execution is serial and
bounded.

## 3. Immutable inputs and exact mathematical map

The producer consumes only a final P1 candidate with

```text
schema=d972.r07.canonical-p1-dag-degree2-lift.v8
status=CANONICAL_P1_DAG_DEGREE2_LIFT_CANDIDATE
rows=8059
row_trits=145152
row_bytes=36288
```

and its exact `degree2.cache.bin`, `instructions.jsonl`, `manifest.json`; the
checkpoint schema/status must be rejected.  Bind the eventual GHA
run/attempt/head, artifact id/name/archive bytes/digest in a canonical launch
manifest rather than guessing them from a directory name.

Also consume the exact five Task554 parent artifacts and the already accepted
semantic producer/checker receipts used by P1 v8.  Reuse their frozen
run/attempt/head, ranks, source hashes and coordinate orders; do not relabel a
body hash as an artifact receipt.  Authenticate the arithmetic source pins
used by P1 v8, including the pinned Task565 prebuild arithmetic, floor and
word data.  The later root wrapper may fill only the new P1 artifact envelope;
all historical parents stay immutable.

For each chronological node, reconstruct the complete source row exactly as
v530:

```text
(d0,d1,aux) from the independent Task554 precision-one row,
d2            from the P1 v8 cache row, reshaped (4,36288),
(p0,p1,p2,paux)=the exact registered aggregate_precision2,
ell=concat(p0,p1,paux)  # 32260 trits
g=p2                    # 48384 trits.
```

The producer may pin and load the audited Task565 arithmetic source already
pinned by P1 v8, but it must call the complete filtered aggregation.  It may
not replace it by the homogeneous Task712 `B_a` maps, because lower grades
contribute to `g`.  Build the group/context/prefix/Walsh tables once per run,
not once per offer.  No caller-supplied `ell`, `g`, `physical`, raw connection
row or inverse physical-to-source path is accepted.

## 4. Exact v492 transducer and bounded storage

Implement the synchronized recurrence of v492 in offer order.  Reduce
`ell_i` against normalized lower pivots while applying the identical ordered
coefficients and normalization to:

```text
e_i in F3^8059, ell_i in F3^32260, g_i in F3^48384.
```

For a lower pivot store normalized `(u,L,G)`.  For a dependent offer store
unscaled `(k,0,c)` with `c=g(k)`, including a zero `c`.  Every instruction
records the raw `(ell_i,g_i)` hashes, reductions, scale/lead or exact zero,
all store offsets/lengths/hashes, counts, lift-row identity and rolling
predecessor.  Pivot ids are insertion ids, not leads or offer ids.

Use the v487 base-three encoding and reject bytes above 80.  The unused fourth
trit in every 2,015-byte coefficient row is zero.  Stores are append-only and
file-backed:

```text
coefficient: 2015*8059 bytes exactly,
top:         12096*8059 bytes exactly,
lower:       8065*rank bytes,
total raw ceiling <=178716384 bytes.
```

Do not retain a decoded all-row source array, dense lower matrix, Python
coefficient forest, all connection rows, 32,280 defects, physical span, or
separator.  One current source row, `(ell,g)`, packed accumulators, mapped
pivot stores, lead table and small offsets are sufficient.  Avoid whole-file
copying when a stable read-only mmap/stream suffices.

## 5. Checkpoint/resume and workflow

Use the proven Task827 ordering discipline without importing its executable:
finish an offer, flush/fsync the coefficient/lower/top/instruction streams,
then atomically install a canonical HEAD at least every 128 offers.  The HEAD
binds immutable input/launch identities, generation/previous HEAD, next offer,
rank/dependent counts, exact committed lengths and prefix hashes, instruction
offset/head, and Linux wall/RSS counters.

On resume, authenticate all immutable inputs and the complete committed
prefix once, truncate orphan suffix bytes in the temporary work copy, and
continue at `next_offer`.  Do not rescan the prefix once per new offer.  A
wall/RSS/interruption/partial-offer stop emits only
`UNCHECKED_CONNECTION_PREFIX`; it uploads the exact resumable prefix with
90-day retention and cannot be MEMBER/NONMEMBER or a connection candidate.

Only exact EOF with 8,059 records may emit

```text
schema=d972.r07.canonical-p1-physical-connection.v1
status=CANONICAL_P1_PHYSICAL_CONNECTION_CANDIDATE
```

The workflow is manually dispatchable with exact P1 artifact envelope inputs
and optional exact resume artifact envelope inputs.  Give producer and
checker independent bounded steps, frequent progress (`cursor/rank/dependent`,
elapsed, RSS, rolling rate), an internal resource stop early enough for
artifact upload, and a job envelope no larger than necessary for the measured
P1 scale.  Never delete a checkpoint before upload.  A final candidate is
uploaded separately from an unchecked prefix.

## 6. Nonimporting checker

The checker imports neither producer nor producer helpers.  It may share the
immutable source artifacts.  Implement independent minimal permutation,
Walsh, truncated-polynomial, affine-prefix, occurrence aggregation, packing,
P1-row reconstruction and lower-first replay routines.

For all 8,059 offers it must independently reconstruct `d0,d1,d2,aux`, compare
the P1 lift instruction semantics rather than only row hashes, recompute
`ell_i,g_i`, replay every reduction/scale and compare every packed output and
instruction record.  Check EOF, counts, exact padding, distinct triangular
dependent offer coordinates, and `dependent=8059-rank`.  Independently check
that the pure-degree restriction agrees with the accepted Task712 aggregation
tables; bind that actual artifact envelope and checker marker in the launch.

The checker never declares grade-two MEMBER/NONMEMBER.  A missing Task712
artifact, incomplete P1/cache prefix, resource stop, unscanned offer or
unreplayed coefficient is UNKNOWN/NOT_READY, never a negative theorem.

## 7. Bounded fixtures and performance gates

Fixtures must use the production validators/recurrences on a small synthetic
instance and cover:

1. uninterrupted versus stop/resume byte-for-byte identity;
2. nonzero `d0 -> p1` and `d0,d1 -> p2` prefix terms;
3. a negative exponent `1+2u+u^2`;
4. occurrence cancellation, lower-dependent/nonzero-top, scale two and
   lower-dependent/zero-top cases;
5. exact P1-v8 acceptance and checkpoint-v8 rejection;
6. mutation of every checkpoint store, cursor/count/hash/input ancestry and
   one orphan suffix rollback;
7. rejection of caller-supplied physical values;
8. checker rejection of one altered source lift, physical coordinate,
   reduction coefficient, normalization, padding trit and early EOF.

Run only `py_compile` and serial bounded selftests.  Report timings, peak RSS,
file sizes/hashes and a static scan showing one chronological P1 pass, one
checker pass, no per-offer prefix rehash, no dense all-row allocation and no
duplicate whole-input copy.  Do not add generic framework code or unrelated
audit conveniences.

## 8. Honest reply boundary

End the reply with exactly one of:

```text
P1_PHYSICAL_CONNECTION_V1_IMPLEMENTED_AUDIT_REQUIRED
P1_PHYSICAL_CONNECTION_V1_BLOCKED
```

Even on implementation success:

```text
ACTUAL_8059_CONNECTION=NOT_RUN
CONNECTION_CROSS_CHECKED=false
GRADE2_MEMBER/NONMEMBER=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
```
