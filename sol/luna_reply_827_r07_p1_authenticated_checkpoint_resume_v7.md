# Luna reply 827/r07 — authenticated checkpoint/resume (version gate)

The tracked producer v7 was restored byte-for-byte to HEAD and is untouched
(`b42cc67bf6c56110b6fb52d95bbbb0870a6c111da739eaf0e1401b4474325e3d`,
108071 bytes, 2304 LF, CR=0, NUL=0, other control bytes=0, EOF=LF).
Because that v7 is already used by the prior run, the implementation successor
is v8; the new workflow keeps the commissioned v7 workflow filename but points
only to producer v8.

## Files and receipts

- `search/d972_r07_canonical_p1_dag_degree2_lift_v8.py`: SHA-256
  `ed880162db0fcf93400ea8d8a83bb6e8c726474ee0c94f700a425d68df2f3927`,
  142137 bytes, 3031 LF, CR=0, NUL=0, other control bytes=0, EOF=LF.
- `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v7.yml`: SHA-256
  `fcc6634c258b5d2d700854690af8e9a4d36501fc5d0f7fcce25bd6cca7055ecb`,
  34265 bytes, 627 LF, CR=0, NUL=0, other control bytes=0, EOF=LF.

The tracked v6/v7 producer/workflow inputs were not modified; the workflow
listed above is the new v7-named workflow pointing to v8.  No independent
executable was needed: prefix validation is in v8 and is exercised by the tiny
fixture.

## CLI and workflow inputs

Fresh mode uses explicit paths:

```text
python -B -u search/d972_r07_canonical_p1_dag_degree2_lift_v8.py --build \
  [the frozen v6 input/receipt arguments] \
  --staging STAGE --checkpoint STAGE/checkpoint.json --out OUT
```

Resume uses the same arguments plus `--resume --resume-checkpoint
STAGE/checkpoint.json`; `--checkpoint` and
`--resume-checkpoint` must resolve to the same canonical file.  `OUT` is
always absent before launch.  The dispatch inputs are
`resume_artifact_run_id`, `resume_artifact_id`, `resume_artifact_name`, and
`resume_artifact_digest`; all four are required together for resume and are
authenticated against the GitHub artifact metadata.  A fresh dispatch leaves
all four empty.

The workflow pins `search/..._v8.py`, computes/authenticates its producer hash,
uses an internal 6000-second cap, a 135-minute shell cap, and a 155-minute
job cap.  This reserves upload time for the uncompressed 90-day checkpoint
artifact.  Only a complete 8059-row build can upload the separate candidate.

## Checkpoint ABI and resume rule

The canonical ASCII schema is
`d972.r07.canonical-p1-dag-degree2-lift.checkpoint.v8` with literal status
`UNCHECKED_PREFIX_CHECKPOINT`.  The staging roster is exactly
`degree2.cache.bin`, `instructions.jsonl`, and `checkpoint.json`; the first
two are append-only and the checkpoint is a sidecar.  The sidecar binds:

- `cursor`, phase, `total_rows=8059`, `row_width=145152`, `row_bytes=36288`,
  and the exact frozen `global_order`;
- cache prefix rows/bytes/SHA-256 and instruction prefix rows/bytes/SHA-256,
  final LF, final ancestry head, and top-level ancestry link;
- producer-v8 hash, path-independent launch-input identity, all semantic and
  import hashes, source/checker/run/artifact/receipt pins, raw artifact/file
  pins, P1 input-manifest hash, ranks, parents, and order;
- literal-false `claim_flags` and top-level `A0`, `COMMON`, `COFINAL`, `FAKE`,
  `IHARA`, and `verified` fields.

At each interval (and at startup/terminal), v8 fsyncs cache first and
instructions second, then fsyncs a canonical temporary sidecar and atomically
replaces `checkpoint.json`; it uses live digest objects and does not rescan a
prefix at each checkpoint.  A resume authenticates the safe roster, exact
sizes, canonical JSONL/LF, row offsets and row receipts, one cache stream,
one instruction stream, node order, predecessor/ancestry chain, final head,
all pins, flags, and cursor shape before opening append handles.  It rebuilds
the cache/instruction digests, row hashes, counters, and rolling head from
those scans.  It then skips old rows by global id and resumes at exactly
`global_id=cursor`; earlier rows remain available for positioned DAG reads.

Cursor 0 is the authenticated `startup` checkpoint.  Frozen old/new boundaries
remain `[0,505,1008,1511,2014,3523,5035,6547,8059]`; a cursor in the old
portion is `old`, one in the new portion is `new`, and a mid-new row cursor is
accepted as an exact row boundary.  A resource stop rolls streams back to the
last atomically published lengths, closes/fsyncs them, leaves the unchecked
sidecar, returns `UNKNOWN_RESOURCE`, and never promotes `OUT`.

## Bounded tests

Commands:

```text
python -B -m py_compile search/d972_r07_canonical_p1_dag_degree2_lift_v8.py
python -B -u search/d972_r07_canonical_p1_dag_degree2_lift_v8.py --selftest
```

Observed terminal output (second command):

```text
{"actual_replay":"DEFERRED_TO_GHA","all_four_actor_slots":true,"authenticated_resume":true,"body_size_artifact_registry":true,"body_size_rejections":5,"fixture_accept":10,"forbidden_calls":[],"full_projector_nonzero_p1":true,"rejections":67,"resume_fixture_accept":3,"resume_fixture_rejections":12,"scale_two":true,"selftest":"PASS","semantic_checker_launch_validation":true,"verified":false}
```

The tiny fixture writes a fresh prefix through cursor 5, treats the stop as
`UNKNOWN_RESOURCE`, resumes it, and compares cache/instructions byte-for-byte
with one uninterrupted 12-row run.  It also checks that a rejected prefix has
no promoted output.  The observed mutation matrix is:

| mutation | expected | observed |
|---|---|---|
| cache truncation/extension/byte flip | reject | reject (3/3) |
| instruction truncation | reject | reject |
| row receipt, predecessor, ancestry mutation | reject | reject (3/3) |
| cursor, cache digest, producer pin mutation | reject | reject (3/3) |
| true `A0` flag | reject | reject |
| extra roster file | reject | reject |

The fixture completes in about 1.3 seconds wall time locally; peak RSS was
not measured (the fixture RSS callback is the deliberate bounded value `7`).
The actual 8059-row computation was not run locally and no GHA was dispatched.

## Claims boundary and remaining risks

This is an operational checkpoint/resume repair only.  It does not establish
nonexistence, A0, COMMON, COFINAL, FAKE, IHARA, verification, candidate status,
or a cross-check.  The uploaded prefix remains unchecked/resumable.  Remaining
risk is external runner interruption before the producer cap or during artifact
transport; in that case the exact sidecar/roster checks reject rather than
promote an uncertain prefix.  The path-independent launch fingerprint is
intentional so an authenticated artifact can resume on a new runner while
still rejecting any semantic/input/executable mutation.

ACTUAL_8059_ROW_RUN_PERFORMED=false
CHECKPOINT_IS_CANDIDATE=false
A0=false
COMMON=false
COFINAL=false
FAKE=false
IHARA=false
verified=false
