# Task 584 — independent adversarial audit of external-owner worker v7

Role: Sol(max), independent code/protocol auditor. Do not edit implementation,
workflow, Task565, or launch GHA. Read this task in full and write only
`sol/sol_reply_584_audit_r07_external_owner_worker_v7.md`.

Audit the frozen candidate files:

- `search/d972_external_owner_gf3_worker_v7.c`
- `search/d972_external_owner_gf3_worker_v7.py`
- `search/check_d972_external_owner_gf3_worker_v7.py`
- `sol/luna_reply_583_r07_external_owner_worker_v7.md`

The question is narrow: did v7 actually repair the concrete v6 defects, and
is the compiled campaign strong enough to justify one bounded compiler/GHA
gate without more redesign?

## Required checks

1. Trace every wire status and malformed/count-mismatch path. Invalid headers
   must terminate without allowing unread declared payload to become another
   request. Payload lengths must be bounded before allocation/read.
2. For DEPENDENT require zero pivot/lead/lc/scale and no normalized row. For
   ACCEPTED require valid pivot/lead/lc/scale, normalized lead coefficient one,
   and exact row/companion lengths. UNKNOWN_RESOURCE must be an explicit clean
   resource terminal, not a generic protocol error.
3. Inspect the independent 16-offer campaign. It must compare C decisions,
   reduction coefficients, normalized rows, companions, counts, and durable
   bytes against an independently coded dense reducer; compare uninterrupted
   with hard-kill/resume byte-for-byte; exercise rank/offer/byte caps including
   a dependent offer at full rank; prove clean close/cursor/finalization; and
   reject at least three semantically changed but rehashed transcripts.
4. Look specifically for needless copying, dense row retention, unbounded
   allocation, or a fixture accidentally scaling with the production mother
   space. This is an audit of a bounded service, not permission to add features.
5. Distinguish what was actually run locally from compiler-dependent gates
   marked NOT_RUN. Do not convert reference-only PASS into compiled evidence.

## Verdict

Return exactly one of `PASS_STATIC_READY_FOR_ONE_COMPILED_GATE`,
`PASS_AFTER_REPAIR`, or `FAIL`, with a minimal blocking-defect list. A cosmetic
preference is not a blocker. If repair is needed, give exact line/function
edits; do not request a redesign. Record sizes and SHA-256 hashes.

No claim of A0, grade-one completion, compatible lift, fake, or Ihara follows
from this audit. `verified` remains reserved for Lean.
