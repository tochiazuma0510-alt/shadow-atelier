# B3 global-B: \(M=K^{(9)}\cap N_{S4}\) の 648 セル監査

作成: Luna / 2026-08-16  
範囲: 'p1_corpus_index_v1'、Phase 2/cofinality notes、2405.11725 の定理だけ。local GAP は未使用。  
判定: **現状の入力から全 648 を genuine とする無条件定理は閉じない**。ただし、どの仮定で B が閉じるか、逆極限の整合性をどう閉じるか、最小の未決定 extension cell は厳密に特定できる。

## 0. 先に結論

次の三つは別物である。

1. 有限 roof の全 972 target を一つの refinement に lift できること。
2. 全 isolated refinement の reduction が全射であること。
3. 各 target に対して、全 refinement で互いに compatible な lift を選べること。

Phase 2 の '972/972' は (1) の有限測定であり、現状では (2) の族定理でも (3) の inverse-limit element の構成でもない。したがって、'|GT(M)|=972' と '|A|=324' から得られる 648 は、現時点では「全 genuine」の証明ではない。

一方、以下の条件を満たすことができれば B3-B は直ちに証明できる。

> **条件付き B 定理。**  
> \(M\) が isolated、\(X:=GT(M)\) が有限、\(|X|=972\)、算術像 \(A\) が \(|A|=324\)、そして \(M\) 以下の isolated refinements の cofinal chain
> \[
> L_1\supseteq L_2\supseteq\cdots
> \]
> があって、全 \(d\) について \(R_{L_d,M}:GT(L_d)\to X\) が全射なら、\(P:=\mathcal{PR}_M(\widehat{GT}_{gen})=X\)。従って \(X\setminus A\) の 648 元は全て genuine である。

この定理の証明は §3 に与える。未解決なのは、現在の Conj.5.1/Goursat の入力からこの cofinal chain 上の全射性を一様に導けるか、である。現存資料はそれを導いていない。

## 1. 対象と index-3 dichotomy

以下を固定する。

\[
 G=B_3,\qquad M=K^{(9)}\cap N_{S4},\qquad X=GT(M),
 \]

\[
 A=\operatorname{Im}(Ih_M:G_{\mathbb Q}\to X),\qquad
 P=\operatorname{PR}_M(\widehat{GT}_{gen})\subseteq X.
 \]

'd972_phase2_design_v1.md' L42--L48 は、現在の前提を

\[
 |X|=972,\qquad |A|=324,\qquad [X:A]=3
\]

と記録し、L59--L68 は任意の isolated \(K\le M\) について

\[
 P\subseteq\operatorname{Im}R_{K,M},\qquad
 \operatorname{Im}R_{K,M}\in\{324,972\}
\tag{1}
\]

という SINGLE-BIT の形を使っている。これらの前提を採用すると、index-3 dichotomy は

\[
 P=A\quad\text{または}\quad P=X.
\tag{2}
\]

従って

- \(|\operatorname{Im}R_{K,M}|=324\) となる一つの \(K\) は、\(P=A\) を有限に証明し、648 元全てを fake とする A 側証明になる。
- \(P=X\) が証明できれば、\(|X\setminus A|=972-324=648\) 元全てが genuine non-arithmetic になる。

ここで 648 は現在の「証人」ではない。'triad972_firing_adjudication_v1.md' L146--L178 は 648 を条件付き candidate とし、972 と係数 12 の出所も未検証としている。従って、以下では (1)--(2) を**仮定した場合の橋**と、そこへ到達できない理由を分離する。

## 2. cofinal family は原理的には書けるが、名前付き有限族ではない

### 2.1 完全列挙から作る唯一の一般 cofinal chain

\(\mathcal I_M\) を \(M\) 以下の isolated finite-index normal subgroups とする。有限 marked quotient の全列挙

\[
 (Q,\bar x,\bar y),\qquad
 G\twoheadrightarrow Q\twoheadrightarrow G/M
\tag{3}
\]

をとる。各行から標識を保つ kernel \(N^{[j]}\le M\) を作り、必要なら source の connected component の交差 \((N^{[j]})^\diamond\) を取って isolated 化する。この construction は 'd972_phase2_cofinal_execution_v1.md' L7--L31 の指定と同じである。

全 finite marked quotients と全 marking を重複なく列挙できれば、任意の \(K\in\mathcal I_M\) は \(Q=G/K\) の行として現れる。従って

\[
 L_d:=\bigcap_{j\le d}N^{[j]}\tag{4}
\]

と置けば、Prop. 3.15（抽出ノート '2401.06870-抽出ノート_v1.md' L93--L95）により各 \(L_d\) は isolated で、\(L_{d+1}\le L_d\le M\) である。また任意の \(K\in\mathcal I_M\) に対してある \(j\) で \(L_j\le K\)。よって (4) は cofinal である。

これは **明示的な cofinality の存在証明**である。しかし「全 marked finite quotient の列挙」は無限であり、これだけでは全射性も B 判定も与えない。'd972_phase2_cofinal_execution_v1.md' L48--L50 もこの論理だけを確立し、L84 はその運転を A 側の半決定と明記している。

### 2.2 \(K^{(n)}\cap N_{S4}\) の名前付き族は cofinal ではない

候補として

\[
 \mathcal C_{dih,S4}=\{K^{(n)}\cap N_{S4}:9\mid\operatorname{lcm}(n,2)\}
\tag{5}
\]

およびその有限交差がある。これは \(G_n\) の dihedral 方向だけを深め、\(N_{S4}\) 側を固定する族である。'd972_phase2_design_v1.md' L70--L87 は有限交差で chain を作れることを示すが、同 L90--L96 はそれを「A 側の有限証明書探索」に格下げしている。

cofinality がまだ言えない理由は具体的である。

- \(S_4\) 側をさらに細分する isolated quotient が (5) に入らない。
- 非自明な Goursat 共通商を持つ subdirect quotient が入らない。
- 非分裂拡大、非可換 kernel、非半単純 module、多段 extension が入らない。
- split quotient でさえ、全 \(m\)-fiber を覆う MCOV が別途必要である。

'cofinality_ledger_draft_v1.md' L35--L47 はこの未被覆表を列挙し、L94--L100 は必要な比較定理を

\[
 \forall K\in\mathcal I_M\;\exists L\le K\quad
 L\text{ が既知の全射族に属する}
\tag{COFINAL-NORMAL-FORM}
\]

と明示している。現状は UNKNOWN である。特に 'SPLIT-NULL' は直積だけでは \(\mathfrak F_0\) 方向を覆うに留まり、全 972 には MCOV が必要で、無条件版は撤回済み（同 L18、L86--L87）。

## 3. reduction fiber と inverse limit の厳密な橋

### 3.1 fiber の定義

各 \(K\in\mathcal I_M\)、\(x\in X\) に対し

\[
 F_K(x):=R_{K,M}^{-1}(x)\subseteq GT(K).
\tag{6}
\]

isolatedness によって \(GT(K)\) は有限であり、\(F_K(x)\) は有限集合である。自然性から

\[
 \mathcal{PR}_M(\widehat{GT}_{gen})
 =R_{K,M}\bigl(\mathcal{PR}_K(\widehat{GT}_{gen})\bigr)
 \subseteq\operatorname{Im}R_{K,M}.
\tag{7}
\]

したがって \(|\operatorname{Im}R_{K,M}|=324\) なら (7) と \(A\subseteq P\) により \(P=A\)。これは一つの missing fiber が A 証明になる理由である。

### 3.2 cofinal chain 上では「compatible」をコンパクト性で閉じられる

ここは有限データを選ぶだけで、追加の surjectivity 仮定は不要である。\(L_{d+1}\le L_d\) なら reduction は

\[
 \rho_{d+1,d}:GT(L_{d+1})\longrightarrow GT(L_d),\qquad
 \rho_{d+1,d}(F_{L_{d+1}}(x))\subseteq F_{L_d}(x).
\tag{8}
\]

全 \(d\) で \(F_{L_d}(x)\ne\varnothing\) とする。任意の有限 prefix \(1,\ldots,n\) は、\(F_{L_n}(x)\) の一元を選んで (8) で上へ送れば compatible tuple を持つ。各 \(F_{L_d}(x)\) は有限なので、有限分岐 König lemma（同値に有限積の compactness）から

\[
 (x_d)_{d\ge1}\in\varprojlim_d F_{L_d}(x)\tag{9}
\]

が存在する。

さらに (4) の cofinality から任意の isolated \(K\le M\) に対し \(L_d\le K\) となる \(d\) がある。\(x_K\) を \(x_d\) の \(K\) への reduction と定める。\(d,e\) の選択が違っても \(L_{\max(d,e)}\le L_d,L_e\) なので (9) により同じ値になる。従って (9) は全 isolated poset 上の compatible family に延長される。Cor. 5.4（抽出ノート '2401.06870-抽出ノート_v1.md' L124--L128）の genuine 判定より \(x\) は genuine である。

さらに isolated objects は全 NFI に cofinal なので、任意の finite-index \(N\le M\) に対して \(L_d\le N\) となる段を取り、\(x_d\) を \(N\) へ reduction すればよい。従って上の family は Cor. 5.4 が量化する全 NFI を満たす。

これを \(x\in X\) の全 972 元に適用すれば \(P=X\)、従って 648 元全てが genuine となる。よって B 側で本当に必要なのは

\[
 \boxed{\text{cofinal chain の全段で }F_{L_d}(x)\ne\varnothing\text{（全 }x\text{）}}\tag{10}
\]

である。深さ 1,2 の '972/972' は (10) の有限 prefix に過ぎない。

### 3.3 一様 fiber theorem の十分条件

各 extension type \(\mathsf C\) について、次を示すのが最小の B theorem になる。

\[
 \mathrm{LiftAbsorb}(\mathsf C):\quad
 \text{任意の marked extension of type }\mathsf C\text{ と任意の }x\in X
 \text{ に対し }F_K(x)\ne\varnothing,
\tag{11}
\]

かつ (11) が pullback、有限交差、isolated 化に対して安定であること。全 extension type に対する (11) と COFINAL-NORMAL-FORM を組み合わせれば (10) が得られ、§3.2 で B が閉じる。

## 4. Conj.5.1 と Goursat からは (11) は出ない

### 4.1 Conj.5.1 の適用範囲

原論文 'papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt' L1211--L1215 は Conjecture 5.1 を明示的に「\(K\in\mathrm{Dih}\) の全 shadow が arithmetical」と述べる。Theorem 4.4 は同ファイル L976--L1009 の通り、\(K^{(q)}\le K^{(n)}\) という**二つとも dihedral**な場合の reduction 全射を CRT で構成する。

\(M=K^{(9)}\cap N_{S4}\) とその下の \(K\) は一般に Dih の元ではない。従って、Conj.5.1 を「全 Dih で証明済み」と強く仮定しても、次の含意は存在しない。

\[
 K\le M\quad\Longrightarrow\quad GT(K)\text{ の全元が arithmetical}\quad\text{または}\quad R_{K,M}\text{ が全射}.
\tag{12}
\]

'p1_corpus_index_v1.md' 自身も、L200--L201 の n=9 記載を 'framework-conditional / Lean 未' としている。さらに正典抽出 'docs/notes/2405.11725-抽出ノート_v1.md' L22, L71, L87 は Conj.5.1 の最小 odd case \(n=3\) を open と記録する。従って「完全証明済み」はこの repository の正本からは無条件な前提として採用できない。ただし以下では、親の指示通り Conj.5.1 を Dih 上の公理として**仮に grant**しても、(12) が得られないことを示す。

### 4.2 Goursat は商の形を与えるだけで fiber を与えない

二つの有限商 \(Q_1,Q_2\) の subdirect product \(E\le Q_1\times Q_2\) は Goursat により共通商 \(U\) を介する fiber product になる。\(U=1\) なら直積である。しかし lift \(F_K(x)\) は、単に quotient \(E\) が存在することではなく、target の marked pair と cocycle data を一つの \(K\)-level marked pair に持ち上げる問題である。

split/direct-product の場合でも、dihedral の明示式が保証するのは \(m\)-fiber の一部であり、全 972 には

\[
 \text{任意の }m\text{ に対して }m'\equiv m\pmod{2n},\quad
 m'\bmod N'_{\rm ord}\in m(N')\tag{MCOV}
\]

が必要である（'cofinality_ledger_draft_v1.md' L86--L87）。Goursat の「共通商がない」だけでは MCOV は出ない。

\(U\ne1\) または kernel が非分裂なら、extension

\[
 1\longrightarrow V\longrightarrow E\longrightarrow E_0\longrightarrow1
\tag{13}
\]

の lift obstruction が残る。B3 の \(C_2*C_3\) 分解で可換 \(V\) の一次 obstruction は

\[
 H^2(C_2*C_3,V)\cong H^2(C_2,V)\oplus H^2(C_3,V),
\]

\[
 H^2(C_2,V)=V^\theta/(1+\theta)V,\qquad
 H^2(C_3,V)=V^\tau/(1+\tau+\tau^2)V.\tag{14}
\]

これらが 0 なら、その**当該 extension type** の lift は吸収できる。しかし \(H^2\ne0\) は obstruction が存在し得ることしか言わず、各 \(x\) の class が 0 であることを保証しない。Goursat は (13) の商と共通商を決めるが、section、2-cocycle、marked lift を消去しない。

現行の族定理は split+MCOV、perfect quotient による直積強制、片側自明/自由 module、\(p\nmid6\) などの退化した場合だけである。'cofinality_ledger_draft_v1.md' L26--L47, L94--L100 は、非可換 kernel、非半単純 module、非分裂、multi-stage、S4-side refinement に族定理がないことを明記する。

## 5. fake を仮定した最小反例と chief-factor cell

ここで研究者提案の対偶を、有限 quotient まで正確に落とす。

### 5.1 最小反例の局在化（isolated 中間を仮定しない）

\(x\in X\setminus P\) を仮定する。Cor. 5.4 は全 \(N\in\mathrm{NFI}_M(G)\) を量化するので、ある finite-index normal \(K\le M\) で \(x\notin\operatorname{Im}R_{K,M}\) である。指数 \([G:K]\) が最小の failure \(K\) を取る。ここで \(K\) は isolated である必要はない。

\(M/K\) の非自明な normal subgroup の中から極小の \(B_3\)-stable subgroup \(V/K\) を取る。\(H/K:=V/K\) と書けば

\[
 K\lhd H\le M,\qquad H/K\text{ は }G/K\text{ の minimal normal (従って characteristically simple)}
\]

であり、

\[
 1\to V:=H/K\to G/K\to G/H\to1\tag{15}
\]

は \(M\) 内の一段 chief extension になる。最小性により \(x\) は上位（coarser）quotient \(G/H\) では lift があり、failure は (15) の一段 extension に初めて現れる。これは isolated 中間 subgroup の存在を仮定しないため、以前の「isolated chief series」議論より強い。

しかし \(V\) の型には自動的な 3-primary 制限がない。characteristically simple \(V\) は、(i) elementary abelian \(\mathbf F_p^d\)、または (ii) 非可換単純群 \(S\) の有限 direct power \(S^t\) であり、全ての素数 \(p\) と単純型 \(S\) が候補に残る。Conj.5.1 は Dih の quotient の算術性であって、(15) の arbitrary chief factor を 3-primary に縮約する定理ではない。

### 5.2 残る extension cell の完全な分類

既知の obstruction-zero cell と未決定 cell を次のように分ける。

| chief/extension cell | 現在の紙の帰結 | B3-B への意味 |
|---|---|---|
| \(p\nmid6\) の可換 \(V\) | (14) が消える | 当該 cell は onto の候補。ただし marking/base-change の安定性が要る |
| \(p=3,\ V|_{\langle\tau\rangle}\) が free | \(H^2(C_3,V)=0\) | 当該 cell は obstruction-zero |
| \(p=2,\ V|_{\langle\theta\rangle}\) が free | \(H^2(C_2,V)=0\) | 当該 cell は obstruction-zero |
| split \(G_n\times P\) | MCOV までなら onto | MCOV の族化が要る |
| perfect \(E\) | Goursat の共通可解商を排除 | 一つの E には効くが族定理ではない |
| \(p=3,\ \tau\)-nonfree \(V\) | \(H^2(C_3,V)\) が残る | **未決定** |
| \(p=2,\ \theta\)-nonfree \(V\) | \(H^2(C_2,V)\) が残る | **未決定** |
| 非半単純/indecomposable \(V\) | uniform absorption なし | **未決定** |
| 非可換 \(V\)、非分裂、多段、S4-side、非自明 \(U\) | 一般 theorem なし | **未決定** |

この分類は 'entangled972_reading_v1.md' L202--L212, L239--L244 と 'cofinality_ledger_draft_v1.md' L35--L47 に対応する。従って「最小未決定 cell」を一つの数値 \(\dim V\) として断言することはできない。最小性自体が未証明（同台帳 L44）だからである。数学的に最小の未決定対象は、(15) の

\[
 \boxed{(V,\ \theta,\tau\text{ action},\ U,\ [\omega])}\tag{16}
\]

という marked chief extension class と、各 \(x\in X\) の obstruction class \(\omega_x\) である。

### 5.3 最小の具体的 representative

現存資料で最初に「真に非分裂」を測った concrete representative は、Phase 2b の

\[
 |E|=32256=2^6\cdot504,\qquad V=C_2^6,\qquad E/V\simeq PSL(2,8)
\]

である。'd972_phase2b_nonsplit_report_v1.md' L2--L5, L31--L47 は、\(E\) perfect、非分裂、source shadow 432、\(K_E=K^{(9)}\cap N_E\) isolated を記録する。同 L68--L84, L107--L122 は

\[
 |\operatorname{Im}R_{K_E,M}|=972,\qquad
 \text{status}=\mathrm{UNKNOWN}
\]

と記録し、324 certificate も B recognition も得ていない。これは「最小の concrete 未解決代表」に近いが、**既に計算済みであり、計算しただけでは決着しなかった**。従ってこれを単独の B 証明と扱うことはできない。

残る obstruction-zero でない最小候補としては、

- \(p=3\), \(\tau\)-nonfree の 'ESCAPE-28'（\(\dim V=28\), \(H^2\ne0\) が保証される最初の admissible 形）、
- \(p=2\), \(\theta\)-nonfree の 'ESCAPE-2'、

がある。ただし両方とも一個の測定であり、族定理ではない（'entangled972_reading_v1.md' L239--L244）。

## 6. 「そこを計算すれば A または B」の正確な判定契約

一個の有限 extension representative の計算で B を証明することはできない。B を得る最小の finite/structural certificate は、代表ではなく次の**型一様 certificate**である。

### A branch

ある marked chief cell (16) と、その下の finite-index \(K\le M\) について、独立 checker 付きで一つの \(x\in X\) に対し

\[
 x\notin\operatorname{Im}R_{K,M}\tag{17}
\]

を証明する。これだけで x は fake。さらに (1)--(2) の index-3 dichotomy を受理すれば \(P=A\) となり、648 全てが fake である。実務上は \(|\operatorname{Im}R|=324\) の exact receipt が最短である。

### B branch

次の全てを一つの paper-proof/independent-checker package にする。

1. 'COFINAL-NORMAL-FORM': 任意の isolated \(K\le M\) が、(16) の分類済み cell を持つ \(L\le K\) で覆われる。
2. 各 cell について 'LiftAbsorb' (11) を、marked quotient・Goursat coupling・extension class・finite intersection に自然な形で証明する。
3. その結果、完全列 (4) の全段で全 \(x\in X\) に \(F_{L_d}(x)\ne\varnothing\) を得る。
4. §3.2 の有限 compactness で各 x の compatible inverse-limit family を構成し、Cor. 5.4 で \(P=X\) と結論する。

ここで 3 を有限段の '972/972' と取り違えてはならない。'd972_phase2_cofinal_execution_v1.md' L135--L148 は深度 1,2 が 972 でも、全深度は UNKNOWN と明記している。

なお、index-3 を使えば B の別の短路もある。\(P\) が \(A\) を含む指数 3 の部分群なら、\(P\setminus A\) の**一つの genuine outside element**を直接構成するだけで \(P=X\) になる。しかしこれは、ある有限 quotient での独立 lift ではなく、\(\widehat{GT}_{gen}\) の元を実際に M 成分へ貼り合わせる weak-approximation/compactness 証明である。現在の X_s 型の dihedral chain は Dih 内では cofinal でも、M 以下の一般 refinement を覆わないため、この短路も未実装である。

## 7. 最終裁定

### 閉じた補題

- isolated objects の有限交差は isolated、したがって完全 marked-quotient enumeration から cofinal chain (4) を作る、という order-theoretic 補題。
- cofinal chain の全段で全 fiber が非空なら、有限 compactness により compatible family (9) が存在する、という逆極限補題。
- どこか一つの finite-index refinement で image が 324 なら、index-3 dichotomy の下で A branch が有限に閉じる、という single-bit 補題。
- fake 元を仮定した場合、全 NFI 上の最小指数 failure は一段の characteristically-simple chief extension (15) に局在する、という対偶縮約（isolated 中間を仮定しない）。

### 閉じていない補題

- \(K^{(n)}\cap N_{S4}\) 族または現在の named families が cofinal であること。
- Goursat + Conj.5.1 から mixed/non-split/multistage \(K\le M\) の全 reduction fiber が非空になること。
- 全素数・全非可換単純型を含む chief cells (16) に対する base-change-stable 'LiftAbsorb'。
- したがって、全 648 が genuine であるという B3-B の無条件結論。

**裁定:** 現段階で最小の決定的 target は、単一の \(E\) ではなく、(16) の全 marked chief extension classes に対する 'LiftAbsorb' と 'COFINAL-NORMAL-FORM' の組である。最初に (17) が出れば A witness/648 fake、全 classes の吸収定理が出れば §3.2 により B theorem/648 genuine となる。'PH2B-NS64' の 972/972 や Phase 2 の 972/972 は、どちらにもまだ到達していない。

なお、原論文の Conj.5.1 を親の指示通り Dih 上で公理的に grant しても、M が mixed intersection である以上、(12)--(16) の穴は残る。よって「Conj.5.1 完全証明済み」だけを前提にした全 648 genuine の推論は、写像の型が合わず成立しない。
