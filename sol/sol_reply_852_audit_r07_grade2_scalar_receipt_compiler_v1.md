# Sol 852 -- hostile audit of the v533/v534 scalar receipt compiler v1

## Ruling

`VERDICT=FAIL`

`IMPLEMENTATION_ACCEPTED=no`

The bounded kernels have the right local minus sign, actor loop order, and
arithmetic count `44 + 4*8059 = 32280`, and the real Task712 artifact can be
parsed by both smoke commands.  The commissioned implementation is
nevertheless not present on a production path.  The v9 files append a
fixture-only scalar island to an otherwise unchanged v8 executable: neither
producer `--run` nor checker `--check` calls it, and no live callable joins an
authenticated separator, Task712 maps, the P1 cache, and all five Task554
bodies.

This is a result-affecting failure, not a request for cosmetic hardening.  A
zero `ScalarEOF`, violation, materialization, or pivot emitted through the
current interfaces is not authenticated evidence for v533/v534.

## F852-1 -- blocker: the scalar route is unreachable from production

The producer is byte-for-byte the v8 source through line 2874, and the checker
is byte-for-byte the v8 checker through line 2005.  The new scalar code is
appended after those prefixes.

The live launch remains schema
`d972.r07.targeted-grade2-owner-generated-join.v7`.  `validate_launch` accepts
exactly the old `rho2_parent`, `p1_parent`, `task554_parent`, and `caps` fields;
there is no Task712 parent, scalar request, separator/RawDual input, or
physical-provider descriptor.  Producer `main --run` still executes only

```text
validate_launch -> run_core
```

and `run_core` reads node 0 before stopping at the old
`NOT_READY:implementation.physical_lift.occurrence_aggregation`.  It never
calls `read_task712_tables`, `one_pass_five_values`,
`scan_defect_pairings`, or either joined boundary.  The only callers of the
new scalar kernels are `scalar_selftest`; the map reader is reachable only by
the unrelated `--task712-smoke` branch.

The independent checker has the same defect.  Its `--check` branch recognizes
only old top-level `MEMBER` and `NONMEMBER` results and otherwise raises
`result_terminal`.  It never dispatches a `RawDual`, `ScalarEOF`, `Violation`,
`RawMaterialization`, or `PhysicalPivot` receipt to the appended scalar
checker.  Thus neither the old launch/result schema nor the CLI can carry the
new receipt without silently following the old path.

This finding alone is dispositive.

## F852-2 -- blocker: no live q/children/P1-cache compiler exists

There is no callable which performs

```text
lambda --B_a^*--> q[a,w] --T_t^*--> four raw right children
```

from authenticated objects.  `validate_raw_dual` receives a caller-authored
dictionary but no raw-q bytes; it does not reconstruct the root or parent
chain.  `one_pass_five_values` then receives five arbitrary covector arrays
and an iterable of already-decoded arbitrary rows.  The scalar selftest uses

```text
children = [q.copy() for _ in range(5)]
row width = 4 trits
```

rather than Task712 actors or a 145,152-trit P1 row.

Consequently the callable does not open the authenticated cache, read exactly
36,288 packed bytes per global row, authenticate/cache-hash those 8,059 rows,
extract the selected 36,288-trit character slice, or check file trailing EOF.
Its only width gate is equality with the caller's covector width.  Truncation
raises ordinary `RuntimeError("p1_cache_truncated")`, not
`UNKNOWN_RESOURCE`.

The isolated array kernel does retain exactly five `uint8[8059]` arrays
(`40,295` bytes) plus the current row/covectors, and it constructs no dense
defect matrix.  That positive fact is real but does not establish the required
live cache path.

## F852-3 -- blocker: v531 coefficients and authenticated EOF are absent

`scan_defect_pairings` accepts a caller-supplied `relations` dictionary.  No
producer function derives it from the authenticated Task554 prepare body and
all four new-block bodies.  In particular, there is no implementation of the
three v531 cases:

1. every seed's four shifted old reductions plus, for each new block, the sum
   of all four corresponding `origin_reductions`;
2. every old pivot/actor's shifted old transition plus the corresponding
   origin reduction in each of all four new blocks; and
3. every new pivot/actor's shifted new transition.

Nor is there a live derivation of the 44 direct seed values
`<q,z_s^a>`.  The selftests synthesize identity relations from the already
computed value vectors, so they cannot detect an omitted old/new block or a
wrong Task554 index.

Within that synthetic input, `_pair` correctly computes
`direct - sum(c*v[k])`, and the loops correctly use actor order
`(1,-1,2,-2)` and reach 32,280 records.  But `relations["sha256"]` is never
recomputed or tied to Task554.  The producer has no scalar HEAD, and a zero
receipt is returned even when `cache_receipt["cache_eof"]` is false; the false
bit is merely copied into the alleged terminal.  A short relation roster is a
generic rejection, not `UNKNOWN_RESOURCE`.  Therefore the actual v533
(2.1)--(2.3) stream and its EOF are not implemented.

There is also a producer/checker ABI mismatch: producer selftest relations
have no `actor_order`, while checker relations require it as an exact key.
The two scalar selftests never consume each other's receipt.

## F852-4 -- blocker: the five receipt kinds are not joined

Only `RawDual` has an exact-key producer validator, and only `Violation` is
created by the generic `_sealed` helper.  There is no implemented/sealed
`DualPivot` record referring to a `RawDual`.  The pre-existing
`PackedEchelon` ancestry dictionary is not that v534 receipt.

Even the `RawDual` check is only syntactic.  It does not validate the B-table
identity, actor identities along the word, word-node topology, predecessor
digest, nonnegative/expected packed offset and length, or correspondence of a
36,288-trit raw q to its digest.  Since q and its four children are supplied
separately to the scan, the code cannot decide whether pairings came from the
raw word-bearing child or from a normalized pivot.

The later boundaries are not strict:

- `materialize_violation` checks only the schema string and trusts any
  provider return without validating a `RawMaterialization` seal or fields;
- `insert_physical` does not validate its input and trusts any provider return
  without validating a `PhysicalPivot` seal, generation, reduction, rank, or
  pairing; and
- a producer-generated `Violation` contains no `separator_generation`, while
  checker `check_joined_layers` compares
  `PhysicalPivot.S_generation_before` with
  `violation.get("separator_generation")`.  Its passing fixture manually adds
  that field to a fake violation instead of resolving the generation through
  the joined `raw_dual_sha256`.

The checker does not repair the join.  For a zero EOF it does not compare the
receipt's `raw_dual_sha256` with the supplied RawDual and does not bind a cache
manifest or relation digest.  For a violation it does not verify the stored
word-node or scalar-prefix digest.  `check_joined_layers` compares selected
metadata fields but does not rebuild the 96,776-coordinate lower-zero row,
projector, forward word, forward B image, physical reduction, or either dot
product.  Its `lambda_row` argument is only tested with `callable` and is
never invoked.  A `PhysicalPivot` need not even carry a seal.

Thus `RawDual -> Violation -> RawMaterialization -> PhysicalPivot`, with a
separate `DualPivot`, is not machine-established.

## F852-5 -- blocker: Task712 parsing is dialect-compatible but unauthenticated

Both optional smokes successfully read the accepted external v4 directory and
derive adjoints by transposing forward triples.  That establishes compatibility
with the current JSONL bytes and the forward source-to-destination convention.
It does not authenticate the parent required by Task850.

Both readers accept a naked directory.  The manifest is required to be
canonical JSON, but no launch receipt binds its basename, bytes, SHA-256,
schema/marker/terminal, accepted checker receipt, or complete roster.  File
hashes are only compared with receipts supplied by that same untrusted
manifest.  In addition, the readers do not fix the expected widths

```text
T: 36288 -> 36288
B: 36288 -> 48384
```

or bind filename slot `t0,t1,t2,t3` respectively to actor
`1,-1,2,-2`.  Several receipt fields (`encoding`, `eof`, body receipt values,
map kind) are present but not semantically checked, and canonical JSONL lines
and final-LF/trailing-byte rules are not enforced.  The checker version is
weaker still: it does not require an exact receipt key set.

The independently derived transpose is the correct direction and is a
positive component.  It is not joined to a RawDual or used by the scalar
scan.

## F852-6 -- checker independence, mutations, and counters

The checker imports no producer/v8/v9 helper; that narrow independence claim
passes.  It nevertheless consumes caller-supplied covectors, decoded rows,
relations, and a cache-manifest string.  It does not independently derive q
and four children, scan the real P1 cache, or reconstruct the global v531
streams from Task554.

The reported counters are numerically reproducible, but their scope is only
the synthetic selftest:

```text
producer scalar_records = 32280 full-zero records + 1 first-seed violation
                        = 32281

checker scalar_records  = 3 complete synthetic EOF replays * 32280
                        = 96840

checker p1_rows         = 8059 full synthetic rows + 1 truncation row
                        = 8060
```

`receipt_checks=6` is also exact: the base replay plus the `direction`,
`omitted_new`, `wrong_sign`, `8232`, and broken-digest attempts get past the
RawDual check.  The other RawDual mutations fail before that increment.

Those labels overstate what is tested.  `direction` merely adds an unexpected
key to the synthetic relation dictionary and never reaches the Task712
reader; `wrong_sign` changes actor order rather than the arithmetic sign;
`omitted_new` removes a whole actor-origin row rather than one all-new v531
coefficient block; generation and reversed-word mutations invalidate a stale
RawDual seal before any generation/word join; and the `8232` mutation also
keeps a stale receipt seal.  The materialization/pivot objects are hand-made
checker fixtures, not provider outputs.  None of these mutations is reachable
through production `--check`.

Finally, `cache_reopens_per_origin=0` is a literal returned by the selftest,
not a counter incremented by a production cache reader.  The selftest's row
generator opens no file, so this performance assertion is vacuous.

## F852-7 -- resource audit

No new dense `32280 x 36288` matrix and no per-origin cache reopening occurs
inside the isolated scalar kernels.  Sparse relations remain sparse.  These
are positive local properties.

There are two result/runtime-relevant issues for the required live repair.
Producer Task712 parsing hashes each used table through `file_sha` and then
reopens and reads the complete table again with `read_bytes`.  More
importantly, the existing checker `p1_parent` already scans and hashes the
entire P1 cache; a later disconnected `checker_five_values` pass would scan it
a second time.  The repaired checker must accumulate the five scalar value
arrays during its existing authenticated cache pass rather than add a second
durable scan.

## Exact smallest repair

Make a fresh versioned producer/checker delta; do not change the mathematics
or weaken the physical-provider stop.

1. Extend the launch and result schemas with an authenticated Task712 parent,
   scalar request/RawDual-separator input, and explicit scalar result kind.
   Route producer `--run` through a real scalar owner and route checker
   `--check` through its independent scalar replay.  The old `run_core` may
   remain as a separate old-mode branch, but it cannot be the scalar branch.
2. In that owner, reconstruct the sealed root/parent RawDual and its four raw
   right children from the authenticated forward tables and independently
   derived transposes.  In one chronological read of the real P1 cache,
   authenticate each 36,288-byte packed row, extract the selected character
   slice, and fill only the five value arrays.  Treat short cache,
   instruction, or relation streams as `UNKNOWN_RESOURCE`.
3. Derive the canonical SeedRed/ActRed streams coefficient-for-coefficient
   from the authenticated prepare plus all four Task554 block bodies using the
   three v531 cases, and derive the 44 direct seed pairings from the
   authenticated compact-relator evaluation.  Recompute and bind the stream
   digest; require cache and coefficient EOF before sealing `ScalarEOF`.
4. Add exact validators/seals for all five disjoint records.  Join generation
   through the referenced RawDual, validate every provider result before
   return, and independently replay materialization/pivot contents.  Retain
   `NOT_READY:authenticated_physical_provider` and
   `NOT_READY:authenticated_current_S_provider` until those providers really
   exist.
5. Re-seal mutations after changing the field under test and send them through
   the same live owner/checker validators.  Exercise an inner old/new
   coefficient-block omission, the actual arithmetic sign, actual Task712
   direction/actor-slot metadata, raw-versus-normalized child selection, and
   the real EOF/generation joins.

This is the minimum functional repair.  Changing counter labels, adding more
fixture assertions, or merely calling the appended functions with synthetic
arrays would not close the failure.

## Bounded commands and observed results

Only the commissioned commands were run; bytecode cache was redirected to
`%TEMP%`.

```text
python -B -m py_compile <producer-v9> <checker-v9>
  exit 0

python -B search/d972_r07_targeted_grade2_owner_generated_join_v9.py --selftest
  exit 0
  scalar counters: passes=1, rows=8059, records=32281
  five_value_bytes=40295, materialization=NOT_READY

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py --selftest
  exit 0
  scalar counters: passes=2, rows=8060, records=96840, receipt_checks=6
  reported rejection labels=11

producer and checker --task712-smoke <accepted external v4 root>
  both exit 0
  used_tables=5
  manifest_sha256=48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47
```

The source receipts also reproduce Luna's report:

| file | bytes | LF | CR | BOM | SHA-256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_targeted_grade2_owner_generated_join_v9.py` | 151188 | 3107 | 0 | no | `ca3f81f3052fb60947e6a2975b7b8e028e099a609fb6a8fe506dd0acaa8633dc` |
| `search/check_d972_r07_targeted_grade2_owner_generated_join_v9.py` | 114748 | 2292 | 0 | no | `6e53d2947231f26183c4a97906fccee067d3d034d06d97a0b968ec5db2b209cd` |

Green bounded tests do not override F852-1 through F852-6.

## Claim boundary

```text
ACTUAL_GRADE2_SCALAR_RUN=false
cross_checked=false
verified=false
GRADE2_MEMBER=false (NOT_DECIDED)
GRADE2_NONMEMBER=false (NOT_DECIDED)
A0=false (NOT_DECLARED)
COMMON=false (NOT_DECLARED)
COFINAL_LIFT=false (NOT_DECLARED)
FAKE=false (NOT_DECLARED)
IHARA=false (NOT_DECLARED)
```

`R07_GRADE2_SCALAR_RECEIPT_COMPILER_V1_AUDIT_FAIL`
