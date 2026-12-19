# 訂正版 158: A.18 coface と current `rho` の紙上監査

## 判定

**28 本の M-relator すべてについて、raw A.18 image = 対応する一つの
`rho` block、という主張は成立しない。** さらに、現在の 28 行は全て
`[F_2,F_2]` にあるわけではないので、中心吸収 (ABS) を無条件に適用する
こともできない。最初の反例は row 1 (`w_1=y^{18}`) で、下記の通りで
ある。

ここでの 28 行は
`search/certs/d972_b4_p2_magnus_input_v2_20260816.json` の
`all_relators[19..46]` (1-origin の canonical seed block) で固定する。
この artifact の source SHA は
`c61b2b77131127aca83a8d7c56b7fdadd2d519b040ea4d91093622c813c2b4a9`、
relator SHA は
`12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e` である。

## 比較する二つの語族

`G=K(0,5)=PB_4/\langle\Delta_4^2\rangle` とし、
`j(x)=x_{12}, j(y)=x_{23}` と置く。source の `rho` は
`rho(x_{ij})=x_{i+3,j+3}` (mod 5) であり、隣接 pair 上の 5 block は

\[
\begin{array}{c|c}
i & B_i(w):=\rho^i(j(w))\\ \hline
0&w(x_{12},x_{23})\\
1&w(x_{45},x_{15})\\
2&w(x_{23},x_{34})\\
3&w(x_{15},x_{12})\\
4&w(x_{34},x_{45}).
\end{array}
\]

`x_{51}=x_{15}` である。これは
`search/probe/hsp7_gap_v1/stage2_k05.g:73--94` と
`search/d972_b4_universal_v2.g:102--129` の current convention に固定した。

A.18 の raw image を `R_\phi(w)` と書くと、
`search/d972_b4_typed_bundle_v2.g:261--266` の substitution は

\[
\begin{array}{c|c}
\phi & (x,y)\mapsto\\ \hline
123&(x_{12},x_{23})\\
234&(x_{23},x_{34})\\
12,3,4&(x_{13}x_{23},x_{34})\\
1,23,4&(x_{12}x_{13},x_{24}x_{34})\\
1,2,34&(x_{12},x_{23}x_{24}).
\end{array}
\]

## 中心吸収を指数和まで展開

SPH の二つの恒等式

\[
x_{45}=x_{12}x_{13}x_{23},\qquad
x_{15}=x_{23}x_{24}x_{34}
\]

と、対応する PB3 中心性から、任意の word `w` に対して次が **G 内で
厳密に** 成立する。`e_x(w),e_y(w)` は x,y の指数和である。

\[
\begin{aligned}
R_{123}(w)&=B_0(w),\\
R_{234}(w)&=B_2(w),\\
R_{12,3,4}(w)&=x_{12}^{-e_x(w)}\,w(x_{45},x_{34}),\\
R_{1,23,4}(w)&=x_{23}^{-(e_x(w)+e_y(w))}\,B_1(w),\\
R_{1,2,34}(w)&=x_{34}^{-e_y(w)}\,w(x_{12},x_{15}).
\end{aligned}
\]

従って、raw image が対応する **向き付き** block に吸収だけで一致する
条件はそれぞれ

\[
e_x=0\quad(12,3,4),\qquad e_x+e_y=0\quad(1,23,4),
\qquad e_y=0\quad(1,2,34).
\]

右辺二つを `B_4^{-1},B_3^{-1}` と呼ぶには、さらに paper の (I)
`w(a,b)w(b,a)=1` を該当 pair で仮定する必要がある。これは M-relator
であることからは出ない。`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:116--149`
の PENT-FORM は、まさにこの ABS と (I) を別々に使用して

\[
\begin{array}{c|c|c}
\phi & \text{ABS 後の raw word (残差 0 の場合)} & \text{rho block との対応}\\ \hline
123&B_0&B_0\\
234&B_2&B_2\\
1,23,4&B_1&B_1\\
12,3,4&w(x_{45},x_{34})&B_4^{-1}\text{ (I) 後}\\
1,2,34&w(x_{12},x_{15})&B_3^{-1}\text{ (I) 後}
\end{array}
\]

と整理される。すなわち A.18 は最初から raw block の同順 5 個では
なく、二つの reverse-pair を含む product identity である。

\[
R_{234}R_{1,23,4}R_{123}=R_{1,2,34}R_{12,3,4}
\quad\Longleftrightarrow\quad
B_4B_3B_2B_1B_0=1
\]

を得るものであり、5 個の raw word と 5 個の block の項別同一性を主張
していない。

## 28 行の全指数和

下表は全 seed row を static に走査した値である。

| row | `(e_x,e_y)` | `e_x+e_y` |
|---:|---:|---:|
| 1 | `(0,18)` | 18 |
| 2 | `(18,0)` | 18 |
| 3 | `(0,-18)` | -18 |
| 4 | `(0,0)` | 0 |
| 5 | `(-8,-4)` | -12 |
| 6 | `(0,0)` | 0 |
| 7 | `(-4,4)` | 0 |
| 8 | `(0,0)` | 0 |
| 9 | `(0,0)` | 0 |
| 10 | `(4,4)` | 8 |
| 11 | `(0,0)` | 0 |
| 12 | `(4,8)` | 12 |
| 13 | `(0,28)` | 28 |
| 14 | `(-4,-4)` | -8 |
| 15 | `(0,-8)` | -8 |
| 16 | `(-4,-12)` | -16 |
| 17 | `(0,-16)` | -16 |
| 18 | `(8,8)` | 16 |
| 19 | `(-14,-18)` | -32 |
| 20 | `(-8,-4)` | -12 |
| 21 | `(4,0)` | 4 |
| 22 | `(-18,22)` | 4 |
| 23 | `(4,-18)` | -14 |
| 24 | `(0,0)` | 0 |
| 25 | `(-8,6)` | -2 |
| 26 | `(-4,12)` | 8 |
| 27 | `(-4,18)` | 14 |
| 28 | `(0,-4)` | -4 |

したがって、三つの非自明 raw map で同時に ABS が働くのは
`{4,6,8,9,11,24}` の 6 行だけである。22 行では少なくとも一つの
nonzero residual が残る。

## 最初の反例

row 1 は signed row `[4,4,...,4]` (18 個)、すなわち `w_1=y^{18}`。
`phi_{1,23,4}` では

\[
\begin{aligned}
R_{1,23,4}(w_1)
 &= (x_{24}x_{34})^{18}\\
 &= (x_{23}^{-1}x_{15})^{18}
  =x_{23}^{-18}x_{15}^{18},\\
B_1(w_1)&=w_1(x_{45},x_{15})=x_{15}^{18}.
\end{aligned}
\]

従って差は `x_{23}^{-18}` である。`G^{ab}=\mathbb Z^5` は
`stage2_k05.g` の anchor (i) で固定されているため、この差は非自明で
あり、**G 内の等式ではない**。これは source の A.18 map 順でも最初の
「中心吸収失敗」である。

さらに、raw map を block と同じ向きに比較するという強い読みなら、同じ
row の `phi_{12,3,4}` が既に

\[
R_{12,3,4}(w_1)=x_{34}^{18},\qquad B_4(w_1)=x_{45}^{18}
\]

で不一致である。`e_x=0` でもこれは reverse-pair であって block 自体
ではなく、(I) も row 1 からは得られない。

## normal closure は別問題

\[
L_\rho=\langle\!\langle B_i(w):0\leq i<5, w\in W\rangle\!\rangle_G,
\qquad
L_{A.18}=\langle\!\langle R_\phi(w):\phi\in A.18, w\in W\rangle\!\rangle_G
\]

とする。上の反例は `L_\rho=L_{A.18}` を単独では否定しない。実際 row 1
では `x_{23}^{18}=B_0(w_1)` も `L_\rho` に入るので、余分な
`x_{23}^{-18}` が normal closure の中で吸収される可能性は残る。
しかし、その 28 行全体について `L_\rho=L_{A.18}` を示す
normal-conjugate/rewrite certificate は現行 tree にない。

特に `search/d972_b4_universal_v2.g:131--160` は `B4Pairs/B4Edge` を
宣言するだけで、実際の `B4AllRels` は canonical `j(W)` とその `rho`
軌道から作っている。`search/d972_b4_typed_bundle_v2.g:379--416` も
coface blocks を canonical blocks にコピーした上で、有限 K05 image
で raw rows を照合しているだけである。これは exact G の normal-closure
等式の証明ではない。

よって現在の安全なラベルは次の通りである。

* **項別 raw A.18 = rho block:** FAIL（row 1 の上記式）。
* **PENT-FORM の product-level bridge:** ABS と (I) の前件付きで成立する
  既存紙証明の範囲。
* **`L_{A.18}=L_rho` のみ:** UNKNOWN。追加の独立 normal-closure
  certificate なしに universal B4 terminal へ昇格不可。

ローカル GAP・重い計算は実行していない。
