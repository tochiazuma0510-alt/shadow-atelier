# Sol Task831 — narrow hostile audit of P1 authenticated resume v7

## Ruling

**PASS_WITH_EXPLICIT_NARROW_REPAIRS; SAFE_TO_DISPATCH_GHA=no.**  The tracked
producer-v8 preserves the frozen mathematical row stream, and its low-level
checkpoint authentication, exact-cursor continuation, and rollback mechanisms
are sound in the audited single-writer model.  The release is nevertheless
blocked by two directly commissioned operational defects.  The first exact
blocker is workflow-v7 lines 535--549: the new `always()` checkpoint-staging
run block has an indented here-document terminator and no closing `fi`.
Extracting the run scalar from the parsed YAML and applying `bash -n` gives
exit 2:

```text
warning: here-document at line 10 delimited by end-of-file (wanted `PY')
syntax error: unexpected end of file from `if' command on line 9
```

Because that step runs after every producer terminal, a resource stop cannot
stage an upload; on a successful 8,059-row build the same failed step also
makes the later default-`success()` candidate validation/upload skip.  This is
release-blocking, not cosmetic.

The second blocker is that a legitimate checkpoint cannot in general resume
on the next GHA runner.  `_checkpoint_pins` says it constructs a
path-independent identity, but lines 1814--1817 include every registry entry,
including the `launch-manifest` entry added at line 1688.  That file's bytes
contain the runner-local roots and `(dev, ino, size, mtime_ns, ctime_ns)` from
workflow lines 423--429.  Its SHA-256 therefore changes on a new extraction.
The varying SHA is copied into `raw_file_pins`, then into
`launch_input_identity` and `launch_manifest_sha256`; exact equality at line
1209 rejects the honest resume with `checkpoint_pins` before any append.  A
bounded two-run synthetic boundary differing only in this wrapper SHA gave:

```text
PINS_EQUAL=False
NORMALIZED_RAW_ARTIFACTS_EQUAL=True
RAW_FILE_PINS_EQUAL=False
LAUNCH_INPUT_IDENTITY_EQUAL=False
LAUNCH_MANIFEST_SHA_FIELD_EQUAL=False
DIFFERING_TOP_LEVEL_KEYS=launch_input_identity,launch_manifest_sha256,raw_file_pins
```

I read the complete Task827 commission/reply, both complete producer and
workflow versions through their exact diff, and v220 Delta476.  I did not run
the actual row universe, dispatch GHA, use git/es7ops, edit implementation, or
delegate.

## 1. Baseline, run facts, and exact receipts

Delta476 records run/attempt `33838625412/1` stopping at the 85-minute cap.
Its last complete log cursor was `7424/8059 = 92.12%` at 5015.255 seconds and
RSS 5,228,498,944 bytes.  This was below the memory ceiling and is
`UNKNOWN_RESOURCE`, not NONMEMBER.  Workflow-v6 retained only logs, so those
prefix bytes no longer exist and are not resumable.

| tracked file | SHA-256 | bytes | LF | CR | NUL | other control | BOM | EOF LF |
|---|---|---:|---:|---:|---:|---:|---|---|
| producer-v7 | `b42cc67bf6c56110b6fb52d95bbbb0870a6c111da739eaf0e1401b4474325e3d` | 108071 | 2304 | 0 | 0 | 0 | no | yes |
| producer-v8 | `ed880162db0fcf93400ea8d8a83bb6e8c726474ee0c94f700a425d68df2f3927` | 142137 | 3031 | 0 | 0 | 0 | no | yes |
| workflow-v6 | `45762035913010fc08ef70092e451f4137b9ac8acd39a50aa77fc91be44addbb` | 27575 | 497 | 0 | 0 | 0 | no | yes |
| workflow-v7 | `fcc6634c258b5d2d700854690af8e9a4d36501fc5d0f7fcce25bd6cca7055ecb` | 34265 | 627 | 0 | 0 | 0 | no | yes |

With `SequenceMatcher(autojunk=False)`, producer v7 -> v8 has 2,216 equal
lines, 79 old/123 new replacement lines, 9 deletions, and 692 insertions.
Workflow v6 -> v7 has 474 equal lines, 23 old/44 new replacement lines, no
deletions, and 109 insertions.  The workflow's eight declared local
path/SHA/byte/LF values match the present files; it has one job, 22 serial
steps, and 12 action uses, all pinned to full 40-hex commits.

## 2. Frozen mathematics

The current producer-v8 bytes pass the frozen-math comparison.

- Every pre-existing mathematical/input constant is identical: all seven
  semantic hashes, remote run/artifact/receipt pins, `OLD_RANKS`, `NEW_RANKS`,
  `ORDER`, origin ranges, character/actor/monomial order, source widths,
  `D2_WIDTH=145152`, `ROW_BYTES=36288`, and `ROWS=8059`.  V8 adds only four
  checkpoint constants.
- The validators and arithmetic routines are AST-identical, including
  `validate_authenticated_dag`, `add_full`, `scale_full`, `flatten_p1`,
  `full_from`, `expected_p1`, `recurse_node`, `projected_seed`,
  `compile_packet_v486`, `compile_old_defect`, digest constructors,
  `LazyP1`, `reduction_digests`, and `make_instruction`.
- `PackedCache.append`, `row_sha`, positioned `row`, `sync`, and `close` are
  AST-identical.  V8 only adds a resume constructor/mode.  `InstructionSink`
  writes the identical canonical bytes and additionally retains the already
  serialized ancestry head.
- The exact old and new mathematical inner-loop bodies, from `origin` through
  `instructions.write`, have pairwise identical normalized AST hashes:
  `7293f3b87f512eacd00344a07c38fd267828496b7aa4bf8ec25f79f8c262dbeb`
  and
  `cc385fe3d977c96985ec7e009563c32cd81bd9d409486c8252222368c9f6aa2b`.
  V8 merely skips `global_id < resume_cursor`, requires the first unskipped id
  to equal both counters, and replaces telemetry checkpoint calls with durable
  ones.
- The final manifest has the same key set.  Mechanical comparison finds only
  the provenance changes `schema: ...v6 -> ...v8` and executable key
  `producer_v7 -> producer_v8`; every semantic field and final receipt
  expression is identical.  Candidate construction still requires cursor and
  instruction rows 8059, exact cache size 292,444,992, full instruction
  receipt/ancestry, cache digest, input-registry rehash, and executable/source
  rehash before atomic promotion.

Thus no reordered, skipped, differently recomputed, or weakened mathematical
row is present in the tracked v8 source.  This finding does not cure the
workflow's failure to enforce those exact audited producer bytes: workflow-v7
lines 162--167 hash/measure the producer and authenticate it against those
same freshly measured values, then overwrite the declared
`PRODUCER_V8_SHA256/BYTES/LF` through `GITHUB_ENV`.  Unlike v6's fixed-pin
line, an altered producer therefore passes preflight and becomes its own
authority.  The exact narrow repair is to authenticate against the declared
`ed880...`/142137/3031 values (or explicitly compare measurements to them)
and not replace them with self-measurements.

## 3. Checkpoint and resume integrity

Apart from the cross-run pin contamination above, the ABI is fail-closed.
`checkpoint` flushes and fsyncs cache, then instructions, writes canonical
ASCII to `.checkpoint.json.tmp`, flushes/fsyncs it, atomically replaces
`checkpoint.json`, and fsyncs its directory on Ubuntu.  It uses live digest
objects; no checkpoint rescans a prefix.  The sidecar binds schema/status,
phase/cursor, 8059/145152/36288, exact global order, cache rows/bytes/hash,
instruction rows/bytes/hash/LF/head, ancestry, all pins, and both copies of all
six false flags.

Resume checks the exact regular-file roster, canonical sidecar, exact shape
and pins, then makes one cache pass to reconstruct its digest and 8,059-or-less
row hashes and one JSONL pass to reconstruct digest, counters, row positions,
row-receipt links, predecessor chain, and final head.  File identity is checked
around each scan before append handles are opened.  The append handles start
at the authenticated EOF.  Earlier cache rows remain available by positioned
read, while loop entries with ids below the cursor execute only `continue`.

The frozen ranges are exactly
`[0,505), [505,1008), [1008,1511), [1511,2014)` and
`[2014,3523), [3523,5035), [5035,6547), [6547,8059)`.
Consequently cursor 0 restores the zero digest/head; each of the eight block
boundaries skips precisely the completed blocks; and a mid-new cursor starts
at that exact pivot with all old/prior-new positioned reads available.  An
auditor-side 12-row/eight-block tiny control resumed cursors
`0,1,2,3,4,6,8,10,12` and mid-new cursor 7, with cache and instructions
byte-identical to uninterrupted output in every case.

Static inspection confirms fail-closed handling of cache/instruction
truncation, extension and byte mutation; wrong cursor/offset/length; non-row
byte boundaries; noncanonical/no-final-LF JSONL; row-receipt mismatch; node,
predecessor, ancestry or head breakage; mixed file/sidecar digests; wrong
producer/input pins; schema/status/flag changes; and unsafe, missing, or extra
roster entries.  Rejection remains operational and makes no mathematical
claim.

The committed selftest is narrower than Task827 required: it resumes only
cursor 5, never resumes cursor 0 or all eight boundaries, does not exercise
the production skip driver, raises `ResourceStop` only after closing an exact
prefix (so `_rollback_prefix` is not reached), tests non-promotion by checking
a path no fixture ever creates, and compares only cache/instructions rather
than all semantic final fields.  Its 12 mutations are representative but not
the complete commissioned matrix.  These missing permanent controls are a
narrow release repair, especially a two-run runner-local-launch mutation that
would have exposed the real pin bug.

## 4. Resource and performance audit

The producer-side resource design is correct in isolation.  Durable
checkpoints occur at cursor 0, every 128 complete rows, and terminal.  Only
after publication does `enforce` test the cap.  A caught `ResourceStop` or
interrupt truncates both streams to the last published byte counts and fsyncs
them; a bounded control with two post-checkpoint rows rolled back to cursor 5,
then resumed byte-identically to an uninterrupted 12-row stream.  No output is
promoted on that path.

The intended time envelope is internal 6000 seconds, outer 135 minutes (8100
seconds), and job 155 minutes (9300 seconds), leaving nominal 35 and 20 minute
gaps.  Candidate upload remains gated on all 8059 rows.  The workflow's broken
staging shell presently defeats both the unchecked checkpoint upload and the
candidate upload, so the end-to-end resource contract is not satisfied.

V8 retains the memory-safe v7 architecture: one packed append-only cache,
positioned reads, mmap P1/packet inputs, serial row order, and one writer.
There is no dense global matrix, duplicate live cache, multiprocessing,
concurrent writer, or per-checkpoint prefix scan.  A resume adds exactly one
cache authentication pass and one instruction authentication pass.  The one
post-stop snapshot/copy is within the commissioned allowance once its shell is
made executable.

## 5. Bounded checks and exact repairs

All generated test material was outside the repository.

| bounded check | result |
|---|---|
| external-pycache `py_compile` of producer-v8 | exit 0 |
| producer-v8 `--selftest` | exit 0, 1.405 s; `selftest=PASS`, `fixture_accept=10`, `rejections=67`, `resume_fixture_accept=3`, `resume_fixture_rejections=12`, `actual_replay=DEFERRED_TO_GHA`, `verified=false` |
| YAML BaseLoader | pass; one job, 22 steps |
| all workflow run scalars under `bash -n` | 9 pass; the new checkpoint-staging scalar alone exits 2 |
| six inline Python bodies | all AST-parse after dedent; only the staging body's heredoc has nonzero body/delimiter indentation |
| eight-boundary/mid-new tiny continuation | byte-identical cache/instructions |
| post-checkpoint rollback plus resume | byte-identical to uninterrupted output |
| two-run path-independence mutation | fails as quoted in the ruling |

Required repairs are limited to the commissioned surface:

1. Make the checkpoint-staging shell syntactically valid: put the heredoc body
   and delimiter at column zero in the actual run scalar, close the `if` (or
   move the conditional ahead of a top-level heredoc), and require every run
   scalar to pass `bash -n`.
2. Build `raw_file_pins` from stable immutable input records only: exclude the
   runner-local `launch-manifest` wrapper and sort the normalized records by a
   path-independent key.  Keep its semantic content bound through the already
   normalized `launch_input_identity`.  A new-run wrapper identity/hash change
   must be accepted; any producer or actual input digest change must reject.
3. Restore the workflow's fixed producer SHA/byte/LF comparison rather than
   self-pinning the checkout.
4. Complete the tiny permanent fixture for cursor 0, all eight boundaries and
   a mid-new cursor, real rollback/nonpromotion, all commissioned mutation
   classes, and cache/instruction plus semantic-final-field equivalence.

After those narrow repairs, the current frozen mathematical core needs no
redesign.  Before them, no GHA dispatch is authorized.

VERDICT=PASS_WITH_EXPLICIT_NARROW_REPAIRS
SAFE_TO_DISPATCH_GHA=no
FIRST_EXACT_BLOCKER=.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v7.yml:535-549_unclosed_if_and_indented_heredoc
FROZEN_MATH_EQUIVALENCE=yes
AUTHENTICATED_CROSS_RUN_RESUME=no
ACTUAL_8059_ROW_RUN_PERFORMED=false
CHECKPOINT_IS_CANDIDATE=false
A0=false
COMMON=false
COFINAL=false
FAKE=false
IHARA=false
verified=false
