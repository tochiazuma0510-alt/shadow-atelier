# Luna Task665 — exact Task554 prepare-artifact ingest

## Role and bounded objective

You are Luna.  Continue the Task650/653 grade-two pre-join implementation,
but close exactly one real, finite missing slice: authenticate and structurally
replay the accepted Task554 **prepare** artifact.  Do not attempt the four
block artifacts, the full 8,059-row `Presentation1`, semantic seed/actor
replay, precision-two arithmetic, CEGAR, or the Task640 join in this task.

Read Task647, Task653 and the authorized readers named below in full.  This is
implementation work, not a mathematical audit.  The output is a candidate and
must not be called cross-checked or verified.

Authorized edits are only:

- `search/d972_r07_grade2_specific_owner_prejoin_v1.py`
- `search/check_d972_r07_grade2_specific_owner_prejoin_v1.py`
- `sol/luna_reply_665_r07_grade2_prepare_exact_ingest.md`

Do not edit the workflow in this slice.  Do not edit Task565 or any proof.

## Exact available input

The accepted prepare artifact is already extracted outside the repository at

```text
%TEMP%\task554-prepare-33677346616-525aeb63355448c896151eae58ba5c49
```

It is the immutable artifact
`task554-grade1-v3-prepare-33677346616-1`, id `9865061266`, from run/attempt
`33677346616/1`, head
`22c6dddb43d107c05e65f53ad898823ae8ebe276`.  Archive bytes are `204360988`,
archive digest is
`sha256:da8bfec6a03cac65de40ba8c4f79cde687fd2629edb3c3965fd972ecf96cc2f4`,
and the canonical state-body SHA-256 is
`1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865`.

Use the extracted directory only as read-only input.  It contains 15 regular
files: `prepare.HEAD`, the body named by that HEAD, one residual blob, eight
old-block blobs, and four defect-packet blobs.  No generated file belongs
there.

## Authorized translation surfaces

Producer-side translate the narrow canonical readers and predicates from
`search/d972_r07_a0_first_rung_grade1_v4.py`: `canonical_json`,
`validate_blob_receipt`, `_validate_expression`, `_validate_input_binding`,
`validate_prepare_state`, and `read_sealed_state`.  Do not import that module:
it imports the old floor owner and is not an authority at this new boundary.

Checker-side independently translate the narrow equivalents from
`crosscheck/check_d972_r07_a0_first_rung_grade1_full_routing_v2.py`:
`read_sealed`, `read_blob`, `validate_rows`, and the prepare portion of
`load_source`.  Producer and checker may share constants and the accepted
wire format in the task specification, but must not import, execute, or hash-
trust one another.

## Required real validation

Both executables gain a production CLI taking `--prepare-dir PATH`.  On the
real directory, independently require all of the following.

1. `prepare.HEAD` is canonical ASCII JSON with the exact schema/stem, null
   parent, exact four-key shape, and exact body digest above.  The named body
   exists, hashes to that digest, is canonical ASCII JSON, and has exact v3
   state schema, `phase=prepare`, `fixture=false`.
2. The directory's regular-file basename roster is exactly the HEAD, body,
   and every filename declared by the thirteen blob receipts.  Reject extra,
   missing, duplicate/aliased filename, path escape, symlink/reparse target,
   non-regular file, and case-fold collision.  Never follow a declared path
   outside the supplied directory.
3. Reconstruct the exact common embedded input manifest and dimensions; bind
   its canonical SHA rather than trusting the body summary.  Freeze the same
   input pins as the accepted v3 source, and hash the current repository bytes
   against them in both executables.  Do not import the old producer.
4. Require old ranks `[505,503,503,503]`, characters and character indices in
   canonical order, 44 seed reductions per old block, four actor reductions
   for every row in actor order `[1,-1,2,-2]`, attempts `44+4*rank`, FIFO EOF,
   exact origin ranges, and total origin count `8232`.  Recompute the origin
   canonical digest and validate every expression coefficient/index.
5. Validate all 2,014 old DAG nodes: pivot identity, in-range lead, scale in
   `{1,2}`, strictly prior reduction references, and distinct leads within
   each character block.  Stream each old lower-basis packed row and require
   canonical base-3 bytes (`0..80`), nonzero, actual first nonzero trit equal
   to the declared DAG lead, and normalized lead coefficient one.  Stream
   each paired lifted-grade row and require its exact declared width/count and
   canonical packed bytes.  Do not retain a duplicate dense basis or nested
   Python row forest.
6. Validate the residual and all four defect packets by exact receipt shape,
   filename/digest binding, width, row count, byte count, streaming SHA-256,
   exact EOF/no trailing bytes, and canonical packed bytes.  Packet origin
   count and origin digest must equal the prepare roster.
7. On success print one canonical JSON receipt with terminal
   `TASK554_PREPARE_EXACT_READY`, body SHA, exact file-roster digest, ranks,
   2,014 DAG/row counts, 8,232 origins, 44*4 seed expressions, 4*2014 actor
   expressions, authenticated byte count, and peak-memory design statement.
   This terminal means only the prepare half is ready.  Keep all Task640 join
   fields null and keep the overall pre-join default terminal `NOT_READY`.

The independent checker must obtain the same mathematical counters and bind
the producer receipt only by comparing explicit fields after its own raw
replay.  It must not merely accept producer JSON or compare a whole-file hash.

## Live fixtures and bounded execution

Use tiny temporary directories created outside the repository and pass them
through the same production validators.  At minimum red-light: noncanonical
HEAD/body, wrong parent/body digest, extra/missing/case-colliding file, path
escape, symlink/reparse alias where supported, wrong blob digest/size/shape,
trailing byte, packed byte 81, zero row, coefficient-2 nonnormalized lead,
duplicate/wrong/nonmonotone lead, bad scale, forward/cyclic DAG edge, bad
origin digest/range/count, rank/attempt/FIFO/actor-order mutation.  A skipped
platform-specific symlink fixture must be reported separately, not counted as
PASS.

Run serially only:

- `py_compile` for both files;
- both bounded selftests;
- one real producer replay and one real independent-checker replay against the
  extracted prepare directory;
- a forbidden producer/checker import/exec scan;
- peak RSS/time measurement for each real replay if available.

Do not start parallel Python, download anything, run GHA, or use git.  The real
replay is streaming authentication of an already local approximately 200 MB
artifact, not a search.

## Reply

Write `sol/luna_reply_665_r07_grade2_prepare_exact_ingest.md` with exact
commands/outcomes, both real receipts, independent field comparison, mutation
counts, elapsed/RSS evidence, and exact path byte/LF/SHA-256 inventory.  List
the still-missing four-block ingest and all later Task647 components.  End
with exactly `READY_FOR_SOL_PREPARE_AUDIT` only if both independent real
replays pass; otherwise end `NOT_READY` with the first concrete blocker.
