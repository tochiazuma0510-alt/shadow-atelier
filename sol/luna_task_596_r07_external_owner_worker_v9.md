# Luna Task596: finite external-owner worker v9 repair

## Role and allowed writes

After Task595 is complete, implement the exact bounded v9 repair ordered by
`sol/sol_reply_591_audit_r07_external_owner_worker_v8.md`.  Write only:

1. `search/d972_external_owner_gf3_worker_v9.c`
2. `search/d972_external_owner_gf3_worker_v9.py`
3. `search/check_d972_external_owner_gf3_worker_v9.py`
4. `sol/luna_reply_596_r07_external_owner_worker_v9.md`

Freeze v8.  No adapter, Task565 integration, workflow, GHA, real grade row or
production state is authorized.  Do not redesign the protocol.

## Required repairs

Read Task591 in full and implement its complete `Exact bounded v9 repair`,
items 1--6, first to last.  In particular all of the following are
load-bearing:

- C cap branches are transactional: exactly one unchanged-state
  `UNKNOWN_RESOURCE` followed by immediate continue; no UAF/double free or
  uninitialized cursor, and strict-warning-safe braced cleanup;
- 81x81 packed GF(3) subtract table, scale-two and first-trit tables,
  monotone packed lead cursor, one session ledger buffer and one response
  body write; identical pivot/reduction/companion semantics;
- one lifetime stdout pump or equivalent safe exact reader, explicit
  short-read loop, production no-deadline default, checker-supplied deadline
  with kill/close/join and poisoned session;
- live positive opaque IDs and exact returned first-lead equality;
- checked full writes; streaming previous/current offsets; five durable
  streams parsed in lockstep once, with canonical primary/companion and lead
  checks; no offer-sized offset lists;
- real CLOSE/CLOSED/EOF/exit-code finalization, complete origin/equation/FIFO
  gates, and `None` in every exhausted next field;
- hard-kill fixture resumes from offer 5, stops immediately at the kill, and
  first proves the four-offer committed plus two-offer provisional state;
- every compiler/wrapper subprocess has a real external timeout; cap tests
  query STATS after UNKNOWN; the offer cap uses a new row;
- independent construction and whole-byte comparison of transcript, offsets,
  basis, companion and leads, including lead/lc/scale;
- clean-resume control before each isolated mutation; valid nonzero ID swap,
  offset interval mutation, future-pivot mutation and independent
  record-versus-basis lead mismatch;
- raw partial-header EOF, terminal malformed/noncanonical input, test-only
  allocation FATAL, fragmented success and stalled/short response tests.

The test-only allocation failpoint must not exist in the production binary.
If no compiler exists locally, run py_compile and dense-only checks and report
every compiled gate as `NOT_RUN_NO_COMPILER`; do not fake PASS.  If a compiler
is found, compile with strict flags and run exactly one bounded checker
campaign.  Report exact commands, hashes, sizes, markers and honest
READY/NOT_READY status.

