# v77 Theorem 2.5 return-closed refinement: adversarial audit v1

対象は更新版 `sol/proof_r07_return_midpoint_psl_cycle_onto_v77.md`
Theorem 2.5、v71 Theorem 2.1、定義正本の isolated-poset/PaB の記述、ならびに
一次資料の A.18/PaB 定義である。旧 K2 計算および前便の record census は
再実行していない。ここでいう PASS は紙面上の論理、PASS-CONDITIONAL は
明示すべき追加前提の下での論理を表す。

## 総括

```text
(i) normality                         PASS (群論的仮定の下)
(i) isolatedness under R              PASS-CONDITIONAL
(ii) N^R is a coface/deletion subdiagram PASS (2.11 の下)
(iii) return-closed isolated cofinality PASS-CONDITIONAL
(iv) reversed rows are redundant       PASS-CONDITIONAL; not unconditional
(v) full PaB naturality                PASS (paper-level)
finite B3/B4 quotient implementation    OPEN / conditional on descent record
```

したがって Theorem 2.5 は、`R` が各 arity の admissible PaB/window 構造を
保つという前提を含めれば有効である。ただし、定理本文の「cofinal isolated
ladder」「reversed rows do not change the solution locus」は、その前提と
row-pullback の同一性を書かないままでは強すぎる。これは現時点では
数学的反例を意味する `FAIL` ではなく、条件不足による
`PASS-CONDITIONAL` である。

## (i) anti-isomorphism と normal / isolated

各有限群について involutive anti-isomorphism

\[
 R_r:G_r\longrightarrow G_r,
 \qquad R_r(ab)=R_r(b)R_r(a),
 \qquad R_r^2=1
\]

があり、`R_r(G_r)=G_r` なら、部分群は部分群へ写る。`N_r\triangleleft G_r`
なら、任意の `x\in G_r,n\in N_r` に対し

\[
 R_r(xnx^{-1})=R_r(x)^{-1}R_r(n)R_r(x)\in R_r(N_r),
\]

なので `R_r(N_r)\triangleleft G_r` である。従って

\[
 N_r^R:=N_r\cap R_r(N_r)
\]

は normal であり、

\[
 R_r(N_r^R)=R_r(N_r)\cap R_r^2(N_r)
 =R_r(N_r)\cap N_r=N_r^R
\]

も正しい。有限指数性も、両方が同じ admissible ambient group の有限指数
部分群なら交叉により保たれる。

一方、「isolatedness は anti-isomorphism で不変」は裸の群の
anti-isomorphism だけからは出ない。isolated は GT-shadow/marked PaB の
relation system と reduction の性質なので、少なくとも

\[
 R_r(P_r)=P_r,
 \quad R_r(H_r)=H_r,
 \quad R\text{ が marking, unit, 全 GT relation を保つ}
\tag{A}
\]

を要求し、`N\mapsto R(N)` が同じ window poset の自己写像であることを示す
必要がある。(A) の下では shadow と settledness が `R` で対応し、
`N` isolated なら `R(N)` isolated。v77 の「present return」は full PaB 上の
自然性で (A) を paper-level に満たすが、各 finite quotient の serialized
descent をそれだけで置き換えることはできない。よって isolatedness の札は
`PASS-CONDITIONAL` とする。

## (ii) 全 coface/deletion に対する subdiagram 証明

v71 の normal subdiagram の定義に、coface、deletion、marking 等の全 structural
map を含める。写像 `phi:r\to s` が

\[
 R_s\phi=\phi R_r,
 \qquad \phi(N_r)\le N_s
\tag{B}
\]

を満たすなら、群準同型性と交叉の単調性から

\[
\begin{aligned}
 \phi(N_r^R)
 &=\phi\bigl(N_r\cap R_r(N_r)\bigr)\\
 &\le \phi(N_r)\cap\phi(R_r(N_r))\\
 &=\phi(N_r)\cap R_s(\phi(N_r))\\
 &\le N_s\cap R_s(N_s)=N_s^R.
\end{aligned}
\tag{C}
\]

従って (B) が coface **および deletion の各々**に登録されていれば、
`(N_r^R)` は subdiagram である。`N_r^R` の normality と R-stability は
(i) の式で既に示されている。この箇所の v77 証明は正しいので、判定は
`PASS`（ただし (B) と ambient preservation は定理の仮定として明記）である。

重要なのは、A.18 の PB3→PB4 operadic coface の自然性と、B3/B4 extension
へ延長された全 finite map の自然性を同一視しないことである。後者の
quotient descent が無い場合、その map については (B) が未認証であり、
その実装上の札は `OPEN` となる。

## (iii) return-closed isolated refinements の cofinality

`N^R\le N` 自体は明白なので、(A) の下では return-closed **normal**
subdiagrams は元の normal-subdiagram poset に cofinal である。しかし、
任意の `N` に対する `N^R` が isolated だとは、`N` が isolated でない限り
定理の一行からは出ない。v77 の primary isolated-intersection/cofinality
定理を使う正しい二段構成は次である。

\[
 \forall N\ \exists I\le N:
 I\text{ isolated},
 \qquad
 J:=I\cap R(I).
\]

`R` が window poset の自己写像なら `R(I)` も isolated。一次定理の
「isolated windows の有限交叉は isolated」から `J` は isolated、かつ

\[
 J=R(J),\qquad J\le I\le N.
\tag{D}
\]

これで return-closed **isolated** objects の cofinalityが得られる。
従って v77 の結論は `PASS-CONDITIONAL`。最小修正版は、定理本文に
「一次定理の isolated cofinality により先に `I\le N` を選ぶ」と
「`R` が同じ window poset を保つ」を追加することである。

## (iv) reversed relator rows と solution locus

literal A.18 word の return は v77 (2.10) の通り、

\[
 W=b_1b_2b_3b_5^{-1}b_4^{-1}
 \longmapsto
 (b_4^R)^{-1}(b_5^R)^{-1}b_3^Rb_2^Rb_1^R.
\]

ここで「行を加えても solution locus が変わらない」を正当に言うには、
反転行が単なる見た目の reversed word ではなく、return map `\tau` の
pullback であることを明記する必要がある。有限 correction domain `A`、
residual target `Q`、relator index permutation `pi`、可逆な target action
`sigma_i` に対して、必要な型は例えば

\[
 F^{\rm rev}_{\pi(i)}(a)
   =\sigma_i\bigl(F_i(\tau(a))\bigr),
 \qquad a\in A,
 \tag{E}
\]

である。さらに元の full relation set `F_i(a)=0` が `tau` で不変、すなわち
\[
 a\in S:=\{F_i(a)=0\ \forall i\}
 \Longrightarrow \tau(a)\in S,
 \tag{F}
\]
なら、(E) から `F^{rev}_{pi(i)}(a)=0`。この場合に限り、reversed rows
の追加は本当に冗長で、solution locus は変わらない。

v77 の「full GT relation set is preserved by the return」は full PaB 上では
(F) を与える paper-level 主張である。しかし、finite chief correction で
(E) を実際に読むには、`tau` の affine matrix、`sigma` の residual matrix、
および row permutation が必要であり、v77 自身がその serialized receipt を
未提示としている。従って現状の機械的な主張は
`PASS-CONDITIONAL`（(E),(F) を追加）であり、これらを仮定せずに「任意の
reversed row は redundant」と読むなら **FAIL-AS-WRITTEN** である。

これは「`R(W(a))=1` だから reversed word `W^{rev}(a)=1`」という誤推論を
避けるための区別である。一般には前者は `W^{rev}(R(a))=1` を与えるだけで、
同じ `a` での行の消滅には (E) と return-stability (F) が要る。

## (v) full PaB 上の R 自然性

一次定義では `\widehat{GT}=Aut(\widehat{PaB})` であり、複素共役の元
`(-1,1)` は marked braid operad の operad 自己同型である。従って coface/
operadic insertion `phi` について複素共役部分 `c` は

\[
 c_s\,\phi=\phi\,c_r.
\]

各 group homomorphism は inversion と

\[
 \operatorname{inv}_s\,\phi=\phi\,\operatorname{inv}_r
\]

で可換する（値域の積の順序を反転する anti-map として読む）。合成すると

\[
 R_s\phi
 =c_s\operatorname{inv}_s\phi c_s^{-1}
 =\phi c_r\operatorname{inv}_r c_r^{-1}
 =\phi R_r.
\tag{G}
\]

したがって **full PaB の paper-level R 自然性は PASS**。A.18 の標準生成元
record でも、例えば `X13 X23` は inversion により
`X23^{-1}X13^{-1}` の順になるので、v77 の literal reversal と整合する。

ただし (G) は PB3→PB4 operadic map についての主張であり、そこから自動的に
B3→B4 extension の finite quotient action、中心 relation の descent、または
chosen chief basis 上の matrix receipt が得られるわけではない。FC-10 型の
区別を保持する必要がある。

## 最小修正版と最終判定

Theorem 2.5 に次を追加すれば、主張の射程が明確になる。

```text
(A) R preserves each admissible ambient/window structure and the full marked
    GT relation system; hence N isolated iff R(N) isolated.
(B) Every coface and deletion satisfies R_s phi = phi R_r and preserves
    the ambient subgroups.
(C) For finite residual rows, the reversed row is the pullback (E), and the
    original zero locus is tau-invariant (F).
```

この修正後、(D) により return-closed isolated windows は cofinal、(C) に
より reversed rows は冗長、(G) により full PaB の自然性は paper-close で
ある。現行 finite implementation については (A)--(C) の quotient descent
と basis/action receipt が未提示なので、最終札は次の通りである。

```text
Theorem 2.5 formal subgroup/subdiagram argument : PASS
isolated/cofinal conclusion                    : PASS-CONDITIONAL
reversed-row redundancy                        : PASS-CONDITIONAL
unqualified same-variable redundancy            : FAIL-AS-WRITTEN
full PaB R naturality                           : PASS (paper-level)
finite typed/action realization                 : OPEN
```

