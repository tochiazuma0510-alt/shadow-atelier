# Luna reply 587 — external-owner worker v8

実装対象は指示された4ファイルだけです。v7の拒否欠陥を bounded v8 として修理しました。

- C: EOR8/EOW8/EOT8、schema v8、88-byte wire / 56-byte record、partial-header EOF識別、FATAL cleanup+terminate、設定上限 `width<=36288`, `companion_width<=48384`, `rank_cap<=4095`、checked allocation/state products/charges、response bounds、lead/normalized coefficient checks。
- Python: 同じ上限、resume scalar/range/length/hash/offset lockstep、fresh generation fsync、`_accepted_ids` のみ保持、strict ID chronology、ACCEPTED一回 append、未完了originsのcursor非捏造、有限 response deadline。
- Checker: checker所有のcanonical JSON campaign（width 8 / companion 8 / origin_count 4 / 16 offers / accepted IDs 1,2,10）、trit assert、独立dense reference、direct wire field checks、STATS/CLOSE checks、durable/cap/mutation/hard-kill/cursor gate pathsを実装。

検算（serial、リポジトリ外 pycache）:

```text
python -B -m py_compile search/d972_external_owner_gf3_worker_v8.py search/check_d972_external_owner_gf3_worker_v8.py
=> exit 0
python -B search/check_d972_external_owner_gf3_worker_v8.py
=> {"accepted_reference":3,"caps":"NOT_RUN_NO_COMPILER","close_cursor":"NOT_RUN_NO_COMPILER","compiled_campaign":"NOT_RUN_NO_COMPILER","compiled_service":"NOT_RUN_NO_COMPILER","compiler":"NONE","cursor":"NOT_RUN_NO_COMPILER","dense_replay":"PASS","durable_state":"NOT_RUN_NO_COMPILER","interoperability":"NOT_RUN_NO_COMPILER","mutation_gate":"NOT_RUN_NO_COMPILER","offers":16,"pure_fixture":"DENSE_REFERENCE_ONLY","record_header_bytes":56,"semantic_mutations":"NOT_RUN_NO_COMPILER","wire_header_bytes":88}
```

ファイルサイズ / SHA-256:

```text
12856  E970D0949D07D8398C43AB1AB7C9D0A7E0E99062ED530312243E0E47C699119D  search/d972_external_owner_gf3_worker_v8.c
20754  ECE1632945AE02214C6B4F1A3723DA1C753053BB275EB90F5BABEC15C2ADCF66  search/d972_external_owner_gf3_worker_v8.py
12568  6B69DA7B6E2A2C46F71F09826366BDAAB27D1373201B032EDEBE843BFA636E8F  search/check_d972_external_owner_gf3_worker_v8.py
```

この環境には `cc`, `gcc`, `clang`, `cl` がなく、C compiler/fixture に到達できません。従って compiled interoperability、durable、cap、mutation、close/cursor は実行しておらず、コンパイラ未到達を blocker として fail-closed します。

EXTERNAL_OWNER_GF3_WORKER_V8_NOT_READY
