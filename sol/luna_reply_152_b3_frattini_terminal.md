# Luna reply 152 — B3-gentle fixed-M と Frattini/Gaschütz terminal の監査

## 結論

`Q=B3/M` の有限 2-generated Frattini coverを調べるだけでは、固定標的 `M` の
outside shadow automorphism が genuine であることも、全ての `B3`-normal refinement
に持ち上がることも判定できない。Gaschütz の定理が与えるのは「生成する tuple の
持上げ」であって、`Aut(Fhat_2)`、GT-pair、hexagon、pentagon の持上げではない。

従って、次の二つを分離する。

* 一つの有限 extensionで H2/marked-lift が失敗すれば、正しく型付けされた
  GT-shadow に対する fake 証明（プロジェクトの A へ写すなら A-terminal）になる。
* 有限個の Frattini tower、全 relevant prime の有限試験、または全 972 行の
  finite-model all-pass だけでは B にならない。任意の `K <= M` を覆う cofinality と
  lift fiber の compatible inverse-limit witness が必要であり、それが無い現状は
  `UNKNOWN` である。

現在の判定は次の通り。

```text
FRATTINI_SHORTCUT              REJECTED
FINITE_H2_OBSTRUCTION_LANE     GHA-READY SPECIFICATION (not run)
A (typed fake / non-lift)       UNKNOWN
B (genuine / all refinements)   UNKNOWN
GLOBAL B4 / Ihara consequence    NOT ESTABLISHED
```

ローカル GAP、重い有限群計算は実行していない。

## 1. 参照した意味論と、B3/B4 の境界

2024 gentle paper の `papers/txt/2401.06870-gt-shadows-gentle-version.txt` は、
`N in NFI_PB3(B3)` に対する GT-pair/hexagon を `:101-126`、shadow の source
kernel と `GTSh(K,N)` を `:127-136`、reduction と isolated/cofinal 系を
`:142-157` に定義する。genuine は `GT_gen` の射影であり (`:159-196`)、
`GT-shadow [m,f] in GT(H)` が fake であることは、ある有限 `N <= H` で
reduction fiber が空であることと同値である (`:197-203`)。

同論文の Corollary 5.4 (`:2020-2050`) の量化は、選んだ Frattini tower ではなく
**全ての** `N in NFI_PB3(B3)` with `N <= H` である。したがって「ある cover で
lift した」「各段を有限深さまで通った」は genuine の証明ではない。

元の B4 statement は 2008 paper の Definition 2.19 (PDF p.25) と Corollary
3.13 (PDF p.38) であり、量化対象は `NFI_PB4(B4)` である。B3-gentle の結論を
B4 theorem に読み替えるには、B3/PB3 の対象、5 coface/pentagon、B4-normality
および reduction の型付き bridge を別途与えなければならない。

## 2. `Q`、純粋 braid、中心層の型付け

まず以下を固定して receipt に記録する。

```text
1 -> PB3 -> B3 -> S3 -> 1
Z = <c> <= PB3,       PB3 ~= F2 x Z
P = PB3/M,             Q = B3/M
1 -> P -> Q -> S3 -> 1
Zbar = ZM/M ~= Z/(M cap Z)
1 -> Zbar -> P -> PB3/(MZ) -> 1
```

`PB3 ~= F2 x Z` は `papers/txt/2405.11725-nonabelian-quotients-gt-elementary.txt`
`:476-483`（同論文の presentation/central generator の箇所）にあるが、任意の
`M` について自動的に
`P ~= (F2/(M cap F2)) x (Z/(M cap Z))` としてはいけない。`M` に diagonal
coupling が無いこと、すなわち product equality を別の certificate で示した場合
だけ direct-product 表記を許す。常に安全な形は上の二つの短完全列である。

各 `K <= M` でも `E_K=B3/K` と `P_K=PB3/(K cap PB3)` を同じ filtration で
記録する。central cyclic chief factors と pure `F2` chief factors は別の
`Q`-module/extension として扱い、`B3 -> S3` の extension が split だと仮定しない。
これは outside automorphism が中心 `c` に作用する場合に特に重要である。

なお、現行候補 `M=K^(9) cap N_{S4}` は、台帳上は `M` の基数 972 の予測/測定に
留まり、shadow set、presentation/kernel equality、settled/onto、意味論的
`NFI` の全てが証明されたわけではない。`provenance/CLAIMS.md:100-101` は明記して
いる通り cardinality だけを cross-check している。従って以下の判定器は、まず
`M` の typed finite-index normality と generator maps が PASS しなければ停止する。

## 3. 全 refinement と本当の universal object

固定した B3-gentle target に対する正しい圏を

```text
Ref_M(B3) = { K normal-in-B3 : K <= M, [B3:K] < infinity }
K' -> K  iff  K' <= K
```

とする。矢印は quotient map `B3/K' -> B3/K` であり、交差で cofiltered になる。
任意の `B3`-normal refinement を表す relative profinite object は

```text
widehat(B3)^M = lim_{K in Ref_M(B3)} B3/K
widehat(PB3)^M = lim_{K in Ref_M(B3)} PB3/(K cap PB3).
```

これが Gaschütz cover ではなく、今回必要な universal object である。B4 の主張を
する場合は全く別に

```text
Ref_M(B4) = { K normal-in-B4 : K <= M, [B4:K] < infinity }
```

を使う（かつ `M in NFI_PB4(B4)` を証明する）。B3 の `Ref_M` を B4 の
`Ref_M` と同一視してはいけない。

row `r=[m,f] in GT^ch(M)` に対して各 refinement の正しい fiber は

```text
X_r(K) = { s in GT^ch(K) : R_{K,M}(s) = r }.
```

`GT^ch` は hexagon、charming、onto、そして対象に応じた pentagon/typing を全て
含める。genuine の判定は `X_r(K)` が各 `K` で空でないというだけでなく、reduction
transition が作る有限集合系の inverse limit

```text
lim_{K in Ref_M(B3)} X_r(K) != empty
```

が非空であること。Corollary 5.4 の compactness argument は、この全量化と
compatible choice を用いる。個々の `X_r(K)` の nonempty は transition の全射を
含意しない。

## 4. Frattini/Gaschütz が与えるもの、与えないもの

有限 2-generated `Q` と Frattini epimorphism `E -> Q` に対して Gaschütz が示すのは、
`Q` の generating pair が `E` に generating pair として lift できることだけである。
これは次を意味しない。

1. `Aut(Q)` の任意の元が `E` の automorphism に lift する。
2. outside shadow の `T_{m,f}` が lift する。
3. hexagon、charming、onto、B4 pentagon が保存される。
4. `Aut(Fhat_2)` 又は `GT_gen` が generating tuples の inverse limit と同一である。
5. 全ての `K <= M` が一つの Q の universal cover の quotient になる。

universal `p`-Frattini cover も一つの素数 `p` の Frattini chief kernels しか制御しない。
任意の `M/K` には複数素数、非 Frattini/split chief factor、nontrivial Q-module、
central cyclic factor が現れうる。全 prime の tower を並べても、それが
`Ref_M(B3)` に cofinal であることは別定理である。また base `Q` の cover だけでなく、
各 finite extension 上の marked B3-map、kernel の B3-normality、intersection に対する
cofiltered closure が必要である。

形式的には、Frattini route が有効になる最小条件は、全 relevant prime `p`、全 chief
module type `A`、全 finite marked extension を含む family `F_M` について

```text
for every K in Ref_M(B3), exists K' in F_M with K' <= K,
F_M is cofiltered under intersections,
X_r(K') -> X_r(K) has the required (usually surjective) transitions.
```

を証明すること。この cofinalityを証明した時点で初めて Frattini family が元の
全 refinement criterion と同値になる。Gaschütz の生成元 lift だけではこの三条件は
出ない。

## 5. 最初の有限 obstruction: H2 と marked lift

candidate finite refinement を

```text
1 -> A -> E -> Q -> 1,       A ~= (F_p)^d
```

とし、section から 2-cocycle `z:Q x Q -> A` と extension class
`[z] in H^2(Q,A)` を作る。row が Q 上に誘導する outside automorphism を `alpha`、
kernel 上の指定作用を `beta` とする。中心層なら row の convention に従って

```text
alpha(c) = c^(2m+1),
beta|A = multiplication by (2m+1)  (mod p^e)
```

であり、中心を勝手に固定しない。

section 表記で lift を

```text
(a,q) |-> ( beta(a) + t(q), alpha(q) )
```

と書くと、適切な convention（pullback を `alpha^*` と書く）では必要条件は

```text
beta_* alpha^*[z] = [z] in H^2(Q,A).
```

section の向きを逆にする流儀では `alpha^{-1}` が現れるが、checker は cocycle equation
そのものを検査して向きの曖昧さを残さない。具体的には

```text
d t = beta(z) - z o (alpha x alpha)
```

（additive notation）を GF(p) 上で解く。解が無ければ、その `K` における
**finite non-lift certificate** である。解があれば解集合は（正規化後）`H^1(Q,A)`
torsor になるが、これは GT equations の解の存在を意味しない。noncentral chief
factor では Q-action を含む module として同じ計算をする。高次 kernel は chief
series を一段ずつ進め、各段の extension compatibility を保持する。

H2 PASS の後も、独立に次を実際の群 word で再生する必要がある。

* B3-gentle の hexagon relations（2024 paper の (1.5),(1.6)）と `T_{m,f}` の onto。
* charming の unit/commutator 条件と `N_ord`/`N_F2` の reduction。
* 元の B4 theorem を対象にする場合のみ、5 coface maps と original B4 pentagon。
* `R_{K,M}(s)=r` の exact equality と、source/target presentation digest。

従って H2 obstruction は A-side の reject に強いが、H2 all-pass は B-side の証明では
ない。

## 6. GHA-ready 最小 lane（提案仕様）

producer を import しない独立 checker で、次の immutable manifest を入力にする。

```text
target:
  category: B3_gentle | B4_original
  M_presentation_sha, M_normality, finite_index, generator_images
  Q_presentation_sha, PB3_kernel_sha, S3_quotient_sha
  center: c_word, order_or_bound, product/decomposition certificate
refinement:
  K_presentation_sha, E_presentation_sha, index, K_le_M_witness
  prime, chief_factor_basis, Q_module_action, extension_cocycle
  frattini_status, B3_or_B4_normality, marked_generator_map
row:
  row_id, m, f_word, N_ord, N_F2, charming, hexagon, onto
obstruction:
  h2_matrix_sha, cocycle_sha, alpha_beta_sha, linear_system_sha
  h2_status, normalized_solution_or_empty_fiber
```

checker の順序は以下とする。

1. manifest、presentation、word alphabet、normality/index、central filtration を再計算。
   任意の self-asserted `outside`, `B4_stable`, `genuine`, `certificate_sha` は source
   の再生が無ければ拒否する。
2. `A=(F_p)^d` の action/cocycle から H2 linear system を独立構成し、全 row について
   beta/alpha の compatibility と marked generator equations を判定する。
3. H2 PASS の候補だけを finite group word evaluator に通し、hexagon/charming/onto/
   （B4 なら pentagon）と exact reduction fiber を再計算する。
4. 各 refinement の result は `PASS`, `EMPTY_FIBER`, `INVALID_INPUT`, `UNKNOWN` の
   四値に限定する。timeout、cap、partial ledger、selected tower exhaust は
   `UNKNOWN` とする。
5. 一つの完全な typed row と一つの certified `K` で `X_r(K)=empty` を再生した場合
   に限り `FAKE_NONLIFT_CERTIFIED` を出す。これをプロジェクトの A と同一視する
   には、A の定義がこの fake/row schema を指すことを別 gate で確認する。
6. B は、全 eligible row（972 を target universe と宣言するなら 972 全行）について、
   `F_M` の cofinality theorem、全 transition の well-definedness/必要な全射性、
   compatible inverse-limit witness を揃えた場合のみ `GENUINE_B_CERTIFIED` とする。
   finite all-pass は常に `UNKNOWN`。

この lane は H2 obstruction を早く落とせるが、cofinality theoremを実装で代用しない。

## 7. 現行 D972 への適用判定

`provenance/CLAIMS.md:100-101` は現行 `M=K^(9) cap N_{S4}` について基数 972 の
prediction/measurement の一致だけを主張し、shadow set/NF/presentation equality を
主張していない。`sol/luna_reply_148_dovetail.md:78-94,176` も target key の計画と
実行失敗を記録するだけで、972 個の typed lift fiber や empty fiber は出していない。
さらに `sol/luna_reply_152_b4_158_pentagon_semantics.md:205-225,282-404` の監査通り、
semantic M equality、settled/onto、actual coface/pentagon bridge、全 refinement
cofinality が未完である。従って現時点で outside automorphism と呼ばれる有限 Q の
写像があっても、それは GT-shadow の A witness ではない。

最初に実装すべきなのは finite H2 fixture（中心層を含む正しい `2m+1` action）と、
既知の non-lift/valid-lift の negative selftests である。fixture が全て PASS しても、
それは checker の健全性確認に留まり、A/B の terminal にはならない。

## 最終裁定

`Q` の universal 2-generated Frattini/Gaschütz cover は、marked finite extensions の
候補を生成する補助道具にはなる。しかし「全 `B3`-normal refinements に cofinal」かつ
「GT hexagon/charming/pentagon の compatible lift」を証明しない限り、genuine/B への
短絡は拒否する。逆に、一つの完全な refinement で正しい row の fiber が空になる
ことを独立再生できれば、Corollary 5.4 の fake criterion により A-side の有限証明書
になる（ただし A の型付け gate を通す）。現在はそのどちらも満たしておらず、判定は
`A=UNKNOWN, B=UNKNOWN` のままである。
