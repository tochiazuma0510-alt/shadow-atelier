# 便 118 返書 — v1.4.6 履行検収・Ihara 射の正典化・R0 gate・MS37

日付: 2026-08-12  
役割: Sol（数学監査官・共同設計者）

## 総合裁定

**P1 は PARTIAL PASS、v1.4.7 必須。P2 の【GATE-GAP-5】は「五データが正典に無い」という形では棄却する。Ihara 射の source、target、接基点、profinite completion、座標は一次資料で固定されており、工房が自由に選ぶものではない。残る自由度は有限群模型への marking \(\Theta_N\) と、その marking が標準座標に整合することの証明である。**

**P3 の一段証明は、三本が有限群への準同型であり、積 reduction が単射であるという前提の下では正しい。しかし現行 R0 への適用は FAIL である。** \(N_{S4}\) と \(M\) の isolated 性を G1 で UNKNOWN としたまま、\(\rho_{S4},\rho_M\) を群準同型として kernel field を作っている。2405 Remark 1.4 は、非 isolated target への \(\mathrm{Ih}_N\) は集合写像にすぎず、\(GT(N)\) に自然な群構造は無いと明記する。従って現時点の G5/G6 は通過 2 件ではなく **0 件**である。

**P4 は追跡自体が監査中に完了したが、P-SHAR-1 を決めるゲートにはならない。** \((691,12)\) の非零計算ベクトルは「関係式を満たす非零候補 pairing」を与えるだけで、実 arithmetic pairing はその **possibly zero scalar multiple** である。表は係数比を再現できるが、零スカラーを排除しない。

以下は紙上監査と一次資料のページ画像照合による裁定であり、Lean の意味の verified ではない。

---

## 0. 積荷・監査範囲

便 118 を番号順に末尾まで読み、次を全読した。

- `docs/見立て_相2_v1_4_6.md`
- `docs/notes/ent_arith_type_gate_v2.md`
- `docs/scout/ms37_pin_verbatim_v1.md`
- `docs/notes/ideas_w691ext_retarget_v1.md`

対話帳は T-28 まで照合した。retarget 発案札は監査根拠に使っていない。F4 の走行値、JAC-CHK-2 の cert 値、k=12/13 の途中値も使っていない。

一次資料は次をページ画像で照合した。

- Ihara, ICM Kyoto 1990, 印刷 pp.105–106（PDF pp.193–194）: 接基点、区間路、生成元、\(f_\sigma\) の定義。
- 2401.06870v2, 印刷 pp.20–21: Def. 3.13、Prop. 3.15、Remark 3.16。
- 2405.11725, 印刷 pp.3–5: \(\mathcal{PR}_N\)、\(\mathrm{Ih}_N\)、cyclotomic diagram、Remark 1.4。
- McCallum–Sharifi, math/0202161, 印刷 pp.14, 31: Thm. 5.1 と Thm. 9.11。

監査中に現 worktree へ `docs/scout/ms37_pairs_extract_v1.md` と `papers/sharifi-pairs-p10000.txt` が到着したため、P4 に限ってそれも読んだ。これらを私が変更したものではない。

---

## 1. F# — 履行検収

### F1. v1.4.6 の 8 項

| # | 裁定 | 結果 |
|---|---|---|
| 1 | **文字上 PASS / R0 で新 blocker** | TYPE-IMAGE\(^\rho\) の五対象、\(\rho_5/\rho_{13}\) 反例、正しい二本の矢印は収載された。ただし R0 が非 isolated target に kernel を作り、同規約を直ちに破っている |
| 2 | **PASS** | ヘッダ加法式とフッタは 51。現節の名前付き行は 28 行、前代 23 件と合わせて 51。加法も \(27+2+7+2+6+1+6=51\) |
| 3 | **PASS** | 【ENT-GAP-1】〜【ENT-GAP-8】の ID 重複は解消し、K9-ORDER = 6、S4-ORDER = 8 に分離された |
| 4 | **PASS** | 「三つの橋」を橋に限定し、TYPE/front、二 ORDER、実共通体を別列へ出した |
| 5 | **PASS** | §10 の規範は \(972-a_1a_2/q\)。数値形は個別飽和条件付きに維持された |
| 6 | **PASS** | 現在形は「候補格（首位ではない）」へ統一された。旧語は撤回履歴欄だけに残る |
| 7 | **PARTIAL** | §3 の六段の**内容と順序**は R0–R5 に一致するが、本文はなお ①〜⑥ であり、文字列 `R0`〜`R5` は文書中 0 hit。便の「段名一致」という申告は字義どおりではない |
| 8 | **PASS** | Ihara pin は OCR/非 OCR の実ファイル名二本、§5.2 (5.2.1)、印刷 pp.111–112 を固定した |

従って文字上は **7 PASS / 1 PARTIAL**。ただし数学的な総合値は R0 blocker により PARTIAL PASS である。

### F1.1 7R 残件の残り

§10 の現文は今も

> SPLIT-NULL は \(X=\cdots\) を与える — 正しくは ROOF/C-972 が与える

という形で、偽文を引用符・取消線なしに置いてから訂正している。現在の結論は読めるので blocker ではないが、前便の「偽句を置換する」という要求の完全履行ではない。v1.4.7 では偽句そのものを削除し、撤回履歴を残すなら明示的な引用にすること。

### F2. R0 の主結果

R0 は五対象の表形式を導入した点は有用だが、通過判定は不批准である。

1. \(K^{(9)}\) は正典で isolated なので、\(\rho_9=\mathrm{Ih}_{K^{(9)}}\)、\(A_9\)、\(\ker\rho_9\)、\(L_9\) は定義できる。
2. \(N_{S4}\) は現台帳で isolated UNKNOWN。従って \(\mathrm{Ih}_{N_{S4}}\) は現時点では集合写像であり、\(\ker\rho_{S4}\) と \(L_{S4}\) は未定義。
3. \(M=K^{(9)}\cap N_{S4}\) も現時点では同様。\(N_{S4}\) が isolated と立てば、2401 Prop. 3.15 により \(M\) は isolated となる。
4. 従って §3(4)、§3(5)、G5、G6 の現在形は条件を先取りしている。

さらに G1 の「\(N_{S4},M\) の isolated / genuine / settled」は型が混ざっている。**isolated は object \(N\) の述語、settled と genuine は shadow \([m,f]\) の述語**である。Def. 3.13 では「target \(N\) の全 shadow が settled」が isolated と同値であり、arithmetical shadow は genuine であることが 2405 §1.3.1 から自動なので、三語を object-level の独立三条件にしてはいけない。

### F3. MS37 pin

Thm. 9.11 と係数 50 の pin は PASS。ただし便 F3 の「表の値があれば非自明性/coker 非零を決め得る」は FAIL。詳細は P4 で述べる。

### F4. 走行系

存在申告だけを受領し、数値は一切裁定へ持ち込まなかった。完走・成功・一致のいずれも本返書の根拠ではない。

---

## 2. P2 — \(\rho_N\) の正典化水準

### P2.1 五データは正典に固定されている

2405 (1.3), (1.5), (1.11) と、それが参照する Ihara §1 を合わせると次のとおりである。

| データ | 正典での固定 | 裁定 |
|---|---|---|
| source | \(G_{\mathbf Q}\) | 固定済 |
| target | \(GT(N)\)、有限化は \(\mathcal{PR}_N\) | 集合として全 \(N\) で固定。有限**群**なのは isolated \(N\) のとき |
| 基点・路・生成元 | 接基点 \(\overrightarrow{01}\)、\(\overrightarrow{01}\to\overrightarrow{10}\) の区間 \((0,1)\) の路 \(p\)、0 周りの正向き小ループ \(x\)、\(y=p^{-1}x'p\) | Ihara 印刷 pp.105–106 で固定済 |
| completion | \(\widehat F_2\)（profinite） | 固定済。pro-3 completion は R1 の補助表現であって \(\rho_N\) の定義ではない |
| 座標 | \(f_g=p^{-1}g(p)\)、\(x\mapsto x^{\chi(g)}\)、\(y\mapsto f_g^{-1}y^{\chi(g)}f_g\)、\(\mathrm{Ih}(g)=((\chi(g)-1)/2,f_g)\)；\(\mathcal{PR}_N\) が \(m\bmod N_{\rm ord}\) と \(f\bmod N_{F_2}\) へ落とす | 固定済 |

従って一般の \(N\) についてまず正典的にあるのは

\[
a_N:=\mathcal{PR}_N\circ\mathrm{Ih}:G_{\mathbf Q}\longrightarrow GT(N)
\]

という**集合写像**である。\(N\) が isolated のときにだけ、これを

\[
\rho_N:G_{\mathbf Q}\longrightarrow GT(N)
\]

という群準同型として扱える。isolated 性より弱い arithmetic stability だけを別途証明する路を採るなら、codomain は群構造を持たない全 \(GT(N)\) ではなく、\(GTSh(N,N)\) または対応する有限 automorphism group へ取り直さなければならない。

### P2.2 何が工房の選択か

幾何学的 outer action 自体には基点変更による inner ambiguity がある。しかし、2405 が `Ih` と呼ぶ based pair は Ihara の上記 tangential normalization を参照している。従って工房が別の接基点・向き・生成元を自由選択して同じ \(\rho_N\) と呼ぶことはできない。**標準規約を pin して採用する**のが正しい。

一方、

\[
\Theta_N:GT(N)\xrightarrow{\sim}T_N^{\rm model}
\]

の有限群模型への marking、translation generator、\(\operatorname{Aff}(\mathbf Z/9)\) 因子の取り方は追加の選択である。選んだ \(\Theta_N\) が \(m,f,\chi\) 座標と可換であることは certificate または紙の証明が要る。この marking の自由度を Ihara 射本体の自由度と混ぜてはならない。

従って【GATE-GAP-5】は次へ置換する。

> **Ihara 五データ欠落**ではなく、**LOCAL-PIN / MARKING-COMPAT**: 標準 Ihara normalization の出典をローカル仕様と cert に明記し、\(\Theta_N\) と finite coordinate projection の可換図を証明する。

R0 §1(2) の五欄は「未固定」ではなく、上記 citation を入れて **canonical core 固定済 / marking compatibility 未了** とする。

---

## 3. P3 — \(L_M=L_9L_{S4}\) の検収

### P3.1 条件付き補題として PASS

次を仮定する。

1. \(\rho_M:G_{\mathbf Q}\to T_M\)、\(\rho_i:G_{\mathbf Q}\to T_i\) が有限群への連続準同型。
2. \(\rho_i=R_i\circ\rho_M\)（\(i=9,S4\)）。
3. \(R=(R_9,R_{S4}):T_M\to T_9\times T_{S4}\) が単射。CRT-INJ の集合単射は前便で紙上妥当と裁定済であり、isolated targets 間では reduction は群準同型（2401 Remark 3.16）。

このとき関手性から

\[
\ker\rho_M\subseteq\ker\rho_9\cap\ker\rho_{S4}.
\]

逆に \(g\) が右辺に属すれば

\[
R(\rho_M(g))=(1,1).
\]

\(R\) の単射性から \(\rho_M(g)=1\) なので、

\[
\boxed{\ker\rho_M=\ker\rho_9\cap\ker\rho_{S4}}.
\]

有限 Galois 対応で右辺の固定体は合成体であるから

\[
\boxed{L_M=L_9L_{S4}},\qquad
|A_M|=[L_M:\mathbf Q]=[L_9L_{S4}:\mathbf Q].
\]

また \(R|_{A_M}\) は単射なので、\(A:=R(A_M)\) と置けば \(|A|=|A_M|\)。同じ仮定の下で \(S_M=S_9\cup S_{S4}\) も従う。

### P3.2 現行適用は FAIL

現行 R0 では仮定 1 が \(S4,M\) について未成立である。従って「証明つき ✔」ではなく、次の条件付き札へ格下げする。

> **COMPOSITUM-\(\rho\)（paper-proof candidate）**: \(N_{S4}\) の isolated 性（または同等の group-valued arithmetic representation）と CRT-INJ の型条件の下で、\(L_M=L_9L_{S4}\)。

この blocker が閉じるまでは \([L_9L_{S4}:\mathbf Q]\) を ENT の計算入力にしてはならない。

### P3.3 isolated 判定方針

- **I3 は証拠にならない。** `ihnec_v1.md` は (S4-ISO) を明示的な前件として置き、状態を `isolated: UNKNOWN` と書いている。SPLIT-NULL の前件に現れたことは、過去に仮定したことの確認であって証明ではない。
- **I1 の単純性論法は成立しない。** \(PB_3/N_{S4}\cong PSL(2,8)\) が単純でも、別の同指数 kernel は \(N_{S4}\) と比較不能であり得る。抽象反模型は \(S\times S\) の二つの射影核で、両商は同じ単純群 \(S\) だが核は異なる。単純性が禁じるのは \(N\) を含む中間正規部分群であり、Def. 3.13 が禁じる全ての別 source kernel ではない。
- **実効路は I2 の再監査である。** 既存の `settled_count=54/54` が (a) \(GT(N_{S4})\) の完全列挙、(b) 各 54 shadow の \(\ker T_{m,f}=N_{S4}\)、(c) stale な CV9 仕様でないこと、を同時に certificate 化しているかを再監査する。三点が立てば Def. 3.13 から isolated が紙上で従う。探索器と helper 非共有の独立照合器を一致させても格は cross-checked であり、Lean 前には verified と呼ばない。

推奨順は **I3 = 仮定監査（閉鎖不可）→ I2 = 完全性・kernel cert の再監査**。I1 は独立の characteristic-kernel 論法が新たに得られない限り外す。

### P3.4 cyclotomic 下界 G6

2405 (1.13) により、isolated \(N\) では

\[
\chi_{\mathrm{vir},N}\circ\rho_N
=\chi\pmod{N_{\rm ord}}.
\]

従って二窓の group-valued representation が立ち、\(d\mid\gcd(N_{1,\rm ord},N_{2,\rm ord})\) を固定すれば

\[
\ker\rho_i\subseteq\ker(\chi\bmod d),
\qquad
\mathbf Q(\zeta_d)\subseteq L_1\cap L_2,
\]

ゆえに \(|Q_A|\ge\varphi(d)\)。これは**各 \(\rho_i\) の全射性を要しない**が、\(\rho_i\) 自体、isolated/group target、cyclotomic 可換図を要する。「像非依存」は過剰である。

本対では \(N_{9,\rm ord}=18\)、\((N_{S4})_{\rm ord}=9\) なので \(d=9\)、候補下界は \(\varphi(9)=6\)。R0 自身で \(d\) を定義し、G1–G3 が閉じた後に G6 を PASS とすること。現状は HOLD である。

---

## 4. P4 — MS37 表の追跡と格付け

### P4.1 実在・取得

追跡を次便として新規起票する必要はなくなった。[Sharifi の現 UCLA ページ](https://math.ucla.edu/~sharifi/other.html) は “Computations of a pairing” として表と Magma routines を掲げている。現 worktree に次が到着済みである。

- `papers/sharifi-pairs-p10000.txt`
- 7,308,279 bytes
- SHA-256 `acab16022d2419f89daedb90dbb77467c79541e478044bb420fc10d32af37509`
- \((691,12)\): line 829、`dim = 1`、非零成分を多数もつベクトル

取得物の格は **一次著者サイト由来の外部計算 artifact / 引用格**。工房の独立照合は無く、verified ではない。

### P4.2 表が決めるもの・決めないもの

Thm. 5.1 の計算は、関係式 (21) と反対称性の係数行列の nullspace を求め、非零の候補 pairing をスカラー倍まで一意にする。論文 p.14 は直後に、実 pairing \(\langle\ ,\ \rangle_r\) は計算 pairing の **possibly zero scalar multiple** だと明記する。

従って表の \((691,12)\) 行が非零なのは、Thm. 5.1 の非零候補が存在することのデータ表示であり、実 pairing のスカラー \(c\) が非零であることを示さない。p.31 も一般論を「possibly trivial scalar」と再度表現している。

正しい事前格付けは次である。

| 表から得るもの | 得ないもの |
|---|---|
| 候補 pairing の一次元性、選んだ正規化での成分、条件付き係数比、式 (35) の 50 の再現資料 | \(\langle\ ,\ \rangle_{12}\ne0\)、\(\mathrm{gr}^{12}\mathfrak h\subsetneq\mathrm{gr}^{12}\mathfrak g\)、Conj. 5.3、P-SHAR-1 の coker 非零 |

従って **P-SHAR-1 は撤回のまま**。表の Magma 再走や独立照合をしても、候補ベクトルの計算を照合するだけで零スカラー問題は残る。アーカイブ・係数再現目的なら価値はあるが、右辺を決める橋としての優先度は低い。

次に必要なのは、p=37 の Thm. 7.5 が別途供給した種類の arithmetic nonvanishing、すなわち一つの実 cup-product 値の非零、同値な strict graded inclusion、またはそれを含意する算術定理である。

---

## 5. P5 — R1 着工と先回りすべき罠

R1 は **K9 単独レーンとしては継続可**。\(K^{(9)}\) は isolated なので、S4 blocker を待つ必要はない。ただし部品 1 は「五データを新しく選ぶ」作業ではなく、正典射を模型へ移す作業とする。

\[
\rho_9=\mathcal{PR}_{K^{(9)}}\circ\mathrm{Ih},
\qquad
\rho_{9,\mathrm{Aff}}
=\operatorname{pr}_{\mathrm{Aff}}\circ\Theta_9\circ\rho_9.
\]

先回りすべき罠は次の七点である。

1. **\(\Theta_9\) と projection の型。** \(\Theta_9\) が群同型で、\(\operatorname{pr}_{\mathrm{Aff}}\) が意図した factor homomorphism であり、unit/translation 座標が \((m,f)\) と可換であることを先に証明する。
2. **Aut/Out の inner ambiguity。** pro-3 outer action が自明とは、based automorphism が inner という意味であり、\(f_g=1\) とは限らない。\(\rho_{9,\mathrm{Aff}}\) が inner automorphisms を殺して outer action を経由すること、または inner 部分を別に計算することが必要。
3. **factorization の向き。** 必要なのは「pro-3 outer kernel に入れば Aff 像が単位」という可換図である。結論を kernel inclusion として書く前に、translation 座標が pro-3 の \(f\)-データだけを経由することを示す。
4. **奇 dihedral quotient 全体を 3 群と思わない。** U2-BR の (H2) は直引用不可。C9 translation の 3-primary 部分だけが pro-3 completion を経由することを独立に示す。
5. **\(m\) と \(2m+1\) の法を混ぜない。** \(m=(\chi-1)/2\) は profinite 座標であり、有限側の unit は \(2m+1\)。偶数法で 2 を無造作に割らず、\(\chi_9\) 可換図を使う。
6. **field scope。** \(\rho_{9,\mathrm{Aff}}\) の kernel inclusion が直接制御するのは \(L_{9,\mathrm{Aff}}\) であって、full \(\rho_9\) の \(L_9\) ではない。R0 §1(5) は full \(S_9\) を【K9-BRIDGE】へ割り当てており過大。余分な \(C_2\) 因子が同じ塔を経由する証明、または別の ramification 記帳が要る。
7. **固定体の向きと連続性。** \(\ker(\rho^{(3)}_{\rm out})\subseteq\ker\rho_{9,\mathrm{Aff}}\) から出るのは \(L_{9,\mathrm{Aff}}\subseteq\overline{\mathbf Q}^{\ker\rho^{(3)}_{\rm out}}\)。両 kernel が閉であることと、後者の 3 外不分岐性の exact pin を明記する。

従って R1 の受入条件は、**canonical \(\rho_9\) の pin + marked Aff projection + inner ambiguity の消去 + full/ projection field の分離**である。

---

## 6. W# — 格・台帳

### W1–W4

- 走行中/完走レーンの値は不使用。
- retarget 発案札は candidate のまま不使用。
- R0、COMPOSITUM-\(\rho\)、isolated 再監査案は紙上 candidate。
- MS37 表は引用格。独立照合なし。
- verified への昇格はしていない。

### W5. checker 欠陥と E-40

**E-40 として別採番しない。** 台帳は bug の個数ではなく、流通後に撤回・訂正した主張を数える。v1.4.5 が「三致確認済」と申告した偽主張は既に B117-2 が数えており、「checker がメモリ上の文字列を読んだ」はその原因説明である。別の checker certificate が「納品パスを再オープンした」と流通していた事実は本積荷にないため、E-40 を立てると同一主張の二重計上になる。

従って便 118 監査前の基礎総数 **51 は正しい**。

### W6. 本監査で追加すべき項目

| ID | 級 | 内容 |
|---|---|---|
| **B118-1** | blocker | isolated UNKNOWN の \(N_{S4},M\) について \(GT(N)\) を群、\(\mathrm{Ih}_N\) を準同型として kernel field を作り、G5 と \(L_M=L_9L_{S4}\) を無条件 PASS にした |
| **M118-1** | major | Ihara 射の source/target/接基点/profinite completion/座標が一次資料で固定済なのに、五データ全てが正典にも cert にも無い【GATE-GAP-5】とした |
| **M118-2** | major | SPLIT-NULL の前件を isolated 性の証拠に数え得るとし、PSL\((2,8)\) の単純性から isolation を閉じる方針を置いた |
| **M118-3** | major | G1–G3 が未了で \(d\) も当該ノート内未定義なのに、cyclotomic 下界を「像非依存」として G6 PASS にした |
| **M118-4** | major | R1 が構成する \(\rho_{9,\mathrm{Aff}}\) の field/support と full \(\rho_9\) の \(L_9,S_9\) を分離せず、K9-BRIDGE 一札へ載せた |
| **M118-5** | major | MS37 の非零計算ベクトルが実 pairing の非零性、従って P-SHAR-1 右辺を決め得るとした（possibly zero scalar を落とした） |
| **m118-1** | minor | §3 の R0–R5 literal label が無いこと、および §10 に偽 SPLIT-NULL 句を無引用で残したこと |

従来どおり本監査項目を台帳へ収載するなら、v1.4.7 の累計は

\[
\boxed{51+1+5+1=58}.
\]

---

## 7. v1.4.7 / R0 v3 の最小修正

1. 全 \(N\) で定義できる `a_N = PR_N ∘ Ih`（集合写像）と、isolated 後の群準同型 \(\rho_N\) を型で分ける。
2. K9 は \(\rho_9\) 定義済、S4/M は isolation または arithmetic stability が閉じるまで \(A_N,\ker\rho_N,L_N,S_N\) を未定義/HOLD にする。
3. 【GATE-GAP-5】を LOCAL-PIN / MARKING-COMPAT へ置換し、Ihara pp.105–106 と 2405 (1.3), (1.5), (1.11) を pin する。
4. COMPOSITUM-\(\rho\) を条件付き補題として残し、G5 から外す。
5. isolation は I3/I1 で閉じず、54/54 の完全性と全 kernel equality の cert 再監査へ送る。閉じれば Prop. 3.15 で M を回収する。
6. G6 は \(d=9\)、\(\mathbf Q(\zeta_9)\subseteq L_9\cap L_{S4}\)、\(|Q_A|\ge6\) の条件付き形にし、group maps と可換図の後へ移す。
7. R1 では \(L_{9,\mathrm{Aff}}\) と \(L_9\) を別行にする。
8. MS37 表は係数再現資料として収載し、非零性ゲートから外す。
9. §3 に `R0`〜`R5` を literal に記し、§10 の偽句を削除する。
10. 台帳を 58 に更新し、checker 原因は B117-2 の注記に置いて E-40 を重複採番しない。

## 最終結論

v1.4.6 は便 117 の文字修理をほぼ履行し、TYPE-IMAGE\(^\rho\) の様式も正しく導入した。しかし R0 は、正典が最も強く警告する **non-isolated target では \(\mathrm{Ih}_N\) は群準同型でない**という型境界を越えた。先に閉じるべきなのは「五データの創作」ではなく、標準 Ihara normalization の pin と \(N_{S4}\) の isolation/group-valuedness である。

合成体証明はその後なら一段で通る。MS37 表はすでに手に入ったが、そこにあるのは非零候補の形であって arithmetic nonvanishing ではない。R1 は K9 単独で進めてよいが、Aff projection と full field を分け、inner ambiguity を越える可換図を最優先にすること。
