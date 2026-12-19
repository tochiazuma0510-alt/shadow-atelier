# CONNECT 事前登録 spec **v1.2** — 明示 Belyi 写像 → joint marked Frobenius 行 → SELECT(NN-09 / NN-12)

`DIR: 札 1 の最終区間(翻訳ビット)/ FRAME: PILOT-2 の明示 (X,φ) を D972 census の窓 M に差し込む`

**委嘱**: 司令塔・裁定 **1812**(第 2 前哨 CONFIRMED + 帰属訂正 C1–C9 を受けた改版発注)。前版 = 裁定 1810(v1→v1.1)。原委嘱 = 裁定 1808。
**著者**: 数学者(Opus 5)/ 改版 2026-08-30。**規約 (R-1)(R-2) 準拠。UNKNOWN は一級。**
**先行**: `scratchpad/pilot2_spec_v1.md` v1.1(sha16 `1ff1b9713d2d9207`)/ `scratchpad/fuda1_select_closure_v1.md` v1.4(sha16 `2751be2d0fdaa070`)/ `scratchpad/joint_marked_frobenius_design_v1.md`(sha16 `5a2ef97868f4e315`)/ **`docs/week1-定義ノート.md`(規約 W-1〜W-4 の正本)**。
**格の語法**: 「検証(verified)」は Lean に予約。本書が出せるのは `paper-proof` / `機械・厳密` / `candidate` / `UNKNOWN`。

---

## ⚠⚠ §-2 改版表(v1.1 → v1.2)— **第 2 前哨の帰属訂正を先に置く**

**第 2 前哨(falsifier 非当事者判読・裁定 1812)の裁定 = CONFIRMED**: 読み B・$a=+e_0$・$\varepsilon_B=+1$ は**正しい**。W-C6 不発火。信任された部分(補題 BR・$c_0$・K-9〜K-17・E-1〜E-12 の数学・A-2/A-3 の逐語・F5 の切り分け・§1.3′ の恒久規則整合)は v1.2 でも動かしていない。

**ただし v1.1 には重大な帰属誤りが 1 件あり、v1.2 で訂正した。**

| # | v1.1 の誤り/不足 | v1.2 の訂正 | 出所 |
|---|---|---|---|
| **★ C1(重大 1・帰属訂正)** | §0/§3.8.1/§3.8.4 が「符号 $a=\pm e_0$ の決め手は規約 W-1(考古学 T-1)」と書いた | **誤り。W-1/T-1 が決めるのは構造(読み A か B か)であって符号ではない。符号を担うのは §3.3′ 補題 EQ の向き(DIR)である。** 4 通り全数(機械): **B×dir1 → $a=+e_0$ / B×dir2 → $a=-e_0$ / A×dir1・A×dir2 → 0 ヒット**。⟹ **T-4(DIR)を独立の未決軸として新設**(§3.8.0)し、**非循環 pin を §3.3′ に収録**。系 EQ-1 の循環提示(dir1 を仮定した系を dir1 の根拠として示す書き方)も書き直した | falsifier `fal_c2_bits_out.txt` B1/`fal_c2_bits2_out.txt` B5–B7 / 自前再現 `connect_arch_v12_out.txt` D2 |
| **★ C2(重大 2)** | DIR を試す**登録済み器械がゼロ**だった(第 1 前哨の [CONN-CONV] と同型の穴) | **DC-21 を新設**し **[G-C9] の合格条件に組込み**: $\chi\not\equiv\pm1$ の層で dir2 を実走し **census ヒット 0** を要求(dir1 は 9/9) | 同 B4 / 自前 D3(8 層すべてで dir2 = 0/9・dir1 = 9/9) |
| **★ C3(重大 3)** | 便1 cert が宣言する割当($\bar X\leftrightarrow\sigma_\infty$)と T-2($\bar X\leftrightarrow\sigma_0$)の**反転を記録していなかった** | **CC-9 を新設**して supersede を明記(§10)。記録しないと便1 が旧割当を再輸入する | 同 M8 末尾 / 自前 K-13(旧割当では鏡映二重 pin の解 0 個) |
| **C4** | A-2 の出所を `d972_dovetail_core_v2.g` L242 とした | **真の producer は `search/d972_dovetail_worker_v1.g` L480**(972 行 cert の実 producer・word/key producer が prefix を `Read` する側)。core_v2 は**同内容の複製**(Error 文字列 `base`/`core` のみ相違)。**§3.8 の全逐語を worker の行番号へ再アンカー**し、§9 に worker の sha16 `f9ad3f8f71dc5af3` を追加 | 機械: worker L351–357 ≡ core L147–153、L375–377 ≡ core L171–173 |
| **C5** | CONT-2「不変」に「両側同時」の明記が無かった | **明記**。$\zeta_9$ 片側反転($L$ だけ / $e_0$ だけ)は **$a$ を反転**する(実測) | falsifier `fal_c2_cont_out.txt` C1/C2 / 自前 D4 |
| **C6** | T-2 の「コード外 1 段」 | **2 段**(段 3 の鏡映 pin も「BR-3 + 実構造の複素共役の幾何」という**幾何仮定**であってコードではない)。UC-3′ を UC-3″ に改める | 自認 |
| **C7** | [G-C9] の pass 条件に §5.5 手順 3 の素点 $\mathfrak P\mid p$ の明示が無かった | **pass 条件と cert 欄に追加**(`root_prime_P`: $\gamma$ の最小多項式 + $\bar\zeta_9$) | falsifier `fal_c2_cont_out.txt` C4 |
| **C8** | d972 artifact cert の `word` 欄の語順を宣言していなかった | **GAP 順**(`g1*g2*…*gn` で 972/972 一致・逆順は 108/972)。**規約 W-3(証明書は paper 順)とは別**であることを 1 行で宣言(CC-10) | falsifier `fal_c2_word_out.txt` / 自前 D5 |
| **C9** | T-1 の逐語が 3 本 | **4 本目**: `search/week3-psl-common.g` L289/L292 の `PF(Zperm*Yperm*Xperm = ())` が **"PU-F3: XYZ=1"** と称して **GAP の $Z\!*\!Y\!*\!X=\mathrm{id}$** を fixture ゲートにしている ⟹ 反転規約は PSL 窓の枠組み全体の規約であり、**便1 cert の $\bar Z=(\bar X\bar Y)^{-1}$ が外れ値**であることの補強 | 自前 D6 |

> ### ★ C1 の一行要約(誤読防止のため箱で置く)
> $$\underbrace{\text{規約 W-1(考古学 T-1)}}_{\textstyle \text{読み A か B か}=\text{構造}}\ \times\ \underbrace{\text{補題 EQ の向き(T-4 = DIR)}}_{\textstyle a=+e_0\ \text{か}\ -e_0\ =\ \text{符号}}$$
> **両方が要る。** v1.1 は前者だけで符号まで決めたと書いており、**それは誤りだった**。

---

## ⚠⚠ §-1 改版表(v1 → v1.1)— **v1 の誤りを隠さず先に置く**

v1(sha16 `493832665e1bdb1d`)に対する falsifier 前哨は **NO-GO**(SELECT 宣言阻止 4 度目)。裁定 1810 の (R1)(R2)(R3) を全反映した。**v1 の誤りは次の 12 件**。

| # | v1 の箇所 | v1 の主張 | v1.1 の扱い | 根拠 |
|---|---|---|---|---|
| **E-1** | §4.1 **[CONN-CONV]** | $\chi\not\equiv\pm1$ の素数で 4 通りの読みを census 所属で篩い、$\varepsilon_B$ を決める | **全面廃止** | 前哨 BLOCKER: census は $\Phi(\pi\mapsto\pi^{\rho_{\rm mir}})$ と $\Psi(k\mapsto-k)$ の両対合で NN-09↔NN-12 を入替(972 行全単射)⟹ census 所属は $\varepsilon_B$ について**原理的に情報ゼロ**。$\pm e_0$ の 2 読みは 12 層×9 $e_0$ の**全 108 セルで同時ヒット**。合格条件「1 つだけ一意ヒット」は**到達不能** |
| **E-2** | §3.4 の「読み B の採択根拠」 | (1) 非退化性(読み A では census 行が無い)+ (2) census の側からの予言 | **結論(読み B)は維持。根拠は全面差替**(§3.8 の producer 規約考古学へ) | 裁定 1810: 「生き残る方を選ぶ」構造。census 所属で向きを決めてはならない |
| **E-3** | §3.4 の ⚠⚠「さらに残る 1 ビット: 同変性を逆向きに取ると $a=-e_0$。census 所属だけではこの符号は決まらない」 | 同変性の向きは自由ビット | **誤り。削除・訂正**(§3.3′) | $\rho$ は Lemma BR が**定義する具体的置換**であり、$m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho$ は $\rho(\sigma):P\mapsto\sigma P$ と左→右合成の下で**強制**(§3.3′ に導出)。自由ビットではない。この記述は**バグ隠蔽経路**だった |
| **E-4** | §5.1 CONT-3 | 「どの分岐点を 0 と読むかは**不変**、根拠 = 補題 SYM」 | **根拠が誤り。差替**(§5.1′) | 補題 SYM が言うのは $[c_0]=[c_1]=[c_\infty]$ だけ。**割当そのものは測定に効く**(機械: 割当を変えると census ヒット表が変わる — falsifier `fal_c1_cont3_out.txt`)。正しい閉じ手は §3.8 B-2 |
| **E-5** | §5.2 [G-C5] | census 所属 `row in X(972)` を fail-closed の網とする | **削除**(恒真) | 機械: 全 12 層が $k\times\pi_m$ の**完全直積** ⟹ $(m,k,a)$ を何に取っても行は存在する。**絶対に落ちない** |
| **E-6** | §5.4 DC-16 | $L\mapsto L\circ\mathrm{SH}^b$ で census 所属が落ちる | **修理**(§5.4′ DC-16′) | 機械: $\chi\equiv1$ 層では $L$-shift は $\rho$ を**動かさない**(0/8)⟹ 本命 3 素数で 100% 偽アラーム。$\chi\not\equiv1$ 層でのみ有効(6〜8/8) |
| **E-7** | §5.4 DC-11″ | 片側 $\bar\zeta_9$ 取替で **SELECT が変わる** | **修理**(場合分け) | 機械: $u\in\{4,7\}$ では $u^{-1}\equiv1\pmod 3$ ⟹ **変わらないのが正しい**。v1 の期待値は $u\in\{4,7\}$ で偽アラーム |
| **E-8** | §5.3 [P-CONN-E]/§5.4 DC-14 | $p=19,37,73$ で SELECT 一致 | **検出力なしと明記し「整合性確認」へ降格**+ DC-14′ を新設 | $[c_0]_3=[u_{\rm dih}]_3$ は $\mathbb Q$ 内の**恒等式** ⟹ 3 素数一致は自動。素数を増やしても独立情報はゼロ |
| **E-9** | §1.3 | census が与えるものは「roster 非依存」 | **精密化**(§1.3′) | $\Psi'$ は **NN-12 単独行から定義**された量であり roster 入力。roster 非依存なのは**行集合と $(m,k,a)$ パラメトライズ**まで。§1.2 の箱は**凍結 roster の lookup 表**である(それが測定の本体なので用途は適法) |
| **E-10** | §10 CC-3 | 出所 = joint design §3.2 | **出所修正**(joint **§3.4 J3**・§3.2 表は再掲)+ **$k\bmod3$ 反転の明記** | — |
| **E-11** | §10 CC-4 | 札 1 §2.1 フィールド 2(k 正規化)の「向き情報なし」は**半分**訂正 | **完全化**(全面的に誤り) | joint **§7.4** が「$r$ の選択 = SELECT の最終ビット」と名指ししており、札 1 §2.1 の当該欄と**正面から矛盾**する。フィールド 2 は向き情報($\varepsilon_D$)を**持つ** |
| **E-12** | §6 便割り | 便1 = [CONN-CONV] 中心、[G-C2] は予備便3 | **再編**(§6′) | 唯一の真較正 [G-C2] が予備便に置かれ、**2 便予算内に較正がゼロ**だった(裁定 1810 ③) |

**加えて新設**: §3.8(producer 規約の考古学 = 本便の中心作業)、§4.4($u_0$ 罠の事前登録)、§5.5(e₀ の根選択の well-defined 化)、W-C6(考古学が不決着だった場合の両答併記)、§10 CC-6(PG-1 経路 (i) の復活記録)。

**信任され v1.1 でも動かさないもの**(前哨が反証を試み破れなかったもの): **補題 BR とその系 BR-1/2/3**(独立再構成・符号取り違えなし)・**$c_0$ の導出 $[c_0]_3=[2]^2$**(全通過)・単項式層 K-1〜K-8・**$p=19$ の適性 4 根拠**・有理基点反証(§3.0)の健全性・S1 の凍結。

---

> ## ⚠⚠ 出所の申告(先に読むこと)
> - **v1.2 で走らせた計算**: `scratchpad/connect_arch_v12.py`(sha16 `00f941e73515e14e`)/ 出力 `connect_arch_v12_out.txt`(sha16 `6cfb2b9cff8a095d`)— **D1(DIR の非循環 pin)/ D2(4 通り × a)/ D3(DC-21)/ D4(CONT-2)/ D5(cert の語順)/ D6(PU-F3)**。加えて **GAP 実行時証人** `scratchpad/connect_ap_test_v12.g`(sha16 `4843627018e031a2`)/ 出力 `connect_ap_test_v12_out.txt`(sha16 `b662e1f4a1762e0c`)。
> - **v1.1 の計算**: `connect_arch_v11.py`(`61d9d04681089f35`)/ `..._out.txt`(`ebd8b12e8e8ba914`)、`connect_arch_v11b.py`(`fc012055465766aa`)/ `..._out.txt`(`ecd76ed134430f58`)。**v1**: `connect_s0_struct_v1.py`(`0b0ab9889ab7d7a5`)。**すべて厳密整数演算**(自前 GF(8)・自前置換演算・$S_9$ 全走査 362880)。浮動小数ゼロ。
> - **§2 の全数値は上記出力からの転記**(手写しゼロ)。$\bar X,\bar Y,\bar Z$ は便1 cert から読み、GF(8) marking から独立に再構成して一致を確認(§2.7 K-9)。
> - **私が読んだ falsifier 第 2 前哨成果物(全)**: `fal_c2_arch_out.txt`(`c48f0908d6f0260c`)・`fal_c2_bits_out.txt`(`f717596c26cf229b`)・`fal_c2_bits2_out.txt`(`f9e822127a1fd7a5`)・`fal_c2_cont_out.txt`(`fe183b8ddf7e33bb`)・`fal_c2_word_out.txt`(`2722f8b4ee603131`)・`fal_c2_ap_test.g`(`2331b8d94c070eb2`)。**⚠ v1.2 で引用した機械事実はすべて自前実装(`connect_arch_v12.py`)で独立再現済**であり、falsifier のコードは import していない。
> - **私が読んだ producer コード**: `search/d972_dovetail_worker_v1.g`(**v1.2 で追加**: L257–500 の定義域・L1502 の selftest 境界)・`search/d972_dovetail_core_v2.g`(全 273 行)・`search/d972_b4_word_key_artifact_v1.g`(全 111 行)・`search/week3-battery-common.g`(L1–70)・`search/week3-psl-common.g`(L175–292)・`scratchpad/pilot2_ben1_g1.g`(L1–124)・`docs/week1-定義ノート.md` §1.5.1/§1.5.4/§2/§3・`docs/notes/nf972_cv9_reading_v1.md`(全)。
> - **未読のまま**: 2401.06870 の原文(定義は `docs/week1-定義ノート.md` を正本として使用)・PILOT-2 便2/便3/便4 の cert 本文・`search/d972_dovetail_worker_v1.g` の残り(L1–256 / L501–1522)。
> - **本書の中心命題(§3.1 補題 BR)は私の自前導出であり、文献照合していない**(§7 の【文献要請】)。
> - **§4.2 の $\varepsilon_D$ は依然 UNKNOWN**。推測で埋めて SELECT を宣言することは禁止(裁定 1730 継承)。

---

## §0 一行結論 — v1.2 の到達点(**C1 の帰属訂正を反映**)

> **v1 の到達点**: 測定は「1 個の有理数の 9 乗剰余類 $[c_0]$」に落ちた(補題 BR)。さらに $[c_0]_3=[u_{\rm dih}]_3=[2]^2$ は $\mathbb Q$ 内の恒等式 ⟹
> $$\boxed{\ \mathrm{SELECT}=\textbf{NN-12}\iff \varepsilon_B=\varepsilon_D\ }$$
> **素数・Frobenius・行の組み立ては装飾**である(裁定 1810 ②の指摘を受諾)。実質は相対符号 1 ビット。
>
> **v1.1/v1.2 の到達点**: その 2 ビットのうち **$\varepsilon_B$ が閉じた**。閉じ手は census 所属ではなく、**独立な 2 つの規約 pin の積**である:
>
> | 担い手 | 決めるもの | 根拠 | 節 |
> |---|---|---|---|
> | **規約 W-1**(考古学 T-1)<br>paper 語 $``AB\text{''}\leftrightarrow$ GAP `B*A` | **構造**: 読み A($\pi^{-1}(\cdot)\pi$)か **読み B**($\pi(\cdot)\pi^{-1}$)か | 逐語 4 本 + GAP 実行時証人。読み A は census で 0 ヒット・DB relator とも非整合 | §3.8.1 |
> | **補題 EQ の向き**(T-4 = DIR)<br>$m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho$(dir1) | **符号**: $a=+e_0$ か $-e_0$ か | 補題 EQ の導出 + **非循環 pin**: 補題 BR の具体 $\rho$ に対し $\rho^{-1}\mathrm{SH}\rho=\mathrm{SH}^{\chi}$、$\rho\,\mathrm{SH}\,\rho^{-1}=\mathrm{SH}^{\chi^{-1}}$。$\sigma(x)=x^\chi$ と整合するのは **dir1 のみ**($\chi\not\equiv\pm1$ で非空虚) | §3.3′ |
>
> $$\boxed{\ \text{(読み B)}\times\text{(dir1)}\ \Longrightarrow\ \pi\,\bar Y^{\chi}\,\pi^{-1}=\rho^{-1}\bar Y\rho\quad(\bigstar)\quad\Longrightarrow\quad a=+e_0,\ \ \varepsilon_B=+1\ }$$
>
> **⚠ v1.1 の帰属誤り(C1)**: v1.1 は「決め手は W-1」と書いたが、**W-1 だけでは符号は決まらない**。機械全数(§2.8 K-19): B×dir1 $\to a=+e_0$、**B×dir2 $\to a=-e_0$**、A×両 $\to$ 0 ヒット。
> **⚠ 測定素数での空虚性(必須申告)**: DIR の非循環 pin は $\chi\equiv\pm1$ で**空虚**であり、**測定素数 $p=19,37,73$ はすべて $\chi\equiv1$**。したがって DIR は測定層の外($\chi\not\equiv\pm1$ の対照層 = **DC-21**)で pin し、規約として測定層へ持ち込む。**DIR を試す器械が v1.1 には 1 つも登録されていなかった** — これが第 1 前哨の [CONN-CONV] と同型の穴であり、C2 で塞いだ。
>
> **⟹ 残るのは $\varepsilon_D$ ただ 1 ビット**(便2 [CONN-DIH])。

**確定した新事実(すべて機械出力)**: §2.7 の K-9〜K-18(v1.1)+ §2.8 の K-19〜K-22(v1.2)。

---

## §1 S1 — 問題の凍結(測定が要求する必要十分データ)

### 1.1 受け皿の正体(裁定 1730 の再述・**v1 から不変**)

測定は「名前を経由しない所属判定」である: **具体的な D972 key を 1 本作り、10/10 ハッシュ確定済の 2 つの 324-key roster への所属を直接照合する**。どちらが $c'=+1$ 側かを知る必要はない(NN-jj は辞書式順位で意味論ゼロ・裁定 1726)。対称差は 432 key。

### 1.2 ★ 必要十分データ(逆算・**v1 から不変**)

key = `[m, D972Can9(27-block), D972Can4(9-block)]`。972 行は $(m,k,a)$ で尽くされるので、1 本の行を作るのに必要十分なデータは:

| # | 量 | 定義 | 出所 | 向き情報 |
|---|---|---|---|---|
| **F-1** | $m\in\mathbb Z/18$ | $m=(\chi(\sigma)-1)/2$ | 規約不要・$O(1)$ | なし |
| **F-2** | $k\in\mathbb Z/9$ | 27-block 第 1 $D_9$ 成分の $r$ 指数の半分($k=5\,d_{00}\bmod9$) | **二面体側 Kummer 指数** | **あり($\varepsilon_D$)** |
| **F-3** | $a\in\mathbb Z/9$ | 9-block $\pi=\bar X^a\bar Y^{-a}$ の指数(**$\chi\equiv\pm1$ の 4 層でのみ定義**・§2.2 の K-5 訂正) | **Belyi 側 Kummer 指数** | **あり($\varepsilon_B$)— v1.1 で決着** |

**判定則(機械・違反 0/1944)**:

$$\boxed{\ \mathrm{SELECT}=\begin{cases}\textbf{NN-12} & a\equiv k\not\equiv0\pmod 3\\[2pt] \textbf{NN-09} & a\equiv-k\not\equiv0\pmod 3\\[2pt] \textbf{UNDECIDABLE} & a\equiv0\ \text{または}\ k\equiv0\pmod 3\end{cases}}$$

### 1.3′ ★ census 内導出禁止(恒久規則・札 1 §2.3)との整合 — **精密化(E-9 の修理)**

v1 §1.3 は「census が与えるものは roster 非依存」と書いたが、**これは過大**であった。正しくは:

- **roster 非依存**(= 972 行の集合と GT 関係式だけから出る):
  - 972 行の集合そのもの、その $(m,k,a)$ による完全パラメトライズ($12\cdot9\cdot9$)、各層が $k\times\pi_m$ の**完全直積**であること、$\pi_m$ の値集合、$\chi\equiv\pm1$ の 4 層で $\pi_m=\{\bar X^a\bar Y^{-a}\}$ であること(K-1/K-2/K-5)。
- **roster 入力**(= 凍結 roster を読まないと出ない):
  - $\Psi'$ の定義そのもの(**NN-12 単独行から定義**した量である・falsifier `fal_c1_census_out.txt` A2c)、および §1.2 の判定則の箱。
  - **⟹ §1.2 の箱は「roster 非依存の定理」ではなく、2 つの凍結 roster を $(k\bmod3,a\bmod3)$ で整理した lookup 表である。**

> ⚠ **それでも恒久規則に抵触しない理由**(明示): 測定の本体は「私の行がどちらの roster に属するか」を問うことであり、**lookup 表を引くことは測定そのもの**である。抵触するのは「**roster の一方を使って $a$ や $k$ の向きを決める**」ことであり、v1.1 はそれをしない — $a$ の向きは §3.8 の producer 考古学、$k$ の向きは §4.2 の [CONN-DIH] が決める。
> ⚠ **v1.1 で census を使う唯一の箇所**は §3.4′ の「**同一コセット内**での 9 通りの残余自由度の pin」である。これは向きを決めない(機械 K-15: $a=+e_0$ の行と $a=-e_0$ の行は**ともに 9 本ずつ存在**する ⟹ census は符号に盲目)。**向きはコセットの選択であり、それは $(\bigstar)$ が決める。**

### 1.4 5 必須フィールド(札 1 §2.1)との対応 — **更新**

| 札 1 のフィールド | v1.1 での処理 |
|---|---|
| 1. 素点 $\mathfrak p\mid p$ / $\zeta_9$ 規約 | §5.5: $\bar\zeta_9\in\mathbb F_{19}$ を 6 通りから 1 つ選ぶ。**SELECT はこの選択に不変**(CONT-1・両側同時が前提) |
| 2. $k$ 正規化 | §4.2 [CONN-DIH]。**⚠ 札 1 §2.1 の「向き情報なし」は誤り**(CC-4′)— このフィールドが $\varepsilon_D$ を担う |
| 3. PSL 側 Frobenius コセット | **本設計は $\pi$ を $P\Gamma L/PSL$ コセットとして読まない**。ただし **PG-1 の死亡宣告のうち経路 (i)(joint marked Frobenius row)は復活する**(§10 CC-6) |
| 4. $a_M(\mathrm{Frob}_p)$ の実現 row | §3–§4 が生産する。**campaign の出口** |
| 5. 4 成分が同一 $\sigma$ のものである証明 | §5.5: **1 つの $\bar\zeta_9$ を両ブロックで共有**。cert に `zeta9_image` を 1 個だけ書く |

---

## §2 S1 付録 — 機械出力(規約凍結値)

出所: `connect_s0_struct_v1_out.txt`(sha16 `232610a7ff743f78`)、および本便の `connect_arch_v11_out.txt`(sha16 `ebd8b12e8e8ba914`)/ `connect_arch_v11b_out.txt`(sha16 `ecd76ed134430f58`)。

### 2.1 凍結入力

```
Xbar = (8,5,2,1,9,7,4,3,6)   Ybar = (2,6,7,5,8,4,1,9,3)   Zbar = (6,4,5,9,7,3,8,2,1)
ord = 9,9,9    Xbar*Ybar*Zbar = id  (左→右合成)
rows = 972   |NN-09| = |NN-12| = 324   |cap| = 108   |symdiff| = 432
```

### 2.2〜2.6(v1 から不変)

K-1〜K-8 は前哨が独立再現し信任済。要点のみ再掲:

```
distinct pi = 27 ;  X^a Y^b の形 : 9 ;  famB = {X^a Y^-a} subset pi-set : True
per-m : |pi_m| = 9 for all 12 m ;  pi_m == famB  <=>  m in {0,8,9,17}  <=>  chi = +-1 mod 9
elements inverting both Xbar and Ybar : 1     RMIR = (6,2,5,7,3,1,4,9,8)   type (2^4,1)
L with SH^L = Xbar : 9 ;  + INV^L = RMIR : 1  ->  L = (2,5,9,6,7,4,1,8,3)
Y_geom (= Ybar pulled back to branch labels) = (4,8,9,6,7,2,1,3,5)
Psi'(X^a Y^-a) = a mod 3 ;  rule violations = 0 / 1944
p=19 : m=9 charming ; Frob_19 = [7,1,1] (PSL-only) at t0=4,5,1/5 ; [9] at t0=3,7
u0 = uS4 = -3^6*5^9/2^8 ,  [u0]_3=[2] ;  [c0]_3 = [u_dih]_3 = [2]^2
```

> ### ⚠ K-5 の言い回しの訂正(裁定 1810 の要修正)
> v1 の K-5「972 行は $(m,k,a)$ で完全にパラメトライズされる」は、**$a$ を「$\pi=\bar X^a\bar Y^{-a}$ の指数」と読むかぎり単項式 4 層($m\in\{0,8,9,17\}$)でのみ意味を持つ**。他の 8 層では $\pi_m$ は $\mathrm{famB}$ ではないので、この $a$ は定義されない。
> **正しい言い方**: 972 行は $(m,k,\ \pi\in\pi_m)$ で完全にパラメトライズされ、各層が $k\times\pi_m$ の**完全直積**である($12\cdot9\cdot9$)。$\pi_m$ に $\mathbb Z/9$ のラベル $a$ を **$\bar X^a\bar Y^{-a}$ として**入れられるのは 4 層のみ。
> **測定への影響はない**(本命 $p=19,37,73$ はすべて $\chi\equiv1$ ⟹ 単項式層)。ただし $\chi\not\equiv1$ の対照走行([G-C9]/DC-14′)では **$a$ を使わず $\pi$ そのもので照合すること**。

### 2.7 ★ v1.1 の新事実(K-9〜K-18)

| # | 事実 | 格 |
|---|---|---|
| **K-9** | **$(\bar X,\bar Y,\bar Z)$ を GF(8) marking $S=\binom{1\ 0}{1\ 1},T=\binom{4\ 3}{1\ 5}$ から第三実装で再構成 ⟹ 便1 cert と完全一致**($w=ST^{-1}$, $\bar X=w^2$, $\bar Y=S^{-1}\bar XS$, $\bar Z=(\bar X\bar Y)^{-1}$) | 機械・厳密 |
| **K-10** | **census 内部の第 3 生成元は $z=(\bar Y\bar X)^{-1}=(6,9,5,3,1,8,2,7,4)$**(`d972_dovetail_core_v2.g` L205 `zElt:=AbstractProd([compactX,compactY])^-1`)。**便1 の $\bar Z=(\bar X\bar Y)^{-1}$ とは別物**($z\ne\bar Z$)。両者は**鏡像の relator 規約** | 機械・厳密 |
| **K-11** | BelyiDB member #2 の三つ組 $(\lambda_1,\lambda_2,\lambda_3)=(\sigma_0,\sigma_1,\sigma_\infty)$ について、**6 通りの順序すべてが $(\bar X,\bar Y)$ へちょうど 1 個の共役子を持つ** ⟹ **群データだけでは「どの分岐点が $x$ か」は決まらない**(dessin が完全 $S_3$ 対称のため) | 機械・厳密($S_9$ 全走査) |
| **K-12** | **census の relator 規約 $z=(yx)^{-1}$ は 6 順序のうち巡回類 3 個**$\{(\sigma_0,\sigma_1,\sigma_\infty),(\sigma_1,\sigma_\infty,\sigma_0),(\sigma_\infty,\sigma_0,\sigma_1)\}$ **を選ぶ**。便1 の $\bar Z=(\bar X\bar Y)^{-1}$ 規約は残り 3 個を選ぶ | 機械・厳密 |
| **K-13** | **二重 pin(SH$\mapsto m(\gamma_0)$ かつ INV$\mapsto\rho_{\rm mir}$)は $m(\gamma_0)=z$ に解を持たない**(pin (i) 単独では 9 個)。$\bar X,\bar Y,\bar X^{-1},\bar Y^{-1}$ にはそれぞれ 1 個 ⟹ **巡回類 3 個のうち $(\sigma_1,\sigma_\infty,\sigma_0)$ は鏡映 pin で排除される** | 機械・厳密 |
| **K-14** | ★★ **$(\bigstar)$ 式は 12 層 × 9 $e_0$ の全 108 セルで census ヒットを丁度 1 個返し、単項式 4 層では $a=e_0$ を返す**。対する読み A($\pi^{-1}(\cdot)\pi$)は $e_0\ne0$ で**全 108−12 セルで 0 ヒット** | 機械・厳密 |
| **K-15** | $m=9$ 層で **$a=+e_0$ の行も $a=-e_0$ の行もそれぞれ 9 本存在**($e_0=1..8$ すべて)⟹ **census 所属は $\varepsilon_B$ に盲目**(前哨の $\Phi$ 議論を独立実装で再確認) | 機械・厳密 |
| **K-16** | **$\chi\equiv1$ 層では $L\mapsto L\circ\mathrm{SH}^b$ が $\rho$ を動かさない(0/8)** ⟹ 本命 3 素数の測定は **$L$ の shift 部分に依存しない(定理)**。$\chi\not\equiv1$ 層では 6〜8/8 動く | 機械・厳密 |
| **K-17** | $p=19$ で 6 通りの $\bar\zeta_9\in\{4,5,6,9,16,17\}$ **すべてに対し $e_0\equiv e_{\rm dih}\pmod 3$ かつ $\not\equiv0$**。また $(\mathbb F_{19}^\times)^9=\{\pm1\}$ ゆえ **$u_{\rm dih}=\pm2^{-7}$ の符号は $p=19$ では無影響**。⚠ **$\bmod 9$ の値は主張していない**($e_0$ の $\bmod 9$ は $\gamma_3$ を要する = UC-4。機械実行は $[c_0]_3$ の代表元 $4$ を入れており $\bmod 3$ のみ有効) | 機械・厳密 |
| **K-18** | UC-6 決着: 便6 cert の $t_0=5$ で `n_psl_only`$=486$、$t_0=1/5$ で $487$、**両者の psl_only 列は 19 を落とすと逐語一致**。$19\nmid\mathrm{disc}$・先頭係数 $\not\equiv0$・3 実装が $[7,1,1]$ で一致 ⟹ **便6 の $t_0=5$ 分類側の帳簿脱落。結論に無影響** | 機械・厳密 |

### 2.8 ★ v1.2 の新事実(K-19〜K-23・自前実装 `connect_arch_v12_out.txt` / falsifier `fal_c2_*` と一致)

| # | 事実 | 格 |
|---|---|---|
| **K-19** ★ | **符号の担い手は DIR である**。4 通り全数(単項式 4 層 × $e_0=0..8$): **B×dir1 $\to a=+e_0$**(36/36 で 1 ヒット)、**B×dir2 $\to a=-e_0$**(36/36 で 1 ヒット)、**A×dir1 / A×dir2 $\to$ $e_0\ne0$ で 0 ヒット**。⟹ **W-1/T-1 は A/B(構造)を決めるが符号は決めない** | 機械・厳密 |
| **K-20** ★ | **DIR の非循環 pin**: 補題 BR の $\rho:j\mapsto\chi j-e_0$ に対し **$\rho^{-1}\mathrm{SH}\rho=\mathrm{SH}^{\chi}$**、**$\rho\,\mathrm{SH}\,\rho^{-1}=\mathrm{SH}^{\chi^{-1}}$**($e_0$ は消える)。$\sigma(x)=x^\chi$ と整合するのは $\chi\in\{2,4,5,7\}$ で **dir1 のみ**、$\chi\in\{1,8\}$ では**両方**(空虚)。**測定素数 19/37/73 はすべて $\chi=1$** | 機械・厳密 |
| **K-21** ★ | **DC-21 の判別力**: $\chi\not\equiv\pm1$ の 8 層すべてで **dir1 は 9/9 セルで 1 ヒット、dir2 は 9/9 セルで 0 ヒット**。$\chi\equiv\pm1$ の 4 層では両方 9/9(空虚) | 機械・厳密 |
| **K-22** | **cert の `word` 欄は GAP 順**: $\pi=$ `g1*g2*…*gn` の評価で **972/972** 一致、逆順では 108/972。⟹ 第 3 key 成分は「cert が語を格納しているのと同じ compact 元」の 9-block(反転・drift なし)。**規約 W-3(証明書の `f_word` は paper 順)とは別の欄である**(CC-10) | 機械・厳密 |
| **K-23** | **CONT-2 の両側性**: $\zeta_9\mapsto\zeta_9^{-1}$ を $L$ と $e_0$ の**両方**に適用すると $a$ は不変、**片側だけなら $a$ が反転**($[0,1,\dots,8]\to[0,8,\dots,1]$) | 機械・厳密 |

---

## §3 S2 — ラベル生産の設計

### 3.0 ★ 設計の転換 — 有理基点から**接基点**へ(v1 から不変・前哨信任)

PILOT-2 §6.5.3 段 A の「$t_0\in\mathbb P^1(\mathbb Q)$ を選び 9 次ファイバー多項式を作る」は**採らない**。反例 1 個で決着済: $p=17\equiv-1\pmod9$、$t_0=3$ の分解型は $[7,1,1]$ であり、有理基点の $\rho$ が $\bar X$ を $\bar X^\chi$ に共役していれば型 $[2^4,1]$ しか許されない。⟹ **有理基点では道の元が入る**。
接基点なら Galois 作用が閉形式(補題 BR)。**ただし monodromy(位相的)は有理基点で測ってよい** — §5.2 [G-C2] はそれを使う。

### 3.1 ★ 補題 BR(分岐作用)— 本 spec の中心命題(v1 から不変・前哨が独立再構成し信任)

> **補題 BR.** $(X,\varphi)$ を $\mathbb Q$ 上定義された次数 9 の Belyi 被覆、$0$ の上の点が $P_0\in X(\mathbb Q)$ ただ 1 点で分岐指数 9 とする。$s$ を $P_0$ における $\mathbb Q$-有理な局所助変数とし $\varphi=c_0s^9(1+O(s))$、$c_0\in\mathbb Q^\times$。$\zeta_9$ を原始 9 乗根、$c_0^{1/9}$ を 1 つ固定。接基点 $\vec{01}$ における $\varphi$ のファイバーは
> $$s_j=\zeta_9^{\,j}c_0^{-1/9}\,t^{1/9}+O(t^{2/9}),\qquad j\in\mathbb Z/9$$
> からなり、$\sigma\in G_{\mathbb Q}$ を「係数に作用し $t^{1/9}$ を固定する」標準延長で作用させると
> $$\boxed{\ \sigma(s_j)=s_{\,\chi(\sigma)\,j-e_0(\sigma)},\qquad \zeta_9^{\,e_0(\sigma)}:=\sigma\bigl(c_0^{1/9}\bigr)/c_0^{1/9}\ }$$
> $0$ のまわりの標準ループ $\gamma_0$($t^{1/9}\mapsto\zeta_9t^{1/9}$)は $s_j\mapsto s_{j+1}$。
>
> **証明.** $\sigma(s_j)$ は同じ方程式の解ゆえいずれかの枝。主係数 $\zeta_9^jc_0^{-1/9}$ は相異なるから枝は主係数で決まる。$\sigma(\zeta_9^jc_0^{-1/9})=\zeta_9^{\chi j-e_0}c_0^{-1/9}$。∎
> **系 BR-1**: $s\mapsto\lambda s+O(s^2)$($\lambda\in\mathbb Q^\times$)で $c_0\mapsto c_0\lambda^{-9}$ ⟹ $e_0$ は $[c_0]\in\mathbb Q^\times/(\mathbb Q^\times)^9$ のみに依存。
> **系 BR-2(Frobenius)**: $p\equiv1\pmod9$、$\mathfrak p\mid p$、$\bar\zeta_9\in\mathbb F_p$ とすると $c_0^{(p-1)/9}\equiv\bar\zeta_9^{\,e_0}\pmod{\mathfrak p}$。$p=19$ では $e_0=\log_{\bar\zeta_9}(c_0^2\bmod19)$。
> **系 BR-3(複素共役)**: $c_0^{1/9}$ を実数に取れば $e_0(\text{c.c.})=0$、複素共役は $s_j\mapsto s_{-j}$。
>
> **格 = paper-proof(自前・初等)。** ⚠ 正典に逐語根拠なし(§7 の【文献要請】)。

### 3.2 段 A — 基点とループの凍結(**v1 から更新**)

```
base_point            := "tangential 01vec (from 0 towards 1 along the real axis)"
generators            := "x = loop around 0, y = loop around 1, xyz = 1 (paper 語順)"
orientation           := "zeta_9 = exp(2*pi*i/9) via the fixed complex embedding"
GT_action             := "sigma(x) = x^chi ,  sigma(y) = f^{-1} y^chi f"        [定義ノート §3 / Prop 3.2]
word_convention       := "W-1 : paper 語 AB  <->  GAP 乗算 B*A"                  [定義ノート §1.5.1・便09 F7 監査済]
census_anchor         := "Xbar = m(x) , Ybar = m(y) , z_census = (Ybar*Xbar)^-1 = m(z)"
perm_compose          := "left_to_right (GAP)  ;  conjugation a^b = b^{-1} a b"
galois_perm           := "rho(sigma) : j^rho = label of sigma(s_j)"              [補題 BR が定義]
monodromy_equivariance:= "m(sigma(gamma)) = rho(sigma)^{-1} m(gamma) rho(sigma)"  [定理・§3.3′]
```

⚠ v1 との差分 2 点: (a) `word_convention` を明示追加(**これが $\varepsilon_B$ を決める**)、(b) `census_anchor` の第 3 成分を **$(\bar Y\bar X)^{-1}$**(census 自身の規約)に訂正 — 便1 cert の $\bar Z=(\bar X\bar Y)^{-1}$ は**別規約の量**であり、census の $z$ ではない(K-10)。

### 3.3′ ★★ T-4 = **DIR(補題 EQ の向き)— 符号 $a=\pm e_0$ の真の担い手**(E-3 の修理 + C1 の帰属訂正)

#### (a) 補題 EQ(導出・paper-proof)

> **補題 EQ.** ファイバー $F$ を $\pi_1$-集合とし、$\gamma\in\pi_1$ の作用を $P\mapsto P^{m(\gamma)}$、$\sigma\in G_{\mathbb Q}$ の作用を $P\mapsto P^{\rho(\sigma)}$ で表す(いずれも GAP の左→右、**$\rho(\sigma):P\mapsto\sigma P$**)。Galois 同変性 $\sigma(\gamma\cdot P)=\sigma(\gamma)\cdot\sigma(P)$ から
> $$m(\gamma)\,\rho=\rho\,m(\sigma\gamma)\qquad\text{すなわち}\qquad \boxed{\,m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho\,}\quad(\textbf{dir1})$$
> が従う。**これは $m$ が準同型か反準同型かに依らない**(左作用 $\gamma\cdot P:=P^{m(\gamma)}$ が well-defined であるためには、$m$ が反準同型であることが規約 W-1 の下で必要十分)。
> **証明.** 左辺 $=(P^{m(\gamma)})^{\rho}=P^{m(\gamma)\rho}$、右辺 $=(P^{\rho})^{m(\sigma\gamma)}=P^{\rho\,m(\sigma\gamma)}$。∎

#### (b) ⚠ v1.1 の循環提示を撤回する

v1.1 は「**系 EQ-1**: $\sigma(x)=x^\chi$ より $\rho^{-1}\bar X\rho=\bar X^\chi$ が強制される」と書いた。**これは dir1 を仮定して得た系であり、dir1 の根拠として提示するのは循環である。** 撤回し、下の (c) に差し替える。

#### (c) ★ DIR の**非循環 pin**(C1・機械 K-20)

DIR は「補題 EQ の導出が正しいか」に依存しない形で pin できる。**$\rho$ は補題 BR が与える具体置換**($j\mapsto\chi j-e_0$)なので、2 つの候補式の**値を直接計算**してから、独立な算術事実 $\sigma(x)=x^\chi$ で選べばよい。分岐ラベル上で:

$$\rho^{-1}\,\mathrm{SH}\,\rho=\mathrm{SH}^{\chi},\qquad \rho\,\mathrm{SH}\,\rho^{-1}=\mathrm{SH}^{\chi^{-1}}\qquad(\text{$e_0$ は両式から消える}).$$

**紙の計算**: $j^{\rho^{-1}\mathrm{SH}\rho}=\chi\bigl(\frac{j+e_0}{\chi}+1\bigr)-e_0=j+\chi$;$\ j^{\rho\,\mathrm{SH}\,\rho^{-1}}=\frac{(\chi j-e_0+1)+e_0}{\chi}=j+\chi^{-1}$。∎

$m(\sigma x)=m(x^\chi)=\bar X^{\chi}$(これは $\sigma(x)=x^\chi$ という**算術の事実**で、DIR とは独立)。よって:

| $\chi$ | $\rho^{-1}\mathrm{SH}\rho$ | $\rho\,\mathrm{SH}\,\rho^{-1}$ | $\sigma(x)=x^\chi$ が選ぶ |
|---|---|---|---|
| 1 | $\mathrm{SH}^1$ | $\mathrm{SH}^1$ | **両方(空虚)** |
| 2 | $\mathrm{SH}^2$ | $\mathrm{SH}^5$ | **dir1 のみ** |
| 4 | $\mathrm{SH}^4$ | $\mathrm{SH}^7$ | **dir1 のみ** |
| 5 | $\mathrm{SH}^5$ | $\mathrm{SH}^2$ | **dir1 のみ** |
| 7 | $\mathrm{SH}^7$ | $\mathrm{SH}^4$ | **dir1 のみ** |
| 8 | $\mathrm{SH}^8$ | $\mathrm{SH}^8$ | **両方(空虚)** |

$$\boxed{\ \textbf{dir1}:\quad m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho .\ }$$

> ### ⚠⚠ **空虚性の申告(必須・裁定 1812 C1)**
> **この pin は $\chi\equiv\pm1\pmod9$ で空虚**($\chi=\chi^{-1}$)。そして **4 つの単項式層 $m\in\{0,8,9,17\}$ はすべて $\chi\equiv\pm1$** であり、**測定素数 $p=19,37,73$ はすべて $\chi\equiv1$**。
> ⟹ **測定層の内部では DIR は決して検査されない。** DIR は $\chi\not\equiv\pm1$ の層で pin し、**規約として**(= $\sigma$ に依らない構造的選択として)測定層へ持ち込む。これを実際に走らせる器械が **DC-21**(§5.4′)であり、**v1.1 にはそれが 1 つも無かった**(C2)。

#### (d) $(\rho,\mathrm{DIR})$ の同時反転は no-op(誤解防止)

$\rho$ の定義を $P\mapsto\sigma^{-1}P$ に取り替えると補題 BR の式は $\rho'=\rho^{-1}$ となり、dir1↔dir2 と同時に反転して**結果は不変**(機械確認: $\chi=2,5$ で `dir1 with rho == dir2 with rho^-1 : True`)。
⟹ **自由なのは相対ビットだけ**であり、(c) の pin は「補題 BR の $\rho$($:P\mapsto\sigma P$)と dir1」という**組**を pin している。片方だけを論じるのは無意味。

#### (e) ⟹ 真の自由度の分解(v1.1 からの訂正)

| 自由度 | 決めるもの | 閉じ手 |
|---|---|---|
| **T-1** 規約 W-1(準同型 / 反準同型) | 読み A / **読み B** | §3.8.1(逐語 4 本 + 実行時証人) |
| **T-4** DIR(dir1 / dir2) | $a=+e_0$ / $a=-e_0$ | 本節 (c)(非循環・$\chi\not\equiv\pm1$ で非空虚)+ 補題 EQ の導出 |

**v1.1 の「真の自由度は W-1 ただ 1 つ」は誤り。2 つある。**

### 3.3 段 B — 解析側ラベル(v1 から不変・K-3/K-4)

$$\text{(i)}\ \ L^{-1}\,\mathrm{SH}\,L=\bar X\quad(\mathrm{SH}:j\mapsto j+1),\qquad \text{(ii)}\ \ L^{-1}\,\mathrm{INV}\,L=\rho_{\rm mir}\quad(\mathrm{INV}:j\mapsto -j).$$

- (i) だけで 9 個、(i)+(ii) で **ちょうど 1 個**: `L = (2,5,9,6,7,4,1,8,3)`。
- **★ 新情報(K-16)**: $\chi\equiv1$ 層では pin (ii) は**測定に不要**($L$ の shift 部分は $\rho$ を動かさない)。pin (ii) が効くのは (α) §3.8 B-2 の割当排除、(β) $\chi\not\equiv1$ の対照走行、の 2 箇所。
- **段 B の代替 pin(第二系統・[G-C2])**: 「(i) + $L^{-1}Y_{\rm geom}L=\bar Y$」でも $L$ は一意。$Y_{\rm geom}=(4,8,9,6,7,2,1,3,5)$ は**事前登録された予言**。

### 3.4′ ★ 段 C+E — Kummer 指数から $\pi$ 列へ(**全面書き換え**)

$\sigma\in G_{\mathbb Q}$、$\chi=\chi(\sigma)$。補題 BR + $L$ より
$$\rho=\rho(\sigma)=L^{-1}\bigl(j\mapsto\chi j-e_0\bigr)L\quad\text{は完全に既知},\qquad \chi\equiv1\pmod 9\ \Rightarrow\ \rho=\bar X^{-e_0}.$$

$(\bigstar)$ は **2 つの独立な pin の積**である(C1 の帰属訂正):

$$\underbrace{\pi\,\bar Y^{\chi}\,\pi^{-1}}_{\textstyle\text{左辺の向き}\ \Leftarrow\ \textbf{T-1 = 規約 W-1(§3.8.1)}}\ =\ \underbrace{\rho^{-1}\bar Y\rho}_{\textstyle\text{右辺の向き}\ \Leftarrow\ \textbf{T-4 = dir1(§3.3′(c))}}\qquad(\bigstar)$$

$$\boxed{\ \pi\,\bar Y^{\chi}\,\pi^{-1}=\rho^{-1}\bar Y\rho\qquad(\bigstar)\ }$$

> ⚠ **どちらか一方が反転すると何が起きるか**(機械 K-19・全数):
> | | dir1(右辺 $\rho^{-1}(\cdot)\rho$) | dir2(右辺 $\rho(\cdot)\rho^{-1}$) |
> |---|---|---|
> | **読み B**(左辺 $\pi(\cdot)\pi^{-1}$) | **$a=+e_0$**(採択) | $a=-e_0$ |
> | 読み A(左辺 $\pi^{-1}(\cdot)\pi$) | $e_0\ne0$ で **0 ヒット** | $e_0\ne0$ で **0 ヒット** |
>
> ⟹ **census は A/B を殺せるが $\pm$ は殺せない**。$\pm$ は DIR がすべてであり、DIR は §3.3′(c) で pin される。

**解く($\chi\equiv1$ の場合)**: $(\bigstar)$ は $\bar Y^{\pi^{-1}}=\bar Y^{\rho}$、すなわち $\pi^{-1}\rho^{-1}\in C_{S_9}(\bar Y)=\langle\bar Y\rangle$。ゆえに

$$\pi\in\rho^{-1}\langle\bar Y\rangle=\bar X^{\,e_0}\langle\bar Y\rangle\qquad(\text{9 元のコセット}).$$

**残余 9 通りの pin**: $\pi$ は census の $\pi_m$ に属さねばならない。機械(K-14): **コセット $\bar X^{e_0}\langle\bar Y\rangle$ は $\pi_m$ とちょうど 1 点で交わり、単項式層ではその点が $\bar X^{e_0}\bar Y^{-e_0}$**。ゆえに

$$\boxed{\ \pi=\bar X^{\,e_0}\bar Y^{-e_0},\qquad a=+e_0,\qquad \varepsilon_B=+1 .\ }$$

> ### ★ 格の申告(v1/v1.1 の誤りを繰り返さないために)
> - **コセットの選択($a$ の符号)は census を一切使わずに決まる**: 補題 BR + **T-1(規約 W-1)+ T-4(dir1)**。**これが v1 との本質的な差**であり、**T-4 を明示するのが v1.1 からの差**(C1)。
> - **census を使うのは「同一コセット内の 9 通り」の pin だけ**。この用途は恒久規則に抵触しない。理由(機械 K-15): 前哨の対合 $\Phi$ は $\bar X^{e_0}\langle\bar Y\rangle$ を $\bar X^{-e_0}\langle\bar Y\rangle$ へ移す ⟹ **$\Phi$ が動かすのはコセットであって、コセット内の位置ではない**。向きを census に決めさせていない。
> - **反例テスト(DC-19 = A/B 軸)**: 読み A で同じ手続きを回すと $e_0\ne0$ で census ヒットが 0(K-14/K-19)。⟹ パイプラインは A/B に敏感。
> - **反例テスト(DC-21 = DIR 軸・新設)**: $\chi\not\equiv\pm1$ の層で dir2 を回すと census ヒットが 0(K-21)。⟹ パイプラインは DIR にも敏感。**この 2 本で初めて 4 通りすべてが器械で覆われる**(v1.1 は DIR 軸が無防備だった = C2)。
> - いずれも**確認であって根拠ではない**(裁定 1810 の明示禁止事項)。根拠は §3.8.1(T-1)と §3.3′(c)(T-4)。

### 3.5 ★ $c_0$ の類 — 便5 cert から**紙で**出る(v1 から不変・前哨全通過)

便5 cert(sha16 `a54d2f07fd4c8da3`)の厳密値 $\varphi=k\,X_4^3/B$、$k=-3456$、$(B/X_1^3)(P_0)=256$、$\operatorname{ord}_{P_0}(X_4/X_1)=3$ から
$$c_0=-\tfrac{27}{2}\,\gamma_3^{\,3}\quad\Longrightarrow\quad\boxed{\ c_0\equiv\tfrac12\equiv2^2\pmod{(\mathbb Q^\times)^3}\ }$$
($-27=(-3)^3$ と $\gamma_3^3$ は立方)。**格 = paper-proof**。前哨が独立再構成し `[c0]_3 == [2]^2 : True`。

> **副産物**: $[c_0]_3=[u_{\rm dih}]_3=[2]^2$、$[u_0]_3=[2]$、すなわち $[c_0]_3=[u_0]_3^{-1}$。前者は $|a|\equiv|k|$ を構造的に保証し、**後者は $\S4.4$ の生きた罠**である。

### 3.6′ 段 D+F — 素点の固定と行の組み立て(実装粒度・更新)

```
C1  zeta9bar := 選択  in {4,5,6,9,16,17} subset F_19          # = 19 の上の素点の選択。cert に 1 個だけ
C2  omega    := zeta9bar^3                                    # mu_3 フレーム。両ブロックで共有(field 5)
C3  e0       := dlog_{zeta9bar}( c0^{(19-1)/9} mod 19 )       # 補題 BR 系 2 ; §5.5 で well-defined
C4  a        := e0  mod 9                                     # eps_B = +1 (§3.8 の考古学)   <- v1.1 で決着
C5  edih     := dlog_{zeta9bar}( u_dih^{(19-1)/9} mod 19 )    # 二面体ブロックに同じ補題 BR
C6  k        := eps_D * edih  mod 9                           # eps_D  <- 唯一の未決ビット(§4.2)
C7  m        := (19-1)/2 mod 18   = 9
C8  pi       := Xbar^a * Ybar^{-a}                            # 左→右積
C9  delta    := ( r^{2k}, r^{-2k}, r^{kappa(9)} ),  kappa(9)=1 mod 9          [2405 Thm 4.3]
C10 row      := [m, D972Can9(delta), D972Can4(pi)]            # census の key 化ルーチンを再利用
C11 assert   pi in Xbar^{e0}<Ybar>  AND  pi in pi_m           # (star) の帰結 + 層所属(<- [G-C5'] へ)
C12 assert   row in symdiff(NN-09, NN-12)   (= a,k both != 0 mod 3)          [DC-9]
C13 SELECT   := NN-12 if a==k mod 3 else NN-09                # §1.2 の判定則
```

**幾何計算はゼロ**(C3/C5 は整数の離散対数)。**唯一の幾何入力は $c_0$**。

### 3.7 経路 R2(**便1 へ昇格** — §5.2 [G-C2])

有理基点 $t_\star\in(0,1)\cap\mathbb Q$($S_3$ 軌道 $\{2,\frac12,-1\}$ を避ける・$t_\star=\frac13$ または $\frac15$ 推奨)で 9 根を数値追跡し $\gamma_0,\gamma_1$ のモノドロミーを得る。$t\to0^+$ で $s_j/(t/c_0)^{1/9}\to\zeta_9^j$ により分岐ラベルを付ける。
**出口**: $Y_{\rm geom}=(4,8,9,6,7,2,1,3,5)$ の再現。**モノドロミーは位相量ゆえ有理基点で正当**(§3.0 の反証は Galois 作用についてのものであり、モノドロミーには及ばない)。

---

## §3.8 ★★ producer 規約の考古学(v1.1 の中心作業・裁定 1810 R1 / v1.2 で出所再アンカー + C1 帰属訂正)

### 3.8.0 何を決めるのか — **真の未決 4 つの分離**(v1.1 は 3 つと書いた = C1 の不足)

| # | 未決点 | 内容 | 決めるもの | v1.2 の決定状態 |
|---|---|---|---|---|
| **T-1** | **語評価の向き**(規約 W-1) | paper 語 $f$ を具体置換に落とす写像は GAP 合成に対し準同型か反準同型か。等価に「$\pi$ は $\pi(\cdot)\pi^{-1}$ と $\pi^{-1}(\cdot)\pi$ のどちらで $\sigma$ 作用を実現するか」 | **構造**(読み A / B) | **決着(逐語 4 本 + GAP 実行時証人)** — §3.8.1 |
| **★ T-4(新設)** | **DIR = 補題 EQ の向き** | $m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho$(dir1)か $\rho m(\gamma)\rho^{-1}$(dir2)か | **符号**($a=+e_0$ / $-e_0$) | **決着** — §3.3′(c) の非循環 pin。⚠ **測定層($\chi\equiv\pm1$)では空虚**ゆえ DC-21 で $\chi\not\equiv\pm1$ 層に走らせる |
| **T-2** | **census の $\bar X$ はどの幾何ループか**(= U-7 の実質) | $\bar X=m(\gamma_0)$ か、$m(\gamma_1)$ か、$m(\gamma_\infty)$ か | ラベル $L$、ひいては $a$ | **決着(条件つき)** — §3.8.2。うち **2 段**がコード外(UC-3″・C6) |
| **T-3** | **文献側の $f$ / $f^{-1}$ 規約** | 2401.06870 の $\sigma(y)$ が $f^{-1}y^\chi f$ か $fy^\chi f^{-1}$ か | $a$ の符号 | **正本(定義ノート §3)で $f^{-1}y^\chi f$。原論文未照合** — UC-5′ |

> **⚠ 裁定 1810 の緊張に正面から答える**: 「`B4WKsecond := D972BlockRestrict(B4WKf,27,9)` の逐語は素直に読み A」— **その通りであり、私はそれを否定しない**。key 化の経路には**反転が一切ない**($\pi$ は具体置換 $f$ の第 2 ブロックそのもの・K-22 が 972/972 で裏付け)。決定ビットは key 化の経路には無い。**それは「producer が $f$ と $\sigma$ 作用をどう結びつけたか」(§3.8.1 の A-2)にある。**
> **⚠ 裁定 1812 C1 に正面から答える**: v1.1 は T-1 に符号まで帰属させたが、**T-1 は A/B しか決めない**。符号は **T-4**。両者は独立で、どちらが反転しても SELECT が反転する。

### 3.8.1 T-1 の決定 — 逐語根拠 **4 本** + GAP 実行時証人

> ### ⚠ 出所の再アンカー(裁定 1812 C4)
> **972 行 cert の実 producer は `search/d972_dovetail_worker_v1.g`(sha16 `f9ad3f8f71dc5af3`)である。** `search/d972_b4_word_key_artifact_v1.g` L18–19 は
> ```gap
> D972WKLoadPrefix("search/d972_dovetail_worker_v1.g",
>   "\nif D972Mode = \"selftest\" then");;
> ```
> で **worker の prefix(L1–1501)を `Read` している**。worker は `D972BuildBase`(L257)・`D972BlockRestrict`(L351)・`D972Can9`(L368)・`D972Can4`(L375)・`D972NFTargetKey`(L379)・`D972ScanCalibrationBase`(L433)を**自前で持つ自己完結ファイル**であり、`d972_dovetail_core_v2.g` は**同内容の複製**(機械確認: worker L351–357 ≡ core L147–153、worker L375–377 ≡ core L171–173。L479–491 は Error 文字列 `base`/`core` のみ相違)。
> **⟹ v1.2 では逐語をすべて worker の行番号に張り替えた。**v1.1 の core 引用は内容としては正しいが、**cert を生んだファイルではなかった**。

#### 逐語 A-0(正本・**最も強い**): `docs/week1-定義ノート.md` §1.5.1「規約 W-1」

> $$\boxed{\ \text{paper 語 } "AB" \;\longleftrightarrow\; \text{GAP 乗算 } \texttt{B*A}\ }$$
> **既監査の等式 `paper rs ↔ GAP s*r`(§2 の合成規約)と一致する**(便 09 F7)。

同 §1.5.4 の実装者警告 2:

> **hexagon の判定式の積も paper 積である**(W-4)。$(sf)^2 = 1$ は GAP では `(f*s)^2 = One(P)`。

**⟹ 工房の正本規約は「paper 語の評価写像は GAP 合成に対する反準同型」である。** これは producer の癖ではなく、**便09 F7 で監査済の凍結規約**。

#### 逐語 A-1(実装): `search/week3-battery-common.g` L46–54(sha16 `aadf1afa5e1a171d`)

```gap
# abstract product "f1 f2 ... fk" (paper notation, left to right) -> GAP form (reversal convention)
AbstractProd := function(list)
  local val, i;
  val := list[1]^0;
  for i in [Length(list), Length(list)-1 .. 1] do
    val := val * list[i];
  od;
  return val;
end;;
```
$\mathrm{AbstractProd}([a_1,\dots,a_k])=a_k*\cdots*a_1$(GAP `*`)。**コメント行が意図を明示宣言している**。

> ### ★ GAP 実行時証人(v1.2 で追加・`connect_ap_test_v12.g` / `..._out.txt`)
> 読解ではなく**実行**で A-1 の展開を確かめた(非退化な例):
> ```
> y^u                        = (1,3)(2,4)
> AbstractProd([f^-1,y^u,f]) = (1,3)(2,5)
> f*y^u*f^-1                 = (1,3)(2,5)
> f^-1*y^u*f                 = (2,4)(3,5)
> MATCH  f*y^u*f^-1 : true
> MATCH  f^-1*y^u*f : false
> degenerate? f*y^u*f^-1 = f^-1*y^u*f : false
> ```
> ($f=(1,2,3,4,5)$, $y=(1,3)(2,4)$, $u=3$。GAP 4.16.0 / `gap.ps1` 経由。)
> ⚠ falsifier の `fal_c2_ap_test.g` の後半($f=(1,2,3,4,5)$, $y=(1,3,5,2,4)$, $u=5$)は $y^5=\mathrm{id}$ で**退化**しており、3 式すべてが `()` になる。上の非退化版で置き換えて引用すること。

#### 逐語 A-2(**決定打**): `search/d972_dovetail_worker_v1.g` **L479–485**(sha16 `f9ad3f8f71dc5af3`・字下げ 10 桁のみ除去)

```gap
img1:=s1^u;
img2:=AbstractProd([fullf^-1,s2^u,fullf]);
if Size(Group(img1,img2))<>Size(P) then
  Error("base shortcut/full literal surjectivity drift");
fi;
hom:=GroupHomomorphismByImages(P,P,[s1,s2],[img1,img2]);
settled:=hom<>fail and IsBijective(hom);
```
A-1 を代入すると **GAP-native では `img2` $=$ `fullf * s2^u * fullf^-1`**。すなわち

$$\boxed{\ \text{producer が実装した shadow 自己準同型は}\quad y\ \longmapsto\ f\cdot y^{u}\cdot f^{-1}\quad(\text{GAP 左→右})\ }$$

対応する paper 語は $f^{-1}y^uf$(定義ノート §3 Prop 3.2 の $T_{m,f}$ と逐語一致 ✓)。

同ファイル **L473–478**(hexagon の literal 形・字下げのみ除去):
```gap
lhs:=AbstractProd([s1^u,fullf^-1,s2^u,fullf]);
rhs:=AbstractProd([fullf^-1,s1,s2,x^(-m),c^m]);
if lhs<>rhs then Error("base shortcut/full literal equation 3.3 drift"); fi;
lhs:=AbstractProd([fullf^-1,s2^u,fullf,s1^u]);
rhs:=AbstractProd([s2,s1,y^(-m),c^m,fullf]);
if lhs<>rhs then Error("base shortcut/full literal equation 3.4 drift"); fi;
```
= 定義ノート §3 の (3.3) $\sigma_1^{2m+1}f^{-1}\sigma_2^{2m+1}f\,N=f^{-1}\sigma_1\sigma_2x^{-m}c^m N$ と (3.4) $f^{-1}\sigma_2^{2m+1}f\sigma_1^{2m+1}N=\sigma_2\sigma_1y^{-m}c^mfN$ に**逐語一致** ✓(**両式が揃うのは v1.2 で追加**)。

#### 逐語 A-4(**C9・4 本目**): `search/week3-psl-common.g` L289 / L292(sha16 `e48e50d555629834`)

```gap
  Print("[", PF(Zperm*Yperm*Xperm = ()), "] PU-F3: XYZ=1\n");
  if not (Zperm*Yperm*Xperm = () and Yperm = YviaT and w2perm^2 = Yperm) then fixtureOK := false; fi;
```
**PSL 窓の枠組み全体が「paper の $xyz=1$」を GAP の $Z\!*\!Y\!*\!X=\mathrm{id}$ として fixture ゲートにしている。**
⟹ 反転規約は 1 ファイルの癖ではなく**枠組みの規約**であり、census の $z=(\bar Y\bar X)^{-1}$(A-3′)と同一。**便1 cert の $\bar Z=(\bar X\bar Y)^{-1}$ が外れ値**(機械 D6: $z\bar Y\bar X=\mathrm{id}$ は真、$\bar Z\bar Y\bar X=\mathrm{id}$ は偽)。

#### 逐語 A-3(key 化に反転が無いことの確認): 札 1 §1.4 と同じ 2 本

`search/d972_b4_word_key_artifact_v1.g` L68–70(sha16 `1eac38915e1a2915`・**真の逐語**):
```gap
  B4WKfirst:=D972BlockRestrict(B4WKf,0,27);;
  B4WKsecond:=D972BlockRestrict(B4WKf,27,9);;
  B4WKkey:=[B4WKSh.m,D972Can9(B4WKfirst),D972Can4(B4WKsecond)];;
```
> ⚠ **小さな出所の訂正(本便の副産物)**: 札 1 §1.4 の「逐語根拠 1」は同じ 3 行を
> `B4WKfirst :=…` / `B4WKkey   :=[B4WKSh.m, D972Can9(…), D972Can4(…)];;` と**整形して**引用している(空白の追加)。**内容は同一**だが「逐語」を名乗る引用としては不正確。**札 1 §1.4 の当該コードブロックを上の真の逐語に差し替えられたい**(伝播は司令塔)。
`search/d972_dovetail_worker_v1.g` **L351–357 / L375–377**(= core L147–153 / L171–173 と byte 同一):
```gap
D972BlockRestrict := function(perm, offset, size)
  local images, j;
  images:=[];
  for j in [1..size] do images[j]:=(offset+j)^perm-offset; od;
  if Set(images)<>[1..size] then Error("target component does not preserve its block"); fi;
  return PermList(images);
end;;
D972Can4 := function(perm9)
  return List([1..9],j->j^perm9);
end;;
```
$\Rightarrow$ **$\pi$ は具体置換 $f$ の第 2 ブロックの像リスト。反転なし。** ブロック制限は GAP-`*`-準同型ゆえ $\pi$ は $\phi_9$(生成元対応 $\texttt{compactX}\mapsto x_4,\ \texttt{compactY}\mapsto y_4$)の像。

> ### ★ これを cert 側から確かめた(K-22・C8)
> artifact cert の各行は `[m, key, word]` を持つ。**その `word` を GAP 順 $g_1g_2\cdots g_n$ で $(\bar X,\bar Y)$ に評価すると、key の第 3 成分 $\pi$ と 972/972 で一致**(逆順なら 108/972)。⟹ 「第 3 key 成分は、cert が語を格納しているのと**同じ** compact 元の 9-block」であることが、コード読解に依らず**データから**確定する。
> ⚠ **`word` 欄の語順は GAP 順**であって、規約 W-3(証明書の `f_word` は **paper 順**)とは**別の欄**である。混同すると $\iota$+逆元型の誤り(補題 W1)が入る ⟹ **CC-10 として §10 に登録**し、cert の `word_order:"gap_left_to_right"` 宣言を必須化(§7 規律 2)。

同 worker **L286–292 / L316–318**(逐語・字下げのみ除去。core L85–92 / L115–117 と同内容):
```gap
  Smat := MakeMatGF8(1,0,1,1);
  Tmat := MakeMatGF8(4,3,1,5);
  Sperm := MatToPermGF8(Smat);
  Tperm := MatToPermGF8(Tmat);
  w := Sperm*Tperm^-1;
  x4 := w^2;
  y4 := Sperm^-1*x4*Sperm;
  P4 := Group(x4,y4);
```
```gap
  compactX:=D972DirectSumPerm(x9,27,x4,9);
  compactY:=D972DirectSumPerm(y9,27,y4,9);
  compactPure:=Group(compactX,compactY);
```
機械(K-9)で $x_4=\bar X$、$y_4=\bar Y$ を第三実装から再構成一致。

#### **T-1 の一次結論(★ 射程を C1 に合わせて限定)**

$$\text{A-0/A-1/A-2/A-4}\ \Longrightarrow\ \sigma\ \text{作用の具体形は}\ \bar Y\mapsto \pi\,\bar Y^{\chi}\,\pi^{-1}\quad(\textbf{読み B}).$$
**読み A が成り立つのは producer が `AbstractProd([fullf, s2^u, fullf^-1])` と書いていた場合のみ**であり、実物はそうではない。

> ### ⚠⚠ **T-1 が決めるのはここまで**(v1.1 の帰属誤り = C1)
> T-1 は $(\bigstar)$ の**左辺の向き**だけを決める。**右辺の向き($\rho^{-1}(\cdot)\rho$ か $\rho(\cdot)\rho^{-1}$ か)は T-4 = DIR** であり、§3.3′(c) で別途 pin される。
> 機械全数(K-19): 読み B のもとで **dir1 なら $a=+e_0$、dir2 なら $a=-e_0$**。**T-1 だけでは符号は決まらない。**

#### **T-1 の独立な構造的裏付け(census 所属を使わない)**

第 2 前哨が構成した結合テスト(`fal_c2_arch_out.txt` M8)を自前でも確認した:
- DB の事実 $\lambda_3\lambda_2\lambda_1=\mathrm{id}$(GAP)+ KMSV ラベル $(\lambda_1,\lambda_2,\lambda_3)=(\sigma_0,\sigma_1,\sigma_\infty)$ + GT 正規化 $x=\gamma_0,y=\gamma_1,z=\gamma_\infty$(paper relator $xyz=1$)のもとで、$\lambda_1\mapsto\bar X,\lambda_2\mapsto\bar Y$ の共役子は一意に存在し、そのとき $m(\gamma_\infty)=\lambda_3^{\,g}=(6,9,5,3,1,8,2,7,4)=\mathbf{z_{\rm census}}=(\bar Y\bar X)^{-1}$。
- **読み B** は paper $xyz=1$ $\Rightarrow$ GAP $z\,y\,x=\mathrm{id}$ $\Rightarrow$ $z=(\bar Y\bar X)^{-1}$ を要求 ⟹ **整合**。
- **読み A** は GAP $x\,y\,z=\mathrm{id}$ $\Rightarrow$ $z=(\bar X\bar Y)^{-1}$ を要求 ⟹ $\lambda_3^{\,g}\ne(\bar X\bar Y)^{-1}$ ゆえ **不整合**。

⟹ **読み A は census 所属を持ち出さずとも、DB の relator と census の $z$ 規約の結合から排除される。** これは裁定 1810 が禁じた「census 所属で向きを決める」に当たらない独立な論拠であり、A-0〜A-4 の逐語と**同じ結論**を与える。

> ⚠ **「読み B」の意味の訂正(用語を厳密化)**: v1 は「$\pi=\phi_9(f)^{-1}$」と書いたが、これは**不正確**だった。3 つの写像を分けて呼ぶ:
> - $\mathrm{proj}_2:\ \texttt{compact}\to PSL(2,8)$(ブロック制限)は **GAP-`*`-準同型**($\texttt{compactX}\mapsto\bar X$, $\texttt{compactY}\mapsto\bar Y$)。$\pi=\mathrm{proj}_2(f)$、**反転なし**(A-3)。
> - $\mathrm{ev}:\ \{\text{paper 語}\}\to\texttt{compact}$(規約 W-1 = AbstractProd)は **GAP-`*` に対する反準同型**。
> - $m:=\mathrm{proj}_2\circ\mathrm{ev}$ は反準同型であり、**これが monodromy 写像**。$\pi=m(f)$。
>
> v1 §3.4 の $F$ は「$\mathrm{proj}_2\circ(\text{準同型的評価})$」を暗黙に指しており、**工房の規約 W-1 の下では存在しない写像**だった。両者の像は $F=\pi^{-1}$ の関係(2 つの方程式の解として)にある。⟹ **v1 の結論式は正しく、v1 の言葉づかいが誤っていた**。v1.1 では $F$ を廃し、$(\bigstar)$ を直接使う。
> ⚠ **$\mathrm{ev}(w)=\mathrm{ev}_{\rm hom}(w)^{-1}$ は恒等式ではない**($\mathrm{ev}(w)=\mathrm{ev}_{\rm hom}(\mathrm{rev}\,w)$)。$(\bigstar)$ は $\mathrm{ev}$ の反準同型性だけから直接出るのであって、そのような恒等式は使っていない。

### 3.8.2 T-2 の決定 — census の $\bar X$ はどの分岐点か

#### 逐語 B-1: `scratchpad/pilot2_ben1_g1.g` L7–8, L29–30, L87–89, L101(sha16 `f779299dda264a13`)

```gap
#   KMSV/engine reading (lam1,lam2,lam3) = (sigma_0, sigma_1, sigma_inf)
#   workshop order  (x,y,z) := (lam3,lam2,lam1),  x*y*z = id
...
ta := tri[1];; tb := tri[2];; tc := tri[3];;     # (lam1,lam2,lam3) = (sigma_0,sigma_1,sigma_inf)
xx := tc;; yy := tb;; zz := ta;;                 # workshop order, xx*yy*zz = id
...
Smat := MakeMatGF8(1,0,1,1);; Tmat := MakeMatGF8(4,3,1,5);;
Sperm := MatToPermGF8(Smat);; Tperm := MatToPermGF8(Tmat);;
Wp := Sperm*Tperm^-1;; X4 := Wp^2;; Y4 := Sperm^-1*X4*Sperm;; Z4 := (X4*Y4)^-1;;
...
cW := RepresentativeAction(S9, [xx,yy,zz], [X4,Y4,Z4], OnTuples);;
cS := RepresentativeAction(S9, [ta,tb,tc], [X4,Y4,Z4], OnTuples);;
```
(`...` は省略箇所。それ以外は逐語。cert の記録では $cW$ は一意に存在し `[1,8,2,9,5,7,4,6,3]`、$cS=\texttt{fail}$。**本便で第三実装が両方を再現**。)

#### 逐語 B-2: `search/d972_dovetail_core_v2.g` L204–209(逐語・改行位置も原文どおり)

```gap
  compact:=B.compact_pure; compactX:=B.compact_x; compactY:=B.compact_y;
  zElt:=AbstractProd([compactX,compactY])^-1;
  theta:=GroupHomomorphismByImages(compact,compact,[compactX,compactY],
    [compactY,compactX]);
  tau:=GroupHomomorphismByImages(compact,compact,[compactX,compactY],
    [compactY,zElt]);
```
$\texttt{zElt} = (\texttt{compactY}*\texttt{compactX})^{-1}$(GAP)⟹ **census の $z$ は $(\bar Y\bar X)^{-1}$** であり、$z\,y\,x=\mathrm{id}$(GAP)。paper 語では $xyz=1$ ✓(規約 W-1 と整合)。

#### **重要な発見(K-10)**: **便1 と census は鏡像の relator 規約を使っている**

- BelyiDB の格納 relator は $\lambda_3\lambda_2\lambda_1=\mathrm{id}$(GAP)= paper 語 $\sigma_0\sigma_1\sigma_\infty=1$。**すなわち DB は反準同型(paper)規約**。
- **census の $z=(\bar Y\bar X)^{-1}$ 規約と同じ規約**。
- ben1 は $(x,y,z):=(\lambda_3,\lambda_2,\lambda_1)$ と**並べ替えて** GAP-native の $xyz=\mathrm{id}$ を作り、$Z_4:=(X_4Y_4)^{-1}$ と突合した。**便1 の $\bar Z$ は census の $z$ ではない**($\bar Z=(6,4,5,9,7,3,8,2,1)$ 対 $z=(6,9,5,3,1,8,2,7,4)$)。

#### 機械による絞り込み(K-11/K-12/K-13)

| 段 | 事実 | 残る候補 |
|---|---|---|
| 出発 | 6 通りの順序すべてが $(\bar X,\bar Y)$ へ**ちょうど 1 個**の共役子を持つ(dessin が完全 $S_3$ 対称) | 6 |
| **census の relator 規約** $z=(\bar Y\bar X)^{-1}$ | 適合するのは巡回類 3 個: $(\sigma_0,\sigma_1,\sigma_\infty)$, $(\sigma_1,\sigma_\infty,\sigma_0)$, $(\sigma_\infty,\sigma_0,\sigma_1)$ | 3 |
| **鏡映 pin**(pin (ii))| $m(\gamma_0)=z$(= 割当 $(\sigma_1,\sigma_\infty,\sigma_0)$)は $L$ の二重 pin に解を持たない(0 個) | 2 |
| **GT の正規化** | 定義ノート §3 Prop 3.2 の $T_{m,f}$ は $x\mapsto x^{2m+1}$(共役子なし)。接基点 $\vec{01}$ における $x$ = **$0$ のまわりのループ**。ゆえに $x=\gamma_0$ | **1** |

$$\boxed{\ \bar X=m(\gamma_0),\quad \bar Y=m(\gamma_1),\quad z=(\bar Y\bar X)^{-1}=m(\gamma_\infty)\ }$$

機械(K-13): この割当の下で二重 pin は $L=(2,5,9,6,7,4,1,8,3)$ をちょうど 1 個返す ✓。残る割当 $(\sigma_\infty,\sigma_0,\sigma_1)$($\Rightarrow m(\gamma_0)=\bar Y$)は二重 pin にも解を持つ(1 個・$L'=(2,6,4,5,8,9,3,7,1)$)ので、**排除しているのは GT 正規化の一段のみ**。

> ### ⚠ T-2 の残余申告(**正直に**・裁定 1812 C6 で **1 段 → 2 段**に訂正)
> v1.1 は「コード外は最後の 1 段だけ」と書いたが、**2 段がコード外**である:
> - **コード外(その 1)= 段 3 の鏡映 pin**: 「複素共役の作用が $\rho_{\rm mir}$ であり、$P_0$ の分岐ラベル上で $j\mapsto-j$」は **補題 BR-3 + 実構造の複素共役の幾何**から来る主張であって、producer コードには一切書かれていない。$\rho_{\rm mir}$ が「$\bar X,\bar Y$ を同時反転する唯一の元」であることは機械事実だが、**それを複素共役と同定するのは幾何仮定**である。
> - **コード外(その 2)= 段 4 の GT 正規化**: 「$x$ = $0$ のまわりのループ」は Drinfeld/Ihara の標準正規化であり、**producer コードにも定義ノート §3 にも明示されていない**(定義ノート §3 は $x,y$ を $F_2$ の生成元としか書かない)。
> ⟹ **UC-3″ として登録**(v1.1 の UC-3′ を改める)。
> - この 2 段が誤っていた場合、補題 SYM($[c_0]=[c_1]=[c_\infty]$)により $e$ の**値**は変わらない。変わりうるのは $L$ と、したがって $a$ の**符号**である。⟹ **[G-C2](数値解析接続)が 2 段まとめての独立検査になる**(§5.2)。これが [G-C2] を便1 へ昇格させる第二の理由。

### 3.8.3 T-3(文献側 $f$/$f^{-1}$)

正本 `docs/week1-定義ノート.md` §3 は (3.3)(3.4)・$T_{m,f}:\sigma_2\mapsto f^{-1}\sigma_2^{2m+1}f$ と明記し、**画像照合済**の印がある。producer はこれを規約 W-1 で忠実に実装している(A-2)。
⚠ **原論文 2401.06870 の逐語照合は本便では行っていない**(未読)。もし原論文が $\sigma(y)=fy^\chi f^{-1}$ を採っていれば、$a\mapsto-a$ となり **SELECT が反転する**。⟹ **UC-5′ として登録**し、第 2 前哨/Sol の照合対象とする。

### 3.8.4 考古学の結論(第 2 前哨 CONFIRMED 後・**帰属を C1 に合わせて訂正**)

| 未決 | 決定 | 決めるもの | 根拠の強さ | 残余リスク |
|---|---|---|---|---|
| **T-1** | **反準同型 = 読み B**($\pi(\cdot)\pi^{-1}$) | **構造のみ**(符号は決めない) | **逐語 4 本**(正本 W-1 + AbstractProd 実装 + worker L480 + psl-common PU-F3)+ **GAP 実行時証人** + **DB relator 結合(census 非依存)** | 低。反証には「W-1 が便09 F7 の監査で誤って凍結された」を要する |
| **★ T-4** | **dir1**($m(\sigma\gamma)=\rho^{-1}m(\gamma)\rho$)⟹ $a=+e_0$ | **符号** | 補題 EQ の導出 + **非循環 pin**($\rho^{-1}\mathrm{SH}\rho=\mathrm{SH}^\chi$ 対 $\mathrm{SH}^{\chi^{-1}}$、$\sigma(x)=x^\chi$ が選ぶ) | **中**。pin は $\chi\equiv\pm1$ で**空虚**であり測定層はすべてそこ ⟹ **DC-21 で $\chi\not\equiv\pm1$ 層に実走させることが必須**(C2) |
| **T-2** | $\bar X=m(\gamma_0)$ | ラベル $L$(ひいては符号) | 逐語 2 本(census の $z$ 規約 + BelyiDB relator)+ 機械 2 段 + **コード外 2 段**(鏡映 pin の幾何・GT 正規化) | 中。2 段まとめて [G-C2] が独立検査(UC-3″) |
| **T-3** | 正本どおり $f^{-1}y^\chi f$ | 符号 | 正本 1 本(画像照合済の印)。**原論文未照合** | 中。Sol / 便3 で照合可能(UC-5′) |

$$\boxed{\ \textbf{T-1(読み B)}\ \wedge\ \textbf{T-4(dir1)}\ \wedge\ \textbf{T-2}\ \wedge\ \textbf{T-3}\ \Longrightarrow\ a=+e_0,\ \ \varepsilon_B=+1\ }$$
**4 つのうち 1 つでも反転すれば $\varepsilon_B$ が反転し、SELECT が反転する。**

---

## §4 残るビットと罠

### 4.1 $\varepsilon_B$ — **決着(条件つき)**

$$a=\varepsilon_B\,e_0,\qquad \varepsilon_B=+1\quad\Bigl(\text{§3.8.1 **T-1**}\ \wedge\ \text{§3.3′(c) **T-4**}\ \wedge\ \text{§3.8.2 **T-2**}\ \wedge\ \text{§3.8.3 **T-3**}\Bigr).$$
**[CONN-CONV] は廃止**(E-1)。$\varepsilon_B$ を census 所属で決める手続きは今後提案しない。
⚠ **v1.1 はここを「T-1・T-2・T-3」の 3 条件と書いた。T-4 が抜けていた**(C1)。**T-4 は 4 条件のうち唯一「測定層では検査不能」なもの**であり、DC-21 なしに $\varepsilon_B$ を宣言してはならない。

### 4.2 $\varepsilon_D$ — **唯一の未決ビット**($r$ 選択・joint §7.4)

$k=\varepsilon_D\,e_{\rm dih}$。$D_9$ の生成元 $r$ を $r^{u}$($u\in(\mathbb Z/9)^\times$)に取り替えると $k\mapsto u^{-1}k$、$u\equiv2\pmod3$ で $\mathcal K_3$ が符号反転。

> ### **[CONN-DIH] — $\varepsilon_D$ の決定手続き(事前登録・便2)**
> **二面体ブロックにも補題 BR をそのまま適用し、Belyi 側と同一の規約で読む。**
> 1. 二面体ブロックの被覆(passport $([9],[2^4,1],[2^4,1])$・種数 0・Chebyshev $T_9$ 型・裁定 1716 で passport 一意)を明示形で書く。$0$ の上は全分岐 1 点。
> 2. その点の局所主係数を $\mathbb Q$-有理局所助変数で計算し、**$u_{\rm dih}=\pm2^{-7}$ であることを確認**(引用しない)。⚠ $p=19$ では符号は無影響(K-17)。
> 3. **同じ $\bar\zeta_9$** で $e_{\rm dih}$ を読む。
> 4. **$r$ の pin(核心)**: producer の $r$ は `search/week3-battery-common.g` L22–25 の
>    ```gap
>    MakeDn := function(n)
>      local r, s;
>      r := PermList(Concatenation([2..n], [1]));
>      s := PermList(List([1..n], j -> ((n - (j-1)) mod n) + 1));
>    ```
>    すなわち **$r: j\mapsto j+1$(9 点の shift)**。Belyi 側の $\mathrm{SH}: j\mapsto j+1$ と**構造的に平行**である。§3.3 と**同じ 2 条件**(shift $\mapsto$ 局所モノドロミー、$j\mapsto-j$ $\mapsto$ 複素共役)で $L_{\rm dih}$ を pin し、`D972Can9` が返す $d_{00}$($k=5d_{00}$)と突合する。
> 5. $\varepsilon_D$ を読む。**両ブロックは同一の具体置換 $f$ のブロックであり、同一の規約 W-1・同一の $\bar\zeta_9$ で読むから、$\varepsilon_B\varepsilon_D$ は規約ではなく事実になる。**
>
> **落ちたら**: W-C4(SELECT を $\varepsilon_D$ 条件つき両答で完結)。

### 4.3 $\varepsilon_B\varepsilon_D$ の相殺(v1 から不変・前哨が機械確認)

前哨 `fal_c1_sym_out.txt` / `fal_c1_sym2_out.txt`:
```
Phi : pi -> pi^RMIR (delta 不変)   : 972 行の全単射・対合 ; Phi(NN-09)==NN-12 ; Phi(cap)==cap
Psi': k -> -k (kappa(m) 保持)       : 972 行の全単射・対合 ; Psi'(NN-09)==NN-12
Phi.Psi' : NN-09 -> NN-09 , NN-12 -> NN-12
```
⟹ **SELECT は相対符号 $\varepsilon_B\varepsilon_D$ のみに依存**。片側だけの規約ズレが危険であり、[CONN-DIH] を Belyi 側と**同一フレーム・同一 $\bar\zeta_9$**で回すことがその防壁。cert に「どちらの向きで読んだか」を明示宣言すること(D-規約)。

### 4.4 ★ **$u_0$ 罠の事前登録(v1.1 新設・裁定 1810 R3)**

$$[c_0]_3=[2]^2,\qquad [u_0]_3=[u_{S4}]_3=[2]\qquad\Longrightarrow\qquad [c_0]_3=[u_0]_3^{-1}.$$

> ### ⚠⚠ 警戒
> **Belyi 側 Kummer 対象の候補は立方類で互いに逆の 2 つある**:
> - $c_0$ = $P_0$ における $\varphi$ の局所主係数(**本設計が使う量**・補題 BR の $c_0$)。
> - $u_0=u_{S4}$ = joint §3.4 J6/J7 の PSL 側アンカー($\Psi(\mathrm{Frob}_p)=\log_\omega(u_{S4}^{(p-1)/3})$ に現れる量)。**$u(s):=(t/s^9)(P_0)$ のフレームの量であり、$c_0=(\varphi/s^9)(P_0)$ とは逆数**。
>
> **$c_0$ の代わりに $u_0$ を入れると $e_0\bmod3$ が符号反転し、SELECT が反転する。**
> **既録の感度実測との接続**: `scratchpad/local3_udih_anchor_and_s9_conventions_v2.md` §1.3 の
> ```
> p=19,37,73,163 :  c'(u_dih=2^-7) = 1 ;  c'(u_dih=2^-8) = 2 ;  flipped: True
> ```
> は**二面体側で同型の罠が実在すること**の機械証拠である($[2^{-7}]_3=[2]^2$ 対 $[2^{-8}]_3=[2]$)。
> **⟹ 事前登録**: 便1 の cert は `kummer_object` 欄に **`"c0 = (phi/s^9)(P_0)"` と明記**し、$u_0$ フレーム(`u = (t/s^9)(P_0)`)との区別を 1 行で述べること。**DC-20**(§5.4′)がこの罠の生きたテストである。

---

## §5 S3 — ゲートと破壊対照

### 5.1′ 汚染源の事前列挙(**CONT-3 の根拠を差替**)

| # | 規約ビット | SELECT への効き | 根拠 |
|---|---|---|---|
| **CONT-1** | $\zeta_9$ の選択(6 通り) | **不変** | $\zeta_9\mapsto\zeta_9^u$ で $e_0\mapsto u^{-1}e_0$ **かつ** $e_{\rm dih}\mapsto u^{-1}e_{\rm dih}$。**両側で同一の $\bar\zeta_9$ を使うことが前提**(field 5)。機械 K-17 |
| **CONT-2** | 複素埋め込みの向き $\zeta_9=e^{\pm2\pi i/9}$ | **両側同時なら不変。片側なら反転**(C5) | 反転は $\mathrm{SH}\mapsto\mathrm{SH}^{-1}$(⟹ $L\mapsto L'=(2,3,8,1,4,7,6,9,5)$)**と** $e_0\mapsto-e_0$ を**同時に**引き起こす。機械 K-23: 両方適用で $a$ 不変、**$L$ だけ / $e_0$ だけなら $a$ が反転**($[0,1,\dots,8]\to[0,8,\dots,1]$)⟹ **cert に「$L$ と $e_0$ を同じ $\bar\zeta_9$ で決めた」ことを 1 行で宣言**(field 5 の一部) |
| **CONT-3** | **どの分岐点を「0」と読むか** | ⚠ **不変ではない — 部分的に検出可能** | **v1 の「補題 SYM ゆえ不変」は誤り**(E-4)。補題 SYM は $[c_0]=[c_1]=[c_\infty]$ しか言わない。実測: 割当 $(A,B)$ を変えると census ヒット表が変わる(falsifier `fal_c1_cont3_out.txt`: $(\bar X,\bar Y)$ で 1/9 一様、$(\bar Y,z)$/$(z,\bar X)$ で 2/4・0/2・2/0 と層依存)。**閉じ手は §3.8.2**(census の $z$ 規約 + 鏡映 pin + GT 正規化)であって不変性ではない |
| **CONT-4** | 三つ組規約 identity / T-a / T-b | **不変** | 便1 で identity と機械決着済 |
| **CONT-5** | **語評価の向き(W-1・T-1)** | **反転しうる**(構造 A/B) | §3.8.1 で**決着**(読み B) |
| **★ CONT-5b(新設・C1)** | **補題 EQ の向き(DIR・T-4)** | **反転しうる**(符号 $a=\pm e_0$) | §3.3′(c) で**決着**(dir1)。⚠ **pin は $\chi\equiv\pm1$ で空虚・測定層はすべてそこ** ⟹ **DC-21 必須**。v1.1 はこの行を欠いていた |
| **CONT-6** | $D_9$ の生成元 $r$ の選択($\varepsilon_D$) | **反転しうる** | §4.2 ⟹ [CONN-DIH]・**唯一の未決** |
| **CONT-7** | 両側同時反転 | **不変** | §4.3(機械) |
| **CONT-8(新)** | **Kummer 対象を $c_0$ と $u_0$ のどちらに取るか** | **反転する** | §4.4($[c_0]_3=[u_0]_3^{-1}$) |

> ### **補題 SYM(v1 から不変・射程を明示)— paper-proof**
> 便5/便6 の厳密値 $\varphi\circ A=1/(1-\varphi)$、$A\in\mathrm{PGL}_4(\mathbb Q)$、$A:P_0\mapsto P_1\mapsto P_\infty\mapsto P_0$ より
> $$c_1=c_0,\qquad 1/\varphi=-c_0s_2^9(1+\cdots)\ \Rightarrow\ [c_\infty]=[-c_0]=[c_0]\quad(\text{9 は奇}),$$
> $$\boxed{\ [c_0]=[c_1]=[c_\infty]\in\mathbb Q^\times/(\mathbb Q^\times)^9 .\ }$$
> **⚠ 射程**: この補題が保証するのは **$e$ の値**が分岐点の取替に不変であることだけ。**ラベル $L$ と $a$ の符号は保証しない**(それが CONT-3 の残り)。v1 はここを取り違えた。

### 5.2′ 機械判定ゲート(**再編**)

| # | ゲート | 便 | 合格条件 | 落ちたら |
|---|---|---|---|---|
| **[G-C0]** | 入力の再現 | 1 | 便1 cert から読んだ $\bar X,\bar Y,\bar Z$ が $\bar X\bar Y\bar Z=\mathrm{id}$、位数 $(9,9,9)$、$\langle\bar X,\bar Y\rangle$ の位数 504、$C_{S_9}=1$。**加えて GF(8) marking からの再構成一致**(K-9) | 入力破損。停止 |
| **[G-C2]** ★ | **ラベル $L$ の二重 pin(解析接続)** | **1(昇格)** | 鏡映 pin $L=(2,5,9,6,7,4,1,8,3)$ と解析 pin($Y_{\rm geom}=(4,8,9,6,7,2,1,3,5)$ の数値再現)が**同じ $L$** | **T-2 が偽の可能性 ⟹ W-C1** |
| **[G-C3]** | $c_0$ の二重計算 | 1 | (i) $\gamma=X_4/X_1$ の局所展開(厳密有理)、(ii) $t\to0$ の数値ファイバーからの $\lim\varphi/s^9$ が 9 乗剰余類で一致。§3.5 の紙の結論 $[c_0]_3=[2^2]$ と整合 | 便5 模型か展開のバグ。停止 |
| **[G-C4]** | 補題 SYM | 1 | $[c_0]=[c_1]=[c_\infty]$ を $c_1,c_\infty$ の独立計算で確認 | 上申 |
| **[G-C5′]**(差替) | **$\varkappa(m)$ 表の独立照合** | 1 | census の $\varkappa$ 表 $\{0{:}0,2{:}7,3{:}4,5{:}6,6{:}3,8{:}1,9{:}1,11{:}3,12{:}6,14{:}4,15{:}7,17{:}0\}$ を **2405 Thm 4.3 の $\varkappa(m)$ から独立に再導出**して 12/12 一致($m=9$ の値 $1$ は §3.6′ C9 の $\varkappa(9)=10\equiv1$ と既に一致) | census の $\delta$ 構造理解が誤り。停止 |
| **[G-C6]** | 判別可能性 | 2 | C12: $a\not\equiv0$ かつ $k\not\equiv0\pmod3$ | UNDECIDABLE を宣言し別素数へ |
| **[G-C7]** | **[CONN-DIH]** | 2 | $u_{\rm dih}$ の局所主係数としての再導出が成功し、$\varepsilon_D$ が読める | **W-C4**(両答併記で完結) |
| **[G-C8]** | CAL-CC(既知答) | 1 | 解析 pin で $L$ を決めた上で $\sigma=$ 複素共役を通し、$m=17$、$a=0$($\pi=\mathrm{id}$)が出る | 停止 |
| **[G-C9]**(v1.2 で強化) | **$\chi\not\equiv\pm1$ パイプライン対照 + DIR pin の実走** | 1 | $\chi\not\equiv\pm1$ の素数 $\ge1$ 個で $(\bigstar)$ を回し、**5 条件すべて**: (a) census ヒットが丁度 1 個、(b) その $\pi$ が**単項式形でない**、(c) $L\mapsto L\circ\mathrm{SH}^b$ でヒットが動く(K-16 より 6〜8/8)、**(d) = DC-21: 同じ素数で dir2 を実走し census ヒットが 0**(K-21)、**(e) = C7: §5.5 手順 3 の素点 $\mathfrak P\mid p$ を明示的に固定し、cert に `root_prime_P`($T^9-c_0$ の根 $\gamma$ の最小多項式 + $\bar\zeta_9\in\mathbb F_{p^d}$ + $\bar\zeta_9^{e_0}=\gamma^{p-1}$ の読み)を書く** | パイプラインが入力に効いていない、または **DIR が pin されていない** ⟹ 停止 |

> **[G-C8] の身分(v1 から不変・前哨の指摘を受諾)**: 鏡映 pin で $L$ を決めた場合は**トートロジー**。**解析 pin で $L$ を決めた場合にのみ意味を持つ**ので [G-C2] とセット。⚠ **さらに前哨の指摘どおり、BR-3 が $e_0(\text{c.c.})=0$ を恒等的に強制するので [G-C8] は符号を一度も通らない**。**較正としての価値は「層 $m=17$ と $\pi=\mathrm{id}$ が出ること」に限られる** — 符号の較正ではない。この限界を cert に明記する。
> ⟹ **符号を通す唯一の較正は [G-C2]**。これが便1 昇格の理由(裁定 1810 R2)。

### 5.3′ 事前登録予言

| # | 予言 | 検査 | 外れたら |
|---|---|---|---|
| **[P-CONN-A]** | $e_0\bmod3=\log_\omega(c_0^{(p-1)/3})$ が $[c_0]_3=[2]^2$ から決まる値と一致($p=19,37,73$) | §3.5 の紙の結論の機械照合 | §3.5 の局所解析が誤り |
| **[P-CONN-B]** | $[c_0]_3=[u_{\rm dih}]_3=[2]^2$ ⟹ $e_0\equiv e_{\rm dih}\pmod3$ が 6 通りの $\bar\zeta_9$ すべてで成立 | 直接比較(**K-17 で既に確認済**) | 二面体側と Belyi 側の Kummer 対象が別物 ⟹ 設計の前提が崩れる。一級の負結果 |
| **[P-CONN-C]** | $\mathrm{Frob}_{19}\in PSL(2,8)$ | §2.5 で確認済(3 実装) | — |
| **[P-CONN-D]** ★ | **数値解析接続が $Y_{\rm geom}=(4,8,9,6,7,2,1,3,5)$ を返す** | [G-C2] | **T-2 が偽 ⟹ W-C1**。**本 campaign 唯一の非自明予言** |
| ~~[P-CONN-E]~~ | ~~3 素数で SELECT 一致~~ | **降格**: $[c_0]_3=[u_{\rm dih}]_3$ が $\mathbb Q$ 恒等式ゆえ**自動**。検出力ゼロ。**「整合性確認」としてのみ記録**(E-8) | — |

### 5.4′ 破壊対照(**修理版**)

| # | 対照 | 期待 | 備考 |
|---|---|---|---|
| **DC-9** | 対称差検査(C12) | 属さねば UNDECIDABLE で停止 | §3.5 より発火しない見込み。fail-closed の形は保つ |
| **DC-10′** | $\varepsilon_B\mapsto-\varepsilon_B$ で再走 | **SELECT が入替わる** | 実装が $a$ に効いているかの検査。**数学の検査ではない** |
| **DC-11′** | $\bar\zeta_9\mapsto\bar\zeta_9^{u}$ を**両側同時**($u$ 任意) | **SELECT 不変**(CONT-1) | 変われば field 5 違反 |
| **DC-11″(修理)** | $\bar\zeta_9$ を**片側だけ** $\bar\zeta_9^u$ に | **$u\in\{2,5,8\}$ で SELECT が変わる。$u\in\{4,7\}$ では変わらないのが正しい**($u^{-1}\equiv1\bmod3$) | v1 は全 $u$ で「変わる」を期待し $u\in\{4,7\}$ で偽アラームだった(E-7) |
| **DC-12** | $m$ 座標だけで判別 | 必ず判別不能 | — |
| **DC-13** | $\sigma=$ 複素共役 | $a=0$ ⟹ 108 交わり | ⚠ **符号を通さない**(BR-3 の恒等) |
| ~~DC-14~~ | ~~3 素数一致~~ | **降格 = 整合性確認**(検出力なし) | E-8 |
| **DC-14′(新)** | **$\chi\not\equiv\pm1$ の素数 1 個で全パイプライン**([G-C9] と同体) | ヒット 1 個・非単項式・$L$-shift で動く | v1 の DC-16/DC-18 を吸収 |
| **DC-15** | 別 member 対照(passport member #1,#3–#6) | 二重 pin に解が無い、または census と不整合 | 便1 cert の `gate_G1f` が既に member 2 の一意性を示す |
| **DC-16′(修理)** | $L\mapsto L\circ\mathrm{SH}^b$ | **$\chi\equiv1$ 層では変化なしが正しい**(K-16 = 定理)。**$\chi\not\equiv1$ 層で 6〜8/8 変化**すること | v1 の期待「census 所属が落ちる」は $\chi\equiv1$ の 3 素数で 100% 偽アラーム(E-6) |
| **DC-17** | 偽 $c_0$ 対照(**別の立方類**の有理数に置換) | $a\bmod3$ が変わり SELECT が変わるか UNDECIDABLE になる | 立方類が同じ値に置換しても何も起きない(v1 の「無作為な有理数」では 1/3 の確率で no-op) |
| **DC-19(新・A/B 軸)** | **読み A で全パイプラインを再走** | **$e_0\ne0$ で census ヒット 0** ⟹ 停止 | T-1 が実装に効いていることの検査。⚠ **根拠ではない・確認である** |
| **DC-20(新・$u_0$ 罠)** | $c_0$ を $u_0$ に差替 | **SELECT が反転する** | §4.4。反転しなければ Kummer 対象が実装に効いていない |
| **★ DC-21(新・DIR 軸・裁定 1812 C2)** | **$\chi\not\equiv\pm1$ の層で dir2($m(\sigma\gamma)=\rho\,m(\gamma)\rho^{-1}$)を実走** | **census ヒットが 9/9 セルで 0**(dir1 は 9/9 セルで 1)⟹ dir2 は排除。**$\chi\equiv\pm1$ の層では両方 9/9 = 空虚なので、必ず $m\in\{2,3,5,6,11,12,14,15\}$ のいずれかで走らせる** | **v1.1 には DIR を試す器械が 1 つも無かった** — [CONN-CONV] と同型の穴。機械 K-21 で 8 層すべて確認済。**[G-C9] の合格条件 (d) に組込み**。落ちたら T-4 が偽 ⟹ **W-C7** |
| ~~[G-C5]~~ | ~~census 所属~~ | **削除**(恒真・E-5) | 完全直積ゆえ絶対に落ちない |

### 5.5 ★ $e_0$ の根選択の well-defined 化(v1.1 新設・裁定 1810 R3 / v1.2 で C7 を格上げ)

$\zeta_9^{e_0(\sigma)}:=\sigma(c_0^{1/9})/c_0^{1/9}$ は一般には $c_0^{1/9}$ の選択に依存する: 別の根 $\zeta_9^jc_0^{1/9}$ を取ると $e_0\mapsto e_0+(\chi-1)j$。

> **手続き(凍結)**
> 1. **測定素数($p\equiv1\pmod9$、$\chi\equiv1\pmod9$)では根依存性が消える**($(\chi-1)j\equiv0$)。しかも系 BR-2 は $c_0^{(p-1)/9}\in\mu_9(\mathbb F_p)$ を直接与えるので、**9 乗根を一度も取らずに** $e_0=\log_{\bar\zeta_9}(c_0^{(p-1)/9}\bmod p)$ が定まる。⟹ **固定すべきは $\bar\zeta_9$ ただ 1 つ**(= $\mathbb Q(\zeta_9)$ の $p$ 上の素点 $\mathfrak p$ の選択・6 通り・CONT-1 で無害)。
> 2. **系 BR-3(複素共役)で使う「実の 9 乗根」の pin** は、$c_0\in\mathbb Q^\times$ と $9$ が奇であることから**一意**($c_0<0$ なら負の実根)。これは archimedean 側の pin であり、(1) の $p$-進側 pin とは**独立に**置いてよい — 両者を結ぶ埋め込み $\overline{\mathbb Q}\hookrightarrow\overline{\mathbb Q}_p$ の選択は $\chi\equiv1$ の下では $e_0$ に効かない。
> 3. **$\chi\not\equiv1$ の対照走行([G-C9]/DC-14′/DC-21)では効く**。この場合は $L=\mathbb Q(\zeta_9,c_0^{1/9})$(次数 $\le54$)の素点 $\mathfrak P\mid p$ を明示的に固定する — 実装上は「$\bar\zeta_9\in\mathbb F_{p^d}$ を 1 つ固定し、$T^9-c_0$ の根 $\gamma\in\overline{\mathbb F}_p$ を 1 つ固定して $\bar\zeta_9^{e_0}:=\gamma^{p-1}$ と読む」。
>    **★ 裁定 1812 C7: これを [G-C9] の合格条件 (e) に格上げした。** cert に必須欄 **`root_prime_P`** を置き、次の 3 つを書く: (i) $\gamma$ の $\mathbb F_p$ 上の最小多項式、(ii) $\bar\zeta_9\in\mathbb F_{p^d}$ の最小多項式と値、(iii) 読み取り式 $\bar\zeta_9^{\,e_0}=\gamma^{p-1}$。**この 3 つが揃わない [G-C9] 実行は不合格とする**(根の取替で $e_0\mapsto e_0+(\chi-1)j$ が動くため、書かなければ対照の再現性が無い)。

---

## §6′ S4 — 便割りと撤退条件(**再編**)

| 便 | 内容 | 出口(1 行) |
|---|---|---|
| **便1**(較正・規約) | ① §3.2 の規約凍結 receipt + [G-C0]・② **§3.8 の考古学の機械化**(逐語引用と**worker の行番号**を cert に埋め、K-9〜K-13 と **K-19〜K-23** を再現)・③ **[G-C2] = 数値解析接続で $Y_{\rm geom}$ を再現**(唯一の真較正・T-2 の 2 段を検査)・④ [G-C3](i) $c_0$ の厳密局所展開・⑤ [G-C4] 補題 SYM・⑥ [G-C5′] $\varkappa$ 表照合・⑦ [G-C8]・⑧ **[G-C9](a)–(e) = DC-14′ + DC-21 + `root_prime_P`(T-4 の唯一の実走)**・⑨ CC-9/CC-10 の erratum 具申 | **(i) $Y_{\rm geom}$ が再現された(T-2)、かつ (ii) DC-21 で dir2 が census ヒット 0 を返した(T-4)、または返さないことを報告している** |
| **便2**(測定) | ① **[G-C7]=[CONN-DIH]**($\varepsilon_D$ 決定)・② [P-CONN-A/B]・③ §3.6′ の C1–C13 を $p=19,37,73$ で走行・④ DC-9〜DC-20 一式・⑤ cert | **SELECT の宣言、または UNDECIDABLE / 両答併記。破壊対照が判別力を示している** |
| **便3(予備)** | $[c_0]$ の 9 乗剰余完全形($\gamma_3$)+ 便1/便2 で落ちた項目の追い込み + 原論文 2401.06870 §3 の逐語照合(T-3) | 司令塔裁定で発動 |

**便予算 = 2(+予備 1)。**

### 撤退条件(**v1.1 で W-C6・v1.2 で W-C7 を新設**)

> ⚠ **v1 の撤退欠陥の閉鎖(裁定 1810 ④)**: v1 では「実際に起きる事象 = 2 読みが同時ヒット」がどの W-C にも該当しなかった。v1.1 は [CONN-CONV] を廃止したのでこの事象は発生しない。**代わりに、$\varepsilon_B$ の決定が覆る唯一の経路(第 2 前哨の判読)に W-C6 を割り当てた。**

- **W-C1(便1・[G-C2])**: 数値解析接続が $Y_{\rm geom}$ を返さない ⟹ **停止して上申**。意味: T-2($\bar X=m(\gamma_0)$)が偽、または U-7 が偽。**一級の負結果**。
- **W-C2(便1・[G-C3])**: $c_0\in(\mathbb Q^\times)^3$ と判明 ⟹ 全素数で $a\equiv0$ ⟹ Frobenius 経由の測定は構造的に不可能。⟹ 停止。§3.5 が正しければ発火しない。
- **W-C3(便1・[G-C4])**: 補題 SYM が破れる ⟹ 停止して上申。
- **W-C4(便2・[G-C7])**: $\varepsilon_D$ が閉じない ⟹ **SELECT を宣言せず両答併記**(「$\varepsilon_D=+1$ なら NN-12、$-1$ なら NN-09」)で完結。
- **W-C5(便2・DC-10′/DC-11″/DC-19/DC-20)**: 破壊対照が判別力を示さない ⟹ 実装が入力に効いていない ⟹ 停止。
- **★ W-C7(新設・裁定 1812 C2)**: **便1 の DC-21 で dir2 が census ヒット 0 を返さない**(= DIR の pin が実データで効いていない)⟹ **T-4 が偽または実装が DIR に効いていない** ⟹ **停止して上申**。$\varepsilon_B$ を未決に戻し W-C6 の形で完結する。**DC-21 を走らせずに $\varepsilon_B=+1$ を cert に書くことを禁止する。**
- **★ W-C6(裁定 1810 R3・裁定 1812 で不発火が確定)**: **第 2 前哨(falsifier の非当事者判読)が §3.8 の一次読解を「判定不能」または「別対象」と裁定した場合** ⟹ **$\varepsilon_B$ を未決に戻し、$\varepsilon_B$ と $\varepsilon_D$ の 2 ビットに条件つきの両答で完結する**。**裁定 1812 = CONFIRMED により本条は不発火**。ただし W-C7 が発火した場合の受け皿として残す:
  $$\mathrm{SELECT}=\begin{cases}\textbf{NN-12}&\varepsilon_B=\varepsilon_D\\ \textbf{NN-09}&\varepsilon_B\ne\varepsilon_D\end{cases}$$
  **推測で埋めない。**残り 2 ビットの所在を名指しで記録することが成果である。

### venue

すべてローカルで数分以内(整数演算・$S_9$ 走査 $362880$ が最大)。**例外は [G-C2](数値解析接続・高精度 Puiseux)**: 便1 の本体になったので、**着手時に見積りを取り 10 分超が見込まれた時点で venue 比較を上申**(裁定 1808・memory `fastest-path-execution`)。背景実行は 10–12 分で無警告 kill。

---

## §7 S5 — 規律

1. **値の手写し禁止**。cert の全数値は機械生成。本 spec §2 の数値はパスと sha16 併記の出力からの転記。
2. **cert 書式** `connect-benN/v1`(`FINAL_VERDICT` / `part_*` / `not_reached` / `generated_by` / `grade`)。`not_reached` を必ず書く。**加えて次の 6 欄を必記**:
   - `kummer_object` = `"c0 = (phi/s^9)(P_0)"`($u_0$ フレームとの区別・§4.4)
   - `word_convention` = `"W-1: paper AB = GAP B*A (anti-hom)"`(T-1・§3.8.1)
   - **`equivariance_dir` = `"dir1: m(sigma g) = rho^-1 m(g) rho ; rho: P -> sigma P"`(T-4・§3.3′)** ← v1.2 で新設
   - `branch_assignment` = `"Xbar=m(g_0), Ybar=m(g_1), z_census=(Ybar*Xbar)^-1=m(g_inf)"`(T-2・**CC-9 の supersede を参照**)
   - **`word_order` = `"gap_left_to_right"`(CC-10)** ← v1.2 で新設
   - **`root_prime_P`(χ≢1 の対照走行のみ・§5.5 手順 3 の 3 項目)** ← v1.2 で新設(C7)
3. **8GB RAM**。GAP は `gap.ps1`(`-o 2g`)経由。
4. **単発実行は数分以内**。10 分超が見込まれたら venue 比較を上申。
5. **停止の誠実さ**。撤退条件に触れたら自分で発動を申告。
6. **格の語法**: 「検証(verified)」は Lean に予約。本 campaign が出せるのは `candidate` と `cross-checked` のみ。
7. **事前登録の不変**: §1.2 の判定則・§2 の凍結値($L$・$\rho_{\rm mir}$・$Y_{\rm geom}$)・§3.4′ の $(\bigstar)$・§4 の未決ビットの所在・§5.3′ の予言・§6′ の W-C1〜C6 は**計算開始前に凍結済**。変えるときは訂正表を作る。
8. **推測で $\varepsilon_D$ を埋めない**(裁定 1730 継承)。$\varepsilon_B$ も第 2 前哨が覆せば W-C6 へ戻す。
9. **census 内導出の禁止(札 1 §2.3)を §1.3′ の形で運用**。向きを census に決めさせない。

### 【文献要請】(2 件)

- **要請 1(v1 から継続)**: 接基点 $\vec{01}$ における dessin ファイバーへの $G_{\mathbb Q}$ 作用と Drinfeld の $f(\sigma)$(または Ihara の $f_\sigma$)を結ぶ**明示公式**(共役の向き・$f$ か $f^{-1}$ か・生成元の順序を含む)。補題 BR に逐語根拠を与える、または T-3 を閉じる。候補: Ihara の Galois 表現の明示計算、Schneps–Lochak の dessins への作用、Nakamura の tangential base point 規約表。
  ⚠ **在庫検査済**: `papers/` の 2401.06870・2405.11725・kmsv-1311.2081・mssv-1805.07751・nugent-voight-1510.04637 には該当なし(表題・節構成の範囲)。**Ihara ICM 1990 §2.3 が在庫にあれば要請**。
- **要請 2(新)**: **2401.06870 §3 の $T_{m,f}$ の定義式の原文**(画像 1 枚で足りる)。定義ノート §3 は「画像照合済」の印つきで $\sigma_2\mapsto f^{-1}\sigma_2^{2m+1}f$ と記録しているが、**私は原文を見ていない**。T-3 を閉じるのに必要な最小材料。**在庫内**(`papers/txt/2401.06870`)であり、司令塔の許可があれば便3 で自分で照合できる。

---

## §8 UNKNOWN・未決点(一級・申告)

| # | 項目 | 状態 | 決まる時期 |
|---|---|---|---|
| ~~UC-1~~ | $\varepsilon_B$ | **決着 $=+1$**(T-1 ∧ T-4 ∧ T-2 ∧ T-3)。**第 2 前哨 = CONFIRMED(裁定 1812)・W-C6 不発火** | — |
| **UC-2** | ★ **$\varepsilon_D$**(二面体側 $r$ 選択) | **UNKNOWN(唯一の測定未決ビット)** | 便2 [G-C7] |
| **★ UC-9(新・C2)** | **T-4(DIR)の pin は測定層で空虚**。dir1 の採択は $\chi\not\equiv\pm1$ 層からの外挿(規約としての持ち込み)である | 論理としては閉じているが、**実データで一度も試されていない** | **便1 の DC-21**([G-C9](d))。落ちたら W-C7 |
| **UC-3″**(旧 UC-3′) | **T-2 のコード外 2 段**: (i) 鏡映 pin の幾何(複素共役 = $\rho_{\rm mir}$)、(ii) GT 正規化($x=\gamma_0$) | 2 段は機械・逐語で閉じ、**2 段が残る**(v1.1 は「1 段」と過少申告 = C6) | 便1 [G-C2] が 2 段まとめて独立検査 |
| **UC-4** | $[c_0]\in\mathbb Q^\times/(\mathbb Q^\times)^9$ の完全形($\gamma_3$) | mod 3 は確定済ゆえ SELECT には不要 | 便1 [G-C3] / 便3 |
| **UC-5′** | **T-3**: 2401.06870 の $\sigma(y)$ 規約の原文照合 | 正本(定義ノート・画像照合済の印)に依拠。**私は原文未読** | 【文献要請 2】/ 便3 |
| **UC-5** | 補題 BR に対する正典の逐語根拠 | 無ければ「自前 paper-proof」のまま | 【文献要請 1】 |
| ~~UC-6~~ | 便6 cert の $t_0=5$ に $p=19$ が無い件 | **決着(K-18)**: 便6 の $t_0=5$ 分類側の帳簿脱落 1 個。$t_0=1/5$ の列は 19 を含み、両列は 19 を除けば逐語一致。3 実装が $[7,1,1]$ で一致。**結論に無影響** | — |
| **UC-7** | 二面体ブロックの明示 Belyi 写像を工房が書き下せるか | 未実行 | 便2 [G-C7] の前提。落ちたら W-C4 |
| **UC-8** | Lean ゼロ(campaign 全体が candidate / cross-checked 止まり) | 射程外 | — |

---

## §9 生成器と sha16(機械出力)

```
-- v1.2 の計算 ----------------------------------------------------------------
scratchpad/connect_arch_v12.py                             7925  00f941e73515e14e   D1-D6(DIR pin / DC-21 / CONT-2 / 語順 / PU-F3)
scratchpad/connect_arch_v12_out.txt                        5697  6cfb2b9cff8a095d   出力
scratchpad/connect_ap_test_v12.g                            644  4843627018e031a2   AbstractProd の GAP 実行時証人(非退化)
scratchpad/connect_ap_test_v12_out.txt                      299  b662e1f4a1762e0c   出力
-- v1.1 の計算 ----------------------------------------------------------------
scratchpad/connect_arch_v11.py                            10765  61d9d04681089f35   M1-M6(考古学の機械検証)
scratchpad/connect_arch_v11_out.txt                        8897  ebd8b12e8e8ba914   出力
scratchpad/connect_arch_v11b.py                            4230  fc012055465766aa   C1-C4(CONT-3・対照修理)
scratchpad/connect_arch_v11b_out.txt                       2642  ecd76ed134430f58   出力
-- v1 の計算(引き続き有効)---------------------------------------------------
scratchpad/connect_s0_struct_v1.py                         9310  0b0ab9889ab7d7a5
scratchpad/connect_s0_struct_v1_out.txt                    3646  232610a7ff743f78
-- 考古学の逐語対象(read-only)-----------------------------------------------
docs/week1-定義ノート.md                                     ---  (正本・規約 W-1/W-4)
search/d972_dovetail_worker_v1.g                          67236  f9ad3f8f71dc5af3  ★真の producer。L286-292,316-318,351-357,
                                                                                    375-377,442-447,473-478,479-491,1502(selftest 境界)
search/week3-battery-common.g                             35094  aadf1afa5e1a171d   AbstractProd L46-54 / MakeDn L22-25
search/week3-psl-common.g                                 22184  e48e50d555629834   MatToPermGF8 L206-217 / PU-F3 L289,292
search/d972_dovetail_core_v2.g                            10592  1c3348003805df87   worker の複製(v1.1 はこちらを引用していた)
search/d972_b4_word_key_artifact_v1.g                      4462  1eac38915e1a2915   L18-19(worker prefix の Read)/ L68-70
scratchpad/pilot2_ben1_g1.g                                9614  f779299dda264a13   L7-8,29-30,87-89,101-102
-- 入力 cert(read-only)-------------------------------------------------------
search/certs/d972_b4_word_key_artifact_v1_20260816.json  176474  564a921be8114bde   972 行
search/certs/d972_idx3_arithmetic_receipt_v2_20260823.json 249817 1fca084f396605a8  12 roster
search/certs/pilot2_ben1_hyperbolic_v1_20260829.json      24350  0d6d590d5dda602f   census (Xbar,Ybar,Zbar)+DB 三つ組
search/certs/pilot2_ben5_L7_v1_20260829.json              62871  a54d2f07fd4c8da3   phi, B, k, P_0, div
search/certs/pilot2_ben6_final_v1_20260829.json           74964  d39deaabdc9f8ebf   CONN-1/2, ファイバー模型
-- 前哨成果物(read-only)-----------------------------------------------------
scratchpad/fal_c1_{census,conv,arith,p19,sym,sym2,cont3}.py + *_out.txt            第 1 前哨(裁定 1810)
scratchpad/fal_c2_arch_out.txt                             9204  c48f0908d6f0260c   第 2 前哨(裁定 1812)M0-M8
scratchpad/fal_c2_bits_out.txt                             3663  f717596c26cf229b   B1-B4(4 通り × DIR)
scratchpad/fal_c2_bits2_out.txt                            1942  f9e822127a1fd7a5   B5-B7(12 層全表 + SELECT 影響)
scratchpad/fal_c2_cont_out.txt                             2263  fe183b8ddf7e33bb   C1-C4(CONT-2 / p=19 / 根選択)
scratchpad/fal_c2_word_out.txt                              615  2722f8b4ee603131   F5(語順 972/972)
scratchpad/fal_c2_ap_test.g                                 687  2331b8d94c070eb2   ⚠ 後半が退化(§3.8.1 の非退化版で置換)
-- 先行文書 -------------------------------------------------------------------
scratchpad/pilot2_spec_v1.md                             101678  1ff1b9713d2d9207
scratchpad/fuda1_select_closure_v1.md                     43100  2751be2d0fdaa070
scratchpad/joint_marked_frobenius_design_v1.md            25178  5a2ef97868f4e315
scratchpad/connect_spec_v1.md (v1・改版前)                 49372  493832665e1bdb1d
scratchpad/connect_spec_v1.md (v1.1・改版前)               73461  50444649707aec9e
```
実行環境: Python 3.13(整数演算のみ・sympy 不使用)+ GAP 4.16.0(`gap.ps1` 経由・§3.8.1 の実行時証人のみ)。
**⚠ v1.2 で引用した機械事実は falsifier のコードを import せず、自前実装で全て独立再現している。**

---

## §10 訂正した過去の主張(同ターン規律 (R-1))

| # | 出所 | 旧 | 新 |
|---|---|---|---|
| **CC-1** | PILOT-2 spec §6.5.3 段 A/B/C | 有理基点 $t_0$ のファイバー多項式 → 解析接続 → 代数的認識 | **接基点 $\vec{01}$ を使えばこの層は Galois 測定に不要**。⚠ v1.1 追記: **モノドロミー測定には有理基点で十分**(位相量)。§3.7/[G-C2] |
| **CC-2** | PILOT-2 spec §6.5.3 段 C | $L$ の決定に解析接続が必要 | 鏡映 pin で解析接続なしに一意。⚠ v1.1 追記: **$\chi\equiv1$ では $L$ の shift 部分は $\rho$ に効かない**(K-16)ので pin (ii) は測定に不要 |
| **CC-3′**(出所修正) | **joint design §3.4 J3**(`k := (1/2)*c*e_p mod 9`。§3.2 の表も同式を掲げる。v1 は「§3.2」とだけ書いた) | 正規化定数 $c$ が必要 | **$c$ ではなく二面体ブロックへの補題 BR の適用**で幾何的に定義。残るのは $c$ ではなく向き 1 ビット $\varepsilon_D$。**⚠ 明記すべき帰結(v1 で欠落)**: この差替は **$k\bmod3$ を符号反転させうる** — J3 の $c$ を「+1」に固定した過去の暫定走行と、幾何的定義の $k$ は $\bmod 3$ で符号が逆になる可能性がある。**過去の $c=+1$ 走行値をそのまま SELECT に流用してはならない** |
| **CC-4′**(完全化) | 札 1 §2.1 フィールド 2「$k$ 正規化: **向き情報なし**」 | v1 は「半分訂正」とした | **全面的に誤り**。joint **§7.4** は「$\mathcal K_3$ 側の $r$ 選択 = SELECT の最終ビット」と名指ししており、同一 corpus 内で**正面から矛盾**する。**フィールド 2 は向き情報 $\varepsilon_D$ を持つ**。フィールド 1($\zeta_9$ 規約)についての v1 の訂正(「両側同時なら不変・片側なら効く」)は維持し、**片側の効き方は $u\bmod3$ で場合分けされる**(DC-11″・E-7)を追記 |
| **CC-5** | 札 1 §1.5「$\Psi'$ は roster からの当てはめ・向き情報ゼロ」 | candidate 止め | $\Psi'(\bar X^a\bar Y^{-a})=a\bmod3$ という閉じた式として同定。⚠ v1.1 追記: **$\Psi'$ 自体は roster 入力**であり「roster 非依存」ではない(§1.3′・E-9) |
| **CC-6(新)** | **札 1 §1.4 PG-1 の死亡宣告**「required field『PSL 側 Frobenius コセット』は census 側に担い手を持たない ⟹ **(i) joint marked Frobenius row と (ii) P5′ 比較写像は同時に死ぬ**」 | (i) も (ii) も死 | **経路 (i) は復活する。** PG-1 が正しく殺したのは「$\pi$ を $P\Gamma L/PSL$ **コセット**として読む」経路であり、**$\pi$ を $\sigma$ 作用の共役子として読む経路(本 spec の $(\bigstar)$)は別物**である。$P\Gamma L$ は窓の外という PG-1 の観測は**そのまま真**で、本設計はそれを一切使わない。⟹ **札 1 §3「死んだ経路の registry」に「経路 (i) は 2026-08-30 に別機構で復活・PG-1 の判定は $P\Gamma L$ コセット読みについてのみ有効」と追記されたい**(伝播は司令塔が裁定後に実行)。P5′ 比較写像(経路 (ii))は**死んだまま** |
| **CC-7(新)** | v1 §3.4 の用語「$\pi=F^{-1}$(読み B)」 | $\pi$ は $\phi_9(f)$ の**逆** | **不正確**。$\pi$ は具体置換 $f$ の第 2 ブロック**そのもの**(反転なし・A-3)。$F=\pi^{-1}$ になるのは、$F$ を「paper 語の**準同型**評価」と定義したから。規約 W-1 の下では評価は**反準同型**であり、v1 の $F$ は工房の規約に存在しない量だった。⟹ **$F$ を廃し $(\bigstar)$ を直接使う** |
| **CC-8(新)** | v1 §3.2 `census_anchor := "Xbar = m(x), Ybar = m(y), Zbar = m(z)"` | 便1 の $\bar Z$ が census の $z$ | **誤り**。census の $z$ は $(\bar Y\bar X)^{-1}=(6,9,5,3,1,8,2,7,4)$、便1 の $\bar Z=(\bar X\bar Y)^{-1}=(6,4,5,9,7,3,8,2,1)$。**別物**(K-10)。$\bar Z$ を「census の $z$」として使った箇所は本 spec には無いが、**下流が誤用しうるので凍結表を訂正**(§3.2) |
| **★ CC-9(新・裁定 1812 C3)** | **`search/certs/pilot2_ben1_hyperbolic_v1_20260829.json`** の `conventions.reading_used`(「workshop order $(x,y,z)=(\lambda_3,\lambda_2,\lambda_1)$」)および `target.workshop_xyz`(= $(\lambda_3,\lambda_2,\lambda_1)$) | **$\bar X\leftrightarrow\lambda_3=\sigma_\infty$、$\bar Y\leftrightarrow\lambda_2=\sigma_1$** | **本 spec の T-2 は $\bar X\leftrightarrow\lambda_1=\sigma_0$、$\bar Y\leftrightarrow\lambda_2=\sigma_1$、$z_{\rm census}\leftrightarrow\lambda_3=\sigma_\infty$。両者は反転しており、便1 cert の宣言を本 spec が supersede する。**<br>根拠: (i) census 自身の relator は $z=(\bar Y\bar X)^{-1}$(worker L443)であって便1 の $\bar Z=(\bar X\bar Y)^{-1}$ ではない(K-10/K-12);(ii) **旧割当($m(\gamma_0)=\bar Z_{\rm ben1}$)では鏡映二重 pin の解が 0 個**、新割当($m(\gamma_0)=\bar X$)では 1 個(K-13);(iii) 読み A/B の結合テストで新割当のみが整合(§3.8.1 末尾)。<br>⚠ **便1 cert の群論的内容(member #2 の同定・共役子の一意性・位数 504・$C_{S_9}=1$)は無傷**。supersede するのは**ラベルの割当宣言だけ**。<br>**⟹ 便1 発進前に、cert に erratum 欄(または本 spec への参照)を追加されたい**(伝播は司令塔)。記録しないと便1 が旧割当を再輸入し、$a$ の符号が静かに反転する |
| **★ CC-10(新・裁定 1812 C8)** | `search/certs/d972_b4_word_key_artifact_v1_20260816.json` の各行 `[m, key, word]` の **`word` 欄** | 語順の宣言なし | **`word` は GAP 順**($\pi=g_1*g_2*\cdots*g_n$ の評価で **972/972** 一致、逆順は 108/972 = K-22)。producer 側も `PreImagesRepresentative` が返す GAP 準同型の語であり整合。<br>⚠ **規約 W-3(「証明書スキーマの `f_word` は paper 語の順序で並べる」)とは別の欄・別の規約**である。混同すると補題 W1 型($\iota$+逆元)の誤りが入る。<br>**⟹ 本 spec の cert は `word_order:"gap_left_to_right"` を必記**(§7 規律 2)。**d972 artifact cert 側にも同欄の追記を推奨**(伝播は司令塔) |

---

## §11 第 2 前哨の判読結果と、v1.2 が残した検査点

### 11.1 第 2 前哨(裁定 1812)の処理結果 — **6 点すべてに回答が付いた**

v1.1 §11 で判読者に名指しした 6 点の帰結:

| v1.1 の設問 | 第 2 前哨の判読 | v1.2 の反映 |
|---|---|---|
| 1. 規約 W-1 の射程を「$\sigma$ 作用の具体形」に及ぼしてよいか | **可**。ただし**及ぼした先が決めるのは A/B だけ**。符号は DIR | §3.8.1「T-1 が決めるのはここまで」+ §3.3′ |
| 2. `AbstractProd([f^-1,s2^u,f])` $=$ `f*s2^u*f^-1` の展開 | **正**。GAP 実行時証人あり | §3.8.1 に非退化な実行時証人を収録 |
| 3. 補題 EQ の導出 | **正**。ただし**それ自体は DIR の非循環 pin ではない**(系 EQ-1 は循環提示だった) | §3.3′(b) で撤回、(c) に非循環 pin を新設 |
| 4. T-2 の「コード外 1 段」 | **誤り。2 段**(鏡映 pin の幾何 + GT 正規化) | §3.8.2 の残余申告・UC-3″ |
| 5. CC-6(PG-1 経路 (i) 復活) | **別物であることは正**(信任) | 変更なし |
| 6. §1.3′ の線引き | **恒久規則に整合**(信任) | 変更なし |

### 11.2 v1.2 が残した検査点(便1 で実データが決める)

1. **UC-9 / DC-21 が最重要**: T-4(DIR)は論理としては閉じているが、**測定層では原理的に検査できず、実データで一度も試されていない**。$\chi\not\equiv\pm1$ の層で dir2 が census ヒット 0 を返すこと([G-C9](d))が、DIR に触れる**唯一の器械**である。**これを走らせずに $\varepsilon_B=+1$ を cert に書いてはならない**(W-C7)。
2. **UC-3″ / [G-C2]**: T-2 のコード外 2 段(鏡映 pin の幾何・GT 正規化)は、数値解析接続による $Y_{\rm geom}$ 再現が**まとめて**検査する。
3. **UC-5′ / T-3**: 2401.06870 §3 の $T_{m,f}$ 定義式の原文照合(【文献要請 2】・在庫内)。**私は原文未読**。
4. **CC-9 の伝播**: 便1 cert の割当宣言($\bar X\leftrightarrow\sigma_\infty$)は本 spec が supersede する。**便1 発進前に erratum を打たないと旧割当が再輸入され、$a$ の符号が静かに反転する**(伝播は司令塔)。
5. **CC-10 の伝播**: d972 artifact cert の `word` 欄の語順宣言(GAP 順)。

---

**完**(CONNECT 事前登録 spec **v1.2**)
