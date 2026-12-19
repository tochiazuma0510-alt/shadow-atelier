# A.18 有限像の defect と B4-A(fake) の論理ゲート（監査 v1）

## 結論

ここでは production receipt が実際に得られ、独立 checker も同じ六生成元像について

* 158 個の raw-A.18 relator が全て 1、
* 生成部分群の位数が target 位数（従って `surjective=true`）、
* 972 個の D-tilde のうち少なくとも一つが非自明

を再生した、という条件付きで裁定する。この receipt から直ちに従うのは

> **`B4_A_LOCAL_PRESENTATION_NONIDENTITY`**：固定した raw-A.18 六生成元表示の
> 有限商で、該当 D-tilde 語が 1 でない。

だけである。これは `A (fake)`、`B4_A_ZERO_FIBER`、まして B を証明しない。checker 自身も
`B4_A_CANDIDATE_RAW_A18_FINITE_IMAGE_CROSSCHECKED` を候補ラベルとしており、A と昇格していない
（`search/check_d972_b4_a18_finite_image_v1.py:8,264,321--322`）。現在このワークスペースで
receipt の実物が得られたという主張はしておらず、以下はその receipt が得られた場合の含意である。

## 1. receipt が証明する正確な代数命題

`F=F(x45,x14,x24,x15,x25,x12)` を自由群、`I_raw` を production source の 18 本の
K(0,5) relator と五つの A.18 coface から作った 140 本、計 158 本の normal closure とする。
receipt の六つの置換像は準同型 `pi:F -> Q` を定め、158 本が全て 1 なら

\[
             I_{raw}\subseteq\ker(pi),
        \qquad F/I_{raw}\longrightarrow Q .
\]

したがって `pi(Dtilde) != 1` は厳密に `Dtilde notin I_raw`、すなわちこの有限商を
通じて **raw 表示の中で** 非自明、を証明する。target order の再計算と全生成元での
生成性は finite quotient の正当性を補強するが、`ker(pi)` が B4 の normal subgroup
であることはまだ述べていない。

ここで `I_raw` を論文の B4/PB4 の核と同一視してはいけない。A.18 の五 coface は
\(123,234,12,3,4,1,23,4,1,2,34\) の typed な写像であり、paperproof は raw image と
rho-block が行ごとに一致しないことを示している（第1行では例えば余分な
`x23^{-18}` が出る）。従って

\[
 I_{raw}=\ker(PB_4\to PB_4/M)\quad\text{or}\quad
 I_{raw}=I_{\rho\text{-orbit}}
\]

の bridge は別証明であり、receipt の relator replay には含まれない
（`sol/luna_reply_152_b4_158_a18_paperproof.md:40--110,180--215`）。

## 2. D-tilde と論文の pentagon defect

unconditional に paper (2.20) を表す語は、現在の固定記法では

\[
 \widetilde D(f)=f(x_{45},x_{34})^{-1}f(x_{12},x_{15})^{-1}
 f(x_{23},x_{34})f(x_{45},x_{51})f(x_{12},x_{23}).
\]

production の 972 語がこの式（`x51=x15` の同一視を含む）を、正しい coface の向き・
六生成元順序で評価していることを、別 evaluator で確認する必要がある。receipt の
`dtilde_sha256` と word-artifact hash は語列の固定を示すだけで、typed B4 の意味を
示さない。

他方、universal lane の五因子 norm は

\[
 D=\bar\rho^4(jf)\bar\rho^3(jf)\bar\rho^2(jf)\bar\rho(jf)jf.
\]

`D=1` と paper (2.20) の同値は condition (I)/(3.10) の領域に限られる。
一般の `f in [F2,F2]` ではまず `Dtilde` を使うべきで、`D` と `Dtilde` を同一視して
`D != 1 => (2.20) failure` とするのは誤りである。VAC の反例もある
（`sol/luna_reply_152_b4_a_terminal_bridge.md:184--228`）。よって今回の非自明像が

* raw presentation の Dtilde だけなのか、
* typed B4 quotient における paper (2.20) の defect なのか

を結ぶ PENT-FORM'（または condition (I) を証明した PENT-FORM）ゲートが必要である。

## 3. B4-A(fake) に必要な論理と receipt の欠落

論文 Definition 2.6 は、`N in NFI_PB4(B4)` に対し、`(m,f)` が両 hexagon (2.18),
(2.19) と pentagon (2.20) を満たすことを要求する（paper text: 2008.00066,
pp.13--14、`papers/txt/2008.00066-what-are-gt-shadows.txt:906--940`）。さらに
`GT^heart` に入れるには、charming/onto、代表元独立性、該当する truncated-operad
map の全条件が必要である。

従って target `t=[(m,f)]` を先に `GT^heart(M)` の元として確定しなければならない。
この時だけ、`K in NFI_PB4(B4)` かつ **`K <= M`** に対する自然な reduction

\[
       R_{K,M}:GT^heart(K)\longrightarrow GT^heart(M)
\]

が存在し、「target が K に lift する」とは `t in Im(R_{K,M})` を意味する。`K<=M` の
向きを逆にしたり、単に有限像の kernel を K と呼んだりしてはいけない。

* `K` の B4-normality は `K normal B4`（かつ `K<=PB4`, finite index）である必要がある。
  六つの PB4 generator の置換像から得た kernel が K(0,5) 上で normal に見えることは、
  B4 の conjugation（特に full braid の作用）まで検査したことにならない。
* `M` も同じ NFI 条件を満たし、receipt の abstract six-generator quotient と実際の
  `PB4/M` を結ぶ homomorphism と kernel inclusion を示さなければならない。
* `isolated` は「M にある全 shadow が settled、すなわち
  `ker(T^B4_{m,f})=M`」という性質であり、有限像が一つ非自明な Dtilde を持つことからは
  出ない。isolated は one-target の empty fiber そのものではない。
* `onto/charming` は target の membership 条件であって、有限 target group が六生成元で
  生成されるという receipt の `surjective=true` とは別物である。

論文 Definition 3.12/Corollary 3.13 は、`t in GT^heart(M)` を前提に、ある一つの
`K<=M` で `t notin Im(R_{K,M})` なら t は genuine ではない、と読むべきである。
これは「M の候補 pentagon が失敗した」こととも、「M に shadow が存在しない」こととも
同値でない。現在の 972 行は target/source の完全な shadow table や reduction fiber
を束縛していない（`sol/luna_reply_152_b4_a_terminal_bridge.md:155--180,248--270`）。

## 4. 必要な追加ゲート（有限データでの具体化）

次を独立 producer/checker の両方で receipt に束ねれば、有限の `A(fake)` witness に
昇格できる。各項目を欠く間は候補のままである。

### W. typed B4 window

1. 六つの PB4 generator の permutation tuple と braid action を再生し、`N=ker(psi)`
   を明示する。`N normal B4`, `N<=PB4`, finite index、中心 `Delta_4^2` の像、及び
   K(0,5) quotient から `PB4/N` への正確な factorization をチェックする。abstract
   `U_raw` の finite quotientだけではこの項目にならない。
2. target の `M` と source の `K` を明示し、`K<=M` を generator images または
   coset/kernel inclusion の有限証明で再生する。単に同型な群、同じ order、同じ
   158 relator count では代用できない。
3. `M` を isolated と呼ぶなら、全 `GT^heart(M)` の `(m mod N_ord,f mod N_PB3)`
   行を列挙して全ての `ker(T)=M` を確認するか、isolated input の typed intersection
   定理をその仮定込みで閉じる。少数の 972 語の scan はこの代わりにならない。

### T. target/shadow semantics

4. 各 target row について両 hexagon、(2.20)、`f` の charming 条件、onto、commutator
   と代表元独立性をチェックし、`t in GT^heart(M)` を確定する。`Dtilde != 1` を
   見つけた row を、この確認前に shadow と呼んではならない。
5. A.18 の五 typed coface、orientation、`x51=x15`、及び raw-158 normal closure と
   semantic B4 kernel の必要な包含/一致を独立 evaluator で証明する。ここで初めて
   receipt の Dtilde 非自明性を「paper pentagon defect の非自明性」と呼べる。

### F. lift fiber

6. `K` 側の `GT^heart(K)` を source classes の重複なく完全列挙し、論文の reduction
   map を `(m mod N_ord,f mod N_PB3)` の exact key で replay する。onto/charming を
   source 側でも確認する。
7. target key が完全な M-table に存在し、`fiber_{K->M}(t)=[]` を producer と独立
   checker が一致して出すこと。これは一つの target の一つの K に対する
   `B4_A_ZERO_FIBER` であり、「全 refinements」「全 shadows」の主張には cofinality
   または別定理が要る。

### R. finite-image witness

8. 既存の receipt gate（source/word/relator/presentation/Dtilde の SHA256、158/972
   counts、six-image order、target order、surjectivity、first defect）を保持する。
   これは必要な nonidentity certificate だが、W--F を代替しない。`rho_tail` 等を
   読み込まず raw semantics を明記する現行 schema はこの点で正しい。

以上のうち W1--W2, T4--T5, F6--F7 が揃い、かつ `t in GT^heart(M)` と
`t notin Im(R_{K,M})` が明示されれば、Corollary 3.13 により「この target は genuine
でない」という有限 A(fake) witness を出せる。isolated はその target-level 論理の
必要条件ではないが、プロジェクトが「isolated M 上の A」とラベルするなら W3 も必須で
ある。逆に Dtilde の非自明像だけでは、W3 を付けても F7 がないため A にはならない。

## 判定表

| ラベル | receipt だけでの判定 |
|---|---|
| `RAW_A18_FINITE_IMAGE_CROSSCHECKED` | Yes（仮想 receipt が producer/checker とも pass の場合） |
| `B4_A_LOCAL_PRESENTATION_NONIDENTITY` | Yes |
| `B4_A_LOCAL_TYPED_PENTAGON_FAIL` | T5（semantic Dtilde bridge）後のみ |
| `B4_A_WITNESS_CROSSCHECKED` | W1--W2, T4--T5, F6--F7 後のみ |
| `B4_A_ZERO_FIBER` | 完全な F7 の後のみ |
| `B4_B` / global A | この receipt からは No / UNKNOWN |

したがって、今回の production receipt をそのまま A と報告するのは不適切であり、
安全な結論は「raw-A.18 presentation の有限像 obstruction（typed bridge は未閉）」で
止めるべきである。

## 参照物と SHA256

* `search/d972_b4_a18_finite_image_v1.g` — `F76571A14580BF27639677D7FA171E8E8F852F636CBF4C841FF2CBFDE548AF08`
* `search/check_d972_b4_a18_finite_image_v1.py` — `24561E3835447226D8E649EA210926A2F4CC3E9C9D63BF65027275D003F6A288`
* `sol/luna_reply_152_b4_a_terminal_bridge.md` — `6BA522A54160F864D01B4B7DE788CE4CD466AA97F3F8614F9CF1A86B47E06CE4`
* `sol/luna_reply_152_b4_158_a18_paperproof.md` — `A398253FA5851BA2522724D0746C35A9ABF48AC0883836E2258044AB9B70D45E`
* `papers/2008.00066-what-are-gt-shadows.pdf` — `C44EBA890F83C1AC84A44A5B52FD5C6849250B242331D7EAAFF9DD983167FB33`
* pinned source JSON — `c61b2b7713114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9`
* pinned word artifact — `564a921be8114bdeb963f679c121e8d9aa90e148c65e95e393874fcba843e9f9`
* 158 presentation digest — `783d7d80f472fbf6abc8a2f58454048de361e95774c76ce1c511982bb44eb305`
* 972 Dtilde digest — `32cdc85b315817e939feca628bc15235a55664157ca1e272815a53f1de4631ef`

（この監査では local GAP を実行していない。）
