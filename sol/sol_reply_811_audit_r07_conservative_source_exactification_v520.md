# Sol Task811 — hostile audit of conservative source exactification v520

## 1. 裁定と参照範囲

指定された v519、Task807、v520、v511、v514、v369 の全文、および
v504 Definition 3.1 / Proposition 3.2 を照合した。

**条件付き paper theorem として PASS** と裁定する。v520 Theorem 2.1 は、
source を最初から proof-carrying refinement

\[
 \{(T,\pi):T\in\operatorname{Syn}_n,
        \ \pi:\operatorname{Comp}_n(T)\in C_n^r\}
\]

として読む限り、開いた inverse-image 問題を名称変更したものではない。
既存の同じ \(T\) と、既にある深さ \(r\) の receipt に対し、実際の correction
grade での零 certificate から深さ \(r+1\) の membership receipt を作るだけで
ある。ただし、これは legacy の v504 source filtration が無条件にこの
refinement と同一だという定理ではない。実 owner がこの filtration を採用し、
receipt、side data、source relations、reduction を有限に serialize できることは
なお actual gate である。v520 は冒頭、Theorem 4.1 の仮定、および Section 5 で
この境界を明記しているので、paper claim の範囲内では過大主張ではない。

## 2. Theorem 2.1：三つの層

三層を分けると議論は次の通りである。

1. **ambient/direct-kernel 層**：
   \(T\in\operatorname{Syn}_n\) は literal compiler により
   \(u=\operatorname{Comp}_n(T)\in U_n\) を与える。
2. **authenticated correction-source 層**：
   \(\pi_{n,r}\) は \(u\in C_n^r\)、
   \(\zeta_{n,r}\) は \(q_{n,r}(u)=0\) を、同じ owner と retained tags で
   認証する。
3. **eleven-occurrence physical 層**：
   \(B\)、十一個の specialization、aggregation、PB boundary、localization
   のいずれも上の二つの receipt には現れない。

第 2 層で

\[
 u\in C_n^r,\qquad q_{n,r}(u)=0,\qquad
 \ker q_{n,r}=C_n^{r+1}
\]

なら \(u\in C_n^{r+1}\) である。したがって
\((T,\pi_{n,r+1})\) は確かに同一 literal tree の deeper typing であり、
factorization、section、あるいは deeper generators による新しい spelling は
不要である。これは surjectivity ではなく canonical quotient の kernel
implication である。

ここで許される \(\zeta\) は必ず actual correction/source grade のものに限る。
\(B(T)=0\)、endpoint zero、十一 occurrence の aggregate zero は代用できない。
v520 (2.3)、(2.8) はこの禁止を正しく述べており、wrong quotient の使用はない。

一つの型上の注意がある。v504 の \(P^r=\overline{J^rP}\) は additive filtered
source module であり、文字通り \(C_n^r\le U_n\) という multiplicative group
と同一ではない。v520 (1.4) を v369 lane では
\(1\to C^{r+1}\to C^r\)、v504 lane では

\[
 0\longrightarrow J^{r+1}P\longrightarrow J^rP
 \longrightarrow J^rP/J^{r+1}P\longrightarrow0
\]

という**別々の同型な kernel argument**として読む必要がある。
\(J^rP\) と kernel subgroup \(C^r\) の未証明な同一視を意味してはならない。
この読みは v520 が physical saturation を別 gate に残したことと整合する。

## 3. Conservativity と definition に入った仮定

Receipts を proof-irrelevant metadata とし、忘却
\((T,\pi)\mapsto T\) を使うなら、RetypeZero は新しい tree、free-group word、
coefficient、十一 occurrence value を一つも追加しない。\(T\) は grade-zero
判定の前から存在し、\(\zeta\) はその既存 word の quotient evaluation である。
したがって、残差を見て新 primitive とその physical image を宣言した v505 の
formal preimage とは異なる。

一方、v520 が definition に入れた正確な設計仮定は、深さ \(r\) の source type
を「既存 tree whose compiled word has an authenticated \(C^r\)-membership」と
することである。旧来の syntactic-depth subspace \(X_n^r\) との一致は exactness
だけからは従わない。actual owner は次を保証しなければならない。

- receipts は新しい basis coefficient ではなく proof-erased metadata であること；
- 対象 tree は既に pre-registered な有限 owner/grammar に属し、source relations
  が receipt の付加で変化しないこと；
- side、normalized、boundary、localization、eleven-slot data は同じ \(T\) から
  保持され、group membership から捏造されないこと；
- v504 の filtered physical statement を使う箇所では、この semantic retyping
  を受け入れることが actual `PHYSICAL-JET-SATURATION` replay により確認される
  こと。

従って `SOURCE-GRADE-EXACT` は「legacy source について仮定なしに証明済み」
ではない。しかし、それはもはや各 depth の independent source-surjectivity
問題でもない。proof-carrying ABI の採用と有限な filtration/tag/reduction receipt
へ条件付きで還元されている。

Finite-dimensionality についても、\(\operatorname{Syn}_n\) の全ての異なる DAG
spelling を新しい独立 basis にしてはならない。actual finite \(X_n\) の既存
canonical records に receipt を付けるか、pre-registered relations による既存
quotient の上で proof を消去するのが必要である。この条件なら underlying
finite owner は増えない。v520 の「receipt assigns no coefficient」という宣言は
まさにこの読みを要求している。

## 4. Base leaf

同じ coarse R07 value の等式
\(\Psi_0(w_0)=\Psi_0(\mathfrak r(w_0))\) から、homomorphism 性により

\[
 \Psi_0(w_0^{-1}\mathfrak r(w_0))=1,
 \qquad \Delta_0\in U_0
\]

が従う。return-closedness により
\(\mathfrak r(\Delta_0)\in U_0\) も従う。旧 roster が \(U_0\) を normally
generate し、二つの追加 word も \(U_0\) にあるので

\[
 \langle\!\langle\mathcal R_0\cup
 \{\Delta_0,\mathfrak r(\Delta_0)\}\rangle\!\rangle_F=U_0
\]

という Lemma 3.1 の両包含は正しい。

ただし `Rel(Delta0)` は、独立な source coefficient を一つ加える leaf ではなく、
(3.1) の literal DAG へ展開する certified/Tietze macro として登録されなければ
ならない。returned leaf も同様である。この definitional-macro 読みなら、normal
closure だけでなく compiled-word set と physical evaluation も増えず、base は
conservative である。もし actual \(X_0\) が「新 leaf は新しい独立 basis vector」
と解釈するなら、normal-closure equality だけでは source-level conservativity を
証明しない。その場合の最小修理は、macro expansion（またはそれを同一視する
pre-registered source relation）を明示することである。v520 は一貫して
「macro」「assigns no coefficient」としているので、前者を正式な読みとする。

Exponent/side 条件が return-stable whole-point lane 上の homogeneous difference
なら、\(\Delta_0=w_0^{-1}\mathfrak r(w_0)\) から構造的に従う。それ以外の normalized、
boundary、localization、owner/reduction tags は (3.1) に対する actual finite
replay が必要である。coarse kernel equality から PB/hexagon/A.18 や十一 occurrence
値を推論してはならず、v520 も推論していない。

この macro ABI を許す限り巨大な Schreier transversal も old-roster expansion も
数学的には不要である。old roster だけを primitive とする実装を選ぶ場合に限り、
Task807 の \(s(1)=1\) を入れた Schreier rewrite が必要になる。それは physical
MEMBER solve ではない。

## 5. Reduction と全 depth induction

式 \(r\,\operatorname{RetypeZero}=\operatorname{RetypeZero}\,r\) に必要なのは、
単なる endpoint map ではなく、少なくとも次の自然性である。

1. literal trees/compiler/return/actors/products/inverses と base macros が reduction
   と可換である；
2. \(r(C_{n+1}^a)\subseteq C_n^a\) で、
   \(q_{n,a}r=\bar r q_{n+1,a}\) が成り立つ；
3. membership および zero-grade receipts と全 side tags が reduction できる；
4. receipt を proof-irrelevant とするか、canonical transcript の reduction が
   lower-owner canonical transcript と一致する。

最初の三条件なら tree と意味の equality は得られる。proof-carrying pair の
literal equality (2.7) まで要求するなら第 4 条件も必要である。これは新しい
数学的 inverse ではなく Section 5 の actual serialization/naturality receipt に
属する。

Task807 が監査した v519 の ordered tree

\[
 E_r^{-1}\,\Theta_{W_r}(E_r)\,D_r^\Delta
\]

は、free words を可換化せず
\((w_re_r)^{-1}\mathfrak r(w_re_r)\) を materialize する。affine-return fixedness
からその class は \(-[e_r]+A([e_r])=0\) in \(C^r/C^{r+1}\) である。これは
Theorem 2.1 が必要とする correction-grade \(\zeta\) であって physical zero では
ない。したがって base 後の各段には新しい kernel-to-source inverse、Schreier
展開、または preferred ancestry の選択はない。

この帰納は ordinary typed \(T_r\) を仮定してから affine partner を構成する。
ordinary \(T_r\) の existence、initial A0 member、v504
`PHYSICAL-JET-SATURATION`、compact/Cauchy hypotheses は別途必要であり、v520 は
それらを開いたままにしている。compatible lift を先に仮定して discrepancy を
作る循環もない；仮定されるのは ordinary compatible correction history と各
constructor/receipt の reduction naturality であり、return-fixed compatible
limit はその後の結論である。

## 6. 最小の honest actual ABI

残る実 ABI は次で十分である。

1. exact \(W_0\)、literal return/product、same-coarse-R07 equality、および
   \(\Delta_0\) macro と returned macro の word/DAG digest；
2. macro が新 basis coefficient でないことを保証する expansion/source relation、
   ならびに base の side/normalized/boundary/localization receipt；
3. 固定された finite source owner 上の actual filtration、membership evaluator、
   \(q_{n,r}\) と \(\ker q_{n,r}=C_n^{r+1}\)（additive lane では対応する \(0\)-exact
   sequence）；
4. proof-erasure/canonical-receipt 規則、compiler と全 constructors の tag
   preservation；
5. 上記 reduction square、receipt reduction、coherent base macros；
6. v519 (4.1) の ordered generic replay。

これは bounded、target-independent な source-side replay であり、全 kernel の列挙、
各 depth の preimage solve、十一 occurrence の MEMBER solve を含まない。
従って最も正確な記帳は
`SOURCE-GRADE-EXACT = paper-closed for the exactified ABI; actual adoption and
filtration/tag/reduction serialization open` である。独立な surjectivity gate では
ない。

## 7. Status ledger と terminal

```text
BASE_DELTA0=PAPER-CLOSED-AS-CERTIFIED-REDUNDANT-MACRO; ACTUAL-TAGS/REDUCTION-OPEN
RETYPEZERO=PAPER-CLOSED-FOR-PROOF-CARRYING-EXACTIFIED-SOURCE; ACTUAL-RECEIPTS-OPEN
LATER_KERNEL_TO_SOURCE_INVERSE=NOT-REQUIRED
ACTUAL_SOURCE_SERIALIZATION=OPEN-FINITE-TARGET-INDEPENDENT-REPLAY
A0=OPEN
PHYSICAL_JET_SATURATION=OPEN
COMPATIBLE_LIFT=NOT-CLAIMED
FAKE=NOT-CLAIMED
IHARA=NOT-CLAIMED
verified=false
VERDICT=PASS_CONSERVATIVE_SOURCE_EXACTIFICATION_V520
```
