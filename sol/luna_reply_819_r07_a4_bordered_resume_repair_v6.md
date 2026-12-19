# Luna reply — Task819 A4 bordered-resume repair v6

## 0. Result and claim boundary

The commissioned v6 producer, checker, and driver are implemented.  All four
bounded commands passed.  This is candidate evidence only: the 841 MB archive,
production, GHA, network, git, A4 advancement, A0, COMMON, lift, fake, and Ihara
were not run or claimed.

`verified=false`

## 1. Exact origin chronology and arbitrary continuation

The v31 ordinary restore captures an immutable row-27 origin before physical
restore.  `_authenticate_origin` compares record/event IDs, every prefix body
digest, canonical list digests, rolling chains, terminal bodies, epoch,
semantic/completed counters, and B/K ranks with the final ordinary oracle.
`_origin_state` initializes the base archive cursors from that origin.  Base
entries advance record/event cursors immediately, so two accepts in one shard
receive consecutive ordinals.

The installed v41 `_single_ordinary_reader` reads HEAD, base, and each segment
buffer once, hashes that buffer, captures the row-27 origin when reached, and
continues to an arbitrary final row.  The fixture reaches row 28 with distinct
origin/final state digests.  After receipt construction the mutable full state
is cleared; the base replay retains only constant-size incremental list-hash
states, counted completed-query-ID views, and the compact origin/final
receipts.  It neither JSON/canonical-clones a full state nor copies final as
origin.

## 2. Complete HEAD, transition, normalization, and EOF binding

Physical transitions bind exact ordinary terminal record/event bodies, IDs,
and digests.  HEAD comparison covers cursors, sequence/chain, ranks, all
record/event/dual counts and digests, epoch, semantic counter digest, immutable
base snapshot, completed terminals, and complete completion-state seal.

`_V31Basis.add_boundary` and `_derived_entry` independently reduce the raw
candidate through the chronological current B+K reducer, derive the boundary
normalization from the B reducer, and require v434 boundary/combined scales
`2/1`.  The fixture obtains this pair through the live `add_boundary` path.

`publish_obsolete` sets the outer obsolete bit before `_set_head_base`, so the
inner `completion_state.obsolete` is true in the same sealing pass.  The
written EOF is reloaded and every complete HEAD field is compared.  EOF also
cross-binds terminal/row/record/event digests and bodies, counts, list digests,
epoch, counter digest, and completion-state digest.

## 3. RESOURCE and exact no-progress equality

The reached RESOURCE route is
`_validate_resource_v41 -> _validate_physical_v41 -> _single_ordinary_reader`
plus streamed base/local replay and `_validate_exact_relation`.  It does not
call the frozen row-27-only materializer and `_no_k` rejects any K payload.
The result remains typed `UNKNOWN_RESOURCE`; it cannot become NONMEMBER.

The no-progress ABI uses exact prefix equality.  A mid-row open query denotes
the last complete shard/checkpoint, so v41 requires the independently read
ordinary final and physical final to represent that same complete prefix:
record/event/dual counts and canonical digests agree, rolling chains and epoch
agree, semantic counters agree, and next-row/cursors, terminal bodies,
completed counters, HEAD/archive identity, state digest, and the sealed exact
relation agree.  There is no implicit pending-suffix ABI; a physical/ordinary
prefix mismatch is rejected.  Both zero-local and nonzero-local exact-relation
fixtures pass, and mutations of twelve relation fields are rejected.

## 4. Independent positive recurrence and closure

The positive route first authenticates physical/ordinary state, then invokes
the pinned independent authority constructor with the checker-native bordered
basis.  Its K items are checked individually against independently read
ordinary parent record/event bindings.  Candidate word, candidate E, Q,
coefficients, scale, reconstructed word, discrepancy, raw coefficient,
ancestry, and formulas are compared field by field, so an E/Q compensation is
rejected.  Parent record/event mutation is also rejected.

The checker rebuilds initial/anchor, bridge, queue/actions, action matrices,
inverse laws, authority row stream, and K from pinned authority inputs.  The
closure binds digests of each of those objects together with bordered-stream,
physical-reference, physical-HEAD, ordinary-reference, ordinary-final,
row-27-origin, and authority identities.  `_compare_full_invariant` compares
the full invariant; it does not accept producer copies as checker results.

## 5. Bounded ownership and serialization

The producer constructs the final B metadata summary once in the outer result
path.  `pure_B_roster` and `mixed_basis` are authenticated count/digest
references to `kernel.bordered_stream.B_rows`; combined dense row maps are not
serialized.  Producer fixture ownership is one packed B owner, three B rows,
zero combined dense maps, and zero duplicate metadata lists.

The checker uses one large B echelon plus a small rebuilt quotient border and
one B metadata roster.  Reported peaks are one packed owner on RESOURCE and
one on positive, zero retained ordinary full states, and zero combined dense
maps.  Each ordinary segment body has exactly one buffer read.

## 6. Honest bounded fixtures and reached functions

Producer fixture result was `PASS`.  Controls were all true:
`nonempty_origin_base`, `two_accept_ordinals`, `complete_open_head`,
`live_scale_two_2_1`, `terminal_mutation_rejected`,
`genuine_eof_publish_reload`, `nonzero_local_no_alias`, `complete_relation`,
and `single_B_owner`.

Producer call counters were:

```text
origin_auth=1 base_reconcile=1 local_apply=1 complete_head=1
live_add_boundary=3 eof_reload=1
```

Reached producer paths were:

```text
_V31PhysicalStore.direct_restore -> _reconcile_base_archive_v31 -> _derived_entry
_V31PhysicalStore.direct_restore -> _apply_shard_v31 -> _validate_dual_batch
_V31Basis.add_boundary -> _V31PhysicalStore.entry_from_live -> _derived_entry
commit -> publish_obsolete -> _compare_head_v31 -> restore_files
```

Checker fixture result was `PASS`.  Controls were all true:
`row28_ordinary_continuation`, `ordinary_each_buffer_once`,
`origin_final_distinct`, `terminal_record_event_digest`,
`terminal_mutation_rejected`, `resource_zero_local_relation`,
`resource_nonzero_local_relation`, `resource_relation_mutations`,
`nontrivial_E_Q_coefficients`, `compensating_E_Q_rejected`,
`parent_record_event_rejected`, `bridge_action_inverse_anchor_rejected`,
`genuinely_sealed_eof`, and `independent_one_owner_scale_two`.

Checker call counters were:

```text
ordinary_reader=1 ordinary_head_reads=1 ordinary_base_reads=1
ordinary_segment_reads=3 terminal_transitions=1
base_archive=0 physical_validation=0 resource_validation=0 local_shards=0
candidate_reductions=0 independent_positive=0 positive_compare=0
```

The zero counters are intentional and honest: this bounded fixture did not
open the production archive or authority.  It directly reached the installed
general functions
`_single_ordinary_reader -> _checker_delta_base_state -> _checker_delta_apply`,
`_advance_terminal_v41 -> _validate_terminal -> _BorderReplay`,
`_validate_exact_relation -> _expected_relation`,
`_compare_k_item -> _validate_independent_k`,
`_compare_full_invariant`, and
`_IndependentBorderedBasis.add_boundary -> _rebuild_z`.

## 7. Exact receipts, driver pins, and bounded checks

Final artifacts:

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v31.py` | 79623 | `906c3a8e8eb799ee8404e0ee635eedb7ef5f32edcf40f20af43d2a59a02a6bba` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py` | 105891 | `e2f3f2a448c06ba7c734e23688b73a746281ed5b830741397c51c3fa40e9162e` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v53.g` | 14939 | `f03fc7e18aa465af17fa0a7a17f1c4d8db49d6d6de8a5d9773e58cda7679ed86` |

The v53 driver pins v30/v40/v28/v36/v26/v25/v35/v34, generated producer
`365327/eecff859...b14`, generated checker `348399/3ca9eccd...5ff`, proof v434
`10042/78cbbb90...20d`, and all five v52 authority receipts.  It generated a
transient shell of 11971 bytes,
SHA-256 `61b988bd9e9da7e52ae5e6da7d0e0ce884e92a35ade312cb964c9684c22c4816`;
the driver ran `bash -n` but did not launch that shell.  The transient shell
was removed after recording its receipt, leaving only the four commissioned
versioned files.

Final bounded commands, sequentially:

| command | result | elapsed |
|---|---|---:|
| `python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v31.py crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py` | exit 0 | 130 ms |
| `python -B search/d972_r07_word_independent_successor_kernel_v31.py --fixture` | `status=PASS`, exit 0 | 496 ms |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py --fixture` | `status=PASS`, exit 0 | 336 ms |
| `.\gap.ps1 search\d972_r07_word_independent_successor_kernel_gha_driver_v53.g` | candidate written, generated shell `bash -n` PASS, exit 0 | 2814 ms |

## 8. Six-gate ledger and first production boundary

| Task793 gate | status | closing evidence |
|---|---|---|
| row-derived IDs and terminal sequencing | closed in commissioned code | authenticated row-27 prefix; immediate per-accept cursors; exact terminal record/event bodies and digests |
| two passes/current reducer/v434 normalization/complete HEAD | closed in commissioned code | current B+K selection, independent B normalization, live `2/1`, complete HEAD and EOF reload |
| bounded ownership | closed in commissioned code | one packed B owner, one outer summary, digest references, one-read ordinary buffers, no retained full ordinary state |
| materialized RESOURCE/exact no-progress/no K | closed in commissioned code | streamed base/local physical authentication, exact ordinary/physical prefix equality and relation, typed K-free certificate |
| sequential continuation through R:28/genuine EOF | closed in commissioned code | arbitrary row-28 ordinary reader plus published/reloaded obsolete EOF |
| independent nonempty K/full B+K comparison | closed in commissioned code | independent authority reconstruction, full K recurrence fields, parent binding, full invariant and closure comparison |

The first remaining production boundary is an authorized execution of the
generated v53 shell against the pinned 841367330-byte archive and authority
inputs, followed by hostile review of the resulting COMPLETE or typed
UNKNOWN_RESOURCE receipt.  No production result or A4 mathematical advance is
asserted here.

READY_FOR_HOSTILE_REAUDIT
