# Luna Task 755 — canonical P1-DAG degree-two lift v3（Task752 finite repair）

## 0. 役割と変更範囲

あなたは Luna。次の二ファイルだけ新規作成する。

- `search/d972_r07_canonical_p1_dag_degree2_lift_v3.py`
- `sol/luna_reply_755_r07_canonical_p1_degree2_lift_v3.md`

v2 を source とし、既存ファイルを上書きしない。実 parents、292MB build、
GHA、gitは禁止。全行列・全境界 closure・一般 framework を追加しない。

## 1. load-bearing 修理 A：checker-v4 result の exact 型

Task752 §2 の偽造受理を閉じる。checker-v4 の実 result constructor
（`run_actual_check`）が出す型を source of truth とする。

- outer result を exact key set で検査する。
- nested prepare は checker-v4 の producer prepare schema に
  `checker_digests` を加えた exact key set。nested blocks も同様。
- prepare/block の fixed counts, ranks, attempts, body/basis/DAG fields,
  equality/projector data, false flags, typed finite telemetry を検査する。
- nested `checker_digests` の exact key set と digest string を検査する。
- outer `checker_digests.prepare/blocks` を nested checker_digests と完全一致させる。
- outer producer-receipt digests を六入力 bytes と一致させる。
- `semantic_family_sha256` を nested counts/equality/projector から再計算する。
- 空 `{}`、nested rank/count 改変、digest unlink、missing nested digests は必ず拒否。

checker-v4 自体の算術を再実行するのではなく、accepted checker artifact の
canonical output type を完全に消費する修理である。

## 2. load-bearing 修理 B：seed defect character

`compile_old_defect` の seed branch は必ず

```python
projected_seed(..., CHARACTERS[origin["lower_character"]])
```

から old block reductions を引く。new target `CHARACTERS[character]` は、その
complete old defect を `compile_packet_v486` で投影するときだけ使う。
interface から紛らわしい `projected_label` を除く。`mu != lambda` の production
helper fixture を入れ、旧コードが P0/aux gate で落ちる例と修正版の通過を固定する。

## 3. 実効性能と ancestry の有限修理

Task752 §7–8 のうち、初回GHAに直接効く三点だけ直す。

1. 完了済み8,059行について compact row SHA（32 bytes/row または hex）を一度保持する。
   reduction/actor ancestry はこれを参照し、receipt のためだけに parent row を二度目に
   decode/pack/hash しない。
2. instruction には ordered reduction list を一字段だけ保存する。
3. terminal instruction 検査は `read_bytes().splitlines()` を使わず一行ずつ streaming。
   node `0..8058`、offset/length、predecessor→ancestry recurrence、final head、row count、
   final LF、stream digest と `InstructionSink.digest` を検査する。

old defect literal digest と packet projection literal digest は別字段で保持し、上書きしない。
cache は従来どおり `8059*36288=292444992` bytes、128行 fsync。v491は resumeを
要件にしていないので、新しい resume framework は作らない。

## 4. bounded fixture

最低限、production helper を通して次を固定する。

- checker exact positive と、empty/missing/unlinked/nested rank/count mutations の rejection。
- `mu != lambda` seed defect。
- 実 prior row を持つ nonempty ordered reduction + scale 2（符号と順序を含む）。
- receipt-only second parent decode が起きない trap/counter。
- instruction streaming の LF/count/predecessor/ancestry mutation rejection。
- 四 actor slot selection は tiny action が letter を無視しない形。

既存の有効な packing/P1/full-projector/forbidden-call fixture は維持する。fixtureのために
大表を作らない。

## 5. claim boundary と reply

実buildはしない。reply に bytes/LF/SHA、v2→v3 exact delta、bounded results、
resident/cache上限、second-decode除去、次を記録する。

```text
SAFE_FOR_AUDIT=yes
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
CROSS_CHECKED=no
verified=false
```
