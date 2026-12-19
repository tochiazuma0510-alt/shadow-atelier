# R07 constant-core 相対 lift — 修正版 v5

作成: Sol / 2026-08-25

格: paper-proof candidate。Lean 未形式化なので verified=false。

本稿は v4 の文書生成時に壊れた LaTeX を修復し、必要な主張だけを再記述する。
一般の relative obstruction theorem は
proof_relative_dihedral_b3_and_b4_small_window_v3.md、literal dihedral
section は proof_relative_dihedral_b3_and_b4_small_window_v2.md を正本とする。

## 0. 結論

消してはいけない純 dihedral 核は

\[
\boxed{\chi_{07}=[x,y][y,z]^{-1}},\qquad
\boxed{\chi_{40}=[x,y]^{10}[y,z]^{-1}}.
\tag{0.1}
\]

R07 の既知の K2-word を \(f_{07}\) とすれば

\[
f_{07}=\chi_{07}u_{07},\qquad
u_{07}:=\chi_{07}^{-1}f_{07}.
\tag{0.2}
\]

さらに細かい B4-level における word は

\[
\boxed{f_n=\chi_{07}u_{07}c_n}
\tag{0.3}
\]

と書く。ここで三因子の役割は異なる。

1. \(\chi_{07}\): 全標準 dihedral refinement で固定できる literal core。
2. \(u_{07}\): K2 の非 dihedral marked components を合わせる固定 B3 correction。
3. \(c_n\): level \(n\) の二 hexagon、pentagon、charming、onto、unit と
   reduction を同時に満たす joint B3/B4 correction。

したがって \([x,y]^A[y,z]^B\) は消えていない。(0.3) の最左因子として全段を測る
基準 section になっている。

## 1. literal dihedral section

規約を

\[
[a,b]=aba^{-1}b^{-1},\qquad z=y^{-1}x^{-1}
\tag{1.1}
\]

とする。\(D_Q=\langle r,s\mid r^Q=s^2=rsrs=1\rangle\) に対し

\[
d_Q=\operatorname{ord}(r^2)=\frac{Q}{\gcd(Q,2)},\qquad
t=\frac{\kappa(m)}2,
\tag{1.2}
\]

\[
\kappa(m)=
\begin{cases}
m+1,&m\ \text{odd},\\
-m,&m\ \text{even}
\end{cases}
\tag{1.3}
\]

と置く。\(d_Q\) が偶数の admissible shadow では

\[
A=\frac{k-t}{2},\qquad B=-\frac{k+t}{2}
\tag{1.4}
\]

であり、literal charming section は

\[
\chi_Q(m,k)=[x,y]^A[y,z]^B.
\tag{1.5}
\]

その dihedral 三座標は

\[
\psi_Q(\chi_Q(m,k))
=\left(r^{2k},r^{-2k},r^{\kappa(m)}\right).
\tag{1.6}
\]

これは v2 定理 4.2 の再掲である。

## 2. R07-CONST-CORE

### 定理 2.1

\(36\mid Q\) とし、標準 dihedral refinement
\(K^{(Q)}\le K^{(36)}\) を取る。R07 の refinement digit として

\[
m_Q=0,\qquad k_Q=2
\tag{2.1}
\]

を選べる。このとき

\[
\boxed{\chi_Q(0,2)=\chi_{07}=[x,y][y,z]^{-1}}
\tag{2.2}
\]

であり、右辺は \(Q\) に依存しない。

### 証明

\(36\mid Q\) なので \(d_Q=Q/2\) は偶数である。また

\[
\kappa(0)=0,\qquad t=0.
\]

\(k_Q=2\equiv0\pmod2\) だから parity gate を満たし、

\[
A=\frac{2-0}{2}=1,\qquad
B=-\frac{2+0}{2}=-1.
\]

従って (1.5) は (2.2) になる。さらに
\(2m_Q+1=1\) なので unit gate は全ての \(Q\) で成立する。
三 dihedral 座標は reduction で base R07 の
\((r^4,r^{-4},1)\) へ戻る。よって同じ literal word を全標準
dihedral refinement の基準 section に取れる。∎

### R40 との非対称性

base \(Q=36\) では

\[
m=18,\qquad k=11,\qquad t=-9,\qquad (A,B)=(10,-1),
\]

なので \(\chi_{40}\) は (0.1) の通りである。しかし

\[
2m+1=37.
\]

したがって order が 37 で割れる refinement では \(m=18\) を文字通り固定すると
unit gate を失う。R40 が死ぬという意味ではなく、整数代表と section word を動かす
必要があるという意味である。R07 の constant-core argument をそのまま R40 へ
移してはならない。

## 3. K2 における三層分解

ordinary index-3 receipt の R07 exact word を \(f_{07}\) とする。その word hash は

\[
\operatorname{SHA256}(f_{07})
=\mathtt{6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00}.
\tag{3.1}
\]

(0.2) で \(u_{07}\) を定義する。\(f_{07}\) と \(\chi_{07}\) は
\(K^{(36)}\) 上で同じ dihedral coordinates を持つから

\[
u_{07}\in K^{(36)}_{F_2}.
\tag{3.2}
\]

既存の marked direct-product pin

\[
F_2/(K2)_{F_2}\cong G_{36}\times PSL(2,8)\times C_3
\tag{3.3}
\]

の下で、\(u_{07}\) の \((K2)_{F_2}\)-modulo class は残りの marked
components により一意に決まる。literal representative 自体の一意性は主張しない。

従って正しい分解は

\[
\boxed{
\underbrace{\chi_{07}}_{\text{pure dihedral core}}\,
\underbrace{u_{07}}_{\text{fixed K2 correction}}\,
\underbrace{c_n}_{\text{finer joint correction}}.
}
\tag{3.4}
\]

## 4. 有限 B4 component fibre

\(J\in\mathcal I_4(K2)\) を typed B4-normal isolated window とする。
\((K2)_{\rm ord}=36\) なので

\[
\begin{aligned}
\mathcal Z_J^{07}:=\{(s,\bar c)\ :\ &
s\in\mathbf Z/(J_{\rm ord}/36)\mathbf Z,\\
&\bar c\in(K2)_{F_2}/J_{F_2},\\
&[36s,\chi_{07}u_{07}c]\in\mathcal{ML}(J)\}.
\end{aligned}
\tag{4.1}
\]

### 定理 4.1

写像

\[
\mathcal Z_J^{07}\longrightarrow\mathcal B_J(R07),\qquad
(s,\bar c)\longmapsto[36s,\chi_{07}u_{07}c]
\tag{4.2}
\]

は全単射である。

### 証明

v2 定理 6.1 の一般 B3 target parameterization を
\(N=K2\)、\(m=0\)、\(f=f_{07}=\chi_{07}u_{07}\) に適用する。
integer difference は 36 の倍数、word difference は
\((K2)_{F_2}\) の元であり、各 quotient class は表示の剰余類で一意である。
\(\mathcal{ML}(J)\) への所属が unit、二 hexagon、charming、onto、
ordered pentagon、reduction の全条件をちょうど表す。∎

特に \(c\) は pentagon-only correction ではない。解くべき条件は少なくとも

\[
\begin{cases}
72s+1\in(\mathbf Z/J_{\rm ord})^\times,\\
H_1(36s,\chi_{07}u_{07}c)=1,\\
H_2(36s,\chi_{07}u_{07}c)=1,\\
D_{\rm pap}(\chi_{07}u_{07}c)=1,\\
\text{charming, onto, exact reduction and all typing gates}
\end{cases}
\tag{4.3}
\]

を同時に満たすことである。

ある dihedral factor \(K^{(Q)}\) でも \((m,k)=(0,2)\) を保つ
constant-core subfibre は

\[
s=0,\qquad u_{07}c\in K^{(Q)}_{F_2}
\tag{4.4}
\]

を追加した部分集合である。この subfibre の生存は十分条件であるが、その死亡は
R07 fibre 全体の死亡を意味しない。

## 5. 全段 recursion

\[
J_1\ge J_2\ge\cdots
\tag{5.1}
\]

を \(\mathcal I_4(K2)\) の nested cofinal ladder とする。level \(n\) で

\[
b_n=[36s_n,\chi_{07}u_{07}c_n]\in\mathcal B_{J_n}(R07)
\tag{5.2}
\]

と書く。隣接 compatibility は

\[
s_{n+1}\equiv s_n
\pmod{J_{n,\rm ord}/36},\qquad
c_{n+1}\equiv c_n\pmod{J_{n,F_2}}.
\tag{5.3}
\]

従って代表を選べば

\[
s_{n+1}=s_n+t_{n+1}\frac{J_{n,\rm ord}}{36},
\qquad
c_{n+1}=c_nw_{n+1},
\tag{5.4}
\]

\[
w_{n+1}\in J_{n,F_2}/J_{n+1,F_2}.
\tag{5.5}
\]

word recursion は

\[
\boxed{
f_{n+1}=f_nw_{n+1}
=\chi_{07}u_{07}c_nw_{n+1}.
}
\tag{5.6}
\]

\((t_{n+1},w_{n+1})\) は v3 の ONE-STEP-REL、すなわち二 hexagon、
ordered pentagon と side gates の三 residual 系を同時に解く。
これが相対 dihedral 定理を explicit lift construction として使う正確な形である。

## 6. 極限と Ihara への出口

### 定理 6.1

次は同値である。

1. R07 が original \(\widehat{GT}\) から来る。
2. cofinal ladder 上で (5.2)--(5.3) を満たす compatible 列が存在する。
3. v3 の R07 relative obstruction tree が任意の深さまで非空である。

列が存在すれば cofinality により各 inverse-limit class は
\(\widehat{\mathbf Z}\) と \(\widehat F_2\) の元を定め、

\[
\widehat m=\varprojlim 36s_n,\qquad
c_\infty=\varprojlim c_n,\qquad
f_\infty=\chi_{07}u_{07}c_\infty.
\tag{6.1}
\]

このとき

\[
(\widehat m,f_\infty)\in\widehat{GT}
\tag{6.2}
\]

で、その K2 reduction は R07 である。

### 証明

有限 level の fibre は有限で、reduction を辺とする tree は有限分岐である。
任意深さの非空性から König の補題で compatible branch を得る。
各 defining relation は有限 quotient の連続な等式なので逆極限でも成立する。
ladder の cofinality と Main Line inverse-limit theorem により original
\(\widehat{GT}\) の元を得る。逆向きは \(\widehat{GT}\) の元を各 level へ
reduce すればよい。これは v2 定理 5.2 と v3 定理 7.1 の R07 specialization である。∎

row 36 は既存 classifier により arithmetic image の外である。従って
(6.1) の compatible 列を一つ構成できれば、その \(\widehat{GT}\) 元は
Galois--Ihara image から来ない。すなわち Ihara 非全射性の明示証人になる。

現在未証明なのはただし次の存在命題である。

\[
\boxed{
\exists\,(s_n,c_n)_{n\ge1}\ \text{satisfying (4.1) and (5.3)
on a cofinal ladder}.
}
\tag{6.3}
\]

有限段の一つの survivor、class-3 pentagon blindness、または BRUN-DEF だけでは
(6.3) は従わない。

## 7. なぜ最終 word は有限語一個ではないか

### 補題 7.1

\(1\ne f\in[F_2,F_2]\) を discrete free word とする。連続 endomorphism

\[
\widehat T_f:\widehat F_2\longrightarrow\widehat F_2,\qquad
x\longmapsto x,\qquad y\longmapsto f^{-1}yf
\tag{7.1}
\]

は automorphism ではない。

### 証明

automorphism と仮定する。discrete image
\(H=\langle x,f^{-1}yf\rangle\le F_2\) は \(\widehat F_2\) で稠密である。
\(H\) は有限生成であり、Hall の subgroup separability により \(F_2\) の
profinite topology で閉だから \(H=F_2\)。従って対応する discrete
endomorphism は automorphism である。

これは abelianization 上恒等なので
\(\operatorname{Out}(F_2)\cong GL_2(\mathbf Z)\) により inner である。
\(x\) を固定するので conjugator は \(x^n\)。よって

\[
f^{-1}yf=x^{-n}yx^n.
\]

二つの conjugator を比較すると \(fx^{-n}\in C_{F_2}(y)=\langle y\rangle\)、
従って \(f=y^ax^n\)。\(f\in[F_2,F_2]\) の abelianization は零なので
\(a=n=0\)、従って \(f=1\)。矛盾。∎

したがって非自明な \(\lambda=1\) R07 endpoint は、固定した有限語
\(\chi_{07}u_{07}\) だけでは終わらず、

\[
f_\infty=\chi_{07}u_{07}c_1w_2w_3\cdots
\]

という真に副有限な compatible infinite product でなければならない。

## 8. 現在の裁定

\[
\begin{array}{ll}
\text{R07 literal core} & \text{paper proof},\\
\text{R40 literal core at level 36} & \text{paper proof},\\
\text{R07 constant dihedral core over }36\mid Q & \text{paper proof},\\
\text{K2 exact R07 word and 48-fibre} & \text{cross-checked},\\
\text{core-preserving recursion} & \text{paper proof},\\
\text{compatible cofinal correction sequence} & \text{OPEN},\\
\text{Ihara counterexample} & \text{NOT YET ESTABLISHED}.
\end{array}
\tag{8.1}
\]

次の最小の高情報量課題は、R07 exact word の joint residual を独立に固定し、
class 3 を繰り返さず、最初の typed K2-compatible class-4 window で
\(\mathcal Z_J^{07}\) を完全列挙することである。

## 9. ローカル依存

- sol/proof_relative_dihedral_b3_and_b4_small_window_v2.md
- sol/proof_relative_dihedral_b3_and_b4_small_window_v3.md
- sol/sol_reply_159_iv.md, especially section 23.11
- docs/week1-定義ノート.md
- ordinary receipt
  ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json

