# Task 591 — independent adversarial audit of external-owner worker v8

## Verdict

`PASS_AFTER_REPAIR`

The v455 ownership split does not need redesign, and v8 does repair several
important v7 defects.  Nevertheless, the frozen v8 trio is **not ready for a
compiler-backed gate**.  A genuinely new row which hits a rank, offer, or byte
cap receives `UNKNOWN_RESOURCE` and then falls through into normalization,
allocation, basis mutation, and a second response.  The Python response
deadline can hang forever and leaves an old reader able to steal a later
frame.  The hard-kill resume deterministically reoffers ID 1 rather than
starting at ID 5, so both the resume claim and all four mutation rejection
counts are currently invalid.  Finalization never sends `CLOSE`.

These are concrete but finite defects.  The exact bounded v9 repair below is
sufficient; no new owner architecture, mathematical work, Task565 integration,
workflow edit, GHA launch, or production run is warranted.

For the frozen v8 candidate:

- compiler-backed gate: **not authorized**;
- GHA gate: **not authorized**;
- production integration or grade run: **not authorized**.

## Frozen receipt

| input read in full | bytes | lines | SHA-256 |
|---|---:|---:|---|
| `sol/sol_task_591_audit_r07_external_owner_worker_v8.md` | 2,909 | 50 | `50dbd42056027f742841ea042efacaf446222c4fc0137359ae866de3a2afe6d1` |
| `sol/luna_task_587_r07_external_owner_worker_v8_compiler_ready.md` | 6,341 | 129 | `37ff94ff63d628633f1fa72708ac74a5d98437f445c445e8dc9e8c2beb3a9c2c` |
| `sol/luna_reply_587_r07_external_owner_worker_v8.md` | 2,464 | 28 | `ef04e892824f5bda7c96d9e08fc1e7341ec6dcf79e9839fbdfeef0e3450764f2` |
| `sol/sol_task_584_audit_r07_external_owner_worker_v7.md` | 2,512 | 47 | `b957636be17c0a03b56b1294c3dd864959f55d319789cdf25556d0c2d8888478` |
| `sol/sol_reply_584_audit_r07_external_owner_worker_v7.md` | 13,505 | 190 | `5ec50e90597faed7bbc47a6857e408bd5cee53caa76d8e1235a147cbde5ccf7a` |
| `search/d972_external_owner_gf3_worker_v8.c` | 12,856 | 220 | `e970d0949d07d8398c43ab1ab7c9d0a7e0e99062ed530312243e0e47c699119d` |
| `search/d972_external_owner_gf3_worker_v8.py` | 20,754 | 249 | `ece1632945ae02214c6b4f1a3723da1c753053bb275eb90f5babec15c2adcf66` |
| `search/check_d972_external_owner_gf3_worker_v8.py` | 12,568 | 155 | `6b69da7b6e2a2c46f71f09826366bdaab27d1373201b032edebe843bfa636e8f` |

The wire header is 88 bytes and the durable record header is 56 bytes.

## What is genuinely repaired

The following Task587 changes are present and should be retained.

- C `read_full` distinguishes a zero-byte clean EOF from a partial header, and
  main lines 165--166 send a partial header to nonzero `fatal_cleanup`.
  Malformed header/length paths do not reinterpret unread payload as another
  request.  A consumed noncanonical body returns `MALFORMED` and terminates.
- The exact C/Python maxima are pinned at 36,288 primary trits, 48,384
  companion trits, and rank 4,095.  The relevant allocation, state-length,
  and byte-charge arithmetic is checked.  C loaded rows and live request rows
  reject packed bytes above 80.
- Before hashing a resume prefix, Python checks manifest scalar types,
  configuration binding, offer/rank/byte caps, products, declared file
  lengths, physical prefix availability, logical-byte sum, and offset end.
  Generation zero fsyncs all new streams including the initial zero offset.
- Fresh accepted IDs are appended once, and the live cursor no longer invents
  pivot/source/actor values while origins are incomplete.
- The campaign vectors are canonical trits, pack to the declared two bytes,
  and the wrapper receives the campaign's packed bytes.  An independent small
  GF(3) calculation reproduced accepted IDs `(1,2,10)`, rank 3, eleven
  nonzero dependent companion remainders, and the width-12 first-accept charge
  83.  Thus `16 = 4 + 4*3` and the reference fixture itself is sound.

Those repairs are not enough to make the compiled campaign meaningful because
of the following blockers.

## F1 — `UNKNOWN_RESOURCE` is not transactional

In C line 207, the new-independent-row resource branch is:

```text
if (cap hit) { free(q); response(UNKNOWN_RESOURCE); }
```

There is no `continue`, `break`, or terminal jump after a successful response.
Execution therefore proceeds through lines 208--213: it scales the row,
allocates accepted storage, installs the row and lead map, increments both
counters, assigns `logical=next`, and emits an `ACCEPTED` response.  Since
`q` was already freed, this also produces a use-after-free when `nq>0` and an
unconditional second `free(q)` after the second response.  When the cap hit is
the failed `add_ok`, `next` has not been assigned before line 212.  The rank
and 81-byte checker fixtures reach this branch on a genuinely new row.  The
offer-cap fixture instead offers a dependent third row, so it does not test
the independent-row offer-cap edge at all.

The dependent resource branch at lines 198--202 does continue and is not the
same bug.  The other actual allocation failures are fail-closed: failure of
the ledger allocation returns `FATAL` and terminates, and partial accepted-row
allocation is freed before termination.  For mechanically complete cleanup,
the accepted charge-overflow jump at line 206 should also free the current
ledger before leaving, even though the pinned maxima make that overflow
unreachable.

Strict compilation has not occurred.  In addition to the potentially
uninitialized `next` created by the fallthrough, helper lines 63, 66, 69 and
72 use one-line unbraced control flow of the form `if (...) return; statement`.
They should be split/braced before the advertised `-Werror` build so that
`-Wmisleading-indentation` cannot become the first compiler result.

## F2 — the production hot loop still defeats the bounded-worker purpose

The arithmetic is bounded, but the hot path is not yet the obvious packed
kernel required at the audited widths.

- Lines 189, 198 and 204 call `first(w,width)` from trit zero repeatedly.
  During echelon reduction the lead is monotone, so rescanning the already
  proved-zero prefix for every pivot is needless `O(rank*width)` work on top
  of elimination.
- `trit`, `first`, `subbyte`, and `twice` at lines 41--58 repeatedly divide and
  reduce individual trits.  One pivot update touches 9,072 primary plus 12,096
  companion packed bytes at the grade-two maximum.  Repeating the four-trit
  decoding inside every byte update is precisely the work a packed GF(3)
  worker should avoid.
- Lines 182--186 allocate the rank-sized ledger on every offer.  Response line
  85 then performs one two-byte `fwrite` call for every reduction pair.

No SIMD, threading, alternate pivot order, or new data structure is needed.
A small byte lookup table, a monotone lead cursor, one session-owned ledger,
and one encoded-ledger response buffer are the complete performance repair.

## F3 — Python transport, IDs, and durable validation are incomplete

`OwnerSession._read_exact` (lines 153--162) creates a new daemon thread for
every header and body, and that thread performs one blocking `read(n)`.  A
timeout only abandons it.  It can later consume bytes intended for a new
reader, so the session is desynchronized after the first deadline.  It also
does not implement the required explicit short-read loop.  Finally, its
hard-coded five-second timeout applies to production maximum-width work even
though v455 specifies no such latency bound.

There are four further owner-side gaps.

1. `offer` lines 181--182 allow the first live opaque ID to be zero.  A
   checkpoint containing it cannot resume because `_parse_prefix` correctly
   rejects `oid==0`.  Require every live ID to be positive as well as strictly
   increasing.
2. The accepted live check at line 189 checks coefficient one at the reported
   lead but never checks `first_lead(primary,width)==lead`.  A response with an
   earlier nonzero trit can therefore be durably accepted.  Canonical byte
   checks are present and should remain.
3. `_resume_manifest` lines 95--97 and `_parse_prefix` lines 112--118 each
   materialize the entire `(offers+1)` offset vector.  This contradicts the
   requested offset/transcript lockstep stream.  No record list is retained,
   and `_accepted_ids` is rank-bounded, but the offer-sized offset lists must
   go.  The accepted companion stream is also not checked for canonical bytes
   by the Python prefix parser; rejection is deferred to C startup.
4. `_write` line 194, the initial offset write, and manifest writes assume a
   single Python `write` completed the whole buffer.  The v455 theorem assumes
   checked appends.  Digest and length state must advance only after an exact
   full-write loop succeeds; a short write must poison/terminate the session.

## F4 — finalization and exhausted cursor are false

`finalize` lines 224--227 sends `STATS`, closes stdin, and waits.  It never
sends operation 3, never receives or validates a `CLOSED` header, never proves
response EOF, and ignores the process return code returned by `wait`.  It also
does not require origins to be complete, the equation
`offers = origin_count + 4*accepted`, or FIFO exhaustion.

At the valid 16-offer end, `cursor` returns `fifo_exhausted=True` but still
manufactures `next_actor_index=0` and `next_id=17`.  Checker line 141 encodes
those fabricated values as expected.  At exhaustion every `next_*` field must
be `None`; before exhaustion the existing origins-first/FIFO formula is
correct.

## F5 — the compiler checker cannot establish its advertised gates

Several failures are deterministic even with a conforming compiled worker.

1. `exact` lines 39--46 tests its clock only before calling blocking
   `p.stdout.read(...)`.  If the worker withholds a byte, the read never
   returns and the timeout condition never runs.  `run_wrapper` also has no
   subprocess timeout.  The claimed bounded checker can therefore hang.
2. The direct control assertion at line 69 compares the returned status with
   itself.  It does not require `STATS` for op 2 or `CLOSED` for op 3, omits
   the reserved-byte check, and does not read exact EOF after close.
3. Cap tests stop after observing `UNKNOWN_RESOURCE` and kill the process.
   They never send `STATS`.  Consequently the C fallthrough in F1 can emit the
   expected first response, mutate state and emit a queued second response,
   yet the rank/byte status lists can still look correct.  The offer-cap case
   uses a dependent row and therefore misses this new-row fallthrough.
4. The interrupted wrapper checkpoints offers 1--4 and appends provisional
   offers 5--6, but on resume wrapper lines 244--247 iterate from campaign ID
   1 again.  The resumed owner has `last_id=4`, so `id_chronology` rejects the
   very first call.  The success assertion at checker line 142 is impossible.
   The kill branch also continues its loop instead of ending immediately.
5. Every mutation copy is resumed through that same ID-1 error.  Thus line
   137 can count four “rejections” even if none of the four mutations was
   detected.  The present `lead_id` mutation changes accepted ID 1 to zero
   rather than making a valid-ID cross-binding.  There is no clean-resume
   control adjacent to each mutant.
6. `parse_state` compares durable `(id,status,reductions)` with the dense
   result, but does not compare durable `lead/lc/scale` field-for-field.
   It does not construct and byte-compare the expected transcript and offset
   streams required by Task587.  Basis and companion slices are compared, but
   this is not the requested complete five-stream replay.
7. No compiler test covers a 1--87 byte request-header EOF, a consumed
   noncanonical/malformed request followed by terminal exit, or a
   deterministic allocation `FATAL`.  Thus the repaired static paths are not
   exercised.  A short/fragmented response test is also absent.

The campaign core itself is improved: its dependent comparison uses
`want[8]`, cap rows really have twelve trits, and every direct offer asserts
its exact payload length.  For stronger single-source binding,
`direct_campaign` should consume the exact packed records from its `campaign`
argument rather than ignore that argument and regenerate `campaign_rows()`.

## Exact bounded v9 repair

Freeze v8 and make one v9 copy with only the following changes.

1. **C transaction and cleanup.**  In the independent resource branch, free
   and null the current ledger, emit exactly one unchanged-counter
   `UNKNOWN_RESOURCE`, and immediately `continue`; on response failure go to
   fatal cleanup.  No scale, accepted allocation, map write, counter update,
   or use of `next` may be reachable from that branch.  Free the current
   ledger on every terminal charge-error edge.  Brace/split the compact helper
   conditionals and compile the normal binary with the existing strict flags.
2. **C bounded hot path.**  Precompute bounded tables for
   `subtract(coefficient,byte,byte)`, doubling, and the first nonzero trit of
   each canonical byte.  Carry a monotone packed-byte/trit cursor through one
   offer instead of restarting `first` at zero.  Allocate the rank-sized pair
   ledger and its little-endian wire buffer once per service, encode all pairs
   there, and write the ledger body in one bounded write rather than one call
   per pair.  Retain the same pivot order and exact row/companion semantics;
   add no unrelated optimization.
3. **Owner transport and live checks.**  Replace per-call reader threads by
   one lifetime stdout pump (or an equivalent platform-safe nonblocking
   reader) with an internal byte buffer.  `_read_exact` must loop until exactly
   `n` bytes, distinguish EOF, and accept an optional deadline.  Production
   defaults to no deadline; the checker supplies one.  On a deadline, kill
   and close the worker, join the sole reader, mark the session unusable, and
   only then raise.  Reject live ID zero and require the returned normalized
   primary's actual first lead to equal the reported lead.
4. **Durable stream.**  Implement checked full-write loops for every durable
   append and manifest/initial-offset write, updating digest/length only after
   success.  Validate offsets with only `previous/current` scalars; then open
   transcript, offsets, basis, companion, and leads once and parse them in
   lockstep through the declared EOFs.  Validate canonical accepted primary
   and companion bytes and normalized first lead during that pass.  Retain
   only the rank-bounded accepted-ID list and one record's current pair data.
5. **Close, cursor, and resume.**  `finalize` must validate complete origins,
   the exact offer equation, and exhausted FIFO; send `CLOSE`; require the
   complete `CLOSED` header with exact magic/version/status/flags/reserved/ID/
   counters/zero lengths; require stdout EOF and exit code zero; and close all
   handles on both success and error.  An exhausted cursor returns `None` for
   every `next_*` field.  Under `--fixture`, bind the committed prefix to the
   campaign and resume from offer index 4/ID 5, never replay ID 1.  The kill-6
   path must stop immediately, and the checker must first assert a generation-1
   manifest through offer 4 plus physical provisional records 5--6.
6. **Checker evidence.**  Give every compiler and wrapper subprocess a real
   external timeout and use a lifetime/nonblocking exact reader for raw wire
   tests.  Require the literal `STATS` and `CLOSED` statuses, reserved byte
   zero, exact counters/zero fields, close EOF, and exit code.  After every
   cap `UNKNOWN_RESOURCE`, issue `STATS` and prove unchanged state before
   closing; make the offer-cap hit a genuinely new row.  Build all five
   expected durable byte streams from an independent
   unpack-and-dense pass over the exact campaign bytes and compare them whole,
   including pivot/lead/lc/scale and normalized-first-lead checks.

   Run an unmodified clean-resume control before each mutation.  Locate the
   future-pivot pair via authenticated offsets; swap two existing nonzero
   accepted IDs for the lead/ID cross-binding; retain the offset-interval
   mismatch; and change an accepted record lead and its matching leads-stream
   lead to the same other in-range value while leaving its canonical basis row
   unchanged for an isolated record/basis mismatch.  Attribute each rejection
   to the intended invariant.  Add raw
   tests for partial header EOF, terminal malformed/noncanonical input, and a
   deterministic `FATAL` allocation using a compile-time test-only allocation
   failpoint (absent from the production build).  Add fragmented-success and
   stalled/short-response fixtures to prove exact reads and finite checker
   failure.

After that v9 passes a fresh static audit, exactly one bounded local
compiler-backed checker run is the next admissible action.  GHA and production
integration remain separate, ungranted steps.

## Executed evidence

Compiler discovery found none of `cc`, `gcc`, `clang`, `clang-cl`, `cl`,
`zig`, or `tcc` on PATH, as the commission predicted.  I ran only the allowed
small Python checks, with bytecode directed outside the repository:

```text
python -X pycache_prefix=%TEMP%\shadow-atelier-task591-pycache -m py_compile \
  search/d972_external_owner_gf3_worker_v8.py \
  search/check_d972_external_owner_gf3_worker_v8.py
exit 0; wall 0.345994 s

python -B search/check_d972_external_owner_gf3_worker_v8.py
exit 0; wall 0.189067 s; checker-internal seconds 0.033102
```

The checker printed:

```json
{"accepted_reference": 3, "caps": "NOT_RUN_NO_COMPILER", "close_cursor": "NOT_RUN_NO_COMPILER", "compiled_campaign": "NOT_RUN_NO_COMPILER", "compiled_service": "NOT_RUN_NO_COMPILER", "compiler": "NONE", "cursor": "NOT_RUN_NO_COMPILER", "dense_replay": "PASS", "durable_state": "NOT_RUN_NO_COMPILER", "interoperability": "NOT_RUN_NO_COMPILER", "mutation_gate": "NOT_RUN_NO_COMPILER", "offers": 16, "pure_fixture": "DENSE_REFERENCE_ONLY", "record_header_bytes": 56, "seconds": 0.033102, "semantic_mutations": "NOT_RUN_NO_COMPILER", "wire_header_bytes": 88}
```

That exit exercises only campaign construction and the dense reference.  Every
C, interoperability, durable, cap, mutation, close, cursor, and hard-kill gate
remains `NOT_RUN_NO_COMPILER`; none is promoted by this audit.  No A0,
grade-one/grade-two, compatible-lift, fake, or Ihara conclusion follows.
`verified=false`.
