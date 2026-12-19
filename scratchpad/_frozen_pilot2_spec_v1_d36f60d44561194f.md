# PILOT-2 事前登録 spec v1 — 種数 4・passport [9,9,9]・9T27(PSL(2,8))の明示 Belyi 写像

`DIR: 札 1 本番標的の自前計算 / FRAME: KMSV 数値 Belyi 法の genus-4 拡張`

**委嘱**: 司令塔・裁定 1796(T-4 発火: 研究者「種数 4・[9,9,9] 進んで」)。**本便は設計便**。
**著者**: 数学者(Opus 5)/ 2026-08-29。**規約 (R-1)(R-2) 準拠。UNKNOWN 一級。**
**標的**: `9T27-[9,9,9]-9-9-9-g4` の passport のうち **member #2(§2.4 で同定)**、種数 4、次数 9、モノドロミー $PSL(2,8)$。
**先行**: PILOT-1 完結索引 `docs/notes/pilot1_index_20260829.md`(genus-0 で E2E 成功・5 便)。書式手本 `scratchpad/pilot_port_scheme_v1.md`。

> ### ⚠⚠ 出所の申告(最重要・先に読むこと)
> - **本便で実行した数値計算は §2 の厳密整数群論のみ**(委嘱が許した「規約凍結に必要な最小限」)。解析計算はゼロ。
> - **KMSV(`papers/kmsv-1311.2081`)は §5 の高種数節(印字 pp.48–51)と §5.1–5.2 の次元/echelon 節(印字 pp.36–37)を本便で読了**。§4(超幾何)は PILOT-1 便3/便5 の読解を継承(原文再読はしていない)。**それ以外の節は未読**。
> - **Voight–Willis [60] は PILOT-1 便4 で読了済**(cert `pilot1_ben4_L5_basis_v1_20260829` に翻訳表)。本便では再読していない。
> - **札 1 §1.8 の「定義体 = $\mathbb Q(\zeta_9)^+$」は本便で反証した**(§3.3)。これは私自身の過去の主張の訂正である。
> - 本書は **「層ごとの契約(入出力+較正ゲート)」** であって行単位の移植仕様ではない。正しさは §5 のゲートで担保する。実装が KMSV と食い違えば **KMSV が勝つ**(本書を訂正して報告)。

---

## §0 一行結論と本便の新事実

> **PILOT-1 が「本番の第一課題」と申告した標識固定問題(cycle type 全同ゆえ標的側ラベルが決まらない)は、選ぶのではなく「選んでも変わらない」ことの証明により消滅した。** 標的 dessin は $\{0,1,\infty\}$ の 6 通りの張り替え・向き反転・鏡映のすべてで同型であり(§3.2、機械確認)、しかも **定義体は $\mathbb Q$**(§3.3、両側較正済の判定法による予言)。副産物として **$\mathrm{Aut}(X)\supseteq S_3$・$X$ は非超楕円(証明)・$X/C_3$ は種数 2 の不分岐商** が出た — これらが公開解不在を埋める G-5 代替の骨格になる。

**本便で確定した新事実(すべて機械出力・§2/§3)**

| # | 事実 | 格 |
|---|---|---|
| N-1 | 骨組みエントリの三つ組は $\lambda_3\lambda_2\lambda_1=\mathrm{id}$(PILOT-1 と同じ保存規約)。Python と GAP の 2 系統で一致 | 機械・厳密 |
| N-2 | $[9,9,9]$ passport: **生成三つ組 9072 本 / refined passport 18 個(各 rigid・構造定数 1)/ dessin(= $S_9$ 共役類)6 個** | 機械・厳密 |
| N-3 | **札 1 §1.8 の計数は誤り**(「$G$ 共役 27・$N_{S_9}$ 共役 9」→ 正しくは **18 と 6**)。DB の `BelyiDBSize := 6` はこの 6 と一致 | 訂正 |
| N-4 | **我々の census 三つ組は DB passport の member #2**(= 三つの局所モノドロミーが $G$ で互いに共役な唯一の member)。DB の見出し三つ組 `BelyiDBPermutationTriple` は member #3 であり **別の dessin** — これを使うと違う曲線を計算してしまう | 機械・厳密 |
| N-5 | 標識の 12 通りの読み(6 張り替え × 鏡映)と 4 通りの census 読み(R1–R4)は**すべて同じ dessin** に落ちる | 機械・厳密 |
| N-6 | **札 1 §1.8 の定義体主張($\mathbb Q(\zeta_9)^+$)は誤り**。正しくは **$\mathbb Q$**(§3.3・判定法は既知解 2 例で両側較正) | 訂正+予言 |
| N-7 | $\mathrm{Aut}(X)\supseteq S_3$、$X$ は**非超楕円**(証明)、$X/C_3$ 種数 2 不分岐・$X/C_2$ 種数 2・$X/S_3$ 種数 1 | paper-proof |
| N-8 | $\Gamma'$ は**捻れ自由**・$\dim S_2=4$・$\dim S_k=3(k-1)$($k$ 偶 $\ge4$)。FD 面積 $12\pi=2\pi(2g-2)$(Gauss–Bonnet 一致) | 機械+初等 |

---

## §1 規約宣言(**コードを 1 行書く前に凍結**・receipt 必須)

WDICT-5(語↔元の規約不一致)と裁定 1761(積順序)の再発防止。実装冒頭で assert する。

### 1.1 置換の合成順 — **すべて左から右**

$$i^{ab}=(i^a)^b\qquad\text{(GAP と Magma の規約。本 spec の全積はこれ)}$$

`perm_compose := "left_to_right"`。Julia 側で置換を扱うときは **GAP↔Julia 往復テスト**(PILOT-1 [G1-d])を必須とする。

### 1.2 三つ組の向き — **機械で決着済(推測しない)**

- **保存形式(BelyiDB)**: 骨組みエントリの $(\lambda_1,\lambda_2,\lambda_3)$ は $\lambda_3\lambda_2\lambda_1=\mathrm{id}$ を満たす($\lambda_1\lambda_2\lambda_3\ne\mathrm{id}$)。**Python(整数置換)と GAP の 2 実装で一致**(§2.2)。
- **工房規約**: $x\,y\,z=1$($x$ が 0 のまわり・$y$ が 1・$z$ が $\infty$)。
- **KMSV/engine 規約**: $\sigma_\infty\sigma_1\sigma_0=1$(本 spec の積順序で)。PILOT-1 の 1 ビット判定は **IDENTITY**、すなわち保存形式 $(\lambda_1,\lambda_2,\lambda_3)=(\sigma_0,\sigma_1,\sigma_\infty)$。
- ⚠ **PILOT-1 の可搬規則をそのまま適用する**: 「出所が広告する relator を仮定せず、保存三つ組が実際にどちらを満たすかを検査してから読む」。本便で検査済 ⟹ **cycle type が使えない本番でも、この検査は使えた**。
- ⚠ ただし **§3 により、この読みの誤りは標的 dessin を変えない**(12 通りすべて同一)。relator 検査は「安全のための二重化」であって唯一の依存点ではない。

`receipt`: `stored_relator := "lam3*lam2*lam1=id"`, `triple_convention := "identity"`, `branch_assignment := [1,2,3]`, `decided_by := "machine relator test (python+GAP), pilot2_s1_probe_v1/v2"`。

### 1.3 級数の変数規約

- `expansion_point` $p:=z_a$ = $\Delta(9,9,9)$ の位数 9 の楕円点(engine で $z_a=i$)。
  **$p$ は $\Gamma'$-正則**: $\sigma_0$ が 9-巡回ゆえ $\sigma_0^k$($1\le k\le 8$)は不動点を持たず、$\Gamma'\cap\langle\delta_a\rangle=1$。**厳密整数事実**(PILOT-1 と同じ構造)。
- `series_variable` $w=\dfrac{z-p}{z-\bar p}$(円板座標)。$\Gamma'$ 側(VW)と $\Delta$ 側(KMSV §4)が**同一座標**になる ⟹ PILOT-1 の SINGLE_COORDINATE_FACT がそのまま成立し、G-5 は純粋な冪級数恒等式になる。
- `series_precision`: 打切り $N$ と作業精度。**$N$ は $\rho$ の実測から §4.1(c) の費用模型で決める**(便1 の出口 [G3′-ρ])。
- assert: $|w(p)|=0$、使用した全サンプルで $|w|\le\rho$。

### 1.4 その他

- `field_of_moduli_hypothesis := "Q"`(§3.3 の事前予言・**反証可能**)。`fallback := "3.3.81.1 = Q[x]/(x^3-3x+1), alpha = 2cos(2pi/9)"`。
- `normalization`: $S_2(\Gamma')$ の **echelon 基底**(VW/Klug 方式・pivot は機械出力として記録し手で選ばない)。⚠ §8 U-3 の但し書きを読むこと。
- `target_labelling`: **自由**(§3.2 で inert と証明)。engine の既定 $\varphi(z_a)=0,\varphi(z_b)=1,\varphi(z_c)=\infty$ をそのまま使う。**PILOT-1 の TARGET_SIDE_LABEL_WARNING は本番では発生しない。**

---

## §2 S1 — 標的の凍結(機械転記+最小の厳密計算)

### 2.1 出所と機械転記

| 項目 | 値 |
|---|---|
| 原本 | `scratchpad/BelyiDB_repo/belyi_db/9/9T27-[9,9,9]-9-9-9-g4.m` |
| sha256 | `26bc39a21b1936b583bcf30e449c8a9d898e54b0ad5fbbe95784050d1b242473`(**sha16 `26bc39a21b1936b5`**) |
| 転記器 | `scratchpad/pilot2_s1_parse_v1.py`(sha16 `cd835afe65e3321f`)— 正規表現+項パーサ。**置換を手で打っていない**(バックスラッシュ付きリスト = 群生成子、裸のリスト = 列要素、で機械的に判別) |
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

⟹ 保存規約は PILOT-1 の genus-0 エントリと同一。**T-a/T-b はこの保存形式では準同型ですらない**(PILOT-1 便5 と同じ理由)。
(KMSV Example 5.27 の印字三つ組でも $\sigma_\infty\sigma_1\sigma_0=\mathrm{id}$ を機械確認 — §3.4。**3 例目の独立確認**。)

### 2.3 (ii) 群・推移性・種数

```
G_ORDER 504     G_IS_PSL28 true     G_TRANSITIVE true     G_PRIMITIVE true     G_SIMPLE true
CYCLE_TYPES [[9],[9],[9]]     ORDERS [9,9,9]
RH_2g_minus_2 = -2*9 + 3*(9-1) = 6     =>  GENUS 4      (DB の Genus フィールドと一致)
AUT_DESSIN = C_{S_9}(G) = 1
```
Riemann–Hurwitz は $2g-2=-2d+\sum_i(d-\#\text{orbits}(\sigma_i))$ で機械計算。**$\mathrm{Aut}$(dessin)$=1$** は下流(§3.3 の定義体=モジュライ体)の前件。

### 2.4 passport の構造と **census との対応**

```
N_GENERATING_TRIPLES 9072        (order-9 三つ組は 9576、うち非生成 504 = トーラス内)
N_REFINED_PASSPORTS 18           RIGIDITY_ALL_ONE true   (各 refined passport ちょうど 504 本 = 1 G-軌道・安定化群自明)
N_S9_OF_G_ORDER 1512 (= PGammaL(2,8))     N_DESSINS (S_9 共役類) 6      <- DB の Size=6 と一致
```
> **★ 訂正(札 1 §1.8)**: 「passport $[9,9,9]$ の類は $N_{S_9}$ 同時共役で 9 個、$G$ 同時共役で 27 個」は**誤り**。正しくは **$G$ 共役 18・$S_9$ 共役 6**。27 は「位数 9 の類 3 つの順序三つ組の総数」であって実現する組合せは 18(9 組は構造定数 0)。

**census 側**(producer `search/drophunt_checker_producer_v2.g` L79-82 の構成をそのまま再実行):
$S=\begin{pmatrix}1&0\\1&1\end{pmatrix},T=\begin{pmatrix}4&3\\1&5\end{pmatrix}$ over $\mathbb F_8$、$W=ST^{-1}$、$\bar X=W^2$、$\bar Y=S^{-1}\bar XS$。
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
> **DB の見出し `BelyiDBPermutationTriple` は passport member #3 と同一であり(機械確認)、我々の標的ではない。** それを使うと passport 内の**別の dessin**(別の曲線)を計算することになる。
> 標的は **member #2** — 内在的特徴づけは **「3 つの局所モノドロミーが $G$ で互いに共役な唯一の member」**(類のラベル付け規約にも parser の並び順にも依存しない)。
> **標的三つ組(工房順序 $xyz=\mathrm{id}$・機械出力の転記)**:
> ```
> x = [2,9,5,8,4,7,1,6,3]   y = [3,4,8,9,2,1,5,7,6]   z = [8,3,7,1,6,2,4,9,5]     (像リスト)
> ```
> (= `P2Passport[2]` の反転。$z$ は DB が全 member に共通に置いた $\lambda_1$。)
> 実装は `pilot2_s1_triple_v1.g` の `P2Passport[2]` を**プログラムで**反転して使い、起動時に (i) $xyz=\mathrm{id}$ (ii) 3 成分が $G$ 共役 (iii) $\langle x,y\rangle$ の位数 504 を assert すること。**あるいは census 側 $(\bar X,\bar Y)$ から直接始めてもよい**(§2.4 の共役子 $c$ で相互に移れる)。

---

## §3 S2 — 標識固定の事前凍結(**第一課題・裁定 1796**)

### 3.1 census 意味論アンカー(数値計算開始前に凍結)

> **アンカー A**: 標的は「モノドロミー三つ組が $(\bar X,\bar Y,(\bar X\bar Y)^{-1})$ である次数 9 の Belyi 被覆」。工房規約 $xyz=1$ の下で **$\bar X$ が 0 の上・$\bar Y$ が 1 の上・$(\bar X\bar Y)^{-1}$ が $\infty$ の上**。
> 根拠は **census 側の凍結規約のみ**(roof 窓の degree-9 ブロックが $F_2\twoheadrightarrow PSL(2,8)$ であるという工房の読み・札 1 §1.8)。**外部 DB の慣習は根拠にしない。**

⚠ **アンカー A の身分の正直な申告**: PG-1(札 1 §1.4)が確定させたとおり、producer は「monodromy」とも書いていない。$(\bar X,\bar Y)$ は $PB_3$ の像であり、$F_2=\pi_1$ の標準生成対としての読みは**工房の解釈**である(実測: $\bar X\bar Y\bar X\ne\bar Y\bar X\bar Y$ なので braid 対ではない)。**この解釈の当否は本 pilot では判定しない。** 判定しなくてよい理由が §3.2 である。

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

> **理由(証明)**: member #2 の refined passport は $(C,C,C)$ 型(3 成分が同一の $G$-類)。$S_3$ 張り替えは ordered class triple を置換するだけなので $(C,C,C)$ は不変、鏡映は $C^{-1}=C$(機械確認)ゆえ不変。**rigidity(各 refined passport に $G$-軌道がちょうど 1 つ・§2.4)より、同じ refined passport の三つ組は互いに $G$ 共役**。∎

**⟹ 凍結宣言(S2 の答え)**:
1. **標的側ラベルの選択は不要**。engine の既定ラベル($\varphi(z_a)=0$ 等)をそのまま使ってよい。PILOT-1 便5 の「6 通りの張り替えを厳密因数分解で絞る」手続きは**本番では実行しない**(実行しても 6 通りすべてが通る = 判別力ゼロ)。
2. **アンカー A の向き(R1–R4)の当否は下流に影響しない**。
3. **残存する真の曖昧 = なし。分岐簿記は不要。**
   ただし形式は定義しておく(§3.5 の破壊対照で使うため): `label_branch := {rho in S3, mirror in {0,1}}`、既定 `(id, 0)`。全 12 分岐が同じ dessin に落ちることは §2 の機械出力が証明済み。
4. ⚠ **inert なのは「どの dessin か」まで**。方程式そのものは、張り替えごとに $X$ の自己同型 $h_\rho$ による座標変換の分だけ変わりうる(§3.4 の $\mathrm{Aut}(X)\supseteq S_3$)。基底の取り方(GL_4)の自由度と合わせ、**出力は $X$ の同型類と $\varphi$ の同値類まで**が一意である。

### 3.3 ★ 定義体 — 札 1 §1.8 の訂正と**新しい事前予言**

**札 1 §1.8 の論法の欠陥**: 「$C$ の $(\mathbb Z/9)^\times$ 内の安定化群 $=\{\pm1\}$ ⟹ 定義体 $=\mathbb Q(\zeta_9)^+$」は、**$G$-被覆(= 種数 169 の Galois 閉包を $G$-作用込みで見た対象・$G$ 共役で分類)**についての rigidity 判定である。我々の標的は**単なる被覆(mere cover)= 次数 9 の dessin**であり、その分類は **$S_9$ 共役**(同値には $\mathrm{Aut}(G)$ のねじれが入る)。$PSL(2,8)$ ではこの差が効く。

**機械が示した鍵の事実**:
```
PARTITION_by_S9normaliser  == PARTITION_by_powermap_n2      (PARTITIONS_EQUAL true)
POWERMAP n=8 (= -1) は refined passport 上で恒等
```
すなわち 18 個の refined passport 上で、**$N_{S_9}(G)=P\Gamma L(2,8)$ による融合の分割**と、**分岐巡回論法(Fried の BCA)が与える Galois 作用($n$ 乗写像)の軌道分割**が **完全に一致**する(どちらも 3 個ずつの 6 ブロック)。

> **判定(証明・dessin レベルの直接形 — こちらが最短で、$G$-被覆を経由しない)**:
> dessin $D$ の不変量として「**その refined passport が属するブロック**」(= 上の 6 分割のどれか)を取る。これは 6 個の dessin を**完全に分離する**(18 $G$-軌道 → 6 ブロック、各ブロックがちょうど 1 dessin)。分岐巡回論法(Fried の BCA)は、$\chi(\sigma)=n$ なる $\sigma\in G_{\mathbb Q}$ が $D$ の refined passport を $n$ 乗写像で送ることを言う — ただし単なる被覆では $\mathrm{Aut}(G)$ のねじれを法として。**$n$ 乗写像も $\mathrm{Aut}(G)$ の作用も、どちらも同じブロック分割を与える**(機械: `PARTITIONS_EQUAL true`)⟹ $D^\sigma$ と $D$ は同じブロック ⟹ **$D^\sigma=D$** ⟹ **モジュライ体 $=\mathbb Q$**。∎
> **定義体への昇格**: $\mathrm{Aut}$(dessin)$=C_{S_9}(G)=1$(§2.3)。**「自己同型が自明な単なる被覆は、そのモジュライ体上で定義される」**という標準定理により、定義体も $\mathbb Q$。
> ⚠ **申告**: この最後の定理は**正典外の一般知識からの引用**であり、本工房の papers/ には出典を確認していない(§8 の【文献要請】に副次項目として登録)。P-FIELD の**モジュライ体 $=\mathbb Q$** の部分は上の証明で閉じており、この定理に依存しない。
> **付随**: $G$-被覆(種数 169 の Galois 閉包を $G$-作用込みで見た対象)のモジュライ体は $\mathbb Q(\zeta_9)^+$(degree 3)のままで、これは札 1 §1.8 が正しく計算していた対象である。$\mathbb Q\subset\mathbb Q(\zeta_9)^+$ で矛盾しない。

**⟹ 事前予言 P-FIELD(反証可能・登録)**: **標的の $(X,\varphi)$ は $\mathbb Q$ 上定義される。L7′ の代数認識は $\mathbb Q$ で閉じる。**
反証条件: $\mathbb Q$ での LLL 認識が失敗し `3.3.81.1` で成功したら、P-FIELD は反証され札 1 §1.8 が正しかったことになる(その場合も PILOT-2 は続行可 — fallback を実装に含める)。

### 3.4 ★ 判定法の**両側較正**(この論法は本番の主要ゲートなので、既知解 2 例で試験した)

| 較正 | 対象 | 機械出力 | 予言 | **既知の答え** | 判定 |
|---|---|---|---|---|---|
| **CAL-A** | PILOT-1 標的 `9T27-[7,2,3]-711-22221-333-g0`(sha16 `69a2118d5b792b65`) | 生成三つ組 1512・位数 7 の類 3 個・refined passport 3 個(各 rigid)・$N_{S_9}=1512$・**dessin 1 個**・`DB Size=1`・power map $n=2$ が 3 類を巡回 | 次数 **1**($\mathbb Q$) | **$\mathbb Q$**(LMFDB 公開・PILOT-1 便5 で 20/20 厳密再現) | **PASS** |
| **CAL-B** | **KMSV Example 5.27**(印字 pp.49–51): $(7,7,7)$ 三つ組・$PSL(2,7)=GL(3,2)$ の 7 点作用・種数 3 | 生成三つ組 336・位数 7 の類 2 個・refined passport $\{(1,1,1),(2,2,2)\}$(各 rigid)・**$N_{S_7}(G)=168=|G|$(外部自己同型は $S_7$ 内に実現されない)**・dessin **2 個**・power map $n=3$ が 2 類を交換 | 次数 **2** | **$\mathbb Q(\omega),\ \omega=\frac{-1+\sqrt{-7}}2$**(KMSV が四次曲線と $\varphi$ を明示) | **PASS** |

> ⟹ **判定法は恒真ではない**: CAL-B では次数 2 を、CAL-A と本番では次数 1 を出す。両者の差は **「monodromy 群の外部自己同型が周囲の対称群の中に実現されているか」** の 1 点(本番 $PSL(2,8)\subset S_9$ では Frobenius が $P^1(\mathbb F_8)$ を保つので実現される。$GL(3,2)\subset S_7$ では双対性が点と直線を入れ替えるので実現されない)。**この差を機械が自分で検出している**ことが較正の中身である。
> `B_REL_sis1s0 true` — KMSV Example 5.27 の印字三つ組も $\sigma_\infty\sigma_1\sigma_0=\mathrm{id}$。§1.2 の規約の 3 例目の確認。

### 3.5 ★ 副産物 — $\mathrm{Aut}(X)$ と商の構造(**G-5 代替の骨格**)

**補題 AUT.** $\mu\in S_3\subset\mathrm{PGL}_2(\mathbb C)$($\{0,1,\infty\}$ の置換)に対し $\mu\circ\varphi\cong\varphi$(§3.2)ゆえ、$\varphi\circ h_\mu=\mu\circ\varphi$ なる $h_\mu\in\mathrm{Aut}(X)$ が**一意に**存在し、$\mu\mapsto h_\mu$ は単射準同型。⟹ $\mathrm{Aut}(X)\supseteq S_3$。
(一意性: $\varphi h=\varphi h'$ なら $hh'^{-1}\in\mathrm{Aut}(\varphi)=C_{S_9}(G)=1$。単射性: $h_\mu=\mathrm{id}\Rightarrow\mu=\mathrm{id}$。)

**機械が返した実現元**(標的 member について):
```
CYCLIC_RELABEL_CONJUGATOR       (1,3,4)(2,5,7)(6,8,9)  in G, 位数 3, cycle type [3,3,3], 不動点 0
TRANSPOSITION_RELABEL_CONJUGATOR (1,6)(2,8)(3,5)(4,9)  in G, 位数 2, cycle type [2,2,2,2,1], 不動点 1
```

**補題 FREE.** $h_\mu$($\mu$ = 3 次巡回)の不動点は $\mathrm{Fix}(\mu)\subset\mathbb P^1$(2 点・$\{0,1,\infty\}$ の外)の上にしかなく、その各ファイバー(9 点)上での作用は上記の $[3,3,3]$ 元 ⟹ **不動点 0 個 = $C_3=\langle h_\mu\rangle$ は自由に作用**。RH より **$X\to X/C_3$ は不分岐・$X/C_3$ は種数 2**。
(「ファイバー上の作用が $G$ の元である」根拠: 共役子は $N_{S_9}(G)$ に入り、かつ 3 類すべてを保つので $G$ に入る。機械は `in_G true` を返した。)

**補題 NONHYP.** **$X$ は超楕円でない。** 証明: 超楕円なら対合 $\iota$ は $\mathrm{Aut}(X)$ の中心元。$h_\mu$(位数 3・自由)は $\mathbb P^1=X/\iota$ 上に位数 3 の $\bar h$ を誘導($\bar h=\mathrm{id}$ なら $h_\mu\in\langle\iota\rangle$ で矛盾)。$\bar h$ の不動点 $q\in\mathbb P^1$ の逆像は 1 点(Weierstrass 点)か 2 点。1 点なら $h_\mu$ がそれを固定して自由性に矛盾。2 点なら位数 3 の元が 2 元集合に作用するので両方固定、やはり矛盾。∎

**同様に**: $h_\tau$($\tau$ = 互換)の不動点は 2 個($\mu_\tau$ が固定する分岐点の上の全分岐点 1 個 + もう 1 つの固定点の上の 1 個 = $[2,2,2,2,1]$ の不動点)⟹ **$X/C_2$ は種数 2**。$X\to X/S_3$ は 3 つの対合の不動点計 6 個(2 軌道)で分岐 ⟹ **$X/S_3$ は種数 1**。

**Chevalley–Weil**(不分岐 $C_3$・$g'=2$): $H^0(X,\Omega)\cong\mathbb C_{\rm triv}\oplus\mathbb C[C_3]$ ⟹ **$C_3$ 固有値重複度 $(\mathrm{triv},\chi,\chi^2)=(2,1,1)$**。

---

## §4 S3 — 層計画とゲート

### 4.0 層の一覧(PILOT-1 からの差分を明示)

| 層 | 内容 | PILOT-1 からの変更 | 便 |
|---|---|---|---|
| **L1′** | 三角群 $\Delta(9,9,9)$ の $2\times2$ 実行列生成子 | パラメータ差替のみ(**要注意**: $a=b=c$ 全同) | 1 |
| **L2′** | 三つ組 → $\Gamma'\backslash\Delta$ の次数 9 置換表現・コセットグラフ | **標的三つ組が member #2**(§2.4 の罠) | 1 |
| **L3′** | 凧形 FD(9 枚のコピー)・辺ペアリング | 同上・面積は $12\pi$(§4.1) | 1 |
| **L4′** | FD reduction($\gamma\in\Gamma'$ と コピー index を返す)+ **$\rho$ の実測** | **$\rho$ が本番最大の費用要因**(§4.1) | 1 |
| **L5′** | $S_2(\Gamma')$ の数値基底($\dim=4$)+ 次元走査 | **重み 2**(PILOT-1 は $k=12$)。次元指紋は弱い(§4.2) | 2 |
| **L6′** | **標準埋め込み(新規・本丸)**: $\mathrm{Sym}^2/\mathrm{Sym}^3$ の関係式・超楕円判別・$Q\cap C\subset\mathbb P^3$ | **PILOT-1 に存在しない層** | 4 |
| **L7′** | $\varphi$ の因子指定による構成 + 代数認識($\mathbb Q$ 一次・cubic field を fallback) | 種数 0 の $P(x)/R(x)$ を置換 | 5 |
| **L8′** | 分岐構造の突合(G-6′) | 因子計算で | 5–6 |
| **CAL** | **KMSV Example 5.27 の再現**(公開解あり) | **新規・G-5 の代替本体** | 3 |

### 4.1 L1′–L4′ — 全同 $(9,9,9)$ と費用模型

**(a) 凧形は全同ケースでも退化しない(検討結果)**。engine の凧形は $z_a=i$、$z_b=t\,i$(虚軸上)、$z_c=x+iy$、および虚軸に関する鏡映で作る四辺形。双曲余弦定理
$$\cosh d(z_a,z_b)=\frac{\cos(\pi/a)\cos(\pi/b)+\cos(\pi/c)}{\sin(\pi/a)\sin(\pi/b)}$$
は $a=b=c=9$ で $\cosh d=\dfrac{\cos^2 20^\circ+\cos 20^\circ}{\sin^2 20^\circ}=15.58166\ldots$、$d=3.438214\ldots$、$t=e^{d}=31.13123\ldots$ と**有限で非退化**。$a=b$ による特異化はない(虚軸鏡映は常に $z_a,z_b$ を固定するので、$a=b$ でも構成は同じ)。**代替 FD は不要。**
> **★ この公式自体の較正**: 同じ式に PILOT-1 の $(a,b,c)=(3,7,2)$ を入れると $\cosh d=1.198879$、$t=1.860173$。**PILOT-1 便2 が凍結した凧形パラメータ $\mu=1.86017$ と一致**(便5 cert の記載値)。⟹ 本 spec が使う凧形公式は既存資産と同一物である(手計算・実装で再確認すること)。

⚠ ただし $|w(z_b)|=\frac{t-1}{t+1}=0.937757\ldots$(PILOT-1 は 0.301)。**$z_b$ が円板のかなり外側に来る** — 級数評価点として使うときは収束半径の確認が要る(G-2′-e)。

**(b) 面積(CV-9 注意点)**。三角形 $=\pi(1-3/9)=\frac{2\pi}3$、**凧形(=三角形 2 枚)$=\frac{4\pi}3$**、**FD$(\Gamma')=9\times\frac{4\pi}3=12\pi$**。Gauss–Bonnet $2\pi(2g-2)=2\pi\cdot6=12\pi$ と**一致**(独立検算)。
⚠ **PILOT-1 の `[G3-e] area(FD)=9×π/42=3π/14` は 2 倍だけ小さい**(正しくは $3\pi/7$、Gauss–Bonnet: $2\pi(-2+\frac67+\frac67+\frac12)=\frac{3\pi}7$)。PILOT-1 では G3-e は candidate scaffolding のまま使われなかったので実害はなかったが、**本 spec では 2 枚換算を明示的に凍結する**。

**(c) ★ 費用模型(本番最大のリスク)**。VW の打切り次数は $N\approx\dfrac{\ln(10^{-D})}{\ln\rho}=\dfrac{2.3026\,D}{-\ln\rho}$。FD 面積が PILOT-1 の 28 倍(1.35 → 37.7)なので $\rho$ は 0.56 から大きく上がる。
- **厳密下限**: 双曲円板(ユークリッド半径 $r$)の面積は $\dfrac{4\pi r^2}{1-r^2}$。$\ge12\pi$ より $r^2\ge\tfrac34$ ⟹ $\boxed{\rho\ge\sqrt3/2=0.8660}$(FD がどんな形でも越えられない下限)。
- **外挿**: PILOT-1 は $\rho=0.55$ で FD 面積 $3\pi/7=1.346$ ⟹ 外接円板の面積は FD の **4.05 倍**。同じ比を仮定すると $\dfrac{4\pi r^2}{1-r^2}=4.05\times12\pi$ ⟹ $\rho\approx0.961$。
- 見積: $\rho=0.93\Rightarrow N(D{=}20)\approx630$;$\rho=0.95\Rightarrow900$;$\rho=0.96\Rightarrow1130$;$\rho=0.97\Rightarrow1510$。
- 行列は $(1.3N)\times N$ の `Complex{BigFloat}`。$N=1000$ で約 130 MB(256 bit)、MGS は $O(MN^2)\sim1.3\times10^9$ BigFloat 演算 ⟹ **8GB には載るが単発 10 分を超える公算**。
- **[G-3′-ρ](便1 の出口)**: $\rho$ を実測(400 点無作為 + 凧形コピーの頂点 + 実使用行)し、上式で $N(D=15/20/30)$ と行列サイズ・演算量を**報告**する。判断は司令塔。
- **加速路 A-1(事前設計・トリガー付き)**: §3.5 の自由 $C_3$ を使う。$\Gamma'\lhd\Gamma_3\subseteq N(\Gamma')$、$[\Gamma_3:\Gamma']=3$、**余面積 $4\pi$**。同じ 4.05 倍外挿で $\rho\approx0.8955$(厳密下限 $1/\sqrt2=0.7071$)⟹ $N(D{=}20)\approx420$、**$N$ が約 2.7 倍・MGS 演算量が約 20 倍小さくなる**。
  $S_2(\Gamma')=\bigoplus_{j=0,1,2}S_2(\Gamma_3,\chi^j)$、次元は Chevalley–Weil より $(2,1,1)$。**乗数系はスカラー**($\chi(\gamma)=\omega^{j}$)なので VW の関係式行列は自己同型因子に 1 個の定数を掛けるだけで済む。
  $\Gamma_3$ の生成には $\Delta(3,3,9)\supset\Delta(9,9,9)$(指数 3・面積比 $\frac{4\pi/3}{2\pi\cdot(1-\frac13-\frac13-\frac19)}$ で確認)の行列と、§3.5 の共役子 $(1,3,4)(2,5,7)(6,8,9)$ を使ったコセット追跡が要る(新規実装 = 中規模)。
  **VW 前提の確認(導出済)**: $\Gamma_3\cap\Delta(9,9,9)=\Gamma'$($N_{\Delta}(\Gamma')/\Gamma'\cong N_G(H)/H=1$、$H$ = 位数 56 の Borel は $PSL(2,8)$ で自己正規化的)ゆえ $\Gamma_3\cap\langle\delta_a\rangle=\Gamma'\cap\langle\delta_a\rangle=1$ ⟹ **展開点 $p=z_a$ は $\Gamma_3$ でも正則**(VW の要求を満たす)。
  **トリガー**: 便1 の実測が $N(D{=}20)>1200$ を与えたら A-1 を先に実装する(司令塔裁定)。
  **A-1 のゲート**: 3 つの固有空間の次元が $(2,1,1)$、直和が直接計算した $S_2(\Gamma')$(低精度版)と一致。
- **venue**: 単発 10 分超が確定したら「最速経路」規律に従い GHA venue と比較する(裁定 = 司令塔)。ローカル背景実行は 10–12 分で無警告 kill される実測があるので **長時間計算は checkpoint+resume 必須**。

### 4.2 L5′ — $S_2(\Gamma')$ 基底(次元 4)

**軌道体符号(導出・再検算済)**: 分岐点上の点は $\sigma_i$ の巡回に対応し、長さ $\ell$ の巡回は位数 $9/\ell$ の点を与える。全巡回長が 9 ⟹ **位数はすべて 1 = 楕円点なし = $\Gamma'$ は捻れ自由**、$X$ は種数 4 の滑らかな曲線(機械: `GAMMA_TORSION_FREE true`)。
**次元(自分で再導出)**: $S_k(\Gamma')=H^0(X,\lfloor \tfrac k2K\rfloor)$。
$$\dim S_2=g=4,\qquad \dim S_k=\deg(\tfrac k2K)-g+1=3k-3=3(k-1)\quad(k\ \text{偶}\ \ge4).$$
指紋 $(k=2,4,6,8,10,12)\mapsto(4,9,15,21,27,33)$。
> ⚠ **正直な弱点**: この指紋は**単調な等差数列**であり、PILOT-1 の非単調指紋 $(0,0,1,1,2,2,1,1,2)$ に比べて**判別力が低い**。しかも passport 内の 6 個の dessin は**全部**同じ指紋を出す ⟹ **次元ゲートは「どの member か」を全く判別しない**。補償として次の 2 つを必ず走らせる:
> - **[G-4′-e] $\Delta$-形式の疎性**: $\dim M_6(\Delta(9,9,9))=1$(公式より $-(6-1)+3\lfloor6\cdot8/18\rfloor=1$)。この 1 次元は $S_6(\Gamma')$(15 次元)の中に埋まり、位数 9 の楕円点での展開は $b_n=0$ unless $n\equiv-k/2\equiv6\pmod 9$ ⟹ **1/9 の疎性**。PILOT-1 の part_D(1/3 疎性・比 7.5e-19)の 3 倍強い無入力構造確認。
> - **[G-4′-f] 破壊対照 MU-A′/MU-B′**(自己同型指数の符号反転・$\gamma\notin\Gamma'$)を PILOT-1 便4 と同じ形で必ず実施。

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

**超楕円分岐(設計はするが予測は非超楕円)**: 超楕円なら KMSV §5 の recipe($x=g/h$、$y=(dx/dw)/h$、$y^2+u(x)y=v(x)$、$\deg u\le g+1=5$、$\deg v\le 2g+2=10$)へ切替える。**その場合は補題 NONHYP が反証されたことになるので、まず補題の誤りを探し、司令塔へ即時上申する**(§6 の停止条件 W3 と併走)。

### 4.4 L7′ — $\varphi$ の構成と代数認識

**因子構造(全分岐・厳密)**: $\sigma_0,\sigma_1,\sigma_\infty$ がすべて 9-巡回 ⟹ 各分岐点の上に**点が 1 つだけ・分岐指数 9**。
$$\operatorname{div}(\varphi)=9P_0-9P_\infty,\qquad \operatorname{div}(\varphi-1)=9P_1-9P_\infty .$$
- **L7′-a**: $P_0=$ $w=0$ の像($=(f_1(0):\cdots:f_4(0))$、echelon pivot から直ちに)。$P_1,P_\infty$ は $z_b,z_c$ の $w$ 座標での級数評価(§4.1(a) の $|w(z_b)|\approx0.938$ に注意 — **収束・精度を [G-2′-e] で確認**)。
- **L7′-b**: $\varphi=A/B$($A,B\in H^0(3K)$)を、$\Delta$ 側の $\varphi$ 級数(KMSV (4.16))を使った線形系 $\varphi\cdot B-A\equiv0\ (\mathrm{mod}\ w^M)$ で解く。
  **核次元の予測(ゲート)**: 解空間は $\{(\varphi B,B):B\in H^0(3K-9P_\infty)\}$ で、$h^0(3K-9P_\infty)=18-9-4+1=\mathbf 6$($\deg=9>2g-2=6$ ゆえ非特殊)。
  ⚠ **表現の宣言義務**: $H^0(3K)$ を「$f_i$ の 3 次単項式 20 個」で表すと、$\mathrm{Sym}^3$ の関係式 5 本ぶんが $A$ 側・$B$ 側の両方に入り、**観測される核次元は $6+5+5=16$** になる。先に関係式を除して 15 次元の $H^0(3K)$ を作れば **6**。**どちらの表現を使うかを receipt で宣言し、対応する期待値を assert すること**(この取り違えは「核次元ゲートが落ちた」という誤報の典型源)。
- **L7′-c**: 正規化 = echelon 基底(機械出力の pivot を記録)。$\varphi$ の全体スカラーは **$\Delta$ 側($\kappa$ と (4.16))が既に固定している** ⟹ 「$\varphi-1$ が $9P_1$ でちょうど消える」は**押し付けない自由な検査**になる(G-6′-a)。
- **L7′-d**: **代数認識**。第一仮説 $\mathbb Q$(§3.3 P-FIELD)。fallback は `3.3.81.1` $=\mathbb Q[x]/(x^3-3x+1)$、$\alpha=2\cos(2\pi/9)$、基底 $[1,\alpha,\alpha^2]$(判別式 81 を機械で確認してから使う)。LLL は PILOT-1 便5 と同じ「最小分母 + ノイズ床は fit 診断から決める(答えから決めない)」規則。分母上界を記録。

**$\Delta$ 側の定数(本便で導出・実装は再計算して assert すること)**: KMSV (4.10) で $(a,b,c)=(9,9,9)$:
$$A=\tfrac12(1+\tfrac1a-\tfrac1b-\tfrac1c)=\tfrac49,\quad B=\tfrac12(1+\tfrac1a-\tfrac1b+\tfrac1c)=\tfrac59,\quad C=1+\tfrac1a=\tfrac{10}9 .$$
検算: $C-A-B=\tfrac19=\tfrac1b$ ✓、$B-A=\tfrac19=\tfrac1c$ ✓(PILOT-1 便5 の**訂正済**恒等式。印字 p.34 の $1/c$ は誤植)。
⚠ **$b=c$ ゆえ本番では誤植が見えない** — PILOT-1 の MU-K(誤 $\kappa$ で壊滅)型の対照は**そのままでは作れない**。代わりに MU-S′($\kappa$ の相対摂動に対する線形応答)を必ず走らせる(§4.5)。
$\varphi(w)=\sum_m c_m(w/\kappa)^{9m}$ は $w^9$ で疎(KMSV (4.16))。

### 4.5 G-5 の代替(公開解不在への対処)

| # | 代替 | 内容 | 格 |
|---|---|---|---|
| **G-5′-a** | ★ **CAL(便3)= KMSV Example 5.27 の再現** | $(7,7,7)$・$PSL(2,7)$・種数 3・**公開四次曲線と公開 $\varphi$ あり**・**cycle type 全同**(本番と同じ困難)・**定義体 $\mathbb Q(\sqrt{-7})$**(数体認識層も試験できる)。L5′/L6′/L7′ の**新層を公開解で較正する唯一の機会**。KMSV 印字 pp.49–51 の式と、宣言された echelon 正規化の下で突合 | **これが実質の G-5** |
| **G-5′-b** | **定義体の事前予言 P-FIELD = $\mathbb Q$** | §3.3。判定法は CAL-A/CAL-B で両側較正済(§3.4)。$\mathbb Q$ で 認識成功 ⟹ 的中。cubic field でしか成らなければ**反証** | 予言(反証可能) |
| **G-5′-c** | **構造予言の束**(すべて標準模型の上で機械判定可能) | (1) $\ker\mathrm{Sym}^2=1$(非超楕円・補題 NONHYP)(2) $\ker\mathrm{Sym}^3=5\supset Q\cdot H^0(K)$(3) $\exists A\in\mathrm{PGL}_4$ 位数 3 で $A^*Q\propto Q,\ A^*C\propto C$ かつ $\{P_0,P_1,P_\infty\}$ を巡回・**$A$ の $\mathbb C^4$ 上の固有値重複度 $(2,1,1)$**(Chevalley–Weil)(4) 位数 2 の $B\in\mathrm{PGL}_4$ も同様に存在し $S_3$ を生成 (5) $X/C_3$ 種数 2・$X/C_2$ 種数 2・$X/S_3$ 種数 1 (6) $\operatorname{div}(\varphi)=9P_0-9P_\infty$・$\operatorname{div}(\varphi-1)=9P_1-9P_\infty$ (7) $h^0(3K-9P_\infty)=6$ | 予言(証明つき) |
| **G-5′-d** | **CPŠ 明示行列との突合**(札 1 §1.9) | CPŠ の $PSL(2,8)$ 明示生成行列から**独立第二系統**で三つ組を作り、$S_9$ 同時共役で **member #2(equilateral)** に落ちるかを検査。⚠ **群論レベルの裏取りであって方程式の裏取りではない**(honest scope)。⚠ CPŠ の $D=0$ 退化ケースに注意 | 補助 |
| **G-5′-e** | **G-6′ = 分岐の突合** | $\varphi,\varphi-1,1/\varphi$ の零点因子の重複度多重集合がすべて $\{9\}$、分岐が $\{0,1,\infty\}$ の上のみ | 必須 |
| **G-5′-f** | 【文献要請】**$X/S_3$ は $\mathbb Q$ 上の楕円曲線**(予言・§3.5)⟹ $j$ 不変量・導手を計算して LMFDB 照合 | 完全に外部の独立オラクル。司令塔経由 | 任意・強い |

### 4.6 破壊対照(**PILOT-1 レパートリー + genus-4 固有の新設**)

| # | 変異 | 期待 | 備考 |
|---|---|---|---|
| MU-A′ | 自己同型指数 $j^k\to j^{-k}$ | 次元予測が壊れる | PILOT-1 便4 から継承 |
| MU-B′ | $\gamma\notin\Gamma'$ を混ぜる($\delta_a$ 倍) | 次元予測が壊れる | 同上 |
| MU-4′ | held-out をフィットに混ぜる | ゲートが**誤って通る**ことの確認 | 半径集合分離で構造的に防止 |
| MU-S′ | $\kappa$ を相対 $10^{-3},10^{-6},10^{-9}$ 摂動 | 残差が**線形**に応答(⟹ $\kappa$ の何桁を pin しているかの定量) | **MU-K の代替**($b=c$ ゆえ誤植対照は作れない) |
| **MU-P″(新設)** | **passport の別 member(例 #1・rp $(C_1,C_3,C_2)$ 型)を $\Gamma'$ に入れる** | **次元ゲートは通ってしまう**(6 member すべて同符号)。落ちるべきは **G-5′-c(3): 位数 3 の $\mathrm{PGL}_4$ 対称性が存在しない**(その member は張り替え不変でない) | **本番でどのゲートが member を判別しているかの実証。必須。** |
| **MU-Q′(新設)** | $S_2(\Gamma')$ の基底を無作為 $\mathrm{GL}_4$ で取り替える | $Q,C$ の係数は変わるが、**階数・$\ker$ 次元・商の種数・$\mathrm{Aut}$ 構造は不変**(intrinsic 量の検出) | PILOT-1 の MU-M(source Möbius)の後継 |
| **MU-H′(新設)** | 超楕円判別器を CAL(Ex 5.27・種数 3・非超楕円)に当てる | **超楕円と誤判定しない**ことの確認 | 判別器の較正 |
| MU-1′ | T-a/T-b 入替 | **空虚(vacuous)と事前宣言**: §2.2 より準同型ですらない | PILOT-1 便5 と同じ正直申告 |
| MU-P′ | 標的ラベルの張り替え | **空虚(vacuous)と事前宣言**: §3.2 で inert を証明 | 事前に宣言しておくこと(事後の言い訳にしない) |

---

## §5 較正ゲート(層ごと・すべて機械判定)

> **原則**: 各層は次の層に渡す前に自層のゲートを通す。落ちたらその場で停止し、下流を汚さない。

### G-1′ 三つ組とコセット(L1′–L2′)— **本便で先行実施済**
- `[G1′-a]` cycle type $=([9],[9],[9])$ ✔(§2.3)
- `[G1′-b]` 保存 relator $\lambda_3\lambda_2\lambda_1=\mathrm{id}$ ✔(2 実装一致・§2.2)
- `[G1′-c]` 群位数 504・推移的・原始的・単純 ✔
- `[G1′-d]` GAP↔Julia 往復(置換として一致)— **便1 で実施**
- `[G1′-e]` RH: $2g-2=6$、$g=4$ ✔
- `[G1′-f]` **標的は member #2**(3 成分が $G$ 共役)を assert ✔(§2.4)
- `[G1′-g]` $C_{S_9}(G)=1$ ✔

### G-2′ 三角群(L1′)
- `[G2′-a]` $\delta_0^9=\delta_1^9=\delta_\infty^9=I$(射影的に)
- `[G2′-b]` $\delta_\infty\delta_1\delta_0=I$(射影的に)
- `[G2′-c]` トレースが $2\cos(\pi/9)$ の理論値と一致
- `[G2′-d]` **三角形面積 $=2\pi/3$、凧形 $=4\pi/3$**(2 枚換算を明示)
- `[G2′-e]` $|w(z_b)|=(t-1)/(t+1)$ を実測し $\approx0.938$、$t=e^{d}$、$\cosh d\approx15.581$ と一致

### G-3′ FD reduction(L4′)— **最難層につき最も厚く**
- `[G3′-a]` 冪等性 `red(red(z))=red(z)`
- `[G3′-b]` $\gamma\in\Gamma'$ の**厳密**判定(置換語がコセット 1 を固定)。失敗 0 件
- `[G3′-c]` $\Gamma'$ 同変性 `red(γ'z)` と `red(z)` が同じコピー index
- `[G3′-d]` 辺ペアリングの閉性
- `[G3′-e]` **FD 面積 $=12\pi$**、Gauss–Bonnet $2\pi(2g-2)=12\pi$ と一致(**2 系統の独立計算**)
- `[G3′-f]` 停止性(反復上限内)
- **`[G3′-ρ]` $\rho$ の実測 + 費用模型の報告(便1 の出口・§4.1(c))**
- `[G3′-g]` VW (12) の自己同型因子恒等式 $|j(\gamma^{-1},z)|^2\mathrm{Im}(z_{\rm red})=\mathrm{Im}(z)$

### G-4′ 冪級数基底(L5′)
- `[G4′-a]` **held-out 残差**(半径集合分離。必須)
- `[G4′-b]` 次元 $=(4,9,15,21,\ldots)$(⚠ 判別力は低い・§4.2)
- `[G4′-c]` 核次元の rank gap(pivot 帯の空白を報告)
- `[G4′-d]` 打切り $N$ と作業精度を上げたときの低次係数の安定性
- **`[G4′-e]` $\Delta$-形式の $w^9$ 疎性**($k=6$・$n\equiv6\bmod9$・比を報告)
- `[G4′-f]` MU-A′/MU-B′ で予測が壊れること

### G-5-CAL(便3・**公開解との突合**)
- `[CAL-a]` Ex 5.27 の三つ組から $\Gamma$(指数 7)を作り、$\dim S_2=3$、種数 3 を再現
- `[CAL-b]` 標準埋め込み = 平面四次曲線(genus 3)を計算し、**KMSV 印字の四次式と、宣言した正規化の下で一致**
- `[CAL-c]` 係数が $\mathbb Q(\omega)$、$\omega=\frac{-1+\sqrt{-7}}2$ で認識される(数体 LLL の較正)
- `[CAL-d]` KMSV 印字の $\varphi(x,y)=\dfrac{p_2(y)x^2+p_1(y)x+p_0(y)}{44(y-\omega)^7}$ の因子構造 $7(1:0:0)-7(0:\omega:1)$ を再現
- `[CAL-e]` MU-H′(超楕円判別器が誤判定しない)
- **落ちたら本番の L6′/L7′ へ進まない**(§6 の W2)

### G-6′ 検証(L8′)
- `[G6′-a]` $\varphi$ の零因子の重複度多重集合 $=\{9\}$、$\varphi-1$ も $\{9\}$、極も $\{9\}$
- `[G6′-b]` 分岐が $\{0,1,\infty\}$ の上のみ
- `[G6′-c]` **$S_3$ 対称性**: 位数 3・位数 2 の $\mathrm{PGL}_4$ 元が存在し $(Q,C)$ を保ち $\{P_0,P_1,P_\infty\}$ を置換。位数 3 元の固有値重複度 $(2,1,1)$
- `[G6′-d]` 商曲線の種数($X/C_3=2$, $X/C_2=2$, $X/S_3=1$)を標準模型上で再現
- `[G6′-e]` MU-P″・MU-Q′ の結果

---

## §6 S4 — 便割りと撤退条件(**事前登録**)

| 便 | 内容 | **出口(1 行)** |
|---|---|---|
| **便 1** | §1 の規約凍結 + L1′–L4′(双曲層)+ $\rho$ 実測 | **G-3′ 全項 PASS かつ [G3′-ρ] の費用模型が報告されている** |
| **便 2** | L5′($S_2(\Gamma')$ 基底 $\dim4$・次元走査・$\Delta$ 側 $A,B,C,\kappa$) | **G-4′-a/c/d/e PASS(held-out 残差が $N$ とともに単調減少)** |
| **便 3** | **CAL: KMSV Example 5.27(種数 3)の L5–L7 を通し公開解を再現** | **[CAL-b] と [CAL-c] PASS(公開四次式と $\mathbb Q(\omega)$ 認識)** |
| **便 4** | L6′(本番の標準埋め込み・超楕円判別・$Q\cap C$) | **$\ker\mathrm{Sym}^2$ が明確な rank gap つきで $1$(または $3$)と決まる** |
| **便 5** | L7′($\varphi$ の因子構成・fit・代数認識)+ G-6′ | **P-FIELD の判定($\mathbb Q$ で認識成功 or 反証)** |
| **便 6** | G-5′-c/d/e の構造ゲート・破壊対照一式・cert | **G-6′-c/d PASS、破壊対照が判別力を示す** |
| (予備) | 精度/Newton 追い込み・A-1 加速路の実装 | 司令塔裁定で発動 |

**撤退条件(事前登録・司令塔裁定で発動)**
- **W1(便1)**: 実測 $\rho$ が $N(D{=}15)>3000$ を与え、かつ加速路 A-1 が 1 便で立たない ⟹ **停止**(「手段不足」として記録。札 1 の D 状態へ戻す)。
- **W2(便3)**: **CAL(公開解再現)が落ちる** ⟹ **停止**。新層(標準埋め込み・数体認識)が未較正のまま本番に進まない。
- **W3(便4)**: **標準埋め込み層で停滞** — $\ker\mathrm{Sym}^2$ の rank gap が不明瞭(1 でも 3 でもない/帯が空でない)、または $\ker\mathrm{Sym}^3\ne5$ ⟹ **停止して報告**(委嘱の「標準埋め込み層で停滞なら停止」)。
- **W4(便6 終了時)**: L7′ の代数認識が未達 ⟹ **完結**させ、数値解(高精度)+ 構造ゲート結果のみを資産とし、認識は **UNKNOWN として保存**(負の結果も一級)。
- **全体上限 = 6 便**(+予備 1)。中間停止は各便の出口条件による。

---

## §7 S5 — 規律

1. **値の手写し禁止**。cert の全数値は機械生成(`machine_output_only: true`)。本 spec の §2/§3 の数値も、生成器(§9)の出力からの転記であり、パスと sha16 を併記した。
2. **cert 書式** `pilot2-benN/v1`(PILOT-1 の cert 構造を踏襲: FINAL_VERDICT / part_* / not_reached / generated_by / grade)。`not_reached` を必ず書く。
3. **8GB RAM**。GAP は `gap.ps1`(`-o 2g`)経由。Julia の大行列は §4.1(c) の見積を超えないこと。
4. **単発実行は数分以内**を目標。10 分超が見込まれたら venue 比較(GHA)を司令塔に上申。**背景実行は 10–12 分で無警告 kill される実測がある** ⟹ checkpoint+resume driver 必須。
5. **停止の誠実さ**(PILOT-1 便3 水準): 落ちたらその場で止め、下流を汚さない。撤退条件に触れたら**自分で発動を申告**する。
6. **Sol 不介入**(本 pilot は工房内で完結)。
7. **格の語法**: 「検証(verified)」は Lean に予約。本 pilot が出せるのは **candidate** と、二系統一致した箇所の **cross-checked** のみ。**「genuine」「証明した」を有限深度の PASS から言わない。**
8. **事前登録の不変**: §1 の規約・§3 の予言 P-FIELD・§4.3 の $\ker$ 予測・§4.6 の空虚宣言(MU-1′/MU-P′)は**計算開始前に凍結済**。後から変えない。変えるときは訂正表を作る。

---

## §8 UNKNOWN・未決点(一級・申告)

| # | 項目 | 決まる時期 |
|---|---|---|
| **U-1** | **実測 $\rho$**(本番最大の費用要因)。§4.1(c) の見積 0.93–0.97 は外挿であって測定ではない | 便1 [G3′-ρ] |
| **U-2** | **加速路 A-1 の実装コスト**($\Delta(3,3,9)$ の行列 + $\Gamma_3$ のコセット追跡)。私は見積れない | 便1 の判断時 |
| **U-3** | **echelon 基底の係数が本当に定義体上にあるか**。KMSV Remark 5.3 は「Takeuchi の 85 個の**算術的**三つ組以外では係数の代数性は**知られていない**(経験的観察にすぎない)」と明言している。⟹ **【文献要請】**(下記)。それまで L7′ の代数認識は「成功したら儲け」の位置づけ | 文献 or 便5 の実測 |
| **U-4** | $Q$ の階数(4 = 滑らかな二次曲面 / 3 = 錐)。予測なし | 便4 |
| **U-5** | $\mathrm{Aut}(X)$ が $S_3$ ちょうどか、より大きいか | 便6(標準模型上で探索) |
| **U-6** | CAL(Ex 5.27)で KMSV の echelon 正規化を我々が再現できるか(彼らの正規化の細部は印字から完全には読めていない)。**ズレる場合は $\mathrm{PGL}_3$ 変換を挟んだ突合に落とす**(PILOT-1 の「規約 N」の類似) | 便3 |
| **U-7** | アンカー A(census の $(\bar X,\bar Y)$ を $\pi_1$ の標準生成対と読むこと)の当否 | **本 pilot では判定しない**(§3.2 により下流に影響しないため) |
| **U-8** | $P_1,P_\infty$ の $w$ 座標($|w(z_b)|\approx0.938$)での級数評価の精度 | 便5 [G2′-e] |

### 【文献要請】(規律 6 準拠)

- **困難の記述**: 我々の $\Gamma'\subset\Delta(9,9,9)$ について、$S_2(\Gamma')$ の echelon 基底の $w$ 展開係数が代数的(そして定義体上)であることの**先験的保証**が欲しい。KMSV Remark 5.3 によれば、これは $\Delta(a,b,c)$ が**算術的**三角群であるとき Shimura の定理から従う。
- **欲しい結果の型**: **Takeuchi(1977)の算術的三角群 85 三つ組のリスト**に、$(9,9,9)$ —— または同じ通約類に入る $(3,3,9)$・$(2,3,18)$ —— が**含まれるか否か**の一次資料での確認(1 行の事実確認)。
  - 補足: $\Delta(9,9,9)\lhd\Delta(3,3,9)$(指数 3)$\subset\Delta(2,3,18)$(指数 2)は面積比で確認できる($\frac{4\pi/3}{2\pi/9}=6$)。**算術性は通約類不変**なので、3 つのどれか 1 つが確認できれば十分。
  - 効用: 含まれれば **U-3 が消え、L7′ の代数認識が「定理に支えられた手続き」になる**。含まれなければ L7′ は経験的な観察のままで、G-5′-c(構造ゲート)の比重が上がる。
- **副次要請 1(§3.3 の最後の一歩)**: 「**自己同型群が自明な単なる被覆は、そのモジュライ体上で定義される**」という定理の一次出典(Coombes–Harbater 系 / Débes–Emsalem 系のいずれか、あるいは KMSV/Sijsling–Voight の survey 内の該当命題)。**私は一般知識から引いており、正典内で確認していない。** モジュライ体 $=\mathbb Q$ 自体は §3.3 の証明で閉じているので、これは「定義体」への昇格だけに要る。
- **副次要請 2(任意・G-5′-f)**: $X/S_3$ が $\mathbb Q$ 上の楕円曲線という予言が当たった場合、その $j$ 不変量から LMFDB 照合。

---

## §9 生成器と sha16(機械出力)

```
scratchpad/pilot2_s1_parse_v1.py            5423  cd835afe65e3321f   .m の機械転記 + Python 側 relator 検査
scratchpad/pilot2_s1_probe_v1.g             7405  bc5a967ab069b37c   S1 初回(census の類計算にバグ・v2 で修正)
scratchpad/pilot2_s1_probe_v2.g            11172  f99d3ca6b0b1ab01   S1/S2 本体(訂正版)
scratchpad/pilot2_s1_probe_v3.g             3820  d597dafdf4581e67   CAL-B(KMSV Ex 5.27)較正
scratchpad/pilot2_s1_triple_v1.g            1565  a4d0332b7385351e   生成物(標的の三つ組・passport)
scratchpad/pilot2_s1_triple_cal0_v1.g        653  cd74a3d1a4595483   生成物(CAL-A の三つ組)
scratchpad/pilot2_s1_parse_out.json         4370  0ae698f62dcb9c7c   出力
scratchpad/pilot2_s1_parse_cal0_out.json    1822  8f8fe720f65a4165   出力
scratchpad/pilot2_s1_probe_v2_out.txt       6498  ec48a10415a9ed3d   出力(§2/§3 の全数値の出所)
scratchpad/pilot2_s1_probe_v3_out.txt        935  f3faa1c72c169dba   出力(§3.4 CAL-B の出所)
-- 一次資料 ------------------------------------------------------------------
scratchpad/BelyiDB_repo/belyi_db/9/9T27-[9,9,9]-9-9-9-g4.m        4299  26bc39a21b1936b5
scratchpad/BelyiDB_repo/belyi_db/9/9T27-[7,2,3]-711-22221-333-g0.m      69a2118d5b792b65
papers/kmsv-1311.2081-numerical-belyi-maps.pdf                          4b253e737b38b724
```
実行環境: GAP 4.16.0(`gap.ps1` 経由・`-o 2g`)/ Python 3.13。**本便の計算はすべて厳密整数演算**。

---

## §10 v1 で訂正した過去の主張(同ターン規律 (R-1))

| # | 出所 | 旧 | 新 |
|---|---|---|---|
| **C-1** | 札 1 §1.8 | passport の類は「$N_{S_9}$ 共役で 9 個・$G$ 共役で 27 個」 | **$S_9$ 共役 6 個・$G$ 共役 18 個**(§2.4・DB の Size=6 と一致) |
| **C-2** | 札 1 §1.8 | **定義体 $=\mathbb Q(\zeta_9)^+$(3.3.81.1)** | **単なる被覆としては $\mathbb Q$**(§3.3)。$\mathbb Q(\zeta_9)^+$ は種数 169 の $G$-被覆側の値 |
| **C-3** | 札 1 §2.4.1 便 0 の宿題 #1「hyperelliptic 判定」 | 未判定 | **非超楕円(補題 NONHYP・証明)**。機械確認は L6′ のゲートに移す |
| **C-4** | PILOT-1 spec `[G3-e]` | `area(FD)=9×π/42=3π/14` | **$3\pi/7$**(凧形 = 三角形 2 枚。Gauss–Bonnet と一致)。本番では $12\pi$ |
| **C-5** | PILOT-1 完結索引 §5-1 | 「標識固定の代替設計が第一課題」 | **課題は消滅**(§3.2 で inert を証明)。第一課題は **$\rho$(費用)** に移った |

---

**完**(PILOT-2 事前登録 spec v1)
