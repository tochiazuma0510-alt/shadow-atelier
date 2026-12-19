# Sol(max) Task668: adversarial audit of Task666 prepare ingest

## Verdict

`verified=false`

The candidate is not yet safe to hand to an independent checker.  Its fixed
HEAD/body hash gate and its actual-byte streaming loop are useful, but it did
not translate the required Task554 validator.  Several load-bearing wire
invariants are consequently accepted only because the current body hash is
known, and none of the required mutations traverses the production ingest.

No code, artifact, proof, workflow, GHA state, or git state was changed.  I
did not rerun the 200 MB ingest or any mathematics.  The v220 counters remain
first rung `1/6` and A0 actual `0/1`.

Audited files:

| path | bytes | LF lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_grade2_specific_owner_prejoin_v1.py` | 7,640 | 82 | `8dc95584e4d895f58a0d654cb7cb48882640641cc7cfbc4965b3a5efa968de37` |
| `sol/luna_reply_666_r07_grade2_prepare_producer_ingest.md` | 970 | 20 | `9e58609b52f1f69cb9f03a9d9acc56501076e11a5077c9eaebcc55e938438f02` |

## What is sound

- Lines 42--48 require a canonical exact `prepare.HEAD`, null parent, the
  fixed body digest
  `1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865`,
  a byte-equal SHA-256 body, canonical JSON, the v3 state schema, prepare
  phase, and `fixture=false`.  That body hash is a legitimate immutable raw
  source pin; the defect is treating it as a substitute for semantic replay.
- Lines 37--41 and 53--65 enforce the current roster set, case-fold
  uniqueness, ordinary symlink/regular-file checks, unique receipt names,
  basename confinement, serial 1 MiB reads, byte range `0..80`, EOF byte
  count, and SHA-256.  The thirteen actual blob counts sum to 188,958,668
  bytes and blob contents are not accumulated.
- Exact ranks, attempts, FIFO flags, actor-order list and broad outer
  cardinalities are checked at lines 67--75.  The default CLI remains
  fail-closed with exit 2, and the source imports/executes neither the old
  owner nor a checker.

These passing facts do not close the following finite blockers.

## F668-1: the canonical semantic validator was not translated

Task666 required the dependency closure containing `_plain_int`,
`validate_blob_receipt`, `_validate_expression`, `_validate_input_binding`,
`fixed_dimensions`, `validate_prepare_state`, and `read_sealed_state`.
The candidate instead supplies a shortened, unrelated `ingest_prepare`.

In particular, lines 49--52 merely hash the body-declared input manifest and
then authenticate whatever repository paths and receipts that manifest
declares.  There is no copied `INPUT_PINS`, no exact 18-key comparison, no
exact `{bytes,sha256}` receipt-shape comparison, and no comparison with
`fixed_dimensions()`.  It also omits the canonical validator's
`paired_lower_presentation_complete` gate.  The pinned body happens to contain
the correct values, but these semantics are not independently replayed.

Minimal repair: translate the named closure and its exact v3 constants, build
the local 18-entry receipt from the copied `INPUT_PINS`, require exact receipt
and dimension equality, and invoke `validate_prepare_state(...,
fixture=False, authenticate_residual=True, authenticate_old=True,
authenticate_packets=range(4))`.  Keep the body hash as an additional source
pin, not as replacement authority.

## F668-2: receipt shapes and expected dimensions are not gated

The actual wire contract is:

| family | count | rows | width (trits) | bytes per receipt |
|---|---:|---:|---:|---:|
| residual | 1 | 1 | 24,192 | 6,048 |
| old lower | 4 | `505,503,503,503` | 6,056 | `764570,761542,761542,761542` |
| old lifted grade | 4 | `505,503,503,503` | 72,576 | `9162720,9126432,9126432,9126432` |
| character packet | 4 | 8,232 | 18,144 | 37,340,352 each |

Every receipt must have exactly
`{file,bytes,sha256,rows,width,encoding}`, with encoding
`base3-four-trits-per-byte`, plain integer rows/width/bytes, width divisible by
four, and the canonical content-addressed filename form.  Candidate line 58
checks only a generic floor-division formula, basename, and suffix.  It never
checks the receipt key shape, encoding, plain types, divisibility, or any of
the expected row/width pairs above.  Thus these meanings are inherited from
the pinned body instead of validated.

Minimal repair: use the translated exact `validate_blob_receipt` at the
thirteen typed call sites and add the `byte <= 80` check to its authenticated
streaming pass.

## F668-3: character, origin and packet bindings are missing

The required character order is
`[[0,0],[0,1],[1,0],[1,1]]`.  The old-block origin ranges are exactly
`[0,2064]`, `[2064,4120]`, `[4120,6176]`, and `[6176,8232]`.
Origins must have identities `id=0,...,8231`.  Each packet must bind its
ordered character, `origin_count=8232`, and the same
`defect_origin_sha256` as the body.

Lines 67--75 check none of the old block `character_index`, block character,
record character, `defect_origin_range`, individual origin identities, packet
character, packet origin count, or packet origin digest.  Packet objects are
used only to extract `x['blob']` at line 53.

Minimal repair: retain the exact ordered loops and cursor checks from
`validate_prepare_state` before accepting the strengthened totals.

## F668-4: expression and DAG validation is incomplete

All 176 seed expressions and all 8,056 actor expressions must be lists of
two-element lists whose index and coefficient are plain integers, with
`0 <= index < rank` and coefficient in `{1,2}`.  DAG reductions additionally
require `index < current pivot`.  Each block must have exactly `rank` DAG
nodes; every pivot is its exact list index; every lead is a plain integer in
`[0,6056)`, normalized, and distinct within its character block.

The candidate checks only the two outer expression counts.  It never visits a
seed or actor expression entry.  Its DAG test at lines 71--73 does not require
`len(dag_nodes)==rank`, does not type- or range-check leads, and coerces
reduction fields with `int()`.  It therefore admits negative indices,
non-plain values and malformed/extra pair fields; boolean pivot/scale values
also compare equal to integers.  The total `nodes==2014` does not enforce the
per-block cardinalities `505,503,503,503`.

Minimal repair: use `_plain_int` and `_validate_expression` exactly as in the
canonical validator, require per-block node cardinality and lead range, then
apply the added per-character distinct-lead gate.

## F668-5: the strengthened file-type boundary is incomplete

The current set/EOF/hash scan is otherwise appropriate, but `is_symlink()` is
not a general Windows reparse-point test, and resolving the supplied directory
before inspection can hide that the directory itself was a link/reparse
target.  The shortened blob validator also dropped the canonical validator's
before/after size, identity and modification checks during authentication.

Minimal repair: reject a reparse/link prepare root and any reparse/link roster
entry using non-following metadata, retain the canonical before/after file
identity checks, and keep the new packed-byte scan in the same pass.

## F668-6: the required live mutation fixtures are absent

`selftest()` at lines 25--33 never calls `ingest_prepare`; the only production
call is from `main()` at line 80.  Its four `structural_row` mutations exercise
a helper that production ingest never calls.  Consequently there are no live
fixtures for noncanonical HEAD, wrong body hash, extra file, path escape, byte
81, wrong rank, wrong origin count, forward DAG reference, duplicate lead, or
bad attempt/FIFO/actor order.  The reported `structural_mutations=4` does not
cover any Task666 ingest mutation.

Minimal repair: factor the production HEAD/body, roster, receipt and semantic
validators so a tiny internal fixture schema calls those same functions, and
make each of the ten specified one-site mutations fail at its intended gate.

## F668-7: counters and memory report need exact meanings

The arithmetic values themselves are consistent:

```text
outer actor-transition rows = 505+503+503+503 = 2,014
individual actor expressions = 4*2,014 = 8,056
seed expressions = 4*44 = 176
origins = 176+8,056 = 8,232
```

Thus `actor_expressions=8056` is a valid label for inner expression slots; it
must not be described as 8,056 outer transition rows.  But the candidate
derives that number from shape counts without validating any expression, and
`origins=8232` authenticates only list length, not origin identity/binding.
It also checks but does not print the required attempts-per-block counter
`[2064,2056,2056,2056]`.

Finally, line 76's memory string is not an accounting: during blob scanning
both the 15,398,340-byte serialized body `br` and the expanded parsed object
`b` remain live, in addition to the 1 MiB chunk and interpreter structures.
Minimal repair: emit explicit outer-row, actor-expression, seed, origin,
DAG-node and attempts-per-block fields after the repaired validators pass;
drop the serialized body before blob scanning or report it honestly, and
record measured peak RSS rather than the present qualitative promise.

## Bounded checks

- External-cache `py_compile`: PASS.
- `--selftest`: exit 0, but only `structural_mutations=4`; this confirms the
  live-fixture blocker rather than closing it.
- Default no-argument path: `NOT_READY:Task640_step8_join`, exit 2.
- Forbidden old-owner/checker import/exec scan: PASS.
- Read-only metadata inspection of the canonical 15,398,340-byte body
  confirmed the exact wire counts and dimensions above; no blob was replayed.

Candidate only.  No prepare terminal may be promoted and no independent
checker slice should consume it until F668-1 through F668-7 are repaired and
the same bounded audit is rerun.

FAIL_PRODUCER_PREPARE / SAFE_FOR_INDEPENDENT_CHECKER=no
