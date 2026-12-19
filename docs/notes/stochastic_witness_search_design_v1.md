# 確率的 witness 探索 lane(正側)— 設計

**状態札: 数学者判定・司令塔検分前・Sol 未監査**
判定 = Claude 数学者 / 2026-08-21 / 委嘱 = 司令塔(研究者発案「荒い探索+統計であたりを付ける」の正側実装)
前提文書 = `docs/notes/direct_membership_design_v1.md`(命題 M1/M2、定理 D、梯子 L0–L4)。
入力 = 凍結 `ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json`、157en checkpoint(run 32458556448)。
格: §1–§3 の還元は proof-grade、族・スコア・見立ては candidate。封印非接触。**B4-A / B4-B 非宣言。**

---

## 0. claim boundary(最初に固定する)

> **本 lane が主張しうるのは 1 つだけ**: 「明示的分解が見つかった」= **$\beta\in S+\operatorname{im}D_2$ の証明**(証明書は厳密検証で確定)。
> **見つからないことからは何も結論しない。** 具体的に禁じる 4 つ:
> 1. 「見つからない ⟹ $\beta\notin\operatorname{im}D_2$」— **禁止**(梯子 §定理 D だけがその側を扱う)。
> 2. 「見つからない ⟹ 短い witness は存在しない」— **禁止**(族の被覆率は $10^{-21}$ 級・§6)。
> 3. UNKNOWN を negative と記帳すること — **禁止**。census は「観測」として登録し「主張」にしない(157ed の扱いと同型)。
> 4. B4-A / B4-B のいずれの宣言も **禁止**。
>
> **偽陽性は構造的に不可能**(§3.3): スコア 0 は「残差が実際の relator translate の張る空間に落ちた」ことを意味し、その各列は $\operatorname{im}D_2$ の元だから。⟹ solver-candidate-philosophy の理想形(バグは候補を取り逃すだけ・偽の当たりを生まない)。

---

## 1. ★ 何が探索で、何が探索でないか(設計の起点)

witness の型を正確に書く:
$$\nabla b-\sum_{j=1}^{108}x_j\nabla u_j\;=\;\sum_{k=1}^{11}\sum_{g\in E_4}c_{k,g}\;g\cdot\nabla r_k,\qquad x_j,c_{k,g}\in\mathbf F_3 .$$

- **$x$(108 個)は探索対象ではない。** 翻訳する translate 集合 $G$ を固定すれば $x$ と $c|_G$ は**単なる連立一次方程式**であり、157en の `affine_system`(108 変数)がすでにそれを解いている。山登りを $x$ 上で回すのは**設計の誤り**。
- **真の未知は「どの translate $g$ を入れるか」**。$|E_4|=3.44\times10^{28}$ の中からの選択であり、157en の相関規則(λ-support 駆動)はその 1 つの規則にすぎない。
- ⟹ **本 lane は「賢い column generation」であって「係数の焼きなまし」ではない。** 委嘱の (a) sparse $x$ は、族としてではなく**梯子による厳密な絞り込み**(§3.1)として実装するのが正しい。

### 1.1 ★ 補題 SWS-1(canonical translate 族 — 探索空間の根本的縮小)

$z:=b\prod_j u_j^{-x_j}\in F$($\bar z=1$ in $E_4$)とする。$P_4=F_3\rtimes(F_2\rtimes\mathbf Z)$ の半直積正規形($F_3=\langle a_{14},a_{24},a_{34}\rangle$、$F_2=\langle a_{13},a_{23}\rangle$、$\mathbf Z=\langle a_{12}\rangle$;11 関係子は正確に $a_g^{-1}a_ha_g=W_{g,h}$ 型)へ書き換えると、trail つきで
$$z=\nu(z)\cdot\prod_{m}w_m\,r_{k_m}^{\epsilon_m}\,w_m^{-1}$$
が得られる。$\nabla(wrw^{-1})=\bar w\,\nabla r$($\bar r=1$ in $E_4$)より

$$\boxed{\ \nabla z=\nabla\nu(z)+\sum_m\epsilon_m\,\overline{w_m}\cdot\nabla r_{k_m}\ }$$

> **⟹ この $z$ の還元に必要な translate は、書き換え trail に現れる $\overline{w_m}$ **だけ**である。$|E_4|=10^{28}$ の探索は不要で、語 $z$ から**決定論的に**得られる有限リスト(実務上 $O(|z|^2)$)に落ちる。

**これが本設計の最大の縮小**であり、確率的探索より**先に**実行すべき決定論的手続きである(§5 の Phase 0)。残るのは $\nabla\nu(z)$、すなわち **$\nu(z)\in H$ が $[H,H]H^3$ に入るか**という純粋に群論的な問い(命題 M2)。

【GAP S1】書き換えの停止は半直積の文字順序(base 文字を左へ押す)で保証されるが、$W_{g,h}$ が長さ $\le5$ ゆえ語長は増えうる。$P_4$ は双自動的なので実務上は準二次だが、**最悪計算量の上界は未確立**。予算切れは UNKNOWN として扱う。

---

## 2. サンプリング族(委嘱 item 1)

Phase 0(補題 SWS-1)で残った $\nu(z)$ に対し、$\nu(z)\in[H,H]H^3$ の明示分解を狙う。$H$ の元は「$E_4$ で 1 になる語」として自由に作れる(seed $u_j$・$b$・それらの積・共役)。

| 族 | 定義 | サイズ | 動機・格 |
|---|---|---|---|
| **F0** | 補題 SWS-1 の trail(決定論・非確率的) | $O(\lvert z\rvert^2)$ | **必須の第 0 相。** proof-grade |
| **F6 ★** | **cube 語の交換子**: 凍結 `seed_manifest.cube_words`(**26 本**・2 文字語)から $[\,c_i^{\pm},c_j^{\pm}\,]$ | $\binom{26}{2}\times4=1{,}300$ | **candidate 124 の形そのもの**(§6)。最小・最有力 |
| **F1** | seed 交換子 $[u_i,u_j]$、$i<j$ | $\binom{108}{2}=5{,}778$ | $H$ の最も自然な元 |
| **F1′** | その短共役 $[u_i,u_j]^{w}$、$\lvert w\rvert\le\ell$ | $5{,}778\times12^{\ell}$($\ell{=}3$: $1.0\times10^{7}$) | 共役子は translate に直結 |
| **F2** | seed 立方 $u_j^3$、$(u_iu_j)^3$ | $108+11{,}664$ | $H^3$ 側 |
| **F3** | 目標混じり $[b,u_j]$、$[b,u_j]^w$ | $108\times12^{\ell}$ | $z$ 自身の構造を使う |
| **F4** | **λ-support 誘導**: `lambda_support`(78 行・per_component **[43,9,11,15,0,0]**)を叩く $g$ | 157en の実測規則 | 基準線。**成分 5,6 が恒常ゼロ**は探索制限に使える(下記) |
| **F5** | **ι-対称半空間**: FRZ-I0 通過時のみ。$g$ と $\iota(g)$ を対にし $e_\pm=2(1\pm\iota)$ で分解 | 指数が半分($3^{108}\to2\times3^{54}$ 相当) | 前便の ι 装置が即戦力。**前件付き** |
| **F7** | 短共役子の素朴走査 $g=\bar w$、$\lvert w\rvert\le\ell$ | $12^{\ell}$($\ell{=}5$: $2.5\times10^5$) | 対照群(構造なし)。族の有効性測定用 |

**λ-support の成分 0 の使い方(無料の制限)**: 凍結 receipt は λ の per_component が $[43,9,11,15,0,0]$ — **成分 5($a_{24}$)・6($a_{34}$)で恒常ゼロ**。$\langle\lambda,\,g\nabla r_k\rangle$ に寄与しうるのは $g\nabla r_k$ が成分 1–4 に持つ項だけなので、**成分 5,6 にしか支持を持たない translate は相関ゼロ**。これは探索の**厳密な足切り**であって発見的ではない(ただし λ は基底依存なので世代ごとに再取得する)。

**族の合計被覆**: F0 + F6 + F1 + F2 + F3 + F4 ≲ $10^{7}$ 個の translate 候補。$|E_4|=3.4\times10^{28}$ に対し被覆率 $\sim3\times10^{-22}$。**この数字は §6 の見立てに直結するので、レーン開始時に receipt へ書くこと。**

---

## 3. スコア関数(委嘱 item 2)

### 3.1 quotient-guided lifting — **まず厳密な絞り込み。ここは発見的でない**

> **命題 SWS-2(係数空間の厳密な単調縮小).** $\bar E$ を $E_4$ の商、$A(\bar E)=H_1(\bar H;\mathbf F_3)$、$\bar X(\bar E):=\{\bar x\in\mathbf F_3^{108}: [b]=\sum\bar x_j[u_j]\text{ in }A(\bar E)\}$ とする(空 or アフィン部分空間)。真の解集合 $X_{\rm true}$($=\{x: b\prod u_j^{-x_j}\in[H,H]H^3\}$)は
> $$X_{\rm true}\ \subseteq\ \bigcap_{\bar E\in\text{梯子}}\bar X(\bar E)$$
> を満たす。
> *証明.* $H_1(H;\mathbf F_3)\to A(\bar E)$ が $[b]_H,[u_j]_H$ をそれぞれ $[b],[u_j]$ に送る線型写像だから、$H$ 水準の関係式は像でも成り立つ。∎

- $\mathbf F_3^{108}$ は $3^{108}=1.0\times10^{51}$。**梯子の各段が rank $\rho$ を出すごとに $3^{108-\rho}$ へ落ちる。**
- **$\bar X(\bar E)=\varnothing$ が出たら、その時点で定理 D により非所属が証明され、本 lane は不要になる**(委嘱の想定どおり)。
- **$\dim\bar X=0$(一点)なら $x$ は完全に確定**し、以後の探索は §1.1 の群論部分だけになる。
- ⟹ **L0–L2 の結果を待ってから Phase 1 に入るのが最善**。ただし Phase 0(F0)は $x$ の候補ごとに独立に走るので**待つ必要はない**。

**これが委嘱 item 2 の「quotient-guided lifting が本命」への答**: そのとおりで、しかも**発見的初期値ではなく厳密な包含**として使える。「持ち上げ候補の初期値」ではなく「持ち上げ**先の必要条件**」と書くのが正しい。

### 3.2 部分消去率の正確な定義(2 段スコア)

固定 translate 集合 $G$ に対し残差
$$\rho(x,G):=\Bigl(\nabla b-\sum_j x_j\nabla u_j\Bigr)\ \bmod\ \operatorname{span}_{\mathbf F_3}\{\,g\cdot\nabla r_k:\ g\in G,\ k=1..11\,\}$$
とし、**スコア = 残差の support 数**(canonical(component, E4 blob)座標での非零項数):

| 段 | 実装 | コスト | 用途 |
|---|---|---|---|
| **T-cheap** | 小さい商 $\bar E$(L0/L1)上の $A(\bar E)$ で dense 簡約し weight を取る | µs 級 | 内側ループ(山登りの毎手) |
| **T-exact** | **157en checkpoint の基底 $B$(400,362 列・SHA pin)** に対し疎簡約 | ≈0.2 s(実測コストモデルの定数項 $a=0.2047$) | shortlist 検証 |

- **単調性**: $G\subseteq G'\Rightarrow$ score$(G')\le$ score$(G)$ ✓(部分空間が増えるだけ)。ゆえに「部分消去率」は well-defined。
- **基底依存性の明示**: support 数は基底の取り方に依存する **発見的**な量である。しかし **score $=0$ は基底に依らない**(残差ベクトルが 0)ので、判定の健全性は損なわれない。
- **★ 157en の 312 分は捨てない**: 400,362 列の基底が**そのままスコア関数のオラクル**になる。これが本設計で 157en の唯一の生き残る価値である。

### 3.3 偽陽性が構造的に不可能であること

$B$ の各列は実際の translate $g\cdot\nabla r_k$ ⟹ $\operatorname{span}B\subseteq\operatorname{im}D_2^{\rm full}$。ゆえに **score$(x,G)=0$ は $\beta\in S+\operatorname{im}D_2$ を(その $x$ とともに)確定させる**。sketch と違い近似が一切入らない。⟹ **fail-closed。実装バグは候補を取り逃すだけで、偽の当たりを生まない。**

---

## 4. 移動規則・停止(委嘱 item 3)

```text
状態 = (x ∈ Xbar,  G ⊆ translate 候補プール)
move set:
  M1  x の 1 座標を ±1 変更(ただし Xbar のアフィン部分空間内に留める射影つき)
  M2  G から 1 translate を除き、族から 1 つ引いて入れる(交換)
  M3  G に 1 translate を追加(サイズ上限まで)
  M4  F0 trail の再計算(x が変わると z が変わり trail も変わる ⟹ M1 の後は必須)
規則: 山登り + 焼きなまし(T-cheap スコア)。温度は幾何冷却、再開はランダムリスタート。
乱択: 決定論。 seed = SHA-256( 157en_checkpoint_sha || "koubou159-sws-v1" || family_id || trial_index )
       全ての引きはこの seed から導出し、receipt に (seed, trial_index の範囲) を記録 ⟹ 完全 replay 可能。
停止:
  (S-hit)   T-cheap score = 0 → T-exact で再評価 → 0 なら **候補発見**
            → 厳密検証(§4.1)へ。ここでのみ主張が発生する。
  (S-budget) 予算切れ → UNKNOWN。census を観測として記録し、**主張は行わない**。
  (S-moot)  梯子が separator を出した / Xbar = ∅ → lane 停止(不要になった)。
禁止: T-cheap score = 0 のまま格付けに載せること(必ず T-exact を通す)。
```

### 4.1 厳密検証(当たり 1 発で確定)

1. 発見された $(x,G,c)$ から $\nabla b-\sum x_j\nabla u_j-\sum c_{k,g}g\nabla r_k=0$ を **canonical 座標でバイト水準**に再計算(producer と独立の実装で)。
2. 群水準の裏取り: $b\prod u_j^{-x_j}\cdot\prod(w_mr_{k_m}^{\epsilon_m}w_m^{-1})^{-1}$ が $[H,H]H^3$ の明示積に等しいことを **$P_4$ の語問題**(半直積正規形)で確認。$P_4$ は双自動的なので多項式時間。
3. 2 系統(python 独立照合器 + GAP)で一致 ⟹ **cross-checked**。Lean 化まで **verified とは書かない**。

---

## 5. 実装フェーズ(implementer 直渡し)

```text
lane koubou159-sws-v1
IN   157en checkpoint (SHA pin), 凍結 lexblock artifact (seed_manifest / lambda_support / base_columns),
     梯子 L0-L2 の Xbar (出次第。無くても Phase 0 は走る)

Phase 0  [決定論・確率なし]  補題 SWS-1
  0a  P4 半直積正規形の書き換え器を実装(trail 記録つき)。単体テスト = 11 関係子が 1 に落ちること
  0b  x = 0 および Xbar の代表点について z を作り、trail を計算
  0c  trail の translate を G0 とし T-exact score を測る
  ★ ここで score = 0 なら探索は不要。まずこれをやること。

Phase 1  [F6 ★ 最小・最有力]  cube 語交換子 1,300 本を G0 に足して T-exact
Phase 2  [F1/F2/F3]          seed 交換子・立方・目標混じり(~2 万本)を貪欲追加
Phase 3  [F1′/F7 + 焼きなまし] 短共役つき(~10^7 プール)から seed 決定論サンプリング
Phase 4  [F5]                FRZ-I0 が通っていれば ι 半空間へ(前件未成立なら skip)

OUT  receipt: 族ごとの試行数・T-cheap/T-exact 評価回数・最良 score の推移・
     seed と trial_index 範囲・被覆率(族サイズ / |E4|)・verdict ∈ {WITNESS_FOUND, BUDGET_EXHAUSTED_UNKNOWN, MOOT}
     WITNESS_FOUND 時のみ: x, G, c, 群水準の明示分解、独立照合器の判定
```

**予算の提案**: Phase 0–2 で **2 時間**(T-exact 評価 ≈ 0.2 s × 2 万 = 67 分 + 書き換え)。Phase 3 で **6 時間**。合計 8 時間で打ち切り。梯子 L3 と競合しないよう **L3 の後**か別マシン時間で。

---

## 6. 事前登録票 FRZ-SWS(委嘱 item 4)

| # | 述語 | 予言 | 棄却/成立時の意味 |
|---|---|---|---|
| **SWS-1** | Phase 0(F0 trail のみ)で T-exact score $=0$ | **FALSE**(消えない) | TRUE なら **即決着**・157en 全体が不要だった |
| **SWS-2** | Phase 0 の score が 157en の現行残差より**厳密に小さい** | **TRUE** | FALSE なら書き換え器の実装疑い(trail が既存基底に含まれるはず) |
| **SWS-3** | Phase 1(F6・cube 語交換子 1,300)で score $=0$ | **予言しない** | TRUE = witness 発見(candidate 124 型の再現)・**本命の分岐** |
| **SWS-4** | Phase 2 終了時 score $=0$ | **予言しない** | — |
| **SWS-5** | 構造化族(F6/F1/F2/F3)の平均 score 減少が対照群 F7 より大きい | **TRUE** | FALSE なら「構造化の事前分布は効いていない」= 族設計の棄却(Phase 3 は打ち切り) |
| **SWS-6** | $\bar X(\text{L0})\ne\varnothing$ かつ $\dim\bar X(\text{L0})<108$ | **TRUE** | $\varnothing$ なら定理 D で非所属確定 ⟹ MOOT |

**claim boundary(再掲・票の一部)**: SWS-3/4 が FALSE でも、**「$\beta\notin\operatorname{im}D_2$」も「短い witness は存在しない」も主張しない**。記録するのは「族 X を N 本試して score 最小 s に留まった」という**観測**のみ。

---

## 7. 見立て(委嘱 item 5)— 事前確率の根拠と限界

**根拠(実在する)**: candidate 124 の受理補正は **正確に 1 個の交換子・72 文字・$[y^{-18},x^{-18}]$**($18=H_{\rm ord}$)で、W-FORM 弱形はその形を事前登録して生き残った(`wform_prediction_v1.md` W-P1..P6)。この戦役で実際に立った唯一の明示 witness は**極端に短く、極端に構造的**だった。しかも本件の seed は `seed_manifest` により **2 文字の cube 語 26 本**から作られており、candidate 124 と**同じ世界の対象**である ⟹ F6 の動機は本物。

**限界(3 つ・どれも重い)**:
1. **対象が違う**。candidate 124 は $F_2$/gentle 側の補正語、本件は $H_1(\ker(P_4\to E_4);\mathbf F_3)$ の類。転用は**類推であって定理ではない**。
2. **★ 選択効果**。candidate 124 は「登録宇宙 $27\times5\times1500$・語長有界」の探索で見つかった。**短いものしか見つけられない探索が短いものを見つけた**のであって、短さは対象の性質とは限らない。この戦役でこの誤読は繰り返しやすい。
3. **規模**。$x$ だけで $3^{108}=10^{51}$、translate 側で $10^{28}$。本設計の族は合計 $\lesssim10^7$ ⟹ **被覆率 $\sim3\times10^{-22}$**。構造化がその差を埋める保証はどこにもない。

> **一行**: 「短い明示分解が存在する」の事前確率に**根拠のある数値は与えられない**。私の主観は **5〜15%** だが、**この数字を採否の根拠に使ってはならない**。採否の根拠は非対称性 — **コストは 8 時間、当たれば完全決着(偽陽性ゼロ)、外れても何も主張しない** — であるべきで、それだけで十分に採用に値する。

**梯子との関係**: L0–L2 は**分**で終わる。$\bar X=\varnothing$ が出れば本 lane は MOOT。よって **梯子を先に、本 lane を Phase 0 だけ並走**が最も費用対効果が高い(Phase 0 は確率的要素がなく、当たれば単独で決着する)。

---

## 8. 未証明として明示するもの【GAP】

- **S1**: $P_4$ 正規形書き換えの最悪計算量(§1.1)。実務上は準二次(双自動性)だが上界未確立。
- **S2**: 108 本の seed 自由語が凍結物から一意に取り出せること(`seed_manifest.cube_words` は 26 本の cube 語で、108 seed への展開規則は未確認)。**Phase 0 の前に確定させること** — `direct_membership_design_v1.md` の【G4】と同一の宿題。
- **S3**: F5(ι 半空間)の前件 = FRZ-I0(ι の $E_4$ への降下)。**未確認**。通らなければ F5 は存在しない。
- **S4**: λ-support の成分 5,6 恒常ゼロ(§2 の足切り)が世代を通じて安定か。凍結 receipt 1 点の観測にすぎない。
- **S5**: 「構造化族が対照群より効く」(SWS-5)は本 lane で初めて測る量であり、事前の根拠はない。
