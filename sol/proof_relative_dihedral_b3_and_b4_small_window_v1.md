# 相対 dihedral B3 リフトと B4 小窓補正 — 紙上証明 v1

作成: Sol / 2026-08-24  
状態: **paper-proof candidate**（Lean 未形式化、`verified=false`）

## 0. 結論と主張境界

本稿で証明するのは次の四点である。

1. 孤立 B3 窓の有限交叉では、成分 shadow の接着障害は「raw な共通持上げ」と一つの有限可換障害に尽きる。接着が存在すれば、全射性と settledness は自動である。
2. dihedral shadow には
   \[
   x^{2k}y^{-2k}z^{\kappa(m)}
   \]
   という明示代表があり、Opus の \(m=0\) の式
   \(y^\nu x^{-\nu}\) は同じ dihedral class の代表である。
3. 記録済みの K2 直積・孤立性 pin を前提にすると、固定 row 36 の二本 R07/R40 は全48候補の列挙を使わずに再導出できる。
4. B4 pentagon defect は Brunnian 部分群に局在する。しかし、そこから許された補正元の存在は従わない。全段 B4 リフトの load-bearing な未証明部は、有限小窓ごとの **typed correction equation** の可解性である。

とくに、現段階で井原の全射性問題への反例は得ていない。正確な含意は

\[
\begin{array}{c}
\text{全段で整合する B3 リフト}\\
+\ \text{全段で整合する B4 小窓補正}\\
+\ \text{有限窓での非算術性}
\end{array}
\quad\Longrightarrow\quad
G_{\mathbf Q}\longrightarrow\widehat{GT}\text{ は非全射}
\]

である。B3 だけで得られる行き先は \(\widehat{GT}_{\rm gen}\) であり、
\(\widehat{GT}\) ではない。

## 1. 正典と記法

gentle B3 系については 2401.06870 の次を使う。

- printed p.10, (3.1), (3.2):
  \[
  N_{\rm ord}=\operatorname{lcm}
  (\operatorname{ord}(x_{12}N),\operatorname{ord}(x_{23}N),
  \operatorname{ord}(cN)),\qquad N_{F_2}=N\cap F_2.
  \]
- printed p.11, Definition 3.1: GT-pair と charming 条件。
- Proposition 3.2: hexagon から \(T_{m,f}:B_3\to B_3/N\) が定まる。
- printed pp.19--20, Proposition 3.12 と図式 (3.59): reduction の自然性。
- printed p.20, Definition 3.13: settled / isolated。
- printed p.21, Proposition 3.15: 孤立窓の有限交叉は孤立。

dihedral 系については 2405.11725 の (3.1), (4.9), Theorems 4.3, 4.4 を使う。記号は

\[
x=x_{12},\qquad y=x_{23},\qquad z=y^{-1}x^{-1}
\]

とする。

本来の B4 系については 2008.00066 の printed p.13, (2.18)--(2.20)、printed p.49, (A.18)、Theorem 3.8、Corollary 3.13 を使う。原論文 printed p.2 は

\[
\operatorname{Ih}:G_{\mathbf Q}\hookrightarrow\widehat{GT}
\]

の全射性が Ihara の ICM 問題として未解決であることを明記している。

## 2. 有限交叉の相対接着定理

### 2.1 raw pair の対角写像

\(N_1,\ldots,N_t\in\operatorname{NFI}_{PB_3}(B_3)\) を孤立窓とし、

\[
K:=\bigcap_{i=1}^tN_i,\qquad
P_K:=F_2/K_{F_2},\qquad P_i:=F_2/(N_i)_{F_2}
\]

と置く。raw pair の集合を

\[
\mathcal R(N):=\mathbf Z/N_{\rm ord}\mathbf Z\times F_2/N_{F_2}
\]

と書く。自然な対角写像

\[
\iota_K:\mathcal R(K)\longrightarrow
\prod_{i=1}^t\mathcal R(N_i)
\tag{2.1}
\]

を考える。

### 補題 2.1（位数の lcm）

\[
K_{\rm ord}=\operatorname{lcm}_{1\le i\le t}(N_i)_{\rm ord}.
\tag{2.2}
\]

#### 証明

自然写像

\[
B_3/K\longrightarrow\prod_i B_3/N_i
\]

の kernel は \((\bigcap_iN_i)/K=1\) なので単射である。任意の
\(g\in B_3\) について、積群中の \((gN_i)_i\) の位数は各
\(gN_i\) の位数の lcm である。これを
\(g=x_{12},x_{23},c\) に適用し、さらに三つの位数の lcm を取れば (2.2) を得る。∎

### 補題 2.2（raw 単射）

写像 (2.1) は単射である。

#### 証明

\[
K_{F_2}=K\cap F_2
=\bigcap_i(N_i\cap F_2)
=\bigcap_i(N_i)_{F_2}.
\]

従って \(P_K\to\prod_iP_i\) は単射である。整数成分も補題 2.1 により

\[
\mathbf Z/K_{\rm ord}\mathbf Z
\longrightarrow\prod_i\mathbf Z/(N_i)_{\rm ord}\mathbf Z
\]

が単射である。二成分を合わせればよい。∎

### 2.2 可換障害

成分 shadow の組

\[
a_i=[m_i,f_i]\in GT(N_i)\qquad(1\le i\le t)
\]

を **raw-compatible** と呼ぶのは、組 \((a_i)_i\) が (2.1) の像に入るときである。補題 2.2 により、その raw preimage

\[
a=[m,f]\in\mathcal R(K)
\]

は一意である。

各 \(a_i\) は charming なので \(f_i\in P_i'\)。従って \(f\) の可換化類は

\[
E(K;N_\bullet):=ker\!\left(
P_K^{\rm ab}\longrightarrow\prod_iP_i^{\rm ab}
\right)
\tag{2.3}
\]

に属する。これを

\[
\omega_K((a_i)_i):=[f]_{\rm ab}\in E(K;N_\bullet)
\tag{2.4}
\]

と定義する。

### 定理 2.3（有限交叉の相対 B3 接着定理）

上の設定で、raw-compatible な組 \((a_i)_i\) の一意な raw preimage を
\(a=[m,f]\) とする。このとき

\[
a\in GT(K)
\quad\Longleftrightarrow\quad
\omega_K((a_i)_i)=0.
\tag{2.5}
\]

さらに (2.5) が成り立つとき \(a\) は settled であり、この成分組を持つ
\(K\)-shadow は一意である。従って reduction により

\[
GT(K)\ \cong\
\left\{(a_i)_i\in\prod_iGT(N_i):
\begin{array}{l}
(a_i)_i\text{ は raw-compatible},\\
\omega_K((a_i)_i)=0
\end{array}
\right\}.
\tag{2.6}
\]

#### 証明

まず \(\omega_K=0\) を仮定する。

各 \(a_i\) が二本の hexagon を満たすので、共通代表 \((m,f)\) の各 hexagon residual はすべての \(N_i\) に属する。従って residual は
\(\bigcap_iN_i=K\) に属し、\((m,f)\) は \(K\) modulo で二本の hexagon を満たす。

各 \(2m_i+1\) は \((N_i)_{\rm ord}\) modulo の単元である。補題 2.1 と

\[
\gcd(u,\operatorname{lcm}_iq_i)=1
\Longleftrightarrow
\gcd(u,q_i)=1\quad(\forall i)
\]

により、\(2m+1\) は \(K_{\rm ord}\) modulo の単元である。

また \(\omega_K=0\) は定義により

\[
fK_{F_2}\in P_K'
\]

と同値である。従って \([m,f]\) は \(K\) を target とする charming GT-pair であり、Proposition 3.2 により

\[
T_K:=T_{m,f,K}:B_3\longrightarrow B_3/K
\]

が定まる。

\(q_i:B_3/K\to B_3/N_i\) を自然射影とする。Proposition 3.12 の図式 (3.59) により

\[
q_i\circ T_K=T_i,
\tag{2.7}
\]

ここで \(T_i\) は \(a_i\) に対応する写像である。\(N_i\) は孤立であり、\(a_i\in GT(N_i)\) なので

\[
\ker T_i=N_i.
\tag{2.8}
\]

対角写像 \(B_3/K\to\prod_iB_3/N_i\) の単射性と (2.7), (2.8) から

\[
\ker T_K
=\bigcap_i\ker(q_i\circ T_K)
=\bigcap_i\ker T_i
=\bigcap_iN_i=K.
\tag{2.9}
\]

従って \(T_K\) は有限群 \(B_3/K\) の単射自己準同型を誘導する。有限性によりそれは全射でもある。ゆえに \([m,f]\in GT(K)\) で、しかも (2.9) により settled である。

逆に \(a=[m,f]\in GT(K)\) とする。Proposition 3.12 により各 \(N_i\) への reduction は shadow であり、それらは明らかに raw-compatible である。さらに \(a\) は charming なので \(fK_{F_2}\in P_K'\)、従って \(\omega_K=0\) である。

一意性は補題 2.2 から従う。これで (2.5), (2.6) が証明された。なお Proposition 3.15 から \(K\) 自身も孤立である。∎

### 系 2.4（直積段）

もし

\[
P_K\longrightarrow\prod_iP_i
\]

が直積同型なら \(E(K;N_\bullet)=0\) である。より一般に、可換化上の写像が単射なら同じ結論になる。従ってこの場合、接着条件は raw compatibility だけであり、全射性を別に探索する必要はない。∎

### 系 2.5（全段 B3 接着）

孤立窓 \(J_1,J_2,\ldots\) と累積交叉

\[
K_n:=\bigcap_{i=1}^nJ_i
\]

を取る。各 \(J_i\) に shadow \(a_i\) を選び、任意の有限 prefix が raw-compatible かつ \(\omega_{K_n}=0\) であると仮定する。このとき、各 \(n\) に一意な

\[
b_n\in GT(K_n)
\]

が存在し、

\[
R_{K_{n+1},K_n}(b_{n+1})=b_n.
\]

#### 証明

存在と一意性は定理 2.3。\(b_{n+1}\) の reduction と \(b_n\) は、どちらも最初の \(n\) 成分に同じ raw reduction を持つ。補題 2.2 の単射性により両者は等しい。∎

従って \(\{K_n\}\) が孤立 B3 窓全体で cofinal なら、得られた逆系は
\(\widehat{GT}_{\rm gen}\) の元を与える。ただし、この段階では B4 pentagon は一度も使っていない。

## 3. dihedral の明示 section

2405.11725 (3.1) の写像は

\[
\psi_n(x)=(r,s,s),\qquad
\psi_n(y)=(rs,r,rs),\qquad
\psi_n(c)=(1,1,1).
\]

\(z=y^{-1}x^{-1}\) とすると同論文 (3.6) より

\[
\psi_n(z)=(r^2s,r^{-1}s,r).
\]

### 補題 3.1（明示代表）

\[
\sigma_n(m,k):=x^{2k}y^{-2k}z^{\kappa(m)}
\tag{3.1}
\]

と置く。ただし

\[
\kappa(m)=
\begin{cases}
m+1,&m\text{ odd},\\
-m,&m\text{ even}.
\end{cases}
\]

このとき \(\kappa(m)\) は偶数であり、

\[
\psi_n(\sigma_n(m,k))
=(r^{2k},r^{-2k},r^{\kappa(m)}).
\tag{3.2}
\]

#### 証明

直接に

\[
\psi_n(x^{2k})=(r^{2k},1,1),\qquad
\psi_n(y^{-2k})=(1,r^{-2k},1).
\]

また \(r^2s,r^{-1}s\) は reflections なので、偶数 \(\kappa(m)\) に対して

\[
\psi_n(z^{\kappa(m)})=(1,1,r^{\kappa(m)}).
\]

三式を掛ければ (3.2) を得る。∎

Theorem 4.3 の unit 条件と、\(4\mid n\) の場合の

\[
k\equiv\frac{\kappa(m)}2\pmod2
\tag{3.3}
\]

を課せば、(3.1) は同定された全 dihedral shadow を代表する。

### 3.2 Opus の \(m=0\) 公式との一致

\(m=0\) では \(\kappa(0)=0\)。さらに dihedral quotient では
\(\psi_n(x^{2k})\) と \(\psi_n(y^{-2k})\) は異なる直積座標にあるため可換する。従って

\[
x^{2k}y^{-2k}K^{(n)}_{F_2}
=y^{-2k}x^{2k}K^{(n)}_{F_2}.
\]

\(\nu=-2k\) と書けば右辺は

\[
y^\nu x^{-\nu}K^{(n)}_{F_2}.
\]

よって Opus の

\[
f_1=y^\nu x^{-\nu}\,w_1\qquad(m_1=0)
\]

は (3.1) の別順序の section と residual correction の分解である。ただし二つの literal word は自由群内で等しいとは限らない。その差は \(K^{(n)}_{F_2}\) に入り、したがって residual correction \(w_1\) の literal 表示を変える。

### 系 3.2（split residual correction）

\(K=K^{(q)}\cap L_1\cap\cdots\cap L_s\) で、marked \(F_2\) quotient が

\[
F_2/K_{F_2}\cong G_q\times H_1\times\cdots\times H_s
\tag{3.4}
\]

と直積分解すると仮定する。dihedral 成分を
\((r^{2k},r^{-2k},r^{\kappa(m)})\)、他成分を \(h_j\in H_j'\) とする。共通の \(m\) が raw-compatible なら、一意な class \(wK_{F_2}\) が存在して

\[
f=\sigma_q(m,k)w,\qquad
\psi_q(w)=1,qquad
\eta_j(w)=\eta_j(\sigma_q(m,k))^{-1}h_j
\tag{3.5}
\]

を満たす。この \([m,f]\) は settled B3 shadow である。

#### 証明

直積 (3.4) が \(fK_{F_2}\) と従って \(wK_{F_2}\) を一意に定める。直積群の交換子群は成分交換子群の直積なので、定理 2.3 の可換障害はゼロである。残りは系 2.4。∎

この一意性は class modulo \(K_{F_2}\) の一意性であり、literal free word の一意性ではない。

## 4. K2 における R07/R40 の理論再導出

この節では、既存の cross-checked pin

\[
K1=K^{(36)}\cap N_{S_4},\qquad
K2=K1\cap L_3,
\]

\[
F_2/(K2)_{F_2}
\cong G_{36}\times PSL(2,8)\times C_3
\tag{4.1}
\]

および各成分の孤立性を前提とする。これは新たな機械格上げではない。

固定 row 36 の dihedral 粗成分は \(n=9\) における

\[
(m,k)=(0,2).
\]

\(K^{(9)}_{\rm ord}=18\)、\(K^{(36)}_{\rm ord}=36\) なので、\(m\) の候補は

\[
m'=0,18.
\]

また \(\operatorname{ord}(r^2)\) は \(n=9\) で 9、\(n=36\) で 18 なので

\[
k'\equiv2\pmod9,\qquad k'=2,11\pmod{18}.
\]

ここで \(4\mid36\) の parity 条件 (3.3) を課す。

- \(m'=0\): \(\kappa(0)=0\) なので \(k'\) は偶数。従って \(k'=2\)。
- \(m'=18\): \(\kappa(18)=-18\) なので \(\kappa(18)/2=-9\) は奇数。従って \(k'=11\)。

従って dihedral lift はちょうど二本である。

| \(m'\) | \(k'\) | \(G_{36}\) 座標 | receipt row |
|---:|---:|---|---|
| 0 | 2 | \((4,32,0)\) | R07 |
| 18 | 11 | \((22,14,18)\) | R40 |

残りの \(PSL(2,8)\) と \(C_3\) 成分は固定 fibre では恒等である。(4.1) と系 3.2 により各 dihedral lift に対する residual correction は一意で、追加候補はない。

Opus 順序の section は、例えば

\[
\sigma^{\rm op}_{07}=y^{-4}x^4
\equiv y^{32}x^{-32}\pmod{K^{(36)}_{F_2}},
\tag{4.2}
\]

\[
\sigma^{\rm op}_{40}=y^{-22}x^{22}z^{-18}
\equiv y^{14}x^{-14}z^{18}\pmod{K^{(36)}_{F_2}}.
\tag{4.3}
\]

従って

\[
f_{07}=\sigma^{\rm op}_{07}w_{07},\qquad
f_{40}=\sigma^{\rm op}_{40}w_{40}
\tag{4.4}
\]

と書ける。section の literal representative を (4.2), (4.3) の合同な別語へ変えると、その差を吸収するように \(w_{07},w_{40}\) の literal representative も変わる。固定されるのは積 \(f\) の \(K2_{F_2}\)-class と各成分座標であり、同じ literal \(w\) ではない。

これは `sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md` の R07/R40 と一致する。結論の範囲は固定 row 36 の K2 B3 fibre だけであり、B4、genuine、算術性を含まない。

## 5. B4 pentagon defect の Brunnian 局在

### 5.1 ordered defect

2008.00066 printed p.13 の (2.20) は

\[
\varphi_{234}(f)\varphi_{1,23,4}(f)\varphi_{123}(f)
=\varphi_{1,2,34}(f)\varphi_{12,3,4}(f).
\]

従って ordered residual を

\[
\begin{aligned}
D(f):={}&
\varphi_{12,3,4}(f)^{-1}
\varphi_{1,2,34}(f)^{-1}
\varphi_{234}(f)
\varphi_{1,23,4}(f)
\varphi_{123}(f)\\
={}&f(x_{13}x_{23},x_{34})^{-1}
f(x_{12},x_{23}x_{24})^{-1}
f(x_{23},x_{34})\\
&\qquad\cdot f(x_{12}x_{13},x_{24}x_{34})
f(x_{12},x_{23})
\end{aligned}
\tag{5.1}
\]

と定める。非可換群なので因子順を反転してはならない。

### 定理 5.1（BRUN-DEF）

\(f\in[F_2,F_2]\) なら

\[
D(f)\in\operatorname{Brun}_4
:=\bigcap_{i=1}^4\ker(d_i:PB_4\to PB_3).
\tag{5.2}
\]

#### 証明

target \(PB_3\) で \(X=x_{12},Y=x_{13},Z=x_{23}\)、\(u=f(X,Z)\) と置く。printed p.49 の (A.18) と通常の strand deletion を六生成元上で代入すると、(5.1) の五因子は次の表になる。

| deletion | 第1因子 | 第2因子 | 第3因子 | 第4因子 | 第5因子 |
|---|---|---|---|---|---|
| \(d_1\) | \(u^{-1}\) | 1 | \(u\) | 1 | 1 |
| \(d_2\) | \(u^{-1}\) | 1 | 1 | \(u\) | 1 |
| \(d_3\) | 1 | \(u^{-1}\) | 1 | \(u\) | 1 |
| \(d_4\) | 1 | \(u^{-1}\) | 1 | 1 | \(u\) |

各行の積は 1 である。1 と書いた箇所で使うのは

\[
f(1,w)=f(w,1)=1
\]

だけであり、これは \(f\in[F_2,F_2]\) から従う。hexagon も \(m\) も使わない。従って全 deletion が \(D(f)\) を殺し、(5.2) を得る。∎

### 5.2 BRUN-DEF が言わないこと

定理 5.1 は defect の**住所**を与えるだけである。次は一つも従わない。

- \(D(f)=1\) in \(PB_4\)。
- 任意の有限 B4 窓で \(D(f)\) を殺せる。
- 許された一語補正 \(h\in F_2\) が存在する。
- 補正が二本の hexagon、charming、onto、既存 reduction を保つ。
- 各段で存在する補正を全段で整合的に選べる。

特に Cohen--Wu の

\[
(\Theta_3(F_3)\cap\operatorname{Brun}_4)/
(\Theta_3(F_3)\cap d_0(\operatorname{QBrun}_5))\cong C_2
\]

は、一般の \(D(f)\) が分子 \(\Theta_3(F_3)\cap\operatorname{Brun}_4\) に入ることを保証しない。また Moore boundary は許された PB3 representative correction ではない。既存の hostile audit はこの universal bridge を refute している。

## 6. 小窓補正問題の正確な型

\(\mathcal K\le\mathcal H\) を本来系の有限 B4 窓とする。coarse shadow の charming representative を \((m,f)\), \(f\in[F_2,F_2]\) とする。\(\mathcal K\le\mathcal H\) なら \(\mathcal H_{\rm ord}\mid\mathcal K_{\rm ord}\) である。\(\mathcal H\) への reduction を変えずに finer stage で動ける correction data を

\[
\Lambda_{\mathcal K,\mathcal H}(m,f)
:=\left\{
(s,h)\in
\mathbf Z/(\mathcal K_{\rm ord}/\mathcal H_{\rm ord})\mathbf Z
\times \mathcal H_{F_2}/\mathcal K_{F_2}:
\begin{array}{l}
[m+s\mathcal H_{\rm ord},fh]\text{ が finer B3 の二 hexagon を満たす},\\
fh\text{ は交換子代表に選ばれ、charming/onto である},\\
[m+s\mathcal H_{\rm ord},fh]\text{ は所定の coarse class に還元する}
\end{array}
\right\}
\tag{6.1}
\]

と書く。ここで \(\mathcal H_{F_2}:=\mathcal H_{PB_3}\cap F_2\) である。これは「同じ fine class の代表変更」ではない。整数補正 \(s\) と語補正 \(h\) を同時に動かし、coarse class を固定したまま fine fibre 内で class を選び直す操作である。特定の \(m\)-slice を固定する場合だけ \(s\) をあらかじめ制限してよい。

有限 defect map を

\[
\mathfrak d_{f,\mathcal K}:
\Lambda_{\mathcal K,\mathcal H}(m,f)
\longrightarrow PB_4/\mathcal K,\qquad
(s,h)\longmapsto D(fh)\mathcal K
\tag{6.2}
\]

と定める。

### 命題 6.1（有限段の厳密な補正判定）

所定の coarse shadow が \(\mathcal K\) に B4-lift するための必要十分条件は

\[
1\in\operatorname{im}(\mathfrak d_{f,\mathcal K})
\tag{6.3}
\]

である。

#### 証明

集合 (6.1) が整数 class、B3 side conditions、charming/onto と reduction 条件をすべて型として組み込んでいる。残る本来系の条件は (2.20)、すなわち \(D(fh)\in\mathcal K\) だけである。pentagon は \(m\) を含まないが、許される \(h\) の集合は hexagon を通じて \(s\) に依存する。従って全 \((s,h)\) を量化した (6.3) と B4-lift の存在が同値である。∎

定理 5.1 により charming な各 \(fh\) の defect は Brunnian に入るので、(6.2) の有効な像は

\[
\operatorname{im}(\operatorname{Brun}_4\to PB_4/\mathcal K)
\]

の中に局在する。これが「小窓で補正する」の正確な意味である。しかし (6.3) の可解性はまだ証明されていない。

同値な relative change の書き方は

\[
\Delta_f(s,h):=D(fh)D(f)^{-1},
\qquad
\Delta_f(s,h)\equiv D(f)^{-1}\pmod{\mathcal K}.
\tag{6.4}
\]

式そのものは \(s\) を含まないが、domain の admissibility が \(s\) に依存する。一般に \(\Delta_f\) は \(h\) に関する準同型とは限らない。この非可換作用を落として線型な「補正写像」とみなすには、追加の filtration theorem が必要である。

### 未証明命題 RTC（relative typed correction）

本研究で次に必要なのは、適切な cofinal B4 ladder
\(\mathcal K_0\ge\mathcal K_1\ge\cdots\) に対し、各段の集合 (6.1) と写像 (6.2) を明示し、

\[
1\in\operatorname{im}(\mathfrak d_{f_n,\mathcal K_{n+1}})
\tag{RTC}
\]

を全段で証明する定理である。BRUN-DEF は RTC の codomain を局在化するが、RTC 自体を証明しない。

## 7. 全段補正の有限コンパクト性

RTC を一つの貪欲な branch で解く必要はない。次の補題で有限段の存在を全段の整合 branch に変換できる。

### 補題 7.1（有限 lift tree のコンパクト性）

\(\mathcal K_0\ge\mathcal K_1\ge\cdots\) を cofinal な孤立 B4 ladder とし、\(a_0\in GT^\heartsuit(\mathcal K_0)\) を固定する。\(L_n\) を

\[
L_n:=\{a_n\in GT^\heartsuit(\mathcal K_n):
R_{\mathcal K_n,\mathcal K_0}(a_n)=a_0\}
\]

とする。全ての \(n\) で \(L_n\ne\varnothing\) なら、互換な列

\[
a_n\in L_n,\qquad
R_{\mathcal K_{n+1},\mathcal K_n}(a_{n+1})=a_n
\]

が存在する。

#### 証明

各 \(L_n\) は有限である。各元を頂点とし、reduction で隣接させると有限分岐の rooted tree を得る。任意の深さ \(n\) に頂点があるという仮定から、König の補題により無限 branch が存在する。∎

cofinality と Theorem 3.8 により、この branch は \(\widehat{GT}\) の元を与える。従って全段化の本質は、各深さで (6.3) を満たす有限 lift が少なくとも一つあることを示す点にある。

## 8. fake 証人と井原反例への分岐

### 命題 8.1（有限非算術 shadow による井原分離）

本来系の有限 B4 窓 \(\mathcal N\) と shadow
\(a\in GT^\heartsuit(\mathcal N)\) を取る。もし

1. \(a\) が genuine、かつ
2. \(a\notin\operatorname{Im}(\operatorname{Ih}_{\mathcal N})\)

なら、Ihara 写像

\[
\operatorname{Ih}:G_{\mathbf Q}\longrightarrow\widehat{GT}
\]

は全射でない。

#### 証明

genuine 性により \(a\) を射影に持つ \(\widehat a\in\widehat{GT}\) が存在する。もし
\(\widehat a=\operatorname{Ih}(g)\) なら、その \(\mathcal N\)-射影は
\(a=\operatorname{Ih}_{\mathcal N}(g)\) となり仮定 2 に矛盾する。従って
\(\widehat a\notin\operatorname{Im}(\operatorname{Ih})\)。∎

### 系 8.2（小窓計画の二方向性）

\(a\) が既に本来系の有限 B4 shadow で非算術と証明されているとする。

- cofinal ladder の全深さで typed B4 lift が存在すれば、補題 7.1 と命題 8.1 により井原全射性への反例を得る。
- ある refinement \(\mathcal K\le\mathcal N\) で lift fibre が空なら、Corollary 3.13 により \(a\) は fake である。その有限空 fibre が fake 証人になる。

ただし B3 gentle class しかない段階で B4 補正が失敗しても、それだけで「本来系の fake shadow」とは呼べない。まず base が (2.20) を満たす本来系 B4 shadow であることが必要である。

## 9. 現在の到達点

| 部分 | 状態 |
|---|---|
| 定理 2.3 finite intersection gluing | 本稿の paper-proof candidate |
| 補題 3.1 explicit dihedral section | 2405 Theorem 4.3 の式から直接証明 |
| K2 の R07/R40 | 直積・孤立性 pin に相対した理論再導出。有限データは cross-checked、Lean 未検証 |
| BRUN-DEF | ordered residual 修正後の paper-proof |
| Brunnian \(C_2\) から typed correction | universal bridge は refuted |
| 命題 6.1 finite correction criterion | 定義を正しく型付けした必要十分条件 |
| RTC の全段可解性 | **OPEN / load-bearing** |
| 井原反例 | **未成立**。RTC、B4 cofinality、有限非算術 pin の同時成立が必要 |

したがって、明示リフトが書けたことは重要である。それは B3 fibre の自由度を residual correction に分離し、B4 で解くべき defect equation を狭くする。しかし、井原反例を決めるのは明示 B3 section 単独ではなく、RTC の全段可解性である。

## 10. 参照したローカル正本

- `papers/2401.06870-gt-shadows-gentle-version.pdf`, printed pp.10--11, 19--21.
- `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf`, printed pp.13, 16--19.
- `papers/2008.00066-what-are-gt-shadows.pdf`, printed pp.2, 4--5, 13, 38, 49.
- `sol/sol_reply_159_iv.md`, K2 definition/product pins and BRUN-DEF order repair.
- `sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md`, fixed row 36 R07/R40 receipt.
- `sol/luna_reply_157be_brunnian_c2_bridge.md` and `sol/luna_reply_157bh_cw_square_lift_audit.md`, typed-correction gap and Cohen--Wu universal bridge refutation.
