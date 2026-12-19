# Sol 863 -- hostile audit of grade-two scalar live owner v5

## Ruling

V13 is not an accepted scalar primitive.  Its bounded zero/EOF route does run
through both public CLIs, and the lean one-pass P1 loop is real.  However, the
production seed formula is not the registered direct seed evaluation, a
load-bearing child-q digest is not joined, altered Task712 checker/workflow
semantics are accepted, a genuine `Violation` crashes the public checker, and
a resealed completed-but-truncated P1 cache is still reported as
`UNKNOWN_RESOURCE`.  The separator reader is also eager rather than streaming.

These are failures inside the seven commissioned gates, independent of the
already missing production base launch and physical providers.  No production
run or 641 MB P1 artifact was opened.  `verified=false`.

| gate | result | exact finding |
|---:|:---:|---|
| 1 | **FAIL** | Both names resolve and neither side imports a shared seed helper, but both production branches implement the same unrelated coordinate-sampling formula, not the registered 44 direct seed rows. |
| 2 | **FAIL** | Width/order/head and both lambda pairings are checked, but both sides read the entire current-S file and retain every dense row; they do not stream it.  The required five resealed mutation tests are also absent. |
| 3 | **FAIL** | The root and main word edges are replayed in the right order, but each of the four scalar child edges fails to join the child's declared packed-q digest (and word node) to its q receipt.  A resealed false child digest is accepted by both sides. |
| 4 | **FAIL** | The wrong-RawDual EOF attack is now rejected, but an honestly recomputed `Violation` passes the receipt comparison and then the checker indexes nonexistent `expected["origins"]`, so the valid terminal is rejected. |
| 5 | **FAIL** | Selected table bodies and their table receipts are strong, but many workflow/checker semantic fields and the checker-result receipt digest are ignored.  Canonically mutated receipts are accepted by both sides. |
| 6 | **PASS** | The scalar path has one sequential cache/instruction pass, five value arrays, no `Presentation1.lift2`, no 96,776-trit reconstruction, no per-row Task554 open, and no dense defect matrix.  The public bounded route reports one pass, zero extra opens, and measured throughput. |
| 7 | **FAIL** | Both public dispatches reach the new owners and the 16-row fixture is kept distinct from 8,059 production rows, but producer classifies a completed, coherently resealed 15/16-row cache as `UNKNOWN_RESOURCE`; checker classifies the same input `REJECTED`. |

## Gate evidence

### 1. Direct seeds are executable but mathematically wrong

Producer `direct_seed_evaluations` is at
`search/d972_r07_targeted_grade2_owner_generated_join_v13.py:357-378`;
checker `checker_direct_seed_evaluations` is at
`search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py:1387-1407`.
Both replace the registered evaluation by

```text
coordinate = (977*seed + 131*position + 17*abs(letter)) mod 36288
```

and the character affects no arithmetic.  The accepted prebuild checker instead
constructs the affine Fox row in `evaluate_seed` at
`search/check_d972_r07_a0_first_rung_grade2_prebuild_v1.py:490-514` and applies
the character projector in `full_project` at `:582-588`.

A bounded basis-covector comparison against those registered callables gave:

```text
zero-based seed_index=2, character=0, q=e_0
registered projected direct value = 2
v13 producer value             = 0
v13 checker value              = 0
```

The fixture cannot expose this: producer `:367-368` and checker `:1393-1394`
return 44 literal zeroes when `fixture=True`.

### 2. Separator equations are replayed, but the required stream is not

Both copies of `validate_separator_parent` (`producer:563-615`,
`checker:563-615`) enforce nonempty rows, generation, 48,384/12,096 widths,
packed-row-major order, the rolling head, every `lambda(S_i)=0`, and
`lambda(rho2)=1`.  But `read_receipt` uses `path.read_bytes()` (`:100-115`),
current-S is wholly loaded at `:597-600`, and every unpacked 48,384-trit row is
retained at `:602-607`.  This is not a file-backed row stream.

Moreover, producer selftest `:1350-1354` only corrupts the manifest receipt SHA
without resealing it; checker selftest `:1593-1600` tests only a raw-chain final
pointer.  There are no actual resealed S-row/head/generation/lambda/rho2 tests
required by this gate.

### 3. RawDual child q ancestry is open

The root and main chain checks at `producer/checker:679-750` recompute
`B^*lambda` and each nonreversed actor adjoint and bind parent, predecessor,
table identity, and q digest.  The four children used for the actor direct
values are checked separately at `:752-775`.  That block omits both

```text
child.word_node == (final parent, appended actor)
q_receipt.sha256 == child.raw_q_packed_sha256
```

although those checks exist for main edges at `:734-745`.

In an external-temp fixture I changed only child 0's
`raw_q_packed_sha256` to 64 zeroes, resealed that `RawDual`, updated the q
receipt's `raw_dual_sha256`, and resealed the chain.  The q file itself was
unchanged:

```text
PRODUCER_RESEALED_CHILD_Q_DIGEST=ACCEPTED
CHECKER_RESEALED_CHILD_Q_DIGEST=ACCEPTED
```

This is load-bearing because those four q receipts become value vectors
1--4 at `:776` and enter every actor scalar.  Separately,
`_validate_dual_pivot` at `:650-676` checks the seal, final-raw name, and
normalized file digest, but does not replay the declared reduction,
remainder, lead, or scale; the fixture itself supplies an unrelated all-zero
normalized row at producer/checker `:1223-1238`.

### 4. EOF join repaired; Violation terminal broken

`ScalarEOF` carries raw dual, P1 manifest, global relation digest, counts,
value digests, and rolling head at producer/checker `:959-965`; checker
recomputes it and requires exact equality at `:1497` and `:1521`.  Task857's
attack now gives:

```text
RESEALED_WRONG_RAW_DUAL_EOF=REJECTED:RuntimeError:checker_result_join
```

`Violation` also contains the word-node and scalar-prefix digests
(`producer:941-945`, `checker:1438-1443`).  Nevertheless the common checker
report assumes every terminal has an `origins` field at checker `:1528-1530`.
A bounded, fully rehashed one-row P1 mutation produced a genuine first
violation and exposed the live failure:

```text
VIOLATION_PRODUCER_EXIT=0
VIOLATION_PRODUCER_SCHEMA=d972.r07.targeted-grade2.scalar-live.v13.Violation ORIGIN=0
VIOLATION_CHECKER_EXIT=1
VIOLATION_CHECKER_STDERR={"error":"'origins'","status":"REJECTED","verified":false}
```

Thus the EOF receipt closure improved, but the complete scalar receipt gate
does not accept its other legal terminal.

### 5. Task712 table semantics pass, receipt semantics do not

The exact table receipt keys, filename slot, actor, dimensions, encoding,
direction, map kind, body/footer/count/EOF, and explicit transpose equality
are checked at producer/checker `:301-339`.  Their exact identities enter the
root/main/child RawDual checks at `:710`, `:727`, and `:759`.

The workflow/checker JSON checks at `:249-287`, however, validate exact key
sets but only a subset of values.  In particular they do not join
`workflow.checker_result_sha256` to the checker JSON bytes and ignore such
semantic fields as `entry_count`, `entries_checked`, `source_dimensions`,
and both receipts' `verified` values.  An external 22,389,327-byte bounded
copy retained the pinned manifest/tables but made these canonical mutations:

```text
workflow: entry_count=0, checker_result_sha256=00...00, verified=true
checker:  entries_checked=0, source_dimensions={P:1,V_a:1}, verified=true

PRODUCER_MUTATED_TASK712_SEMANTICS=ACCEPTED:48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47
CHECKER_MUTATED_TASK712_SEMANTICS=ACCEPTED:48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47
```

The unmodified workflow/checker JSON byte digests were respectively
`3fc967d6851b03bcb5c6d9c662c05a5c32d80028b698c925b313fa9ae9cc68c8`
and `3d9dc1a40c37a91d00b114f166128a08281badd1a4cb0735008cbd1b3e7b3160`;
neither file digest is pinned by v13.

### 6. One-pass scalar hot path is present

Producer `read_scalar_p1` (`:807-857`) opens cache and instruction once at
`:820`, reads rows chronologically, computes all five dots, and closes with
both whole-stream hashes and ancestry.  Checker has its own loop at
`:1276-1328`, with its two opens at `:1291`.  Static search found no
`Presentation1`, `lift2`, or `96776` token in either v13 file.  Task554 bodies
are opened at the boundary and passed in memory to `_global_relations`; there
is no Task554 open in either scalar row loop and no dense defect matrix.

The public bounded producer result recorded:

```text
p1_cache_passes=1 p1_rows=16 extra_cache_opens=0
throughput_rows_per_second=34.862170230975856
```

This is a bounded path measurement, not a production throughput claim.

### 7. Public boundary and completed truncation

Public dispatch is direct at producer `:1425-1427` and checker `:1635-1637`.
The bounded descriptor is rigidly 16 rows/108 origins at producer/checker
`:381-394`; production remains rigidly 8,059/32,280 at `:39-46` and
`:397-401`.  A public fixture run therefore honestly reported:

```text
PUBLIC_SCALAR_RUN_EXIT=0   ScalarEOF origins=108 rows=16 passes=1 extra_opens=0
PUBLIC_SCALAR_CHECK_EXIT=0 PASS      origins=108 rows=16 passes=1 extra_opens=0
```

For the negative probe, I shortened the completed cache from 16 to 15 rows,
updated its byte count and SHA, updated the canonical completed P1 manifest
and parent receipts, and propagated the changed base-launch digest
into the separator receipt.  `rows=16` and `eof=true` remained declared.  The
public results were:

```text
PRODUCER_TRUNCATED_COMPLETED_EXIT=2
{"error":"UNKNOWN_RESOURCE:p1_cache_stream","status":"UNKNOWN_RESOURCE","verified":false}

CHECKER_TRUNCATED_COMPLETED_EXIT=1
{"error":"checker_cache_eof","status":"REJECTED","verified":false}
```

Producer explicitly raises `UnknownResource` on a short completed row at
`:823-828` and maps it to that public status at `:1432-1435`; this violates the
commissioned classification.

## Bounded commands and durable receipts

All Python bytecode and fixture data were under `%TEMP%`; no repository cache
was created.

```powershell
$env:PYTHONPYCACHEPREFIX = "$env:TEMP\shadow-atelier-task863-pycache"
python -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v13.py search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py
# exit 0

python search/d972_r07_targeted_grade2_owner_generated_join_v13.py --selftest
# exit 0; rows=16 origins=108 p1_cache_passes=1 extra_open_count=0
python search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py --selftest
# exit 0; rows=16 origins=108 p1_cache_passes=1 extra_open_count=0

python search/d972_r07_targeted_grade2_owner_generated_join_v13.py --task712-smoke "$env:TEMP\shadow-atelier-task712-9915928157"
python search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py --task712-smoke "$env:TEMP\shadow-atelier-task712-9915928157"
# both exit 0; pinned manifest 48c5d1f...1bdd47; five forward plus five adjoint tables read

python search/d972_r07_targeted_grade2_owner_generated_join_v13.py --scalar-run <external-temp-fixture-launch>
python search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py --scalar-check <same-launch>
# both exit 0 on the zero/EOF fixture
```

Independent UTF-8/LF receipts after all probes:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v13.py
bytes=80847 LF=1443 CR=0 BOM=false
sha256=2f4f7a4c9085908562cb637377a78d44536c3fbb6c7c1f0e75bd66625a4ce16c

search/check_d972_r07_targeted_grade2_owner_generated_join_v13.py
bytes=93148 LF=1653 CR=0 BOM=false
sha256=32bd9f564a61497f0fad3cb4e544cd4961778c79ed59f2a0330508f8a2ac938f
```

The separate missing boundary is explicit: production base launches stop at
producer/checker `:553-554` with `NOT_READY:parent.p1`; physical materializer
and current-S insertion stop at producer/checker `:1003-1028`.  Those absences
mean no production launch or grade-two result exists, but they do not explain
the bounded in-scope failures above.

VERDICT=FAIL
IMPLEMENTATION_ACCEPTED=no
ACTUAL_GRADE2_SCALAR_RUN=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false
