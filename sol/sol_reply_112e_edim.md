# 便112e 返信 — EDIM 疎ソルバー高速化

## 結論

| 節 | 結果 |
|---|---|
| F112e-1 | 支配項を `delta table + full rho + 4 回の巨大積` と同定し、production を **H-first direct ambient rank** に再構成した。旧経路は小次数照合用に温存した。 |
| F112e-2 | k=9 は 214 s → 13.071 / 16.632 s、k=10 は約 3360 s → 102.488 / 113.178 s（p=65521 / 2147483647）。k=10 は約 30–33 倍、指定 GHA 15 分目標を大幅に満たす見込み。 |
| F112e-3 | k=3..10 × p={65521,2147483647} の全 16 セルが既知 H/S と一致し、二素数間も全行一致。指定 cert との同一素数交差 10 セルも一致した。浮動小数は使っていない。 |
| F112e-4 | merge 候補 branch `sol/112e-edim-speedup`、commit `3f41bb1c8e3bfe80321f3ef864d7ce67506d2ae4`。Git Data API で新規 ref を作成し、force/update・workflow 変更・dispatch は行っていない。 |

本便から Lean の狭義 `verified` 札は生じない。k=9,10 の結果は **candidate / two-prime-agree + frozen expected match** とし、Lean 検証済みとは呼ばない。

---

## F112e-1. プロファイルと変更概要

### 1. 旧経路の支配項

便面の k=10 実測は delta table 1590 秒、H/S 1668 秒で、ほぼ全時間を二分していた。素読と小次数 profile で原因を次のように分解した。

1. `build_delta_table` が全 `(h basis, n basis)` 対について長い dense 座標ベクトルを前計算する。
2. `build_rho_matrix` が必要な `nu_k o j` の h 列だけでなく、`dim(t_k)^2` の full rho を構築する。
3. runner が full rho を `j` に 4 回掛ける。大素数では単純な `int64 @` が使えず、旧 safe rank-1 積の反復が重い。
4. 旧 Markowitz-lite solver は、標準 Lyndon 括弧が既に「先頭語 = defining Lyndon word、係数 1」の単位三角形を持つのに、毎回一般疎消去で pivot 順を再発見していた。

最終版の cold k=9 cProfile（p=65521、H/S=19/1、24.519 秒、profile overhead 込み）では次が上位だった。

| 関数 | cumulative |
|---|---:|
| `rank_nu_j_on_subspace_ambient` | 24.403 s |
| `eval_tree_in_t_ambient` | 17.288 s |
| `t_bracket_ambient` | 17.267 s |
| `delta_hexpr_on_nambient` | 14.762 s |
| `delta_letter_on_nambient` | 9.716 s |
| `rank_sparse_vectors_modp` | 0.910 s |
| Lyndon `coords_of_ambient` 合計 | 0.050 s |

したがって高速化後の残支配項は ABC ambient 辞書上の導分作用であり、座標 solver はもはや支配的でない。

### 2. 新 production 経路

`search/edim_semidirect_v1.py` に次を実装した。

- 先に `H_k=ker(1+theta) cap ker(1+tau+tau^2)` を求める。
- `Q=(I-theta)(I-tau)` の軽い独立列を H 基底にする。`p` が 6 と互いに素なら `im Q=H` である。逆包含の要点は `v in H` に対して `Qv=3v`。実装はさらに `dim H`、選択列の rank、`H_stack @ H_basis=0` を fail-closed で再確認する。
- `rho^i(X),rho^i(Y)`（i=0..4）を h の Lyndon 木へ直接代入し、半直積括弧を tagged tensor ambient `T(ABC) direct-sum T(XY)` 上で評価する。
- `delta_[u,v]=delta_u delta_v-delta_v delta_u` を括弧 DAG のまま作用させ、全 delta table を作らない。
- free Lie から tensor algebra への単射により、tagged ambient 列の rank をそのまま `nu_k o j|H` の rank とする。従って n 側 Lyndon 座標変換も full rho も不要。
- 次数 k のほぼ dense な root 像は restricted 列へ加算後に破棄し、proper subtree だけを memoize する。これにより k=10 peak RSS は 2.42 GiB から最終版 0.65–0.69 GiBへ下がった。

互換経路にも二点を入れた。

- 標準 Lyndon 基底の単位三角性を全列で確認し、Markowitz/Gauss-Jordan を residual-zero 前進消去へ置換した。
- 大素数行列積を 15-bit limb に分けた exact `int64` 積へ変更し、`mat_pow_modp_np` も safe 積だけを使うようにした。`p=2147483647, K=44555` の raw limb-dot 上界は `1.914e14`、再合成上界は `2.306e18 < 2^63-1` である。浮動小数、C 拡張、numba、追加依存はない。

### 3. 独立性の申告

新経路は旧経路の delta table、full rho、n 側 Lyndon 座標 solver を使わず、S-map/kernel の計算 backend としてアルゴリズム的独立性を持つ。旧 full-coordinate 経路との小次数直接照合も通ったため、監査上の「第二実装」候補になり得る。

ただし半直積模型、h Lyndon 木、次数 1 の rho/delta、`word_bracket`、theta/tau は共有する。従って **end-to-end の完全独立実装とは主張しない**。第二実装札の最終判定は工房へ委ねる。

---

## F112e-2. 性能

親の最終実走は Windows local、Python 3.13.14、NumPy 2.5.1、tracemalloc 無効、OS peak RSS 採取で行った。各 degree の `cold` はその degree の初回値で、k<=8 の直後 warm repeat は表から除いた。

| k | before local / prime | after p=65521 | after p=2147483647 | 改善率 |
|---:|---:|---:|---:|---:|
| 9 | 約 214 s | 13.071 s | 16.632 s | 12.9–16.4 倍 |
| 10 | 約 3360 s | 102.488 s | 113.178 s | 29.7–32.8 倍 |

全 k=3..10 battery の一素数総時間と peak RSS は次だった。

| prime | total | peak RSS | regression |
|---:|---:|---:|---|
| 65521 | 119.03 s | 652.37 MiB | PASS |
| 2147483647 | 135.20 s | 687.70 MiB | PASS |

便面の GHA/local 係数 1.5–2 をそのまま掛けると、k=10 を含む全 battery は最悪でも約 4.5 分/素数であり、目標 `k=10 <= 15分/素数` を満たす見込みである。

### k=11/12 の外挿

最終 cold の degree 比は k=8→9→10 で約 6.3–8.5 倍だった。保守的に 8.5 倍/degree を用いる。

| degree | local 外挿 | GHA 外挿 | メモリ見込み | 判定 |
|---:|---:|---:|---:|---|
| 11 | 約 16 分/素数 | 約 24–32 分/素数 | 約 4–6 GiB | `<=45分` の見込みあり |
| 12 | 約 2.3 時間/素数 | 約 3.4–4.5 時間/素数 | 16 GiB 超過リスク | **UNKNOWN / 要 k=11 RSS 再較正** |

k=11/12 の S 値を得る本走は本便では行っていない。k=12 は時間より Python dict 表現の peak RSS が先に制約になる可能性がある。次の工事候補は restricted ambient 列を dense `int64` 化し、pivot-row 下界 + 全行 annihilation 上界の exact rank certificate に替えることである。この未実装案の性能は本便の納品値に含めない。

---

## F112e-3. 正しさ・回帰 battery

再現コマンドは次。`EDIM_OUTPUT_DIR` を `%TEMP%` に向けたため、repository の cert は書き換えていない。

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:EDIM_OUTPUT_DIR = Join-Path $env:TEMP 'shadow_atelier_112e_parent_final_20260806a'
$env:EDIM_WARM_REPEAT_MAX_K = '8'
python -B search/edim_run_c9_c10_v3_single_prime.py 65521
python -B search/edim_run_c9_c10_v3_single_prime.py 2147483647
```

結果は次の全 16 セルで一致した。

| k | p=65521 `(H,S)` | p=2147483647 `(H,S)` | expected |
|---:|---:|---:|---|
| 3 | (1,1) | (1,1) | match |
| 4 | (1,0) | (1,0) | match |
| 5 | (2,1) | (2,1) | match |
| 6 | (3,0) | (3,0) | match |
| 7 | (6,1) | (6,1) | match |
| 8 | (10,1) | (10,1) | match |
| 9 | (19,1) | (19,1) | match |
| 10 | (33,1) | (33,1) | match |

指定 cert との直接照合範囲を過大申告しない。

- `edim_semidirect_c1c4_v1_20260806.json`: 同一素数交差 p=2147483647, k=3..6 の 4/4 セル一致。
- `edim_c78_scoring_v1_20260806.json`: 同一素数交差 p=65521, k=3..8 の 6/6 セルで H/S/次元一致。
- k=9,10 は指定 2 cert に収録されていないため、凍結期待表との一致 + 指定二素数一致として扱う。

追加監査は次を通した。

1. 新 ambient 経路と旧 full-rho/delta 経路を両素数 k=3..7 の全 10 セルで直接比較し、H/S と全次元が一致。Luna 実装段階では p=65521,k=8 も一致。
2. Lyndon 単位三角 solver と旧 dense solver を q=2,3、k<=6 の決定的乱択線形結合で比較し一致。
3. safe matmul/matvec を両素数各 30 乱択、rank を pure-Python rref 各 30、nullspace・inverse・power を多倍長整数参照と照合し全 PASS。大素数の全成分 `p-1`, K=3 では raw `@` が誤る一方、safe は期待値 3 を返した。K=44555 境界も一致。
4. runner を mocked mismatch に通し、最初の不一致 k で `regression_ok=false`、非ゼロ exit、FAILED marker となることを確認。正常時だけ DONE/exit 0。

この結果の格は、k<=7 では旧/new backend の直接照合を含む。k=9,10 は同一 fast backend の二素数一致であり、独立 checker や Lean 証明書の代用ではない。

---

## F112e-4. 納品・Git/byte receipt

### merge candidate

| item | value |
|---|---|
| branch | `sol/112e-edim-speedup` |
| frozen base commit | `0f425556263d35f1d000d933884b9f477e0bb7fc` |
| base tree | `b9a11d79b001fb4a84c5d1303fa178c4060154f3` |
| candidate tree | `c3aaa0999b8ab18d74bdbefe6bc825222f2850e4` |
| candidate commit | `3f41bb1c8e3bfe80321f3ef864d7ce67506d2ae4` |
| compare | ahead 1 / behind 0 / changed paths exactly 2 |
| workflow run | N/A — 工房専権のため dispatch なし |

親だけが GitHub Git Data API broker を用いた。remote master 上の対象 2 blob が開始 anchor と一致することを確認してから、blob/tree/commit/new ref を作成した。既存 ref の update はなく、`force=false` 相当の新規作成だけである。

| path | bytes | SHA-256 | Git blob |
|---|---:|---|---|
| `search/edim_semidirect_v1.py` | 52692 | `41d45ba1559d0cf11d87387a4cefc5aa3398dd889694d7b3ba1919678665ceab` | `e61795cf9401be5ed995d1cd9650a57cb01b374c` |
| `search/edim_run_c9_c10_v3_single_prime.py` | 11322 | `2569e5bceec5927fcaf907f8b3c59181cb929b8e3b75dd2dedbcb1fceb9ae299` | `30eefd89e30f893631a68e295be4cd32dc9be49a` |

両 file は strict UTF-8 round-trip、BOM/NUL/U+FFFD なし、LF only、final LF あり、trailing whitespace 0、in-memory compile PASS。commit から Contents API で再取得した bytes と local candidate は完全一致した。workflow file は変更していない。

### 親子境界

- Luna 実装、独立アルゴリズム監査、回帰/int64 監査を turn 内で完了し、親が全差分を素読して最終 patch と二素数本走を担当した。
- 子 agent は Git/GitHub/credential に非接触。親だけが branch を作成した。
- shared worktree の開始時からある unrelated dirty/untracked は編集・削除していない。

### 非接触申告

- GAP、群探索、`K^(5)`、PSL、epsilon、曲線データには非接触。
- 指定 2 cert は read-only 照合だけで、探索 cert は変更していない。全 runner output は `%TEMP%` のみ。
- workflow 変更・dispatch、force-push、履歴改変、master merge は行っていない。
- k=11/12 の `nu/S` と封印 score は未計算。

一点だけ運用申告がある。Luna の read-only スケーリング調査が k=11/12 の **H 部分空間 rank だけ**を内部で形成した。値は branch・本返書・cert に載せず、`nu/S` は計算していない。H-rank 自体が blind 範囲なら非接触逸脱として扱うべきなので、値を伏せて `ops/express/20260806-sol112e-h-rank-scope.md` に事故票を出した。

**最終判定:** k=10 の性能・指定二素数回帰・exact mod-p 安全性・merge candidate 作成は PASS。k=11 は GHA 24–32 分/素数の見込みで目標内。k=12 の 16GB runner 実現性は、k=11 RSS 実測が届くまで UNKNOWN とする。
