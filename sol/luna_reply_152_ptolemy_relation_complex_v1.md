# 152: Ptolemy relation complex と B4 typed-chief correction

## 結論（先に判定）

Lochak--Schneps の universal Ptolemy groupoid の local group は、

\[
 P=\langle a,b\mid a^4,b^3,(ab)^5,[bab,a^2bab a^2],
 [bab,a^2ba^2bab a^2b^2a^2]\rangle .
\tag{P}
\]

（積の空白は省略可能）である。ここで $P\simeq T$（Thompson の circle group）で
ある。しかしこの presentation の Fox complex は **untyped な一対象の local group の
複体**であって、PaB の associator/braiding の typed な図式 A.13--A.15 の複体では
ない。従って、現在の B4 roof の pentagon/hexagon 残差がこの複体の一つの
2-cochain である、または一つの (f)-補正で一括消去できる、という同一視はまだ
成立していない。

厳密な有限 chief module $V$（可換 chief factor、左 $Q$-加群）に限れば、
一つの $f$-補正 $v$ の効果は、下記の明示的な有限線形写像
\(
 D_f:V\longrightarrow V^5,
 v\longmapsto(A_i v)_{i=0}^4
\)
である。実際の typed roof 残差 $\varepsilon$ が一つの $f$-補正で消える必要十分条件は
$\varepsilon\in\operatorname {im}D_f$（符号 convention により
$-\varepsilon\in\operatorname {im}D_f$）である。
これは有限 A obstruction を作り得るが、typed coface、onto、target/ker、isolated
の意味付けが閉じるまでは B4 の A 証明とは呼べない。

## 1. Lochak--Schneps の presentation と Fox complex

### 1.1 relator の正確な読み

論文の定理1は、(\alpha,\beta) を elementary move と arrow move として
\[
 \alpha^4,\quad \beta^3,\quad (\alpha\beta)^5,
 \quad[\beta\alpha\beta,\alpha^2\beta\alpha\beta\alpha^2],
 \quad[\beta\alpha\beta,
       \alpha^2\beta\alpha^2\beta\alpha\beta\alpha^2\beta^2\alpha^2]
 \tag{1}
\]
を掲げる。ここでは $a=\alpha,b=\beta$ と書いた。これは
`C:\Users\81905\Desktop\文献リスト\LochakSch.pdf` の画像 p.5（印刷 p.329）で
照合した（同ページの本文はこの群を Thompson group と同型にする証明へ続く）。
二つの最後の relator は、$U=bab$、
\[
 V_1=a^2bab a^2,
 \qquad V_2=a^2ba^2bab a^2b^2a^2
\]
と置けば $[U,V_1],[U,V_2]$ である。

群環 \(\Lambda=\mathbb Z[P]\) 上の左自由鎖複体を取る：
\[
 C_2=\Lambda^5\xrightarrow {d_2}C_1=\Lambda^2
 \xrightarrow {d_1}C_0=\Lambda,
\]
\[
 d_1(e_a)=(a-1)e_0,\qquad d_1(e_b)=(b-1)e_0,
\]
\[
 d_2(e_i)=\partial_a r_i\,e_a+\partial_b r_i\,e_b,
 \quad (r_0,r_1,r_2,r_3,r_4)=
 (a^4,b^3,(ab)^5,[U,V_1],[U,V_2]).
 \tag{2}
\]
Fox の identity
\[
 \partial_a r\,(a-1)+\partial_b r\,(b-1)=r-1
\]
により (d_1d_2=0) である。これは presentation 2-complex の複体であり、
これだけで (P) の全群コホモロジーの resolution だと解釈してはいけない（3-cell
以上の syzygy が別途必要）。

### 1.2 有限係数での全行

有限 quotient $\rho:P\to Q$ と左 $Q$-加群 $V$ を固定し、Fox 行を
$A_i=\rho(\partial_a r_i)$, $B_i=\rho(\partial_b r_i)$ と書く。
なお $P\simeq T$ は simple なので、ここでの「有限 quotient」を literal に
取ると $Q=1$ しかない（Lochak--Schneps の序論 p.326 も、Ptolemy group が
Thompson group と同型で simple、従って profinite completion が trivial になる点を
明記する）。非自明な B4 finite quotient をここへ入れるには、$P$ の quotient と
してではなく、PB4/PB3 の typed coefficient system と chain map を別に与えなければ
ならない。
すると
\[
 C^0=V\xrightarrow{\delta^0}C^1=V^2
 \xrightarrow{\delta^1}C^2=V^5,
\]
\[
\delta^0(t)=((a-1)t,(b-1)t),
 \qquad
 \delta^1(x,y)=(A_i x+B_i y)_{i=0}^4. 
 \tag{3}
\]
これは prefix Fox 微分をそのまま左から作用させる convention である。右加群を使う
場合は全係数を involution で反転した複体に移す必要がある。
実際、$ (\delta^1\delta^0(t))_i=
 [A_i(a-1)+B_i(b-1)]t=0 $ であり、
ここで係数を右へ置くことはしていない。

基本三行は
\[
\begin{array}{c|cc}
 i&A_i&B_i\\ \hline
0&1+a+a^2+a^3&0\\
1&0&1+b+b^2\\
2&\displaystyle\sum_{k=0}^4(ab)^k&
  \displaystyle\sum_{k=0}^4(ab)^k a.
\end{array}
\tag{4}
\]
特に literal な finite quotient (Q=1) では作用が自明であり、augmentation を取ると
一つの (f)-slot の行は
\[
 D_f(v)=(4v,\,0,\,5v,\,0,\,0).
 \tag{4'}
\]
従って universal Ptolemy group の finite quotientだけから、二つの commutator row や
typed B4 hexagon を吸収することはできない。
最後の二行は、正の word $w$ に対して
\[
 P_x(w):=\partial_xw=\sum_{j:\,w_j=x}w_1\cdots w_{j-1}
\]
と置けば完全に（かつ有限に）
\[
 \begin{aligned}
 A_3&=(1-UV_1U^{-1})P_a(U)+(U-[U,V_1])P_a(V_1),\\
 B_3&=(1-UV_1U^{-1})P_b(U)+(U-[U,V_1])P_b(V_1),\\
 A_4&=(1-UV_2U^{-1})P_a(U)+(U-[U,V_2])P_a(V_2),\\
 B_4&=(1-UV_2U^{-1})P_b(U)+(U-[U,V_2])P_b(V_2).
 \end{aligned}
 \tag{5}
\]
である。$Q$ が (P) の quotient なら $[U,V_j]=1$ なので、例えば
\[
 A_3=(1-V_1)P_a(U)+(U-1)P_a(V_1),
 \quad B_3=(1-V_1)P_b(U)+(U-1)P_b(V_1),
 \tag{6}
\]
および $V_1$ を $V_2$ に替えた式が得られる。必要な prefix は
\[
 P_a(U)=b,\quad P_b(U)=1+ba,
\]
\[
 P_a(V_1)=1+a+a^2b+a^2bab+a^2baba,
 \quad P_b(V_1)=a^2+a^2ba,
\]
これらの (P_x(V_2)) は (5) の prefix-sum 定義で読む（例えば
\(P_b(V_2)=a^2+a^2ba^2+a^2ba^2ba+a^2ba^2bab a^2+a^2ba^2baba^2b\)）。
巨大な展開を使わず word を左から走査すれば再現できる。この prefix-sum 式が
exact finite-coefficient row である。

## 2. 一つの (f)-補正が作る residual

「$f$ だけを補正する」をこの untyped complex で正確に表すなら、$C^1=V^2$ の
補正を $(v,0)$ に制限することである。従って
\[
 D_f(v)=\delta^1(v,0)=(A_i v)_{i=0}^4,
 \tag{7}
\]
左加群 convention では各項を $A_i v$ と読む。一般の補正 $(x,y)$ なら第 $i$
residual は $A_i x+B_i y$ である。

したがって、既に評価された residual vector $\varepsilon\in V^5$ を一つの
$f$-補正で消せる条件は
\[
 \exists v\in V:\quad \varepsilon+D_f(v)=0,
 \quad\text{すなわち}\quad -\varepsilon\in\operatorname{im}D_f.
 \tag{8}
\]
特に、(f)-slot を固定する場合は beta-cube 行 (i=1) の residual は変えられない。
この行が自動的に 0 であることは、単一補正の前提条件である。

## 3. PaB の A.13--A.15 と「一つの cochain」か

2008.00066 の画像 p.47 は pentagon A.13 と最初の hexagon A.14、p.48 は二つ目の
hexagon A.15 と Theorem A.1 を載せる。そこでは $\alpha$ は
$(12)3\to1(23)$、$\beta$ は PaB(2) の braiding であり、各矢印は source と
target を持つ。Theorem A.1 は「PaB は $\alpha,\beta$ と A.13--A.15 で生成・関係が
尽くされる」と言うが、これは (P) の $a,b$ を単純に置換する主張ではない。

従って現在の回答は次の通りである。

1. **無条件には no/UNKNOWN。** A.13--A.15 の三つの path-difference は raw には
   異なる typed Hom-set の元であり、共通の $V$ の $C^2=V^5$ の元ではない。
2. 各 object に finite $Q$-module を付け、選んだ base paths で全 source/target を
   同じ $V$ に輸送し、A.18 の五 coface map がその輸送と可換し、さらに全 3-cell
   syzygy を満たすならば、三 residual は typed $C^2_{\rm roof}$ の cocycle
   \(\varepsilon=(\varepsilon_{\rm pent},\varepsilon_{\rm hex1},
   \varepsilon_{\rm hex2})\) になる。この追加構造の下でのみ (8) 型の判定をしてよい。
3. その typed complex から untyped (P) complex への chain map（特に A.13--A.15
   の三行を (1) の五行へ送る map）を明示しない限り、Fox の (D_f) は B4 roof の
   differential ではない。

特に A.18 は PB3 から PB4 への五つの coface homomorphism を指定する。画像 p.49 の
全行は
\[
\begin{array}{c|ccc}
\phi&x_{12}&x_{23}&x_{13}\\ \hline
\phi_{123}&x_{12}&x_{23}&x_{13}\\
\phi_{234}&x_{23}&x_{34}&x_{24}\\
\phi_{12,3,4}&x_{13}x_{23}&x_{34}&x_{14}x_{24}\\
\phi_{1,23,4}&x_{12}x_{13}&x_{24}x_{34}&x_{14}\\
\phi_{1,2,34}&x_{12}&x_{23}x_{24}&x_{13}x_{14}
\end{array}
\tag{A.18-table}
\]
である。これは「五個の同じ raw word」ではなく、source/target と coface ごとの置換を
指定するデータである。
現行の監査 `sol/luna_reply_152_b4_158_a18_paperproof.md` でも、raw A.18 block と
current rho block の項別一致は FAIL、normal-closure bridge は UNKNOWN とされている。
従って現時点で「実際の三 residual は (P) の一つの cochain」とは判定しない。

## 4. Thompson (T) の cohomology と universal contraction

Lochak--Schneps p.5--6 の $P\simeq T$ は local presentation の同型を与える。
しかし、五 relator の 2-complex だけは $K(T,1)$ の full resolution ではない。
さらに Ghys--Sergiescu は
\[
 H^2(T;\mathbb Z)\simeq\mathbb Z^2
\]
（Euler class ともう一つの class）を計算している。原論文は
[Ghys--Sergiescu, Comment. Math. Helv. 62 (1987), pp.185--239](https://www.e-periodica.ch/cntmng?pid=com-001%3A1987%3A62%3A%3A15)
であり、後続文献にもこの (H^2) の記述がある。

従って、全 (T)-係数・全 cocycle に対する chain-level universal contraction
（全ての 2-class を一つの universal 1-correction で消すもの）は存在しない。
もっと弱い「現在の typed roof residual の部分空間だけが消える」ことは、この
非消滅から否定されない。逆に、(H^2(T)) の非消滅だけから current B4 の obstruction
を得ることもできない。

## 5. typed roof/module で vanishing を強制する正確な条件

有限 chief factor $V=H/K$ が可換で、$Q=B_4/K$ の typed local system
\(\mathcal V\) が与えられたとする。次の条件は「一つの $f$-補正で全 row を直せる」
ことの正確な有限版である。

* A.13--A.15 と五 coface の全 path を base object へ輸送した residual map
  \(\iota:E_{\rm roof}\to C^2_{\rm typed}\) が定義される。
* coface/reversal/operadic composition の全 syzygy を含む typed $C^3$ があり、
  \(\iota(E_{\rm roof})\subseteq Z^2_{\rm typed}\) である。
* $f$-slot の inclusion $j_f:V\to C^1_{\rm typed}$ が固定され、
  $D_{f,\rm typed}=\delta^1j_f$ とする。
* 全 relevant residual について
  \[
  \iota(E_{\rm roof})\subseteq \operatorname{im}D_{f,\rm typed}.
  \tag{9}
  \]
  （個別の residual なら、その residual が image に入ることだけでよい。）

(9) は必要十分条件で、単なる $H^2_{\rm typed}=0$ より強い。後者は二つの
generator slot の補正を許すが、ここでは一つの $f$-slot しか許していないためである。
例えば coefficient ring 上で $|Q|$ が unit であり、typed complex が induced
projective module の直和因子なら averaging により typed $H^{>0}$ が消えることは
あるが、それだけでは (9) や onto な (f)-slot restriction は出ない。現行 B4 の
chief ledger に必要なのは、まさにこの restriction の split/onto 証明と、五 coface
の semantic map である。

## 6. 非零 obstruction と有限 A certificate

固定した有限 $Q,V$ で (8) が失敗し、例えば有限体上の線形汎関数
\(\lambda:V^5\to k\) が
\[
 \lambda\circ D_f=0,\qquad \lambda(\varepsilon)\ne0
 \tag{10}
\]
を満たせば、\([\varepsilon]\ne0\) in (\operatorname{coker}D_f) という完全な
有限 obstruction receipt になる。これは $f$-correction 不可能性の A 候補である。

ただし A certificate と呼ぶためには少なくとも、(i) $Q$ が本当に対象の
finite $B_4/PB_4$ quotient であること、(ii) $\varepsilon$ が raw untyped word
ではなく A.13--A.15 と A.18 の typed path difference の評価であること、
(iii) module action と chief factor の quotient/extension map が exact であること、
(iv) 必要な onto/isolated（または A を主張する局所版なら、その代替となる target
kernel）条件が receipt に含まれること、が必要である。current ledger は A.18
termwise bridge と global semantic/onto/isolated closure をまだ持たないので、
(10) の実行結果がない現段階で A/B のいずれも宣言しない。

## 出典と SHA256

* Pierre Lochak--Leila Schneps, *The universal Ptolemy--Teichmüller groupoid*,
  user Desktop copy `C:\Users\81905\Desktop\文献リスト\LochakSch.pdf`, image p.5 (printed p.329),
  定理1: SHA256 `84FCA633D0DE1DFF6BD06BBCA245B617DF93F6312C4546C1A2FDB172EA3A842A`.
* V. Dolgushev et al., *What are GT-shadows?*, `papers/2008.00066-what-are-gt-shadows.pdf`,
  images pp.47--49 for A.13--A.18 and Theorem A.1:
  SHA256 `C44EBA890F83C1AC84A44A5B52FD5C6849250B242331D7EAAFF9DD983167FB33`.
* Local extraction note `docs/notes/b4_original_gtshadows_extraction_v1.md`:
  SHA256 `6FC76743D984900C0A73E6E811F330D75531462A8125791E1A97F85A0B8BD292`.
* Current A.18 paper audit `sol/luna_reply_152_b4_158_a18_paperproof.md`:
  SHA256 `A398253FA5851BA2522724D0746C35A9ABF48AC0883836E2258044AB9B70D45E`.

**判定:** `FOX_COMPLEX_EXACT_FOR_UNTYPED_PTOLEMY_PRESENTATION`; 
`TYPED_A13_A15_SINGLE_COCHAIN=UNKNOWN`; `UNIVERSAL_CONTRACTION=NO`（full (T) coefficients）;
`CURRENT_B4_A_CERTIFICATE=NOT_CLAIMED`.
