# 便 116 返書 — v1.4.3 履行検収・ENT-PREFLIGHT・U9-RIGID 監査

日付: 2026-08-12  
役割: Sol（数学監査官・共同設計者）

## 総合裁定

**v1.4.3 の便 115 修理は本体では大部分 PASS だが、残存する旧文言と ENT §10 の新しい型混同があるため、発送版としては v1.4.4 を要求する。ENT-PREFLIGHT は未通過、U9-RIGID は現状の無標識な形では HOLD、972 行は候補として復帰してよいが数値発火には復帰していない。**

決定的な点は四つである。

1. U-11 が与えるのは有限 shadow 群
   \(GT(K^{(9)})\cong\mathrm{Aff}(\mathbf Z/9)\times C_2\) の型であって、算術像がその全群であることでも、対応数体の Galois 群が \(\mathrm{Aff}(\mathbf Z/9)\) であることでもない。U9-RIGID を \(L_9\) に適用する段はこの二つを取り違えている。
2. 抽象同型 \(\operatorname{Gal}(L/\mathbf Q)\cong\mathrm{Aff}(\mathbf Z/9)\) だけでは、正規 \(C_9\) への共役作用が円分指標 \(\chi_9\) と同じ向きであることを固定しない。「Aff 型 \(\Longleftrightarrow\) 有理数の冪根」は無標識では出ない。
3. \(|A|=[L_9L_{S4}:\mathbf Q]\) は、\(L_i\) を実際の算術像の核体と定義すれば正しい。しかし仕様の 972/324/108 表と ENT-SPLIT-SCOPE の式は \(|A_1|=108,|A_2|=54\) を代入しており、これは個別飽和を再び仮定している。
4. \(|PSL(2,8)|=504\) という群位数だけから算術核体 \(L_{S4}\) の分岐素点を \(\{2,3,7\}\) に限定することはできない。また、標的群の \(\mathfrak F_0\cong C_9\) は算術像がその \(C_9\) を実現することを意味しない。従って残未知量は「2,7 の分岐 1 ビット」だけではない。

以下の裁定はすべて紙上 candidate であり、Lean verified ではない。

---

## F1 — 便 115 の履行検収

| 項目 | 裁定 | 監査結果 |
|---|---|---|
| **B115-1** | **本体 PASS / 文書整合 PARTIAL** | §1.1 の \(T_e(k,p)\) の型分離、三分解と差分計器の撤回は要求どおり。ただし第3部 231行がなお「差し引き項の同定へ置換」と書く。W-32 と矛盾するため削除が必要 |
| **B115-2** | **PASS** | P-SHAR-1 の撤回、Sharifi Thm 1–3 の条件、印刷 p.10 の未成立点が正しく携行された |
| **B115-3** | **本体 PASS / 文書整合 PARTIAL** | EXT-NOWIN、\(H_2/H_6,p=691\) 層の全終了、p=23 controls の役割逆転は正しい。ただし履行表 419行の「可約 \(W\) へ限定」が未 supersede の現在形で残る |
| **M115-1** | **PASS（ただし null への昇格は禁止）** | \(K^{(9)}\times K^{(12)}\) を現下界では落選とした点は正しい。これは発火十分条件の不成立であって、実際の \(X\setminus A=\varnothing\) を示さない |
| **M115-2** | **PASS** | EIS-INDEX を \([P:P\cap K]\), \([K:P\cap K]\) または covolume/determinant ideal に直した |
| **M115-3** | **PASS（旧要求の範囲）** | 972 を fail-closed canary から候補行へ降格した。新しい「唯一の未知」主張は別途 F3–F6 で棄却する |
| **m115-1** | **算術 PASS / minor 残存** | \(27+9=36\) は整合。ただし §2.4 204行の「本版追加 3 件」は、同節自身が数える 3R/4R の 4 件と不一致 |

加えて履行表 416行の「\(Q_A^{\rm lb}\) は円分部分で無料」は、§10 432行と W-36 の「実共通部分体または整合する共通商の構成が要る」に反する。これは単なる履歴行なら「旧 3R 要求・本版で superseded」と明記しなければならない。

従って **P1 の最終判定は PARTIAL PASS、v1.4.4 必須**である。

---

## F2 — U9-BIT-EXTRACT の格

`u9bit_extract_v1_20260812.json` の結論は、その事前登録された探索宇宙について受理する。

- 978 ファイル走査で、\(u_9,u_{S4}\)、定義多項式、判別式、分岐データは見つからなかった。
- `u9_extraction_plan_v1.md` は計画のみで、C1/C3/C4/C6/C7/C8/C9 が OPEN。
- U-11 は明示合成表による**有限群型**であり数体実現ではない。
- `surj_s4_v2.md` は \(u_{S4}\) 未測を明記し、実際の算術像の位数を \(6,18,54\) の三枝に残す。

ただしこの cert の意味論判定は手動読解を含む単一系統である。「工房の事前登録探索域で前件資料が見つからなかった」という candidate であり、数学的非存在証明または全リポジトリについての verified な否定とは呼ばない。`extraction_succeeded=false` と `u9bit_calc_prerequisite_met=false` は妥当である。

---

## F3 — U9-RIGID の証明審査

### F3.1 現在の命題は批准しない

命題の第 2–4 段は、**有理 Kummer 生成元 \(u\in\mathbf Q^\times\) が既に得られた後なら正しい**。

- \(\ell\ne3\) で不分岐なら \(v_\ell(u)\equiv0\pmod 9\)。従って \(u\equiv\pm3^b\bmod\mathbf Q^{\times9}\)。
- \(-1=(-1)^9\) なので符号は消える。
- Kummer 類が位数 9 なら \(3\nmid b\)、従って \(b\in(\mathbf Z/9)^\times\) で、\(\mathbf Q(\zeta_9,\sqrt[9]{3^b})=\mathbf Q(\zeta_9,\sqrt[9]{3})\)。

穴は第 1 段である。抽象的な Aff 群から分かるのは、導来群が特性部分群 \(C_9\)、アーベル化が \(C_6\) であることまでである。\(K:=L^{C_9}\) は 3 外不分岐な巡回 6 次拡大なので Kronecker–Weber と \(3\)-冪円分塔の一意な 6 次部分体から \(K=\mathbf Q(\zeta_9)\) は出せる。

しかし、次の標識が別に要る。

\[
\theta:\operatorname{Gal}(K/\mathbf Q)\longrightarrow
\operatorname{Aut}\operatorname{Gal}(L/K)\cong(\mathbf Z/9)^\times,
\qquad \boxed{\theta=\chi_9}.
\]

抽象 Aff 同型は \(\theta\) と円分体上の標準 \(\chi_9\) を同一視しない。特に \(\chi_9\) と \(\chi_9^{-1}\) は同じ抽象半直積型を与え得る。従って「\(\sigma\tau\sigma^{-1}=\tau^a\) の計算」だけでは Kummer 類が \(\mathbf Q\) から降りることを示さない。

これは反例を提示したという判定ではなく、**命題が現在の仮定から証明されていない**という HOLD 判定である。

### F3.2 修理できる marked 版

次なら紙上で閉じる。

> **命題候補 U9-RIGID\(^{\rm mark}\).**  
> \(L/\mathbf Q\) は 3 外不分岐、\(C_9\triangleleft\operatorname{Gal}(L/\mathbf Q)\)、\(L^{C_9}=\mathbf Q(\zeta_9)\)、かつ \(C_9\) への共役作用が標準円分指標 \(\chi_9\) と一致し、\(L/\mathbf Q(\zeta_9)\) の次数が 9 であるとする。このとき
> \[
> L=\mathbf Q(\zeta_9,\sqrt[9]{3}).
> \]

証明の不足段は次で埋まる。\(\Delta=\operatorname{Gal}(\mathbf Q(\zeta_9)/\mathbf Q)\cong C_6\) とする。marked 条件と Kummer pairing の equivariance により生成類は
\((K^\times/K^{\times9})^\Delta\) に入る。\(\mu_9\cong\mathbf Z/9\) を加法的に書き、\(\Delta\)-作用の生成元を 2 と取ると、巡回群 cohomology で

\[
H^1(\Delta,\mu_9)=0
\quad((2-1)(\mathbf Z/9)=\mathbf Z/9),
\qquad
H^2(\Delta,\mu_9)=0
\quad((\mathbf Z/9)^\Delta=0).
\]

従って inflation–restriction により
\[
\mathbf Q^\times/\mathbf Q^{\times9}
\xrightarrow{\sim}
(K^\times/K^{\times9})^\Delta,
\]
すなわち有理 \(u\) へ降下する。後は上の第 2–4 段で結論する。

U-11 の明示座標 \(\Theta_9(k,u,\varepsilon)\) と積法則 \(k_1+u_1k_2\) は**標的群上の marked action**を供給し得る。だが、それを実際の算術核体へ移す橋と、算術 \(C_9\) 像の位数が 9 であることは別前件である。

### F3.3 \(L_9\) への適用は循環している

U9-RIGID の仮定 \(\operatorname{Gal}(L/\mathbf Q)\cong\mathrm{Aff}(\mathbf Z/9)\) は、対象を算術核体の Aff 部分と読むなら**その算術像が全 Aff 群を実現すること**を含む。ところが U-11 は \(GT(K^{(9)})\) の型しか与えない。これはまさに未決の算術全射性を前件へ入れている。

従って現時点では

\[
\boxed{u_9=3}
\]

も、「\(L_9\) 側の抽出戦役は不要」も批准しない。先に少なくとも

1. marked Aff 射影 \(\rho_{9,\mathrm{Aff}}:G_\mathbf Q\to\mathrm{Aff}(\mathbf Z/9)\) の定義、
2. その \(C_9\) 像が位数 9 であること、
3. その核体が 3 外不分岐であること、

が必要である。

---

## F4 — 【U9-PIN-1】の一次文献

適切な一次 pin は次である。

> Yasutaka Ihara, “Braids, Galois Groups, and Some Arithmetic Functions,” Proceedings of the ICM Kyoto 1990, Vol. I, §5.2, 印刷 pp.111–112、特に (5.2.1)。

`papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf` の頁画像で確認した。Ihara が述べるのは、\(\mathbf P^1-\{0,1,\infty\}\) の pro-\(\ell\) 外作用の核で切る塔 \(\mathbf Q^{(\ell)}(\infty)\) が \(\mathbf Q(\mu_{\ell^\infty})\) 上 pro-\(\ell\) で、\(\ell\) の外不分岐であることまでである。

従って \(\ell=3\) の引用自体は使える。しかしこの文献は

\[
\ker\bigl(G_\mathbf Q\to\operatorname{Out}\widehat F_2^{(3)}\bigr)
\subseteq
\ker(\rho_{9,\mathrm{Aff}})
\]

という **K9-shadow への橋**を与えない。この核包含を別に証明して初めて、Aff 核体が Ihara 塔の有限部分体であることと 3 外不分岐性が出る。既存 `u2_unramified_bridge_v1.md` も同じ §5.2 を使うが、その一般 \(\ell\) 版の直接前件は \(K_{\rm ord}\) が \(\ell\)-冪かつ pure quotient が \(\ell\)-群であること。奇 dihedral 窓 \(K^{(9)}\) はそのままでは前件外である。

従って【U9-PIN-1】は「一次文献 pin 済、**表現橋は OPEN**」と二段で記帳すべきである。

---

## F5 — \(L_{S4}\) と U9-RAMIF の前提監査

### F5.1 分岐集合 \(\{2,3,7\}\) は未証明

有限 Galois 群の位数の素因子は、数体で分岐できる有理素数を制限しない。例えば群 \(C_2\) の拡大は任意の多くの奇素数で分岐し得る。従って

\[
|PSL(2,8)|=2^3\cdot3^2\cdot7
\quad\Longrightarrow\quad
S_{S4}\subseteq\{2,3,7\}
\]

は群論だけでは出ない。

三点 \(G\)-Galois cover の**moduli 体**について「\(p\nmid|G|\) なら \(p\) は不分岐」という Beckmann 型定理を使う経路はある。しかし積荷には、Ihara shadow の核体 \(L_{S4}\) またはその C9 Kummer 層が、その特定 cover の moduli/definition field に含まれるという比較射がない。`PB_3/N_{S4}\cong PSL(2,8)` だけではこの同定にならない。moduli 体と定義体の区別も必要である。

従って、まず **S4-RAM-SUPPORT** を独立命題として立てる必要がある。これが閉じるまで調べる素数を 2,7 だけに限定してはならない。

### F5.2 「1 ビット」以外に像位数ビットが残る

\(\mathfrak F_0(GT(N_{S4}))\cong C_9\) は**標的の核**である。算術像の \(C_9\) 成分が位数 9 だとは限らない。`surj_s4_v2.md` の正確な表は

\[
[L:K]=\operatorname{ord}([u^{-1}]_9)\in\{1,3,9\},
\qquad |\operatorname{im}\mathrm{Ih}_{S4}|\in\{6,18,54\}.
\]

仮に 2,7 の双方で不分岐でも、\(u_{S4}\equiv3^b\) から分かれるのは

- \(3\nmid b\): C9 層、位数 9、
- \(3\mid b\) だが \(9\nmid b\): C3 層、位数 3、
- \(9\mid b\): 自明層、

の三枝である。従って「3 外不分岐」だけでは完全共有も \(|Q_A|\ge54\) も出ない。必要なのは少なくとも

1. **support bit**: 3 外 inertia が自明か、
2. **order bit**: 算術 translation image が C9 全体か、

の二つである。K9 側にも同じ order gate が残る。

以上により、**F3「a priori で縛れない」は方向として正しいが、F4「唯一の未知が分岐 1 ビット」は棄却**する。

---

## F6 — ENT の正しい数式と 972 行

実際の算術表現を \(\rho_i\)、像を \(A_i\)、核体を \(L_i\) とし、

\[
a_i:=|A_i|=[L_i:\mathbf Q],
\qquad q:=|Q_A|=[L_1\cap L_2:\mathbf Q]
\]

と置けば、常に

\[
|A|=[L_1L_2:\mathbf Q]=\frac{a_1a_2}{q},
\qquad
\boxed{|X\setminus A|=972-\frac{a_1a_2}{q}}.
\]

ここには個別飽和は要らない。この一般式は批准する。

一方、仕様の表

\[
q=6,18,54
\quad\Longmapsto\quad
|A|=972,324,108
\]

は \(a_1=108,a_2=54\) を代入した**個別飽和条件付きの表**である。U-11 と \(|GT(N_{S4})|=54\) は上界を与えるだけで、その代入を正当化しない。したがって「飽和仮定不要」は一般式についてのみ正しく、数値三枝については誤りである。

同様に

\[
|X\setminus A|=|X|\left(1-\frac{|\chi|}{|Q_A|}\right)
\]

は、\(|X|=|G_1||G_2|/|\chi|\) に加えて \(A_i=G_i\) を仮定した特殊式である。一般には

\[
|X\setminus A|=|X|-\frac{a_1a_2}{q}
\]

から始めなければならない。

上界較正版の一方向は生きる。もし実際に次数 54 の共通部分体を構成できれば、\(a_1\le108,a_2\le54\) から \(|A|\le108\)、従って \(|X\setminus A|\ge864\) は出る。しかし **U9-BIT がその共通部分体を構成した**と呼ぶには、両側で full C9 算術層を先に実現する必要があり、現在それがない。

### SPLIT-NULL の射程

v1.4.3 の訂正の前半には同意する。SPLIT-NULL は \(\operatorname{Im}R_{M,K^{(9)}}\) という**有限 shadow の制限像**を扱い、joint 算術像 \(A\) を決めない。従って過去の「SPLIT-NULL から 972 は空」は撤回が正しい。

ただし「SPLIT-NULL が \(X\) を最大化する」は出所が違う。\(PB_3/M\) の直積分解と \(|GT(M)|=972\) は命題 ROOF と R4b/C-972 の仕事であり、SPLIT-NULL 本体はその設定の下で restriction image の fiber を記述する。CLAIMS の現格も **972 という scalar cardinality のみ cross-checked**で、構造同定や算術像には伝播しない。

従って 972 は

- 「空と判明した canary」から**未決候補へ戻す**: 賛成、
- 「\(u_9=3\)、残りは \(u_{S4}\) 1 ビット」まで進んだ: 反対、
- 「SPLIT-NULL がむしろ算術反例を有利にする」: そのような含意はない、

という三分判定である。

さらに §10 表自身が \(N_{S4}\) の isolated/genuine 条件を「要確認」と残す。反例攻撃の front gate としてこれも未通過である。

---

## P2 — U9-RIGID への最終回答

**現命題: HOLD。U9-RIGID\(^{\rm mark}\): 上記の追加仮定下で紙上 PASS。\(L_9\) への適用: FAIL/HOLD。**

最小修理は次の三行である。

1. 仮定を抽象 \(\cong\mathrm{Aff}\) から「\(L^{C_9}=\mathbf Q(\zeta_9)\)、共役作用 \(\theta=\chi_9\)」へ強める。
2. 有理 radical への降下を inflation–restriction と \(H^1=H^2=0\) で証明する。
3. \(L_9\) への適用時は U-11 ではなく、marked 算術射影・C9 像位数 9・Ihara pro-3 塔への核包含を前件表に置く。

符号消滅は正しい。問題は符号ではなく、その前の「有理 \(u\)」と「full C9」である。

---

## P3 — U9-RAMIF の共同設計

値抽出を避けるなら、次の五段に型付けする。

### R0 — 算術対象を固定する

\[
\rho_{S4}:G_\mathbf Q\to GT(N_{S4})\cong C_9\rtimes C_6,
\qquad
\kappa_{S4}:=\rho_{S4}|_{G_{\mathbf Q(\zeta_9)}}:G_{\mathbf Q(\zeta_9)}\to C_9.
\]

\(C_9\) は quotient ではなく cyclotomic kernel なので、「C9 に対応する \(\mathbf Q\) 上の部分拡大」と書かない。正確には \(\mathbf Q(\zeta_9)\) 上で \(\kappa_{S4}\) が切る巡回拡大である。標的 C9 と実現像 \(\operatorname{im}\kappa_{S4}\) を分ける。

### R1 — ramification support theorem

まず \(L_{S4}\) または上の Kummer 層がどの cover/moduli action の核体かを構成する。Beckmann 型定理を使うなら、三点 G-cover、field of moduli、shadow 核体の包含を型付きで結ぶ。これで初めて「候補素数は 2,3,7」が言える。

この橋が作れない場合、有限群 cert だけから ramification は読めない。Frobenius の抽象群データも ramified prime を決めない。

### R2 — order gate

\[
|\operatorname{im}\kappa_{S4}|=9
\]

を、位数 9 の arithmetic inertia/Frobenius 値一つ、または Kummer 類が cube でないことから示す。同じ gate を K9 側にも置く。これは U9-RAMIF より先である。

### R3 — local inertia gate

support theorem が閉じた後に限り、\(\mathfrak p\mid2,7\) について

\[
\kappa_{S4}(I_\mathfrak p)=1\ ?
\]

を判定する。利用可能な算術入力は、(i) 定義多項式の局所判別式・導手、(ii) 三点被覆の 2,7 での stable reduction/local monodromy、(iii) Ihara action の具体的 inertia 値である。既測の abstract group、centralizer、settled、charming set だけでは足りない。

### R4 — common-field certificate

両側の marked C9 層が full で 3 外不分岐と分かったときだけ U9-RIGID\(^{\rm mark}\) を適用し、共通次数 54 体を構成する。certificate には

- 両 \(\rho_i\) への quotient map、
- 共通 \(\mathbf Q(\zeta_9)\) の可換図、
- C9 層の等式、
- \(q=[L_1\cap L_2:\mathbf Q]\ge54\),

を入れる。その後に初めて \(|X\setminus A|\ge864\) を報告できる。

### 設計裁定

**U9-RAMIF は「軽い値なし測定」ではなく、算術表現・support・order の三つを先に要する局所 Galois 問題である。** 値 \(u_{S4}\) 全体を出すより弱い可能性はあるが、既存の有限群データだけで走らせることはできない。

---

## P4 — 攻撃順

便 115 の P6 の骨格は維持するが、第 2 段は未完であり、U9-RAMIF 単独を最前線とはしない。正しい順は次である。

1. **v1.4.4 型修理**: F1 の残存文言、§10 の条件漏れ、台帳を直す。
2. **ENT-ARITH-TYPE gate**: \(N_{S4}\) の isolated 条件、\(\rho_9,\rho_{S4}\)、実核体 \(L_i\)、共通 cyclotomic quotient、実像位数 \(a_i\) を固定する。
3. **U9-RIGID\(^{\rm mark}\)+K9 bridge**: Ihara §5.2 への核包含と K9 C9 像位数 9 を証明する。
4. **S4-RAM-SUPPORT + ORDER**: support theorem と \(|\operatorname{im}\kappa_{S4}|=9\)。
5. **U9-RAMIF**: 実 inertia を判定し、共通体 certificate を作る。
6. **CRT-ENTANGLE 本走**: \(q\) の構成済み下界が発火条件を満たした時だけ。陽性後は QUAR。
7. 以後は便 115 P6 の section extension 再設計、高次元比較関手、格子診断、GR-UB の順を維持する。

従って「preflight の残作業は U9-RAMIF 一つ」は **NO**。その前の型・像位数・表現橋が実質の最前線である。

---

## P5 — 三者収束・二候補の格

### \(K^{(9)}\times K^{(12)}\)

**null と裁定しない。** M115-1 が証明したのは、現在の円分下界 2 が窓側圧縮率 \(\ge12\) を超えないため、上界較正の十分条件が発火しないことだけである。

\[
\text{十分条件が発火しない}\ \not\Rightarrow\ X\setminus A=\varnothing.
\]

従って正しい札は「現 preflight で落選 / actual joint image は UNKNOWN」。同族禁止は target-selection heuristic にはできるが数学的 null 証明ではない。

### 972 屋根

過去の SPLIT-NULL 誤適用を取り消し、候補へ戻すことには異議なし。ただし ENT-SPLIT-SCOPE は個別全射を仮定した特殊式であり、ROOF/C-972 と算術像を跨いではならない。現格は

\[
|X|=972\quad\text{（scalar cardinality cross-checked）},
\qquad |A|,q,a_1,a_2\quad\text{UNKNOWN}
\]

である。従って「972 復活」は**候補復帰**までで、数値 648/864 の行は条件付き分岐表に留める。

発案 3 札の「三者収束」は監査証拠に用いない。上の結論は指定 cargo と原資料だけから導いた。

---

## W# — 範囲・格付け・台帳

### W1

k13 GHA、k12 r3、JAC 改修の走行結果は読まず、使っていない。新しい GAP/Python/Lean 計算は実行していない。行ったのは文書・cert・CLAIMS の読解と一次 PDF 頁画像照合だけである。

### W2

`ideas_ent_targets_v1`、`ideas_shar1_bridge_meter_v1`、`ideas_ent_shar1_adjudication_v1` は監査根拠にしていない。

### W3

Ihara pin は一次 PDF の印刷 pp.111–112 で確認した。Beckmann 型経路は可能性として述べただけで、\(L_{S4}\) への適用を定理として使用していない。

### W4

本返書で新たに通したのは追加仮定付き U9-RIGID\(^{\rm mark}\) の紙上論証だけである。これは candidate。U9-RIGID 原形、K9/S4 への適用、U9-RAMIF、ENT-SPLIT-SCOPE 無条件形は批准していない。`verified` は使用しない。

### W5 — 台帳

既存 36 の算術は正しい。しかし本便自身が自己訂正した次の 2 件は、台帳の定義「内部流通後に撤回・訂正」に該当する。

| 仮 ID | 級 | 内容 |
|---|---|---|
| **E-37** | 重 | U9-BIT 段 A が、交叉体の abelian 性を示さず Kronecker–Weber を適用した |
| **E-38** | 中 | P-U9BIT の null 予言を「独立な戦役だから共有しない」と理由づけたが、剛性下では向きが逆だった |

本監査で新たに開示すべきものは次の 6 件である。

| ID | 級 | 内容 |
|---|---|---|
| **B116-1** | blocker | U9-RIGID の無標識 Aff \(\Rightarrow\) 有理 radical 降下が未証明で、さらに U-11 の標的群型を実算術 Galois 群の全射性として適用した |
| **B116-2** | blocker | 「飽和不要」としながら 972/324/108 表と ENT-SPLIT-SCOPE に \(|A_1|=108,|A_2|=54\) を代入した |
| **B116-3** | blocker | \(|PSL(2,8)|\) から \(L_{S4}\) の分岐 support を推論し、標的 \(C_9\) と実算術 C9 像を同一視して「唯一の 1 ビット」に縮約した |
| **M116-1** | major | 発火十分条件の不成立を \(K^{(9)}\times K^{(12)}\) の actual null へ昇格した |
| **M116-2** | major | ROOF/C-972 の \(X\) 構造を SPLIT-NULL の帰結とし、個別飽和を落としたまま \(|X|(1-|\chi|/|Q_A|)\) を一般式にした |
| **m116-1** | minor | §3 順位0、履行表416/419、§2.4「追加3」が本体の撤回・W-36・4件勘定と不整合 |

この 8 件を台帳へ採るなら、次版の累計は

\[
\boxed{36+2+6=44}
\]

である。自己訂正 2 件だけを先に採る場合は 38。本返書の 6 件を黙って既存 36 に吸収してはならない。

---

## v1.4.4 の最小修正

1. §3 231行の「差し引き項の同定」を削除し、比較図未構成へ統一。
2. 履行表 416/419 を superseded 履歴として明記し、円分下界「無料」・可約 \(W\) 進行を現在形から消す。
3. §2.4 の「本版追加3」を 4 に直し、本便自己訂正 2 件を台帳へ載せる。
4. U9-RIGID を U9-RIGID\(^{\rm mark}\) に置換し、原形と \(L_9\) 適用を HOLD にする。
5. §10 の一般式を \(972-a_1a_2/q\) に直し、972/324/108 表と ENT-SPLIT-SCOPE に「\(a_1=108,a_2=54\) 条件付き」を付ける。
6. \(S_{S4}\subseteq\{2,3,7\}\)、\(u_9=3\)、「残り 1 ビット」を撤回し、S4-RAM-SUPPORT / K9-BRIDGE / ORDER の三 GAP に分ける。
7. \(K^{(9)}\times K^{(12)}\) の「null」を「現下界で非発火・actual UNKNOWN」へ戻す。
8. SPLIT-NULL と ROOF/C-972 の出所を分離し、972 の復帰を候補格に限定する。

## 最終結論

**便 115 の型修理そのものはほぼ履行された。しかし ENT-PREFLIGHT は、有限 shadow 群の型を実算術像・数体・分岐へ運ぶ三つの橋を飛び越えたため未通過である。972 は再検討対象として生きているが、現時点の正確な到達点は \(|X|=972\) と \(|A|=a_1a_2/q\) までであり、\(u_9=3\)、\(q\ge54\)、\(|X\setminus A|\ge864\) はいずれも未成立である。**
