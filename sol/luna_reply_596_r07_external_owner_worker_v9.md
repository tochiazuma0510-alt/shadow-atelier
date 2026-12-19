# Luna reply 596 — external-owner worker v9

指定4ファイルのみを作成しました。v8を凍結し、Task591のbounded v9 repairを適用しました。

- C: transactional UNKNOWN_RESOURCE continue、canonical packed lookup tables（subtract/scale-two/first-trit）、monotone packed cursor、session-owned ledger/response buffer、single body write、v9 wire magic、strict config/state checksを実装。
- Python: lifetime stdout pump、short-read loop、deadline時 kill/close/join poison、positive IDs/first-lead equality、checked durable writes、offset/transcript lockstep、canonical companion checks、v9 schema/magic、CLOSE/CLOSED/EOF/exit checks、exhausted cursorのnext fields `None`、resume campaign suffixを実装。
- checker: v9 wire/schema、finite exact-reader、wrapper timeout、bounded campaign pathを更新。workflow/GHA/production/Task565は変更・実行していません。

ローカル検査（compilerなしのため dense/referenceのみ）:

```text
python -B -m py_compile search/d972_external_owner_gf3_worker_v9.py search/check_d972_external_owner_gf3_worker_v9.py
=> exit 0
python -B search/check_d972_external_owner_gf3_worker_v9.py
=> {"accepted_reference":3,"caps":"NOT_RUN_NO_COMPILER","close_cursor":"NOT_RUN_NO_COMPILER","compiled_campaign":"NOT_RUN_NO_COMPILER","compiled_service":"NOT_RUN_NO_COMPILER","compiler":"NONE","cursor":"NOT_RUN_NO_COMPILER","dense_replay":"PASS","durable_state":"NOT_RUN_NO_COMPILER","interoperability":"NOT_RUN_NO_COMPILER","mutation_gate":"NOT_RUN_NO_COMPILER","offers":16,"pure_fixture":"DENSE_REFERENCE_ONLY","record_header_bytes":56,"semantic_mutations":"NOT_RUN_NO_COMPILER","wire_header_bytes":88}
```

ファイルサイズ / SHA-256:

```text
14515  628A939313CB6C48A3F46FFA8B0C930CD989B2DA6F1D289CD931858CBC9A9B60  search/d972_external_owner_gf3_worker_v9.c
23734  688787067C35B33CCC7D48DBB60BB2E418B5D1D75C394E686BEA29B0D8D403B2  search/d972_external_owner_gf3_worker_v9.py
12998  02F9A3EAF8F625C83EF19E4E4B19FF66B331CF8BE9FFD80BE0797E0B7A4D1A3C  search/check_d972_external_owner_gf3_worker_v9.py
```

`cc/gcc/clang/cl` は未検出で、strict compile・interop・raw wire・durable/cap/mutation/close/cursor gatesは全て未実行です。したがって readiness は fail-closed です。

EXTERNAL_OWNER_GF3_WORKER_V9_NOT_READY
