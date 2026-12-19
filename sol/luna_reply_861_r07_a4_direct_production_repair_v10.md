# Luna Reply 861 -- narrow A4 v10 direct production repair

## Scope

Implemented only the four files authorized by the task:

- search/d972_r07_word_independent_successor_kernel_v35.py
- crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py
- search/d972_r07_word_independent_successor_kernel_gha_driver_v57.g
- this reply file

The four failed gates are repaired narrowly. Producer and checker now use
the same byte recurrence,
sha256(previous_head_bytes || canon({kind,keys,body})), with schema
d972-r07-word-independent-successor-kernel/v53/physical-bridge-seed-v1.
The physical owner loads a typed sealed origin seed and captures origin/base,
local, and terminal replay bodies independently; the exact relation compares
all three (count,head) pairs. The one-item known answer is
802f27db9255078a707541c0e130efba5d23991222d96ad368e2399f79192c4c.

Terminal validation accepts the pinned ZERO dialect without inventing
row_digest, sources terminal bodies from the sealed physical completed
roster, and binds every MEMBER/ZERO load-bearing field. The RESOURCE wrapper
calls the captured pre-install local-shard callable and the bounded fixture
enters the installed
_validate_terminal_v44_route -> _validate_resource_v44 ->
_validate_physical_v44 chain. Its local shard is nonempty and its K
construction counter remains zero. The positive fixture reaches the
installed generated positive result and comparator through bounded
authority/reader seams, with independently built producer/checker
K/kernel/closure objects and the raw-scale-2/stored-scale-1 case retained.

## Verification

All commands were run from the repository root:

| command | result |
|---|---|
| python -B search/d972_r07_word_independent_successor_kernel_v35.py --fixture | exit 0, JSON status=PASS |
| python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py --fixture | exit 0, JSON status=PASS |
| $taskPycache = Join-Path $env:TEMP 'shadow_861_pycache'; $env:PYTHONPYCACHEPREFIX=$taskPycache; python -m py_compile search/d972_r07_word_independent_successor_kernel_v35.py crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py | exit 0 (PY_COMPILE_OK C:\Users\81905\AppData\Local\Temp\shadow_861_pycache) |
| python -B search/d972_r07_word_independent_successor_kernel_v35.py --source-patch-info | exit 0 |
| python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py --source-patch-info | exit 0 |

Producer fixture counters:

base_reconcile=1, complete_head=1, eof_reload=1, live_add_boundary=3,
local_apply=1, origin_auth=1; owner counts
B_rows=3, combined_dense_maps=0, duplicate_metadata_lists=0,
packed_B_owners=1.

Checker fixture counters:

base_archive=1, bridge_bodies=168, candidate_reductions=7,
independent_positive=1, local_shards=1, ordinary_base_reads=1,
ordinary_head_reads=1, ordinary_reader=3, ordinary_segment_reads=3,
physical_validation=3, positive_compare=1, resource_K_construction=0,
resource_validation=1, terminal_body_checks=1, terminal_transitions=1;
owner counts
B_metadata_owners=1, combined_dense_maps=0,
ordinary_full_states_retained=0, packed_B_owners_peak_RESOURCE=1,
packed_B_owners_peak_positive=1.

Decisive bounded controls are all true, including
independent_bridge_relation, bridge_known_answer, forged_bridge_rejected,
terminal_load_bearing_mutations_rejected, resource_real_physical_chain,
resource_nonzero_local_relation, resource_virtual_K_without_construction,
positive_route_exercised, positive_constructed_independently,
positive_compare_exercised, independent_one_owner_scale_two,
ordinary_each_buffer_once, row28_ordinary_continuation, and
genuinely_sealed_eof. The checker reports
production_archive_opened=false and positive_authority_opened=false; the
producer reports production_archive_opened=false.

## Receipts and source pins

| file | bytes | LF | SHA-256 |
|---|---:|---:|---|
| search/d972_r07_word_independent_successor_kernel_v35.py | 105735 | 1849 | 707d0c0f092c78762f29cb385ae51734de6796361f5cfa8222ff7fe09de11ce4 |
| crosscheck/check_d972_r07_word_independent_successor_kernel_v45.py | 175026 | 2983 | c96e39a9804a4cf7ae6ed69b1465be8e2f739452c7b53d67e82ab03395ec4d87 |
| search/d972_r07_word_independent_successor_kernel_gha_driver_v57.g | 5877 | 33 | cf9d90c183dfed4b88643c62a2373503a229048a475c9274e85daebe69fe6b30 |

The v57 driver pins the v35 producer at
105735/707d0c0f092c78762f29cb385ae51734de6796361f5cfa8222ff7fe09de11ce4
and v45 checker at
175026/c96e39a9804a4cf7ae6ed69b1465be8e2f739452c7b53d67e82ab03395ec4d87;
its generated shell target is ../task851_v57.sh. The source-patch-info
base pin remains
841367330/2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7
at
https://github.com/tochiazuma0510-alt/shadow-atelier/releases/download/archive-gha-checkpoints/artifact_9831693721_gap-run-out.a4-row27-open-query.zip.
The pinned producer owner is v30
126082/e86a07fe6a2f8fb3839e627bf1503890a78b470d7fc7d9d19193026333dbb69d;
the pinned checker owners are v40
123232/32c6b5c9c8d2759c5f474b5cbedc87d15bff15ea2e29858509dd97af7b04022f
and v36
39762/7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb.

The GAP driver was not executed, no production/GHA run was performed, and
the 841 MB archive was not opened. The generated production command
contract is prepared only; it is not execution evidence.

A4=1/3 THROUGH ROW26
SAFE_TO_DISPATCH_GHA=no until independent Sol audit
COMMON/COFINAL_LIFT/FAKE/IHARA=NOT_DECLARED
verified=false

R07_A4_DIRECT_PRODUCTION_REPAIR_V10_IMPLEMENTED_AUDIT_REQUIRED
