# Luna Task666 — Task554 prepare producer-side exact ingest

## Objective

You are Luna.  Close the producer half of Task665 only.  Implement and run an
exact producer-side parser for the already extracted Task554 prepare artifact.
This task deliberately omits the independent checker, actual packed-row lead
scan, and all four block artifacts so that it ends in working code rather than
another scope assessment.

Read Task665 and its honest `NOT_READY` reply.  Modify only:

- `search/d972_r07_grade2_specific_owner_prejoin_v1.py`
- `sol/luna_reply_666_r07_grade2_prepare_producer_ingest.md`

No workflow, checker, proof, git, GHA, download, or parallel Python.

## Input and exact source surface

Use read-only input

```text
%TEMP%\task554-prepare-33677346616-525aeb63355448c896151eae58ba5c49
```

and the Task665 service/body pins.  Translate—not import—the exact dependency
closure of these producer functions from the pinned
`search/d972_r07_a0_first_rung_grade1_v4.py`:

```text
sha256_bytes, canonical_json, _plain_int,
validate_blob_receipt, _validate_expression, _validate_input_binding,
fixed_dimensions, validate_prepare_state, read_sealed_state
```

Copy only constants/data required by that closure, including the exact v3
schema, dimensions, character/actor orders and `INPUT_PINS`.  Preserve the
old validator's semantics, then strengthen the new boundary as below.  Do not
import/execute the old module because its dependency graph is not an authority.

## Required CLI and validation

Add `--prepare-dir PATH` to the existing producer.  Its real path must:

1. read canonical `prepare.HEAD` with null parent and require exact body SHA
   `1f191d88a0453360021ec57d253a7d16c9a66ac059ddaaadb6db3e2b9293c865`;
2. read/hash/canonical-parse the exact named body and run the translated full
   `validate_prepare_state(... fixture=False ...)` with authentication enabled
   for the residual, all eight old blobs, and all four packets;
3. bind the embedded input manifest by hashing every frozen repository input
   locally and comparing the exact receipt, not by importing the old owner;
4. require exact regular-file roster equal to HEAD + body + the thirteen
   declared blobs, unique safe basenames, no case-fold collision, no symlink or
   reparse target, no extra/missing file;
5. add exact accepted counters beyond the generic old validator: ranks
   `[505,503,503,503]`; origin total `8232`; seed-expression total `176`;
   actor-expression total `8056`; DAG-node total `2014`; attempts per block
   `[2064,2056,2056,2056]`; distinct DAG leads within each character block;
   all declared blob bytes canonical packed base-3 (`byte <= 80`) while hashing
   serial 1 MiB chunks; exact EOF follows from the receipt byte count.

Do not yet unpack every row or compare its actual first trit with the DAG lead;
that is explicitly the next Task665 sub-slice.  Do not retain blob contents.

On success print canonical JSON with terminal
`TASK554_PREPARE_PRODUCER_INGEST_READY`, body SHA, roster SHA, all counters,
and authenticated total blob bytes.  This is not
`TASK554_PREPARE_EXACT_READY`, not `PRESENTATION1_STRUCTURAL_READY`, and not a
grade-two result.  The default no-argument path remains fail-closed
`NOT_READY`; Task640 join fields remain null.

## Tests and reply

Run serially:

- producer `py_compile` and existing/self-added bounded selftest;
- real `--prepare-dir` replay once;
- a static scan confirming no import/exec of either old owner or checker;
- elapsed time and peak RSS if PowerShell exposes them cheaply.

Fixtures must use the live new validators and at least reject a noncanonical
HEAD, wrong body hash, extra file, path-escape receipt, blob byte 81, wrong
rank, wrong origin count, forward DAG reference, duplicate lead, and bad
attempt/FIFO/actor order.  They may use a tiny synthetic schema switch internal
to the validator; do not copy the 200 MB artifact.

Write `sol/luna_reply_666_r07_grade2_prepare_producer_ingest.md` with exact
commands/results and path byte/LF/SHA inventory.  End
`READY_FOR_NEXT_CHECKER_SLICE` only if the real producer replay passes;
otherwise end `NOT_READY` with the first concrete failing field.  Candidate
only; `verified=false`.
