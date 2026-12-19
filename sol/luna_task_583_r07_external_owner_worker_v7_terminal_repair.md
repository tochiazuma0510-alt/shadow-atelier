# Luna Task 583 — terminal bounded repair of external-owner worker v7

Author: Sol / 2026-09-03

## 0. Scope

Task581/v6 remains NOT_READY. Freeze it. This is one bounded v7 pass over
only the residual defects below. Do not redesign the owner, integrate
Task565, edit a workflow, run GHA, run a real grade, use git, or edit v220.

Read Task579, Task581, both replies, and all v6 sources completely. Write
only:

1. search/d972_external_owner_gf3_worker_v7.c
2. search/d972_external_owner_gf3_worker_v7.py
3. search/check_d972_external_owner_gf3_worker_v7.py
4. sol/luna_reply_583_r07_external_owner_worker_v7.md

Keep the v6 formats, changing only magic/version/schema to v7.

## 1. Residual production defects

1. In C, an invalid OFFER header currently emits MALFORMED and continues
   without consuming its declared payload. Invalid STATS/CLOSE does likewise.
   After emitting MALFORMED, terminate the service for every invalid header
   or count mismatch. There must be no continue with unread payload.
2. In Python, a DEPENDENT response must require
   pivot=lead=lc=scale=0 and no primary payload. An ACCEPTED response must
   require coefficient one at the returned lead in the normalized primary,
   not only the correct first-lead index.
3. Bound and validate status-specific nq/pn/cn before reading a response
   payload. A hostile length must not cause an unbounded read/allocation.
4. UNKNOWN_RESOURCE on an OFFER is a valid non-mutating resource terminal:
   return an explicit resource result (or a dedicated NotReady carrying the
   status) without appending state. Do not mislabel it as protocol
   corruption. MALFORMED/FATAL remain failures.
5. Correct the stale fixture label COMPILED_C_PYTHON_V5.

## 2. Exact small checker design

The current compiled_campaign is not the campaign requested by Task581: it
uses only four offers, never compares C output to dense algebra, does not
byte-compare resumed/uninterrupted state, does not exercise caps, and its two
mutations are only a manifest binding and an unauthenticated basis byte.
Replace that campaign; do not merely add PASS labels.

Use a deterministic campaign of at least 12 offers and at least two accepted
pivots. The checker owns the input primary/companion rows and an independent
dense GF(3) reducer. It must:

- speak the C wire protocol directly and compare every status, reduction
  pair, lead/lc/scale, normalized primary, and companion remainder with that
  reducer;
- invoke the Python wrapper only as a subprocess, never import it;
- independently parse its transcript/offsets/basis/leads/companion and
  compare every durable record and accepted row with the same independently
  computed expectations;
- run the identical input once uninterrupted and once with a hard kill after
  a committed checkpoint followed by resume, then compare every durable file
  and the canonical manifest byte-for-byte;
- exercise rank cap, offer cap, and exact logical-byte cap, including a
  dependent row after rank saturation;
- exercise clean CLOSE and compare the actual cursor/finalization output with
  an independent cursor calculation; and
- make at least three semantic committed-state mutants, recompute their
  manifest lengths/hashes so authentication alone passes, and show resume
  rejects them. Include a future reduction pivot, accepted lead/ID mismatch,
  and an offset interval mismatch. Mutate copies, never the baseline.

A small binary campaign file generated in the temporary directory is the
preferred wrapper CLI interface. It may contain a fixed header followed by
opaque ID, primary bytes and companion bytes per offer. The wrapper may
accept checkpoint-every/kill-after/config arguments. Keep this seconds-scale;
16 small rows are enough. Avoid a general job framework.

If no compiler is present, keep every compiled/interoperability/persistence/
cap/mutation/close gate as NOT_RUN_NO_COMPILER and return NOT_READY. Dense
reference-only checks may pass but are not production evidence.

## 3. Required reply

Run serial py_compile and all available seconds-scale checks. Report exact
sizes, SHA-256 values, commands, compiler identity, actual gate results, and
remaining omissions. End with exactly one:

~~~text
EXTERNAL_OWNER_GF3_WORKER_V7_CANDIDATE_AUDIT_REQUIRED
EXTERNAL_OWNER_GF3_WORKER_V7_NOT_READY
~~~

Candidate status requires every static path above plus a checker campaign
ready to execute under a compiler. No mathematical or A0 terminal.
