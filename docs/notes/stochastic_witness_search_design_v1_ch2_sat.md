# 追章 — SAT 有界探索(`stochastic_witness_search_design_v1.md` 第三の脚)

**状態札: 数学者判定・司令塔検分前・Sol 未監査** / 2026-08-21 / 委嘱 = 司令塔(研究者指摘)
本文書は `docs/notes/stochastic_witness_search_design_v1.md` の**追記専用の追章**(§0 の claim boundary はそのまま継承)。
在庫 = `atelier_lean\ES7\abstract_sat`(kissat + DRAT + LRAT + mutant matrix・発案札 N-8)。**B4-A / B4-B 非宣言。**

---

## 0. ★ 先に射程を切る — SAT が勝つ場所は 2 つだけ

設計に入る前に、**SAT が線型代数に負ける場所**を明示しておかないと予算を溶かす。

| 問い | 最良の道具 | 理由 |
|---|---|---|
| 商 $\bar E$ 上で witness が存在するか(translate は $\bar E$ 全体) | **線型代数(梯子 S4)** | $\bar E$ は有限。$11\lvert\bar E\rvert$ 列を全部入れて解けば**悉皆・完全**。SAT は同じことを遅くやるだけ |
| $E_4$ 上で translate を**全部**使ってよいなら | **どちらも不可**($10^{28}$) | — |
| **(i) $E_4$ 上で translate を「語彙 $V$・語長 $\le L$」に有界化したとき** | **SAT / peeling** | 有界宇宙は $\lvert V\rvert^L$。線型代数は列数で死ぬ。**本命** |
| **(ii) 解の support を $\le N$ に制限したとき(最疎 witness)** | **SAT / PB** | 最小重み解は NP 困難。Gauss は「ある解」しか出さない |

> **⟹ SAT の値打ちは「梯子が YES と言った先」にある。** 梯子が $\bar E$ で consistent と言っても、それは「$\bar E$ 全体の translate を自由に使ってよければ解ける」という**弱い**主張にすぎない。SAT-BND は「**短く構造的な** translate だけで解けるか」という**強い**問いに、**LRAT 証明つきで**答える。
> **これは山登りが原理的に出せない格である**: 山登りの失敗は何も意味しないが、SAT の UNSAT は「その有界宇宙に解は無い」の**証明**になる。§7 の candidate 124 事前分布を、**失敗した探索ではなく証明で**検定できる唯一の道具。

---

## 1. 決定問題 SAT-BND の定義

**パラメータ**: 商 $\bar E$(= $E_4$ 自身も可)、語彙 $V\subseteq E_4$(有限)、語長上限 $L$、slot 数 $N$、support 上限(任意)。
**プール** $\Pi:=\{\overline{W}: W\in (V\cup V^{-1})^{\le L}\}\subseteq\bar E$(**重複除去後**。$\lvert\Pi\rvert\le\min(\lvert V\rvert^L\cdot 2^L,\ \lvert\bar E\rvert)$)。

> **SAT-BND$(\bar E,V,L,N)$**: 次を満たす $x\in\mathbf F_3^{108}$、$c_{k,g}\in\mathbf F_3$($k=1..11,\ g\in\Pi$)は存在するか?
> $$\nabla b-\sum_{j=1}^{108}x_j\nabla u_j-\sum_{k=1}^{11}\sum_{g\in\Pi}c_{k,g}\;g\cdot\nabla r_k\;=\;0\ \ \text{in }\mathbf F_3[\bar E]^6,
> \qquad \#\{(k,g):c_{k,g}\neq0\}\le N .$$

**出目の非対称(委嘱 (ii))— 厳密に**

| 出目 | 得られるもの | claim boundary |
|---|---|---|
| **SAT** | 具体的な $(x,c)$ ⟹ §4.1 の厳密検証へ | 検証が通れば **$\beta\in S+\operatorname{im}D_2$ の証明**(偽陽性は §3.3 により構造的に不可能) |
| **UNSAT + LRAT** | **有界陰性証明書** | 主張しうるのは**厳密に**「$\bar E$ 上で、語彙 $V$・語長 $\le L$・slot $\le N$ の宇宙に解が無い」だけ。**$\beta\notin\operatorname{im}D_2$ は主張しない。** 「短い witness は存在しない」も主張しない($V,L,N$ の外は未探索) |

> **補題 SAT-1(有界陰性の上昇).** $\bar E$ が $E_4$ の商で $\Pi_{\bar E}=\pi(\Pi_{E_4})$ ならば、**UNSAT at $\bar E$ ⟹ UNSAT at $E_4$**(同じ $V,L,N$ で)。
> *証明.* $E_4$ 上の解に $\pi_*$(定理 D′)を施せば $\bar E$ 上の解になる。対偶。∎
> ⟹ **小さい $\bar E$ で UNSAT が出れば、それは $E_4$ 水準の有界陰性である。** 逆に $\bar E$ が小さいほど制約が緩く SAT になりやすい ⟹ **UNSAT を狙うなら $\bar E$ は大きいほど良い**(トレードオフを §3 の表で数値化)。

---

## 2. 符号化(委嘱 (i))

### 2.1 $\mathbf F_3$ の符号化 — **one-hot を推奨**(2-bit より安い)

| 方式 | 変数 | 排他制約 | 加算 $c=a+b$ | 定数倍 $c=s\cdot a$ |
|---|---|---|---|---|
| **one-hot $(a^0,a^1,a^2)$** | 3 | at-least-one 1 節 + at-most-one 3 節 = **4 節** | $a^i\wedge b^j\to c^{(i+j)\bmod3}$ の **9 節** | **無料**(one-hot の添字を付け替えるだけ) |
| 2-bit $(a_1,a_0)$、$11$ 禁止 | 2 | 1 節 | 12〜16 節(半加算器 + mod3 補正) | 4〜6 節 |

**定数倍が無料**なのが決定的(全ての係数 $(\nabla r_k)_{(i,h)}\in\{1,2\}$ は定数倍として現れる)。⟹ **one-hot 採用。**

### 2.2 消去条件 = 座標ごとの mod-3 総和 = 0

各座標 $(i,h)\in\{1..6\}\times\bar E$ について
$$\underbrace{(\nabla b)_{(i,h)}}_{\text{定数}}-\sum_j x_j(\nabla u_j)_{(i,h)}-\sum_{k,g}c_{k,g}\,(\nabla r_k)_{(i,g^{-1}h)}\;=\;0\pmod 3 .$$
**逐次 mod-3 累算器**で符号化: 項数 $T$ の式に対し補助 one-hot $3(T{-}1)$ 変数、$13(T{-}1)$ 節(加算 9 + 排他 4)。

**重要**: 上式の各項の係数は**定数**($\nabla r_k$ の値は事前計算)。$g$ はプール上を走る**添字であって変数ではない** ⟹ **群乗算回路は一切不要**。これが $\Pi$ を先に列挙する設計の要点(語を変数にすると乗算回路が要り、桁違いに重くなる — §5 の E-B)。

### 2.3 support 上限(cardinality)

各 $(k,g)$ に指示変数 $z_{k,g}:=\neg c^0_{k,g}$ を置き、$\sum z_{k,g}\le N$ を **sequential counter (Sinz)** で符号化: 補助 $\lvert Z\rvert\cdot N$ 変数・$\approx2\lvert Z\rvert N$ 節($\lvert Z\rvert=11\lvert\Pi\rvert$)。**最小 $N$ は二分探索**(UNSAT→N 増、SAT→N 減)。

### 2.4 規模見積り(実数)

$\lvert\Pi\rvert$ をプールサイズ、$s=76$(base column の非零数)とすると
- 係数変数: $3(11\lvert\Pi\rvert+108)$
- 総 incidence(= 全項数)$\approx 76\cdot11\lvert\Pi\rvert = 836\lvert\Pi\rvert$
- 累算器変数 $\approx 3\cdot836\lvert\Pi\rvert$、節 $\approx13\cdot836\lvert\Pi\rvert\approx1.1\times10^4\lvert\Pi\rvert$

| 構成 | $\bar E$ | $\lvert\Pi\rvert$ | bool 変数 | 節 | 見立て |
|---|---|---|---|---|---|
| **S-A1** | $P$ (504) | $\le504$ | $\approx1.3$M | $\approx5.5$M | kissat **分** |
| **S-A0** | $C_3^6$ (729) | $\le729$ | $1.9$M | $8.0$M | 分 |
| **S-A2** | $G_9$ (2,916) | $\le2{,}916$ | $7.4$M | $32$M | 時間 |
| **S-B4** | $E_4$ | $V$=6 生成元, $L$=4 ⟹ $\le20{,}736$ | $53$M | $228$M | **要 peeling 前処理**(§4) |
| **S-B6** | $E_4$ | $V$=cube 交換子 26 本, $L$=3 ⟹ $\le17{,}576$ | $45$M | $193$M | 同上 |

**$L$ 依存**: $\lvert\Pi\rvert\le(2\lvert V\rvert)^L$ で**変数・節はプールサイズに線型**、したがって **$L$ に指数的**。$\lvert V\rvert=6$ なら $L$ を 1 増やすと 12 倍。⟹ **$L$ は 3〜4 が実用上限**(peeling で $\lvert\Pi\rvert$ が大きく落ちれば $L=5,6$ も射程)。

---

## 3. どの $\bar E$ で回すか — UNSAT の価値と費用

| $\bar E$ | UNSAT の出やすさ | 符号化費用 | UNSAT の値打ち |
|---|---|---|---|
| 小($P$, $C_3^6$) | **低**(制約が緩く SAT になりやすい) | 安い | 出れば強い(補題 SAT-1 で $E_4$ へ上がる) |
| 中($G_9$, $\Pi_4[3]$) | 中 | 中〜高 | 同上 |
| $E_4$ 自身 | **高** | 高($\lvert\Pi\rvert$ 律速・peeling 必須) | 最強だが有界宇宙限定は変わらない |

**推奨**: **$\bar E=E_4$ 直で回す(S-B)**。理由 — 補題 SAT-1 により小さい $\bar E$ での UNSAT は $E_4$ の UNSAT を含意するが、**逆に $\bar E$ を小さくすると UNSAT が出なくなる**ので、有界陰性を狙うなら最初から $E_4$ で回すのが正しい。S-A(商)は**較正用**(符号化器のバグ出し・mutant matrix の土台)として先に回す。

---

## 4. ★ peeling — SAT の前に必ず走らせる線型時間の前処理

$E_4$ 水準では座標空間が巨大で、**大多数の座標はただ 1 本の列にしか触れられない**。

> **規則 P(peeling).** 座標 $(i,h)$ に触れる列がちょうど 1 本で、$(\nabla b-\sum x_j\nabla u_j)$ 側の定数がその座標で $0$ なら、その列の係数は **強制的に 0** ⟹ 列を削除。削除で新たな singleton が生じるので反復。
> **停止時の 3 通り**: (α) 全列が消え、かつ目標側の残差が非零 ⟹ **その有界宇宙での UNSAT が SAT 抜きで確定**(しかも人間可読の証明)。(β) 全列が消え残差も零 ⟹ trivial に SAT。(γ) 非自明な **core** が残る ⟹ **その core だけを SAT に渡す**。

- 計算量: incidence 数に線型($O(836\lvert\Pi\rvert)$)。$\lvert\Pi\rvert=2\times10^4$ で $1.7\times10^7$ — **秒**。
- **これが本追章で最も費用対効果が高い部品**。SAT を回す前に必ず走らせ、core サイズを receipt に出すこと。core が空なら SAT は不要。
- **格**: peeling は厳密(発見的ではない)。(α) の結論は **LRAT 相当の証明力を持つ**(単位伝播の連鎖にすぎないので、独立照合器が同じ削除順を再生できる)。

---

## 5. 語を変数にする深い変種 E-B′(**採用しない**・記録のみ)

プールを列挙せず語そのものを変数にする encoding は原理的には可能:
- slot ごとに $\bar E$ 上の one-hot「位置レジスタ」を置き、文字 1 個の作用は**固定置換 = 変数の別名付け(無料)**。
- 残差累算器を語のステップに沿って運ぶことで $\lvert\bar E\rvert^2$ の爆発を回避($N L\cdot6\lvert\bar E\rvert$ の $\mathbf F_3$ 変数)。
- $\lvert\bar E\rvert=504,N=8,L=6,\lvert V\rvert=26$: $\approx1.5\times10^5$ の $\mathbf F_3$ 変数・$\approx1.1\times10^7$ 節。

**却下理由**: この構成が意味を持つのは $\lvert\Pi\rvert\gg\lvert\bar E\rvert$ のとき、すなわち $\bar E$ が小さいときだが、$\bar E$ が小さいと §3 のとおり UNSAT が出ない。**設計として自己矛盾**。⟹ 記録に留め、実装しない。将来 $\lvert V\rvert^L\gg\lvert E_4\rvert$ の領域に入ったときのみ再検討。

---

## 6. 山登り・梯子との分業(委嘱 (iii))

| 脚 | 射程 | 出せる格 | 初期値 |
|---|---|---|---|
| **梯子**(定理 D′) | 商上の**悉皆** | 非所属の**証明**(片側) | — |
| **SAT-BND** | 小 $L$ の**悉皆 + 証明** | witness 現物 / **有界陰性 + LRAT** | quotient-guided $\bar X$ を**単位節として注入** |
| **山登り**(本文 §4) | 大 $L$・巨大プールの**候補発見** | witness 現物のみ(陰性は無主張) | 同上 + SAT が返した部分解 |

**quotient-guided の SAT への注入(委嘱 (iii) の要)**: 命題 SWS-2 の $\bar X(\bar E)$ はアフィン部分空間なので、その定義方程式(**$108-\dim\bar X$ 本の $\mathbf F_3$ 一次式**)を **CNF に硬制約として追加**できる。⟹ 探索空間が $3^{108}\to3^{\dim\bar X}$ に**厳密に**落ちる。これは発見的な初期値ではなく**節の追加**であり、UNSAT の健全性を損なわない(真の解は必ずその中にある)。

**役割分担の原則**: **SAT は $L$ を小さく取って「無いことを証明する」、山登りは $L$ を大きく取って「有ることを見つける」。** 両者は同じ $L$ で競合させない。

---

## 7. 二系統一致の SAT 版(委嘱 (iv))

ES7 の完動パイプラインをそのまま使う。**独立性の切り口は 3 つ**:

```text
lane koubou159-sat-v1
A. 符号化器の二重化(探索器/照合器の分離)
   A1  encoder-A: 凍結 artifact -> CNF   (producer 側)
   A2  encoder-B: 同じ凍結 artifact から独立実装で CNF   (checker 側・別言語推奨)
   A3  CNF の正規化(変数番号の canonical 順)後 SHA256 一致を要求   ← ここが「二系統一致」の本体
B. 求解と証明
   B1  kissat -> DRAT
   B2  drat-trim -> LRAT
   B3  LRAT を **kissat/drat-trim の作者でない** 検証器で独立検査(cake_lpr 等)
       ★ 検証器は checker 側に置く。producer は LRAT を「主張」できない
C. 識別力テスト(mutant matrix・ES7 の 16/16 REJECT の流儀)
   C1  既知 SAT の対照インスタンス(人工 witness を埋め込んだもの)を通し ACCEPT を確認
   C2  符号化に k 個の変異(係数の符号反転・座標のずらし・排他制約の欠落)を入れ、
       全変異が verdict を変えることを確認。変えない変異があれば **その制約は効いていない**
       -> 符号化のバグ検出。全変異が捕まって初めて UNSAT を格付けに載せる
OUT receipt: encoder-A/B の SHA と CNF SHA 一致、kissat/drat-trim/検証器のバージョン、
    DRAT/LRAT のバイト数と SHA、変異行列の結果表、
    (V, L, N, barE) の**明示**、peeling の core サイズ、verdict
```

**格の規約**: LRAT 検証が通っても **verified とは書かない**(Lean 予約)。**「LRAT-certified bounded UNSAT(cross-checked)」**と書く。SAT 側は「候補」であり、§4.1 の厳密検証を通ってはじめて主張になる。

---

## 8. 事前登録票 FRZ-SAT(本文 §6 の FRZ-SWS に追加)

| # | 述語 | 予言 | 意味 |
|---|---|---|---|
| **SAT-P0** | S-A1($\bar E=P$)で対照インスタンスが SAT、変異が全て verdict を変える | **TRUE** | FALSE なら符号化器のバグ。**ここを通るまで本番を回さない** |
| **SAT-P1** | S-B の peeling で core が空になる | **予言しない** | 空 & 残差非零 ⟹ **SAT 抜きで有界陰性確定** |
| **SAT-P2** | S-B4($V$=6 生成元, $L$=4, $N$=8)が **UNSAT** | **予言しない**(真の分岐) | UNSAT ⟹ 「短い生成元語 translate では消えない」が**証明**される |
| **SAT-P3** | S-B6($V$=cube 交換子 26, $L$=3)が **UNSAT** | **予言しない** | UNSAT ⟹ **candidate 124 型の事前分布が有界内で反証される**(§7 の見立ての検定) |
| **SAT-P4** | 最小 support $N^\ast$(SAT のとき二分探索で決定)が $\le8$ | **予言しない** | 小さければ「短い構造的 witness」仮説の直接の裏付け |

**claim boundary(票の一部・再掲)**: UNSAT から言えるのは $(\bar E,V,L,N)$ の**明示された有界宇宙**についてのみ。**$\beta\notin\operatorname{im}D_2$ とも「短い witness は存在しない」とも書かない。** receipt には必ず $(V,L,N,\bar E)$ を verdict と同じ行に印字すること(切り離して引用されるのを防ぐ)。

---

## 9. 実行順(本文 §5 のフェーズに挿入)

```
Phase 0   (本文)  補題 SWS-1 の trail            — 決定論・最優先
Phase S0  (追章)  S-A1 で対照+変異行列          — 符号化器の較正のみ。数学的主張なし
Phase S1  (追章)  S-B の peeling                 — 秒。core 空なら即決着の可能性
Phase S2  (追章)  S-B4 / S-B6 を SAT             — 有界陰性 or witness
Phase 1-3 (本文)  F6 -> F1/F2/F3 -> 焼きなまし   — S2 が UNSAT なら L を上げて山登りへ
```

**予算**: Phase S0 30 分・S1 10 分・S2 は kissat に **4 時間 cap**(超えたら $N$ か $L$ を下げて再投入)。本文の 8 時間予算とは別枠。**梯子 L1/L0/L2 が先**(数分で終わり、separator が出れば全部 MOOT)。

---

## 10. 【GAP】(本文 §8 に追加)

- **S6**: peeling 後の core が実際に小さいか — **未測定**。大きければ S-B は SAT で解けず $L$ を下げる必要がある。
- **S7**: $\lvert\Pi\rvert$ の実測(語の重複除去後)。理論上界 $(2\lvert V\rvert)^L$ は緩く、$E_4$ 内での衝突率は未知。
- **S8**: $\bar E$ を大きくすると UNSAT が出やすくなるという §3 の**単調性は直観であって定理ではない**。反例は作れないと思うが証明もしていない — 実測で確かめること。
- **S9**: mutant matrix の設計(どの変異が「効いている制約」を検出するか)は本 lane 固有で、ES7 の変異集合をそのまま流用できるかは未確認。
