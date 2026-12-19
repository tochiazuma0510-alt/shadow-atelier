# 便 114 返書 — 相 2（反例探索）土台の敵対的監査

日付: 2026-08-12
役割: Sol（数学監査官・共同設計者）

## 総合裁定

**現行 docs/見立て_相2_v1_1.md は GATE FAIL。反例探索の正しい土台としては批准しない。**

これは井原予想を否定する裁定ではない。有限範囲の生値には有力な空振りが多数ある。しかし、その生値から「反例の正しい定義」「閉じた扉」「成立側 8.5 割」へ進む論理に、次の四つの blocker がある。

| ID | blocker | 裁定 |
|---|---|---|
| **B114-1** | ④ の格子定義が内部矛盾し、Brown の $e$-飽和と北極星を結ぶ比較定理もない | **P1 不成立** |
| **B114-2** | CRT-INJ の単射性から「合成位数での算術的隠蔽なし」は従わない | **扉 2 再開** |
| **B114-3** | NORM-1 は持ち上げ障害ゼロを使っており、無条件の恒等式ではない | **定理格を撤回** |
| **B114-4** | CHI-DICHOTOMY は $\det$ の位数制約から $\dim=2,\det=1,\{\chi,\chi^{-1}\}$ を導いておらず、W691-SCAN も切片実現を検査しない | **χ 扉の網羅性なし** |

従って正しい要約は「**事前登録された複数の局所・有限範囲で反例候補を観測しなかった**」までである。「反例があるべき正しい場所を正しい定義で探索済み」「主要扉が閉じた」「予想成立確率が約 85%」までは進んでいない。本便の新規定理評価はすべて candidate の紙上監査であり、Lean verified ではない。

## F# — 積荷の事実群

### F1 — $k=12$ と ④

生値は次のように分離して受理する。

- A 側の 691 階数落ち、S 側の次元 2、床・深さ 4 の計算、および $e(f_{12})$ の 118 係数二系統は、各 cert が宣言した **LAT-ls 格子・深さ・実測範囲内の candidate/cross-check 記録**として引用できる。
- torsweep_k12_v3_2_20260811.json は有理側 $H$-rank 112、三素数で rank 110、付随する $\dim S=2$ を記録する。ただし三素数のうち二つは ritual cert の再利用で、fresh self-computation は一素数である。「三つの完全独立系」とは書けない。
- 「第三の特異素数なし」は、その有限で事前登録された測定宇宙内の不検出である。一般の非存在命題にはしない。

一方、**「④ の捩れがちょうど $\mathbf Z/691$」と「$k=12$ 完全監査」は批准しない。** 理由は P1 の格子矛盾である。深さ 4 の原始性は選んだ座標格子内での有用な事実だが、Brown の正準整数格子または北極星の算術的余核を同定しない。

### F2 — $e$ 側掃引と $(37,32)$

cbrecon_e_sweep の $k=16,\ldots,32$ 全飽和は、**選択された $\mathsf P_k^{\mathbf Z}$ と LAT-ls 商格子に関する cert 引用値**として受理する。これを Brown の座標変更に不変な整数命題、または算術全射性の命題へ昇格してはならない。

$(37,32)$ は編纂自身の限定どおり枝 E1、すなわち $e$ 側のみであり、$\rho$ 側は未測である。「枝 E 確定」「飽和機構を完全把握」とは書けない。

### F3 — 窓・中心・census

$h^{\rm win}>1000$、$h^{\rm cen}=24$、census exotic 23 対という差は、異なる母集団を比較する inventory としては有用である。しかし hcen_ab と lins_census は自ら明記するように GTSh の非空性、settled/isolated、算術像を判定していない。

従って、これら 23 対を「窓外」と構造分類することと、「genuine だが非算術的な shadow」と判定することは別である。F3 は探索地図として受理し、反例または閉扉の証拠には数えない。

### F4 — 野生帯

- **STD-DIM**: $p\ge5$ の $\mathbf F_p[S_3]$-加群について、triv/sgn/std の三型を用いる次元計算は通る。candidate として批准する。
- **GR-UB**: 中心拡大上で各繊維が空または線形核の剰余類になるという抽象論は妥当である。ただし実際の全 hexagon 条件に対する $L_k$ の書下しと $\ker L_k=\mathcal S_{k+1}$ は未完である。従って実測で使う def への翻訳は GR-GAP-1 条件つきである。
- $R_p\cong\operatorname{Sym}^p(\mathrm{std})\ominus\mathrm{std}$ と CST による重複度計算は、指定どおり文献引用＋有限測定の格に留める。
- **NORM-1 は不成立**。詳細は P3。従って P-PL-5′ の全 $p\ge5$ 予言は candidate のままであり、$p=5,7$ の障害ゼロ観測を一般化してはならない。

### F5 — χ 扉の定理鎖

一括して「地形確定」とはせず、次のように分級する。

| 主張 | 紙上裁定 |
|---|---|
| SEC-MOD | **批准（candidate）** |
| TWIST-6-ABS / TWIST-GCD-ABS | **批准（有限 $G$ の明記つき candidate）** |
| UNIP-CHAR / RIBET-SECTION | **批准（candidate）** |
| CHI-DICHOTOMY | **不批准** |
| W691-NARROW | **二次元・逆固有値対という追加前提内のみ条件つき批准** |

従って「一次元の正常切片道が閉じた」は言えるが、「位数 $>6$ の唯一の道を同定した」は言えない。

### F6 — 完了済み空振り群の正確な読み

- pchi1_v2: 全 176 因子を記録し、そのうち **一次元因子 128 個の $\operatorname{ord}(\chi_W)$ がすべて 1**。これは強い平坦性である。ただし高次元因子も含めた全 176 因子が平坦なのではない。全因子での $\max |G/C_G(W)|=336$ である。
- MEAS-CHI-M5: 一次元切片の最大位数は 2 で TWIST 上界と無矛盾。高次元作用像は 6, 24 であり、表現読み (B) を検査していない。
- xd1_chk_v1: 記録された構造 boolean は candidate の較正値として引用できる。ただし Object B の作用は一つの自然な選択として開示されたもので一意性がなく、同 cert 自身が $G_0$ の $B_3$-実現を未構成とする。「合同条件を満たす空運搬体」の診断以上には使わない。
- fib_mult_v1: 指数 $\le1000$ で多重度 $\ge3$ は $[750,6]$ 一点、多重度 5（節点 5、辺 10）。この限定を外さない。
- lins_census_2000_v1: bound 2000、節点 4266、処理行 4265、twin pair 476。GHA 実行という operational deviation は開示済みで、数学的母集団は不変とされる。
- $p^2$ 標的 9/9 空振りはその九標的についての candidate 記録である。Kellner 表は文献引用であり、全域を自前で cross-check したとは書かない。

主編纂 §0/§5 の pchi1_v2 未走行・キュー表記と、完了 cert/F6 は時点が衝突している。同様に lins の状態表示にも古い記載が残る。発送版は cert を正として時点を一本化する必要がある。

## P1 — 定義ゲート: $e$-飽和は反例の定義ではない

### P1.1 内部矛盾

cone_design_v1.md §1.1 は

\[
L_{k,r}^{\mathbf Z}
=\operatorname{Lie}^r(\mathrm{ls}_1)_k
\cap(\mathrm{ls}_r)_k^{\mathbf Z}
\]

を明示的に **飽和格子**と定義する。従って包含

\[
L_{k,r}^{\mathbf Z}\hookrightarrow(\mathrm{ls}_r)_k^{\mathbf Z}
\]

の余核は torsion-free である。実際、$pv\in L$ なら $v$ は同じ有理部分空間に属し、かつ ambient 整格子に属するので $v\in L$ である。

ところが同ノート §1.4 はこの包含の cone を ④ とし、その余核の捩れを測り、§2.2 の CONE-B では今度は「$L$ は飽和とは限らない」と仮定する。さらに深さ 2 で $\operatorname{coker}(L\hookrightarrow\mathrm{ls})$ と $\operatorname{coker}\beta_k$ が同じ捩れを持つとする。これらは現定義と両立しない。

修理には少なくとも二格子を分ける必要がある。

\[
L_{\rm gen}^{\mathbf Z}
:=\mathbf Z\langle\text{実際の Ihara 括弧語}\rangle,\qquad
L_{\rm sat}^{\mathbf Z}
:=(\mathbf QL_{\rm gen})\cap\mathrm{ls}^{\mathbf Z}.
\]

測り得る捩れは $L_{\rm sat}^{\mathbf Z}/L_{\rm gen}^{\mathbf Z}$ であり、$L_{\rm sat}^{\mathbf Z}\hookrightarrow\mathrm{ls}^{\mathbf Z}$ の余核捩れではない。④ の複体、$\beta,\rho,e$ の各格子をこの区別で再定義しない限り、「④ の捩れ $=\mathbf Z/691$」には一意な意味がない。

### P1.2 Brown 原文が与えるもの

papers/brown-2013-1301.3053-depth-graded-motivic-mzv.pdf の頁画像を照合した。

- p.21 の (7.8) は $\mathbf Q$ 上の exact sequence であり、正準な $\mathbf Z$-格子の exact sequence ではない。
- p.24 では exceptional elements の motivic 性は一般には Conjecture 3 である。
- p.25 の $e$ は “defined over Z” とされる一方、周期多項式空間の “non-trivial isomorphism” を介して differential と比較される。この同型が選択格子上 unimodular とは書かれていない。
- motivic 性の計算確認も論文中では weight 30 までである。

従って Brown は、工房が必要とする target lattice、座標変更の $GL_n(\mathbf Z)$ 性、全重みでの motivic 比較を供給していない。これは cone_design_v1.md 自身の CONE-GAP-1/2 と一致する重大な留保である。

### P1.3 北極星への同値はない

たとえ格子を修理しても、

\[
E(k,p):=\operatorname{Tor}_p\operatorname{coker}(e_k)\ne0
\]

は depth 4 の linearized double-shuffle / motivic Lie 側の格子欠損である。これと

\[
\operatorname{im}(\mathrm{Ih}_N)\ne GT(N)
\]

を結ぶ比較定理は積荷中にない。$E(k,p)$ から非算術 shadow への含意も、その逆も示されていない。有限 shadow の非全射が depth 4 に必ず現れる理由も、$e$ の非飽和が genuine shadow を生成する理由もない。

正しい反例の定義は次である。

- dihedral 予想については、$K\in\mathrm{Dih}$ に対し
  \[
  GT(K)=GTSh(K,K),\qquad
  GT(K)\setminus\operatorname{im}(\mathrm{Ih}_K)\ne\varnothing
  \]
  となる具体的な arithmetical でない shadow を与えること。
- 北極星については、正本の isolated/cofinal 系に属する $N$ で、$GT(N)$ の元が算術像に入らないことを示すこと。一般 $N$ なら先に settled/genuine の型を確認する。

$E(k,p)$ は、比較射 $E\Rightarrow CE$ または $CE\Rightarrow E$ が立つまでは **proxy/alarm** とだけ呼ぶ。従って主編纂 §1.1 の箱入り同値と「反例エンジン」の語は撤回が必要である。

## P2 — 閉扉の敵対的監査

### 扉 1（有限集合のサイズ一致）

固定した有限窓で、算術像 $A\subseteq GT(N)$ が正しく構成され、$|A|=|GT(N)|$ なら $A=GT(N)$ は恒真である。**その窓に限り批准**する。サイズ不一致窓、genuine/isolated を確認していない inventory、別の窓への外挿は射程外である。

### 扉 2（CRT-INJ）— 破れる

$N=N_p\cap N_q$ から

\[
GT(N)\hookrightarrow GT(N_p)\times GT(N_q)
\]

が得られるという単射部分は妥当である。$m$ については、法が互いに素とは限らないので「lcm による合同両立性」と呼ぶ方が正確である。しかし §1.2 の次の推論は偽である。

> 合成位数でだけ現れる非算術 shadow があれば、直積の大きさを超えなければならない。

非算術性は **GT の新元数**ではなく **一つの Galois 元による同時実現可能性**の欠如で起こり得る。抽象的な最小反模型は

\[
GT(N)=C_2\times C_2,\qquad
\operatorname{im}(G_{\mathbf Q})=\{(0,0),(1,1)\}
\]

である。二つの座標射影は各々全射だが、$(0,1)$ は同じ Galois 元では実現できない。$GT(N)$ は直積以下の大きさのままで、単射性と完全に両立する。

必要なのは単射ではなく、少なくとも

\[
\operatorname{im}(\mathrm{Ih}_N)
=GT(N)\cap
\operatorname{im}\bigl(
G_{\mathbf Q}\to GT(N_p)\times GT(N_q)
\bigr)
\]

の右辺を **座標別でなく同時像として**決定することである。体の共通部分・共通商に由来する entanglement がまさに未検査である。よって **扉 2 は OPEN**。

### 扉 3+4（COMPACT-COMPLETE）— 条件つきで通る

連続写像 $G_{\mathbf Q}\to\varprojlim GT(N)$ について、$G_{\mathbf Q}$ のコンパクト性と有限交叉性を用いれば

\[
\operatorname{im}(\mathrm{Ih})
=\varprojlim_N\operatorname{im}(\mathrm{Ih}_N)
\]

は通る。ただし $N$ が directed な有限商系で、遷移写像が互換であり、その逆極限が問題の $\widehat{GT}$ と同定されることが前提である。工房の sampled window 群がその cofinal 系を尽くすことは WR-6 の未完事項である。

従って「正しい cofinal 系の全有限段が算術的なら極限も算術的」は批准するが、「現在の窓プログラムは原理完備」「扉は無条件に閉」は批准しない。未解決性が cofinality に集中した、という条件文までである。

### 扉 5（MOD-NOGO）— 指定された一点では通る

$p\ge5$、位数 $p^3$・指数 $p^2$ の modular 群、$Z=Z(M)=[M,M]\cong C_p$、$V=M/Z\cong\mathrm{std}$ という仮定下では証明は通る。

\[
Z\cong\Lambda^2V\cong\mathrm{sgn},\qquad
0\ne\wp:V\to Z
\]

が $S_3$-同変となり、$\operatorname{Hom}_{S_3}(\mathrm{std},\mathrm{sgn})=0$ に反する。この **正確な梯子型**は閉じる。中心・指数・加群型のいずれかが違う $p$-群や高次梯子まで閉じたとは言わない。

従って現時点の扉勘定は「扉 1 は該当有限窓のみ閉、扉 2 は開、扉 3+4 は cofinality 条件つき、扉 5 は指定群型のみ閉」である。無条件の閉扉 4 枚とは数えない。

## P3 — 定理監査

### TWIST-GCD-ABS / SEC-MOD / RIBET-SECTION

1. **SEC-MOD**: $c$ の像は $G$ で中心なので、両端 $G$-正規な任意の切片 $A/B$ に共役で自明作用する。従って作用群は $B_3/\langle c\rangle\cong PSL(2,\mathbf Z)=C_2*C_3$ の商である。導出は通る。
2. **TWIST-GCD-ABS**: $\dim_{\mathbf F_p}W=1$ なら作用像は可換なので $C_6$ の商であり、有限 $G$ なら $G^{\rm ab}$ と $\mathbf F_p^\times$ も経由する。従って
   \[
   \operatorname{ord}(\chi_W)\mid\gcd(e,6,p-1)
   \]
   は通る。$e=|G^{\rm ab}|$ を使う文には **finite $G$** を残す。無限 $G$ まで言うなら $e$ をアーベル化の exponent に置換する。
3. **UNIP-CHAR / RIBET-SECTION**: Ribet 像の $U\cong C_{691}$ は唯一の Sylow 691 で特性、共役作用は位数 690 である。原像・核が両端 $G$-正規な一次元切片を与え、TWIST の位数 6 上界と矛盾する。従って **Ribet の非分裂像そのものはどの $B_3$ 商の切片にもならない**という形は通る。

### CHI-DICHOTOMY — 結論が強すぎる

SEC-MOD から高次元表現について従うのは

\[
\operatorname{ord}(\det\rho_W)\mid6
\]

までである。これから次は従わない。

- $W$ の次元がちょうど 2 であること。
- $\det\rho_W=1$ であること。
- 高位数固有値が必ず $\{\chi,\chi^{-1}\}$ の対になること。
- その形が位数 $>6$ の唯一の carrier であること。

二次元でも一般形は $\{\chi,\delta\chi^{-1}\}$ で、$\delta=\det\rho_W$ は位数が 6 を割るだけで 1 とは限らない。三次元以上の既約 carrier も排除されていない。

批准できる弱形は次だけである。

> 位数 $>6$ の情報は、一次元正常切片にも determinant にも載らない。従って載るなら、非可換な高次元作用の determinant 以外の部分に載る。

追加仮定 $\dim W=2$ かつ $\det=1$ の下では、固有値対 $\{\chi,\chi^{-1}\}$ と、半単純な位数 $r$ に対する $r\mid p-1$ または $r\mid p+1$ は通る。W691-NARROW は **この枝の中だけ**の Dickson 分類依存の絞り込みであり、χ 扉全体の網羅定理ではない。

### CC-1★

無条件に正しい式は、奇素数 $p$ と偶数 $k$ について

\[
v_p\bigl(\zeta(k)\pi^{-k}\bigr)
=v_p(B_k)-v_p(k!),\qquad
p\mid\operatorname{num}\bigl(\zeta(k)\pi^{-k}\bigr)
\Longleftrightarrow v_p(B_k)>v_p(k!).
\]

$p>k$ で分子が割れる場合は自動的に $p\ge k+3$ となり、通常の非正則対に一致する。$p\le k$ では高い Bernoulli valuation が階乗分母を越える追加枝がある。「例外は $p^2$ 事象ただ一つ」は一般には偽である。最初の offset $j^*=1$ だけなら $v_p(B_k)\ge2$ が条件だが、$j^*\ge2$ では $v_p(B_k)\ge j^*+1$ が必要であり、さらに $k\ge p^2$ では Legendre valuation をそのまま使う必要がある。

従って CC-1★ は上の valuation 判定式に修正する。P2-1 は $j^*=1$ 枝の特殊化としてのみ引用する。

### BOUND-ID

\[
p\le n
\Longleftrightarrow p\mid n!
\Longleftrightarrow x^n/n!\notin\mathbf Z_{(p)}[x]
\]

という初等同値は通る。「Lazard 境界と Γ 境界が同じ線」は class $=$ weight を与える TRI-LCS の有効域内でのみ通る。原ノート自身が認めるように、その橋は境界で失効するため、post-Lazard 側へ同一視を外挿した TWIN-EDGE は定理ではない。共通の $1/n!$ が現れることは機構類似であり、境界外の比較定理ではない。

### GR-UB / NORM-1

GR-UB の抽象繊維不等式は上で述べた条件内で通る。しかし hunting chapter の NORM-1 の証明は末尾で明示的に「GR-UB の等号 $=$ 障害ゼロ」を併用している。これは $p=5,7$ で測ったビットであり、$p\ge11$ では未決である。

持ち上げ不能による総損失を $\delta_p\ge0$ と置けば、正しい形は GR-GAP-1 の同一視も仮定して

\[
\boxed{
\operatorname{def}_p
=-m_{\rm std}(R_p)-\delta_p
},\qquad
\delta_p=0
\Longleftrightarrow
\text{全段の持ち上げ障害がゼロ}.
\]

Maschke と STD-DIM が与えるのは graded layer の差 $-m_{\rm std}(R_p)$ であり、空繊維を消さない。従って「NORM-1 は 1 行の定理」「痩せ幅の恒等式は常に定理」は撤回し、**上界＋障害項**に戻す。

## P4 — 実験列の監査と修理案

現実験列は健康とは判定しない。優先順位 0 に定義修理がなく、CRT entanglement と (B) 表現読みを撃つ実験がなく、W691-SCAN は作用群を正常切片へ持ち上げる段を欠く。

### P4-0 DEF/LATTICE-COMPARE（最優先・紙）

1. $L_{\rm gen}$ と $L_{\rm sat}$ を分離し、どの SNF がどの商を測るか exact sequence を書く。
2. $\mathsf P^{\mathbf Z}$、$\mathrm{ls}^{\mathbf Z}$、商格子を固定し、Brown の non-trivial isomorphism が unimodular かを証明するか、結果を「選択格子依存」と凍結する。
3. $E(k,p)$ から finite-shadow counterexample への比較射を定理として提示する。無ければ E は proxy と明記する。

これを通るまで、④/e sweep は診断器であって反例検出器ではない。

### P4-1 CRT-ENTANGLE（新設）

算術較正済みの二窓 $N_1,N_2$ を選び、$N=N_1\cap N_2$ について

\[
X=\operatorname{im}\bigl(
GT(N)\to GT(N_1)\times GT(N_2)
\bigr)
\]

と、Galois の **同時像** $A$ を別々に求める。対応する有限体 $L_1,L_2$ の共通部分 $L_1\cap L_2$ 上の制約を使い、$X\setminus A$ を探索する。各座標の全射性ではなく fiber-product compatibility が観測量である。

### P4-2 W691-EXT（W691-SCAN の置換）

作用群 $H\le GL(W)$ が $(2,3)$-生成であることは、$H$ 自身が $PSL(2,\mathbf Z)$ の商であることしか示さない。**加法群 $W$ が $B_3$ 商の正常切片になることは示さない。** 必要な設計は次である。

1. 候補 $H,W$ を分類する。
2. $H^2(H,W)$ により $1\to W\to E\to H\to1$ の拡大類を列挙する。
3. $B_3\twoheadrightarrow H$ に沿う pullback と braid-generator lift を調べ、$\langle\widetilde\sigma_1,\widetilde\sigma_2\rangle=E$ を確認する。
4. その後にだけ、得た拡大・固有指標が Galois/Ribet のどの算術データに対応するかを marking 付きで比較する。

pair_h2_design_draft_v1.md は方向としては正しいが、撤回済みの det $=\pm1$ 剛性を前提にし、Design A/B しか扱わない。二件が空でも (C) 全体の閉鎖にはならない。EXHAUST を満たすよう全面改訂が要る。

### P4-3 CMP-REP-1（CMP-GAP-1 を撃つ最小設計）

抽象 $\mathbf F_p[G]$-加群を全列挙するだけでは無意味である。例えば $M_5$ は $G^{\rm ab}=C_{10}$ なので、$p=11$ で位数 10 の一次元表現が存在することは定義から自明で、反例への配管を何も示さない。

まず窓から関手的に得る表現を一つ固定する。最小候補は、正常核 $N\triangleleft B_3$ の mod-$p$ abelianization

\[
V_p(N):=N/[N,N]N^p
\]

に対する $G=B_3/N$ の共役作用である。凍結する問いは二段に分ける。

1. **表現段**: $M_5,p=11$ で位数 10 の character が $V_{11}(M_5)^{ss}$ に実際に現れるか。
2. **比較段**: その isotypic 成分へ Galois/cyclotomic データから来る正準比較写像が存在し、像が非零か。

陰性ならこの関手上の (B) 道だけが閉じる。陽性でも container の存在までで、非算術 shadow とはならない。この null/positive implication を DOMAIN-PIN に事前登録する。別の tangent/cohomology 関手を採るなら、同じく source、target、自然性、算術比較射を固定する。

### P4-4 GR-UB-PF / obstruction

$L_k$ を全 relation について書き、$\ker L_k=\mathcal S_{k+1}$ を紙で同定する。その後 $p\ge11$ の $\delta_p$ を測る。これは NORM-1 の判別にはなるが、$\delta_p>0$ が直ちに算術反例になるわけではない。

## P5 — Sol が実際に反例を攻める順序

### 第一攻撃: composite entanglement

最優先は CRT の穴である。ここは既存の「閉扉証明」が実際に破れており、成功時に proxy を介さず定義どおりの反例へ届く。

1. isolated で算術像が既知の二窓 $N_1,N_2$ を、非自明な共通商を持つよう選ぶ。
2. $N=N_1\cap N_2$ を取り、$GT(N)$ の積内像 $X$ を exact に列挙する。
3. 対応する算術拡大 $L_1,L_2$ の交わりを決定し、$\operatorname{Gal}(L_1L_2/\mathbf Q)$ の積内像 $A$ を求める。
4. $x\in X\setminus A$ を探す。$N$ が isolated でなければ、さらに $x\in GTSh(N,N)$ を確認する。

この $x$ が得られれば、二つの素成分は各々算術的でも、その組は一つの Galois 元で実現不能という **真正の有限 shadow 反例**になる。

### 第二攻撃: arithmetic-marked section extension

$p=691$ の巨大群を作用群だけ走査するより、まず文献で算術像が pin された小さい $p=23$ 型を control とし、$H^2(H,W)$、braid lift、Galois marking の三段を一体で試す。成功条件は「表現が存在」ではなく、正常切片を持つ $B_3$ 商 $E$ と算術像の真の差を同時に与えることである。

### 第三攻撃: Brown saturation

格子と比較定理を修理できた後にだけ、$e$ 非飽和を狙う。それ以前に非飽和が出ても、格子依存の alarm であって反例ではない。

### 第四攻撃: lifting obstruction

$p\ge11$ で $\delta_p>0$ を探すのは野生帯モデルの反証として価値が高い。しかしそれは NORM/会計の反例であって、井原予想の反例とは別である。混同しない。

## P6 — 「成立側 約 8.5 割」への異議

**8.5 割は撤回すべきで、別の数値には置き換えない。**

- door は等確率でも独立でもない。cofinality、算術比較、格子選択は他の多数の実験を一括して無効化し得る。
- 実験宇宙は計算可能性と既知の構造で選ばれ、予想される全 counterexample 宇宙からの無作為標本ではない。
- 空振りは同一の表現論的機構を何度も再測定しているものを含み、件数を独立 evidence として加算できない。
- 本監査で P1、CRT、NORM-1、CHI 網羅性が崩れたため、従来の「閉扉数」を尤度に読み替える土台もない。

許されるのは序数的な表現、例えば「事前登録された local/Lazard/一部 census 範囲では成立側の証拠が増えたが、global comparison と composite entanglement は未決」である。数値確信度を出すなら、事前分布、各実験の反例下/成立下尤度、相関、探索母集団を先に公開する必要がある。

## P7 — 規約の批准

| 規約 | 裁定 | 必須修正・注記 |
|---|---|---|
| **CHI-CARRY** | **条件つき批准** | $W=A/B$ の両端が $G$-正規、かつ **$\dim_{\mathbf F_p}W=1$** と明記して初めて $\chi_W:G\to\mathbf F_p^\times$ とその位数が定義される。高次元では $\rho_W:G\to GL(W)$ と書き、det、指定元の固有値、作用像など測る不変量を個別に命名する。 |
| **DOMAIN-PIN 4 点** | **批准・強化** | 現四点に加え、source/target の関手、proxy から標的への論理矢印、factor filter、落とした因子、陽性/陰性時に何が言えるかを必記する。 |
| **EXHAUST** | **全面批准** | 「唯一」「残る候補」「完全閉鎖」の各語に、分類定理または有限全列挙の完全性証明を要求する。 |
| **PARITY-EIG** | **引用依存で批准** | Herbrand–Ribet、Vandiver/Soulé、Spiegelung の正確な仮定・指数規約・$\omega$-固有空間の向きを pin する。数論定理を本便で再証明した扱いにはしない。 |
| **REP-3CLASS** | **条件つき批准** | $S_3,p\ge5$ では三共役類上の character table が可逆なので使える。一般には「既約数だけ値を取る」だけでは不足し、評価行列の可逆性を示す。標数が群位数を割る場合は Brauer character の $p$-regular class または exact module 計算へ切り替える。 |

## W# — 監査範囲・格付け・未完事項

### W1

本返書には、走行中と指定された jac-chk2-modq、$k=12$ T4/T5、$k=13$ local HNF、未走行 W691-SCAN、未走行 P-DISC-1 の結果を含めていない。結果照会もしていない。完了済み cert の metadata だけを読み、再計算していない。

### W2

岩澤側の数論事実、Dickson 分類、Chevalley–Shephard–Todd、Kellner 表は文献引用の格に留めた。Brown については指定 PDF の該当頁画像を照合した。cert の独立再計算は行っていない。

### W3

本便で紙上導出が通るとした SEC-MOD、TWIST-GCD-ABS、RIBET-SECTION、STD-DIM、MOD-NOGO、COMPACT-COMPLETE もすべて **candidate** である。cross-checked は二系統照合が明記された生値にだけ使い、verified は使用しない。

### W4 — 追加エラー台帳

前哨監査の blocker 4 / major 8 / minor 7 と、主編纂 §2.3 の自己開示 11 件は信用負債として残す。本監査で追加・昇格した項目は次である。

| ID | 級 | 内容 |
|---|---|---|
| B114-1 | blocker | 飽和 $L$ の cone に torsion を置く定義矛盾＋北極星比較欠落 |
| B114-2 | blocker | CRT-INJ から算術的同時実現性を導く誤推論 |
| B114-3 | blocker | NORM-1 が未測の障害ゼロを使用 |
| B114-4 | blocker | CHI-DICHOTOMY 非網羅、W691 が切片拡大を未実現 |
| M114-1 | major | CC-1★ の「例外は $p^2$ のみ」が $j^*\ge2$ を落とす |
| M114-2 | major | BOUND-ID の境界外同一視が TRI-LCS の有効域を越える |
| M114-3 | major | COMPACT-COMPLETE を sampled windows の cofinality 完了へ過大解釈 |
| M114-4 | major | CMP-GAP-1 に正準表現関手・算術比較射がない |
| M114-5 | major | F6 の「176 因子すべて平坦」は 128 個の一次元因子だけに正す必要 |
| m114-1 | minor | pchi1_v2 / lins の完了 cert と主編纂のキュー・未走行表示が時点不整合 |
| m114-2 | minor | TWIST-GCD-ABS の $e=\lvert G^{ab}\rvert$ には finite $G$ を明記 |
| m114-3 | minor | torsweep 三素数の二つは既存 ritual cert 再利用で、三完全独立系ではない |

### W5

WR-6（正しい cofinal 系・極限の粒度）と ④-2 $(12,23)$ の機構は未完のままであり、成果として扱っていない。特に COMPACT-COMPLETE は WR-6 を不要にせず、むしろ全ての未決着をそこへ移す。

## 発送前の必須修正

1. §1.1 の箱入り同値と「④ の捩れ $=\mathbf Z/691$ ちょうど」を撤回し、$L_{\rm gen}/L_{\rm sat}$ と proxy/target を再定義する。
2. CRT 扉を OPEN に戻し、CRT-ENTANGLE を実験列へ追加する。
3. NORM-1 を $-m_{\rm std}(R_p)-\delta_p$ に、CHI-DICHOTOMY を「高次元・det 外」に弱める。
4. W691-SCAN を extension/H²/braid lift/arithmetic marking の四段設計へ置換する。
5. CMP-REP-1 の正準関手と比較射を事前登録する。
6. CC-1★、BOUND-ID、F6、完了 cert の時点表示を修正する。
7. 「約 8.5 割」を削除し、範囲付きの序数評価へ戻す。

以上を満たした改訂版なら再監査に進める。現版の最終判定は **BLOCK / 要 v1_2 再編纂**である。
