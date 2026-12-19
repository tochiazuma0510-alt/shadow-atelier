# 便 159k — P5 代表元閉鎖の数学・証拠監査

日付: 2026-08-23  
担当範囲: P1–P5 / `ds4` / `u_meas` の数学監査のみ（producer/checker 実装なし）

## 結論

```text
P5-REP-STOP-MISSING-IOTA-GAMMA-EPSILON
```

裁定 1145 で既に発効した **P5′（Kummer 巡回部分群の等号）を再び OPEN にしてはならない**。
未閉なのは、新しい joint marked Frobenius 行が要求する **向き付き代表元**である。現行在庫は

\[
\langle [u_0^{-1}]_9\rangle=\langle [u_{S4}^{-1}]_9\rangle
\]

を与えるが、標識保存同型の一次係数 \(\gamma\) と loop の unit exponent
\(\varepsilon\in(\mathbf Z/9)^\times\) を出力していない。したがって literal な
`u0=uS4` は未確認というより、局所径数を固定しない限り **座標不変な命題ではない**。

## 1. P1–P5 の現行台帳

| 札 | 現行の最大主張 | 判定 |
|---|---|---|
| P1: TB1–TB4 | canonical-source-pinned の framework 地盤 | framework-relative。`ds4` が再証明したものではない |
| P2: \((Z_{18}\text{-link})\) | receipt 作成時は `not_assessed` | 後続の link-free 橋により当該結論の数学前件から除去済み（裁定 1161）。未評価という receipt の歴史字段を現在の blocker と読まない |
| P3: C1′(S4) | exact model の quotient dessin と intrinsic diagonal S4 dessin の binding | 裁定 1145 で theorem-candidate として発効。passport、幾何 monodromy 504、一意 orbit、\(\mathbf Q\)-model を finite producer/checker + 紙で束縛 |
| P4: \(A_{S4}\) full-pullback | full-pullback そのもの | 閉鎖記録なし。ただし \(|A_{S4}|=6|A_{S4}\cap C_9|\) と P5′/位数橋には不要として最小前件から外された。OPEN を CLOSED と書かない |
| P5′ | \(\langle[u_0^{-1}]_9\rangle=\langle[u_{S4}^{-1}]_9\rangle\) | 裁定 1145 で発効。歴史的な saturation/\(d_{S4}\) 用途には必要十分 |
| 強い P5 | 数値代表 `u0=uS4`、または向き付き class generator の一致 | 未収蔵。今回だけの新しい marked-row gate |

`u_meas_uloc_v2` は、model
\(C:y^2=(x^3-x/5)^2-512/421875\)、cusp \(\infty_+\)、\(s=1/x\) を固定し、

\[
u_0^{-1}=-3^6 5^9 2^{-8},\qquad
\operatorname{ord}([u_0^{-1}]_9)=9,\qquad [u_0^{-1}]_3=[2]
\]

を exact に与える。`ds4` は valuation \((-8,6,9)\)、prime 寄与 \((9,3,1)\)、位数 9、
QUAR 不発火を再計算した。P3+P5′ の発効後に許される intrinsic な読みは

\[
\operatorname{ord}([u_{S4}^{-1}]_9)=9,qquad
\langle[u_{S4}^{-1}]_3\rangle=\langle[2]\rangle .
\]

ここまでは既閉であり、符号なしの共通 \(S_3\) 分体
\(\mathbf Q(\zeta_3,\sqrt[3]{2})\) を決める。一方、generator は
\(\varepsilon\in\{1,2,4,5,7,8\}\) だけ曖昧で、mod 3 でも \(\pm\) が残る。

## 2. 代表元水準で欠けるもの

closure v2 の正確な式は

\[
s_{\rm meas}=\gamma s_{\rm int}(1+O(s_{\rm int})),\qquad
u_0=u_{S4}\gamma^{-9},
\]

および向きを替えたときの

\[
[u_0^{-1}]_9=[u_{S4}^{-1}]_9^{\varepsilon}.
\]

既存 cert は `gamma` と `epsilon` を変数名として記すだけで、値も witness も持たない。必要な外部 datum は一行で:

> branch labels と index-9 cusp を保つ明示的な \(\mathbf Q\)-同型
> \(\iota_W:W_{\rm meas}\to W_{\rm int}\)、その cotangent scalar \(\gamma\)、および
> measured loop を frozen intrinsic generator \(X^{\varepsilon}\) に送る unit exponent \(\varepsilon\)。

同値な供給は、上記三量を定義的に固定する **明示 normalized intrinsic model** である。model C を intrinsic realization として採用し
\(s_{\rm int}:=1/x\) と宣言すれば `uS4_norm=u0` は sound な normalization record になるが、独立再計算・観測とは数えない。

## 3. 候補経路の有限性判定

| 経路 | 有限に落ちるか | 現在閉じるか | 理由 |
|---|---|---|---|
| (a) marked S4 側から \(u\) を再計算 | **条件付き YES** | **NO** | explicit intrinsic model、局所径数、branch/loop marking があれば Laurent 主係数の exact 計算で閉じる。現 `S4.v2` は有限群 shadow、closure は同型の存在までで、cotangent scalar を含まない |
| (b) monodromy triple の同型 witness | **部分的 YES** | **NO** | explicit な両 triple の conjugator は \(\varepsilon\) を有限群で決められる。しかし permutation datum は \(\gamma\) を見ない。代数曲線の明示同型と微分まで加えれば (a) に帰着して閉じる。既存の「対角 orbit は一つ」は P5′ には十分だが代表元には不足 |
| (c) 12 素数 factor pattern | 実行は有限 | **証明閉鎖には NO** | 有限個の Frobenius 共役類一致は必要条件/evidence のみ。さらに同じ巡回部分群の unit-power generators は同じ分体・factor patterns を持つため、素数を増やしても marked orientation は回収できない。格は candidate 止まり |

従って、現在の在庫だけで producer/checker を走らせても P5 代表元は閉じない。正確な停止名は上記
`P5-REP-STOP-MISSING-IOTA-GAMMA-EPSILON` とする。

## 4. 小件 P-c — \(X_2=GT(N_{S4})\) の \(S_3\) 商

既登録の marked isomorphism
\(X_2\cong\operatorname{Hol}(\mathbf Z/9)=C_9\rtimes(\mathbf Z/9)^\times\) から紙上で即座に閉じる。
積を \((k,u)(l,v)=(k+ul,uv)\) と書くと、multiplier \(u=2\) に対し \((u-1)C_9=C_9\) なので

\[
[X_2,X_2]=C_9,qquad X_2^{\rm ab}\cong(\mathbf Z/9)^\times\cong C_6.
\]

さらに mod 3 reduction

\[
(k,u)\longmapsto(k\bmod3,u\bmod3)
\]

は \(X_2\twoheadrightarrow\operatorname{Aff}(\mathbf F_3)\cong S_3\)（kernel order 9）。reflection
\(u=-1\) は normal \(C_3\) を反転するので、これは要求された **odd** \(S_3\) 型である。
したがって P-c の「abstract S3 quotient exists」は paper-proof として CLOSED。未閉なのはこの quotient の
translation \(+1\) と arithmetic Kummer generator \([2]\) の **向き付き同定**であり、再び \(\varepsilon\) の問題である。

## 5. Frobenius 実行可否

- 現 P5′ だけで、符号なしの cubic splitting/non-splitting 行は理論上実行可能である。これは
  `SUBGROUP_LEVEL / ORIENTATION_FREE` と明記し、NN-09/12 の選択へ使わない。
- 凍結済み full row（oriented mod 3、mod 9 `k`、canonical D972 row、NN-09/12 membership）を走らせるには、
  \((\iota_W,\gamma,\varepsilon)\) と \(\zeta_9/\zeta_3\) embedding・D972 normalization \(c\) の同じ record への束縛が必要。
- それらを exact に収蔵した representative-level closure なら、便 159j の preregistered primes/bundle 内で自動進行してよい。
  literal `u0=uS4` だけを定義で宣言し、\(\varepsilon\) と D972 marking を残したまま full row を走らせるのは不可。

## 証拠 pin と規律

| artifact | bytes | SHA256 |
|---|---:|---|
| `ops/inbox_codex/sol_task_159k_p5_closure.txt` | 2,875 | `81f11696015dd330e9d6acdbbdbaf97360fa7660663e30af5a7b9d6d463a9ccd` |
| `search/certs/u_meas_uloc_v2_20260731.json` | 3,848 | `712361ad3eeef21cb927404a8fbf8d8c8304ce860d0a181c0d72c415284b4f20` |
| `search/certs/ds4_receipt_v1_20260812.json` | 2,575 | `f4658b2d7f4552694b35ebcf0a2e77fb2f2328bb812000b55449694a74ec21a8` |
| `docs/notes/c1prime_s4_p5prime_closure_v2.md` | 8,155 | `3ce5f53923c63c20de95c5f5d36377457918ab5a7aa5ebb277de09a76e764bfc` |
| `search/certs/c1prime_s4_p5prime_v2_20260813.json` | 4,809 | `4acf635b508abf84c22b072e22f90fd0c530f32ff14798a90345452b22ff9b52` |
| `search/certs/c1prime_s4_p5prime_v2_check_20260813.json` | 962 | `c26b9266fa5d2061f242b2f10cceffd6b2e9a546932f994c2018e9f9ee6b101d` |

本監査で外部論文の式を load-bearing に追加していない。U-LOC/P5′ は上記 exact model と内部紙導出を監査対象とし、
有限群部分は既存 producer/checker の境界内で読んだ。新規機械走行、GAP、GHA、git、es7ops、Lean は使用していない。
