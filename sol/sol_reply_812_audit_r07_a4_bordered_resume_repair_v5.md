# Sol reply — Task812 hostile audit of A4 bordered-resume repair v5

## Executive ruling

The v5 candidate is not dispatchable.  Its first production-path failure is in
`search/d972_r07_word_independent_successor_kernel_v30.py::_reconcile_base_archive`.
On the commissioned fresh physical root with an already nonempty ordinary B
owner, `direct_restore` takes that routine (lines 700--718).  After hashing the
841 MB archive, the routine initializes archive chronology with
`record_count = event_count = dual_count = 0`, the *final* `oracle.epoch`, and
an empty semantic state (lines 1117--1118).  The authenticated archive instead
starts at the independently captured row-27 origin/prefix.  Thus the first
real shard fails `v30:base_before_state` (lines 1141--1146), before the first
complete HEAD comparison and even when there are zero local shards.

This is not a hypothetical optimization issue.  The frozen v36 replay starts
the base state from the ordinary-origin record/event/dual lengths, origin
epoch, and origin semantic counters (`crosscheck/...v36.py`, lines 429--450).
Moreover `BASE_ACCEPTED=112355`, so the final oracle epoch used by v30 is after
the archive's accepted-record hash chain, not the first shard's origin epoch.
The v30 fixture hides the error by declaring its one archive entry's
`epoch_before` to be the already advanced `seed_epoch` (lines 1565 and
1606--1611), while simultaneously declaring zero before-counts.

The smallest bounded repair for this first blocker is to pass the authenticated
`_row27_origin` into the physical store before `direct_restore`; check its
record/event IDs against the corresponding prefix of the final ordinary
record/event bodies; initialize record/event/dual cursors, epoch, and semantic
counters from that origin; and compare archive additions beginning at those
prefix cursors.  Increment the record and event cursors immediately for each
accepted entry.  The latter is necessary because lines 1180--1185 currently
compare every accepted entry in one shard to the same oracle ordinal and only
advance the cursors after the whole shard (line 1202).  Since 112355 accepts
are distributed over 1877 shards, a multi-accept shard is unavoidable and is
the next deterministic failure after the first-state bug is repaired.

## 1. Scope, full reads, and frozen authority

I processed all eight numbered Task812 sections in order.  I read Task793's
task and controlling reply, Task797's task and Luna reply, proof v434, complete
candidate v29/v39/v51 and repaired v30/v40/v52, and the directly pinned v28
and v36 owners/generated payloads needed to check delegation.  I also checked
the relevant frozen v25/v26/v35 and row-26 authority pins named by v52.  Task793
remains controlling.

No repository implementation, archive, production run, GHA dispatch, network,
git operation, or unrelated selftest was used.  Driver output was generated
only in a repository-external temporary mirror.  The 841367330-byte archive
was not opened.

The immutable mathematical/authority identities remain unchanged:

- proof v434: 10042 bytes,
  `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d`;
- v28 owner: 88560 bytes,
  `60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb`;
  its generated owner is 365327 bytes,
  `eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14`;
- v36 owner: 39762 bytes,
  `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb`;
  its generated owner is 348399 bytes,
  `3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff`;
- authority input/acceptance/producer-attestation/checker-attestation/verdict:
  respectively 31017244 / 2722 / 81 / 95 / 150 bytes and
  `82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5`,
  `cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4`,
  `b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090`,
  `260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e`,
  and `ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de`.

## 2. Fresh-root/nonempty-owner/zero-local-shard trace

There are genuine partial repairs.  v30 now requires the complete HEAD field
set both on restore and comparison (lines 617 and 952--1008), binds base
identity/sequence/tail/chain, uses one `_shard_meta` list, and clears a stale
outer `obsolete` flag before opening a new query (lines 799--813).  These
features do not close the reached path:

1. The origin is captured in the ordinary resume state, but it is not installed
   on the physical store before lines 710--718.  The only resume-state-to-store
   assignment is later in result construction (lines 1337--1338), after
   restore/reconciliation.
2. `_reconcile_base_archive` therefore begins from the false state described in
   the executive ruling.  It cannot reach `_compare_head` honestly.
3. Even after correcting the start state, accepted records/events within a
   multi-accept shard all compare at one fixed ordinal.
4. The base reconciliation does not independently reduce the raw candidate and
   stored boundary row or derive either normalization scale.  It compares the
   archive's scale metadata to the already restored producer metadata.  Its
   special fixture skips `_expected_candidate` entirely and accepts raw/stored
   row `{'x':1}` with declared boundary scale 2, although that raw pivot
   coefficient derives scale 1.
5. `publish_obsolete` calls `_set_head_base` while the old `obsolete` value is
   still false, then changes only the outer HEAD flag to true (lines 907--910).
   Consequently `completion_state.obsolete` remains false.  A reload of the
   genuine published EOF fails v30 line 1007 or v40's complete-state comparison.

Thus archive identity and the complete HEAD schema are present, but the actual
fresh-root base chronology and terminal state do not authenticate successfully.

## 3. Chronological row binding and v434 normalization

The insertion-before-next-reduction discipline in v30 `_apply_shard`
(lines 492--533) is a real partial repair.  The local candidate is reduced by
the current combined reducer, and the stored row is inserted before the next
candidate.  The required end-to-end bindings still fail:

- A physical row transition checks only membership of `R:<row>` in a set of
  ordinary terminal IDs (lines 468--475).  It does not bind the transition to
  the independently materialized terminal record and event digests.
- At EOF v30 computes ordinary record/event bindings, but compares the compact
  physical terminal only by ID and `row_digest` (lines 1009--1019).  Its
  `terminal_digest`, record digest, and event digest are not cross-bound.  v40
  similarly accepts a self-sealed terminal roster and checks only the last ID
  and cursor (lines 1122--1126 and 1586--1590).
- Live v434 scale normalization is not implemented.  v30 `_V29Basis.add_boundary`
  merely delegates and records the inherited result (lines 555--565).  Frozen
  v26 sets `c_scale = b_scale` (line 299), so an honest scale-two boundary rise
  is emitted as `2/2`, not the required boundary/combined `2/1`.  v30's later
  transport gates then reject its own live result at `v30:close_scale` or
  `v30:normalized_scale`.  The fixture manufactures a `2/1` entry and calls the
  direct migration path; it never obtains that pair from a scale-two live
  `add_boundary`.

Accordingly the v434 normalization, ordinary terminal/event chronology, and
genuine final EOF are not closed.

## 4. RESOURCE for an arbitrary continuation, including row 28

The route guard now runs before RESOURCE and positive helpers, and RESOURCE
does not construct K.  Typed UNKNOWN_RESOURCE is not converted to NONMEMBER.
Those are valid partial repairs.  The commissioned RESOURCE certificate is
still unsound/incomplete and also rejects an honest row-28 delta continuation:

- v40 calls `_OLD_ORDINARY_V39` at line 868.  That frozen v36-generated owner is
  `_a4_v33_ordinary_state`; its non-delta branch requires `next_row == 27`, and
  its delta terminal requires the head/reference/final cursor all equal 27
  (`crosscheck/...v33.py`, lines 62--76 and 78--110).  An honest delta chain
  ending at row 28 therefore dies at `physical:ordinary_terminal` despite the
  wrapper's capture callback.
- For a non-delta `ordinary_continuation`, v40 sets `final = dict(ordinary_ref)`
  and, outside its fixture-only secret, sets `captured = dict(final)`
  (lines 872--877).  It thereby copies final state and calls it the row-27
  origin, precisely the forbidden construction.
- The old ordinary materializer first validates the complete delta terminal
  chain, then reads the head and all segments again; for each segment it calls
  `segment_path.read_bytes()` to obtain a hash and then `read_once` to read it
  again.  It also makes `json.loads(canon(base_state))`, a serialized full-state
  clone (v33 lines 78--105).  This is neither one streaming materialization nor
  bounded scratch.
- v40 retains shallow copies of both final and origin states on the meter
  (lines 903--904), extending their lifetimes through base replay.
- `ordinary_state` is checked only for next row, semantic counters, and epoch.
  `completed_counters`, record/event/dual counts, their digests, terminal
  record/event bodies, and complete state digest are not related to the
  independently materialized ordinary final state (lines 1185--1193).
- `_v39_relation` ignores its `head` argument and seals only cursor, chain,
  rank, and cumulative examined/accepted fields (lines 1143--1154).  It omits
  precisely those complete counters/digests.  The physical side and ordinary
  side can therefore agree with their own producer-supplied summaries without
  satisfying the exact no-progress relation.

There is a separate honest-positive false rejection: in
`_validate_physical_v39`, `state` and `replayed['state']` are the same mutable
object.  Local shards mutate it at lines 1091--1099, after which lines
1111--1116 compare HEAD *base* counts/epoch/counters to that now-final state.
Any nonzero local continuation (at least its dual count) makes the base check
fail.  The zero-local fixture cannot reveal this.

## 5. Positive route and full B+K closure

v40 checks a nonempty K list, word alphabet/reduction, recomputes direct
arithmetic `rho0`/`rho1`/row/q, inserts rebuilt rows after B, and rejects a
simple changed `candidate_word`.  It does not independently reconstruct the
commissioned recurrence or closure:

- `candidate_E` and `Q` are parsed from producer dictionaries by
  `_v39_discrepancy` (lines 1364--1365); neither is derived from the candidate
  word/query/current B reducer.  The checker merely verifies that the
  producer-supplied `candidate_E + Q - sum(c_l E_l)`, after scaling, equals the
  producer-supplied discrepancy.  A compensating forged pair can pass.
- `ancestry.parent_query` need only be a string beginning `R:`; it is not tied
  to an independently materialized ordinary record/event.  `raw_coefficients`
  is only required to be `{'K:i':1}` and is not reconstructed from the raw
  recurrence.
- `_v40_closure_payload` contains the compact stream, physical/ordinary/origin
  digests, and a K summary only (lines 1298--1306).  It omits the authority row
  stream, initial/anchor, bridge, queue/action matrices, and inverse laws.
- `_positive_result_v39` copies producer `initial`, `bridge`, and
  `inverse_laws`, synthesizes a count-only queue, and sets all three A4 flags to
  1 without rebuilding those inputs (lines 1472--1486).  The final comparison
  checks stream equality and the same limited closure/K summary
  (lines 1501--1538), not the advertised full invariant.

Thus producer-supplied recurrence and closure survive even when their compact
digests are internally consistent.  No positive acceptance is established.

## 6. Hidden-work and ownership audit

The local producer shard store does have one metadata list, one decoded body at
a time, incremental local counters, and two local passes (`restore_files`
envelope then `direct_restore` apply).  Those improvements are not a complete
bounded-ownership repair because the following unnecessary work is on the
normal reached result/RESOURCE paths:

1. v30 calls v28 `_actual_result`, whose lines 628--637 construct a complete
   B metadata stream, and then constructs a second complete B metadata stream
   at v30 lines 1334--1342 while the first remains referenced by the result.
   At rank 112355 this is a real second list of dictionaries and a repeated
   packed-row digest traversal.  The old list is discarded only after the
   replacement assignments.
2. The final result serializes the same full B stream in `bordered_stream`,
   `pure_B_roster`, `mixed_basis`, and again inside `closure.payload.stream`.
   Shared Python references do not prevent JSON from emitting/traversing each
   dense occurrence.
3. RESOURCE/positive ordinary materialization executes the repeated-chain,
   double-segment-read, and full-state-clone path identified in section 4.

The smallest bounded performance repair is to build the final B summary once
in the outermost result path, have all in-memory views refer to that owner, and
serialize the rows once with digest references from the other views/closure.
For ordinary continuation, replace the inherited v33 call on this reached path
with one reader that returns both the captured row-27 origin and final state,
hashes each already-read segment buffer, and carries only bounded current
state—no preliminary chain materialization and no canon/JSON clone.

## 7. Bounded evidence, fixture adequacy, and exact receipts

Only the Task797-authorized command classes were run.  Observed wall times are
seconds-scale and are not production benchmarks:

| command | exit/result | wall time |
|---|---:|---:|
| producer `py_compile` | 0 | 0.243 s |
| checker `py_compile` | 0 | 0.232 s |
| producer `--fixture` (audit repeat) | 0 / reported PASS | 0.625 s |
| checker `--fixture` (audit repeat) | 0 / reported PASS | 0.379 s |
| v52 GAP generation in external mirror | 0 / candidate shell written | 3.042 s |
| Git Bash `bash -n` on that external shell | 0 | 0.050 s |

The PASS labels are not adequate semantic evidence:

- Producer counters were `envelope_pass=1`, `apply_pass=1`,
  `shard_decodes=2`, `candidate_reduce=2`, `restore_files=1`,
  `direct_restore=1`, `query_transitions=1`, and `head_compare=1`.
  Its alleged fresh nonempty path is the one-entry `_v30_fixture_archive`
  described above.  The general local-shard fixture monkeypatches
  `_base_archive`, `_V28._expected_candidate`, `_V28._validate_dual_batch`, and
  the inherited writer.  The lifecycle performs two prepares/two closes but
  only one commit/publish, for R:27; it then leaves R:28 open.  The
  `final_positive_eof` control at line 1479 is explicitly `open_query == R:28`,
  not EOF, and the published inconsistent EOF is never reloaded.
- Checker counters were `base_archive=7`, `physical_validation=3`,
  `resource_validation=5`, `k_rebuild=3`, `positive_compare=2`, but
  `replay_shard=0` and `candidate_reduce=0`.  Its base and origin are hidden
  `_v40_fixture_base`/`_v40_fixture_origin_state` seams, not the production
  ordinary/archive path.  `two_physical_rows` and the R27/R28 lifecycle flag
  are set by calling `_eof_binding_v39` on a fabricated tiny dictionary
  (lines 1836--1841); no row transition is replayed.
- The K row is nonempty, but `discrepancy`, `candidate_E`, `Q`, and `c` are all
  empty (lines 1876--1892), so no nontrivial raw recurrence is exercised.  Its
  mutation changes only `candidate_word`.  The final comparison uses the
  checker-produced `positive` object as its producer side and mutates only a
  stream rank inside the already incomplete closure; it does not test forged
  bridge/action/inverse/anchor inputs.

Exact live receipts are:

| artifact | bytes | SHA-256 | LF | CR/NUL/HI | BOM/final LF |
|---|---:|---|---:|---|---|
| v29 | 82409 | `bb74680a0ae4d79408d748f49e25e29e657f4aee122009d7407870e08c535466` | 1162 | 0/0/0 | no/yes |
| v30 | 126082 | `e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d` | 1806 | 0/0/0 | no/yes |
| v39 | 97137 | `9c1cf7c5e60d3b6496fb48c06dfa69efe5d69026205f31e2c30fce188ee54d02` | 1568 | 0/0/0 | no/yes |
| v40 | 123232 | `32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f` | 1998 | 0/0/0 | no/yes |
| v51 driver | 13053 | `14fb37c8bf0b52fdf12d3332c8fb862019701e38e51323df5460aa3cd8e51f84` | 109 | 0/0/0 | no/yes |
| v52 driver | 13267 | `d0ee420bd3e06ec9a7335060afa5ca4fefc59c38639508da66f0c3da01090450` | 111 | 0/0/0 | no/yes |

The external generated shell was exactly 10616 bytes, SHA-256
`109f1100e98ec274b966fd5cf2702bd33949f70805edcc05121a0760a3af42ba`,
LF 86, CR/NUL/HI 0, no BOM, and final LF present.  v52 lines 5--8 pin the actual
final v30/v40 bytes and both frozen generated-owner identities exactly; its
v25/v26/v35/v36/proof and authority pins also match the live files.  Driver
syntax and receipts pass, but they do not cure the reached semantic failures.

## 8. Task793 six-repair ledger and terminal

| Task793 repair | closed? | first remaining reason |
|---|---|---|
| row-derived IDs and terminal sequencing | no | transitions/EOF are not cross-bound to complete ordinary record/event evidence |
| two passes, current reducer/coset/scales, complete HEAD | no | `v30:base_before_state`, fixed-ordinal multi-accept compare, and live `2/2` |
| bounded ownership | no | duplicate full B summary and dense serialized closure views |
| RESOURCE | no | row-27 hardcode/copy, repeated materialization, and incomplete no-progress relation |
| R27/R28 lifecycle and final EOF | no | published completion-state mismatch and fabricated/open-R28 fixture terminal |
| independent K and complete positive comparison | no | producer-supplied E/Q recurrence and missing closure inputs |

There is no accepted production terminal in scope, so no A4 advancement is
permitted.

TASK793_SIX_REPAIRS_CLOSED=0/6
UNNECESSARY_SLOW_OR_MEMORY_HEAVY_REACHED_PATH_REMAINS=yes
A4=1/3 THROUGH ROW26
A0/COMMON/COMPATIBLE_LIFT/FAKE/IHARA=NOT_CLAIMED
verified=false
VERDICT=FAIL_A4_BORDERED_RESUME_REPAIR_V5
SAFE_TO_DISPATCH_GHA=no
