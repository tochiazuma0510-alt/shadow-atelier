# Sol 830 — hostile audit of A4 bordered-resume repair v6

## Disposition

`VERDICT=FAIL`

`SAFE_TO_DISPATCH_GHA=no`

`A4_ADVANCES=no`

`A4=1/3 THROUGH ROW26`

The first independently decisive blocker is the commissioned RESOURCE relation.  The
checker fixture itself supplies ordinary record/event/dual digests `3.../4.../5...`
and different physical digests `6.../7.../8...`, seals their juxtaposition with
`_expected_relation`, and `_validate_exact_relation` accepts it.  The same happens
after the fixture changes the physical sequence and counts to a nonzero-local case.
Thus the relation is a self-seal of two sets of facts, not enforcement that the two
finals describe the same completed prefix, and there is no commissioned pending-suffix
ABI that could justify a lag.

There are additional independent blockers in complete terminal-body binding, bounded
B-roster construction, and the required honest nonempty-K/full-closure fixture.  These
are all within Task819's stated scope; no unrelated hardening is requested below.

## 1. Inputs and audit boundary

I read Task830 from first numbered section to last, and read in full the following
commissioned inputs:

- Task819 and Luna819;
- audits 812 and 793, Task793, and Luna797;
- proof v434;
- producer v30 and v31, checker v40 and v41, and drivers v52 and v53;
- the directly imported/pinned v28, v36, v26, v25, v35, v34, generated producer,
  generated checker, and authority owners.

The review was static plus only the bounded Task819 commands.  I did not open the
`841367330`-byte archive, run production, run GHA, use git/es7ops, or change any file
other than this reply.

## 2. Six exact gates

| gate | ruling | narrow reason |
|---|---|---|
| Authenticated row-27 origin chronology and arbitrary row-28 continuation | **PASS** | v31 authenticates and freezes the origin before restore, initializes prefix counters/chains from it, and advances record/event ordinals per accepted entry.  The producer fixture reaches the base and local production paths with two accepts; the checker single reader consumes three distinct segment buffers once each, captures the row-27 origin, and reaches final `next_row=28` without retaining a full-state clone. |
| Complete terminal and normalization binding, including live `2/1` | **FAIL** | The live normalization path is closed: producer and independent checker insertions derive boundary/combined scales `2/1`.  Complete terminal binding is not: for a `MEMBER`, `_validate_terminal` binds only `schema`, `query_id`, `rank`, and `row_digest` from `terminal_body` to the ordinary record.  `coefficients`, `boundary_Q`, and `K_coefficients` can be changed, the terminal/self/completion seals recomputed, and the checker has no independent equality that rejects the result.  Even the ZERO branch allows extra terminal-body fields. |
| One-owner bounded serialization | **FAIL** | There is one packed dense B echelon and no combined dense copy, but the outer result route still constructs two full O(rank-B) metadata rosters and traverses every packed B row twice.  The inherited generated result first calls `pure_boundary_roster`; v28/v31 then constructs `bordered_stream.B_rows` and only afterwards replaces the first roster with a reference.  The fixture does not call `_actual_result_v31`, so its `duplicate_metadata_lists=0` is not evidence for this route. |
| Exact RESOURCE relation without constructing K | **FAIL** | The relation does not equate or bridge physical-final and ordinary-final digests; it merely copies both triplets into a self-digested object.  In addition, `_validate_resource_v41 -> _validate_physical_v41 -> _advance_terminal_v41` calls `border.add_terminal` for a completed `ZERO_CORRELATION/K_RANK_RISE`, transiently constructing K.  `_no_k(checkpoint)` checks only the serialized checkpoint after that construction. |
| Genuine sequential EOF | **PASS** | v31 sets outer obsolete, rebuilds/seals the complete HEAD with inner `completion_state.obsolete=true`, writes it, then the producer fixture reloads the actual temp-file HEAD and compares the complete field set.  The reached route is `commit -> publish_obsolete -> _compare_head_v31 -> restore_files`; this is a closed EOF, not an open-R:28 substitute. |
| Independent nonempty K recurrence and full closure comparison | **FAIL** | The production design contains a promising independent authority rebuild and full-field comparison, but the commissioned bounded fixture never reaches it: `candidate_reductions=0`, `independent_positive=0`, and `positive_compare=0`.  It instead fabricates a record, E, Q, coefficients, a K item, and two equal invariant dictionaries, then calls leaf comparators.  That does not exercise independent derivation from a literal/query/current B reducer or the production full-closure comparison. |

Accordingly, `TASK819_SIX_GATES_CLOSED=2/6`.

### Gate 1 detail: origin and ordinary chronology

- `v31:_origin_snapshot_v31`, `_authenticate_origin`, and
  `_reconcile_base_archive_v31` compare the authenticated prefix IDs and bodies and
  preserve a copied origin distinct from the evolving final state.
- The base replay starts from the origin's record/event/dual counts, epoch, semantic
  counters, and chains.  Accepted entries update cursors immediately, so the two
  accepted entries in one fixture shard receive distinct consecutive event ordinals.
- The checker fixture's ordinary chain has rows 25, 26, and 27.  The origin is captured
  at `next_row=27`, the final receipt is at `next_row=28`, all three segment buffers
  have read count one, and `retained_full_states=0`.
- The fixture archive seam supplies tiny data but reaches the production chronology
  functions; it does not replace `_expected_candidate`, dual validation, archive
  chronology, or the inherited writer.

### Gate 2 detail: terminal body versus normalization

The exact missing implication is visible in
`crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py:528`.
Lines 532--533 bind full ordinary `record` and `event` objects and their digests, but
lines 534--540 only self-hash `terminal_body` and compare four selected MEMBER keys.
The generated ordinary MEMBER record has semantically material fields
`coefficients`, `boundary_Q`, and `K_coefficients`
(`search/d972_r07_word_independent_successor_kernel_v6.py:1565`).  They are not
cross-bound to the duplicated physical `terminal_body`.  The producer's mutation test
changes only `event_digest`; the checker test does the same.  Neither performs a
resealed terminal-body mutation.

This does not impeach the normalization repair.  v31 `_derived_entry` derives the raw
coset scale against the current reducer; `_V31Basis.add_boundary` uses the live path.
The checker independently reduces raw/stored rows at v41 lines 650--658.  Both bounded
fixtures reach an honest scale-two insertion and observe boundary/combined `2/1`.

## 3. RESOURCE ruling

### 3.1 The exact no-progress relation is not enforced

The two digest conventions are distinct:

- v31 `_ordinary_receipt` (lines 242--256) and v41 `_ordinary_receipt`
  hash each complete list canonically as `_digest(records/events/duals)`;
- physical HEAD continuation uses the rolling update
  `sha(previous_digest + digest(item))` in v31 lines 823--841 and in checker replay at
  v41 lines 675--693.

The physical checker separately establishes its rolling HEAD digests at v41 lines
872--879 and separately establishes the canonical ordinary-list digests at lines
891--899.  But `_expected_relation` lines 742--769 places the physical digest triplet
and the ordinary digest triplet in different fields without asserting equality or an
authenticated conversion.  `_validate_exact_relation` lines 773--776 only recomputes
that same dictionary.

The bounded fixture makes the defect executable:

```text
ordinary: records=333... events=444... duals=555...
physical: records=666... events=777... duals=888...
_validate_exact_relation: accepts
```

It then changes only physical sequence/count data to a nonzero-local continuation,
reseals with `_expected_relation`, and accepts again.  Its twelve mutation tests prove
only that a field cannot be changed *after* the self-seal is formed; they do not prove
the missing cross-source relation.

Full replay elsewhere can show that two digest computations were fed corresponding
records, but the commissioned certificate must itself state and enforce the exact
same-prefix relation, including counts and digests.  A physical lag is not available
as an alternative interpretation because no pending-suffix ABI was commissioned.

### 3.2 RESOURCE constructs K on an allowed continuation

`_validate_resource_v41` rejects an obsolete reference but otherwise invokes the full
physical validator.  For an open next row, v41 lines 853--856 first advances the
completed preceding terminal.  `_advance_terminal_v41` lines 581--583 calls
`border.add_terminal` when that terminal is `ZERO_CORRELATION/K_RANK_RISE`.  Therefore
an ordinary open-query RESOURCE after a completed K-rise constructs a transient K
border.  The later `_no_k(checkpoint)` recursion only proves that selected K keys were
not serialized; it cannot prove that K was not constructed.

The current fixture does not cover this route: both `physical_validation` and
`resource_validation` are zero.  Therefore neither the general no-K requirement nor
the exact top-level RESOURCE certificate is closed by bounded evidence.

## 4. Performance, ownership, and driver

### 4.1 Reached ownership ruling

The dense-owner part is improved: the combined basis is a view and v41 releases its
physical replay basis before constructing the independent positive basis.  I found no
second dense B echelon and no newly introduced quadratic cumulative scan on the
inspected route.

The commissioned serialization condition nevertheless fails at the producer result
boundary:

1. `_actual_result_v31` calls `_V30._OLD_ACTUAL_RESULT` (v31 lines 978--991).
2. That is v28 `_actual_result`, which first calls the generated result.  The generated
   result builds `kernel.boundary.pure_B_roster` by traversing all B rows
   (`v6:2440`, roster loop at 2450--2465).  v30 has installed its own still-full
   metadata roster loop at v30 lines 1266--1275.
3. v28 then calls its `_stream_summary`; v31 installs `_stream_summary_v31` into that
   slot.  v31 lines 929--944 traverse all B rows again and materialize
   `bordered_stream.B_rows`.
4. Only after the second list exists does v28 replace `pure_B_roster` at lines
   635--637.

Thus the final JSON may retain one full B metadata list plus references, but peak
construction has two O(rank-B) rosters and repeated packed-row hashing.  The
`_SUMMARY_BUILDS == 1` assertion counts only the second builder.  The producer fixture
never enters `_actual_result_v31`; its reported `single_B_owner` concerns three live
rows and its `duplicate_metadata_lists=0` is a fixture literal, not measurement of the
normal outer result path.

### 4.2 v53 driver

The driver side passes the commissioned bounded check.  In an external temporary
mirror, v53 regenerated a `11971`-byte shell with SHA-256
`61b988bd9e9da7e52ae5e6da7d0e0ce884e92a35ade312cb964c9684c22c4816`.
It had `93` LF bytes, zero CR/NUL/high bytes, no BOM, and a final LF.  External
`bash -n` exited 0.  The driver printed
`TASK819_R07_A4_BORDERED_RESUME_DRIVER_CANDIDATE_WRITTEN`; the shell was not launched.

v53 exact-pins v31/v41, the listed old owners, proof v434, and all five authority
inputs.  The generated producer/checker source receipts are also enforced transitively
by v31/v41 import guards.  As in v52, the prior task/audit/driver documents are
existence dependencies rather than execution owners; I do not demand an unrelated
change to that convention.

## 5. Exact bounded receipts and final ruling

### 5.1 Source receipts

All listed source files were ASCII, BOM-free, CR/NUL/high-byte free, and ended in LF.

| artifact | bytes | LF | SHA-256 |
|---|---:|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v31.py` | 79623 | 1344 | `906c3a8e8eb799ee8404e0ee635eedb7ef5f32edcf40f20af43d2a59a02a6bba` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py` | 105891 | 1812 | `e2f3f2a448c06ba7c734e23688b73a746281ed5b830741397c51c3fa40e9162e` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v53.g` | 14939 | 123 | `f03fc7e18aa465af17fa0a7a17f1c4d8db49d6d6de8a5d9773e58cda7679ed86` |
| `search/d972_r07_word_independent_successor_kernel_v30.py` | 126082 | 1806 | `e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v40.py` | 123232 | 1998 | `32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v52.g` | 13267 | 111 | `d0ee420bd3e06ec9a7335060afa5ca4fefc59c38639508da66f0c3da01090450` |
| `search/d972_r07_word_independent_successor_kernel_v28.py` | 88560 | 1351 | `60ba514e681cfa5b9eb9905ddef72d8bb3efcdc03ff3ab60bfa6e3fc0429f0bb` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py` | 39762 | 686 | `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb` |
| `search/d972_r07_word_independent_successor_kernel_v26.py` | 83978 | 1188 | `63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3` |
| `search/d972_r07_word_independent_successor_kernel_v25.py` | 27075 | 404 | `8e5c16f28113218485f7196c6873dbbf3ce17a0e03bd7daafe71bc6e8da5015f` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v35.py` | 10246 | 192 | `c8383a18169ec2da63e4e7a64de17f05d305c35e15393bcbb9e3c312ac6d5dd7` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v34.py` | 5838 | 115 | `b00219523c2e5703b8c6c52c7bf24655c727ddc72c7da9fd06c746063875a9ba` |
| `sol/proof_r07_boundary_quotient_bordered_echelon_v434.md` | 10042 | 297 | `78cbbb90af370160c3082a30672350b9f7fda93240c6a1194f2a73ed6706720d` |

Embedded generated-owner receipts:

| owner | bytes | SHA-256 |
|---|---:|---|
| producer generated source | 365327 | `eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14` |
| checker generated source | 348399 | `3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff` |

Authority and archive pins:

| artifact | bytes | SHA-256 |
|---|---:|---|
| presentation input | 31017244 | `82f7955580039f2a0271896c928515d26996f636d8e73231331da6a37f6b19f5` |
| acceptance v2 | 2722 | `cc8c16c8ad8f2d094868f0897bcca2a98adba75c18bf7ff397f0da67fd233ea4` |
| producer attestation | 81 | `b5ab577d14ed490af12e3921ee41cfea533abcbf92d60cc037f0d40035ba5090` |
| checker attestation | 95 | `260eb23f73a8fb6b9cd2316aa4ea6c29a4a6db92e77d8c5c6f4f1dd6e7ff290e` |
| checker verdict | 150 | `ac841c5a979bbe89bdd47c73151ecabf29783793b7b288b4d08c4824596251de` |
| row-27 base archive pin (not opened) | 841367330 | `2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7` |

### 5.2 Commands, controls, and counters

| bounded command | result | local elapsed |
|---|---|---:|
| `python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v31.py crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py` | exit 0 | 0.260 s |
| `python -B search/d972_r07_word_independent_successor_kernel_v31.py --fixture` | fixture `status=PASS`, exit 0 | 0.545 s |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v41.py --fixture` | fixture `status=PASS`, exit 0 | 0.349 s |
| external-temp `gap.ps1` execution of v53 | candidate written; generated `bash -n` exit 0; GAP exit 0 | 7.640 s |

Producer controls reported true:

```text
nonempty_origin_base two_accept_ordinals complete_open_head
live_scale_two_2_1 terminal_mutation_rejected genuine_eof_publish_reload
nonzero_local_no_alias complete_relation single_B_owner
```

Producer counters and owner report:

```text
origin_auth=1 base_reconcile=1 local_apply=1 complete_head=1
live_add_boundary=3 eof_reload=1
B_rows=3 packed_B_owners=1 combined_dense_maps=0 duplicate_metadata_lists=0
```

Checker controls reported true:

```text
row28_ordinary_continuation ordinary_each_buffer_once origin_final_distinct
terminal_record_event_digest terminal_mutation_rejected
resource_zero_local_relation resource_nonzero_local_relation
resource_relation_mutations nontrivial_E_Q_coefficients
compensating_E_Q_rejected parent_record_event_rejected
bridge_action_inverse_anchor_rejected genuinely_sealed_eof
independent_one_owner_scale_two
```

Checker counters (the zeros are decisive coverage facts, not successes):

```text
ordinary_reader=1 ordinary_head_reads=1 ordinary_base_reads=1
ordinary_segment_reads=3 terminal_transitions=1
base_archive=0 physical_validation=0 resource_validation=0 local_shards=0
candidate_reductions=0 independent_positive=0 positive_compare=0
```

### 5.3 Smallest commissioned repair boundary

The next version need only address these in-scope points:

1. make the RESOURCE certificate enforce an explicit same-prefix equality or
   authenticated digest bridge for physical and ordinary counts/digests, and make its
   nonzero-local fixture fail on deliberately unequal finals;
2. keep RESOURCE replay free of transient K construction, not merely free of serialized
   K keys, and exercise `_validate_resource_v41` on a tiny nonzero-local production
   route;
3. bind the entire terminal body to the ordinary terminal body (including rejection of
   resealed MEMBER-field and extra-field mutations);
4. suppress the inherited first full B roster before it is built, so the normal outer
   result path traverses/hashes B once, and measure that actual path; and
5. make the nonempty-K fixture reach independent candidate reduction,
   `_positive_result_v41`, and `_compare_kernel_v41` on tiny authority-shaped data.

No production or GHA run can cure these code/fixture blockers.  Passing fixtures do not
advance A4.

`verified=false`
