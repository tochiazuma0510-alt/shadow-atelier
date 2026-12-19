# Task 401 — corrected A4 identity pins v20/v27

Status: versioned correction complete; no production calculation, GHA
dispatch, or git operation was performed.

## Diagnosis

The previously reported checker hash `07aaf101...` was stale.  It belonged to
the intermediate 5431-byte v19 before the explicit legacy-authority migration
was added.  The finalized existing v19 is 6468 bytes with SHA-256
`26baeeb4c8a037b868c8acb35bf810740302db708ef46e8a13c768b7b14c3f89`.
Existing v19 and v26 were not overwritten.

## New versioned files

- `crosscheck/check_d972_r07_word_independent_successor_kernel_v20.py`
  - 6079 bytes
  - SHA-256: `ca74ac2ef1a37af40496a7aa144fccabe87019ac4dc84e9011837648d92ee737`
  - generated checker source: 267603 bytes
  - generated source SHA-256: `4e63a450faf3e1544eecd12581219e4cae05adccf2a7d982f73e7caad0897629`
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v27.g`
  - 76242 bytes
  - SHA-256: `df00b8e9a7a0ad8eda6767e746222cf3bd9f6015763f6d9d3fc53f41a0aba592`

The v27 driver pins checker v20 at 6079 bytes and the SHA above, updates all
driver/output/checkpoint/log names and markers to v27, and retains the exact
embedded v25 checkpoint payloads and RESUME seed logic:

- producer checkpoint: 25581 bytes,
  `595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445`
- checker checkpoint: 8991 bytes,
  `b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2`

Static checks confirm v20 restores the pinned generated source and retains the
`receipt_bytes` authority field.  The GAP driver is ASCII-only, and no local
heavyweight run was started.
