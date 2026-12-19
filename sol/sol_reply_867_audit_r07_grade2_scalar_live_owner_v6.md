# Sol 867 -- hostile audit of grade-two scalar live owner v6

## Ruling

V14 repairs the direct-seed, separator-streaming, child-q, terminal,
Task712, completed-truncation, and lean one-pass defects demonstrated by
Task863.  In particular, both public executables accept independently
recomputed `ScalarEOF` and genuine first `Violation` receipts, and all of the
commissioned resealed attacks are rejected.

It is nevertheless not an accepted scalar primitive.  The claimed
DualPivot replay is only a hard-coded first-pivot fixture case: both programs
require `prior_pivot_coefficients == []`, set the remainder equal to the raw
q without applying any prior pivot, and require `insertion_id == 0` and
`dual_rank_after == 1`.  The launch contains no authenticated prior-pivot
roster from which a nonempty reduction could be replayed.  Thus every honest
later accepted DualPivot is outside the implemented input universe, although
Task865 expressly required replay of its coefficients and rank transition.
Rejecting every nonempty coefficient stream is not replaying it.  This is an
in-scope Gate 3 failure, not a request for generic hardening.

No production base launch, physical provider, current-S insertion, or 641 MB
artifact was used.  The passing tests below accept only the bounded arithmetic
paths.  `verified=false`.

| gate | result | exact finding |
|---:|:---:|---|
| 1 | **PASS** | All 44 rows and values for each of the four characters agree array-for-array with the registered affine-Fox/projector implementation.  For zero-based seed 2, character 0, `q=e_0`, registered/producer/checker are `2/2/2`; the old coordinate sampler and fixture-zero return are absent. |
| 2 | **PASS** | Both validators stream current-S one 12,096-byte row at a time, retain no row list, and join width/order/generation/head/lambda/rho2.  Each of the five separately resealed public mutations was rejected by both sides. |
| 3 | **FAIL** | Root/main/four child q edges now bind the requested parent, word node, actor order/direction/table, predecessor, and q digest, and both named attacks fail.  But DualPivot supports only the trivial first insertion and does not replay a declared prior-pivot reduction or a general id/rank transition. |
| 4 | **PASS** | Public producer/checker accept both exact terminal dialects.  The genuine first violation reports seed origin 0 and scalar 2; Task857's canonically resealed wrong-RawDual EOF is rejected at `checker_result_join`. |
| 5 | **PASS** | Workflow/checker raw receipts and checker-result bytes are pinned and all required semantics are compared; selected table body/footer/count/dimension/encoding/kind/slot/direction and exact transpose checks remain live.  All six canonical Task863 semantic mutations are rejected by both public smokes. |
| 6 | **PASS** | A coherently resealed completed 15/16 cache is `REJECTED` by both programs, while an explicit manifest-cap exhaustion is `UNKNOWN_RESOURCE` on both.  The rigid production/fixture dimensions remain 8,059/32,280 and 16/108. |
| 7 | **PASS** | The accepted EOF and Violation paths each use one cache/instruction pass, five value arrays and zero extra opens.  No `Presentation1`, `lift2`, 96,776-trit reconstruction, row-loop Task554 open, or eager defect matrix occurs. |

## Exact gate evidence

### 1. Registered direct seeds

Producer `_seed_qnorm`, `_seed_evaluate_seed`, `_seed_full_project`, and
`direct_seed_rows` are at
`search/d972_r07_targeted_grade2_owner_generated_join_v14.py:743-824`.
The separately named checker implementation is at
`search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py:1492-1878`;
neither executable imports the other.  The registered comparison callables
are `qnorm`, `evaluate_seed`, and `full_project` at
`search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py:469-514,582-588`.

An external-pycache, four-process comparison used the deterministic covector
`q[j]=j mod 3`, compared every returned array and every one of the 44 dot
values, and separately used `e_0`.  For characters 0, 1, 2, 3, respectively:

```text
rows=44 producer_row_mismatches=0 checker_row_mismatches=0
        producer_eval_mismatches=0 checker_eval_mismatches=0
row-stream SHA-256:
  9e123f653d0584aae0a048d94121e6a526702901d82b5d28b5f18f51a8ea4f1d
  de0cbf27c3adc01874f3b7af25ff70fa0c56f13e01ec4939f91b5830ee3821b8
  0a1c5f4aa0b49a66e2dbf0c1e659416f518a858030d47d6582b65ed2c9a30e7a
  ba3c0d6c6483be36d4b2a47fed1188ad35460fa9db5ff25a7312d275db706fec
seed[2], q=e_0: registered/producer/checker = 2/2/2
```

Static search found neither the old `977/131/17*abs(letter)` sampler nor a
44-zero fixture branch.

### 2. Separator stream and five mutations

The row-backed loops are producer `validate_separator_parent` at
`:1009-1068` (the single-row read/drop loop is `:1049-1059`) and checker
`:621-680` (loop `:661-671`).  They hash the whole stream, update the rolling
head in row order, test every `lambda(S_i)`, then test `lambda(rho2)=1`.
Generation/head/lambda are subsequently joined into RawDual at producer
`:1158-1162` and checker `:770-774`.

Fresh external fixtures were canonically resealed for each mutation and sent
through both `--scalar-run` and `--scalar-check`:

```text
mutation      producer                         checker
S-row         exit 1 REJECTED separator_lambda_current_s  same
S-head        exit 1 REJECTED separator_rolling_head      same
generation    exit 1 REJECTED raw_chain_separator_join    same
lambda        exit 1 REJECTED raw_chain_separator_join    same
rho2          exit 1 REJECTED separator_lambda_rho2       same
```

The S-row probe recomputed both its file digest and rolling head; the lambda
probe preserved both separator equations before exposing the stale RawDual
join; and the rho2 probe propagated the new rho2/base/separator receipts.

### 3. RawDual repaired, DualPivot still incomplete

All main edges are checked at producer `:1189-1216` / checker `:801-828`.
The fixed four-child loop is producer `:1221-1252` / checker `:833-864`:
the indexed actor order is `(1,-1,2,-2)`, and each child now requires the
exact final parent, predecessor, appended actor, adjoint table identity,
word node, accumulated table path, q-receipt RawDual SHA, declared q digest,
and recomputed q bytes.

The Task863 false-child-digest attack left q bytes unchanged, resealed the
child/q owner/chain, and gave on both public programs:

```text
exit 1  REJECTED  raw_child_receipt_join
```

The separately resealed all-zero normalized-pivot attack likewise gave on
both:

```text
exit 1  REJECTED  dual_pivot_normalized_shape
```

The positive fixture's numerical replay is internally correct but trivial:

```text
prior_pivot_coefficients=[]
remainder_sha256=f2eaa043251daeec1bea573d430cb43f4b2b80d651764022a7d67a4c7f2a18be
lead=45 raw_lead_scalar=1 scale=1
normalized_pivot_sha256=f2eaa043251daeec1bea573d430cb43f4b2b80d651764022a7d67a4c7f2a18be
insertion_id=0 dual_rank_after=1
```

The blocker is visible in producer `_validate_dual_pivot` at `:1115-1133`
and checker `:727-745`: `len(prior_pivot_coefficients) == 0` is mandatory and
`remainder = raw_q.copy()`.  Producer `:1126-1128` and checker `:738-740`
then hard-code id/rank `0/1`.  Neither launch key set names the prior
normalized pivot rows.  A canonical public probe with a nonempty coefficient
was rejected at `dual_pivot_prior_replay`; id 1 and rank 2 were each rejected
at `dual_pivot_shape`.  Those are values a later v534 DualPivot must be able
to carry, not adversarial values that a complete replay may categorically
forbid.  The remainder/lead/raw-scalar/scale/normalized bytes are replayed
only after this silent first-pivot restriction.

### 4. Both terminal dialects

Producer scalar construction is `scan_scalar` at `:1406-1447`; checker
reconstruction/report dispatch is `checker_scan` and `scalar_live_check` at
`:1891-2038`.  The ordinary all-zero public fixture produced and checked:

```text
producer exit 0  ScalarEOF rows=16 origins=108 passes=1 extra_opens=0
checker  exit 0  PASS ScalarEOF rows=16 origins=108 passes=1 extra_opens=0
```

For the positive control I changed one authenticated character-0 cache row,
rebuilt every affected instruction predecessor/ancestry digest, and
propagated the P1/base/separator receipts.  This is an actual scalar input,
not a patched result:

```text
producer exit 0  Violation origin_id=0 origin_kind=seed seed=0 scalar=2
                  p1_cache_passes=1 extra_opens=0
checker  exit 0  PASS Violation origin_id=0 origin_kind=seed scalar=2
                  p1_cache_passes=1 seed_evaluations=44 extra_opens=0
```

Changing the legal EOF terminal's RawDual SHA and recomputing its terminal
seal gave checker exit 1, `REJECTED:checker_result_join`.

### 5. Task712 envelope

Both independent files authenticate Task712 at `:271-422`.  Raw receipt pins
are checked at `:283-291`; the checker-result byte join and complete workflow
semantics at `:292-357`; roster/header/dimension/kind/direction/actor-slot and
body/footer checks at `:358-418`; and exact forward/adjoint transpose equality
at `:419-421`.

The unmodified public smokes both exited 0 with manifest
`48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`.
Separately canonical mutations of workflow `entry_count=0`, wrong
`checker_result_sha256`, `verified=true`, checker `entries_checked=0`, false
`source_dimensions={P:1,V_a:1}`, and checker `verified=true` each gave exit 1,
`REJECTED:task712_receipt_file_pin`, on both smokes.  The authentic bytes were:

```text
workflow bytes=1034 sha256=3fc967d6851b03bcb5c6d9c662c05a5c32d80028b698c925b313fa9ae9cc68c8
checker  bytes=1133 sha256=3d9dc1a40c37a91d00b114f166128a08281badd1a4cb0735008cbd1b3e7b3160
```

### 6--7. EOF/resource classification and one-pass regression

Completed-claim classification is producer `read_scalar_p1` at `:1296-1310`
and checker `checker_read_scalar_p1` at `:1385-1401`.  A 15-row cache whose
manifest still declared the completed 16 rows/EOF, with file, manifest, base
and separator receipts coherently updated, produced:

```text
producer exit 1 REJECTED p1_cache_completed_truncated
checker  exit 1 REJECTED checker_cache_completed_truncated
```

An otherwise unchanged launch with an explicit manifest-cap exhaustion gave
exit 2 `UNKNOWN_RESOURCE:p1_fixture_manifest:bytes` on both sides.  Production
dimensions are fixed at producer `:45-55,843-847` / checker `:45-55,455-459`;
fixture dimensions are separately exact at producer `:827-840` / checker
`:439-452`.

The live one-pass callables are producer `read_scalar_p1` at `:1283-1339` and
checker `checker_read_scalar_p1` at `:1372-1433`.  Each allocates exactly five
length-`rows` value arrays and has one joint cache/instruction `with` open.
Public dispatch is producer `:1899-1928` and checker `:2123-2152`.  The EOF
producer counters were:

```text
task712_tables=10 separator_rows=2 raw_edges=4
p1_cache_passes=1 p1_rows=16 scalar_records=108 seed_evaluations=44
extra_cache_opens=0 throughput_rows_per_second=34.996942138503606
```

The genuine Violation pass measured `34.814607861087666` rows/s, also with
one pass and zero extra opens.  These are bounded measurements only.

## Commands and immutable code receipts

All pycache and generated data were under `%TEMP%`.  The principal public
commands were:

```powershell
$env:PYTHONPYCACHEPREFIX = "$env:TEMP\shadow-atelier-task867-pycache"
python -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v14.py search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py
python -B search/d972_r07_targeted_grade2_owner_generated_join_v14.py --selftest
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py --selftest
python -B search/d972_r07_targeted_grade2_owner_generated_join_v14.py --task712-smoke "$env:TEMP\shadow-atelier-task712-9915928157"
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py --task712-smoke "$env:TEMP\shadow-atelier-task712-9915928157"
python -B search/d972_r07_targeted_grade2_owner_generated_join_v14.py --scalar-run <external-canonical-launch.json>
python -B search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py --scalar-check <same-external-canonical-launch.json>
```

Compile, both selftests, both authentic Task712 smokes, EOF run/check and
Violation run/check exited 0.  Every mutation above used the last two public
commands (Task712 mutations used the two public smoke commands), not a private
acceptance bypass.

Independent UTF-8/LF receipts after all probes:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v14.py
bytes=104642 LF=1932 CR=0 BOM=false
sha256=a20fb61a3bad1c9bdfcb5c1c4a10549a1413d7607e94e4ce3734b0415afaefda

search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py
bytes=119357 LF=2156 CR=0 BOM=false
sha256=866f5649805b4a932c1712ecf84295e90803f2ca9059b6b505ef3d30a4ada705
```

VERDICT=FAIL
IMPLEMENTATION_ACCEPTED=no
ACTUAL_GRADE2_SCALAR_RUN=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
