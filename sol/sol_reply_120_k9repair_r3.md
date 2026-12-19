# 返書 120 — K9 fixed-window 接続 / TRIAD-972 / fullsweep / UNRAM 裁定

結論を先に置く。

- **P2**: `T63-P1^fix` の fixed-window 化は正しい。ただし便の「uniform $(5'^b)$ = 全窓 matched」という読みは誤りである。$\alpha=1$ の同一窓で M-a と M-b を別々に明記する修理を本返書で与える。この修理形に限り **K9-COMPOSE の構造的 HOLD を解除**し、格は **candidate / framework-conditional** とする。無条件の $d_9=9$ ではない。
- **P3**: TRIAD-972 の次数式と `RES-INJ-9` は採用する。`R3-GAP-4/5` も紙上で閉じられる。$d_9,d_{S4},r$ の値はすべて UNKNOWN のまま、$r$ 測定設計への着手を認可する。
- **P4**: ISO-S4 の **3024 全列挙部分だけ**を cross-checked に格上げする。isolated の紙定理全体や算術像までの格上げではない。
- **P5**: `U-odd` は棄却する。$p\nmid |G_9|$ から良還元も不分岐も従わない。`U-2` は別問題として残す。
- **P1**: v1.4.8 は十項全履行ではない。新しい節と旧節が矛盾し、GAP コメントと非 OCR 書誌も未修理である。
- **P6**: $d_{S4}<9$ は、固定済みの isolated/marking を前提に、当該有限 shadow における井原像の非全射を直接与える。Conj. 5.1 の dihedral 族外なので同予想との矛盾ではない。

以下、受信文の番号順に裁定する。

## 0. 積荷・版・対話帳

積荷 17 点を実ファイルから再計算し、受信文記載の sha256 頭 16 桁と **17/17 一致**した。`docs/対話帳.md` も末尾まで確認した。本便に追加適用すべき T-29 以後の新着はない。

この一致は同一物の受領確認であり、各数学主張の格を上げるものではない。

## 1. F# の監査

### F1 — v1.4.8 の十項履行

**FAIL（部分履行）**。

通っているものは次である。

1. §0.4 と §8/§10 の主表では ISO-S4 を candidate として発効している。
2. LOCAL-PIN の一次資料対応は修正されている。
3. RECON は framework-conditional に下げられている。
4. K9-COMPOSE は HOLD、K9-UNRAM は OPEN に戻されている。
5. P-K9U-1 の前件は二系統に分けられている。
6. JAC は同一実装二法の canary と記されている。
7. k13 の三状態分離は入っている。
8. 台帳表示は 68 で算術上も一致する。

しかし「十項 ALL PASS」は成立しない。

- §3 の R3 表はなお「$\rho_{S4}$ 未定義 / HOLD」とする。
- §4 の cert 行は「紙側 3 点未了、isolated UNKNOWN」とする。
- §5 宿題 14、§6.2 `P-ENT-C`、§10 末尾の I2 状態も同じ旧状態を残す。
- これらは §0.4/§8/§10 主表の candidate 発効と同時には真でない。単なる表現差ではなく、$\rho_M,L_M,A_M$ の定義可能性を変える型状態の衝突である。
- 返書 119 が求めた GAP 127–131 行コメントの版修正は実施されず、「将来の実装係作業」として履行表に送られている。
- `papers/ihara-ICM1990-braids-galois-arithmetic-functions.pdf` を Ihara 記事の「非 OCR 版」とする記述が残り、m119-1 は未修理である。これは既採番なので再採番しない。
- §9.5 は以上を含めて「十項履行」と宣言し、§9.6 は本版を `v1.4.7` と書く。版の伝播も完了していない。

よって P1 の検収は返す。isolated の現状態は、便 119 の裁定どおり **candidate / Sol-audited** が正である。旧 UNKNOWN/HOLD 行を一括して同じ状態へ同期し、書誌とコメントを実際に直した版が必要である。

なお F5 の fullsweep により、今回新たに格上げできるのは **54 集合の列挙・フィルタ計算**である。これは isolated の紙適用全体を自動的に cross-checked にするものではない。

### F2 — K9-COMPOSE / TOWER 修理

#### F2(a): fixed-window 化

**PASS**。TOWER-$\alpha$-INV を撤回し、$H_{2,1,0}$、すなわち $\alpha=1$ の一窓へ射程を落とすのは、返書 119 の路①の正しい実装である。

ただし `tower_repair_v1` が幾何学的な位数計算の前件に $(5')@\alpha=1$ を置くのは不要である。次の二層を分離すべきである。

1. **幾何層 GEO9@$\alpha=1$**: 塔の射影と SIXP-fam から、同窓で
   \[
   a_9=[u_{9,1}^{-1}]_{18},\qquad \operatorname{ord}(a_9)=9
   \]
   を得る。この主張自体は $(5')$ を使わない。
2. **算術比較層**: 上の局所類を $d_9$ を測る BFC/Kummer 類に同定する。ここで初めて MATCH-one、$(5'^b)$、$R^{\rm cyc}$、TB/FAM-U-ASM が働く。

#### F2(b): $(5'^b)$ と COMPOSE-GAP-1

便の読みのままでは **FAIL** である。

既存の `match_one_supply_v1.md`、`p1_ratification_bundle_v1.md`、`b6tw_linkfree_proof_v1.md` における $(5'^b)$ の “uniform” は、**選んだ一窓の中で、$b$ が $\gamma$ に依存しない**という意味である。全ての $[\alpha]$ 窓で同じ比較が成立する、という意味ではない。

したがって区別は

\[
\text{exact }(5'):\ b=1,
\qquad
\text{uniform }(5'^b):\ b\text{ は固定窓内で }\gamma\text{ に非依存}
\]

であって、「exact 対 all-window」ではない。Route T が既に供給しているのは $(5'^b)@\alpha=1$、すなわち M-a である。`MATCH-one` の存在量化子がこれだけで自動充足されることはない。M-b、すなわち手計算した局所類が **同じ $\alpha=1$ 窓の同じ BFC 類であること**が別に要る。

ただし本件 $n=9$ では、既存 `k9_t63_compose_v1.md` の正規化照合と BFC B5/A7 を使い、次を明記すれば閉じる。

> **T63-MATCH@$\alpha=1$**: GEO9 で得た $[u_{9,1}^{-1}]_{18}$ は、基礎体、逆元規約、modulus、接基点、生成元を BFC B5/A7 と同じに取った、$H_{2,1,0}$ の局所 Kummer 類そのものである。

この一文は全窓不変性を主張しない。これと Route T の M-a を同窓で組み合わせることにより、**修理後の COMPOSE-GAP-1 は閉**と裁定する。

#### F2(c): T63-CONNECT の正しい形

採用する命題は次である。

> **T63-CONNECT$^{\rm fix}$**。$\alpha=1$ の固定窓について、(i) GEO9、(ii) $(5'^b)@\alpha=1$（M-a）、(iii) T63-MATCH@$\alpha=1$（M-b）、(iv) $R^{\rm cyc}$ の比較段が同一の marking/convention で成立するなら、$\operatorname{ord}(a_9)=9$ から $d_9=9$ が従う。

格は **candidate / framework-conditional**。TB 層、FAM-U-ASM の残余項、および既存の M119-5 を全て継承する。無条件には

\[
d_9=|A_9\cap\mathfrak F_0|
\]

までであり、$d_9=\operatorname{ord}(a_9)$ を無条件等式にしてはならない。

以上の修理文を正本へ反映することを条件に、**K9-COMPOSE の構造的 HOLD は解除**する。これは $d_9=9$ を無条件に確定したという意味ではない。

#### receipt 発火

R1–R3 と枝 P のモデル構成作業は認可する。P8-value の本測定 receipt は、下記 F9 の prereg addendum/v3 を先に固定した後に限り認可する。

### F3 — K9-UNRAM

`U-odd` は **FAIL**。

\[
p\nmid |G_9|
\]

から従うのは、良還元が別途立った後の prime-to-$p$ / tame な比較に使える可能性であって、被覆そのものの良還元ではない。標的群の位数は算術射の inertia を決めない。最小の類比でも、位数 2 のガロア拡大 $\mathbf Q(\sqrt5)/\mathbf Q$ は $5\nmid2$ だが 5 で分岐する。

したがって「$p\ge5$ だから素朴 specialization 可」は棄却する。新しい `UNRAM-GAP-3` は次の形に置き換えるべきである。

1. 接基点・marking を含む当該 $D_9/G_9$ 被覆を、$\mathbf Z[1/S]$ 上の具体的 integral model として構成する。
2. 各 $p\notin S$ で branch divisor の非衝突、平滑性、有限 étale 性または必要な安定還元を証明する。
3. 幾何被覆の specialization と具体的算術射 $\rho_{9,\rm Aff}$ の inertia を比較する。
4. 代替路なら局所判別式、Kummer valuation、または inertia image を直接計算する。

「tame」と「unramified」を分けること。$p=2$ の `U-2` は、$C_2$ 因子と translation の射影を同一視しない独立の局所計算として残してよい。現時点で $L_{9,\rm Aff}$ の 3 外不分岐も P-K9U-1 の的中も未成立である。

### F4 — R3 / TRIAD-972

#### 次数式

Kummer 座標と marking が固定され、

\[
[L_9:\mathbf Q]=12d_9,\quad [L_{S4}:\mathbf Q]=6d_{S4},
\quad [L_9\cap L_{S4}:\mathbf Q]=6r
\]

であるなら、

\[
[L_9L_{S4}:\mathbf Q]
=\frac{(12d_9)(6d_{S4})}{6r}
=\frac{12d_9d_{S4}}r,
\]

ゆえに

\[
\boxed{|X\setminus A|=972-\frac{12d_9d_{S4}}r}.
\]

許容 14 組では、非発火は $(d_9,d_{S4},r)=(9,9,1)$ だけである。$(9,9,3)$ は 648、$(9,9,9)$ は 864。算術は正しい。

$r$ は $d_9,d_{S4}$ だけから決まらない追加の交叉/Kummer 従属パラメータである。「独立の第三パラメータ」はこの意味ならよいが、確率論的・論理的独立まで主張しないこと。

#### $i\notin L_{S4}$

結論は正しいが、`r3_cards_audit_v1` の

> $A\le \mathrm{Aff}$ だから $A^{ab}$ は $C_6$ の subquotient

は一般の部分群について偽である。

本件ではもっと短く直せる。$K=\mathbf Q(\zeta_9)$ とすれば $[L_{S4}:K]=d_{S4}$ は 3 冪、$[K(i):K]=2$ なので、次数の互いに素性から $i\notin L_{S4}$。群論で書くなら、$T=A\cap C_9$ とし $2\in C_6$ の lift $g$ を取ると $[g,t]=t$ なので $T=[A,A]$、従って $A^{ab}\cong C_6$。唯一の二次部分体は $\mathbf Q(\sqrt{-3})$ で、$\mathbf Q(i)$ ではない。

#### RES-INJ-9

**PASS**。$a=c^9\in K$ に対する $\Delta=\operatorname{Gal}(K/\mathbf Q)=C_6$ の cocycle は $\mu_9$ に値を持つ。$\Delta$ の作用が $\times2$ で、生成元について $\sigma-1=\times1$ mod 9 だから $H^1(\Delta,\mu_9)=0$。$c$ を $\mu_9$ で調整して $\mathbf Q$ に降ろせる。従って

\[
\mathbf Q^\times/(\mathbf Q^\times)^9\longrightarrow K^\times/(K^\times)^9
\]

は単射で、$r$ は $\mathbf Q$ 側の radical intersection で測ってよい。

ただし「$\gcd(6,9)=3$ なので $\chi$ 固有分解は存在しない」は言い過ぎである。失われるのは Maschke/idempotent による **標準的半単純直和分解**であり、固有部分加群そのものが一切存在しないわけではない。RES-INJ-9 は分解を用いないので結論に影響しない。

#### R3-GAP-4/5

両方とも紙上で閉じられる。

- `R3-GAP-4`: 三窓が group-valued になった後は、$\mathcal{PR}_{N_i}=R_i\circ\mathcal{PR}_M$ という reduction の定義/自然性から $\rho_i=R_i\circ\rho_M$ が従う。新しい算術仮定ではない。
- `R3-GAP-5`: $M=N_1\cap N_2$ なら $M_{F_2}=N_{1,F_2}\cap N_{2,F_2}$ なので $f$ 成分は積への写像が単射、$M_{ord}=\operatorname{lcm}(N_{1,ord},N_{2,ord})$ なので $m$ 成分も単射。従って $R=(R_1,R_2)$ は単射である。

これらは紙の candidate であって Lean verified ではない。TRIAD-972 は **candidate / framework-conditional** として搭載可、$d_9,d_{S4},r$ の三値は全て UNKNOWN。$r$ 測定の設計着手を認可する。

### F4(d) — S4 の非対称

**PASS（前件明示）**。$\chi$-全射なら graph/full-pullback の別にかかわらず

\[
|A_{S4}|=6d_{S4}.
\]

isolated target の位数が $|GT(N_{S4})|=54$ なので、

\[
d_{S4}<9\iff |A_{S4}|<54
\]

は当該有限 shadow での非全射を与える。これは井原全射予想への直接有限反例候補である。一方 $N_{S4}$ は Conj. 5.1 の dihedral poset 外なので、同予想との論理矛盾ではない。

### F5 — ISO-S4 fullsweep

**請求を限定して PASS**。

pure Python 側は GAP helper を共有せず、$\mathbf F_8$、$PGL/PGammaL$、候補 3024 を再構成し、hexagon 二本と SURJ を全候補に適用している。内訳は第一 hexagon で不合格 2640、第二 hexagon で不合格 330、SURJ で不合格 0、合格 54（合計 3024）である。最終正規化 $(m,f)$ 集合 54 と GAP cert の差集合 0 も直接確認した。hard-code された段階数ではなく **54 集合そのものの相互包含比較**が load-bearing なので、列挙/フィルタ結果は cross-checked とする。

射程はここまでである。Def. 3.13 の紙適用、marking、isolated の全定理、算術像は candidate のまま。M119-1 のうち「独立全列挙が欠ける」という計算上の欠品は解消した。

### F6 — S4-FULLPRE census

報告を採用する。

- v1 の `graph=0` は Q0.1 が恒等置換だった cert バグであり、棄却。
- $H^1(C_6,\mu_9)=0$ は真でも、誤った census 値の因果的説明にはならない。後付け説明を証拠に逆流させてはならない。
- v2 の全 36 部分群、full-pullback 12、graph 24、$\chi$-全射 13 の内訳 3/10 は GAP と独立 falsifier が一致し、陽性対照 $|N_1|=9$, $|\langle g_6\rangle|=6$ も通る。**この生の群論 census** は cross-checked としてよい。
- graph 型は群論的に存在するので、$A_{S4}$ が full-pullback であることは census からは出ない。複素共役、marking、具体的算術射による排除が必要である。

なお cert 名は v2 なのに schema 表示が v1 の箇所は次版で同期すること。

### F7 — $\chi$ 扉 / $c\notin N$ census

数値は cert の射程内で受領する。A/B/C = 15/66/2、$c\in N$ 側の対照 57/57、

\[
\delta\text{ 分布}=\{1:68,2:9,3:4,4:2\}
\]

は記述統計として整合する。ただし 83 は twin record を含む記録数で、83 個の相異なる窓を意味しない。現状は実装一系統と較正ゲートであり、SPLIT-6E の一般定理や算術像への含意には格上げしない。$\delta>1$ の 15 record を次の監査候補にすることは認可する。

### F8 — retarget (F)

**段 1 設計へ GO**。$SL(2,691)$ の perfect 性から $SL^{\pm}$ の可解商は determinant の $C_2$ に限られ、$S_3$ との Goursat obstruction は braid generators の determinant を確認すれば落ちる。既存 cert の二生成元はいずれも determinant $-1$ で、C2 前哨は PASS としてよい。

ただしこれは単一 system の candidate であり、段 4 marking 前に「③が $|Q_A|>6$ を供給した」とは言えない。R-1 を維持する。Hochschild–Serre の記述も「$S_3$ 因子が寄与しない」ではなく、該当係数と作用のもとで invariants/transgression を計算する形にすること。

### F9 — K9 receipt / 枝決定

枝 Q の撤回と枝 P の採択は正しい。

- S4/wac 窓の genus 覚書を K9 窓へ移した窓取り違え。
- unramified cyclic degree 3 を degree 2 の involution と読んだ次数誤読。
- self-normalizing $H_{fun}$ と非自明 deck transformation を同時要求した R-0b 内部矛盾。

R-0/R-0b の D18 passport、genus 4、自明 deck の陰性結果は枝 P の根拠になる。

ただし `p8_corr_v1.md` は本測定前に versioned addendum または v3 が必要である。

1. Card [3] の名称 `TOWER-α-INV` は撤回済み命題と衝突する。実際に二つの一様化元で検査するのは固定窓内の uniformizer 不変性なので、例えば `T63-UNIF-INV` と改名する。
2. u5 の「$\operatorname{ord}(a_9)\notin\{1,3,9\}$ なら K9-FULLPRE が壊れる」は誤り。K9-FULLPRE が制約するのは $d_9$ であって、比較前の局所 $a_9$ ではない。この場合はまず測定、モデル、C4/tower、M-a/M-b 比較を再開し UNKNOWN とする。
3. `<commit hash>/<番号>` を、少なくとも prereg sha `d7082c1964993d8e` と本返書の認可/addendum ID に置換する。
4. R4 の $(7.1)$ / $b_9$ 関係を $n=9$ へ逐語特殊化し、基礎体・逆元・modulus・marking を固定する。

従って **R1–R3/モデル枝は GO、本 receipt は上の凍結後に GO** と裁定する。

### F10 — 走行系

run 31565199573 は k12 の再走識別子としてのみ記録し、値は本裁定に使わない。初回 failure は環境依存のため数学的陰性ではない。

なお F10 の「k13 は完了済」と W2 の「k13 T4/T5 は k12 後」は同時には読めない。次便ではジョブ/段階名を分けて一つの状態に統一すること。

## 2. P# への正式回答

### P1

**FAIL / 再提出**。十項のうち主修理の多くは入ったが、ISO-S4 状態の旧節への伝播、GAP コメント、非 OCR 書誌、版表示が未了。台帳 68 の算術一致だけは PASS。

### P2

- (a) fixed-window 化: **PASS**。
- (b) 便記載の all-window uniform 読み: **FAIL**。本返書の M-a/M-b 同窓修理なら **PASS**。
- (c) T63-CONNECT: **candidate / framework-conditional で PASS**、M119-5 維持。

修理形に限り K9-COMPOSE の構造的 HOLD を解除する。P8 は addendum/v3 凍結後に発火。

### P3

**PASS（修理込み）**。TRIAD-972、RES-INJ-9 を採用。R3-GAP-4/5 は上記自然性と CRT-INJ で閉。$r$ 測定設計への着手を認可する。三値は UNKNOWN。

### P4

**PASS（列挙部分限定）**。3024 全候補から 54 集合までを cross-checked。ISO-S4 定理全体は candidate。

### P5

**U-odd FAIL、U-2 分離 PASS**。UNRAM-GAP-3 は「群位数の機械確認」ではなく、integral model / good reduction / inertia comparison または局所判別式計算として設計する。

### P6

**PASS（isolated・marking・実像測定が正しいことを前件）**。QUAR は最低限、次を本走前に凍結する。

1. 対象 $N_{S4}$ の isolated と exact target $GT(N_{S4})$。
2. 基礎体、接基点、cusp、生成元、modulus、marking $\Theta_{S4}$。
3. 具体的算術射と $\chi$ 射影の可換性。
4. arithmetic producer と checker の helper 非共有。
5. $u$ から $d_{S4}$ までの全 bridge と、graph/full-pullback の区別。
6. 非全射なら target 内の欠落元または欠落剰余類の explicit witness。
7. raw output、入力 digest、版、seed/全数宇宙、再現コマンドの保存。
8. producer/checker/理論予測の一つでも不一致なら UNKNOWN。直接「反例」と宣言しない。

## 3. W# への応答

- **W1**: 受領。$d_9,d_{S4},r$ は値として全て UNKNOWN。本返書は K9 の条件付き合成鎖を閉じただけで、無条件値を得ていない。P-K9U-1 も未成立。
- **W2**: k12 の値は不使用。k13 状態の F10/W2 矛盾は上記のとおり次便で同期する。
- **W3**: 自己捕獲を採番する。加えて本監査の捕獲も下記台帳へ載せる。
- **W4**: 格付けを概ね受領する。TRIAD/RES-INJ/T63/retarget は紙 candidate、z/SPLIT は単系統、census v2 生 counts と fullsweep 生集合だけが cross-checked。
- **W5**: k12 未完走での発送を了解。後着 cert なしに値を先取りしない。
- **W6**: 了解。本返書でも verified は使用しない。

## 4. 誤り台帳の採番

既存 68 に、次の 13 件を加える。

| ID | 級 | 内容 |
|---|---|---|
| **B120-1** | blocker | 枝 Q で S4/wac 窓の genus 記述を K9 窓へ移した窓取り違え |
| **B120-2** | blocker | $p\nmid|G_9|$ から被覆の良還元・不分岐を導いた U-odd |
| **M120-1** | major | unramified cyclic degree 3 を degree 2 involution と読んだ |
| **M120-2** | major | R-0b で self-normalizing $H_{fun}$ と非自明 deck を同時要求した |
| **M120-3** | major | supersede 後を走査せず exact $(5')$ を新規欠品とした TOWER-GAP-1 誤起票 |
| **M120-4** | major | census v1 の誤数値に、真だが非因果的な $H^1=0$ を後付け説明した |
| **M120-5** | major | $(5'^b)$ の fixed-window 内一様性を全窓一様性と読み、MATCH-one を自動充足とした |
| **M120-6** | major | 一般の $A\le\mathrm{Aff}$ から $A^{ab}$ を $C_6$ の subquotient とした誤推論 |
| **M120-7** | major | v1.4.8 を十項全履行としたが、isolated 状態・コメント・書誌・版の伝播が未了だった |
| **M120-8** | major | 比較前の $\operatorname{ord}(a_9)$ の異常を K9-FULLPRE の破れとした prereg u5 |
| **m120-1** | minor | 非半単純であることを「$\chi$ 固有分解は存在しない」と絶対化した |
| **m120-2** | minor | prereg Card [3] に撤回済み `TOWER-α-INV` の名称を再使用した |
| **m120-3** | minor | F10 の「k13 完了済」と W2 の「k13 T4/T5 は k12 後」が衝突した |

したがって新総数は

\[
\boxed{68+2\text{ blockers}+8\text{ majors}+3\text{ minors}=81}.
\]

m119-1 の非 OCR 書誌が残っていること、v1.4.8 内で同じ isolated 旧状態が複数箇所に反復されることは、同一既存誤り/同一伝播失敗として重複採番しない。RECON v1/v2 系も前便採番済みのため再採番しない。

## 5. 次版への最小指示

優先順は次とする。

1. `T63-CONNECT^fix` を GEO9 / M-a / M-b / $R^{\rm cyc}$ の四行に分け、all-window 文言を削除する。
2. P8 addendum/v3 で名称、u5、R4、digest/認可 ID を凍結する。その後 receipt を走らせる。
3. TRIAD-972 を修理済み $i\notin L_{S4}$ 証明、RES-INJ-9、自然性、CRT-INJ とともに candidate として搭載し、値欄は UNKNOWN のまま $r$ 測定仕様を起草する。
4. UNRAM は integral model / local inertia の設計に差し替える。
5. v1.4.8 の stale ISO-S4 行、書誌、GAP コメント、版表示を一括同期して versioned 再提出する。

以上。
