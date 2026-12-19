# Task 584 — independent adversarial audit of external-owner worker v7

## Verdict

`PASS_AFTER_REPAIR`

The external-owner split and the packed elimination kernel do not need a
redesign, but this frozen v7 is **not ready for a compiler/GHA gate**.  Several
v6 defects were repaired, yet the compiled campaign is deterministically
false before it can test them: it fails on its first dependent offer, uses a
different campaign in the wrapper, and later deadlocks on a short cap-test
frame.  Cursor/finalization is only reported by a literal `"PASS"`, and the
live owner's cursor state is itself incomplete.  The finite repairs below must
precede the one bounded compiled gate.

No Task565 integration, workflow, GHA run, production run, or implementation
repair was performed.

## Frozen receipt

| frozen input | bytes | lines | SHA-256 |
|---|---:|---:|---|
| `search/d972_external_owner_gf3_worker_v7.c` | 10,981 | 200 | `de650fc1c6667efb8feaf35015ae5c95fad2613d0716909c47a4abc1d9650500` |
| `search/d972_external_owner_gf3_worker_v7.py` | 22,827 | 412 | `13a921c5353cd59af6ab1de38e25bd7254b93abc0dfcb5d5b045aad5a1064353` |
| `search/check_d972_external_owner_gf3_worker_v7.py` | 12,460 | 226 | `2430e29f7ab9f194a023fc0a5be814a8dddaa17813fd9d9de9f0b0e060fcc800` |
| `sol/luna_reply_583_r07_external_owner_worker_v7.md` | 2,313 | 43 | `6e1fe20098340791b866fa6265a6f0078bdb8104834a09d89439a482b227699b` |

The fixed wire header is 88 bytes and the durable record header is 56 bytes.

## 1. Status and framing trace

The principal v6 repairs are present, but not terminally complete.

| status/path | frozen-v7 behavior | audit |
|---|---|---|
| `DEPENDENT` | C lines 179–183 advances only `offers` and returns reductions, zero pivot/lead/lc/scale, no primary, and an exact-width companion.  Python lines 250–251 and 273–276 enforce those shapes. | Shape repair present.  The returned companion is not checked with `packed(..., cp)`, so a hostile noncanonical byte can still be returned as a valid remainder. |
| `ACCEPTED` | C lines 185–193 normalizes, installs the pivot/map before replying, and returns pivot, lead, original lc, equal scale, and exact rows.  Python lines 252–253 and 277–282 check counts, lengths, first lead, coefficient one, lc and scale. | Core repair present.  Python must test `0 <= lead < width` before `lead_coefficient`; an all-zero row with `lead == width` currently raises `IndexError`, not the typed protocol failure.  It also never rejects response row/companion bytes above 80. |
| `UNKNOWN_RESOURCE` | Cap/rank paths at C lines 181 and 187 leave counts/basis unchanged and return zero metadata and payload lengths.  Python lines 241–244 and 267–268 expose an explicit non-appending resource result. | Correct clean offer terminal.  In particular the dependent path is reduced before the rank-cap test, as required. |
| `MALFORMED` | Count mismatch (line 152), invalid control fields (153–158), and invalid OFFER op/length fields (160–163) emit MALFORMED and terminate.  Bad magic/version/reserved bits at line 150 terminate without reading declared payload.  Noncanonical request bytes at line 165 are fully consumed before MALFORMED and may safely continue. | The unread-payload v6 desynchronization is repaired.  However, `read_full` loses the number of bytes read: a 1–87 byte header followed by EOF sets `feof`, line 149 takes the clean-EOF `break`, and the process exits 0.  Only zero-byte EOF may be clean; a partial header must be fatal/nonzero. |
| `FATAL` | The two allocation paths return zero fields and unchanged counts. | C lines 166–168 emit FATAL after `q` allocation failure but then continue the session.  Lines 189–190 likewise emit FATAL and `continue`; if primary allocation succeeded and companion allocation failed, the primary allocation is leaked.  FATAL must terminate after freeing partial allocations (or the path must be deliberately converted to a clean non-mutating resource result). |
| `STATS` / `CLOSED` | C lines 153–158 require an empty control header; Python `_stats_check` and `close` require the exact counters/zero fields, and `close` checks process exit and trailing EOF. | Static path is sound.  The independent direct check at checker line 108 checks only status and later zero fields, not the response magic/version/flags, id, or exact offer/accepted counts. |

Request `pn/cn` is checked against the configured packed widths before the C
payload read (C lines 160–164), and response `nq/pn/cn` is checked before the
Python owner's `_read_exact` (Python lines 248–255).  Those are real v7
repairs.  They are only relative bounds, however: the configured widths are
themselves unbounded, as recorded in F4 below.

## 2. Blocking defect F1 — the advertised 16-offer campaign cannot pass

There are four independent, deterministic failures.

1. In `direct_campaign`, the first dependent offer is offer 3.  Checker line
   103 compares its companion byte string `crem` with `want[6]`, which is the
   integer scale `0`; the dense companion is `want[8]`.  Thus a conforming C
   worker fails this assertion before later gates run.  Replace the branch by
   an exact comparison of zero DEPENDENT metadata, empty primary, and
   `crem == want[8]`; also compare the echoed ID and all close header/counter
   fields.
2. `rows16` at checker lines 47–50 and companions at lines 53–58 contain
   alleged trits `3` and `4`.  `pack_trits` neither rejects nor reduces them,
   while `dense` treats them as field coefficients until later `% 3`
   operations.  At offer 10 the reference records an impossible
   `lc=3`, `scale=2`, lead 2, and a normalized all-zero **accepted** row; C
   decodes packed byte 27 canonically as lead 3 with lc 1.  The reported
   `accepted_reference=3` and `dense_replay=PASS` therefore are not GF(3)
   evidence.  Require every input coefficient to be in `{0,1,2}` before
   packing and use a canonical 16-row fixture with exactly three accepted
   pivots if `origin_count=4` is retained.
3. The Python wrapper fixture at lines 383–391 interprets each pair as two
   already-packed bytes, whereas checker `rows16` interprets each pair of
   positions inside an eight-trit vector.  For example checker offer 2 packs
   to `03 00`, while the wrapper sends `00 01`.  Canonically decoding the
   wrapper's actual bytes gives accepted IDs `(1,2,9,10)` with leads
   `(0,4,1,5)`, not checker reference IDs `(1,2,10)`.  Consequently
   `parse_state(base, exp)` must fail at the second accepted basis row even if
   the direct bug is repaired.  Implement the Task583 bounded campaign-file
   interface (checker writes opaque ID plus exact packed primary/companion;
   wrapper reads it), or otherwise pin and compare the identical raw bytes in
   both processes.  Do not maintain two differently interpreted fixtures.
4. `caps.one` declares `width=12`, hence `pn=3`, but lines 177–179 pass
   three-trit rows whose packing is only one byte.  `offer` writes an 88-byte
   header declaring three bytes and then only one; C blocks waiting for two
   more bytes while the checker blocks waiting for a response.  Pad every cap
   vector to 12 trits and add exact input-length assertions in checker
   `offer` before writing.  Add finite timeouts so a framing regression makes
   the bounded checker fail rather than hang.

## 3. Blocking defect F2 — durability and cursor claims are not exercised

- Wrapper `_fixture` lines 383–401 never calls `cursor` or `finalize` and does
  not print either result.  Checker lines 195–197 simply return
  `"cursor_final":"PASS"`.  Remove that literal, call both methods, parse the
  subprocess JSON, and compare every cursor field with an independently
  calculated origins-first/FIFO cursor.  Use a canonical schedule satisfying
  `offers = origin_count + 4*accepted` (the natural 16-offer choice is
  `origin_count=4`, `accepted=3`).
- Fresh accepted offers are never appended to `self._accepted_ids` in
  `_append_record` (Python lines 296–311).  Only resume parsing populates that
  list.  An uninterrupted cursor therefore omits every accepted source ID.
  Append `oid` exactly when an ACCEPTED record is successfully appended.
  Moreover, cursor lines 348–358 manufacture pivot/source/actor zero while
  origins are incomplete whenever an accepted ID exists; gate those three
  fields on `origin_complete` and keep `fifo_exhausted=False` until then.
- Checker `parse_state` lines 136–138 compares only `(id,status,q)` with the
  dense result.  It does not compare durable pivot/lead/lc/scale, and its own
  parser does not bind the recorded lead to the normalized basis lead.  Build
  the expected transcript, offsets, basis, companion and leads bytes from the
  independent dense result and compare them exactly (including normalized
  coefficient one), in addition to the existing uninterrupted/resume
  byte-for-byte comparison.
- The `future` mutation writes at transcript offset 56.  Because offer 1 has
  `nq=0`, offset 56 is the next record's magic, not a reduction code.  It is
  syntactic corruption.  The offset mutation is likewise a structural
  interval break; only the leads-ID case is a semantic cross-binding attack.
  Locate a record with `nq>0` through the independently parsed offsets and
  mutate an actual two-byte code to a future pivot without changing framing,
  retain authenticated lead/ID and offset-interval mismatches, and add a third
  well-framed record/basis metadata mismatch.  Recompute all affected hashes
  and show each rejection for its intended invariant.

The hard-kill scheme itself is well chosen: generation 1 commits four offers,
the kill after offer 6 leaves a provisional suffix, resume authenticates the
four-offer prefix and truncates the suffix, and the intended final comparison
covers all six durable files.  It cannot supply evidence until the fixture and
parser defects above are fixed.

## 4. Blocking defect F3 — configured bounds and resume memory are not bounded

C accepts arbitrary 64-bit `width` and `companion-width` at lines 136–143.
The map multiplication, packed-row casts, state-file products at line 96, and
accepted charge additions at lines 185–187 are not checked for `size_t` or
`uint64_t` overflow.  This can turn a nominally bounded service into a small
allocation followed by width-sized writes/loops.  Pin explicit maxima covering
the v455 envelope (36,288 primary trits, 48,384 companion trits, rank below
4,096) and use checked conversion, multiplication and addition before every
allocation/file-length calculation.  Mirror the same limits in
`OwnerSession.__init__`.

On resume, `_resume_manifest` hashes all declared prefixes before
`_parse_prefix` discovers counts (Python lines 126–134), while `_parse_prefix`
never rejects `offers > offer_cap` or `logical_bytes > byte_cap`.  Validate
types, `offers <= offer_cap`, `accepted <= rank_cap`, each declared length,
`sum(lengths) == logical_bytes <= byte_cap`, and all length products before
opening/hashing the prefixes.

Fresh generation zero also publishes its manifest at lines 87–97 without
fsyncing the newly created data files and initial zero offset.  Fsync those
streams before `_publish_manifest`, just as `checkpoint` does, so a published
initial manifest cannot outlive the data it authenticates.

Finally, `_parse_prefix` retains `offset_values`, `seen_ids`, and every decoded
record/reduction list in `_records` (lines 152–169 and 204), although
`_records` is never consumed.  This duplicates an offer-sized/transcript-sized
committed prefix in Python memory.  Validate offsets and transcript in
lockstep, rely on strict increasing IDs instead of `seen_ids`, discard each
reduction list after validation, and retain only `_accepted_ids` (bounded by
rank).  The C-side normalized basis/companion retention is the intended
transient matrix and is about 64 MB at the v455 grade-two cap; the fixed
width-8 checker fixture does not scale with the production mother space.

## 5. What actually ran

The only local executions were seconds-scale, non-compiled checks:

```text
python -B -m py_compile search/d972_external_owner_gf3_worker_v7.py search/check_d972_external_owner_gf3_worker_v7.py
exit 0; wall 0.219643 s

python -B -u search/check_d972_external_owner_gf3_worker_v7.py
exit 0; wall 0.142784 s; checker-internal seconds 0.030708
```

The checker printed:

```json
{"accepted_reference": 3, "caps": "NOT_RUN_NO_COMPILER", "close_cursor": "NOT_RUN_NO_COMPILER", "compiled_campaign": "NOT_RUN_NO_COMPILER", "compiled_service": "NOT_RUN_NO_COMPILER", "compiler": "NONE", "dense_replay": "PASS", "durable_state": "NOT_RUN_NO_COMPILER", "offers": 16, "pure_fixture": "DENSE_REFERENCE_ONLY", "record_header_bytes": 56, "seconds": 0.030708, "semantic_mutations": "NOT_RUN_NO_COMPILER", "wire_header_bytes": 88}
```

No `cc`, `gcc`, `clang`, `clang-cl`, `cl`, `zig`, or `tcc` was found on PATH;
the additional common LLVM/MSVC-BuildTools/MSYS2/MinGW paths checked were
also absent.  Thus every C,
interoperability, persistence, cap, mutation, close and cursor gate is
`NOT_RUN_NO_COMPILER`.  The unconditional reference-only `dense_replay` label
cannot be promoted, especially because its inputs are not canonical trits.

After the three bounded repair groups above, one compiler-backed,
timeout-bounded execution of the corrected campaign is the next admissible
gate.  Nothing here establishes a grade result, compatible lift, A0, fake, or
Ihara conclusion.  `verified=false`.
