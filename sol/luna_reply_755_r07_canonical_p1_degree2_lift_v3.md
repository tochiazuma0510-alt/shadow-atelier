# Luna Task755 — canonical P1-DAG degree-two lift v3

実装対象は指定された二ファイルだけです。v2 を source として、Task752 の
二つの数学的 blocker と、初回 GHA に直接効く receipt/streaming の重複処理だけを
修理しました。実 parents、292 MB build、GHA、git は実行していません。

## exact file boundary

| file | bytes | LF | CR | final LF | SHA256 |
|---|---:|---:|---:|---|---|
| `search/d972_r07_canonical_p1_dag_degree2_lift_v2.py` (source) | 74,018 | 1,643 | 0 | yes | `de6efb8a513b2966e344d891ecb1f65dc47e259adbcce3194b3861838f24ab53` |
| `search/d972_r07_canonical_p1_dag_degree2_lift_v3.py` | 89,095 | 1,932 | 0 | yes | `fc1b7f58478365546fbc80f11b05add6f0478c662d32c9c09f49593343ea3ef0` |

## v2 → v3 exact delta

1. `validate_checker_result` は checker-v4 の実出力型に合わせ、outer と nested
   prepare/block の exact key set、固定 counts/ranks/attempts/body/basis/DAG
   fields、equality/projector、false flags、finite telemetry を検査するようにした。
   nested checker-digest の exact keys と各 digest type/linkage、outer との完全一致、
   六つの producer receipt bytes との一致を検査する。semantic-family digest は
   nested counts/equality/projector から再計算する。従って空 `{}`、missing digest、
   rank/count mutation、digest unlink は拒否される。

2. `compile_old_defect` の seed branch は target character を受け取らず、必ず
   `CHARACTERS[origin["lower_character"]]` で old defect を再構成する。new target
   character は `compile_packet_v486` にだけ渡す。old-defect literal digest と packet
   projection literal digest は別字段で instruction に保持する。

3. `PackedCache` に compact な 32-byte row SHA のみを一度保持し、reduction/actor
   ancestry は `row_sha` を参照する。receipt-only の parent row decode/pack/hash は
   除去した。instruction は ordered reduction を `reductions` 一字段だけにした。
   `instruction_receipt` は全ファイルを resident にせず、一行ずつ canonical parse
   し、node/offset/length/row hash/predecessor/ancestry recurrence/final head/row count/
   final LF/stream digest を検査する。build terminal では Sink digest とも照合する。
   cache は従来どおり `8059*36288 = 292,444,992` bytes、128 行ごとの fsync である。

## bounded checks

実行コマンド:

```text
python -B -m py_compile search/d972_r07_canonical_p1_dag_degree2_lift_v3.py
python -B search/d972_r07_canonical_p1_dag_degree2_lift_v3.py --selftest
```

結果:

```text
{"actual_replay":"DEFERRED_TO_GHA","all_four_actor_slots":true,
 "fixture_accept":4,"forbidden_calls":[],"full_projector_nonzero_p1":true,
 "rejections":25,"scale_two":true,"selftest":"PASS","semantic_checker_launch_validation":true,
 "verified":false}
```

fixture は production helper を通して、checker positive と empty/missing/unlinked/
nested rank/count mutation、`mu != lambda` old seed defect、四 actor slot の letter-
dependent action、実 prior row を使う ordered reduction + scale 2、instruction の
LF/count/predecessor/ancestry mutation を検査する。大表や実入力は作っていない。

メモリ上限は従来の persistent packed cache 292,444,992 bytes と P1 memmap に加え、
row SHA 8,059 個（32 bytes/row）だけである。これは full row numeric matrix、forest、
decoded seed array ではない。実 replay の resident/time telemetry は未取得である。

```text
SAFE_FOR_AUDIT=yes
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
CROSS_CHECKED=no
verified=false
```
