# B4 158/972 の pentagon 意味論監査

監査日: 2026-08-17

## 結論

現行の 972 行は、凍結された有限 marked model の中で作られた
`(m, f_word, target_key)` と reverse-ρ の形式語であって、現行の B4 の
`Δ`-defect (2.20) を 972 行すべてについて machine-check した receipt ではない。
判定は

```
FINITE_972_NORM_ONLY
TYPED_PENTAGON_PROMOTION: MISSING
B4-B: NOT ESTABLISHED
```

である。特に calibration run `31954675447` は explicit-`Q` 構築中の
coset cap `>4096000` で UNKNOWN となっており、現行定義に束縛された
`settled_count=972` / `onto` の新 receipt はない。旧 word/key artifact の
`972` は target-key 完全性を意味するだけで、この不足を埋めない。

## 正典側の同一性

`docs/notes/b4_direct_adjudication_feasibility_v1_2.md:117-165` の式を、
コードの生成元順序と照合した。

* 正典の five factors は

  \[
  f_1=f(x_{12},x_{23}),\quad f_2=f(x_{45},x_{51}),\quad
  f_3=f(x_{23},x_{34}),\quad f_4=f(x_{51},x_{12}),\quad
  f_5=f(x_{34},x_{45}).
  \]
  `search/probe/hsp7_gap_v1/stage2_k05.g:65-87` は
  `x51=x15` とし、
  \(\rho(x_{ij})=x_{i+3,j+3}\) を
  `(X12,X13,X14,X23,X24,X34) -> (x45,x14,x24,x15,x25,x12)`
  と実装している。従って
  `j=(x12,x23)` の orbit は順に
  \((f_1,f_2,f_3,f_4,f_5)\) であり、
  `search/d972_b4_universal_v2.g:215-224` の
  `Reversed([1..5])` は語
  \[
    \rho^4(jf)\rho^3(jf)\rho^2(jf)\rho(jf)jf
    =f_5f_4f_3f_2f_1
  \]
  を計算する。この reverse-ρ の向きは正しい。

* しかし original B4 の A.18 は同じ一つの隣接対の orbit を単に記号的に
  並べた式ではない。実際の five coface maps は
  \[
  \begin{array}{c|c}
  123&(x_{12},x_{23})\\
  234&(x_{23},x_{34})\\
  12,3,4&(x_{13}x_{23},x_{34})\\
  1,23,4&(x_{12}x_{13},x_{24}x_{34})\\
  1,2,34&(x_{12},x_{23}x_{24}) .
  \end{array}
  \]
  正典の実 defect は
  \[
  D_{B_4}(\bar f)=
  (\bar\varphi_{1,2,34}(\bar f)\bar\varphi_{12,3,4}(\bar f))^{-1}
  \bar\varphi_{234}(\bar f)\bar\varphi_{1,23,4}(\bar f)
  \bar\varphi_{123}(\bar f),
  \]
  であり、これは (2.20) と同値である (`...md:164-165`)。

* PENT-FORM' (`...md:130-143`) は、球面関係と ABS の typed な前件の下で
  すべての f ∈ [F_2,F_2] について
  \[
  D_{B_4}(\bar f)=\widetilde D(f):=
  f(x_{45},x_{34})^{-1}f(x_{12},x_{15})^{-1}
  f(x_{23},x_{34})f(x_{45},x_{51})f(x_{12},x_{23}).
  \]
  さらに (I) = (3.10), すなわち必要な交換対で
  \(f(a,b)f(b,a)=1\) が成り立つときだけ、最初の二因子を
  \(f_5,f_4\) に置き換えられ、
  \(\widetilde D=D=f_5f_4f_3f_2f_1\) となる。
  したがって reverse-ρ norm の計算は、行ごとの (I) と A.18 の map/ABS
  を typed に再生した場合には actual defect を証明する。しかし norm 語の
  digest だけでは、この前件を証明したことにならない。

## `D972ScanCalibrationBase` の実際の append 条件

`search/d972_dovetail_worker_v1.g:433-510` を逐語的に監査した。

| 項目 | コード上の判定 | 判定 |
|---|---|---|
| f ∈ [F_2,F_2] | `D:=DerivedSubgroup(F2bar)` と `dElts:=Elements(D)` (`451`) | **PASS (有限 model 内)** |
| charming (m) | `Gcd(2*m+1,Nord)=1` (`457-458`) | **PASS (コード条件)** |
| (I)/(3.10) | `AbstractProd([f,Image(theta,f)])=One(compact)` (`464-465`) | **PASS (有限 model 内)** |
| (3.11) 型の shortcut | `tau^2(y^m f) tau(y^m f) y^m f=1` (`466-468`) | **PASS (コード条件)** |
| compact 側 onto | `Size(Group(compactX^u,f^-1 compactY^u f))=Size(compact)` (`468-470`) | **PASS / append filter** |
| literal hexagon equations | 式 (3.3), (3.4) の `lhs=rhs` (`473-478`) | **PASS (コード条件)** |
| full marked group onto | `Size(Group(img1,img2))=Size(P)` (`479-483`) | **PASS / append filter** |
| settled / isolated | `hom<>fail and IsBijective(hom)` (`484-486`) | **NOT a filter** |

重要なのは最後の二点である。onto の二つの size test は `Add(rows,...)` より
前なので、**producer のその実行では通過した行だけが append される**。一方
`settled` は判定後に `rows` へ無条件に格納され、真なら単に
`settledCount` を増やすだけである。従って「settled が append filter」という
疑いは誤りだが、「onto も append filter ではない」という疑いもコード上は
誤りである。ただしどちらも row record の booleans として保存されない。
保存されるのは `m,f,key,settled` (`490`) だけであり、`onto`、(I)、(3.11)、
hexagon の結果や equation ID は失われる。最後の `972` gate
(`496-501`) は key set の一致だけである。

また、`settled_count=shadow_count` が返却 record (`503-510`) にあるだけで、
現行 calibration がそれを 972 として完了した receipt は存在しない。
run `31954675447` は cap で UNKNOWN なので、全行の settled/onto を主張する
正本 receipt は **MISSING** である。

## 現行 marked F2/M/rho construction と artifact の境界

`D972BuildBase` (`search/d972_dovetail_worker_v1.g:257-345`) は K9 と
`PSL(2,8)` の二つの有限 action を直和し、marked (P=\langle s_1,s_2\rangle)、
pure kernel、compact pure model の order/ braid/epsilon gates を検査する。
`toFull` の bijection (`451-455`) は compact model と full marked model の
内部整合性を検査する。しかし、この lane には

1. その finite kernel が意味論上の (M=K^{(9)}\cap N_{S_4}) と等しいこと、
2. `P` の各 (f) が original (PB_3/M_{PB_3}) の marked coface class であること、
3. five A.18 maps の normal closure が 158 relators と同じこと、

を replay する gate がない。従ってここでの「M」は、現在のコードが構成した
有限 marked quotient の名前であって、上の kernel equality を receipt が
証明したという意味ではない。

さらに `search/d972_b4_universal_v2.g:131-160` では `B4Pairs` と
`B4Edge` を宣言するが、relator construction で使われるのは
`D972B4MapSigned2(B4row,B4Kgens[1],B4Kgens[4])` とその rho orbit だけ
(`148-160`) である。`B4Pairs`/`B4Edge` の A.18 edge substitution は
replay されない。コメントの「five A.18 cofaces are exactly the rho orbit」は
PENT-FORM' の数学的変形をさらに presentation-kernel の同一性へ昇格する
主張であり、現コードの assertion ではない。

旧 `d972_b4_word_key_artifact_v1` の producer (`:46-79`) は、現行 worker を
呼び、各 `f` の arbitrary `PreImagesRepresentative` と key だけを出力する。
artifact と pinned v2 input に束縛された canonical row/target/roof/relator digest は次の通りである。

```
rows = 972
target-key digest = 9c77e6768feb7ffe7143abf18f753af70e81b8e9cc792910c30ae0075d3b1d62
row digest        = 283bf9cc728ced084a3b276e4496fbbc69026589813a2f31caa0dcb7a3682930
roof digest       = 3015b4e00a02ca2a9d6183dad4cb7ddabfd21ef03828837198aa96b2dc3461f8
relator digest    = 12fc1146dce5179c2b5fc44a3ceed6356a6b2c4835a564b55e9a9cd679fccd2e
```

これらは入力の exactness を固定する digest であり、A.18 map、(I)、onto、
settled、`Dtilde` を固定する digest ではない。artifact 自体にも current
worker/source SHA の binding がない。`search/certs/d972_b4_universal_v2_20260816.json`
は `UNKNOWN_GAP_RUNTIME` で、norm bit ledger ではない。従って「旧972 rows
が current definition の全 eligible rows」という昇格は **MISSING** である。

### charming と practical の区別

2008 論文の Definition 2.19（`papers/txt/2008.00066-what-are-gt-shadows.txt:2012-2025`）
でいう charming は、単に `m` が unit であることではなく、f の coset が
[F_2,F_2] の代表を持ち、対応する marked F_2 map が onto であること
である。現 worker の `f in D=DerivedSubgroup(F2bar)` と二つの size test は、
この条件の有限 quotient 版を実装しているので、**finite-model code gate としては
PASS** である。しかし D が semantic PB_3/M_{PB_3} の derived image
であること、及びその onto map が original coface map であることは上記の
kernel/equality witness がないため **semantic PASS ではない**。

practical については、正典 note `...md:172-175` と論文の Remark 2.15 に
ある「every charming GT-shadow is practical」を使えば、charming が意味論的に
閉じた後に別の practical filter を追加する必要はない。従って practical の
欠落は独立の候補除外ではないが、現在は charming 自体が finite model に留まり、
この包含を actual B4 row に適用する前件が未証明である。

参考として、pinned finite artifact を用いた一回限りの read-only 独立評価では
972 行すべてで compact model の (I) failure count が 0 (`I_bad=0`) という診断を
得ている。しかし source-bound receipt でも、A.18 map replay でもないため、
これは **diagnostic only** であり PASS certificate には数えない。

## 最小の typed-pentagon 昇格定理

次を機械的に満たす一行については、抽象 norm を original B4 pentagon に
昇格できる。

**Typed-PENT gate.** K(0,5)=PB_4/<Delta_4^2> の six-generator
map、x_{ij}=x_{ji}、及び上の rho を固定する。marked map
iota:F_2->PB_3/N_{PB_3} と f ∈ [F_2,F_2] を、五つの A.18
coface maps の exact signed words とともに保存する。さらに

* spherical relations/ABS の対象 relator が確認でき、
* A.18 の raw product を `D_B4` として replay でき、
* (I) を使う版では必要な交換対で
  `f(a,b)*f(b,a)=1` を replay でき、
* `Dtilde` と `rho^4(jf)...jf` の同値を直接検査できる。

このとき PENT-FORM' により `D_B4=1` と `Dtilde=1` が同値であり、さらに
(I) があれば `Dtilde=D` なので、reverse-ρ norm が 1 なら (2.20) が成立する。
これは docs note の PENT-FORM' (`:130-143`) と PENT-FORM (`:117-129`) の
最小 machine-readable 版である。なお、ここから genuine を得るには、紙の
Definition 2.6 の (2.18),(2.19),(2.20) と onto、さらに Definition 3.12 の
全 isolated refinement への survival が別途必要である。従ってこの定理は
一行の **pentagon** を閉じるだけで、B4-B global theorem ではない。

## 必要な machine gate

現行 artifact を `TYPED_972_PENTAGON_PASS` に昇格する最小契約は次である。

1. current source SHA と、(M=K^{(9)}\cap N_{S_4}) の kernel/equality witness、
   K(0,5) six-generator map、rho^5、対称規約 (x_{ij}=x_{ji}) を pin する。
2. `D972ScanCalibrationBase` を再実行し、各 row に
   `m,f_word,derived,unit/charming,I,three11,hexagon_3_3,hexagon_3_4,
   onto_compact,onto_P,settled,target_key` を保存する。
3. 972 rows が現行 source から再生成されたこと、source/worker/artifact SHA、
   target set digest を相互 checker が検査する。`settled_count=972` は
   receipt の実値でなければならない。
4. 各 row について raw A.18 の five maps と `D_B4` を independently replayし、
   `Dtilde` を計算する。`I=true` の rows だけ D に置換し、全 rows なら
   `Dtilde=D` を明示的に検査する。S0 を D で判定してはならない
   (docs note `:335-339`)。
5. 158 relators が canonical j の rho orbit だけでなく、五つの raw A.18
   coface image の normal closureを本当に表すことを、coface label と
   relator replay で検査する。`B4Pairs` の宣言だけでは足りない。
6. 上記が全て PASS のときだけ `TYPED_972_PENTAGON_PASS` とし、さらに
   all-refinement survival を証明する別の cofinality/compatibility theorem
   が閉じた場合に限り B4-B を宣言する。現在の status は 1--5 が未完、従って
   `FINITE_972_NORM_ONLY` のままである。

## 最終裁定

`D=f_5f_4f_3f_2f_1` の reverse-ρ 語順自体は、current K(0,5) rho と一致する。
`D972ScanCalibrationBase` は有限 model の derived/charming/(I)/hexagon/onto
候補を実際に append 前に検査しているが、settled を filter せず、row-wise
semantic receipt も出していない。より根本には、現 universal presentation が
raw A.18 coface map を replay せず canonical j の rho closure を使っている。
したがって旧 972 exact norm digest を actual original-B4 `Dtilde`、まして
全 isolated refinements の genuine survival へ昇格する論理橋は現状閉じていない。
必要な最小追加物は、上記 Typed-PENT gate と source-bound 972-row receipt で
あり、現在それが得られていない以上、B4-B は UNKNOWN（未終端）である。

## 追補: 固定 M の pentagon と genuine の論理方向

### 原論文の量化

原論文の Definition 2.6
(papers/txt/2008.00066-what-are-gt-shadows.txt:925-933) で、N に対する
GT-pair は (2.18), (2.19), (2.20) の三式を満たす
(m mod Nord, f mod N_PB3) と定義される。Definition 2.9 と Proposition 2.10
(...txt:1315-1334) は、これに三つの onto 条件を加えたものが
GT-shadow であることを明記する。したがって、typed な Dtilde=1 は
pentagon 一式を閉じるが、それだけで GT-shadow、まして genuine を意味しない。
PDF の紙面でも Definition 2.6 は p.13、Definition 2.9/Proposition 2.10 は
p.17、Definition 2.19（genuine/charming）は p.25、Definition 3.12/
Corollary 3.13（survival の全 K 量化）は p.38 と確認した。

ここで G=K(0,5) とし、N に付随する marked F2 relation subgroup（PB3 の
kernel を F2 へ引き戻したもの）を C_N と書く。
五つの A.18 coface maps を φ_i とし、意味論的な presentation ideal を

  L_N = << φ_i(C_N) : i=1,...,5 >>_G,
  U_N = G/L_N

と書く。これは現 universal U_M が意図している quotient である。K≤M なら
C_K≤C_M なので

  L_K≤L_M,    U_K=G/L_K -> U_M=G/L_M

という向きになる。従って U_M での norm identity は、K での identity を
含意しない。例えば G=Z, L_K=6Z, L_M=2Z, δ=2 とすれば、δ は U_M=Z/2
では identity だが U_K=Z/6 では identity でない。この単純な normal-closure
例が、finite prefix の all-pass を genuine に昇格できない理由である。
residual finiteness は非恒等元を有限 quotient で検出する A 向きの性質であり、
この B 向きの持ち上げを与えない。

### 局所 soundness 定理（M で閉じる内容）

次を仮定する。

* M が finite-index normal subgroup of B4 で、M≤PB4 である。
* K(0,5) の six-generator map、x_ij=x_ji、rho(x_ij)=x_{i+3,j+3}、
  及び五つの φ_i が exact に固定され、U_M が上の L_M と同じ quotient
  である。rho が五つの coface ideal を置換するため、U_M 上で rho が
  well-defined である。
* 行 r の f_word は PB3/M_PB3 の実際の class を表し、別の representative
  に変えたときの五つの coface images が L_M に入ることを replay できる。
  これが representative independence である。
* 行の m、derived/commutator、charming、(I)、hexagon、及び
  T^{PB3}, T^{PB2} の onto を typed に満たす。

このとき PENT-FORM' (...md:130-143) により、行の raw A.18 defect
D_B4 は Dtilde と一致し、Dtilde=1 in U_M は (2.20) modulo M を意味する。
(I) を使う場合は Dtilde=D=f5 f4 f3 f2 f1 である。従って 158-relator
automatic certificate が上の意味論的 U_M で 972 行すべての Dtilde を
identity と証明し、かつ onto/hexagon 等を同じ行 ledger で検査すれば、
972 行は M を target とする charming GT-shadows（少なくとも GT-shadows）
になる。これは固定 M での十分条件であり、genuine の十分条件ではない。

### genuine の必要十分条件

Definition 3.12 と Corollary 3.13
(papers/txt/2008.00066-what-are-gt-shadows.txt:3014-3030) の正確な量化は

  r in GT^charm(M) is genuine
  iff for every K in NFI_PB4(B4) with K≤M,
  r survives into K.

ここで「survives into K」は、M の (m,f) と同じ Nord class/F2 class に
還元される (m_K,f_K) in GT^charm(K) が存在する、という意味である。
これは M で同じ f_word を再評価するという意味ではない。f_K は K ごとに
別の lift であってよい。従って、固定 M の 972 norm identity がこの
量化を満たすには、少なくとも各 K の lift existence と、その lift の全
GT-pair/onto 条件が必要である。

論文の isolated subposet は cofinal
(papers/txt/2008.00066-what-are-gt-shadows.txt:361-381) なので、M 自身が
NFI に属することをまず示せば、次の縮約は正しい。任意の K≤M に対し、
isolated H≤K を選ぶ。r が H へ生き残れば自然写像
GT^charm(H)->GT^charm(K)->GT^charm(M) の合成により K へも生き残る。
従って全 NFI を直接列挙する必要はないが、isolated H の cofinality と各 H
への compatible lift を証明しなければならない。現在の D972 finite action
gate は M が NFI/B4-normal/isolated であることを証明していない。

### 互換 family による十分定理

cofinal な directed family C={K} of isolated refinements K≤M を固定する。
行 r について、X_r(K) を次の有限集合とする。

  X_r(K) =
  { charming GT-shadows at K which reduce to r at M }.

H≤K に対し自然な reduction map が
p_HK : X_r(H) -> X_r(K) を定めると仮定する。次の三条件は r の
genuine を導く。

1. すべての K in C で X_r(K) が nonempty。
2. すべての H≤K in C で p_HK が well-defined かつ onto。
3. X_r(K) の各要素について A.18/pentagon、hexagon、unit、及び
   PB3/PB2 onto が checker で replay 可能。

有限 discrete 集合の逆極限について、有限個の compatibility 条件には C の
共通下位 index H を取って解を写せるので finite-intersection property が成る。
compactness により lim_C X_r(K) は空でない。得られた compatible family は
各 K への survival witness であり、上の Corollary 3.13 により r は genuine
である。全 eligible row が 972 行であることも別に証明されれば、972 全行に
この議論を適用して B4-B を得る。

注意すべきは、各 X_r(K) が個別に nonempty というだけでは条件 2 は出ない
ことである。有限 prefix が互いに異なる枝に属し、reduction edge が無い
可能性がある。compactness は compatibility の finite-intersection property
の後にだけ使える。論文の inverse-limit construction
(papers/txt/2008.00066-what-are-gt-shadows.txt:2941-3010) も、既に
compatible truncated-operad isomorphisms が与えられた場合の議論であり、
M の一つの finite quotient から自動的に compatibility を生成する定理ではない。

### B4 normal core の位置

M が B4-normal であることは typed theorem の前提である。もし raw subgroup X
しか得られないなら

  core_B4(X) = intersection_{b in B4} b X b^{-1}

を取れば finite-index B4-normal subgroup になる。しかし
L_core≤L_X なので U_core->U_X の向きであり、U_X の norm identity は
U_core に降りない。従って core を取っただけで B4-B の証明にはならず、
M の normality を証明するか、core 上で 158 rows、Dtilde、及び cofinal lift
を再実行しなければならない。M=K^(9) intersection N_S4 という名前と
finite action order gate だけでは、この normal-core/equality witness は
出ていない。
逆に U_X での非恒等性は U_core 上でも非恒等である（identity は準同型で
identity にしか写らない）。この一方向性が、同じ finite quotient route が
A の defect には使えても B の survival には使えない理由でもある。

### exact 158 automatic all-pass に足りない最小前件

complete 158-relator automatic group、GpAxioms、及び 972 個の Dtilde=1 が
厳密に得られた場合、それが証明するのは各 row の

  delta_r in L_M

だけである。現在の presentation を semantic U_M と同定し、A.18 raw
coface、representative independence、onto、hexagon、row completeness を
足せば、これは上の「局所 soundness 定理」の machine premise になる。
しかし Corollary 3.13 の全 K 量化は残る。

この gap を閉じる最小の追加数学前件は、次の COFINAL-PERSISTENCE 定理である。

  M is in NFI_PB4(B4), the 972 rows are all eligible charming rows at M,
  and there is a cofinal directed isolated family C≤M for which X_r(K)
  is transition-surjective for every row r.

この文の transition-surjective は単なる有限探索結果ではなく、任意の
isolated K とその次の finite chief extension H≤K に対し、既存 lift が H へ
拡張できることを含む extension theorem である。GHA で有限証明書化するなら、

* M の B4-normality、semantic M の kernel equality、A.18 five-map identity、
  rho descent を replayable presentation certificate にする。
* 各 chief factor V=H/K の B4-stable module type、extension action、
  lift obstruction（通常は explicit H^2 class）を列挙し、全型で obstruction
  zero と onto preservation を独立 checker で再生する。
* その有限型分類が全 chief factors を覆うという定理を別に証明し、各 row の
  base lift と transition witness を binding する。

この chief-extension theorem が無いまま、有限個の K の all-pass、residual
finiteness、又は compactness を追加しても B4-B にはならない。逆に
COFINAL-PERSISTENCE が紙で閉じ、上の local 158 automatic/typed ledger が
PASS なら、逆極限定理により全 972 row が genuine となり、B4-B の terminal
certificate へ昇格できる。現時点ではこの persistence 前件も M の semantic
kernel/normality も未証明なので、結論は引き続き UNKNOWN である。

## 追補2: COFINAL-PERSISTENCE を chief factor まで圧縮する攻撃

この節では「不足する全型を列挙する必要がある」というだけで終わらせず、
fake shadow が存在すると仮定したときに、どこまで一つの最小 chief
extension に縮約できるかを固定する。結論は次の二つである。

1. 最小反例は、一段の B4-stable chief factor V=H/K に必ず縮約できる。
2. しかし Q0=G9 x PSL(2,8) から V の素数・単純型・位数に有限上界は出ない。
   Prop. 2.5(A) により、M 以下の B4-normal refinements は任意の素数と、
   任意の 2-generated finite simple group の型を含み得る。

従って現在閉じられるのは「深さ一の chief obstruction」という定理であって、
Q0 だけから得られる有限探索の上界ではない。B4-B を閉じるには、以下の
全 chief factorsについて lift equation が自然に吸収されるという別の
uniform theorem が必要である。

### 1. 最小 bad refinement の chief compression（証明済みの一般補題）

M が NFI_PB4(B4) の有限指数 B4-normal subgroup であると仮定し、row r が
M では存在するが genuine ではないとする。次の集合を考える。

  B = { K in NFI_PB4(B4) : K <= M and r does not survive into K }.

指数 [M:K] の最小性で K in B を選ぶ。有限群 Q=B4/K の中で、M/K に含まれる
非自明な Q-normal subgroup の一つを極小に取り、その逆像を H とする。これは
「M/K の normal subgroup」ではなく **Q=B4/K に対して normal** と取る点が
重要である。すると

  K < H <= M,   H is B4-normal,   V=H/K is minimal normal in Q.

ゆえに H も候補であり、[M:H] < [M:K] なので r は H では survive する。
一方 r は K で fail する。有限群の minimal normal subgroup の標準事実より

  V isomorphic to (C_p)^d, or V isomorphic to S^t

である。ここで p は素数、S は finite nonabelian simple group である。この
圧縮は、M/K の chief seriesを任意に選ぶより強い。B4 action を忘れないため、
V は B4/K-stable な module（可換の場合）または outer action/permutation を
伴う characteristically simple factor（非可換の場合）になる。

この一段での失敗は、可換 V なら、H で得られた marked lift を K へ下げる
affine extension equation の不 solvability と書ける。固定された action と
extension E の class を omega in H^2(Q_H,V) と書けば、rho/coface の lift は
omega とその pullback の差、さらに H^1 の torsor 条件を満たす必要がある。
非可換 V では H^2 は pointed nonabelian extension set に置き換わり、
outer action と chief-factor permutation が追加される。この一段 obstruction
が常にゼロ、かつ解の reduction が onto、という主張がまさに
COFINAL-PERSISTENCE の本体である。

### 2. Q0 は chief type の有限上界を与えない

Q0 の有限モデルについて既知なのは、G9 が solvable、P=PSL(2,8) が
perfect/simple、従って common quotient が自明であること、および
Q0 isomorphic to G9 x P である。このことは base quotient の Goursat
decomposition には有効だが、M の kernel に現れる chief factors を制限しない。

その点を paper の Prop. 2.5(A)（papers/txt/2008.00066-what-are-gt-shadows.txt:
763-768）から直接示す。PB3 isomorphic to F2 x <c> である（同 txt:1941-1953）。
M_PB3=M intersection PB3 とし、C=M_PB3 intersection F2、Z_M=M_PB3
intersection <c> と置く。M が finite-index normal なら C は F2 の有限指数
normal subgroup、Z_M は <c> の有限指数 subgroup である。以下は、M_PB3 が
斜めの central coupling を持つ場合にも成立する。C と Z_M はともに M に
含まれるので、その積も M に含まれる。

#### 任意の素数 p

任意の prime p に対し

  C_p = [C,C] C^p,
  N_p = C_p x Z_M

と置く。C は M_PB3 の PB3-normality から F2 の normal subgroup であり、
C_p は C characteristic なので F2-normal である（ここで B3 が F2 をそのまま
保つとは仮定しない。実際、B3 の共役公式には central c-factor が現れる）。
従って N_p は PB3 の finite-index normal subgroup である。しかも
N_p <= M_PB3 である。Prop. 2.5(A) によって、K_p^0 in
NFI_PB4(B4) で (K_p^0)_PB3 <= N_p を取れる。K_p=K_p^0 intersection M
とすれば K_p <= M かつ K_p は B4-normal である。

K_p intersection C <= C_p だから、自然な全射

  C/(K_p intersection C) -> C/C_p

があり、右辺は C の非自明な F_p-vector quotient である。従って
この normal section の composition factors、従って M/K_p の composition factors
には p が現れる。ここで C は M_PB3 の normal subgroup、M_PB3 は M の
normal subgroup なので、この section の factors を M/K_p へ移す議論は正当で
ある。p は 2,3,7 に限定されず任意
なので、Q0 の位数や P の order は、M 以下の chief refinement の prime を
有限集合へ閉じ込める bound にならない。

#### 任意の 2-generated finite simple group S

同じ C は free group の有限指数 subgroup であり、rank(C)>=2 である。任意の
2-generated finite simple S に対し、C -> S の全射 q を一つ選ぶ。F2/C の有限
個の coset representatives f に対して q_f(c)=q(f^{-1}cf) と置き、これらの
有限個の conjugate kernels の共通部分を

D_S = intersection_{f in F2/C} ker(q_f)

と置く。C は F2-normal なので q_f は C 上で定義され、D_S は F2-normal
finite-index subgroup である。各 q_f は全射だから C/D_S は S^t の
subdirect subgroup になり、従ってその composition factors の少なくとも一つ
は S である。N_S=D_S x Z_M として上と同じ Prop. 2.5(A) を適用し、
K_S=K_S^0 intersection M を得ると、M/K_S は S を composition factor に持つ。
より正確には C/(K_S intersection C) は C/D_S を quotient に持つ normal
section of M_PB3/(K_S intersection M_PB3); M_PB3 は M の normal subgroup
なので、S の composition factor は M/K_S にも現れる。

ここでも「その S が row r の最初の失敗になる」とは主張していない。しかし、
minimal-failure compression の V を Q0 の有限リストから選べる、という推論は
この構成で反証される。Q0 の solvable/perfect split は common quotient を消す
だけで、kernel の arbitrary modular module や nonabelian chief factor を消さない。

### 3. PSL(2,8) の simple/perfect 性で吸収 theorem は出ない

P=PSL(2,8) が perfect/simple であることから、G9 との common quotient が
自明、また P の trivial-module abelianization が消えることは分かる。しかし
これだけで、Q0 の各 B4-stable V に対する H^1/H^2、marked affine equation、
coface/rho transition の obstruction は消えない。特に p dividing |Q0| の
modular modules では semisimplicity がなく、p not dividing |Q0| の場合でも
Schur-Zassenhaus が与えるのは特定 Hall extension の splitting だけである。
split 後の Q0-action、rho による module twist、A.18 の五 coface equations が
同時に lift されることまでは含まれない。

非可換 V=S^t についても、outer action と t 個の chief factors の permutation
があり、nonabelian extension set の class が自動的に base-change で消える
理由はない。従って「P が simple だから kernel obstruction は solvable 側へ
押し込める」「p not dividing |Q0| だから transition は onto」という二つの
短絡は無効である。現行 notes の Q0/common-quotient 観測はこの obstruction
を検査していない。

### 4. Universal Frattini/Gaschütz cover という短路の判定

Q0 の universal Frattini cover を使う案は、少なくとも次の二つを区別しないと
成立しない。

  (a) Q0 の有限生成元を全 finite quotient へ持ち上げること。
  (b) PB4 の B4-normal kernel、A.18 five cofaces、rho、pentagon を保った
      marked operadic lift を全 NFI refinement へ同時に持ち上げること。

Gaschutz/Frattini の一般性は (a) 型の generating-tuple lifting に留まり、
(b) の operadic compatibility、extension H^2、transition-surjectivity を
与えない。さらに、Q0 への射を固定しても、上の C_p と D_S の kernel は
Q0 kernel の外側に任意の finite p/simple quotient を追加できる。従って
universal cover を Q0 だけで作ることは、PB4 の全 refinements に cofinal な
cover ではない。Aut(Fhat_2) の生成元への作用や surjectivity を仮定するだけ
でも、この A.18/pentagon gate は埋まらない。

この短路を本当に使うには、別の定理を明示的に証明する必要がある。

  UOC (universal operadic cofinality):
  There is a B4-equivariant profinite marked extension U -> Q0 such that
  every finite B4-normal refinement K<=M factors through a finite quotient of U,
  and every marked lift of a row in Q0 has a compatible rho/coface/pentagon lift
  in U; the finite transition maps on each chief factor are onto.

UOC は通常の universal Frattini cover より強く、実質的に
COFINAL-PERSISTENCE を言い換えたものになる。現在の paper/notes には UOC の
construction も proof もない。したがってこれは候補 theorem であって既存の
Q0 fact から得られる短い補題ではない。

### 5. 判定

ここまでで閉じる結論は次である。

  CHIEF-COMPRESSION: fake row があれば、M を含む finite B4-normal quotient
  の一段 chief factor V=H/K で「H では survive、K で fail」という obstruction
  がある。

  NO-Q0-BOUND: Q0=G9 x PSL(2,8) の構造だけから、V の prime/type/order に
  有限上界は導けない。Prop. 2.5(A) と PB3=F2 x <c> により、任意の p と
  任意の 2-generated finite simple S を含む refinements below M が作れる。

従って、current 972 exact norm all-pass は固定 U_M における
delta_r in L_M の証明に留まる。B4-B の終端には、(i) 上の全 chief factorに
対する UOC/COFINAL-PERSISTENCE の証明、または (ii) その theorem に反する
具体的な V と row の nonzero obstruction（その場合は finite A certificate）
のいずれかが必要である。finite fixed-H dovetail receipt は (ii) を一 cell
で検出できるが、(i) の cofinal theorem にはならない。

### 6. 固定 158 norm への対偶は一方向だけ

chief compression から「fake K があれば固定 M の 158 norm が非自明」とは
推論できない。K<=M なら、coface-image normal closures は L_K<=L_M であり、
自然写像は U_K=G/L_K -> U_M=G/L_M の向きである。chief obstruction は
一般に quotient kernel L_M/L_K にだけ現れ得る。すなわちある defect delta に

  delta notin L_K かつ delta in L_M

が起こり得る。このとき K の lift は失敗するが、同じ fixed word は U_M では
identity である。従って fixed 158 all-pass と fake refinement の両立は論理的
に排除されていない。

逆に、semantic bridge が閉じた上で fixed U_M に delta notin L_M を replayable
に示せば、これは十分な A witness になる。U_M の有限 quotient で delta が
非自明に写り、必要なら B4 normal core を取ってもその非自明性は保たれる。
しかしこの一方向の A implication を、B4-B の persistence の対偶へ反転する
には、全 chief factorで L_M/L_K に norm defect が新たに生じないこと、すなわち
上の UOC/COFINAL-PERSISTENCE が必要である。

この区別を final ledger に明記する。

  fixed U_M all-pass: local M soundness only;
  fixed U_M nonidentity: finite A route (after semantic/core gates);
  all K survival: B4-B, requiring chief-factor absorption and onto transitions.
