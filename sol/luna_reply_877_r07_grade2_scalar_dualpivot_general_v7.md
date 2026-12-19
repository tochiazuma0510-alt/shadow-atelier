# Luna reply 877 — R07 grade-two scalar general DualPivot v15

## Scope and result

Task867 Gate 3 is repaired in the two named independent public programs:

- `search/d972_r07_targeted_grade2_owner_generated_join_v15.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py`

The v14 implementation was carried forward.  The only new semantic path is
the authenticated, file-backed prior normalized-dual state and the general
DualPivot replay.  The physical materializer, current-S provider, CEGAR,
workflow, production artifact and production run remain out of scope.

The state manifest binds separator generation, S-head, lambda, character,
width `36,288`, packed row width `9,072`, `rank_before`, exact normalized-row
count/receipt, and the ordered pivot-record stream.  Each record binds its
pivot id, strictly increasing unique lead, positioned normalized-row
offset/digest, raw-dual identity, origin identity and rolling head.  The
manifest, normalized rows, record stream and exact directory roster are
authenticated; the record EOF marker and no-trailing-byte checks are required.
The validator retains record metadata only.  Replay uses a reusable
`bytearray(9,072)` buffer for positioned row reads rather than retaining prior
dense rows.

For the public nontrivial fixture, `rank_before=2`, prior leads are `45,6093`,
the declared coefficients are `[2,1]`, and both reductions are replayed from
the current remainder.  The offered raw q has `raw_lead=45` and
`raw_lead_scalar=2`; replay yields `new_lead=12141`, normalization scale `1`,
`insertion_id=2`, and `dual_rank_after=3`.  DualPivot binds both the prior
rolling head (`3a88b9c569e79244e4c2c92d960663995be03f0c5ee332d1a6792b75f2f22c90`)
and the resulting next-state head (`4c6c8139939e984f30ed2ef39bca7cea2d3aa3d445c434439d8c611c05b6fa88`).

## Exact bounded commands

All commands were run from the repository root with external temporary
fixtures.  No 641 MB production artifact was opened.

```text
python -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v15.py search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py
exit 0

python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --selftest
exit 0
{"bounded_throughput_rows_per_second":34.38375711144441,"current_s_provider":"NOT_READY","dense_defect_matrix":false,"extra_open_count":0,"nonempty_separator_rows":2,"origins":108,"p1_cache_passes":1,"physical_provider":"NOT_READY","raw_chain_edges":4,"rows":16,"schema":"d972.r07.targeted-grade2.scalar-live.v15.selftest","status":"PASS","verified":false}

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --selftest
exit 0
{"current_s_provider":"NOT_READY","extra_open_count":0,"origins":108,"p1_cache_passes":1,"physical_provider":"NOT_READY","raw_chain_edges":4,"rows":16,"schema":"d972.r07.targeted-grade2.scalar-live.v15.checker-selftest","seed_evaluations":44,"status":"PASS","verified":false}

python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --task712-smoke C:\\Users\\81905\\AppData\\Local\\Temp\\shadow-atelier-task712-9915928157
exit 0
{"manifest_sha256":"48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47","status":"PASS","used_tables":5,"verified":false}

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --task712-smoke C:\\Users\\81905\\AppData\\Local\\Temp\\shadow-atelier-task712-9915928157
exit 0
{"manifest_sha256":"48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47","status":"PASS","used_tables":5,"verified":false}
```

The same public launch was used for both scalar terminals:

```text
launch = C:\\Users\\81905\\AppData\\Local\\Temp\\d972-r07-grade2-live-v15-ik64uic3\\scalar-launch.json
python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --scalar-run C:\\Users\\81905\\AppData\\Local\\Temp\\d972-r07-grade2-live-v15-ik64uic3\\scalar-launch.json
exit 0
terminal=ScalarEOF origins=108 raw_lead=45 raw_lead_scalar=2 rank_before=2 reductions=2 new_lead=12141 scale=1 insertion_id=2 dual_rank_after=3 p1_cache_passes=1 extra_open_count=0
counters={dual_prior_records:2,dual_reduction_steps:2,extra_cache_opens:0,p1_cache_passes:1,p1_rows:16,raw_edges:4,scalar_records:108,seed_evaluations:44,separator_rows:2,task712_tables:10}

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --scalar-check C:\\Users\\81905\\AppData\\Local\\Temp\\d972-r07-grade2-live-v15-ik64uic3\\scalar-launch.json
exit 0
{"current_s_provider":"NOT_READY","extra_open_count":0,"origins":108,"p1_cache_passes":1,"physical_provider":"NOT_READY","result_schema":"d972.r07.targeted-grade2.scalar-live.v15.ScalarEOF","rows":16,"schema":"d972.r07.targeted-grade2.scalar-live.v15.checker-report","seed_evaluations":44,"status":"PASS","verified":false}
```

The checker also accepts the legal rank-zero specialization (zero prior
records, zero reductions, `insertion_id=0`, `dual_rank_after=1`) through the
same ordinary public validators; both CLIs exited `0` with `ScalarEOF`.

## Separately resealed public rejection matrix

Each row below is a fresh external-temp launch, resealed after the indicated
mutation, and sent through ordinary `--scalar-run` and `--scalar-check`.
Every producer/checker pair exited `1` with `status=REJECTED`.

| Mutation | Producer error | Checker error |
|---|---|---|
| Prior normalized row changed; file/manifest/state receipts coherent but record row digest/head stale | `prior_state_row_file_digest` | `checker_prior_state_row_file_digest` |
| Prior pivot id | `dual_pivot_coefficient_shape` | `checker_dual_pivot_coefficient_shape` |
| Prior pivot order | `dual_pivot_coefficient_shape` | `checker_dual_pivot_coefficient_shape` |
| Prior pivot lead | `dual_pivot_prior_applicability` | `checker_dual_pivot_prior_applicability` |
| Declared clearing coefficient | `dual_pivot_coefficient_replay` | `checker_dual_pivot_coefficient_replay` |
| Recomputed remainder | `dual_pivot_remainder_replay` | `checker_dual_pivot_remainder_replay` |
| Recomputed new lead | `dual_pivot_remainder_replay` | `checker_dual_pivot_remainder_replay` |
| Raw leading scalar | `dual_pivot_raw_shape` | `checker_dual_pivot_raw_shape` |
| Normalization scale | `dual_pivot_scale` | `checker_dual_pivot_scale` |
| Normalized-row digest | `dual_pivot_normalized_shape` | `checker_dual_pivot_normalized_shape` |
| `rank_before` | `dual_pivot_rank_shape` | `checker_dual_pivot_rank_shape` |
| `insertion_id` | `dual_pivot_rank_shape` | `checker_dual_pivot_rank_shape` |
| `dual_rank_after` | `dual_pivot_rank_shape` | `checker_dual_pivot_rank_shape` |
| Next-state head | `dual_pivot_next_state_head_replay` | `checker_dual_pivot_next_head_replay` |
| Other separator generation | `prior_state_manifest_shape` | `checker_prior_state_manifest_shape` |
| Other character | `prior_state_manifest_shape` | `checker_prior_state_manifest_shape` |
| Other lambda | `prior_state_manifest_shape` | `checker_prior_state_manifest_shape` |
| Dependent all-zero remainder actually replayed to zero | `dual_pivot_dependent_zero` | `checker_dual_pivot_dependent_zero` |
| Retained false child digest (q bytes unchanged) | `raw_child_receipt_join` | `raw_child_receipt_join` |
| Retained unrelated all-zero normalized-pivot | `dual_pivot_normalized_shape` | `checker_dual_pivot_normalized_shape` |

The dependent case was made coherent by resealing a prior row equal to the
raw q (with normalized leading coefficient one), recomputing the stream
rolling head and receipts, and declaring its one clearing coefficient.  Thus
the rejection is the explicit dependent-zero rule, not a stale receipt.

## Regression and claim ledger

The inherited six passing gates remain unchanged: registered seeds,
current-S streaming boundary, RawDual child joins, both scalar terminal
dialects, Task712 envelope, and completed-truncation classification with the
one-pass P1 loop.  The v15 public result has `origins=108`, `seed_evaluations=44`,
`p1_rows=16`, `p1_cache_passes=1`, `dual_prior_records=2`,
`dual_reduction_steps=2`, `raw_edges=4`, `task712_tables=10`, and
`extra_open_count=0`.  No dense prior-row matrix is allocated or retained;
only the bounded row buffer and metadata are live during prior replay.

`ACTUAL_GRADE2_SCALAR_RUN=false`, `cross_checked=false`,
`GRADE2_MEMBER=NOT_DECIDED`, `GRADE2_NONMEMBER=NOT_DECIDED`,
`A0=NOT_DECLARED`, `COMMON=NOT_DECLARED`, `COFINAL_LIFT=NOT_DECLARED`,
`FAKE=NOT_DECLARED`, `IHARA=NOT_DECLARED`, `verified=false`.

## Final byte receipts

Independent UTF-8/LF scan after all implementation edits:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v15.py
bytes=126565 LF=2286 CR=0 BOM=False SHA256=76546bef263ad260f24632c0da46cfb913ee48759e0533d591c507d072037632

search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py
bytes=141770 LF=2500 CR=0 BOM=False SHA256=8f718811c518f8d3e1d09de497b955d18c221e983391721068cc35be0000a662

```

Only the two requested v15 programs and this reply are outputs of this task;
no git/GHA/credential/production-artifact action was performed.

R07_GRADE2_SCALAR_GENERAL_DUALPIVOT_V7_IMPLEMENTED_AUDIT_REQUIRED
