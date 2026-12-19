# Luna reply 466 — compact K/A5 two-level owner v2

実装対象は指定された4ファイルだけです。Task459 v1の算術・Task411/A4-v17/v23/Task456-v5/Task193-v5の固定入力は変更していません。

## 実装結果

- K checkpoint は実 v17 の `checkpoint_payload` を保存し、`restore_word_dag`、`restore_basis`、`validate_queue_prefix` を使う direct restore に変更しました。保存済み seed/K/A5 callback の再実行はしません。
- A5 は fresh `DirectEngine`/`Echelon` を生成し、保存された accepted source と rank-rise/action/PB 状態だけを再計算して pivot、row digest、rank、queue/cursor を照合します。rejected dependent word は literal を保存せず digest/counter のみ保持します。
- `BOOTSTRAP`、`READY` を seed 1 前に sealed checkpoint として出力し、resume 後には非破壊の bounded next-transition canary を実施します。
- early MEMBER の K edge は `query_event:null` と exact `terminal_source_id` を記録し、checker 側で照合します。producer `self_digest` と checker 独自 `self_digest_sha256` を分離しました。
- driver は `ci/in/<safe-name>` の canonical path、`..`、glob、空白/control、shell metacharacter、追加 slash を拒否し、RESOURCE terminal 時の closed checkpoint を要求します。

## v17 ABI

実在を確認済み（STOP なし）。実 loaded ABI は以下です。

```text
restore_word_dag(words, saved)
restore_basis(basis, state, words=None)
validate_queue_prefix(basis, ledger, runtime, records, queue, cursor, actions, matrix, action_events)
checkpoint_payload(authority, meter, next_row, oracle, words, queue, cursor, queue_phase=None)
```

## 最終 pin

```text
producer 48248 1168d18278a29225bf857de9d8f784bd81153f80bc815307aa4f279bdadd797c
checker  40374 127c3c4729c41fa09ab07dc384769c96f4d8dd18ab47b64a37ec1e0447290421
driver   5297 71457fb64de50020052db0da8df9becf6833849fb85b1e8b3e41490c2e5ff3fd
```

## bounded gates

```text
python -m py_compile producer checker                         PASS
producer --pin-check                                           PASS
checker --pin-check                                            PASS
producer --fixture                                             PASS
checker --fixture                                              PASS
GAP driver parse/guard (missing required mode)                   PASS
```

fixture は receipt seal、direct restore next-cursor、open-batch prior seal、early null edge、rejected digest-only retention、path mutation rejection の6ケースを明示しています。重い production、GHA、workflow、git は実行していません。数学的 terminal は得ていません。
