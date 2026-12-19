# Sol 878 -- hostile audit of grade-two scalar general DualPivot v7

## Ruling

**PASS.**  V15 repairs exactly Task867 Gate 3.  Both public executables accept
the same file-backed rank-two prior, replay two nonzero reductions in order,
and independently obtain insertion id 2 and rank 3.  The accepted raw offer
has leading scalar 2.  The empty-prior rank-zero case also passes through the
same public validators, so it is a specialization rather than the input
universe.

All 18 separately resealed subcases covering the eight commissioned mutation
groups, plus the two retained Task867 attacks (20 launches total), were
rejected by both public CLIs at the intended checks.  The six earlier PASS
gates regress exactly.
Only external temporary fixtures were used; the 641 MB artifact and every
production provider were untouched.

| item | result | hostile finding |
|---|:---:|---|
| Prior normalized-dual state | **PASS** | Exact manifest/file/directory roster, exact row and record EOF, strictly increasing unique leads, row digests, record rolling head, and separator-generation/S-head/lambda/character joins are live. |
| General DualPivot replay | **PASS** | Live factors 2 and 1 clear pivots 0 and 1; the remainder, lead, scalar, scale, normalized row, id/rank transition and next head are recomputed. |
| Eight mutation groups | **PASS** | Twenty non-cumulative canonical launches all give producer/checker exit 1 at the intended public-path reason.  A coherently replayed zero remainder reaches the explicit dependent-zero rejection. |
| Independence / rank zero | **PASS** | There is no sibling import or executable reuse; the two reduction ASTs differ.  Rank 0/empty coefficients publicly accepts as id 0/rank 1. |
| Six Task867 PASS gates | **PASS** | The relevant v14/v15 function ASTs are identical; direct probes cover seed 2, current-S, child q, both terminals, Task712, completed truncation and the one-pass loop. |

## 1. File-backed prior and exact roster

Producer `validate_prior_dual_state` is at
`search/d972_r07_targeted_grade2_owner_generated_join_v15.py:1132-1289`;
the checker-owned implementation is at
`search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py:744-892`.
Each requires the manifest header to equal the live separator generation,
rolling S head and lambda digest and the launch character.  Width 36,288,
packed width 9,072, rank, normalized-file byte count, record count and both
EOF flags are exact.

The public positive fixture had:

```text
separator_generation=7
separator_s_head=f669cf875803ef73dcad7af8b62b3d0f0d2f6b332de86943006138ba8c938a63
lambda_sha256=f612ba82a52499cb0c2ac1d3a73f826ce75a9be7aa8639a853295995c670f5c2
character=0 rank_before=2 row_bytes=9072
directory_roster=normalized-rows.bin,pivot-records.jsonl,prior-dual-manifest.json
normalized rows=2 bytes=18144
normalized sha256=e4bbf0e0cb31c27c3bcab2f5e16e9dac054a53155fecda52d74d3288dde1d61b
pivot ids=[0,1] leads=[45,6093] strictly_increasing=true unique=true
record lines=3 (two records plus one EOF), bytes=1141, all_lf=true
record body_bytes=867
record body_sha256=68190ad476f2f230f0f259131e2fe7bfea8351d41dcd81454dc21c4a9773b4df
record/manifest rolling_head=3a88b9c569e79244e4c2c92d960663995be03f0c5ee332d1a6792b75f2f22c90
manifest sha256=cb06a3491670f5cc8cf21dab70bf08dc4ad56bb90f1942a5f03ac40e51f5ef6d
state sha256=bbe066a78f4fe9ee47c77697df5ee06f448b12ef18a3d2b72eedaa7be8288f43
```

The validators retain only record metadata.  Authentication and replay each
use one reusable 9,072-byte `bytearray`, one positioned read, and one
transient unpacked row.  There is no all-prior-row dense list on the public
validation path.  The two-row dense list at producer/checker
`_fixture_prior_state` belongs only to the bounded fixture constructor.

## 2. Independent numerical replay and public acceptance

An audit-side decoder using only the packed base-three format independently
replayed the exact files.  It obtained:

```text
raw_q packed sha256=c67cd3687af7238f8a5e2a581b11441726fb4aa1c43bd292fb143c200427dfb0
raw support=3, raw_lead=45, raw_lead_scalar=2

step 0: pivot_id=0 lead=45 live factor=2 declared=2 row_lead=1
        row_sha256=474ca1db5cbcf06f9e69bc20ec05dc3420a269f65e9161d24c6252c698a7da13
        cleared value=0
        remainder_sha256=1a759079b4cb609c66646f0c139d78122c0126283b1bea4527d699895595f471
step 1: pivot_id=1 lead=6093 live factor=1 declared=1 row_lead=1
        row_sha256=f1eb91dc5234e4f3541e0c3468be0d39e8af3c4932ea51d931ba493c487b0dc7
        cleared value=0
        remainder_sha256=326db323e72f628c97e1ee31c43ad4f994c7b957223e0c3aecbb7ff087c40bb4

all registered prior leads zero=true
final support=2, new_lead=12141, new leading scalar=1, scale=1
normalized_sha256=326db323e72f628c97e1ee31c43ad4f994c7b957223e0c3aecbb7ff087c40bb4
rank_before=2 insertion_id=2 dual_rank_after=3
next_state_head=4c6c8139939e984f30ed2ef39bca7cea2d3aa3d445c434439d8c611c05b6fa88
```

Producer replay is at `:1302-1398`; checker replay is at `:905-1002`.
Both derive the coefficient from the current remainder before comparing the
declaration, subtract the positioned normalized row, require every registered
lead to be zero afterwards, forbid a zero remainder, and recompute every
displayed field.

The same launch was passed first to the ordinary producer and then to the
ordinary checker:

```powershell
$launch = 'C:\Users\81905\AppData\Local\Temp\d972-r07-grade2-live-v15-4yqgbac6\scalar-launch.json'
python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --scalar-run $launch
# exit 0, ScalarEOF
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --scalar-check $launch
# exit 0, status=PASS, result_schema=...ScalarEOF
```

Producer counters were exact:

```text
dual_prior_records=2 dual_reduction_steps=2
task712_tables=10 separator_rows=2 raw_edges=4
p1_cache_passes=1 p1_rows=16 scalar_records=108 seed_evaluations=44
extra_cache_opens=0 extra_open_count=0
```

The result contains exactly five value-vector digests.  Its terminal has
`origins=108`, `seed_pairings=44`, `actor_pairings=64`, exact next origin,
coefficient-stream EOF and P1-cache-pass EOF.

## 3. Eight commissioned mutation groups

The driver made a fresh deep copy of the pristine launch object for every
row below, resealed every changed inner object and receipt, wrote a distinct
canonical launch under
`C:\Users\81905\AppData\Local\Temp\d972-r07-grade2-live-v15-ovomhsqw`,
and invoked exactly the ordinary commands

```powershell
python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --scalar-run <launch-N.json>
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --scalar-check <launch-N.json>
```

There were 20 distinct `launch-*.json` files; their sorted
`{file,bytes,sha256}` roster has SHA-256
`ba1c087a4c96659efb223fd561de0f8d93af422e6787a9989f90aa98045fa1cd`.
Every entry below returned exit 1 and `status=REJECTED` on both sides.

| group / distinct launch | producer error | checker error |
|---|---|---|
| 1 `01_prior_row`: row/file/manifest/state receipts coherent, record row digest/head stale | `prior_state_row_file_digest` | `checker_prior_state_row_file_digest` |
| 2a `02a_pivot_id` | `dual_pivot_coefficient_shape` | `checker_dual_pivot_coefficient_shape` |
| 2b `02b_pivot_order` | `dual_pivot_coefficient_shape` | `checker_dual_pivot_coefficient_shape` |
| 2c `02c_pivot_lead` | `dual_pivot_prior_applicability` | `checker_dual_pivot_prior_applicability` |
| 3 `03_coefficient` | `dual_pivot_coefficient_replay` | `checker_dual_pivot_coefficient_replay` |
| 4a `04a_remainder` | `dual_pivot_remainder_replay` | `checker_dual_pivot_remainder_replay` |
| 4b `04b_new_lead` | `dual_pivot_remainder_replay` | `checker_dual_pivot_remainder_replay` |
| 4c `04c_raw_scalar` | `dual_pivot_raw_shape` | `checker_dual_pivot_raw_shape` |
| 5a `05a_scale` | `dual_pivot_scale` | `checker_dual_pivot_scale` |
| 5b `05b_normalized` | `dual_pivot_normalized_shape` | `checker_dual_pivot_normalized_shape` |
| 6a `06a_rank_before` | `dual_pivot_rank_shape` | `checker_dual_pivot_rank_shape` |
| 6b `06b_insertion` | `dual_pivot_rank_shape` | `checker_dual_pivot_rank_shape` |
| 6c `06c_rank_after` | `dual_pivot_rank_shape` | `checker_dual_pivot_rank_shape` |
| 6d `06d_next_head` | `dual_pivot_next_state_head_replay` | `checker_dual_pivot_next_head_replay` |
| 7 `07_dependent`: rank-one prior row was normalized `2*raw_q`, so replay genuinely gave zero | `dual_pivot_dependent_zero` | `checker_dual_pivot_dependent_zero` |
| 8a `08a_generation` | `prior_state_manifest_shape` | `checker_prior_state_manifest_shape` |
| 8b `08b_character` | `prior_state_manifest_shape` | `checker_prior_state_manifest_shape` |
| 8c `08c_lambda` | `prior_state_manifest_shape` | `checker_prior_state_manifest_shape` |
| retained `09_false_child`: child claimed digest changed, q bytes unchanged | `raw_child_receipt_join` | `raw_child_receipt_join` |
| retained `10_zero_normalized`: unrelated zero row/file/receipts coherent | `dual_pivot_normalized_shape` | `checker_dual_pivot_normalized_shape` |

The dependent launch is material: its prior row has leading coefficient one,
its one declared live factor is 2, its row/record EOF, rolling head, manifest,
state and launch were all rebuilt, and only the explicit zero-remainder gate
rejected it.

## 4. Executable independence and rank-zero specialization

Static import enumeration gives the same limited module roster on each side:
`__future__, argparse, ast, hashlib, json, os, re, sys, tempfile, time,
pathlib, typing, numpy`.  Neither file imports, executes or dynamically loads
the other.  The producer and checker `_validate_dual_pivot` AST SHA-256 values
are respectively

```text
80625331e0933dda24e1b838912fc96c22e3d468be1f60ec9d0575c5f0c04a32
432dbc996715ecf1fc212a1615b7023245d33b818f2315949621f03e65938d68
```

The checker spells its row update and all public reconstruction locally.  It
does not trust the producer result: it reopens the prior files, replays the
reduction, rebuilds all five vectors and the scalar terminal, and only then
compares the result file.

A separately resealed exact rank-zero prior had an empty normalized file, a
single zero-row EOF record marker, zero rolling head and exact three-file
directory roster.  Through both ordinary CLIs it gave:

```text
producer exit 0: ScalarEOF, rank_before=0, reductions=0,
                 raw_scalar=2, scale=2, insertion_id=0, rank_after=1,
                 p1_cache_passes=1, extra_opens=0
checker  exit 0: PASS ScalarEOF, rows=16, origins=108,
                 p1_cache_passes=1, seed_evaluations=44, extra_open_count=0
```

Thus the validator accepts both rank 0 and rank 2; its declared rank range is
`0 <= rank_before <= 36288`, with no fixture-rank equality.

## 5. Exact regression of the six earlier PASS gates

AST comparison against v14 showed exact equality for every relevant callable:

```text
producer: read_task712_envelope, direct_seed_rows,
          direct_seed_evaluations, validate_separator_parent,
          validate_raw_chain, read_scalar_p1, _global_relations, scan_scalar
checker:  read_task712_envelope, validate_separator_parent,
          validate_raw_chain, checker_read_scalar_p1,
          checker_global_relations, checker_direct_seed_rows,
          checker_direct_seed_evaluations, checker_scan
all ast_equal=true
```

The exact regression probes were:

| Task867 PASS gate | v15 result |
|---|---|
| Registered direct seeds | For zero-based seed 2, character 0 and `q=e_0`, registered/producer/checker = `2/2/2`.  All 44-row stream pins remain in both executables. |
| Streaming current S | Positive run streamed two 12,096-byte rows.  A row mutation with coherent file digest and recomputed rolling head gave producer/checker exit 1, `separator_lambda_current_s`. |
| Exact child q joins | Four children in actor order `(1,-1,2,-2)` were recomputed.  The separately resealed false-child-digest attack above failed at `raw_child_receipt_join` on both sides. |
| Both terminals | The general launch produced/checks `ScalarEOF`.  A coherently changed authenticated P1 cache and rebuilt full instruction ancestry produced/checks a genuine `Violation(origin_id=0, origin_kind=seed, seed=0, scalar=2)`; both CLIs exited 0. |
| Task712 semantics | Both public smokes exited 0 at manifest `48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`, with five forward plus five adjoint tables read in scalar mode.  The unchanged functions still pin workflow/checker bytes, source dimensions, counts, flags, table bodies/EOF and every exact transpose. |
| Completed/resource and lean P1 loop | A coherently resealed completed 15/16 cache was `REJECTED:p1_cache_completed_truncated` and `REJECTED:checker_cache_completed_truncated`.  EOF and Violation each used one P1 pass, five arrays and zero extra opens; no dense defect matrix or precision-one reconstruction was introduced. |

The Violation launch/result receipts were:

```text
launch bytes=19624 sha256=5d2065d16e8be702e467a3ae0ff98c75f651f0ade879935143cfed5ffcb9a284
result bytes=4709 sha256=b43af4bb92f03546de844827d32936c7f2f1622bea17eff9f375cafd89c4c85c
```

The completed 15/16 public launch was
`C:\Users\81905\AppData\Local\Temp\d972-r07-grade2-live-v15-a0igyc9f\truncated-launch.json`
(bytes 19,624, SHA-256
`1cb4f41c8969629d417bda6782a3cfd527be38fde2207423110c0414dc76bac2`).

## Commands and immutable receipts

```powershell
$env:PYTHONPYCACHEPREFIX = Join-Path $env:TEMP 'shadow-atelier-task878-pycache'
python -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v15.py search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py
# exit 0

python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --selftest
# exit 0, PASS, rows=16, origins=108, p1_cache_passes=1, extra_open_count=0,
# bounded_throughput_rows_per_second=35.23333496034528

python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --selftest
# exit 0, PASS, rows=16, origins=108, seed_evaluations=44,
# p1_cache_passes=1, extra_open_count=0

$t = Join-Path $env:TEMP 'shadow-atelier-task712-9915928157'
python -B search/d972_r07_targeted_grade2_owner_generated_join_v15.py --task712-smoke $t
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py --task712-smoke $t
# both exit 0, PASS, used_tables=5
```

All mutation, rank-zero, Violation, S-row and truncation constructors were
fed to `python -B -` on stdin and wrote only beneath `%TEMP%`; their acceptance
or rejection was then measured only through the public CLI commands shown
above.  Principal canonical receipts are:

```text
general launch: bytes=19621
sha256=bab0942644094c7415a546d7ad8da149890e5d13ebecd14d4b2a37e051bb1b50
general result: bytes=5040
sha256=c9812fea567850d4c1a19e485235d7a8adcc60513448fc0604ef8db610987910
rank-zero launch: bytes=19540
sha256=5b96f1aea171eb986a98ee903bc17df1d95de78d812f4ad487d26ec93d1a6326
rank-zero result: bytes=4955
sha256=452c0c6356de7f63390c4898a5a69b9557094621669c162f3cdb25749344af88
```

Source receipts after all probes:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v15.py
bytes=126565 LF=2286 CR=0 BOM=false
sha256=76546bef263ad260f24632c0da46cfb913ee48759e0533d591c507d072037632

search/check_d972_r07_targeted_grade2_owner_generated_join_v15.py
bytes=141770 LF=2500 CR=0 BOM=false
sha256=8f718811c518f8d3e1d09de497b955d18c221e983391721068cc35be0000a662
```

## Claim boundary

This PASS accepts only the scalar/general-DualPivot primitive.  It is not an
actual orbit, actual grade-two run, A0, COMMON, cofinal lift, fake or Ihara
result.  It is neither `cross_checked` nor Lean-verified.

```text
VERDICT=PASS
IMPLEMENTATION_ACCEPTED=scalar/general-DualPivot primitive only
ACTUAL_GRADE2_SCALAR_RUN=false
cross_checked=false
GRADE2_MEMBER=NOT_DECIDED
GRADE2_NONMEMBER=NOT_DECIDED
A0=NOT_DECLARED
COMMON=NOT_DECLARED
COFINAL_LIFT=NOT_DECLARED
FAKE=NOT_DECLARED
IHARA=NOT_DECLARED
verified=false
```
