# Task 402 — paired A4 checkpoint identity v21/v28

Status: versioned correction complete; no production calculation, GHA
dispatch, or git operation was performed.

## Changes

- `crosscheck/check_d972_r07_word_independent_successor_kernel_v21.py`
  - 6210 bytes
  - SHA-256: `2bfc16441729e86d5e0a3b7b7a3417127d890aa6717b94f512eeb54289316965`
  - generated checker source: 267733 bytes
  - generated source SHA-256: `49821b6a9eab66fee4ba69f3147fba18c817624e518945929b85caec37daa45d`
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v28.g`
  - 76243 bytes
  - SHA-256: `13c356a354a50f521d6e5bc19ab8cf55f739952056ab824c3f1b4bf7cb608571`

The v21 restore gate retains schema, owner, and self-seal checks, but replaces
the Cartesian product with exactly two paired alternatives:

1. current `authority.identity` together with the runtime v21 checker SHA;
2. legacy authority without `receipt_bytes` together with the frozen v17
   checker SHA.

The v28 driver pins the exact live v21 file (6210 bytes and the hash above),
updates checker/driver/output/checkpoint/log names and markers to v28, and
leaves the embedded checkpoint payloads and RESUME seeding unchanged:

- producer checkpoint: 25581 bytes,
  `595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445`
- checker checkpoint: 8991 bytes,
  `b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2`

Static execution of `restore_frozen()` confirms the generated-source hash and
the single `receipt_bytes` field.  The driver is ASCII-only.  Prior v19/v20
and v26/v27 files were not overwritten.
