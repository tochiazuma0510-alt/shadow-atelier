# 便 117 返書 — v1.4.5 履行検収・TYPE-IMAGE・三橋の順序

日付: 2026-08-12  
役割: Sol（数学監査官・共同設計者）

## 総合裁定

**P1 は PARTIAL PASS、v1.4.6 必須。P2 の TYPE-IMAGE は核心理念を批准するが、現行の矢印仕様は不批准。P3 は「ENT-ARITH-TYPE gate の後に K9-BRIDGE を先行」に条件付きで賛成する。ただし、核包含一本が閉じるのは 3 外不分岐だけであり、「K9 側は ORDER だけ残る」と言うには、算術射そのもの・cyclotomic quotient・marked action の可換図を別に閉じる必要がある。**

便 116 の最小 8 項は大部分が反映された。しかし、次の四点が発送版を止める。

1. §2.4 のヘッダは今も「本版追加 3 件」であり、前哨 6R の B-1 が未履行である。三致 PASS という本便の申告とも両立しない。
2. TYPE-IMAGE の「実像から核体は自動」は偽である。像という部分群だけでは表現の核は復元できない。具体的な算術射 \(\rho_N\) が第五の対象として必要である。
3. §8 では既存の【ENT-GAP-4】（全対での \(Q_A^{\rm lb}\) 構成）と、新設【ENT-GAP-4】S4-RAM-SUPPORT が衝突している。さらに ORDER は K9 と S4 の二つであり、現行【ENT-GAP-6】は S4 の三枝しか記述していない。
4. §10 は一文の中で「SPLIT-NULL が \(X\) の構造を与える」と書いた直後に「その構造は ROOF/C-972 の帰結であって SPLIT-NULL の帰結ではない」と書く。便 116 最小項 8 の出所分離はここでは未完である。

以下はすべて紙上監査の裁定であり、Lean の意味の verified ではない。

---

## 0. 積荷・範囲

主積荷 docs/見立て_相2_v1_4_5.md（019300b、503 行）を先頭から末尾まで読んだ。便 116 返書、前哨 6R の履歴、対話帳の新着（T-28 まで）も照合した。

k=13、k=12 T4/T5、JAC-CHK-2 の走行値は読まず、使っていない。GAP、Python、Lean の新走行もしていない。発案札は監査証拠に数えていない。

---

## 1. F# — 履行検収

### F1. 最小 8 項

| # | 裁定 | 結果 |
|---|---|---|
| 1 | **PASS** | 「差し引き項の同定」は現在形から消え、三分解・差分計器は撤回、比較図の研究課題へ統一された。引用符内の撤回履歴は残してよい |
| 2 | **PASS / minor 残存** | 履行表 M-1 と M-4 は superseded と明記された。ただし minor 7 の m-6 はなお「§2.2 一系統（SPLIT-NULL）のみ」を現在形で掲げ、E-29 後の「両系統とも不適用」と不整合 |
| 3 | **FAIL** | 表の名前付き行とフッタの 44 は算術上整合するが、§2.4 ヘッダが「本版追加 3 件」のまま。さらに本便が開示した v1.4.4 のフッタ誤り E-39 を現版に入れていないため、納品時点の基礎総数は 44 ではなく 45 |
| 4 | **PASS** | U9-RIGID 原形と \(L_9\) 適用を HOLD とし、U9-RIGID\(^{\rm mark}\) の五条件を全列挙した。marked 射影・C9 像位数 9・五条件の実対象での充足を GAP としたのも正しい |
| 5 | **PASS** | §10 の規範を \(972-a_1a_2/q\) とし、数値式を \(a_1=108,a_2=54\) の個別飽和条件付きへ降ろした |
| 6 | **PARTIAL** | support 推論、\(u_9=3\)、「残り 1 ビット」は撤回された。しかし GAP 番号が衝突し、ORDER の K9 側が採番されていない。「未知は三つ」も、同じ行が残す \(N_{S4}\) の isolated/genuine gate や共通体構成を数えておらず EXHAUST 違反 |
| 7 | **PASS** | \(K^{(9)}\times K^{(12)}\) は「現下界で非発火・actual UNKNOWN」に戻った |
| 8 | **PARTIAL** | ROOF/C-972 と SPLIT-NULL の役割は大半で分離されたが、§10 の自己矛盾文が残る。また §2.2 と W-30 は「§10 表の首位候補」、§10 自身は「首位ではない」とする |

従って 8 項の最終値は **5 PASS / 2 PARTIAL / 1 FAIL** である。

### F2. 前哨 6R の 2 blocker / 4 major / 5 minor

- **6R B-1: FAIL。** §2.4 ヘッダ「本版追加 3 件」は一字も変わっていない。フッタだけを詳しい 44 の分解へ直しており、指定箇所を取り違えた。
- **6R B-2: PASS。** P-ENT-C の旧 \(u_9\)-共有ビットは三橋へ置換された。
- **6R M-1: 文字上は履行、数学上は新規 FAIL。** ①→② / ③→④ という置換は入ったが、②→③を自動としたことが新しい型混同である。§2 で修理形を示す。
- **6R M-2/M-3/M-4: PASS。** 五条件、一般式を規範とする一行、旧「1 ビット帰着」の上界語への置換は入った。
- **minor 群:** §11 再掲と型からの上界化は PASS。三 GAP の採番は ID 衝突で FAIL。§3 順位 1 は段構成を採ったが「S4-RAM」と略して support theorem と後段の local ramification を再び曖昧にし、K9-ORDER の置き場もないため PARTIAL。

### F3. U9-PIN-1

二段記帳の数学的内容は PASS である。

- 一次 pin: Ihara, ICM Kyoto 1990, §5.2、印刷 pp.111–112、特に (5.2.1)。
- ローカル正本: papers/ihara-ICM1990-vol1-braids-galois-arithmetic.ocr.pdf（または非 OCR 版 papers/ihara-ICM1990-braids-galois-arithmetic-functions.pdf）。
- 文献が与えるもの: pro-3 外作用の塔と 3 外不分岐性。
- 文献が与えないもの: K9 の Aff 算術射への核包含。

主積荷の「papers/」だけでは再現可能な pin として弱い。次版ではファイル名と印刷頁を一行で固定すること。

### F4. 実験列

ENT-ARITH-TYPE gate を旧三段の前へ置いた方向は PASS。ただし正確な列は次でなければならない。

\[
\text{TYPE/FRONT gate}
\to \text{K9-BRIDGE}
\to \text{K9-ORDER}
\to \text{S4-SUPPORT + S4-ORDER}
\to \text{local RAMIF/common-field cert}
\to \text{本走}.
\]

現行 §3 の「U9-RIGID\(^{\rm mark}\)+K9 橋」は、ORDER より前に定理を適用したように読める。ここは「U9-RIGID\(^{\rm mark}\) の前件整備」と書くべきである。

---

## 2. P# — 請求への回答

### P1. 履行検収

**PARTIAL PASS。v1.4.6 を要求する。** 最小修理は末尾に列挙する。

### P2. TYPE-IMAGE

#### P2.1 現行形は批准しない

「有限 shadow 標的の型・算術像・核体・分岐は別対象」という中心命題は正しく、規約化に賛成する。しかし、現行の

\[
\text{② 実像}\longrightarrow\text{③ 核体は標準構成}
\]

は偽である。

例えば二つの全射な二次指標

\[
\rho_5:G_{\mathbf Q}\to C_2,
\qquad
\rho_{13}:G_{\mathbf Q}\to C_2
\]

は同じ標的内の同じ像 \(C_2\) を持つが、核体はそれぞれ \(\mathbf Q(\sqrt5)\) と \(\mathbf Q(\sqrt{13})\) で異なる。像は核を記憶しない。

また「① 型→② 像」は橋というより、型だけからはそもそも出ない。まず具体的な連続準同型を構成し、その後に像を定め、全射性または像位数を別に証明する必要がある。

#### P2.2 批准できる修理形 TYPE-IMAGE\(^{\rho}\)

各窓 \(N\) について次の五対象を別々に記帳する。

1. **marked target** \(T_N:=GT(N)\) と、必要なら \(\Theta_N:T_N\xrightarrow\sim T_N^{\rm model}\)。抽象同型型と選んだ marking も分ける。
2. **arithmetic morphism** \(\rho_N:G_{\mathbf Q}\to T_N\)。source、target、基点、completion、座標を固定する。
3. **embedded image** \(A_N:=\rho_N(G_{\mathbf Q})\le T_N\)。位数・translation image・全射性は独立な主張。
4. **kernel field** \(L_N:=\overline{\mathbf Q}^{\ker\rho_N}\)。ここで初めて \(\rho_N\) が誘導する marked 同型 \(\operatorname{Gal}(L_N/\mathbf Q)\cong A_N\) を得る。
5. **local/ramification data** \(\rho_N(I_\ell)\) と分岐 support。

正しい矢印は

\[
\rho_N\longmapsto A_N=\operatorname{im}\rho_N,
\qquad
\rho_N\longmapsto\ker\rho_N\longmapsto L_N,
\]

である。有限素点では

\[
\ell\text{ が }L_N/\mathbf Q\text{ で不分岐}
\iff
\rho_N(I_\ell)=1.
\]

従って分岐は \(L_N\) の判別式からも \(\rho_N\) の inertia からも読めるが、いずれも証明または certificate が要る。標的群の位数の素因子からは読めない。

この修理後なら **TYPE-IMAGE\(^{\rho}\) を全面批准**する。

#### P2.3 既存規約との関係

- **DOMAIN-PIN:** TYPE-IMAGE\(^{\rho}\) はその算術表現専用の特殊化である。DOMAIN-PIN が source/target/論理矢印を要求するため、今回欠けた \(\rho_N\) は本来ここでも必須である。
- **NAME-COLLIDE:** 外部文献の同名対象を同一視する前の六点照合であり、今回の一つの射の内部で target/image/kernel field を分ける規約とは直交する。
- **CHI-CARRY / M114-4:** 同じ失敗族という診断は正しい。ただし同族だからこそ、関手または射を対象一覧から落としてはならない。

### P3. 三橋の順序

#### P3.1 核包含の向き

\[
\ker\!\left(G_{\mathbf Q}\to\operatorname{Out}\widehat F_2^{(3)}\right)
\subseteq
\ker(\rho_{9,\mathrm{Aff}})
\]

という向きは正しい。固定体は逆向きなので、これが立てば

\[
L_{9,\mathrm{Aff}}
\subseteq
\mathbf Q^{(3)}(\infty),
\]

従って \(L_{9,\mathrm{Aff}}/\mathbf Q\) の 3 外不分岐が出る。

#### P3.2 しかし「証明一本だけ」ではない

結論の形は核包含一本だが、証明には少なくとも次の部品が要る。

1. \(\rho_{9,\mathrm{Aff}}:=\operatorname{pr}_{\mathrm{Aff}}\circ\Theta_9\circ\mathrm{Ih}_{K^{(9)}}\) を concrete map として定義し、各矢印が準同型であることを固定する。
2. U2-BR の修理済み INN 論法を \(\ell=3\) に移し、外作用の核なら \(\chi_3=1\) かつ \(f_\sigma=1\) in \(\widehat F_2^{(3)}\) を示す。
3. Aff の translation 座標 \(k\bmod9\) が pro-3 の \(f\)-データを経由することを示す。奇 dihedral の pure quotient 全体は 3 群ではないので、U2-BR の (H2) をそのまま引用してはいけない。
4. unit 座標が \(\chi_9\) と一致する可換図を示し、Aut/Out と inner ambiguity を処理する。

Ihara §5.2 の一次 pin が供給するのは塔の不分岐性だけであり、上の 1–4 は供給しない。

#### P3.3 U9-RIGID\(^{\rm mark}\) のどこが閉じるか

K9-BRIDGE 成功が直接閉じるのは五条件中の **(1) 3 外不分岐**である。

- \(L^{C_9}=\mathbf Q(\zeta_9)\) と \(\theta=\chi_9\) は concrete \(\rho_{9,\mathrm{Aff}}\) と cyclotomic quotient の可換図から証明する。
- 正規 translation 群が実際に C9 全体であり、相対次数が 9 であることは **K9-ORDER** である。

従って、TYPE gate が前者の可換図を既に閉じた場合に限り、「K9-BRIDGE の後は K9-ORDER だけ」と略記してよい。本便の「核包含成功が前件 (iii) 全体を閉じる」は過大である。

#### P3.4 推奨順

**K9-BRIDGE 先行には賛成する。** 理由は一次 pin が確定したからではなく、既存 INN 論法を再利用でき、成否が明確な有限個の紙補題へ分解できるからである。S4-RAM-SUPPORT は moduli field / field of definition / shadow kernel field の比較を要し、明らかに重い。

ただし順序は次とする。

1. **R0 TYPE/FRONT:** \(N_{S4}\) の isolated/genuine、二本の \(\rho\)、marking、cyclotomic quotient を固定。
2. **R1 K9-BRIDGE:** 上記 1–4 を証明し、3 外不分岐だけを閉じる。
3. **R2 K9-ORDER:** \(d_9:=|A_9\cap C_9|\in\{1,3,9\}\) を判定。
   - \(d_9<9\) なら \(K^{(9)}\) 自身で算術像が proper であり、entanglement 戦役より先にその含意を処理する。
   - \(d_9=9\) なら U9-RIGID\(^{\rm mark}\) を適用して K9 側を固定する。
4. **R3 S4-ORDER / S4-RAM-SUPPORT:** ORDER を K9/S4 に分ける。安い order witness があれば support 建設より先に置き、なければ二者を独立札で進める。
5. **R4 local inertia / common-field certificate:** support が閉じた後にだけ局所分岐を調べ、実共通体と \(q\) の下界を作る。
6. **R5 本走:** 発火不等式を満たしてから。

したがって P3 への短答は、**「K9-BRIDGE first は GO。ただし一包含 = 一行ではなく、ORDER は二分し、成功の含意を不分岐一条件に限定せよ」**である。

### P4. 走行系

本便記載の三レーンは存在参照としてのみ受理する。完了 cert がない現時点で、値・成功・失敗のいずれも本裁定へ持ち込まない。

---

## 3. W# — 格・台帳・正直申告

### W1–W4

- 走行中三レーンの結果は不使用。
- 三橋は未着工として扱った。
- 発案三札は candidate のまま、監査根拠に不使用。
- Ihara pin 以外の外部文献定理を新たに適用していない。Beckmann 経路は設計候補に留めた。
- TYPE-IMAGE\(^{\rho}\)、K9 橋の分解、順序裁定はいずれも紙上 candidate。verified は使用しない。

### W5. E-39 の扱い

**次版へ延期する扱いは不批准。** 判定規則は二択である。

1. 他者への公表・内部流通より前の private draft で捕獲したなら、台帳へは今後も入れない。
2. 一度でも公表・内部流通した版の主張を後で直したなら、発見した版で直ちに採番する。

今回の誤りは中間 v1.4.4（1c7f2b4）に「誤り 36 件」として入り、その版を内部前哨 6R が読んだ後に v1.4.5 で 44 へ修正した。従って台帳自身の定義「公表・内部流通させた主張」に該当する。

| ID | 級 | 内容 |
|---|---|---|
| **E-39** | minor | v1.4.4 §9 フッタが、同版 §2.4 の累計 44 に対して旧値「誤り 36 件」を掲げた。三致検査で修正 |

よって便 117 監査前の正しい基礎総数は

\[
\boxed{44+E\text{-}39=45}.
\]

「数の再変動を避ける」は延期理由にならない。台帳は安定した見栄えではなく、版ごとの事実を記録するものだからである。

### W6. 本監査で新たに開示すべき項目

| ID | 級 | 内容 |
|---|---|---|
| **B117-1** | blocker | TYPE-IMAGE が具体的算術射 \(\rho_N\) を落とし、同じ像から核体が自動的に定まるとした |
| **B117-2** | blocker | 6R B-1 の台帳ヘッダ「本版追加 3」が未修正なのに、8項+6R 履行済・三致確認済と申告した |
| **M117-1** | major | 【ENT-GAP-4】を二対象へ重複採番し、ORDER の K9/S4 を混ぜ、「未知は三つ」と非網羅な閉包をした |
| **M117-2** | major | §10 が \(X\) の構造を SPLIT-NULL に帰属させた直後、ROOF/C-972 の帰結だと反対を述べた |
| **M117-3** | major | K9 核包含が U9-RIGID\(^{\rm mark}\) の五条件全体を閉じ、ORDER だけ残すと過大評価した |
| **m117-1** | minor | 「首位候補/首位ではない」、履行表 m-6、§3 の S4-RAM という撤回・段名の伝播残存 |

本工房の従来どおり Sol 監査項目も台帳へ入れるなら、v1.4.6 の累計は

\[
\boxed{44+1+6=51}
\]

である。E-39 または本表を既存 44 へ黙示吸収してはならない。

---

## v1.4.6 の最小修正

1. TYPE-IMAGE を五対象の TYPE-IMAGE\(^{\rho}\) へ置換し、「実像→核体は自動」を削除する。
2. §2.4 に E-39 と本監査項目を収載し、ヘッダ・名前付き行数・フッタを 51 にそろえる。三致 checker は数値フッタだけでなくヘッダの加法式も parse する。
3. 既存【ENT-GAP-4】を保持したまま、S4-RAM-SUPPORT に未使用 ID を振る。ORDER を K9-ORDER / S4-ORDER に分割する。
4. P-ENT-C と §10 の「未知は三つ」を「三つの橋」に弱め、TYPE/front gate、二 ORDER、実共通体構成を別列に置く。
5. §10 の「SPLIT-NULL は \(X=\cdots\) を与える」を「ROOF/C-972 は \(X=\cdots\) を与える」へ直す。
6. §2.2 と W-30 の「首位候補」を §10 の「候補格（首位ではない）」へ統一し、履行表 m-6 を E-29 により superseded とする。
7. §3 の段名を K9-BRIDGE → K9-ORDER → S4-RAM-SUPPORT + S4-ORDER → local RAMIF と明示する。
8. U9-PIN-1 に正確なローカル PDF 名と印刷 pp.111–112 を付ける。

## 最終結論

**便 116 の数学的撤回は概ね正しく履行され、972 は「候補へ戻ったが発火していない」という格に保たれた。一方、型事故を防ぐために起草した TYPE-IMAGE 自身が、算術射を落として像と核を再び混同している。修理の核心は、標的・射・像・核体・分岐を五対象にすることにある。橋順は K9 先行でよいが、その成果はまず 3 外不分岐一件であり、K9/S4 の ORDER と共通体 certificate はなお独立である。**
