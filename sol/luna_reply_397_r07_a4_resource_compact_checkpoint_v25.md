# Luna reply 397 — R07 A4 compact resource checkpoint v25

Status: bounded implementation complete.  The package contains only the
versioned v16 producer, v18 checker, v25 driver, and this reply.

## Outputs

| file | bytes | SHA-256 |
|---|---:|---|
| `search/d972_r07_word_independent_successor_kernel_v16.py` | 15991 | `bbd2c2093da3f18d2ea298c5d6955d987d4acbfc6eeb2dc9665abdad556bb2a7` |
| `crosscheck/check_d972_r07_word_independent_successor_kernel_v18.py` | 5133 | `299737f2f4b439bdd66ecae14c6425544a3efc4910e1feaa384ca04a32856916` |
| `search/d972_r07_word_independent_successor_kernel_gha_driver_v25.g` | 76242 | `efb9a08a74d4d4cabea9d53f98aa9659fadf51c2de2aad6aa4b1f884dcb1b900` |

The v16 live basis uses a pooled sparse-key table, packed `array("I")`
indices plus `bytearray` coefficients for echelon rows, pooled active-key
membership, and compact chronological insertion events.  Row arithmetic,
elimination order, canonical pivots, complete ancestry, and the 64-examined
cap remain inherited from v15.  Checkpoint JSON is canonicalized back to the
same sparse mapping representation.

## Checkpoint migration and portability

The producer writes schema
`d972-r07-word-independent-successor-kernel/v6/checkpoint/v24`.  It accepts
the predecessor v1 schema only when the code hash is the frozen v15 hash
`964b2311ac4f2a06ec2a1136e4ff798a9db1760da83bc2809deb912d9c238be7`; new
checkpoints require the v16 physical code hash.  The v18 checker accepts both
producer schemas with their corresponding code pins and fixes the task198
identity path so a producer `UNKNOWN_RESOURCE` is transported as such.  The
checker’s own v1 resume checkpoint accepts only the frozen v17 checker hash.

For a fresh RESUME checkout, v25 embeds the exact sealed predecessor
artifacts and installs them before the inner driver is read:

- producer: 25581 bytes, SHA-256
  `595213bab8936ef10e94ce90ccf526c105d02d871c4dc5d02b6c76cb51593445`,
  `next_row=25`;
- checker: 8991 bytes, SHA-256
  `b96919b38272d87a6885da98a18603065d1c2ccf805cd2c4f65dd22e32ed7af2`.

An existing destination is accepted only on an exact byte/SHA match; an
embedded or destination mismatch fails closed.  There is no TEMP-path or
cross-run artifact dependency.

## Bounded checks

- Restored v16/v18 generated sources matched their pinned sizes/SHA-256 values
  (`232872`/`01aaff4b64d39b8f56569d079b10df2dc12657a6a7c4a7cefb7449241d303863`
  and `267431`/`c5a3c776285a18a67cce337e0e55a32e8eb26394be2fb6091edd0893b2814a1b`) and compiled.
- A small Echelon comparison against v15 preserved reductions, rows, and
  pivot order; packed-row/canonical/active-registry toy checks passed.
- The embedded producer/checker hex decoded exactly to the supplied TEMP
  artifacts; v25 base-driver pin and all 16 replacement cardinalities passed
  a static gate.
- GAP 4.16.0 `ReadAsFunction` accepted the v25 driver parse-only; output had
  only the expected unbound-global warnings and no syntax error.
- No production run, GHA dispatch, SELFTEST, git, network, or large fixture
  processing was performed.

`TASK397_R07_A4_COMPACT_RESOURCE_CHECKPOINT_V25_IMPLEMENTED`
