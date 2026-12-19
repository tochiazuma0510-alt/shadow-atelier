# ι の列作用 — Step 2 ブロッカー解消(設計・implementer 直渡し)

**状態札: 数学者判定・司令塔検分前・Sol 未監査**
判定 = Claude 数学者 / 2026-08-21 / 委嘱 = 司令塔(ι lane Step 2 ブロッカー 2 件 + 札 6 裁定)
入力 = `search/certs/koubou157f_iota_v1_20260821.json`(candidate)、
`ci/b345_157eh_lexblock_artifacts_32401947156/d972_b345_lexfirst_block_target6_v2.json`(凍結)、
`search/d972_b345_seedspan_triple4_v1.py`(Fox 実装の正本)。
格: **定理 A は proof-grade**(自前導出・機械照合済)・以下の較正述語は candidate。封印非接触。**B4-A / B4-B 非宣言。**

> **冒頭で認める誤り(自分の `lift_algo_screening_v1.md` §1.3)**: 私は sketch 幅を **k=8192** と推奨した。凍結 receipt の
> `post_block_anchor.basis_pivots = 362,720`(columns 362,736 / dependent **16**)により **r ≈ 3.63×10⁵ ≫ 8192** で、
> $k<r$ では $\pi W=\mathbf F_3^k$ となり sketch は**情報量ゼロ**。§7 で全面訂正(**札 2 は格下げ**)。

---

## 0. 要旨(3 行)

1. 実装者の ι は **$B_4$ の鏡映自己同型 $\sigma_i\mapsto\sigma_i^{-1}$ の $P_4$ への制限**である(§1 で証明・6 本の a-語と完全一致)。よって「11 関係子が保たれる」は測定ではなく**定理**であり、cert の `well_defined=True` は**新情報を含まない**。
2. 列作用は Fox 連鎖律で閉じた式が出る(§2)。component slot は**置換されず、ι の Fox Jacobian $J$ に従って混ざる**。$J$ は 14 項・上三角・**可逆**($J^{-1}=\iota_*(J)$、機械照合済)。ゆえに $\iota_{\rm col}$ は $\operatorname{im}D_2^{\rm full}$ の**半線形自己同型**であり、**FRZ-I1 step 3b は走らせるまでもなく PASS**(ただし §3 の前件つき)。
3. **真のブロッカーは別にある**: ι が $E_4$ へ**降りる**($\tilde\iota(\ker(P_4\to E_4))\subseteq\ker$)ことは**未確認**。cert が測ったのは $P_4$ 上の well-definedness だけで、これは定理 A から無料で従う。§3 に決定的かつ安価なゲート **FRZ-I0** を置く。

---

## 1. 定理 A — ι の正体(proof-grade)

生成元番号 $1..6 = a_{12},a_{13},a_{14},a_{23},a_{24},a_{34}$。cert の 6 本は
$$\iota(a_{12})=a_{12}^{-1},\quad \iota(a_{23})=a_{23}^{-1},\quad \iota(a_{34})=a_{34}^{-1},$$
$$\iota(a_{13})=a_{23}^{-1}a_{13}^{-1}a_{23},\quad \iota(a_{24})=a_{34}^{-1}a_{24}^{-1}a_{34},\quad \iota(a_{14})=(a_{24}a_{34})^{-1}a_{14}^{-1}(a_{24}a_{34}).$$

> **定理 A.** $\mu:B_4\to B_4,\ \sigma_i\mapsto\sigma_i^{-1}$ は自己同型($\mu(\sigma_i\sigma_{i+1}\sigma_i)=\sigma_i^{-1}\sigma_{i+1}^{-1}\sigma_i^{-1}=(\sigma_i\sigma_{i+1}\sigma_i)^{-1}=(\sigma_{i+1}\sigma_i\sigma_{i+1})^{-1}=\mu(\sigma_{i+1}\sigma_i\sigma_{i+1})$、可換関係は自明)。$\mu$ は置換像を変えないので $P_4$ を保つ。$a_{ij}=(\sigma_{j-1}\cdots\sigma_{i+1})\sigma_i^2(\sigma_{i+1}^{-1}\cdots\sigma_{j-1}^{-1})$ に代入すると上の 6 本が**そのまま**出る。∎

**系 A1.** $F$ = 6 生成元の自由群、$\tilde\iota:F\to F,\ a_i\mapsto w_i$(cert の語)とすると **$\tilde\iota^2=\mathrm{id}$ が $F$ 上で厳密に成立**(機械照合済: `iota^2 on generators (free): True`)。座標水準の $\iota^2=\mathrm{id}$ は系である。

**系 A2.** $R=\langle\langle r_1,\dots,r_{11}\rangle\rangle$ とすると **$\tilde\iota(R)=R$**。
*証明.* $F\xrightarrow{\tilde\iota}F\to P_4$ は $F\to P_4\xrightarrow{\iota}P_4$ に等しく、$\iota$ は同型だから $R\subseteq\ker=R$。$\tilde\iota^2=\mathrm{id}$ で逆包含。∎

**系 A3(段階保存).** $\iota$ は $P_4=F_3\rtimes(F_2\rtimes\mathbf Z)$ の各段を保つ:
$\iota\langle a_{14},a_{24},a_{34}\rangle=\langle\cdots\rangle$、$\iota\langle a_{13},a_{23}\rangle=\langle\cdots\rangle$、$\iota(a_{12})=a_{12}^{-1}$(上の 6 本から直読)。

> **⟹ cert の `well_definedness_gate` は独立情報を与えていない。** ただし**無駄ではない**: 6 本の a-語と $E_4$ 算術の実装が定理 A と矛盾しないことの照合になっており、その意味では **PASS が期待どおりに出た = 実装健全性の証拠**。格は「well-defined 証明」ではなく「**実装 canary**」に書き換えるべき。

---

## 2. ブロッカー 1 — 列作用の変換則(閉じた式)

### 2.1 対象の型(正本 `d972_b345_seedspan_triple4_v1.py`)

- 加群 $\Lambda:=\mathbf F_3[E_4]^6$、**行座標** = (component $i\in\{1..6\}$ = 生成元番号, 元 $g\in E_4$)。`pack_vector_key(component, element_id)`。
- $E_4$ 作用は**左乗**(`translate_vector_packed`: $(i,g)\mapsto(i,tg)$)。$d_1(i,g)=ga_i-g$(右乗)で**左同変** ✓。
- **列** = 11 本の Fox 勾配 $\nabla r_k=(\partial r_k/\partial a_i)_i$ と**その左 translate 全体**。$\operatorname{im}D_2^{\rm full}=\sum_k\mathbf F_3[E_4]\,\nabla r_k$。
- Fox は**左 Fox・prefix 規約**(正の文字は掛ける前、負の文字は掛けた後に記録)。

### 2.2 連鎖律(正確な公式)

$\nabla u$ を**行ベクトル**とし、**ι の Fox Jacobian** を $J_{ij}:=\overline{\partial w_i/\partial a_j}\in\mathbf F_3[E_4]$ とすると

$$\boxed{\;\nabla(\tilde\iota u)\;=\;\iota_*(\nabla u)\cdot J\;}\qquad
\bigl(\iota_*=\text{係数の }E_4\text{ 元に }\iota\text{ を施す環準同型}\bigr)$$

すなわち成分ごとに $\displaystyle \frac{\partial\,\tilde\iota(u)}{\partial a_j}=\sum_{i=1}^{6}\iota_*\Bigl(\frac{\partial u}{\partial a_i}\Bigr)\cdot\frac{\partial w_i}{\partial a_j}$。

**照合済**(自前スクリプト・$\mathbf ZF$ 上で厳密): 11 本の関係子すべてで両辺一致(`(ii) chain rule on all 11 relators: True`)。

**合成則** $J(\phi\psi)=\phi_*(J(\psi))J(\phi)$ と系 A1 から $\iota_*(J)\,J=I_6$(**照合済**: `(i) iota_*(J).J = I : True`)。
⟹ **$J\in GL_6(\mathbf F_3[E_4])$、$J^{-1}=\iota_*(J)$**。$J$ は生成元順序 $(1,2,3,4,5,6)$ で**上三角**・対角成分は $-g$(単元)。

> **命題 C1.** $\iota_{\rm col}:\Lambda\to\Lambda,\ v\mapsto\iota_*(v)J$ は
> (i) $\mathbf F_3$-線型、(ii) **$\iota$-半線型**($\iota_{\rm col}(tv)=\iota(t)\iota_{\rm col}(v)$)、(iii) 対合($\iota_{\rm col}^2=\mathrm{id}$)、(iv) 全単射。
> **系 C2.** $\iota_{\rm col}(\operatorname{im}D_2^{\rm full})=\operatorname{im}D_2^{\rm full}$。
> *証明.* 系 A2 で $\tilde\iota r_k=\prod_m u_mr_{l_m}^{\varepsilon_m}u_m^{-1}$、$\nabla(uru^{-1})=\bar u\,\nabla r$($\bar r=1$ in $E_4$)より $\iota_{\rm col}(\nabla r_k)=\sum_m\varepsilon_m\bar u_m\nabla r_{l_m}\in\operatorname{im}D_2^{\rm full}$。$\iota_*$ が環同型ゆえ係数側も全射、$\iota_{\rm col}^2=\mathrm{id}$ で等号。∎
> **系 C3(札 7 の数学は健全).** $\operatorname{char}=3$ で $2^{-1}=2$、$e_\pm=2(1\pm\iota_{\rm col})$ は exact な直交冪等元($e_++e_-=4=1$、$e_\pm^2=e_\pm$)。$\Lambda=\Lambda^+\oplus\Lambda^-$、$W:=\operatorname{im}D_2^{\rm full}=W^+\oplus W^-$、
> $$\beta\in W\iff \beta^+\in W^+\ \text{かつ}\ \beta^-\in W^-.$$ **2 分割は正当**(前件 = §3)。

### 2.3 $J$ の明示表(implementer 用・これで全部)

$E_4$ 元 7 個を先に materialize する(語 → `pool.eval`):
$$h_1=\overline{a_{12}^{-1}},\ h_4=\overline{a_{23}^{-1}},\ h_{42}=\overline{a_{23}^{-1}a_{13}^{-1}},\ h_6=\overline{a_{34}^{-1}},\ h_{65}=\overline{a_{34}^{-1}a_{24}^{-1}},\ h_{653}=\overline{a_{34}^{-1}a_{24}^{-1}a_{14}^{-1}},\ h_{6535}=\overline{a_{34}^{-1}a_{24}^{-1}a_{14}^{-1}a_{24}}.$$

| $i\backslash j$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | $2h_1$ | · | · | · | · | · |
| **2** | · | $2h_{42}$ | · | $2h_4+1\!\cdot\!h_{42}$ | · | · |
| **3** | · | · | $2h_{653}$ | · | $2h_{65}+1\!\cdot\!h_{653}$ | $2h_6+1\!\cdot\!h_{6535}$ |
| **4** | · | · | · | $2h_4$ | · | · |
| **5** | · | · | · | · | $2h_{65}$ | $2h_6+1\!\cdot\!h_{65}$ |
| **6** | · | · | · | · | · | $2h_6$ |

(係数は $\mathbf F_3$、$2=-1$。非零項は合計 **14**。行 $i$ の項数 = $1,3,5,1,3,1$。)

### 2.4 座標水準のアルゴリズム(Step 2 本体)

```
入力: 凍結 base_columns.occurrences (76 件, 各件 = {relator_index k, component i,
      element_hex g, coefficient c, section_word})
前処理: (P1) 7 個の h を語から評価
        (P2) 76 件の element_hex を 38 個の distinct にまとめ、各代表について
             iota(g) := eval( substitute(section_word, a_i -> w_i) )   ← §4 route (d)
本体:
  for (k, i, g, c) in occurrences:
      gi = iota_of[g]
      for (j, h, m) in Jsupport[i]:            # 1/3/5/1/3/1 項
          emit(k, j, mul(gi, h), (c*m) mod 3)  # ← 右から h を掛ける
  collect by (k, j, element); 係数 0 は落とす
出力: 11 本の像列 iota_col(∇r_k) ∈ F3[E4]^6
```

**規模**: 放出前の項数 = $\sum_i(\text{per\_component\_counts}_i)\times(\text{行 }i\text{ の項数})
=10\!\cdot\!1+12\!\cdot\!3+18\!\cdot\!5+10\!\cdot\!1+12\!\cdot\!3+14\!\cdot\!1=\mathbf{196}$。
$E_4$ 乗算は前処理 ≲500 回 + 本体 196 回。**1 秒未満・1 job 不要(既存 job に相乗り可)**。

**必須の自己照合(全部無料)**
- **X1** 各像列について $d_1=0$(理論上必ず成立。破れたら実装バグ)。
- **X2** 像列にもう一度同じ手続きを適用して**元の 11 本にバイト一致**($\iota_*(J)J=I$ の $E_4$ 上での検証)。**これは §3 の descent を強く突く**。
- **X3** 76→46 語→38 blob の**衝突 8 件**で、異なる語 $v\ne v'$、$\bar v=\bar{v'}$ に対し $\overline{\tilde\iota v}=\overline{\tilde\iota v'}$ を確認(descent の必要条件・無料)。
- **X4(既に取れている)** cert の `iota_images_e4_coordinates` の component1/component4 は、凍結 artifact の section_word `[-1]` / `[-4]` の `element_hex` と **154 バイト完全一致**(本便で照合済)。⟹ **二つの job の $E_4$ 正準化は同一**。cert の spec-flagged risk「wrong canonicalization」はこの 2 点で大きく後退する(全消しではない — falsifier 判読は予定どおり)。

### 2.5 relator 側の対応表 — 「取れるが、要らない」

- **測定事実(本便で計算)**: $\tilde\iota(r_k)$ は一般に**単一の共役ではない**。自由群で巡回既約化して 11 本の巡回語と照合したところ、**一致は $k=5$ のみ**($\tilde\iota(r_5)=r_5$、$r_5=a_{12}^{-1}a_{34}a_{12}a_{34}^{-1}$)。他は共役の**積**。
  ⟹ 「どの関係子がどれに写るか」という**置換表は存在しない**。正しい型は $11\times11$ 行列 $M$ over $\mathbf F_3[E_4]$ with $\iota_{\rm col}(\nabla r_k)=\sum_l M_{kl}\nabla r_l$。
- **$M$ の取得手続き(必要になったときのみ)**: 提示は $P_4=F_3\rtimes(F_2\rtimes\mathbf Z)$ の**反復半直積表示**そのもの(`pure_relations`: PB3 の 2 本 + $\{a_{12},a_{13},a_{23}\}\times\{a_{14},a_{24},a_{34}\}$ の 9 本)。関係子は $a_g^{-1}a_ha_g\cdot W_{g,h}^{-1}$ 型なので、$a_ha_g\to a_gW_{g,h}$ の**書き換え**で「基底部・核部」正規形へ落とし、使った関係子と共役子を記録すれば $\tilde\iota(r_k)=\prod u_mr_{l_m}^{\varepsilon_m}u_m^{-1}$ が出る。停止性は文字順序の転倒数が各段で真に減ることから従い、系 A3(段階保存)により $M$ も $J$ と同じ意味で三角。
- **裁定: Step 2 には不要。** §2.2 の連鎖律が $\tilde\iota(r_k)$ の分解を**経由せずに**像列を与える。$M$ は「像列が既存列の張る空間に入る」ことの**閉形式の予言**を与えるだけで、その予言は系 C2 で既に得ている。**$M$ は paper 用の付録候補(格: optional)**。

---

## 3. ★ 真のブロッカー — FRZ-I0(ι の $E_4$ への降下)

### 3.1 何が未確認か

cert が確認したのは「$r_k(\bar w_1,\dots,\bar w_6)=1$ in $E_4$」= 準同型 $\psi:=\pi\circ\tilde\iota:P_4\to E_4$ が **$P_4$ 上で well-defined**。これは定理 A から自動。
$\iota$ が $E_4\to E_4$ として定義されるためには
$$\tilde\iota\bigl(\ker(\pi:P_4\to E_4)\bigr)\subseteq\ker\pi$$
が要る。$E_4=Q_4\times\Pi_4[3]$ で **$Q_4=P^4\times H_9$($P=\mathrm{PSL}(2,8)$)は「6 本の marked 置換」で定義された特定の商**(`actual_Q4_generator_source = six marked joint (D972BDTuplePRows,D972BDTupleG9Rows)`)であり、**特性部分群である理由がない**。⟹ **未確認**。

**この前件が落ちれば §2 の $\iota_*$ そのものが未定義**になり、札 7 は全滅する(同時に FC-21-B4 が閉じる)。逆に立てば §2 の全結論と系 C3 が即発効。

**「$\Gamma\le E_4\times E_4$ に持ち上げて逃げる」は不可**: $\Gamma=\langle(\bar a_i,\bar w_i)\rangle$ は常に ι-安定(ι = 座標交換)だが、$\mathbf F_3[\Gamma]$ 上の非所属は $\mathbf F_3[E_4]$ 上の非所属を**含意しない**(基底変換 $\mathbf F_3[\Gamma]\to\mathbf F_3[E_4]$ の向きが逆)。目的が「$\beta\notin\operatorname{im}D_2$」である以上、この抜け道は使えない。

### 3.2 ゲート FRZ-I0(3 段・安価な順)

| 段 | 内容 | コスト | 意味 |
|---|---|---|---|
| **I0-a** | §2.4 の **X3**(8 件の語衝突で ι-像が一致するか) | 無料(凍結データのみ) | 必要条件。破れたら**即死** |
| **I0-b** | §2.4 の **X2**($\iota_{\rm col}^2=\mathrm{id}$ が 11 列でバイト一致) | 196×2 演算 | 必要条件・独立 |
| **I0-c** | **決定的**: $\Gamma:=\langle(\bar a_i,\bar w_i):i=1..6\rangle\le E_4\times E_4$ の位数を計算し **$|\Gamma|=|E_4|$** を判定 | GAP: 置換次数 288 + pc rank 20。因子ごとに分割可($Q_4\times Q_4$ と $\Pi_4\times\Pi_4$ で別々に — **各因子で成立すれば十分**) | $\Leftrightarrow$ $\Gamma$ が関数のグラフ $\Leftrightarrow$ 降下 |

**部分的な証明可能性**: $\Pi_4[3]$ が**言語的(verbal)商**(例: $P_4/\gamma_c P_4\cdot P_4^3$)であれば完全特性ゆえ **ι-安定は定理**(機械不要)。凍結スペックの $\Pi_4[3]$ の定義を 1 行確認すること。$Q_4$ 側は I0-c 必須。

### 3.3 FRZ-I1 の再定式化(**現行の step 3b は誤った述語**)

現行 FRZ-I1 は「$\iota(c_k)$ が**既存 translate 集合**の張る空間に入るか」。これは
- 数学的に見当違い(既存集合は lex-first で選ばれた**有限**の断片。系 C2 が保証するのは $\operatorname{im}D_2^{\rm full}$ 所属であって、有限断片への所属ではない)、
- しかも受理側で偽陰性を出しうる(入らなくても札 7 は正当)。

> **FRZ-I1′(差し替え・事前登録)**
> | # | 述語 | 予言 | 反証時の意味 |
> |---|---|---|---|
> | I1′-1 | X1: 全像列で $d_1=0$ | **TRUE**(定理) | 実装バグ |
> | I1′-2 | X2: $\iota_{\rm col}^2=\mathrm{id}$ (11 列バイト一致) | **TRUE**(定理 + 降下) | 降下失敗 or 実装バグ |
> | I1′-3 | X3: 8 件の語衝突で ι-像一致 | **TRUE** | **降下失敗(即死)** |
> | I1′-4 | I0-c: $\vert\Gamma\vert=\vert E_4\vert$ | **UNKNOWN(予言しない)** | FALSE ⟹ 札 7 死・FC-21-B4 閉 |
> | I1′-5 | 像列 11 本の $\operatorname{im}D_2^{\rm full}$ 所属 | **TRUE(定理・測定不要)** | 測るなら**照合**であって判定ではない |
>
> **I1′-4 だけが真の分岐**。I1′-1..3 は canary。**判定は I0-c 一本**。

---

## 4. ブロッカー 2 — 76 元への ι 適用の最安ルート(裁定)

### 4.1 (c) は**立つ。ただし司令塔の書き方より強い形で**

系 C1(ii) の**半線型性**により
$$\iota_{\rm col}(t\cdot v)=\iota(t)\cdot\iota_{\rm col}(v).$$
⟹ **translate に ι を個別適用する必要は原理的にない**。必要なのは
(α) **11 本の base 列**への ι(= §2.4、38 元)と、
(β) 実際に射影する translate $g$ に対する $\iota(g)$(1 元あたり 1 回)。
「全列への ι 適用」は**どの段階でも不要**。⟹ **(c) 採用・最安**。

なお $e_\pm$ を作るのに $\iota_{\rm col}$ の**行列表現**は不要:$e_\pm(g\cdot\nabla r_k)=2\bigl(g\nabla r_k\pm\iota(g)\cdot\iota_{\rm col}(\nabla r_k)\bigr)$ で、右辺の第 2 項は**前計算した 11 本**の左 translate 1 回。

### 4.2 (α) のルート裁定 — **(a)(b) いずれでもなく (d)**

> **route (d)**: 凍結 artifact の各 occurrence が持つ **`section_word`**(= Fox prefix、長さ ≤ 11)を使い、
> $\iota(g)=\mathrm{eval}\bigl(\text{section\_word の各文字 }a_i^{\pm}\ \text{を }w_i^{\pm}\ \text{に置換した語}\bigr)$ を $E_4$ で評価。
> 76 件 → **distinct 語 46 本 → distinct 元 38 個**。総コスト ≲ 500 回の $E_4$ 乗算。DAG も GAP も不要。

**(a) の却下理由(事実誤認の訂正)**: 司令塔便の「receipt の provenance DAG(element pool の親子辺)から生成元語を復元」は**不可能**。`ProvenanceDAG` は `kind ∈ {ZERO, LEAF, LINEAR}` の **$\mathbf F_3$ 直線プログラム(係数空間の線型結合)**であり、群乗算の親子辺ではない(`search/d972_b345_seedspan_triple4_v1.py` の該当クラス docstring: *"Packed parallel-array F3 straight-line program"*)。元の**語**を持っているのは別の装置 **`SparseSectionOracle`**(`bfs.append(parent, letter)` / `materialize()` / `register_base_prefix`)。(β) で任意 translate の語が要るときは**こちら**を使う(`node_for(element_id)` → `materialize`)。
**もう一点の訂正**: 「negate+評価」は誤り。$a_i\mapsto a_i^{-1}$ は非可換群では準同型ではない。正しい置換は §1 の **6 本の $w_i$** であり、負文字には $w_i^{-1}$ を入れる。

**(b) の却下理由**: GAP の constructive membership は degree-144 perm × pc-10 なら確かに実用だが、(d) が語を**ただで持っている**以上、外部プロセス・語長爆発・出所管理の追加コストに見合わない。**留保**: (β) で `SparseSectionOracle` に語が無い元が出た場合に限り、$Q_4$ 因子だけに (b) を適用する(このケースが実際に出るかは実装時に計数)。

### 4.3 route (d) の受け入れ条件

`section_word` を評価して得た $g$ が凍結 `element_hex` と**バイト一致**することを 76 件すべてで先に確認する(語→元の評価経路そのものの検証)。これが通ってから ι を適用する。

---

## 5. Step 2 まとめ(implementer 手渡し)

```
lane koubou157f-iota-v2   (単一 job・計算 <1 分・GAP は I0-c のみ)
IN   search/certs/koubou157f_iota_v1_20260821.json          (6 本の w_i, E4 像)
     ci/b345_157eh_lexblock_artifacts_32401947156/
       d972_b345_lexfirst_block_target6_v2.json             (76 occurrences, SHA pin)
S0   76 件で eval(section_word) == element_hex を確認            [§4.3]
S1   7 個の h を評価し J 表 (§2.3) を materialize
S2   38 元の iota(g) を route (d) で評価                          [§4.2]
S3   196 項を放出 → collect → 11 本の像列                        [§2.4]
S4   canary X1 (d1=0) / X2 (iota^2=id) / X3 (8 件の語衝突)        [§3.2 I0-a,b]
S5   GAP: |Gamma| == |E4| ?  (Q4 因子・Pi4 因子を別々に)          [§3.2 I0-c]
OUT  receipt: J 表 (14 項の元 hex), 38 元の iota 像 hex,
     11 本の像列 (occurrence 形式・ordered_sha256), X1/X2/X3 bool,
     I0-c の |Gamma|, |E4|, verdict, 使用スクリプト SHA
格   I0-c PASS かつ X1..X3 PASS ⟹ 札 7 発火(2×・系 C3 で数学的に正当)
     I0-c FAIL ⟹ 札 7 死・FC-21-B4 を閉じる(negative も一級の結果)
```

---

## 6. 札 6(貪欲+除外)の格 — **退役**

### 6.1 裁定: **退役(反証済み・利得ゼロ)。細粒度にも残余なし。**

凍結 receipt の数字が block 粒度より**強い**ことを言っている:

| 量 | 値 |
|---|---|
| `post_block_anchor.basis_columns` | 362,736 |
| `post_block_anchor.basis_pivots` | **362,720** |
| `post_block_anchor.basis_dependent` | **16** |
| `translation_block.rank_gain` / `column_count` | **11 / 11** |

**独立率 = 362,720 / 362,736 = 99.9956%**。貪欲は「rank 利得の大小で列を選ぶ」規則だが、**全候補が同点(+1、block なら +11)**なので**選択の自由度が存在しない**。これは block 粒度の粗さの問題ではなく、**列 1 本の粒度でも同じ**(`rank_gain == column_count`)。⟹ 司令塔の言う「細粒度の残余」は**無い**。

### 6.2 唯一の生存者は札 6 ではなく札 1

「貪欲」で意味が残るのは **rank 貪欲ではなく残差貪欲** — 現在の双対証明書 $\lambda$ に対し $\langle\lambda,\,g\cdot c_k\rangle\ne0$ を最大化する translate を選ぶ規則。これは**札 1(双対束)の選択規則そのもの**。⟹ **札 6 の残余は札 1 に吸収し、独立の札としては退役**。

### 6.3 復活条件(無料の見張り)

`rank_gain < column_count` が**初めて**観測された時点で札 6 は復活する(= translate 間の最初の線型従属)。現在 `dependent = 16` が既に存在するので、**その 16 本が何か**(どの translate・どの relator)を receipt に出すことを推奨 — これは速度の話ではなく、**加群 $\operatorname{im}D_2^{\rm full}$ の構造についての唯一の実測データ**であり、$M$(§2.5)や W-FORM 側と突き合わせる価値がある。**格: 数学的観測項目として新規登録を推奨。**

### 6.4 block 重複統計(55 種 / 96 slot / 再利用 41)が sketch 設計に及ぼす影響 — 一言

**SK-A($J$-閉包を先に取る)を守る限り、再利用 41 は張る空間に何も足さない**(同じ translate の再選択なら列集合が同一、異なる provenance でも $J$-閉包の中に既にある)。⟹ (i) **sketch 像を block id でキャッシュ**すれば apply 相が $96/55\approx1.75\times$ 無料で速くなる、(ii) 実効的な distinct 列数は $55\times11=605$ 相当まで落ちる **— ただしこれは 96 slot 分だけの話**で、全体の rank 362,720 は下がらない(§7)。(iii) 再利用率 43% 自体が「選択が加群として飽和しつつある」徴候で、§6.1 の null と整合。
**留保**: 私は analytics receipt そのものを見ていない(「block」が translate 単位か section 単位かを凍結スペックで確定させること)。上の (i)(ii) は「同一 block の再選択が同一列集合を生む」場合の結論。

---

## 7. ★ 緊急訂正 — sketch 幅 $k=8192$ は無効(自分の `lift_algo_screening_v1.md` §1.3)

| 私の §1.3 の前提 | 凍結 receipt の実測 |
|---|---|
| 「rank 54・最終 $r\le4.5\times10^4$」⟹ $k=8192$ で十分 | **`basis_pivots = 362,720`** |

- $k<r$ では $\pi W=\mathbf F_3^k$ が確率 1 に近く、**すべての $\beta$ が「所属」に見える**。sketch の情報量は**ゼロ**。$k\ge r+64$ が必須 ⟹ **$k\gtrsim4\times10^5$**。
- そのとき sketch 行は dense $2k$ bit $\approx$ **100 KB/行**。一方 exact 側は `live_sparse_entries 3,090,463 / basis_columns 362,736` = **平均 8.5 非零/列**の疎表現。⟹ **sketch は exact より 10³–10⁴ 倍重い。**
- **⟹ 札 2(sketch 先導二相)は当系では死。** 補題 SK-1 と SK-A/SK-B 自体は正しい(数学に誤りはない)が、**適用前件「rank が $k$ に収まる」が実測で否定された**。
- 私の §1.3 の誤りの原因: `affine_system.rank = 54`(108 変数の**目標側 affine 系**)を全体 rank と取り違えた。**別物**である。

**帰結(速度線の再編)**: 8.5 非零/列という疎性は「exact 疎表現が既にほぼ最適」を意味する。速度の真の分母は線型代数ではなく **pool(976,449 元)・DAG(673,319 節点)の簿記**である可能性が高い。⟹ **次に測るべきは rank ではなくプロファイル**(19 分/世代の内訳: pool 検索 / DAG 更新 / blob 比較 / 疎行演算)。これ無しに次の速度札を選ぶのは推測になる。

---

## 8. 検算の出所

本便の数学的主張のうち機械照合したもの(自前スクリプト・$\mathbf ZF$ 上の厳密自由群演算、数十行):

| 主張 | 結果 |
|---|---|
| $\tilde\iota^2=\mathrm{id}$ on $F$(6 生成元) | TRUE |
| $J$ の 14 非零項(§2.3 の表) | 一致 |
| $\iota_*(J)\cdot J=I_6$ over $\mathbf ZF$ | TRUE |
| 連鎖律 $\nabla(\tilde\iota r)=\iota_*(\nabla r)J$、11 本すべて | TRUE |
| $\tilde\iota(r_k)$ の巡回共役照合 | $k=5$ のみ単一共役($r_5\mapsto r_5$)、他は積 |
| 76 occurrences: per_relator_counts = 関係子長 (8,6,8,6,4,8,12,6,4,8,6)、和 76、**打ち消しゼロ** | 一致 |
| per_component_counts = (10,12,18,10,12,14)、和 76 | 一致 |
| 46 distinct section_word → 38 distinct blob(衝突 8) | 一致 |
| cert の $\iota(a_{12}),\iota(a_{23})$ の 154 バイト blob = 凍結 artifact の `[-1]`,`[-4]` の `element_hex` | **バイト一致** |

**未証明として明示するもの【GAP】**
- **G1**: $\tilde\iota(\ker(P_4\to E_4))\subseteq\ker$(= §3 の descent)。**未証明・未測定**。$\Pi_4[3]$ が verbal なら半分は定理。
- **G2**: $M$(11×11 over $\mathbf F_3[E_4]$)の明示形。手続きは §2.5 にあるが未実行。
- **G3**: §6.4 の block 意味論(analytics receipt 未閲覧)。
