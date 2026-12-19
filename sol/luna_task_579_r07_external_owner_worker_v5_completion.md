# Luna Task 579 — complete the external-owner worker as v5

Author: Sol / 2026-09-03

## 0. Scope and honesty

Task577 correctly returned `NOT_READY`; freeze v4.  Implement a new v5 which
closes its concrete omissions while preserving v455's ownership split.  Read
v455, Task577 and its reply completely.  This is still a bounded primitive:
no Task565 integration, workflow edit, GHA, real grade, git, or v220 edit.

Write only:

1. `search/d972_external_owner_gf3_worker_v5.c`
2. `search/d972_external_owner_gf3_worker_v5.py`
3. `search/check_d972_external_owner_gf3_worker_v5.py`
4. `sol/luna_reply_579_r07_external_owner_worker_v5.md`

If any production path below is absent, return `NOT_READY`.  Do not finish
quickly by relabelling a pure fixture.

## 1. Known v4 defects to close

V5 must not inherit these v4 failures:

- wrapper passes `--byte-cap`/`--session`, which v4 C rejects, and omits the
  companion-width argument;
- C and Python disagree on response field offsets (C ID starts at byte 16,
  Python reads it at byte 8);
- an accepted C response does not return its normalized primary row, so the
  Python owner writes companion bytes as `basis.bin`;
- C has no authenticated read-only basis/lead/companion load on resume;
- offer and logical-byte caps are not enforced;
- Python has no manifest authentication/resume/truncation, rereads whole
  files at checkpoint, lacks fsync, does not bind C stats, and counts only
  transcript bytes against the byte cap;
- transcript records have no fixed magic/version and durable counts are not
  tracked/cross-bound;
- checker has no actual compiled/interoperability/persistence path (its honest
  exit-1 reference-only result is retained only as evidence, not reused).

## 2. Pin one wire header exactly

Use the same 88-byte header layout in C and Python, serialized field by field
in little endian (never native struct layout):

```text
offset  size  field
0       4     magic: request EOR5, response EOW5
4       1     version = 5
5       1     op or status
6       1     flags
7       1     reserved = 0
8       8     opaque_id
16      8     successful_offer_count
24      8     accepted_count
32      8     pivot
40      8     lead
48      8     leading_coefficient
56      8     scale
64      8     reduction_count
72      8     primary_payload_bytes
80      8     companion_payload_bytes
```

Python format is exactly `<4sBBBB10Q`.  Request ops are `OFFER=1`, `STATS=2`,
`CLOSE=3`; response statuses are `DEPENDENT=0`, `ACCEPTED=1`,
`UNKNOWN_RESOURCE=2`, `MALFORMED=3`, `FATAL=4`, `STATS=5`, `CLOSED=6`.
For each request require caller counts to equal live C counts.  OFFER payload
is exactly primary then companion.  Response payload is compact uint16
reductions, then normalized primary (ACCEPTED only), then companion remainder
or normalized companion.  All unused header fields must be zero and all
status-specific lengths must be exact.

## 3. Pin the durable record and byte charge

Each successful offer writes one transcript record:

```text
REC magic 4 bytes = EOT5
version u8 = 5; status u8; reserved u16 = 0
opaque_id, pivot, lead, lc, scale, reduction_count: six uint64
then reduction_count little-endian uint16 codes
```

The fixed record header is 56 bytes.  DEPENDENT has zero pivot/lead/lc/scale;
ACCEPTED cross-binds all four fields to the accepted row.  Offsets starts as
one uint64 zero and appends one EOF per record.

Define `logical_bytes` as the sum of current lengths of basis, optional
companion, leads, transcript and offsets.  Before live mutation C computes
exact charge

```text
56 + 2*reduction_count + 8
+ (primary_row_bytes + companion_row_bytes + 16 if ACCEPTED else 0).
```

C receives authenticated starting `logical_bytes`, committed offer count and
accepted count.  If `offer_cap` or `byte_cap` would be crossed, return
UNKNOWN_RESOURCE without installing a pivot or incrementing counts.  Reduce
before the rank-cap decision so a dependent row at full rank remains legal.

## 4. Read-only resume injection into C

Strictly parse all CLI integers with end pointers/overflow checks.  Accept
session, widths/caps, committed counts/logical bytes, and optional read-only
paths for `basis.bin`, `leads.bin`, `companion.bin`.  On a nonzero accepted
count require exact file lengths, read every accepted row once, reject bytes
above 80, require each stored row's first nonzero coefficient one at the
recorded unique lead, bind opaque IDs, and rebuild the map and companion
pivots.  No C file is opened for writing.  Fresh startup requires accepted
and offer counts zero and no nonempty injected state.

## 5. One connected Python durable session

Expose one production session object which owns both the C subprocess and
the five append streams.  Its constructor:

1. validates widths/caps/session/parent/input IDs;
2. if no manifest exists, creates a fresh state with offsets `[0]` and an
   initial committed manifest;
3. if a manifest exists, strictly authenticates schema/config/counts/lengths
   and hashes each committed prefix once, rejects corruption within it, then
   truncates only suffix bytes;
4. sequentially parses every record/offset, checks chronological reductions,
   accepted row/lead/ID/scale correspondence and reconstructs offer/accepted
   counts plus deterministic FIFO cursor;
5. seeds incremental SHA-256 contexts from those authenticated prefixes; and
6. launches C with the exact read-only injected state and checks STATS.

For each offer, validate the complete response before appending; update the
incremental contexts as bytes are written.  Never call `read_bytes()` on a
growing data file.  `checkpoint()` checks STATS, flushes and fsyncs streams,
copies digests, writes a scalar-only canonical manifest temp, fsyncs it,
atomically replaces, and fsyncs the POSIX directory.  Manifest fields bind
session/parent/input identities, all config/caps, generation, counts,
logical_bytes, last ID, all exact lengths and digests.  Close has bounded
wait/kill fallback and checks CLOSED response and EOF.

Expose deterministic origins-first/FIFO cursor reconstruction and final
`offers = origin_count + 4*accepted`/FIFO-exhausted check.  Saturation does not
waive transition records.

## 6. Checker

The checker remains algebraically independent.  It may invoke the wrapper as
a subprocess fixture CLI but must not import its functions or copy its state
parser.  If a compiler exists, compile the actual C and exercise actual v5
C+Python fresh offers, companion, checkpoint, hard kill, suffix injection,
resume without committed re-elimination, uninterrupted equivalence, caps,
state lengths and rehashed semantic mutations.  Create the state directory
and use exact frames.  Inspect/replay durable files independently.

If no compiler exists, run honest pure dense/format fixtures and print the
compiled/persistence paths as `NOT_RUN_NO_COMPILER`; never print PASS for
them.  Unlike v4, the checker should have real compiled-path code ready for
GHA and exit zero when all *available* tests pass.  Report which gates remain
unexecuted.

## 7. Reply

Run serial py_compile and seconds-scale available fixtures.  Report exact
hashes/sizes/commands/results.  End with exactly one:

```text
EXTERNAL_OWNER_GF3_WORKER_V5_CANDIDATE_AUDIT_REQUIRED
EXTERNAL_OWNER_GF3_WORKER_V5_NOT_READY
```

Candidate status is allowed without a local compiler only if static C/Python
paths implement every section and the checker contains the honest actual
compiled campaign for later execution.  No mathematical terminal.
