# CONNECT 残置 UNKNOWN 3 件 — 文献照合 2 件 + 機械論証 1 件(閉鎖便)

**著者**: 数学者(Opus 5)/ 2026-08-30。**格の語法**: 「検証(verified)」は Lean に予約。本書が出せるのは `逐語・文献裏取り` / `機械・厳密` / `paper-proof` / `UNKNOWN`。
**規律**: 値の手写しなし(すべて機械出力からの転記・スクリプト sha16 は §6)。便2 の cert は読み取り専用。SELECT の再宣言はしない。

---

## §0 三件の verdict(先出し)

| # | 項目 | verdict | 一行根拠 |
|---|---|---|---|
| **(a) UC-5** | 補題 BR の正典逐語根拠 | **閉鎖(格上げ)** — 「自前 paper-proof・正典に根拠なし」→ **枠組みは Ihara ICM 1990 §2.3(印刷 p.105)に逐語**。閉形式 $\sigma(s_j)=s_{\chi j-e_0}$ はその 2 行の系 | 「**The group $G_{\mathbb Q}$ acts on the fibers above $\vec{ij}$ via its action on the Puiseux coefficients $\in\overline{\mathbb Q}$.**」(p.105 逐語) |
| **(a′) 副産物** | **T-4 = DIR(dir1)** | **閉鎖(格上げ)** — 機械の非循環 pin($\chi\not\equiv\pm1$ で空虚)に依存しない**文献 pin**が立った | p.103 の Galois 作用の定義 $\{\hat p_f\}\mapsto\{\sigma\circ\hat p_{\sigma^{-1}f}\circ\sigma^{-1}\}$ と (2.1.2)。W-1 で翻訳すると**dir1 そのもの**(機械 §3.3) |
| **(b) UC-5′** | 2401.06870 の $f$ 規約 | **閉鎖・一致** | (2.1) `E_{m̂,f̂}(y) := f̂^{-1} y^{2m̂+1} f̂`、Prop 3.2 `T_{m,f}(σ₂) := f^{-1}σ₂^{2m+1}f N` — 正本 §3 と**逐語一致**。加えて hexagon (3.13) が Ihara (3.1.1)(II) の**巡回回転**(機械)⟹ 両論文は**同一の積規約** |
| **(c) UC-3″** | T-2 のコード外 2 段 | **(i) 閉鎖(強制に置換)・(ii) 閉鎖(逐語 2 本)。ただし司令塔案(二面体非対称による強制)は成立しない — 精密報告** | (i) 「$\rho_{\rm mir}$= 複素共役」は**幾何仮定ではなく強制**($f_c=1,\chi_c=-1$ [Ihara p.106 逐語] + dir1 + 同時反転元が**一意**[機械])。(ii) 「$x=\gamma_0$」は Ihara ICM p.106 と Ihara Annals 123 p.46 の**逐語 2 本**。**司令塔案は失敗**: census の 27-block は 3 配置の直和で $\tau$-対称(機械) |
| **(c′) 新事実** | **T-2 は SELECT を反転させない** | **機械・厳密** | 鏡映 pin を生き残る唯一の代替 (C) は $a\equiv0$ **恒等的** ⟹ [G-C6]/DC-9 で **UNDECIDABLE**。**NN-12 を出す経路は存在しない** |

> ### ⚠ SELECT への影響: **なし(むしろ補強)**
> 便2 の宣言 SELECT = NN-09 は、本便の 3 件のいずれによっても反転しない。
> - (a)(b) は採用中の規約が**正しい**ことを逐語で裏づけた(反転なし)。
> - (c) は「代替が真なら SELECT が反転する」という spec §3.8.2 の見積りを**訂正**する: 代替 (C) は反転ではなく**測定の消滅**($a\equiv0$)を招き、事前登録ゲート [G-C6] が発火して UNDECIDABLE になる。⟹ **T-2 は NN-09 対 NN-12 の分岐点ではない**。

---

## §1 (a) UC-5 — 補題 BR の文献裏取り

### 1.1 在庫の訂正(先に申告)

| ファイル | 実体 | sha256(先頭 16) |
|---|---|---|
| `papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf` | **ICM 1990 Proceedings Vol. I(856 p)。井原講演 pp.99–120 を含む** | `a86ae342133e8f05` |
| `papers/ihara-ICM1990-braids-galois-arithmetic-functions.pdf` | ⚠ **Vol. II である(井原講演を含まない)**。ファイル名が誤り | `f89c10fee4613583` |
| `C:\Users\81905\Desktop\文献リスト\ICM1990.1.ocr.pdf` | 上の Vol. I と **バイト同一** | `a86ae342133e8f05` |
| `C:\Users\81905\Desktop\文献リスト\ICM1990.2.ocr.pdf` | 上の Vol. II と **バイト同一** | `f89c10fee4613583` |
| `papers/ihara-ICM1990-p_galois_action_3_1_1.jpg` / `文献リスト\ihara_xyz=1.JPG` | **同一内容**(印刷 **p.106 下半**の抜き) | — |

**ページ対応(本便で確定)**: Vol. I の PDF ページ $=$ 印刷ページ $+88$。**印刷 p.103 = PDF 191、p.105 = PDF 193、p.106 = PDF 194**。抜き画像 `ihara_xyz=1.JPG` は **印刷 p.106**(§3 見出し〜(3.1.1) の Remark 途中まで)で、ページ末尾の断ち位置が PDF 194 と一致する。

> ⟹ 【具申 1】`papers/ihara-ICM1990-braids-galois-arithmetic-functions.pdf` は Vol. II なので改名(例 `ihara-ICM1990-vol2-NOT-ihara.pdf`)を推奨。UC-5 を「在庫にあるのに読めない」と誤認する罠になる。

### 1.2 逐語引用 — Ihara, ICM Kyoto 1990, Vol. I, §2.3(印刷 p.105)

> **For a finite etale covering $Y\to X$ over $\overline{\mathbb Q}$, the fiber above $\vec{ij}$ consists of points $P\in\overline Y(\overline{\mathbb Q})$ above $i$ given together with a "topological branch" (i.e., a lifting of $I_{ij}$) at each $P$.** Here $\bar f:\overline Y\to\mathbb P^1$ is the compactification of $f$. In order to define the $G_{\mathbb Q}$-action on $\hat\pi_1(X(\mathbb C);a,b)$ for $a,b\in\mathbb B$, it suffices to give an *algebraic* interpretation of the branches at $P$. One way to put it is as follows. (This device proved to be useful [A–I₁].) Let $t_{ij}$ be the linear fractional function $\mathbb P^1\to\mathbb P^1$ which maps $i,j,k$ to $0,1,\infty$, respectively. **Then a branch at $P$ is a local embedding of the local ring of $\overline Y$ at $P$ into the ring of *Puiseux series* in $t_{ij}$** which extends: (i) the obvious embedding of the local ring of $\mathbb P^1$ at $i$ into the ring of power series in $t_{ij}$, and (ii) the residue field embedding determined by the geometric point $P$. **The corresponding topological branch is obtained by the principle to choose "the positive real root for $t_{ij}^{1/e}$, on $I_{ij}$". The group $G_{\mathbb Q}$ acts on the fibers above $\vec{ij}$ via its action on the Puiseux coefficients $\in\overline{\mathbb Q}$.** One may prefer to reinterpret this in terms of the normalization of the fiber product of $f$ with $\operatorname{Spec}\mathbb C[t_{ij}^{1/e}]$ ($e$: the ramification index).

**画像出典**: `papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf` PDF p.193 = 印刷 p.105(本便でレンダリングして直読)。

### 1.3 補題 BR との突合 — 逐語で一致する 4 点

| 補題 BR の要素(spec §3.1) | Ihara ICM §2.3 の逐語 | 判定 |
|---|---|---|
| 接基点 $\vec{01}$ 上のファイバー = 「$0$ の上の点 $P_0$ + 枝」 | 「the fiber above $\vec{ij}$ consists of points $P$ above $i$ given together with a topological branch at each $P$」 | **一致** |
| 枝 = $t^{1/9}$ の Puiseux 級数($s_j=\zeta_9^jc_0^{-1/9}t^{1/9}+O(t^{2/9})$) | 「a branch at $P$ is a local embedding … into the ring of Puiseux series in $t_{ij}$」($e=9$) | **一致** |
| 「$\sigma$ は**係数に作用し $t^{1/9}$ を固定する**」標準延長 | 「**$G_{\mathbb Q}$ acts on the fibers above $\vec{ij}$ via its action on the Puiseux coefficients**」 | **一致(これが BR の全内容)** |
| BR-3 の実根 pin($c_0^{1/9}$ を実に取る) | 「the principle to choose **the positive real root for $t_{ij}^{1/e}$, on $I_{ij}$**」 | **一致**(pin の対象が $t^{1/e}$ 側か $c_0^{1/9}$ 側かの差は、$t>0$ 実の上で同一の枝を選ぶ:§1.5 の対応表参照) |

**残る差分(正直に)**: Ihara は**枠組み**を与えるが、**分岐点の局所主係数 $c_0$ に付く Kummer コサイクル $e_0$ の閉形式**($\zeta_9^{e_0}:=\sigma(c_0^{1/9})/c_0^{1/9}$、$\sigma(s_j)=s_{\chi j-e_0}$)を**書き下してはいない**。したがって:

$$\boxed{\text{補題 BR} \;=\; \text{[Ihara ICM §2.3 の枠組み(逐語)]} \;+\; \text{[2 行の初等系(自前・spec §3.1 の証明)]}}$$

**格**: `枠組み = 逐語・文献裏取り` / `閉形式 = paper-proof(初等・2 行)`。**「正典に逐語根拠なし」は取り下げてよい**。

**否定側の在庫確認(申告)**: Ihara, Ann. of Math. **123** (1986) 43–106 の在庫抜き 15 ページ(pp.43–55, 105–106; `文献リスト\井原annals\`)を精読させたが、**$\sigma(s_j)=s_{\chi j-e_0}$ 型の明示公式・Puiseux 係数による枝の定義は該当なし**。最も近いのは p.52–53 の Kummer character $\kappa_i$ だが、これは**幾何的惰性生成元 $x_i$ の $\pi^{1/l^n}$ への作用**であって $G_{\mathbb Q}$ 側のコサイクルではない。pp.56–104 は未提供のため **UNKNOWN**。

### 1.4 ★ 副産物 — **T-4(DIR)に文献 pin が立った**

**逐語(印刷 p.103・§2.1)**:

> Since all finite coverings of $X(\mathbb C)$ are algebraic and defined over $\overline{\mathbb Q}$ …, we may assume that $f$ runs over all finite etale coverings of $X\otimes\overline{\mathbb Q}$. If $a,b\in X(\mathbb Q)$, each $\sigma\in G_{\mathbb Q}$ induces the fiber bijections $f^{-1}(a)\xrightarrow{\ \sim\ }(\sigma f)^{-1}(a)$, $f^{-1}(b)\xrightarrow{\ \sim\ }(\sigma f)^{-1}(b)$; hence **$\sigma$ acts on $\hat\pi_1(X(\mathbb C);a,b)$ by**
> $$\{\hat p_f\}\longrightarrow\{\sigma\circ\hat p_{\sigma^{-1}f}\circ\sigma^{-1}\}.$$

> *Example.* Take $X=\mathbb P^1-\{0,\infty\}$ and $b=1$. … Write $\sigma(\zeta_N)=\zeta_N^{\chi(\sigma)_N}$. Then $p_{f_N}$ acts on $f_N^{-1}(1)$ by $\theta\longrightarrow\zeta_N\theta$, and $\sigma$ acts on $f_N^{-1}(1)$ by $\theta\longrightarrow\theta^{\chi(\sigma)_N}$. Therefore,
> $$\sigma\circ p_{f_N}\circ\sigma^{-1}=p_{f_N}^{\chi(\sigma)_N}.\qquad(2.1.2)$$

**合成規約(§2.1 (2.1.1)・印刷 p.102 逐語)**: $\pi_1(X(\mathbb C);b,c)\times\pi_1(X(\mathbb C);a,b)\to\pi_1(X(\mathbb C);a,c)$ — **右因子が先**(= 関数合成)。同 p.103 の「round trip $p'^{-1}\cdot p$」($p,p'\in\pi_1(X;a,b)$ に対し $\pi_1(X,a)$ の元)も同じ向き。上の Example の計算($\sigma\circ p\circ\sigma^{-1}(\theta)=\sigma(\zeta_N\theta^{\chi^{-1}})=\zeta_N^\chi\theta$)がこの向きでのみ整合する。

**翻訳(工房規約への)**: 置換の右作用を $P^{\tilde F}:=F(P)$ で書くと $(F\circ G)^{\sim}=\tilde G\tilde F$。したがって

$$m(\sigma\gamma)\;=\;\bigl(\sigma\circ m(\gamma)\circ\sigma^{-1}\bigr)^{\sim}\;=\;\rho^{-1}\,m(\gamma)\,\rho,\qquad \rho:=\tilde\sigma\;(:P\mapsto\sigma P)$$

すなわち **dir1 そのもの**。**機械確認**(`connect_uc_ab.py` §3): $\chi\in\{1,2,4,5,7,8\}$・$e_0\in\mathbb Z/9$ の全 54 組で $(\sigma\circ\mathrm{SH}\circ\sigma^{-1})^{\sim}=\rho^{-1}\mathrm{SH}\rho$ が成立(`True`)。また dir1 = dir2 となるのは $\chi\in\{1,8\}$ のみ(`{1: True, 2: False, 4: False, 5: False, 7: False, 8: True}`)。

> ⟹ **UC-9(「DIR の pin は測定層で空虚。dir1 の採択は $\chi\not\equiv\pm1$ 層からの外挿である」)の身分が変わる。** dir1 は**規約の逐語出典**を得たので、$\chi\not\equiv\pm1$ 層への外挿に依存しない。DC-21 は依然「実装が DIR に効いているか」の器械として有用だが、**T-4 の根拠ではなくなった**。
> ⚠ 射程: 本 pin は「$\rho$ を $P\mapsto\sigma P$ に取る」ことと組で効く(spec §3.3′(d) の no-op 注意)。Ihara の $\sigma$ もファイバー上の $P\mapsto\sigma P$ であり、**組が一致している**。

### 1.5 連結規約の対応表(要求された表)

| 規約項目 | Ihara ICM 1990(逐語・ページ) | 工房正本(`connect_ben1_conv.py` FROZEN / spec §3.2) | 判定 |
|---|---|---|---|
| 基点 | $\vec{01}$ = arrow から $I_{01}$(p.105「The base point $\vec{ij}$ plays the same role as the open interval $I_{ij}$ on $\mathbb R$ bounded by $i,j$ and not containing the third point $k$」) | `tangential 01vec (from 0 towards 1 along the real axis)` | **一致** |
| $\zeta_N$ の基準 | $\zeta_N=\exp(2\pi i/N)$(p.103 Example 逐語) | `zeta_9 = exp(2*pi*i/9) via the fixed complex embedding` | **一致** |
| $\chi$ の定義 | $\sigma(\zeta_N)=\zeta_N^{\chi(\sigma)_N}$(p.103)、$\chi:G_{\mathbb Q}\to\hat{\mathbb Z}^\times$(p.104 (2.1.3)) | 同一 | **一致** |
| $\gamma_0$ の向き | $p_{f_N}$($0$ のまわりの正のループ)は $\theta\mapsto\zeta_N\theta$(p.103) | $\gamma_0: t^{1/9}\mapsto\zeta_9t^{1/9}$、$m(\gamma_0)=\mathrm{SH}: j\mapsto j+1$ | **一致**(反時計回り = 正) |
| 枝の実 pin | 「the positive real root for $t_{ij}^{1/e}$, on $I_{ij}$」(p.105) | BR-3 の $c_0^{1/9}\in\mathbb R$(9 が奇ゆえ一意) | **一致**(いずれも $t\in(0,\varepsilon)$ 実上の実枝を $j=0$ に置く) |
| Galois の作用 | Puiseux 係数への作用(p.105) | 「係数に作用し $t^{1/9}$ を固定」 | **一致** |
| 同変性の向き | $\{\hat p_f\}\mapsto\{\sigma\circ\hat p_{\sigma^{-1}f}\circ\sigma^{-1}\}$、(2.1.2)(p.103) | dir1 $m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho$、$\rho:P\mapsto\sigma P$ | **一致**(§1.4 の翻訳) |
| 語の合成 | (2.1.1) 右因子が先(= 関数合成)(p.102) | 規約 W-1: paper $(AB)\cdot i=A\cdot(B\cdot i)$ ⟷ GAP $i^{B*A}$ | **一致** |
| 生成元 $x$ | 「**a small positive loop around $0$, called $x$**」(p.106 逐語) | `x = loop around 0` | **一致(逐語)** |
| 生成元 $y$ | $y=p^{-1}\circ x'\circ p$、$x'$ = $x$ の $t\mapsto1-t$ による変換(p.106 逐語)⟹ $1$ のまわりのループを $\vec{01}$ に戻したもの | `y = loop around 1` | **一致**(1 行の読み取り。**独立逐語**は Annals 123 p.46「$x$, $y$ and $z$ generate inertia groups above $0$, $1$ and $\infty$ respectively」) |
| 関係子 | $z=(xy)^{-1}$ は $\infty$ のまわりのループ、$xyz=1$(p.106 Remark と (3.1.1)(II)) | census `zElt := (compactY*compactX)^-1`(GAP)= paper $(xy)^{-1}$ | **一致**(W-1 経由・機械 `z*Ybar*Xbar == id : True`) |
| 複素共役 | 「When $\sigma$ is the complex conjugation, $\chi(\sigma)=-1$, $f_\sigma=1$」(p.106) | BR-3 + [G-C8] の $m=17$, $\pi=\mathrm{id}$ | **一致** |

**不一致ゼロ**。⟹ **UC-5 は「文献裏取り済」へ格上げ可**。

---

## §2 (b) UC-5′ — 2401.06870 の $f$ 規約の逐語照合

### 2.1 逐語引用(`papers/2401.06870-gt-shadows-gentle-version.pdf` — **3 箇所すべてページ画像で直読・照合済**)

**§2.1(印刷 p.6 = PDF p.6)**【画像照合済】:
> To introduce $\widehat{\sf GT}_{gen}$, we denote by $E_{\hat m,\hat f}$ the following group homomorphism from ${\rm F}_2$ to $\widehat{\rm F}_2$
> $$E_{\hat m,\hat f}(x):=x^{2\hat m+1},\qquad E_{\hat m,\hat f}(y):=\hat f^{-1}y^{2\hat m+1}\hat f,\qquad(2.1)$$
> where $(\hat m,\hat f)\in\widehat{\mathbb Z}\times\widehat{\rm F}_2$.

**Proposition 3.2(印刷 p.11 = PDF p.11)**【画像照合済】:
> For every $[m,f]\in{\sf GT}_{pr}({\sf N})$, the formulas
> $$T_{m,f}(\sigma_1):=\sigma_1^{2m+1}{\sf N},\qquad T_{m,f}(\sigma_2):=f^{-1}\sigma_2^{2m+1}f\,{\sf N}$$
> define a group homomorphism $T_{m,f}:{\rm B}_3\to{\rm B}_3/{\sf N}$.

**§1(印刷 p.2)**: $x_{12}:=\sigma_1^2$, $x_{23}:=\sigma_2^2$、$\widehat{\rm F}_2$ は $\langle\sigma_1^2,\sigma_2^2\rangle$ の副有限完備化と同定。
**(1.14)(1.15)(印刷 p.5)**【画像照合済】: $\theta(x):=y,\ \theta(y):=x$;$\ \tau(x):=y,\ \tau(y):=y^{-1}x^{-1}$。

**Prop 3.4 の証明中 (3.13)(印刷 p.12 = PDF p.12)**【画像照合済】:
> $$x^m f(z,x)z^m f(y,z)y^m f\in{\sf N}_{{\rm F}_2},\qquad(3.13)$$
> where $z:=y^{-1}x^{-1}$.

### 2.2 記法の翻訳(直突合の前に — CV-9 の教訓)

| 論文の記法 | 工房の記法 | 翻訳規則 |
|---|---|---|
| $\hat m$ / $m$、$2m+1$ | $\chi$、$m=(\chi-1)/2$ | $\chi:=2m+1$。Ihara は $\lambda=\chi(\sigma)$、$m=\frac12(\lambda-1)$(p.106 (3.1.1)(II))— **同一** |
| $\sigma_1,\sigma_2\in B_3$ | — | $x=x_{12}=\sigma_1^2$、$y=x_{23}=\sigma_2^2$(定義ノート §1 と論文 §1 が一致) |
| $f\in F_2$(語) | $\pi$(9-block の具体置換) | 規約 W-1(paper 語 $\to$ GAP)+ W-2(prepend 評価) |
| 論文の juxtaposition | Ihara の $\circ$(関数合成) | §2.3 で機械確認(hexagon の一致) |
| $z:=y^{-1}x^{-1}$ | $z=(xy)^{-1}$、census `(Ybar*Xbar)^-1` | 同一(W-1) |

**W-1 翻訳の機械確認**(`connect_uc_ab.py` §2): paper 語 $f^{-1}y^\chi f$ を W-2(prepend)で評価すると GAP で $\pi\,\bar Y^\chi\,\pi^{-1}$(= **読み B**)、append で評価すると $\pi^{-1}\bar Y^\chi\pi$(= 読み A)。両者は実際に相異なる(`readings_differ: True`)。⟹ **(★) の左辺 $\pi(\cdot)\pi^{-1}$ は (2.1)/Prop 3.2 の W-1 翻訳そのもの**。

### 2.3 ★ 積規約の決定的照合 — hexagon の letter-for-letter 一致

論文 2401.06870 は**純代数**であり、幾何的向き($x$ が $0$ のまわりか)も積の時間順も明記しない。しかし**hexagon の語**が両論文の積規約を同時に pin する:

| 出典 | 語 |
|---|---|
| Ihara ICM (3.1.1)(II)(印刷 p.106)【画像照合済】 | $f(z,x)\,z^m\,f(y,z)\,y^m\,f(x,y)\,x^m=1$($xyz=1$、$m=\frac12(\lambda-1)$) |
| Dolgushev–Guynee (3.13)(印刷 p.12)【画像照合済】 | $x^m\,f(z,x)\,z^m\,f(y,z)\,y^m\,f(x,y)\in{\sf N}_{{\rm F}_2}$($z=y^{-1}x^{-1}$) |

**機械(自由群での還元・`connect_uc_ab.py` §1)**:
- `x^m . (Ihara II) . x^-m == (Dolgushev 3.13) : True` — **同一の語の巡回回転**。
- 逆順転写 $x^m f(x,y)y^m f(y,z)z^m f(z,x)$ は Ihara (II) の巡回回転**ではない**(`False`)。

⟹ **もし一方が反対の積規約を採っていれば転写は巡回回転にならない。両論文は同一の積規約である。** Ihara の積は (2.1.1) より関数合成(右因子が先)であり、これは工房の規約 W-1 と同一。

### 2.4 正本(`docs/week1-定義ノート.md`)との突合

| 正本の記述 | 原論文 | 判定 |
|---|---|---|
| §2「$T_{m,f}$: $\sigma_1\mapsto\sigma_1^{2m+1}N$, $\sigma_2\mapsto f^{-1}\sigma_2^{2m+1}fN$(Prop 3.2)」 | Prop 3.2 逐語 | **一致(逐語)** |
| §2「合成 (3.53): $E_{m,f}(x)=x^{2m+1}$, $E_{m,f}(y)=f^{-1}y^{2m+1}f$」 | (2.1) 逐語 | **一致(逐語)** |
| §2「簡約 hexagon (3.11) $\tau^2(y^mf)\tau(y^mf)y^mf\in N_{F_2}$」 | (3.11) 逐語 | **一致(逐語)** |
| §1「$z:=(xy)^{-1}$($xyz=1$)」 | (3.13) の $z:=y^{-1}x^{-1}$ | **一致** |
| §3「$\psi_n$: $x\mapsto(r,s,s)$, $y\mapsto(rs,r,rs)$」【画像照合済】(2405 (3.1)) | — | (c) で使用 |

$$\boxed{\textbf{UC-5′ = 閉鎖。T-3 は正本どおり } \sigma(y)=f^{-1}y^\chi f\text{。原文と逐語一致。}\ \varepsilon_B \text{ は反転しない。}}$$

**⚠ 副次的な注意(CV-9 型の罠・申告)**: Ihara は**別の論文で別の正規化**を使う。Ann. of Math. **123** (1986) p.55 では $\Phi^*=\{\sigma:\sigma x\sim x^\alpha,\ \sigma y\approx y^\alpha,\ \sigma z=z^\alpha\}$ とし、$\sigma y=t\,y^\alpha t^{-1}$($t\in\mathfrak F'$、**共役子が左**)、正規化されるのは $x$ ではなく $\boldsymbol z$。ICM 1990 (2.3.2) の $f_\sigma$ と Annals の $t$ は $t=f^{-1}$ の関係。**「Ihara の $f$」と言うときはどちらの論文か必ず明記すること。** 工房が使うのは **ICM 1990 の $f_\sigma$**(= Dolgushev の $\hat f$)。

---

## §3 (c) UC-3″ — 二面体非対称による強制論証

### 3.1 census 27-block の現物(機械・`connect_uc_c.py`)

`search/week3-battery-common.g` L22–44(sha16 `aadf1afa5e1a171d`)の `MakeDn`/`MakeGn` を Python で独立再実装し、`search/d972_dovetail_core_v2.g` の `compactX/compactY` と census 関係子 `zElt=(compactY*compactX)^-1` を再構成した。

```
block 1 : Xbar| = [2,3,4,5,6,7,8,9,1] type (9,)        Ybar| = [2,1,9,8,7,6,5,4,3] type (2,2,2,2,1)   z| type (2,2,2,2,1)
block 2 : Xbar| = [1,9,8,7,6,5,4,3,2] type (2,2,2,2,1) Ybar| = [2,3,4,5,6,7,8,9,1] type (9,)         z| type (2,2,2,2,1)
block 3 : Xbar| = [1,9,8,7,6,5,4,3,2] type (2,2,2,2,1) Ybar| = [2,1,9,8,7,6,5,4,3] type (2,2,2,2,1) z| = [2,3,...,9,1] type (9,)
```

すなわち **$\psi_9: x\mapsto(r,s,s)$, $y\mapsto(rs,r,rs)$**(2405 (3.1)・定義ノート §3【画像照合済】)の 3 因子は、**9 重分岐点を $0,1,\infty$ に置いた 3 つの $D_9$ 被覆の直和**である。

**ben2 との照合(機械)**: `ben2_is_block1 : True` — 便2 [CONN-DIH] の $\bar X_{\rm dih}=r$, $\bar Y_{\rm dih}=s*r$ は **census 27-block の block 1 と逐語一致**。便2 が使った明示被覆 $\varphi=2/(1\pm T_9)$(passport $(9;2^41;2^41)$、9 重分岐点は **$\varphi=0$ の上**)は block 1 の被覆である。⟹ **[CONN-DIH] が $d_{00}$ を「$0$ の上の点の Kummer 指数」と読んだのは正しい**(整合性確認・格上げではない)。

### 3.2 司令塔案の検査 — **成立しない**(精密報告)

**案**: 二面体側の passport は非対称なので、サイクル型が分岐点を区別し、$\bar X$ の割当が強制される。

**ブロック内では正しい**(機械):

```
block 1 : 型 (9 ; 2^4 1 ; 2^4 1) と両立する巡回割当 = ['(g0,g1,ginf)']
block 2 : 同                                      = ['(g1,ginf,g0)']
block 3 : 同                                      = ['(ginf,g0,g1)']
```

**しかしブロックを渡ると壊れる**: 3 つのブロックは**それぞれ別の割当**を指し、$\psi_9$ は 3 配置の直和なので**全体としては対称**である。決定打は次の機械事実:

```
Belyi 9-block  : #{g : Xbar^g = Ybar and Ybar^g = z_census} = 1   g = [6,8,5,2,9,7,1,4,3]
dihedral 27-blk: 巡回相似を与えるブロック置換 = [(1,2,0)]  各ブロックの共役子は一意
```

$$\boxed{\ (\bar X,\bar Y,z)\ \text{は}\ (\bar Y,z,\bar X)\ \text{に}\ S_9\times S_{27}\ \text{内で共役である。}\ }$$

⟹ **census の生成元三つ組は $\tau$-対称であり、ブロック構造・サイクル型・位数のいかなる帳簿からも T-2 は決まらない。** これは「二面体非対称が Belyi 側を強制する」という着想の**反証**である。

**根の理由(代数側)**: GT-shadow の判定式そのものが $\tau$-対称である。簡約 hexagon (3.13) $=\tau^2(y^mf)\tau(y^mf)y^mf$ は $\tau$ を施すと自身の巡回回転になり、(3.12) $f(x,y)f(y,x)$ も (3.16)(3.17) 経由で $\tau$-整合。**$x,y,z$ の対称性を破るのは代数ではなく、外から与える正規化「$x$ = $0$ のまわりのループ」だけである。**

### 3.3 ★ 正しい閉鎖 — UC-3″(ii)「GT 正規化 $x=\gamma_0$」は**逐語 2 本**

**逐語 1 — Ihara ICM 1990, 印刷 p.106(§2.3)**:
> Now we consider $\pi_1(X(\mathbb C);\vec{01},\vec{10})$, $\pi_1(X(\mathbb C),\vec{01})$ and the Galois action on their completions. The first set contains an obvious element defined from the interval $(0,1)$. Call it $p$. **The second group contains a small positive loop around $0$, called $x$**, and $y=p^{-1}\circ x'\circ p$, where $x'$ is the transform of $x$ by $t\to1-t$ ($t=t_{01}$). This group is free on $x,y$.
>
> $$f_\sigma=p^{-1}\circ\sigma(p)\in\hat\pi_1(X(\mathbb C),\vec{01}).\qquad(2.3.1)$$
> Then $\sigma$ acts on the generators of $\hat\pi_1(X(\mathbb C),\vec{01})=\hat F_2$ as
> $$x\longrightarrow x^{\chi(\sigma)},\qquad y\longrightarrow f_\sigma^{-1}\cdot y^{\chi(\sigma)}\cdot f_\sigma.\qquad(2.3.2)$$
> … **When $\sigma$ is the complex conjugation, $\chi(\sigma)=-1$, $f_\sigma=1$.**
>
> *Remark.* By (3.1.1)(I),(II) below, it follows also that **$z=(xy)^{-1}$ (a loop around $\infty$)** is mapped to $g_\sigma^{-1}z^{\chi(\sigma)}g_\sigma$, where $g_\sigma=f_\sigma(x,z)x^{\frac12(1-\chi(\sigma))}$.

**画像出典**: `文献リスト\ihara_xyz=1.JPG`(= `papers/ihara-ICM1990-p_galois_action_3_1_1.jpg`)は同ページの下半(§3 見出し以降)。上半(§2.3 の (2.3.1)(2.3.2))は `papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf` **PDF p.194 = 印刷 p.106** をレンダリングして直読。

**逐語 2 — Ihara, Ann. of Math. 123 (1986), 印刷 p.46 §0-3 および p.51 §I.2**:
> Consider the tower of all pro-$l$ étale coverings of $\mathbb P^1_{\mathbb Q}\setminus\{0,1,\infty\}$. The total Galois group of this tower can be identified with $\mathfrak F$, via an isomorphism $\iota$, **in such a way that $x$, $y$ and $z$ generate inertia groups above $0$, $1$ and $\infty$ respectively.**

> *Definition.* … **Later, we restrict ourselves to the case $r=2$, taking the points $(0,1,\infty)$ (in $t$-coordinates) for $(P_0,P_1,P_2)$, and writing $(x,y,z)$ instead of $(x_0,x_1,x_2)$.**($x_0x_1\cdots x_r=1$、p.49 (1))

**画像出典**: `文献リスト\井原annals\iharaannals46.JPG`, `iharaannals51.JPG`, `iharaannals49.JPG`。

**⟹ 割当の連鎖(すべて逐語 or 機械)**:

$$x=\gamma_0,\;y=\gamma_1,\;z=(xy)^{-1}=\gamma_\infty \;\underset{\text{W-1}}{\longmapsto}\; \bar X=m(\gamma_0),\ \bar Y=m(\gamma_1),\ z_{\rm census}=(\bar Y\bar X)^{-1}=m(\gamma_\infty)$$

機械確認: `census z*Ybar*Xbar == id : True`、`ben1 relator Zbar=(Xbar*Ybar)^-1` は別元(CC-8 の再現)。

**格の変化**: spec §3.8.2 は段 4(GT 正規化)を「**producer コードにも定義ノート §3 にも明示されていない**」コード外仮定としていた。本便で **正典外だが一次文献に逐語 2 本**が立った。⟹ `コード外の幾何仮定` → `逐語・文献裏取り(規約)`。ただし**依然として「規約」であり、census からは導けない**(§3.2 の $\tau$-対称性が証明)。この二面性を cert に明記すべきである。

### 3.4 ★ UC-3″(i)「複素共役 = $\rho_{\rm mir}$」は幾何仮定ではなく**強制**

**論証**:
1. Ihara p.106 逐語: 複素共役 $c$ に対し $\chi(c)=-1$, $f_c=1$。
2. ⟹ (2.3.2) より $c$ の $\hat F_2$ 作用は $x\mapsto x^{-1}$, $y\mapsto y^{-1}$(**共役子なし**)。
3. dir1(§1.4 で文献 pin 済)より $m(cx)=\rho_c^{-1}m(x)\rho_c$、すなわち $\bar X^{-1}=\bar X^{\rho_c}$ かつ $\bar Y^{-1}=\bar Y^{\rho_c}$。
4. **機械**: $\#\{g\in S_9:\bar X^g=\bar X^{-1}\wedge\bar Y^g=\bar Y^{-1}\}=\mathbf 1$、その唯一元は $(6,2,5,7,3,1,4,9,8)=\rho_{\rm mir}$(`simultaneous_inverter_is_rmir : True`)。

$$\boxed{\ \rho_c=\rho_{\rm mir}\ \text{は強制。「同定するのは幾何仮定である」という spec §3.8.2 の自認は過大であった。}\ }$$

**残る幾何入力は BR-3 のみ**、すなわち「分岐ラベル上で複素共役が $j\mapsto-j$」。これは §1.2 の Ihara p.105 の実根 pin(「the positive real root for $t_{ij}^{1/e}$, on $I_{ij}$」)+ $c_0^{1/9}\in\mathbb R$ の一意性から従う(spec §5.5 手順 2)。⟹ **段 3 もコード外だが文献裏取りされた**。
(参考・機械: 二面体 block 1 でも同時反転元は一意で $\bar Y_{\rm dih}$ に一致 — 構造の平行性の確認)

### 3.5 ★★ 新事実 — T-2 は SELECT を反転させない($a\equiv0$ による測定消滅)

spec §3.8.2 は「この 2 段が誤っていた場合 … 変わりうるのは $L$ と、したがって $a$ の**符号**である」と書いた。**これは誤り**である。機械(`connect_uc_c2.py`):

| T-2 の候補(census 関係子で許される 3 巡回割当) | 二重 pin $L$ の解数 | 測定層 $m=0,9$ での $a(e_0=0..8)$ |
|---|---|---|
| **(A)** $x=\gamma_0,y=\gamma_1,z=\gamma_\infty$(採用) | **1**($L=(2,5,9,6,7,4,1,8,3)$ = 凍結値) | $[0,1,2,3,4,5,6,7,8]$ = $+e_0$ |
| (B) $x=\gamma_1,y=\gamma_\infty,z=\gamma_0$ | **0**(鏡映 pin が排除・spec K-12 を再現) | — |
| (C) $x=\gamma_\infty,y=\gamma_0,z=\gamma_1$ | **1**($L'=(2,6,4,5,8,9,3,7,1)$ = spec の値) | $[0,0,0,0,0,0,0,0,0]$ = **恒等的に 0** |

**(C) が $a\equiv0$ になる理由(紙・1 行)**: (C) では $m(\gamma_0)=\bar Y$、$\chi\equiv1$ ゆえ $\rho=L'^{-1}\mathrm{SH}^{-e_0}L'=\bar Y^{-e_0}\in\langle\bar Y\rangle$ が $\bar Y$ と可換 ⟹ (★) の右辺 $=\bar Y$ ⟹ $\pi\in C_{S_9}(\bar Y)=\langle\bar Y\rangle$ ⟹ $\pi=\bar X^a\bar Y^{-a}$ と併せて $a=0$。∎

**帰結**(spec §1.2 の判定則 SELECT $=$ NN-12 if $a\equiv k\not\equiv0$ / NN-09 if $a\equiv-k\not\equiv0$ / **UNDECIDABLE if $a\equiv0$ or $k\equiv0$**):

$$\boxed{\ \text{T-2 が (C) であったなら } a\equiv0 \Rightarrow \textbf{UNDECIDABLE}\ (\text{[G-C6]/DC-9 が発火})。\ \textbf{NN-12 を出す T-2 分岐は存在しない。}\ }$$

⟹ **SELECT = NN-09 は T-2 に対して頑健**。T-2 は「符号反転リスク」ではなく「**測定消滅リスク**」であり、それは事前登録ゲートで捕まる(便2 の実走では発火せず — `[G-C6] discriminating (a,k both != 0 mod 3) : True`)。

**追加の機械事実**: census の**行集合**は $\tau$-不変**ではない**(全 12 層で $\tau(\pi_m)\ne\pi_m$、$\tau^2$ も同様)。生成元三つ組は $\tau$-対称なのに行集合は非対称 — 非対称の出所は 2405 Thm 4.3 の $\delta=(r^{2k},r^{-2k},r^{\varkappa(m)})$ の**第 3 成分が $m$ のみに依存する**ことである(便1 [G-C5′] が 12/12 で確認済)。

### 3.6 (c) の verdict

| 項目 | 判定 |
|---|---|
| 司令塔案(二面体非対称 ⟹ Belyi 束縛の強制) | **成立しない**。27-block は 3 配置の直和で $\tau$-対称(機械・§3.2)。**穴の所在**: 「$X$ の 27-block が回転型」は block 1 についてのみ真で、block 2/3 では $Y$/$z$ が回転型。ブロック番号の意味は census 構成の任意選択であり、幾何を担わない |
| UC-3″(i) 鏡映 pin の幾何 | **閉鎖(強制へ置換)** — 幾何仮定は不要。$f_c=1,\chi_c=-1$(逐語)+ dir1(逐語)+ 一意性(機械) |
| UC-3″(ii) GT 正規化 $x=\gamma_0$ | **閉鎖(逐語 2 本)** — ただし**規約**であり census からは導けない(これも機械で証明) |
| SELECT への影響 | **なし**。代替 (C) は UNDECIDABLE を生むのみ |

$$\boxed{\ \textbf{UC-3″ = 「文書依存」から「逐語 2 本 + 強制 + 機械」へ。測定 + 機械だけでの閉鎖は不可能であることも同時に証明された。}\ }$$

---

## §4 spec v1.2 への訂正具申(4 件)

| # | spec の記述 | 本便の所見 | 格 |
|---|---|---|---|
| **U-1** | §3.1「**格 = paper-proof(自前・初等)。⚠ 正典に逐語根拠なし**」 | **枠組みは Ihara ICM 1990 §2.3(p.105)に逐語**。閉形式のみ自前 2 行 | 逐語 |
| **U-2** | §3.8.4 T-4 の根拠欄「補題 EQ の導出 + 非循環 pin … **中**。pin は $\chi\equiv\pm1$ で空虚」 | **Ihara p.103 の Galois 作用の定義 + (2.1.2) が dir1 を直接与える**。空虚性に依存しない。UC-9 も同時に改善 | 逐語 + 機械 |
| **U-3** | §3.8.2「コード外(その 1)… **それを複素共役と同定するのは幾何仮定である**」 | **仮定ではなく強制**($f_c=1$, $\chi_c=-1$, dir1, 同時反転元の一意性) | 逐語 + 機械 |
| **U-4** | §3.8.2「この 2 段が誤っていた場合 … 変わりうるのは $L$ と、したがって $a$ の**符号**」 | **誤り**。生き残る唯一の代替 (C) は $a\equiv0$ 恒等 ⟹ UNDECIDABLE。**符号は反転しない** | 機械・厳密 |

**在庫の訂正 1 件**: §1.1 の【具申 1】(`papers/ihara-ICM1990-braids-galois-arithmetic-functions.pdf` は Vol. II)。

---

## §5 残る UNKNOWN(一級・申告)

| # | 内容 | 状態 |
|---|---|---|
| **UC-5 の残り** | 補題 BR の**閉形式**($e_0$ の Kummer コサイクル)そのものの逐語出典 | **UNKNOWN**。ICM 1990 全文・Annals 123 の在庫 15 ページには無い。Annals 123 pp.56–104 は**未読**(在庫外)。Anderson–Ihara [A–I₁] (Ann. Math. 128 (1988) 271–293) が最有力候補 — **【文献要請 3】** |
| **UC-3″ の身分** | 「$x=\gamma_0$」は逐語 2 本だが**規約**であり、census からは原理的に導けない($\tau$-対称性・機械証明) | **閉鎖(規約として)**。「測定だけで閉じる」は**不可能と判明** |
| **[G-C2]** | 便1 の数値解析接続($Y_{\rm geom}$ 再現)は本便の射程外 | 未検分。ただし §3.5 より、たとえ [G-C2] が落ちても SELECT は NN-09 か UNDECIDABLE のいずれか |
| **UC-2 ($\varepsilon_D$)** | 本便の射程外 | 便2 の管轄 |
| **積規約の第三者確認** | Ihara ICM (2.3.2) の「$\cdot$」と (2.3.1) の「$\circ$」の記号差 | 両者は同一基点のループの群積ゆえ同一と読んだ。**別記号を別演算と読む解釈は採らない**(hexagon の letter-for-letter 一致 §2.3 がそれを支持)。**この一段だけは解釈**である |

---

## §6 機械スクリプトと出所

| ファイル | 役割 | sha256(先頭 16) |
|---|---|---|
| `scratchpad/connect_uc_ab.py` | (a)(b): hexagon 語の一致・W-1 翻訳・(2.1.2)→dir1・関係子 | `815b8201667d8c53` |
| `scratchpad/connect_uc_ab_out.txt` | 同 出力 | `aab7e4f15d67d84d` |
| `scratchpad/connect_uc_c.py` | (c): 27-block 再構成・型・ben2 照合・$\tau$-対称・鏡映強制 | `7cbc9ac0361c21cc` |
| `scratchpad/connect_uc_c_out.txt` | 同 出力 | `1cf51625df239b27` |
| `scratchpad/connect_uc_c2.py` | (c): T-2 三候補の二重 pin と $a(e_0)$(**`connect_uc_c.py` §7 を supersede**) | `11c5a01247ef4f34` |
| `scratchpad/connect_uc_c2_out.txt` | 同 出力 | `e81bc17d3bf414ff` |

> ⚠ **自認**: `connect_uc_c.py` の **§7 は誤り**(代替割当でも pin (i) を $L^{-1}\mathrm{SH}L=\bar X$ のまま固定していた)。正しくは割当ごとに $m(\gamma_0)$ が変わる。`connect_uc_c2.py` が正しい版であり、§3.5 の表はそちらの出力である。前者の §7 は読まないこと。

**入力(すべて読み取り専用)**

| ファイル | sha256(先頭 16) |
|---|---|
| `scratchpad/connect_ben1_conv.py`(凍結規約) | `2336cece326487bd` |
| `scratchpad/connect_ben2_dih_out.json`(便2 [CONN-DIH] 出力) | `68a880494d69c84f` |
| `scratchpad/connect_spec_v1.md` v1.2 | `78da8fa13469955d` |
| `search/week3-battery-common.g`(MakeDn/MakeGn) | `aadf1afa5e1a171d` |
| `search/d972_dovetail_core_v2.g`(census 関係子) | `1c3348003805df87` |
| `papers/txt/2401.06870-gt-shadows-gentle-version.txt` | `407719ab12394d6b` |
| `papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf` | `a86ae342133e8f05`(全 sha256 は §1.1) |

**論文ページ pin**: Ihara ICM 1990 Vol. I — 印刷 p.103 = PDF 191、p.105 = PDF 193、p.106 = PDF 194(オフセット $+88$)。
**画像出典**: `C:\Users\81905\Desktop\文献リスト\ihara_xyz=1.JPG`(= 印刷 p.106 下半)、`...\井原annals\iharaannals46.JPG` / `iharaannals49.JPG` / `iharaannals51.JPG` / `iharaannals55.JPG`。
