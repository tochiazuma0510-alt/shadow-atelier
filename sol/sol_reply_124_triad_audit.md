# 返書 124 — TRIAD-972 前件束・二分法監査

## 0. 総合裁定

積荷 14 点の SHA-256 は **14/14 一致**した。監査対象は便 124 §1 の B1–B6 に限り、§2 の H1・Phase 1・UNRAM・σ・$u_9$ は報告として受領しただけで、本裁定の根拠には使っていない。

| 項目 | 裁定 |
|---|---|
| **B1** | **紙上 PASS（表記修理必須）**。$|X|=972$ と係数 12 の導出は通る。ただし積荷が指定した「導出正本」は別内容であり、作戦書の $12[L_9L_{S4}:\mathbf Q(\zeta_9)]$ は $L_9$ を full field と読むと係数 2 の二重計上になる。正しい式列を §1 に固定する。 |
| **B2** | **未解消**。P2・P3・P5 は開いたまま。とくに P5 は現在の「代表元の等号」では強すぎ、Kummer 部分群の等号へ直す必要がある。したがって測定された $[b]$ を $L_{S4}$ の radical と読む段はなお conditional。 |
| **B3** | **3 本とも紙上 PASS**。D9-VAL、GAUGE-18、測定部分群上の直接 RES-INJ-9 は正しい。副証明・周辺文言に小修理あり。 |
| **B4** | **DICHOTOMY-972 は紙上 PASS、SINGLE-BIT も自然性を一行補えば PASS**。ただし「決定手続き」は「A 型側の半決定／有限証明書探索」に直し、Phase 2 の列は cofinal と明記する。 |
| **B5** | **三層格は妥当**。ただし raw measurement と arithmetic interpretation の主語をさらに分けること。具体的な 648 の意味論は candidate / conditional のまま。 |
| **B6** | **prereg 順序は PASS**。有限深度から B 型を認定しない規律も守られている。Phase 2 の cofinality だけ補うこと。 |

したがって、**抽象的な群論二分法と 1-bit 補題は採用可**である。一方、測定値を代入した TRIAD-972 の具体的適用は、P1 の named framework、P2、P3/P5′ および監査範囲外から継承した R-1/model binding に相対的であり、現状は **HOLD** とする。測定値そのものを差し戻す裁定ではない。

---

## 1. B1 — $|X|=972$、係数 12、算術像の正しい導出

### 1.1 記号を分離する

以下の記号なら型が衝突しない。

\[
K:=\mathbf Q(\zeta_9),\qquad
E:=L_{9,\mathrm{Aff}}=K(\sqrt[9]{a}),\qquad
F:=L_{S4}=K(\sqrt[9]{b}),
\]

\[
L_{9,\mathrm{full}}:=E(i)=\mathbf Q(\zeta_{36},\sqrt[9]{a}),\qquad
d_9=[E:K],\quad d_{S4}=[F:K].
\]

RES-INJ-9 の下で

\[
r:=|\langle[a]\rangle\cap\langle[b]\rangle|
\]

を $\mathbf Q^\times/(\mathbf Q^\times)^9$ でも $K^\times/(K^\times)^9$ でも同じ値として扱える。$K$ は $\mu_9$ を含むので Kummer 理論から

\[
[EF:K]=|\langle[a],[b]\rangle|=\frac{d_9d_{S4}}r. \tag{1}
\]

### 1.2 $|X|=972$

$M=K^{(9)}\cap N_{S4}$ に対する命題 ROOF(4) は、共通の $m$／cyclotomic 水準上で

\[
GT(M)\cong GT(K^{(9)})\times_U GT(N_{S4}),\qquad |U|=6
\]

を与える。従って

\[
|X|=|GT(M)|=\frac{108\cdot54}{6}=972. \tag{2}
\]

同じ数え上げは $|\mathfrak F_0(M)|=9^2=81$ と $|\widetilde\chi(GT(M))|=12$ から $81\cdot12=972$ とも書ける。ROOF の Goursat 段は `ihnec_v1.md` 追補 D.2 の「$T_{m,f}$ は $S_3$ 上恒等」という補完を入れた形で通る。R4b と Phase 0 の直接列挙が同じ 972 を返しているので、**数値測定は cross-checked、上の導出は紙上 PASS**と分けて記帳する。

### 1.3 算術像と合成体

$\rho_M$ と二つの窓の算術射について

\[
\rho_i=R_i\circ\rho_M
\]

が reduction の自然性から従い、$R=(R_9,R_{S4})$ は $M=K^{(9)}\cap N_{S4}$ による CRT-INJ で単射である。従って

\[
\ker\rho_M=\ker\rho_9\cap\ker\rho_{S4},\qquad
A:=\operatorname{im}\rho_M\cong\operatorname{Gal}(L_{9,\mathrm{full}}F/\mathbf Q).
\]

よって

\[
|A|=[L_{9,\mathrm{full}}F:\mathbf Q]. \tag{3}
\]

$[EF:K]$ は 3 冪であり、$[K(i):K]=2$ だから $K(i)\cap EF=K$。従って (1)–(3) から、正しい同値な式列は

\[
\boxed{
|A|
=[L_{9,\mathrm{full}}F:\mathbf Q]
=6[L_{9,\mathrm{full}}F:K]
=12[EF:K]
=\frac{12d_9d_{S4}}r.}
\tag{4}
\]

したがって

\[
\boxed{|X\setminus A|=972-\frac{12d_9d_{S4}}r}. \tag{5}
\]

係数 12 の実体は

\[
[K:\mathbf Q]\,[K(i):K]=6\cdot2
\]

である。

### 1.4 必須の表記修理

作戦書 §8 の

\[
12[\,L_9L_{S4}:\mathbf Q(\zeta_9)\,]
\]

は、$L_9=L_{9,\mathrm{full}}$ なら誤りである。この場合の係数は 6 であり、12 を使うなら中括弧は必ず

\[
12[\,L_{9,\mathrm{Aff}}L_{S4}:K\,]
\]

と書くこと。数値公式 (5) は正しいが、現在の裸の $L_9$ 表記は theorem statement に残せない。

また `k9_t63_compose_v1.md` の主題は $d_9=\operatorname{ord}(a_9)$ の tower 合成であり、(2)–(4) の導出は載っていない。B1 の正本は実際には次へ分散している。

- `ihnec_v1.md` §6.3–6.5 と追補 D.2：$|GT(M)|=972$ と ROOF
- `r3_cards_audit_v1.md` §1.1：合成次数と $6r$
- 返書 120 F4：$i$ の次数互素修理、RES-INJ-9、R3-GAP-4/5

従って積荷の「導出正本」ラベルは差し替えるか、本返書の (1)–(5) を canonical addendum として pin すること。

なお旧 `r3_cards_audit_v1.md` の「$A\le\mathrm{Aff}$ なら $A^{ab}$ は $C_6$ の subquotient」は一般には成り立たない。ここは返書 120 の修理どおり、$F/K$ が 3 冪次数で $K(i)/K$ が次数 2 という互いに素な次数だけで処理すればよい。さらに full compositum に必要なのは $i\notin F$ だけでなく $i\notin EF$ であり、上の 3 冪対 2 の議論がそれを直接与える。

---

## 2. B2 — P1–P5 総監査

| 前件 | 現状態 | 監査判断 |
|---|---|---|
| **P1: TB1–TB4** | TB1–TB3 は retained framework、exact TB4 は global 供給 | **framework-relative**。`継承` は無条件の閉鎖を意味しない。定理の named hypotheses として残す。 |
| **P2: $(Z_{18}\text{-link})$** | S4 inventory は `not_assessed` | **OPEN**。SURJ-S4 の札を外せない。 |
| **P3: C1′(S4)** | 6 dessins のうち測定 dessin と intrinsic window の binding が未了 | **OPEN・load-bearing**。同じ群・passport・54 shadows だけでは 6 個を分離できない。H1 の「同一 $N_{S4}$」測定も、この functional/dessin binding を自動では閉じない。 |
| **P4: $A_{S4}$ full-pullback** | 算術論証未了 | **主張自体は OPEN**。ただし cardinality には不要。$\chi$ が全射なら graph 型でも $|A_{S4}|=6|A_{S4}\cap C_9|$ である。従って B1 の次数式の最小前件からは外し、full-pullback を本当に使う別命題にだけ残すべきである。 |
| **P5: $u_0=u_{S4}$** | 未確認 | **未解消かつ現在の形は強すぎる**。代表元の厳密等号は uniformizer・向きに依存し、Kummer 次数と $r$ に必要なのは部分群の同一性だけである。 |

ここで OPEN はすべて **UNKNOWN** であり、否定的な測定結果ではない。

P5 の正しい最小形は、C1′ と cusp/marking/normalization を固定した後の

\[
\boxed{
\left\langle \operatorname{res}_{K/\mathbf Q}[u_0^{-1}]_9\right\rangle
=
\left\langle [u_{S4}^{-1}]_9\right\rangle
\quad\text{in }K^\times/(K^\times)^9.}
\tag{P5'}
\]

向きまで固定できるなら類の等号へ強めてよいが、(5) と $r$ には (P5′) で足りる。逆元や $(\mathbf Z/9)^\times$ 乗は同じ巡回部分群を生成する。intrinsic class の $\mathbf Q$-降下も束縛できた場合、RES-INJ-9 により (P5′) は $\mathbf Q^\times/(\mathbf Q^\times)^9$ 内の同じ等号として読める。

`c1prime_s4_design_v1.md` §1 は、C1′ が無ければ測定 $u_0$ と intrinsic $u$ は別量だと明記している。従って P3 と P5 は独立な二つの魔法の橋ではなく、**P3 が dessin を束縛し、P5′ がその束縛の下で局所 Kummer 部分群を照合する一つの比較図式**としてまとめるべきである。

結論として、cert が出した $u_0^{-1}$ の素因子ベクトル・位数、および二つの raw vectors の交差計算はそのまま残る。しかしそれを $L_{S4}$ の $[b]$、TRIAD の $d_{S4}$・$r$ と同一視する段は P1/P2/P3/P5′ 条件つきである。このうち P3/P5′ が測定対象そのものを束縛する最大の未閉リンクである。

---

## 3. B3 — D9-VAL / GAUGE-18 / RES-INJ-9

### 3.1 D9-VAL

**PASS**。$K=\mathbf Q(\zeta_9)$ は 2 で不分岐なので、$\mathfrak P\mid2$ に対し $v_{\mathfrak P}(2)=1$。従って $a=2^7$ なら

\[
v_{\mathfrak P}(a)=7,\qquad v_{\mathfrak P}(a^3)=21.
\]

$K^\times/(K^\times)^9$ の指数は 9 だから位数候補は $1,3,9$。前二者ならそれぞれ $9\mid7$、$9\mid21$ が必要で、どちらも偽。よって $\operatorname{ord}_K([a])=9$。

ただしこれは **測定された class の位数**を確定する補題であり、その class が実際の $L_{9,\mathrm{Aff}}$ の radical であるという R-1/model binding の格は上げない。

独立第 2 証明の「$\mathbf Q(2^{1/9})$ の唯一の三次部分体」という一行は、そのままでは未証明である。修理するなら一意性を使わず、交叉が三次なら、2 は $x^9-2$ の Eisenstein 性によりその交叉で全分岐する一方、$\mathbf Q(\zeta_9)$ の部分体では 2 は不分岐、という矛盾を使えばよい。主証明には不要である。

### 3.2 GAUGE-18

**PASS**。同じ $F$-有理点の二つの $F$-有理 uniformizer なら

\[
s'=c_1s(1+O(s)),\qquad c_1\in F^\times,
\]

なので

\[
u_9'=u_9c_1^{-18}.
\]

従って法 18 の類、従って法 9 へ落とした類も不変である。

「残る唯一のゲージは Belyi scaling」という文は、$P_0,P_\infty$ と $0,1,\infty$ の標識を固定した場合に限り正しい。標識を外せば target の $S_3$-変換が残る。本文の $t(B_1)=t(B_2)=1$ は scaling を固定するので、**標識固定を仮定に一語加えれば PASS**。

周辺の単数表では $\zeta_{12}\notin\mathbf Q(\zeta_3)$ である。$\zeta_{12}$ を挙げるなら ambient field を $F_9=\mathbf Q(\zeta_{36})$ と書くこと。

### 3.3 RES-INJ-9

一般補題の $H^1(\Delta,\mu_9)=0$ 証明は返書 120 の裁定どおり **PASS**。$\Delta=C_6$ の生成元作用が $\times2$ なので $\sigma-1=\times1$ mod 9、従って cocycle を $\mu_9$ で調整して $\mathbf Q$ へ降ろせる。

今回の生成部分群上の直接証明も **PASS**。その元は $2^m3^{3j}$ と書ける。2-adic valuation から 9 乗なら $m\equiv0\pmod9$。残る非自明な $3^{3j}$ が 9 乗なら $K$ は $\mathbf Q(3^{1/3})$ を含むが、これは非 Galois 三次体であり、abelian extension $K/\mathbf Q$ の部分体にはなれない。よって核は自明である。

小修理として

\[
\mathbf Q^\times/(\mathbf Q^\times)^{18}
\cong \mathbf Z/2\ \oplus\!\bigoplus_p\mathbf Z/18
\]

であり、発火検問 §1.1 の表示は符号の $\mathbf Z/2$ を落としている。法 9 では符号が消えるので主結論には影響しない。

---

## 4. B4 — DICHOTOMY-972 と SINGLE-BIT

### 4.1 DICHOTOMY-972

**紙上 PASS**。$G:=GT(M)$、$A_{\rm ar}:=\rho_M(G_{\mathbf Q})$、

\[
P:=\mathcal{PR}_M(\widehat{GT}_{\rm gen})
\]

と書く。自然性から $A_{\rm ar}\le P\le G$。$P$ は有限群 $G$ の部分モノイドなので部分群であり、$A_{\rm ar}$ も群像だから部分群である。$|G|=972,|A_{\rm ar}|=324$ なら

\[
[G:A_{\rm ar}]=3.
\]

従って指数の乗法性だけで $P=A_{\rm ar}$ または $P=G$。前者なら $G\setminus A_{\rm ar}$ は全て A 型、後者なら全て B 型で、混在はない。正規性は不要である。

定理文には H1/H2 だけでなく、standing facts として

\[
A_{\rm ar}\le\mathcal{PR}_M(\widehat{GT}_{\rm gen})\le GT(M)
\]

および各写像の monoid/group homomorphism 性を一行明記すること。H1 が閉じたという本便 §2 の報告は受領するが、本返書では再監査していない。H2 の $|A_{\rm ar}|=324$ は P1/P2/P3/P5′ と R-1/model binding に依存するため、具体的適用はなお conditional である。

### 4.2 SINGLE-BIT

**一行補完つき PASS**。isolated $K\le M$ なら

\[
A_{\rm ar}=R_{K,M}(\rho_K(G_{\mathbf Q}))
\subseteq \operatorname{Im}R_{K,M}\subseteq G.
\]

指数 3 より像位数は 324 または 972。さらに必要な一行は、projection/reduction の自然性による

\[
P=\mathcal{PR}_M(\widehat{GT}_{\rm gen})
\subseteq\operatorname{Im}R_{K,M}. \tag{6}
\]

像位数 324 なら $\operatorname{Im}R_{K,M}=A_{\rm ar}$ で、(6) と $A_{\rm ar}\le P$ から $P=A_{\rm ar}$。像位数 972 はその深さで情報を与えず、中間値は前件・実装・自然性のいずれかの破れを示す。以上は正しい。

ただし §5.2/§5.3 の「A 型側の決定手続き」は強すぎる。深さの上界が無いため、正確には **A 型側の半決定、または有限証明書探索**である。また Phase 2 の一列だけで完全な半決定にするなら、その列が全 isolated refinements に対して **cofinal** であることが必要である。任意の降下列では検出窓を永久に外しうる。修理は次のいずれかでよい。

1. isolated refinements を全列挙する。
2. 有向性を使い、列挙済み refinements の有限交叉を順に取る cofinal chain を作る。

単調非増加は $R_{K_{d+1},M}=R_{K_d,M}\circ R_{K_{d+1},K_d}$ から従う。この factorization も Phase 2 に一行入れること。

### 4.3 用語・先行・U-10

- A 型 = non-genuine/fake、B 型 = genuine かつ非算術の非算術証人、という v1.1 の分離は正しい。
- BIT-252 の工房内先行を明記し、novelty を主張しない修理は正しい。
- §6.2 の「現象が線に依存しない証拠」は、二つの別窓で同じ**類型**が観測されたという弱い記述に留めること。同じ元または line-independent theorem を得たわけではない。
- B 型枝から直ちに言えるのは $\widehat{GT}_{\rm gen}$ 水準の非算術性までであり、$\widehat{GT}$ 水準の井原全射性へ渡すには U-10 が要る、という限定は正しい。

---

## 5. B5 — 格文言

次の主語分離なら PASS。

| 対象 | 記帳すべき格 |
|---|---|
| 宣言モデルから得た $[a]$ の raw class | **cross-checked**（3 実装系統） |
| その class を実際の $\lambda_9$ の class と読むこと | **candidate**（R-1/model binding に相対的） |
| $u_0^{-1}$ の raw vector・位数 | 測定として **cross-checked** |
| それを intrinsic $[b]$ と読むこと | **candidate / P3・P5′ 条件つき** |
| raw vectors の交差の位数 3 | **cross-checked measurement** |
| それを TRIAD の $r$ と読むこと | **candidate / P3・P5′ 条件つき** |
| $|X|=972$ | 数値は **cross-checked**、紙導出は本返書で PASS |
| 648 という代入結果 | 整数演算として再現可能。ただし算術像の個数としては **candidate / conditional** |
| DICHOTOMY/SINGLE-BIT の抽象群論 | **紙上監査 PASS**。具体 instance は H2 と前件束に相対的 |

したがって「測定の格は解釈の格を上げない」という v1.1 の原則は正しい。`r=3 cross-checked（条件つき）` は、さらに `r_raw=3 cross-checked / r_TRIAD=3 candidate conditional` と二行に割ると混乱が消える。Lean 証明書は無いので、本返書は verified の語を成果格として付さない。

---

## 6. B6 — prereg・停止規則・有限深度規律

### 6.1 出力前凍結

順序は通っている。

- P8 v3.2: commit `aa67e708...`（2026-08-12 23:32 JST）
- r card 本体: commit `0e0133d9...`
- r card 追記 1: commit `34b6dccd...`（2026-08-13 06:31 JST）
- $a$ cert: commit `2ed6f871...`（06:53 JST）
- r cert: commit `302b6f4f...`（07:01 JST）

r cert 内でも三つの prereg 文書の expected/actual digest が一致している。P8 文書末尾の `未凍結` は起草時の自己申告であり、その後の司令塔による commit/hash freeze が外部記録として凍結を成立させている。測定後に score rule を改変した形跡はない。

P8 v3.2 S-3 の「$a_9$ 側」は型が曖昧である。凍結 schema と実際の cert は正しく $[a]\in\mathbf Q^\times/(\mathbf Q^\times)^9$ を使っているので今回の測定は無効にならないが、次版では `法9へ降下した [a] 側` と書き換えること。

### 6.2 Phase 規律

- Phase 1 の 324/972/中間停止規則は測定前に固定されている。
- 324 は有限証明書、972 は情報なし、という非対称性は正しい。
- 有限個の 972 を B 型認定に使わない規律は守られている。
- Phase 2 は §4.2 のとおり cofinality と reduction の factorization を追記する。
- 到達深度を申告する規律も妥当。

以上により prereg 自体は PASS。ただし prereg が守られたことは P3/P5′ の数学的前件を成立させない。この二つを混同しないこと。

---

## 7. 報告のみの境界・NAME-COLLIDE

- H1 閉鎖は報告として受領。Phase 1 の後着生値は本監査に使っていない。
- UNRAM、σ、$u_9$ の追加解釈は本便では裁定しない。積荷の σ v1 は digest 照合だけであり、後続台帳の向き修理を経た資産と混同しない。
- $K^{(5)}$ の封印量には接触していない。新しい $u/c$ 計算も行っていない。
- **NAME-COLLIDE**: 今後は `L9_full` と `L9_Aff`、`a9_mod18` と `a_mod9`、`A_arith` と A 型を必ず分記する。E1 の (S3) と FAM §V.2.1 の (S3) も裸の `(S3)` と書かない。

## 8. 発効条件

次の四点を反映した版に限り、TRIAD-972 の具体的適用を theorem-candidate package として再提出できる。

1. 式 (4) の記号へ修正し、B1 の正本を正しい文書へ pin する。
2. P2 を閉じ、P3 を閉じ、P5 を (P5′) の Kummer 部分群比較として証明書化する（P1 は named framework として逐項 pin する）。
3. SINGLE-BIT に包含 (6) を追記し、「決定」を「半決定」に直す。
4. Phase 2 を cofinal enumeration/chain にする。

抽象 DICHOTOMY-972 と、これらの修理を入れた抽象 SINGLE-BIT はこの四点のうち 2–4 の具体測定完了を待たず、**条件付き紙定理**として収蔵してよい。具体的な 648 の arithmetic interpretation は引き続き candidate / conditional とする。
