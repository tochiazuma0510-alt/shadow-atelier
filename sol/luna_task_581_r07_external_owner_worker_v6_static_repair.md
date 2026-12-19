# Luna Task 581 — bounded v6 repair of the external-owner worker

Author: Sol / 2026-09-03

## 0. Scope

Task579 returned an honest `NOT_READY`.  Freeze v5.  Produce a new v6 that
repairs only the concrete defects listed below; do not add architecture or
integrate Task565.  No workflow edit, GHA, real-grade run, git, or v220 edit.

Read v455, Task579, its reply, and all three v5 sources completely.  Write
only:

1. `search/d972_external_owner_gf3_worker_v6.c`
2. `search/d972_external_owner_gf3_worker_v6.py`
3. `search/check_d972_external_owner_gf3_worker_v6.py`
4. `sol/luna_reply_581_r07_external_owner_worker_v6.md`

The v5 wire and durable formats remain frozen except for the version/magic
change to v6 (`EOR6`, `EOW6`, `EOT6`, version 6).  If any requested path is
not implemented or not honestly exercised when possible, return
`NOT_READY`.

## 1. Production blockers

Repair these exact issues:

1. C currently uses `map` in `main` without declaring it.  Compile cleanly
   with strict warnings (`-std=c11 -O2 -Wall -Wextra -Werror`) when a compiler
   is present.
2. Fresh Python state writes the initial eight-byte offsets zero but seeds an
   empty SHA context.  Seed every digest from the actual committed bytes, so
   the very first manifest authenticates and resumes.
3. `close()` compares the 9-field `result[2:]` with a 10-field tuple.  Validate
   the exact CLOSED header/payload fields without a shape error.
4. Bind every transcript record to its offset interval: record `i` must start
   at `offsets[i]` and end exactly at `offsets[i+1]`.  Do not merely check a
   monotone offsets list and then parse the transcript independently.
5. Enforce unique, strictly chronological opaque IDs on both fresh live offers
   and resume.  Reject a duplicate or non-increasing ID before sending it to C.
6. The FIFO cursor must report the accepted **pivot index**, not an opaque row
   ID, as `next_fifo_pivot`.  If useful, expose the source row ID in a separate
   unambiguous field.  Check the cursor against an independent reference.
7. A malformed/count-mismatched OFFER must not leave its declared payload in
   stdin and desynchronise the next frame.  Either consume the exact declared
   payload under a safe bound before replying or terminate the service; never
   reply and continue with unread bytes.  Strictly reject nonzero unused
   fields for STATS and CLOSE.
8. Python must validate every status-specific response field.  In particular,
   DEPENDENT requires zero pivot/lead/lc/scale and no primary payload; STATS and
   CLOSED require all unused metadata, reduction count, and payload lengths to
   be zero.  UNKNOWN_RESOURCE must preserve counts and have zero unused fields
   and payload.

## 2. Independent checker gaps

The checker must not import the wrapper or share its state parser.  Add a
genuine compiled campaign (run it if a compiler exists; otherwise label every
compiled gate `NOT_RUN_NO_COMPILER`) which:

- compares each C decision, reduction sequence, normalized primary row and
  companion remainder against an independent dense GF(3) reducer;
- independently parses the durable state, binds every offset interval, checks
  chronological reductions, basis/leads/opaque IDs, and replays companion
  reductions;
- compares a hard-kill/checkpoint/resume result byte-for-byte with an
  uninterrupted run, with more than four offers and at least two accepted
  pivots;
- exercises rank, offer, and logical-byte caps, including a dependent offer at
  full rank;
- mutates committed response/record semantics (not only magic/truncation) and
  demonstrates rejection; and
- checks a clean CLOSE and the corrected cursor/finalization contract.

Do not copy production reducer/parser code into the checker.  Small random
campaigns and seconds-scale fixtures are enough; this is not a performance
benchmark.

## 3. Required checks and reply

Run serial `py_compile` and all seconds-scale checks.  If no compiler exists,
the checker may exit zero only while clearly reporting the compiled,
interoperability, persistence, cap, and mutation gates as
`NOT_RUN_NO_COMPILER`; such a result is still `NOT_READY` for adoption.

Report exact file sizes, SHA-256 values, commands, compiler identity, each gate
status, and any remaining omission.  End with exactly one:

```text
EXTERNAL_OWNER_GF3_WORKER_V6_CANDIDATE_AUDIT_REQUIRED
EXTERNAL_OWNER_GF3_WORKER_V6_NOT_READY
```

No mathematical or A0 terminal claim.
