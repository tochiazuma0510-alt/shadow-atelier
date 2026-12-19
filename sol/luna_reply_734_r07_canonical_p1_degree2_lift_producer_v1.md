# Luna reply 734 -- canonical P1-DAG degree-two lift producer v1

Task734 の指定された producer を実装した。実 5-artifact replay、292 MB cache build、GHA、git 操作は行っていない。

## 実装

- production CLI は `--selftest` と、Task734 指定どおりの `--build --prepare-root ... --block-roots ... --semantic-receipts ... --out ...` の排他的二択。
- grade1-v4、legacy precision-two arithmetic、semantic replay-v4 は、読み込み前に literal SHA-256 を照合する。
- Task554 root/body/blob/DAG/offset/EOF と semantic six-receipt/join は、採用済み semantic validator を通して cache allocation 前に認証する。
- P1 は five-root 上の read-only memmap による `LazyP1` とした。8,059 行の decoded P1 matrix は作らない。
- degree-two cache は append-only、1 行 145,152 trits / 36,288 bytes、8,059 行 / 292,444,992 bytes。既存行は positioned read で 1 行だけ decode する。
- old/new DAG を global order `[0,505,1008,1511,2014,3523,5035,6547,8059]` で処理し、prior-only reduction、共通 scale、complete P0/P1/aux truncation を各行で照合する。
- instruction は flat JSONL。node/origin/reductions/scale、offset/length/row SHA、P1 SHA、predecessor と rolling ancestry SHA を各 append に記録する。
- 128 行以内ごとの progress、`TASK734_SECONDS` / `TASK734_MAX_RSS` cap、fresh external output と temp-to-final promotion を実装した。

## v486 packet branch

新 packet は `compile_old_defect` で complete old seed/transition defect を復元する。P0/aux=0 と P1!=0 を確認した後、`compile_packet_v486` が complete filtered `project_full_by_words` を適用し、対象 character 以外の P1 leak がないことと authenticated packet の packed bytes 完全一致を確認する。

production call graph は次を呼ばない。

```text
origin_full_lift
build_b1_degree2_lifts
full_lower_zero
build_module_core / build_module_state
build_physical_core / build_physical_state
```

selftest の AST callable trap でもこの集合が空であることを確認した。

## bounded checks

実行したコマンド:

```powershell
$env:PYTHONPYCACHEPREFIX="$env:TEMP\task734-pyc"
python -m py_compile search/d972_r07_canonical_p1_dag_degree2_lift_v1.py
python search/d972_r07_canonical_p1_dag_degree2_lift_v1.py --selftest
```

結果:

```json
{"forbidden_calls": [], "rejections": 5, "selftest": "PASS", "v486_nonzero_packet": true}
```

fixture は nonzero-P1 packet の full filtered projection と exact packed-byte gate、legacy zero-P1 premise の拒否、packet mutation、prior-only/duplicate reduction、scale 2、bool-as-int、packing padding、output isolation、forbidden callable trap を通した。actor production branch は `act_source_word_precision2` の complete parent row を入力とするため P1 triangular term を保持する。

## exact files

| file | bytes | SHA-256 | LF only | final LF |
|---|---:|---|---|---|
| `search/d972_r07_canonical_p1_dag_degree2_lift_v1.py` | 18,300 | `d660487a83a7cc3b1dc016192fa9274e4cedd634188ebd95cdd141fe7ab81190` | yes | yes |

この reply 自身の byte count/SHA は書込みによる自己参照を避けて記載しない。両指定ファイル以外は変更していない。

```text
ACTUAL_8059_ROW_LIFT_REPLAY=NOT_RUN
CONNECTION_EOF=NOT_RUN
GRADE2_DECISION=NOT_RUN
A0/COMMON/COFINAL/FAKE/IHARA=NOT_DECLARED
verified=false
```
