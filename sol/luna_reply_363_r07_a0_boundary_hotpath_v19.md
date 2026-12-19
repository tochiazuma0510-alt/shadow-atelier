# Luna reply 363 — A0 boundary hot path v19

Created only the four task-363 files.  No execution, GHA, git, SELFTEST,
mutation, fixture, retry, or speed claim was made.

| file | bytes | SHA-256 |
|---|---:|---|
| search/d972_r07_history_free_positive_fast_resume_v19.py | 7726 | 9677e891df9b21870de9000d8d33f88bd56ca217e82892a07e75c5dba6972fc2 |
| crosscheck/check_d972_r07_history_free_positive_fast_resume_v19.py | 3169 | 0bfc4905574669bb29ed122283165a236f6965674d6d887b497a5bc9efea5a64 |
| search/d972_r07_history_free_positive_fast_resume_gha_driver_v19.g | 7018 | 338b754ec3ee7510f4eb03f063f2c1ef6b1e38add20fb69f60cfbbd4dba56a02 |
| sol/luna_reply_363_r07_a0_boundary_hotpath_v19.md | pending | pending |

Exact replacements applied over the authenticated frozen v13 owner while
retaining every v18 substitution:

1. At descriptor construction, validate both
   h_inverse*h=1 and h*h_inverse=1 once.  The worker and parent
   per-pair t*h=g checks are removed; t=g*h_inverse remains.
2. Persistent fork workers use only a decode memo keyed by the exact
   (block, raw_blob) pair.  No terminal, correlation, coefficient, dual,
   descriptor, or accumulator is cached.
3. FormalReducer.exact_dual accepts the already computed target remainder
   and solution DAG node in the positive loop.  The existing annihilator
   replay remains before use.
4. Only the boundary_pairs limit changes, from the v18 80,000,000 value to
   500,000,000.  Other resource limits are untouched.
5. The existing 60-second producer progress line now appends
   boundary_pairs, candidate_words, retained_columns, and dag_nodes from
   current counters; no scan was added.

The independent checker is pinned to the v19 producer and applies the same
descriptor inverse-canary hoist and removal of its two per-pair checks.
There was no omitted non-unique optimization: no other matching site was
changed, and no broader cache was introduced.  The driver has distinct v19
outputs, exact producer/checker pins, one producer call, one checker call,
and the v18 fail-closed Common/UNKNOWN_RESOURCE checkpoint rules.
