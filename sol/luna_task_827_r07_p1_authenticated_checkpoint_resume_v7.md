# Luna Task 827 — canonical P1 degree-two workflow v7 / producer v8: authenticated checkpoint/resume

Role: Luna (implementation and bounded tests only).  Do not make a mathematical
ruling.  Read every numbered section before changing anything.  Reply to
`sol/luna_reply_827_r07_p1_authenticated_checkpoint_resume_v7.md`.

## 1. Exact purpose and frozen mathematical scope

Task809/v6 GHA run `33838625412/1` reached the last durable log checkpoint
`cursor=7424/8059` at 5015.255 s and RSS 5,228,498,944 bytes, then the shell's
85-minute timeout stopped it.  This is `UNKNOWN_RESOURCE`, not a negative
mathematical result.  The v6 workflow uploaded logs only; the prefix bytes were
deleted/not retained, so that particular 7424-row prefix cannot be resumed.

Implement workflow v7 with a new producer v8 so a future resource stop preserves an authenticated, resumable
prefix.  Freeze all mathematical inputs, all 8059 rows, their global order,
DAG reductions, source action, packing, and final candidate semantics exactly
as in:

- `search/d972_r07_canonical_p1_dag_degree2_lift_v6.py`
- `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v6.yml`

This task must not redesign the mathematics, search a new roster, change row
order, weaken a receipt, or call a checkpoint a candidate/cross-check/A0.

## 2. Required implementation outputs

Create versioned successors only:

- `search/d972_r07_canonical_p1_dag_degree2_lift_v8.py`
- `.github/workflows/d972-r07-canonical-p1-dag-degree2-lift-v7.yml`

If a genuinely independent small checkpoint validator is needed, create one
versioned script under `search/`; otherwise keep validation inside producer v8 and state
why no extra executable is needed.  Do not modify v6.

The producer must accept a fresh mode and a resume mode.  Use explicit external
staging/checkpoint paths; do not rely on discovering a random `mkdtemp` name.
The final `--out` remains fresh and must be atomically promoted only after all
8059 rows and the existing final receipts pass.

## 3. Checkpoint ABI

At least every 128 completed rows, first fsync both append-only files and then
atomically replace a canonical ASCII `checkpoint.json`.  It must bind at least:

- a versioned schema and terminal `UNCHECKED_PREFIX_CHECKPOINT`;
- `cursor`, phase, total rows 8059, row width 145152, row bytes 36288;
- exact cache prefix byte count and SHA-256;
- exact instruction byte count, row count, SHA-256, and final ancestry head;
- every immutable semantic/input/receipt pin already authenticated by v6;
- exact v8 producer hash and launch/workflow input identity needed to prevent a
  mixed-run or mixed-executable resume;
- all false claim flags (`A0`, `COMMON`, `COFINAL`, `FAKE`, `IHARA`,
  `verified`) literally false.

Incremental hashes may be read from the live digest objects when writing a
checkpoint.  Do not rescan the whole prefix at every checkpoint.  The manifest
must describe one exact prefix boundary; bytes written after that boundary may
not silently enter the uploaded checkpoint.

## 4. Exact resume authentication

On resume, before appending a single row, stream the retained cache and
instruction prefix once and require all of the following:

- safe regular-file roster with exactly the declared files;
- exact sizes, digests, cursor, row positions, canonical JSONL, final LF;
- row-receipt SHA for each packed cache row;
- node sequence, predecessor/ancestry chain, and declared final head;
- checkpoint schema/status/false flags and every frozen input/executable pin;
- `cursor` is a legal boundary in the frozen global order.

Reconstruct the in-memory cache digest, instruction digest, row hashes, rolling
ancestry head, and counters from that one pass.  Open both files for append and
continue at exactly `global_id=cursor`.  Earlier rows must be available for
positioned DAG reads, but must not be recomputed.  Skip completed old/new loop
items by their global id; preserve the exact four old and four new block/order
boundaries.  No resident full matrix and no unnecessary copy of the prefix.

Reject truncation, extension past the declared prefix, a wrong cursor/offset,
one-byte cache or instruction mutation, a broken ancestry link, a mixed
checkpoint, wrong producer/input pins, and a non-boundary prefix.  Rejection is
operational only; do not infer mathematical nonexistence.

## 5. Resource-stop preservation

The current v6 exception path deletes the temporary directory.  Repair this
narrowly:

- an internal time/RSS `ResourceStop` must close/fsync and preserve the last
  complete checkpoint, returning `UNKNOWN_RESOURCE`;
- arrange the workflow's internal producer cap to fire before the shell/job
  cap, leaving enough time to upload a roughly 0.6 GB uncompressed prefix;
- if rows exist after the last checkpoint, publish exactly the declared prefix
  (either safely roll back to declared lengths or make a bounded prefix copy);
- unexpected rejection may preserve logs, but must never promote corrupt bytes;
- upload the checkpoint artifact on the resource terminal with compression 0
  and 90-day retention, clearly named as unchecked/resumable, not candidate.

The workflow must support an optional exact prior checkpoint artifact input for
resume (run/artifact identity plus digest/pins sufficient to prevent accidental
mixing).  A fresh dispatch must still work.  Only a successful 8059-row final
build uploads the canonical candidate under a distinct name and runs the
existing final roster/receipt checks.

Do not merely increase the timeout and lose all work again.  A reasonable
producer cap near 100--105 minutes and a larger outer/job cap is acceptable,
provided upload time remains reserved and the checkpoint path is durable.

## 6. Bounded tests; no second heavy computation

Keep tests small.  Extend the tiny fixture so that:

1. a fresh tiny run stops at a legal nonterminal prefix;
2. resume produces byte-for-byte identical cache and instructions to one fresh
   uninterrupted tiny run, and an equivalent final manifest modulo explicitly
   preregistered launch-only fields;
3. each mutation class in section 4 is rejected;
4. a resource stop leaves a usable checkpoint while a rejected prefix is never
   promoted.

Do not run the actual 8059-row job locally and do not add a heavyweight
SELFTEST.  Syntax/compile, existing bounded selftests, and the new tiny resume
fixture are enough for this implementation task.

## 7. Workflow and memory discipline

Keep the v6 memory-safe architecture: packed append-only cache, positioned
reads, mmap inputs, serial mathematical row order, and RSS cap.  No full dense
boundary/row matrix, no growing duplicate cache, no multiprocessing, no
concurrent writers, and no repeated whole-prefix hashing.  Uploading/snapshotting
the single checkpoint after the producer stops is allowed; retaining both a
working file and an upload copy temporarily on runner disk is allowed if needed.

Use only pinned Actions already accepted by the repository.  Do not dispatch
GHA, commit, push, use credentials, run `codex exec`, or use es7ops; root is the
broker.

## 8. Reply contract

In the reply give:

- exact files changed and SHA-256/byte/LF/control-byte receipts;
- the fresh/resume CLI and workflow inputs;
- the exact checkpoint schema/roster and atomicity rule;
- how cursor 0, old/new boundaries, and a mid-new cursor resume;
- bounded test commands and terminal output;
- mutation matrix with expected/observed rejection;
- peak local test RSS/time if measured;
- remaining risks and exact claims boundary.

End with literal lines:

```text
ACTUAL_8059_ROW_RUN_PERFORMED=false
CHECKPOINT_IS_CANDIDATE=false
A0=false
COMMON=false
COFINAL=false
FAKE=false
IHARA=false
verified=false
```
