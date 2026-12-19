# Return anti-involution / A.18 typed audit v1

監査対象は v77 `proof_r07_return_midpoint_psl_cycle_onto_v77.md` §§1--3、
v71 `proof_r07_noncircular_pab_chief_complex_v71.md`、および定義正本・A.18
抽出記録である。以前の K2 typecheck/census は再実行していない。

## 判定

`REV-A18-TYPED` は **NOT AUTHENTICATED**（定義からの構造部分は
`PAPER-CLOSE`、実際の有限商の typed record/action 部分は `OPEN`）である。
従って数学的 `FAIL` ではないが、現行資料から `REV-A18-TYPED = PASS`
とはできない。

v77 §2 の predicate は、return anti-involution が marking、unit、R07 fibre、
correction domain、coface/deletion diagram を保ち、完全な relator orbit に
対する affine/linear involution `R` と `sigma` を誘導して
`Omega(Ra)=sigma Omega(a)` を満たすことを要求する。v77 自身も
`ALL_ACTUAL_REV_A18_TYPED_RECORDS: OPEN` としており、roof/K2 の return
反射（および midpoint の paper-level parity）だけではこの predicate の
有限商認証にならない。

## (a) 定義から paper-close な部分

v77 §1 の

\[
 \mathfrak R_n(g)=c_n g^{-1}c_n^{-1}
\]

は involutive anti-automorphism なので

\[
 \mathfrak R_n(gh)=\mathfrak R_n(h)\mathfrak R_n(g),\qquad
 \mathfrak R_n(g^{-1})=\mathfrak R_n(g)^{-1}.
\]

したがって、各 arity の `c_n` と operadic insertion/deletion が同じ
marking 上で自然である、すなわち（この自然性を actual finite record が
採用するなら）

\[
 \mathfrak R_4\,\phi_i=\phi_i\,\mathfrak R_3,
 \qquad
 d_j\,\mathfrak R_n=\mathfrak R_{n-1}\,d_j,
\]

となる。これは A.18 の word map と deletion を「逆順に評価する」ことを
保証する構造的主張である。定義正本/v71 の functoriality は、包含
`phi_i(H_3)\subseteq H_4`、`phi_i(K_3)\subseteq K_4` 等が既に typed に
与えられた場合、各 chief factor へ降りることも保証する。v77 Lemma 2.3
も、登録 relator list がこの anti-automorphism で閉じていれば、その Fox
linear residual が equivariant になることを示す。

ただし、operadic PB3→PB4 の自然性は、extension を含む実際の
`B_3→B_4`/有限商の自然性とは別である。したがって上式は「定義から
paper-close」な条件付き結論であり、有限 quotient descent の証明ではない。

## 実際に読める A.18 coface record

定義正本の canonical target order
`(X12,X13,X14,X23,X24,X34)` で、A.18 の五つの PB3→PB4 map は次の通り
である（これは full PB4 の word-level record）。

```text
123       : (X12,       X13,       X23)
234       : (X23,       X24,       X34)
12,3,4    : (X13*X23,   X14*X24,   X34)
1,23,4    : (X12*X13,   X14,       X24*X34)
1,2,34    : (X12,       X13*X14,   X23*X24)
```

同じ record を paper order `(x12,x23,x13)` で書く場合は target labels の
並び替えが入る。v71 の literal pentagon は、`f=f_0` として

\[
 b_1=\phi_{234}(f),\quad
 b_2=\phi_{1,23,4}(f),\quad
 b_3=\phi_{123}(f),\quad
 b_4=\phi_{1,2,34}(f),\quad
 b_5=\phi_{12,3,4}(f),
\]

\[
 W=b_1b_2b_3b_5^{-1}b_4^{-1}=1.
\]

この record は A.18 の PB3 relator replay（full PB4 presentation）を示すが、
K(0,5) の中心 relation を殺した quotient への descent、または
`H/K` の diagram-chief typing を示す record ではない。従ってこれだけで
`REV-A18-TYPED` の「complete coface/deletion diagram」を満たしたとはしない。

## (c) literal A.18 の順序反転写像

`b_i^R:=\phi_i(\mathfrak R_3(f))` と置き、上の coface 自然性を仮定すると、
literal word に anti-automorphism を適用したものは

\[
\begin{aligned}
 \mathfrak R_4(W)
 &=\mathfrak R_4(b_4^{-1})\,
   \mathfrak R_4(b_5^{-1})\,
   \mathfrak R_4(b_3)\,
   \mathfrak R_4(b_2)\,
   \mathfrak R_4(b_1)\\
 &=(b_4^R)^{-1}(b_5^R)^{-1}b_3^Rb_2^Rb_1^R=1.
\end{aligned}
\]

すなわち、factor 列の literal map は

```text
(b1, b2, b3, b5^{-1}, b4^{-1})
    |-> ((b4^R)^{-1}, (b5^R)^{-1}, b3^R, b2^R, b1^R).
```

同値な pentagon equality `b1 b2 b3=b4 b5` は

\[
 b_3^Rb_2^Rb_1^R=b_5^Rb_4^R
\]

へ写る。これは literal A.18 の順序反転であり、五サイクル `rho` や
「raw A.18 block = rho block」への置換ではない。v71 の A.18 Fox row は

\[
D_{A18}(v)=\lambda_1(v)+q_1\lambda_2(v)+q_1q_2\lambda_3(v)
 -q_1q_2q_3q_5^{-1}\lambda_5(v)-\lambda_4(v),
\]

なので、anti-map 後はこの row を上記の relator-order permutation と
`R_3,R_4` の induced maps で再配列する必要がある。行を cyclic に回す、
または各 `lambda_i` を同一視する、という短絡は許されない。

## (b) `REV-A18-TYPED` に必要だが未提示の actual data

現行 v71/v77 と A.18 record からは、少なくとも次が不足している。

1. 各 arity の実際の `H_r,K_r`、全 coface/deletion についての containment と
   quotient descent（特に PB4 の中心 `Delta_4^2` relation を含む）。
2. `V_3,V_4` と correction domain の実 basis、unit/marking/coarse R07 fibre
   を保つ `c` と inversion の作用行列。
3. 五 coface の induced matrices `lambda_i`、二 hexagon を含む complete
   relator-orbit の row permutation、および syzygy/normalization rows。
4. `A` 上の affine involution、residual `Q` 上の `sigma`、および実際に
   `Omega(Ra)=sigma Omega(a)` を満たす matrix/receipt。
5. A.18 の PB3→PB4 record から B3/B4 extension action へ上げる typing と、
   deletion・hexagonを同一の finite diagram record に束ねた証明。

これらがないため、現在言えるのは「定義が要求する自然性と relator 閉性を
満たす future typed record があれば、上の literal reversal と v77 Lemma 2.3
により equivariance が従う」という conditional statement までである。
新たな有限計算や basis/action matrix の推測は行っていない。

## 監査結論

```text
REV-A18-TYPED structural coface reversal : PAPER-CLOSE (conditional)
actual typed finite quotient record       : OPEN / NOT_SERIALIZED
actual basis/action matrices              : OPEN
literal A.18 order reversal               : established as the formula above
overall REV-A18-TYPED                     : NOT AUTHENTICATED (not FAIL)
```

