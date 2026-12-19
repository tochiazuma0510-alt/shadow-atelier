# B4 face-core 監査（rho 軌道版、2026-08-16）

## 結論

face-core の五つの deletion は、五角形を恒等化しない。正本の Hurwitz 写像
\(\rho\) と A.18 の 25 合成を使うと、正規化された
\(f\in[F_2,F_2]\) に対して

\[
 d_0(\widetilde D(f))=d_1(\widetilde D(f))=
 d_2(\widetilde D(f))=d_4(\widetilde D(f))=1,
 \qquad
 d_3(\widetilde D(f))=f(a,b)f(b,a).
\]

従って face-core は「五角形恒真」を与えず、条件 (I) の欠陥を \(d_3\)
で検出する。例えば交換子を \([u,v]=u^{-1}v^{-1}uv\) とし
\(f=[x,[x,y]]\) とすれば、\(A=a^{-1},B=b^{-1}\) の自由群で

\[
 f(a,b)f(b,a)=A B A b a B B a b A b a\ne1.
\]

この計算は campaign138 の `edge()` 分岐を使用せず、
`search/probe/hsp7_gap_v1/stage2_k05.g:65--86` の sphere/Hurwitz 式だけで行った。

ただし raw face-core 自体はまだ B4 の有限指数正規部分群ではない。\(\rho\) は
5-cycle の orbit であり、\(B_4/PB_4\simeq S_4\) の作用ではないため、\(\rho\)-閉包
だけから B4-normality は従わない。以下の S4-core を取る必要がある。

## 1. \(N_0\) の有限指数と正規性

\(G_{05}=PB_4/\langle\Delta_4^2\rangle\) とし、\(q_M:PB_3\to Q_M:=PB_3/M\)
を有限商とする。正本の deletion を \(d_i:G_{05}\to PB_3\) と書けば

\[
 \Psi=(q_Md_0,\ldots,q_Md_4):G_{05}\longrightarrow Q_M^5,
 \qquad N_0=\ker\Psi.
\]

従って
\[
 [G_{05}:N_0]=|\operatorname{im}\Psi|\le |Q_M|^5<\infty,
\]
かつ \(N_0\triangleleft G_{05}\)。\(PB_4\) への引き戻し
\(\widetilde N_0\) も有限指数かつ \(PB_4\)-正規である。

一方、これだけでは \(B_4\)-正規とは言えない。正しい B4 版は

\[
 N_0^{B_4}:=\bigcap_{\sigma\in S_4}
       \sigma\widetilde N_0\sigma^{-1}.
\]

これは有限個の共役の交わりなので有限指数かつ \(B_4\)-正規であり、
\(N_0^{B_4}\subseteq\widetilde N_0\) である。raw \(N_0\) 自体を B4-normal と呼ぶには、
全 \(\sigma\in S_4\) について deletion family と \(M\) の商が同変であることを別途
証明しなければならない。`stage2_k05.g:76--86` の \(\rho^5=1\) はこの 24 元の
S4 条件の代用にならない。

## 2. A.18 の 25 合成（完全な分類）

各 \(i\) について
\[
 (A_i,B_i,C_i,D_i,E_i,F_i):=
 (d_iX_{12},d_iX_{13},d_iX_{14},d_iX_{23},d_iX_{24},d_iX_{34}).
\]
 A.18 の順序を保った \((x_{12},x_{23},x_{13})\) の像は

\[
\begin{array}{c|c}
 \text{coface }\phi_j & d_i\phi_j(x_{12},x_{23},x_{13})\\ \hline
 \phi_{123} &(A_i,D_i,B_i)\\
 \phi_{234} &(D_i,F_i,E_i)\\
 \phi_{12,3,4} &(B_iD_i,F_i,C_iE_i)\\
 \phi_{1,23,4} &(A_iB_i,E_iF_i,C_i)\\
 \phi_{1,2,34} &(A_i,D_iE_i,B_iC_i).
\end{array}
\]

したがって、paper (2.4) の induced subgroup は正確に

\[
 K=\bigcap_{i=0}^4\bigcap_{j\in\{123,234,12,3,4,1,23,4,1,2,34\}}
       \ker(q_Md_i\phi_j).
\]

これは paper の (2.4) と Proposition 2.2（`2008.00066-what-are-gt-shadows.txt:586--625`）
を face-core に展開したもの。25 行を一つの `edge()` 表に置き換えてはならない。

正本の \(\rho\) を自由群で展開し、\(A=a^{-1},B=b^{-1}\) とすると、行は

\[
\begin{array}{c|rrrrrr}
i&X_{12}&X_{13}&X_{14}&X_{23}&X_{24}&X_{34}\\ \hline
0&a&AB&1&b&1&1\\
1&1&1&1&b&BA&a\\
2&b&1&BA&1&a&1\\
3&b&BA&a&a&AB&b\\
4&1&a&AB&1&1&b.
\end{array}
\]

これは `stage2_k05.g:67--86` の
\(x_{15}=(X_{12}X_{13}X_{14})^{-1}\)、
\(x_{25}=(X_{12}X_{23}X_{24})^{-1}\)、
\(x_{45}=(X_{14}X_{24}X_{34})^{-1}\) と rho orbit の直接代入で得た。

## 3. \(K\le M\)、指数 81、commutator の境界

\(PB_3=F_2\times\langle c\rangle\)、
\(c=x_{23}x_{12}x_{13}\) とする。\(d_0\phi_{123}\) は \(c\) を殺し、
\(F_2\) 上では \(x_{12}\mapsto a,x_{23}\mapsto b\) となる canonical projection
である。従って

\[
 K\subseteq\ker(q_Md_0\phi_{123})
       =M_{F_2}\,\langle c\rangle.
\]

今回の roof では `docs/notes/ihnec_v1.md` の ROOF 行（P-IHN-1/2/3、
`L570--580`）にある \(c\in M\) を使えるので
\(M=M_{F_2}\times\langle c\rangle\)、従って **\(K\le M\) は閉じる**。
一般の \(M\) で \(c\notin M\) なら、ここから出るのは
\(K\le M\langle c\rangle\) だけであり、\(K\le M\) としてはいけない。

「\(K=M\cap\ker(\exp\bmod18)\)、\([M:K]=81\)」はこの face-core の式からは
出ない。1 次元の \(\exp\bmod18\) の像の位数は高々 18 なので、指数 81 にはなり得ない。
指数 81 を述べるなら、別に

\[
 \epsilon_9:F_2\to C_9\times C_9,
 \quad \epsilon_9(a)=(1,0),\quad \epsilon_9(b)=(0,1),
\]

を定義し、\(\epsilon_9|_M\) の全射性と
\(K=M\cap\ker\epsilon_9\) を証明する必要がある。そのときだけ
\([M:K]=81\)。既存の \(\mathfrak F_0\simeq C_9\times C_9\) は
`ihnec_v1.md:L570--577` の GT(M) の fiber の大きさであって、face-core の
\(M/K\) との同一視ではない。

同様に、face-core から得られる自然な商は
\(F_2/M_{F_2}\simeq PB_3/M\)（\(c\in M\) の場合）である。
\([M,M]\) と \([K,K]\) の同型、または別の「commutator isomorphism」は
この計算には含まれず、提示写像と kernel の replay が必要である。

## 4. charming lift の相対核

\(K\le M\) の reduction で、固定した \(f_M\in F_2/M_{F_2}\) の raw lift を一つ
\(f_0\) とすると、raw な全 lift は

\[
 f_0\,(M_{F_2}/K_{F_2}),
 \qquad
 \ker\bigl(F_2/K_{F_2}\to F_2/M_{F_2}\bigr)
     =M_{F_2}/K_{F_2}.
\]

従って \(K=M\cap\ker\epsilon_9\) が別途証明されている場合は、raw fiber は 81
個であり、charming/hexagon/onto 条件を課した後の集合はその部分集合（基点を選べば
torsor の部分）である。face-core だけから lift の一意性は出ない。\(m\) の lift
はさらに \(m_K\equiv m_M\pmod{M_{\rm ord}}\) という別座標で扱い、f-fiber と
混同しない。`ihnec_v1.md:L631--643` の \(M_{\rm ord}=18\) の議論もこの scalar
座標だけを拘束する。

## 5. \(\widetilde D\) の自由簡約と非恒真性

PENT-FORM' の正本（`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:143--164`）
の語を

\[
 \widetilde D(f)=
 f(x_{45},x_{34})^{-1}f(x_{12},x_{15})^{-1}
 f(x_{23},x_{34})f(x_{45},x_{51})f(x_{12},x_{23})
\]

とする。上の 5 行から五つの引数対は

\[
\begin{array}{c|ccccc}
i&1&2&3&4&5\\ \hline
0&(1,1)&(a,b)&(b,1)&(1,b)&(a,b)\\
1&(b,a)&(1,1)&(b,a)&(b,1)&(1,b)\\
2&(b,1)&(b,a)&(1,1)&(b,a)&(b,1)\\
3&(1,b)&(b,1)&(a,b)&(1,1)&(b,a)\\
4&(a,b)&(1,b)&(1,b)&(a,b)&(1,1).
\end{array}
\]

\(f\in[F_2,F_2]\) なら \(f(1,z)=f(z,1)=1\)。よって第 0,1,2,4 行では残る
2 因子が自由に相殺し、第 3 行だけが
\(f(a,b)f(b,a)\) を残す。例えば
\(f=[x,[x,y]]\) では上記の長さ 12 の reduced word が残るため、
**face-core は非退化な A-refinement の入口である**。

これは (2.20) と \(\widetilde D=1\) の同値（`2008.00066...:906--927`）を使う。
なお \(\widetilde D=D\) への同一視には condition (I) が必要であり、
`b4_direct_adjudication...:140--147` の PENT-FORM' と PENT-FORM を混同しない。

## 6. 一つの nonidentity で A にできる、正しい強化定理

単に「ある候補 lift の \(\widetilde D\) が非自明」だけでは、相対 kernel に別の
lift があるため A とは言えない。しかし universal presentation の relator provenance
まで持つ場合は、次の一つの witness で十分になる。

\(G=G_{05}\)、\(L\triangleleft G\) を「K05 relators と、五つの coface
\(\phi_j(M_{F_2})\) の全 relators の normal closure」とし、
\(U=G/L\) とする。`search/d972_b4_universal_v2.g:131--162` は canonical
\(j\) relators を一度作り、rho の 5 orbit を明示的に追加しているので、
この provenance が receipt で replay できることを必須にする。

**補題（fiber-independent defect）。** \(f'\equiv f\pmod{M_{F_2}}\) なら
\[
 \widetilde D(f')\equiv\widetilde D(f)\pmod L.
\]
実際、各五因子は A.18 coface の \(f\) の像であり、\(f'f^{-1}\in M_{F_2}\)
の像は L で 1 になる。従って \(\widetilde D\) の積にも同じ合同が成り立つ。

ゆえに有限商 \(\pi:U\twoheadrightarrow E\) と candidate \(f_M\) があって
\(\pi(\widetilde D(f))\ne1\) なら、**同じ M-class の全ての f-lift が fail**する。
このとき次を取る。

1. \(R=\ker(G\to U\xrightarrow{\pi}E)\)。
2. \(H=N_0\)（必要なら PB4 へ引き戻す）とし、\(R\cap H\) を取る。
3. \(B_4\)-正規性が未証明なら
   \(N=\operatorname{Core}_{B_4}(R\cap H)\) とする。

\(N\) は有限指数 B4-normal、\(N\subseteq H\) なので induced PB3 kernel は上の
議論で \(M\) に入る。一方 \(\widetilde D(f)\notin R\) だから
\(\widetilde D(f)\notin N\)。従って candidate shadow はこの NFI refinement
へ survive せず、Corollary 5.4
（paper `2008.00066...:3028--3030`）により fake、すなわち B4-A である。

この補題が使えるのは、(a) 158 relators が本当に五 coface の M-relators の normal
closure であること、(b) candidate の M-level typing/charming/validity、(c) \(M\) と
新しい \(N\) の NFI 条件、(d) finite quotient の independent replay、が全て揃う場合だけ。
任意の qM の d3 nonidentity をこの補題に置き換えてはいけない。
Corollary 5.4 自体は \(N\) の isolated 性を要求しない。isolated な有限群として
扱う場合だけ、別途その gate を立てる。

## 7. 次の最小 A-refinement と実装指示

次に走らせるべき対象は全 U の再探索ではなく、上の fiber-independent defect を保つ
最小の B4-stable chief quotient である。

1. 正本の 6 generator K05 と canonical j-relators から \(L\) を再構成し、
   `coface_count=5`, `rho_orbit_count=5`, `provenance_complete=true` を確認する。
2. \(S_4\) の共役を relator/word 写像として実装し、\(R\cap H\) の S4-core を取る。
   `rho` の 5-cycle だけで代用しない。
3. \(U=G/L\) の有限 chief series のうち、\(\delta_f=\widetilde D(f)\) の像が
   初めて非自明になる section \(C\) を選ぶ。最小候補は中心の elementary abelian
   section、次に非可換 chief factorである。\(C\) への射影が非自明なら full U の
   大きさや KBMAG 完備性は不要。
4. 各 972 candidate について \(\delta_f\) を C で評価する。非自明な一行が出たら、
   上の補題に従い \(R,H,N\) と relator provenance を receipt 化する。これは raw
   candidate 一個の失敗ではなく、M-class 全 fiber の失敗である。
5. checker は producer を import せず、(i) K05/rho、(ii) 25 coface 表、
   (iii) L の 5 orbit relators、(iv) \(\pi(\delta_f)\ne1\)、
   (v) S4-core inclusion、(vi) candidate typing、を別々に replay する。
   どれか欠けた場合の status は `A_CANDIDATE_PENDING_TYPE_OR_CORE` とし、
   A terminal としない。

### 最終判定

* **B4-B の face-core 一般化**: 恒真ではないので棄却。
* **raw \(N_0\) の B4-normality**: 未証明。S4-core が必要。
* **current roof の \(K\le M\)**: \(c\in M\) と canonical \(d_0\phi_{123}\) を使えば成立。
* **\([M:K]=81\) / commutator 同型**: face-core からは未成立。二座標 \(C_9^2\) の
  explicit exponent map と kernel equality が追加必要。
* **A の最短 terminal**: 158-relator universal quotient の chief quotientで
  \(\widetilde D(f)\ne1\) を一つ replay し、fiber-independent defect 補題と
  S4-core を通すこと。単独の candidate failure や qM の d3 値だけでは不足。

## 8. 優先順位変更後の B4-B 端末定理（972 行の量化を固定）

ここからは face-core の A 探索を止め、972 個を genuine とするために必要な
cofinal lift の命題を固定する。paper の Definition 3.12 / Corollary 3.13
（2008.00066-what-are-gt-shadows.txt:3014--3030）の正しい量化は、各 shadow
\(s\in\mathrm{GT}^{\heartsuit}(M)\) について

\[
 s\ {\rm genuine}
\Longleftrightarrow
\forall K\in{\rm NFI}_{M}(B_4)\quad
 X_K(s):=\{t\in\mathrm{GT}^{\heartsuit}(K):
             R_{K,M}(t)=s\}\ne\varnothing .
\tag{B4-B-Q}
\]

これは \(\exists K\,\forall s\) ではなく \(\forall s\,\forall K\,\exists t\) である。
また \(t\) は K ごとに別の有限 shadow でよく、同じ有限 kernel が全ての
refinement を制御するという意味ではない。

### 8.1 isolated cofinality と互換性

\[
\mathcal I_M:=
\{K\in{\rm NFI}^{\rm isolated}_{PB_4}(B_4):K\le M\}
\]
と置く。paper Proposition 3.9(A)（:2560--2605）と isolated intersection
(Prop. 3.15/3.6 の使用)から、次の二つを別々に pin する必要がある。

1. \(\mathcal I_M\) は下向き cofinal：
   任意の \(H\in{\rm NFI}_M(B_4)\) に対して \(K\in\mathcal I_M\) が存在し
   \(K\le H\)。
2. 任意の有限集合 \(F\subset\mathcal I_M\) に対し、有限交差
   \(K_F:=\bigcap_{K\in F}K\) を \(\mathcal I_M\) の元として扱えること。

この二点が閉じれば (B4-B-Q) の NFI 全量化を isolated 段だけで置き換えられる。
実際、\(K\le H\) で \(t\in X_K(s)\) を取れば、その reduction は \(H\) への lift
である。逆に、isolated 段の全 lift がなければ元の全量化も閉じない。
ただし current M が正しく typed な \(NFI_{PB_4}(B_4)\) であること自体は別 gate
であり、Q0 の有限 marked quotient や 158 relatorsだけでは代用できない。

### 8.2 一つの有限 kernelから何が言えるか

ある \(K_0\le M\) で 972 行全てに \(t_{s,K_0}\in X_{K_0}(s)\) があっても、
それは \(K_0\) 段の有限 lift しか証明しない。より細かい \(L<K_0\) へは
逆向きの map がなく、\(t_{s,K_0}\) から \(t_{s,L}\) は作れない。
正しい common-kernel 条件は、全ての有限レベル制約に対して

\[
\forall F\Subset\mathcal I_M\ \exists K_F\in\mathcal I_M,\quad
K_F\le\bigcap_{K\in F}K,\qquad
\forall s\in S_M\ \exists t_{s,F}\in X_{K_F}(s).
\tag{FIN-LIFT}
\]

である。ここで \(S_M\) は「972 行の scan 結果」ではなく、まず
\(S_M=\mathrm{GT}^{\heartsuit}(M)\) を証明した完全な target ledger でなければならない。
一つの \(K_0\) の all-pass は FIN-LIFT の \(F=\{K_0\}\) しか与えない。

### 8.3 逆極限/compactness の正しい向き

各 \(X_K(s)\) は有限集合であり、reduction により compatibility 条件
\[
R_{K,L}(t_L)=t_K\qquad(L\le K)
\]
を課せる。FIN-LIFT があれば、有限個の座標への射影は非空である。実際、有限
\(F\) の下界 \(K_F\) で選んだ \(t_{s,F}\) を各 \(K\in F\) へ落とせば、互換な
有限 tuple になる。従って有限離散集合の積の compactness から

\[
\varprojlim_{K\in\mathcal I_M}X_K(s)\ne\varnothing
\]
が従う。この coherent family は paper の Theorem 3.8
（2008.00066-what-are-gt-shadows.txt:2553--2560,2941--3010）の
\(\lim(\mathrm{ML})\) に入る global object を与える。

重要なのは論理の向きである。compactness は **全ての finite constraints に
lift があること**から coherent family を作るだけであり、M 段の 972 all-pass
から any \(X_K(s)\ne\varnothing\) を作らない。特に
\[
U_K^{\rm cand}\longrightarrow U_M^{\rm cand}
\]
の向き（sol/luna_reply_152_b4_semantic_bridge.md:30--45）では、M での norm
identity は K での identity を lift しない。有限 quotient、KBMAG の M-level
normal form、または 158 relator normal-closure membershipだけでは FIN-LIFT の
missing quantifierを埋められない。

### 8.4 972 行を有限証明書で B に昇格できる最小十分条件

以下のいずれか一つを、有限データだけでなくその symbolic theorem/proof として
提出すればよい。

* **Global-witness certificate（最小で強い形）**: 各 \(s\in S_M\) に対し、
  具体的な \(\widehat{GT}\) element \(T_s\)（または有限パラメータ族
  \(T(\lambda)\) と coverage theorem）を提示し、(a) global pentagon/hexagon、
  (b) M への reduction が ledger row \(s\)、(c) 972 rows が全 target shadow、
  を独立 replay する。global equation が theorem で閉じれば、全 refinement の
  lift は同じ \(T_s\) の各 reductionで得られる。
* **Uniform cofinal-lift theorem**: 任意の \(K\in\mathcal I_M\) と任意の
  \(s\in S_M\) に対して \(X_K(s)\ne\varnothing\) を、K をパラメータとする
  一つの有限証明（normal subgroup/extension/coface の induction）で示す。
  その theorem と 972-row coverage があれば (B4-B-Q) が直接閉じる。
* **Master-level theorem（条件付き）**: ある finite \(K_\ast\le M\) と、
  全 \(K\in\mathcal I_M,\ K\le K_\ast\) について
  \(R_{K_\ast,K}:X_{K_\ast}(s)\to X_K(s)\) が全ての s に対して onto
  だと証明する。この structural surjectivity theorem がある場合のみ、
  \(K_\ast\) での 972 lifts が全段の lifts を与える。onto を有限計算の
  all-pass と取り違えてはならない。

従って最小 receipt schema は、M_typed、S_M_complete=972、global-witness
または uniform/master theorem の proof id、各 row の M-reduction、そして
independent checker の coverage/compatibility ledger である。norm_empty=972
だけ、または finite \(K_0\) での all_pass=972 だけを B4-B terminal とする
receipt は不十分である。

### B4-B の最終裁定

現時点で閉じているのは、(i) isolated cofinality theorem を使ったなら
全 NFI 量化を isolated 段へ縮約できること、(ii) **全** isolated 段での
finite lift（FIN-LIFT）があれば compactness により coherent global lift が
存在すること、である。まだ必要なのは、972 行の complete target coverage と、
有限 M-level all-pass からは得られない uniform/global lift theorem である。
これを証明しない限り、972 norm identity は B4-B ではなく固定窓の有限 PASS に
留まる。

## 9. NW(7) の訂正――252 行を B4-B の x として選んではならない

直前までの「NW(7) の算術像外 252 行から一つを選び、7-primary 塔で lift
する」という設計は、B4 の型を通る前に 252 行を target shadow と読んでいた。
これは撤回する。正本の窓と測定を次の順序で分離する。

### 9.1 B4-CANON と (III) / (III') の射程

`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:22--25,90--92`
の B4-CANON は、

\[
 N^*={\cal V}(PB_4)=\gamma _5(PB_4)PB_4^{,7}
\]

について、(N^*\in{m NFI}_{PB_4}(B_4))、((N^*)_{PB_3}={\bf N}_0)、
(N^*\cap F_2=N_{F_2}=gamma _5(F_2)F_2^7)、および
(PB_4/N^*\simeq C_7\times Q) を主張する。この typed window と、途中の
face-core（そこではまず (S_4)-core を取らないと (B_4)-normality がない）
を混同してはならない。

ここで二つの pentagon 記法を固定する。

* (III) は HS の有限 norm の**代数的**条件
  \[
  N_\rho(f)=\bar\rho^4(f)\bar\rho^3(f)\bar\rho^2(f)\bar\rho(f)f=1
  \]
  である。これは `docs/notes/hs_prop7_translation_v1.md:17--18,541--552`
  が証明する巡回書換えであり、HS Proposition 7 の「lift が存在する」形
  そのものではない。
* (III') は typed (N^*) 上の実際の B4 pentagon (2.20) とする。B4 note
  の PENT-FORM' (`:24--25,187--189`) は全 (f\in[F_2,F_2]) について
  \((2.20)\Longleftrightarrow\widetilde D(f)=1\) を与え、さらに
  condition (I)、すなわち第 1 hexagon を満たす (S_1) 上でだけ
  \(widetilde D=D\) として \((2.20)\Longleftrightarrow N_\rho(f)=1\)
  を与える。

従って、正しい bridge は

\[
 f\in S_1\quad\Longrightarrow\quad
 (\mathrm{III})\Longleftrightarrow(\mathrm{III}') .
\tag{III=III'}
\]

であって、全候補への無条件な (N_\rho\)-判定ではない。第 1 hexagon を
落とす行はそもそも B4 GT-pair の候補ではなく、そこに (III=III') を適用して
はならない。逆に、(S_1) に入る行では PENT-W failure は typed B4 の
(2.20)-failure まで運べる。face-core の 252 反例はまさにこの無条件 bridge
を禁ずる対照である。

### 9.2 294/42/252 の正しい読み

NW(7) の凍結票 (`docs/notes/nw7_mainrun_predictions_iffirst_v1.md:28--40,
122--131`) と B4 note (`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:35--37`)
が記録する分割は

\[
 705894=6\cdot117649,\qquad
 294\ {\rm hexagon\ pass},\qquad
 42\ {\rm PENT\!\_W\ pass},\qquad
 252=294-42\ {\rm hexagon\ pass/PENT\!\_W\ fail}.
\]

これは 252 行が「B4 shadow 252 個」という意味ではない。B4-CANON と
(III=III')、および全 294 行の第 1 hexagon gate が exact に replay されるなら、
252 行は typed B4 の (2.20) を失敗する**負の obstruction 行**であり、
42 行だけがこの窓の B4-positive target 候補になる（残る onto/charming/
ledger gates は別途閉じる）。従って 252 行から B4-B 用の (x^*\) を選ぶのは
型違反である。

この結論の格付けは二段に分ける。

1. (N^*) の B4 typing、(III=III') の condition (I)、294/42 の完全 ledger、
   および独立した (2.20) replay が揃えば、NW(7) は「252 gentle rows が
   B4 pentagon で死ぬ」B4-A **obstruction lane**として閉じ得る。
2. しかしそれだけで (P=A)（算術像そのもの）という index-3 分岐や、
   (P\ne A) の B4 shadow の非真正性を証明したことにはならない。後者を
   `B4-A terminal` と呼ぶには、対象行がまず (X=\mathrm{GT}^{\heartsuit}(N^*))
   の元であるという別の typing theorem が必要である。現行 252 行はその
   positive target ではない。

したがって B4-B の positive lane は、(a) 上記 42 行のうち全 B4 gate を通る
行、または (b) 既に base-pass として型付けされた 972/158 の別 window、から
選ぶ。252 を 42/972/158 の positive ledger に混ぜない。

## 10. 単一 canonical x の index-3 分岐（条件付きでのみ発火）

base-pass window (M) について

\[
 X=\mathrm{GT}^{\heartsuit}(M),\quad
 A=\operatorname{Im}(Ih_M),\quad
 P=\operatorname{Im}(\widehat{GT}_{gen}\to X)
\]

と置く。次の前件を**同時に**固定した場合に限り single-x shortcut が有効で
ある。

* (A\le P\le X)、([X:A]=3)、かつ index-3 dichotomy
  (P=A) または (P=X) が証明済み。
* target ledger が (X) 全体を覆い、各行が B4-positive（hexagon、(III')、
  charming/onto）である。252 negative rows はこの ledger に入らない。
* arithmetic-membership ledger と total order（target key、層、canonical
  signed word の順など）の digest を、lift の結果を見る**前**に凍結する。

その ledger から

\[
 x^*:=\min_{\prec}(X\setminus A)
 \tag{X-SELECT}
\]

を一意に選ぶ。(X\setminus A=\varnothing) または ledger が未完なら
`X_SELECTOR=NOT_READY` とし、事後的に都合のよい行を選んではならない。
前件の下では、次が直ちに従う。

\[
 \begin{array}{c|c}
 \text{結果} & \text{index-3 の帰結}\\ \hline
 x^*\text{ が全 refinement で compatible lift を持つ} &
 x^*\in P\setminus A\Rightarrow P=X\quad(B\text{ branch})\\
 x^*\text{ が一つの finite refinement で typed に失敗する} &
 x^*\notin P\Rightarrow P=A\quad(A\text{ branch})
 \end{array}
 \]

表の第 1 行は (x^*) の genuine/cofinal theorem を必要とし、第 2 行は
「typed B4 target の x*」についての no-lift witness を必要とする。NW(7) の
252 PENT-W-fail 行は前者の (x^*) になれないので、この分岐を発火させない。

## 11. NW(7) lift induction は base-pass x* に対する条件付き設計

7-primary verbal/Zassenhaus family を (K_0\ge K_1\ge\cdots) とし、各段の
factor を (V_r=K_r/K_{r+1}) と書く。(V_r) は有限の restricted Lie/module
として (B_4/K_r) から作用を受ける。base-pass の (x^*\) に対し、

\[
 {\cal F}_r(x^*)=X_{K_r}(x^*),\qquad
 \tau_{r+1,r}:{\cal F}_{r+1}(x^*)\to{cal F}_r(x^*)
\]

を定める。拡大

\[
 1\longrightarrow V_r\longrightarrow B_4/K_{r+1}
 \longrightarrow B_4/K_r\longrightarrow1
\]

で既知の lift を一つ選ぶと、三つの GT-pair 式と onto 式の残差は有限の
extension obstruction complex の元 \(\omega_r(x^*)\) になる。補正変数
(u)（(V_r) の 1-cochain とその marked-generator 成分）が作る境界を
\(partial_r u\) と書けば、正しい一段命題は

\[
 \omega_r(x^*)+\partial_r u=0,
 \qquad
 [\omega_r(x^*)]=0\text{ in }\mathcal O_r,
 \tag{NW7-OBS}
\]

である。ここで (mathcal O_r) をいきなり (H^2(B_4,V_r)) と同一視しては
ならない。どの coface/marked relation を含めるかを先に定義し、そこから
得た quotient が必要である。解があれば fiber は補正方程式の kernel（通常は
対応する (H^1)-torsor）であり、次を induction theorem とする。

\[
\begin{split}
&{\cal F}_0(x^*)\ne\varnothing,\quad
 [\omega_r(x^*)]=0\ (\forall r),\\
&\tau_{r+1,r}\text{ is onto and natural under finite intersections}
\end{split}
\quad\Longrightarrow\quad
\varprojlim_r{\cal F}_r(x^*)\ne\varnothing .
\tag{NW7-LIFT-ABSORB}
\]

実装可能な有限 certificate は、各 (r) について (V_r) の basis、module
action matrix、extension cocycle、(omega_r)、補正 (u)、全 fiber の遷移行列、
および finite-intersection compatibility を収録し、別 checker が verbal
kernel と三式を再構成する形である。base-level norm identity は
`LOCAL_M_GATE` に留まり、(NW7-OBS) の代用にならない。

## 12. 7-primary 非 cofinality を必須 gate とする

7-primary tower だけを走らせても (B4-B-Q) の全 (K\in{m NFI}_M(B_4))
量化は閉じない。必要な cofinality は

\[
 \textsf{COFINAL-7}:
 \quad\forall K\in{m NFI}^{isolated}_M(B_4)\ \exists r\quad K_r\le K
\]

であるが、現在の B4-CANON/NW(7) 資産からこれは出ていない。一般の NFI は
7 以外の chief factor、混合 prime、非 verbal quotient を含み得るためである。
`docs/week3-狩場計画_v2.md:102--107,135,293--317` も、verbal と restricted
を同一視できる段数を限定し、Schur--Zassenhaus は互いに素な kernel/quotient
に限ると警告している。

従って B4-B の閉鎖には次のどちらかが必須である。

1. **TRUE-COFINAL**: 全 isolated NFI (K\le M) に対し、有限個の verbal/
   Zassenhaus factors（全 prime と必要な chief type を含む）からなる family
   (K_{\mathbf p,\mathbf e,c}\le K) を作り、finite intersection と B4
   normality を証明する。
2. **MIXED-CHIEF-ABSORB**: 7-primary の (NW7-LIFT-ABSORB) に加え、任意の
   (p\ne7) または非 verbal chief extension の obstruction complex が
   surjective/zero で、既存 lift を吸収することを一様に証明する。共有 prime
   の段には Schur--Zassenhaus を適用せず、chief factor/module の全型を明示する。

7 tower の各段で (omega_r=0) となる有限 all-pass は、上のいずれも代替
しない。最終 gate は

\[
\boxed{
\textsf{B4-CANON}\land\textsf{III=III'}\land\textsf{LEDGER}_{294/42}
\land\textsf{X-SELECT}\land\textsf{NW7-LIFT-ABSORB}
\land(\textsf{TRUE-COFINAL}\lor\textsf{MIXED-CHIEF-ABSORB})
\Rightarrow \text{B4-B}.
}
\]

現状は、B4-CANON と (III=III') の**条件付き bridge**、および face-core
非恒真性までは閉じている。NW(7) の 252 rows は B4-B の positive x ではなく、
typed B4 pentagon obstruction の候補である。294/42 の完全 ledger、single-x
selection、全段 obstruction 消滅、さらに 7-primary を越える mixed-chief
cofinal bridge は未閉鎖なので、最終格は `UNKNOWN`（B4-A obstruction lane と
B4-B positive lane を混同しない）である。

## 13. 最新正本裁定――NW(7) を D972 の新規 B 車線に使わない

§9--§12 の NW(7) lift 設計は、以下の研究者裁定により履歴として残すが、
新しい D972-B の target 選択規則としては撤回する。

1. docs/notes/b4_direct_adjudication_feasibility_v1.md:24--32 は、NW(7)
   BIT-252 の B4 本来系での身分を既に裁定している。252 は B4 の positive
   shadow ではなく、B4 pentagon の法廷では非オブジェクト（gentle 側の内訳は
   別法廷）である。したがって 252 から outside x を選んで B4-B の
   7-primary tower に載せる、という前提は型違反である。
2. sol/sol_reply_142_b4.md の PENT-NODESCENT の指摘どおり、PENT_W は
   GT(M) shadow の代表元へ自然に降下しない。同じ M-shadow の代表を
   M_F2 と [F2,F2] の交差だけ変更して PENT_W の値を変え得るため、
   PENT_W-fail を D972 roof の (2.20)-fail に輸送する写像はない。
3. sol/sol_reply_143_typedfiber.md:20--35,123--140 の
   TYPED-FIBER-ALLPASS は、typed roof で 972 target の各 fiber に (2.20)-pass
   witness が少なくとも一つある、という有限窓 all-pass である。これは全細分
   の genuine 性ではない。ESCAPE-2 も 972 image の有限 all-pass を記録するが、
   sol/sol_reply_136_escape2.md:329--336 が PENT_W / B4 elevation を NOT_RUN
   と明記しており、同じ global bridge にはならない。

従って本節以降の固定名を

    NW7_NEW_D972_B_ROUTE = RETIRED
    D972_B_ROUTE = restricted-X_s-thread OR exact-158-semantic-promotion

とする。NW(7) を再計算せず、D972 の B 車線は、既に B4 型付けされた
972/158 window に戻す。7-primary の outside 252 と、D972 roof の positive
target を同じ ledger に混ぜてはならない。

## 14. Y_{s,5}=X_s と L_5 の交差――最小の判定

### 14.1 正確な対象と beta_5

便 151 §4.2--§4.3 の対象をそのまま使う：

\[
n_s=\operatorname{lcm}(36,1,\ldots,s),\qquad
D_s=K^{(n_s)}\cap N_{S_4},\qquad
X_s=D_s\cap W\cap K_2.
\tag{14.1}
\]

ここで
\[
N_5^{\rm cyc}=\ker\beta _5,\qquad
\beta _5:B_3\longrightarrow S_3\times C_5,\qquad
L_5=M\cap N_5^{\rm cyc}.
\tag{14.2}
\]

docs/week3-manifest_v1.md:336--352 の A2 定義は、同じ beta_5 の全 B3
quotient を使った別 window \(N_A\cap N_5\) である。従って \(L_5\) と A2 を
同一視しない。PB3 への制限では \(PB_3/N_5^{\rm cyc}\simeq C_5\)、\(c\mapsto t\)
であり、便 151 の \(c^2\notin L_5\), \(c^2\in X_s\) と整合する。特に
\(\beta _5(c^2)=t^2\) は \(C_5\) の生成元である。

既存の \(X_s\) all-972 主張と \(k=5\) の一件は、論理的に別である。便 151
§3.4 が言う「diagonal C5 一件、各 base 元の 5 CRT lifts のうち
\(u=2m+1\not\equiv0\pmod5\) の 4 件が settled」は、正確には \(L_5\) の
M-level event を述べる。これは \(Y_{s,5}\) の all-pass をまだ述べていない。

### 14.2 交差を fiber product に落とす

\(G=PB_3\), \(Y_{s,5}=X_s\cap L_5\) と置く。\(X_s,L_5\) の B3-normality
(isolated NFI) を再確認した上で

\[
X_sL_5=M
\quad\Longleftrightarrow\quad
\beta _5(X_s)=C_5
\tag{14.3}
\]

を判定する。これは \(c^2\in X_s\) と \(\beta _5(c^2)=t^2\) から、M 上では
紙上で従う。ただし純粋部分については \(c^2\notin F_2\) なので、別に

\[
(X_s\cap F_2)(L_5\cap F_2)=M\cap F_2
\tag{14.4}
\]

を検査しなければならない。(14.4) は、中心元だけからは出ない最小の欠落
gate である。

(14.3) が成り立てば群として

\[
G/Y_{s,5}\simeq
(G/X_s)\mathop{\times}_{G/M}(G/L_5).
\tag{14.5}
\]

さらに (14.4) が成り立てば、[F2,F2] の像も対応する pure fiber
product の derived subgroup へ全射になる。したがって同じ M-shadow g
から選んだ X_s-lift と L_5-liftを、同じ free-word representative へ
持ち上げられるかを一度だけ確認すればよい。個々の quotient での hexagon、
charming、settlement は coordinatewise に検査でき、最後の settlement は

\[
\ker(T_{m,f}\to G/Y_{s,5})
=\ker(T_{m,f}\to G/X_s)\cap
 \ker(T_{m,f}\to G/L_5)
=Y_{s,5}
\tag{14.6}
\]

を直接再生する。この (14.6) の common-word 条件を落とし、二つの all-pass
receipt を単に掛け合わせることは禁止する。

### 14.3 k=5 CRT と Y_{s,5} の有限判定

M の \(N_{\rm ord}=18\) と C5 event の coprime layer から、L_5 の
central order は \(90=\operatorname{lcm}(18,5)\) となる。base shadow
\(g=[m,\bar f]_M\) ごとに、便 151 §3.4 の候補は

\[
\mu\equiv m\pmod {18},\qquad
\mu\pmod {90}\ \text{の 5 候補},\qquad
2\mu+1\not\equiv0\pmod5
\tag{14.7}
\]

であり、非零 unit の 4 候補が L_5-level で settled である。
Y_{s,5} ではさらに mu の X_s-coordinate との一致と、(14.4) から
得た common f-word を要求する。従って exact finite gate は、各 s と
各 972 key について

\[
\mathcal C_s(g)=
\left\{(\mu,f):
\begin{array}{l}
\mu\text{ satisfies (14.7) and the exact }X_s\text{ modulus},\\
f\in[F_2,F_2]\text{ maps to both selected component lifts},\\
\text{full equations, charming, generation, settlement all pass}
\end{array}\right\}
\tag{14.8}
\]

を作り、\(\mathcal C_s(g)\ne\varnothing\) を要求することである。これが全
972 key で成り立ち、\(Y_{s+1,5}\to Y_{s,5}\) の chosen fibers が onto なら、

\[
\operatorname{Im}R_{Y_{s,5},M}=GT(M)=972
\tag{14.9}
\]

が得られる。固定 outside target \(g_\star\) については、各
\(\mathcal C_s(g_\star)\) から事前固定順（mu, word length, lexicographic word）
で一つを選び、transition fiber の最小要素を選ぶ。transition が全射である
ことを別欄で確認すれば、有限性と compactness により s-compatible restricted
thread が得られる。結果を見て \(g_\star\) や fiber representative を選び
直すことはできない。

### 14.4 最初の実行可能な有限 bundle（設計のみ）

研究者指示どおり計算はまだ起動しない。最小 bundle は \(s=5\)
（\(n_5=180\)）の一段であり、入力は次の三つの有限 quotient と generator
maps だけで足りる。

1. \(G/X_5\), \(G/L_5\), \(G/M\) の exact PC/permutation tables と
   \(q_X,q_5,q_M\)。
2. \(\beta _5(x),\beta _5(y),\beta _5(c)\)、\(N_{\rm ord}\) の 18/90
   congruence、canonical 972 ledger。
3. 各 target について 5 個の CRT residue、4 個の unit residue、full
   (3.3),(3.4) evaluation、source-kernel equality の raw rows。

fail-closed の順序は (14.3), (14.4), quotient-order equality in (14.5),
972/972 nonempty, then common-word/settlement, の順である。従って最初の
測定規模は高々 \(972\times5\) の arithmetic rows と、その surviving
common-word rows であり、NW(7) の再計算は不要である。PC quotient の生成自体
の時間・メモリは未測定なので、ここから runtime を断定しない。

### 14.5 現在の裁定

\[
\boxed{\operatorname{Im}R_{X_s,M}=972\ \text{および}\ 
\operatorname{Im}R_{L_5,M}=972
\ \not\Rightarrow\
\operatorname{Im}R_{X_s\cap L_5,M}=972.}
\]

従って \(Y_{s,5}\) の all-972 と \(g_\star\) の compatible thread は、(14.4),
(14.8) の common-word/settlement gate を閉じた時点で初めて決定する。現時点
ではこの finite intersection calculation は未実行であり、数学的結果は
\(\textsf{UNKNOWN}\) である。ただし、これは便 151 の「X_s は global cofinal
でない」という反例をそのまま繰り返すものではなく、最初に試すべき最小の
非 dihedral intersection と、その不足補題を一つに絞ったものである。
## 15. Defect persistence: the exact missing implication (B4-B audit)

The face-core calculation does not repair the refinement-direction gap. Let
\(G=K_{0,5}\), let \(M_F\leq F_2\) be the fixed marked kernel, and write
\[
 I_H=\langle\!\langle\rho^i(j(H_F)):0\leq i<5\rangle\!\rangle_G .
\]
For every refinement \(K_F\leq M_F\), the only formal comparison supplied by
the presentations is
\[
 I_K\leq I_M,\qquad U_K=G/I_K\longrightarrow U_M=G/I_M. \tag{15.1}
\]
Consequently \(w=1\) in \(U_K\) implies \(w=1\) in \(U_M\); the reverse
implication required by the proposed contrapositive is false for quotient
maps in general. A presentation-level model already exhibits the direction:
take \(G=\langle a\rangle\), \(I_M=\langle\!\langle a\rangle\!\rangle\),
\(I_K=1\), and \(w=a\). It is trivial in \(G/I_M\) and nontrivial in
\(G/I_K\). This is an obstruction model, not a claim that it is a typed PB4
refinement; the typed category must supply an additional theorem.

More concretely, if an exact norm word \(\delta\in I_M\) is nontrivial in
some finite quotient of \(G\), residual finite separation followed by the
deletion-face and B4/S5 characteristic core produces a genuine finite-index
typed candidate \(K\leq M\) for which the image of \(\delta\) survives while the
map to \(U_M\) kills it. This proves that a finite quotient receipt for
\(U_M\) cannot itself be an injectivity certificate. It still does not prove
that the corresponding lift fibre is empty: a different representative
\(f_K\equiv f\pmod M\) could have a zero defect. The missing condition is
therefore the common-word/no-lift statement, not merely nonidentity of one
chosen word.

The smallest sound theorem that would close B4-B is one of the following.

1. **NORM-LIFT-ALL-K.** For every isolated finite-index B4-normal
\(K\leq M\), every fixed base row, and every selected representative \(f\),
\(N_\rho(j(f))=1\) in \(U_M\) has a representative \(f_K\equiv f\pmod M\)
whose full equations, charming/generation conditions, and norm identity hold
in \(U_K\), with transition maps onto.

2. **DEFECT-PERSISTENCE.** If the lift fibre for some such \(K\) is empty,
then a canonically selected exact base norm word is nontrivial in \(U_M\).
The proof must exhibit the \(K\)-dependent lift equations and show that every
normal-form/IdRel factorization is a single rho-orbit coboundary; normal-closure
membership in \(I_M\) alone is insufficient.

Alternatively one must define the typed inverse-limit object
\(\mathcal U=\varprojlim_K U_K\), prove the lift fibres and transition maps
are nonempty/onto, and construct a coherent preimage of each canonical norm.
Compactness only gives a limit after those finite-stage hypotheses; it cannot
create the hypotheses from the 972 identities in \(U_M\). The cited
translation notes ('docs/notes/hs_prop7_translation_v1.md:68--76,115--124')
identify the norm with the pentagon equation, but do not state either theorem
above. Thus the current exact-158 all-pass receipts remain a local
\(U_M\)-identity result, not a global B4-B proof.

**Verdict:** no defect-persistence/injectivity theorem is presently proved;
the face-core is a valid typing intersection and a one-way A certificate
wrapper, but it cannot be promoted to B4-B without NORM-LIFT-ALL-K,
DEFECT-PERSISTENCE, or the equivalent typed inverse-limit construction.
 
## 16. Chief-factor audit: what p != 5 splitting does (and does not) prove

Take a hypothetical first bad refinement and a chief step \(K\lhd H\) with
\(V=H/K\) minimal normal. The obstruction to lifting the \(\rho\)-norm is an
extension/lift problem for the five coface maps, not just an equality in the
fixed quotient. If \(V\) is an elementary abelian \(p\)-group and the only
new datum is a \(C_5=\langle\rho\rangle\)-extension, then for \(p\ne5\)
averaging by \(1+\rho+\cdots+\rho^4\) gives
\[
H^i(C_5,V)=0\quad(i>0),
\]
and Schur--Zassenhaus gives a complement to a \(p\)-kernel in a finite
extension by \(C_5\). Thus a *pure cyclic* \(p=2\) or \(p=3\) chief layer
has no independent \(C_5\)-extension class.

More explicitly, for an additive \(C_5\)-module \(V\), with
\(N=1+\rho+\rho^2+\rho^3+\rho^4\),
\[
H^1(C_5,V)=\ker(N)/(\rho-1)V,\qquad
H^2(C_5,V)=V^{C_5}/N V. \tag{16.1}
\]
When \(p\ne5\), \(5^{-1}N\) is the averaging projector, so both groups
vanish. When \(p=5\), (16.1) is exactly the finite module calculation needed
for a norm-lift: a prescribed defect is solvable only when it lies in \(NV\),
and the choices form a torsor under \(\ker N\). For a nonabelian chief factor,
the corresponding extension class is instead a pointed nonabelian class
(central layers use \(H^2(C_5,Z(V))\)); a centerless factor additionally
requires checking that the prescribed \(C_5\)-action lifts through
\(\operatorname{Out}(V)\).

This does not close the B4 contrapositive. The lift must simultaneously
satisfy the two hexagon equations, charming condition, generation/settlement,
and the five coface identifications. Those constraints are a coupled
nonabelian fibre problem; vanishing of \(H^1/H^2(C_5,V)\) only removes the
cyclic-extension part. A fixed 158-IdRel factorization proves that the defect
lies in the normal closure \(I_M\). It becomes a lift certificate only if its
image in the chief layer is explicitly a single \(\rho\)-coboundary
\(N_\rho(u)\), with the same \(u\) solving all other equations. The current
logs contain relator indices and conjugators, but no such \(u\), chief-layer
module, or coface-compatible replay.

For \(p=5\), averaging is unavailable and the cyclic norm can have a genuine
kernel/cokernel; the obstruction is a concrete \(C_5\)-module calculation
(equivalently the relevant \(H^1/H^2\) class plus the nonlinear correction).
For a nonabelian chief factor \(S^d\), one must instead handle the pointed
nonabelian extension set and possible \(5\)-divisibility/outer action; the
abelian Schur--Zassenhaus sentence does not apply automatically. Therefore
the only uniform chief-factor reduction justified by the present record is:
\[
\text{new cyclic obstruction} \Longrightarrow
\begin{cases}
\text{no cyclic class for elementary }p=2,3,\\
\text{an explicit }C_5\text{-module/cohomology test for }p=5,\\
\text{a separate nonabelian extension test for }S^d.
\end{cases}
\]
No branch is yet shown to preserve the full lift fibre or to make the
158-relator decomposition a rho-coboundary. A terminal B4-B theorem would
still need a uniform chief-layer induction with these coupled equations; a
terminal A certificate would need one layer and one row for which the
coface-compatible fibre is empty, not merely a nonzero image of a selected
norm word.

This sharpens, rather than removes, the verdict in §15: \(p\ne5\) splitting
is a useful reduction for a restricted cyclic layer, but it is not
NORM-LIFT-ALL-K or DEFECT-PERSISTENCE.
