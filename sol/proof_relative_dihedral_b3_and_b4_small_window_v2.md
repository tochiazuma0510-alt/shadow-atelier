# 相対 dihedral 明示リフトと B4 component 接着 — 紙上証明 v2

作成: Sol / 2026-08-24  
状態: **paper-proof candidate**（Lean 未形式化、`verified=false`）

本稿は `sol/proof_relative_dihedral_b3_and_b4_small_window_v1.md` を強化する。
とくに v1 で OPEN とした relative typed correction を、何が既に定理で、何がなお
非空性問題なのかが分かる形まで分解する。

## 0. 到達した結論

本稿で新たに閉じるのは次の六点である。

1. 全 dihedral shadow の quotient 座標を、未知の kernel word を使わず
   
   \[
   \chi_n(m,k)=[x,y]^A[y,z]^B\in[F_2,F_2]
   \]
   
   という literal commutator word で表す。したがって dihedral ladder の相対リフトも
   literal word の比として明示できる。
2. 孤立 B4 窓の有限交叉について、component shadows の raw pair が接着可能なら、
   二 hexagon と pentagon、onto、settledness は交叉へ自動的に接着される。唯一残る
   charming 障害は、明示的な有限可換群の一元である。
3. B3 shadow \(a\in GT(N)\) が本来の \(\widehat{GT}\) へ持ち上がるための必要十分条件を、
   cofinal な全 isolated B4 component fibre の非空性として与える。cofinal B4 窓そのものの
   存在は原論文 Proposition 3.9 と Proposition 3.6 から証明できる。
4. よって「B4 component を作る」とは曖昧な追加条件ではなく、以下で定義する有限集合
   \(\mathcal B_J(a)\) の元を各 isolated B4 窓 \(J\) で一つ作ることに**正確に等しい**。
5. 工房で完全証明済みの dihedral 算術飽和定理（Conjecture 5.1、裁定 1126）を使うと、
   **純 dihedral target では全ての** \(\mathcal B_J(a)\) **が非空**である。しかも、shadow を
   実現する Galois 元の Ihara pair と literal word \(\chi_n(m,k)\) の比が、全小窓で整合する
   correction を与える。
6. より一般に \(N\le K^{(n)}\) では、算術的 dihedral lift を掛けて除くことにより、
   B4 component 問題は

   \[
   \ker\!\left(GT_{B3}(N)\longrightarrow GT(K^{(n)})\right)
   \]

   の relative correction 問題へ同値に正規化できる。従って 972/K2 で残る障害は
   純 dihedral 部ではなく、\(PSL(2,8)\) と \(C_3\) を含む結合核にある。

最後の有限集合が全窓で非空であるという**一般の結合窓に対する**普遍定理は、まだ証明していない。
純 dihedral 窓については工房の算術飽和定理がこの非空性を閉じる。しかし dihedral
Theorem 4.4 単独では整数成分と dihedral 座標しか調整せず、非 dihedral 成分を結合した窓の
五 coface と pentagon correction は解かない。この差が 972/K2 の残件である。

したがって最終状態は

\[
\boxed{
\begin{array}{c}
\text{explicit dihedral word: PROVED}\\
\text{finite B4 meet gluing: PROVED}\\
\text{cofinal B4-component criterion: PROVED}\\
\text{pure-dihedral all-component nonemptiness: PROVED}\\
\text{coupled relative-kernel nonemptiness: OPEN}
\end{array}}
\tag{0.1}
\]

である。「PROVED」は本稿内の紙上証明という意味で、検証序列上の Lean `verified` ではない。

## 1. B4 の正確な型

### 1.1 induced arity kernels

\(N\in\operatorname{NFI}_{PB_4}(B_4)\) に対し、原論文 2008.00066 の (2.4),
(2.5) で定まる induced subgroups を

\[
N_4:=N,\qquad N_3:=N_{PB_3},\qquad N_2:=N_{PB_2}
\]

と書く。すなわち、五つの coface を \(\Phi_3\)、四つの arity-2 coface を
\(\Phi_2\) と略記すれば

\[
N_3=\bigcap_{\phi\in\Phi_3}\phi^{-1}(N),\qquad
N_2=\bigcap_{\psi\in\Phi_2}\psi^{-1}(N_3).
\tag{1.1}
\]

\(PB_2=\langle x_{12}\rangle\cong\mathbf Z\) なので、一意な正整数
\(N_{\rm ord}\) があり

\[
N_2=\langle x_{12}^{N_{\rm ord}}\rangle.
\tag{1.2}
\]

原論文 printed p.13 の raw pair space を

\[
\mathscr R_4(N):=
\mathbf Z/N_{\rm ord}\mathbf Z\times PB_3/N_3
\tag{1.3}
\]

と書く。GT-pair はこの中で二 hexagon (2.18), (2.19) と pentagon (2.20)
を満たす元である。

また

\[
F_2=\langle x=x_{12},y=x_{23}\rangle,\qquad
C:=[F_2,F_2]=[PB_3,PB_3]
\tag{1.4}
\]

と置く。最後の等号は \(PB_3=F_2\times\langle c\rangle\) と中心性から従う。
charming 条件の第一項は、\(fN_3\) が \(C\) の元で代表できることである。

孤立窓 \(N\) について

\[
\mathcal{ML}(N):=GT^\heartsuit(N)
\]

と書く。原論文 Definition 3.2 により、その全元は settled である。

### 1.2 pentagon residual

原論文 (2.20) の因子順に合わせ、

\[
\begin{aligned}
D(f):={}&
\varphi_{12,3,4}(f)^{-1}
\varphi_{1,2,34}(f)^{-1}
\varphi_{234}(f)
\varphi_{1,23,4}(f)
\varphi_{123}(f).
\end{aligned}
\tag{1.5}
\]

このとき pentagon modulo \(N\) は \(D(f)\in N\) と同値である。

## 2. induced kernels と raw pair の有限交叉

\(N_1,\dots,N_t\) を有限個の B4 窓とし

\[
K:=\bigcap_{i=1}^tN_i
\tag{2.1}
\]

と置く。

### 補題 2.1（arity ごとの交叉）

\[
K_3=\bigcap_i(N_i)_3,\qquad
K_2=\bigcap_i(N_i)_2,\qquad
K_{\rm ord}=\operatorname{lcm}_i (N_i)_{\rm ord}.
\tag{2.2}
\]

#### 証明

逆像は任意交叉と可換するので、(1.1) から

\[
\begin{aligned}
K_3
&=\bigcap_{\phi\in\Phi_3}\phi^{-1}\!\left(\bigcap_iN_i\right)
=\bigcap_i\bigcap_{\phi\in\Phi_3}\phi^{-1}(N_i)
=\bigcap_i(N_i)_3.
\end{aligned}
\]

同じ計算を \(\Phi_2\) に行えば第二式を得る。最後に

\[
\bigcap_i\langle x_{12}^{(N_i)_{\rm ord}}\rangle
=\left\langle x_{12}^{\operatorname{lcm}_i(N_i)_{\rm ord}}\right\rangle
\]

を使えば第三式を得る。∎

### 補題 2.2（raw diagonal の単射）

自然な写像

\[
\delta_K:\mathscr R_4(K)\longrightarrow\prod_i\mathscr R_4(N_i)
\tag{2.3}
\]

は単射である。

#### 証明

補題 2.1 と

\[
PB_3/K_3\longrightarrow\prod_iPB_3/(N_i)_3
\]

の kernel が \((\bigcap_i(N_i)_3)/K_3=1\) であることを合わせればよい。∎

### 2.3 charming の有限可換障害

\(\mathrm{ab}:PB_3\to PB_3^{\rm ab}\cong\mathbf Z^3\) とし

\[
L_N:=\mathrm{ab}(N_3)\le PB_3^{\rm ab}
\tag{2.4}
\]

と置く。有限可換群

\[
E_4(K;N_\bullet):=
\frac{\bigcap_iL_{N_i}}{L_K}
\tag{2.5}
\]

を考える。これは同値に

\[
E_4(K;N_\bullet)
\cong
\ker\!\left(
\frac{PB_3}{CK_3}\longrightarrow
\prod_i\frac{PB_3}{C(N_i)_3}
\right)
\tag{2.6}
\]

と書ける。

成分 \(a_i=[m_i,f_i]\in\mathcal{ML}(N_i)\) の組が (2.3) の像に入るとき、
これを **raw-compatible** と呼ぶ。補題 2.2 により一意な raw preimage

\[
a=[m,f]\in\mathscr R_4(K)
\tag{2.7}
\]

がある。各 \(a_i\) は charming なので

\[
f\in C(N_i)_3\qquad(\forall i).
\]

従って \(\mathrm{ab}(f)\in\bigcap_iL_{N_i}\) であり

\[
\omega_K(a_\bullet):=\mathrm{ab}(f)+L_K
\in E_4(K;N_\bullet)
\tag{2.8}
\]

が定義できる。代表を \(K_3\) だけ変えてもこの元は変わらない。

### 補題 2.3（障害の意味）

raw preimage (2.7) の coset \(fK_3\) が \(C=[F_2,F_2]\) の元で代表できることと

\[
\omega_K(a_\bullet)=0
\tag{2.9}
\]

は同値である。

#### 証明

\(C=\ker(\mathrm{ab})\) なので

\[
fK_3\cap C\ne\varnothing
\Longleftrightarrow
\mathrm{ab}(f)\in\mathrm{ab}(K_3)=L_K.
\]

右辺は (2.9) そのものである。∎

この障害は Smith normal form で計算できる有限格子障害であり、pentagon word 探索とは別である。

## 3. B4 finite meet-gluing theorem

### 定理 3.1（孤立 B4 窓の有限交叉接着）

\(N_1,\dots,N_t\in\operatorname{NFI}_{PB_4}^{\rm isolated}(B_4)\) とし、
\(K=\bigcap_iN_i\) と置く。raw-compatible な

\[
a_i=[m_i,f_i]\in\mathcal{ML}(N_i)
\]

の一意な raw preimage を \(a=[m,f]\) とする。このとき次が成り立つ。

1. \([m,f]\) は、charming 条件を一旦除けば、\(K\) を target とし source kernel も \(K\) である
   GT-shadow である。
2. \([m,f]\in\mathcal{ML}(K)\) であることと \(\omega_K(a_\bullet)=0\) は同値である。
3. reduction は群同型

   \[
   \mathcal{ML}(K)\ \xrightarrow{\ \sim\ }
   \left\{(a_i)_i\in\prod_i\mathcal{ML}(N_i):
   (a_i)_i\text{ raw-compatible},\ \omega_K(a_\bullet)=0\right\}
   \tag{3.1}
   \]

   を与える。

#### 証明

共通代表 \((m,f)\) を取る。各成分で二 hexagon が成立するので、それぞれの residual は
全ての \((N_i)_3\) に入る。補題 2.1 により residual は \(K_3\) に入る。

同様に、各成分で pentagon が成立するので

\[
D(f)\in\bigcap_iN_i=K.
\tag{3.2}
\]

したがって \((m,f)\) は \(K\) modulo で (2.18)--(2.20) を満たす。

各 \(2m_i+1\) は \((N_i)_{\rm ord}\) modulo の単元である。補題 2.1 と

\[
\gcd(u,\operatorname{lcm}_iq_i)=1
\Longleftrightarrow
\gcd(u,q_i)=1\quad(\forall i)
\]

により \(2m+1\) は \(K_{\rm ord}\) modulo の単元である。

\(T_K=T_{m,f}\) とし、arity \(r=2,3,4\) での群準同型を \(T_K^{(r)}\) と書く。
\(q_{i,r}:PB_r/K_r\to PB_r/(N_i)_r\) を自然射影とする。raw pair の自然性から

\[
q_{i,r}\circ T_K^{(r)}=T_i^{(r)}.
\tag{3.3}
\]

\(N_i\) は孤立で \(a_i\) は charming shadow なので settled である。原論文 Proposition 2.11
を各 arity に使うと

\[
\ker T_i^{(r)}=(N_i)_r.
\tag{3.4}
\]

補題 2.1、(3.3), (3.4) と対角写像の単射性から

\[
\ker T_K^{(r)}
=\bigcap_i\ker T_i^{(r)}
=\bigcap_i(N_i)_r
=K_r.
\tag{3.5}
\]

従って \(T_K^{(r)}\) は有限群 \(PB_r/K_r\) の単射自己準同型を誘導し、ゆえに全射である。
よって \([m,f]\) は GT-shadow であり、\(r=4\) の (3.5) から source kernel は \(K\) である。
charming であることを示した後には、これは Definition 3.2 の意味でも settled である。

次に \(\omega_K=0\) と仮定する。補題 2.3 により \(fK_3\) を
\(f_0\in C\) で代表できる。代表を \(f_0\) に替える。(3.5) を \(F_2\) に制限すると

\[
\ker(T_K^{F_2})=K_3\cap F_2=:K_{F_2}.
\tag{3.6}
\]

したがって有限群 \(F_2/K_{F_2}\) 上の誘導写像は単射、従って全射である。
Definition 2.19 の二条件が成立し、\([m,f]\in\mathcal{ML}(K)\) である。

逆に \([m,f]\in\mathcal{ML}(K)\) なら、各 \(N_i\) への reduction は Proposition 3.7 により
\(\mathcal{ML}(N_i)\) の元であり raw-compatible である。また charming 代表があるので補題 2.3 から
\(\omega_K=0\)。

最後に単射性は補題 2.2、全射性は上の構成から従う。原論文 Proposition 3.6 により \(K\) 自身も孤立なので、
(3.1) は \(\mathcal{ML}\) の群同型である。∎

### 系 3.2（二窓での明示 CRT）

\(K=H\cap J\) とする。raw pairs \([m_H,f_H]\), \([m_J,f_J]\) が接着可能であるための
必要十分条件は

\[
m_H\equiv m_J\pmod{\gcd(H_{\rm ord},J_{\rm ord})},
\tag{3.7}
\]

\[
f_H^{-1}f_J\in H_3J_3.
\tag{3.8}
\]

このとき \(m\) は通常の CRT で \(\operatorname{lcm}(H_{\rm ord},J_{\rm ord})\) modulo に一意である。
また

\[
f_H^{-1}f_J=h j,\qquad h\in H_3,\quad j\in J_3
\tag{3.9}
\]

と分解すれば

\[
f:=f_Hh
\tag{3.10}
\]

は共通 raw word である。さらに \(\omega_K=0\) なら、\(k\in K_3\) を選んで
\(\mathrm{ab}(fk)=0\) とでき、\(fk\in C\) が charming representative になる。∎

注意すべき点は、(3.8) の共通商が \(PB_3/(H_3J_3)\) であることである。
一般に B4 subgroup \(HJ\) が誘導する \((HJ)_3\) と \(H_3J_3\) の等号は自動でない。
ここを同一視すると、既知の `C_M` 型ずれと同じ誤りを再発する。

### 系 3.3（relative component fibre の完全記述）

\(H,J\) を孤立 B4 窓、\(K=H\cap J\)、\(a_H\in\mathcal{ML}(H)\) とする。

\[
\operatorname{Comp}_J(a_H):=
\left\{a_J\in\mathcal{ML}(J):
(a_H,a_J)\text{ は raw-compatible},\ \omega_K(a_H,a_J)=0\right\}
\tag{3.11}
\]

と置けば、reduction fibre は自然に

\[
\left\{a_K\in\mathcal{ML}(K):R_{K,H}(a_K)=a_H\right\}
\ \cong\ \operatorname{Comp}_J(a_H)
\tag{3.12}
\]

である。

#### 証明

定理 3.1 を二成分に適用し、第一成分を \(a_H\) に固定するだけである。∎

これは重要である。\(J\) 側の **B4 component shadow** が一つ得られれば、pentagon を
\(K\) で改めて解き直す必要はない。両 component で成立する pentagon は (3.2) により
交叉へ自動的に接着される。

### 系 3.4（marked direct-product 段）

もし

\[
F_2/K_{F_2}\xrightarrow{\sim}
\prod_iF_2/(N_i)_{F_2}
\tag{3.13}
\]

が marked diagonal による直積同型なら、raw-compatible な charming component shadows に対して
\(\omega_K=0\) は自動である。

#### 証明

直積群の交換子群は成分交換子群の直積である。各 component の word class は右辺の交換子群に入り、
(3.13) の逆像は左辺の交換子群に入る。この逆像と common raw class は、PB3 quotient の対角単射の下で
同じ全 component を持つので一致する。これは補題 2.3 の条件である。∎

## 4. dihedral 座標の literal commutator section

### 4.1 dihedral data

2405.11725 の記号に従い

\[
\psi_n(x)=(r,s,s),\qquad
\psi_n(y)=(rs,r,rs),\qquad
z=y^{-1}x^{-1},
\tag{4.1}
\]

\[
\psi_n(z)=(r^2s,r^{-1}s,r)
\tag{4.2}
\]

とする。\(D_n=\langle r,s\mid r^n=s^2=rsrs=1\rangle\) である。さらに

\[
d_n:=\operatorname{ord}(r^2)=\frac{n}{\gcd(n,2)},qquad
t:=\frac{\kappa(m)}2,
\tag{4.3}
\]

ここで

\[
\kappa(m)=
\begin{cases}
m+1,&m\text{ odd},\\
-m,&m\text{ even}.
\end{cases}
\tag{4.4}
\]

\(\kappa(m)\) は常に偶数である。

### 補題 4.1（commutator basis）

commutator を \([a,b]=aba^{-1}b^{-1}\) とすると

\[
\psi_n([x,y])=(r^2,r^{-2},r^{-2}),
\tag{4.5}
\]

\[
\psi_n([y,z])=(r^{-2},r^2,r^{-2}),
\qquad
\psi_n([z,x])=(r^{-2},r^{-2},r^2).
\tag{4.6}
\]

#### 証明

関係 \(srs=r^{-1}\) を用いると

\[
[r,rs]=r^2,\qquad [s,r]=r^{-2},\qquad [s,rs]=r^{-2},
\]

なので (4.5) を得る。(4.6) の第一式も三座標で同様に計算できる。
また同論文 (4.8) の \(\tau\) は三つの rotation 座標を巡回し、
\(\tau([x,y])=[y,z]\), \(\tau^2([x,y])=[z,x]\) なので残りも従う。∎

### 定理 4.2（全 dihedral shadow の明示 charming word）

Theorem 4.3 の admissible dihedral shadow

\[
a_n(m,k)=
\left(m,(r^{2k},r^{-2k},r^{\kappa(m)})\right)
\in GT(K^{(n)})
\tag{4.7}
\]

を取る。整数 \(A,B\) を次で選ぶ。

- \(d_n\) が奇数なら

  \[
  A\equiv2^{-1}(k-t),\qquad
  B\equiv-2^{-1}(k+t)\pmod{d_n}.
  \tag{4.8}
  \]

- \(d_n\) が偶数なら、Theorem 4.3 の parity 条件 \(k\equiv t\pmod2\) を使い

  \[
  A=\frac{k-t}{2},\qquad B=-\frac{k+t}{2}
  \tag{4.9}
  \]

  と置く。ここでは同じ parity の整数代表 \(k,t\) を取る。

このとき

\[
\boxed{\ \chi_n(m,k):=[x,y]^A[y,z]^B\ }
\tag{4.10}
\]

は literal に \([F_2,F_2]\) に属し、

\[
\psi_n(\chi_n(m,k))
=(r^{2k},r^{-2k},r^{\kappa(m)}).
\tag{4.11}
\]

従って \([m,\chi_n(m,k)]\) は (4.7) の charming representative である。

#### 証明

補題 4.1 の像は rotation 三座標の可換群 \(\langle r^2\rangle^3\) に入る。従って

\[
\psi_n([x,y]^A[y,z]^B)
=\left(r^{2(A-B)},r^{2(-A+B)},r^{2(-A-B)}\right).
\tag{4.12}
\]

(4.8), (4.9) はともに

\[
A-B\equiv k,\qquad
-A+B\equiv-k,\qquad
-A-B\equiv t\pmod{d_n}
\tag{4.13}
\]

を与える。よって (4.11) が従う。

\(d_n\) が奇数なら 2 は可逆なので (4.8) は常に解ける。\(d_n\) が偶数なのは
\(4\mid n\) の場合であり、Theorem 4.3 がちょうど \(k\equiv t\pmod2\) を課すため
(4.9) は整数になる。最後に (4.10) は commutator の積なので literal に \(C\) に属する。
Theorem 4.3 は quotient class (4.11) が GT-shadow であることを既に証明しているので、
この literal word はその charming representative である。∎

### 4.3 従来 section と Opus の \(w\) の明示化

v1 で用いた quotient section は

\[
\sigma_n(m,k)=x^{2k}y^{-2k}z^{2t}.
\tag{4.14}
\]

これは正しい quotient representative だが、一般には literal commutator ではない。
定理 4.2 により

\[
w_n^{\rm dih}(m,k):=\sigma_n(m,k)^{-1}\chi_n(m,k)
\in K^{(n)}_{F_2}
\tag{4.15}
\]

が得られ、

\[
\chi_n(m,k)=\sigma_n(m,k)w_n^{\rm dih}(m,k)
\tag{4.16}
\]

は未知量を含まない。

Opus 順序

\[
\sigma_n^{\rm op}(m,k)=y^{-2k}x^{2k}z^{2t}
\tag{4.17}
\]

も dihedral quotient では (4.14) と同じ像を持つので

\[
w_{n,\rm op}^{\rm dih}(m,k)
:=(\sigma_n^{\rm op}(m,k))^{-1}\chi_n(m,k)
\in K^{(n)}_{F_2}
\tag{4.18}
\]

である。特に \(m=0\), \(\nu=-2k\) なら

\[
\chi_n(0,k)=y^\nu x^{-\nu}\,
\underbrace{x^{-2k}y^{2k}\chi_n(0,k)}_{w_{n,\rm op}^{\rm dih}(0,k)}.
\tag{4.19}
\]

したがって Opus の式の純 dihedral 部分は一様に完全明示化された。

### 4.4 R07/R40 の commutator core

\(n=36\) では \(d_{36}=18\)。固定 row 36 の二本について定理 4.2 は

\[
\begin{array}{c|c|c|c|c}
&m&k&t=\kappa(m)/2&(A,B)\\ \hline
R07&0&2&0&(1,-1)\\
R40&18&11&-9&(10,-1)
\end{array}
\tag{4.20}
\]

を与える。従って純 dihedral charming words は

\[
\boxed{\chi_{07}=[x,y][y,z]^{-1}},
\tag{4.21}
\]

\[
\boxed{\chi_{40}=[x,y]^{10}[y,z]^{-1}}.
\tag{4.22}
\]

実際、(4.12) から座標はそれぞれ

\[
(r^4,r^{-4},1)=(4,32,0),
\]

\[
(r^{22},r^{-22},r^{-18})=(22,14,18)
\]

であり、記録済み R07/R40 と一致する。

Opus の literal sections を v1 のまま取れば

\[
w_{07}^{\rm dih}=x^{-4}y^4[x,y][y,z]^{-1}\in K^{(36)}_{F_2},
\tag{4.23}
\]

\[
w_{40}^{\rm dih}=z^{18}x^{-22}y^{22}[x,y]^{10}[y,z]^{-1}
\in K^{(36)}_{F_2}.
\tag{4.24}
\]

これらは純 dihedral kernel correction である。K2 の追加 \(PSL(2,8)\) 成分を指定値へ合わせる
residual correction は別に必要だが、marked direct-product pin の下ではその **class** は系 3.4 により一意である。

### 系 4.3（Theorem 4.4 の literal-word 強化）

\(K^{(q)}\le K^{(n)}\) とし、\(a_n(m,k)\in GT(K^{(n)})\) を取る。
2405.11725 Theorem 4.4 の CRT 構成で

\[
m'\equiv m\pmod{K^{(n)}_{\rm ord}},\qquad
k'\equiv k\pmod{d_n}
\]

となる admissible \(m',k'\) を選び

\[
a_q(m',k')\in GT(K^{(q)})
\]

を得る。この lift は literal charming word \(\chi_q(m',k')\) で表せる。さらに

\[
u_{q,n}:=\chi_n(m,k)^{-1}\chi_q(m',k')
\in K^{(n)}_{F_2}.
\tag{4.25}
\]

従って reduction は class だけでなく、明示的な相対 kernel word (4.25) を伴う。

#### 証明

Theorem 4.4 の証明は \(m'\) を選んで unit 条件と、必要なときの parity 条件を満たし、
\(D_q\to D_n\) の下で三座標が (4.7) へ還元することを示す。定理 4.2 を \(q,n\) に適用すれば
両 shadow を literal commutator words で表せる。二語の \(\psi_n\)-像が同じなので、その比 (4.25) は
\(\ker(\psi_n|_{F_2})=K^{(n)}_{F_2}\) に入る。∎

この系により、dihedral subsystem 内の**各有限相対段**の literal lift は完成する。
Theorem 4.4 と compactness から gentle な compatible branch は選べるが、この系だけから
canonical な全段 branch や B4 pentagon は出ない。純 dihedral の B4-compatible branch は、
後の定理 6.4 で工房の算術飽和定理を使って構成する。

## 5. B3 shadow を B4 component 問題へ移す

### 5.1 cofinal な B4-over-B3 poset

\(N\in\operatorname{NFI}_{PB_3}(B_3)\) を固定し

\[
\mathcal I_4(N):=
\left\{J\in\operatorname{NFI}_{PB_4}^{\rm isolated}(B_4):J_3\le N\right\}
\tag{5.1}
\]

と置く。

### 補題 5.1（B4-over-B3 cofinality）

\(\mathcal I_4(N)\) は空でなく、有限交叉で閉じ、full isolated B4 poset の中で cofinal である。

#### 証明

原論文 Proposition 3.9(A) により、\(J_0\) が孤立で

\[
(J_0)_3\le N
\]

となるものが存在する。従って (5.1) は空でない。

\(J_1,J_2\in\mathcal I_4(N)\) なら、原論文 Proposition 3.6 により
\(J_1\cap J_2\) は孤立である。補題 2.1 から

\[
(J_1\cap J_2)_3=(J_1)_3\cap(J_2)_3\le N,
\]

ゆえに有限交叉で閉じる。

最後に任意の isolated B4 window \(L\) を取る。\(J_0\cap L\) は isolated、
\(J_0\cap L\le L\)、かつその induced PB3 subgroup は \(N\) に含まれる。
従って \(\mathcal I_4(N)\) は cofinal である。∎

この補題により、B4 窓を見つけること自体は未解決ではない。未解決なのは、その窓上で
指定した B3 shadow を持つ **shadow element** を見つけることである。

### 5.2 restriction fibre

\(J\in\mathcal I_4(N)\) とする。\(J\) 上の charming B4 shadow を arity 3 に制限し、
さらに \(J_3\le N\) で reduction すると B3 charming shadow を得る。これを

\[
\rho_{J,N}:\mathcal{ML}(J)\longrightarrow GT_{B3}(N)
\tag{5.2}
\]

と書く。ここで右辺は gentle/B3 系の有限 shadow set である。

\(a\in GT_{B3}(N)\) に対し、その **B4 component fibre** を

\[
\mathcal B_J(a):=\rho_{J,N}^{-1}(a)
\tag{5.3}
\]

と定める。

### 定理 5.2（cofinal B4-component criterion）

\(a\in GT_{B3}(N)\) とする。次は同値である。

1. \(a\) は本来の射影

   \[
   \operatorname{PR}_N:\widehat{GT}\longrightarrow GT_{B3}(N)
   \]

   の像に入る。
2. 全ての \(J\in\mathcal I_4(N)\) について

   \[
   \mathcal B_J(a)\ne\varnothing.
   \tag{5.4}
   \]
3. \(\mathcal I_4(N)\) の任意の nested cofinal ladder

   \[
   J_1\ge J_2\ge\cdots
   \]

   の各段で \(\mathcal B_{J_n}(a)\ne\varnothing\) である。

さらにこれらが成り立つとき、compatible な列

\[
b_n\in\mathcal B_{J_n}(a),\qquad
R_{J_{n+1},J_n}(b_{n+1})=b_n
\tag{5.5}
\]

を選べる。

#### 証明

1 から 2 は、\(\widehat{GT}\) の元を各 \(J\) に射影すればよい。

2 を仮定する。各有限集合 \(J^{(1)},\dots,J^{(r)}\subset\mathcal I_4(N)\) に対し

\[
K:=\bigcap_{i=1}^rJ^{(i)}\in\mathcal I_4(N)
\]

である。\(\mathcal B_K(a)\ne\varnothing\) から一元を選び、各 \(J^{(i)}\) へ reduction すれば、
有限個の component 条件を同時に満たす compatible tuple を得る。従って有限集合
\(\mathcal B_J(a)\) の積における compatibility cylinder は有限交叉性を持つ。
有限離散空間の積の compactness により、全 \(J\in\mathcal I_4(N)\) にわたる compatible family が存在する。

補題 5.1 の cofinality と原論文 Theorem 3.8 により、その family は \(\widehat{GT}\) の元である。
各成分が (5.3) に入るので、その B3 reduction は \(a\) である。よって 1 を得る。

2 から 3 は自明である。逆に 3 を仮定し、任意の \(J\in\mathcal I_4(N)\) を取る。
cofinality によりある \(n\) で \(J_n\le J\)。\(\mathcal B_{J_n}(a)\) の元を \(J\) へ
reduce すれば \(\mathcal B_J(a)\ne\varnothing\)。従って 2 を得る。

最後に (5.5) は、各 level を頂点、reduction を辺とする有限分岐 tree に König の補題を
適用すれば得られる。各深さ \(n\) の元は、それ以前の全 level へ還元できるので root から深さ
\(n\) までの path を与える。∎

### 5.3 nested cofinal ladder は常に作れる

\(B_4\) は有限生成なので有限指数部分群は可算個である。\(\mathcal I_4(N)\) を
\(L_1,L_2,\dots\) と列挙し

\[
J_n:=\bigcap_{i=1}^nL_i
\tag{5.6}
\]

と置けば、補題 5.1 により各 \(J_n\) は isolated で、(5.6) は nested cofinal ladder である。
従って「globally cofinal な B4 ladder が存在するか」は抽象的には閉じた。
計算可能な小さい ladder と、その全段 component fibre の非空性は別問題である。

## 6. dihedral B4 component fibre の完全な有限パラメータ

### 定理 6.1（明示 section に基づく component parameterization）

\(N=K^{(n)}\)、\(a=a_n(m,k)\) とし、定理 4.2 の literal representative
\(f=\chi_n(m,k)\) を使う。\(J\in\mathcal I_4(N)\) とする。このとき
\(N_{\rm ord}\mid J_{\rm ord}\) であり、写像

\[
\begin{aligned}
\Lambda_J(a):={}&
\mathbf Z/(J_{\rm ord}/N_{\rm ord})\mathbf Z
\times N_{F_2}/J_{F_2},\\
(s,\bar w)&\longmapsto
\left[m+sN_{\rm ord},\ \chi_n(m,k)w\right]
\end{aligned}
\tag{6.1}
\]

のうち、次の五条件を満たす元がちょうど \(\mathcal B_J(a)\) である。

1. \(2(m+sN_{\rm ord})+1\) は \(J_{\rm ord}\) modulo の単元。
2. 二本の hexagon が \(J_3\) modulo で成立する。
3. \(\chi_n(m,k)w\,J_3\) は \([F_2,F_2]\) の元で代表でき、対応する
   \(F_2\to F_2/J_{F_2}\) は onto。
4. ordered pentagon residual が

   \[
   D(\chi_n(m,k)w)\in J
   \tag{6.2}
   \]

   を満たす。
5. class は (6.1) の指定どおり \(a\) へ reduction する。

#### 証明

\(J_3\le N\) なので、finer quotient 中の各 marked generator の位数は coarse quotient 中の
位数の倍数である。従って \(N_{\rm ord}\mid J_{\rm ord}\)。

\(J\) の raw pair が \(a=[m,f]\) へ還元するなら、整数成分は一意に
\(m+sN_{\rm ord}\) の形である。両 word representative を \(F_2\) に取れば、その比は

\[
f^{-1}f'\in N_3\cap F_2=N_{F_2},
\]

かつ同じ \(J\)-class は \(J_{F_2}\) modulo で同一なので、word 成分は一意に \(fw\) の形である。
逆も明らかであり、(6.1) は raw reduction fibre 全体を尽くす。

条件 1, 2, 4 はそれぞれ friendly、二 hexagon、pentagon である。条件 3 は Definition 2.19 の
二つの charming 条件である。さらに \(PB_3=F_2\times\langle c\rangle\) は \(F_2\) と \(c\) で生成され、
原論文 Corollary 2.8 は \(T(c)=c^{2m'+1}\) を与える。条件 3 が \(F_2\)-part を onto にし、条件 1 が
\(c\) の有限 cyclic quotient 上の power map を onto にするので \(T^{PB_3}\) は onto である。
条件 1 は同時に \(T^{PB_2}\) も onto にする。従って原論文 Proposition 2.10 により B4 shadow の onto が従う。
\(J\) は isolated なので、その shadow は自動的に settled である。従って五条件は
\(\rho_{J,N}^{-1}(a)\) の定義と必要十分である。∎

条件 3 が成り立つ class では、同じ \(J_{F_2}\)-class の代表を取り直して

\[
\chi_n(m,k)w\in[F_2,F_2]
\]

と仮定してよい。以下で BRUN-DEF を使うときの \(D(\chi_nw)\) は、この commutator representative
に対して計算する。別代表で計算しても \(J\) modulo の pentagon 判定は変わらない。

この定理が「B3 の明示リフトから B4 component を作る」の完全な意味である。
dihedral theorem は \(\chi_n\) を与える。B4 で新たに必要なのは、有限集合 (6.1) の中から
(6.2) と全 side gates を同時に満たす \((s,w)\) を選ぶことである。

### 6.2 一般 B3 target

定理 6.1 は dihedral に限らず、任意の B3 charming representative \(a=[m,f]\in GT_{B3}(N)\)
について

\[
(s,\bar w)\in
\mathbf Z/(J_{\rm ord}/N_{\rm ord})\mathbf Z
\times N_{F_2}/J_{F_2},
\qquad
[m+sN_{\rm ord},fw]\in\mathcal{ML}(J)
\tag{6.3}
\]

とそのまま成立する。dihedral の利点は、起点 \(f\) を (4.10) で一様かつ literal に固定できる点である。

### 6.3 無条件に閉じる二本の基準 fibre

dihedral parameters

\[
(m,k)=(0,0),\qquad(m,k)=(-1,0)
\tag{6.4}
\]

では \(t=0\) かつ \(A=B=0\) と取れ、定理 4.2 は

\[
\chi_n(0,0)=1,\qquad \chi_n(-1,0)=1
\tag{6.5}
\]

を与える。これらはそれぞれ \(\widehat{GT}\) の恒等元と複素共役
\((0,1)\), \((-1,1)\) の finite shadows である。従って全
\(J\in\mathcal I_4(K^{(n)})\) で

\[
\mathcal B_J(a_n(0,0))\ne\varnothing,
\qquad
\mathcal B_J(a_n(-1,0))\ne\varnothing.
\tag{6.6}
\]

これは RDL4 が実際に成立する二本の無条件 positive control である。ただし両元は Ihara image に属する
算術元なので、Ihara 非全射性の候補ではない。

### 6.4 工房の dihedral 算術飽和定理が与える全 B4 リフト

ここで工房の既証明定理を一つ入力する。

> **DIH-ARITH（Conjecture 5.1、裁定 1126）.** 全ての \(n\ge3\) について
> \[
> \operatorname{Ih}_{K^{(n)}}:
> G_{\mathbf Q}\twoheadrightarrow GT(K^{(n)})
> \tag{6.7}
> \]
> は全射である。

この入力の工房内の格は `theorem-framework-relative` の紙上定理であり、Lean 形式化だけが未了である。
本稿はその長い算術証明を再掲せず、`docs/notes/p1_corpus_index_v1.md` と裁定 1126 を
依存先として固定する。また `docs/notes/E1_gt_odd_dih_canonical_v1.md` (1.11)--(1.12) は、
ここでいう arithmetical が
\(G_{\mathbf Q}\to\widehat{GT}\subseteq\widehat{GT}_{\rm gen}\) を経由する像であることを明記している。
従って以下で original B4 component へ移ることに型の飛躍はない。

### 定理 6.4（純 dihedral RDL4 と整合的明示補正）

任意の \(n\ge3\) と任意の

\[
a=a_n(m,k)=[m,\chi_n(m,k)]\in GT(K^{(n)})
\]

に対し、全ての \(J\in\mathcal I_4(K^{(n)})\) で

\[
\mathcal B_J(a)\ne\varnothing.
\tag{6.8}
\]

さらに (6.7) で \(a\) を実現する \(\sigma_a\in G_{\mathbf Q}\) を一つ選び、その Ihara pair を

\[
\operatorname{Ih}(\sigma_a)=(\widehat m_a,\widehat f_a)\in\widehat{GT}
\tag{6.9}
\]

と書くと、全小窓で整合する component は

\[
b_{a,J}:=\operatorname{PR}_J(\operatorname{Ih}(\sigma_a))
\in\mathcal B_J(a)
\tag{6.10}
\]

で与えられる。定理 6.1 の座標では、唯一の

\[
s_{a,J}\in\mathbf Z/(J_{\rm ord}/K^{(n)}_{\rm ord})\mathbf Z,
\qquad
\overline w_{a,J}\in K^{(n)}_{F_2}/J_{F_2}
\tag{6.11}
\]

を

\[
\widehat m_a\equiv m+s_{a,J}K^{(n)}_{\rm ord}\pmod{J_{\rm ord}},
\qquad
\overline w_{a,J}\equiv
\chi_n(m,k)^{-1}\widehat f_a\pmod{J_{F_2}}
\tag{6.12}
\]

で定めれば

\[
b_{a,J}=
\left[m+s_{a,J}K^{(n)}_{\rm ord},\,
\chi_n(m,k)w_{a,J}\right].
\tag{6.13}
\]

#### 証明

DIH-ARITH により \(\sigma_a\) を選べる。Ihara 写像は本来の
\(G_{\mathbf Q}\to\widehat{GT}\) を通るので、(6.9) は original B4 pentagon を含む
\(\widehat{GT}\) の元である。その \(J\)-成分 (6.10) は \(\mathcal{ML}(J)\) に属し、
B3 reduction は \(a\) である。従って (6.8) が成り立ち、異なる \(J\) の成分は一つの
\(\widehat{GT}\)-元の射影なので自動的に compatible である。

整数成分は coarse level で \(m\) に一致するため、(6.12) 第一式は (6.11) の
\(s_{a,J}\) を一意に定める。word 成分も \(K^{(n)}\)-level で \(\chi_n(m,k)\) と同じ class
なので、その比は (6.11) の kernel class を一意に定める。これが定理 6.1 の raw fibre
parameterization と一致し、(6.13) を得る。二 hexagon、pentagon、charming、onto は
(6.9) が \(\widehat{GT}\) の元であることから全て同時に従う。∎

特に \(m=0\)、\(\nu=-2k\) では (4.19) と (6.13) を合成して、各 finite B4 window で

\[
\widehat f_a\bmod J_{F_2}
=y^\nu x^{-\nu}\,
\underbrace{w_{n,\rm op}^{\rm dih}(0,k)\,w_{a,J}}_{=:W_{a,J}},
\qquad
W_{a,J}\in K^{(n)}_{F_2}/J_{F_2}.
\tag{6.13a}
\]

従って Opus の \(f_1=y^\nu x^{-\nu}w_1(m_1=0)\) は、一段だけの偶然ではない。
\(w_1\) を
\[
w_1(J)=w_{n,\rm op}^{\rm dih}(0,k)\,w_{a,J}
\]
と取れば全 B4 小窓へ延長し、しかも全て同じ \(\sigma_a\) から来るので reduction-compatible である。

定理 6.4 は、工房が dihedral 予想を解いたことと今回の明示 lift の関係を正確にする。
DIH-ARITH が全段で整合する **算術的 branch** を供給し、定理 4.2 の \(\chi_n\) がその branch を
測る literal な基準 section を供給する。従って (6.12) の比が求める correction である。
ただし \(\sigma_a\) を指定しない限りこれは存在公式であり、canonical word の選択ではない。

### 定理 6.5（相対 dihedral 正規化）

\(N\) を isolated B3 window、\(N\le K^{(n)}\) とし、
\(a\in GT_{B3}(N)\) とする。dihedral reduction を

\[
d:=R_{N,K^{(n)}}(a)\in GT(K^{(n)})
\tag{6.14}
\]

と書く。DIH-ARITH で \(d\) を実現する \(\sigma_d\in G_{\mathbf Q}\) を選び

\[
g_N:=\operatorname{PR}_N(\operatorname{Ih}(\sigma_d)),
\qquad
r:=g_N^{-1}a
\tag{6.15}
\]

と置く。このとき

\[
r\in\ker\!\left(R_{N,K^{(n)}}:GT_{B3}(N)\to GT(K^{(n)})\right).
\tag{6.16}
\]

また全 \(J\in\mathcal I_4(N)\) について、
\(g_J:=\operatorname{PR}_J(\operatorname{Ih}(\sigma_d))\) と置けば左乗法は全単射

\[
\mathcal B_J(r)\xrightarrow{\ \sim\ }\mathcal B_J(a),
\qquad b\longmapsto g_Jb
\tag{6.17}
\]

を与える。特に

\[
\operatorname{RDL4}(N,a)\quad\Longleftrightarrow\quad
\operatorname{RDL4}(N,r).
\tag{6.18}
\]

ここで \(\operatorname{RDL4}(N,-)\) は (5.4)、すなわち全
\(J\in\mathcal I_4(N)\) で component fibre が非空という条件を表す。

#### 証明

reduction は群準同型であり、\(R_{N,K^{(n)}}(g_N)=d\) だから (6.14), (6.15) から
\(R_{N,K^{(n)}}(r)=d^{-1}d=1\) を得る。isolated B4 窓では \(\mathcal{ML}(J)\) は有限群、
restriction \(\rho_{J,N}\) は群準同型である。従って

\[
\rho_{J,N}(g_Jb)=g_N\rho_{J,N}(b)=g_Nr=a.
\]

逆写像は \(b'\mapsto g_J^{-1}b'\) である。全 \(J\) に同じ \(\widehat{GT}\)-元の component
を使っているので、この全単射は reduction と可換し、compatible families も互いに移す。
よって (6.18) が従う。∎

この定理が、dihedral 定理の本稿で必要だった相対一般化である。純 dihedral 座標は算術的に
完全に除去でき、残る component obstruction は (6.16) の relative kernel だけに局在する。

## 7. BRUN-DEF と component theorem の役割分担

### 定理 7.1（BRUN-DEF）

\(f\in[F_2,F_2]\) なら

\[
D(f)\in\operatorname{Brun}_4
:=\bigcap_{i=1}^4\ker(d_i:PB_4\to PB_3).
\tag{7.1}
\]

#### 証明

\(X=x_{12},Y=x_{13},Z=x_{23}\)、\(u=f(X,Z)\) と置く。原論文 printed p.49
(A.18) を (1.5) の五因子へ代入すると、四 deletion の像は順に

\[
\begin{array}{c|ccccc}
&1&2&3&4&5\\ \hline
d_1&u^{-1}&1&u&1&1\\
d_2&u^{-1}&1&1&u&1\\
d_3&1&u^{-1}&1&u&1\\
d_4&1&u^{-1}&1&1&u
\end{array}
\tag{7.2}
\]

となる。各行の積は 1 である。表中の 1 には
\(f(1,g)=f(g,1)=1\) だけを使い、これは \(f\in[F_2,F_2]\) から従う。∎

定理 7.1 は (6.2) の defect が有限 quotient 中の Brunnian image に局在することを示す。
しかし

\[
D(f)\in\operatorname{Brun}_4
\quad\not\Longrightarrow\quad
\exists(s,w)\text{ satisfying (6.1)--(6.2)}.
\tag{7.3}
\]

理由は、許された \(w\) が同じ二 hexagon、charming、onto、reduction を同時に保たなければならず、
\(w\mapsto D(fw)D(f)^{-1}\) は一般に群準同型でないからである。Cohen--Wu の \(C_2\) quotient も、
任意の defect がその typed source に入ることや、Moore boundary が (6.1) の word correction になることを
与えない。

### 命題 7.2（非自明な固定 defect は有限窓で検出される）

\(f\in[F_2,F_2]\) かつ \(D(f)\ne1\) in \(PB_4\) なら、ある isolated
\(N\in\operatorname{NFI}_{PB_4}^{\rm isolated}(B_4)\) が存在して

\[
D(f)\notin N.
\tag{7.4}
\]

従って同じ literal word \(f\) を無補正のまま全有限 B4 窓へ通すことはできない。

#### 証明

pure braid group \(PB_4\) は residually finite なので、有限指数正規部分群
\(L\triangleleft PB_4\) で \(D(f)\notin L\) となるものがある。\(PB_4\triangleleft B_4\) かつ
\([B_4:PB_4]=24\) なので、有限個の B4-conjugates の交叉

\[
N:=\bigcap_{g\in B_4/PB_4}gLg^{-1}
\]

は B4-normal、PB4 内で有限指数である。恒等 coset の因子から \(N\le L\) なので
\(D(f)\notin N\)。この段階の \(N\) が isolated でなければ、原論文 Corollary 3.5 により
isolated \(K\le N\) を選ぶ。すると \(D(f)\notin K\) も保たれる。最後に \(K\) を \(N\) と改名する。∎

この命題は **同じ word の無補正**だけを排除する。\(f\) を \(fw\) に動かす typed correction の
存在・非存在については何も言わない。

### 7.3 RTC の正確な置換

v1 の relative typed correction (RTC) は、定理 5.2 と定理 6.1 により次と同値に置き換えられる。

> 固定した B3 shadow \(a\) と cofinal ladder \(J_n\in\mathcal I_4(N)\) に対し、
> 各有限集合 \(\mathcal B_{J_n}(a)\) が非空であることを証明する。

隣接 fibre map の全射性は不要である。各 level の非空性があれば、定理 5.2 の有限交叉性／König
compactness が compatible branch を作る。

純 dihedral target では、この義務は定理 6.4 により全て閉じた。一般の結合 target では、
定理 6.5 によりまず dihedral 成分を算術 lift で除き、relative kernel shadow についてだけ
同じ非空性を証明すればよい。

一方、ladder を component windows \(L_1,L_2,\dots\) の累積交叉

\[
J_n=L_1\cap\cdots\cap L_n
\]

として構成する場合、定理 3.1 は別の実用的な方法を与える。各 \(L_i\) に B4 component shadow を選び、
全 finite prefix で raw compatibility と \(\omega=0\) を示せば、pentagon を再計算せず一意な
\(J_n\)-shadow が得られる。

したがって現在の小窓理論は次の三層まで完成した。

\[
\begin{array}{c|c}
\text{層}&\text{状態}\\ \hline
\text{defect の住所 }\operatorname{Brun}_4&\text{定理 7.1}\\
\text{既存 B4 components の交叉接着}&\text{定理 3.1}\\
\text{全段化の必要十分条件}&\text{定理 5.2}\\
\text{純 dihedral fibre の全段非空性}&\text{定理 6.4}\\
\text{結合 relative-kernel fibre の全段非空性}&\textbf{OPEN}
\end{array}
\tag{7.5}
\]

## 8. fake／証人と Ihara への厳密な分岐

### 定理 8.1（B3 finite coordinate からの Ihara 分離）

\(a\in GT_{B3}(N)\) とし

\[
A_N:=\operatorname{Im}\!\left(G_{\mathbf Q}\xrightarrow{\operatorname{Ih}}
\widehat{GT}\xrightarrow{\operatorname{PR}_N}GT_{B3}(N)\right)
\tag{8.1}
\]

と置く。もし

1. \(a\notin A_N\)、かつ
2. 全 \(J\in\mathcal I_4(N)\) で \(\mathcal B_J(a)\ne\varnothing\)

なら Ihara 写像 \(G_{\mathbf Q}\to\widehat{GT}\) は全射でない。

#### 証明

条件 2 と定理 5.2 により、\(\operatorname{PR}_N(\widehat a)=a\) となる
\(\widehat a\in\widehat{GT}\) が存在する。もし \(\widehat a=\operatorname{Ih}(g)\) なら、
N-coordinate を取って \(a\in A_N\) となり条件 1 に反する。∎

### 定理 8.2（有限 empty component の意味）

1. \(a\in GT_{B3}(N)\) に対し、ある \(J\in\mathcal I_4(N)\) で

   \[
   \mathcal B_J(a)=\varnothing
   \tag{8.2}
   \]

   なら、\(a\) は \(\widehat{GT}\) から来ない。これは finite B3 non-realizability witness である。
2. さらに \(H,J\) が isolated B4 windows、\(a_H\in\mathcal{ML}(H)\)、
   \(K=H\cap J\) で

   \[
   \operatorname{Comp}_J(a_H)=\varnothing
   \tag{8.3}
   \]

   なら \(a_H\) は原論文 Definition 2.19 の fake GT-shadow であり、(8.3) はその有限証人である。

#### 証明

第一項は定理 5.2 の対偶。第二項では系 3.3 により

\[
R_{K,H}^{-1}(a_H)=\varnothing.
\]

従って \(a_H\) は refinement \(K\le H\) へ survive せず、原論文 Corollary 3.13 により fake である。∎

B3 class しかない時点の (8.2) を paper の「fake GT-shadow」と呼んではならない。
paper の fake は最初から B4 target 上の GT-shadow である。これが二項の差である。

### 系 8.3（純 dihedral 座標単独からは Ihara 証人は出ない）

\(N=K^{(n)}\) なら DIH-ARITH により

\[
A_N=GT(K^{(n)}),
\]

かつ定理 6.4 により全 \(a\in GT(K^{(n)})\) の全 component fibre が非空である。
従って純 dihedral B3 class 単独では、定理 8.1 の非算術証人も、定理 8.2(1) の
non-realizability witness も生じない。

これは、同じ B3 class を持つ任意の**指定済み B4 shadow**まで genuine だという主張ではない。
その指定 B4 component が別の refinement で fake になる可能性は残る。閉じたのは
「純 dihedral B3 class に original \(\widehat{GT}\)-lift が少なくとも一つ存在する」という命題である。

## 9. 972 / K2 への適用

### 9.1 今回閉じた部分

既存の B3 product pin

\[
F_2/(K2)_{F_2}\cong G_{36}\times PSL(2,8)\times C_3
\tag{9.1}
\]

と component isolation を前提にすると、v1 の finite meet theorem と本稿の定理 4.2 により、
固定 row 36 の二本は

\[
f_{07}=\chi_{07}u_{07},\qquad
f_{40}=\chi_{40}u_{40}
\tag{9.2}
\]

と書ける。ここで \(\chi_{07},\chi_{40}\) は (4.21), (4.22) の完全明示語であり、
\(u_{07},u_{40}\) は dihedral 座標を 1 に保ちつつ残りの marked components を指定値へ合わせる
一意な coset

\[
u_{07},u_{40}\in K^{(36)}_{F_2}/(K2)_{F_2}
\]

である。literal representative の一意性までは主張しない。

したがって R07/R40 について「明示 section が一部しかない」という状態は改善された。
少なくとも純 dihedral charming core と純 dihedral kernel correction は全て紙上で明示された。

### 9.2 B4 component で残る有限式

\(N=K2\)、\(N_{\rm ord}=36\) という既存 pin の下で、任意の
\(J\in\mathcal I_4(K2)\) における二 fibre は正確に

\[
\begin{aligned}
\mathcal B_J(R07):&\quad
[36s,(\chi_{07}u_{07})w],\\
\mathcal B_J(R40):&\quad
[18+36s,(\chi_{40}u_{40})w],
\end{aligned}
\tag{9.3}
\]

\[
s\in\mathbf Z/(J_{\rm ord}/36)\mathbf Z,\qquad
w\in(K2)_{F_2}/J_{F_2},
\tag{9.4}
\]

のうち定理 6.1 の全 gate を通るものからなる。pentagon equations は

\[
D((\chi_{07}u_{07})w)\in J,\qquad
D((\chi_{40}u_{40})w)\in J.
\tag{9.5}
\]

である。これは arbitrary-word search ではない。起点、整数 fibre、kernel fibre、ordered residual、
全 side gates が固定された有限問題である。

#### 算術的正規化

\(a_e\in\{R07,R40\}\) とし、その \(K^{(36)}\)-reduction を \(d_e\) とする。
定理 6.4 で \(d_e\) を実現する \(\sigma_e\in G_{\mathbf Q}\) を選び

\[
g_e:=\operatorname{PR}_{K2}(\operatorname{Ih}(\sigma_e)),
\qquad
r_e:=g_e^{-1}a_e
\tag{9.5a}
\]

と置くと

\[
r_e\in\ker\!\left(GT_{B3}(K2)\longrightarrow GT(K^{(36)})\right).
\tag{9.5b}
\]

さらに全 \(J\in\mathcal I_4(K2)\) で、\(g_{e,J}\) を同じ Ihara 元の \(J\)-component とすれば

\[
\mathcal B_J(a_e)=g_{e,J}\mathcal B_J(r_e),
\qquad
\mathcal B_J(a_e)\ne\varnothing
\Longleftrightarrow
\mathcal B_J(r_e)\ne\varnothing.
\tag{9.5c}
\]

(9.3)--(9.5) は literal raw coordinates、(9.5a)--(9.5c) は group-theoretic normalization である。
後者により、R07/R40 の純 dihedral projection の B4 lift は既に解決済みであり、残る obstruction は
\(r_{07},r_{40}\) という二つの relative-kernel classes に完全に局在する。

### 9.3 まだ 972 を B4 witness と呼べない理由

現在の 972 は B3 \(M=K^{(9)}\cap N_P\) coordinate cache である。候補

\[
C_M=\bigcap_i d_i^{-1}(M)
\]

について既存の exact typing audit は

\[
(C_M)_3=M^{[4]}<M
\tag{9.6}
\]

を与える。従って 972 rows をそのまま \(\mathcal{ML}(C_M)\) と同定できない。
class-3 の p=2/p=3 pentagon canary が actual charming subset で blind だったことも、
(9.3)--(9.5) の full typed fibre 非空性を証明しない。

さらに coarse roof row 36 を \(a_M\in GT_{B3}(M)\) と書くと、その finite arithmetic image
\(A_M\) の marked 324-subgroup は二候補から一つへ選択されていない。
従って現時点では

\[
a_M\notin A_M
\]

という定理はない。

ゆえに 972/K2 で残る load-bearing gates は正確に二本である。

1. **REL-KER-COMP:** \(r_{07},r_{40}\) の少なくとも一方について、cofinal な全
   \(J\in\mathcal I_4(K2)\) で full typed fibre を非空にする。これは (9.5c) により
   元の (9.3) の B4-COMP と同値である。反対向きには、二つの relative class の**両方**について
   finite empty component を証明する。
2. **ARITH-PIN:** coarse row \(a_M\) が canonical finite arithmetic image \(A_M\) の外にあることを
   marked data で証明する。

\(r_{07},r_{40}\) の少なくとも一方が全段 PASS し、ARITH-PIN が outside なら定理 8.1 により Ihara 反例である。
一方の branch がある段で EMPTY でも、それだけではもう一方を殺さない。R07 に対する empty window
\(J_{07}\) と R40 に対する empty window \(J_{40}\) の両方が得られれば、その交叉へ還元しても両 branch は
空のままなので、row 36 の complete K2 fibre は全滅する。これが coarse row の B3 non-realizability witness
になる。base が別途 typed B4 shadow なら paper fake witness へ昇格する。

## 10. 最小の未証明定理

固定した一つの候補 \(a\in GT_{B3}(N)\) について必要なのは、全 shadow の普遍持上げではない。
次の一行だけである。

### 命題 RDL4\((N,a)\)

\[
\boxed{
\forall J\in\mathcal I_4(N),\qquad
\mathcal B_J(a)\ne\varnothing.}
\tag{RDL4}
\]

純 dihedral \(N=K^{(n)}\) の場合、RDL4 は定理 6.4 により**証明済み**であり、各
\(\mathcal B_J(a)\) は定理 6.1 の明示有限集合、(6.10)--(6.13) はその整合解である。
一般の結合窓では RDL4 が成立すれば定理 5.2 が compatible all-stage lift を自動的に作り、
失敗すれば最初の finite empty fibre が反対向きの証人になる。

972/K2 で未証明なのは全 dihedral shadow に対する普遍定理ではなく、正規化された二元に対する

\[
\operatorname{RDL4}(K2,r_{07})
\quad\text{または}\quad
\operatorname{RDL4}(K2,r_{40})
\tag{10.1}
\]

の少なくとも一方である。

Theorem 4.4 の一般化として本当に必要なのは、単なる congruence theorem ではなく

\[
\text{dihedral CRT section}
+\text{five-coface typed correction}
+\text{onto/charming preservation}
\tag{10.2}
\]

を同時に与える RDL4 である。純 dihedral target では DIH-ARITH が三項を同時に与え、
本稿はその correction を (6.12) に明示した。K2 では第一項を算術的に除去し、第二・第三項を
relative-kernel finite component fibre に完全に型付けした。全 \(J\) での相対非空性だけが残った。

## 11. 主張台帳

| 主張 | 本稿での状態 |
|---|---|
| dihedral quotient section \(x^{2k}y^{-2k}z^{\kappa(m)}\) | 既知 |
| literal commutator section \([x,y]^A[y,z]^B\) | **本稿 定理 4.2** |
| Theorem 4.4 の literal relative kernel word | **本稿 系 4.3** |
| R07/R40 commutator cores | **本稿 (4.21), (4.22)**；座標は既存 cross-check と一致 |
| induced B4 kernels の有限交叉 | **本稿 補題 2.1** |
| finite B4 meet-gluing | **本稿 定理 3.1** |
| B4 component fibre = meet lift fibre | **本稿 系 3.3** |
| B4-over-B3 cofinality | **本稿 補題 5.1**（原論文 Props. 3.9, 3.6 から） |
| all-component nonempty iff \(\widehat{GT}\)-lift | **本稿 定理 5.2** |
| 全 dihedral arithmetic saturation | **工房既証明 DIH-ARITH**（裁定 1126、Lean 未形式化） |
| 純 dihedral RDL4 の全段非空性 | **本稿 定理 6.4**（DIH-ARITH から） |
| 結合窓の dihedral 成分除去 | **本稿 定理 6.5** |
| BRUN-DEF | **本稿 定理 7.1** |
| 結合 relative-kernel RDL4 | **OPEN / load-bearing** |
| canonical 972 arithmetic outside pin | **OPEN** |
| Ihara 反例 | **未成立**；REL-KER-COMP + ARITH-PIN が必要 |

## 12. 参照したローカル正本

- `papers/2008.00066-what-are-gt-shadows.pdf`, printed pp.9, 13, 25, 29--31, 33, 38, 49.
- `papers/2405.11725-nonabelian-quotients-gt-elementary.pdf`, printed pp.15--19.
- `papers/2401.06870-gt-shadows-gentle-version.pdf`, B3 reduction/isolated system.
- `docs/notes/p1_corpus_index_v1.md` and `provenance/LEDGER.md`, ruling 1126,
  workshop proof status of Conjecture 5.1.
- `docs/notes/E1_gt_odd_dih_canonical_v1.md`, equations (1.11)--(1.12), arithmetic
  shadows as projections of the original Ihara embedding.
- `sol/sol_reply_152_pushback.md`, exact scope audit: pure Dih is closed but does not decide the
  non-dihedral 972 roof.
- `sol/proof_relative_dihedral_b3_and_b4_small_window_v1.md`.
- `sol/sol_reply_159_iv.md`, current 972/K2 status and BRUN-DEF order repair.
- `sol/luna_reply_157bj_delete_core_roof_typing.md`, equation (9.6) typing obstruction.
- `sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md`, R07/R40 finite receipt.
- `sol/luna_reply_157be_brunnian_c2_bridge.md` and
  `sol/luna_reply_157bh_cw_square_lift_audit.md`, universal Brunnian correction gap.

原論文 (2.18)--(2.20)、Definition 3.2、Propositions 3.6--3.7 と dihedral Theorems
4.3--4.4 は PDF ページ画像で再照合した。数値的 K2 assertions は既存の cross-checked receipt に相対し、
本稿自身は新規機械計算を行っていない。
