# 追補 v1.1 — 梯子 S1 ブロッカーの解消(`direct_membership_design_v1.md` への追記・上書きなし)

**状態札: 数学者判定・司令塔検分前・Sol 未監査** / 2026-08-21 / 委嘱 = 司令塔(急ぎ・梯子停止中)
本文書は `docs/notes/direct_membership_design_v1.md` の **追記専用の追補**。v1 の記述は撤回せず、§7.2 の実装経路のみ差し替える。**B4-A / B4-B 非宣言。**

---

## 0. 裁定(3 行)

- **(c) が成立する。しかも司令塔の想定より強く、L0–L3 の全段で成立する。** $E_4$ のバイト座標から $\bar E$ 像が直接読める(§3)。
- **実現は (b) の最小版**: 31 文脈はすべて **長さ $\le4$ の PB₄ 語**で、receipt の `formulas.cofaces_3_4` と公表済み 2 規約から**再構成できる**(§2)。producer 部分実行 **(a) は不要**。
- **G4 は解消**(§1 で格を訂正)。そして **定理 D は影響を受けないどころか、群論の前件を捨てた強い形 D′ に置き換わる**(§1)。

---

## 1. ★ 定理 D′ — 群論の前件を全部落とす(G4 を無効化する最短路)

v1 の定理 D は $H_1(\bar H;\mathbf F_3)$ 経由で述べたため「$u_j,b$ が $H$ の元であること」「$P_4$ 語が要ること」という前件を背負っていた。**それは不要である。**

> **定理 D′(底変換・純線型代数).** $\pi:E_4\twoheadrightarrow\bar E$ を群の全射、$\pi_*:\mathbf F_3[E_4]\to\mathbf F_3[\bar E]$ を誘導環準同型、$\Lambda_\bullet:=\mathbf F_3[\bullet]^6$ とする。$\pi_*$ は $\Lambda_{E_4}\to\Lambda_{\bar E}$ を誘導し、$\nabla r_k\mapsto\nabla r_k$、$g\cdot\nabla r_k\mapsto\pi(g)\cdot\nabla r_k$ を満たす。ゆえに
> $$\nabla b\in\operatorname{span}_{\mathbf F_3}\{\nabla u_j\}+\operatorname{im}D_2^{\rm full}\ \text{ over }\mathbf F_3[E_4]\ \Longrightarrow\ \text{同じことが }\mathbf F_3[\bar E]\ \text{上で成り立つ}.$$
> **対偶: $\bar E$ 上で非所属が出れば、$E_4$ 上の非所属が証明される。**
> *証明.* $\pi_*$ は環全射なので、$\nabla b=\sum_jx_j\nabla u_j+\sum_{k,g}c_{k,g}\,g\nabla r_k$ に $\pi_*$ を施すだけ。∎

**この形が使う前件は 3 つだけ**:
1. $\bar E$ が **$E_4$ の商**であること(v1 と同じ・健全性の要)。
2. $\nabla r_k$ が $\mathbf F_3[\bar E]$ 上で計算できること ⟸ 凍結 `base_columns` の 76 occurrence を $\pi$ で押すだけ。
3. $\nabla b,\nabla u_j$ が $\mathbf F_3[\bar E]$ 上で計算できること ⟸ **§2 の連鎖律**。

**⟹ $u_j\in H$ も $b\in H$ も、$H_1$ の同定も、Reidemeister–Schreier も、ANUPQ も、$P_4$ の提示も要らない。** v1 §7.2 の S1(RS/ANUPQ)は**全部削除**してよい。v1 の $H_1$ 解釈(命題 M1/M2)は**正しいままだが、実装には不要な注釈**に降格する。

> **【G4 の訂正】** 旧: 「108 本の自由語が凍結物から一意に取り出せるか — 未確認」。
> 新: **G4 は解消。** (i) implementer の発見(seed は 2 文字語+文脈 id)は正しい。(ii) しかし **PB₄ 語は receipt 単独では不可でも `formulas.cofaces_3_4` + 公表規約から再構成可能**(§2)。(iii) さらに **定理 D′ により PB₄ 語の材料化すら不要**(連鎖律で勾配を直接組む)。
> **S0 PASS の格**: 「文脈形式で一意復元可」で正しい。ただし**それで十分**である旨を付記すること — S0 は「$P_4$ 語が取れないから制限つき PASS」ではなく、**定理 D′ の前件 3 つを満たす完全な PASS**。

---

## 2. 文脈の PB₄ 語は既知である(実測)

`cheap_context_registry` / `build_wordexpr_candidate` の構成は、文脈を **`cofaces(3)` の像から**作っている。`cofaces(3)` は receipt の `formulas.cofaces_3_4` そのもので、実測すると(添字 $1..6=a_{12},a_{13},a_{14},a_{23},a_{24},a_{34}$):

| slot | $x$ = coface$(a_{12})$ | coface$(a_{13})$ | $y$ = coface$(a_{23})$ |
|---|---|---|---|
| 0 | $[4]$ | $[5]$ | $[6]$ |
| 1 | $[2,4]$ | $[3,5]$ | $[6]$ |
| 2 | $[1,2]$ | $[3]$ | $[5,6]$ |
| 3 | $[1]$ | $[2,3]$ | $[4,5]$ |
| 4 | $[1]$ | $[2]$ | $[4]$ |

**すべて長さ 1 または 2。** そして
$$z=\bigl(\mathrm{pp}[x,y]\bigr)^{-1},\qquad u=\bigl(\mathrm{pp}[y,x]\bigr)^{-1}$$
(pp = paper product)。pentagon/source 文脈は生成元の 1〜2 個の積。⟹ **31 文脈すべてが長さ $\le4$ の PB₄ 語**。

### 2.1 規約(取り違えると全部壊れる・実測で確定)

```
product_many([A,B,C])  = 語の左→右連結  A ++ B ++ C
paper_product([A,B,C]) = product_many(reversed) = C ++ B ++ A     ← 逆順
```
`cheap_context_registry` では **hexagon 系と pentagon 系は `quotient_paper_product`、source 系は `quotient_product`** を使っている(2 種類が同居する)。**実装は両方を正確に写すこと。**

### 2.2 S0 の自己証明(62 回の失敗機会・無料)

再構成した 31 文脈の $E_4$ 値を凍結 receipt の `contexts[].left_hex` / `right_hex` と **154 バイト完全一致**で突合する。**62 回の独立な照合機会**があり、規約の取り違えは必ずここで落ちる。**これが通れば PB₄ 語の復元は証明済み。**

### 2.3 勾配の連鎖律(長い語を材料化しない)

seed は $u_j=w_j(\ell_t,\rho_t)$($w_j$ = 2 文字語、$(\ell_t,\rho_t)$ = 文脈)。Fox 連鎖律(前便 `iota_column_action_v1.md` §2.2 と同一の道具)より $\mathbf F_3[\bar E]$ 上で

$$\boxed{\ \nabla u_j\;=\;\Phi^{(x)}_{j}\cdot\nabla\ell_t\;+\;\Phi^{(y)}_{j}\cdot\nabla\rho_t\ }$$

$$\Phi^{(x)}_{j}:=\text{$\partial w_j/\partial x$ を }x\mapsto\pi(\bar\ell_t),\,y\mapsto\pi(\bar\rho_t)\text{ で評価},\qquad \Phi^{(y)}_j\ \text{同様}$$

- $\partial w_j/\partial x,\ \partial w_j/\partial y$ は **2 文字の Fox 微分**で $O(|w_j|)$ 項(prefix 規約は既存実装と同一)。
- $\nabla\ell_t,\nabla\rho_t$ は長さ $\le4$ の語の勾配 ⟹ **各 $\le4$ 項**。62 本を一度だけ作る。
- コスト: seed 1 本あたり $O(|w_j|)\approx200$ 回の $\bar E$ 乗算 ⟹ 108 本で **2 万回程度。1 秒未満。**
- **長い代入語($\sim750$ 文字)を一度も作らない。** これが (b) を「規模大」から「即座」に変える。

同じ式で目標 $b$(= `hexagon_1_coface_0` $=\mathrm{pp}[f_{xy},f_{xz}^{-1},f_{yz}]$)も組む。3 因子の積は $\nabla(AB)=\nabla A+\bar A\nabla B$、$\nabla(A^{-1})=-\bar A^{-1}\nabla A$ で合成する(すべて $\mathbf F_3[\bar E]$ 上)。

---

## 3. 座標からの射影 — L0–L3 すべてで可能(委嘱 (c) の核心)

$E_4$ 元 = (144 点置換, 長さ 10 の pc ベクトル)。**次数が分解を露出している**:

| 群 | 次数 | 分解 |
|---|---|---|
| $P=\mathrm{PSL}(2,8)$ | 9 | — |
| $G_9$ | 27 | — |
| $H_9$ | **108** | $=4\times27$($G_9$ ブロック 4 枚) |
| $Q_0=P\times G_9$ | **36** | $=9+27$ |
| $Q_4=P^4\times H_9$ | **144** | $=\underbrace{4\times9}_{P^4}+\underbrace{108}_{H_9}$ |

⟹ **射影はすべて「置換の不変ブロックへの制限」または「pc 座標の切り出し」**:

| 段 | $\bar E$ | $\lvert\bar E\rvert$ | 座標からの射影 | 格 |
|---|---|---|---|---|
| **L3 ★** | $\Pi_4[3]$ | 59,049 | **置換部を捨て pc ベクトル(10 成分)を残す** | 自明・**確実** |
| **L0** | $\Pi_4[3]^{\rm ab}=C_3^6$ | 729 | pc ベクトルの先頭 6 成分 | **要 1 行検証**(重み付き pc 提示で先頭 6 が加法的か。`Pi4_frattini_matrix` と乱択 100 本で確認) |
| **L1** | $P$ | 504 | 144 点のうち **$P^4$ の 4 枚のうち 1 枚(9 点)へ制限** | ブロックが不変なら自動的に準同型 ✓。**どの 9 点かは軌道分解で決める** |
| **L2** | $G_9$ | 2,916 | 144 点のうち **$H_9$ 部 108 点の 27 点ブロック 1 枚へ制限** | 同上。**onto は要確認(旧 G2)** |
| L1′ | $P^2$ | 254,016 | 2 枚(18 点)へ制限 | 同上 |

**準同型性は無条件**: 置換群を不変部分集合へ制限する写像は常に準同型で、像は誘導群 = $E_4$ の商 ✓(核 = そのブロックの各点固定化群)。⟹ **定理 D′ の前件 1 を満たす。**
**確認手続き(implementer)**: 6 個の marked 置換を 144 点で軌道分解し、ブロックを同定 → 各ブロックへの制限で生成される群の**位数**が 504 / 2,916 / … と一致するか GAP で 1 回だけ確認(`Size(Group(...))`)。位数が合えば同定は確定。

> **⟹ 委嘱の懸念「PSL(2,8)/G₉ は perm 側の商 — 座標からの射影可否が非自明」は解消。** 次数 $144=36+108$、$108=4\times27$ という**分解が既に座標に現れている**ので、射影はバイト列のスライスである。

---

## 4. 差し替え後の実装(v1 §7.2 を全面置換)

**既存の 157e Fox 機械がそのまま動く。変更点は「$E_4$ を $\bar E$ に差し替える」ただ 1 つ。** RS も ANUPQ も提示も要らない。しかも $|\bar E|\le59{,}049$ なので **プールは群全体の稠密配列**でよく、154 バイト blob も 976,449 元プールも不要になる(実装は 157e より**簡単**)。

```text
lane koubou158-ladder-vN          (N = 0,1,2,3)
S0  文脈再構成ゲート
    a) cofaces_3_4 + 2 規約(§2.1)から 31 文脈の PB4 語を再構成
    b) E4 で評価し contexts[].left_hex / right_hex と 154 バイト一致(62 件)   ← 必須
S1  射影 pi: E4 -> barE を座標操作として実装(§3)。marked 6 生成元の像で |barE| を GAP 確認
S2  base columns: 凍結 76 occurrence の element blob を pi で押す -> nabla r_k over F3[barE]
S3  seed / target: §2.3 の連鎖律で nabla u_j (108 本), nabla b を F3[barE] 上に構成
    canary: D1(nabla u_j) = ubar_j - 1, D1(nabla b) = bbar - 1 (Fox の基本恒等式) を全件確認
S4  完全な membership 判定(barE は有限なので完全に回る):
    nabla b in span{nabla u_j} + span{ g nabla r_k : g in barE, k=1..11 } ?
    未知数 108 + 11|barE|、方程式 6|barE|、疎(列あたり <=76 非零)
S5  判定: NO  -> 定理 D' により **beta not in S + im D2 を証明**。separator を出力
           YES -> この段では消滅、次段へ
OUT receipt: |barE|, 射影の定義(ブロック番号 / pc スライス), S0 の 62 件一致,
    D1 canary, 未知数・方程式・rank, verdict, separator(NO 時), スクリプト SHA
```

**規模(v1 の RS 見積りを置換)**

| 段 | $\lvert\bar E\rvert$ | 次元 $6\lvert\bar E\rvert$ | 列数 $11\lvert\bar E\rvert$ | 非零 $\le76/$列 | 見積り |
|---|---|---|---|---|---|
| L1 | 504 | 3,024 | 5,544 | 0.42M | **秒** |
| L0 | 729 | 4,374 | 8,019 | 0.61M | **秒** |
| L2 | 2,916 | 17,496 | 32,076 | 2.4M | **秒〜分** |
| **L3** | 59,049 | 354,294 | 649,539 | 49M | **時間・8GB で fill-in 注意** |

⟹ **L1/L0/L2 は即日。まず 3 段を回して結果を見てから L3 を設計する**(L3 は疎簡約の順序付けを詰める必要があるので、その前に 3 段の rank 挙動を見るべき)。

**推奨実行順: L1 → L0 → L2 → (結果を見て) L3。** L1 が最小・最速で、射影ブロック同定の練習にもなる。

---

## 5. 3 択への回答

| 択 | 裁定 | 理由 |
|---|---|---|
| **(a)** producer 部分実行 | **却下** | 不要。内部 API 依存・重い・出所管理が悪化。§2 で同じものが凍結データ+公表規約から出る |
| **(b)** 公式から勾配を独立再導出 | **採用(最小版)** | 「規模大」ではない。31 文脈は長さ $\le4$、連鎖律で長語を作らない。**探索器/照合器の分離としても正しい**(producer を信頼せず凍結値だけから再構成する) |
| **(c)** 明示語を経由しない | **成立・本命** | 定理 D′ が群論の前件を全部落とす。射影は L0–L3 すべてで座標操作(§3) |
| (d) 第 4 の道 | 不要 | (b)-最小 + (c) で閉じた |

---

## 6. 更新した【GAP】

- **G4 → 解消**(§1)。
- **G2(旧: $H_9\twoheadrightarrow G_9$)→ S1 の位数確認に格下げ**(GAP 1 コマンド)。
- **G3(旧: $\Pi_4[3]$ が言語的商か)→ 梯子には不要**(定理 D′ は $\bar E$ が商であることしか使わない)。ただし ι 側(FRZ-I0)の副産物としては依然有効。
- **G5(旧: RS が 8GB で完走するか)→ 消滅**(RS を使わない)。代わりに **新 G6: L3 の疎簡約の fill-in が 8GB に収まるか**(L0–L2 の実測から外挿して判断)。
- **新 G7**: L0 の射影(pc 先頭 6 成分)が準同型であること — §3 の「要 1 行検証」。破れれば L0 を落として L1/L2/L3 で進む(梯子は独立)。
- **新 G8**: §2.3 の連鎖律実装が正しいこと — S3 の **D1 canary**(109 件)で捕まる。破れれば実装バグ。

## 7. 定理 D 本体への影響: **なし(むしろ強化)**

司令塔の確認どおり、定理 D は $[u_j]$ の**類**しか使っていないので G4 の訂正の影響を受けない。加えて §1 の D′ は $H_1$ の言語すら使わないので、**「$u_j$ が $H$ に入るか」という未確認事項からも独立**になった。v1 の命題 M1/M2($H_1$ 同定・群論的言い換え)は**正しい注釈として残す** — 反例側の直観(§4 の separator = $\phi:H\to\mathbf F_3$)と `stochastic_witness_search_design_v1.md` の補題 SWS-1 はそちらを使う。

---

# §2.3′ 追記(2026-08-21・梯子 S2 入口の確認への回答)

## 0. 結論(3 行)

1. **`correction_context_count=31` は「31 文脈すべてへの同時適用」ではない。** `_affine_source_preflight` の**値のみゲートの合格数**である(seed 語が 31 文脈すべてで $E_4$ 恒等になることの確認)。同関数の docstring が明言している — *"This is intentionally value-only. **Gradient memo construction belongs to the target-major pass**; the occurrence gate is a finite quotient test."*
2. ⟹ **(a) の答は「$\sum_t$ でも $\oplus_t$ でもない」。** 勾配は **target-major**、すなわち各 target 行が使う**少数の文脈**だけが入る。target6(`hexagon_1_coface_0`)は **3 文脈**のみ。結合則は receipt 自身が持っている(`formula_checks[].formula`)。
3. **(c) の答: $d$ は 31 倍にならない。** 環境は $\mathbf F_3[\bar E]^6$(次元 $6\lvert\bar E\rvert$)のままで、seed ベクトルはその**1 元**。rank 比較は **$d\times109$ のまま**。v1 §3.1 に変更なし。

## 1. 副産物(正の発見)— 前件が機械確認されていた

preflight は各 seed $w_j$ と各文脈 $(\ell_t,\rho_t)$ について
```python
value = e4.eval(seed, list(context));  if value != e4.identity: -> UNSUPPORTED
```
を課している。⟹ **$\overline{w_j(\ell_t,\rho_t)}=1$ in $E_4$ が全 $108\times31$ 対で確認済み**。
これは私が v1【G4】/`stochastic_witness_search_design_v1.md`【S2】で「未確認」と札を付けた前件 **$u_j\in H$** そのものである。**⟹ 解消(機械確認済)。** 命題 M2 の群論的言い換えも前件を回復する。

## 2. (a) seed ベクトルの正確な構成意味論 — 自前導出が receipt の式と一致

target6 の行は $h_1=\mathrm{pp}[f_{xy},f_{xz}^{-1},f_{yz}]$。`paper_product` は逆順連結なので
$$h_1=C\,B^{-1}A,\qquad A:=F(x,y),\ B:=F(x,z),\ C:=F(y,z),\qquad F=\mathrm{FIXED\_WORD}\cdot w_j .$$
(receipt の `product_order: "h1=C*B^-1*A"` と一致。)

$\nabla(CB^{-1}A)=\nabla C-\bar C\bar B^{-1}\nabla B+\bar C\bar B^{-1}\nabla A$。
補正差分を取る。$A=\mathrm{FIXED}(x,y)\cdot w_j(x,y)$ ゆえ $\delta\nabla A=\overline{\mathrm{FIXED}(x,y)}\cdot\nabla\bigl(w_j(x,y)\bigr)$、かつ **§1 のゲートにより $\bar A=\overline{\mathrm{FIXED}(x,y)}$(補正は $E_4$ 値を動かさない)**。よって $[a]_j:=\nabla(w_j(x,y))$(**素の**補正勾配)と置くと $\delta\nabla A=\bar A[a]_j$、同様に $\delta\nabla B=\bar B[b]_j$、$\delta\nabla C=\bar C[c]_j$。代入して

$$\delta\nabla h_1=\bar C[c]_j-\bar C\bar B^{-1}\bar B[b]_j+\bar C\bar B^{-1}\bar A[a]_j
=\ \boxed{\ L_{\bar C}\bigl([c]_j-[b]_j\bigr)+L_{\overline{h_1}}[a]_j\ }$$

**receipt の `formula: "L_C([c]-[b])+L_h1[a]"` と逐語一致**($L$ = 左移動、`left_translation: true` とも整合)。⟹ 意味論は一意に確定した。

### 2.1 さらに簡約 — $\overline{h_1}=1$

`target6.base_gradient.quotient_value_hex` = **144 点恒等置換 + 全零 pc** ⟹ $\overline{h_1}=1$、しかも補正が $E_4$ 値を動かさないので seed を入れても同じ。⟹ **$L_{\overline{h_1}}=\mathrm{id}$** で

$$\boxed{\ s_j\;=\;\bar C\cdot\bigl([c]_j-[b]_j\bigr)\;+\;[a]_j\ }\qquad \bar C=\overline{\mathrm{FIXED\_WORD}(y_0,z_0)}\in\bar E$$

**必要な $\bar E$ 元は $\bar C$ ただ 1 個。**

### 2.2 target6(slot 0)の 3 文脈(明示)

$x_0=$ coface$(a_{12})|_{\rm slot0}=[4]=a_{23}$、$y_0=$ coface$(a_{23})|_{\rm slot0}=[6]=a_{34}$、
$z_0=(\mathrm{pp}[x_0,y_0])^{-1}=(y_0x_0)^{-1}=[-4,-6]=a_{23}^{-1}a_{34}^{-1}$。

| 記号 | 文脈名(registry) | $(\ell,\rho)$ の PB₄ 語 |
|---|---|---|
| $[a]_j$ | `hexagon_1_fxy_0` | $(\,[4]\,,\,[6]\,)$ |
| $[b]_j$ | `hexagon_1_fxz_0` | $(\,[4]\,,\,[-4,-6]\,)$ |
| $[c]_j$ | `hexagon_1_fyz_0` | $(\,[6]\,,\,[-4,-6]\,)$ |

**31 のうち使うのはこの 3 つだけ。** 残り 28 は §1 のゲート用(と他 target 用)。

### 2.3 各 $[\cdot]_j$ は §2.3 の連鎖律そのまま(変更なし)

$$[a]_j=\Phi^{(x)}_{j,(x_0,y_0)}\cdot\nabla x_0+\Phi^{(y)}_{j,(x_0,y_0)}\cdot\nabla y_0 ,$$
$\Phi^{(x)}$ = $\partial w_j/\partial x$ を $x\mapsto\pi(\bar x_0),\,y\mapsto\pi(\bar y_0)$ で評価。$[b]_j,[c]_j$ も同様に文脈を差し替えるだけ。
⟹ **§2.3 は「文脈ごとの原始関数」として正しく、欠けていたのは外側の結合則(§2 の枠式)だけだった。** 訂正ではなく補完。

**コスト**: seed 1 本あたり 3 文脈 × $O(\lvert w_j\rvert)$ ≈ 600 回の $\bar E$ 乗算 ⟹ 108 本で **6.5 万回。1 秒未満。**(§2.3 の見積りの 3 倍。結論不変。)

## 3. (b) 目標 $b$ 側

$b$ は **base 行**($w=$ 空)の勾配 = 凍結 `target6.base_gradient`(`entry_count: 72`・`kind: hexagon`・`base_is_direct_not_empty_formula: true`)。
seed 側が**差分**、目標側が**基底値**という非対称は receipt の設計どおり(`affine_rhs_is_negative_base_remainder: true`、`empty_formula_is_zero_delta_canary: true` = 空補正の差分が 0 であることの canary)。
⟹ 判定式は v1/定理 D′ と同一:
$$\nabla b+\sum_j x_j s_j\ \in\ \operatorname{im}\bar D_2\ ?$$
$b$ は §2 の枠式を $w=$ 空で使うのではなく、**直接構成**する(receipt がそう明記している)。実装は $h_1=CB^{-1}A$ を FIXED_WORD のみで組み、$\nabla(uv)=\nabla u+\bar u\nabla v$・$\nabla(u^{-1})=-\bar u^{-1}\nabla u$ で合成。
**canary**: 得られた $\nabla b$ の非零項数が **72** に一致し、$E_4$ 上で `base_gradient_sha256` = `788fd871…` と一致すること(凍結値との突合)。

## 4. (c) 次元への影響 — **なし**

| 量 | 値 | 31 倍になるか |
|---|---|---|
| 環境次元 $d$ | $6\lvert\bar E\rvert$ | **ならない**(seed ベクトルは $\mathbf F_3[\bar E]^6$ の 1 元) |
| 列数 | seed 108 + 目標 1 = **109** | **ならない** |
| rank 判定 | $r_{109}>r_{108}$ | 変更なし |

直和で連結する必要は**ない**。もし別 target(target1..5, 7..33)も同時に扱うなら、それは**列ではなく別の判定**であり、そのときだけ「target ごとに独立な $d\times109$ を複数回」回す(直和にすると偽の非所属が出うるので**してはならない**)。

## 5. S2 の実装差分(v1.1 §4 の S3 を置換)

```text
S3'  seed / target の構成(target-major)
  a) slot 0 の 3 文脈 (x0,y0), (x0,z0), (y0,z0) を §2.2 の PB4 語で構成し、
     registry の left_hex/right_hex と突合(S0' で済んでいれば再利用)
  b) Cbar := FIXED_WORD(y0,z0) の barE 値を 1 個だけ計算
  c) 各 seed j: [a]_j,[b]_j,[c]_j を §2.3 の連鎖律で作り、 s_j = Cbar*([c]_j-[b]_j) + [a]_j
  d) 目標 nabla b を FIXED_WORD のみから直接構成
  canary-1  E4 上で nabla b の非零項数 = 72、base_gradient_sha256 一致
  canary-2  E4 上で s_j を作り、producer の direct_gradient_sha256(formula_checks に
            収録されている分)と一致 -> 式(§2)の実装が確定
  canary-3  D1(nabla b) = 0、D1(s_j) = 0 (全 109 件。ゲート §1 により全て cycle のはず)
```
**canary-2 が本節の自己証明**: receipt は `formula_equals_direct: true` と `direct_gradient_sha256` を収録しているので、こちらの独立実装が同じ SHA を出せば §2 の枠式の解釈は**確定**する(照合器分離を維持したまま)。

## 6. 【GAP】の更新

- **G4 / S2(旧: seed の $P_4$ 語・$u_j\in H$)→ 完全解消**(§1 のゲートが $108\times31$ 対で機械確認済)。
- **新 G9**: `FIXED_WORD` の実体が凍結物から取れること(コード内定数 `FIXED_WORD` は `search/` にあるので取得可・SHA pin して使う)。
- **新 G10**: 他 target(1–5, 7–33)の結合則は target ごとに異なる(`formula_checks` に各々収録)。**target6 以外を扱うときは §2 の式を流用してはならない** — 各 target の `formula` フィールドを読むこと。

---

# §3′ L2 の訂正(falsifier 実測 — 軌道は 9 点 × 16 本)

## 0. 私の誤り

追補 §3 の L2 行「$H_9$ 部 108 点の **27 点ブロック 1 枚**へ制限」は誤り。実測は **9 点軌道 16 本**($144=16\times9$)で 27 点軌道は存在しない。私は $H_9$ の**次数** 108 を「27 点ブロック 4 枚」と読んだが、正しくは $G_9$ の次数 27 の作用自体が **3 本の 9 点軌道に分解**しており、$H_9$ 側は $12=4\times3$ 本、$P^4$ 側は 4 本($\mathrm{PSL}(2,8)$ の $\mathbf P^1(\mathbf F_8)$ 上の自然 9 点作用)、計 16 本。**訂正する。**

## 1. 訂正版 — 「$G_9$」を名指す必要はない(定理 D′ が要求しないから)

> **定理 D′ が要求するのは「$\bar E$ が $E_4$ の商であること」だけである。** 置換群を**任意の軌道合併** $U$ へ制限する写像は常に準同型で、像 $\mathrm{Res}_U\langle g_1..g_6\rangle$ は $E_4$ の商($\ker$ = $U$ の各点固定化群)。**$G_9$ との同定は便宜であって健全性の要件ではない。**

⟹ **L2 の正しい定義**:
$$\bar E_U:=\mathrm{Res}_U\bigl(\langle \bar g_1,\dots,\bar g_6\rangle\bigr),\qquad U=\text{16 本の 9 点軌道からの任意の合併}$$
と再定義し、**$|\bar E_U|$ は名指しでなく実測**する。$|\bar E_U|=2916$ となる 3 本組があればそれを「$G_9$ ブロック」と呼んでよいが、無くても L2 は成立する(名前が変わるだけ)。

## 2. 実装手続き(一段)

```text
S1'  144 点上で marked 6 生成元の軌道分解 -> 16 本 x 9 点。各軌道の点集合を receipt へ
S2'  各軌道 O_i について |Res_{O_i}| を測る(9 点の推移群 -> PSL(2,8)=504 / D18=18 / 他)
S3'  合併 U の候補を「小さい順」ではなく §3 の基準(下記 Lemma L2-Gamma)で選ぶ:
     score(U) := | pi_U( Gamma_bar ) |,  Gamma = <a_23, a_34>
     - 単独軌道 16 本, 2 本組 120, 3 本組 560 — 全列挙して score を測る(各 O(|barE|) で安い)
S4'  採用した U について: |barE_U| と、pi_U が E4 の商であること(= 制限が準同型)を receipt に明記
     ★ 「G9」「PSL(2,8)」等の名前は **測定された位数の注釈**として書き、定義には使わない
```

**⟹ 追補 §3 の表の L2 行を上のように差し替える。L0(pc 先頭 6 成分)・L1(9 点軌道 1 本)・L3(pc 全体)は影響なし。**

## 3. 「$\pi$ が $\langle a_{23},a_{34}\rangle$ 上非退化 ⟺ NON-MEMBER」の一行説明

**falsifier の読みは正しい方向である。** 根拠は §2.2 の文脈表:
$$x_0=[4]=a_{23},\quad y_0=[6]=a_{34},\quad z_0=[-4,-6]=a_{23}^{-1}a_{34}^{-1}$$
— **target6 の 3 文脈はすべて $\Gamma:=\langle a_{23},a_{34}\rangle$ の語**である。ゆえに $b$ も全 seed も $\Gamma$ の語への代入だけから作られ、$\nabla$ の prefix はすべて $\bar\Gamma$ に入り、非零成分は $\{4,6\}$ に限られる。

> **補題 L2-Γ(必要方向・自明に近いが正しい).** $\nabla b$ と全 $s_j$ が $\Lambda_\Gamma:=\mathbf F_3[\bar\Gamma]e_4\oplus\mathbf F_3[\bar\Gamma]e_6$ に住む。$\pi_U|_{\bar\Gamma}$ の核が大きいほど $\pi_{U*}(\nabla b)$ は潰れ、潰れきれば自動的に member。⟹ **$\pi_U$ が $\bar\Gamma$ 上で $\nabla b$ を潰さないことは NON-MEMBER の必要条件。**

**★ 設計上の帰結(これが実利)**: 梯子のブロック選択の正しい基準は **$|\bar E_U|$ の最大化ではなく $|\pi_U(\bar\Gamma)|$ の最大化**である。$\mathrm{PSL}(2,8)$ 4 枚のうち `[0:9]` だけが NM だった実測はこれで説明がつく($\bar\Gamma$ の像が他の 3 枚では潰れている)。§2 の S3′ に組み込み済み。

**★ 格の限定**: 「⟺」は **16 点の完全相関という実測**であって定理ではない。必要方向(補題 L2-Γ)は自明に近く、**十分方向(非退化 ⟹ NM)は証明されていない**。receipt には「16/16 の観測相関」と書き、biconditional と書かないこと。$\Gamma$ が $P_4$ 内で階数 2 の自由群であること($P_3^{(2,3,4)}\cong F_2\times\mathbf Z$ の自由因子)も**要 1 行確認**【新 G11】。

## 4. D18 段を正準最小証明書に採るか — **採る。ただし L1 を独立補強として併記する条件で**

**採用理由(定量)**: $|\bar E|=18$ ⟹ $\dim=6\cdot18=108$、列数 $=11\cdot18=198$(+ 目標 1 = 199 行)で**悉皆**。分離子の support が **2** なので、検証は
$$\lambda\cdot(g\nabla r_k)=0\ (198\ \text{本}),\quad \lambda\cdot s_j=0\ (108\ \text{本}),\quad \lambda\cdot\nabla b\ne0$$
の 307 本の内積だが、**support 2 ゆえ 1 本あたり 2 回の $\mathbf F_3$ 乗算** ⟹ **合計 614 回**。**Lean 形式化に理想的なサイズ**(整数/有限体の等式のみ・Mathlib で完結)。工房の Lean 方針(補題 1:1 対応)にそのまま乗る。

**採用の条件(3 つ)**
1. **L1(`[0:9]`, dim 3,024)を独立の第二証明書として併記**。D18 と L1 は**別の軌道**に由来する独立な商なので、両方 NM は相互補強になる(定理 D′ により矛盾は生じない — member at L1 は member at $E_4$ を含意しないため)。
2. **198 列が本当に全列であること**(= $\bar E$ の全元 × 11 relator)を receipt で明示。「生成した列」ではなく「悉皆」であることが D18 証明書の生命線。
3. **独立照合器が凍結物から D18 証明書を再導出**(producer の分離子を受け取らない)。support 2 は小さすぎて偶然の一致がありえないが、**再導出でしか二系統一致を名乗れない**。

**留保**: 分離子の support が 2 というのは**異常に小さい**。実装バグ(列の取りこぼし)でも同じ症状が出るので、条件 2 を最優先で確認すること。逆に 2 が本物なら、**その 2 座標が何か**(component と $\bar E$ 元)は数学的に極めて情報量が高い ⟹ receipt に生の形で出し、§3 の $\Gamma$ 局在と突き合わせること。

---

# §7 提示の完全性 — 唯一残る健全性前件

## 7.1 なぜ致命的か(falsifier の指摘は正しい)

$\hat P:=\langle a_1..a_6\mid r_1..r_{11}\rangle$(コードの `pure_relations(4)`)、$\hat\pi:\hat P\to P_4$ を自然な全射とする。Fox 装置はすべて $\hat P$ 上で動いており、
$$\hat H:=\ker(\hat P\to E_4)\twoheadrightarrow H:=\ker(P_4\to E_4)\ \Longrightarrow\ H_1(\hat H;\mathbf F_3)\twoheadrightarrow H_1(H;\mathbf F_3).$$
**全射なので $[b]\ne0$ が上で成り立っても下へ降りない。** ⟹ $\ker\hat\pi\ne1$ なら NON-MEMBER は偽陽性になりうる。**閉じるべき前件である。**
(付記: 危険は $\operatorname{im}D_2$ に局在しない。$E_4$・屋根・shadow の同定も同じ提示の上に建っているので、**閉じる価値は本証明書を超える**。)

## 7.2 自前で閉じられる部分 — 補題 PC-1(位相を使わない)

11 本の関係子は例外なく $g^{-1}hg\cdot W_{g,h}^{-1}$ 型で、階層は
$$X_3=\{a_{14},a_{24},a_{34}\},\quad X_2=\{a_{13},a_{23}\},\quad X_1=\{a_{12}\}$$
$(g,h)\in(X_1\cup X_2)\times X_3$ が 9 本、$(g,h)\in X_1\times X_2$ が 2 本、$W_{g,h}$ は下位自由群の語。

> **補題 PC-1.** 次の**有限検査可能な**仮定の下で $\hat P\cong F(X_3)\rtimes_\varphi\bigl(F(X_2)\rtimes_\psi\mathbf Z\bigr)$ であり、$\hat P$ は一意正規形 $w_3\,w_2\,a_{12}^{e}$ を持つ:
> - **V1**: 各 $g$ について $h\mapsto W_{g,h}$ が自由群 $F(X_3)$(resp. $F(X_2)$)の**自己同型** $\varphi_g$ を定める。
> - **V2**: $g\mapsto\varphi_g$ が下位段の関係子を尊重する(= 準同型 $P_3\to\operatorname{Aut}(F(X_3))$ に延びる)。
> *証明.* 核が自由なので $R_K=\varnothing$、半直積の標準提示がそのまま得られる。段を 2 回。∎

**V1/V2 の検査手続き(数十行・数秒)**: receipt の `groups.PB4.inverse_conjugate_relations`(45 本)が $\varphi_g^{-1}$ を与えるので、$\varphi_g\varphi_g^{-1}=\mathrm{id}$ を生成元上で自由簡約により確認。V2 は下位関係子を代入して $\operatorname{Aut}$ の恒等になることを確認。

**PC-1 の副産物(既に使っている結論の遡及的正当化)**
- $\hat P$ の**語問題が可解**(正規形)⟹ `stochastic_witness_search_design_v1.md` 補題 SWS-1 の書き換えの停止性・正当性が $\hat P$ 側で閉じる【S1 の一部解消】。
- $\hat P$ は長さ 3 の poly-free、Poincaré 多項式 $(1+t)(1+2t)(1+3t)=1+6t+11t^2+6t^3$ ⟹ **自由分解の階数 $1,6,11,6$** — v1 §1.1 で $P_4$ 側から仮定した事実が、**提示だけから**従う。

**⟹ PC-1 が通れば、$\hat P$ の側の話はすべて自己完結する。残るのは $\hat\pi$ の単射性ただ一つ。**

## 7.3 単射性を閉じる 2 経路

### 経路 A(工房内・証明書つき・**推奨**)— Artin の $B_4$ 提示 + Reidemeister–Schreier(指数 24)

```
F := FreeGroup("s1","s2","s3");
B := F / [ s1*s2*s1*(s2*s1*s2)^-1, s2*s3*s2*(s3*s2*s3)^-1, s1*s3*(s3*s1)^-1 ];
hom := GroupHomomorphismByImages(B, SymmetricGroup(4),
          GeneratorsOfGroup(B), [(1,2),(2,3),(3,4)]);
P := Kernel(hom);                       # 指数 24
pres := PresentationSubgroup(B, P);     # Schreier 生成元による提示
```
続いて **両方向の準同型を構成し合成が恒等であることを確認**:
- $\theta:\hat P\to P$、$a_{ij}\mapsto \sigma_{j-1}\cdots\sigma_{i+1}\sigma_i^2\sigma_{i+1}^{-1}\cdots\sigma_{j-1}^{-1}$(well-defined = 11 関係子が $B_4$ で 1 — **$B_4$ は自動群なので判定可能**、KBMAG で足りる)
- $\theta':P\to\hat P$、各 Schreier 生成元を $a_{ij}$ の語で表す(RS の書き換えが与える)。well-defined の判定は **PC-1 の正規形**で行う
- $\theta'\theta=\mathrm{id}$、$\theta\theta'=\mathrm{id}$ を生成元上で確認 ⟹ **同型・前件閉鎖**

**入力は Artin の $B_4$ 提示のみ**。これは正典(2008.00066 / 2401.06870)が $B_n$ を定義する際に使っている提示そのもので、`formulas.presentations` の土台でもある。⟹ **新しい外部文献を要さない。** 見積り: **GAP 10 分の 1 ジョブ**。

### 経路 B(論文用の pin)— 【文献要請】

> **困難**: `pure_relations(4)` が生成する正規部分群が $P_4$ の関係部分群の**全体**であること(提示の完全性)を、論文で引用可能な形で固定したい。自前の経路 A は証明書を出せるが、論文には古典の pin が要る。
> **欲しい結果の型**: (α) $P_n$ の Artin 提示(生成元 $a_{ij}$・共役関係のリスト)が**完全**であるという定理、または (β) Fadell–Neuwirth の分裂完全列 $1\to F_{n-1}\to P_n\to P_{n-1}\to1$ と、その monodromy が Artin 作用であることの定理(この 2 つから補題 PC-1 の型の議論で (α) が従う)。
> **見当**: Artin (1947) *Theory of braids*; Fadell–Neuwirth (1962) *Configuration spaces*, Math. Scand. 10; Birman (1974) *Braids, Links, and Mapping Class Groups*, Annals of Math. Studies 82 — 反復半直積と Artin 作用の節。**古典なので関所の負担は小さいはず。**

## 7.4 待機中の安価な傍証(証明ではない)

$\hat P$ と $P_4$($=B_4$ からの RS)について、**指数 $\le6$ の部分群の個数**と**それらのアーベル化**を GAP で比較する(`LowIndexSubgroupsFpGroup`)。一致すれば強い傍証、不一致なら**即座に不完全性が確定**する。数分。経路 A の前に回してよい。

## 7.5 前件が閉じるまでの格付け規約

- 経路 A が通るまで、L1 / D18 の NON-MEMBER は **「$\hat P$ 上の non-member(提示完全性を前件とする)」** と書く。
- receipt の `theorem_boundary` に **`presentation_completeness_assumed: true`** を新設し、経路 A 通過後に `false`(= 証明済み)へ更新する。
- **この前件を伏せたまま「死亡証明書」と呼ばない。**

## 7.6 【GAP】追加

- **G11**: $\Gamma=\langle a_{23},a_{34}\rangle$ が $P_4$ 内で階数 2 の自由群であること(§3′)。
- **G12**: 補題 PC-1 の V1/V2(有限検査・未実行)。
- **G13**: 経路 A の $\theta,\theta'$ 構成(未実行)。**これが閉じれば L1/D18 の前件は全て埋まる。**
