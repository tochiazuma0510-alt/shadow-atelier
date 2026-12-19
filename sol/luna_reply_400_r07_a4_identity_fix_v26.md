# Task 400 — A4 identity repair v26

Status: implementation complete; no production or GHA run was started.

## Versioned outputs

- `crosscheck/check_d972_r07_word_independent_successor_kernel_v19.py`
  - file bytes: 6468
  - SHA-256: `07aaf1010be22de83d755cff4c795bd5f77aac2f279e267a58eaf16d3dd3ebbd`
  - generated checker source: 267603 bytes
  - generated checker source SHA-256: `4e63a450faf3e1544eecd12581219e4cae05adccf2a7d982f73e7caad0897629`
- `search/d972_r07_word_independent_successor_kernel_gha_driver_v26.g`
  - file bytes: 76242
  - SHA-256: `5c4b245ce7b4f4b904fbfe2d7f391ae24b599abb256af555dd3a98fc62f7cc4e`

## Surgical changes

The v19 frozen-source patch adds exactly

```python
"receipt_sha256": RECEIPT_SHA, "receipt_bytes": RECEIPT_BYTES,
```

to the generated `Authority.identity`.  The resulting identity now has the
same receipt byte field as the v16 producer/checkpoint authority.  The v19
restore path accepts the old v25 embedded checker checkpoint only through a
read-only legacy identity projection with `receipt_bytes` removed; newly
written checkpoints use the complete v16-parity identity.  This preserves
RESUME without weakening the new identity.

The v26 GAP driver is a minimal v25 derivation: it pins checker v19 (6468
bytes and the hash above), updates the driver/output/checkpoint/log/marker
names to v26, and leaves the embedded checkpoint payloads and RESUME seed
logic unchanged.  Static decoding confirms both embedded payloads are
unchanged:

- producer checkpoint: 25581 bytes,
  `595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445`
- checker checkpoint: 8991 bytes,
  `b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2`

## Checks performed

- `python -m py_compile` passes for v19.
- `restore_frozen()` reproduces the pinned 267603-byte generated source and
  hash above; the generated identity contains one `receipt_bytes` field.
- v26 is ASCII-only, has no remaining v18/v25/old checker pin, and preserves
  the exact v25 checkpoint byte/SHA pairs.
- No local production calculation, GAP run, GHA dispatch, git operation, or
  unrelated file edit was performed.
