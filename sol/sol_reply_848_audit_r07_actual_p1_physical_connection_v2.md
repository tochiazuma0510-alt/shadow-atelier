# Sol Task848 hostile release audit: actual P1 physical connection v2

## Ruling

**FAIL; SAFE_TO_DISPATCH_GHA=no.**  The v492 packed recurrence is largely
implemented correctly, but this bundle is not an executable or independently
checkable release.  Most decisively, the fresh workflow creates
`$RUNNER_TEMP/connection-stage`, while fresh `transduce` immediately calls
`stage.mkdir(..., exist_ok=False)`.  A bounded reproduction reached
`FileExistsError` before the pair iterator was consumed, so production node 0
cannot be reached by the advertised fresh workflow.

There are four other load-bearing failures: the manual P1 artifact and several
fixed artifacts are not actually authenticated; Task712 is neither downloaded
nor used; the purported independent checker imports the same P1/grade-one/
prebuild/semantic helpers; and every pivot reduction performs three
seek/read/full-unpack allocation routes whose bounded measured cost is
incompatible with the advertised 135-minute envelope absent an unproved small
reduction count.  I read the commissioned notes and all three v2 files, made no
source/workflow/GHA/git change, and ran no 8,059-offer production job.

## 1. Actual dynamic and immutable authority -- FAIL

The workflow never queries either the manually supplied P1 run or its artifact.
`p1_run_attempt`, `p1_head`, `p1_artifact_id`,
`p1_artifact_archive_bytes`, and `p1_artifact_digest` are copied into
`launch.json`; only the supplied run id and name are used by
`download-artifact`.  No API result is compared with those strings, and no P1
artifact identity is compared with the downloaded manifest/cache/instructions.
Thus mutually inconsistent manual values can become checkpoint pins.

A read-only live API query confirmed that the fixed remote objects presently
exist, but the v2 workflow does not perform the required comparisons:

| role | run/attempt/head | id; name | archive bytes; digest; expiry |
|---|---|---|---|
| Task554 prepare | `33677346616/1`, `22c6dddb43d107c05e65f53ad898823ae8ebe276` | `9865061266`; `task554-grade1-v3-prepare-33677346616-1` | `204360988`; `sha256:da8bfec6a03cac65de40ba8c4f79cde687fd2629edb3c3965fd972ecf96cc2f4`; `2026-12-01T20:06:55Z` |
| Task554 block 0 | same | `9865238399`; `task554-grade1-v3-state-block-0-33677346616-1` | `81729645`; `sha256:2a8e63a4270bf4052c7fd8763d7828fc17dd6b94c88854bacde1e94082cd5838`; same |
| Task554 block 1 | same | `9865242284`; `task554-grade1-v3-state-block-1-33677346616-1` | `82259824`; `sha256:849321b79f0e3ea3c9a3f9c9dad43de2b3aaa571163456abc702476e322714fb`; same |
| Task554 block 2 | same | `9865193269`; `task554-grade1-v3-state-block-2-33677346616-1` | `82200189`; `sha256:d2cdf8245d58a384bebfd516135e07930fe26c21c2c1cab130dfa6c3c7f2854d`; same |
| Task554 block 3 | same | `9865239848`; `task554-grade1-v3-state-block-3-33677346616-1` | `82266526`; `sha256:87547101ede2fb48619a069de958c08cbb3cb0ee6c0990090234005aacd05b92`; same |
| semantic checker | `33819301663/1`, `e8a4de593700a81fb2a026366e349b89b640a6e8` | `9918207444`; `task757-p1-semantic-checker-only-v3-success-33819301663-1` | `24694`; `sha256:f99fd6ce1172cc349b249ead8dbb8e75c8c8bd8a1b8a0493dfd4596aee5fbf0c`; `2026-12-02T23:50:18Z` |
| Task712 | `33814194630/1`, `5ff2c5a30b604536df12acba8801828a5a7e5fe0` | `9915928157`; `d972-r07-grade2-maps-v4-33814194630-1` | `22404961`; `sha256:abedff074117bb779675021e9436c3a9973c577e247fe76a8314a2d4312ea858`; `2026-10-03T22:41:38Z` |

For Task554, workflow lines 58--64 compare only id/name/expiry/run/head, not
archive bytes, digest, run attempt, or run state.  For the semantic checker,
lines 65--67 compare only name and expiry.  Task712 is only copied as a
constant into the launch; it is never queried, downloaded, parsed, or applied
to the pure-grade restriction.  That claimed gate therefore fails honestly.

The checked-out runtime identities are:

| file | SHA-256 | bytes | LF |
|---|---|---:|---:|
| connection producer v2 | `640036d8f74aecfc242f76c5e1337f78b2895e1e93b8d6a929518ce1f66f6195` | 28538 | 341 |
| connection checker v2 | `888c2ec5dd64bb5c68bce230013c57855a4dc192ba37a22f10f6bc2fb150710b` | 13247 | 109 |
| connection workflow v2 | `eee61a9eb869444493acda8c5fd073dacdde7ad7bf62b586cfa70d30a4828e9e` | 11666 | 167 |
| P1 producer v9 | `c05149e41e62b4aa78b483c61fb03570228ba7697d95d3cd10848758b8735ed9` | 149350 | 3164 |
| audited P1 producer v10 | `af99dbb399a0f98ab70e240498fb7b934ce8e0af93e4930cd1dbd549177f750f` | 154825 | 3273 |
| grade1-v4 | `1fb4b29691f448782e7f7e2e2282e7067282bc619fb34b7214089c5a73e24dc4` | 144552 | 3326 |
| prebuild-v1 | `acffa38731a28d85539f765537010e6bf20f55c7f7feae0099d56c58c808ffc8` | 145917 | 3499 |
| semantic-v5 | `dc5931c3fd3ad5d1a947346599824b02ad1d7b5f699361c05f1f051076dcbdcf` | 41619 | 382 |
| structural-v1 | `38fcbe3757d1b14fd19f4f557f763c1f5f6a2e8da47e0e061707cf28c5064d73` | 47995 | 545 |
| floor-v1 | `6201ae0b5c1d648529ac648a574c5096b8088fe341423724556860d9d3f23fba` | 26235 | 508 |
| semantic checker-v5 helper | `bc60882b3ee22aa449c51cc280491b3d66df384a814a7033e418454f66900f97` | 133318 | 2740 |
| words | `90ba603368307e16b27b2bad9d84847c7bedc501fab811b8919d96e3c8936893` | 115928 | 0 (EOF `}`) |

All exist and the SHA values embedded in the Python sources match, but the v2
workflow has no literal SHA/bytes/LF authentication for its producer, checker,
or these runtime files.  It invokes P1-v9 although the accepted release is
P1-v10.  Normalized AST comparison found `LazyP1` and `load_dependencies`
identical between v9 and v10, so this is not by itself a row-formula
counterexample; it is nevertheless an unrecorded release-authority mismatch.

Finally, connection checkpoint pins contain the unverified launch strings and
a constant Task554 ancestry, but not the actual P1 manifest hash, cache hash,
instruction hash/final ancestry, producer-v10 identity, or downloaded artifact
metadata.  A different valid-looking P1 cache can therefore be substituted on
resume while preserving the present pins.

## 2. Forward adapter and per-offer ancestry -- FAIL

The static Task554 global mapping is correct:

```text
old: [0,505), [505,1008), [1008,1511), [1511,2014)
new: [2014,3523), [3523,5035), [5035,6547), [6547,8059)
```

Thus node 0 statically selects old character 0/pivot 0.  Node 3523 selects new
character 1/pivot 0 and its distinct degree-two row is the cache byte interval
`[127842624,127878912)`.  `PhysicalSource.pair` obtains the 96,776-trit
precision-one row, splits `(24192,72576,8)`, reads/unpacks the separate
145,152-trit cache row, calls the complete `aggregate_precision2`, and packs
the correct `(32260,48384)` split.  Those dimensions and the forward direction
agree with v530.

But no committed fixture reaches `PhysicalSource.pair`: the producer selftest
calls only `fixture_pair`, and the fresh workflow failure occurs before the
iterator is consumed.  Reached real-pair counters are therefore node 0 = 0 and
nontrivial node = 0.

The ancestry is also wrong.  `validate_p1` does not authenticate the manifest's
instruction receipt/hash, final ancestry, producer identity, executable/import
hashes, or exact instruction key set.  Its predecessor and ancestry checks are
optional.  `pair` does not read the corresponding instruction at all or compare
its `p1_sha256`.  It records `sha(row.tobytes())` as `lift_row_sha256`: that is
the hash of the unpacked 96,776-byte precision-one row, not the P1 instruction's
packed precision-one receipt and not the authenticated 36,288-byte degree-two
cache-row/instruction identity required by v492.

## 3. Exact v492 recurrence -- core PASS, release gate FAIL

The core signs and normalization pass inspection and a bounded adversarial
fixture.  The accumulator starts at `e_i`; AXPY implements `dst-scalar*src`;
pivot ids are separate from leads; coefficient/lower/top are reduced together;
leading value two scales all three rows; and both zero-top and nonzero-top
dependent connections are retained.  The coefficient padding check is present.

My five-offer fixture reached 2 pivots, 3 connections, scale two, and ordered
reductions
`[], [(0,2)], [(0,1)], [], [(0,1),(1,1)]`.  After changing a stored top
component, updating that row's local SHA, and rebuilding the rolling chain, the
production candidate checker rejected it with `replay_store`.  The exhaustive
scalar comparison also passed all `2*81*81 = 13,122` cases independently for
each table (26,244 producer/checker comparisons total).

The exact record/EOF gate still fails.  In a second mutation I changed a
coefficient offset/length, a top offset/length, and a connection's
`lower_zero`, then rebuilt every rolling hash.  `check_candidate` returned
`PASS`.  It ignores coefficient/top offsets and lengths, `lower_zero`, exact
record keys/types, and the candidate manifest's final rolling head.  The final
manifest contains no store byte counts or SHA-256 receipts at all.  Hence the
checker does not establish exact store offsets or terminal EOF even though the
underlying recurrence is sound.

## 4. Real performance and memory route -- FAIL

The advertised 277.8x lookup-only benchmark omits the live hot path.  Each
pivot reduction executes three `Store.read` calls; each call performs
seek/read, allocates a byte string, and calls `unpack`, which allocates a full
decoded trit array solely to validate it.  Only after those operations does the
lookup AXPY run.  Pivot stores are not mmapped.  Scale two separately uses the
old unpack/Python-generator/repack route on all three rows.  There is no
resident all-pivot byte-string dictionary, which is the one relevant memory
property that passes.

A bounded actual `transduce` loop with 128 dense triangular offers reached
8,128 real pivot reductions in 4.845 s: 1,678 reductions/s, or 596.1
microseconds/reduction.  At that measured rate the possible full-rank dense
count `8059*8058/2 = 32,469,711` alone is about 19,355 s = 322.6 minutes,
before source aggregation and final checks.  The 135-minute budget supports
only about 13.59 million reductions at this rate, and no accepted rank or
reduction-count bound justifies that assumption.  Raw store size and the
file-backed P1 data do not themselves threaten 8 GiB, but the current route is
not realistically dispatchable within 135 minutes.  In any event, the fresh
stage bug makes its dispatchability zero.

The smallest performance correction is to authenticate packed store rows once
at append/resume and reduce directly against file-backed mmap/array slices (or
equivalent reusable positioned buffers), eliminating per-pivot unpack,
allocation, and three repeated seek/read paths; use an 81-entry packed scale-two
table as well.  It then needs a bounded benchmark of this actual reduction loop,
not AXPY alone.

## 5. Checkpoint continuation and output boundary -- FAIL

The in-process eight-row selftest does show byte-equal uninterrupted versus
stop/resume output and orphan truncation.  It is same-directory, not a
cross-runner fixture.  The actual boundary has these failures:

- Fresh production cannot start because the workflow precreates the directory
  that fresh `transduce` requires not to exist.
- A resume authenticates none of the actual P1 manifest/cache/instruction
  identities.  Resume-artifact API checking also omits workflow-run binding,
  attempt/head/archive bytes, and downloads by independently supplied run/name.
- `read_resume` hashes every whole store, truncates, then hashes every store
  again; `transduce` rereads every store a third time to seed digesters, and
  `scan_prefix` reads instructions a fourth time.  It does not authenticate the
  committed prefix before mutating away orphans or reconstruct/authenticate in
  one pass.
- The HEAD lacks v492's previous-HEAD digest and binds only four stream
  receipts.  Its pins are the unverified launch values described above.
- Success never removes `checkpoint.json`.  A bounded promotion produced the
  exact candidate roster
  `checkpoint.json, coefficient.bin, instructions.jsonl, lower.bin,
  manifest.json, top.bin`; the embedded checkpoint status was
  `UNCHECKED_CONNECTION_PREFIX`.
- The terminal manifest has no exact store lengths/hashes/instruction EOF
  receipt, and the checker does not bind its rolling head.  Final upload uses
  only `success()` after a `continue-on-error` producer and is not explicitly
  conditioned on both producer outcome and a named successful checker step.

`os.replace(stage,out)` is an atomic same-filesystem promotion, and an ordinary
pre-promotion exception does not itself emit a candidate.  Those two facts do
not cure promotion of a stale checkpoint inside the final candidate or the
missing terminal receipts/upload gate.

## 6. Independent checker -- FAIL

The checker is not helper-nonshared.  `source_adapter` imports the same
P1-v9 `LazyP1`, grade1-v4 `Context`, prebuild-v1 `split_precision1`, packed
unpacker and `aggregate_precision2`, and semantic-v5 authentication helpers.
It therefore does not independently reconstruct the Task554 rows or the
affine/Walsh/truncated-polynomial occurrence map.  It never validates the P1
manifest/instruction stream, never consumes Task712, and never checks the
commissioned pure-grade restriction.

Its selftest exercises only codec/first-nonzero and prints
`independent_source_replay=READY`; it reaches `source_adapter` 0 times and
`check_candidate` 0 times.  My audit fixture reached `check_candidate` once for
a positive candidate and once for a synchronized mutation rejection, but that
does not repair the absent committed positive fixture or shared-helper design.

## 7. Bounded release checks

| check | result |
|---|---|
| external-output `py_compile`, both v2 Python files | PASS, exit 0, 0.228 s |
| producer `--selftest` | PASS, exit 0, 1.356 s; real `PhysicalSource.pair` reached 0 |
| checker `--selftest` | PASS, exit 0, 0.652 s; real adapter/candidate checker reached 0/0 |
| YAML `BaseLoader` | PASS; 1 job, 17 steps |
| every extracted `run:` scalar under Git Bash `bash -n` | PASS, 6/6 |
| exhaustive packed AXPY | PASS, 13,122 cases per implementation |
| actual reduction benchmark | 128 offers, 128 pivots, 8,128 reductions, 4.845 s |
| five-offer recurrence fixture | PASS baseline; synchronized top mutation rejected |
| exact record mutation | FAIL: invalid offsets/lengths/`lower_zero` accepted |
| fresh workflow staging reproduction | FAIL before offer 0 with `FileExistsError` |
| promoted output roster | FAIL: unchecked checkpoint retained in candidate |

## Smallest complete in-scope repair set

1. Remove the fresh-stage contradiction.  Query and compare the actual P1
   run/attempt/head/status and artifact id/name/bytes/digest/expiry/run binding
   before downloading; do the complete comparison for all Task554 and semantic
   artifacts.  Download/authenticate Task712 and the exact resume artifact.
   Literal-pin SHA/bytes/LF for both v2 executables and every runtime source;
   use audited P1-v10 or explicitly bind the v9/v10 arithmetic equality.
2. Bind normalized checkpoint pins to the authenticated P1 artifact,
   manifest, cache, instruction receipt/final ancestry, and executable sources.
   Pair each offer with its mandatory P1 instruction, compare packed
   `p1_sha256` and degree-two row receipt, and record that complete instruction/
   cache identity instead of `sha(unpacked_precision1)`.
3. Replace the per-pivot read/unpack/allocation path by direct packed
   file-backed reduction and packed scale; demonstrate the actual loop fits the
   cap with a representative bounded reduction count.
4. Authenticate/seed/reconstruct a resume prefix in one pass before truncating
   orphans; add the prior-HEAD link, genuine cross-runner fixture, terminal
   store/EOF receipts, checkpoint removal, exact candidate roster, and explicit
   producer-plus-checker upload condition.
5. Make the checker genuinely nonimporting for Task554/P1, occurrence
   aggregation, packing/reduction, and Task712 restriction.  Its permanent
   positive fixture must reach the real adapter and candidate checker, and it
   must reject exact-key/type, offset/length, rolling-head, EOF/store-receipt,
   padding, synchronized-row, and Task712 mutations.

All actual connection, connection-cross-check, grade2, A0, COMMON, cofinal,
fake, Ihara, and Lean-verified claims remain false.

FAIL
SAFE_TO_DISPATCH_GHA=no
