# R07 constant-core 相対 lift — 明示逆極限構成と Ihara 判定（紙上証明 v4）

作成: Sol / 2026-08-25  
状態: **paper-proof candidate**（Lean 未形式化、`verified=false`）

本稿は `sol/proof_relative_dihedral_b3_and_b4_small_window_v2.md` の
literal commutator section と、同 v3 の one-step obstruction を統合する。
v3 で (y^\nu x^{-\nu}w) の中へ吸収されて見えなくなった

\[
\chi_n(m,k)=[x,y]^A[y,z]^B
\]

を、以後すべての補正の左端に固定する。結論は次の三点である。

1. R07 では
   \[
   \boxed{\chi_{07}=[x,y][y,z]^{-1}}
   \]
   が、(m=0,k=2) を保つ全標準 dihedral refinement で**文字通り同じ語**になる。
2. K2 の既知語 (f_{07}) は
   \[
   f_{07}=\chi_{07}u_{07}
   \]
   と完全に明示でき、その後の全 B4 refinement は
   \[
   f_n=\chi_{07}u_{07}c_n
   \]
   という core-preserving recursion になる。(c_n) は pentagon だけでなく、二 hexagon と
   全 side gate を同時に直す **joint correction** である。
3. compatible な (c_n) が cofinal に構成できれば、その極限は row 36 を像に持つ
   (widehat{GT}) 元であり、row 36 の既知の非算術性から Ihara 非全射性の証人になる。
   ただし、その compatible correction 列の存在はまだ証明していない。

したがって本稿は counterexample の宣言ではない。明示核を失わずに、反例までに残る一つの
存在命題を正確な再帰式へ落とすものである。

---

## 1. 規約と固定データ

交換子は paper 規約

\[
[a,b]=aba^{-1}b^{-1},\qquad z=y^{-1}x^{-1}
\tag{1.1}
\]

とする。(K2) は `sol/sol_reply_159_iv.md` §23.11 で命名された最初の ordinary strict rung で、

\[
K2=K1\cap\ker(\exp_{B_3}\bmod3),\qquad K2_{\rm ord}=36,
\tag{1.2}
\]

([K1:K2]=3)、(K2^\diamond=K2) である。固定 zero-based row 36 の K2 fibre は完全 48 点で、
ちょうど R07, R40 の二点が B3 charming/onto/hexagon を通ることが cross-checked である。

R07 の exact signed word（(1=x,2=y)、paper 左から右順）は

\[
\begin{split}
W_{07}=(&1,1,1,1,-2,-2,-2,-2,-1,2,-1,-1,-2,-1,-1,2,\\
       &-1,-1,-2,-1,-1,-2,-1,-1,2,-1,1,2,1,1,-2,1,\\
       &-1,-2,-1,-1,2,-1).
\end{split}
\tag{1.3}
\]

その SHA-256 は

```text
6bd02922d1ccaf41323d68167269bc8d7087d11aacbcf206df2a933a3b32aa00
```

であり、immutable receipt
`ci/ordinary_idx3_artifacts_32682548731/d972_rung_ordinary_idx3_producer_receipt_v2_20260824.json`
に固定されている。以下 (f_{07}\in F_2) をこの語とする。

---

## 2. constant dihedral core

### 定理 2.1（R07-CONST-CORE）

(Q) を 36 の倍数とし、標準写像により (K^{(Q)}\le K^{(36)}) となる dihedral refinement とする。
Theorem 4.3 の parameter を

\[
m_Q=0,\qquad k_Q=2
\tag{2.1}
\]

と取る。このとき (a_Q(0,2)\in GT(K^{(Q)})) は admissible で、定理 4.2 の literal section は

\[
\boxed{\chi_Q(0,2)=\chi_{07}=[x,y][y,z]^{-1}}
\tag{2.2}
\]

となる。特に (Q'\) が (Q) を refining しても section word 自身は変わらない。

#### 証明

(36\mid Q) だから

\[
d_Q=\operatorname{ord}(r^2)=Q/2
\]

は偶数である。(m_Q=0) なら

\[
\kappa(m_Q)=0,\qquad t_Q=\kappa(m_Q)/2=0.
\]

(k_Q=2\equiv t_Q\pmod2) なので parity gate を通る。定理 4.2 の偶数場合の式は

\[
A_Q=\frac{k_Q-t_Q}{2}=1,
\qquad
B_Q=-\frac{k_Q+t_Q}{2}=-1.
\]

従って (2.2) を得る。(m,k,A,B) の四値は refinement に依存しないので literal word も不変である。∎

### 注 2.2（R40 との非対称）

R40 でも (m=18,k=11) を保てる範囲では

\[
\chi_{40}=[x,y]^{10}[y,z]^{-1}
\]

が一定である。しかし (2m+1=37) なので、37-primary refinement では (m=18) を固定すると unit gate を失う。
R07 は (2m+1=1) で全 prime に対して unit であり、この問題がない。従って constant-core 反例探索では
R07 を第一枝とするのが論理的に強い。R07 枝の死亡は R40 または別の (m,k)-digit 枝を殺さない。

---

## 3. K2 語の三層分解

### 定義 3.1（mixed B3 correction）

\[
\boxed{u_{07}:=\chi_{07}^{-1}f_{07}\in F_2.}
\tag{3.1}
\]

これは (1.3) と (2.2) から literal に完全明示された語であり、定義から

\[
\boxed{f_{07}=\chi_{07}u_{07}}
\tag{3.2}
\]

が自由群で厳密に成立する。

### 補題 3.2（(u_{07}) の住所）

\[
u_{07}\in K^{(36)}_{F_2}.
\tag{3.3}
\]

また (K^{(36)}_{F_2}/K2_{F_2}) におけるその class は、R07 の非 dihedral marked components を
指定値へ合わせる class である。直積 pin の下でこの class は一意であるが、(F_2) の literal representative の
一意性は主張しない。

#### 証明

(f_{07}) と (chi_{07}) はいずれも (K^{(36)}) 上で

\[
(r^4,r^{-4},1)=(4,32,0)
\]

を持つ。従って比 (chi_{07}^{-1}f_{07}) は dihedral kernel に入る。残りは
(F_2/K2_{F_2}\cong G_{36}\times PSL(2,8)\times C_3) という既存 marked direct-product pin と、
R07 の凍結座標から従う。∎

ここで三層を混同してはならない。

\[
\boxed{
\underbrace{\chi_{07}}_{\text{pure dihedral core}}
\underbrace{u_{07}}_{\text{K2 mixed B3 correction}}
\underbrace{c}_{\text{further joint B3/B4 correction}}.}
\tag{3.4}
\]

最後の (c) は「pentagon だけを直す語」ではない。refinement で新しく見える二 hexagon、charming、onto、
integer/unit、五 coface と pentagon を同時に通す語である。

---

## 4. 各 B4 小窓の core-preserving parameterization

(J\in\mathcal I_4(K2)) とし

\[
J_{F_2}:=J_3\cap F_2.
\]

### 定理 4.1（CORE-FIBRE-07）

R07 の B4 component fibre は、次の有限集合と全単射である。

\[
\mathcal Z_J^{07}:=
\left\{
(s,\bar c)\in
\mathbf Z/(J_{\rm ord}/36)\mathbf Z\times K2_{F_2}/J_{F_2}:
[36s,\chi_{07}u_{07}c]\in\mathcal{ML}(J)
\right\}.
\tag{4.1}
\]

すなわち

\[
\boxed{\mathcal Z_J^{07}\ \xrightarrow{\sim}\ \mathcal B_J(R07),
\qquad(s,\bar c)\mapsto[36s,\chi_{07}u_{07}c].}
\tag{4.2}
\]

左辺の membership は、代表 (c) に対し次を同時に課す。

1. (2(36s)+1) の unit 条件。
2. 二つの literal hexagon residual が 1。
3. charming、onto、代表独立性その他の side gates。
4. ordered pentagon residual
   \[
   D(\chi_{07}u_{07}c)=1\quad\text{in }PB_4/J.
   \tag{4.3}
   \]
5. K2 への reduction が R07。

#### 証明

v2 定理 6.1 の finite component parameterization を (N=K2)、(m=0)、
(f=f_{07}=\chi_{07}u_{07})、(K2_{\rm ord}=36) に適用する。integer 差は 36 の倍数、word 差は
(K2_{F_2}) の元であり、それぞれ表示された剰余類で一意である。残る条件は
(\mathcal{ML}(J)) の定義そのものなので (4.2) を得る。∎

### constant-((m,k)=(0,2)) subfibre

さらに (K^{(Q)}) を同時に見るとき、

\[
u_{07}c\in K^{(Q)}_{F_2}
\tag{4.4}
\]

を課した部分集合を (mathcal Z_{J,Q}^{07,\mathrm{const}}) と書く。(4.4) は
(\chi_{07}u_{07}c) の (K^{(Q)})-dihedral image を (2.2) に固定する条件である。
この部分 fibre の cofinal survival は Ihara 反例の**十分条件**だが、その死亡は R07 fibre 全体の死亡ではない。

---

## 5. 明示 correction recursion

(J_1\ge J_2\ge\cdots) を (mathcal I_4(K2)) の nested cofinal ladder とする。
各 level で

\[
b_n=[m_n,f_n]in\mathcal B_{J_n}(R07)
\tag{5.1}
\]

を取る。

### 定理 5.1（CORE-RDL-REC）

compatible な列 (b_{n+1}\mapsto b_n) は、一意な剰余類列

\[
s_n\in\mathbf Z/(J_{n,\rm ord}/36)\mathbf Z,
\qquad
c_n\in K2_{F_2}/J_{n,F_2}
\tag{5.2}
\]

で

\[
m_n=36s_n,qquad f_n=\chi_{07}u_{07}c_n,
\tag{5.3}
\]

\[
s_{n+1}\equiv s_n\pmod{J_{n,\rm ord}/36},
\qquad
c_{n+1}\equiv c_n\pmod{J_{n,F_2}}
\tag{5.4}
\]

と書ける。さらに代表を逐次選べば

\[
c_{n+1}=c_nw_{n+1},qquad
w_{n+1}\in J_{n,F_2}/J_{n+1,F_2},
\tag{5.5}
\]

\[
m_{n+1}=m_n+t_{n+1}J_{n,\rm ord}
\tag{5.6}
\]

となる。((t_{n+1},w_{n+1})) は、現在の (f_n) に対する ONE-STEP-REL の三残差

\[
\rho_1(t,w)=1,qquad \rho_2(t,w)=1,qquad \rho_P(t,w)=1
\tag{5.7}
\]

と全 side gate を同時に解く。従って全段の explicit word recursion は

\[
\boxed{
f_{n+1}=f_nw_{n+1}
=\chi_{07}u_{07}c_nw_{n+1}.}
\tag{5.8}
\]

#### 証明

各 level の表示と一意性は定理 4.1。reduction compatibility は integer と word の二成分でそれぞれ
(5.4) と同値である。word の差を (w_{n+1}) と置けば (5.5)、integer の差を書けば (5.6) を得る。
fine pair が (mathcal{ML}(J_{n+1})) に入る条件は、v3 定理 4.1 の二 hexagon と pentagon の三 residual、
および admissible side gates の同時消滅と同値である。∎

### 注 5.2（「明示」の正確な意味）

各有限段で (5.7) の解を exact finite certificate として一つ選べば、(5.8) は自由群語として完全に明示的である。
ただし各段に解があること、また選んだ枝が将来も延長することは別の存在命題である。abelian chief 段では
actual typing、FC-13′、FC-14、FC-15 が閉じれば既存の

\[
w_{n+1}=-\Sigma\beta_n
\]

が閉形式 selector になる。非可換 chief 段では現時点で residual-specific な `NA-EX` が必要である。

---

## 6. 極限語と counterexample certificate

### 定理 6.1（EXPLICIT-LIMIT-07）

定理 5.1 の compatible 列が全 (n) で存在するとする。このとき (5.4) は逆極限元

\[
\widehat m=\varprojlim m_n\in\widehat{\mathbf Z},
\qquad
c_\infty=\varprojlim c_n\in\overline{K2_{F_2}}\subset\widehat F_2
\tag{6.1}
\]

を定め、

\[
\boxed{f_\infty=\chi_{07}u_{07}c_\infty\in\widehat F_2}
\tag{6.2}
\]

と置ける。全 (J_n) で defining relations が成立するため、cofinality と Main Line inverse-limit theorem により

\[
(\widehat m,f_\infty)\in\widehat{GT}
\tag{6.3}
\]

であり、その K2 reduction は R07 である。逆に R07 を像に持つ任意の (widehat{GT}) 元は、任意の
nested cofinal ladder 上で (5.2)--(5.4) の列を与える。

#### 証明

(5.4) が二つの inverse system における compatible class を与えるので (6.1) が存在する。
各 (J_n) における (6.2) の像は (5.3) であり、二 hexagon、pentagon、unit、charming、onto を全て満たす。
これらは連続な有限商等式なので逆極限でも成立する。ladder は cofinal だから 2008.00066 Theorem 3.8 の
Main Line 極限を与え、original (widehat{GT}) の元になる。逆向きはその元を各 (J_n) へ還元し、
定理 4.1 の一意表示を使う。∎

### 系 6.2（λ=1 constant branch）

全段で

\[
s_n=0
\tag{6.4}
\]

を選べれば (widehat m=0)、従って cyclotomic parameter は

\[
\lambda=2\widehat m+1=1.
\tag{6.5}
\]

さらに (4.4) を cofinal な全 dihedral (Q) で課せば、その pure dihedral digit は常に
((m,k)=(0,2))、core は常に (chi_{07}) である。

---

## 7. なぜ一個の有限語では終わらないか

### 定理 7.1（NO-DISCRETE-ENDPOINT）

(1\ne f\in[F_2,F_2]) を discrete free word とする。連続写像

\[
\widehat T_f:\widehat F_2\longrightarrow\widehat F_2,
\qquad
x\longmapsto x,quad y\longmapsto f^{-1}yf
\tag{7.1}
\]

は automorphism ではない。従って (lambda=1) の非自明 R07 lift の最終 word は一個の discrete word ではなく、
真に副有限な極限 (6.2) でなければならない。

#### 証明

(T_f:F_2\to F_2) を同じ式の discrete endomorphism とする。もし (widehat T_f) が全射なら、
(T_f(F_2)) は (widehat F_2) で稠密である。これは二元生成部分群なので、Hall の subgroup separability により
(F_2) の profinite topology で閉である。従って (T_f(F_2)=F_2)、すなわち (T_f) は automorphism である。

(T_f) は abelianization 上恒等なので、古典同型

\[
\operatorname{Out}(F_2)\cong GL_2(\mathbf Z)
\]

により inner automorphism である。(T_f(x)=x) だから conjugating element は
(C_{F_2}(x)=\langle x\rangle) に属し、ある (n\in\mathbf Z) に対し

\[
f^{-1}yf=x^{-n}yx^n.
\]

従って (fx^{-n}\in C_{F_2}(y)=\langle y\rangle)、すなわち (f=y^ax^n) である。
(f\in[F_2,F_2]) の abelianization は 0 なので (a=n=0)、よって (f=1)。仮定に反する。∎

この定理は (chi_{07}) や (f_{07}) の価値を否定しない。両者は (6.2) の最初の有限桁を固定する。
否定されるのは「この一語をそのまま全商で使えば終わる」という読みだけである。

---

## 8. 低次数で見える R07 の利点と限界

(w=[x,y])、(p=[w,x])、(q_3=[w,y]) とする。paper の (	au:x\mapsto y,y\mapsto z) に対し、
既存の Hall 計算は

\[
\tau(w)=[y,z]\equiv wp^{-1}\pmod{\gamma_4(F_2)}
\tag{8.1}
\]

を与える。従って

\[
\boxed{\chi_{07}=w\tau(w)^{-1}\in\gamma_3(F_2),qquad
\chi_{07}\equiv p\pmod{\gamma_4(F_2)}.}
\tag{8.2}
\]

一方

\[
\chi_{40}=w^{10}\tau(w)^{-1}\equiv w^9\pmod{\gamma_3(F_2)}.
\tag{8.3}
\]

従って R07 core は次数 2 が相殺して次数 3 から始まるが、R40 core は既に次数 2 を持つ。
これは R07 constant branch を先に攻める第二の理由である。

(lambda=1) の第一 hexagon を次数 3 で線型化すると、

\[
a,p+b,q_3\quad\text{が許されるための必要条件は}\quad a=b
\tag{8.4}
\]

である。従って (chi_{07}) 単独の先頭項 (p) はまだ hexagon 解ではなく、(u_{07}c_\infty) が
不足する (q_3) 方向と高次 BCH 項を供給しなければならない。これは「core が答えそのもの」ではなく
「補正を測る基準 section」であることを具体化する。

既存 `docs/notes/hs_prop7_translation_v1.md` の graded 診断は、pentagon が次数 3 では
hexagon 解方向を区別せず、最初の識別候補は次数 4 であるとする。同ノートの universal rank 部分は
paper/candidate 格であり、本稿の counterexample 証明には数えない。ただし固定 row 36 の p=2,p=3
class-3 fibre で全 actual survivor の literal defect が 1 だった cross-check と整合する。
ゆえに次に高情報なのは同じ class-3 canary の反復ではなく、R07/K2 に型付けされた class-4 joint fibre である。

---

## 9. Ihara 反例への十分条件

固定 972 roof の算術像は明示的に

\[
A_{\rm arith}\subset X,qquad |A_{\rm arith}|=324,
\]

\[
\Omega=X\setminus A_{\rm arith}
=\{(m,k,\pi):\phi_m(\pi)\ne\lambda_m(k\bmod3)\},
\qquad |\Omega|=648
\tag{9.1}
\]

と分類され、zero-based row 36 は (Omega) に属する。R07 はその row 36 の K2 lift である。

### 定理 9.1（R07-IHARA-CERT）

次のいずれかが成立すれば Ihara 写像は非全射である。

1. ある nested cofinal ladder 上で定理 5.1 の compatible correction 列が全段存在する。
2. 特に、(lambda=1,k=2) を固定した constant subfibre
   (mathcal Z_{J_n,Q_n}^{07,\mathrm{const}}) に compatible な全段列が存在する。

その証人は (6.2) の pair である。

#### 証明

定理 6.1 により pair は original (widehat{GT}) の元で、その K2 image は R07、さらに roof image は
row 36 である。もしこの元が Ihara 像に入れば、全 finite reduction は算術像へ入る。しかし row 36 は
(9.1) により算術像の外である。矛盾。従ってこの (widehat{GT}) 元は (G_{\mathbf Q}) から来ず、
Ihara 写像は非全射である。∎

---

## 10. 現在の停止境界

証明済み／cross-checked の入力は次である。

- (chi_{07}=[x,y][y,z]^{-1}) と R07 dihedral 座標: 紙上証明。
- (m=0,k=2) における constant-core 定理 2.1: 本稿の紙上証明。
- K2 の完全 48-fibre と R07/R40 二点: cross-checked、Lean 未検証。
- R07 exact word と (u_{07}=\chi_{07}^{-1}f_{07}): immutable receipt に基づく literal 定義。
- core-preserving finite fibre、recursion、inverse-limit criterion: 紙上証明。
- row 36 の非算術 membership と 648 classifier:既存紙上／有限台帳。

未証明なのは一つの存在主張である。

\[
\boxed{
\exists\ (s_n,c_n)_{n\ge1}\text{ satisfying (4.1), (5.4) on a cofinal ladder}.}
\tag{10.1}
\]

constant branch ではさらに (s_n=0) と (4.4) を課す。BRUN-DEF は各 pentagon defect の住所を
Brunnian subgroup に局在させるが、(10.1) の joint correction を供給しない。abelian chief の条件付き
UU selector と nonabelian `NA-EX` が、(10.1) を実際に一段ずつ閉じる場所である。

したがって現時点の正確な結論は

```text
R07_CONSTANT_DIHEDRAL_CORE              = PROVED (paper)
R07_K2_B3_LIFT                          = CROSS_CHECKED
CORE_PRESERVING_ALL_STAGE_RECURSION     = PROVED (paper)
R07_COFINAL_CORRECTION_SEQUENCE         = OPEN
IHARA_COUNTEREXAMPLE                    = NOT YET ESTABLISHED
```

である。次の有限仕事は `sol/luna_task_161_r07_exact_residual_class4.md` に切り出した。

---

## 11. 依存したローカル正本

- `sol/proof_relative_dihedral_b3_and_b4_small_window_v2.md` §§4--7, 9。
- `sol/proof_relative_dihedral_b3_and_b4_small_window_v3.md` §§4--7, 9。
- `sol/luna_reply_159o_ordinary_idx3_crosscheck_v1.md`。
- `sol/luna_reply_159o_row36_checker_p2_derivation_v4.md`。
- `sol/luna_reply_159o_row36_checker_p3_outcome_v3.md`。
- `docs/notes/nonabelian_chief_attack_v1.md`。
- `docs/notes/uniform_universal_screening_v2.md`。
- `docs/notes/hs_prop7_translation_v1.md`（graded 診断の格を限定して使用）。
- `docs/week4-E2作戦_v1.md`（(8.1) の Hall 計算）。
- `sol/sol_reply_159_iv.md` §23.8--§23.11。
