# Luna task 715 — P1 semantic producer v3 exact-pin repair

## 0. Scope

Repair only the three finite blockers in Task714.  Do not redesign arithmetic,
add generic hardening, run real Task554 artifacts, run GHA, or perform git.

Read in full:

- `sol/sol_reply_714_audit_r07_task711_p1_semantic_v2.md`
- `sol/luna_reply_711_r07_p1_componentwise_semantic_finite_repair_v2.md`
- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v2.py`

Create without overwriting v2:

- `search/d972_r07_grade2_p1_componentwise_semantic_replay_v3.py`
- `sol/luna_reply_715_r07_p1_semantic_exact_pin_repair_v3.md`

## 1. Exact immutable constants

Bind the four equality records to this exact ordered object, extracted from the
authenticated Task554 prepare body and its blob receipts:

```text
0 record 2a1f0b96effc5bb808d70303f63f78cbc4ef069d80290e5d2f24b072948fcee2
  lower  46beeda1dfca7a228eafc9fbf030eb3ccd87c5009c380bae39efa4d17dda7837
  lifted 08632b4f3c0a8b0163926d48b406a58417038e427c902da56391c57963b4ab2b
1 record 2eb0b06da23e6bb45066cb9db0d0bf8c1d6676e6f85067c0eb9da48afa1149fa
  lower  8a37de95859793ef3c8321d18de09590c28ec5adbc9025e70f819426a8d89333
  lifted 14ea8ee3833f11250d18beac102b3e8b8d759ca13e0f8230069ece5f395cf364
2 record 10725c2587ce2c9f8b19df2d62be48dd01a16349f60ad9c604b9fb278052a7df
  lower  ee6ee8c731be47024b9f6656a31100139ddc4ca685c568427d8fe90b172a60b4
  lifted 0609799f1bf4ba0fd534592c71ed22bee9c69b558930a4eddd745adf386076c4
3 record 547720cf7162f84957a3f2c5bb7af42fe618641f3a89796814a577bb9ae57b7e
  lower  3b9be2ac16be5a4394c164f759a6e4414b65c597ee77d42830e33aeaa5fb0b48
  lifted 7a3f436f4f2e324f0784f40efb975c31a24d845c350b0819f61b727aead3bec5
```

The SHA-256 of canonical ordered equality records (with the existing canonical
newline convention) is exactly
`42d64690bf042a0b1e5f67fb6f0908855c74fef1cf43def4bc666a90ac8bf77e`.
The join validator must require both exact record-by-record equality and this
exact digest; coordinated mutation plus recomputation must fail.

Bind block `dag_sha256` by index exactly to:

```text
0 b7dc7ca9d551e0e788ff48576c05fed30c95a1f54a60991415926f448c6fb115
1 5a35f0949436ef2998638f8ad0ab57d0feec2f44c5054c711d35d71d8edc3258
2 221c47b73a6ead9b7fe03640ca7e99fd2df68bf7a65328e7909933d04d45454b
3 2a2be062e35111faaf87bd303be80774dea76ec659bab0b59fe4678ad0d4e6e9
```

The block phase already reconstructs each exact DAG.  The join must now require
the corresponding fixed digest, not merely valid hex syntax.

## 2. Exact CLI phase exclusion

Exactly one of selftest, prepare replay, block replay, or join receipts must be
selected.  `--index` is required only with block replay and forbidden with all
other phases.  Reject missing, duplicate or cross-phase options before doing
work.  In particular `--selftest --index 0`, prepare+index, and join+index must
return nonzero.

## 3. Preserve v2 repairs

Preserve every Task711 repair unchanged, including packet ranges/EOF, complete
Q1 endpoint parity and Walsh table, context cache, deque FIFO, three-value
envelope, live block/packet fixtures, strict nested types, and exact 65,340
arithmetic.  All downstream claims remain false and
`independent_checker=false`, `verified=false`.

Add bounded live mutations for:

- one valid-hex but wrong DAG digest;
- one equality record changed with its aggregate digest recomputed;
- all forbidden `--index` combinations through the production CLI validator.

Run only `py_compile` and bounded selftest/CLI fixtures.

## 4. Reply

Reply with exact changed files, bytes/LF/final-LF/SHA-256; code locations for
the three repairs; exact commands/results and rejection counts; and
`REAL_TASK554_REPLAY=DEFERRED_TO_GHA`, `verified=false`.
