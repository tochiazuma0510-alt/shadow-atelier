# Luna Task 753 — A0 endpoint hotspot v6（45分停止の有限修理）

## 0. 役割と変更範囲

あなたは Luna（実装担当）。次の二ファイルだけを新規作成する。

- `search/d972_r07_a0_fresh_precision2_endpoint_signature_v6.py`
- `sol/luna_reply_753_r07_a0_endpoint_hotspot_v6.md`

既存ファイルを上書きしない。git / GHA 操作、実 parents を使う重い local 実行、別経路の再設計は禁止。

## 1. 実 run の確定事実

GHA run `33813729918/1`, job `100841127478`, head
`c414c05eec660d9f88306ef4030bab4826dfc698` は、認証と bounded fixtures を全て通した後、producer の外側 45 分 timeout（exit 124）で停止した。

最後のログは次の通り。

```text
A0_PROGRESS ... endpoint_minimal_step_6_fine_deletion_after elapsed_seconds=16
A0_PROGRESS ... endpoint_minimal_step_7_joint_evaluator elapsed_seconds=17
A0_PROGRESS ... endpoint_minimal_step_7_zero_word_canary elapsed_seconds=17
```

最後の行は canary 呼出し「前」の checkpoint である。従って停止区間は v5 の
`producer.coordinates(())` を含む zero-word canary 内である。artifact は producer.log のみで、rho2/checkpoint は無い。

## 2. 必須修理

v5 を source として、数学的探索範囲を変えずに v6 を作る。

1. 空語 endpoint は、`MatchedQuotient.eval(())=identity` と
   `delete(E4.identity)=E3.identity` から得る正規 identity signature として直接構成し、production preamble でも trie root でも `producer.coordinates(())` を呼ばない。
2. four actor letters `(-2,-1,1,2)` の atom signature は一度ずつだけ評価し cache する。`extend_signature` は cache を受け取り、同じ一文字を prefix ごとに再評価しない。
3. v5 line 420 の全 prefix に対する `trie[prefix] != signature(prefix,...)` という generic full re-evaluation は production loop から除く。これは圧縮 recurrence を相殺する監査処理である。独立 checker が最終 payload を再生する契約は変えない。必要な recurrence canary は bounded fixture / 少数固定例へ置く。
4. atom 四本、reached-seed endpoint（最大44本）、direct-column、precision-2 aggregation の各開始・完了に flush 済み進捗行を加える。進捗のために高価な再計算を加えない。
5. `runtime_profile`, source pins, Task625/Task554/Task595 binding, dimensions, lower-zero 条件、rho2 payload、claim boundary は変えない。新 schema/marker/hash pin が必要なら version を上げ、自己整合させる。
6. canary 削除でなく数学的置換であることを selftest する。toy quotient で direct empty evaluation と直接 identity signature が一致すること、atom cache が各 actor 一回だけ評価すること、recurrence が固定小例で direct evaluation と一致することを確認する。

## 3. 性能ガード

- production で空語 generic endpoint evaluation 回数 `0`。
- actor atom generic endpoint evaluation 回数ちょうど `4`。
- full-prefix generic comparison 回数 `0`。
- 既存の 59049 fine deletion より大きい表、全境界 closure、global matrix、multiprocessing を導入しない。
- selftest は bounded。不要コピー・行の密化・全列保持を追加しない。

## 4. 報告

reply に以下を記録する。

- 根因区間と、修理が探索意味を変えない理由
- v5→v6 の差分要約
- source bytes / LF / SHA256
- `py_compile` と bounded `--selftest` の正確な結果
- production の generic endpoint evaluation 回数契約
- 実 GHA 未実行、A0/fake/Ihara 未主張

