# Luna reply 398 — r07 C_rel occurrence closure v2

## Result

Created the requested versioned files only (producer, independent checker, GHA driver, and this reply). Existing v1 files were not modified.

## Exact artifacts

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_crel_occurrence_closure_v2.py` | 26765 | `2ef9e19e70f851c1b8456f472e097f0707b5432953dd992e494e172cf48a5ce7` |
| `crosscheck/check_d972_r07_crel_occurrence_closure_v2.py` | 33839 | `a88fc4c7777a1fdc9d5ce9365807cd7caed58b2ef0b6d7e0d75a979de4ace26c` |
| `search/d972_r07_crel_occurrence_closure_gha_driver_v2.g` | 7932 | `5ce5a198fea1725b3d0890ccdba28c662b52dfd3a93f09debb9e28e23484b46f` |

The driver embeds the producer/checker pins above and uses the v2 schema/output paths.

## Surgical fixes

- Producer `restore_v12()` now returns the frozen owner separately; `occurrence_roster` receives that exact namespace for `BRIDGE_OWNER_LAYOUT`, while the task382 namespace remains separate for `frozen_identities` and authority binding.
- Checker applies the same separation for `restore_v14()` / `CHECKER_BRIDGE_OWNER_LAYOUT`, with a distinct task382 namespace retained for identity and authority checks.
- Every action transition preserves pre-reduction `candidate_ancestry`, records normalized `reduced_ancestry` separately, and checks/records `direct_candidate_raw` replay before `insert()`, including rank-dependent transitions.
- The checker independently performs this direct replay and validates producer transcript replay fields before exact transcript comparison.
- Positive checker sealing emits the exact JSON boolean `complete: true`; UNKNOWN envelopes retain `complete: false`.

## Checks

- `python -m py_compile search/d972_r07_crel_occurrence_closure_v2.py crosscheck/check_d972_r07_crel_occurrence_closure_v2.py`: passed.
- `python -B` AST parse/static hash check: passed for both Python files; hashes and byte counts match the embedded GHA pins.
- v1-to-v2 diff summary: producer `19 insertions/12 deletions`; checker `41 insertions/15 deletions`.
- GHA driver pin self-check: producer/checker paths, v2 output base, byte counts, and SHA-256 constants match.
- No production, SELFTEST, GHA dispatch, GAP, git, or network execution was performed.

## Claim boundary

The v2 receipt/verdict retains rank-0 completeness, exact forward closure, reverse two-way span comparison, direct basis and candidate ancestry replay, owner pins, and explicit UNKNOWN boundaries. It claims only computed `W_C` in raw occurrence space. It does not claim actual `L/[J,L]`, leading-onto, compatible lift, fake/Ihara witness, or Lean verification.
