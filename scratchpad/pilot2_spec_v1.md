# PILOT-2 事前登録 spec **v1.1** — 種数 4・passport [9,9,9]・9T27(PSL(2,8))の明示 Belyi 写像

`DIR: 札 1 本番標的の自前計算 / FRAME: KMSV 数値 Belyi 法の genus-4 拡張`

**委嘱**: 司令塔・裁定 1796(T-4 発火)。**改版委嘱**: 裁定 1798(falsifier 前哨 verdict = GO-with-conditions)。**本便は設計便**。
**著者**: 数学者(Opus 5)/ v1 2026-08-29(sha16 `d36f60d44561194f`・凍結写し `scratchpad/_frozen_pilot2_spec_v1_d36f60d44561194f.md`)/ **v1.1 2026-08-29**。**規約 (R-1)(R-2) 準拠。UNKNOWN 一級。**
**標的**: `9T27-[9,9,9]-9-9-9-g4` の passport のうち **member #2(§2.4 で同定)**、種数 4、次数 9、モノドロミー $PSL(2,8)$。
**先行**: PILOT-1 完結索引 `docs/notes/pilot1_index_20260829.md`。書式手本 `scratchpad/pilot_port_scheme_v1.md`。

---

## §0′ 改版表(v1 → v1.1)— ⚠ **同ターン規律 (R-1)・自分の誤りを隠さない**

**入力**: falsifier 前哨報告 `scratchpad/fal_p2_preflight_report_v1.md`(sha16 `7d17d7d52b1d6f71`・**全項目を読了**)+ 司令塔裁定 1798。

### (A) 私(v1 の起草者)の誤り — 訂正

| # | 由来 | v1 の誤り | v1.1 の処置 | 反映 § |
|---|---|---|---|---|
| **E-1** | **R-1(重大)** | §3.5 で「張り替え Relabel の同時共役子の cycle type を読む」手続きにより $h_\mu,h_\tau$ を同定した。**この手続きは無効**(互換型 relabel は $t_s^c=t_s$ を等号で強制し、共役子が $\langle t_s\rangle$ に落ちて位数 9 になる。かつ共役子は G-代表の取り方に依存)。**結論の値はすべて正しかったが導出が誤り** | §3.5 を**弾性生成子法**(Reidemeister–Schreier による自前導出)で全面差替。便6 の実装指示([G6′-c/d])も差替、**Relabel 共役子の使用を禁止**と明記 | §3.5・§5 G-6′ |
| **E-2** | **R-2(重大)** | MU-P″ の事前登録期待「別 member を入れれば位数 3 対称性ゲートが落ちる」は**事実として誤り**(member #1/#3 も位数 3 対称性を持つ) | MU-P″ を **member #4/#5/#6** へ差替。member #1 用に **MU-P‴** を新設(「位数 3 があるだけでは足りない」の対照)。6 member の対称性表を §3.5(2) に事前登録事実として追加 | §3.5(2)・§4.6 |
| **E-3** | **M-4** | §8【文献要請】副次要請 1(「Aut 自明な単なる被覆はモジュライ体上で定義される」の出典)を起こしたが、**答えは在庫にあった**(`papers/mssv-1805.07751` は 2026-08-29 03:04 取得済)。**在庫検査漏れ**(記憶 `stock-check-before-acquisition` 違反) | 要請を**取り下げ**。mssv §4.1(Weil: $\mathrm{Aut}(\sigma)=1\Rightarrow$ 降下)+ Thm 4.2.5 + Prop 4.3.3 を §3.3 に逐語つきで編入。格を「機械+在庫文献既知」へ | §3.3・§8 |
| **E-4** | **M-7** | §4.1(c) で $\rho_{\rm PILOT1}$ を **0.56 と 0.55 の両方**で使った(内部不整合)。A-1 トリガー $N(20)>1200$ は推定誤差の内側 | **$\rho_{\rm PILOT1}=0.56$ に凍結**・全数値を再計算。トリガーを**帯**へ変更 | §4.1(c) |
| **E-5** | **M-2** | CAL-A(PILOT-1 標的)を「両側較正」と称したが **DB Size=1 ゆえ $\mathbb Q$ が強制され判別力ゼロ** | CAL-A を **`5T1-[5,5,5]-5-5-5-g2`** へ差替(全同 passport・真の定義体 ℚ・手計算で検証可)。旧 CAL-A は「判別力ゼロ」と明記して降格保存。**CAL-A2 = `7T6-[7,7,2]`**(降下段較正)を追加 | §3.4 |
| **E-6** | **M-1** | `PARTITIONS_EQUAL true` を「機械が示した鍵の事実」と提示したが、**論理的に強制**された等式(冪写像も $N/G$ 融合も同じ $C_3\subset\mathrm{Sym}(3\ \text{類})$ を生成 — $2\not\equiv\pm1\bmod 9$ から従う)。格の過大表示 | 格下げ。証明の実質を **rigidity + $|N/G|=3$ + $C_{S_9}(G)=1$ + BCA** の 4 点として書き直し。機械出力は整合性検査として保持 | §3.3 |
| **E-7** | **M-5** | P-FIELD の検証命題が不正確(**係数の有理性 ≠ $(X,\varphi)$ の $\mathbb Q$ 定義可能性**。$w\mapsto\lambda w$ のスケール自由度・$\mathrm{PGL}_4$ 自由度を無視) | 検証命題を二層化: **係数認識は十分条件のみ**、**反証は基底自由不変量**($j(X/S_3)$・$X/C_3,X/C_2$ の Igusa 絶対不変量)で行う。$\lambda$ の扱いを **重み 0 不変量**で探索不要化し L7′-d に事前登録。**補題 RAT** を新設 | §3.3・§3.5(3)・§4.4・§5 G-6′-e |
| **E-8** | **M-6** | W1($N(D{=}15)>3000$)は $\rho>0.98855$ を要し、点推定 0.963 から遠い ⟹ **事実上発火しない**。第二節は機械判定不能 | W1 を**実時間条件**へ改訂($X=3$ 時間を提案・司令塔が確定) | §6 |
| **E-9** | **M-12** | 札 1 §2.2′ が要求する「ファイバーのモノドロミー整合ラベル」を PILOT-2 の層計画が生産しないことを**申告していなかった** | **§6.5 を新設**: 射程外宣言 + 札 1 測定への接続手順スケッチ(裁定 1798(i)) | §6.5 |
| **E-10** | 軽微 | §2.4 の `MatToPermGF8` は左→右合成規約で**反準同型**($\mathrm{perm}(ST)=\mathrm{perm}(T)\cdot\mathrm{perm}(S)$)⟹「$W=ST^{-1}$」「$\bar Y=S^{-1}\bar XS$」は字義通りには成り立たない(物は正しい) | 記述を修正・WDICT-5 型再発源として注記 | §2.4 |
| **E-11** | 軽微 | §4.2 で [G-4′-e]/[G-4′-f] を次元ゲートの弱さの「**補償**」と書いたが、これらは member を判別しない | 「**無入力の構造確認**」へ文言変更。member 判別は [G1′-f](便1 の群論 assert)であると明記 | §4.2 |
| **E-12** | 軽微 | §4.1(a) の凧形公式の較正は 1 点のみ | 「1 点較正・$(9,9,9)$ 対称ゆえ実害なし」と注記 | §4.1(a) |

### (B) 欠落の補充(falsifier 指摘・私の誤りではないが未整備だった項目)

| # | 由来 | v1.1 で追加したもの | § |
|---|---|---|---|
| **F-1** | M-3 | KMSV p.7 の "field of rationality" 文言の**逐語引用+中和**(字義通りの読みは KMSV/MSSV 自身の DB `5T1-[5,5,5]` で偽) | §3.3 |
| **F-2** | M-2 | falsifier の **CAL-C(BelyiDB 151 件実走・反証 0・SHARP 125)を資産として編入**(sha16 引用)+「方法は 26/151 で保守的だが上界 1 のときは緩みようがない」の一行 | §3.3.1 |
| **F-3** | M-8 | W3 に **$\sigma_k/\sigma_{k+1}$ 下限と $\sigma_{k+1}$ 上限の数値閾値**を事前登録 | §6 |
| **F-4** | M-9 | CAL の**合否定義**(「(四次式, $\varphi$) 対を同時に写す $A\in\mathrm{PGL}_3$ 存在・残差 $<\varepsilon$」・$\varepsilon$ 事前登録)+**印字値検疫規則**(1 係数不一致時の裁定手順・独断禁止) | §5 G-5-CAL |
| **F-5** | M-10 | CAL の**較正範囲**の明示(genus-4 固有の L6′ は較正不能・BelyiDB に genus≥3 の計算済 **0 件** — 独立確認済) | §5 G-5-CAL |
| **F-6** | 裁定(ii) | 5T1 の基準解を**手計算で検証**($y^5=x^a(x-1)^b$・3 dessin・すべて $\mathbb Q$ 上) | §3.4 |
| **F-7** | 裁定 M-4 / U-3 | **U-3 解決**: $\Delta(9,9,9)$ は**算術的三角群**(Takeuchi 85 所収・Nugent–Voight §6.1.1 で逐語確認)⟹ L7′ の代数性は**定理裏づけ** | §3.3.2・§4.4・§8 |

### (C) 動かさなかったもの(前哨 PASS 済の骨格)

§1.1–1.3(規約)・§2.1–2.3(標的の凍結)・§3.1–3.2(標識固定の消滅)・§4.0(層一覧)・§4.3(L6′ 設計)・§5 の G-1′〜G-4′・§7(規律)は**そのまま**。

### (D) v1.1 の残 UNKNOWN(新規)

U-9($X/S_3$ の分岐点像が $\mathbb Q$ 有理点か)・U-10($\lambda$ 正規化 2 方式のどちらが有効か)・U-11(便6 の $\mathrm{PGL}_4$ 実現を FD reduction 層でどう実装するか)。§8 参照。

---

> ### ⚠⚠ 出所の申告(最重要・先に読むこと)
> - **本便(v1/v1.1)で実行した数値計算は §2/§3.5 の厳密整数群論のみ**。解析計算はゼロ。
> - **KMSV(`papers/kmsv-1311.2081`)は §5 の高種数節(印字 pp.48–51)・§5.1–5.2(印字 pp.36–37)・**v1.1 で追加**印字 p.7(field of moduli / field of rationality)を読了**。§4(超幾何)は PILOT-1 便3/便5 の読解を継承。**それ以外の節は未読**。
> - **v1.1 で新たに読んだ箇所(範囲を限定して申告)**: `papers/mssv-1805.07751` の §2.1(Lemma 2.1.2)・§4.1・§4.2.4–4.2.5・§4.3.1–4.3.3・§4.4(Remark 4.4.1)・§4.5.1–4.5.2 **のみ**。`papers/nugent-voight-1510.04637` の Abstract・導入(Takeuchi 帰属)・**§6.1.1(1-arithmetic triples の表)のみ**。**どちらも全読していない**(規律 6: 資料庫は全読義務なし・読んだ範囲を申告)。
> - **Voight–Willis [60] は PILOT-1 便4 で読了済**。本便では再読していない。
> - **falsifier 前哨報告は全項目読了**。その成果物(`fal_p2_*.py` と出力)は再利用し、**主要主張は自前の独立実装で再現した**(§3.5・`pilot2_r1_elastic_v1.py`)。
> - **札 1 §1.8 の「定義体 = $\mathbb Q(\zeta_9)^+$」は v1 で反証した**(§3.3)。これは私自身の過去の主張の訂正である。**裁定 1798 で札 1 正本へ伝播済**。
> - 本書は **「層ごとの契約(入出力+較正ゲート)」** であって行単位の移植仕様ではない。正しさは §5 のゲートで担保する。実装が KMSV と食い違えば **KMSV が勝つ**(本書を訂正して報告)。

---

## §0 一行結論と本便の新事実

> **PILOT-1 が「本番の第一課題」と申告した標識固定問題(cycle type 全同ゆえ標的側ラベルが決まらない)は、選ぶのではなく「選んでも変わらない」ことの証明により消滅した。** 標的 dessin は $\{0,1,\infty\}$ の 6 通りの張り替え・向き反転・鏡映のすべてで同型であり(§3.2、機械確認)、しかも **定義体は $\mathbb Q$**(§3.3)。副産物として **$\mathrm{Aut}(X)\supseteq S_3$・$X$ は非超楕円(証明)・$X/C_3$ は種数 2 の不分岐商** が出た — これらが公開解不在を埋める G-5 代替の骨格になる。
> **v1.1 の追記**: 第一課題は **$\rho$(費用)** に移り、**射程の境界**(ファイバーラベルは PILOT-2 の外・§6.5)が明示された。

**確定した新事実(すべて機械出力・§2/§3)**

| # | 事実 | 格 |
|---|---|---|
| N-1 | 骨組みエントリの三つ組は $\lambda_3\lambda_2\lambda_1=\mathrm{id}$。Python と GAP の 2 系統で一致 | 機械・厳密 |
| N-2 | $[9,9,9]$ passport: **生成三つ組 9072 本 / refined passport 18 個(各 rigid・構造定数 1)/ dessin(= $S_9$ 共役類)6 個** | 機械・厳密 |
| N-3 | **札 1 §1.8 の計数は誤り**(「27 と 9」→ 正しくは **18 と 6**)。DB の `BelyiDBSize := 6` と一致 | 訂正 |
| N-4 | **我々の census 三つ組は DB passport の member #2**(= 三つの局所モノドロミーが $G$ で互いに共役な唯一の member)。DB の見出し三つ組は member #3 = **別の dessin** | 機械・厳密 |
| N-5 | 標識の 12 通りの読みと 4 通りの census 読み(R1–R4)は**すべて同じ dessin** に落ちる | 機械・厳密 |
| N-6 | **札 1 §1.8 の定義体主張($\mathbb Q(\zeta_9)^+$)は誤り**。正しくは **$\mathbb Q$**(§3.3) | 訂正+定理裏づけ |
| N-7 | $\mathrm{Aut}(X)\supseteq S_3$、$X$ は**非超楕円**(証明)、$X/C_3$ 種数 2 不分岐・$X/C_2$ 種数 2・$X/S_3$ 種数 1 | paper-proof(**v1.1 で導出を差替・値は不変**) |
| N-8 | $\Gamma'$ は**捻れ自由**・$\dim S_2=4$・$\dim S_k=3(k-1)$。FD 面積 $12\pi$(Gauss–Bonnet 一致) | 機械+初等 |
| **N-9** | **passport 6 member 中 3 つ(#1/#2/#3)が位数 3 対称性を持ち、完全 $S_3$ は #2 のみ。#4/#5/#6 は位数 3 対称性を持たず対合 1 本ずつ** | 機械・厳密(**2 実装一致**) |
| **N-10** | **$\Delta(9,9,9)$ は算術的三角群**(Takeuchi の 85 三つ組に所収)⟹ 展開係数の代数性は Shimura の定理で保証。$(3,3,9),(2,3,18),(2,9,18),(7,7,7),(5,5,5)$ も所収 | 文献(逐語確認) |

---

## §1 規約宣言(**コードを 1 行書く前に凍結**・receipt 必須)

WDICT-5(語↔元の規約不一致)と裁定 1761(積順序)の再発防止。実装冒頭で assert する。

### 1.1 置換の合成順 — **すべて左から右**

$$i^{ab}=(i^a)^b\qquad\text{(GAP と Magma の規約。本 spec の全積はこれ)}$$

`perm_compose := "left_to_right"`。Julia 側で置換を扱うときは **GAP↔Julia 往復テスト**(PILOT-1 [G1-d])を必須とする。

### 1.2 三つ組の向き — **機械で決着済(推測しない)**

- **保存形式(BelyiDB)**: 骨組みエントリの $(\lambda_1,\lambda_2,\lambda_3)$ は $\lambda_3\lambda_2\lambda_1=\mathrm{id}$ を満たす。**Python(整数置換)と GAP の 2 実装で一致**(§2.2)。
- **工房規約**: $x\,y\,z=1$($x$ が 0 のまわり・$y$ が 1・$z$ が $\infty$)。
- **KMSV/engine 規約**: $\sigma_\infty\sigma_1\sigma_0=1$。PILOT-1 の 1 ビット判定は **IDENTITY**、すなわち保存形式 $(\lambda_1,\lambda_2,\lambda_3)=(\sigma_0,\sigma_1,\sigma_\infty)$。
- ⚠ **PILOT-1 の可搬規則をそのまま適用する**:「出所が広告する relator を仮定せず、保存三つ組が実際にどちらを満たすかを検査してから読む」。本便で検査済。
- ⚠ ただし **§3 により、この読みの誤りは標的 dessin を変えない**(12 通りすべて同一)。relator 検査は「安全のための二重化」であって唯一の依存点ではない。

`receipt`: `stored_relator := "lam3*lam2*lam1=id"`, `triple_convention := "identity"`, `branch_assignment := [1,2,3]`, `decided_by := "machine relator test (python+GAP), pilot2_s1_probe_v1/v2"`。

### 1.3 級数の変数規約

- `expansion_point` $p:=z_a$ = $\Delta(9,9,9)$ の位数 9 の楕円点(engine で $z_a=i$)。
  **$p$ は $\Gamma'$-正則**: $\sigma_0$ が 9-巡回ゆえ $\sigma_0^k$($1\le k\le 8$)は不動点を持たず、$\Gamma'\cap\langle\delta_a\rangle=1$。**厳密整数事実**。
- `series_variable` $w=\dfrac{z-p}{z-\bar p}$(円板座標)。$\Gamma'$ 側(VW)と $\Delta$ 側(KMSV §4)が**同一座標**になる ⟹ PILOT-1 の SINGLE_COORDINATE_FACT がそのまま成立し、G-5 は純粋な冪級数恒等式になる。
- `series_precision`: 打切り $N$ と作業精度。**$N$ は $\rho$ の実測から §4.1(c) の費用模型で決める**(便1 の出口 [G3′-ρ])。
- assert: $|w(p)|=0$、使用した全サンプルで $|w|\le\rho$。

### 1.4 その他

- `field_of_definition := "Q"`(**v1.1: 仮説から採択へ昇格** — §3.3 の証明+在庫文献の降下定理。裁定 1798 で札 1 正本 §1.8/§2.2′ へ伝播済)。`fallback := "3.3.81.1 = Q[x]/(x^3-3x+1), alpha = 2cos(2pi/9)"` は**実装に残す**(反証時の受け皿)。
- `recognition_normalisation`: **重み 0 不変量を先に認識する**(§4.4 L7′-d)。`lambda_scale := "mssv 4.4 方式(連続 2 係数の比)"` と `belyi_coefficient_normalisation`(mssv §4.4 の第二方式)の**両方を実装**し receipt に記録。
- `normalization`: $S_2(\Gamma')$ の **echelon 基底**(VW/Klug 方式・pivot は機械出力として記録し手で選ばない)。
- `target_labelling`: **自由**(§3.2 で inert と証明)。engine の既定 $\varphi(z_a)=0,\varphi(z_b)=1,\varphi(z_c)=\infty$ をそのまま使う。**PILOT-1 の TARGET_SIDE_LABEL_WARNING は本番では発生しない。**
- ⚠ `out_of_scope := "fibre monodromy-consistent labelling"`(**v1.1 新設** — §6.5)。

---

## §2 S1 — 標的の凍結(機械転記+最小の厳密計算)

### 2.1 出所と機械転記

| 項目 | 値 |
|---|---|
| 原本 | `scratchpad/BelyiDB_repo/belyi_db/9/9T27-[9,9,9]-9-9-9-g4.m` |
| sha256 | `26bc39a21b1936b583bcf30e449c8a9d898e54b0ad5fbbe95784050d1b242473`(**sha16 `26bc39a21b1936b5`**) |
| 転記器 | `scratchpad/pilot2_s1_parse_v1.py`(sha16 `cd835afe65e3321f`)— 正規表現+項パーサ。**置換を手で打っていない** |
| 出力 | `scratchpad/pilot2_s1_parse_out.json`(sha16 `0ae698f62dcb9c7c`)/ GAP 断片 `scratchpad/pilot2_s1_triple_v1.g`(sha16 `a4d0332b7385351e`) |
| DB スカラー | `Degree=9, Genus=4, Size=6, PointedSize=6, Orders=[9,9,9]` |

見出し三つ組(`BelyiDBPermutationTriple`、像リスト):
```
lam1 = [8,3,7,1,6,2,4,9,5]   lam2 = [9,3,4,6,8,1,2,7,5]   lam3 = [3,4,7,8,1,9,2,6,5]
```
passport は 6 本(全 member が同じ第 1 成分 $\lambda_1$ に正規化されて格納されている)。

### 2.2 (i) 実 relator 検査 — **PILOT-1 便5 の決着法を本番に適用**

| 検査 | Python(整数置換) | GAP |
|---|---|---|
| $\lambda_1\lambda_2\lambda_3=\mathrm{id}$ | **false** | **false** |
| $\lambda_3\lambda_2\lambda_1=\mathrm{id}$ | **true** | **true** |

⟹ 保存規約は PILOT-1 の genus-0 エントリと同一。**T-a/T-b はこの保存形式では準同型ですらない**。
(KMSV Example 5.27 の印字三つ組でも $\sigma_\infty\sigma_1\sigma_0=\mathrm{id}$ を機械確認 — §3.4。**3 例目の独立確認**。)

### 2.3 (ii) 群・推移性・種数

```
G_ORDER 504     G_IS_PSL28 true     G_TRANSITIVE true     G_PRIMITIVE true     G_SIMPLE true
CYCLE_TYPES [[9],[9],[9]]     ORDERS [9,9,9]
RH_2g_minus_2 = -2*9 + 3*(9-1) = 6     =>  GENUS 4      (DB の Genus フィールドと一致)
AUT_DESSIN = C_{S_9}(G) = 1
```
**$\mathrm{Aut}$(dessin)$=1$** は下流(§3.3 の降下)の前件。

### 2.4 passport の構造と **census との対応**

```
N_GENERATING_TRIPLES 9072        (order-9 三つ組は 9576、うち非生成 504 = トーラス内)
N_REFINED_PASSPORTS 18           RIGIDITY_ALL_ONE true   (各 refined passport ちょうど 504 本 = 1 G-軌道・安定化群自明)
N_S9_OF_G_ORDER 1512 (= PGammaL(2,8))     N_DESSINS (S_9 共役類) 6      <- DB の Size=6 と一致
```
> **★ 訂正(札 1 §1.8)**: 「passport $[9,9,9]$ の類は $N_{S_9}$ 同時共役で 9 個、$G$ 同時共役で 27 個」は**誤り**。正しくは **$G$ 共役 18・$S_9$ 共役 6**。27 は「位数 9 の類 3 つの順序三つ組の総数」であって実現する組合せは 18(9 組は構造定数 0)。

**census 側**(producer `search/drophunt_checker_producer_v2.g` L79-82 の構成をそのまま再実行):
$S=\begin{pmatrix}1&0\\1&1\end{pmatrix},T=\begin{pmatrix}4&3\\1&5\end{pmatrix}$ over $\mathbb F_8$、$W=ST^{-1}$、$\bar X=W^2$、$\bar Y=S^{-1}\bar XS$。

> ### ⚠ 規約注記(**v1.1 で修正・E-10**)
> producer の `MatToPermGF8` は、本 spec の**左→右合成規約**の下では**反準同型**である:
> $$\mathrm{perm}(S\,T)=\mathrm{perm}(T)\cdot\mathrm{perm}(S).$$
> したがって上の「$W=ST^{-1}$」「$\bar Y=S^{-1}\bar XS$」は**行列側の式**であって、置換側で字義通りに書き写すと逆順になる。**生成物 $\bar X,\bar Y$ 自体は正しい**(下記の値は producer の再実行結果)。これは WDICT-5 型の再発源なので、実装は**行列で計算してから最後に置換へ落とす**か、`MatToPermGF8` の向きを起動時に 1 行で assert すること。

```
X4 = (1,8,3,2,5,9,6,7,4)   Y4 = (1,2,6,4,5,8,9,3,7)   Z4 = (X4*Y4)^-1 = (1,6,3,5,7,8,2,4,9)
CENSUS_P4_ORDER 504     P4 は G と S_9 共役だが等しくない(別の共役コピー)
CENSUS_ORDERS [9,9,9]   CENSUS_CYCLE_TYPES [[9],[9],[9]]
X4 ~ Y4 ~ Z4 in P4  =>  refined passport は (C,C,C) 型      CENSUS_CENTRALIZER_IN_S9 1
```
**同定**: $(\bar X,\bar Y,(\bar X\bar Y)^{-1})$ は **DB passport member #2 の反転 $(\lambda_3,\lambda_2,\lambda_1)$ と $S_9$ 同時共役**、共役子は
$$c=(2,8,6,7,4,9,3),\qquad \bigl((\text{member\#2})_j\bigr)^{\,c}=(\bar X,\bar Y,\bar Z)_j\ (j=1,2,3),$$
**中心化群自明ゆえ $c$ は一意**(札 1 §2.6.2 の「一意共役子」の実体)。他の member とは(どの張り替えでも)一致しない。

> ### ⚠⚠ 罠(実装者必読)
> **DB の見出し `BelyiDBPermutationTriple` は passport member #3 と同一であり(機械確認)、我々の標的ではない。**
> 標的は **member #2** — 内在的特徴づけは **「3 つの局所モノドロミーが $G$ で互いに共役な唯一の member」**。
> **標的三つ組(工房順序 $xyz=\mathrm{id}$・機械出力の転記)**:
> ```
> x = [2,9,5,8,4,7,1,6,3]   y = [3,4,8,9,2,1,5,7,6]   z = [8,3,7,1,6,2,4,9,5]     (像リスト)
> ```
> (= `P2Passport[2]` の反転。$z$ は DB が全 member に共通に置いた $\lambda_1$。)
> 実装は `pilot2_s1_triple_v1.g` の `P2Passport[2]` を**プログラムで**反転して使い、起動時に (i) $xyz=\mathrm{id}$ (ii) 3 成分が $G$ 共役 (iii) $\langle x,y\rangle$ の位数 504 を assert すること。**あるいは census 側 $(\bar X,\bar Y)$ から直接始めてもよい**。

---

## §3 S2 — 標識固定の事前凍結(**第一課題・裁定 1796**)

### 3.1 census 意味論アンカー(数値計算開始前に凍結)

> **アンカー A**: 標的は「モノドロミー三つ組が $(\bar X,\bar Y,(\bar X\bar Y)^{-1})$ である次数 9 の Belyi 被覆」。工房規約 $xyz=1$ の下で **$\bar X$ が 0 の上・$\bar Y$ が 1 の上・$(\bar X\bar Y)^{-1}$ が $\infty$ の上**。
> 根拠は **census 側の凍結規約のみ**。**外部 DB の慣習は根拠にしない。**

⚠ **アンカー A の身分の正直な申告**: PG-1(札 1 §1.4)が確定させたとおり、producer は「monodromy」とも書いていない。$(\bar X,\bar Y)$ は $PB_3$ の像であり、$F_2=\pi_1$ の標準生成対としての読みは**工房の解釈**である(実測: $\bar X\bar Y\bar X\ne\bar Y\bar X\bar Y$ なので braid 対ではない)。**この解釈の当否は本 pilot では判定しない**(U-7)。判定しなくてよい理由が §3.2 である。⚠ ただし**後続便(§6.5)では判定が必須**になる。

### 3.2 ★ 残存曖昧は**ゼロ** — 「選ぶ」のではなく「選んでも同じ」

標的 dessin(member #2)について、機械が確認した:

```
READING R1 (X,Y)        -> member #2, 張り替え 6 通りすべてで一致
READING R2 (Y,X)        -> member #2, 6/6
READING R3 (X^-1,Y^-1)  -> member #2, 6/6
READING R4 (Y^-1,X^-1)  -> member #2, 6/6
EQUILATERAL_IS_RELABEL_INVARIANT true
MIRRORC_is_G_conjugate_to_original_ALL true   (9072/9072 -- この passport の全 dessin が reflexible)
```
ここで「張り替え」は $\rho\in S_3$ に対し $t\mapsto(t_{\rho(1)},t_{\rho(2)},(t_{\rho(1)}t_{\rho(2)})^{-1})$、「鏡映(複素共役)」は分岐点を動かさない正しい形
$$(x,y,z)\ \longmapsto\ (x^{-1},\ xy^{-1}x^{-1},\ (xy)z^{-1}(xy)^{-1})$$
を用いた(9072/9072 で relator と ordered class triple を保存することを機械確認)。

> **理由(証明)**: member #2 の refined passport は $(C,C,C)$ 型。$S_3$ 張り替えは ordered class triple を置換するだけなので $(C,C,C)$ は不変、鏡映は $C^{-1}=C$(機械確認)ゆえ不変。**rigidity より、同じ refined passport の三つ組は互いに $G$ 共役**。∎

**⟹ 凍結宣言(S2 の答え)**:
1. **標的側ラベルの選択は不要**。engine の既定ラベルをそのまま使ってよい。PILOT-1 便5 の「6 通りの張り替えを厳密因数分解で絞る」手続きは**本番では実行しない**(判別力ゼロ)。
2. **アンカー A の向き(R1–R4)の当否は下流に影響しない**。
3. **残存する真の曖昧 = なし。分岐簿記は不要。** ただし形式は定義しておく: `label_branch := {rho in S3, mirror in {0,1}}`、既定 `(id, 0)`。
4. ⚠ **inert なのは「どの dessin か」まで**。方程式そのものは、張り替えごとに $X$ の自己同型 $h_\rho$ による座標変換の分だけ変わりうる。基底の取り方($\mathrm{GL}_4$)の自由度と合わせ、**出力は $X$ の同型類と $\varphi$ の同値類まで**が一意である。
5. ⚠ **v1.1 追記**: 3 の「曖昧ゼロ」は **dessin の同定**についてである。**ファイバー上の点のラベル付け**は別の問題であり、PILOT-2 の射程外(§6.5)。**§3.2 の inert 化はこの測定を壊さない**(falsifier M-12 の指摘どおり $\mathrm{Aut}(\varphi)=1$ で $S_3$ は $\{0,1,\infty\}$ を動かすため)が、**生産もしない**。

### 3.3 ★ 定義体 — 札 1 §1.8 の訂正と**採択済の結論**

**札 1 §1.8 の論法の欠陥**: 「$C$ の $(\mathbb Z/9)^\times$ 内の安定化群 $=\{\pm1\}$ ⟹ 定義体 $=\mathbb Q(\zeta_9)^+$」は、**$G$-被覆**(種数 169 の Galois 閉包を $G$-作用込みで見た対象・$G$ 共役で分類)についての rigidity 判定である。我々の標的は**単なる被覆(mere cover)= 次数 9 の dessin** であり、その分類は **$S_9$ 共役**。$PSL(2,8)$ ではこの差が効く。

**機械出力(整合性検査として保持)**:
```
PARTITION_by_S9normaliser  == PARTITION_by_powermap_n2      (PARTITIONS_EQUAL true)
POWERMAP n=8 (= -1) は refined passport 上で恒等
```

> ### ⚠ 格の申告(**v1.1・E-6/M-1**)
> `PARTITIONS_EQUAL true` は**論理的に強制**された等式であって発見ではない。実際、位数 9 の元の $G$-類は 3 個({$g,g^{-1}$} で対にした $\{1,2,4\}\subset(\mathbb Z/9)^\times/\{\pm1\}$)で、
> - $N_{S_9}(G)/G\cong C_3$ の融合作用 = Frobenius($x\mapsto x^2$)= 3-巡回 $(1\,2\,4)$、
> - $(\mathbb Z/9)^\times$ の冪写像作用の像 = $\langle(1\,2\,4)\rangle$($2\not\equiv\pm1\bmod9$ より非自明・$8=-1$ は自明)
>
> で**同じ $C_3\subset\mathrm{Sym}(3\ \text{類})$** であり、順序三つ組上でも対角作用ゆえ軌道分割は必ず一致する。**証明の実質は次の 4 点である**: (a) **rigidity**(各 refined passport が 1 個の $G$-軌道)(b) **$|N_{S_9}(G)/G|=3$ かつ融合が冪写像と一致**(c) **$C_{S_9}(G)=1$**(d) **BCA**(Fried の分岐巡回論法)。

> **判定(証明・dessin レベルの直接形)**:
> BCA より、$\chi(\sigma)=n$ なる $\sigma\in G_{\mathbb Q}$ は $D$ の refined passport を $n$ 乗写像で送る — ただし単なる被覆では $\mathrm{Aut}(G)$ のねじれを法として。ここで $\mathrm{Aut}(G)/\mathrm{Inn}(G)=C_3$ は **$N_{S_9}(G)/G$ として $S_9$ 内に実現されている**(1512 = 3×504)⟹ そのねじれは **dessin($=S_9$ 共役類)の水準では吸収される**。そして冪写像が 3 類に誘導する群も同じ $C_3$(上記)⟹ $D^\sigma$ と $D$ は同じ dessin ⟹ **モジュライ体 $M(X,\varphi)=\mathbb Q$**。∎
> **定義体への昇格(在庫文献・E-3/M-4 で解決)**: $\mathrm{Aut}(\varphi)=C_{S_9}(G)=1$(§2.3)。
> - `papers/mssv-1805.07751` **§4.1 逐語**: *"Weil [17] studied general conditions for descent. For example, if σ has trivial automorphism group Aut(σ), then σ descends—this criterion suffices to deal with a large majority of Belyi maps."*
> - 同 **Thm 4.2.5 逐語**: *"A pointed Belyi map (X, φ; P) descends, i.e., the curve X, the map φ, and the point P can all be defined over M(X, φ; P)."* / **Prop 4.3.3**: pointed passport の size と passport の size が等しければ **その passport の全 Belyi 写像が降下する**。**本標的の DB 記録は `PointedSize=6=Size`** ⟹ 適用可(二重の裏づけ)。
>
> ⟹ **定義体 $=\mathbb Q$。格 = cross-checked(passport 水準・2 実装)+ literature-backed(降下段・在庫一次資料)。**
> **付随**: $G$-被覆のモジュライ体は $\mathbb Q(\zeta_9)^+$(degree 3)のままで、これは札 1 §1.8 が正しく計算していた対象である。$\mathbb Q\subset\mathbb Q(\zeta_9)^+$ で矛盾しない(§6.5 でこの差が**検証可能な予言**になる)。

#### ⚠ F-1(M-3): KMSV p.7 の "field of rationality" 文言 — 引用と中和

**逐語(KMSV 印字 p.7)**: *"The field of rationality of a refined passport is the field $\mathbb Q(\chi(C_i))$ obtained by adjoining the character values on the conjugacy classes $C_0,C_1,C_\infty$ in $G$. In general, the degree of the field of moduli of a Belyi map over its field of rationality is bounded above by the size of its refined passport. Again, a field of definition of $\varphi$ may be bigger than the field of moduli (itself bigger than the field of rationality) ..."*

**字義通りに読むと**: 我々の refined passport は $(C,C,C)$ で $C$ は位数 9 の類 ⟹ rationality 体は $\mathbb Q(\zeta_9)^+$ ⟹「モジュライ体は rationality 体より大きい」⟹ **P-FIELD は即反証**に見える。

**中和(この字義通りの読みは偽)**:
1. **KMSV/MSSV 自身の DB が反例**: `5T1-[5,5,5]-5-5-5-g2` は $G=C_5$、類の指標値は $\zeta_5$ ⟹ rationality 体 $=\mathbb Q(\zeta_5)$(次数 4)。しかし DB の記録する base field は **3 dessin すべて $\mathbb Q$**(§3.4 CAL-A で手計算検証)。
2. KMSV **Example 5.29** では $PSU_3(\mathbb F_5)$ の $N_{S_{50}}$ 融合(Frobenius 拡大)を**明示的に使用**している。
3. ⟹ 正しい読みは「**$N_{S_d}(G)$ 融合を法とした版**でのみ成立」。単なる被覆(= dessin)の水準では、rationality 体は $N/G$ 融合で割られる。**我々の場合はちょうど $C_3$ で割り切れて $\mathbb Q$ になる。**

⚠ **この節は「文献の一文と我々の結論が字面で衝突する」ことを事前に記録するためにある**。実装者が p.7 を読んで混乱したときの参照先。**衝突は解消済**。

### 3.3.1 ★ CAL-C — 判定法の大量較正(**falsifier 実走・資産編入**・F-2/M-2)

**出所**: `scratchpad/fal_p2_calC_v2.py`(sha16 `7ae2caaceda90643`)/ 出力 `fal_p2_calC_v2_out.txt`(sha16 `a87887a30d8ef045`)。⚠ **v1 は破棄**(sha16 `9559afa8170c2855`・体次数帳簿バグ)。⚠ **本節は falsifier の実走結果の受領であって、私の独立再実装ではない**(私は出力を読み、§3.4 の 2 例を手計算で確認した)。

BelyiDB のうち **base field 計算済 かつ Size≥2 の 773 件**から**次数 ≤7 の 151 件**を実走:

```
SCANNED 151     CONSISTENT 151/151     REFUTATIONS 0     SHARP 125
ℚ 予言を含むもの 4 件 -> 4 件すべて的中
  5T1-[5,5,5]-5-5-5-g2     predicted=[1,1,1]  true=[1,1,1]  OK
  5T4-[5,5,3]-5-5-311-g1   predicted=[1,1]    true=[1,1]    OK
  6T12-[5,5,3]-51-51-33-g1 predicted=[1,1]    true=[1,1]    OK
  7T6-[7,7,2]-7-7-22111-g1 predicted=[1,2]    true=[1,2]    OK
```

> **★ 保守性の申告(裁定 M-2 末尾・そのまま明記)**: 本方法は Galois 軌道の**上界**を与えるもので、151 件中 **26 件で保守的**(上界が真の軌道より粗い)。**ただし上界が 1 のときは緩みようがない** — 我々の本番は上界 1 の場合であり、そこでは方法は**鋭い**。

### 3.3.2 ★ U-3 の解決 — $\Delta(9,9,9)$ は算術的(**F-7・文献ゲートが機能した例**)

v1 §8 の【文献要請】(Takeuchi の 85 三つ組に $(9,9,9)$ 等が入るか)に対し、司令塔経由で `papers/nugent-voight-1510.04637-arithmetic-dimension-triangle-groups.pdf`(sha16 `0668a69b5755040a`)が降りた。**私が読んだのは Abstract・導入の Takeuchi 帰属・§6.1.1 の表のみ**(範囲申告)。

- 導入(逐語): *"Takeuchi [13, 14] has determined all triples (a, b, c) with adim(a, b, c) = 1; the corresponding triangle groups Δ(a, b, c) are then called arithmetic. Takeuchi finds precisely 85 such triples, and they fall into 19 commensurability classes."* / *"Takeuchi calls 1-arithmetic triples arithmetic."*
- §6.1.1「**76 compact 1-arithmetic triples**」の表に、**$(9,9,9)$・$(3,3,9)$・$(2,3,18)$・$(2,9,18)$・$(7,7,7)$・$(5,5,5)$** がすべて含まれる(自分で表を目視・grep 併用)。
- §6.1.1 末尾(逐語): *"This list of compact 1-arithmetic Triples agrees with that of Takeuchi, thus verifying his results [13]."*

> **⟹ U-3 は解決**: $\Delta(9,9,9)$ は算術的三角群 ⟹ KMSV Remark 5.3 の但し書き(「Takeuchi の 85 以外では係数の代数性は知られていない」)は**我々には適用されない**。**L7′ の代数認識は「定理に支えられた手続き」**になった(Shimura の理論による)。
> ⚠ **射程の限定**: 算術性が保証するのは(適切な正規化での)**係数の代数性**であって、**「どの体か」でも「どの正規化か」でもない**。体は §3.3 の降下論法、正規化は §4.4 L7′-d($\lambda$ の扱い)が別途担う。mssv **Remark 4.4.1** は正規化後の級数が $M(X,\varphi;P)$ 上に見えることを *"only a numerical observation"* と申告している — **算術性はこの経験的観察を代数性の水準では定理に格上げするが、体の同定までは格上げしない。**
> **副産物**: $(7,7,7)$ も所収 ⟹ 便3 の CAL(KMSV Ex 5.27)も同じ定理の傘の下にある。

### 3.4 ★ 判定法の**両側較正**(名前付き較正・**v1.1 で差替**)

> **命名の注意(v1.1)**: 本節の **CAL-A/A2/B は「定義体判定法」の群論水準の較正**(本便で完了)。**便3 の「CAL」は KMSV Ex 5.27 の全層再現**(未実施・§5)。同じ Ex 5.27 が両方に現れるが、水準が違う。

| 較正 | 対象 | 機械出力 | 予言 | **既知の答え** | 判定 |
|---|---|---|---|---|---|
| **CAL-A(新)** | **`5T1-[5,5,5]-5-5-5-g2`**(次数 5・$G=C_5$・種数 2・**全同 passport $[5,5,5]$**) | 位数 5 の類 4 個・refined passport **12 個**(順序三つ組 $(i,j,k)$, $i+j+k\equiv0$, $i,j,k\ne0$)・$N_{S_5}(C_5)=F_{20}$、$|N/G|=4$・冪写像 $(\mathbb Z/5)^\times$ の作用は自由(**軌道長 4,4,4** — 自前 `pilot2_cal_a_new_v1.py` sha16 `0a5fa49a8b27aa5d`)⟹ **dessin 3 個**(`DB Size=3` と一致) | 次数 **1**($\mathbb Q$)×3 | **$\mathbb Q$ ×3**。**手計算で検証可**: dessin は超楕円曲線 $y^5=x^a(x-1)^b$($(a,b)$ を $(\mathbb Z/5)^\times$ 倍で同一視 ⟹ 代表 $(1,1),(1,2),(1,3)$ の 3 個)で、$\varphi=x$。**明らかに $\mathbb Q$ 上定義** | **PASS** |
| **CAL-A2(新)** | **`7T6-[7,7,2]-7-7-22111-g1`**(次数 7・$PSL(2,7)$・種数 1・$\mathrm{Aut}$ 自明) | dessin 3 個・上界予言 $[1,2]$ | 1 個が $\mathbb Q$・2 個が二次軌道 | **$\mathbb Q$ と二次体($\sqrt{21}$)の混在**(DB) | **PASS** |
| **CAL-B** | **KMSV Example 5.27**(印字 pp.49–51): $(7,7,7)$ 三つ組・$PSL(2,7)=GL(3,2)$ の 7 点作用・種数 3 | 生成三つ組 336・位数 7 の類 2 個・refined passport $\{(1,1,1),(2,2,2)\}$(各 rigid)・**$N_{S_7}(G)=168=|G|$**・dessin **2 個**・power map $n=3$ が 2 類を交換 | 次数 **2** | **$\mathbb Q(\omega),\ \omega=\frac{-1+\sqrt{-7}}2$**(KMSV が四次曲線と $\varphi$ を明示) | **PASS** |
| ~~CAL-A(旧)~~ | ~~PILOT-1 標的 `9T27-[7,2,3]-711-22221-333-g0`~~ | dessin 1 個 | 次数 1 | $\mathbb Q$ | ⚠ **判別力ゼロにつき降格**(`DB Size=1` ゆえ $\mathbb Q$ が論理的に強制され、判定法を試験していない。E-5/M-2)。**回帰テストとしてのみ保持** |

> ### ⟹ 較正が示すこと(**v1.1 で精密化**)
> **CAL-A(新)は本番の完全な構造類似である**:
> - 全同 passport(全 3 分岐点の局所モノドロミーが同型)。
> - **札 1 §1.8 型の論法(= $G$-被覆の rigidity)を当てると誤答する**: 順序類三つ組の $(\mathbb Z/5)^\times$ 軌道長は **4** ⟹ 「定義体 $=\mathbb Q(\zeta_5)$」を出す。**真の答えは $\mathbb Q$。ズレの因子 4 = $|N_{S_5}(C_5)/C_5|$。**
> - 我々の本番はズレの因子 **3 = $|N_{S_9}(G)/G|$**。**同じ機構**(N/G 融合が冪写像軌道を吸収する)である。
> - ⚠ **正直な差**: $C_5$ は可換で $PSL(2,8)$ は単純非可換。較正されるのは**機構**であって群論的性格ではない。
>
> **CAL-A2 は降下段(モジュライ体 → 定義体)まで較正する唯一級**: $\mathrm{Aut}$ 自明 + 混在(すべてが $\mathbb Q$ ではない)⟹ 判定法が恒真でないことを同じ表の中で見せる。
> **CAL-B は「判定法が次数 2 を出す」側**: 差は **「monodromy 群の外部自己同型が周囲の対称群の中に実現されているか」** の 1 点(本番 $PSL(2,8)\subset S_9$ では Frobenius が $\mathbb P^1(\mathbb F_8)$ を保つので実現される。$GL(3,2)\subset S_7$ では双対性が点と直線を入れ替えるので実現されない)。**この差を機械が自分で検出している**ことが較正の中身である。
> `B_REL_sis1s0 true` — KMSV Example 5.27 の印字三つ組も $\sigma_\infty\sigma_1\sigma_0=\mathrm{id}$。§1.2 の規約の 3 例目の確認。

### 3.5 ★ 副産物 — $\mathrm{Aut}(X)$ と商の構造(**G-5 代替の骨格**)【**v1.1 で手続きを全面差替 = R-1/E-1**】

> ⚠⚠ **v1 の誤り(訂正・隠さない)**: v1 は「張り替え Relabel の同時共役子の cycle type を読む」手続きで $h_\mu,h_\tau$ を同定した。**この手続きは無効**。下記 (1) の方法で再計算した結果、**v1 の結論(値)はすべて正しい**が **導出は置き換わる**。便6 の実装指示も差し替える(§5 [G6′-c/d])。

#### (0) なぜ Relabel 共役子が使えないか(**具体的な反例つき**)

$\mathrm{Relabel}(t,\rho):=(t_{\rho(1)},t_{\rho(2)},(t_{\rho(1)}t_{\rho(2)})^{-1})$ は、$\rho$ が**巡回**のときは幾何的な分岐点張り替えと一致する。しかし $\rho$ が**互換**のとき、固定される分岐点の局所モノドロミー $t_s$ が第 1・第 2 成分に残る配置では、Relabel は
$$t_s^{\,c}=t_s\quad(\text{等号})$$
を強制する。**幾何的に正しい要求は「共役を法として保つ」**(基点への道の取り替えの分だけ内部自己同型がかかる)であり、等号は**過剰制約**である。等号を強制された共役子は $C_{S_9}(t_s)=\langle t_s\rangle$($t_s$ は 9-巡回)に落ち、**位数 9 になる**。
さらに、Relabel が返す三つ組は $G$-共役類の**代表の取り方**に依存する。代表を $\gamma\in G$ で取り替えると共役子は $c\mapsto c\gamma$ と動く ⟹ **cycle type・不動点数は dessin の不変量ではない**。

**機械の反例(標的 member #2・自前 `pilot2_r1_elastic_v1.py` sha16 `0222b5adc526a9fc` の出力)**:
```
Relabel(0,1,2) -> conj 位数 1  ctype (1^9)         恒等・自明に正
Relabel(1,2,0) -> conj 位数 3  ctype (3,3,3)       巡回・正
Relabel(2,0,1) -> conj 位数 3  ctype (3,3,3)       巡回・正(これが h_mu)
Relabel(1,0,2) -> conj 位数 2  ctype (2,2,2,2,1)   互換だが x,y が入替位置ゆえ偶然正
Relabel(0,2,1) -> conj 位数 9  ctype (9)           ★ 誤り(x^c = x を強制)
Relabel(2,1,0) -> conj 位数 9  ctype (9)           ★ 誤り(y^c = y を強制)
```
**位数 9 は幾何的にあり得ない**: $h_\tau^2\in\mathrm{Aut}(\varphi)=C_{S_9}(G)=1$ ゆえ $h_\tau^2=1$ が強制される。
⟹ **6 通り中 2 通りで誤答する手続きだった。** 標的では偶然「正しい 4 通り」だけを読んでいたため結論に害はなかったが、**別 member や別 passport では静かに誤報を出す**。

#### (1) 正しい特徴づけ(**弾性生成子法**・自前 Reidemeister–Schreier 導出)

$\Delta(9,9,9)$ は 2 つの**弾性(elastic)包含**を持つ(面積で確認: $\frac{4\pi/3}{4\pi/9}=3$、$\frac{4\pi/3}{2\pi/3}=2$):
$$\Delta(9,9,9)=\ker\bigl(\Delta(3,3,9)\to C_3\bigr)\ (\text{指数 }3),\qquad
\Delta(9,9,9)=\ker\bigl(\Delta(2,9,18)\to C_2\bigr)\ (\text{指数 }2).$$

**導出 1(位数 3)**: $\Delta(3,3,9)=\langle u,v,w\mid u^3=v^3=w^9=uvw=1\rangle$、$\phi:u\mapsto1,v\mapsto2,w\mapsto0\in\mathbb Z/3$。横断 $\{1,u,u^2\}$ の Schreier 生成系は
$$x=w,\quad y=uwu^{-1},\quad z=u^2wu^{-2},$$
であり、$v=u^{-1}w^{-1}$ と $u^3=1$ から $v^3=z^{-1}y^{-1}x^{-1}=1$、すなわち **$xyz=1$**。共役: $x^u=z,\ z^u=y,\ y^u=x$、したがって $g:=u^{-1}$ の共役は **$x\mapsto y\mapsto z\mapsto x$**。∎

**導出 2(位数 2)**: $\Delta(2,9,18)=\langle s,t,r\mid s^2=t^9=r^{18}=str=1\rangle$、$\phi:s\mapsto1,t\mapsto0$。横断 $\{1,s\}$ の Schreier 生成系は $x=t,\ y=sts$、$z:=(xy)^{-1}$(これが $r^2$ の共役・位数 9)。共役: $x^s=y,\ y^s=x,\ z^s=z^{\,x}$。∎

> ### ⟹ 手続き(**実装はこれを使う。Relabel 共役子は使用禁止**)
>
> | 対象 | 定義方程式($S_9$ 内で解く) | 自動的に従う性質 | 一意性 |
> |---|---|---|---|
> | $h_\mu$(位数 3) | $x^g=y,\ y^g=z,\ z^g=x$ | $g^3\in C_{S_9}(G)=1$ ⟹ $g^3=1$ | **一意**(解があれば個数 1) |
> | $h_\tau$(位数 2・$z$ の分岐点を固定) | $x^S=y,\ y^S=x$ | $z^S=z^{\,x}$ が自動・$S^2=1$ | **一意** |
>
> (他の 2 つの互換は $(x,z,y)$、$(y,z,x)$ に役割を入れ替えて同じ式を解く。全 $S_9$ 走査(362880)で十分。)
>
> **不動点数(これが商の種数を決める)**:
> - **位数 3**: $\pi(u)=g^{-1},\ \pi(v)=g\,x^{-1},\ \pi(w)=x$ は $\Delta(3,3,9)$ の次数 9 表現($\pi(u)\pi(v)\pi(w)=\mathrm{id}$ を assert)。
>   $$F_3=\#\mathrm{Fix}(\pi(u))+\#\mathrm{Fix}(\pi(v)),\qquad 2g_X-2=3\bigl(2g_{X/C_3}-2\bigr)+2F_3 .$$
>   (根拠: $h_\mu$ の不動点は $\mu$ の 2 つの不動点 — **分岐点ではない** — の上にあり、それらは $Y=X/C_3$ の位数 3 の楕円点、すなわち $\pi(u),\pi(v)$ の**長さ 1 の巡回**と一対一対応する。)
> - **位数 2**: $F_\tau=\#\mathrm{Fix}(S)+1$、$\ \ 2g_X-2=2\bigl(2g_{X/C_2}-2\bigr)+F_\tau$。
>   (**+1** は固定される分岐点の上の唯一の点。$z$ が 9-巡回 = 全分岐ゆえファイバーは 1 点で、必ず固定される。)

#### (2) ★ 事前登録事実 — passport 全 6 member の対称性表(**R-2/E-2**)

自前 `pilot2_r1_elastic_v1.py`(sha16 `0222b5adc526a9fc`・出力 `pilot2_r1_elastic_v1_out.txt` sha16 `d64701ef43b4bbc2`)と falsifier `fal_p2_aut_v1.py`(sha16 `e02591b8f8a2ec78`・出力 `07f8a9d9bb5a61d0`)の **独立 2 実装で完全一致**:

| member | 位数 3 対称性 | $g$ の ctype | $g\in G$? | $F_3$ | $g(X/C_3)$ | 対合の本数 | $F_\tau$ | $g(X/C_2)$ |
|---|---|---|---|---|---|---|---|---|
| 1 | **あり** | $(3,3,1,1,1)$ | **false** | 6 | **0** | **0** | — | — |
| **2(標的)** | **あり** | $(3,3,3)$ | true | **0** | **2** | **3(完全 $S_3$)** | 2 | 2 |
| 3 | **あり** | $(3,3,1,1,1)$ | **false** | 6 | **0** | **0** | — | — |
| 4 | なし | — | — | — | — | 1 | 2 | 2 |
| 5 | なし | — | — | — | — | 1 | 2 | 2 |
| 6 | なし | — | — | — | — | 1 | 2 | 2 |

> **⟹ 事前登録: 6 member 中 3 つ(#1/#2/#3)が位数 3 対称性を持ち、完全 $S_3$ は #2 のみ。**
> #1/#3 の $h_\mu$ は**自由でなく**($F_3=6$)、商は種数 0。しかも #1/#3 では $g\notin G$($N_{S_9}(G)\setminus G$ の元)。
> **これは MU-P″(§4.6)の設計に直接効く** — #1 を入れると「位数 3 対称性がある」ゲートは**通ってしまう**。

#### (3) 補題群(**値は v1 と同一・導出を差替**)

**補題 AUT.** $\mu\in S_3\subset\mathrm{PGL}_2(\mathbb C)$($\{0,1,\infty\}$ の置換)に対し $\mu\circ\varphi\cong\varphi$(§3.2)ゆえ、$\varphi\circ h_\mu=\mu\circ\varphi$ なる $h_\mu\in\mathrm{Aut}(X)$ が**一意に**存在し、$\mu\mapsto h_\mu$ は単射準同型。⟹ $\mathrm{Aut}(X)\supseteq S_3$。
(一意性: $\varphi h=\varphi h'$ なら $hh'^{-1}\in\mathrm{Aut}(\varphi)=C_{S_9}(G)=1$。単射性: $h_\mu=\mathrm{id}\Rightarrow\mu=\mathrm{id}$。**置換の言葉では**: $h_\mu$ に対応する $g$ の個数 $=|C_{S_9}(G)|=1$。)

**補題 FREE(導出差替).** 標的 member #2 では $F_3=\#\mathrm{Fix}(\pi(u))+\#\mathrm{Fix}(\pi(v))=0+0=0$ ⟹ $C_3=\langle h_\mu\rangle$ は **$X$ に自由に作用**し、RH より $X\to X/C_3$ は**不分岐**・$X/C_3$ は**種数 2**。∎
⚠ v1 は「共役子の cycle type が $[3,3,3]$ ゆえ不動点 0」と述べた。**値は同じだが論拠が違う** — 正しい論拠は $\pi(u),\pi(v)$ の不動点数である。(本例では $\pi(u)=g^{-1}$ なので $\mathrm{Fix}(g)=0$ と一致するが、**互換側では一致しない**ので手続きは上記に統一する。)

**補題 NONHYP(不変).** **$X$ は超楕円でない。** 証明: 超楕円なら対合 $\iota$ は $\mathrm{Aut}(X)$ の中心元。$h_\mu$(位数 3・自由)は $\mathbb P^1=X/\iota$ 上に位数 3 の $\bar h$ を誘導($\bar h=\mathrm{id}$ なら $h_\mu\in\langle\iota\rangle$ で矛盾)。$\bar h$ の不動点 $q\in\mathbb P^1$ の逆像は 1 点(Weierstrass 点)か 2 点。1 点なら $h_\mu$ がそれを固定して自由性に矛盾。2 点なら位数 3 の元が 2 元集合に作用するので両方固定、やはり矛盾。∎

**同様に**: $F_\tau=\#\mathrm{Fix}(S)+1=1+1=2$ ⟹ **$X/C_2$ は種数 2**。$X\to X/S_3$(次数 6)は 3 つの対合の不動点計 6 個で分岐し、各点の安定化群は位数 2($h_\mu$ が自由ゆえ)⟹ **2 軌道**、RH $6=6(2g''-2)+6\cdot1$ ⟹ **$X/S_3$ は種数 1**。

**Chevalley–Weil**(不分岐 $C_3$・$g'=2$): $H^0(X,\Omega)\cong\mathbb C_{\rm triv}\oplus\mathbb C[C_3]$ ⟹ **$C_3$ 固有値重複度 $(\mathrm{triv},\chi,\chi^2)=(2,1,1)$**。

**補題 RAT(★ 新設・v1.1・M-5 の反証器の土台).** $(X,\varphi)$ が $\mathbb Q$ 上定義されるならば、$S_3\subset\mathrm{Aut}(X)$ の各元 $h_\mu$ も $\mathbb Q$ 上定義され、したがって商 $X/C_3,\ X/C_2,\ X/S_3$ も $\mathbb Q$ 上定義される。
**証明.** $S_3\subset\mathrm{PGL}_2(\mathbb Q)$($t\mapsto1-t$ と $t\mapsto1/t$ が生成)は $\mathbb Q$ 上定義される。$h_\mu$ は $\varphi\circ h_\mu=\mu\circ\varphi$ の**一意**解(補題 AUT)。$\sigma\in G_{\mathbb Q}$ に対し $h_\mu^\sigma$ も同じ方程式($\varphi^\sigma=\varphi$, $\mu^\sigma=\mu$)の解 ⟹ 一意性より $h_\mu^\sigma=h_\mu$ ⟹ $h_\mu$ は $\mathbb Q$ 有理。商も同様。∎

> **系(★ 基底自由な反証器)**: $X$ が $\mathbb Q$ 上定義されるならば
> - $j\bigl(\mathrm{Jac}(X/S_3)\bigr)\in\mathbb Q$(種数 1)、
> - $X/C_3$ と $X/C_2$(ともに種数 2)の **Igusa 絶対不変量** $\in\mathbb Q$。
>
> これらは $\mathrm{PGL}_4$ 基底の取り方にも $w$ のスケールにも**依らない** ⟹ **P-FIELD の真の反証器**(§4.4・§5 [G6′-e])。
> ⚠ $X/S_3$ が $\mathbb Q$ 有理点を持つか(= 楕円曲線か)は別問題(U-9)。**$j$ 不変量は Jacobian のものとして有理点の有無によらず定義される**ので、反証器としては有理点不要。

---

## §4 S3 — 層計画とゲート

### 4.0 層の一覧(PILOT-1 からの差分を明示)

| 層 | 内容 | PILOT-1 からの変更 | 便 |
|---|---|---|---|
| **L1′** | 三角群 $\Delta(9,9,9)$ の $2\times2$ 実行列生成子 | パラメータ差替のみ(**要注意**: $a=b=c$ 全同) | 1 |
| **L2′** | 三つ組 → $\Gamma'\backslash\Delta$ の次数 9 置換表現・コセットグラフ | **標的三つ組が member #2**(§2.4 の罠) | 1 |
| **L3′** | 凧形 FD(9 枚のコピー)・辺ペアリング | 同上・面積は $12\pi$ | 1 |
| **L4′** | FD reduction + **$\rho$ の実測** | **$\rho$ が本番最大の費用要因**(§4.1) | 1 |
| **L5′** | $S_2(\Gamma')$ の数値基底($\dim=4$)+ 次元走査 | **重み 2**。次元指紋は弱い(§4.2) | 2 |
| **L6′** | **標準埋め込み(新規・本丸)**: $\mathrm{Sym}^2/\mathrm{Sym}^3$ の関係式・超楕円判別・$Q\cap C\subset\mathbb P^3$ | **PILOT-1 に存在しない層**・**CAL で較正できない層**(§5) | 4 |
| **L7′** | $\varphi$ の因子指定による構成 + 代数認識 | 種数 0 の $P(x)/R(x)$ を置換 | 5 |
| **L8′** | 分岐構造・$S_3$ 対称性・**基底自由不変量**の突合(G-6′) | 因子計算+商曲線 | 5–6 |
| **CAL** | **KMSV Example 5.27 の再現**(公開解あり) | **新規・G-5 の代替本体** | 3 |

### 4.1 L1′–L4′ — 全同 $(9,9,9)$ と費用模型

**(a) 凧形は全同ケースでも退化しない(検討結果)**。engine の凧形は $z_a=i$、$z_b=t\,i$、$z_c=x+iy$、および虚軸に関する鏡映で作る四辺形。双曲余弦定理
$$\cosh d(z_a,z_b)=\frac{\cos(\pi/a)\cos(\pi/b)+\cos(\pi/c)}{\sin(\pi/a)\sin(\pi/b)}$$
は $a=b=c=9$ で $\cosh d=\dfrac{\cos^2 20^\circ+\cos 20^\circ}{\sin^2 20^\circ}=15.58166\ldots$、$d=3.438214\ldots$、$t=e^{d}=31.13123\ldots$ と**有限で非退化**。$a=b$ による特異化はない。**代替 FD は不要。**
> **★ この公式自体の較正(⚠ 1 点のみ・v1.1 で注記)**: 同じ式に PILOT-1 の $(a,b,c)=(3,7,2)$ を入れると $\cosh d=1.198879$、$t=1.860173$、**PILOT-1 便2 が凍結した $\mu=1.86017$ と一致**。⟹ 本 spec の凧形公式は既存資産と同一物。⚠ **較正点は 1 つだけ**である。$(9,9,9)$ は完全対称ゆえ非対称性由来の取り違えが起きにくく実害は小さいと判断するが、**便1 で $(a,b,c)$ を 2〜3 組(例: $(3,3,9)$、$(2,9,18)$)入れて公式の連続性を確認する**こと([G2′-c] に併合)。

⚠ ただし $|w(z_b)|=\frac{t-1}{t+1}=0.937757\ldots$(PILOT-1 は 0.301)。**$z_b$ が円板のかなり外側に来る** — 級数評価点として使うときは収束半径の確認が要る(G-2′-e)。

**(b) 面積(CV-9 注意点)**。三角形 $=\pi(1-3/9)=\frac{2\pi}3$、**凧形(=三角形 2 枚)$=\frac{4\pi}3$**、**FD$(\Gamma')=9\times\frac{4\pi}3=12\pi$**。Gauss–Bonnet $2\pi(2g-2)=12\pi$ と**一致**(独立検算)。
⚠ **PILOT-1 の `[G3-e] area(FD)=9×π/42=3π/14` は 2 倍だけ小さい**(正しくは $3\pi/7$)。PILOT-1 では実害なし。**本 spec では 2 枚換算を明示的に凍結する**。

**(c) ★ 費用模型(本番最大のリスク)【v1.1 で入力を凍結・E-4/M-7】**

> ### 凍結入力(以後変更しない)
> ```
> rho_PILOT1        := 0.56          <- 唯一の入力。v1 の 0.55 併用は誤り(除去)
> FDarea_PILOT1     := 3*pi/7  = 1.346397
> FDarea_PILOT2     := 12*pi   = 37.699112
> FDarea_A1(Gamma3) := 4*pi    = 12.566371
> N(D, rho)         := ln(10^-D)/ln(rho) = 2.302585*D / (-ln rho)
> disk_area(r)      := 4*pi*r^2/(1-r^2)
> extrapolation     := 「外接円板面積 / FD 面積」比が PILOT-1 と同じと仮定
> ```
> **比 = disk_area(0.56)/1.346397 = 5.741279/1.346397 = 4.26418**(機械計算)。

- **厳密下限**(FD がどんな形でも越えられない): $\mathrm{disk\_area}(r)\ge12\pi$ より $r^2\ge3/4$ ⟹ $\boxed{\rho\ge\sqrt3/2=0.86603}$。A-1 側は $\boxed{\rho\ge1/\sqrt2=0.70711}$。
- **外挿(凍結入力から)**: $\rho_{\rm PILOT2}\approx\mathbf{0.96307}$、$\rho_{\rm A\text{-}1}\approx\mathbf{0.90002}$。
- **打切り次数の表**(機械計算):

  | $\rho$ | $N(15)$ | $N(20)$ | $N(30)$ |
  |---|---|---|---|
  | 0.90(A-1 点推定) | 328 | **437** | 656 |
  | 0.93 | 476 | 635 | 952 |
  | 0.95 | 673 | 898 | 1347 |
  | 0.96 | 846 | 1128 | 1692 |
  | **0.96307(本番点推定)** | **918** | **1224** | **1836** |
  | 0.97 | 1134 | 1512 | 2268 |
  | 0.98 | 1710 | 2279 | 3419 |

- 行列は $(1.3N)\times N$ の `Complex{BigFloat}`。$N=1224$ で約 190 MB(256 bit)、MGS は $O(MN^2)=1.3N^3\approx2.4\times10^9$ BigFloat 演算 ⟹ **8GB には載るが単発 10 分を大きく超える公算**。
- **[G-3′-ρ](便1 の出口)**: $\rho$ を実測(400 点無作為 + 凧形コピーの頂点 + 実使用行)し、上式で $N(D=15/20/30)$ と行列サイズ・演算量を**報告**する。判断は司令塔。

> ### ★ A-1 移行トリガー(**v1.1 で点 → 帯へ変更・E-4/M-7**)
> 便1 の実測 $\rho$ から計算した $N(D{=}20)$ について:
>
> | 実測 $N(20)$ | 対応する $\rho$ | 処置 |
> |---|---|---|
> | **$<1000$** | $\rho<0.95499$ | **直接法**(A-1 を実装しない)。便2 へ直行 |
> | **$[1000,\,1400]$** | $0.95499\le\rho\le0.96764$ | **司令塔裁定**(点推定 1224 はここに落ちる。実装コスト U-2 と venue 比較を添えて上申) |
> | **$>1400$** | $\rho>0.96764$ | **A-1 必須**。便2 の前に A-1 を実装する |
>
> ⚠ **点推定 1224 は帯の中央付近** — したがって **本 spec は A-1 の要否を決めない**。決めるのは便1 の実測と司令塔である。

- **加速路 A-1(事前設計)**: §3.5 の自由 $C_3$ を使う。$\Gamma'\lhd\Gamma_3\subseteq N(\Gamma')$、$[\Gamma_3:\Gamma']=3$、**余面積 $4\pi$**。上の凍結入力で $\rho\approx0.90002$ ⟹ $N(20)\approx437$、**$N$ が約 2.8 倍・MGS 演算量が約 21.9 倍小さくなる**(機械計算)。
  $S_2(\Gamma')=\bigoplus_{j=0,1,2}S_2(\Gamma_3,\chi^j)$、次元は Chevalley–Weil より $(2,1,1)$。**乗数系はスカラー**なので VW の関係式行列は自己同型因子に定数を 1 個掛けるだけで済む。
  $\Gamma_3$ の生成には $\Delta(3,3,9)\supset\Delta(9,9,9)$(指数 3)の行列と、**§3.5(1) の $g$**(弾性生成子法で得た唯一解)を使ったコセット追跡が要る(新規実装 = 中規模)。⚠ **v1 は §3.5 の誤った共役子を挙げていた** — A-1 の実装では $x^g=y,y^g=z,z^g=x$ の解を使うこと。
  **VW 前提の確認(導出済)**: $\Gamma_3\cap\Delta(9,9,9)=\Gamma'$($N_\Delta(\Gamma')/\Gamma'\cong N_G(H)/H=1$、$H$ = 位数 56 の Borel は自己正規化的)ゆえ $\Gamma_3\cap\langle\delta_a\rangle=1$ ⟹ **展開点 $p=z_a$ は $\Gamma_3$ でも正則**。
  **A-1 のゲート**: 3 つの固有空間の次元が $(2,1,1)$、直和が直接計算した $S_2(\Gamma')$(低精度版)と一致。
- **venue**: 単発 10 分超が確定したら「最速経路」規律に従い GHA venue と比較する(裁定 = 司令塔)。ローカル背景実行は 10–12 分で無警告 kill される実測があるので **長時間計算は checkpoint+resume 必須**。

### 4.2 L5′ — $S_2(\Gamma')$ 基底(次元 4)

**軌道体符号(導出・再検算済)**: 全巡回長が 9 ⟹ **楕円点なし = $\Gamma'$ は捻れ自由**、$X$ は種数 4 の滑らかな曲線(機械: `GAMMA_TORSION_FREE true`)。
**次元(自分で再導出)**: $S_k(\Gamma')=H^0(X,\lfloor\frac k2K\rfloor)$、
$$\dim S_2=g=4,\qquad \dim S_k=3(k-1)\quad(k\ \text{偶}\ \ge4).$$
指紋 $(k=2,4,6,8,10,12)\mapsto(4,9,15,21,27,33)$。

> ⚠ **正直な弱点**: この指紋は**単調な等差数列**であり、PILOT-1 の非単調指紋に比べて**判別力が低い**。しかも passport 内の 6 個の dessin は**全部**同じ指紋を出す ⟹ **次元ゲートは「どの member か」を全く判別しない**。
> ### ⚠ 判別の所在(**v1.1 で文言修正・E-11/軽微**)
> **member の判別は [G1′-f](便1 の群論 assert = 3 成分が $G$ 共役)で完結している。** 下の 2 つは判別器ではなく、**無入力の構造確認**(フィットに使っていない構造が独立に立つことの確認)である。「補償」という v1 の語法は誤り。
> - **[G-4′-e] $\Delta$-形式の疎性(無入力の構造確認)**: $\dim M_6(\Delta(9,9,9))=1$。この 1 次元は $S_6(\Gamma')$(15 次元)の中に埋まり、位数 9 の楕円点での展開は $b_n=0$ unless $n\equiv-k/2\equiv6\pmod 9$ ⟹ **1/9 の疎性**。PILOT-1 の part_D(1/3 疎性)の 3 倍強い。
> - **[G-4′-f] 破壊対照 MU-A′/MU-B′**(自己同型指数の符号反転・$\gamma\notin\Gamma'$)を PILOT-1 便4 と同じ形で必ず実施。
>
> **member 判別を目的とする対照は MU-P″/MU-P‴**(§4.6)であり、それは **便6 の [G6′-c]** で効く。

`held-out` 構成は PILOT-1 便4 の**半径集合を分離する構造的防御**をそのまま使う(MU-4 対策)。

### 4.3 L6′ — 標準埋め込み層(**本丸・新規**)

$f_1,\dots,f_4$ = $S_2(\Gamma')$ の echelon 基底($w$ 級数)。標準写像 $X\to\mathbb P^3$, $z\mapsto(f_1:f_2:f_3:f_4)$。
**VW の $(1-w)^k$ 因子は積の中で共通因子になるので、関係式探索は $\sum b_nw^n$ 部分の純粋な級数線形代数**(サンプル点も reduction も不要)。

| 段 | 計算 | 予測(事前登録) |
|---|---|---|
| **L6′-a** | $\mathrm{Sym}^2$: 10 単項式 → $h^0(2K)=12-4+1=9$ | $\dim\ker=\mathbf 1$(**非超楕円**・補題 NONHYP)。$3$ なら超楕円 |
| **L6′-b** | $\mathrm{Sym}^3$: 20 単項式 → $h^0(3K)=18-4+1=15$ | $\dim\ker=\mathbf 5$、かつその中の 4 次元は $Q\cdot H^0(K)$ ⟹ 新しい生成元は cubic 1 本 |
| **L6′-c** | 標準模型 $X=\{Q=0\}\cap\{C=0\}\subset\mathbb P^3$、$\deg=6$ | $Q$ の階数(4 = 滑らかな二次曲面 / 3 = 錐)を記録。**予測なし**(測定量) |
| **L6′-d** | $Q$ の階数から $g^1_3$ の本数(2 本 or 1 本)を記録 | 測定量 |

**超楕円分岐(設計はするが予測は非超楕円)**: 超楕円なら KMSV §5 の recipe($x=g/h$、$y=(dx/dw)/h$、$y^2+u(x)y=v(x)$、$\deg u\le g+1=5$、$\deg v\le2g+2=10$)へ切替える。**その場合は補題 NONHYP が反証されたことになるので、まず補題の誤りを探し、司令塔へ即時上申する**(§6 の停止条件 W3 と併走)。

⚠ **この層は CAL で較正できない**(§5 の較正範囲・M-10)。担保は §4.5 の構造予言と MU-Q′ のみ。

### 4.4 L7′ — $\varphi$ の構成と代数認識【**v1.1 で -d を全面差替・E-7/M-5**】

**因子構造(全分岐・厳密)**: $\sigma_0,\sigma_1,\sigma_\infty$ がすべて 9-巡回 ⟹ 各分岐点の上に**点が 1 つだけ・分岐指数 9**。
$$\operatorname{div}(\varphi)=9P_0-9P_\infty,\qquad \operatorname{div}(\varphi-1)=9P_1-9P_\infty .$$
- **L7′-a**: $P_0=$ $w=0$ の像($=(f_1(0):\cdots:f_4(0))$)。$P_1,P_\infty$ は $z_b,z_c$ の $w$ 座標での級数評価(**$|w(z_b)|\approx0.938$ に注意** — 収束・精度を [G-2′-e] で確認)。
- **L7′-b**: $\varphi=A/B$($A,B\in H^0(3K)$)を、$\Delta$ 側の $\varphi$ 級数(KMSV (4.16))を使った線形系 $\varphi\cdot B-A\equiv0\ (\mathrm{mod}\ w^M)$ で解く。
  **核次元の予測(ゲート)**: 解空間は $\{(\varphi B,B):B\in H^0(3K-9P_\infty)\}$ で、$h^0(3K-9P_\infty)=18-9-4+1=\mathbf 6$($\deg=9>2g-2=6$ ゆえ非特殊)。
  ⚠ **表現の宣言義務**: $H^0(3K)$ を「$f_i$ の 3 次単項式 20 個」で表すと、$\mathrm{Sym}^3$ の関係式 5 本ぶんが $A$ 側・$B$ 側の両方に入り、**観測される核次元は $6+5+5=16$** になる。先に関係式を除して 15 次元の $H^0(3K)$ を作れば **6**。**どちらの表現を使うかを receipt で宣言し、対応する期待値を assert すること。**
- **L7′-c**: 正規化 = echelon 基底(機械出力の pivot を記録)。$\varphi$ の全体スカラーは **$\Delta$ 側($\kappa$ と (4.16))が既に固定している** ⟹ 「$\varphi-1$ が $9P_1$ でちょうど消える」は**押し付けない自由な検査**になる(G-6′-a)。

#### **L7′-d 代数認識(★ v1.1 で全面改訂)**

> ### 検証命題の精密化(**M-5・v1 の誤りの訂正**)
> §3.3 が与えるのは「**$(X,\varphi)$ が $\mathbb Q$ 上定義される**」であって「**$w$ 展開係数が有理**」ではない。両者の間には
> (i) $w\mapsto\lambda w$ のスケール自由度、(ii) $\mathrm{PGL}_4(\mathbb C)$ の基底自由度、が挟まる。
> ⟹ **格の分離**:
> - **係数認識の成功 ⟹ P-FIELD 的中(十分条件)。**
> - **係数認識の失敗 ⟹ P-FIELD 反証ではない**(部分族の外に $\mathbb Q$-模型があり得る)。
> - **反証は基底自由不変量でのみ成立**(補題 RAT の系・[G6′-e])。

**(d1) $\lambda$ を消す — 重み 0 不変量を先に認識する(探索不要)**
echelon 基底を $f_i=\sum_n a_{i,n}w^n$($a_{i,n_i}=1$、$n_i$ = pivot)と書く。$w\mapsto\lambda w$ で再 echelon 化すると
$$a_{i,n}\ \longmapsto\ a_{i,n}\,\lambda^{\,n-n_i}.$$
係数 $a_{i,n}$ に**重み** $\mathrm{wt}(a_{i,n}):=n-n_i$ を付し、**総重み 0 の乗法的単項式**(例 $a_{1,n_1+2}\,a_{1,n_1+1}^{-2}$、$a_{2,n_2+1}/a_{1,n_1+1}$)を系統的に生成する。これらは **$\lambda$ に依らない** ⟹ **探索なしで $\mathbb Q$ 認識(LLL/PSLQ)にかけられる。**

**(d2) $\lambda$ を解く**: (d1) が通ったら、重み $1$ の係数 1 個(例 $a_{1,n_1+1}$)を目標有理値に合わせる $\lambda$ を解き、全係数・$Q,C,\varphi$ を有理化する。

**(d3) 文献既知の正規化 2 方式を両方実装する**(mssv §4.4・**在庫**):
  - 方式 1(級数側)= VW/KMSV: $\lambda$ を「連続 2 係数の比」で定める。
  - 方式 2(Belyi 写像側)= mssv: 級数ではなく $\varphi$ の係数を正規化する。mssv は *"in practice, we find that this normalization requires smaller precision to recognize the Belyi map exactly"* と報告 ⟹ **精度が足りないときの第一手**。
  どちらを使ったかを receipt に記録(U-10)。

**(d4) 数体 fallback**: `3.3.81.1` $=\mathbb Q[x]/(x^3-3x+1)$、$\alpha=2\cos(2\pi/9)$、基底 $[1,\alpha,\alpha^2]$(判別式 81 を機械で確認してから使う)。LLL は PILOT-1 便5 と同じ「最小分母 + ノイズ床は fit 診断から決める(答えから決めない)」規則。分母上界を記録。

**(d5) 反証の成立条件(事前登録・これを満たさない限り「P-FIELD 反証」と書かない)**
  1. 到達精度 $D$ の申告([G4′-d] の安定性測定値)。
  2. (d1) で生成した重み 0 不変量の**一覧**と、各々の LLL 分母上界・残差。
  3. (d3) の 2 方式**両方**で失敗。
  4. (d4) の数体 fallback でも失敗。
  5. **かつ [G6′-e] の基底自由不変量($j(X/S_3)$・Igusa)が $\mathbb Q$ に落ちない**という数値証拠(fit 精度つき)。
  ⟹ **1–4 だけでは「認識未達(UNKNOWN)」であって反証ではない。5 が反証の本体である。**

**$\Delta$ 側の定数(本便で導出・実装は再計算して assert すること)**: KMSV (4.10) で $(a,b,c)=(9,9,9)$:
$$A=\tfrac12(1+\tfrac1a-\tfrac1b-\tfrac1c)=\tfrac49,\quad B=\tfrac12(1+\tfrac1a-\tfrac1b+\tfrac1c)=\tfrac59,\quad C=1+\tfrac1a=\tfrac{10}9 .$$
検算: $C-A-B=\tfrac19=\tfrac1b$ ✓、$B-A=\tfrac19=\tfrac1c$ ✓(PILOT-1 便5 の**訂正済**恒等式。印字 p.34 の $1/c$ は誤植)。
⚠ **$b=c$ ゆえ本番では誤植が見えない** — PILOT-1 の MU-K 型の対照は**そのままでは作れない**。代わりに MU-S′ を必ず走らせる(§4.6)。
$\varphi(w)=\sum_m c_m(w/\kappa)^{9m}$ は $w^9$ で疎(KMSV (4.16))。

### 4.5 G-5 の代替(公開解不在への対処)

| # | 代替 | 内容 | 格 |
|---|---|---|---|
| **G-5′-a** | ★ **CAL(便3)= KMSV Example 5.27 の再現** | $(7,7,7)$・$PSL(2,7)$・種数 3・**公開四次曲線と公開 $\varphi$ あり**・**cycle type 全同**(本番と同じ困難)・**定義体 $\mathbb Q(\sqrt{-7})$**(数体認識層も試験できる)。⚠ **較正範囲は限定的**(§5 の M-10 節) | **これが実質の G-5** |
| **G-5′-b** | **定義体の事前予言 P-FIELD $=\mathbb Q$** | §3.3(証明+在庫文献の降下定理)。判定法は CAL-A/A2/B/C で較正済。**検証は二層**(§4.4 L7′-d): 係数認識 = 十分条件、**基底自由不変量 = 反証器** | 予言(反証可能・**反証器は [G6′-e]**) |
| **G-5′-c** | **構造予言の束**(すべて標準模型の上で機械判定可能) | (1) $\ker\mathrm{Sym}^2=1$(非超楕円)(2) $\ker\mathrm{Sym}^3=5\supset Q\cdot H^0(K)$ (3) $\exists A\in\mathrm{PGL}_4$ 位数 3 で $A^*Q\propto Q,\ A^*C\propto C$ かつ $\{P_0,P_1,P_\infty\}$ を巡回・**固有値重複度 $(2,1,1)$** (4) 位数 2 の $B\in\mathrm{PGL}_4$ も存在し $S_3$ を生成 (5) $X/C_3$ 種数 2(**不分岐**・$F_3=0$)・$X/C_2$ 種数 2($F_\tau=2$)・$X/S_3$ 種数 1 (6) $\operatorname{div}(\varphi)=9P_0-9P_\infty$・$\operatorname{div}(\varphi-1)=9P_1-9P_\infty$ (7) $h^0(3K-9P_\infty)=6$ | 予言(証明つき) |
| **G-5′-d** | **CPŠ 明示行列との突合**(札 1 §1.9) | CPŠ の $PSL(2,8)$ 明示生成行列から**独立第二系統**で三つ組を作り、$S_9$ 同時共役で **member #2** に落ちるかを検査。⚠ **群論レベルの裏取りであって方程式の裏取りではない**。⚠ CPŠ の $D=0$ 退化ケースに注意 | 補助 |
| **G-5′-e** | **G-6′ = 分岐の突合** | $\varphi,\varphi-1,1/\varphi$ の零点因子の重複度多重集合がすべて $\{9\}$、分岐が $\{0,1,\infty\}$ の上のみ | 必須 |
| **G-5′-f** | ★ **$j\bigl(\mathrm{Jac}(X/S_3)\bigr)$ の LMFDB 照合**(**v1.1 で格上げ**) | 補題 RAT の系より $j\in\mathbb Q$ が予言。$j$ を数値計算 → $\mathbb Q$ 認識 → LMFDB で導手を照合。**完全に外部の独立オラクル**。⚠ 文献要請ではなく計算(§8 で要請から降格) | 任意・強い |

### 4.6 破壊対照(**PILOT-1 レパートリー + genus-4 固有の新設**)

| # | 変異 | 期待 | 備考 |
|---|---|---|---|
| MU-A′ | 自己同型指数 $j^k\to j^{-k}$ | 次元予測が壊れる | PILOT-1 便4 から継承 |
| MU-B′ | $\gamma\notin\Gamma'$ を混ぜる($\delta_a$ 倍) | 次元予測が壊れる | 同上 |
| MU-4′ | held-out をフィットに混ぜる | ゲートが**誤って通る**ことの確認 | 半径集合分離で構造的に防止 |
| MU-S′ | $\kappa$ を相対 $10^{-3},10^{-6},10^{-9}$ 摂動 | 残差が**線形**に応答 | **MU-K の代替**($b=c$ ゆえ誤植対照は作れない) |
| **MU-P″(v1.1 で差替)** | **passport の member #4(予備で #5/#6)を $\Gamma'$ に入れる** | **落ちるべきゲート = [G6′-c] の位数 3 部分**: $x^g=y,y^g=z,z^g=x$ が**解を持たない**(§3.5(2))⟹ 幾何側でも位数 3 の $A\in\mathrm{PGL}_4$ が存在しない。次元ゲート [G4′-b] は**通ってしまう**(6 member 同符号) | **本番でどのゲートが member を判別しているかの実証。必須。** ⚠ **#1/#3 を使ってはならない**(v1 の誤り E-2/R-2) |
| **MU-P‴(v1.1 新設)** | **member #1 を $\Gamma'$ に入れる** | **[G6′-c] の位数 3 の存在は通る**が、(a) $g(X/C_3)=0\ne2$ ⟹ **$C_3$ 固有値の自明成分の重複度が $0$**(標的は $2$)(b) **対合が 1 本もない** ⟹ 完全 $S_3$ が立たない (c) $F_3=6\ne0$ | **「位数 3 があるだけでは足りない」の実証。R-2 の教訓を常設対照へ格上げ** |
| **MU-Q′** | $S_2(\Gamma')$ の基底を無作為 $\mathrm{GL}_4$ で取り替える | $Q,C$ の係数は変わるが、**階数・$\ker$ 次元・商の種数・$\mathrm{Aut}$ 構造・$j(X/S_3)$・Igusa 不変量は不変** | **基底自由不変量の検出器**(v1.1 で [G6′-e] と対にする) |
| **MU-H′** | 超楕円判別器を CAL(Ex 5.27・種数 3・非超楕円)に当てる | **超楕円と誤判定しない**ことの確認 | 判別器の較正 |
| **MU-R′(v1.1 新設)** | **Relabel 共役子法で $h_\mu,h_\tau$ を出す旧手続きを走らせる** | **互換型 2 通りで位数 9 が出る**(§3.5(0))⟹ 新手続きとの差が見える | **v1 の誤りが再混入していないことの回帰テスト。必須(1 分で終わる)** |
| MU-1′ | T-a/T-b 入替 | **空虚(vacuous)と事前宣言**: §2.2 より準同型ですらない | PILOT-1 便5 と同じ正直申告 |
| MU-P′ | 標的ラベルの張り替え | **空虚(vacuous)と事前宣言**: §3.2 で inert を証明 | 事後の言い訳にしない |

---

## §5 較正ゲート(層ごと・すべて機械判定)

> **原則**: 各層は次の層に渡す前に自層のゲートを通す。落ちたらその場で停止し、下流を汚さない。

### G-1′ 三つ組とコセット(L1′–L2′)— **本便で先行実施済**
- `[G1′-a]` cycle type $=([9],[9],[9])$ ✔(§2.3)
- `[G1′-b]` 保存 relator $\lambda_3\lambda_2\lambda_1=\mathrm{id}$ ✔(2 実装一致)
- `[G1′-c]` 群位数 504・推移的・原始的・単純 ✔
- `[G1′-d]` GAP↔Julia 往復(置換として一致)— **便1 で実施**
- `[G1′-f]` **標的は member #2**(3 成分が $G$ 共役)を assert ✔ — **これが唯一の member 判別器**(§4.2)
- `[G1′-e]` RH: $2g-2=6$、$g=4$ ✔
- `[G1′-g]` $C_{S_9}(G)=1$ ✔
- **`[G1′-h]`(v1.1 新設)$S_3$ 対称性の群論側**: $x^g=y,y^g=z,z^g=x$ の解が**ちょうど 1 個**、$g^3=1$、ctype $(3,3,3)$;3 つの互換方程式の解が各 1 個、$S^2=1$、ctype $(2,2,2,2,1)$、$\mathrm{Fix}(S)=1$;$\pi(u)\pi(v)\pi(w)=\mathrm{id}$、$F_3=0$、$F_\tau=2$ ✔(§3.5)

### G-2′ 三角群(L1′)
- `[G2′-a]` $\delta_0^9=\delta_1^9=\delta_\infty^9=I$(射影的に)
- `[G2′-b]` $\delta_\infty\delta_1\delta_0=I$(射影的に)
- `[G2′-c]` トレースが $2\cos(\pi/9)$ の理論値と一致。**+ 凧形公式を $(3,7,2)$・$(3,3,9)$・$(2,9,18)$ でも走らせ連続性を確認**(v1.1 追加・E-12)
- `[G2′-d]` **三角形面積 $=2\pi/3$、凧形 $=4\pi/3$**(2 枚換算を明示)
- `[G2′-e]` $|w(z_b)|=(t-1)/(t+1)$ を実測し $\approx0.938$、$t=e^{d}$、$\cosh d\approx15.581$ と一致

### G-3′ FD reduction(L4′)— **最難層につき最も厚く**
- `[G3′-a]` 冪等性 `red(red(z))=red(z)`
- `[G3′-b]` $\gamma\in\Gamma'$ の**厳密**判定(置換語がコセット 1 を固定)。失敗 0 件
- `[G3′-c]` $\Gamma'$ 同変性 `red(γ'z)` と `red(z)` が同じコピー index
- `[G3′-d]` 辺ペアリングの閉性
- `[G3′-e]` **FD 面積 $=12\pi$**、Gauss–Bonnet と一致(**2 系統の独立計算**)
- `[G3′-f]` 停止性(反復上限内)
- **`[G3′-ρ]` $\rho$ の実測 + 費用模型の報告(便1 の出口・§4.1(c) の凍結入力で計算し、A-1 帯のどこに落ちるかを明記)**
- `[G3′-g]` VW (12) の自己同型因子恒等式 $|j(\gamma^{-1},z)|^2\mathrm{Im}(z_{\rm red})=\mathrm{Im}(z)$

### G-4′ 冪級数基底(L5′)
- `[G4′-a]` **held-out 残差**(半径集合分離。必須)
- `[G4′-b]` 次元 $=(4,9,15,21,\ldots)$(⚠ member 判別力ゼロ・§4.2)
- `[G4′-c]` 核次元の rank gap(pivot 帯の空白を報告)
- `[G4′-d]` 打切り $N$ と作業精度を上げたときの低次係数の安定性 ⟹ **到達精度 $D$ を数値で申告**(W3 と L7′-d(d5) の入力)
- **`[G4′-e]` $\Delta$-形式の $w^9$ 疎性**($k=6$・$n\equiv6\bmod9$・比を報告)— **無入力の構造確認**
- `[G4′-f]` MU-A′/MU-B′ で予測が壊れること

### G-5-CAL(便3・**公開解との突合**)【**v1.1 で合否定義・検疫規則・較正範囲を追加**】

**再現対象**: KMSV Example 5.27(印字 pp.49–51)。$\sigma_0=(1\,2\,3\,4\,5\,6\,7)$, $\sigma_1=(1\,6\,2\,5\,7\,3\,4)$, $\sigma_\infty=(1\,5\,3\,6\,2\,4\,7)$、$PSL_2(\mathbb F_7)$、種数 3、$\omega=\frac{-1+\sqrt{-7}}2$。

- `[CAL-a]` 三つ組から $\Gamma$(指数 7)を作り、$\dim S_2=3$、種数 3 を再現
- `[CAL-b]` 標準埋め込み = 平面四次曲線を計算し、**KMSV 印字の四次式と一致**(合否定義は下記)
- `[CAL-c]` 係数が $\mathbb Q(\omega)$ で認識される(数体 LLL の較正)
- `[CAL-d]` 印字の $\varphi(x,y)=\dfrac{p_2(y)x^2+p_1(y)x+p_0(y)}{44(y-\omega)^7}$($x=f/h$, $y=g/h$)の因子構造 $7(1:0:0)-7(0:\omega:1)$ を再現
- `[CAL-e]` MU-H′(超楕円判別器が誤判定しない)
- **落ちたら本番の L6′/L7′ へ進まない**(§6 の W2)

#### ★ 合否定義(**F-4/M-9・事前登録**)

我々の計算は独自の echelon 正規化で行うため、印字値と**係数ごとに一致する保証はない**(U-6)。合否は次で定める:

> **[CAL-PASS] の定義**: $\exists A\in\mathrm{PGL}_3(\mathbb C)$ で、**四次式と $\varphi$ の両方を同時に**印字値へ写すもの、すなわち
> $$A^*F_{\rm printed}\ \propto\ F_{\rm ours},\qquad \varphi_{\rm printed}\circ A\ =\ \varphi_{\rm ours}$$
> が成り立ち、**係数を $\max|\cdot|=1$ に正規化したときの残差がすべて $<\varepsilon$**。
> **$A$ は一意**($\mathrm{Aut}(X,\varphi)=C_{S_7}(G)=1$)ゆえ、収束した $A$ は**その** $A$ である。
> **$\varepsilon$ の事前登録**: $\varepsilon:=10^{-D_{\rm CAL}/2}$($D_{\rm CAL}$ = [G4′-d] が申告する CAL 走行の到達精度)。**ただし $\varepsilon\le10^{-6}$ を PASS の絶対条件**とする($D_{\rm CAL}<12$ なら精度不足として CAL を再走)。
> **$A$ の求め方**: (i) 印字の 3 特別点 $\varphi^{-1}(0)=\{(1:0:0)\}$, $\varphi^{-1}(1)=\{(0:-\omega:1)\}$, $\varphi^{-1}(\infty)=\{(0:\omega:1)\}$ と我々の対応点から種を作る、(ii) 四次式の 15 係数の残差で Newton 追い込み。

#### ★ 独立チェック(印字に依存しない冗長条件・**先に走らせる**)

1. $\varphi^{-1}(0),\varphi^{-1}(1),\varphi^{-1}(\infty)$ が**各 1 点・重複度 7**(全分岐)。
2. 分母が $(y-\omega)^7$ の形(**7 乗の完全べき**)。
3. **単項式支持パターン**: 印字の四次式は 15 単項式中 **8 個**のみ非零($f^3h,\ f^2g^2,\ f^2h^2,\ fg^2h,\ fh^3,\ g^4,\ g^2h^2,\ h^4$)。特徴: **$g$ の次数がすべて偶数**、かつ **$f^4$ の係数が 0**(= $(1:0:0)$ が曲線上にある ⟺ $\varphi^{-1}(0)$ がそこ)。我々の $A$ 変換後の式も同じ支持を持つべき。
4. $p_2$ は $y$ の 4 次で**定数項なし**、$p_1$ は 6 次で **$y^5$ 項と定数項なし**、$p_0$ は 7 次で**全項あり**。

#### ★ 印字値検疫規則(**F-4/M-9・独断禁止**)

> 印字は "valid to the precision computed" と KMSV 自身が断っており、**転記欠落・誤植の可能性がある**(実際 $p_1$ の $y^5$ 項欠落は疑わしい)。次の手順を**事前登録**する:
>
> 1. **不一致が 1 係数のみ**で、他がすべて $<\varepsilon$ で一致 ⟹ **即 FAIL としない**。
> 2. 上の**冗長条件 1–4 をすべて走らせる**。
> 3. 不一致係数を**我々の値に置換**して、(a) 曲線が滑らか (b) $\varphi$ が Belyi(分岐が $\{0,1,\infty\}$ の上のみ)(c) 因子構造が $7P_0-7P_\infty$、を再検査。
> 4. **2 と 3 がすべて通ったら「誤植疑い」と判定 — ただしそこで止める。**
>    **⟹ 司令塔へ即時裁定伺い**(`ops/express/` に 1 ファイル。我々の値・印字値・冗長条件の結果・置換後の検査結果を添付)。
>    **独断で FAIL 宣告することも、握り潰して PASS にすることも、どちらも禁止。**
> 5. **2 係数以上の不一致**、または**冗長条件のどれかが落ちる** ⟹ **CAL FAIL**(W2 発火・停止)。

#### ★ 較正範囲の明示(**F-5/M-10・正直に書く**)

| CAL が**較正する**もの | CAL が**較正しない**もの |
|---|---|
| L1′–L4′(別パラメータ $(7,7,7)$ での双曲層の再走)/ L5′($S_2$ 基底・held-out・次元)/ L7′(因子指定・線形系・**数体 LLL**)/ 超楕円判別器の**陰性側**(MU-H′)/ 規約層(relator・合成順) | **genus-4 固有の L6′ 全体**: $\mathbb P^3$ 内の完全交叉 $Q\cap C$・$\ker\mathrm{Sym}^2=1$・$\ker\mathrm{Sym}^3=5$・$Q$ の階数・$g^1_3$ の本数。**種数 3 の標準模型は $\mathbb P^2$ の単一四次式**であり、構造が違う |

> **⚠ 代替材料の不在(独立確認済)**: BelyiDB 全 **2042 件**を自分で走査した結果、
> ```
> 種数別エントリ数        g0:993  g1:732  g2:269  g3:42  g4:6
> うち Belyi 写像/base field 計算済   g0:837  g1:205  g2:15  g3:0  g4:0
> ```
> ⟹ **genus≥3 の計算済エントリは 0 件**(falsifier の同旨の報告と一致)。**公開解による L6′ の較正は不可能である。**
> ⟹ **L6′ は未較正層**と申告する。担保は §4.5 G-5′-c の構造予言(証明つき)と MU-Q′(基底不変性)と [G6′-e](基底自由不変量)のみ。**この層で落ちたときは W3 で止める**(§6)。

### G-6′ 検証(L8′)【**v1.1 で c/d の実装指示を差替・e を新設**】

- `[G6′-a]` $\varphi$ の零因子の重複度多重集合 $=\{9\}$、$\varphi-1$ も $\{9\}$、極も $\{9\}$
- `[G6′-b]` 分岐が $\{0,1,\infty\}$ の上のみ
- **`[G6′-c]` $S_3$ 対称性(実装指示・全面差替)**:
  1. **群論側**(便1 の [G1′-h] を再 assert): $g$ を $x^g=y,\ y^g=z,\ z^g=x$ の**唯一解**として $S_9$ 走査で解く。$g^3=1$・ctype $(3,3,3)$ を assert。3 つの互換 $S$ も $x^S=y,\ y^S=x$ 型の方程式で解き、$S^2=1$・ctype $(2,2,2,2,1)$・$\mathrm{Fix}(S)=1$ を assert。
     **⚠⚠ Relabel 共役子は使用禁止**(§3.5(0)・互換型 2 通りで位数 9 の誤答を返す)。
  2. $\pi(u)=g^{-1},\ \pi(v)=g\,x^{-1},\ \pi(w)=x$ を作り、$\pi(u)^3=\pi(v)^3=\mathrm{id}$、$\pi(w)^9=\mathrm{id}$、$\pi(u)\pi(v)\pi(w)=\mathrm{id}$、$\langle\pi(u),\pi(v)\rangle$ の位数が $|G|$ の倍数、$F_3=\#\mathrm{Fix}(\pi(u))+\#\mathrm{Fix}(\pi(v))=0$ を assert。
  3. **幾何側**: 標準模型 $X=\{Q=0\}\cap\{C=0\}\subset\mathbb P^3$ の上で位数 3 の $A\in\mathrm{PGL}_4$ を求める。**共役子から作るのではなく、$H^0(X,\Omega)=S_2(\Gamma')$ 上の $h_\mu$ の引き戻しを級数から直接読む**: $f_i\circ h_\mu$ を $w$ 級数で計算($h_\mu$ は $\Gamma_3$-コセットの取り替えとして L4′ の FD reduction 層で実装 — U-11)、echelon 基底で展開して $4\times4$ 行列 $A$ を得る。assert: $A^3=$ スカラー・**固有値重複度 $(2,1,1)$**・$A^*Q\propto Q$・$A^*C\propto C$・$\{P_0,P_1,P_\infty\}$ を巡回。
  4. 位数 2 の $B$ も同様。$\langle A,B\rangle\cong S_3$ を assert。
  - **⚠ 誤報防止の切り分け**: 3 で $A$ が見つからないときは、**まず 1/2 の群論 assert が通っているかを見る**。群論側が通って幾何側が落ちたら、**標的 member の取り違えではなく L5′/L6′ の数値**を疑う。
- **`[G6′-d]` 商の種数(実装指示差替)**: 群論側の $F_3=0,\ F_\tau=2$(§3.5(1) の公式)と、標準模型上の実測($A$ の $\mathbb P^3$ 内固定部分と $X$ の交わり・$B$ も同様)が**一致**すること。予測 $g(X/C_3)=2$(**不分岐**)、$g(X/C_2)=2$、$g(X/S_3)=1$。
- **`[G6′-e]`(新設)基底自由不変量の有理性 — P-FIELD の反証器**:
  - $j\bigl(\mathrm{Jac}(X/S_3)\bigr)\in\mathbb Q$、
  - $X/C_3$ と $X/C_2$ の **Igusa 絶対不変量** $\in\mathbb Q$(いずれも種数 2)。
  - **MU-Q′ と対で走らせる**(無作為 $\mathrm{GL}_4$ 基底変換の下でこれらが不変であることを実測)。
  - ⚠ **P-FIELD の反証はここで初めて成立する**(§4.4 L7′-d(d5))。
- `[G6′-f]` MU-P″・MU-P‴・MU-Q′・MU-R′ の結果

---

## §6 S4 — 便割りと撤退条件(**事前登録**)【**v1.1 で W1/W3 を改訂**】

| 便 | 内容 | **出口(1 行)** |
|---|---|---|
| **便 1** | §1 の規約凍結 + L1′–L4′(双曲層)+ $\rho$ 実測 + [G1′-h] | **G-3′ 全項 PASS かつ [G3′-ρ] の費用模型が A-1 帯のどこに落ちるかを報告している** |
| **便 2** | L5′($S_2(\Gamma')$ 基底 $\dim4$・次元走査・$\Delta$ 側 $A,B,C,\kappa$) | **G-4′-a/c/d/e PASS(held-out 残差が $N$ とともに単調減少)+ 到達精度 $D$ の申告** |
| **便 3** | **CAL: KMSV Example 5.27(種数 3)の L5–L7 を通し公開解を再現** | **[CAL-b] と [CAL-c] が §5 の合否定義で PASS** |
| **便 4** | L6′(本番の標準埋め込み・超楕円判別・$Q\cap C$) | **$\ker\mathrm{Sym}^2$ が W3 の閾値を満たす rank gap つきで $1$(または $3$)と決まる** |
| **便 5** | L7′($\varphi$ の因子構成・fit・**係数認識**)+ G-6′-a/b | **係数認識の成否(十分条件側)の報告。$\mathbb Q$ で成功なら P-FIELD 的中確定** |
| **便 6** | G-5′-c/d/e/f の構造ゲート・**[G6′-c/d/e]**・破壊対照一式・cert | **G-6′-c/d PASS、[G6′-e] で P-FIELD の最終判定、破壊対照が判別力を示す** |
| (予備) | 精度/Newton 追い込み・A-1 加速路の実装 | 司令塔裁定で発動 |

> ⚠ **v1.1 での変更**: v1 は便5 の出口を「P-FIELD の判定」としていたが、**M-5 により係数認識だけでは反証できない** ⟹ **P-FIELD の最終判定(特に反証)は便6 の [G6′-e] まで持ち越す**。便5 で $\mathbb Q$ 認識に成功すれば、その時点で**的中は確定**する(十分条件)。

**撤退条件(事前登録・司令塔裁定で発動)**

- **W1(便1・v1.1 で全面改訂)**: **実時間ベース**。
  > 便1 の [G3′-ρ] 実測から見積った **便2 の L5′ 単発計算(行列構築 + MGS)が、checkpoint 分割込みで 1 セッション実働 $X$ 時間を超える見込み**であれば、**その場で停止して司令塔へ上申**し、**venue(GHA)移行 / A-1 実装 / 撤退**のいずれかの裁定を受ける。
  >
  > **$X$ の提案値 = 3 時間**(**司令塔が確定する**)。根拠:
  > - ローカル背景実行は **10–12 分で無警告 kill** される実測 ⟹ checkpoint 分割は必須で、3 時間 ≈ **18 チャンク**。1 チャンク 1 turn として、これが 1 セッションの turn 予算で回せる上限に近い。
  > - 点推定 $N=1224$ での MGS は $1.3N^3\approx2.4\times10^9$ BigFloat 演算 ⟹ **概ね 30–60 分**(行列構築を含めるとその 1–2 倍)。**点推定では $X=3$ を超えない** ⟹ W1 は「点推定より 3–6 倍悪かったとき」に発火する条件になっており、**v1 の $\rho>0.98855$(発火しない条件)とは違って実際に判定力を持つ**。
  > - GHA venue は 1 job 6 時間・CPU も速い ⟹ **$X$ を超えたら venue 比較が正しい手**であって撤退ではない。**W1 は「停止して裁定を仰ぐ」条件であり、自動撤退ではない。**
- **W2(便3)**: **CAL(公開解再現)が §5 の合否定義で落ちる** ⟹ **停止**。新層(標準埋め込み・数体認識)が未較正のまま本番に進まない。
  ⚠ 印字値の 1 係数不一致は §5 の**検疫規則**に従い、**司令塔裁定を仰いでから** W2 の発火可否を決める。
- **W3(便4・v1.1 で数値閾値を事前登録)**: **標準埋め込み層で停滞**。
  > $\mathrm{Sym}^2$(10 単項式)・$\mathrm{Sym}^3$(20 単項式)の係数行列の特異値を $\sigma_1\ge\cdots$ と書き、**$\sigma_1=1$ に正規化**する。予測される核次元 $\kappa$($\mathrm{Sym}^2$ で 1、$\mathrm{Sym}^3$ で 5)に対し $k:=(\text{単項式数})-\kappa$(すなわち $9$ と $15$)とおく。$D$ = [G4′-d] が申告する到達精度(十進桁)。事前登録閾値:
  >
  > | # | 閾値 | 意味 |
  > |---|---|---|
  > | **W3-θ1** | $\sigma_k/\sigma_{k+1}\ \ge\ 10^{D/2}$ **かつ** $\ge10^{6}$(絶対下限) | rank gap が明瞭 |
  > | **W3-θ2** | $\sigma_{k+1}\ \le\ 10^{-D/2}$($\sigma_1=1$ 正規化) | 核側がノイズ床に落ちている |
  > | **W3-θ3** | $\sigma_1/\sigma_k\ \le\ 10^{D/4}$ | 生き残り側が退化していない(条件数の上限) |
  > | **W3-θ4** | $\sigma_j/\sigma_{j+1}\ge10^{D/4}$ を満たす $j$ が**ちょうど 1 つ**($=k$) | gap の位置が一意(「帯が空でない」の機械判定) |
  >
  > **いずれかを満たさない ⟹ W3 発火 = 停止して報告。** $D<12$ のときは閾値評価をせず**精度不足として便2 へ戻る**。
  > また $\ker\mathrm{Sym}^2$ が(閾値を満たしたうえで)**3** と出た場合は補題 NONHYP の反証 ⟹ **停止して即時上申**(§4.3)。
- **W4(便6 終了時)**: L7′ の代数認識が未達 ⟹ **完結**させ、数値解(高精度)+ 構造ゲート結果のみを資産とし、認識は **UNKNOWN として保存**(負の結果も一級)。
  ⚠ 「未達」と「反証」を混同しない(§4.4 L7′-d(d5))。
- **全体上限 = 6 便**(+予備 1)。中間停止は各便の出口条件による。

---

## §6.5 ★ 射程境界の宣言と札 1 測定への接続手順スケッチ(**新設・裁定 1798(i)・M-12**)

### 6.5.1 射程外宣言

> ### ⚠⚠ **PILOT-2 はファイバーラベルを生産しない。**
> 札 1 §2.2′ は外部入力として次の 2 つを要求している:
> 1. **明示 Belyi 写像**(9T27・$[[9],[9],[9]]$・種数 4・定義体 $\mathbb Q$)、
> 2. **そのファイバーのモノドロミー整合ラベル**(共役類だけでは不可 — 札 1 §1.3 により $\Psi$ は $PSL(2,8)$ の類関数ではない)。
>
> **PILOT-2 の射程は 1 のみである。2 は射程外。**
> 理由(falsifier M-12 の指摘を受諾): PILOT-2 の出口は $(X,\varphi)$ の**同型類**と因子データであり、ファイバー上の 9 点と $G$ の作用する 9 点集合 $\{1,\dots,9\}$ との**対応**を含まない。§2.4 の一意共役子 $c$ は**置換三つ組同士**を移すものであって、曲線上の点を動かすものではない。
> ⚠ **§3.2 の inert 化はこの測定を壊さない**($\mathrm{Aut}(\varphi)=1$ で $S_3$ は $\{0,1,\infty\}$ を動かすため、ラベルの一意性は保たれる)。**壊さないが、生産もしない。**

### 6.5.2 後続便が受け取るもの / 受け取らないもの

| | 内容 |
|---|---|
| **受け取る(O1)** | $X$ の $\mathbb Q$-模型: $Q,C\in\mathbb Q[X_0,\dots,X_3]$、$X=\{Q=C=0\}\subset\mathbb P^3$(便4/便5) |
| **受け取る(O2)** | $\varphi=A/B$ の明示式と因子 $\operatorname{div}\varphi=9P_0-9P_\infty$、$\operatorname{div}(\varphi-1)=9P_1-9P_\infty$、$P_0,P_1,P_\infty$ の座標(便5) |
| **受け取る(O3)** | $S_3\subset\mathrm{Aut}(X)$ の $\mathrm{PGL}_4$ 実現 $A,B$ と商曲線(便6)。**補題 RAT により $\mathbb Q$ 有理** |
| **受け取る(O4)** | 群論側の凍結物: 標的三つ組 $(x,y,z)$ = member #2、**一意共役子 $c=(2,8,6,7,4,9,3)$**、$g,S$(§3.5) |
| **受け取らない** | **ファイバーのモノドロミー整合ラベル**、および $\pi_1$ の**標準生成ループの固定**(marking) |

### 6.5.3 一意共役子と $(X,\varphi)$ の間に**何が要るか**(欠けている一歩)

$c$ は「置換三つ組 A ↔ 置換三つ組 B」の橋であり、$(X,\varphi)$ は「幾何」である。両者を繋ぐには次が要る:

| 段 | 要るもの | 誰の仕事 | 難易度の所見 |
|---|---|---|---|
| **A** | **基点と fibre 多項式**: $t_0\in\mathbb P^1(\mathbb Q)\setminus\{0,1,\infty\}$ を選び、$\varphi^{-1}(t_0)$ の 9 点を定義する 9 次多項式 $f_{t_0}(T)\in\mathbb Q[T]$ を消去(resultant / Gröbner)で作る | 後続便 | $(X,\varphi)$ があれば機械的。**$\mathbb Q$ 定義体が効く**(係数が有理) |
| **B** | **marking**: $\pi_1(\mathbb P^1\setminus\{0,1,\infty\},t_0)$ の標準生成ループ $(\gamma_0,\gamma_1)$ の**ホモトピー類を固定**する | 後続便 | **$(X,\varphi)$ には含まれない追加データ**。実軸上の $t_0\in(0,1)$ + 標準 Hurwitz ループで自然に固定できる |
| **C** | **ラベル**: 解析接続で $(\gamma_0,\gamma_1)$ に沿う 9 根の置換を計算し、それが $(x,y)$(= member #2)**に一致する**ようにラベル $L:\{f_{t_0}\text{ の根}\}\to\{1,\dots,9\}$ を選ぶ | 後続便 | **B を固定すれば $L$ は一意**($C_{S_9}(G)=1$)。数値的には L4′ の FD reduction 層が使える |
| **D** | **census 座標へ移送**: $L$ の後に $c$ を掛けて $(\bar X,\bar Y)$ 座標にする | 後続便 | **$c$ は本便で凍結済・一意**。ここは無コスト |
| **E** | **素点の固定**: 埋め込み $\overline{\mathbb Q}\hookrightarrow\overline{\mathbb Q}_p$(= $\mathfrak p\mid p$ の選択)を**1 つ固定し、4 成分すべてで共有**する | 後続便 | **これが札 1 §2.1 のフィールド 5**(「4 成分が同一 $\sigma$ のものである証明」)の正体。$\mathrm{Frob}_{\mathfrak p}$ を**置換として**得るには $f_{t_0}$ を $\mathbb Q_p^{\rm unr}$ 上で分解し $p$ 乗写像の誘導置換を読む |
| **F** | **U-7 の決着**: census の $(\bar X,\bar Y)$ が本当に $\pi_1$ の標準生成対の像か | 後続便 | **PILOT-2 は判定しない**(§3.1)。**後続便の最初の関門。ここが落ちると B–E がすべて別対象を測ることになる** |

> ### ⟹ 一行要約
> **PILOT-2 が渡すのは「幾何の対象」、札 1 が要るのは「幾何の対象 + marking + 素点の固定 + U-7 の決着」。marking と素点は追加データであり、U-7 は未決の解釈問題である。**

### 6.5.4 後続便への手土産 — **安価で検証可能な予言 2 つ**

接続作業の**最初のチェック**として使える(いずれも $f_{t_0}$ を作った直後に判定できる):

- **予言 CONN-1**: $\mathrm{Gal}(f_{t_0}/\mathbb Q)=\widehat G=P\Gamma L(2,8)$(**位数 1512**)。
  根拠: 幾何モノドロミーが $G=PSL(2,8)$ で $(X,\varphi)$ が $\mathbb Q$ 上定義される ⟹ $G\lhd\widehat G\subseteq N_{S_9}(G)=P\Gamma L(2,8)$。$\widehat G/G\cong\mathrm{Gal}(k_L/\mathbb Q)$($k_L$ = Galois 閉包の定数体)。
- **予言 CONN-2**: その定数体は $k_L=\mathbb Q(\zeta_9)^+=$ **3.3.81.1**(次数 3)。
  根拠: §3.3 の「付随」— **$G$-被覆のモジュライ体は $\mathbb Q(\zeta_9)^+$** のままである。⟹ $\widehat G/G\cong C_3$ ⟹ $\widehat G=P\Gamma L(2,8)$。
  **⟹ CONN-1/CONN-2 が当たれば、§3.3 の「単なる被覆は $\mathbb Q$・$G$-被覆は $\mathbb Q(\zeta_9)^+$」という二重の結論が、独立な算術計算で裏取りされる。** 外れたら §3.3 を疑う。
- ⚠ **格**: 両者とも **予言(candidate)**。標準的な議論から出るが、本 spec では証明を書いていない(定数体と $G$-被覆モジュライ体の一致は一般には注意が要る)。**後続便の宿題として登録**。

---

## §7 S5 — 規律

1. **値の手写し禁止**。cert の全数値は機械生成(`machine_output_only: true`)。本 spec の §2/§3 の数値も、生成器(§9)の出力からの転記であり、パスと sha16 を併記した。
2. **cert 書式** `pilot2-benN/v1`(PILOT-1 の cert 構造を踏襲: FINAL_VERDICT / part_* / not_reached / generated_by / grade)。`not_reached` を必ず書く。
3. **8GB RAM**。GAP は `gap.ps1`(`-o 2g`)経由。Julia の大行列は §4.1(c) の見積を超えないこと。
4. **単発実行は数分以内**を目標。10 分超が見込まれたら venue 比較(GHA)を司令塔に上申。**背景実行は 10–12 分で無警告 kill される実測がある** ⟹ checkpoint+resume driver 必須。
5. **停止の誠実さ**(PILOT-1 便3 水準): 落ちたらその場で止め、下流を汚さない。撤退条件に触れたら**自分で発動を申告**する。
6. **Sol 不介入**(本 pilot は工房内で完結)。
7. **格の語法**: 「検証(verified)」は Lean に予約。本 pilot が出せるのは **candidate** と、二系統一致した箇所の **cross-checked** のみ。**「genuine」「証明した」を有限深度の PASS から言わない。**
8. **事前登録の不変**: §1 の規約・§3 の予言 P-FIELD・§4.3 の $\ker$ 予測・§4.6 の空虚宣言(MU-1′/MU-P′)・**§3.5(2) の 6 member 対称性表**・**§6 の W1/W3 閾値**は**計算開始前に凍結済**。後から変えない。変えるときは訂正表を作る(本 v1.1 が実例)。
9. **(v1.1 追加)判定を独断で下さない場面**: §5 の印字値検疫規則 4 に該当したときは、**必ず司令塔へ裁定伺い**を出す。

---

## §8 UNKNOWN・未決点(一級・申告)

| # | 項目 | 決まる時期 |
|---|---|---|
| **U-1** | **実測 $\rho$**(本番最大の費用要因)。§4.1(c) の点推定 0.96307 は外挿であって測定ではない | 便1 [G3′-ρ] |
| **U-2** | **加速路 A-1 の実装コスト**($\Delta(3,3,9)$ の行列 + $\Gamma_3$ のコセット追跡)。私は見積れない | 便1 の判断時 |
| ~~**U-3**~~ | ~~echelon 基底の係数が本当に代数的か~~ ⟹ **解決(§3.3.2)**: $\Delta(9,9,9)$ は算術的三角群(Takeuchi 85 所収)⟹ Shimura により**代数性は定理裏づけ**。残るのは「どの体か」(§3.3 の降下論法)と「どの正規化か」(U-10) | **解決済** |
| **U-4** | $Q$ の階数(4 = 滑らかな二次曲面 / 3 = 錐)。予測なし | 便4 |
| **U-5** | $\mathrm{Aut}(X)$ が $S_3$ ちょうどか、より大きいか | 便6(標準模型上で探索) |
| **U-6** | CAL(Ex 5.27)で KMSV の echelon 正規化を我々が再現できるか。**ズレる場合は $\mathrm{PGL}_3$ 変換を挟んだ突合に落とす** ⟹ **§5 の合否定義はこれを最初から前提にしている**(v1.1 で解消の道筋を明示) | 便3 |
| **U-7** | アンカー A(census の $(\bar X,\bar Y)$ を $\pi_1$ の標準生成対と読むこと)の当否 | **本 pilot では判定しない**(§3.2 により下流に影響しない)。⚠ **後続便では必須**(§6.5.3 段 F) |
| **U-8** | $P_1,P_\infty$ の $w$ 座標($|w(z_b)|\approx0.938$)での級数評価の精度 | 便5 [G2′-e] |
| **U-9(新)** | $X/S_3$(種数 1)が $\mathbb Q$ 有理点を持つか(= 楕円曲線か)。**$j$ 不変量による反証器はこれに依存しない** | 便6 |
| **U-10(新)** | $\lambda$ 正規化 2 方式(mssv §4.4)のどちらが本番で有効か。mssv は方式 2 の方が必要精度が小さいと報告 | 便5 |
| **U-11(新)** | $h_\mu$ を FD reduction 層でどう実装するか($\Gamma_3$-コセットの取り替え)。A-1 の実装と共通部分がある | 便4–6 |

### 【文献要請】の状態(**v1.1 で更新**)

- ~~**主要請(Takeuchi の 85 三つ組に $(9,9,9)$ 等が含まれるか)**~~ ⟹ **充足・取り下げ**。司令塔経由で `papers/nugent-voight-1510.04637` が降り、§6.1.1 で逐語確認(§3.3.2)。**文献ゲートが設計どおり機能した例として記録する。**
- ~~**副次要請 1**(「$\mathrm{Aut}$ 自明な単なる被覆はモジュライ体上で定義される」の一次出典)~~ ⟹ **取り下げ**。**在庫にあった**(`papers/mssv-1805.07751` §4.1 の Weil + Thm 4.2.5 + Prop 4.3.3)。**私の在庫検査漏れ**(E-3)。
- ~~**副次要請 2**($X/S_3$ の LMFDB 照合)~~ ⟹ **要請ではなく計算に降格**。$j$ が出たら LMFDB を引くだけ(G-5′-f)。**新規の文献要請はゼロ。**

---

## §9 生成器と sha16(機械出力)

```
-- v1 で作成 ---------------------------------------------------------------
scratchpad/pilot2_s1_parse_v1.py            5423  cd835afe65e3321f   .m の機械転記 + Python 側 relator 検査
scratchpad/pilot2_s1_probe_v1.g             7405  bc5a967ab069b37c   S1 初回(census の類計算にバグ・v2 で修正)
scratchpad/pilot2_s1_probe_v2.g            11172  f99d3ca6b0b1ab01   S1/S2 本体(訂正版)
scratchpad/pilot2_s1_probe_v3.g             3820  d597dafdf4581e67   CAL-B(KMSV Ex 5.27)較正
scratchpad/pilot2_s1_triple_v1.g            1565  a4d0332b7385351e   生成物(標的の三つ組・passport)
scratchpad/pilot2_s1_triple_cal0_v1.g        653  cd74a3d1a4595483   生成物(旧 CAL-A の三つ組)
scratchpad/pilot2_s1_parse_out.json         4370  0ae698f62dcb9c7c   出力
scratchpad/pilot2_s1_parse_cal0_out.json    1822  8f8fe720f65a4165   出力
scratchpad/pilot2_s1_probe_v2_out.txt       6498  ec48a10415a9ed3d   出力(§2/§3 の全数値の出所)
scratchpad/pilot2_s1_probe_v3_out.txt        935  f3faa1c72c169dba   出力(§3.4 CAL-B の出所)
-- v1.1 で新規作成(自前・R-1 差替の独立検算)-------------------------------
scratchpad/pilot2_r1_elastic_v1.py          5598  0222b5adc526a9fc   弾性生成子法の独立実装(§3.5・GAP 非依存)
scratchpad/pilot2_r1_elastic_v1_out.txt     2329  d64701ef43b4bbc2   出力(6 member 対称性表 + Relabel 反例)
scratchpad/pilot2_cal_a_new_v1.py           1699  0a5fa49a8b27aa5d   CAL-A(新)の手検算(§3.4・5T1 の 12→3 と因子 4)
scratchpad/pilot2_cal_a_new_v1_out.txt       531  3c2422a5f90a55c2   出力
scratchpad/pilot2_nugent_voight_p1_40.txt  55270  1ec7d50b6798513a   Nugent-Voight pp.1-40 抽出(§3.3.2 の逐語の出所)
-- falsifier 成果物(受領・再利用可)---------------------------------------
scratchpad/fal_p2_preflight_report_v1.md    9147  7d17d7d52b1d6f71   前哨報告(v1.1 の入力・全項読了)
scratchpad/fal_p2_group_v1.py                     ff0a2beeeefe8eed   (出力 5e9e10b81d2e8a73)
scratchpad/fal_p2_aut_v1.py                       e02591b8f8a2ec78   (出力 07f8a9d9bb5a61d0)※ §3.5(2) を独立再現
scratchpad/fal_p2_calC_v2.py                      7ae2caaceda90643   (出力 a87887a30d8ef045)※ CAL-C 151 件
scratchpad/fal_p2_calC_v1.py                      9559afa8170c2855   ⚠ 破棄(体次数帳簿バグ)
scratchpad/fal_p2_dbscan_v1.py                    14fbf7f6c15a6a17   (出力 2c1f06a9e73794dd)
scratchpad/fal_p2_cost_v1.py                      42f9fef32808ab4d   (出力 3ba03fb39e15134d)
scratchpad/fal_kmsv_p45_56.txt                    091dea0af705e9e4   KMSV pp.45-56 抽出
-- 一次資料 ---------------------------------------------------------------
scratchpad/BelyiDB_repo/belyi_db/9/9T27-[9,9,9]-9-9-9-g4.m        4299  26bc39a21b1936b5
scratchpad/BelyiDB_repo/belyi_db/9/9T27-[7,2,3]-711-22221-333-g0.m      69a2118d5b792b65
papers/kmsv-1311.2081-numerical-belyi-maps.pdf                          4b253e737b38b724
papers/mssv-1805.07751-belyi-map-database.pdf                  285841  0b82da494c561b30   (v1.1 §3.3 の降下段)
papers/nugent-voight-1510.04637-...-triangle-groups.pdf        556257  0668a69b5755040a   (v1.1 §3.3.2 の U-3 解決)
-- 凍結写し ---------------------------------------------------------------
scratchpad/_frozen_pilot2_spec_v1_d36f60d44561194f.md          52753  d36f60d44561194f   本 spec v1(改版前)
```
実行環境: GAP 4.16.0(`gap.ps1` 経由・`-o 2g`)/ Python 3.13。**本便の計算はすべて厳密整数演算**(§4.1(c) の費用模型のみ浮動小数・機械計算)。

---

## §10 訂正した過去の主張(同ターン規律 (R-1))

### v1 で訂正したもの

| # | 出所 | 旧 | 新 |
|---|---|---|---|
| **C-1** | 札 1 §1.8 | passport の類は「$N_{S_9}$ 共役で 9 個・$G$ 共役で 27 個」 | **$S_9$ 共役 6 個・$G$ 共役 18 個**(§2.4・DB の Size=6 と一致) |
| **C-2** | 札 1 §1.8 | **定義体 $=\mathbb Q(\zeta_9)^+$(3.3.81.1)** | **単なる被覆としては $\mathbb Q$**(§3.3)。$\mathbb Q(\zeta_9)^+$ は $G$-被覆側の値 |
| **C-3** | 札 1 §2.4.1 便 0 の宿題 #1「hyperelliptic 判定」 | 未判定 | **非超楕円(補題 NONHYP・証明)** |
| **C-4** | PILOT-1 spec `[G3-e]` | `area(FD)=9×π/42=3π/14` | **$3\pi/7$**(凧形 = 三角形 2 枚)。本番では $12\pi$ |
| **C-5** | PILOT-1 完結索引 §5-1 | 「標識固定の代替設計が第一課題」 | **課題は消滅**(§3.2)。第一課題は **$\rho$(費用)** に移った |

### **v1.1 で訂正したもの(= 私自身の v1 の誤り)**

| # | 出所 | 旧(v1) | 新(v1.1) |
|---|---|---|---|
| **C-6** | 本 spec §3.5 | 「張り替え Relabel の共役子の cycle type を読む」手続きで $h_\mu,h_\tau$ を同定 | **無効な手続き**(互換型 2 通りで位数 9 の誤答)。**弾性生成子法**へ差替。値は不変・導出のみ置換(**E-1/R-1**) |
| **C-7** | 本 spec §4.6 | MU-P″:「別 member を入れれば位数 3 対称性ゲートが落ちる」 | **誤り**。#1/#3 も位数 3 対称性を持つ ⟹ **#4/#5/#6 へ差替**+MU-P‴ 新設(**E-2/R-2**) |
| **C-8** | 本 spec §8 | 副次要請 1 として文献要請を起こした | **在庫にあった**(mssv §4.1/Thm 4.2.5/Prop 4.3.3)。**在庫検査漏れ**(**E-3/M-4**) |
| **C-9** | 本 spec §4.1(c) | $\rho_{\rm PILOT1}$ を 0.56 と 0.55 の両方で使用 | **0.56 に凍結**。トリガーを点($N>1200$)から**帯**へ(**E-4/M-7**) |
| **C-10** | 本 spec §3.4 | CAL-A(PILOT-1 標的)を「両側較正」と称した | **判別力ゼロ**(Size=1 で $\mathbb Q$ が強制)。**5T1-[5,5,5] へ差替**・7T6-[7,7,2] を追加(**E-5/M-2**) |
| **C-11** | 本 spec §3.3 | `PARTITIONS_EQUAL` を「機械が示した鍵の事実」と提示 | **論理的に強制**された等式。格下げし、証明の実質を 4 点に整理(**E-6/M-1**) |
| **C-12** | 本 spec §3.3/§4.4 | P-FIELD の検証 = 「係数が $\mathbb Q$ で認識される」 | **不正確**。$\lambda$/$\mathrm{PGL}_4$ 自由度あり ⟹ **係数認識 = 十分条件のみ・反証は基底自由不変量**(**E-7/M-5**) |
| **C-13** | 本 spec §6 | W1 = $N(D{=}15)>3000$ | **事実上発火しない条件だった**($\rho>0.98855$ 必要)⟹ **実時間条件**へ(**E-8/M-6**) |
| **C-14** | 本 spec 全体 | 札 1 §2.2′ の要求(ファイバーラベル)との関係を未申告 | **射程外宣言 + 接続手順スケッチ**(§6.5)(**E-9/M-12**) |
| **C-15** | 本 spec §2.4 | 「$W=ST^{-1}$」「$\bar Y=S^{-1}\bar XS$」を置換側の式のように書いた | `MatToPermGF8` は左→右規約で**反準同型** ⟹ 記述修正(**E-10**) |
| **C-16** | 本 spec §4.2 | [G-4′-e]/[G-4′-f] を次元ゲートの「補償」と表現 | member を判別しない ⟹ 「**無入力の構造確認**」へ(**E-11**) |

---

**完**(PILOT-2 事前登録 spec **v1.1**)
