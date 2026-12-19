# Luna reply 152 — B3-gentle fixed outside shadow: direct profinite terminal audit

## 判定

固定した D972 row を `r=[m_0,f_0]` と書く。現時点で `r` から profinite lift を
構成する一般定理は無く、B3-gentle の B-terminal は閉じない。ここでの不足は
pentagon ではない。B3-gentle に必要な hexagon、commutator/charming、onto、
invertibility の全 refinement compatibility である。

```text
one finite Q0 automorphism                         not enough
one universal p-Frattini/Gaschütz cover            not enough
all finite characteristic quotients, uncoordinated not enough
compatible Main-Line family                        sufficient
explicit (mhat,fhat) in GT^c_gen                   sufficient
current D972 evidence                              A/B3-B UNKNOWN
```

「exact obstruction」は、対象 `M` が意味論的に型付け済みで、`r in GT(M)` かつ
settled (`ker(T_r)=M`) であると仮定しても、次の inverse-limit fiber の非空性をまだ
示せていないことである。

```text
X_r(K) = { s in GT(K) : R_{K,M}(s)=r },
          K normal-in-B3, K <= M, [B3:K] finite,

O_r = lim_{K <= M} X_r(K).
```

`O_r != empty` が B3-genuine/B3-B の正確な条件であり、`X_r(K)=empty` となる
一つの完全な K が見つかれば fake の有限証明書になる。現在はその K も、全 K の
compatible family も得ていない。有限 prefix の all-pass をこの欠損の代用にはしない。

local GAP/重い計算は実行していない。

## 1. まず「Q0 の outside automorphism」を GT-shadow に型付けする

2024 gentle paper の定義 (`papers/txt/2401.06870-gt-shadows-gentle-version.txt:101-126,
948-955`) では、`N in NFI_PB3(B3)` に対して、pair `(m,f)` は hexagon relations
(1.5),(1.6) を満たし、`2m+1` が必要な単元で、次の写像を定める。

```text
T_{m,f}(sigma_1) = sigma_1^(2m+1) N,
T_{m,f}(sigma_2) = f^(-1) sigma_2^(2m+1) f N.
```

`T_{m,f}:B3 -> B3/N` が onto で初めて `GT(N)` の shadow になる。restriction
to `F2` は `E_{m,f}(x)=x^(2m+1)`,
`E_{m,f}(y)=f^(-1)y^(2m+1)f` である
(`:860-948`, Proposition 3.6)。

従って finite quotient `Q0=B3/M` の単なる automorphism `alpha_0` はまだ row ではない。
最低限、次を同じ source-bound receipt で証明する必要がある。

1. `M normal-in-B3`, `M <= PB3`, finite index。
2. `alpha_0` が上の `(m_0,f_0)` form である。
3. hexagon、`f_0 in [F2,F2]`、unit/charming、onto が成立する。
4. `ker(T_{m_0,f_0})=M`。これが無ければ `alpha_0` は Q0 の automorphismではなく、
   source `B3/K` から `Q0` への shadow である。

現行 D972 について `provenance/CLAIMS.md:100-101` が保証するのは roof candidate の
cardinality 972 の一致だけで、M の意味論的 kernel equality、972 shadow set、settled、
onto はまだ保証していない。したがって「outside」と呼ばれた有限写像から直ちに
`r in GT(M)` とはできない。

## 2. 直接 profinite lift が存在すればどう閉じるか

`Fhat2` は `F2` の profinite completion、`Zhat` は `Z` の profinite completion とする。
gentle group の定義は

```text
(mhat,fhat) in Zhat x [Fhat2,Fhat2]
```

が profinite hexagons (2.9),(2.10) を満たし、対応する endomorphism

```text
E_mhat,fhat(x) = x^(2*mhat+1),
E_mhat,fhat(y) = fhat^(-1) y^(2*mhat+1) fhat
```

が invertible であること（Definition 2.5; `:345-365,618-660`）。この pair があれば、
Proposition 2.3/2.4 (`:400-618`) により B3 の continuous automorphism `T_mhat,fhat`
も得られる。

固定 row に対する direct certificate の必要十分な形は、次の全てである。

```text
(mhat,fhat) in GT^c_gen,
q_M(E_mhat,fhat(x)) = T^F2_{m0,f0}(x),
q_M(E_mhat,fhat(y)) = T^F2_{m0,f0}(y),
T_mhat,fhat(c) mod M = c^(2*m0+1) M.
```

ここで `q_M:Fhat2 -> F2/(M cap F2)`。この等式は generator images の比較だけでなく、
`M` の central cyclic layer と `B3/PB3=S3` quotient も同じ digest で固定する。
直接 pair が存在し、さらにその finite reduction が current outside row であることを
独立 checker が再生できれば、その row は genuine であり、B3-fixed-target B は閉じる。
全 972 row にこの certificate があれば、972 row の B3-genuine conclusion も閉じる。

ただし「outside finite subgroup」と「nonarithmetical」は別 gate である。direct pair が
`GT^c_gen` にあることは genuine を与えるが、Ihara image や arithmetic subgroup の外部性
は別の typed certificate が必要である。

## 3. characteristic kernels / projectivity の正確な限界

### 3.1 profinite completion の projective な性質

gentle paper Appendix A の Lemma A.1/Corollary A.2 (`:2247-2335`) は、離散群から
profinite 群への homomorphism が profinite completion に一意に連続拡張できること、及び
離散群の automorphism は completion の automorphism に拡張されることを述べる。

これは次の implication である。

```text
phi in Aut(F2)  =>  phihat in Aut(Fhat2).
```

しかし今回与えられているのは `F2/M_F2` の automorphism だけで、`F2` の automorphism
ではない。有限 quotient の `alpha_0` から generator の arbitrary lifts を選んで
`F2 -> F2` の endomorphism を作ることはできるが、それが automorphism である保証はなく、
profinite extension も invertible とは限らない。さらに arbitrary Fhat2 automorphism は
gentle の上記 `E_{mhat,fhat}` form、hexagon、central action を自動的には満たさない。

### 3.2 characteristic quotient の必要条件と converse

もし direct pair `E in GT^c_gen` が存在するなら、全 characteristic open subgroup
`C char F2` は E で不変であり、各 finite quotient `F2/C` に compatible automorphism が
降りる。従って characteristic quotient test は必要条件である。

逆に、nested characteristic family `C_i` が `NFI(F2)` に cofinal で、各段に

```text
e_i in Aut(F2/C_i),
e_j -> e_i  (j >= i),
```

があり、generator images が同じ `E_{m,f}` form の residue を持つなら、inverse limit
が `Fhat2` の continuous automorphismを定める。各 finite quotientで exact equalityを
再生できるため、limit で hexagon も成立する。この「compatible」が決定的であり、各段で
別々に lift が存在するだけでは足りない。

さらに B3-gentle では `C_i` だけでなく、中心 `c` の modulus、B3 conjugation、
`B3-normal` kernel、`onto`、`f in [F2,F2]`、そして target M への exact reduction を
同時に管理する必要がある。

### 3.3 characteristic family は B3 refinement の cofinalityを自動化しない

`F2=<x12,x23>` は `PB3 ~= F2 x <c>` の一因子として使われるが、B3 の adjoint action
は pure generators と central factor を混ぜる（同 paper `:245-275`, equations
(1.10)-(1.13)）。従って `C char F2` をそのまま `B3`-normal kernel とみなしてはならない。

安全な construction は、十分小さい `C` と central level を `PB3` に埋め、必要なら
`Core_B3` を取り、さらに isolated replacement を取ることである。しかしこうして
得られる `N_i` が

```text
N_i <= M,
N_i in NFI_PB3(B3),
N_i isolated,
N_i の列が全 Ref_M(B3) に cofinal
```

であること、及び `r` の lift fiber がその列で nonempty/compatible であることを別々に
証明しなければならない。characteristic というラベルだけではこの bridge は出ない。

## 4. B3-gentle に既にある最強の cofinal theorem

この点は B4 pentagon に依存せず、2024 gentle paper 自身が処理している。

* Proposition 3.14 (`:1404-1432`) は、任意の `N in NFI_PB3(B3)` に対し、同じ
  connected component の全 source kernels の有限 intersection `N^diamond` が isolated
  で、`N^diamond <= N` となることを示す。
* Proposition 3.15 (`:1433-1437`) は isolated objects の有限 intersection が isolated
  のままであることを示す。
* Proposition 5.1 (`:1798-1835`) は任意の central modulus `K` と任意の finite-index
  normal `H <= F2` に対し、`N_F2 <= H` かつ `K | N_ord` を満たす isolated B3 object
  を作る。証明は `F2 -> G` の kernel の `B3` normal core と `N^diamond` を使う。
* Theorem 5.2 (`:1843-2010`) は gentle group を isolated Main-Line functor の
  inverse limit と同一視する。
* Corollary 5.4 (`:2020-2050`) は固定 row が genuine であることを、全 `K <= M` の
  finite reduction image に入ることと同値にする。

従って「B3-gentle specific cofinal theorem」は既にある。ただしこれは単一 Q0 の
automorphismを自動 liftする定理ではない。Proposition 5.1 が生成する `N` ごとに
`X_r(N)` が nonempty であることを示し、Corollary 5.4 の finite-set compactness を
適用して初めて direct profinite pair が得られる。

この route を明示的に書くと、`N_1,N_2,...` を `M` 以下の isolated cofinal chain にし、

```text
s_i in X_r(N_i),
R_{N_j,N_i}(s_j)=s_i  (N_j <= N_i)
```

を作ることになる。全有限集合 `X_r(N)` が nonempty なら paper の compactness lemma
で compatible family が存在するが、現在はその前提を D972 について証明していない。

## 5. Gaschütz/Frattini cover を direct route に置き換えられない理由

`Q0=B3/M` の finite 2-generated presentationに対し、Frattini epimorphism
`E -> Q0` は generating pair の lift を保証する。しかし必要なのは、次の強い lift である。

```text
alpha_0 in Aut(Q0)
  -> alpha_E in Aut(E) with alpha_E on marked braid generators
  -> (m,f)-hexagon/charming/onto lift
  -> compatible lift for every B3-normal K <= M.
```

Gaschütz は最初の generator tuple 部分しか与えない。特に `Fhat2 -> Q0` の kernel は
一般に Frattini kernel ではなく、universal p-Frattini cover は一つの p の chief layers
しか覆わない。異なる prime、split/non-Frattini factor、central cyclic extension、
nontrivial `Q0`-module を持つ refinement は残る。

また、Frattini cover で generating pair を選べても、選択は自動的に各 quotient 間で
compatible ではない。`GT` の hexagon は finite presentationの relation pass より強く、
`f` の commutator/charming と `2m+1` の central/cyclotomic action も同時に固定する。
従って Gaschütz all-pass は direct profinite certificate にならない。

## 6. 固定 D972 row の最小 direct-terminal receipt

一つの row `r` を B3-B に昇格する最小の独立 receipt は次である。

```text
target:
  category = B3_gentle
  M presentation/source SHA, B3-normality, finite index
  Q0 presentation and B3 -> Q0 map
  PB3 = F2 x <c> decomposition or explicit central filtration
  M_F2 and c-order maps

row:
  m0 mod M_ord, f0 mod (M cap F2)
  exact hexagon/charming/onto receipt
  settled = true, i.e. ker(T_m0,f0)=M

global_lift:
  mhat in Zhat, fhat in [Fhat2,Fhat2]
  exact profinite hexagon equations
  E_mhat,fhat invertibility witness
  reduction to row on F2 and c
  compatible finite projections / independent reconstruction
```

`global_lift` を直接出せない場合の同値 route は、全 isolated `N<=M` について

```text
X_r(N) != empty
```

を source-bound finite checker で再生し、Main-Line transition の compatibility と
cofinalityを theorem-level receipt として添えることである。一つでも `X_r(N)=empty`
なら `FAKE_NONLIFT_CERTIFIED`。timeout、partial prefix、未知の N、finite characteristic
all-pass は全て `UNKNOWN` とする。

## 7. A/B3-B と global arithmetic の implication

* `A` を「fake/non-lift」と定義するプロジェクト schema なら、完全な typed `r in GT(M)`
  と一つの certified `K<=M` で `X_r(K)=empty` を独立再生した時だけ A-terminal。
  単なる Q0 outside automorphismは A witness ではない。
* `B3-B` は、`O_r != empty`、または上の direct `(mhat,fhat)` を全 eligible row で得た
  時だけ閉じる。全 finite prefix pass は B3-B ではない。
* genuine direct lift が得られても、それだけで nonarithmetic/Ihara nonsurjectivity は
  出ない。outside arithmetic image、D972 の actual typed 972 universe、必要なら B3 から
  B4 への bridge は別 gate である。

現行 D972 では M の typed semantic equality と exact settled/onto row receipt、さらに
`X_r(K)` の全-refinement certificate が無いため、direct route は未完である。これは
finite all-passを否定する裁定ではなく、B3-B を閉じるための正確な missing statement
である。

## 最終裁定

既存の B3-gentle cofinality/Main-Line theorem は、direct profinite liftを得るための
十分な抽象枠組みを既に提供している。しかし、固定 D972 の一つの finite Q0 marked
automorphismからその inverse-limit fiber を nonempty にする mechanism は無い。
characteristic kernels、free-profinite extension、Gaschütz generating-pair lift の
いずれも、この最後の compatibility を代替しない。従って本件の安全な終端は

```text
B3 direct terminal: NOT CLOSED
exact obstruction: O_r = lim_{K<=M} X_r(K) nonemptiness / equivalent GT^c_gen lift
A: UNKNOWN
B3-B: UNKNOWN
```

である。
