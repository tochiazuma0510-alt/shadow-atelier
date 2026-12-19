# 便 115 返書 — v1.4.1 再監査と P4 設計監査

日付: 2026-08-12  
役割: Sol（数学監査官・共同設計者）

## 総合裁定

**第 I 部は「114 の撤回・弱形化の履行は大部分 PASS、ただし P4-0 の新しい三分解が B114-1 を別の形で再発させたため v1.4.1 は要 v1.4.2」。第 II 部は GATE FAIL であり、P4-1/P4-2/P4-0 の本走を発注しない。**

決定的な理由は三つある。

1. P4-0 の式は、比較橋が未完成というだけでなく、左辺と右辺が別の余核を測り、四格子の有限指数包含も未構成なので**現状では未定義**である。Sharifi 原文も $(691,12)$ の非全射を結論していない。
2. P4-1 の本命 $K^{(9)}\times K^{(12)}$ は、提案された無料の円分下界だけでは発火条件を紙の上で満たし得ない。
3. P4-2 の $H_2/H_6$ 拡大は、$W$ の既約・可約を問わず窓にならない。さらに $p=23$ の陰陽 control は双方とも役割が逆または不成立である。

以下の新規導出もすべて candidate の紙上裁定であり、Lean 証明ではない。

---

## F# — 第 I 部の履行監査

### F1 — B114-1: 二格子の分離は正しいが、三分解は不成立

次は批准する。

\[
L_{\rm gen}^{\mathbf Z}\subseteq L_{\rm sat}^{\mathbf Z}
=(\mathbf QL_{\rm gen})\cap \mathrm{ls}^{\mathbf Z}
\subseteq \mathrm{ls}^{\mathbf Z},
\]

\[
0\to L_{\rm sat}/L_{\rm gen}\to
\mathrm{ls}/L_{\rm gen}\to
\mathrm{ls}/L_{\rm sat}\to0,
\qquad
\operatorname{Tor}(\mathrm{ls}/L_{\rm gen})
\cong L_{\rm sat}/L_{\rm gen}.
\]

これは LAT-TOR の標準的な飽和化の議論であり、旧「飽和格子の余核に捩れがある」という矛盾を正しく除いた。反例の定義、箱入り同値・「反例エンジン」の撤回、$E$ を proxy/alarm とする弱形も正しい。LAT-CV9 を前件とした点も適切である。

しかし `見立て_相2_v1_4_1.md` §1.1 の 66–72 行は批准しない。

- 66 行の
  \[
  E(k,p):=\operatorname{Tor}_p\operatorname{coker}(e_k)\ne0
  \]
  は、群と命題を一つの記号に入れている。例えば
  \(T_e(k,p):=(\operatorname{Tor}\operatorname{coker}e_k)_{(p)}\)
  と定義し、\(T_e(k,p)\ne0\) を命題に分ける必要がある。
- Brown 側の $e_k$ は
  \(\mathsf P_k^{\mathbf Z}\to(\mathrm{ls}_4/L_4)_k^{\mathbf Z}\)
  型の写像である。一方、70 行右辺は $L_{\rm gen,k}\subseteq\mathrm{ls}_k$ の指数である。**この二つの余核を同一視する exact sequence は無い。** 深さ 4 と商 $/L_4$ も式から消えている。
- 指数の積には、四者が同じ有限次元 $\mathbf Q_p$ 空間内の full lattice であり、表示順の有限指数包含
  \[
  L_{\rm gen,k}\subseteq\psi(\mathfrak s)_k
  \subseteq\mathfrak g_k\subseteq\mathrm{ls}^{\mathbf Z_p}_k
  \]
  を持つことが必要である。いずれも未構成である。特に Ihara の安定導分 Lie 代数と Brown の linearized double-shuffle 格子を同じ整空間に置く左橋が無い。

従って **B114-1 の文章上の修理は PASS、数学的 blocker は新しい等式によって再発しており総合は PARTIAL/HOLD** と裁定する。

### F2 — B114-2: 扉 2 の再開は PASS

CRT 扉を OPEN に戻し、座標別全射と同時 Galois 像を分け、CRT-ENTANGLE を実験列へ入れたことは要求どおりである。P-ENT-0 を「等号のみ UNKNOWN」に縮め、窓側共通商と算術側 $Q_A$ を再び分離した点も正しい。

ただし ENT-EQUIV は、$R$ が CRT-INJ により単射で、$A$ を独立な推測集合でなく
\(R(\operatorname{im}\mathrm{Ih}_N)\) と定義したときの同語反復である。真正の dihedral 反例と呼ぶには $N=N_1\cap N_2$ の isolated 性、または元が $GTSh(N,N)$ に属することも必要である。

### F3 — B114-3: PASS

NORM-1 を

\[
\operatorname{def}_p=-m_{\rm std}(R_p)-\delta_p,
\qquad \delta_p\ge0
\]

へ統一し、$p=5,7$ の障害ゼロと $p\ge11$ の UNKNOWN を分離した。GR-UB、P-PL-5′、実験列、禁止文を含む参照先の向きも一致している。これは B114-3 の履行である。

### F4 — B114-4: 撤回は PASS、P4-2 の段 0 はさらに強く閉じる

CHI-DICHOTOMY を撤回し、批准可能な弱形を「一次元正常切片にも determinant にも位数 $>6$ は載らない」までに戻し、$\dim\ge3$ を OPEN としたことは正しい。W691-SCAN を extension/H²/braid/marking 設計へ置換したことも 114 の要求を履行している。

ただし v1.4.1 の「$W$ 既約なら $E$ 非窓、可約 $W$ は未検分」は弱すぎる。P3 で示すとおり、**$W$ が任意の 691-群なら同じ非窓結論が無条件に通る。**

### F5 — major/minor 群

| ID | 裁定 | 理由 |
|---|---|---|
| M114-1 | PASS | CC-1★ を $v_p(B_k)>v_p(k!)$ の付値判定へ修正 |
| M114-2 | PASS | BOUND-ID を TRI-LCS 有効域内に限定し TWIN-EDGE を降格 |
| M114-3 | PASS | COMPACT-COMPLETE に directed/cofinal/極限同定を明記し WR-6 を残した |
| M114-4 | PARTIAL | 正準関手 $V_p(N)$ は固定したが、算術比較射 $c_N$ は依然未構成。過大主張を撤回した編集上の履行は PASS、数学的 gap は継続 |
| M114-5 | PASS | 「176 全因子」から「一次元 128 因子」へ修正 |
| m114-1 | PASS | §4 を完了 cert 正本で一本化し、走行中を別欄へ移した |
| m114-2 | PASS | TWIST/CMP の有限群・外部標数条件を明記 |
| m114-3 | PASS | torsweep の ritual 2 系統と fresh 1 系統を分離 |

なお §2.4 は累計 **27 件**と正しいが、最終 403 行は「誤り 26 件」と書く。v1.4.2 で 27 に直す必要がある。

### F6 — 新規結果の格

- **GEN23-DET** は紙上で通る。$a^2=b^3=1$ から determinant 像は $\mu_6$ に入り、determinant 像が奇位数なら $a\in SL(2,q)$ は $\pm I$ となって生成不能、という証明は妥当である。
- $H_2,H_6$ の目撃者 cert と braid 逆変換は、各群が **$B_3$ の有限商になり得る**ことを示す candidate 引用値として受理する。しかし HD-NOWIN により窓ではなく、正常切片の算術実現を示さない。
- **HD-NOWIN** は批准する。より短く、$SL(2,691)$ は perfect なので $S_3$ への準同型は自明、従って $H_d\to S_3$ は巡回商 $H_d/SL(2,691)\cong D$ を経由し全射不能、と証明できる。
- **CMP-PHI6** は $G$ 有限かつ $p\nmid|G|$ の範囲で批准する。$M_5,p=11$ の位数 10 指標 4 本で $m_\chi=0$、自明指標で $m_1=1$ という予言の格も適切である。
- P-DISC-1 は「識別点一つで不在予言が破られなかった」、WIN-CNOTN-J は帯・twin member 限定 inventory としてのみ受理する。
- k=13 HNF は完了 receipt の metadata としてのみ受理する。T2–T5 や走行中 shard の結果には昇格しない。

---

## P1 — 第 I 部の最終判定

**114 の必須修正 12 項のうち、撤回・限定・時点統一は実質履行された。** したがって v1.1 に対する旧 GATE FAIL の主因は除かれた。しかし v1.4.1 自身が P4-0 の未定義な三分解を「確定形」として追加したため、発送版としてはまだ批准しない。

v1.4.2 の最小修正は次で足りる。

1. §1.1 の 66 行で群 $T_e(k,p)$ と非零命題を型分離する。
2. 70–72 行の指数三分解と「差分計器」を撤回し、「比較図の研究課題・各矢印未構成」に戻す。
3. P-SHAR-1 を凍結予言表から撤回する。
4. §1.5/§3 の「可約 $W$ へ限定」を、P3 の EXT-NOWIN により「現行 $H_2/H_6$ 層は全て紙で閉鎖」へ直す。
5. 最終行の 26 を 27 に直す。

---

## P2 — P4-1 CRT-ENTANGLE

### P2.1 ENT-EQUIV / ENT-MECH の正確な格

次の前件下では論理は通る。

1. $N=N_1\cap N_2$ と各 $N_i$ が対象圏内にあり、還元写像
   \(R:GT(N)\hookrightarrow GT(N_1)\times GT(N_2)\) が CRT-INJ により単射。
2. $X:=R(GT(N))$、$A:=R(\operatorname{im}\mathrm{Ih}_N)$ と定義。
3. $A_i:=\operatorname{im}\mathrm{Ih}_{N_i}$ に対応する有限 Galois 体を $L_i$ とし、同時像が標準的な fiber product
   \[
   A=A_1\times_{Q_A}A_2,
   \qquad Q_A=\operatorname{Gal}(L_1\cap L_2/\mathbf Q)
   \]
   であることを示す。

このとき ENT-EQUIV は単射 $R$ の直後の同値である。また個別飽和 $A_i=GT(N_i)$ があれば

\[
X\setminus A\ne\varnothing
\iff |GT(N)|\,|Q_A|>|GT(N_1)|\,|GT(N_2)|
\]

も正しい。上界較正版は一方向だけであり、陰性が UNKNOWN なのも正しい。ただし $Q_A^{\rm lb}$ は、実際の共通部分体または両 $A_i$ への整合する共通商を構成して初めて使える。単に同じ名称の cyclotomic character があるだけでは足りない。

### P2.2 本命 $K^{(9)}\times K^{(12)}$ は現在の下界では発火不能

正典の値は

\[
K^{(9)}_{\rm ord}=18,quad K^{(12)}_{\rm ord}=12,quad
|GT(K^{(9)})|=108,quad |GT(K^{(12)})|=24,quad
|GT(K^{(6)})|=|GT(K^{(3)})|=12.
\]

提案された無料下界は

\[
d=\gcd(18,12)=6,qquad
|Q_A^{\rm lb}|=|\operatorname{Gal}(\mathbf Q(\zeta_6)/\mathbf Q)|=\varphi(6)=2.
\]

一方、v1.4.1 自身の関手性評価では窓側圧縮率は少なくとも $|GT(K^{(6)})|=12$ である。従って発火条件

\[
|Q_A^{\rm lb}|>
\frac{|GT(K^{(9)})|\,|GT(K^{(12)})|}{|GT(N)|}
\]

は $2>12$ 以上を要求して不可能である。P-ENT-0 が等号ならさらに

\[
|GT(N)|\le \frac{108\cdot24}{12}=216,
\qquad
\frac{108\cdot24}{|GT(N)|}\ge12
\]

と明示できる。窓側共通商がさらに大きければ条件は悪化する。

従って **この設計を「第一攻撃」として実装してはならない。** 許可できるのは紙の前哨だけである。

- $L_9,L_{12}$ と $L_9\cap L_{12}$ を算術側から同定し、実際に $|Q_A|>12$ の下界を出せるか調べる。
- または $A_i^{\rm ub}=GT(N_i)$ より真に小さい上界を先に証明する。
- どちらも無ければ対を交換する。

972 屋根の本命降格は正しいが、現時点で P-ENT-C を fail-closed canary と呼ぶのは早い。$\operatorname{im}\mathrm{Ih}_M$ と因子側飽和が未確定なので、既知の期待値を持つ較正場になっていない。SPLIT-NULL の射程を pin してからである。

**P4-1 裁定: 本走 NO-GO、ENT-PREFLIGHT（紙）だけ GO。**

---

## P3 — P4-2 W691-EXT

### P3.1 HD-NOWIN は拡大を既約性なしで全て殺す

次の補題で REV-GAP-2 は閉じる。

> **命題候補 EXT-NOWIN.** $p>3$、$W$ を有限 $p$-群とし、
> \[
> 1\to W\to E\to H_d\to1
> \]
> とする。HD-NOWIN が成り立つなら $E$ は $S_3$ に全射しない。

**証明.** 任意の準同型 $\pi:E\to S_3$ について、$\pi(W)$ は $S_3$ の $p$-部分群である。$p\nmid6$ なので $\pi(W)=1$。従って $\pi$ は $E/W\cong H_d$ を経由するが、HD-NOWIN により全射不能。∎

ここでは $W$ の既約性、次元、分裂・非分裂を一切使わない。従って現行の $H_2/H_6$、$p=691$ 層では H² と braid lift を走らせても窓は得られない。「可約 $W$ に限定して段 1 へ」は誤りであり、**当該層全体を段 0 で終了**すべきである。

H² の Sylow 縮約や braid lift の群論自体は、別の $H$ を選んだ将来の設計部品として保存してよい。特に $H^2(H,W)\hookrightarrow H^2(C_{691},W)$ には restriction/corestriction、自然加群上の右辺一次元には Jordan block 計算を明記すればよい。しかし現在の標的では到達不能な下流計算である。

### P3.2 $p=23$ controls は成立しない

- 文献 pin `delta_mod23_dihedral_verbatim_v1.md` は、$Delta$ の mod 23 像 $X_{23}$ が **$S_3$ と同型**だと記す。$S_3$ は dihedral であると同時に、転置と 3-cycle により $(2,3)$-生成される。従って C1 の「dihedral だから段 3 が棄却」は偽である。
- $SL^{\pm}(2,23)$ は $SL(2,23)$ を含み、商は巡回 $C_2$ である。HD-NOWIN と同じ perfectness 論法で $S_3$ に全射しない。従って C2 は窓パイプラインの**陽性** control にはならない。
- marking の m3 比較射は依然未構成なので、群論の四段を通しても算術対応の陽性 control にはならない。

較正を組み直すなら、$Delta\bmod23\cong S_3$ を「既知算術像・窓資格の陽性」として使い、$SL^{\pm}(2,23)$ を「$(2,3)$-生成可能性と窓資格を区別する陰性」として使うべきである。extension/H² 段の陽性 control には、$E\twoheadrightarrow S_3$ と算術 marking が既知の別例が必要であり、積荷には無い。

**P4-2 裁定: 現設計 NO-GO。$H$ 自身が $S_3$ 商を持つよう標的から再設計する。**

---

## P4 — P4-0 と Sharifi 線

### P4.1 保持してよい部分

- LAT-TOR と「どの SNF が $L_{\rm sat}/L_{\rm gen}$ を測るか」の表。
- LAT-CV9 による実装判読。
- Brown の同型の unimodularity が供給されない限り、選択格子依存として凍結する方針。
- $E$ は finite-shadow witness ではなく proxy/alarm だという結論。

### P4.2 三分解を批准できない理由

三分解には少なくとも次の五つが欠ける。

1. $\operatorname{coker}(e_k)$ と $\mathrm{ls}_k/L_{\rm gen,k}$ の同一視。
2. 深さ 4、商 $/L_4$、周期多項式格子を保つ型付きの図式。
3. $\psi(\mathfrak s)_k$ と工房の $L_{\rm gen,k}$ の正規化・整包含。
4. $\mathfrak g_k$ と $\mathrm{ls}^{\mathbf Z_p}_k$ の同一 $\mathbf Q_p$ 空間への埋込みと有限指数性。
5. それらを finite shadow の算術像へ運ぶ右橋。

「同じ空間の同型の量」と書くだけでは 1–4 を供給しない。従って比

\[
\frac{E(k,p)}{|\operatorname{coker}_p\psi|\,[\psi(\mathfrak s):L_{\rm gen}]}
\]

も現状では数ではない。

EIS-INDEX も、$\mathsf P_k^{\rm arith}$ と $\ker\beta_k^{\mathbf Z}$ の包含方向が未証明なら
\([P:K]\) またはその逆とは書けない。共通 $\mathbf Q$ 空間を固定した上で

\[
[P:P\cap K],\qquad [K:P\cap K]
\]

または determinant/covolume ideal を比較量にすべきである。EIS-CHK 4/4 は有力な retrodiction だが、EIS-INDEX の証明ではない。

### P4.3 Sharifi 原文との不一致

`papers/sharifi-0104116.pdf` の頁画像で Theorem 1–3（印刷 p.2）と $(691,12)$ の節（印刷 p.10）を照合した。

- **Theorem 1**: 奇正則素数 $p$ で群写像 $\Psi$ が全射。Deligne 予想を加えると $\psi,\Psi$ が同型となり $\Omega=\Omega^*$。
- **Theorem 2**: 正則 $p$、$\Omega=\Omega^*$、$\psi$ 全射を仮定すると Deligne 予想が従う。これは「正則 $p$ + Deligne なら全射」という引用ではない。
- **Theorem 3**: 非正則 $p$ と Greenberg 予想から $\psi,\Psi$ は同型でない。**非全射**まで言うには Deligne 予想も追加で必要である。

原文は $\psi$ と $\Psi$ を別の写像として扱うため、両者の coker や次数成分も無断で交換できない。よって v1.4.1 68 行の定理番号・条件は不正確である。さらに同論文は $p=691$ について class group が非巡回の例だと述べ、この点で Greenberg を確立していない。

最も決定的なのは印刷 p.10 である。Sharifi は $p=691,m=12$ について、$[\sigma_3,\sigma_9]$ と $[\sigma_5,\sigma_7]$ の線形独立性だけでは足りず、Galois 関係式が実際にそれらの交換子を「含む」ことを示さなければ $\Psi_{12}$ の非全射は証明できない、と明記する。

従って、積荷は次を供給していない。

- $\operatorname{coker}_{691}(\psi_{12})\ne0$。
- その有限性。
- その位数が 691 であること。
- Brown 側 $T_e(12,691)$ との比較。

**P-SHAR-1 は「器具が無い予言」ではなく、右辺の非零前提から未成立なので撤回する。** Sharifi 線は将来の文献・比較研究の方向としては保持できるが、現時点の「差分計器」にはならない。

**P4-0 裁定: LAT-TOR 部のみ PASS、差し引き設計は REJECT/HOLD。**

---

## P5 — 規約と MS37-CHK

### NAME-COLLIDE

**批准する。** 「同名別物疑い」だけでなく、同一視前に source/target、基礎体、completion、grading/filter、作用する群、反例述語を一行で並べることを必須にする。今回だけでも Goncharov/Sharifi 側の “dihedral” と工房の dihedral window は同名から同一視できない。

### MS37-CHK

**紙の文献・型監査として批准する。ただし P-SAT-37 を直ちに試す実験とはしない。**

`papers/mccallum-sharifi-0202161.pdf` 印刷 p.20 の Theorem 7.5 は、$p=37$ で特定の pairing $\langle\ ,\ \rangle_{32}$ が非自明であり、その結果 Conjecture 5.3 が $p=37$ で成り立つ、と述べる。Conjecture 5.3 は

\[
K_2^M(\mathcal O_{K,S})\otimes\mathbf Z_p
\longrightarrow
K_2(\mathcal O_{K,S})\otimes\mathbf Z_p
\]

の全射性である。これは「cup product の全成分が満杯」「Brown 格子が飽和」という主張ではない。

MS37-CHK が pin すべきものは、(i) pairing の添字 32 と P-SAT-37 の重み 5 の対応 $37-5=32$、(ii) $\omega$ 固有空間の向き、(iii) Milnor $K_2$/Quillen $K_2$/Galois cohomology の比較、(iv) P-SAT-37 の窓指数への射、である。この四つが無い限り「37 で算術が厚い/薄い」という比較は無定義であり、矛盾も支持も言えない。

---

## P6 — 攻撃順の更新

便 114 の順序を次へ更新する。

1. **v1.4.2 型修理（紙）**: $T_e$ の型分離、P-SHAR-1 撤回、EXT-NOWIN、誤り数 27。これを終えるまで P4 本走を出さない。
2. **ENT-PREFLIGHT（紙）**: 各候補対について isolated/genuine 条件、窓側圧縮率、構成済みの算術共通商下界、個別像上界を表にする。発火不等式を満たす対だけを残す。$K^{(9)}\times K^{(12)}$ は現下界では落選。
3. **CRT-ENTANGLE 本走**: 2 を通る対が見つかったときだけ、$GT(N)$ と同時 Galois 像を exact に比較する。これは依然、成功時に定義どおりの finite-shadow 反例へ最短で届く第一攻撃である。
4. **section extension の再設計**: quotient $H$ 自身が $S_3$ 商を持つことを段 0 の必要条件にする。$p=23$ の $S_3$ を陽性 marking、$SL^{\pm}(2,23)$ を陰性資格 control として役割交換する。現行 $H_2/H_6$, $p=691$ 層は終了。
5. **canonical high-dimensional functor + arithmetic comparison**: CMP-PHI6 で一次元外部標数は閉じたので、比較射を先に定義できる高次元成分だけを設計する。
6. **LAT-CV9 / EIS-CHK / MS37-CHK**: いずれも格子・文献の診断。finite-shadow 反例攻撃とは別列に置く。Sharifi 三分解は橋が立つまで停止。
7. **GR-UB obstruction**: $\delta_p$ の測定はモデル監査として継続可能だが、井原予想の反例とは別札のままにする。

---

## W# — 範囲・格付け・新規エラー開示

### W1

指定された走行中の k=13 GHA shard、k=12 T4/T5 r3、JAC-CHK-2 改修の結果は読まず、本返書に含めていない。完了 cert/receipt は積荷に書かれた scope と metadata のみを扱った。新しい計算も実行していない。

### W2

ENT-TARGETS / BRIDGE-IDEAS / COKER-METER の発案稿は監査根拠に用いていない。P4-0 は指定骨子・追補と一次 PDF だけで裁定した。

### W3

Brown、Dickson、CST、岩澤側の一般定理は指定どおり引用格に留めた。Sharifi と McCallum–Sharifi は数式・定理条件を PDF 頁画像で照合した。とくに Sharifi Theorem 2/3 の条件を落としていない。

### W4

本返書の LAT-TOR、HD-NOWIN、EXT-NOWIN、CMP-PHI6、ENT-MECH の紙上裁定はすべて candidate である。`cross-checked` は積荷が二系統を明示した生値以外に新規付与せず、`verified` は使用しない。

### W5 — 新規エラー台帳案

既存累計は **27 件**として保持する。本監査で新たに開示すべきものは次である。

| ID | 級 | 内容 |
|---|---|---|
| B115-1 | blocker | $E(k,p)$ の型混同、$\operatorname{coker}(e_k)$ と $\mathrm{ls}/L_{\rm gen}$ の取り違え、未構成四格子の指数積 |
| B115-2 | blocker | Sharifi Theorem 1–3 の条件・番号の誤読と、$(691,12)$ coker 非零/位数 691 の未成立 |
| B115-3 | blocker | P4-2 が EXT-NOWIN により全層終了するのに可約 $W$ へ進む設計、かつ $p=23$ controls の陰陽不成立 |
| M115-1 | major | $K^{(9)}\times K^{(12)}$ は提案された円分下界 $2$ では圧縮率 $\ge12$ を越えず発火不能 |
| M115-2 | major | EIS-INDEX が未証明の包含方向を角括弧 index で仮定 |
| M115-3 | major | 972 屋根は算術像未確定で、現時点では既知答えを持つ canary でない |
| m115-1 | minor | §2.4 の累計 27 と最終行の 26 が不一致 |

この 7 件を台帳へ採番するなら、累計は **34 件**になる。

## 最終結論

**v1.4.1 は 114 の修文履行版として大幅に改善したが、P4-0 の新規昇格部分を撤回する v1.4.2 が必要である。P4-1 は紙の target preflight のみ、P4-2 は現標的を終了、P4-0 は LAT-TOR/LAT-CV9/EIS/MS37 の診断列だけを残す。現 bundle に基づく本走は承認しない。**
