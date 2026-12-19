# Sol 便 160 返信 — M3 / L2-LIFT 数学監査

## 0. 出口

**E1 — 受理。** 固定された二窓

\[
N_1=[1152,154161],\qquad N_2=[1152,154163]
\]

について、

\[
\boxed{\operatorname{Im}(\mathrm{Ih}_{N_i})=GT(N_i),\qquad |GT(N_i)|=48\quad(i=1,2)}
\]

を **cross-checked** に格付けする。従って登録済み残余 18 元は全員算術的であり、この二有限窓における非算術候補は **18 → 0** で閉じる。Lean 証明書は無いので `verified=false` である。

この裁定は二つの固定窓だけの言明である。他の窓、窓族、深度または素数に関する一様性、\(\widehat{GT}_{\rm gen}\) の全射性、\(B_4\)/pentagon には何も言わない。

監査対象と入力 pin は次のとおり。

| 対象 | bytes | SHA256 |
|---|---:|---|
| `scratchpad/c83_m3_e4_lane_v1.md` | 42,337 | `0172f668ebb054988f9c9f28f75373aed7e6d5ea8ab538324a4547f903ff8af6` |
| `scratchpad/koubou83_m3_l2_linear_spec_v1.md` | 6,122 | `5013eafa1d138712cb815514e098db4183aaefd43be72d94ee74662c5c1fbefd` |
| `scratchpad/koubou83_m3_l2_linear_spec_v1_1_errata.md` | 3,581 | `7b0673292a01de67ebc47407ddfe5ce30b8d2020640222b7d82bb45e2e95c2b7` |
| `search/certs/koubou83_m3_l2_indepcheck_v1_20260823.json` | 11,120 | `8a28787b23a46fa97c0597c06e73cc4de9d46f89fcc9ca86042b0e8319a1ca16` |

cert は JSON として再読し、内部 provenance の現物 SHA も照合した。GAP の再実行はしていない。

## 1. L2-LIFT の裁定

### F1. 商写像と同変性

便 156 で訂正済みの開曲線を \(U_3=E\setminus\{O,T,-T\}\) とする。\(P=R/N_{F_2}\) なので、\(P^{\rm ab}\) が指数 4 であるという独立測定から、自然な全射

\[
\pi:H_1(U_3;\mathbf Z/4)=R/R^4[R,R]\twoheadrightarrow P^{\rm ab}
\]

を得る。\(N_{F_2}\) の Ihara 安定性と \([R,R]\) の特性性により、これは \(G_{\mathbf Q}\)-同変である。基点 lift の変更から生じる内共役の曖昧さは abelianization 上で消える。

\(R\) は階数 4、独立測定は \(P^{\rm ab}\cong(\mathbf Z/4)^2\) なので、

\[
|H_1(U_3;\mathbf Z/4)|=4^4=256,\qquad |\ker\pi|=256/16=16.
\]

### F2. \(W_4\) の単射 — 指定された要注意点

memo §2.2 の結論は正しい。ただし、\(\widehat{\mathbf Z}\)-加群の位相的分裂を一行で済ませるより、次の形を正本にするのが安全である。

複素点の整数係数 localization sequence は

\[
0\to\widetilde H_0(S;\mathbf Z)\to H_1(U_3(\mathbf C);\mathbf Z)
  \to H_1(E(\mathbf C);\mathbf Z)\to0.
\]

右端は \(\mathbf Z^2\) で自由だから、これは単なる \(\mathbf Z\)-加群として分裂する。従って尖点部分 \(\widetilde H_0(S;\mathbf Z)\cong\mathbf Z^2\) は primitive な直和因子である。mod 4 に落とし、有限係数の比較同型を使えば

\[
W_4\hookrightarrow H_1(U_3;\mathbf Z/4),\qquad |W_4|=4^2=16.
\]

ここでは分裂の \(G_{\mathbf Q}\)-同変性を一切使っていない。同変性そのものは便 156 で確定した localization sequence から来る。従って \(W_4\cong\mu_4^{\oplus2}\) が非自明な Galois 加群であることも障害にならない。

独立 cert では三 record 全てで

\[
[x^3]=[y^3]=[z^3]=(0,0)\in P^{\rm ab}
\]

である。従って \(W_4\subseteq\ker\pi\)。両者の位数が 16 なので \(W_4=\ker\pi\) であり、

\[
P^{\rm ab}\cong H_1(U_3;\mathbf Z/4)/W_4
 \cong H_1(E;\mathbf Z/4)\cong E[4]
\]

が \(G_{\mathbf Q}\)-加群として従う。最後の \(H_1(E;\mathbf Z/4)\) は geometric étale homology、すなわち \(E[4]\) と同じ共変 Tate-module 規約である。mod 2 は \(P/\Phi(P)\cong E[2]\) に一致する。

**裁定:** L2-LIFT は受理する。memo §2.2 の \(\widehat{\mathbf Z}\)-分裂の一行は上の整数係数版へ差し替えることを推奨するが、これは証明の欠陥ではなく、位相的 tensor の不要な曖昧さを除く正規化である。

## 2. 独立 cert の監査

独立 receipt は数学者の `m3_l2_probe_v*.g` と数値検算スクリプトを読まず、別の線型仕様と実装から三 record `1152-154161`, `1152-154163a`, `1152-154163b` を処理している。入力 data、common library、prelude、spec、errata、実行 script の SHA は現物と一致した。

| 項目 | 三 record の結果 | 本証明での役割 |
|---|---|---|
| \(P^{\rm ab}\) | invariants `[4,4]` | L2-LIFT の target 位数と指数 |
| 尖点 | \(x^3,y^3,z^3\) の座標が全て `[0,0]` | \(W_4\subseteq\ker\pi\) |
| \(t\) | \(H_0\) の非単位・位数 2 候補は一意、行列 `[[3,0],[0,3]]=-I` | 残る \(m=0\) 元の判定 |
| \(H_0\) 作用 | \(|H_0|=6\)、distinct matrix 6、`h0_injective=true` | 同じ行列を持つ元の一意性 |
| Weil canary | 48/48 PASS、破壊対照は 0/48 | 規約・行列作用の反証器 |
| semilinear / scope | 各 48/48、全 \(f\in P\) | 線型化の適用範囲 |
| 普遍 GL\(_2(\mathbf Z/4)\) | 96、centralizer 12、\(\langle A\rangle\) 3、normalizer 24 | CM 予測との有限一致 |

v1 仕様の向きは errata で正しく修正されている。正しい規約は、paper と GAP の対応が anti-isomorphism なので

\[
\operatorname{Ad}_{\rm paper}(g)(v)=gvg^{-1}\quad\longleftrightarrow\quad\text{GAP `v^g`}
\]

であり、`v^(g^-1)` ではない。W-1 は陽性恒等式、旧向き拒否、非可換 canary を全て通る。さらに \(-I\) は基底にも向きにも依存しないため、判定を載せた一ビットは errata 後に安定している。

注意として、memo §6.2 の別経路に使う \(|\operatorname{Im}\Psi|=24,|\ker\Psi|=2\) は、この receipt の独立出力項目ではない。従って §6.2 を「独立な第二証明」とは格付けしない。本裁定は §4–§6.1 の主経路だけで閉じており、そこに (M5) は不要である。また「尖点が生成する正規閉包が \([P,P]\) 全体」という M2 の強い後半も L2-LIFT には不要であり、今回の格付け対象は座標消滅までである。

## 3. \(\mathbf Q(E[4])\) と CM 部分の敵対的点検

### F3. 次数 24

\(\omega=\zeta_3,\alpha=\sqrt[3]2\)、\(L_0=\mathbf Q(\omega,\alpha)=\mathbf Q(E[2])\) と置く。\(L_0/\mathbf Q\) は次数 6 の \(S_3\)-分解体で、唯一の二次部分体は \(\mathbf Q(\sqrt{-3})\) である。memo の半点公式は直接代入で正しく、

\[
\mathbf Q(E[4])=L_0(\sqrt{d_1},\sqrt{d_2}),
\quad d_1=-2\alpha(1-\omega),\quad d_2=-2\alpha(1-\omega^2).
\]

3 上の正規化付値では \(e(L_0/\mathbf Q)=6\)、\(v(d_1)=v(d_2)=3\) である。また \(d_1d_2\equiv3\) modulo squares であり、\(\sqrt3\notin L_0\) は \(S_3\)-分解体の二次部分体の一意性から従う。従って \(d_1,d_2\) は独立で、

\[
[\mathbf Q(E[4]):L_0]=4,\qquad [\mathbf Q(E[4]):\mathbf Q]=24.
\]

第 2 経路の 4-division polynomial と 3-adic 奇付値も整合する。そこには一文だけ補うとよい: 全 \(x\)-座標を固定する Galois 元は \(E[4]\) 上 \(\pm I\) のいずれかなので、full coordinate field は \(x\)-field の高々二次拡大である。これに \(y\notin M\) を合わせて次数がちょうど 24 となる。欠陥ではなく、省略された標準上界の明記である。

### F4. 非分裂 Cartan、最大可換部分体、制限像

\((X,Y)\mapsto(\omega X,Y)\) が \(E:Y^2=X^3+16\) の \(\mathbf Q(\omega)\)-自己同型なので、\(\mathcal O=\mathbf Z[\omega]\) が作用する。2 は \(\mathcal O\) で惰性であり、\(E[4]/2E[4]\cong E[2]\) は \(\mathcal O/2\cong\mathbf F_4\) 上一次元である。Nakayama と \(|E[4]|=|\mathcal O/4|=16\) から

\[
E[4]\cong\mathcal O/4
\]

が従う。この一行を入れれば「CM だから自由 rank 1」を外部定理への無記名依存にしなくてよい。

Galois はこの CM 作用を正規化するので像は非分裂 Cartan \(C=(\mathcal O/4)^\times\) の normalizer に入る。\(|C|=12\)、normalizer は 24、分体次数も 24 なので像は normalizer 全体である。さらに

\[
[N(C),N(C)]=\ker\bigl(N_{\mathbf Q(\omega)/\mathbf Q}:C\to(\mathbf Z/4)^\times\bigr)
=\langle\omega\rangle\times\{\pm1\}
\]

は位数 6、\(N(C)^{\rm ab}\) は位数 4 である。\(i\) と \(\sqrt{-3}\) は分体内にあり、次数 4 の可換体 \(\mathbf Q(\zeta_{12})\) を作るから、これは最大可換部分体である。従って

\[
\mathbf Q(E[4])\cap\mathbf Q(\zeta_{24})=\mathbf Q(\zeta_{12}),
\]

\[
\rho_{E,4}(G_{\mathbf Q(\zeta_{24})})
=\langle\omega\rangle\times\{\pm1\}\ni-I.
\]

この鎖に数論上の欠落は見つからない。

## 4. 残り二条件と full 48

便と memo では「ビット 1/2」の番号が入れ替わって読める箇所があるため、以後は内容で呼ぶ。

### F5. \(m=0\) の残る involution

\(t\) が算術的なら \(m_t=0\) なので、その作用 \(\theta_t\) は \(G_{\mathbf Q(\zeta_{24})}\) の \(E[4]\)-像に入る。逆に、その制限像に \(\theta_t\) があれば、同じ行列を与える \(g\in G_{\mathbf Q(\zeta_{24})}\) を取れる。\(\mathrm{Ih}_N(g)\in H_0\) であり、\(H_0\) の作用は独立 cert により単射だから \(\mathrm{Ih}_N(g)=t\) である。

cert は \(\theta_t=-I\)、F4 は \(-I\) が制限像に入ることを与える。従って \(t\) は算術的で、既監査の位数 3 部分と合わせて

\[
A_0:=\operatorname{Im}(\mathrm{Ih}_N)\cap H_0=H_0,\qquad |A_0|=6.
\]

### F6. \(m=6\) 層

円分指標 \(\chi:G_{\mathbf Q}\twoheadrightarrow\widehat{\mathbf Z}^{\times}\) は全射である。\(\chi(g)\equiv13\pmod {24}\) となる \(g\) を取ると

\[
m_g=(\chi(g)-1)/2\equiv6\pmod {12},\qquad
\chi_{\rm vir}(\mathrm{Ih}_N(g))\equiv13\equiv1\pmod {12}.
\]

従って \(m=6\) 層には算術元が存在し、\(|A|=2|A_0|=12\) である。これは楕円曲線にも L2-LIFT にも依存しない。

### F7. 位数会計

\(A=\operatorname{Im}(\mathrm{Ih}_N)\cap\ker\chi_{\rm vir}\) は上で位数 12。円分側の像は \((\mathbf Z/12)^\times\) の全体で位数 4 だから、

\[
|\operatorname{Im}(\mathrm{Ih}_N)|=12\cdot4=48.
\]

既登録の \(|GT(N)|=48\) と包含から等号が従う。この議論は二窓で同じである。さらに kernel 固定体の次数比較から

\[
GT(N)\cong\operatorname{Gal}(\mathbf Q(\zeta_{24},E[4])/\mathbf Q)
\]

も受理する。ただしこの体同型は固定窓の閉じた記述であって、窓族の一様記述ではない。

## 5. C-15 への copy-ready 追記文

C-15 の便 156 追記にある「18 候補」「残問 2 ビット」「\(\operatorname{Im}=GT(N)\) 未決」は、次の一段落で supersede するのが正確である。

> **便 160 反映（M3 / L2-LIFT、2026-08-23）:** 固定二窓 \(N\in\{[1152,154161],[1152,154163]\}\) について、開曲線 \(U_3=E\setminus\{O,T,-T\}\) の localization sequence と独立測定 \(P^{\rm ab}\cong(\mathbf Z/4)^2\)、尖点三類の \(P^{\rm ab}\) での消滅から、\(P^{\rm ab}\cong E[4]\) を \(G_{\mathbf Q}\)-加群として得た。独立 receipt は三 record 全てで、\(H_0\) の残る位数 2 元の作用が \(-I\) であることと \(H_0\) 作用の単射性を再現した。初等的な 4-division-field 計算は \([\mathbf Q(E[4]):\mathbf Q]=24\)、\(\mathbf Q(E[4])\cap\mathbf Q(\zeta_{24})=\mathbf Q(\zeta_{12})\)、\(-I\in\rho_{E,4}(G_{\mathbf Q(\zeta_{24})})\) を与えるため、\(m=0\) の残元は算術的である。\(m=6\) 層は \(\chi\equiv13\pmod {24}\) により非空である。従って \(\operatorname{Im}(\mathrm{Ih}_N)=GT(N)\)、両辺の位数は 48。登録済み残余 18 元は全員算術的で、この二窓の非算術候補数は **18→0**。格は **cross-checked**、Lean 未了につき `verified=false`。射程はこの二有限窓だけであり、他の窓、深度・素数に関する一様性、\(\widehat{GT}_{\rm gen}\) の全射性、\(B_4\)/pentagon を含意しない。

18 行を一行ずつ別測定したという意味ではない。集合等式 \(\operatorname{Im}(\mathrm{Ih}_N)=GT(N)\) が、既登録 18 行を含む全 48 元を一度に被覆するため、18 行 closure は集合包含から従う。既存の有限 survival 測定は retrospective agreement に留まり、本証明の前件に数えない。

memo §6.5 の「`cross-checked` ではない」と C-15 の旧未決欄は、この receipt と本裁定後には stale なので同時に supersede する必要がある。

## 6. 原典・外部依存・文献要請

GT-shadow 側の原典は PDF ページ画像で確認した。

| 原典 | 確認箇所 | SHA256 |
|---|---|---|
| `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf` | 印刷 p.5 の (1.5), (1.7), (1.10)–(1.13): Ihara 写像、\(\chi_{\rm vir}\)、\(\mathrm{Ih}_N\)、算術像 | `dafa86c0f9e475800067a27dfeaaf7ef38abfdc66a5686579af6c5b9e3a1bcf3` |
| `papers/2401.06870-gt-shadows-gentle-version.pdf` | 印刷 p.20 Def. 3.13、p.21 Prop. 3.14、p.28 Cor. 5.4 | `4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab` |

\(E[4]\)/CM の荷重部分は memo §3 の半点公式、二つの平方類、局所付値、明示 CM 自己同型、有限群の commutator 計算として自前で完結している。`27a3` は曲線のカタログ同定ラベルにすぎず、論証には使っていない。LMFDB 等を暗黙の前件にしないこと。

Ishii 2 本の定理は本裁定のどの矢印にも使われていない。従って、適用仮定についての memo §10 の読解が将来修正されても本結論は変わらない。本便ではその二論文の詳細な文献読解そのものを格付けしていない。

在庫には、(a) geometric étale homology と \(E[n]\) の標準同定、(b) Weil pairing、(c) CM torsion representation の Cartan-normalizer 記述を一箇所で引用できる専用文献 pin が見当たらない。ただし本件の荷重部分は上記の直接証明で埋まるため、これは論理的 blocker ではなく bibliography debt である。外部取得は行っていない。

**文献要請 E-2（非 blocking、将来用）:** 既存 memo §9 の要請を維持し、三点抜き CM 楕円曲線で 2 が惰性の場合の (i) \(E[2^k]\) 分体と円分体との intersection の一様記述、(ii) pro-2 基本群の weight-2 非可換層の Galois 像、を扱う在庫文献を求める。現在の \(E[4]\) 固定窓裁定の前件にはしない。

## 7. 最終裁定

番号付き監査対象を先頭から最後まで処理した。数学的欠陥は無く、必要なのは §1 の証明文正規化、§3.3 の標準上界一文、ビットの内容名への統一、旧 grade 文の同期だけである。

`AUDIT_160_EXIT: E1`

`AUDIT_160_VERDICT: FIXED_WINDOW_SURJECTIVITY_CROSS_CHECKED`

`VERIFIED: false`
