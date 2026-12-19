# Luna 865 -- v14 scalar-live owner repair receipt

## Scope

Read in full: `sol/luna_task_865_r07_grade2_scalar_live_owner_v6.md`,
`sol/sol_reply_863_audit_r07_grade2_scalar_live_owner_v5.md`,
`sol/luna_task_860_r07_grade2_scalar_live_owner_v5.md`, the v13 producer and
checker, the registered prebuild checker, and v533/v534.  Only these three
authorized outputs were created:

- `search/d972_r07_targeted_grade2_owner_generated_join_v14.py`
- `search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py`
- this receipt

No production/physical provider, current-S owner, workflow, GHA, 641 MB
artifact, git operation, or generic hardening was used.

## Repairs

1. Producer and checker now independently execute the authenticated
   affine-Fox `qnorm -> evaluate_seed -> full_project` degree-two path from
   the immutable word/context pins.  The coordinate formula and fixture-zero
   shortcut are gone.  The bounded basis covector `q=e_0`, zero-based
   `seed=2`, `character=0` gives `2` on both implementations and on the
   registered row semantics.  All 44 row streams cross-match the registered
   hashes:

   ```text
   c0 9e123f653d0584aae0a048d94121e6a526702901d82b5d28b5f18f51a8ea4f1d
   c1 de0cbf27c3adc01874f3b7af25ff70fa0c56f13e01ec4939f91b5830ee3821b8
   c2 0a1c5f4aa0b49a66e2dbf0c1e659416f518a858030d47d6582b65ed2c9a30e7a
   c3 ba3c0d6c6483be36d4b2a47fed1188ad35460fa9db5ff25a7312d275db706fec
   ```

2. Current-S is file-backed and streamed one packed row at a time.  Width,
   generation, row order, rolling head, `lambda(S_i)=0`, `rho2`, and
   `lambda(rho2)=1` remain joined.

3. Every scalar child now joins its exact `(final_raw_parent, appended_actor)`
   word node and q receipt SHA to the child declaration.  DualPivot replays
   the raw remainder, lead, raw leading scalar, scale, normalized q, insertion
   id, and rank transition; an unrelated self-consistent zero row is rejected.

4. Checker terminal dispatch accepts exact `ScalarEOF` and exact `Violation`
   dialects.  The latter reports `origin_id`, `origin_kind`, and nonzero
   scalar without indexing `origins`.

5. Task712 workflow/checker bytes and SHA pins are joined to the canonical
   files.  Exact counts, process receipts, dimensions, roster/order,
   occurrence/identity fields, markers, statuses, and `verified=false` claim
   flags are enforced.  The accepted raw receipt pins are:

   ```text
   manifest bytes=24277 sha256=48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47
   workflow bytes=1034 sha256=3fc967d6851b03bcb5c6d9c662c05a5c32d80028b698c925b313fa9ae9cc68c8
   checker  bytes=1133 sha256=3d9dc1a40c37a91d00b114f166128a08281badd1a4cb0735008cbd1b3e7b3160
   ```

6. A coherently resealed completed short cache/instruction is classified as
   `REJECTED` by both public paths; resumable resource interruption remains
   `UNKNOWN_RESOURCE`.

## Bounded release commands and results

All bytecode and fixtures were external under `%TEMP%`; no 641 MB artifact was
opened.

```powershell
$env:PYTHONPYCACHEPREFIX = "$env:TEMP\shadow-atelier-task865-v14-pycache"
python -m py_compile search/d972_r07_targeted_grade2_owner_generated_join_v14.py search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py
python search/d972_r07_targeted_grade2_owner_generated_join_v14.py --selftest
python search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py --selftest
python search/d972_r07_targeted_grade2_owner_generated_join_v14.py --task712-smoke "$env:TEMP\shadow-atelier-task712-9915928157"
python search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py --task712-smoke "$env:TEMP\shadow-atelier-task712-9915928157"
python search/d972_r07_targeted_grade2_owner_generated_join_v14.py --scalar-run <external-temp-zero-or-violation-scalar-launch.json>
python search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py --scalar-check <same-external-temp-scalar-launch.json>
```

The compile, both selftests, and both Task712 smokes exited `0`.  Each smoke
reported `manifest_sha256=48c5d1f455e775cbcb3d887248de72d6bbda9df25deb5bafb8f02c8d121bdd47`,
`used_tables=5`, `verified=false`.

The final public zero/EOF fixture exited `0` for producer and checker:

```text
producer: ScalarEOF rows=16 origins=108 p1_cache_passes=1 p1_rows=16
          seed_evaluations=44 raw_edges=4 separator_rows=2 task712_tables=10
          scalar_records=108 extra_cache_opens=0
          throughput_rows_per_second=34.074445422538
checker:  PASS ScalarEOF rows=16 origins=108 p1_cache_passes=1
          seed_evaluations=44 extra_open_count=0
```

The final public genuine first-origin violation also exited `0` for both:

```text
producer: Violation origin_id=0 origin_kind=seed seed=0 scalar=2
          scalar_records=1 p1_cache_passes=1 extra_cache_opens=0
          throughput_rows_per_second=34.73486336031679
checker:  PASS Violation origin_id=0 origin_kind=seed scalar=2
          rows=16 p1_cache_passes=1 seed_evaluations=44 extra_open_count=0
```

Public separately resealed mutation matrix (producer/checker each exited `1`,
`REJECTED`):

```text
S-row current-S coordinate       separator_lambda_current_s
S-head rolling digest            separator_rolling_head
generation                      raw_chain_separator_join
lambda payload                  raw_chain_separator_join
rho2 payload                    separator_lambda_rho2
child q digest (q bytes same)   raw_child_receipt_join
DualPivot normalized all-zero   dual_pivot_normalized_shape
```

Task712 canonical/resealed semantic probes all rejected at the pinned receipt
join on both producer and checker (`REJECTED`, exit `1`): workflow
`entry_count=0`, workflow wrong `checker_result_sha256`, workflow
`verified=true`, checker `entries_checked=0`, checker
`source_dimensions={P:1,V_a:1}`, and checker `verified=true`.

The wrong-RawDual EOF result was rejected by the public checker at
`checker_result_join` (and the producer/checker public receipt comparison did
not accept it).  A coherently resealed 15/16 completed cache probe was rejected
by both public CLIs:

```text
producer exit=1 REJECTED p1_cache_completed_truncated
checker  exit=1 REJECTED checker_cache_completed_truncated
```

## Output byte receipts

Independent UTF-8/LF scan after all edits:

```text
search/d972_r07_targeted_grade2_owner_generated_join_v14.py
bytes=104642 LF=1932 CR=0 BOM=false
sha256=a20fb61a3bad1c9bdfcb5c1c4a10549a1413d7607e94e4ce3734b0415afaefda

search/check_d972_r07_targeted_grade2_owner_generated_join_v14.py
bytes=119357 LF=2156 CR=0 BOM=false
sha256=866f5649805b4a932c1712ecf84295e90803f2ca9059b6b505ef3d30a4ada705
```

VERDICT=IMPLEMENTED_AUDIT_REQUIRED
IMPLEMENTATION_ACCEPTED=yes
ACTUAL_GRADE2_SCALAR_RUN=false
cross_checked=false
GRADE2_MEMBER/NONMEMBER=NOT_DECIDED
A0/COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

R07_GRADE2_SCALAR_LIVE_OWNER_V6_IMPLEMENTED_AUDIT_REQUIRED
