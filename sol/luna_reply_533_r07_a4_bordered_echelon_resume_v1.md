# Luna reply — Task533 A4 bordered-echelon physical resume v1

## Result

Bounded implementation is complete. Recommendation: **GO** for an independent
Sol(max) audit of the implementation and transport; **STOP** for any A4
completion or production-progress claim until that audit and the authorized
continuation run succeed. No 841-MB production run, GHA dispatch, or git
operation was performed.

## Four designated deliverables

1. `search/d972_r07_word_independent_successor_kernel_v26.py`
   implements one materialized boundary B owner, immutable raw K rows,
   boundary-normal Z rebase, v273/v285 coefficient-ledger replay, v274 dual
   pullback, authenticated streamed base restore, and base-plus-delta writes.
2. `crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py`
   independently replays with a max-remaining-coordinate pivot convention,
   reconstructs candidate columns and full-D correlation, and validates the
   bordered physical chain without trusting producer migration flags.
3. `search/d972_r07_word_independent_successor_kernel_gha_driver_v48.g`
   is ASCII-only, pins all listed source/proof/input identities, downloads and
   hashes the exact release ZIP, streams only the ordinary head/base/deltas,
   then runs one producer and conditionally one checker.
4. This reply.

Post-base B deltas use a bordered gate that permits normalized scale 2 while
the frozen K=0 migration gate remains strict scale 1. The producer also
re-authenticates delta bodies after the base ZIP identity is established and
restores base dual events into the live chain.

## Frozen base and transitive pins

The driver pins release asset
`artifact_9831693721_gap-run-out.a4-row27-open-query.zip`, URL exactly as in
the commission, at `841367330` bytes with SHA-256
`2f77b0d3e24009a669761f1066e9e61dd79c88c14a85fd092e85cc11b70dd0b7`.
It pins run `33579631937`, job `100090966487`, head
`efaa6234d5ea12c9f81dcb1f33f0609387964475`, sequence `1877`, next row `27`,
accepted/examined `112355/112376`, and B/K ranks `112355/0`.

Generated-source pins reported by the wrappers are:

- v26 generated: `365327` bytes,
  `eecff859c823ebc2a0302e1c5f720a0aa087e622ed78d334f3df2cacdac00b14`;
- v36 generated: `348399` bytes,
  `3ca9eccdb518969e8651b1f1170374d6a4c43befa3e0f465d0a39fcf183025ff`;
- frozen v25 generated: `286439` bytes,
  `e4fb7ead7e1dcfc5806574481f1e83e008991e516de20e2eb3a67753fec03098`;
- frozen v35 generated: `312553` bytes,
  `2ffcdede9a20acdd99bab3c4847db4c4a4f013e33fc151ac01b77f088d21df75`.

## Bounded checks

All commands below ran from the repository root and exited 0. Temporary ZIP
data used by fixtures and the GAP parse script was outside the repository.

| Command | Elapsed | Result |
|---|---:|---|
| `python -B -m py_compile search/d972_r07_word_independent_successor_kernel_v26.py` | 0.139 s | PASS |
| `python -B -m py_compile crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py` | 0.123 s | PASS |
| `python -B search/d972_r07_word_independent_successor_kernel_v26.py --fixture` | 0.647 s | PASS; B view rows 32, combined B copies/maps 0, K rank `[1,1]`, delta resume true, scale-2 delta gate true |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py --self-test` | 0.369 s | PASS; independent rows 3, streamed member peak 1, combined copies 0, delta resume true, scale-2 delta gate true |
| `python -B search/d972_r07_word_independent_successor_kernel_v26.py --source-patch-info` | subsecond | PASS; generated pin above |
| `python -B crosscheck/check_d972_r07_word_independent_successor_kernel_v36.py --source-patch-info` | subsecond | PASS; generated pin above |
| `& .\\gap.ps1 %TEMP%\\task533_gap_parse4.g` (`ReadAsFunction` only) | 2.999 s | GAP parse exit 0 |

The v26 fixture output was `status=PASS` with
`bordered_membership`, `coefficient_ledger_replay`, `dual_K0_and_K`,
`migration_mutation_rejected`, `base_delta_resume`,
`single_large_boundary_owner`, and `resource_positive_exclusive` all true.
The v36 output was `status=PASS` with
`membership_remainder_agree`, `ledger_equation_replay`, `dual_K0`,
`interleaved_B_after_K_fixture`, `migration_mutation_rejected`,
`base_delta_resume`, and `resource_positive_exclusive` all true.

The final driver byte scan found zero non-ASCII bytes and zero NUL bytes; it
contains no `extractall`, production `--fixture`/`--self-test`, or git command.
No Task533 output path was left in `ci/out`.

## Deliverable bytes and SHA-256

- v26 producer: `83978` bytes,
  `63a37c69eb41ef66c3d855ca9ab86fa9443ff03a848ea0c71e15b56e386857c3`;
- v36 checker: `39762` bytes,
  `7a6450f8bb9bf660dbc384d25c6918603e42fd73c4a910eb7d0227b642ceedeb`;
- v48 driver: `17776` bytes,
  `48d4c8e8da9bf1c15075325d4cae44f82d95064cc1429f5c7a5ef2c4ea49a6f4`.

The frozen v25/v35 source, v47 parent driver, seven proof documents, Task532
reply, and five authority inputs are pinned in v48 with their byte counts and
SHA-256 values; no frozen file was modified.

Fixture success is not actual A4 progress. The implementation remains an
unaudited candidate pending independent replay and authorized production.
