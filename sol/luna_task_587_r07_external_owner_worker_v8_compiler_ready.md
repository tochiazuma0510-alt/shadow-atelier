# Luna Task 587 — external-owner worker v8, one compiler-ready repair

Author: Sol / 2026-09-03

## 0. Scope and stop rule

Read Task583, Luna583, Task584 and its final reply completely.  Freeze v7.
Make one bounded v8 repair of the defects *enumerated below only*.  Do not
redesign the owner, integrate Task565, edit a workflow, launch GHA or a real
grade, touch v220, or use git.  Write only:

1. `search/d972_external_owner_gf3_worker_v8.c`
2. `search/d972_external_owner_gf3_worker_v8.py`
3. `search/check_d972_external_owner_gf3_worker_v8.py`
4. `sol/luna_reply_587_r07_external_owner_worker_v8.md`

Keep the v7 formats and ownership split; change magic/version/schema to v8.
The goal is one honest compiler-ready seconds-scale gate, not a framework.

## 1. Production protocol repairs

1. C must distinguish zero-byte clean EOF from a partial 88-byte header.
   Partial header EOF/error exits nonzero.  After FATAL, free the partial
   current allocation and terminate; do not continue the service.  A fully
   consumed noncanonical OFFER body may return MALFORMED, but terminate as
   well for a single fail-closed rule.
2. Pin C configuration maxima covering the audited v455 envelope:
   `width <= 36288`, `companion_width <= 48384`, `rank_cap <= 4095`.
   Reject zero/nonmultiples of four as before.  Use checked conversion,
   multiplication and addition before allocation, state-file length products,
   and charge calculation.  Mirror these exact maxima in Python.
3. Before reading any response body, retain v7's `nq/pn/cn` bounds.  Then
   validate returned primary and companion packed bytes (`<=80`).  On ACCEPTED
   check `0 <= lead < width` before indexing and require coefficient one.
   DEPENDENT keeps zero metadata, no primary, and an exact canonical companion.
4. Before hashing a resume prefix, Python must validate all scalar types and
   ranges, `offers <= offer_cap`, `accepted <= rank_cap`,
   `accepted <= offers`, every known length product, exact offsets/basis/
   companion/leads lengths, and `sum(lengths)==logical_bytes<=byte_cap`.
   At generation zero fsync the newly created streams and initial offset before
   publishing the manifest.
5. Stream resume validation in offset/transcript lockstep.  Strictly increasing
   IDs already imply uniqueness: remove `seen_ids`.  Do not retain `_records`
   or decoded reduction lists after checking them.  Retain only
   `_accepted_ids`, bounded by rank.  On every fresh ACCEPTED append its `oid`
   exactly once.  While origins are incomplete, cursor must not manufacture a
   next pivot/source/actor; after completion use the existing FIFO formula.

## 2. One identical, canonical 16-offer campaign

The checker is the sole campaign owner.  It writes one small canonical JSON
or binary campaign in the temporary directory containing exact IDs, packed
primary bytes, packed companion bytes, width 8, companion width 8, and
`origin_count=4`.  The wrapper reads that same file under `--fixture`; do not
hard-code a second interpretation.

Use only trits in `{0,1,2}` and assert this before packing.  Choose 16 rows of
rank exactly three, with accepted IDs exactly `(1,2,10)` and with
`offers = 4 + 4*3 = 16`; for example:

```text
1:e0, 2:e1, 3:2e0, 4:2e1,
5:e0+e1, 6:0, 7:2e0+e1, 8:e0+2e1,
9:0, 10:e2, 11:2e2, 12:e0+e2,
13:e1+e2, 14:e0+e1+e2, 15:2e0+2e1+2e2, 16:0.
```

Use canonical companion trits as well and include nonzero dependent
remainders.  The independent dense reducer must consume the same vector list;
the wrapper receives only the campaign's exact packed bytes.

Repair the direct DEPENDENT comparison: check echoed ID, counters, zero
metadata, empty primary, and `companion == want[8]` (not integer `want[6]`).
For ACCEPTED compare every field.  Check complete magic/version/flags/id/
counters/zero payload fields for STATS and CLOSE.  Assert exact input byte
lengths before every direct wire write and impose a finite per-response
deadline so a framing regression fails instead of hanging.

For cap fixtures, pad all rows to the declared 12-trit width (three bytes).
Exercise:

- rank cap with two accepts, then one dependent at full rank, then one new
  independent returning UNKNOWN_RESOURCE;
- offer cap; and
- exact logical-byte cap (81 remains below the first width-12 accepted charge
  of 83 when logical starts at zero).

## 3. Durable, mutation, and actual cursor evidence

From the independent dense result, construct and byte-compare the expected
transcript, offsets, basis, companion and leads streams.  Compare durable
`pivot/lead/lc/scale` as well as ID/status/reduction pairs and normalized lead
coefficient one.  Run the same campaign uninterrupted and after a hard kill
following the four-offer checkpoint (kill after offer 6); resume and compare
all six durable files including canonical manifest byte-for-byte.

The wrapper must actually call `cursor(4)` and `finalize(4)` and print their
structured values.  The checker parses that subprocess output and compares
every field against an independently calculated cursor.  Delete every literal
`cursor_final: PASS` not backed by this comparison.

On copies of the committed baseline, rehash the manifest after at least these
four distinct changes and require resume rejection:

1. locate a real record with `nq>0` through offsets and change an actual pair
   code to a future pivot without changing framing;
2. make a valid-width accepted lead/ID cross-binding mismatch;
3. make an offset interval mismatch; and
4. make a well-framed accepted record/basis metadata mismatch.

The first mutation must not overwrite a record magic byte.  Report the actual
rejection count, not a constant PASS label.

## 4. Checks and reply

Run serial `py_compile` and the checker.  With no local compiler, the checker
must still return quickly, label dense work reference-only, and mark every
compiled/interoperability/durable/cap/mutation/close/cursor gate
`NOT_RUN_NO_COMPILER`.  Do not claim readiness from that run alone.

Report commands, outputs, file sizes and SHA-256 values.  End with exactly:

```text
EXTERNAL_OWNER_GF3_WORKER_V8_CANDIDATE_AUDIT_REQUIRED
```

if every static path is implemented and the checker is ready for one bounded
compiler-backed run; otherwise end `EXTERNAL_OWNER_GF3_WORKER_V8_NOT_READY`
and name the remaining blocker.  No mathematical/A0 terminal follows.
