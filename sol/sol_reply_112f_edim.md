# 便 112f 返書 — EDIM k=12 メモリ工事

日付: 2026-08-06
役割: Sol（数学監査・設計）＋ Luna（実装候補作成、TEMP 内のみ）

## 結論

**納品可（candidate / k≤11 照合済み、Lean verified ではない）**と判定する。

- restricted ambient を Python `dict` 群から row-major `numpy.int64` 行列へ変更し、固定長語を base-3 / base-2 の整数列番号で直接参照するようにした。
- 現次数で複数回現れる proper subtree だけを cache し、過去次数 cache を prune する。k=12 の静的木監査では、次数 11 の unique subtree 186 個中 single-use 185、再利用対象 1 個だった。
- rank は、決定的に選んだ ambient 行による pivot 下界と、得られた右核が packed 全行を annihilate することによる上界を突き合わせる exact mod-p 手順にした。両界が一致しない場合は residual witness を追加して続行する。
- 必須回帰は `p=65521, 2147483647` の双方で k=3..11、H/S 合計 **18/18 行一致**。
- k=12 は本計算していない。構造・k≤11 実測から、GHA の予想 peak RSS は **6–9 GiB（保守上限 10.5 GiB）**、所要は **100–120 分/素数（保守上限 130 分）**。したがって委嘱目標 12 GB / 150 分内を見込むが、確定は工房 ceremony に留保する。

## F112f-1 — 失敗便の読取り

`gh run view 31095253538 --log-failed` を read-only で再読した。k=11 境界は次のとおりで、その後の k=12 job はいずれも exit 143 だった。

| prime | k=11 elapsed | k=11 peak_rss_mb | k=11 H/S |
|---:|---:|---:|---:|
| 691 | 841.467 s | 3948.4 | 62 / 2 |
| 998244353 | 802.988 s | 3991.9 | 62 / 2 |
| 2147483647 | 949.295 s | 3984.0 | 62 / 2 |

timeout 180 分より前の SIGTERM、三素数同型の停止、k=11 時点ですでに約 4 GiB という証拠は、112e 版の dict と subtree cache による RSS 階段が主因という診断と整合する。

## F112f-2 — 変更内容

変更は次の 4 ファイルだけである。

1. `search/edim_semidirect_v1.py`
   - restricted image を `list[dict[word, coeff]]` から `int64[dim(H_k), 3^k+2^k]` に変更。
   - ABC 語は Horner 型 base-3 index、XY 語は base-2 index とし、XY block を `3^k` だけ offset。語 tuple と dict entry を各係数に保持しない。
   - scalar dense update は各積の直後に mod reduction。runtime gate `p(p-1) <= 2^63-1` を置いた。最大委嘱素数では `2147483647*2147483646 = 4611686011984936962 < 9223372036854775807`。
   - 複数項の積和は既存の 15-bit limb 経路を維持し、float は使わない。依存追加、C 拡張、numba はない。
   - rank は sampled-row pivot lower bound、right kernel、packed 全行の annihilation upper bound の順で exact に閉じる。annihilation に失敗した行は witness として pivot 系へ足す。
   - 最終 root/action 一時領域を rank 前に明示解放。cache は現次数の再利用 subtree に限定し、古い次数を prune。
2. `search/edim_run_c9_c10_v3_single_prime.py`
   - 必須二素数、OS peak RSS、cold/warm の区別、compact rank-selfcheck summary を記録。
3. `search/edim_run_c11.py`
   - packed solver metadata と k=11 rank-selfcheck summary を記録。
4. `search/edim_run_c12_single_prime.py`
   - 112f packed solver metadata に更新。裁定 692 の degree-boundary-only 出力は維持。

### rank certificate の裁定

任意項目の「第三者向け永続 exact rank certificate」は今回は**見送った**。pivot index と kernel だけを保存しても、第三者が upper bound を認定するには元の全 restricted map を再生成する必要があり、独立証明書にならない。map 自体を保存すると k=12 は一素数あたり約 458 MiB の payload になる。

代わりに実行中の exact self-check（lower bound = upper bound、packed 全行 annihilation）を行い、runner には小さい summary を残す。これは強い内部整合性監査だが、永続した第三者証明書や Lean 証明書とは呼ばない。

## F112f-3 — 回帰とベンチ

環境は Windows、Python 3.13.14、NumPy 2.5.1。各 prime は fresh process、k=3..11 を昇順に一度通した。RSS は `PeakWorkingSet64 / 2^20` である。

### H/S 回帰

| k | 期待 H/S | p=65521 | p=2147483647 |
|---:|---:|---:|---:|
| 3 | 1 / 1 | 1 / 1 | 1 / 1 |
| 4 | 1 / 0 | 1 / 0 | 1 / 0 |
| 5 | 2 / 1 | 2 / 1 | 2 / 1 |
| 6 | 3 / 0 | 3 / 0 | 3 / 0 |
| 7 | 6 / 1 | 6 / 1 | 6 / 1 |
| 8 | 10 / 1 | 10 / 1 | 10 / 1 |
| 9 | 19 / 1 | 19 / 1 | 19 / 1 |
| 10 | 33 / 1 | 33 / 1 | 33 / 1 |
| 11 | 62 / 2 | 62 / 2 | 62 / 2 |

判定: 各 prime 9/9、合計 **18/18 PASS**、二素数間も全行一致。k=11 では両 prime とも rank lower = upper = 60、full annihilation = true。packed restricted payload は 88,880,720 byte = 84.763 MiB。

### fresh-process 実測

| 範囲 | p=65521 elapsed / process peak | p=2147483647 elapsed / process peak |
|---|---:|---:|
| k=3..8 合計 | 1.806 s / 42.06 MiB | 1.983 s / 42.36 MiB |
| k=9 | 10.409 s / 67.76 MiB | 12.351 s / 68.45 MiB |
| k=10 | 71.097 s / 175.04 MiB | 80.123 s / 175.00 MiB |
| k=11 | 584.072 s / 627.64 MiB | 662.129 s / 626.86 MiB |
| 全体 | 667.439 s / 627.64 MiB | 756.630 s / 626.86 MiB |

最終 cache 方針を入れた standalone k=3..10 runner でも、`65521: 85.08 s / 171.72 MiB`、`2147483647: 96.08 s / 171.87 MiB` で全回帰 PASS。旧 112e の local p=2147483647 k=11（1015.416 s / 2457.4 MiB）に対し、今回の同 prime k=11 は 662.129 s / 626.86 MiB、時間 34.8% 減、peak 74.5% 減である。環境の違う GHA 3984 MB との単純比較では peak 84.3% 減。

補助照合は次を行った。

- 旧 dict map と新 packed map の全係数一致: k=3..7 × 二素数。
- rank routine と helper 非共有の pure-Python bigint RREF の一致: random、zero、dependent、`p-1` edge case。
- base-2 / base-3 index の exhaustive 往復: k≤7。
- AST compile 4/4、`git diff --check`、trailing whitespace 0、new float/linspace 使用 0。

再現の入口は、branch 上で例えば次のとおり（出力先は repository 外を指定する）。

```powershell
$env:EDIM_OUTPUT_DIR = Join-Path $env:TEMP 'edim-112f-65521'
python -B search/edim_run_c9_c10_v3_single_prime.py 65521
$env:EDIM_OUTPUT_DIR = Join-Path $env:TEMP 'edim-112f-2147483647'
python -B search/edim_run_c9_c10_v3_single_prime.py 2147483647
```

k=11 表は同じ `compute_H_S_at_k_safe` を fresh process で k=3..11 に拡張した turn-local harness の値である。証明書ファイルとしては採用していない。

## k=12 の RSS / 時間見積り（非実測）

ここにある数値は shape、tree count、k≤11 実測からの**予測**だけであり、k=12 の H/S/nu-rank 実測ではない。

### メモリ

- 事前登録された 112-row budget に対する packed 本体は
  `112 * (3^12 + 2^12) * 8 = 479841152 byte = 457.612 MiB`。
- 同 shape の zero/one array と scratch vector 2 本を allocate/touch しただけの synthetic test は、payload 457.612 MiB、scratch 8.172 MiB、OS peak 491.398 MiB。Lie action、rank、H/S は実行していない。
- k=11 process peak 約 627 MiB に静的 root-work 比 `(335/186)*3 = 5.403` を掛けると約 3.31 GiB。旧便で観測した GHA/local RSS 比の最大約 1.62 と、一時領域/cache の余裕を加え、**GHA 予想 6–9 GiB、保守上限 10.5 GiB**とする。

### 時間

| 外挿法 | local 予測 |
|---|---:|
| 静的 root-work 比 5.403 × k=11 | 52.6–59.6 分 |
| 実測の最終次数比 k11/k10 = 8.22–8.26 | 80.0–91.2 分 |

後者を主予測に採り、旧便の GHA/local 時間比最大 1.016 と 25% margin を掛けると 102–116 分。運用表は **100–120 分/素数、保守上限 130 分**とする。12 GB / 150 分の双方に余裕を見込むが、これは ceremony 前の capacity estimate である。

## F112f-4 — 納品、byte audit、非接触申告

### Git 納品

- branch: `sol/112f-edim-memory`
- base commit: `e58f60d3eb65526e284cbb37f5b7c731229c6398`
- commit: `c6c2ad0d5da524c23df25147af2fc4d322bfe623`
- tree: `a4ace2c4881ce1f195d982bc79541f181f2213a7`
- compare: base から ahead 1 / behind 0、変更は上記 4 ファイルだけ。
- `.github/workflows/edim.yml`: base / branch とも blob `3abfe71f6a8fc4d012b99d3894f4f69af84b3395`、**不変更**。

### remote byte audit

| path | bytes | git blob | SHA-256 |
|---|---:|---|---|
| `search/edim_semidirect_v1.py` | 64575 | `d8ef2ac85dcdbafb8f3398fedc6ebf25cd3765a8` | `bc06d81ee2dc997d0d6cd47e7660ab11a9e1f308b5af4ed96eda7d8f579c961a` |
| `search/edim_run_c9_c10_v3_single_prime.py` | 12117 | `3e3948e816fc0fdf130df03cc8f8be3f6a57936a` | `5c390c59d4edb8711d844514d43040ade5e7292ecd70fc6906c87938acbea452` |
| `search/edim_run_c11.py` | 8959 | `ff52ee7d210f2b50efb05629fdde901c8c25891b` | `4ec6a0ad2d166958dd744601cb39361ee746739cc81da40299e4b4537045311e` |
| `search/edim_run_c12_single_prime.py` | 6833 | `5baabca4cf9d9b9b99f5fb45519d6790bac6c9d2` | `eb2e1e266291c6852b698a85f8cc71be74ea3fb055e1f232d930fa71cc669434` |

GitHub から commit 指定で再取得した byte 列について、SHA-256 一致、strict UTF-8、BOM/NUL/CR/U+FFFD なし、final LF ありを確認した。

### push-trigger 事故と封じ込め

手動 `workflow_dispatch` は **0 回**。ただし Git Data API で branch ref を作成した際、既存 workflow の `push` trigger が自動発火した。直ちに両 run を cancel した。

- `edim` run **31105025974**: cancelled。全 per-prime compute job の degree-boundary log は k=3..9 だけで、最大 k=9、`k=12` boundary は **0 行**。
- `lean-arith` run **31105025661**: cancelled（`lake build` 前）。

したがって、名前に k12 を含む matrix job は起動したものの、既知 rung の k=9 境界より先へ到達せず、k=12 の実模型量は形成していない。上の run id と commit SHA を事故記録として残す。

### 非接触申告

- local / GHA とも k=12 degree の計算完了なし。H12/S12/nu-rank の観測値なし、返書への記載なし。
- synthetic test は array shape の allocate/touch のみ。
- GAP、K5、PSL、epsilon、curve、封印値には接触していない。
- workflow、既存 certificate、`provenance/`、`docs/` は変更していない。
- Luna は repository 外 TEMP に候補を作り、git/GitHub 操作をしていない。commit/ref 操作と最終 remote audit は親 Sol のみが行った。

以上。
