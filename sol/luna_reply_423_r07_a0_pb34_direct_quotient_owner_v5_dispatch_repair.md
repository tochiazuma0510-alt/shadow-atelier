# Task423 v5 dispatch repair report

Created only the four authorized v5 outputs:

- `search/d972_r07_a0_pb34_direct_quotient_owner_v5.py`
- `crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v5.py`
- `search/d972_r07_a0_pb34_direct_quotient_owner_gha_driver_v5.g`
- this reply

## Changes

- Corrected legacy `tau` conversion using `k[2:] == b"tau"`; empty and mixed-coordinate rows are preserved.
- Actor application groups by `(ordinal, block)`, caches each occurrence actor once per letter, contracts NEW-coordinate sections once per group, and preserves all occurrence tags and normalized exponent coordinates.
- Removed per-source `_original_row` retention. Physical and action sources are reconstructed from occurrence pivots and the authenticated six-row `[5:11]` roster. Positive output is downgraded to `COMMON_CANDIDATE` with every promotion flag false.
- Added v5 binding salt, streamed whole-checkpoint and inner-seal checks, phase/cursor/expression/source validation, coarse durable saves, resume telemetry, quotient rank/pivot-nnz telemetry, RSS soft cap `4,800,000,000`, and the invariants `eliminated_boundary_rows=0` and `old_boundary_closure_present=false`.
- The checker is intentionally a fail-closed candidate-envelope checker; it rejects `COMMON_WORD` and emits `CANDIDATE_ENVELOPE_PASS` only after sparse final-zero replay.
- Driver uses unique v5 names, preserves checkpoints, resumes authenticated state, streams logs, passes `--rss-bytes 4800000000`, and pins both producer/checker byte count and SHA-256.

## Bounded verification

```text
python -m py_compile search/d972_r07_a0_pb34_direct_quotient_owner_v5.py crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v5.py
python search/d972_r07_a0_pb34_direct_quotient_owner_v5.py --mode FIXTURE
R07_A0_PB34_DIRECT_QUOTIENT_OWNER_V5 FIXTURE_PASS
python crosscheck/check_d972_r07_a0_pb34_direct_quotient_owner_v5.py --self-test
R07_A0_PB34_DIRECT_QUOTIENT_CHECKER_V5_PASS {"candidate_envelope":true,"mutation_gates":5,"status":"FIXTURE_PASS"}
```

Final pins:

| file | bytes | SHA-256 |
|---|---:|---|
| producer v5 | 13350 | `08219283b8f65c34e81091c6078e4f6c1dff38352b9936c1e84252640e2a9b81` |
| checker v5 | 6788 | `264be8d9f18da47a1c155cc8a07e8e70a7bf9bec3b1d347a26636caa006b7271` |
| GHA driver v5 | 2775 | `4b2c8142bdd442ac63524c63f9c83d1ab54450cb18a6f03998790acb25508e4b` |

No production A0 run, GHA dispatch, commit, or push was performed.
