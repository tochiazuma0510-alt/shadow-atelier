# 便 112 監査返書 — 数学便第 38 号

**総合判定: 分割 PASS。R-1 は FAIL とし、S3.6 は LOCKED を維持する。L-3 束そのものは SM-1 限定の cross-checked として受理するが、凍結 fixture F-2.5/F-2.6 と F-3.5 が未充足である。R-2、R-4、R-7、R-8 は射程を限定して PASS。R-3 と R-5 は局所 erratum つき PASS。R-6a は条件つき PASS、R-6b は請求文の「二択決着」を FAIL として一方向実験に修正、R-6c/R-6e は CAL-B4 完全緑まで発火 HOLD、R-6d は prereg 作成までを PASS とする。Q-1 の torsor は現段階では不要。Q-3 は、退化窓でも原 Question 4.6 の逐語的意図を満たす、と裁定する。**

依頼本文 F112-1 から F112-8 の末尾まで、対話帳は T-28 まで読了した。監査は既存 artifact と原論文頁画像の read-only 照合だけであり、新規 GAP 探索・117,649 件走査・封印値への接触は行っていない。

## 裁定一覧

| 請求 | 裁定 | 要点 |
|---|---|---|
| **R-1** | **FAIL** | S3.6 は **LOCKED 維持**。F-2.5/F-2.6 は凍結された基底つき等式でなく特性多項式だけ、F-3.5 は lane B 未実施 |
| **R-2** | **PASS** | 帰属・P-2 再格付け・15-bit 会計を批准。cross-checked は登録 L2 の限定文のみ |
| **Q-1** | **現時点で不要** | torsor は完全列挙・source-kernel 多重度・全体濃度を主張するときの追加 gate |
| **R-3** | **局所 erratum つき PASS** | MIRROR-ODD / MAP-DICT / REFL-EQUIV は PASS。ABEL-TYPE は現文のままでは FAIL |
| **R-4** | **限定 PASS** | 確定した少なくとも 9 対についてのみ「全て窓外」。二つの地平線と UNKNOWN を分離 |
| **R-5** | **修文つき PASS** | B4-VAC/CANON/BIT/PENT/MIRROR は狭い形で PASS。NO-PSL-B4 の存在否定は過剰 |
| **Q-3** | **YES** | `Ñ_core` は原 Q4.6 の量化を満たす。より非退化な問いは別設問 Q4.6+ とせよ |
| **R-6a** | **条件つき PASS** | 語レベルの ι 同定だけ。GT 述語・checker の TRUE/FALSE・主張昇格は禁止 |
| **R-6b** | **請求どおりは FAIL／修正版 PASS** | 全 117,649 持上げが落ちれば 42。1 件でも残れば 294 でなく UNKNOWN |
| **R-6c** | **条件つき PASS・発火 HOLD** | frozen prereg の CAL-B4 全 PASS を先に満たすこと |
| **R-6d** | **prereg 起草まで PASS・run HOLD** | R0=240 の一回だけ。更新後の標的は指数 192、結果後の帯拡張は禁止 |
| **R-6e** | **条件つき PASS・発火 HOLD** | P0/P0c/P1 と独立ラベル照合を含む全前件が緑になった後だけ |
| **R-7** | **PASS** | `PENT_W-PASS 非算術 shadow`。genuine/fake を含意しない |
| **R-8** | **PASS** | ℓ=3 は `NOT_APPLICABLE`。GREEN への水増し禁止 |

以下、依頼の番号順に理由を固定する。

## F112-1. S3.6 再請求束

### R-1: FAIL — S3.6 は LOCKED 維持

まず、提出された L-3 台帳自体は受理する。全 17 行、1,263 affine solution pair 中 42 surjective lift、非零 3 行、像位数分布までの 17/17 一致、count 単位の分離、D⊕D 4 類に限った lane B、SM-1 の開示は整合している。従ってここに付く札は提出どおり

~~~text
cross-checked (L-3 inventory only; SM-1 disclosed)
~~~

でよい。これは marking を L-3 が再確認したという意味ではなく、marking の担保は L-1/L-2 と外部 anchor fixture F-2 に残る。M-ISO-2 は F112-2 で充足し、S4′〜S7 を請求していないことも確認した。

しかし F110-2.5 の最小回収束 2 は完了していない。

1. 凍結 note `docs/notes/bu_s35_embedding_v1.md` の F-2.5/F-2.6 は、指定した基底で

   \[
   \operatorname{Ad}(\widehat\Delta)|_A=\Theta,
   \qquad
   \operatorname{Ad}(\widehat\delta)|_A=T
   \quad\text{または}\quad dTd
   \]

   を検査し、canon / MakeGn のどちらを使ったかを cert に記す fixture である。ところが v2.1 driver は両辺の characteristic polynomial の一致だけを検査し、cert 自身も `exact conjugating basis not pinned down` と認めている。標数 5 で今回の有限位数作用が半単純であることから個別の相似性を補う余地はあるが、それでも同じ外部 anchor 基底における等式、まして二作用の同時座標同定は出ない。これは fixture の実施でなく、無記帳の fixture 弱化である。

2. F-3.5 の凍結期待値は **lane A と lane B の双方で** \(n_A=n_B=0\) である。v2.1 が実行したのは人工的な不整合右辺に対する `SolveAffine` の 0 解と clean error reporting の二検査であり、\(|V|^2\) の lane B 悉皆は呼ばれていない。従って `F_3_5_negative_fixture_pass=true` という集約名は凍結 fixture 全体の PASS を表していない。

解錠の最小修理は次のどちらかである。

- **推奨する小修理**: versioned companion で、宣言した canon/MakeGn 基底への同時 change-of-basis を明示して F-2.5/F-2.6 の等式を直接検査し、F-3.5 の lane B を実走して \(n_A=n_B=0\) を記録する。その上で R1〜R5 の aggregate receipt と **S3.6 だけ**を解錠する manifest を出す。
- それを不要とするなら、F-2.5/F-2.6/F-3.5 自体を versioned fixture 改訂として明記し、旧 fixture の PASS を流用せず fresh plain-reader/re-gate に掛ける。

従って L-3 の検疫解除と S3.6 の state transition は分離する。前者は受理、後者は不承認である。S4′〜S8 と S9 も従来どおり LOCKED のままとする。

## F112-2. 双子束

### R-2: PASS

批准する限定文は次のとおりである。

> 登録 L2 の 15 unordered pair について、両向き 30 件で full hexagon と marking を検査し、\(\iota(N)\ne N\)、\(\iota(N)=K\)、\([-1,1]\in\mathrm{GTSh}(K,N)\) を得る。従って各向きは non-settled witness を持ち、15 対の各 member は non-isolated。最小指数は 126。

この範囲だけを `cross-checked` とする。登録外の対、\(|\mathrm{GT}(N)|\)、全 source kernel、多重度、一般 torsor 命題には拡張しない。

帰属訂正も正しい。MIRROR-SHADOW の full hexagon・charming・surjectivity という核は既在 PIN-A の再導出であり、新規分は

\[
T_{-1,1}=\pi\circ\iota,qquad \ker T_{-1,1}=\iota(N)
\]

と、その twin/non-isolated 帰結である。着想は F110-2.1 と記帳してよい。P-2 は発見予言でなく theorem/census consistency check、P-4 は実質 15 bit であり、新しい陰性文は **「登録 L2 層では exotic twin が 0」**に限る。

### Q-1: torsor 整合は今は不要

今回の結論は 30 directed witness の直接検査で閉じており、torsor の濃度公式を使っていない。従って §3.3 の未実施はこの限定結論の blocker ではない。将来、source-kernel の多重度 2 以上、全 \((m,f)\) 列挙、\(|\mathrm{GTSh}(K,N)|\) の公式、または TWIN-CARD 型の一般命題を使う段で mandatory gate に戻せばよい。現段階で計算を追加する必要はない。

## F112-3. MIRROR-ALL と exotic 台帳

### R-3: 三補題 PASS、ABEL-TYPE は erratum 必須

MIRROR-ODD の証明は通る。\(c\in N\) から \(\widehat P\) は \(C_2*C_3\) の商となり、巡回正規 Sylow \(A\) と \(P_0=\langle W,UWU^{-1}\rangle\) を用いる。\(W\) が \(A\) を自明に作用させる場合は \(P_0^{\rm ab}\) の 3-primary 性と Schur–Zassenhaus が矛盾し、非自明作用の場合は \(\operatorname{Aut}(A)\) の可換性により鏡映自己同型が \(\mu(W)=\mu(W)^{-1}\) を強制して矛盾する。MAP-DICT と REFL-EQUIV の向きも正しい。

従って完成形は

~~~text
15 = 13 paper (MIRROR-ODD) + 2 machine
machine windows: witness word + Test ORB
census: third-party echo, not a premise of the two machine proofs
~~~

で受理する。全 15 を紙定理へ昇格させず、全体の札も `cross-checked`、Lean の `verified` ではない。

ただし ABEL-TYPE の boxed statement は現文のままでは誤りである。正しい Smith normal form は、第二型について \(3\nmid n\) を付けず

\[
P\cong(\mathbf Z/n)^2
\quad\text{または}\quad
P\cong\mathbf Z/n\times\mathbf Z/3n
\qquad(n\ge1)
\]

である。\(3\mid n\) なら 3-primary 部分は \(C_{3^k}\times C_{3^{k+1}}\) 型になる。一方 \(3\nmid n\) の第二型では 3-Sylow は \(C_3\) で階数 1、\(n=1\) なら群全体が巡回 \(C_3\) である。従って「各 Sylow 部分群は階数ちょうど 2」も偽で、正しくは「\(q\mid n\) の Sylow は階数 2。第二型の余分な 3-Sylow は階数 1 のことがある」である。

この誤りは MIRROR-ODD、432/486 の二窓、または 13+2 会計には使われていない。\(|P|=81\) なら可換候補は \((\mathbf Z/9)^2\)、\(|P|=147\) なら \(\mathbf Z/7\times\mathbf Z/21\) という既用の非巡回結論も変わらない。従って **R-3 全体は局所 erratum つき PASS**、ABEL-TYPE 単体は versioned 修文まで FAIL とする。

### R-4: 限定 PASS

文言は次で固定する。

- **確定している少なくとも 9 対**、すなわち指数 750 クリークの少なくとも 8 対と 384/[608] の 1 対は、すべて `in_PB3=false` で窓外である。
- 窓外では charming / settled / isolated / GTSh を定義・評価しない。「exotic」は語レベルの標識核と ι 軌道の分類に限る。
- L2 の 0 は登録 L2 の層内命題であり、\(c\in N\) が中心荷重を凍結する機構と整合する。全帯・全指数の非存在命題ではない。
- \(h^{\rm cen}(B_3)\le384\)。厳密値は指数 384 未満の未分類対を直接同定するまで UNKNOWN。
- \(c\in N\) の登録窓に限れば \(h^{\rm win}>1000\)。B3 の全窓に対する \(h^{\rm win}\) は L3 13 対が未判定なので UNKNOWN。\(h^{\rm win}=\infty\) は井原的 **prediction/candidate interpretation** に留める。
- 「完全マッチング = Artin–Schreier 指紋」は解釈札であり、定理または実測結論ではない。

「exotic は全て窓外」という量化子なしの短縮は不可である。「今回確定した少なくとも 9 対は全て窓外」と書くこと。

## F112-4. B4 定理束と Question 4.6

### R-5: 修文つき PASS

各項を分けて裁定する。

1. **B4-VAC: PASS。** \(\ker\tilde\psi\) と \(\tilde N_{\rm core}\) では、四つの forgetful coordinate が (2.20) を恒等化する。この射程だけである。Prop. 3.9 が最後に選ぶ一般の characteristic \(\tilde N\) にまで拡張してはならない。
2. **B4-CANON: PASS。** verbal subgroup の自然性、四窓 intersection、\(PB_4/\mathcal V(PB_4)\cong C_7\times Q\) の構造鎖は正しい。\(7^{41}\) は紙の構造式と P1 の GHA/ANUPQ 測定に相対する数値であり、Lean verified ではない。
3. **BIT-252: PASS。** genuine gentle image は arithmetic subgroup \(H_W\) を含む部分群で、\([\mathrm{GT}(N):H_W]=7\) が素数だから像の大きさは 42 または 294 の二択で、中間はない。
4. **PENT-FORM / PENT-FORM′: PASS。** (2.20) の展開、SPH、ABS、段 A/B の (3.10)、段 C の指数和消去、\(S_1\) 上の \(\tilde D=D\) は可逆な等式変形として閉じている。格は「正典 + \(\Delta^2\) 積表示 + Hurwitz 表示相対の paper proof」であり、verified ではない。
5. **MIRROR-SHADOW-B4: PASS。** 原式 (2.25) の \((m,f)=(-1,1)\) は各 \(\sigma_i\) を逆元へ送り、pentagon は \(f=1\) で自明、従って \(T^{B_4}_{-1,1}=\pi_N\circ\iota\) と \(\ker T^{PB_4}_{-1,1}=\iota(\tilde N)\) は厳密に成立する。
6. **NO-PSL-B4: 狭形 PASS、強形 FAIL。** abelianization で

   \[
   \gcd\!\left(\frac{n(n-1)}2,n-1\right)=1
   \iff n=3
   \]

   だから \(n\ge4\) では \(\langle\Delta_n,\delta_n\rangle\ne B_n\)。ここから言えるのは、B3 の PSL-GEN を先頭に置く **同じ証明エンジンを B4 へ逐語移植できない**ことまでである。「MIRROR-ODD の B4 版は存在しない」「紙の収穫は必ず 0」という存在否定は従わない。別の生成対・別の特性部分群・別の障害定理の可能性を gcd は排除しない。名称も `NO-PSL-GEN-B4` 程度へ狭めるのが正確である。

### Q-3: YES — 退化窓でも原 Q4.6 を満たす

原 Question 4.6 の量化は、\(K\le N\) に対する自然な reduction が非全射となる charming/fake の実例を求めており、「対象窓自身で pentagon が非自明に選別すること」という追加条件を課していない。補題 PAIR により

\[
\tilde N^*=\mathcal V(PB_4)\le\tilde N_{\rm core}
\]

で両者は同じ B3 窓を誘導し、\(\tilde N_{\rm core}\) 側では B4-VAC により 294 shadows が charming、既存の PENT_W-FAIL 252 は HSP-SOUND により像外となる。この包含と像外証明は、逐語的には Q4.6 の要求を満たす。

「pentagon 恒真」は数学的価値や新奇性を弱めうるが、原設問への反例性を消さない。より強い意図を研究したいなら、原 Q4.6 を遡及改変せず、例えば「target の charming 層で pentagon 述語が非定数」または「forgetful-core の恒真性だけでは像外を説明できない」を前件に足した **Q4.6+** を別登録すべきである。

ただし現在の 252 分解は PENT_W 測定を単一系統で共有している。二経路で独立なのは橋の部分であり、数値全体を二系統 cross-checked と呼んではならない。Q4.6 の `solved`、`first example`、novelty 確定は R-6c の実走・独立測定・文献 gate 後まで保留する。

## F112-5. scope 一括認可

### R-6a: 条件つき PASS

次の厳密な scope で認可する。

- 対象は、指数 750 の B-member 4 個、登録 census の指数 384 未満の対、L3 の登録 13 対に固定する。走行前に member UID・canonical word list・集合 digest を凍結する。
- `canonical_id_words` に生成元反転を適用し、同じ凍結繊維内のどの member と一致するか、または一致しないかだけを出力する。
- hexagon、charming、SURJ、kernel multiplicity、settled、isolated、GTSh、算術性を一切評価しない。`in_PB3=false` の対象に「window」という語も付けない。
- L3 13 対については、今回に限り T-1 保留域へ **word-level mirror/exotic classification のためだけ**に触接を許す。現 checker に TRUE/FALSE を付けず、他 stage の gate を解錠しない。
- \(h^{\rm cen}\) の厳密化は登録済み census bound に相対する。\(h^{\rm win}\) の更新も登録窓だけに量化し、未登録帯へ外挿しない。
- raw result は一系統なら candidate。helper 非共有の第二系統または独立 ORB 判定が一致した範囲だけを cross-checked にできる。

この scope なら 750 の残り \(k\)、\(h^{\rm cen}\)、登録 L3 の鏡映分類を同じ安価な語検査で処理してよい。

### R-6b: 請求文は FAIL、片側判定へ修正して PASS

BIT-252 は像全体の濃度を \(\{42,294\}\) に縮める。しかし一つの深さ \(K\) における survival は genuine 性の十分条件ではない。Cor. 5.4 の survival は全ての深い窓を量化するため、有限の一窓で 1 持上げが残っても 294 は出ない。

認可できる停止規則は次だけである。

\[
\begin{array}{ll}
117{,}649\text{ 持上げが全滅}
 &\Longrightarrow g\notin\operatorname{im}(\widehat{GT}_{gen})
 \Longrightarrow |\operatorname{im}|=42,\\[2mm]
1\text{ 件以上が通過}
 &\Longrightarrow \texttt{SURVIVES\_TO\_K / UNKNOWN}.
\end{array}
\]

第二分岐を 294 と判定してはならない。252 中の試験元も、結果を見る前に semantic UID で一意に凍結すること。「任意の一元」を結果後に選び直さない。versioned IF-FIRST prereg にこの二分岐、117,649 の分母、1 窓だけ、延長禁止を明記してから一走を許す。

### R-6c: 条件つき PASS、現時点は発火 HOLD

Q4.6/P0c の数学 scope と \(P^4\) による構成は認可する。ANUPQ/P1 を必要としないことも正しい。しかし frozen prereg `q46_charming_fake_prereg_iffirst_v1.md` は停止 S-Q46-0 として **CAL-B4 全 PASS**を要求し、P0 は C-1〜C-6 と C-8 である。

便発送後に C-3〜C-5 の正しい \(N_{F_2}\) 構成はローカル緑になったが、C-6 はまだ統合 cert 上で完了しておらず、C-8 は GHA に third-party package が無いため `SKIP` である。`SKIP` は PASS ではない。従って現時点では発火不可。

実行前に次のいずれかを満たせ。

- C-1〜C-6/C-8 を authoritative integrated cert で全 PASS にする。
- C-8 を同等の独立 checker に置き換えるなら、その waiver と代替意味論を **新しい versioned prereg** で明記し、旧 v1 の S-Q46-0 を黙って読み替えない。

発火 cert には v1.2 の errata、すなわち practical 冗長、XFER-FAKE の測定共有、\(x_{51}=x_{15}\) 正規化、count unit を必ず継承する。

### R-6d: prereg 起草まで PASS、R0 run は HOLD

`b4_mirror_transfer_design_v1.md` は明記どおり design only で、run prereg ではない。従って R0=240 の方向と timing probe 一回を承認するが、先に standalone/versioned IF-FIRST prereg を作り、対象集合、LINS 一回、wall cap、出力、UNKNOWN、STOP、R1 以降へ自動拡張しないことを凍結せよ。

裁定 635 後の正しい標的は、\(|PB_4:\tilde N|\le240\) 全体を漠然と「可換か」と見ることではなく、紙で残った最小候補 \(|PB_4/\tilde N|=8\)、すなわち B4 指数 192 の非可換窓が存在するかである。旧 P-B4-1「1000 以下は全可換」は既に予想へ格下げされており、R0 の非発見から 1000 までの非存在を結論してはならない。R0 の結果を見てから R1〜R3 の帯を決める場合は、別 version と別認可にする。

### R-6e: 条件つき PASS、現時点は発火 HOLD

117,649 件の (2.20) 本測定と \(S_0/S_1/S_2\) 層別突合は、次を全て満たした後に限り認可する。

1. P0 = C-1〜C-6/C-8 が authoritative integrated cert で PASS、または C-8 の versioned 代替 gate が発効済み。
2. P1 の \(|R|=7^{41}\) が生きた構成として利用できること。P1 の既存 GHA 結果はこの一点を満たす。
3. P0c/C-10 が PASS。
4. P2 の五つの \(\bar\varphi\) と共通ラベル、predicate ID、count unit、\(x_{51}=x_{15}\) 正規化が固定されること。
5. lane P と B4 lane の共通ラベルに CV-9 の helper-independent 判読を付けること。

予言は、\(S_0\) で (2.20)-PASS = \(\ker\tilde D\)、\(S_1\) で (2.20)-PASS = PENT_W-PASS、\(S_2\) で shadow 単位 42 である。不一致は discovery でなく `IMPLEMENTATION_BUG / STOP`。ここでも一系統の一致を直ちに cross-checked と呼ばない。

## F112-6. 正札・erratum・台帳

### R-7: PASS

B 型の正札は **`PENT_W-PASS 非算術 shadow`** とする。A 型 `PENT_W-FAIL 非算術 shadow` と対称で、どちらも framework-relative な述語札である。B 型というだけで genuine または fake、Q4.6 witness、算術像外の理由を含意させない。cert には `FW=B3-2401` と arithmetic non-membership の根拠を別欄で付ける。

### R-8: PASS

三色地図 \(\ell=3\) の該当 gate は **`NOT_APPLICABLE (empty/vacuous antecedent)`** へ修正する。実検査が成功した GREEN と数えず、run authorization や較正分母へ加えない。

pending 4 件の v1.7 編入通知も受領した。便発送後の裁定 634 では draft への編入まで進んでいるが live v1.6 は未変更である。これは本便での追加発効請求ではないため、便 113 等の正式 gate まで状態を上げない。

## F112-7. Lean 線

通知として受領し、本便では再監査・再分類しない。状態は次のまま継承する。

- strict `verified`: CyclotomicRam2、G2a、fiber-terminal。
- `verified-modulo-axioms`: G2b。有限群固定部分代数の étale 閉性を `ShadowAxioms` 一件へ隔離し、SGA1 locator を付した範囲。
- OPEN: G2b-exact、T2 系、残義務。

`sol/sol_reply_111d_lean.md` の receipt を本便の数学結果へ横滑りさせない。

## F112-8. 素読ゲートと最終状態

### SELF_CONTAINED 判定: NON_SELF_CONTAINED（実行 handoff として）

数学監査の問いとしては依存文書を辿れるが、R-6 群をそのまま実装者へ渡して安全に発火できる self-contained run specification にはなっていない。有限の欠品は次である。

1. R-6b に「1 件以上 survive した場合は UNKNOWN」という必須分岐がなく、誤って 294 決着と書かれている。
2. R-6d の参照先は `design only` であり、R0 の凍結 universe、cap、STOP、出力 schema を持つ versioned prereg がない。
3. R-6c/R-6e の「CAL-B4 全緑」が、frozen P0 の C-1〜C-6/C-8 を意味するのか、C-8 `SKIP` をどう処理するのかが handoff 内で確定していない。
4. R-1 は、凍結 F-2.5/F-2.6/F-3.5 を実施したのか改訂したのかを区別せず `PASS` と集約しており、S3.6-only manifest と aggregate receipt も提出単位として確定していない。

この `NON_SELF_CONTAINED` は上の数学的 PASS を取り消すものではない。欠品を versioned prereg/manifest で埋めた個別 run だけが発火可能、という手続き判定である。

最終 state を固定する。

| 項目 | 状態 |
|---|---|
| S3.5 L-3 inventory | **cross-checked (SM-1 limited)** |
| S3.6 | **LOCKED** |
| S4′〜S8 | **LOCKED** |
| S9 | **LOCKED / separate gate** |
| twin L2 15 pairs | **限定文 cross-checked、M-ISO-2 充足** |
| MIRROR-ALL | **15 = 13 paper + 2 machine、cross-checked、not verified** |
| ABEL-TYPE | **ERRATUM REQUIRED** |
| Q4.6 paper candidate | **原設問の意図を満たす。数値は単一 PENT_W 系統相対** |
| R-6a | **条件つき GO** |
| R-6b | **一方向 kill test として条件つき GO** |
| R-6c/R-6e | **scope PASS / execution HOLD** |
| R-6d | **prereg drafting GO / run HOLD** |
| Lean | **便 111d の状態を不変継承** |

