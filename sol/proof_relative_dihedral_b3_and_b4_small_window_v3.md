# 相対 dihedral リフト定理 — B3 明示基点・B4 chief 障害・全段極限（紙上証明 v3）

作成: Sol / 2026-08-24
状態: **paper-proof candidate**（Lean 未形式化、`verified=false`）

本稿は `sol/proof_relative_dihedral_b3_and_b4_small_window_v2.md` の補正完成版である。
v2 の有限交叉接着、literal dihedral section、B4 component fibre、純 dihedral
算術 lift の各定理は維持する。一方、v2 定理 6.5 を「必要だった相対一般化そのもの」と呼んだ文は
強すぎた。定理 6.5 が証明するのは **dihedral 成分を除く正規化**であって、relative-kernel
fibre の非空性ではない。本稿は、その残りを一段の必要十分 obstruction と全段の有限分岐極限に
分解し、相対定理の正しい最終形を与える。

結論を先に書く。

\[
\boxed{
\begin{array}{c}
\text{B3 の }f_n=y^{\nu_n}x^{-\nu_n}w_n\text{ は明示的・段整合的}\quad(\text{証明})\\
\text{ただし当該 product ladder は非余終}\quad(\text{証明})\\
\text{dihedral 成分除去 }a\leftrightarrow r=g^{-1}a\quad(\text{証明})\\
\text{各 B4 段の lift }\Longleftrightarrow\text{三残差の同時吸収}\quad(\text{必要十分})\\
\text{全段 lift }\Longleftrightarrow\text{有限分岐 obstruction tree が任意深さで非空}\quad(\text{必要十分})
\end{array}}
\tag{0.1}
\]

従って「全 relative-kernel shadow は自動的に持ち上がる」という無条件定理は本稿の結論ではない。
それは (0.1) の obstruction が全段・全標的で常に消えるという、別の強い主張である。現在の資料から
それを証明することはできない。完成したのは、明示 lift が何を供給し、B4 で何を追加して解けばよいかを
必要十分条件まで落とす相対リフト定理である。

---

## 1. 記号と v2 から維持する定理

### 1.1 B3 と B4 を分ける

- \(GT_3(N)\): isolated B3 window \(N\) 上の gentle/charming shadow 群。
- \(J\in\operatorname{NFI}_{PB_4}^{\rm isolated}(B_4)\): original pentagon を持つ B4 window。
- \(J_3,J_2,J_{\rm ord}\): 2008.00066 (2.4), (2.5) の induced arity kernels。
- \(\mathcal{ML}(J)=GT^\heartsuit(J)\): isolated B4 window 上の有限群。

固定した B3 window \(N\) に対し

\[
\mathcal I_4(N):=
\{J\in\operatorname{NFI}_{PB_4}^{\rm isolated}(B_4):J_3\le N\}
\tag{1.1}
\]

とし、arity-3 restriction を

\[
\rho_{J,N}:\mathcal{ML}(J)\longrightarrow GT_3(N),\qquad
\mathcal B_J(a):=\rho_{J,N}^{-1}(a)
\tag{1.2}
\]

と書く。

### 1.2 維持する三定理

v2 補題 5.1、定理 5.2、定理 6.4 の結論を、それぞれ次の形で使う。

**(Cofinal component criterion).** \(\mathcal I_4(N)\) は有限交叉で閉じ、isolated B4 poset で
cofinal である。また

\[
a\in\operatorname{Im}(\widehat{GT}\to GT_3(N))
\Longleftrightarrow
\forall J\in\mathcal I_4(N),\ \mathcal B_J(a)\ne\varnothing .
\tag{1.3}
\]

**(Pure dihedral case).** 工房の DIH-ARITH（Conjecture 5.1 の工房内証明、裁定 1126）を入力すると、
全 \(a\in GT(K^{(q)})\) は算術的な \(\widehat{GT}\)-lift を持つ。従って

\[
\forall J\in\mathcal I_4(K^{(q)}),\qquad \mathcal B_J(a)\ne\varnothing .
\tag{1.4}
\]

**(Finite component parameterization).** \(a=[m,f]\in GT_3(N)\) と
\(J\in\mathcal I_4(N)\) を固定すると、\(\mathcal B_J(a)\) の raw 候補は一意に

\[
[m+sN_{\rm ord},fw],\qquad
s\in\mathbf Z/(J_{\rm ord}/N_{\rm ord}),\quad
w\in N_{F_2}/J_{F_2}
\tag{1.5}
\]

と書ける。その中で friendly、二 hexagon、charming、onto、pentagon を同時に満たすものが
ちょうど \(\mathcal B_J(a)\) である。

(1.3) の極限は original \(\widehat{GT}\) であり、B3 gentle 極限
\(\widehat{GT}_{\rm gen}\) との混同はしない。

---

## 2. B3 相対 dihedral 明示 lift の閉形式

ここでは Opus の式

\[
f_1=y^\nu x^{-\nu}w_1
\tag{2.1}
\]

が一段の偶然ではなく、全段で同じ式になることをまず確定する。

### 定理 2.1（RUNG-UNIF、B3 段一様 lift）

\(q_n=3^{n+2}\)、\(K_n=K^{(q_n)}\cap N_{S4}\) とする。次を仮定する。

1. \(S:=F_2/N_{S4,F_2}\cong PSL(2,8)\) は単純で \(7\mid |S|\)。
2. \(N_{S4}\) と各 \(K^{(q_n)}\) は isolated。
3. 固定した \(m=0\) の \(S\)-成分 \(\sigma\) は \(N_{S4}\)-shadow の成分である。

このとき、互換な \(k_n\in\mathbf Z/q_n\) ごとに、\(2q_n\) modulo の一意な偶数

\[
\nu_n\equiv-2k_n\pmod {q_n}
\tag{2.2}
\]

と一意な relative factor

\[
w_n=\pi(f_{\nu_n})^{-1}\sigma,\qquad
f_{\nu_n}:=y^{\nu_n}x^{-\nu_n}
\tag{2.3}
\]

がある。ここで \(w_n\) は
\(K^{(q_n)}_{F_2}/K_{n,F_2}\cong S\) の class であり、以下ではその任意の代表も同じ記号で書く。
このとき

\[
a_n=[0,f_{\nu_n}w_n]\in GT_3(K_n)
\tag{2.4}
\]

である。さらに \(k_n\equiv k_{n-1}\pmod {q_{n-1}}\) なら \(R_{K_n,K_{n-1}}(a_n)=a_{n-1}\)。

#### 証明

\(|G_{q_n}|=4\cdot3^{3n+6}\) は 7 で割れない。\(S\) は単純で位数が 7 で割れるから、
\(G_{q_n}\) と \(S\) の非自明な共通商は存在しない。Goursat により marked subdirect product は直積で、

\[
F_2/K_{n,F_2}\cong G_{q_n}\times S,\qquad
K^{(q_n)}_{F_2}/K_{n,F_2}\cong S.
\tag{2.5}
\]

また \(S\) は完全で \(G_{q_n}^{ab}\cong C_2^2\) だから

\[
\operatorname{ab}(K_{n,F_2})=2\mathbf Z^2.
\tag{2.6}
\]

dihedral 評価は

\[
\psi_{q_n}(f_\nu)=(r^{-\nu},r^\nu,1).
\tag{2.7}
\]

Theorem 4.3 の \(m=0\) 座標 \((r^{2k_n},r^{-2k_n},1)\) と一致する条件は (2.2) である。
\(q_n\) が奇数なので、\(2q_n\) modulo の偶代表は一意である。(2.5) により、dihedral 成分を変えず
\(S\)-成分だけを \(\sigma\) にする元も (2.3) で一意である。

二 hexagon は二つの直積成分で確認すればよい。dihedral 側は \([0,f_{\nu_n}]\) の恒等式、
\(S\) 側は仮定した \([0,\sigma]\) の恒等式である。\(\nu_n\) は偶数で、\(w_n\) は
\(K^{(q_n)}_{F_2}\) の class だから、(2.6) より

\[
\operatorname{ab}(f_{\nu_n}w_n)=(-\nu_n,\nu_n)+\operatorname{ab}(w_n)
\in2\mathbf Z^2;
\]

従って charming である。対応する写像は \(G_{q_n}\) と \(S\) の両射影で全射なので、直積 (2.5) に
全射である。よって (2.4) が従う。最後に両 marked 成分の reduction が互換だから、pair 自身も互換である。∎

### 系 2.2（この明示梯子は非余終）

\(\{K_n\}\) は B3 の全有限窓の poset で cofinal ではない。

#### 証明

全段で abelianization lattice は (2.6) の \(2\mathbf Z^2\) のままである。一方、
\(PB_3\to PB_3^{ab}/4PB_3^{ab}\) の kernel を \(L\) とすれば、\(L\) は B3-normal・有限指数で、
\(\operatorname{ab}(L\cap F_2)\subseteq4\mathbf Z^2\) である。isolated poset に限る場合は
cofinality により isolated \(L'\le L\) を取り \(L\) と置き換える。もし \(\{K_n\}\) が cofinal なら、ある \(n\) で
\(K_n\le L\) となり、\(\operatorname{ab}(K_{n,F_2})\le4\mathbf Z^2\) となるが、(2.6) に反する。∎

従って (2.4) は **chain-genuine** だが、これだけでは genuine ではない。明示式が永久に生きる理由と、
その梯子が全有限細分を見ない理由は、どちらも lattice が \(2\mathbf Z^2\) のままという同じ事実である。

---

## 3. 相対 dihedral 正規化は「第一半分」である

### 定理 3.1（DIH-NORM、component fibre の平行移動）

\(N\le K^{(q)}\) を isolated B3 windows、\(a\in GT_3(N)\) とし、

\[
d:=R_{N,K^{(q)}}(a).
\tag{3.1}
\]

DIH-ARITH により \(d\) を実現する \(\sigma_d\in G_{\mathbf Q}\) を選び、

\[
g_N:=\operatorname{PR}_N(\operatorname{Ih}(\sigma_d)),\qquad
r:=g_N^{-1}a.
\tag{3.2}
\]

と置く。このとき

\[
r\in\ker\bigl(GT_3(N)\to GT(K^{(q)})\bigr).
\tag{3.3}
\]

また、全 \(J\in\mathcal I_4(N)\) で \(g_J:=\operatorname{PR}_J(\operatorname{Ih}(\sigma_d))\) とすれば

\[
\mathcal B_J(r)\xrightarrow{\sim}\mathcal B_J(a),\qquad b\longmapsto g_Jb
\tag{3.4}
\]

は reduction-compatible な全単射である。従って

\[
a\in\operatorname{Im}(\widehat{GT}\to GT_3(N))
\Longleftrightarrow
r\in\operatorname{Im}(\widehat{GT}\to GT_3(N)).
\tag{3.5}
\]

#### 証明

reduction は群準同型なので (3.3) は \(d^{-1}d=1\) から従う。B4 側でも restriction は群準同型で、
\(\rho_{J,N}(g_Jb)=g_N\rho_{J,N}(b)\) である。逆写像は \(b'\mapsto g_J^{-1}b'\)。
同じ \(\widehat{GT}\)-元の全成分を使うので全 reduction と可換し、(1.3) と合わせて (3.5) を得る。∎

この定理は dihedral 座標を完全に除く。しかし \(\mathcal B_J(r)\ne\varnothing\) は証明していない。
したがって **正規化は相対リフト定理の第一半分**である。

---

## 4. 任意の B4 一段に対する完全な obstruction 定理

### 4.1 raw correction space

\(K\le H\) を isolated B4 windows とし、\(\alpha=[m,f]\in\mathcal{ML}(H)\) を固定する。
charming representative を選び \(f\in[F_2,F_2]\) とする。置く

\[
H_{F_2}:=H_3\cap F_2,\qquad K_{F_2}:=K_3\cap F_2.
\]

\[
q_{K/H}:=K_{\rm ord}/H_{\rm ord},\qquad
W_{K/H}:=H_{F_2}/K_{F_2},
\tag{4.1}
\]

\[
\Lambda_{K/H}:=\mathbf Z/q_{K/H}\mathbf Z\times W_{K/H}.
\tag{4.2}
\]

\(\lambda=(s,\bar w)\in\Lambda_{K/H}\) に対し代表 \(w\in H_{F_2}\) を取り

\[
m_\lambda=m+sH_{\rm ord},\qquad f_\lambda=fw
\tag{4.3}
\]

とする。これは \(K\)-level raw reduction fibre の全体を一意に尽くす。

### 4.2 三本の literal residual

\(m'=m_\lambda,f'=f_\lambda\) と略し、\(B_3/K_3\) の中で

\[
\begin{aligned}
A_1&=\sigma_1x_{12}^{m'},\\
B_1&=(f')^{-1}\sigma_2x_{23}^{m'}f',\\
C_1&=(f')^{-1}\sigma_1\sigma_2(x_{13}x_{23})^{m'},\\
C_2&=\sigma_2\sigma_1(x_{12}x_{13})^{m'}f'
\end{aligned}
\tag{4.4}
\]

と置き、

\[
\rho_1(\lambda):=(A_1B_1)C_1^{-1},\qquad
\rho_2(\lambda):=(B_1A_1)C_2^{-1}.
\tag{4.5}
\]

また五 coface を原論文 (2.20) の順に用いて

\[
\rho_P(\lambda):=
\varphi_{12,3,4}(f')^{-1}
\varphi_{1,2,34}(f')^{-1}
\varphi_{234}(f')
\varphi_{1,23,4}(f')
\varphi_{123}(f')
\tag{4.6}
\]

を \(PB_4/K\) で評価する。\(\alpha\) は \(H\)-shadow なので

\[
\rho_1,\rho_2\in H_3/K_3,\qquad \rho_P\in H/K.
\tag{4.7}
\]

\(\operatorname{Adm}_{K/H}(\alpha)\subseteq\Lambda_{K/H}\) を、(4.3) が

1. \(2m_\lambda+1\) の unit 条件、
2. commutator representative 条件、
3. \(F_2/PB_2/PB_3/PB_4\) の必要な onto 条件、
4. 代表独立性と charming の残りの side gate

を満たす \(\lambda\) の集合とする。二 hexagon と pentagon はここへ隠さず、(4.5), (4.6) で別に課す。

### 定理 4.1（ONE-STEP-REL、必要十分 obstruction）

写像

\[
\lambda\longmapsto[m_\lambda,f_\lambda]
\tag{4.8}
\]

は全単射

\[
\boxed{
\{\lambda\in\operatorname{Adm}_{K/H}(\alpha):
\rho_1(\lambda)=\rho_2(\lambda)=\rho_P(\lambda)=1\}
\ \xrightarrow{\sim}\
R_{K,H}^{-1}(\alpha)}.
\tag{4.9}
\]

従って一段 obstruction は、pointed finite set における厳密な identity-membership

\[
\boxed{
\operatorname{Obs}_{K/H}(\alpha)=0
\ :\Longleftrightarrow
(1,1,1)\in
(\rho_1,\rho_2,\rho_P)(\operatorname{Adm}_{K/H}(\alpha))}
\tag{4.10}
\]

であり、

\[
R_{K,H}^{-1}(\alpha)\ne\varnothing
\Longleftrightarrow
\operatorname{Obs}_{K/H}(\alpha)=0.
\tag{4.11}
\]

#### 証明

同じ \(H\)-class へ還元する二つの整数成分の差は \(H_{\rm ord}\) の倍数であり、
\(K_{\rm ord}\) modulo では \(s\in\mathbf Z/q_{K/H}\) が一意である。word 成分の比は
\(H_{F_2}\) に属し、\(K_{F_2}\) modulo の class \(\bar w\) が一意である。従って (4.8) は raw fibre の
全単射である。

(4.5) の二元が 1 であることは、逐語的に二 hexagon (2.18), (2.19) である。(4.6) が 1 であることは
pentagon (2.20) である。残る defining conditions は \(\operatorname{Adm}\) に列挙した side gates そのもの。
従って左辺は \(K\) 上の charming B4 shadow の fibre と一致する。\(K\) は isolated なのでその shadow は
settled であり \(\mathcal{ML}(K)\) に属する。逆向きは defining relations を読み戻せばよい。∎

この定理は tautology ではあるが空虚ではない。自由度、三残差、五 coface、side gate を同じ有限型に置き、
「pentagon だけ直す」「二 hexagon を別々に直す」という不正な分離を禁止するからである。

### 4.3 BRUN-DEF が閉じる範囲

\(f_\lambda\) を commutator representative に取ったとき、v2 定理 7.1（BRUN-DEF）は

\[
\rho_P(\lambda)\in
\operatorname{Im}\bigl(\operatorname{Brun}_4\to PB_4/K\bigr),\qquad
\operatorname{Brun}_4=\bigcap_{i=1}^4\ker(d_i:PB_4\to PB_3)
\tag{4.12}
\]

を与える。これは pentagon residual の**住所**を小さくする定理である。しかし

\[
\rho_P(\lambda)\in\operatorname{Im}(\operatorname{Brun}_4)
\not\Longrightarrow
\exists\lambda'\in\operatorname{Adm}_{K/H}(\alpha):
(\rho_1,\rho_2,\rho_P)(\lambda')=(1,1,1).
\tag{4.13}
\]

実際、許容 correction は二 hexagon、onto、charming を同時に保つ必要があり、非可換段の
\(w\mapsto D(fw)\) は準同型でない。従って BRUN-DEF は定理 4.1 の第三 residual を局在させるが、
ONE-STEP-REL の非空性を代用しない。これが「小窓理論は使えるが、それだけでは完成しない」の正確な意味である。

---

## 5. abelian chief 段では線型 obstruction になる

### 定理 5.1（ABEL-STEP）

定理 4.1 の設定で、\(H/K\) が elementary abelian \(p\)-chief factor とする。
固定した \(s\) に対し、\(W_{K/H}\) および (4.7) の residual groups は
\(\mathbf F_p\)-空間であり、ある \(\mathbf F_p\)-線型写像

\[
d_{\alpha,s}:W_{K/H}\longrightarrow
(H_3/K_3)^{\oplus2}\oplus(H/K)
\tag{5.1}
\]

と defect \(\beta_{\alpha,s}\) があって

\[
(\rho_1,\rho_2,\rho_P)(s,w)
=\beta_{\alpha,s}+d_{\alpha,s}(w)
\tag{5.2}
\]

と書ける。従って

\[
R_{K,H}^{-1}(\alpha)\ne\varnothing
\Longleftrightarrow
\exists s\ \exists w\in\operatorname{Adm}_{\alpha,s}:
d_{\alpha,s}(w)=-\beta_{\alpha,s}.
\tag{5.3}
\]

ここで
\(\operatorname{Adm}_{\alpha,s}:=\{w:(s,w)\in\operatorname{Adm}_{K/H}(\alpha)\}\)
である。
side gate がこの \(s\) で全空間上自動なら、非空解集合は \(\ker d_{\alpha,s}\) の剰余類である。

#### 証明

\(H/K\) は abelian なので、その induced arity subquotients も elementary abelian である。
coface は線型写像になり、coarse word による共役は固定された線型作用になる。固定 \(s\) で
\(f\mapsto fw\) を (4.4)--(4.6) に代入すると、\(w\) の全出現は固定作用を受けた線型項であり、
積は加法になる。定数項を \(\beta_{\alpha,s}\)、可変項を \(d_{\alpha,s}\) とすれば (5.2) を得る。
(5.3) は定理 4.1 の書き換えである。∎

ここで重要なのは、二 hexagon と pentagon が **一つの joint map** \(d_{\alpha,s}\) に入ることである。
個別の \(H^2\) 消滅や、標数と互いに素な 2,3,5 の個別平均から joint surjectivity は従わない。

### 定理 5.2（UU による閉形式補正、前件つき）

さらに、実際の (5.1) が unit-twisted arity coface complex

\[
\Lambda^3\xrightarrow{\mathbf D_3}\Lambda^6
\xrightarrow{\mathbf D_4}\Lambda^{10},\qquad
\Lambda=\mathbf F_3[E]
\tag{5.4}
\]

と型付きで同定され、次を満たすとする。

1. **actual typing:** (5.1) と \(\mathbf D_3\) の同定が全五 coface と可換する。
2. **FC-13′:** \(P=O_3(E)\)、\(\mathfrak a=I(P)\Lambda\subseteq\operatorname{Jac}(\Lambda)\) に対し
   \(\mathbf D_3,\mathbf D_4\) は \(\mathfrak a\) modulo で untwisted integer complex に一致する。
3. **FC-14:** \(\mathbf D_4\mathbf D_3=0\) かつ actual defect \(\beta\) は
   \(\mathbf D_4\beta=0\)。
4. **FC-15:** 以下の \(\gamma\) が admissible correction domain に入る。

untwisted split exactness の整数左逆を \(\sigma\) とすれば

\[
\Sigma:=(\sigma\mathbf D_3)^{-1}\sigma,\qquad
\gamma=-\Sigma\beta
\tag{5.5}
\]

は (5.3) の閉形式解である。

#### 証明

\(\sigma\mathbf D_3\equiv1\pmod{\mathfrak a}\) で、有限次元代数の Jacobson radical は冪零だから

\[
(\sigma\mathbf D_3)^{-1}
=\sum_{j\ge0}(1-\sigma\mathbf D_3)^j
\tag{5.6}
\]

は有限和である。従って \(\Sigma\mathbf D_3=1\)。\(e=\mathbf D_3\Sigma\)、
\(p_Q=1-e\)、\(Q=\ker\Sigma\) と置く。untwisted \(\mathbf D_4|_{Q_0}\) の整数左逆を
\(\tau_0\) とし

\[
B=(p_Q\tau_0\mathbf D_4)|_Q\in\operatorname{End}_\Lambda(Q)
\tag{5.7}
\]

と置けば、FC-13′ により \(B\equiv1\pmod{\mathfrak a}\)。Nakayama により \(B\) は可逆で、
\(B^{-1}p_Q\tau_0\) は \(\mathbf D_4|_Q\) の左逆である。FC-14 と
\(\Lambda^6=\operatorname{im}\mathbf D_3\oplus Q\) から

\[
\ker\mathbf D_4=\operatorname{im}\mathbf D_3.
\tag{5.8}
\]

従って \(-\beta\in\operatorname{im}\mathbf D_3\) で、
\(\mathbf D_3(-\Sigma\beta)=-\beta\)。FC-15 によりこの線型解は実際の side gates も通る。∎

定理 5.2 は **条件付きの positive theorem** である。actual typing、\(\mathbf D_4\) 条項、closedness、
admissibility のどれも省略できない。またこれは arity coface complex の定理であり、C-13 が使う
left-Fox presentation complex と同一ではない。

---

## 6. 非可換 chief 段の正確な有限 obstruction

\(H/K=N\cong S^t\)（\(S\) 非可換単純）では (5.2) の線型化は使えない。しかし定理 4.1 はそのまま
必要十分である。PB4 固有の coupling は次の単射に集約される。

### 補題 6.1（五 coface 埋め込み）

\[
\iota:H_3/K_3\longrightarrow N^5,\qquad
w\longmapsto
(\bar\varphi_{123}(w),\bar\varphi_{234}(w),
\bar\varphi_{12,3,4}(w),\bar\varphi_{1,23,4}(w),
\bar\varphi_{1,2,34}(w))
\tag{6.1}
\]

は単射である。

#### 証明

五座標が全て 1 である class の代表は、五 coface の逆像の交叉に入る。induced kernel の定義
\(K_3=\bigcap_j\varphi_j^{-1}(K)\) により、その class は \(K_3\) modulo で 1 である。∎

### 定理 6.2（NONABEL-STEP）

\(\lambda=(s,w)\in\Lambda_{K/H}\) に対し、定理 4.1 の三残差を直接評価する有限写像

\[
\mathcal T_\alpha:\Lambda_{K/H}\longrightarrow
(H_3/K_3)^2\times N
\tag{6.2}
\]

を取る。このとき

\[
R_{K,H}^{-1}(\alpha)\ne\varnothing
\Longleftrightarrow
\exists\lambda\in\operatorname{Adm}_{K/H}(\alpha):
\mathcal T_\alpha(\lambda)=(1,1,1).
\tag{6.3}
\]

これは有限で、かつ必要十分である。一般に解集合は torsor ではなく、\(\mathcal T_\alpha\) も準同型ではない。

#### 証明

(6.3) は定理 4.1 そのもの。非線型性を明示するため、\(s\) を固定し \(f\mapsto fw\) とする。
\(z^g:=g^{-1}zg\) と約束し、

\[
\begin{aligned}
a_1&=\varphi_{234}(f),&
a_2&=\varphi_{1,23,4}(f),&
a_3&=\varphi_{123}(f),\\
a_4&=\varphi_{1,2,34}(f),&
a_5&=\varphi_{12,3,4}(f)
\end{aligned}
\tag{6.4}
\]

と置く。pentagon の左辺三因子を \(L=a_1a_2a_3\)、右辺二因子を \(R=a_4a_5\) と置くと

\[
L(fw)=L(f)P(w),\qquad R(fw)=R(f)Q(w),
\tag{6.5}
\]

\[
\begin{aligned}
P(w)&=\varphi_{234}(w)^{a_2a_3}
      \varphi_{1,23,4}(w)^{a_3}\varphi_{123}(w),\\
Q(w)&=\varphi_{1,2,34}(w)^{a_5}\varphi_{12,3,4}(w).
\end{aligned}
\tag{6.6}
\]

従って ordered residual \(D(f)=R(f)^{-1}L(f)\) は

\[
D(fw)=Q(w)^{-1}D(f)P(w).
\tag{6.7}
\]

共役と積が残るので線型 torsor にはならない。補正に現れる五座標は (6.1) の像に制約される。
よって五座標を独立に選ぶこともできない。∎

非可換段で自動非空性を得るには、実際に現れる全 defect が (6.2) の吸収可能像へ入るという
追加定理（既存ノートの `NA-EX`）が必要である。単純性、centerless 性、Goursat、または
\(K(5)\) の単連結性だけからこれは従わない。ここで停止するのは証明技術上の都合ではなく、
必要十分条件の右辺が一般に非線型であるためである。

---

## 7. 全段の相対 dihedral リフト定理

### 7.1 obstruction tree

\(J_1\ge J_2\ge\cdots\) を \(\mathcal I_4(N)\) の nested cofinal ladder とし、

\[
T_n(a):=\mathcal B_{J_n}(a)
\tag{7.1}
\]

と置く。\(T_{n+1}(a)\to T_n(a)\) の reduction を辺とする有限分岐 tree を
\(\mathscr T(a)\) と書く。

### 定理 7.1（TREE-RDL、全段必要十分条件）

次は同値である。

1. \(a\in\operatorname{Im}(\widehat{GT}\to GT_3(N))\)。
2. 全 \(n\) で \(T_n(a)\ne\varnothing\)。
3. \(\mathscr T(a)\) は任意の有限深さまで path を持つ。
4. \(\mathscr T(a)\) は無限 path を持つ。

さらに、辺 \(b_{n+1}\mapsto b_n\) の存在は、定理 4.1 の

\[
\operatorname{Obs}_{J_{n+1}/J_n}(b_n)=0
\tag{7.2}
\]

と同値である。

#### 証明

1\(\Leftrightarrow\)2 は (1.3) と ladder の cofinality。2\(\Leftrightarrow\)3 は、深さ \(n\) の元を
上の全段へ還元すれば path が得られることによる。3\(\Rightarrow\)4 は各 level が有限であるため
König の補題、4\(\Rightarrow\)3 は自明である。最後の文は定理 4.1 を隣接段へ適用したもの。∎

注意すべき量化は

\[
\forall n\ \exists(b_1,\dots,b_n)\text{ compatible}
\tag{7.3}
\]

である。**全ての node が次へ延長する必要はない。** 一つの fixed component の obstruction はその枝を
殺すが、同じ level の別 component を殺さない。一方、ある level の全 node が死ねば tree 全体が有限であり、
global lift は存在しない。

### 定理 7.2（REL-DIH-LIFT、正しい相対一般化）

定理 3.1 の \(a,g_N,r\) と、同じ arithmetic element の B4 components \(g_{J_n}\) を取る。
各 level の左乗法で \(T_n(r)\cong T_n(a)\) と同一視する。このとき

\[
\boxed{
a\text{ が original }\widehat{GT}\text{ へ持ち上がる}
\Longleftrightarrow
\mathscr T(r)\text{ が任意深さで非空}}
\tag{7.4}
\]

であり、\(\mathscr T(r)\) の各辺は ONE-STEP-REL の三残差同時方程式で完全に決まる。
abelian chief step が定理 5.2 の前件を満たすときは (5.5) がその辺の閉形式補正を与え、
非可換 chief step では (6.3) が有限な必要十分判定を与える。

#### 証明

定理 3.1 の reduction-compatible bijection は level の頂点だけでなく reduction edge も保存する。
従って \(\mathscr T(a)\cong\mathscr T(r)\)。定理 7.1 を適用すれば (7.4) を得る。
各辺の記述は定理 4.1、abelian/nonabelian の二場合は定理 5.2、6.2 から従う。∎

これが純 dihedral theorem の **相対 lift 版**である。方向は変わっていない。
純 dihedral 算術定理は global basepoint \(g\) を供給し、明示式は finite coordinates を供給する。
B4 の残りは relative kernel の obstruction tree であり、その消滅を仮定の中へ隠していない。

---

## 8. fixed branch、condition (iv)、fake／証人

### 8.1 fixed branch の NO と fibre 全体の NO は違う

coarse target \(x\) 上の全 B4 components を \(B_x\) とし、各 \(b\in B_x\) の一段 correction zero-set を

\[
Z_b:=\{\lambda\in\operatorname{Adm}(b):\mathcal T_b(\lambda)=(1,1,1)\}
\tag{8.1}
\]

とする。各 fine lift は coarse component へ一意に還元されるので

\[
\operatorname{Lift}(x)\cong\bigsqcup_{b\in B_x} Z_b.
\tag{8.2}
\]

従って

- 一つの \(Z_b=\varnothing\): fixed branch の死亡。
- 全 \(b\in B_x\) で \(Z_b=\varnothing\): typed fibre 全体の死亡。
- 各有限深さで少なくとも一枝が残る: König により global branch。

である。

### 8.2 M1′-SOUND/COMPLETE の正確な意味

\(K\le N\) を B3 windows、\(x=[(m,f)]\in GT_3(N)\) とし、Def. 3.12 の typed fibre を

\[
\operatorname{Lift}^{(3)}_{K,N}(x):=
\{[(m_1,f_1)]\in GT_3(K):m_1\equiv m\pmod{N_{\rm ord}},
f_1N_{F_2}=fN_{F_2}\}
\tag{8.3}
\]

と書く。計算用 correction language \(\mathcal W_{K,N}(x)\) をこの fibre と同一視するには

\[
\operatorname{decode}:\mathcal W_{K,N}(x)/\!\sim\ \longrightarrow
\operatorname{Lift}^{(3)}_{K,N}(x),
\qquad
\operatorname{encode}:\operatorname{Lift}^{(3)}_{K,N}(x)
\longrightarrow\mathcal W_{K,N}(x)/\!\sim
\tag{8.4}
\]

を構成し、互いに逆であること、代表独立、自然 reduction、二 hexagon、pentagon、五 coface、
onto、charming と可換することを示さなければならない。これを **M1′-SOUND/COMPLETE** と呼ぶ。

旧 M1 の \(w\) は arity-4 correction、Def. 3.12 の \(f_1\) は typed B3 shadow parameter である。
従って (8.4) なしに両者を同じ fibre と呼ぶのは型エラーである。代替は、B3 ambient pair fibre
\(U_{K,N}(x)\) を直接完全列挙し、原式で全 gate を判定することである。B4 へ昇格する段では、さらに
定理 4.1 の \(\Lambda_{K/H}\) と五 coface/pentagon を通す。

### 8.3 C-13 の正しい位置

C-13 は固定 base pair・target6 に対し

\[
\nabla b\notin \Sigma(K^{(3)}_{E_4})+\operatorname{im}D_2^{\rm full}
\tag{8.5}
\]

を、\(\Pi_4[3]\) の radical filtration と \(j^*=4\) の rank/solve により cross-checked とした局所結果である。
合法補正を過大近似した空間でも非所属なので、**登録された fixed equation の NO 方向**には強い。
ただし (8.5) の left-Fox complex は定理 5.2 の arity coface complex と別物であり、さらに (8.4) が
未証明なので、現時点で (8.5) を Def. 3.12 の fibre empty と再ラベルしてはならない。

また \(\Sigma(K)\subset I^2\Lambda\) は「補正が次数 2 以上から始まる」という下限であり、
「次数 2 までしか届かない」という上限ではない。(8.5) の荷重は \(j^*=4\) の実 rank/solve にある。

condition (iv) は、(8.2) の \(B_x\) と全 correction domain を尽くしたという量化である。これを閉じるには

1. exact B4-normal target と marked PB4/PB3/PB2 quotient（TYPE-M）、
2. roof key と全 typed component の全単射（KEY-BIJ）、
3. (8.4) または ambient fibre の直接全列挙、
4. 全 branch coverage と side gates

が必要である。旧 \(m_1=6,j=7\) sweep は別述語を測っており、この量化の証拠ではない。

---

## 9. 972 / K2 への適用

### 9.1 二本の relative-kernel class

v2 の記号を維持し、\(a_e\in\{R07,R40\}\)、その \(K^{(36)}\)-reductionを \(d_e\) とする。
DIH-ARITH で \(d_e\) の arithmetic lift \(g_e\) を選び

\[
r_e=g_e^{-1}a_e\in
\ker\bigl(GT_3(K2)\to GT(K^{(36)})\bigr),\qquad e\in\{07,40\}.
\tag{9.1}
\]

定理 7.2 により

\[
a_e\text{ が }\widehat{GT}\text{ へ持ち上がる}
\Longleftrightarrow
\mathscr T(r_e)\text{ が任意深さで非空}.
\tag{9.2}
\]

従って、R07/R40 について必要なのは「純 dihedral theorem をもう一度証明すること」ではない。
純 dihedral 座標は (9.1) で除去済みで、残る問題は二つの relative obstruction trees である。

### 9.2 RUNG-UNIF が 972 に与える情報

定理 2.1 は \(m=0\) の product ladder 上で \(y^{\nu_n}x^{-\nu_n}w_n\) を全段へ持ち上げる。
これは各 finite residual system の優れた **明示基点・陽性対照**を与える。しかし系 2.2 により非余終なので、
それだけから (9.2) は出ない。可換化を細分する窓、五 coface の twist、非可換 chief factor を通る必要がある。

### 9.3 C-13 線との非同一性

C-13 の fixed base/target6 線と、(9.1) の \(r_{07},r_{40}\) 線は、TYPE-M、KEY-BIJ、
M1′-SOUND/COMPLETE を通じた typed bridge がない限り同じ finite universe ではない。
一方の局所 NO を他方の branch death へ移送してはならない。

### 9.4 fake と Ihara 証人の出口

算術像は単に位数 \(324\) と判っているだけではない。固定した marked 座標
\(x=(m,k,\pi)\in X\) において

\[
A_{\mathrm{arith}}\cap\{m\}
=\{(k,\pi):\phi_m(\pi)=\lambda_m(k\bmod 3)\}
\tag{9.3}
\]

と同定されている。従って既知の非算術 \(648\) 元は明示的に

\[
\Omega:=X\setminus A_{\mathrm{arith}}
=\{(m,k,\pi):\phi_m(\pi)\ne\lambda_m(k\bmod 3)\},
\qquad |\Omega|=12(81-27)=648.
\tag{9.4}
\]

である。これは個数だけの主張ではなく membership classifier である。凍結された NN-roster 表示では
row \(36\) は NN-09 と NN-12 の双方に属さないので、表示の向きに依らず

\[
g^*=\operatorname{row}36\in\Omega.
\tag{9.5}
\]

従ってその二つの \(K2\)-lift \(R07,R40\) の粗い像が非算術であることには、追加の arithmetic pin は要らない。

- ある typed B4 shadow \(b\) について一段 fibre が空なら、\(b\) は paper の fake GT-shadow である。
- B3 class \(a_e\) のある cofinal level fibre が空なら、\(a_e\) は original \(\widehat{GT}\) から来ない。
  ただし B3 class 自体を paper の fake GT-shadow と呼ばない。
- \(\mathscr T(r_e)\) が任意深さで非空なら、(9.2) と (9.5) は Ihara 非全射性の証人を与える。

従って 972 について残る判定は算術性ではなく、既知の非算術 row \(36\) が B4/cofinal correction tree を
生き切るか、ある有限段で死ぬかである。現在 condition (iv)／その cofinal tree 判定が未閉鎖なので、
fake／証人／Ihara 反例のいずれの出口もまだ宣言しない。

---

## 10. 最終裁定

本稿で証明が完成した相対定理は

\[
\boxed{
\text{arithmetic dihedral basepoint}
+\text{relative normalization}
+\text{one-step joint obstruction}
+\text{finite-branch compactness}}
\tag{10.1}
\]

である。これにより、明示 lift を全段化する手順は次の意味で完全に定まった。

1. B3 product ladder では定理 2.1 の閉形式を使う。
2. 任意の新しい B4 refinement では、その閉形式を基点に定理 4.1 の \((s,w)\) を解く。
3. elementary abelian chief step では定理 5.1、前件が揃えば定理 5.2 の閉形式を使う。
4. nonabelian chief step では定理 6.2 の有限非線型 system を解く。
5. 全段で別々の陽性を並べるのではなく、定理 7.1 の tree で compatible branch を取る。

一方、次は未証明である。

\[
\boxed{
\forall N\le K^{(q)}\ \forall r\in\ker R_{N,K^{(q)}},\quad
\mathscr T(r)\text{ が任意深さで非空}}
\tag{10.2}
\]

(10.2) は obstruction の普遍消滅定理であり、dihedral 予想、BRUN-DEF、または一個の明示式からは従わない。
972 で本当に必要なのは (10.2) 全体ではなく、\(r_{07}\) または \(r_{40}\) の一方に対する (9.2) である。

主張の格は全て paper proof であり、Lean `verified` ではない。機械結果 C-13 にのみ既存の
cross-checked 格を用いた。

---

## 11. 依存したローカル正本

- `sol/proof_relative_dihedral_b3_and_b4_small_window_v2.md`
- `scratchpad/d972_idx3_arith_datum_independent_v1.md` §12（RUNG-UNIF）
- `docs/notes/uniform_universal_screening_v2.md`（定理 UU と射影子修理）
- `docs/notes/nonabelian_chief_attack_v1.md`（literal residual、五 coface 埋め込み、OBS-NA）
- `sol/sol_reply_159_iv.md` §2–§7（condition (iv)、M1′、C-13 の境界）
- `provenance/CLAIMS.md` C-13
- `docs/week1-定義ノート.md` §3（genuine/fake、\(\widehat{GT}\) と \(\widehat{GT}_{\rm gen}\) の区別）
